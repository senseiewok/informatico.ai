"""New essays are easy to find: the Latest page, the strip on the cover, the menu, the search box and the essay hub."""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))

import build_latest as L  # noqa: E402
import build_longform_folios as B  # noqa: E402
from build_space_section import SPACE_FOLIOS  # noqa: E402
from folios.essays import ESSAYS, first_published, newest_first  # noqa: E402

LANGS = ("", "es-mx/")
CATALOG = json.loads((SRC / "data" / "magazine_catalog.json").read_text(encoding="utf-8"))


def page(path: str) -> str:
    return (SRC / path / "index.html").read_text(encoding="utf-8")


def hrefs(block: str, cls: str) -> list[str]:
    return re.findall(rf'<a class="{cls}" href="([^"]+)"', block)


class LatestListTests(unittest.TestCase):
    def test_every_dated_essay_is_listed_once_by_the_day_it_was_first_published(self) -> None:
        rows = L.latest_articles(CATALOG)
        want = {f"{p}/{f['slug']}/": f["date_published"] for p, fs in CATALOG["pillars"].items() for f in fs if f.get("date_published")}
        want.update({f"essays/{e['slug']}/": e.get("published") or e["date"] for e in ESSAYS})
        got = {r["path"]: r["date"] for r in rows}
        self.assertEqual(len(got), len(rows), "an essay is listed twice")
        self.assertEqual({k: v for k, v in got.items() if k in want}, want)
        self.assertEqual(set(got) - set(want), {f"{B.SPECIAL_FEATURES[s]}/{s}/" for s in L.CLASSIC_TITLES} | {f"space/{s['slug']}/" for s in SPACE_FOLIOS})
        self.assertEqual([r["date"] for r in rows], sorted((r["date"] for r in rows), reverse=True))

    def test_a_revision_does_not_make_an_old_essay_new(self) -> None:
        revised = json.loads(json.dumps(CATALOG))
        for folios in revised["pillars"].values():
            for f in folios:
                f["date_redated"] = "2099-01-01"
        self.assertEqual(L.latest_articles(revised), L.latest_articles(CATALOG))
        # The same for the essays across scales, whose "date" is the day of the last revision, and for the classics.
        before = L.latest_articles(CATALOG)
        dated = [e for e in ESSAYS if e.get("published")]
        self.assertGreater(len(dated), 10)
        from folios.classics import cc01
        with mock.patch.object(cc01, "DATE", "2099-01-01"):
            old = [e["date"] for e in dated]
            try:
                for e in dated:
                    e["date"] = "2099-01-01"
                self.assertEqual(L.latest_articles(CATALOG), before)
                self.assertNotIn("2099-01-01", {first_published(e) for e in dated})
            finally:
                for e, d in zip(dated, old):
                    e["date"] = d

    def test_structured_data_gives_the_day_of_first_publication(self) -> None:
        for e in ESSAYS:
            text = page(f"essays/{e['slug']}")
            self.assertEqual(set(re.findall(r'"datePublished": ?"([^"]+)"', text)), {first_published(e)}, e["code"])
            self.assertEqual(set(re.findall(r'"dateModified": ?"([^"]+)"', text)), {e["date"]}, e["code"])

    def test_a_newer_essay_goes_to_the_top_without_editing_the_order(self) -> None:
        added = json.loads(json.dumps(CATALOG))
        added["pillars"]["math"][0]["date_published"] = "2099-01-01"
        self.assertEqual(L.latest_articles(added)[0]["slug"], added["pillars"]["math"][0]["slug"])

    def test_page_shows_the_list_in_both_languages(self) -> None:
        rows = L.latest_articles(CATALOG)
        for lang in LANGS:
            main = re.search(r"<main\b.*?</main>", page(lang + "latest"), re.S).group(0)
            self.assertEqual(hrefs(main, "tp-latest-title"), ["../" + r["path"] for r in rows], lang)
            for r in rows:
                self.assertTrue((SRC / lang / r["path"] / "index.html").is_file(), r["path"])
                for key in ("title", "line"):
                    self.assertIn(">" + html.escape(r[f"{key}_es" if lang else f"{key}_en"], quote=False).replace("'", "&#x27;" if not lang else "'") + "<",
                                  main, f"{lang}{r['path']} {key}")
            self.assertIn("<h1 id=\"latest-heading\"", main)
            self.assertIn(">Ensayos nuevos</h1>" if lang else ">Latest essays</h1>", main)

    def test_dates_are_written_out(self) -> None:
        self.assertEqual(L.date_words("2026-12-05"), ("December 5, 2026", "5 de diciembre de 2026"))
        self.assertEqual(L.month_words("2026-10"), ("October 2026", "Octubre de 2026"))


class CoverStripTests(unittest.TestCase):
    def test_the_four_newest_sit_right_under_the_hero(self) -> None:
        newest = [r["path"] for r in L.latest_articles(CATALOG)[:4]]
        for lang in LANGS:
            text = page(lang)
            strip = re.search(r'<section class="tp-newest".*?</section>', text, re.S).group(0)
            self.assertEqual(hrefs(strip, "tp-latest-title"), ["./" + p for p in newest], lang)
            self.assertIn('href="./latest/"', strip)
            order = [text.index(x) for x in ('class="tp-cover-hero"', 'class="tp-newest"', 'class="tp-cover-space"', 'class="fa-hub-callout"', 'id="tp-featured-edition-desk"')]
            self.assertEqual(order, sorted(order), lang)


