"""Folio P.09: the numbers the page prints follow from its formulas, fixed and
assumed readouts say so, and the not-a-device-design boundary appears in Act I,
the Spanish summary and the skill rules."""
from __future__ import annotations

import json
import math
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.folios.physics import p09  # noqa: E402

EPS0 = 8.8541878128e-12
RHO_WATER = 1000.0
GAMMA_WATER = 0.072
D_REF_UM = 2.42
BOUNDARY_EN = "not a device design or medical advice"
BOUNDARY_ES = "no es un diseño de dispositivo ni consejo médico"


def legendre_half(x: float) -> float:
    """P_{1/2}(x) via its hypergeometric series 2F1(-1/2, 3/2; 1; (1 - x) / 2)."""
    z = (1.0 - x) / 2.0
    if not 0.0 <= z < 1.0:
        raise ValueError(f"argument outside series range: {x}")
    term, total, n = 1.0, 1.0, 0
    while abs(term) > 1e-16 and n < 20000:
        term *= (-0.5 + n) * (1.5 + n) / ((1.0 + n) ** 2) * z
        total += term
        n += 1
    return total


def taylor_theta0_deg() -> float:
    lo, hi = 120.0, 140.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if legendre_half(math.cos(math.radians(lo))) * legendre_half(math.cos(math.radians(mid))) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def ganan_calvo_um(q_ul_min: float, k: float) -> float:
    q = q_ul_min * 1e-9 / 60.0
    return (RHO_WATER * EPS0 * q ** 3 / (GAMMA_WATER * k)) ** (1 / 6) * 1e6


def page_drop_um(q_ul_min: float, k: float) -> float:
    return D_REF_UM * (q_ul_min / 1.20) ** 0.5 * (0.45 / max(0.04, k)) ** (1 / 6)


