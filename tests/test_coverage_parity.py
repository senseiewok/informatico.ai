#!/usr/bin/env python3
"""Dynamic coverage parity guard for Informatico.ai.

Fails fast whenever a newly added folio, bounty, toolbox, timegravity page,
essay, or guide is missing its Law 24 playground metadata/JS handler, its
Law 25 learning-tools metadata, or when homepage Atlas gateway counts drift
from data/frontier_atlas.json.
"""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
MODULES = SRC / "modules"
sys.path.insert(0, str(ROOT / "tools"))

from folios import FOLIOS_BY_PILLAR  # noqa: E402
from folios.bounties_data import BOUNTY_FOLIOS  # noqa: E402
from folios.toolchain_data import TOOLCHAIN_FOLIOS  # noqa: E402
from folios.timegravity import PAGES as TIMEGRAVITY_PAGES  # noqa: E402
from folios.essays import ESSAYS  # noqa: E402
from folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402
from folios.bounty_playgrounds_meta import BOUNTY_PLAYGROUNDS_META  # noqa: E402
from folios.playgrounds_toolchain_meta import TOOLCHAIN_PLAYGROUNDS_META  # noqa: E402
from folios.playgrounds_timegravity_meta import TIMEGRAVITY_PLAYGROUNDS_META  # noqa: E402
from folios.playgrounds_essays_meta import ESSAYS_PLAYGROUNDS_META  # noqa: E402
from folios.learning_tools_meta import LEARNING_TOOLS_META  # noqa: E402


def _has_js_handler(js_text: str, slug: str) -> bool:
    # Matches either quoted key `"slug":` or bare key `slug:` / identifier in `export const PLAYGROUNDS = { ... }`
    return bool(
        re.search(rf'["\']{re.escape(slug)}["\']\s*:', js_text)
        or re.search(rf"\b{re.escape(slug)}\s*[,:}}]", js_text)
    )


