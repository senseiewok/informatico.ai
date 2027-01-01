"""ES.25 (`humid-air-cools-wet-cloth`): verifier, negative controls, tamper detection, and Python-vs-JS parity."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "essays" / "humid-air-cools-wet-cloth"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(SKILL))

from folios.essays.e25_humid_air_cools_wet_cloth import (  # noqa: E402
    dew_point,
    es_ice_hpa,
    es_water_hpa,
    wet_bulb,
    wet_bulb_ice,
    wet_bulb_stull,
)
from verify_essay_wet_bulb import run_verification  # noqa: E402


class ES25VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_and_fails_closed_on_stull_defect(self) -> None:
        out = run_verification()
        self.assertEqual(out["status"], "PASS")
        self.assertEqual(out["code"], "ES.25")
        self.assertGreaterEqual(out["lean_theorems"], 12)
        with self.assertRaisesRegex(AssertionError, "exceeded air temperature"):
            run_verification(planted_defect=True)
        bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(SKILL / "verify_essay_wet_bulb.py"), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)

    def test_tampered_prose_or_table_number_is_caught(self) -> None:
        import verify_essay_wet_bulb as v

        def swap(node, old, new):
            if isinstance(node, str):
                return node.replace(old, new)
            if isinstance(node, dict):
                return {k: swap(x, old, new) for k, x in node.items()}
            if isinstance(node, (list, tuple)):
                return type(node)(swap(x, old, new) for x in node)
            return node

        essay = v.ESSAY
        try:
            for old, new in (
                ("0.023", "0.230"),
                ("0.070", "0.700"),
                ("1.10", "2.10"),
                ("90.7", "80.7"),
                ("-12.11", "-11.12"),
                ("13.34", "14.34"),
            ):
                v.ESSAY = swap(essay, old, new)
                self.assertNotEqual(v.ESSAY, essay, old)
                with self.assertRaises(AssertionError, msg=old):
                    run_verification()
        finally:
            v.ESSAY = essay

    def test_invalid_inputs_raise_value_error(self) -> None:
        for t_c, rh, p_hpa in (
            (-60.0, 50.0, 1013.25),
            (70.0, 50.0, 1013.25),
            (20.0, -1.0, 1013.25),
            (20.0, 101.0, 1013.25),
            (20.0, 50.0, 400.0),
            (float("nan"), 50.0, 1013.25),
        ):
            for fn in (wet_bulb, wet_bulb_ice, wet_bulb_stull):
                with self.assertRaises(ValueError):
                    fn(t_c, rh, p_hpa)

    def test_ice_bulb_exceeds_air_temperature_above_ice_saturation(self) -> None:
        rh_ice = 100.0 * es_ice_hpa(-10.0) / es_water_hpa(-10.0)
        self.assertAlmostEqual(rh_ice, 90.7, places=1)
        self.assertAlmostEqual(wet_bulb_ice(-10.0, 100.0, 1013.25), -9.67, places=2)
        self.assertAlmostEqual(wet_bulb(-10.0, 100.0, 1013.25), -10.0, places=5)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_browser_modules_match_python_solver(self) -> None:
        cases = [
            (-20.0, 5.0, 1013.25),
            (-10.0, 14.0, 1013.25),
            (-10.0, 46.0, 1013.25),
            (-10.0, 100.0, 1013.25),
            (-5.0, 20.0, 830.0),
            (2.2, 12.0, 829.6),
            (25.0, 30.0, 774.3),
            (35.0, 95.0, 1013.25),
            (45.0, 99.0, 1013.25),
        ]
        play = (ROOT / "src" / "modules" / "playgrounds-essays.mjs").as_uri()
        lab = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        code = (
            f"const p = await import({json.dumps(play)}); const m = await import({json.dumps(lab)});"
            f"console.log(JSON.stringify({json.dumps(cases)}.map(([t, rh, pr]) => ["
            "p.wetBulbLiquid(t, rh, pr), p.wetBulbIce(t, rh, pr), p.wetBulbStull(t, rh),"
            "m.wetBulbLab(t, rh, pr, false), m.wetBulbLab(t, rh, pr, true), m.wetBulbStullLab(t, rh), m.dewPointLab(t, rh)"
            "])));"
        )
        res = subprocess.run(
            ["node", "--input-type=module", "-e", code],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        for (t_c, rh, p_hpa), got in zip(cases, json.loads(res.stdout), strict=True):
            want = (
                wet_bulb(t_c, rh, p_hpa),
                wet_bulb_ice(t_c, rh, p_hpa),
                wet_bulb_stull(t_c, rh, p_hpa),
                wet_bulb(t_c, rh, p_hpa),
                wet_bulb_ice(t_c, rh, p_hpa),
                wet_bulb_stull(t_c, rh, p_hpa),
                dew_point(t_c, rh),
            )
            for actual, expected in zip(got, want, strict=True):
                self.assertAlmostEqual(actual, expected, places=5)


if __name__ == "__main__":
    unittest.main()
