#!/usr/bin/env python3
"""Deterministic verification tests for Law 25 Cognitive-Science Learning Architecture pilot."""
from __future__ import annotations

import json
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from folios.learning_tools_meta import LAW25_PILOT_SLUGS, LEARNING_TOOLS_META  # noqa: E402
from folios.learning_tools_remaining import NO_OWN_CARDS  # noqa: E402
from folio_puzzles_data import FOLIO_PUZZLES  # noqa: E402

def _slug_to_rel(slug: str) -> str | None:
    if len(slug) == 3 and slug[0] in ("e", "a", "p", "m", "b", "x") and slug[1:].isdigit():
        prefix_map = {"e": "engineering", "a": "architecture", "p": "physics", "m": "math", "b": "bounties", "x": "toolchain"}
        return f"{prefix_map[slug[0]]}/{slug}"
    return None


PILOT_PAGES = [(s, r) for s in sorted(LAW25_PILOT_SLUGS) if (r := _slug_to_rel(s)) is not None]

USTED_RE = re.compile(
    r"\b(usted|ustedes|vosotros|vuestro|vuestra|ordenador|fichero|grifo)\b",
    re.I,
)


TOY_AFTER_BRIDGE = {"e18"}


def check_concreteness_order(html: str, slug: str) -> list[str]:
    """Verify Concreteness-Fading order: distill SVG -> POE -> Playground -> Glossary -> Proof Spine -> Act III -> Deep Lab -> Worked Example."""
    markers = [
        ("distill_svg", "tp-distill-figure"),
        ("poe", f'data-lt-poe="{slug}"'),
        ("playground", f'data-playground-slug="{slug}"'),
        ("glossary", f'data-lt-gloss="{slug}"'),
        ("checks", f'data-lt-checks="{slug}"'),
        ("proof_spine", "tp-proof-spine"),
        ("act3", f'id="act3-heading-{slug}"'),
        ("deep_lab", f'data-deep-lab-slug="{slug}"'),
        ("worked_example", f'data-lt-worked="{slug}"'),
    ]
    if slug in TOY_AFTER_BRIDGE:  # the prediction and the toy sit right after the plain-words box, ahead of the drawing
        markers = [markers[1], markers[2], markers[0], *markers[3:]]
    errs: list[str] = []
    positions: list[tuple[str, int]] = []
    for name, needle in markers:
        pos = html.find(needle)
        if pos < 0:
            errs.append(f"missing {name} ({needle})")
        else:
            positions.append((name, pos))
    for (n1, p1), (n2, p2) in zip(positions, positions[1:]):
        if p1 >= p2:
            errs.append(f"order violation: {n1} ({p1}) must precede {n2} ({p2})")
    return errs


def check_csp_js(src: str) -> list[str]:
    """Verify strict-CSP compliance on learning-tools.mjs (zero DOM HTML sinks, zero .style.* mutations)."""
    errs: list[str] = []
    for pat, label in (
        (r"\.innerHTML\b", "innerHTML"),
        (r"\.outerHTML\b", "outerHTML"),
        (r"\binsertAdjacentHTML\b", "insertAdjacentHTML"),
        (r"\bdocument\.write\b", "document.write"),
        (r"\.style\.", "el.style.* mutation"),
    ):
        if re.search(pat, src):
            errs.append(f"forbidden CSP sink: {label}")
    return errs


