#!/usr/bin/env python3
"""Regression guard verifying Spanish (/es-mx/) generator, proof-spine, and UI parity across all 80 folios."""
from __future__ import annotations

import html.parser
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
SRC = ROOT / "src"
ES_SRC = SRC / "es-mx"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import build_longform_folios as builder  # noqa: E402

FORBIDDEN_VISIBLE_ES_LEAKS = (
    "Every enduring equation begins as a human question",
    "Crucially, well-posedness across",
    "Rather than treating",
    "Rather than presenting",
    "Formal Stage Mechanism:",
    "Operator Coupling & Invariant Closure:",
    "Primary Counterfactual Knockout",
    "Secondary Coupling & Regime Boundary",
    "Mathematical & Physical Necessity of the Full Operator:",
    "Related prize (context only):",
    "siguen abajo (en inglés)",
    "no consejo médico",
    "Download SKILL.md",
    "Copy SKILL.md",
    "Citation check",
    "Edition history & review",
    "Everyday Analogy:",
    "How the Two Sliders Work in Plain Words:",
    "VISUAL INTUITION BRIDGE",
    "Why Every Verifier Must Show It Can Fail:",
)

FOLIO_ROUTES = (
    [("math", f"m{i:02d}") for i in range(1, 20)]
    + [("physics", f"p{i:02d}") for i in range(1, 14)]
    + [("engineering", f"e{i:02d}") for i in range(1, 19)]
    + [("architecture", f"a{i:02d}") for i in range(1, 20)]
    + [("bounties", f"b{i:02d}") for i in range(1, 7)]
    + [("toolchain", f"x{i:02d}") for i in range(1, 9)]
)


class _VisibleTextExtractor(html.parser.HTMLParser):
    """Extract visible body text while ignoring <script>, <style>, <pre>, and HTML attribute values."""

    _SKIP_TAGS = frozenset({"script", "style", "pre", "head"})

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in self._SKIP_TAGS:
            self._skip_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in self._SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0 and data:
            self._chunks.append(data)

    def text(self) -> str:
        return " ".join("".join(self._chunks).split())


def extract_visible_text(html_text: str) -> str:
    parser = _VisibleTextExtractor()
    parser.feed(html_text)
    parser.close()
    return parser.text()


def find_es_leaks(html_text: str) -> list[str]:
    """Return every forbidden English generator string present in visible Spanish page text."""
    visible = extract_visible_text(html_text)
    return [needle for needle in FORBIDDEN_VISIBLE_ES_LEAKS if needle in visible]


class EsMxParityTests(unittest.TestCase):
    def test_all_80_es_mx_folios_have_zero_english_generator_leaks(self) -> None:
        self.assertEqual(len(FOLIO_ROUTES), 83)
        for section, slug in FOLIO_ROUTES:
            page = ES_SRC / section / slug / "index.html"
            self.assertTrue(page.is_file(), f"Missing Spanish folio page: {page}")
            raw = page.read_text(encoding="utf-8")
            visible = extract_visible_text(raw)
            leaks = [needle for needle in FORBIDDEN_VISIBLE_ES_LEAKS if needle in visible]
            self.assertEqual(leaks, [], f"English generator leaks in {page}: {leaks}")
            for marker in ("Acto I", "Acto II", "Acto III", "Acto IV", "Acto V", "Descargar SKILL.md"):
                self.assertIn(marker, visible, f"Missing Spanish marker {marker!r} in {page}")
            self.assertNotIn('style="', raw, f"Unexpected inline style in {page}")
            self.assertEqual(
                builder.to_spanish_static(raw, swap=False, shift=False),
                raw,
                f"to_spanish_static round-trip failed for {page}",
            )

    def test_planted_defect_detector_catches_english_leak(self) -> None:
        sample = (ES_SRC / "engineering" / "e01" / "index.html").read_text(encoding="utf-8")
        self.assertEqual(find_es_leaks(sample), [])
        mutated = sample + "<p>Crucially, well-posedness across the regime.</p>"
        self.assertIn("Crucially, well-posedness across", find_es_leaks(mutated))


if __name__ == "__main__":
    unittest.main()