class DynamicCoverageParityTests(unittest.TestCase):
    def test_every_article_has_law24_meta_js_handler_and_law25_meta(self) -> None:
        tracks = [
            *((p, [f["slug"] for f in FOLIOS_BY_PILLAR[p]], PLAYGROUNDS_META, f"playgrounds-{p}.mjs")
              for p in ("engineering", "architecture", "physics", "math")),
            ("bounties", [f["slug"] for f in BOUNTY_FOLIOS], BOUNTY_PLAYGROUNDS_META, "playgrounds-bounties.mjs"),
            ("toolchain", [f["slug"] for f in TOOLCHAIN_FOLIOS] + ["proof-observatory", "ai-loop"], TOOLCHAIN_PLAYGROUNDS_META, "playgrounds-toolchain.mjs"),
            ("timegravity", [p["slug"] for p in TIMEGRAVITY_PAGES if p["slug"]], TIMEGRAVITY_PLAYGROUNDS_META, "playgrounds-timegravity.mjs"),
            ("essays", [e["slug"] for e in ESSAYS], ESSAYS_PLAYGROUNDS_META, "playgrounds-essays.mjs"),
        ]
        missing: list[str] = []
        for track, slugs, pg_meta, js_name in tracks:
            js_txt = (MODULES / js_name).read_text(encoding="utf-8")
            for slug in slugs:
                if slug not in pg_meta:
                    missing.append(f"{track}/{slug}: missing Law 24 metadata")
                if not _has_js_handler(js_txt, slug):
                    missing.append(f"{track}/{slug}: missing Law 24 JS handler in {js_name}")
                if slug not in LEARNING_TOOLS_META:
                    missing.append(f"{track}/{slug}: missing Law 25 metadata in LEARNING_TOOLS_META")
        self.assertEqual(missing, [], "Coverage parity gaps:\n" + "\n".join(missing))

    def test_homepage_atlas_callout_matches_live_json_and_nav_links_atlas(self) -> None:
        atlas = json.loads((ROOT / "data" / "frontier_atlas.json").read_text(encoding="utf-8"))
        n_nodes = len(atlas["nodes"])
        n_edges = len(atlas["edges"])
        n_quests = len(atlas["quests"])

        for rel in ("index.html", "es-mx/index.html"):
            html = (SRC / rel).read_text(encoding="utf-8")
            self.assertIn('data-tp-nav="atlas"', html, f"{rel} missing Atlas masthead nav link")
            m = re.search(r'<aside class="fa-hub-callout".*?</aside>', html, re.S)
            self.assertIsNotNone(m, f"{rel} missing homepage Atlas gateway callout")
            block = m.group(0)
            self.assertIn(str(n_nodes), block, f"{rel} Atlas callout node count stale (expected {n_nodes})")
            self.assertIn(str(n_edges), block, f"{rel} Atlas callout edge count stale (expected {n_edges})")
            self.assertIn(str(n_quests), block, f"{rel} Atlas callout quest count stale (expected {n_quests})")
            if any(node.get("domain") not in ("math", "physics") for node in atlas["nodes"]):
                self.assertNotIn(f"{n_nodes} Math &amp; Physics landmarks", block)
                self.assertNotIn(f"{n_nodes} hitos y fronteras abiertas de matemáticas y física", block)

        sitemap = (SRC / "sitemap.xml").read_text(encoding="utf-8")
        updated = atlas["updated"]
        for url in ("https://informatico.ai/atlas/", "https://informatico.ai/es-mx/atlas/"):
            m_url = re.search(rf"<loc>{re.escape(url)}</loc>\s*<lastmod>([^<]+)</lastmod>", sitemap)
            self.assertIsNotNone(m_url, f"sitemap.xml missing {url}")
            self.assertEqual(m_url.group(1), updated, f"sitemap.xml lastmod for {url} stale vs frontier_atlas.json updated")

    def test_es_transfer_chapter_omits_english_bridge_prefix_when_cf_bridge_empty(self) -> None:
        import build_longform_folios as blf

        checked = 0
        for pillar in ("engineering", "architecture", "physics", "math"):
            for folio in FOLIOS_BY_PILLAR[pillar]:
                slug = folio["slug"]
                mod = __import__(f"folios.{pillar}.{slug}", fromlist=["LONGFORM_DATA", "ES_TRANSLATION"])
                lf = getattr(mod, "LONGFORM_DATA", {})
                es_meta = getattr(mod, "ES_TRANSLATION", {})
                if (lf.get("plain_spine") or {}).get("es"):
                    continue
                bridge_note = blf.decf((folio.get("colophon") or {}).get("bridge", ""))
                en_cf_bridge = blf.decf(lf.get("cf_bridge", ""))
                bridge_es = blf.decf(es_meta.get("bridge_es", ""))
                if not bridge_es or (en_cf_bridge and en_cf_bridge not in bridge_note):
                    continue
                es_html = (SRC / "es-mx" / pillar / slug / "index.html").read_text(encoding="utf-8")
                m = re.search(rf'<section class="tp-transfer-chapter" id="ch-iv-3-{re.escape(slug)}".*?</section>', es_html, re.S)
                self.assertIsNotNone(m, f"es-mx/{pillar}/{slug}/index.html missing ch-iv-3-{slug}")
                self.assertNotIn("<strong>", m.group(0), f"es-mx/{pillar}/{slug} leaked bold English bridge prefix")
                checked += 1
        self.assertGreaterEqual(checked, 12)

    def test_render_research_sitemap_loads_atlas_updated_from_root(self) -> None:
        import tempfile
        from unittest import mock
        import build_frontier_atlas as bfa

        with tempfile.TemporaryDirectory() as td:
            fake_atlas = Path(td) / "frontier_atlas.json"
            fake_atlas.write_text('{"updated": "2099-12-31"}', encoding="utf-8")
            self.assertEqual(bfa._load_atlas_modified(fake_atlas), "2099-12-31")
            with mock.patch.object(bfa, "_load_atlas_modified", return_value="2099-12-31") as m_load:
                import build_longform_folios as blf
                catalog = {"pillars": FOLIOS_BY_PILLAR}
                xml = blf.render_research_sitemap(catalog)
                m_load.assert_called_with(blf.ROOT / "data" / "frontier_atlas.json")
                self.assertIn("<loc>https://informatico.ai/atlas/</loc>\n    <lastmod>2099-12-31</lastmod>", xml)


if __name__ == "__main__":
    unittest.main()
