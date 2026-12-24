#!/usr/bin/env python3
"""Tests for tools/check_build_newlines.py (T-0984)."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "tools" / "check_build_newlines.py"


class BuildNewlinesTests(unittest.TestCase):
    def test_all_build_scripts_pin_newline(self) -> None:
        res = subprocess.run(
            [sys.executable, "-X", "utf8", str(CHECKER)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res.returncode, 0, f"Unpinned write_text found:\n{res.stdout}\n{res.stderr}")
        data = json.loads(res.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["findings"], [])

    def test_planted_defect_fails_closed(self) -> None:
        res = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(CHECKER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(res.returncode, 0, "Planted defect must fail closed")
        data = json.loads(res.stdout)
        self.assertEqual(data["status"], "FAIL")
        self.assertEqual(len(data["findings"]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
