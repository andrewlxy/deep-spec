"""Tests for the first-turn obligation checker."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_first_turn  # noqa: E402


class FirstTurnTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.first = (ROOT / "examples" / "first-turn.example.md").read_text(
            encoding="utf-8"
        )
        cls.vocabulary = (
            ROOT / "examples" / "vocabulary-lift.example.md"
        ).read_text(encoding="utf-8")

    def test_reference_first_turn_passes(self) -> None:
        result = check_first_turn.check(self.first)
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["facts"]["question_marks"], 1)

    def test_vocabulary_response_passes_with_flag(self) -> None:
        result = check_first_turn.check(self.vocabulary, vocabulary=True)
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["facts"]["vocabulary_terms"], 10)

    def test_two_questions_fail(self) -> None:
        bad = self.first.rstrip() + " 还有别的吗？"
        result = check_first_turn.check(bad)
        self.assertFalse(result["ok"])
        self.assertTrue(any("exactly one question mark" in e for e in result["errors"]))

    def test_missing_not_started_fails(self) -> None:
        bad = self.first.replace("尚未开始", "可以开始")
        result = check_first_turn.check(bad)
        self.assertFalse(result["ok"])
        self.assertTrue(any("not-started" in e for e in result["errors"]))

    def test_missing_vocabulary_terms_fails(self) -> None:
        bad = self.vocabulary.split("### Domain vocabulary")[0] + "### Rewrite\n\n改写完成。\n"
        result = check_first_turn.check(bad, vocabulary=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("8-12 terms" in e for e in result["errors"]))


if __name__ == "__main__":
    unittest.main()