class SectionTests(unittest.TestCase):
    def test_every_essay_has_a_section_and_its_page_marks_it(self) -> None:
        for e in ESSAYS:
            self.assertIn(e.get("pillar"), CATALOG["pillars"], e["code"])
            for lang in LANGS:
                nav = re.search(r'<nav class="tp-nav".*?</nav>', page(f"{lang}essays/{e['slug']}"), re.S).group(0)
                self.assertEqual(re.findall(r'data-tp-nav="(\w+)"[^>]* aria-current="page"', nav), [e["pillar"]], e["code"])

    def test_each_section_hub_lists_its_own_essays_and_no_others(self) -> None:
        for pillar in CATALOG["pillars"]:
            want = [f"../essays/{e['slug']}/" for e in newest_first() if e["pillar"] == pillar]
            for lang in LANGS:
                block = re.search(r'<section class="tp-cross-scale-showcase".*?</section>', page(lang + pillar), re.S).group(0)
                self.assertEqual(hrefs(block, "tp-rack-card tp-essay-card"), want, lang + pillar)

    def test_essay_hub_lists_every_essay_newest_first(self) -> None:
        for lang in LANGS:
            main = re.search(r"<main\b.*?</main>", page(lang + "essays"), re.S).group(0)
            got = [h.rstrip("/").rsplit("/", 1)[1] for h in hrefs(main, "tp-rack-card tp-essay-card")]
            self.assertEqual(got, [e["slug"] for e in newest_first()], lang)
            self.assertIn(f'class="tp-cta tp-cta-primary" href="{newest_first()[0]["slug"]}/"', main)


class ContentsTests(unittest.TestCase):
    def _dialog(self, path: str) -> str:
        return re.search(r'<dialog id="tp-contents".*?</dialog>', page(path), re.S).group(0)

    def test_essays_come_right_after_the_four_sections_newest_first(self) -> None:
        dialog = self._dialog("math/m01")
        heads = re.findall(r'<section class="tp-contents-bounties" aria-label="([^"]+)"', dialog)
        self.assertEqual(heads[0], "Essays across scales")
        self.assertIn('data-contents-group="essays"', dialog)
        raw_idx = (SRC / "modules" / "contents-index.mjs").read_text(encoding="utf-8")
        m_idx = re.search(r"export const CONTENTS_INDEX = (\[.*\]);\s*\Z", raw_idx, re.S)
        self.assertIsNotNone(m_idx)
        rows = json.loads(m_idx.group(1))
        slugs = [r["path"].rstrip("/").rsplit("/", 1)[1] for r in rows if r["group"] == "essays"]
        self.assertEqual(slugs, [e["slug"] for e in newest_first()])

    def test_search_box_speaks_the_language_of_the_page_without_scripts(self) -> None:
        for path, hint, label in (("", "Search all essays", "Search essays, bounties and tools"),
                                  ("es-mx/", "Buscar en todos los ensayos", "Buscar ensayos, retos y herramientas")):
            box = re.search(r'<input id="tp-contents-search"[^>]*>', page(path)).group(0)
            self.assertIn(f' placeholder="{hint}"', box)
            self.assertIn(f' aria-label="{label}"', box)

    def test_search_ignores_capitals_and_accents(self) -> None:
        from tests.test_a01_solver_parity import _find_node_cmd

        node = _find_node_cmd()
        if not node:
            self.skipTest("no Node.js")
        cmd, env = node
        url = (SRC / "modules" / "folio-router.mjs").as_uri()
        code = f'import("{url}").then(m => console.log(["CALEFACCIÓN", "Órbita", "montaña"].map(m.foldText).join(" ")))'
        out = subprocess.run([*cmd, "-e", code], capture_output=True, text=True, encoding="utf-8", env=env, timeout=60)
        self.assertEqual(out.stdout.strip(), "calefaccion orbita montana", out.stderr[-400:])

    def test_dialog_and_footer_labels_are_translated(self) -> None:
        for path in ("es-mx/", "es-mx/latest", "es-mx/math/m01"):
            text = page(path)
            for english in ("City tools", "Engineering specials", "Architecture specials", "Time and Gravity steps", "Footer"):
                self.assertNotIn(f' aria-label="{english}"', text, path)

    def test_everyday_words_find_the_newest_stories(self) -> None:
        raw_idx = (SRC / "modules" / "contents-index.mjs").read_text(encoding="utf-8")
        m_idx = re.search(r"export const CONTENTS_INDEX = (\[.*\]);\s*\Z", raw_idx, re.S)
        self.assertIsNotNone(m_idx)
        by_path = {r["path"]: r["search"] for r in json.loads(m_idx.group(1))}
        for path, words in (("engineering/e18/", ("heating", "calefacción")),
                            ("essays/bigger-cooler-cools-less/", ("fan", "ventilador", "heat exchanger")),
                            ("essays/satellite-that-never-set/", ("orbit", "órbita", "gps")),
                            ("essays/air-pressure-rises-as-you-climb/", ("mountain", "montaña")),
                            ("essays/fracture-size-effect-fatigue-sieve/", ("crack", "grieta", "fatigue"))):
            for word in words:
                self.assertIn(word, by_path[path], path)


if __name__ == "__main__":
    unittest.main()
