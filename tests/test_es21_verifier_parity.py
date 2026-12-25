"""ES.21 (`satellite-that-never-set`): verifier, negative control, and agreement between the Python and browser formulas."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "essays" / "satellite-that-never-set"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(SKILL))

from folios.essays.e21_satellite_that_never_set import day_above_horizon, elevation, elevation_package, goddard_sky  # noqa: E402
from verify_essay_satellite import run_verification  # noqa: E402


class ES21VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_and_fails_on_the_package_formula(self) -> None:
        self.assertEqual(run_verification()["status"], "PASS")
        with self.assertRaisesRegex(AssertionError, "the sign is lost"):
            run_verification(planted_defect=True)
        bad = subprocess.run([sys.executable, "-O", "-X", "utf8", str(SKILL / "verify_essay_satellite.py"), "--planted-defect"],
                             capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)

    def test_a_wrong_number_in_the_text_is_caught(self) -> None:
        import verify_essay_satellite as v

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
            for old, new in (("65 of 1441", "56 of 1441"), ("863 times out of 864", "864 times out of 863"), ("December 10, 2026, and", "December 11, 2026, and"),
                             ("It said 90", "It said 45"), ("Average of 48", "Average of 24"),
                             ("more than 10 degrees up", "more than 5 degrees up"), ("a minute or two", "an hour or two"), ("sin una sola", "casi sin")):
                v.ESSAY = swap(essay, old, new)
                self.assertNotEqual(v.ESSAY, essay, old)
                with self.assertRaises(AssertionError, msg=old):
                    run_verification()
        finally:
            v.ESSAY = essay

    def test_bad_inputs_are_refused(self) -> None:
        for d, g in ((6371, 10), (26571, -1), (26571, 181), (float("nan"), 10), (26571, float("nan"))):
            for fn in (elevation, elevation_package):
                with self.assertRaises(ValueError):
                    fn(d, g)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_browser_modules_give_the_same_numbers(self) -> None:
        cases = [(d, g) for d in (6791, 26571, 405000) for g in (0, 15, 80, 125, 180)]
        play = (ROOT / "src" / "modules" / "playgrounds-essays.mjs").as_uri()
        lab = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        sky = goddard_sky()
        text = "|".join(",".join(map(str, half)) for half in sky)
        code = (f"const p = await import({json.dumps(play)}); const m = await import({json.dumps(lab)});"
                f"console.log(JSON.stringify([{json.dumps(cases)}.map(([d, g]) => ["
                f"p.satelliteHeight(6371 / d, g, false), p.satelliteHeight(6371 / d, g, true)]), m.readSky({json.dumps(text)}).map((h) => h.flat())]));")
        res = subprocess.run(["node", "--input-type=module", "-e", code], capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        got, read = json.loads(res.stdout)
        for (d, g), (right, old) in zip(cases, got, strict=True):
            self.assertAlmostEqual(right, elevation(d, g), places=6)
            self.assertAlmostEqual(old, elevation_package(d, g), places=6)
        self.assertEqual(read, sky)

    def test_day_bars_add_up_to_the_table(self) -> None:
        self.assertEqual([(sum(nasa), sum(package)) for nasa, package in day_above_horizon()], [(65, 1441), (93, 1441), (599, 1441), (748, 1441)])
        for lang in ("", "es-mx/"):
            page = (ROOT / "src" / lang / "essays" / "satellite-that-never-set" / "index.html").read_text(encoding="utf-8")
            figure = page.split('class="tp-day-svg"')[1].split("</svg>")[0]
            widths = {c: [float(w) for w in re.findall(rf'width="([\d.]+)" height="17" fill="var\(--tp-{c}\)"', figure)] for c in ("verdigris", "minium")}
            self.assertAlmostEqual(sum(widths["verdigris"]), 480 * (65 + 93 + 599 + 748) / 1441, delta=2)
            self.assertEqual(widths["minium"], [480.0] * 4)

    def test_playground_choices_use_the_key_the_host_reads(self) -> None:
        # The host reads `id` from each option; `value` left the two orbit buttons broken.
        for path in sorted((ROOT / "src" / "modules").glob("playgrounds-*.mjs")):
            text = path.read_text(encoding="utf-8")
            for options in re.findall(r"options: \[.*?\]", text, flags=re.S):
                self.assertNotRegex(options, r"\{\s*value:\s*[\"']", path.name)


if __name__ == "__main__":
    unittest.main()