class P09Numbers(unittest.TestCase):
    def test_taylor_angle(self):
        theta0 = taylor_theta0_deg()
        self.assertAlmostEqual(theta0, 130.7099, delta=0.0005)
        self.assertAlmostEqual(180.0 - theta0, 49.29, delta=0.005)
        values = {r["label"]: r["value"] for r in p09.FOLIO["readouts"]}
        self.assertEqual(values["Taylor Half-Angle (θ_T)"], f"{180.0 - theta0:.2f}° (P_{{1/2}} Zero)")
        self.assertIn("130.7099°", p09.LONGFORM_DATA["act1_body"])

    def test_fixed_and_assumed_readouts_are_labelled(self):
        values = {r["label"]: r["value"] for r in p09.FOLIO["readouts"]}
        self.assertEqual(values["Monodisperse Droplet (d_drop)"], "2.42 μm (fixed reference, in 1.5–3.5 μm window)")
        self.assertEqual(values["Rayleigh Charge Ratio (q/q_R)"], "0.68 (assumed, not computed)")
        self.assertIn("(fixed reference)", p09.FOLIO["colophon"]["benchmarks"])
        self.assertIn("(assumed)", p09.FOLIO["colophon"]["benchmarks"])

    def test_scaling_law_value_stated(self):
        d = ganan_calvo_um(1.20, 0.45)
        self.assertAlmostEqual(d, 0.36, delta=0.005)
        self.assertIn(f"about {d:.2f} μm", p09.LONGFORM_DATA["act2_intuition"])
        self.assertIn(f"{d:.2f} um", p09.FOLIO["skill"]["rules"][1])
        self.assertIn(f"unos {d:.2f} micrómetros", p09.ES_TRANSLATION["deep_es"])

    def test_walkthrough_numbers(self):
        walk = " ".join(p09.LONGFORM_DATA["walkthrough"])
        for q, k in ((0.2, 0.45), (5.0, 0.45), (1.2, 0.05), (1.2, 1.5)):
            self.assertIn(f"{page_drop_um(q, k):.2f} μm", walk)
        # Window 1.5–3.5 μm at K = 0.45 S/m on the 0.1 μL/min slider grid: 0.5 to 2.5.
        inside = [round(0.2 + 0.1 * i, 1) for i in range(49) if 1.5 <= page_drop_um(0.2 + 0.1 * i, 0.45) <= 3.5]
        self.assertEqual((inside[0], inside[-1]), (0.5, 2.5))
        self.assertIn("from 0.5 to 2.5 μL/min", walk)

    def test_series_rejects_out_of_range(self):
        with self.assertRaisesRegex(ValueError, "outside series range"):
            legendre_half(-1.0)

    def test_browser_solver_constants(self):
        js = (ROOT / "src" / "modules" / "solvers.mjs").read_text(encoding="utf-8")
        block = js[js.index('if (slug === "p09")'):]
        block = block[: block.index('if (slug === "p10")')]
        self.assertIn("const dDrop = 2.42 * Math.pow(qFlow / 1.20, 0.5) * Math.pow(0.45 / Math.max(0.04, kCond), 1 / 6);", block)
        self.assertIn("const qRatio = 0.68;", block)
        self.assertIn("const inWindow = dDrop >= 1.5 && dDrop <= 3.5;", block)
        self.assertIn("assumed, not computed", block)
        for token in ("49.29° (P_{1/2} Zero)", '"fixed reference, "', '"INSIDE MODEL WINDOW"'):
            self.assertIn(token, block)
        values = {r["label"]: r["value"] for r in p09.FOLIO["readouts"]}
        self.assertEqual(values["Droplet-Size Window Verdict"], "INSIDE MODEL WINDOW")
        for token in (
            "isEs",
            "DENTRO DE LA VENTANA DEL MODELO",
            "tp-p09-op-dot",
            "tp-p09-svg-cone-text",
            "tp-p09-rayleigh-text",
        ):
            self.assertIn(token, block)

    def test_standalone_verifier_passes_and_rejects_planted_defect(self):
        script = ROOT / "skills" / "physics" / "p09" / "verify_p09_taylor_cone.py"
        self.assertTrue(script.is_file(), f"missing verifier: {script}")
        ok = subprocess.run([sys.executable, "-X", "utf8", str(script)], capture_output=True, text=True, check=False)
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        data = json.loads(ok.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertAlmostEqual(data["taylor_theta0_deg"], 130.709911, delta=1e-4)
        self.assertAlmostEqual(data["taylor_theta0_elliptic_deg"], 130.709911, delta=1e-4)
        self.assertAlmostEqual(data["bare_ganan_calvo_water_um"], 0.360260, delta=1e-4)
        bad = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--planted-defect"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(bad.returncode, 0)
        self.assertEqual(json.loads(bad.stdout)["status"], "FAIL")


class P09Grounding(unittest.TestCase):
    def test_source_boundary(self):
        self.assertIn(BOUNDARY_EN, p09.LONGFORM_DATA["act1_body"])
        self.assertIn(BOUNDARY_ES, p09.ES_TRANSLATION["plain_es"])
        self.assertIn("not a device design", p09.FOLIO["skill"]["rules"][0])

    def test_built_pages_and_skill(self):
        en = (ROOT / "src" / "physics" / "p09" / "index.html").read_text(encoding="utf-8")
        es = (ROOT / "src" / "es-mx" / "physics" / "p09" / "index.html").read_text(encoding="utf-8")
        skill = (ROOT / "skills" / "physics" / "p09" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn(BOUNDARY_EN, en)
        self.assertIn(BOUNDARY_ES, es)
        self.assertIn("not a device design", skill)
        for text in (en, es, skill):
            # Citations unrelated to electrospray and the unsourced device claims stay out.
            self.assertNotRegex(text, r"acscatal\.0c04525|qss_a_00146|NGI\) verified|USP <1601>|palladium")

    def test_sources_carry_verified_dois(self):
        joined = " ".join(p09.LONGFORM_DATA["sources"])
        for doi in ("10.1098/rspa.1964.0151", "10.1080/14786448208628425",
                    "10.1103/PhysRevLett.79.217", "10.1126/science.2675315"):
            self.assertIn(doi, joined)
        self.assertEqual(len(re.findall(r"DOI: 10\.", joined)), 4)


if __name__ == "__main__":
    unittest.main()
