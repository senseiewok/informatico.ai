#!/usr/bin/env python3
"""Plain headlines (magazine pass, phase 3, 2026-11-28).

Every essay a first-time reader meets on a card has a short plain headline above its technical title, in English
and es-MX, kept in tools/folios/headlines.py with a sentence from the essay that carries it. This file holds:

- the data: one entry for each of the 72 in-scope essays and none besides; length limits; the words a headline may
  not use; no duplicates; English and Spanish differ; a headline is not the SEO title or the technical title; at
  most half are grammatical questions;
- the grounding: each support is found word for word in the visible text of the built essay page in its own
  language, inside the plain-words box, the subtitle or the <h1>, and is not itself a hype sentence;
- the surfaces: cards, cover fronts, This week's essay / Read next and the Contents list show the headline with
  the technical title kept beneath or in search; an essay page shows the headline as a line above its <h1>;
- what must not move: the <h1>, <title>, og:title and JSON-LD headline of every essay.

Whether a support really entails its headline is a reading judgment that no test here makes.
The pages are read with html.parser (the Node tree from tests/test_magazine_cover.py), never with regex tag filters.
"""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

from tests.test_magazine_cover import Node, page

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))
import build_longform_folios as B  # noqa: E402
from folios.headlines import EN_MAX, ES_MAX, HEADLINES, SUPPORT_MIN  # noqa: E402
from folios.seo_copy import BOUNTY_SEO, BRAND, FOLIO_SEO, TOOLCHAIN_SEO  # noqa: E402

LANGS = (("en", ""), ("es", "es-mx/"))

# slug -> section folder, read from the builder's own registries (not from the headline file).
SECTION_OF: dict[str, str] = {f["slug"]: pillar for pillar, folios in B.NEW_FOLIOS.items() for f in folios}
SECTION_OF.update({b["slug"]: "bounties" for b in B.BOUNTY_FOLIOS})
SECTION_OF.update({t["slug"]: "toolchain" for t in B.TOOLCHAIN_FOLIOS})
SEO_OF = {**FOLIO_SEO, **BOUNTY_SEO, **TOOLCHAIN_SEO}

# Words a headline may not use. Hype and promises first, then health claims, prize words that could read as won,
# superlatives, and "you can build/design/certify".
BANNED_EN = re.compile(
    r"\b(?:revolutionary|breakthroughs?|secrets?|magic(?:al)?|unlock(?:s|ed|ing)?|game-changing|finally|solved|"
    r"proves?|proven|guarantees?|guaranteed|safe|safely|safest|never\s+fails?|democrati[sz]\w*|the\s+truth\s+about|"
    r"cures?|cured|treatments?|therap(?:y|ies)|medicines?|patients?|diseases?|healthy|health|"
    r"prizes?|awards?|bount(?:y|ies)|winners?|wins?|won|winning|xprize|"
    r"first|only|best|"
    r"you\s+can\s+(?:build|design|certify))\b",
    re.I,
)
BANNED_ES = re.compile(
    r"\b(?:revolucionari[oa]s?|secret[oa]s?|mágic[oa]s?|magia|desbloque\w*|por\s+fin|finalmente|resuelt[oa]s?|"
    r"demuestran?|demostrad[oa]s?|garantizan?|garantizad[oa]s?|segur[oa]s?|nunca\s+fallan?|democratiz\w*|"
    r"la\s+verdad\s+sobre|"
    r"curas?|curan?|tratamientos?|terapias?|medicinas?|medicamentos?|pacientes?|enfermedad(?:es)?|salud|"
    r"premios?|galard\w*|ganador(?:a|es|as)?|gan[óa]|ganan|xprize|"
    r"primer[oa]?s?|únic[oa]s?|mejor(?:es)?|"
    r"puedes\s+(?:construir|diseñar|certificar)|ustedes)\b",
    re.I,
)
# A support sentence may hedge or negate ("no tool guarantees ..."), but it may not be a hype sentence itself.
SUPPORT_HYPE = re.compile(
    r"\b(?:secret\w*|magic\w*|mágic\w*|magia|democrati[sz]\w*|safe|safely|segur[oa]s?|unlock\w*|desbloque\w*|"
    r"revolution\w*|revolucionari\w*|breakthrough\w*|game-changing|indestructible)\b",
    re.I,
)
FOLIO_CODE = re.compile(r"\b(?:[AEMPBXT]|CC|ES)\.\d{2}\b")
FORMULA = re.compile(r"[=^√∑Σ∂≤≥≈→←±×÷_{}<>|\\]|\d\s*[·/]\s*\d")
ALL_CAPS = re.compile(r"\b[A-Z][A-Z0-9]+\b")
HOUSEHOLD_ACRONYMS = {"DNA", "GPS", "TV"}
# Written with a digit, so not caught as an all-caps token; allowed as a household word.
HOUSEHOLD_TERMS = {"3D"}
# Proper names a sentence-case headline may capitalise after its first word.
PROPER_NAMES = {"Heinz", "Isler"}


