#!/usr/bin/env python3
"""Validate the Deep Spec cross-platform plugin package.

Uses only the Python 3.9+ standard library. Structural checks complement, but do
not replace, the official host CLIs and live host tests.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PLUGIN_ALLOWED = {
    "$schema",
    "name",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "extensions",
}
CLAUDE_ALLOWED = {
    "name",
    "displayName",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "metadata",
    "icon",
    "documentationUrl",
    "supportUrl",
    "privacyPolicyUrl",
    "termsOfServiceUrl",
    "defaultEnabled",
    "engines",
    "dependencies",
    "network",
    "userConfig",
    "types",
    "channels",
    "skills",
    "commands",
    "agents",
    "hooks",
    "mcpServers",
    "lspServers",
    "outputStyles",
    "workflows",
    "experimental",
}
SKILL_ALLOWED = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
RFC_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PLUGIN_NAME_RE = re.compile(r"^(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BACKTICK_PATH_RE = re.compile(r"`((?:references|assets|scripts)/[^`\s]+)`")
PROTOCOL_HEADINGS = [
    "Turn 1: Align without executing",
    "Elicitation loop",
    "Vocabulary Lift",
    "Success Contract and Brief Gate",
    "Go deeper, not bigger",
    "Evidence discipline",
    "Host adaptation",
]

REQUIRED_FILES = [
    "plugin.json",
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "CHANGELOG.md",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
    ".github/workflows/validate.yml",
    "skills/deep-spec/SKILL.md",
    "skills/deep-spec/scripts/brief_lint.py",
    "skills/deep-spec/assets/decision-brief.template.md",
    "skills/deep-spec/assets/decision-brief.template.zh-CN.md",
    "evals/cases.json",
    "scripts/validate_package.py",
    "scripts/check_first_turn.py",
    "tests/test_package.py",
    "tests/test_brief_lint.py",
    "tests/test_check_first_turn.py",
]


class Validator:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.checks: List[Dict[str, str]] = []

    def add(self, status: str, check_id: str, detail: str) -> None:
        self.checks.append({"id": check_id, "status": status, "detail": detail})

    def ok(self, check_id: str, detail: str) -> None:
        self.add("pass", check_id, detail)

    def warn(self, check_id: str, detail: str) -> None:
        self.add("warn", check_id, detail)

    def fail(self, check_id: str, detail: str) -> None:
        self.add("fail", check_id, detail)

    def load_json(self, relative: str) -> Optional[Any]:
        path = self.root / relative
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except OSError as exc:
            self.fail("json:" + relative, f"cannot read: {exc}")
        except json.JSONDecodeError as exc:
            self.fail("json:" + relative, f"invalid JSON: {exc}")
        return None

    def require_files(self) -> None:
        missing = [rel for rel in REQUIRED_FILES if not (self.root / rel).is_file()]
        if missing:
            self.fail("required-files", "missing: " + ", ".join(missing))
        else:
            self.ok("required-files", f"{len(REQUIRED_FILES)} core files present")

    def check_json_files(self) -> None:
        bad: List[str] = []
        count = 0
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [
                d
                for d in dirnames
                if d not in {".git", "node_modules", ".tools", "results", "__pycache__"}
            ]
            for filename in filenames:
                if not filename.endswith(".json"):
                    continue
                path = Path(dirpath) / filename
                count += 1
                try:
                    json.loads(path.read_text(encoding="utf-8"))
                except Exception as exc:  # noqa: BLE001 - report the exact file
                    bad.append(f"{path.relative_to(self.root)}: {exc}")
        if bad:
            self.fail("all-json", "; ".join(bad[:5]))
        else:
            self.ok("all-json", f"{count} JSON files parse")

    def check_python_syntax(self) -> None:
        bad: List[str] = []
        count = 0
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [
                d for d in dirnames if d not in {".git", "node_modules", ".tools", "__pycache__"}
            ]
            for filename in filenames:
                if not filename.endswith(".py"):
                    continue
                path = Path(dirpath) / filename
                count += 1
                try:
                    compile(path.read_text(encoding="utf-8"), str(path), "exec")
                except SyntaxError as exc:
                    bad.append(f"{path.relative_to(self.root)}: {exc}")
        if bad:
            self.fail("python-syntax", "; ".join(bad))
        else:
            self.ok("python-syntax", f"{count} Python files compile")

    def check_portable_manifest(self) -> Optional[Dict[str, Any]]:
        data = self.load_json("plugin.json")
        if not isinstance(data, dict):
            if data is not None:
                self.fail("portable-manifest", "plugin.json must be an object")
            return None

        errors: List[str] = []
        warnings: List[str] = []
        if data.get("$schema") != PLUGIN_SCHEMA:
            errors.append("$schema must be " + PLUGIN_SCHEMA)
        unknown = set(data) - PLUGIN_ALLOWED
        if unknown:
            errors.append("unknown fields: " + ", ".join(sorted(unknown)))
        if not isinstance(data.get("name"), str):
            errors.append("name is required")
        elif not (1 <= len(data["name"]) <= 64) or not PLUGIN_NAME_RE.match(data["name"]):
            errors.append("name violates the Agent Plugins pattern")
        if not isinstance(data.get("version"), str) or not SEMVER_RE.match(data["version"]):
            warnings.append("version should be semantic versioning")
        if not isinstance(data.get("description"), str) or not data["description"].strip():
            errors.append("description is required for this package")
        author = data.get("author")
        if not isinstance(author, dict) or not isinstance(author.get("name"), str):
            errors.append("author.name is missing")
        elif set(author) - {"name", "email", "url"}:
            errors.append("author has unknown fields")
        keywords = data.get("keywords")
        if not isinstance(keywords, list) or not all(isinstance(k, str) for k in keywords):
            errors.append("keywords must be an array of strings")
        for key in ("homepage", "repository"):
            value = data.get(key)
            if value is not None and not (isinstance(value, str) and value.startswith("https://")):
                errors.append(f"{key} must be an https URL")
        return_obj = data
        if errors:
            self.fail("portable-manifest", "; ".join(errors))
        else:
            self.ok(
                "portable-manifest",
                "plugin.json uses Agent Plugins 1.0.0 fields: "
                + ", ".join(sorted(data)),
            )
        for warning in warnings:
            self.warn("portable-manifest", warning)

        interface = (
            data.get("extensions", {}).get("com.openai", {}).get("interface", {})
            if isinstance(data.get("extensions"), dict)
            else {}
        )
        if interface:
            if not isinstance(interface, dict):
                self.fail("openai-interface", "extensions.com.openai.interface must be an object")
            else:
                missing = [
                    k
                    for k in ("displayName", "shortDescription", "developerName")
                    if not isinstance(interface.get(k), str) or not interface[k].strip()
                ]
                if missing:
                    self.fail("openai-interface", "missing fields: " + ", ".join(missing))
                elif not isinstance(interface.get("defaultPrompt", []), list):
                    self.fail("openai-interface", "defaultPrompt must be an array")
                else:
                    self.ok("openai-interface", "OpenAI presentation metadata has required strings")
        return return_obj

    def check_claude_manifest(self) -> None:
        data = self.load_json(".claude-plugin/plugin.json")
        if not isinstance(data, dict):
            if data is not None:
                self.fail("claude-manifest", "plugin.json must be an object")
            return
        errors: List[str] = []
        warnings: List[str] = []
        name = data.get("name")
        if not isinstance(name, str) or not name:
            errors.append("name is required")
        else:
            if not RFC_NAME_RE.match(name):
                errors.append("name must be kebab-case")
            if name.startswith(("claude-", "anthropic-", "anthropics-", "cc-plugin-")):
                errors.append("name uses a reserved prefix")
        unknown = set(data) - CLAUDE_ALLOWED
        if unknown:
            warnings.append("unrecognized Claude manifest fields: " + ", ".join(sorted(unknown)))
        if not isinstance(data.get("version"), str) or not SEMVER_RE.match(data.get("version", "")):
            warnings.append("version should be semantic versioning")
        for field in ("description", "author"):
            if field not in data:
                warnings.append(f"{field} is missing")
        if isinstance(data.get("author"), dict) and not data["author"].get("name"):
            errors.append("author.name is required")
        if errors:
            self.fail("claude-manifest", "; ".join(errors))
        else:
            self.ok("claude-manifest", "Claude Code manifest fields and name are valid")
        for warning in warnings:
            self.warn("claude-manifest", warning)

    def check_marketplaces(self, portable: Optional[Dict[str, Any]]) -> None:
        name = portable.get("name") if isinstance(portable, dict) else None
        claude = self.load_json(".claude-plugin/marketplace.json")
        if not isinstance(claude, dict):
            if claude is not None:
                self.fail("claude-marketplace", "marketplace.json must be an object")
        else:
            errors: List[str] = []
            if not isinstance(claude.get("name"), str) or not claude["name"]:
                errors.append("name is required")
            owner = claude.get("owner")
            if not isinstance(owner, dict) or not owner.get("name"):
                errors.append("owner.name is required")
            plugins = claude.get("plugins")
            target = None
            if not isinstance(plugins, list) or not plugins:
                errors.append("plugins must be a non-empty array")
            else:
                for entry in plugins:
                    if isinstance(entry, dict) and entry.get("name") == name:
                        target = entry
                        break
            if target is None:
                errors.append(f"no entry for plugin '{name}'")
            else:
                source = target.get("source")
                if not isinstance(source, str):
                    errors.append("plugin source must be a relative path string")
                else:
                    resolved = (self.root / source).resolve()
                    if resolved != self.root:
                        errors.append(f"plugin source '{source}' does not resolve to package root")
            if errors:
                self.fail("claude-marketplace", "; ".join(errors))
            else:
                self.ok("claude-marketplace", "marketplace.json points to the package root")

        openai = self.load_json(".agents/plugins/marketplace.json")
        if not isinstance(openai, dict):
            if openai is not None:
                self.fail("openai-marketplace", "marketplace.json must be an object")
        else:
            errors = []
            if not isinstance(openai.get("name"), str) or not openai["name"]:
                errors.append("name is required")
            plugins = openai.get("plugins")
            target = None
            if not isinstance(plugins, list) or not plugins:
                errors.append("plugins must be a non-empty array")
            else:
                for entry in plugins:
                    if isinstance(entry, dict) and entry.get("name") == name:
                        target = entry
                        break
            if target is None:
                errors.append(f"no entry for plugin '{name}'")
            else:
                source = target.get("source")
                if not isinstance(source, dict) or source.get("source") != "local":
                    errors.append("source must be a local object")
                else:
                    resolved = (self.root / str(source.get("path", ""))).resolve()
                    if resolved != self.root:
                        errors.append(f"source.path '{source.get('path')}' does not resolve to package root")
                policy = target.get("policy")
                if not isinstance(policy, dict):
                    errors.append("policy is required")
                elif policy.get("installation") not in (
                    "AVAILABLE",
                    "INSTALLED_BY_DEFAULT",
                    "NOT_AVAILABLE",
                ):
                    errors.append("policy.installation is invalid")
            if errors:
                self.fail("openai-marketplace", "; ".join(errors))
            else:
                self.ok("openai-marketplace", "marketplace entry points to the package root")

    def check_skill(self) -> Optional[Dict[str, Any]]:
        skill_paths = sorted((self.root / "skills").glob("*/SKILL.md"))
        if not skill_paths:
            self.fail("skills", "no skills/*/SKILL.md found")
            return None
        main_skill: Optional[Dict[str, Any]] = None
        for path in skill_paths:
            try:
                text = path.read_text(encoding="utf-8")
                data, body = parse_frontmatter(text)
            except (OSError, ValueError) as exc:
                self.fail("skill:" + path.parent.name, str(exc))
                continue
            errors: List[str] = []
            warnings: List[str] = []
            name = data.get("name")
            description = data.get("description")
            if not isinstance(name, str) or not name:
                errors.append("name is required")
            else:
                if not RFC_NAME_RE.match(name):
                    errors.append("name must use lowercase letters, digits, and single hyphens")
                if name != path.parent.name:
                    errors.append("name must match directory name")
            if not isinstance(description, str) or not description.strip():
                errors.append("description is required")
            elif len(description) > 1024:
                errors.append("description exceeds 1024 characters")
            if "license" in data and not isinstance(data["license"], str):
                errors.append("license must be a string")
            compatibility = data.get("compatibility")
            if compatibility is not None and (
                not isinstance(compatibility, str) or len(compatibility) > 500
            ):
                errors.append("compatibility must be a string of at most 500 characters")
            metadata = data.get("metadata", {})
            if metadata is not None:
                if not isinstance(metadata, dict) or not all(
                    isinstance(k, str) and isinstance(v, str) for k, v in metadata.items()
                ):
                    errors.append("metadata must map strings to strings")
            unknown = set(data) - SKILL_ALLOWED
            if unknown:
                warnings.append("non-standard frontmatter fields: " + ", ".join(sorted(unknown)))
            if not body.strip():
                errors.append("body is empty")
            est_tokens = len(body) // 4
            if est_tokens > 5000:
                warnings.append(f"body is about {est_tokens} tokens (recommended < 5000)")
            missing_headings = [
                heading for heading in PROTOCOL_HEADINGS if heading not in body
            ]
            if missing_headings:
                errors.append("missing protocol headings: " + ", ".join(missing_headings))
            for match in BACKTICK_PATH_RE.finditer(text):
                target = match.group(1).split("#", 1)[0]
                resolved = (path.parent / target).resolve()
                if resolved != self.root and self.root not in resolved.parents:
                    errors.append(f"backtick path '{target}' escapes the package root")
                elif not resolved.exists():
                    errors.append(f"backtick path '{target}' does not exist")
            linked_errors = check_local_markdown_links(text, path.parent, self.root, "SKILL.md")
            errors.extend(linked_errors)
            if errors:
                self.fail("skill:" + path.parent.name, "; ".join(errors))
            else:
                self.ok(
                    "skill:" + path.parent.name,
                    f"Agent Skills fields valid; ~{est_tokens} token body; {len(skill_paths)} skill(s)",
                )
            for warning in warnings:
                self.warn("skill:" + path.parent.name, warning)
            if path.parent.name == "deep-spec":
                main_skill = data
        return main_skill

    def check_version_consistency(
        self, portable: Optional[Dict[str, Any]], claude: Optional[Dict[str, Any]], skill: Optional[Dict[str, Any]]
    ) -> None:
        versions: Dict[str, str] = {}
        if isinstance(portable, dict) and isinstance(portable.get("version"), str):
            versions["plugin.json"] = portable["version"]
        c = self.load_json(".claude-plugin/plugin.json")
        if isinstance(c, dict) and isinstance(c.get("version"), str):
            versions[".claude-plugin/plugin.json"] = c["version"]
        if isinstance(skill, dict):
            metadata = skill.get("metadata")
            if isinstance(metadata, dict) and isinstance(metadata.get("version"), str):
                versions["skills/deep-spec/SKILL.md"] = metadata["version"]
        try:
            changelog = (self.root / "CHANGELOG.md").read_text(encoding="utf-8")
            match = re.search(r"^##\s+\[([^\]]+)\]", changelog, re.MULTILINE)
            if match:
                versions["CHANGELOG.md"] = match.group(1)
        except OSError:
            pass

        if not versions:
            self.fail("version-consistency", "no versions found")
            return
        distinct = sorted(set(versions.values()))
        if len(distinct) != 1:
            self.fail(
                "version-consistency",
                "mismatch: " + ", ".join(f"{k}={v}" for k, v in sorted(versions.items())),
            )
        else:
            self.ok("version-consistency", f"{len(versions)} places agree on {distinct[0]}")

    def check_evals(self) -> None:
        evals = self.load_json("evals/cases.json")
        if not isinstance(evals, dict):
            if evals is not None:
                self.fail("evals", "cases.json must be an object")
            return
        cases = evals.get("evals")
        errors: List[str] = []
        if evals.get("skill_name") != "deep-spec":
            errors.append("skill_name must be deep-spec")
        if not isinstance(cases, list) or len(cases) < 4:
            errors.append("at least four cases are required")
        else:
            ids = set()
            for index, case in enumerate(cases, start=1):
                if not isinstance(case, dict):
                    errors.append(f"case {index} must be an object")
                    continue
                for field in ("id", "name", "prompt", "expected_output"):
                    if not isinstance(case.get(field), str) or not case[field].strip():
                        errors.append(f"case {index} missing {field}")
                if not isinstance(case.get("assertions"), list) or len(case.get("assertions", [])) < 2:
                    errors.append(f"case {index} needs at least two assertions")
                if case.get("first_turn_check") not in (None, "standard", "vocabulary"):
                    errors.append(f"case {index} has invalid first_turn_check")
                if case.get("id") in ids:
                    errors.append(f"duplicate case id {case.get('id')}")
                ids.add(case.get("id"))
        if errors:
            self.fail("evals", "; ".join(errors))
        else:
            self.ok("evals", f"{len(cases)} eval cases with prompts and expected outcomes")

    def check_markdown_links(self) -> None:
        errors: List[str] = []
        checked = 0
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [
                d for d in dirnames if d not in {".git", "node_modules", ".tools", "results", "__pycache__"}
            ]
            for filename in filenames:
                if not filename.endswith(".md"):
                    continue
                path = Path(dirpath) / filename
                try:
                    text = path.read_text(encoding="utf-8")
                except OSError as exc:
                    errors.append(f"{path.relative_to(self.root)}: {exc}")
                    continue
                checked += 1
                for error in check_local_markdown_links(text, path.parent, self.root, path.name):
                    errors.append(f"{path.relative_to(self.root)}: {error}")
        if errors:
            self.fail("markdown-links", "; ".join(errors[:8]))
        else:
            self.ok("markdown-links", f"local links in {checked} Markdown files resolve")

    def check_symlinks(self) -> None:
        links = []
        escapes = []
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules", ".tools"}]
            for name in list(dirnames) + filenames:
                path = Path(dirpath) / name
                if path.is_symlink():
                    links.append(path.relative_to(self.root).as_posix())
                    resolved = path.resolve()
                    if self.root not in resolved.parents and resolved != self.root:
                        escapes.append(path.relative_to(self.root).as_posix())
        if escapes:
            self.fail("symlinks", "escaping symlinks: " + ", ".join(escapes))
        else:
            self.ok("symlinks", f"{len(links)} symlink(s), all inside package")

    def run(self) -> None:
        self.require_files()
        self.check_json_files()
        self.check_python_syntax()
        portable = self.check_portable_manifest()
        self.check_claude_manifest()
        self.check_marketplaces(portable)
        skill = self.check_skill()
        claude = self.load_json(".claude-plugin/plugin.json")
        self.check_version_consistency(portable, claude if isinstance(claude, dict) else None, skill)
        self.check_evals()
        self.check_markdown_links()
        self.check_symlinks()

        for required_check in (
            "portable-manifest",
            "claude-manifest",
            "claude-marketplace",
            "openai-marketplace",
            "skill:deep-spec",
        ):
            if not any(c["id"] == required_check for c in self.checks):
                self.fail("coverage", f"no result for required check {required_check}")

    def report(self) -> Dict[str, Any]:
        summary = {"pass": 0, "warn": 0, "fail": 0}
        for check in self.checks:
            summary[check["status"]] += 1
        return {
            "ok": summary["fail"] == 0,
            "package": self.root.name,
            "summary": summary,
            "checks": self.checks,
        }


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    if not text.startswith("---"):
        raise ValueError("missing YAML frontmatter opening delimiter")
    lines = text.splitlines()
    if lines[0].strip() != "---":
        raise ValueError("frontmatter must start on the first line")
    end: Optional[int] = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        raise ValueError("missing YAML frontmatter closing delimiter")

    data: Dict[str, Any] = {}
    current: Optional[str] = None
    for row in lines[1:end]:
        if not row.strip() or row.lstrip().startswith("#"):
            continue
        if row.startswith((" ", "\t")):
            if current is None:
                raise ValueError("indented YAML line without a parent key")
            key, sep, value = row.strip().partition(":")
            if not sep:
                raise ValueError("invalid nested YAML entry: " + row)
            if not isinstance(data.get(current), dict):
                data[current] = {}
            data[current][key.strip()] = unquote(value.strip())
        else:
            key, sep, value = row.partition(":")
            if not sep or not key.strip():
                raise ValueError("invalid YAML entry: " + row)
            key = key.strip()
            value = value.strip()
            if not value:
                data[key] = {}
                current = key
            else:
                data[key] = unquote(value)
                current = None
    body = "\n".join(lines[end + 1 :]).strip()
    return data, body


def check_local_markdown_links(
    text: str, base_dir: Path, root: Path, source_name: str
) -> List[str]:
    errors: List[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in MARKDOWN_LINK_RE.finditer(line):
            target = match.group(1).strip()
            if target.startswith("#") or "://" in target or target.startswith(
                ("mailto:", "plugin:", "/")
            ):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (base_dir / target).resolve()
            within = resolved == root or root in resolved.parents
            if not within:
                errors.append(f"link '{target}' escapes package root")
            elif not resolved.exists():
                errors.append(f"link '{target}' not found (in {source_name})")
    return errors


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate the Deep Spec plugin package."
    )
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parents[1]),
        help="Plugin root directory (default: parent of scripts/)",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    validator = Validator(root)
    try:
        validator.run()
    except Exception as exc:  # noqa: BLE001 - show an actionable failure
        validator.fail("internal", f"{type(exc).__name__}: {exc}")
    report = validator.report()
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            f"{'PASS' if report['ok'] else 'FAIL'}  {report['package']}  "
            f"(pass={report['summary']['pass']}, warn={report['summary']['warn']}, "
            f"fail={report['summary']['fail']})"
        )
        for check in report["checks"]:
            if check["status"] != "pass":
                print(f"  {check['status'].upper():4} {check['id']}: {check['detail']}")
        if report["ok"]:
            print("  All structural checks passed.")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
