#!/usr/bin/env python3
"""Unit tests for build-time MathML Core rendering across Cross-Scale Essays (55 eqs) and Time & Gravity (18 eqs)."""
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
from folios.extra_mathml_equations import EXTRA_EQUATIONS  # noqa: E402
from folios.timegravity import PAGES as TG_PAGES  # noqa: E402

TG_OWN_SPINE_EQUATIONS = {
    "t01": "d²z/dτ² = −(A′(z)/2)(c dt/dτ)²,  A(z) = 1 + 2gz/c²  ⇒  a = −g",
    "t04": "Δτ = g Δh T/c²,  V = |⟨ψ(τ₁)|ψ(τ₂)⟩| = |cos(ω Δτ/2)|",
    "t05": "φ = G m² t/(ħ d),  Δφ = φ_LR + φ_RL − φ_LL − φ_RR",
}


class ExtraMathMLRenderTests(unittest.TestCase):
    def test_extra_cache_matches_all_essay_and_timegravity_equations(self) -> None:
        errors = mathml_render.check_extra_cache()
        self.assertEqual(errors, [], f"Extra MathML cache check failed: {errors}")
        extra = mathml_render.discover_extra_equations()
        self.assertEqual(len(extra), 73)
        essay_eqs = {
            b["formula"]
            for e in CROSS_SCALE_ESSAYS
            for s in e.get("sections", [])
            for b in s.get("blocks", [])
            if b.get("type") == "equation"
        }
        tg_eqs = {
            s["text"]
            for tg in TG_PAGES
            for s in tg.get("sections", [])
            if s.get("type") == "equation"
        } | set(TG_OWN_SPINE_EQUATIONS.values())
        self.assertEqual(len(essay_eqs), 55)
        self.assertEqual(len(tg_eqs), 18)
        self.assertEqual(set(EXTRA_EQUATIONS.keys()), essay_eqs | tg_eqs)

    def test_all_cross_scale_essays_render_clean_mathml_en_and_es(self) -> None:
        for essay in CROSS_SCALE_ESSAYS:
            slug = essay["slug"]
            eq_blocks = [
                b
                for s in essay.get("sections", [])
                for b in s.get("blocks", [])
                if b.get("type") == "equation"
            ]
            for prefix in (SRC, SRC / "es-mx"):
                page = prefix / "essays" / slug / "index.html"
                self.assertTrue(page.is_file(), f"Missing essay page {page}")
                raw = page.read_text(encoding="utf-8")
                # One essay (how-to-trust-this) has no equation block; every other essay must render all of its equations.
                if slug == "how-to-trust-this":
                    self.assertEqual(eq_blocks, [])
                    self.assertNotIn("tp-essay-eq-mathml", raw, str(page))
                else:
                    self.assertEqual(raw.count('<div class="tp-essay-eq-mathml">'), len(eq_blocks), str(page))
                    for b in eq_blocks:
                        expected = f'<div class="tp-essay-eq-mathml">{mathml_render.get_cached_formula_mathml(b["formula"])}</div>'
                        self.assertIn(expected, raw, str(page))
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
            eq_secs = [s for s in tg.get("sections", []) if s.get("type") == "equation"]
            has_spine = any(s.get("type") == "spine" for s in tg.get("sections", []))
            for prefix in (SRC, SRC / "es-mx"):
                page = prefix / "timegravity" / slug / "index.html"
                self.assertTrue(page.is_file(), f"Missing Time & Gravity page {page}")
                raw = page.read_text(encoding="utf-8")
                if eq_secs:
                    self.assertNotIn('<p class="tg-equation"><code>', raw, str(page))
                    for s in eq_secs:
                        expected = f'<p class="tg-equation tg-equation--mathml">{mathml_render.get_cached_formula_mathml(s["text"])}</p>'
                        self.assertIn(expected, raw, str(page))
                if has_spine:
                    spine_eq = TG_OWN_SPINE_EQUATIONS.get(slug) or eq_secs[0]["text"]
                    expected_spine = f'<p class="tp-theorem-eq tp-theorem-eq--mathml">{mathml_render.get_cached_formula_mathml(spine_eq)}</p>'
                    self.assertIn(expected_spine, raw, str(page))
                self.assertIsNone(re.search(r'(?<![a-z-])style="', raw), f"Unexpected inline style in {page}")
                self.assertEqual(
                    builder.to_spanish_static(raw, swap=False, shift=False),
                    raw,
                    f"to_spanish_static round-trip failed for {page}",
                )

    def test_planted_unmapped_formula_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, r"^Unmapped display formula for MathML Core:"):
            mathml_render.get_cached_formula_mathml("E = m c^2 (not registered)")


if __name__ == "__main__":
    unittest.main()
