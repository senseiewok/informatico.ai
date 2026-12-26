#!/usr/bin/env python3
"""Deterministic verification tests for Law 25 on Time & Gravity (13), Essays (16), and Toolchain Guides (2)."""
from __future__ import annotations

import json
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from folios.learning_tools_remaining import LEARNING_TOOLS_REMAINING, NO_OWN_CARDS  # noqa: E402

USTED_RE = re.compile(
    r"\b(usted|ustedes|vosotros|vuestro|vuestra|ordenador|fichero|grifo)\b",
    re.I,
)


def _route_for(slug: str) -> str:
    if len(slug) == 3 and slug[0] == "t" and slug[1:].isdigit():
        return f"timegravity/{slug}"
    if slug in ("proof-observatory", "ai-loop"):
        return f"toolchain/{slug}"
    return f"essays/{slug}"


class Law25RemainingTracksTests(unittest.TestCase):
    def test_all_31_remaining_pages_have_metadata_and_tu_form(self) -> None:
        self.assertEqual(len(LEARNING_TOOLS_REMAINING), 38)
        self.assertEqual(len(NO_OWN_CARDS), 35)  # may only go down, as pages get cards of their own
        for slug, entry in LEARNING_TOOLS_REMAINING.items():
            self.assertEqual(entry["slug"], slug)
            if slug in NO_OWN_CARDS:
                self.assertEqual(entry, {"slug": slug})
                continue
            self.assertEqual(len(entry["poe"]["choices"]), 3)
            self.assertEqual(sum(1 for c in entry["poe"]["choices"] if c["correct"]), 1)
            self.assertGreaterEqual(len(entry["glossary"]), 4)
            self.assertEqual(len(entry["worked_example"]["step3_choices"]), 3)
            self.assertEqual(sum(1 for c in entry["worked_example"]["step3_choices"] if c["correct"]), 1)
            self.assertGreaterEqual(len(entry["micro_checks"]), 2)
            es_texts: list[str] = []

            def collect(obj: object) -> None:
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        if isinstance(v, str) and k.endswith("_es"):
                            es_texts.append(v)
                        else:
                            collect(v)
                elif isinstance(obj, list):
                    for x in obj:
                        collect(x)

            collect(entry)
            for txt in es_texts:
                m = USTED_RE.search(txt)
                self.assertIsNone(m, f"{slug}: forbidden usted/Castilian token {m.group(0) if m else ''} in {txt!r}")

    def test_all_62_en_and_es_pages_mount_law25_json_and_hosts(self) -> None:
        for slug in sorted(LEARNING_TOOLS_REMAINING):
            rel = _route_for(slug)
            for prefix in ("", "es-mx/"):
                path = ROOT / "src" / prefix / rel / "index.html"
                self.assertTrue(path.is_file(), f"Missing {path}")
                html = path.read_text(encoding="utf-8")
                self.assertIn(f'data-lt-depth="{slug}"', html, f"{prefix}{rel} missing the reading-mode switch")
                for card in ("poe", "gloss", "checks", "worked"):
                    marker = f'data-lt-{card}="{slug}"'
                    self.assertEqual(marker in html, slug not in NO_OWN_CARDS, f"{prefix}{rel}: {marker}")
                m = re.search(rf'<script type="application/json" data-learning-tools="{slug}">(.*?)</script>', html, re.S)
                self.assertIsNotNone(m, f"Missing JSON payload in {prefix}{rel}")
                parsed = json.loads(m.group(1))
                self.assertEqual(parsed["slug"], slug)


if __name__ == "__main__":
    unittest.main()
