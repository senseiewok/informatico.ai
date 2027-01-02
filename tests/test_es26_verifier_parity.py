"""ES.26 (`stronger-wind-feels-warmer`): verifier, negative controls, tamper detection, and Python-vs-JS parity."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "essays" / "stronger-wind-feels-warmer"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(SKILL))

from folios.essays.e26_stronger_wind_feels_warmer import (  # noqa: E402
    siple_cooling_factor,
    skin_temp_cylinder,
    wcet_cylinder,
    wcet_cylinder_limit,
    wcet_nws_clamped,
    wcet_nws_raw,
    wcet_siple,
)
from verify_essay_wind_chill import run_verification  # noqa: E402


class ES26VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_and_fails_closed_on_siple_defect(self) -> None:
        out = run_verification()
        self.assertEqual(out["status"], "PASS")
        self.assertEqual(out["code"], "ES.26")
        self.assertGreaterEqual(out["lean_theorems"], 13)
        with self.assertRaisesRegex(AssertionError, "calm identity violated"):
            run_verification(planted_defect=True)
        bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(SKILL / "verify_essay_wind_chill.py"), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)

    def test_tampered_prose_or_table_number_is_caught(self) -> None:
        import verify_essay_wind_chill as v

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
                ("42.65", "41.65"),
                ("52.27", "51.27"),
                ("49.86", "48.86"),
                ("41.01", "40.01"),
                ("30.15", "29.15"),
                ("1.92", "2.92"),
            ):
                v.ESSAY = swap(essay, old, new)
                self.assertNotEqual(v.ESSAY, essay, old)
                with self.assertRaises(AssertionError, msg=old):
                    run_verification()
        finally:
            v.ESSAY = essay

    def test_invalid_inputs_raise_value_error(self) -> None:
        for t_c, w_ms in (
            (-70.0, 10.0),
            (45.0, 10.0),
            (-10.0, -1.0),
            (-10.0, 200.0),
            (float("nan"), 10.0),
            (-10.0, float("inf")),
        ):
            for fn in (skin_temp_cylinder, wcet_cylinder, wcet_siple, wcet_nws_raw, wcet_nws_clamped):
                with self.assertRaises(ValueError):
                    fn(t_c, w_ms)
        for bad_t in (-70.0, 45.0, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                wcet_cylinder_limit(bad_t)

    def test_siple_symmetry_and_reversal(self) -> None:
        self.assertAlmostEqual(siple_cooling_factor(9.0), siple_cooling_factor(49.0), places=9)
        self.assertAlmostEqual(siple_cooling_factor(0.0), siple_cooling_factor(100.0), places=9)
        self.assertGreater(wcet_siple(-20.0, 36.0), wcet_siple(-20.0, 25.0))
        self.assertLess(wcet_cylinder(-20.0, 36.0), wcet_cylinder(-20.0, 25.0))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_browser_modules_match_python_solver(self) -> None:
        cases = [
            (-60.0, 25.0),
            (-45.0, 0.0),
            (-28.0, 39.6),
            (-20.0, 0.0),
            (-20.0, 4.79 / 3.6),
            (-20.0, 4.80 / 3.6),
            (-20.0, 2.6),
            (-20.0, 9.0),
            (-20.0, 25.0),
            (-20.0, 36.0),
            (-20.0, 49.0),
            (-20.0, 100.0),
            (-20.0, 150.0),
            (-10.0, 15.0),
            (0.0, 10.0),
            (10.0, 20.0),
            (28.68, 20.0),
            (35.0, 25.0),
        ]
        play = (ROOT / "src" / "modules" / "playgrounds-essays.mjs").as_uri()
        lab = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        code = (
            f"const p = await import({json.dumps(play)}); const m = await import({json.dumps(lab)});"
            f"console.log(JSON.stringify({json.dumps(cases)}.map(([t, w]) => ["
            "p.wcetCylinder(t, w), p.wcetSiple(t, w), p.wcetNwsClamped(t, w), p.wcetNwsRaw(t, w),"
            "m.wcetCylinderLab(t, w), m.wcetSipleLab(t, w), m.wcetNwsLab(t, w, true), m.wcetNwsLab(t, w, false)"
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
        for (t_c, w_ms), got in zip(cases, json.loads(res.stdout), strict=True):
            want = (
                wcet_cylinder(t_c, w_ms),
                wcet_siple(t_c, w_ms),
                wcet_nws_clamped(t_c, w_ms),
                wcet_nws_raw(t_c, w_ms),
                wcet_cylinder(t_c, w_ms),
                wcet_siple(t_c, w_ms),
                wcet_nws_clamped(t_c, w_ms),
                wcet_nws_raw(t_c, w_ms),
            )
            for actual, expected in zip(got, want, strict=True):
                self.assertAlmostEqual(actual, expected, places=5)


if __name__ == "__main__":
    unittest.main()
