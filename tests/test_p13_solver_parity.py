#!/usr/bin/env python3
"""Parity and verification tests for Folio P.13 (Neural Weather Surrogates & Conservation Drift)."""
from __future__ import annotations

import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
SKILLS_P13 = ROOT / "skills" / "physics" / "p13"

sys.path.insert(0, str(SKILLS_P13))
import check_p13_independent_rk4 as rk4_mod  # noqa: E402
import verify_p13_neural_weather_surrogate as cayley_mod  # noqa: E402


class P13SolverParityTests(unittest.TestCase):
    def test_method_a_passes_and_planted_defect_fails(self) -> None:
        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(SKILLS_P13 / "verify_p13_neural_weather_surrogate.py")],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        payload = json.loads(ok.stdout)
        self.assertEqual(payload["status"], "PASS")
        self.assertLess(payload["reference_10d_beta035"]["classical_rel_e_err"], 1e-12)
        self.assertLess(payload["reference_10d_beta035"]["classical_rel_z_err"], 1e-12)

        pd = subprocess.run(
            [sys.executable, "-X", "utf8", str(SKILLS_P13 / "verify_p13_neural_weather_surrogate.py"), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertNotEqual(pd.returncode, 0, "Planted defect must exit non-zero")
        self.assertIn("REJECTED_AS_EXPECTED", pd.stdout)

    def test_method_a_and_independent_method_b_agree_within_1e6(self) -> None:
        ref = cayley_mod.evaluate_p13_rollout(lead_days=10.0, beta_s=0.35)
        rk_proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(SKILLS_P13 / "check_p13_independent_rk4.py")],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(rk_proc.returncode, 0, rk_proc.stdout + rk_proc.stderr)
        rk = json.loads(rk_proc.stdout)
        self.assertEqual(rk["status"], "PASS")
        self.assertAlmostEqual(ref["classical_e_ratio"], rk["classical_e_ratio"], delta=1e-6)
        self.assertAlmostEqual(ref["classical_z_ratio"], rk["classical_z_ratio"], delta=1e-6)
        self.assertAlmostEqual(ref["surrogate_e_ratio"], rk["surrogate_e_ratio"], delta=1e-6)
        self.assertAlmostEqual(ref["surrogate_z_ratio"], rk["surrogate_z_ratio"], delta=1e-6)
        self.assertAlmostEqual(ref["eonly_z_ratio"], rk["eonly_z_ratio"], delta=1e-6)

    def test_energy_only_rescaling_trap_and_sign_flip_tail_blowup(self) -> None:
        ref = cayley_mod.evaluate_p13_rollout(lead_days=10.0, beta_s=0.35)
        self.assertAlmostEqual(ref["eonly_e_ratio"], 1.0, places=12)
        self.assertLess(ref["eonly_z_ratio"], 0.85)

        tail_ok = cayley_mod.evaluate_p13_rollout(lead_days=250.0, beta_s=0.35, sign_flip_defect=False)
        tail_bad = cayley_mod.evaluate_p13_rollout(lead_days=250.0, beta_s=0.35, sign_flip_defect=True)
        self.assertEqual(tail_ok["n_steps"], 1000)
        self.assertLess(tail_ok["surrogate_fine_z_ratio"], 1e-10)
        self.assertGreater(tail_bad["surrogate_fine_z_ratio"], 1e6)

    def test_solvers_js_matches_python_reference_constants_and_formulas(self) -> None:
        js = (SRC / "modules" / "solvers.mjs").read_text(encoding="utf-8")
        self.assertIn('if (slug === "p13")', js)
        self.assertIn("const uStar = 0.288;", js)
        self.assertIn("const bStar = 6.2208;", js)
        self.assertIn("const kD = 3.0;", js)
        self.assertIn("const g2 = 0.010 * betaS;", js)
        self.assertIn("const g4 = 0.00025 * betaS;", js)
        self.assertIn("const eps = 0.025 * betaS;", js)
        self.assertIn("const pb = 0.032 * betaS;", js)
        self.assertIn('p13-svg-bar-eonly', js)

    def test_built_bilingual_pages_and_discovery_artifacts_exist(self) -> None:
        for rel in (
            "src/physics/p13/index.html",
            "src/es-mx/physics/p13/index.html",
            "skills/physics/p13/SKILL.md",
            "skills/physics/p13/done.md",
            "skills/physics/p13/ledger.json",
            "skills/physics/p13/failures.jsonl",
        ):
            self.assertTrue((ROOT / rel).is_file(), f"Missing {rel}")
        en_html = (SRC / "physics" / "p13" / "index.html").read_text(encoding="utf-8")
        es_html = (SRC / "es-mx" / "physics" / "p13" / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-playground-slug="p13"', en_html)
        self.assertIn('data-playground-slug="p13"', es_html)
        self.assertIn("10.1126/science.adi2336", en_html)
        self.assertIn("10.1038/s41586-024-07744-y", en_html)
        self.assertIn("0.859", en_html)
        self.assertIn("0.833", es_html)


if __name__ == "__main__":
    unittest.main()
