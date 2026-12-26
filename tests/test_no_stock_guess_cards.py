#!/usr/bin/env python3
"""No stock guess cards with joke answers, and no card that names the wrong article (reader council, 2026-12-25)."""
from __future__ import annotations

import collections
import html
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))

from folios.learning_tools_meta import LEARNING_TOOLS_META, has_cards  # noqa: E402
from folios.learning_tools_remaining import NO_OWN_CARDS  # noqa: E402

CODE_RE = r"\b(?:ES|[EAPMTBXG])\.\d\d\b"
STOCK_CARD = (
    "what drives the main change when you drag the control", "qué impulsa el cambio principal cuando mueves el control",
    "Nothing changes until you reload the page", "The central quantity tracked in", "Only the visual color of the button",
    "Solo el color del botón", "Threshold where qualitative behavior flips",
)


def visible(text: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())


class GuessCardTests(unittest.TestCase):
    def test_no_stock_cards_in_the_data_or_on_any_page(self) -> None:
        self.assertEqual([s for s in STOCK_CARD if s in json.dumps(LEARNING_TOOLS_META, ensure_ascii=False)], [])
        for path in SRC.rglob("index.html"):
            text = html.unescape(path.read_text(encoding="utf-8"))
            self.assertEqual([s for s in STOCK_CARD if s in text], [], path)

    def test_no_question_is_reused_between_articles(self) -> None:
        owners: dict[str, list[str]] = collections.defaultdict(list)
        for slug, entry in LEARNING_TOOLS_META.items():
            if has_cards(slug):
                owners[re.sub(CODE_RE, "#", entry["poe"]["question_en"])].append(slug)
        self.assertEqual({q: s for q, s in owners.items() if len(s) > 1}, {})

    def test_pages_without_their_own_cards_print_none(self) -> None:
        seen = set()
        for path in SRC.rglob("index.html"):
            text = path.read_text(encoding="utf-8")
            m = re.search(r'data-learning-tools="([^"]+)"', text)
            if not m:
                continue
            slug = m.group(1)
            seen.add(slug)
            for host in ("poe", "gloss", "checks", "worked"):
                self.assertEqual(f'data-lt-{host}="{slug}"' in text, has_cards(slug), f"{path}: {host}")
        self.assertTrue(set(NO_OWN_CARDS) <= seen)

    def test_cards_name_the_article_printed_in_the_header(self) -> None:
        checked = 0
        for path in SRC.rglob("index.html"):
            text = path.read_text(encoding="utf-8")
            m = re.search(r'data-learning-tools="([^"]+)">(.*?)</script>', text, re.S)
            if not m or not has_cards(m.group(1)):
                continue
            header = visible(text.split("<main", 1)[1].split("<h1", 1)[0])
            codes = re.findall(CODE_RE, header)
            self.assertTrue(codes, path)
            self.assertEqual(json.loads(m.group(2))["folio_id"], codes[-1], path)
            checked += 1
        self.assertGreaterEqual(checked, 2 * 86)


if __name__ == "__main__":
    unittest.main()
