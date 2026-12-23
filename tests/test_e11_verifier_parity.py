#!/usr/bin/env python3
"""Parity and fail-closed planted-defect tests for Folio E.11 verifier (T-0983)."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "skills" / "engineering" / "e11" / "verify_e11_numbers.py"


class E11VerifierParityTests(unittest.TestCase):
    def test_e11_verifier_passes_clean_and_computes_exact_fractions(self) -> None:
        res = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res.returncode, 0, f"E.11 verifier failed:\n{res.stdout}\n{res.stderr}")
        data = json.loads(res.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["reference"]["variance_matches"]["ratio_1d_sq"], "1/12")
        self.assertEqual(data["reference"]["variance_matches"]["ratio_2d_sq"], "3/40")
        self.assertEqual(data["reference"]["pde_length_mm_1dp"], "13.0")
        self.assertEqual(data["reference"]["thin_ring_gain_2dp"], "199.86")
        self.assertEqual(len(data["checked_files"]), 5)

    def test_e11_verifier_fails_closed_under_planted_defect_and_python_O(self) -> None:
        res = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(res.returncode, 0, "Planted defect in E.11 verifier must exit non-zero")
        data = json.loads(res.stdout)
        self.assertEqual(data["status"], "FAIL")
        self.assertTrue(data["errors"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
