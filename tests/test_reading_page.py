#!/usr/bin/env python3
"""The reading page (Law 25): play before proof, no quizzes, word lists only where written, one real next-article link."""
from __future__ import annotations

import html
import contextlib
import io
import json
import re
import sys
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))

from folio_puzzles_data import FOLIO_PUZZLES  # noqa: E402
from folios import BOUNTY_FOLIOS, LONGFORM, TOOLCHAIN_FOLIOS  # noqa: E402
from folios.learning_tools_meta import LEARNING_TOOLS_META  # noqa: E402
from folios.learning_tools_remaining import NO_WORD_LIST  # noqa: E402
from folios.magazine_css import MAGAZINE_CSS  # noqa: E402
from folios.next_card import first_sentence, next_nav  # noqa: E402

QUIZ = re.compile(
    r"data-(?:lt-(?:poe|checks|worked)|cs-predict|tg-predict)|tp-essay-predict|tp-lt-(?:poe|checks|worked|choice|verdict|study|leitner)"
    r"|tg-predict|initPredict|Predict before|Predice antes de", re.I)
USTED = re.compile(r"\b(usted|ustedes|vosotros|vuestro|vuestra|ordenador|fichero|grifo)\b", re.I)
SECTIONS = {"e": "engineering", "a": "architecture", "p": "physics", "m": "math", "b": "bounties", "x": "toolchain"}
TOY_FIRST = {"e18"}


def quiz_marks(text: str) -> list[str]:
    return sorted({m.group(0) for m in QUIZ.finditer(text)})


def order_errors(text: str, slug: str) -> list[str]:
    """The drawing, then the toy, then the words, then the proof, then the data lab."""
    marks = ["tp-distill-figure", f'data-playground-slug="{slug}"', f'data-lt-gloss="{slug}"', "tp-proof-spine",
             f'id="act3-heading-{slug}"', f'data-deep-lab-slug="{slug}"']
    if slug in TOY_FIRST:
        marks[0], marks[1] = marks[1], marks[0]
    at = [text.find(m) for m in marks]
    present = [(m, i) for m, i in zip(marks, at) if i >= 0]
    return [f"missing {m}" for m, i in zip(marks, at) if i < 0] + [
        f"{m1} must come before {m2}" for (m1, i1), (m2, i2) in zip(present, present[1:]) if i1 > i2]


class ReadingPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pages = {p.relative_to(SRC).as_posix(): p.read_text(encoding="utf-8") for p in SRC.rglob("index.html")}
        cls.articles = {k: v for k, v in cls.pages.items() if 'class="tp-next"' in v}

    def test_no_quiz_is_left_anywhere(self) -> None:
        self.assertEqual({k: q for k, v in self.pages.items() if (q := quiz_marks(v))}, {})
        for path in [*SRC.glob("*.css"), *(SRC / "modules").glob("*.mjs"), *(ROOT / "skills").rglob("SKILL.md"), *ROOT.glob("*/README.md")]:
            self.assertEqual(quiz_marks(path.read_text(encoding="utf-8")), [], path)
        for slug, entry in LEARNING_TOOLS_META.items():
            self.assertLessEqual(set(entry), {"slug", "folio_id", "glossary"}, slug)
        self.assertTrue(quiz_marks('<section data-lt-poe="e01">'))  # the check can fail

    def test_word_lists_are_the_pages_own_and_name_the_right_article(self) -> None:
        self.assertLessEqual(len(NO_WORD_LIST), 35)  # may only go down
        for slug, entry in LEARNING_TOOLS_META.items():
            if slug in NO_WORD_LIST:
                self.assertEqual(entry, {"slug": slug})
                continue
            self.assertGreaterEqual(len(entry["glossary"]), 4, slug)
            for word in entry["glossary"]:
                self.assertTrue(word["term_en"] and word["term_es"], slug)
                self.assertTrue(word["plain_en"] and word["plain_es"], slug)
                self.assertNotEqual(word["plain_en"], word["plain_es"], slug)
                self.assertIsNone(USTED.search(word["term_es"] + " " + word["plain_es"]), f"{slug}: {word['plain_es']}")
        seen_en, seen_es = set(), set()
        for path, text in self.pages.items():
            m = re.search(r'data-learning-tools="([^"]+)">(.*?)</script>', text, re.S)
            if not m:
                continue
            slug, data = m.group(1), json.loads(m.group(2))
            (seen_es if path.startswith("es-mx/") else seen_en).add(slug)
            self.assertEqual(data, LEARNING_TOOLS_META[slug], path)
            self.assertEqual(f'data-lt-gloss="{slug}"' in text, slug not in NO_WORD_LIST, path)
            if "folio_id" in data:
                header = re.sub(r"<[^>]+>", " ", text.split("<main", 1)[1].split("<h1", 1)[0])
                self.assertEqual(re.findall(r"\b(?:ES|[EAPMTBXG])\.\d\d\b", header)[-1], data["folio_id"], path)
        self.assertEqual(seen_en, set(LEARNING_TOOLS_META))
        self.assertEqual(seen_es, set(LEARNING_TOOLS_META))

    def test_play_comes_before_proof(self) -> None:
        checked = 0
        essay_checked = 0
        for slug in LEARNING_TOOLS_META:
            if re.fullmatch(r"[eapmbx]\d\d", slug):
                for lang in ("", "es-mx/"):
                    self.assertEqual(order_errors(self.pages[f"{lang}{SECTIONS[slug[0]]}/{slug}/index.html"], slug), [], lang + slug)
                    checked += 1
            elif slug not in NO_WORD_LIST and f"essays/{slug}/index.html" in self.pages:
                for lang in ("", "es-mx/"):
                    txt = self.pages[f"{lang}essays/{slug}/index.html"]
                    pg_i = txt.find(f'data-playground-slug="{slug}"')
                    gl_i = txt.find(f'data-lt-gloss="{slug}"')
                    dl_i = txt.find(f'data-deep-lab-slug="{slug}"')
                    self.assertTrue(0 <= pg_i < gl_i < dl_i, f"{lang}{slug}: {pg_i}, {gl_i}, {dl_i}")
                    essay_checked += 1
        self.assertEqual(checked, 2 * 83)
        self.assertGreaterEqual(essay_checked, 2 * 4)
        bad_order = (
            'tp-proof-spine tp-distill-figure data-playground-slug="e01" '
            'data-lt-gloss="e01" id="act3-heading-e01" data-deep-lab-slug="e01"'
        )
        errs = order_errors(bad_order, "e01")
        self.assertTrue(any("must come before" in e for e in errs), errs)

    def test_one_next_link_that_says_what_it_opens(self) -> None:
        self.assertGreaterEqual(len(self.articles), 2 * 119)
        for path, text in self.articles.items():
            nav = re.search(r'<nav class="tp-next".*?</nav>', text, re.S).group(0)
            self.assertEqual(text.count('class="tp-next-card"'), 1, path)
            self.assertNotIn("aria-disabled", nav, path)
            card = re.search(r'<a class="tp-next-card"[^>]*href="([^"]+)".*?</a>', nav, re.S)
            target = ((SRC / path).parent / card.group(1).split("?")[0] / "index.html").resolve()
            self.assertTrue(target.is_file(), f"{path}: {card.group(1)}")
            self.assertNotEqual(target, (SRC / path).resolve(), path)
            if 'rel="next"' in nav:
                self.assertRegex(nav, r'tp-next-line"[^>]*>[^<]{10,}<', path)
            title = re.search(r'tp-next-title"[^>]*>([^<]+)<', nav).group(1)
            self.assertGreater(len(title.strip()), 3, path)
            for word in ("('", "None", "&#x27;,"):
                self.assertNotIn(word, nav, path)
            for src in re.findall(r'<img[^>]* src="([^"?]+)', nav):
                self.assertTrue(((SRC / path).parent / src).is_file(), f"{path}: {src}")
                self.assertIn('alt=""', nav, path)
            if path.startswith("es-mx/"):
                self.assertRegex(html.unescape(nav), r"Sigue en|Siguiente ensayo|Fin de", path)

    def test_the_story_comes_before_the_apparatus(self) -> None:
        """The deck is the card sentence; "Why it matters" is a stated consequence or absent, never the analogy again;
        the next article comes before the sources; no act heading is the shared Spanish filler."""
        lines = json.loads((ROOT / "data" / "next-lines.json").read_text(encoding="utf-8"))
        seen = 0
        for path, text in self.articles.items():
            slug = path.split("/")[-2]
            if slug not in LONGFORM:
                continue
            seen += 1
            hero = re.search(r'<section class="tp-hero">.*?</section>', text, re.S).group(0)
            deck = html.unescape(re.search(r'class="tp-standfirst" data-en="([^"]*)"', hero).group(1))
            self.assertEqual(deck, lines[slug]["en"], path)
            if slug != "m12":
                self.assertEqual("tp-why-matters-lead" in hero, bool(LONGFORM[slug].get("why_it_matters")), path)
            self.assertLess(text.index('class="tp-next"'), text.index(f'id="act5-heading-{slug}"'), path)
            self.assertGreater(text.index('class="tp-next"'), text.index(f'id="act4-heading-{slug}"'), path)
            caption = re.search(r'<figcaption class="tp-editorial-caption">(.*?)<details', text, re.S)
            if caption:
                self.assertRegex(caption.group(1), r"AI-generated illustration.*Ilustración generada con IA", path)
            self.assertNotIn("Extra-Easy Explanation", text, path)
            self.assertNotRegex(text, r'tp-plain-bridge-box.{0,400}?<p data-en="In plain words', path)
        self.assertEqual(seen, 2 * len(LONGFORM))

    def test_a_short_citation_never_loses_its_source(self) -> None:
        import build_longform_folios as B
        full = B.linkify_citations("Peck (1969, DOI 10.1000/abc) measured it.")
        short = B.story_cites(full, B.linkify_citations("Peck. DOI 10.1000/abc"))
        self.assertIn('href="https://doi.org/10.1000/abc"', short)
        self.assertIn('aria-label="DOI 10.1000/abc"', short)
        self.assertNotIn(">DOI 10.1000/abc<", short)
        self.assertEqual(B.story_cites(full, "a list without it"), full)

    def test_the_counts_on_the_about_page_match_the_disk(self) -> None:
        rows = {c["id"]: c for c in json.loads((SRC / "data" / "about-evidence.json").read_text(encoding="utf-8"))["sentences"]}
        self.assertEqual(int(rows["s6"]["value"]), len(list((ROOT / "skills").rglob("*SKILL.md"))))
        self.assertEqual(int(rows["s7"]["value"]), len(LONGFORM))

    def test_the_last_article_points_to_the_section_page(self) -> None:
        nav = next_nav(section_en="Physics", section_es="Física", index_href="../", all_en="All", all_es="Todos", nxt=None, prev=None)
        self.assertNotIn('rel="next"', nav)
        self.assertEqual(nav.count("<a "), 1)
        self.assertEqual(first_sentence("a tall flue pulls smoke up. It needs no fan."), "A tall flue pulls smoke up.")
        self.assertEqual(first_sentence("only a fragment"), "")
        self.assertEqual(first_sentence(("two", "parts")), "")

    def test_the_look_has_no_force_and_no_round_boxes(self) -> None:
        self.assertNotIn("!important", MAGAZINE_CSS)
        self.assertNotRegex(MAGAZINE_CSS, r"border-radius: (?!0;)")
        shadows = re.findall(r"box-shadow: ([^;]+);", MAGAZINE_CSS)
        self.assertEqual({s for s in shadows if s != "none" and not s.startswith("inset 0 -2px 0")}, set())
        layers = re.search(r"@layer ([^;{]+);", (SRC / "styles.css").read_text(encoding="utf-8")).group(1)
        self.assertEqual(layers.split(", ")[-1], "magazine")
        self.assertIn(MAGAZINE_CSS.strip()[:200], (SRC / "informatico.css").read_text(encoding="utf-8"))

    def test_no_review_is_claimed_that_the_page_cannot_show(self) -> None:
        for path, text in self.pages.items():
            self.assertNotRegex(text, r'tp-council-verdict"[^>]*>(?:Approved|Aprobado por)', path)

    def test_every_article_has_its_own_next_sentence_in_both_languages(self) -> None:
        lines = json.loads((ROOT / "data" / "next-lines.json").read_text(encoding="utf-8"))
        self.assertEqual(set(lines), set(LONGFORM))
        for slug, two in lines.items():
            self.assertEqual(sorted(two), ["en", "es"], slug)
            for text in two.values():
                self.assertTrue(6 <= len(text.split()) <= 30 and text.endswith((".", "?")), f"{slug}: {text}")
                self.assertNotRegex(text, r"^(But|Yet|And|Pero|Sin embargo|Everyday analogy|Analog)", slug)
            self.assertIsNone(USTED.search(two["es"]), slug)

    def test_a_planted_run_that_crashes_is_not_called_a_catch(self) -> None:
        import standalone_checkers as C
        for error, last in ((NameError("gone"), "BROKEN"), (ZeroDivisionError(), "BROKEN"), (AssertionError("wrong"), "FAIL, as it should")):
            scope = {"TITLE": "", "PAGE": "", "NOT_CHECKED": "", "EXPECTED": [], "main": mock.Mock(side_effect=error)}
            exec("import contextlib, io, json, sys\n" + C.REPORT, scope)
            out = io.StringIO()
            with mock.patch.object(sys, "argv", ["x", "--planted-defect"]), contextlib.redirect_stdout(out):
                scope["report"]()
            self.assertTrue(out.getvalue().strip().splitlines()[-1].startswith(last), out.getvalue())

    def test_spanish_timelines_are_in_spanish_and_say_the_same(self) -> None:
        rows = {s: [" — ".join(r[1:]) for r in d["chronology"]] for s, d in [
            *LONGFORM.items(), *((b["slug"], b) for b in BOUNTY_FOLIOS), *((x["slug"], x) for x in TOOLCHAIN_FOLIOS)]}
        spanish = json.loads((ROOT / "data" / "chronology-es.json").read_text(encoding="utf-8"))
        self.assertEqual({s: set(r) for s, r in rows.items()}, {s: set(d) for s, d in spanish.items()}, "translate the changed lines")
        for slug, lines in spanish.items():
            for en, es in lines.items():
                self.assertNotEqual(en, es, slug)
                self.assertEqual(sorted(re.findall(r"\d+", en)), sorted(re.findall(r"\d+", es)), slug)
                self.assertIsNone(USTED.search(es), es)
        page = html.unescape(self.pages["es-mx/engineering/e06/index.html"])
        self.assertNotIn("introduces the earthquake response spectrum", page)
        self.assertIn(spanish["e06"][rows["e06"][0]], page)

    def test_the_script_is_safe_and_loaded(self) -> None:
        js = (SRC / "modules" / "learning-tools.mjs").read_text(encoding="utf-8")
        self.assertNotRegex(js, r"\.(?:innerHTML|outerHTML|style\.)|insertAdjacentHTML|document\.write")
        self.assertIn("initLearningTools(scope);", (SRC / "modules" / "main.mjs").read_text(encoding="utf-8"))
        self.assertIn(f"TOTAL_PUZZLE_TARGETS = {len(FOLIO_PUZZLES)}", (SRC / "modules" / "folio-puzzle.mjs").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
