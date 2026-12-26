"""ES.22 (`air-pressure-rises-as-you-climb`): verifier, negative control, and agreement between the Python and browser formulas."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "essays" / "air-pressure-rises-as-you-climb"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(SKILL))

from folios.essays.e22_air_pressure_rises_as_you_climb import pressure, pressure_package  # noqa: E402
from verify_essay_pressure import run_verification  # noqa: E402


class ES22VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_and_fails_on_the_coded_line(self) -> None:
        self.assertEqual(run_verification()["status"], "PASS")
        with self.assertRaisesRegex(AssertionError, "Denver.*from the barometer"):
            run_verification(planted_defect=True)
        bad = subprocess.run([sys.executable, "-O", "-X", "utf8", str(SKILL / "verify_essay_pressure.py"), "--planted-defect"],
                             capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)

    def test_a_wrong_number_in_the_text_is_caught(self) -> None:
        import verify_essay_pressure as v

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
            for old, new in (("1380", "1308"), ("35%", "53%"), ("8.3 million", "3.8 million"), ("78 percent", "87 percent"), ("within 40 minutes", "within 4 minutes"),
                             ("110.9", "101.9"), ("by 49 percent", "by 94 percent"), ("2303 m", "2330 m")):
                v.ESSAY = swap(essay, old, new)
                self.assertNotEqual(v.ESSAY, essay, old)
                with self.assertRaises(AssertionError, msg=old):
                    run_verification()
        finally:
            v.ESSAY = essay

    def test_bad_inputs_are_refused(self) -> None:
        for h, c in ((9001, 10), (-501, 10), (float("nan"), 10), (100, float("nan"))):
            for fn in (pressure, pressure_package):
                with self.assertRaises(ValueError):
                    fn(h, c)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_browser_modules_give_the_same_numbers(self) -> None:
        cases = [(h, c) for h in (0, 9, 1000, 2240, 4400) for c in (-10, 0, 20, 35)]
        play = (ROOT / "src" / "modules" / "playgrounds-essays.mjs").as_uri()
        lab = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        code = (f"const p = await import({json.dumps(play)}); const m = await import({json.dumps(lab)});"
                f"console.log(JSON.stringify({json.dumps(cases)}.map(([h, c]) => "
                "[p.climbPressure(h, c, false), p.climbPressure(h, c, true), m.airPressure(h, c, false), m.airPressure(h, c, true)])));")
        res = subprocess.run(["node", "--input-type=module", "-e", code], capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        for (h, c), got in zip(cases, json.loads(res.stdout), strict=True):
            for value, want in zip(got, (pressure(h, c), pressure_package(h, c)) * 2, strict=True):
                self.assertAlmostEqual(value, want, places=6)

    def test_maps_the_page_can_ask_for_exist(self) -> None:
        maps = ROOT / "src" / "images" / "maps"
        names = {f"{p}-{m}{i}.png" for p in ("june", "mexico") for m in ("pm", "et") for i in (0, 1)} | {"grid.json"}
        self.assertEqual({f.name for f in maps.iterdir()}, names)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_swipe_map_href_allowlist_and_xss_rejection(self) -> None:
        lab = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        code = (
            f"const m = await import({json.dumps(lab)});"
            "console.log(JSON.stringify({"
            "en: m.buildSwipeMapImageHref('../../images/maps/june-pm0.png?v=cafa5d3c', 'june', 'pm', 0, 'cafa5d3c'),"
            "es: m.buildSwipeMapImageHref('../../../images/maps/june-pm0.png?v=00ab12cd', 'mexico', 'et', 1, '00ab12cd'),"
            "noVer: m.buildSwipeMapImageHref('../../images/maps/', 'june', 'et', 1, 'bad\"onload=alert(1)'),"
            "badBase: m.buildSwipeMapImageHref('javascript:alert(1)/', 'june', 'pm', 0, 'cafa5d3c'),"
            "badPlace: m.buildSwipeMapImageHref('../../images/maps/', '../etc/passwd', 'pm', 0, 'cafa5d3c'),"
            "badLayer: m.buildSwipeMapImageHref('../../images/maps/', 'june', 'pm<svg>', 0, 'cafa5d3c'),"
            "badIndex: m.buildSwipeMapImageHref('../../images/maps/', 'june', 'pm', 2, 'cafa5d3c'),"
            "badVer: m.sanitizeSwipeMapVersion('cafa5d3c\"><svg onload=alert(1)>'),"
            "leadZero: m.sanitizeSwipeMapVersion('0000cafe')"
            "}));"
        )
        res = subprocess.run(["node", "--input-type=module", "-e", code], capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        got = json.loads(res.stdout)
        self.assertEqual(got["en"], "../../images/maps/june-pm0.png?v=cafa5d3c")
        self.assertEqual(got["es"], "../../../images/maps/mexico-et1.png?v=00ab12cd")
        self.assertEqual(got["noVer"], "../../images/maps/june-et1.png")
        self.assertEqual(got["badBase"], "")
        self.assertEqual(got["badPlace"], "")
        self.assertEqual(got["badLayer"], "")
        self.assertEqual(got["badIndex"], "")
        self.assertEqual(got["badVer"], "")
        self.assertEqual(got["leadZero"], "0000cafe")


if __name__ == "__main__":
    unittest.main()
