"""The building line drawing is opt-in, guarded, and its stroke survives the data-URI encoding."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))

from folios.build_shadow import BUILD_SHADOW_CSS, BUILD_SHADOW_PAGES, build_shadow_attr  # noqa: E402


class BuildShadowTests(unittest.TestCase):
    def _pages_with_attribute(self) -> set[str]:
        found = set()
        for html in SRC.rglob("index.html"):
            head = html.read_text(encoding="utf-8")[:60000]
            m = re.search(r"<body\b[^>]*>", head)
            if m and "data-build-shadow" in m.group(0):
                found.add(html.relative_to(SRC).parent.as_posix())
        return found

    def test_attribute_is_on_exactly_the_listed_pages_in_both_languages(self):
        expected = set()
        for pillar, slug in BUILD_SHADOW_PAGES:
            path = f"{pillar}/{slug}" if slug else pillar
            expected |= {path, f"es-mx/{path}"}
        self.assertEqual(self._pages_with_attribute(), expected)
        self.assertEqual(build_shadow_attr("engineering", None), "")

    def test_stylesheet_carries_the_guards(self):
        css = (SRC / "informatico.css").read_text(encoding="utf-8")
        self.assertIn(BUILD_SHADOW_CSS.strip(), css)
        for needle in (
            "@supports (animation-timeline: scroll())",
            "@media (prefers-reduced-motion: no-preference)",
            "animation-duration: auto",
            "forced-colors: active",
            "pointer-events: none",
        ):
            self.assertIn(needle, BUILD_SHADOW_CSS)
        # Nothing moves outside the guarded block.
        outside = BUILD_SHADOW_CSS.split("@supports (animation-timeline: scroll())")[0]
        self.assertNotIn("animation:", outside)

    def test_stroke_colour_survives_the_data_uri(self):
        """Regression: a '%23' in the SVG was encoded twice, the stroke became invalid and nothing drew."""
        uris = re.findall(r'url\("(data:image/svg\+xml,[^"]+)"\)', BUILD_SHADOW_CSS)
        self.assertEqual(len(uris), 2)
        for uri in uris:
            svg = unquote(uri.split(",", 1)[1])
            self.assertIn("stroke='#000'", svg)
            self.assertNotIn("%23", svg)
            self.assertNotIn("<text", svg)  # a drawing with no words, no claims

    def test_byte_budget(self):
        self.assertLess(len(BUILD_SHADOW_CSS.encode("utf-8")), 9000)


if __name__ == "__main__":
    unittest.main()
