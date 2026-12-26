"""Article pages keep one left edge: formulas and the intro start where the text starts (2026-12-26)."""
import re
import unittest
from pathlib import Path

CSS = (Path(__file__).resolve().parents[1] / "src" / "informatico.css").read_text(encoding="utf-8")
MAGAZINE = CSS[CSS.index("@layer magazine {"):]


class OneLeftEdgeTests(unittest.TestCase):
    def test_every_formula_row_starts_at_the_left(self) -> None:
        rules = re.findall(r"([^{}]+)\{([^{}]*justify-content: flex-start[^{}]*)\}", MAGAZINE)
        selectors = " ".join(s for s, _ in rules)
        for name in (".tp-essay-eq-mathml", ".tg-equation--mathml", ".tp-theorem-eq--mathml"):
            self.assertIn(name, selectors)

    def test_nothing_in_the_opening_is_pushed_to_the_right_half(self) -> None:
        self.assertNotRegex(MAGAZINE, r"\.tp-hero[^{}]*\{[^{}]*grid-column: ?[2-9]")


if __name__ == "__main__":
    unittest.main()
