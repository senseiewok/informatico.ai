"""Article pages keep one left edge: formulas and the intro start where the text starts (2026-12-26)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "src" / "informatico.css").read_text(encoding="utf-8")
MAGAZINE = CSS[CSS.index("@layer magazine {"):]


class OneLeftEdgeTests(unittest.TestCase):
    def test_every_formula_row_starts_at_the_left(self) -> None:
        rules = re.findall(r"([^{}]+)\{([^{}]*justify-content: flex-start[^{}]*)\}", MAGAZINE)
        selectors = " ".join(s for s, _ in rules)
        for name in (".tp-essay-eq-mathml", ".tg-equation--mathml", ".tp-theorem-eq--mathml", ".tp-pg-bridge"):
            self.assertIn(name, selectors)

    def test_nothing_in_the_opening_is_pushed_to_the_right_half(self) -> None:
        self.assertNotRegex(MAGAZINE, r"\.tp-hero[^{}]*\{[^{}]*grid-column: ?[2-9]")

    def test_every_side_note_has_its_own_stretch_of_the_page(self) -> None:
        """Held notes without a wrapper of their own pile up on each other at the end of an article."""
        seen = 0
        for page in sorted((ROOT / "src").rglob("index.html")):
            html = page.read_text(encoding="utf-8")
            for rail in re.findall(r'<aside class="tp-rail" aria-label=[^>]*>(.*?)</aside>', html, re.S):
                seen += 1
                notes = len(re.findall(r'<div class="(?:tp-sidenote|tp-spec-plate)"', rail))
                self.assertEqual(rail.count('<div class="tp-rail-note">'), notes, page)
        self.assertGreater(seen, 180)

    def test_one_section_mark_script_and_no_scroll_takeover(self) -> None:
        js = (ROOT / "src" / "modules" / "theme-plate.mjs").read_text(encoding="utf-8")
        self.assertIn('"aria-current", "location"', js)
        self.assertNotRegex(js, r"scrollIntoView|scrollTo\(|preventDefault\(\).{0,80}wheel")
        self.assertNotIn("scroll-snap-type", MAGAZINE)


if __name__ == "__main__":
    unittest.main()
