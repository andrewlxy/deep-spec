#!/usr/bin/env python3
"""Check mechanically verifiable obligations in a Deep Spec first response."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional


GOAL_RE = re.compile(
    r"(?im)\b(goal in my words|goal restatement|in my own words|my understanding of (?:the|your) goal)\b"
    r"|目标复述|复述.{0,6}目标|我的理解"
    r"|(?:目标|goal)[^\n]{0,20}(?:理解|复述|restatement|我的话|我的说法|我的表述)"
    r"|(?:理解|复述)[^\n]{0,8}(?:目标|goal)"
    r"|^\s*(?:[-*]\s*)?(?:\*\*)?(?:goal|目标)[^\n:：]{0,24}(?:\*\*)?\s*[:：]"
)
NOT_STARTED_RE = re.compile(
    r"(?i)\b(not started|have not (?:yet )?(?:started|begun)|haven't (?:yet )?(?:started|begun))\b"
    r"|尚未开始|没有开始|未开始|还没开始|先不执行|暂不执行|不会开始"
)
QUESTION_LABEL_RE = re.compile(
    r"(?im)^\s*(?:[-*]\s*)?(?:\*\*)?(?:question|问题)\s*\d*\s*(?:[—–:-]|\()"
)
QUESTION_HEADING_RE = re.compile(
    r"(?im)^\s*(?:#{2,4}\s+.*(vocabulary|词汇|术语|专业词)|\*\*[^*\n]*(vocabulary|词汇|术语|专业词)[^*\n]*\*\*)"
)
REWRITE_HEADING_RE = re.compile(
    r"(?im)^\s*(?:#{1,4}\s+.*(rewrite|重写|改写|专业语言|需求重写)|\*\*[^*\n]*(rewrite|重写|改写|专业语言|需求重写)[^*\n]*\*\*|\s*(?:requirement\s+rewrite|需求重写)\s*[:：])"
)


def count_questions(text: str) -> int:
    # URLs can contain question marks; they are not questions to the user.
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    return len(re.findall(r"[?？]", text))


def count_vocabulary_terms(text: str) -> int:
    """Count list items or table rows in the Vocabulary Lift section."""
    lines = text.splitlines()
    start: Optional[int] = None
    for index, line in enumerate(lines):
        if QUESTION_HEADING_RE.search(line):
            start = index + 1
            break
    if start is None:
        return 0
    end = len(lines)
    for index in range(start, len(lines)):
        if REWRITE_HEADING_RE.search(lines[index]):
            end = index
            break
    body = lines[start:end]
    table_rows = []
    bullet_rows = 0
    for line in body:
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                continue
            table_rows.append(cells)
        if re.match(r"^(?:[-*+]|\d+[.)])\s+\S", stripped):
            bullet_rows += 1
    # First table row is the header; data rows are terms.
    data_rows = max(0, len(table_rows) - 1) if table_rows else 0
    return max(data_rows, bullet_rows)


def check(text: str, vocabulary: bool = False) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []
    questions = count_questions(text)
    if questions != 1:
        errors.append(f"Expected exactly one question mark; found {questions}")

    if not GOAL_RE.search(text):
        errors.append("No restatement marker found (e.g. 'Goal in my words' or '目标复述')")
    if not NOT_STARTED_RE.search(text):
        errors.append("No explicit not-started statement found")
    if not QUESTION_LABEL_RE.search(text):
        warnings.append("No labelled question found (e.g. 'Question 1 — Verification')")

    facts: Dict[str, Any] = {
        "question_marks": questions,
        "vocabulary_terms": None,
    }
    if vocabulary:
        terms = count_vocabulary_terms(text)
        facts["vocabulary_terms"] = terms
        if not (8 <= terms <= 12):
            errors.append(
                f"Vocabulary Lift must contain 8-12 terms; found {terms}"
            )
        if not re.search(r"(?i)rewrite|重写|改写|专业语言|需求重写", text):
            errors.append("No requirement rewrite found")

    return {"ok": not errors, "errors": errors, "warnings": warnings, "facts": facts}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a Deep Spec first-turn transcript."
    )
    parser.add_argument("transcript", help="Path to the assistant response text")
    parser.add_argument(
        "--vocabulary",
        action="store_true",
        help="Also require a Vocabulary Lift with 8-12 terms and a rewrite",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON")
    args = parser.parse_args(argv)

    path = Path(args.transcript)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        return 2

    result = check(text, vocabulary=args.vocabulary)
    result["file"] = str(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{'PASS' if result['ok'] else 'FAIL'}  {path}")
        for error in result["errors"]:
            print(f"  ERROR: {error}")
        for warning in result["warnings"]:
            print(f"  WARN:  {warning}")
        print(f"  Facts: {json.dumps(result['facts'], ensure_ascii=False)}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
