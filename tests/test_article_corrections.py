"""Mistakes a review found once: the GPS sum, the status of offered fixes, table headers on phones, and E.18 labels in Spanish."""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))

from timegravity_kernel import gps_terms  # noqa: E402


def page(path: str) -> str:
    return (SRC / path / "index.html").read_text(encoding="utf-8")


class ArticleCorrectionTests(unittest.TestCase):
    def test_gps_sums_on_the_page_add_up_and_match_the_kernel(self) -> None:
        net = gps_terms()["net_us"]
        for lang in ("", "es-mx/"):
            html = page(lang + "timegravity/t02")
            sums = re.findall(r"\+(45\.\d+)(?: µs/d[ayí]+)?(?: \([^)]*\))? − (7\.\d+)(?: µs/d[ayí]+)?(?: \([^)]*\))? = \+(38\.\d+)", html)
            self.assertTrue(sums)
            for a, b, c in sums:
                places = len(c.split(".")[1])
                self.assertEqual(f"{float(a) - float(b):.{places}f}", c)
                self.assertEqual(f"{net:.{places}f}", c)

    def test_essays_with_offered_fixes_say_nobody_reviewed_them(self) -> None:
        for slug, en, es in (
            ("bigger-cooler-cools-less", "No fix has been reviewed yet", "ninguna se ha revisado todavía"),
            ("satellite-that-never-set", "nobody on the project had reviewed it", "nadie del proyecto la había revisado"),
            ("air-pressure-rises-as-you-climb", "nobody on the project had reviewed them", "nadie del proyecto los había revisado"),
        ):
            self.assertIn(en, page(f"essays/{slug}"))
            self.assertIn(es, page(f"es-mx/essays/{slug}"))

    def test_source_table_headers_stay_readable_by_screen_readers(self) -> None:
        css = (SRC / "informatico.css").read_text(encoding="utf-8")
        rule = re.search(r"table\.tp-essay-sources thead \{([^}]*)\}", css)
        self.assertIsNotNone(rule)
        self.assertNotIn("display: none", rule.group(1))

    def test_heat_pump_labels_are_spanish_on_the_spanish_page(self) -> None:
        labels = re.findall(r'class="tp-readout-k"[^>]*>([^<]*)<', page("es-mx/engineering/e18"))
        self.assertIn("Ahorro si se Arregla Primero", labels)
        self.assertNotIn("Savings If Fixed First", labels)


if __name__ == "__main__":
    unittest.main()
