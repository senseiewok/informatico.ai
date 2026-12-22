"""Folio P.08: thin-film numbers follow from the stated law, the browser solver
handles theta_i = 0 deg cleanly without falsy fallback and syncs Plate P.08-A,
and the built EN and es-MX pages satisfy 5-Pace clarity, American English, and
Mexico City tu-form parity."""
from __future__ import annotations

import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.folios.physics import p08  # noqa: E402

N_FILM = 2.45
ORDER = 2.0


def thin_film_peak_nm(d_nm: float, theta_deg: float = 0.0) -> float:
    sin_t = math.sin(math.radians(theta_deg))
    return (2.0 * d_nm * math.sqrt(N_FILM * N_FILM - sin_t * sin_t)) / ORDER


class P08NumbersAndSolver(unittest.TestCase):
    def test_stated_wavelengths_and_shifts_follow_from_law(self):
        lam0 = thin_film_peak_nm(240.0, 0.0)
        shift_28 = thin_film_peak_nm(240.0, 28.0) - lam0
        shift_65 = thin_film_peak_nm(240.0, 65.0) - lam0
        self.assertAlmostEqual(lam0, 588.0, delta=0.05)
        self.assertAlmostEqual(shift_28, -10.9, delta=0.05)
        self.assertAlmostEqual(shift_65, -41.7, delta=0.1)
        self.assertAlmostEqual(thin_film_peak_nm(160.0, 0.0), 392.0, delta=0.05)
        self.assertAlmostEqual(thin_film_peak_nm(310.0, 0.0), 759.5, delta=0.05)
        self.assertAlmostEqual(thin_film_peak_nm(255.0, 0.0) - lam0, 36.75, delta=0.05)

        values = {r["label"]: r["value"] for r in p08.FOLIO["readouts"]}
        self.assertEqual(values["Constructive Peak Wavelength"], "λ_peak = 588 nm at 0° (m = 2)")
        self.assertEqual(values["Angular Color-Flop Blue Shift"], "Δλ = −10.9 nm (at θ_i = 28°)")
        self.assertIn("fixed illustrative value", values["Fresnel–Cook Specular Gain"])

    def test_browser_solver_zero_angle_and_svg_sync(self):
        js = (ROOT / "src" / "modules" / "solvers.mjs").read_text(encoding="utf-8")
        phys_block = js[js.index("// 6. Physics Solvers"):]
        phys_block = phys_block[: phys_block.index("// 7. Engineering")]
        self.assertNotIn("parseFloat(physAtpInput.value) ||", phys_block)
        self.assertNotIn("parseFloat(physVmInput.value) ||", phys_block)
        self.assertIn("Number.isFinite(raw0)", phys_block)
        self.assertIn("Number.isFinite(raw1)", phys_block)

        p08_block = phys_block[phys_block.index('if (slug === "p08")'):]
        p08_block = p08_block[: p08_block.index('if (slug === "p09")')]
        self.assertIn('Math.abs(dLam) < 0.05 ? "0.0"', p08_block)
        self.assertIn("tp-p08-lambda-text", p08_block)
        self.assertIn("tp-p08-ray-in", p08_block)
        self.assertIn("tp-p08-ray-ref1", p08_block)
        self.assertIn("tp-p08-ray-ref2", p08_block)
        self.assertNotIn(".innerHTML", p08_block)
        self.assertNotIn(".style.", p08_block)
        self.assertIn('initPhysSlug === "p08"', phys_block)


class P08VoiceAndParity(unittest.TestCase):
    def test_no_cosmetic_redate(self):
        self.assertEqual(p08.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(p08.FOLIO["date_redated"], "2026-11-14")

    def test_deck_has_no_math_symbols_and_opening_is_in_range(self):
        self.assertNotIn("λ", p08.FOLIO["subtitle"])
        self.assertNotIn("λ", p08.ES_TRANSLATION["subtitle_es"])
        words = re.findall(r"[A-Za-z]+(?:[-'][A-Za-z]+)*", p08.LONGFORM_DATA["act1_dropcap"])
        self.assertGreaterEqual(len(words), 130)
        self.assertLessEqual(len(words), 165)

    def test_analogy_boundary_and_american_spelling(self):
        self.assertIn("The analogy stops at", p08.LONGFORM_DATA["act2_analogy"])
        self.assertIn("La analogía termina en", p08.ES_TRANSLATION["act2_analogy_es"])
        self.assertNotIn("colour", p08.FOLIO["revisions"][0]["summary"])
        # Preserve Young's 1802 historical title verbatim.
        self.assertIn("On the theory of light and colours", " ".join(p08.LONGFORM_DATA["sources"]))

    def test_built_pages_and_es_mx_tu_form(self):
        en = (ROOT / "src" / "physics" / "p08" / "index.html").read_text(encoding="utf-8")
        es = (ROOT / "src" / "es-mx" / "physics" / "p08" / "index.html").read_text(encoding="utf-8")
        self.assertIn("the color descriptions match the computed wavelengths", en)
        self.assertNotIn("the colour descriptions", en)
        self.assertIn("The analogy stops at", en)
        self.assertIn("La analogía termina en", es)
        self.assertNotIn("Camine alrededor", es)
        self.assertNotIn("Cuando observa la superficie", es)
        self.assertNotIn("guardabarros", es)
        self.assertNotIn("mágicamente", es)
        self.assertIn("Camina alrededor", es)
        self.assertIn("salpicadera", es)
        self.assertIn("Cuando observas la superficie", p08.ES_TRANSLATION["act2_plain_primer_es"])
        self.assertNotIn("Cuando observa la superficie", p08.ES_TRANSLATION["act2_plain_primer_es"])


if __name__ == "__main__":
    unittest.main()