def is_question(text: str) -> bool:
    return text.endswith("?")


def essay_rel(slug: str, prefix: str) -> str:
    return f"{prefix}{SECTION_OF[slug]}/{slug}/index.html"


def hero(slug: str, prefix: str) -> Node:
    mount = page(essay_rel(slug, prefix)).by_id("tp-folio-mount")
    return mount.find("section", "tp-hero")


def support_zones(slug: str, prefix: str) -> list[str]:
    """The visible text of the three places a support may be quoted from: the technical <h1>, the subtitle and
    the plain-words box. Entities are already unescaped by the parser; whitespace is collapsed."""
    root = page(essay_rel(slug, prefix))
    mount = root.by_id("tp-folio-mount")
    zones = [n.text() for n in root.find_all("h1")]
    zones += [n.text() for n in hero(slug, prefix).find_all("p", "tp-standfirst")]
    zones += [n.text() for n in mount.find_all("div", "tp-plain-bridge-box")]
    return zones


class HeadlineDataTests(unittest.TestCase):
    def test_every_in_scope_essay_has_an_entry_and_nothing_else_does(self) -> None:
        self.assertEqual(len(SECTION_OF), 72)
        self.assertEqual(sorted(HEADLINES), sorted(SECTION_OF))
        counts = {s: sum(1 for v in SECTION_OF.values() if v == s) for s in set(SECTION_OF.values())}
        self.assertEqual(counts["bounties"], 6)
        self.assertEqual(counts["toolchain"], 8)
        self.assertEqual(sum(n for s, n in counts.items() if s not in ("bounties", "toolchain")), 58)
        for slug, entry in HEADLINES.items():
            self.assertEqual(sorted(entry), ["headline_en", "headline_es", "support_en", "support_es"], slug)
            for key, value in entry.items():
                self.assertEqual(value, value.strip(), f"{slug}.{key}")
                self.assertNotIn("  ", value, f"{slug}.{key}")

    def test_length_and_shape(self) -> None:
        for slug, entry in HEADLINES.items():
            en, es = entry["headline_en"], entry["headline_es"]
            self.assertLessEqual(len(en), EN_MAX, f"{slug}: {en!r}")
            self.assertLessEqual(len(es), ES_MAX, f"{slug}: {es!r}")
            for text in (en, es):
                self.assertGreaterEqual(len(text.split()), 3, f"{slug}: {text!r}")
                self.assertLessEqual(text.count(":"), 1, f"{slug}: colon stacking in {text!r}")
                self.assertIsNone(FOLIO_CODE.search(text), f"{slug}: folio code in {text!r}")
                self.assertIsNone(FORMULA.search(text), f"{slug}: formula in {text!r}")
                self.assertFalse(text.endswith((".", "!", "…", "...")), f"{slug}: {text!r}")
                self.assertNotIn("!", text, slug)
                for token in ALL_CAPS.findall(text):
                    self.assertIn(token, HOUSEHOLD_ACRONYMS, f"{slug}: acronym {token!r} in {text!r}")
                # Sentence case: after the first word, only a listed proper name starts with a capital.
                for word in re.findall(r"\w+", text)[1:]:
                    if word not in HOUSEHOLD_TERMS and any(ch.isupper() for ch in word):
                        self.assertIn(word, PROPER_NAMES, f"{slug}: {word!r} capitalised in {text!r}")
            self.assertEqual((EN_MAX, ES_MAX, SUPPORT_MIN), (48, 56, 40))

    def test_spanish_question_marks_open_and_close(self) -> None:
        for slug, entry in HEADLINES.items():
            es = entry["headline_es"]
            self.assertEqual(es.startswith("¿"), es.endswith("?"), f"{slug}: {es!r}")
            self.assertEqual(es.count("¿"), es.count("?"), f"{slug}: {es!r}")
            self.assertNotIn("¿", entry["headline_en"], slug)
            self.assertLessEqual(entry["headline_en"].count("?"), 1, slug)

    def test_no_banned_word_in_any_headline(self) -> None:
        for slug, entry in HEADLINES.items():
            for text in (entry["headline_en"], entry["headline_es"]):
                # A headline is checked against both lists: a borrowed word is still the same promise.
                for pattern in (BANNED_EN, BANNED_ES):
                    hit = pattern.search(text)
                    self.assertIsNone(hit, f"{slug}: {hit.group(0) if hit else ''!r} in {text!r}")

    def test_the_word_lists_catch_planted_headlines(self) -> None:
        planted_en = (
            "The secret of the stone arch", "Arches, finally solved", "A proof that guarantees the lock",
            "How to build a safe vault", "The first roof that cools itself", "A prize-winning concrete slab",
            "You can design a vault today", "The truth about bridges", "A cure for cracked concrete",
            "The only way to pump concrete", "A breakthrough in number theory", "Magic paint for cars",
        )
        planted_es = (
            "El secreto del arco de piedra", "Un problema por fin resuelto", "La prueba que garantiza el candado",
            "Cómo hacer una bóveda segura", "El primer techo que se enfría solo", "La losa que ganó un premio",
            "Puedes diseñar una bóveda hoy", "La verdad sobre los puentes", "Un tratamiento para el concreto",
            "El único modo de bombear concreto", "Pintura mágica para autos", "Imaginen ustedes un canal ruidoso",
        )
        for text in planted_en:
            self.assertIsNotNone(BANNED_EN.search(text), text)
        for text in planted_es:
            self.assertIsNotNone(BANNED_ES.search(text), text)
        for text in ("The secret blueprint", "kept safely upright", "Esta herramienta democratiza ese cálculo"):
            self.assertIsNotNone(SUPPORT_HYPE.search(text), text)
        self.assertIsNotNone(FOLIO_CODE.search("E.07 and the wind"))
        self.assertIsNotNone(FORMULA.search("Why E = mc squared"))

    def test_no_duplicates_and_the_two_languages_differ(self) -> None:
        for key in ("headline_en", "headline_es"):
            seen: dict[str, str] = {}
            for slug, entry in HEADLINES.items():
                folded = entry[key].casefold()
                self.assertNotIn(folded, seen, f"{slug} repeats {seen.get(folded)}: {entry[key]!r}")
                seen[folded] = slug
        every = [e[k].casefold() for e in HEADLINES.values() for k in ("headline_en", "headline_es")]
        self.assertEqual(len(every), len(set(every)), "an English headline equals a Spanish one")
        for slug, entry in HEADLINES.items():
            self.assertNotEqual(entry["headline_en"].casefold(), entry["headline_es"].casefold(), slug)

    def test_a_headline_is_not_the_seo_title_or_the_technical_title(self) -> None:
        for slug, entry in HEADLINES.items():
            seo_en, _d_en, seo_es, _d_es = SEO_OF[slug]
            h1 = hero(slug, "").find("h1")
            for text in (entry["headline_en"], entry["headline_es"]):
                for other in (seo_en, seo_es, h1.attrs["data-en"], h1.attrs["data-es"]):
                    self.assertNotEqual(text.casefold(), other.casefold(), slug)

    def test_at_most_half_are_grammatical_questions(self) -> None:
        for key in ("headline_en", "headline_es"):
            questions = [slug for slug, e in HEADLINES.items() if is_question(e[key])]
            self.assertLessEqual(len(questions), len(HEADLINES) // 2, f"{key}: {len(questions)} questions")
            self.assertGreater(len(questions), 0, key)


class HeadlineGroundingTests(unittest.TestCase):
    def test_each_support_is_word_for_word_on_its_own_language_page(self) -> None:
        for slug, entry in HEADLINES.items():
            for lang, prefix in LANGS:
                support = entry[f"support_{lang}"]
                self.assertGreaterEqual(len(support), SUPPORT_MIN, f"{slug} {lang}: support is too short")
                zones = support_zones(slug, prefix)
                self.assertGreaterEqual(len(zones), 3, f"{slug} {lang}: h1, subtitle and plain-words box expected")
                self.assertTrue(
                    any(support in zone for zone in zones),
                    f"{slug} {lang}: support is not in the h1, subtitle or plain-words box: {support!r}",
                )

    def test_a_support_is_not_found_on_the_other_language_page_by_accident(self) -> None:
        """The two supports are chosen independently: each belongs to its own language's page."""
        for slug, entry in HEADLINES.items():
            self.assertNotEqual(entry["support_en"], entry["support_es"], slug)
            self.assertFalse(any(entry["support_es"] in z for z in support_zones(slug, "")), f"{slug}: es support on the EN page")
            self.assertFalse(any(entry["support_en"] in z for z in support_zones(slug, "es-mx/")), f"{slug}: en support on the es-MX page")

    def test_no_support_is_a_hype_sentence(self) -> None:
        for slug, entry in HEADLINES.items():
            for lang in ("en", "es"):
                hit = SUPPORT_HYPE.search(entry[f"support_{lang}"])
                self.assertIsNone(hit, f"{slug} {lang}: {hit.group(0) if hit else ''!r} in the support")

    def test_the_support_is_not_the_headline_quoting_itself(self) -> None:
        """The eyebrow is on the page too; a support must come from the essay, not from the headline line."""
        for slug in HEADLINES:
            for _lang, prefix in LANGS:
                eyebrow = hero(slug, prefix).find("p", "tp-headline-eyebrow")
                for zone_node in page(essay_rel(slug, prefix)).find_all("div", "tp-plain-bridge-box"):
                    self.assertNotIn(eyebrow, list(zone_node.walk()), slug)


class HeadlineSurfaceTests(unittest.TestCase):
    HUBS = [(f"{prefix}{rel}", lang) for lang, prefix in LANGS for rel in (
        "index.html", "engineering/index.html", "architecture/index.html", "physics/index.html", "math/index.html",
        "bounties/index.html", "toolchain/index.html",
    )]

    def _technical(self, slug: str) -> tuple[str, str]:
        h1 = hero(slug, "").find("h1")
        return h1.attrs["data-en"], h1.attrs["data-es"]

    def test_card_title_is_the_headline_and_the_technical_title_sits_beneath(self) -> None:
        seen: dict[str, int] = {}
        for rel, lang in self.HUBS:
            for card in page(rel).find_all("a", "tp-rack-card"):
                slug = card.attrs.get("data-folio-slug", "")
                title = card.find("strong", "tp-rack-title")
                dek = card.find("span", "tp-rack-dek")
                if slug not in HEADLINES:
                    # Classics, Time & Gravity and cross-scale cards keep their own title and deck.
                    self.assertNotIn("tp-rack-dek-tech", dek.classes if dek else [], f"{rel}: {slug}")
                    continue
                seen[slug] = seen.get(slug, 0) + 1
                entry = HEADLINES[slug]
                self.assertEqual(title.attrs["data-en"], entry["headline_en"], f"{rel}: {slug}")
                self.assertEqual(title.attrs["data-es"], entry["headline_es"], f"{rel}: {slug}")
                self.assertEqual(title.text(), entry[f"headline_{lang}"], f"{rel}: {slug}")
                self.assertEqual(dek.classes, ["tp-rack-dek", "tp-rack-dek-tech"], f"{rel}: {slug}")
                tech_en, tech_es = self._technical(slug)
                self.assertEqual((dek.attrs["data-en"], dek.attrs["data-es"]), (tech_en, tech_es), f"{rel}: {slug}")
                self.assertEqual(dek.text(), tech_es if lang == "es" else tech_en, f"{rel}: {slug}")
                order = [c.classes[0] for c in card.elements() if "tp-rack-thumb-wrap" not in c.classes]
                self.assertEqual(sorted(order), ["tp-rack-dek", "tp-rack-title", "tp-rack-top"], f"{rel}: {slug}")
        self.assertEqual(sorted(seen), sorted(HEADLINES))
        for slug, n in seen.items():
            # A pillar essay has a card on the cover and on its pillar hub; B and X essays on their own hub.
            self.assertEqual(n, 4 if SECTION_OF[slug] not in ("bounties", "toolchain") else 2, slug)

    def test_cover_fronts_for_open_problems_and_tools_lead_with_the_headline(self) -> None:
        seen = 0
        for rel, lang in self.HUBS:
            for card in page(rel).find_all("article", "tp-bounty-card"):
                link = card.find("h3", "tp-bounty-title").find("a")
                slug = link.attrs["href"].rstrip("/").rpartition("/")[2]
                if slug not in HEADLINES:
                    continue
                seen += 1
                entry = HEADLINES[slug]
                self.assertEqual((link.attrs["data-en"], link.attrs["data-es"]), (entry["headline_en"], entry["headline_es"]), f"{rel}: {slug}")
                self.assertEqual(link.text(), entry[f"headline_{lang}"], f"{rel}: {slug}")
                tech = card.find("p", "tp-bounty-tech")
                tech_en, tech_es = self._technical(slug)
                self.assertTrue(tech.attrs["data-en"].endswith(" · " + tech_en), f"{rel}: {slug}")
                self.assertTrue(tech.attrs["data-es"].endswith(" · " + tech_es), f"{rel}: {slug}")
                self.assertIs(card.elements()[card.elements().index(tech) - 1], link.parent, f"{rel}: {slug}")
        self.assertGreaterEqual(seen, 2 * 14 * 2)

    def test_this_weeks_essay_and_read_next_show_the_headline_for_in_scope_essays(self) -> None:
        in_scope = 0
        for rel, lang in (("index.html", "en"), ("es-mx/index.html", "es")):
            desk = page(rel).by_id("tp-featured-edition-desk")
            slides = desk.find_all("article", "tp-spotlight-slide")
            coming = desk.find_all("li", "tp-coming-item")
            self.assertEqual(len(slides), len(B.INFORMATICO_SPOTLIGHT_ROTATION))
            for slide, item_node, item in zip(slides, coming, B.INFORMATICO_SPOTLIGHT_ROTATION):
                slug = item["href"].strip("/").rpartition("/")[2]
                title = slide.find("h3", "tp-spotlight-slide-title").find("a")
                link = item_node.find("a", "tp-coming-title")
                slide_tech = slide.find("p", "tp-spotlight-tech")
                coming_tech = item_node.find("span", "tp-coming-tech")
                if slug in HEADLINES:
                    in_scope += 1
                    entry = HEADLINES[slug]
                    for node in (title, link):
                        self.assertEqual((node.attrs["data-en"], node.attrs["data-es"]), (entry["headline_en"], entry["headline_es"]), slug)
                        self.assertEqual(node.text(), entry[f"headline_{lang}"], slug)
                    for node in (slide_tech, coming_tech):
                        self.assertEqual((node.attrs["data-en"], node.attrs["data-es"]), (item["title_en"], item["title_es"]), slug)
                    # Beneath, not above: the technical line follows the title.
                    siblings = slide.find("div", "tp-spotlight-copy").elements()
                    self.assertEqual(siblings.index(slide_tech), siblings.index(title.parent) + 1, slug)
                else:
                    self.assertEqual(title.attrs["data-en"], item["title_en"], slug)
                    self.assertEqual(link.attrs["data-en"], item["title_en"], slug)
                    self.assertIsNone(slide_tech, slug)
                    self.assertIsNone(coming_tech, slug)
        self.assertGreaterEqual(in_scope, 2 * 3)

    def test_spotlight_titles_keeps_out_of_scope_titles(self) -> None:
        for item in B.INFORMATICO_SPOTLIGHT_ROTATION:
            shown = B.spotlight_titles(item)
            slug = item["href"].strip("/").rpartition("/")[2]
            if slug in HEADLINES:
                self.assertEqual(shown["title_en"], HEADLINES[slug]["headline_en"])
                self.assertEqual(shown["tech_es"], item["title_es"])
            else:
                self.assertEqual(shown, {"title_en": item["title_en"], "title_es": item["title_es"], "tech_en": "", "tech_es": ""})

    def test_contents_drawer_shows_the_headline_and_keeps_the_technical_title_searchable(self) -> None:
        pages = [
            ("index.html", "en"), ("es-mx/index.html", "es"), ("engineering/e07/index.html", "en"),
            ("es-mx/bounties/b01/index.html", "es"), ("toolchain/x03/index.html", "en"),
            ("timegravity/index.html", "en"), ("es-mx/classics/golf-gti/index.html", "es"),
            ("essays/index.html", "en"), ("toolchain/ai-loop/index.html", "en"), ("about/index.html", "en"),
        ]
        for rel, lang in pages:
            dialog = page(rel).by_id("tp-contents")
            self.assertIsNotNone(dialog, rel)
            seen = set()
            for item in dialog.find_all("li"):
                link = item.find("a")
                if link is None or "data-search" not in item.attrs:
                    continue
                slug = link.attrs["href"].rstrip("/").rpartition("/")[2]
                title = item.find("span", "tp-contents-title")
                if slug not in HEADLINES:
                    continue
                seen.add(slug)
                entry = HEADLINES[slug]
                self.assertEqual((title.attrs["data-en"], title.attrs["data-es"]), (entry["headline_en"], entry["headline_es"]), f"{rel}: {slug}")
                self.assertEqual(title.text(), entry[f"headline_{lang}"], f"{rel}: {slug}")
                search = item.attrs["data-search"]
                self.assertEqual(search, search.lower(), f"{rel}: {slug}")
                tech_en, tech_es = self._technical(slug)
                for needle in (tech_en, tech_es, entry["headline_en"], entry["headline_es"]):
                    self.assertIn(needle.lower(), search, f"{rel}: {slug}: {needle!r} is not searchable")
                self.assertIsNotNone(FOLIO_CODE.search(item.find("span", "tp-contents-id").text()), f"{rel}: {slug}")
            self.assertEqual(sorted(seen), sorted(HEADLINES), rel)

    def test_out_of_scope_drawer_titles_are_unchanged(self) -> None:
        dialog = page("index.html").by_id("tp-contents")
        titles = {t.attrs["data-en"] for t in dialog.find_all("span", "tp-contents-title")}
        for expected in (
            "One Brief, Eight Answers: the Golf GTI", "Wheels at the Corners: MINI to F56 JCW",
            "One Stone Forest, Eight Moves: La Sagrada Família",
        ):
            self.assertIn(expected, titles)
        for tg in B.TIMEGRAVITY_PAGES:
            self.assertIn(tg["title_en"], titles)

    def test_essay_page_has_the_headline_as_a_line_above_the_unchanged_h1(self) -> None:
        for slug, entry in HEADLINES.items():
            for lang, prefix in LANGS:
                rel = essay_rel(slug, prefix)
                root = page(rel)
                h1s = root.find_all("h1")
                self.assertEqual(len(h1s), 1, rel)
                h1 = h1s[0]
                kids = hero(slug, prefix).elements()
                eyebrow = kids[kids.index(h1) - 1]
                self.assertEqual((eyebrow.tag, eyebrow.classes), ("p", ["tp-headline-eyebrow"]), rel)
                self.assertEqual((eyebrow.attrs["data-en"], eyebrow.attrs["data-es"]), (entry["headline_en"], entry["headline_es"]), rel)
                self.assertEqual(eyebrow.text(), entry[f"headline_{lang}"], rel)
                self.assertNotIn("hidden", eyebrow.attrs, rel)
                self.assertNotIn("style", eyebrow.attrs, rel)
                self.assertEqual(len(root.find_all("p", "tp-headline-eyebrow")), 1, rel)
                # The technical <h1> still reads as it did.
                self.assertEqual(h1.text(), h1.attrs["data-es" if lang == "es" else "data-en"], rel)
                self.assertNotEqual(h1.text(), eyebrow.text(), rel)

    def test_h1_is_still_the_source_technical_title(self) -> None:
        for pillar, folios in B.NEW_FOLIOS.items():
            for f in folios:
                h1 = hero(f["slug"], "").find("h1")
                es_meta = B.get_folio_es_meta(f["slug"], f, f["colophon"])
                self.assertEqual(h1.attrs["data-en"], B.decf_title(f["title"]), f["slug"])
                self.assertEqual(h1.attrs["data-es"], B.decf_title(es_meta["title_es"]), f["slug"])
        for rec in list(B.BOUNTY_FOLIOS) + list(B.TOOLCHAIN_FOLIOS):
            h1 = hero(rec["slug"], "").find("h1")
            self.assertEqual((h1.attrs["data-en"], h1.attrs["data-es"]), (rec["title"], rec["title_es"]), rec["slug"])

    def test_title_og_title_and_json_ld_keep_the_seo_title(self) -> None:
        for slug, entry in HEADLINES.items():
            seo_en, _d_en, seo_es, _d_es = SEO_OF[slug]
            for lang, prefix in LANGS:
                rel = essay_rel(slug, prefix)
                root = page(rel)
                seo = seo_es if lang == "es" else seo_en
                self.assertEqual(root.find("title").text(), f"{seo} | {BRAND}", rel)
                og = next(m for m in root.find_all("meta") if m.attrs.get("property") == "og:title")
                self.assertEqual(og.attrs["content"], f"{seo} | {BRAND}", rel)
                ld = next(s for s in root.find_all("script") if s.attrs.get("type") == "application/ld+json")
                graph = json.loads("".join(c for c in ld.children if isinstance(c, str)))["@graph"]
                self.assertEqual(graph[0]["headline"], seo, rel)
                self.assertNotIn(entry[f"headline_{lang}"], json.dumps(graph, ensure_ascii=False), rel)

    def test_llms_txt_and_sitemap_do_not_carry_headlines(self) -> None:
        llms = (SRC / "llms.txt").read_text(encoding="utf-8")
        sitemap = (SRC / "sitemap.xml").read_text(encoding="utf-8")
        for slug, entry in HEADLINES.items():
            for text in (entry["headline_en"], entry["headline_es"]):
                self.assertNotIn(text, llms, slug)
                self.assertNotIn(text, sitemap, slug)

    def test_catalog_json_carries_both_headlines(self) -> None:
        catalog = json.loads((SRC / "data" / "magazine_catalog.json").read_text(encoding="utf-8"))
        seen = 0
        for folios in catalog["pillars"].values():
            for f in folios:
                seen += 1
                entry = HEADLINES[f["slug"]]
                self.assertEqual((f["headline"], f["headline_es"]), (entry["headline_en"], entry["headline_es"]), f["slug"])
                self.assertNotEqual(f["headline"], f["title"], f["slug"])
        self.assertEqual(seen, 58)

    def test_small_type_for_the_technical_title_and_a_serif_eyebrow(self) -> None:
        css = " ".join((SRC / "informatico.css").read_text(encoding="utf-8").split())

        def rule(selector: str) -> str:
            tail = css[css.rindex(selector):]
            return tail[: tail.index("}")]

        tech = rule(".tp-body .tp-rack-dek-tech {")
        self.assertIn("font-size: 0.78rem", tech)
        self.assertIn("color: var(--tp-slate)", tech)
        eyebrow = rule(".tp-headline-eyebrow {")
        self.assertIn("font-family: var(--font-serif", eyebrow)
        self.assertNotIn("display: none", eyebrow)
        for selector in (".tp-this-week .tp-spotlight-tech {", ".tp-coming-tech {", ".tp-bounty-tech {"):
            self.assertIn("color: var(--tp-slate)", rule(selector), selector)


if __name__ == "__main__":
    unittest.main()
