"""Every Python file a page offers must do what the page says: run alone, in an empty folder, and end with a clear answer."""
from __future__ import annotations

import html
import importlib.util
import os
import re
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import measure_checkers as M  # noqa: E402
import standalone_checkers as S  # noqa: E402

BUNDLED = {Path(rel).name for rel in S.CHECKERS}


def _load(path: Path):
    spec = importlib.util.spec_from_file_location(f"reproduce_{path.parent.name.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class StandaloneCheckers(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.offers = M.offers()

    def test_every_checker_is_offered(self) -> None:
        names = {o["name"] for o in self.offers.values()}
        self.assertLessEqual(BUNDLED, names)
        on_disk = {p.name for p in (ROOT / "skills").glob("*/*/verify_*.py") if p.parts[-3] in ("architecture", "engineering", "math", "physics", "essays", "toolchain")}
        self.assertLessEqual(on_disk, names, "a page offers no download for these; add them to tools/standalone_checkers_data.py")

    def test_each_download_runs_alone_and_fails_when_a_defect_is_planted(self) -> None:
        jobs = [(k, []) for k in self.offers] + [(k, ["--planted-defect"]) for k, o in self.offers.items() if o["name"] in BUNDLED]
        with ThreadPoolExecutor(max(2, (os.cpu_count() or 4) // 3)) as pool:
            results = list(pool.map(lambda j: M.run_alone(self.offers[j[0]], j[1], no_lean=True), jobs))
        for (key, extra), got in zip(jobs, results):
            with self.subTest(key, planted=bool(extra)):
                self.assertEqual(got["code"], 1 if extra else 0, got["reason"] or got["out"][-400:])
                self.assertEqual(got["left_behind"], [], "it leaves files in the reader's folder")
                last = (got["out"].splitlines() or [""])[-1]
                if self.offers[key]["name"] in BUNDLED:
                    self.assertTrue(last.startswith("FAIL, as it should" if extra else "PASS: "), last)
                    self.assertNotIn("Traceback", got["out"])
                    if not extra:
                        self.assertGreater(len(re.findall(r"^same +expected ", got["out"], re.M)), 0)

    def test_published_copies_match_their_source(self) -> None:
        want = S.outputs()
        have = {p.name: p.read_text(encoding="utf-8") for p in S.OUT_DIR.iterdir()}
        self.assertEqual(set(want), set(have))
        stale = [name for name in want if want[name] != have[name]]
        self.assertEqual(stale, [], "run python -X utf8 tools/standalone_checkers.py")

    def test_expected_values_are_the_ones_the_article_prints(self) -> None:
        sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
        for rel, spec in S.CHECKERS.items():
            self.assertTrue(spec["expected"], rel)
            for lang, page_path in (
                ("en", ROOT / "src" / spec["page"] / "index.html"),
                ("es-mx", ROOT / "src" / "es-mx" / spec["page"] / "index.html"),
            ):
                page = html.unescape(page_path.read_text(encoding="utf-8"))
                page = re.sub(r"<(script|pre|nav)\b.*?</\1>", " ", page, flags=re.S).replace("\u2212", "-")
                for label, value, *_ in spec["expected"]:
                    m_sci = re.fullmatch(r"([0-9.]+)e([+-])0*(\d+)", value)
                    if m_sci:
                        mant, sign, exp = m_sci.groups()
                        sign_pat = r"(?:\u207b|-)" if sign == "-" else ""
                        pat = (
                            rf"(?<![\d.,])(?:{re.escape(value)}|"
                            rf"{re.escape(mant)} × 10{sign_pat}{re.escape(exp.translate(sup))})"
                            rf"(?![⁰¹²³⁴⁵⁶⁷⁸⁹\d]|[.,]\d)"
                        )
                    else:
                        pat = rf"(?<![\d.,]){re.escape(value)}(?![\d]|[.,]\d)"
                    with self.subTest(rel, lang=lang, value=label):
                        self.assertRegex(page, pat)

    def test_a_wrong_number_is_reported(self) -> None:
        offer = dict(next(o for o in self.offers.values() if o["name"] == "verify_a13_isler_buckling.py"))
        self.assertEqual(offer["text"].count("'282.9'"), 1)
        offer["text"] = offer["text"].replace("'282.9'", "'283.9'")
        got = M.run_alone(offer)
        self.assertEqual(got["code"], 1)
        self.assertIn("DIFFERENT", got["out"])
        self.assertTrue(got["out"].splitlines()[-1].startswith("FAIL: 3 of 4"), got["out"][-200:])

    def test_short_reproductions_agree_with_the_verified_functions(self) -> None:
        from folios.essays import e20_bigger_cooler_cools_less as e20
        from folios.essays import e21_satellite_that_never_set as e21
        from folios.essays import e22_air_pressure_rises_as_you_climb as e22

        essays = ROOT / "skills" / "essays"
        cooler, satellite, air = (_load(essays / slug / "reproduce.py") for slug in (e20.SLUG, e21.SLUG, e22.SLUG))
        for size in (0.5, 2, 4, 6, 8):
            self.assertAlmostEqual(cooler.package(size, 0.2), e20.effectiveness(e20.xi_package(size, 0.2), 0.2), places=12)
            self.assertAlmostEqual(cooler.corrected(size, 0.2), e20.effectiveness(e20.xi_corrected(size, 0.2), 0.2), places=12)
            self.assertAlmostEqual(cooler.solved(size, 0.2), e20.solve_rows(size, 0.2), places=12)
        for gap in range(0, 181, 5):
            self.assertAlmostEqual(satellite.package(26571, gap), e21.elevation_package(26571, gap), places=9)
            self.assertAlmostEqual(satellite.corrected(26571, gap), e21.elevation(26571, gap), places=9)
        rows = e22.barometers()
        self.assertEqual([(r[1], r[2]) for r in air.ARTICLE], [(float(r["height_m"]), float(r["air_temperature_c"])) for r in rows])
        for _, height, celsius, *_ in air.ARTICLE:
            self.assertAlmostEqual(air.package(height, celsius), e22.pressure_package(height, celsius), places=9)
            self.assertAlmostEqual(air.corrected(height, celsius), e22.pressure(height, celsius), places=9)


if __name__ == "__main__":
    unittest.main()
