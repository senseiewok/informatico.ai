#!/usr/bin/env python3
"""Unit tests for build-time MathML Core rendering across Cross-Scale Essays (37 eqs) and Time & Gravity (16 eqs)."""
from __future__ import annotations

from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
SRC = ROOT / "src"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import build_longform_folios as builder  # noqa: E402
from folios import mathml_render  # noqa: E402
from folios.essays import ESSAYS as CROSS_SCALE_ESSAYS  # noqa: E402
from folios.timegravity import PAGES as TG_PAGES  # noqa: E402


class ExtraMathMLRenderTests(unittest.TestCase):
    def test_extra_cache_matches_all_essay_and_timegravity_equations(self) -> None:
        errors = mathml_render.check_extra_cache()
        self.assertEqual(errors, [], f"Extra MathML cache check failed: {errors}")
        extra = mathml_render.discover_extra_equations()
        self.assertEqual(len(extra), 68)

    def test_all_cross_scale_essays_render_clean_mathml_en_and_es(self) -> None:
        for essay in CROSS_SCALE_ESSAYS:
            slug = essay["slug"]
            for prefix in (SRC, SRC / "es-mx"):
                page = prefix / "essays" / slug / "index.html"
                self.assertTrue(page.is_file(), f"Missing essay page {page}")
                raw = page.read_text(encoding="utf-8")
                # One essay (how-to-trust-this) has no equation block; every other essay must render one.
                if slug == "how-to-trust-this":
                    self.assertNotIn("tp-essay-eq-mathml", raw, str(page))
                else:
                    self.assertIn('<div class="tp-essay-eq-mathml"><math display="block">', raw, str(page))
                self.assertNotIn('<code class="tp-essay-eq-code">', raw, str(page))
                self.assertIsNone(re.search(r'(?<![a-z-])style="', raw), f"Unexpected inline style in {page}")
                self.assertEqual(
                    builder.to_spanish_static(raw, swap=False, shift=False),
                    raw,
                    f"to_spanish_static round-trip failed for {page}",
                )

    def test_all_timegravity_equation_pages_render_clean_mathml_en_and_es(self) -> None:
        for tg in TG_PAGES:
            slug = tg["slug"]
            has_eq = any(s.get("type") == "equation" for s in tg.get("sections", []))
            has_spine = any(s.get("type") == "spine" for s in tg.get("sections", []))
            for prefix in (SRC, SRC / "es-mx"):
                page = prefix / "timegravity" / slug / "index.html"
                self.assertTrue(page.is_file(), f"Missing Time & Gravity page {page}")
                raw = page.read_text(encoding="utf-8")
                if has_eq:
                    self.assertIn('<p class="tg-equation tg-equation--mathml"><math display="block">', raw, str(page))
                    self.assertNotIn('<p class="tg-equation"><code>', raw, str(page))
                if has_spine:
                    self.assertIn('<p class="tp-theorem-eq tp-theorem-eq--mathml"><math display="block">', raw, str(page))
                self.assertIsNone(re.search(r'(?<![a-z-])style="', raw), f"Unexpected inline style in {page}")
                self.assertEqual(
                    builder.to_spanish_static(raw, swap=False, shift=False),
                    raw,
                    f"to_spanish_static round-trip failed for {page}",
                )

    def test_planted_unmapped_formula_rejected(self) -> None:
        with self.assertRaises(ValueError):
            mathml_render.get_cached_formula_mathml("E = m c^2 (not registered)")


if __name__ == "__main__":
    unittest.main()
