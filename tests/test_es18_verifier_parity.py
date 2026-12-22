"""Deterministic parity, negative-control, and Lean 4 companion tests for ES.18 (`how-to-trust-this`)."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "skills" / "essays" / "how-to-trust-this"))

from folios.essays.e18_how_to_trust_this import (  # noqa: E402
    audit_lean_companion,
    evaluate_compartment_balance,
    evaluate_provenance_dag_gates,
    evaluate_renkin_vs_amsden,
    extract_pareto_frontier,
    pareto_dominates,
)
from verify_essay_how_to_trust_this import run_verification  # noqa: E402


class ES18VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect_and_python_O(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.18")
        self.assertGreaterEqual(int(report["lean_theorems"]), 9)
        with self.assertRaisesRegex(AssertionError, r"dropped_negation"):
            run_verification(planted_defect=True)

        ver_py = ROOT / "skills" / "essays" / "how-to-trust-this" / "verify_essay_how_to_trust_this.py"
        opt_bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(ver_py), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(opt_bad.returncode, 1, opt_bad.stdout + opt_bad.stderr)
        self.assertIn("dropped_negation", opt_bad.stdout)

    def test_kernels_and_lean_companion(self) -> None:
        bal = evaluate_compartment_balance([(100, 40, 35, 25)])
        self.assertEqual(bal["penetrated_fraction_exact"], "1/4")
        r = evaluate_renkin_vs_amsden(120, 110)
        self.assertEqual(r["renkin_ratio_exact"], "0/1")
        self.assertTrue(r["amsden_positive_above_cutoff"])
        self.assertEqual(extract_pareto_frontier([(5, 1), (4, 2), (3, 1)]), [(5, 1), (4, 2)])
        self.assertFalse(pareto_dominates((4, 2), (4, 2)))
        for d in ("untagged_mesh", "dropped_negation", "omitted_coda_item", "bovine_pka_leak"):
            self.assertFalse(evaluate_provenance_dag_gates(planted_defect=d)["composite_pass"])
        lean_res = audit_lean_companion()
        self.assertGreaterEqual(lean_res["theorems"], 9)


if __name__ == "__main__":
    unittest.main()
