"""Provenance, modeling-separation, and +/-25% sensitivity tests for ES.13 steric hydrogel sieve.

Verifies:
1. Every geometric input (`d_p_nm`, `xi_nm`, `r_f_nm`) carries an explicit provenance record
   with `provenance_tier` in `("empirical", "assumed")` and a non-empty `source_location`.
2. The Amsden (1999) obstruction exponential and the rigid-throat cutoff (`c_pore_nm > 0`) are
   separated explicitly in both the module return structure and the built EN + es-MX essay HTML.
3. The +/-25% sensitivity sweep over `xi_nm` and `r_f_nm` is computed live (verified via seeded
   perturbations against direct `evaluate_steric_hydrogel_sieve` recomputation).
4. Planted-defect positive control: `planted_defect=True` (which swaps `c_pore_nm > 0` for
   `d_over_d0 > 0.05`) diverges from the real rigid-throat path across the +/-25% sweep at
   `xi_nm = 55.0 nm`, proving the check can fail when the rigid cutoff is dropped.
"""
from __future__ import annotations

from pathlib import Path
import random
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays import e13_embedding_steric_sieve as e13  # noqa: E402

EN_HTML = ROOT / "src" / "essays" / "embedding-winding-steric-sieve" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "essays" / "embedding-winding-steric-sieve" / "index.html"


class E13StericSensitivityTests(unittest.TestCase):
    def test_parameter_provenance_records_are_complete(self) -> None:
        res = e13.evaluate_steric_hydrogel_sieve()
        params = res["parameters"]
        self.assertEqual(set(params.keys()), {"d_p_nm", "xi_nm", "r_f_nm"})
        for name, rec in params.items():
            self.assertIn(rec.get("provenance_tier"), ("empirical", "assumed"), f"{name} missing valid provenance_tier")
            self.assertIsInstance(rec.get("source_location"), str)
            self.assertTrue(rec["source_location"].strip(), f"{name} has empty source_location")
            self.assertEqual(rec.get("unit"), "nm")

        comps = res["model_components"]
        self.assertIn("10.1021/ma980922a", comps["obstruction_exponential"]["citation"])
        self.assertIn("10.1126/science.1223012", comps["periciliary_brush_context"]["citation"])
        self.assertNotIn("10.1021/ma980922a", comps["rigid_throat_cutoff"]["citation"])
        self.assertTrue(comps["rigid_throat_cutoff"]["active"])

    def test_sensitivity_sweep_is_computed_live_across_seeded_perturbations(self) -> None:
        rng = random.Random(20261220)
        for _ in range(5):
            xi0 = round(rng.uniform(45.0, 95.0), 3)
            rf0 = round(rng.uniform(2.0, 5.5), 3)
            dp0 = round(rng.uniform(55.0, 75.0), 3)
            sweep = e13.evaluate_steric_sensitivity_sweep(
                d_p_nm=dp0, xi_nm=xi0, r_f_nm=rf0, delta_frac=0.25, planted_defect=False
            )
            self.assertEqual(len(sweep["xi_sweep"]), 3)
            self.assertEqual(len(sweep["r_f_sweep"]), 3)
            self.assertEqual(len(sweep["grid"]), 9)
            for row in sweep["xi_sweep"]:
                direct = e13.evaluate_steric_hydrogel_sieve(
                    d_p_nm=dp0, xi_nm=row["xi_nm"], r_f_nm=rf0, planted_defect=False
                )
                self.assertAlmostEqual(row["c_pore_nm"], direct["c_pore_nm"], places=12)
                self.assertAlmostEqual(row["d_over_d0"], direct["d_over_d0"], places=12)
                self.assertEqual(row["rigid_pore_pass"], direct["rigid_pore_pass"])
            expected_flip = (xi0 * 0.75 <= dp0) and (xi0 * 1.25 > dp0)
            self.assertEqual(sweep["verdict_flips_on_xi"], expected_flip)

    def test_planted_defect_diverges_on_sensitivity_sweep_positive_control(self) -> None:
        # At xi = 55.0 nm, +/-25% spans [41.25, 68.75] nm which crosses d_p = 65.0 nm.
        real_sweep = e13.evaluate_steric_sensitivity_sweep(
            d_p_nm=65.0, xi_nm=55.0, r_f_nm=3.5, delta_frac=0.25, planted_defect=False
        )
        defect_sweep = e13.evaluate_steric_sensitivity_sweep(
            d_p_nm=65.0, xi_nm=55.0, r_f_nm=3.5, delta_frac=0.25, planted_defect=True
        )
        self.assertEqual(real_sweep["xi_verdicts"], [False, False, True])
        self.assertTrue(real_sweep["verdict_flips_on_xi"])
        self.assertEqual(defect_sweep["xi_verdicts"], [True, True, True])
        self.assertFalse(defect_sweep["verdict_flips_on_xi"])
        # Positive control: both paths MUST disagree on the sweep.
        self.assertNotEqual(
            real_sweep["xi_verdicts"],
            defect_sweep["xi_verdicts"],
            "Planted defect was not distinguished from the real rigid-throat sweep",
        )

    def test_built_pages_disclose_assumed_geometry_citation_split_and_sensitivity_band(self) -> None:
        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")

        self.assertIn("separate modeling choice", en_txt)
        self.assertIn("assumed geometry rather than measurements", en_txt)
        self.assertIn("±25%", en_txt)
        self.assertIn("52.0 nm and 86.7 nm", en_txt)

        self.assertIn("elección de modelo aparte", es_txt)
        self.assertIn("geometría supuesta", es_txt)
        self.assertIn("±25%", es_txt)
        self.assertIn("52.0 nm y 86.7 nm", es_txt)


if __name__ == "__main__":
    unittest.main()
