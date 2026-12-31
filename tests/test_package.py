"""Package-level validation tests."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_package  # noqa: E402


class PackageTests(unittest.TestCase):
    def test_package_passes_structural_validation(self) -> None:
        validator = validate_package.Validator(ROOT)
        validator.run()
        report = validator.report()
        failures = [c for c in report["checks"] if c["status"] == "fail"]
        self.assertTrue(report["ok"], failures)
        self.assertGreaterEqual(report["summary"]["pass"], 10)
        self.assertEqual(report["summary"]["fail"], 0)

    def test_broken_portable_manifest_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "deep-spec"
            shutil.copytree(
                ROOT,
                target,
                ignore=shutil.ignore_patterns(
                    ".git", ".tools", "__pycache__", "node_modules"
                ),
            )
            manifest_path = target / "plugin.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["name"] = "Deep Spec"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            validator = validate_package.Validator(target)
            validator.run()
            report = validator.report()
            self.assertFalse(report["ok"])
            failed_ids = {c["id"] for c in report["checks"] if c["status"] == "fail"}
            self.assertIn("portable-manifest", failed_ids)


if __name__ == "__main__":
    unittest.main()