class Law25LearningToolsTests(unittest.TestCase):
    def test_pilot_metadata_schema_and_mexico_city_tu_form(self) -> None:
        self.assertEqual(len(LAW25_PILOT_SLUGS), 121)
        self.assertTrue({"e01", "e06", "e17", "a01", "a07", "a17", "a18", "a19", "p01", "p13", "m01", "m12", "m19", "b01", "b06", "x01", "x08"}.issubset(LAW25_PILOT_SLUGS))
        for slug in sorted(LAW25_PILOT_SLUGS):
            entry = LEARNING_TOOLS_META[slug]
            self.assertEqual(entry["slug"], slug)
            if slug in NO_OWN_CARDS:  # stock cards were removed; these pages carry only the reading-mode switch
                self.assertEqual(entry, {"slug": slug})
                continue
            poe = entry["poe"]
            self.assertEqual(len(poe["choices"]), 3)
            self.assertEqual(sum(1 for c in poe["choices"] if c["correct"]), 1)
            self.assertGreaterEqual(len(entry["glossary"]), 4)
            we = entry["worked_example"]
            self.assertEqual(len(we["step3_choices"]), 3)
            self.assertEqual(sum(1 for c in we["step3_choices"] if c["correct"]), 1)
            self.assertGreaterEqual(len(entry["micro_checks"]), 2)
            for chk in entry["micro_checks"]:
                self.assertEqual(sum(1 for c in chk["choices"] if c["correct"]), 1)
            # Mexico City tú-form & zero Castilian audit across every *_es value
            es_texts: list[str] = []
            def collect_es(obj: object) -> None:
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        if isinstance(v, str) and k.endswith("_es"):
                            es_texts.append(v)
                        else:
                            collect_es(v)
                elif isinstance(obj, list):
                    for item in obj:
                        collect_es(item)
            collect_es(entry)
            self.assertGreaterEqual(len(es_texts), 20)
            for txt in es_texts:
                m = USTED_RE.search(txt)
                self.assertIsNone(m, f"{slug}: forbidden usted/Castilian token {m.group(0) if m else ''} in {txt!r}")

    def test_pilot_built_html_concreteness_order_and_json_payload(self) -> None:
        for slug, rel in PILOT_PAGES:
            for prefix in ("", "es-mx/"):
                page_path = ROOT / "src" / prefix / rel / "index.html"
                html = page_path.read_text(encoding="utf-8")
                self.assertEqual(check_concreteness_order(html, slug), [], f"{prefix}{slug}")
                self.assertIn(f'data-lt-depth="{slug}"', html)
                self.assertIn('data-no-auto-open="true"', html)
                m = re.search(
                    rf'<script type="application/json" data-learning-tools="{slug}">(.*?)</script>',
                    html,
                    re.S,
                )
                self.assertIsNotNone(m, f"missing learning-tools JSON script in {prefix}{slug}")
                parsed = json.loads(m.group(1).replace("<\\/", "</"))
                self.assertEqual(parsed["slug"], slug)

    def test_learning_tools_js_strict_csp_and_main_boot(self) -> None:
        js_src = (ROOT / "src" / "modules" / "learning-tools.mjs").read_text(encoding="utf-8")
        self.assertEqual(check_csp_js(js_src), [])
        main_src = (ROOT / "src" / "modules" / "main.mjs").read_text(encoding="utf-8")
        self.assertIn('import { initLearningTools } from "./learning-tools.mjs";', main_src)
        self.assertIn("initLearningTools(scope);", main_src)
        puzzle_src = (ROOT / "src" / "modules" / "folio-puzzle.mjs").read_text(encoding="utf-8")
        self.assertIn(f"TOTAL_PUZZLE_TARGETS = {len(FOLIO_PUZZLES)}", puzzle_src)

    def test_planted_defects_fail_checkers(self) -> None:
        # Positive control 1: swapped proof_spine before playground must fail
        broken_html = (
            'tp-distill-figure data-lt-poe="e01" tp-proof-spine '
            'data-playground-slug="e01" data-lt-gloss="e01" data-lt-checks="e01" '
            'id="act3-heading-e01" data-deep-lab-slug="e01" data-lt-worked="e01"'
        )
        order_errs = check_concreteness_order(broken_html, "e01")
        self.assertTrue(any("order violation" in e for e in order_errs), order_errs)
        # Positive control 2: innerHTML or .style. mutation must fail CSP check
        self.assertIn("forbidden CSP sink: innerHTML", check_csp_js("node.innerHTML = '<b>x</b>';"))
        self.assertIn("forbidden CSP sink: el.style.* mutation", check_csp_js("node.style.display = 'none';"))


if __name__ == "__main__":
    unittest.main()
