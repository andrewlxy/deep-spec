"""Tests for the decision-brief structural linter."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "deep-spec" / "scripts"))

import brief_lint  # noqa: E402


class BriefLintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.example = (ROOT / "examples" / "decision-brief.example.md").read_text(
            encoding="utf-8"
        )
        cls.template = (
            ROOT
            / "skills"
            / "deep-spec"
            / "assets"
            / "decision-brief.template.md"
        ).read_text(encoding="utf-8")
        cls.zh_template = (
            ROOT
            / "skills"
            / "deep-spec"
            / "assets"
            / "decision-brief.template.zh-CN.md"
        ).read_text(encoding="utf-8")

    def test_complete_example_passes_final_gate(self) -> None:
        result = brief_lint.lint_brief(self.example, final=True)
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["facts"]["sections_found"], 10)
        self.assertEqual(result["facts"]["question_marks"], 1)
        self.assertGreaterEqual(result["facts"]["evidence_rows"], 1)
        self.assertIn(result["facts"]["expert_moves"], (1, 2, 3))

    def test_templates_are_structurally_complete_but_not_final(self) -> None:
        for template in (self.template, self.zh_template):
            draft = brief_lint.lint_brief(template, final=False)
            self.assertTrue(draft["ok"], draft["errors"])
            final = brief_lint.lint_brief(template, final=True)
            self.assertFalse(final["ok"])

    def test_multiple_question_marks_fail(self) -> None:
        bad = re.sub(
            r"(## 10\. Next question\n\n).*\Z",
            r"\1Would a fourth host falsify the claim? What would count as evidence?",
            self.example,
            flags=re.DOTALL,
        )
        self.assertNotEqual(bad, self.example)
        result = brief_lint.lint_brief(bad, final=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("exactly one question mark" in e for e in result["errors"]))

    def test_invalid_evidence_status_fails(self) -> None:
        bad = self.example.replace(
            "discovers skills from root `skills/` | Observed |",
            "discovers skills from root `skills/` | Claimed |",
            1,
        )
        self.assertNotEqual(bad, self.example)
        result = brief_lint.lint_brief(bad, final=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("invalid status" in e for e in result["errors"]))

    def test_missing_section_fails(self) -> None:
        bad = self.example.replace("## 8. Risks and assumptions\n", "")
        result = brief_lint.lint_brief(bad, final=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("Missing required section" in e for e in result["errors"]))


if __name__ == "__main__":
    unittest.main()
