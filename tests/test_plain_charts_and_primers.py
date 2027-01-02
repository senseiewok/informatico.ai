"""Plates that plot quantities stay free of decoration, and Spanish pages explain the sliders in plain words."""

from __future__ import annotations

import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path[:0] = [str(ROOT / "tools"), str(ROOT)]

import build_longform_folios as builder  # noqa: E402
from folios.toolchain import TOOLCHAIN_FOLIOS  # noqa: E402

PILLARS = ("engineering", "architecture", "physics", "math")
ES_HEADINGS = (
    "Cómo funcionan los dos deslizadores en palabras simples:",
    "Cómo funcionan los deslizadores y el defecto plantado en palabras simples:",
)


def essays(prefix: Path):
    for pillar in PILLARS:
        for page in sorted((prefix / pillar).glob("*/index.html")):
            # Special features (the car and Sagrada Familia pages) have their own builders and no template plate.
            if page.parent.name in builder.FOLIO_ES_TRANSLATIONS:
                yield page.parent.name, page.read_text(encoding="utf-8")


def text_of(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def shown_primer(page: str) -> str:
    """The paragraph under the Spanish slider heading, without the heading."""
    for para in re.findall(r"<p>(.*?)</p>", page, re.S):
        text = text_of(para)
        for heading in ES_HEADINGS:
            if text.startswith(heading):
                return text[len(heading):].strip()
    return ""


class PlainChartTests(unittest.TestCase):
    def test_every_plate_is_a_plain_chart_unless_listed_as_a_drawing(self) -> None:
        for prefix in (SRC, SRC / "es-mx"):
            seen = set()
            for slug, page in essays(prefix):
                seen.add(slug)
                stage = re.search(r'<svg class="tp-svg-stage"[^>]*>', page)
                self.assertIsNotNone(stage, slug)
                plain = 'data-plain-chart="1"' in stage.group(0)
                self.assertEqual(plain, slug not in builder.DRAWING_PLATES, slug)
            self.assertGreaterEqual(len(seen), 68)
            self.assertLessEqual(builder.DRAWING_PLATES, seen)

    def test_solver_hides_decoration_and_never_moves_curves_on_a_plain_chart(self) -> None:
        js = (SRC / "modules" / "solvers.mjs").read_text(encoding="utf-8")
        self.assertRegex(js, r"if \(!isTwoPanelCf && !isPlainChart\) \{\s*primaryDynamicCurves =")
        block = re.search(r"\n        if \(isPlainChart\) \{(.*?)\n        \}\r?\n", js, re.S)
        self.assertIsNotNone(block)
        for node in ("harmonicPath", "vectorGroup", "particleGroup", "beaconGroup", "hudGroup", "choreoGroup"):
            self.assertIn(node, block.group(1))
        self.assertIn('node.setAttribute("visibility", "hidden")', block.group(1))
        self.assertIn('"MODEL DIAGRAM"', block.group(1))
        self.assertIn("if (!isPlainChart) stepper.appendChild(knockoutBtn);", js)

    def test_no_plain_chart_page_asks_for_the_missing_counterfactual_button(self) -> None:
        for prefix in (SRC, SRC / "es-mx"):
            for slug, page in essays(prefix):
                if slug not in builder.DRAWING_PLATES:
                    self.assertNotIn("[⚡ Counterfactual]", page, slug)


class SpanishPrimerTests(unittest.TestCase):
    def test_spanish_essays_show_the_plain_slider_guide(self) -> None:
        for slug, page in essays(SRC / "es-mx"):
            with self.subTest(slug=slug):
                want = builder.FOLIO_ES_TRANSLATIONS[slug]["act2_plain_primer_es"]
                self.assertEqual(shown_primer(page)[:60], text_of(want)[:60])
                # The technical digest stays in the Spanish synopsis.
                if builder.FOLIO_ES_TRANSLATIONS[slug].get("deep_es"):
                    self.assertIn("Los números:" if slug == "e18" else "Umbral Crítico:", text_of(page))  # E.18 has its own labels

    def test_spanish_toolbox_pages_show_the_plain_slider_guide(self) -> None:
        for tool in TOOLCHAIN_FOLIOS:
            with self.subTest(slug=tool["slug"]):
                page = (SRC / "es-mx" / "toolchain" / tool["slug"] / "index.html").read_text(encoding="utf-8")
                self.assertEqual(shown_primer(page)[:60], text_of(tool["act2_plain_primer_es"])[:60])


if __name__ == "__main__":
    unittest.main()
