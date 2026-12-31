#!/usr/bin/env python3
"""Structural checks for a Deep Spec decision brief.

This script checks form, not truth. Passing it means the brief has the required
contract, an Evidence Ledger with supported statuses, and one Next question. It
does not prove the underlying claims are correct.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


SECTION_PATTERNS = [
    ("goal", r"Goal restatement|目标复述"),
    ("problem", r"Problem and stakes|问题与利害"),
    ("success", r"Success contract|成功契约"),
    ("decision_rules", r"Decision rules|决策规则"),
    ("information", r"Information sources|信息来源"),
    ("frontier", r"Expert frontier|专家前沿"),
    ("plan", r"Execution plan|执行计划"),
    ("risks", r"Risks and assumptions|风险与假设"),
    ("evidence", r"Evidence ledger|证据台账"),
    ("question", r"Next question|下一个问题"),
]

SUCCESS_FIELDS = {
    "outcome": ("Outcome", "可观察结果"),
    "decision": ("Decision it informs", "影响的决策"),
    "acceptance": ("Acceptance evidence", "验收证据"),
    "constraints": ("Constraints", "约束"),
    "non_goals": ("Non-goals", "非目标"),
}

STATUS_ALIASES = {
    "observed": ("observed", "观察"),
    "derived": ("derived", "推导"),
    "assumed": ("assumed", "假设"),
    "unverified": ("unverified", "未验证"),
}

PLACEHOLDER_RE = re.compile(r"\{\{[^}]*\}\}|\bTODO\b|\bTBD\b")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
QUESTION_RE = re.compile(r"[?？]")


def clean_markup(text: str) -> str:
    return HTML_COMMENT_RE.sub("", text)


def strip_emphasis(value: str) -> str:
    return value.replace("**", "").replace("__", "").replace("`", "").strip()


def parse_h2_sections(text: str) -> List[Dict[str, Any]]:
    sections: List[Dict[str, Any]] = []
    current: Optional[Dict[str, Any]] = None
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and re.match(r"^##\s+", line):
            if current is not None:
                sections.append(current)
            current = {
                "title": re.sub(r"^##\s+", "", line).strip(),
                "line": lineno,
                "lines": [],
            }
        elif current is not None:
            current["lines"].append(line)
    if current is not None:
        sections.append(current)
    for section in sections:
        section["text"] = "\n".join(section["lines"]).strip()
    return sections


def parse_tables(text: str) -> List[Dict[str, Any]]:
    """Parse Markdown pipe tables into headers and data rows."""
    tables: List[Dict[str, Any]] = []
    rows: List[List[str]] = []
    start_line = 0

    def flush() -> None:
        nonlocal rows, start_line
        if not rows:
            return
        cleaned = [row for row in rows if not is_separator(row)]
        if cleaned:
            tables.append(
                {
                    "header": [strip_emphasis(c) for c in cleaned[0]],
                    "rows": [[strip_emphasis(c) for c in r] for r in cleaned[1:]],
                    "line": start_line,
                }
            )
        rows = []

    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|") and stripped.count("|") >= 2:
            if not rows:
                start_line = lineno
            rows.append([c.strip() for c in stripped.strip("|").split("|")])
        else:
            flush()
    flush()
    return tables


def is_separator(row: List[str]) -> bool:
    return all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in row if c.strip() != "") and any(
        c.strip() for c in row
    )


def row_get(row: List[str], index: int) -> str:
    return row[index].strip() if index < len(row) else ""


def content_without_placeholders(text: str) -> str:
    text = clean_markup(text)
    text = PLACEHOLDER_RE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def lint_brief(text: str, final: bool = True) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []
    facts: Dict[str, Any] = {}

    text = clean_markup(text)
    sections = parse_h2_sections(text)
    by_key: Dict[str, Dict[str, Any]] = {}

    for key, pattern in SECTION_PATTERNS:
        matches = [s for s in sections if re.search(pattern, s["title"], re.IGNORECASE)]
        if not matches:
            errors.append(f"Missing required section: /{pattern}/ (## ...)")
        else:
            by_key[key] = matches[0]
            if len(matches) > 1:
                warnings.append(f"Multiple sections match /{pattern}/; using the first")

    facts["sections_found"] = len(by_key)
    facts["sections_required"] = len(SECTION_PATTERNS)

    if final:
        placeholders = sorted(set(PLACEHOLDER_RE.findall(text)))
        if placeholders:
            errors.append(
                "Unfilled placeholders remain: " + ", ".join(placeholders[:6])
            )

        for key, section in by_key.items():
            if not content_without_placeholders(section["text"]):
                errors.append(f"Section '{section['title']}' is empty")

    success = by_key.get("success")
    if success:
        tables = parse_tables(success["text"])
        contract = tables[0]["rows"] if tables else []
        found_fields: Dict[str, str] = {}
        for row in contract:
            label = row_get(row, 0)
            value = row_get(row, 1)
            for field_key, aliases in SUCCESS_FIELDS.items():
                if any(alias.lower() in label.lower() for alias in aliases):
                    found_fields[field_key] = value
                    break

        missing_fields = [k for k in SUCCESS_FIELDS if k not in found_fields]
        empty_fields = [
            k for k in SUCCESS_FIELDS if k in found_fields and not content_without_placeholders(found_fields[k])
        ]
        if final and missing_fields:
            errors.append(
                "Success Contract is missing field(s): " + ", ".join(sorted(missing_fields))
            )
        if final and empty_fields:
            errors.append(
                "Success Contract field(s) are empty: " + ", ".join(sorted(empty_fields))
            )
        facts["success_fields"] = len(found_fields)

    frontier = by_key.get("frontier")
    if frontier:
        tables = parse_tables(frontier["text"])
        moves: List[List[str]] = []
        for table in tables:
            header = " ".join(table["header"]).lower()
            if any(k in header for k in ("move", "深入动作")):
                moves = table["rows"]
                break
        facts["expert_moves"] = len(moves)
        if final:
            if not (1 <= len(moves) <= 3):
                errors.append(
                    f"Expert Frontier must have 1-3 moves; found {len(moves)}"
                )
            for index, row in enumerate(moves, start=1):
                if len(row) < 5 or any(not content_without_placeholders(c) for c in row[:5]):
                    errors.append(
                        f"Expert Frontier move {index} must fill all five columns"
                    )

    evidence = by_key.get("evidence")
    if evidence:
        tables = parse_tables(evidence["text"])
        rows: List[List[str]] = []
        for table in tables:
            header = " ".join(table["header"]).lower()
            if any(k in header for k in ("claim", "主张")) and any(
                k in header for k in ("status", "状态")
            ):
                rows = table["rows"]
                break
        facts["evidence_rows"] = len(rows)
        if final and not rows:
            errors.append("Evidence Ledger must contain at least one claim row")
        for index, row in enumerate(rows, start=1):
            if len(row) < 5:
                errors.append(f"Evidence Ledger row {index} must have five columns")
                continue
            claim, status_raw, locator, reproduce, result = row[:5]
            status = status_raw.lower()
            canonical: Optional[str] = None
            for name, aliases in STATUS_ALIASES.items():
                if any(alias in status for alias in aliases):
                    canonical = name
                    break
            if canonical is None:
                errors.append(
                    f"Evidence Ledger row {index} has invalid status '{status_raw}'"
                )
                continue
            if not final:
                continue
            if not content_without_placeholders(claim):
                errors.append(f"Evidence Ledger row {index} has no claim")
            locator_text = content_without_placeholders(locator).lower()
            if canonical == "observed":
                if not locator_text or locator_text in ("none", "n/a", "无"):
                    errors.append(
                        f"Evidence Ledger row {index} is Observed but has no locator"
                    )
                if not content_without_placeholders(reproduce) or reproduce.strip().lower() in (
                    "none",
                    "n/a",
                    "无",
                ):
                    errors.append(
                        f"Evidence Ledger row {index} is Observed but has no check/reproduce step"
                    )
                if not content_without_placeholders(result) or result.strip().lower() in (
                    "not run",
                    "未运行",
                ):
                    errors.append(
                        f"Evidence Ledger row {index} is Observed but has no result"
                    )
            elif canonical == "derived":
                if not locator_text or locator_text in ("none", "n/a", "无"):
                    errors.append(
                        f"Evidence Ledger row {index} is Derived but cites no observed evidence"
                    )

    question = by_key.get("question")
    if question:
        question_text = clean_markup(question["text"])
        marks = QUESTION_RE.findall(question_text)
        facts["question_marks"] = len(marks)
        if final and len(marks) != 1:
            errors.append(
                f"Next question must contain exactly one question mark; found {len(marks)}"
            )
        if final and not content_without_placeholders(question_text):
            errors.append("Next question is empty")

    if final:
        if len(text.strip()) < 600:
            warnings.append("Brief is very short; confirm it is a compressed task")
        if "status:" in text.lower() and re.search(r"status:\**\s*(draft|草稿)", text, re.I):
            warnings.append("Status still says draft; update it before execution")

    return {
        "ok": not errors,
        "mode": "final" if final else "draft",
        "errors": errors,
        "warnings": warnings,
        "facts": facts,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a Deep Spec decision brief for required structure."
    )
    parser.add_argument("brief", help="Path to the decision brief Markdown file")
    parser.add_argument(
        "--draft",
        action="store_true",
        help="Only check section structure; allow placeholders and incomplete tables",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON")
    args = parser.parse_args(argv)

    path = Path(args.brief)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        return 2

    result = lint_brief(text, final=not args.draft)
    result["file"] = str(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(
            f"{'PASS' if result['ok'] else 'FAIL'}  {path}  "
            f"({result['mode']} mode)"
        )
        for error in result["errors"]:
            print(f"  ERROR: {error}")
        for warning in result["warnings"]:
            print(f"  WARN:  {warning}")
        facts = result["facts"]
        print(
            "  Facts: sections={sections_found}/{sections_required}, "
            "evidence_rows={evidence_rows}, expert_moves={expert_moves}, "
            "question_marks={question_marks}".format(
                sections_found=facts.get("sections_found", 0),
                sections_required=facts.get("sections_required", 0),
                evidence_rows=facts.get("evidence_rows", 0),
                expert_moves=facts.get("expert_moves", 0),
                question_marks=facts.get("question_marks", 0),
            )
        )
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
