#!/usr/bin/env python3
"""Plain headlines (magazine pass, phase 3, 2026-11-28).

Every essay a first-time reader meets on a card has a short plain headline above its technical title, in English
and es-MX, kept in tools/folios/headlines.py with a sentence from the essay that carries it. This file holds:

- the data: one entry for each of the 83 in-scope essays and none besides; length limits; the words a headline may
  not use; no duplicates; English and Spanish differ; a headline is not the SEO title or the technical title; at
  most half are grammatical questions, in each language;
- the grounding: each support quote (one, or two where one sentence does not carry the headline) is found word
  for word in the visible text of the built essay page in its own language, inside the plain-words box, the
  subtitle or the <h1>, and is not itself a hype sentence;
- the surfaces: hub cards, the four section fronts on the cover (magazine pass, phase 2), This week's essay /
  Read next and the Contents list show the headline with the technical title kept beneath or in search; an
  essay page shows the headline as a line above its <h1>; the cover's "More to explore" row names sections,
  not essays, and is not covered here;
- what must not move: the <h1>, <title>, og:title and JSON-LD headline of every essay.

Whether a support really entails its headline, and whether the English and the Spanish headline of one essay
tell the same idea, are reading judgments that no test here makes.
The pages are read with html.parser (the Node tree from tests/test_magazine_cover.py), never with regex tag filters.
"""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

from tests.test_magazine_cover import (
    DESKTOP, PHONE, Node, _load_csp_header, find_chrome, page, serve_with_headers, sync_playwright,
)

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))
import build_longform_folios as B  # noqa: E402
from folios.headlines import EN_MAX, ES_MAX, HEADLINES, SUPPORT_MIN, supports  # noqa: E402
from folios.seo_copy import BOUNTY_SEO, BRAND, FOLIO_SEO, TOOLCHAIN_SEO  # noqa: E402

LANGS = (("en", ""), ("es", "es-mx/"))

# slug -> section folder, read from the builder's own registries (not from the headline file).
SECTION_OF: dict[str, str] = {f["slug"]: pillar for pillar, folios in B.NEW_FOLIOS.items() for f in folios}
SECTION_OF.update({b["slug"]: "bounties" for b in B.BOUNTY_FOLIOS})
SECTION_OF.update({t["slug"]: "toolchain" for t in B.TOOLCHAIN_FOLIOS})
SEO_OF = {**FOLIO_SEO, **BOUNTY_SEO, **TOOLCHAIN_SEO}

# Words a headline may not use. Hype and promises first, then health claims, prize words that could read as won,
# superlatives, and "you can build/design/certify".
# Stems, not word lists: "safe" also stops "safety", "garant" also stops "garantía", and an accent left off
# ("magica", "unico") is still the same word.
BANNED_EN = re.compile(
    r"\b(?:revolutionary|breakthroughs?|secrets?|magic\w*|unlock(?:s|ed|ing)?|game-changing|finally|solv\w*|"
    r"proves?|proven|guarantee\w*|safe\w*|secur\w*|never\s+fails?|democrati[sz]\w*|the\s+truth\s+about|"
    r"cures?|cured|curing|heal\w*|treatments?|therap(?:y|ies)|medicines?|patients?|diseases?|"
    r"prizes?|awards?|bount(?:y|ies)|winners?|wins?|won|winning|xprize|"
    r"first|only|best|"
    r"you\s+can\s+(?:build|design|certify))\b",
    re.I,
)
BANNED_ES = re.compile(
    r"\b(?:revolucionari[oa]s?|secret[oa]s?|m[áa]gic\w*|magia|desbloque\w*|por\s+fin|finalmente|resuelt[oa]s?|"
    r"demuestran?|demostrad[oa]s?|garant\w*|segur\w*|nunca\s+fallan?|democratiz\w*|"
    r"la\s+verdad\s+sobre|"
    r"cur(?:a|e|o|ar)\w*|cur[óé]|tratamientos?|terapias?|medicinas?|medicamentos?|pacientes?|enfermedad(?:es)?|salud|"
    r"premios?|galard\w*|gan(?:a|ó|o|e)\w*|xprize|"
    r"primer[oa]?s?|[úu]nic\w*|mejor(?:es)?|"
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


def support_zone_nodes(slug: str, prefix: str) -> dict[str, list[Node]]:
    """The places a support may be quoted from, by kind: the technical <h1>, the deck, the technical subtitle
    and the plain-words box."""
    root = page(essay_rel(slug, prefix))
    mount = root.by_id("tp-folio-mount")
    return {
        "h1": root.find_all("h1"),
        "standfirst": hero(slug, prefix).find_all("p", "tp-standfirst"),
        # An article's technical subtitle is the first line of its "For builders" drawer.
        "subtitle": mount.find_all("p", "tp-method-subtitle"),
        "plain": mount.find_all("div", "tp-plain-bridge-box"),
    }


def support_zones(slug: str, prefix: str) -> list[str]:
    """The visible text of those places. Entities are already unescaped by the parser; whitespace is collapsed."""
    return [n.text() for nodes in support_zone_nodes(slug, prefix).values() for n in nodes]


# A support quote that starts right after one of these words says the opposite of what it seems to say.
NEGATIONS = frozenset(
    "not no never cannot can't nor unable without neither hardly rarely fails fail failed "
    "sin nunca ni tampoco jamás nadie ningún ninguna ninguno nada apenas".split()
)


def quoted_in(quote: str, zone: str) -> bool:
    """True when the quote appears in the zone as whole words (no letter or digit glued to either end) and none of
    the words before it in the same clause is a negation ("no evidence that", "do not", "No hay evidencia de que")."""
    start = zone.find(quote)
    while start != -1:
        end = start + len(quote)
        glued_before = start > 0 and zone[start - 1].isalnum() and quote[0].isalnum()
        glued_after = end < len(zone) and zone[end].isalnum() and quote[-1].isalnum()
        # Only the same sentence counts: "Arches do not stand. Vaults stand ..." is fine for "Vaults stand".
        window = zone[max(0, start - 160):start]
        window = re.sub(r"\bet al\.\s", "et al ", window, flags=re.I)
        window = re.sub(r",\s+[^,.?!:;]{1,60},\s+", " ", window)
        lead = re.split(r"[.?!,:;]\s", window)[-1]
        lead = re.sub(r"\bno obstante\b", "", lead, flags=re.I)  # "however", not a negation
        before = [w.strip(".,;:¿?¡!()\"'«»—").lower().replace("’", "'") for w in lead.split()]
        negated = NEGATIONS.intersection(before) or any(
            w.endswith("n't") or w.startswith(("non-", "no-")) for w in before
        ) or quote.lower().startswith(("non-", "no-"))
        if not glued_before and not glued_after and not negated:
            return True
        start = zone.find(quote, start + 1)
    return False


class HeadlineDataTests(unittest.TestCase):
    def test_quoted_in_rejects_negations_across_parentheticals_and_et_al(self) -> None:
        self.assertFalse(quoted_in("seal narrow gaps", "Concrete does not, in practice, seal narrow gaps"))
        self.assertFalse(
            quoted_in(
                "the algorithm discards sensor noise",
                "We cannot conclude, from this toy model, that the algorithm discards sensor noise",
            )
        )
        self.assertFalse(
            quoted_in(
                "the concrete seals narrow gaps",
                "There is no evidence in Jonkers et al. (2010) that the concrete seals narrow gaps",
            )
        )
        self.assertFalse(
            quoted_in(
                "el concreto sella sus fisuras",
                "No hay evidencia, en ningún ensayo, de que el concreto sella sus fisuras",
            )
        )
        self.assertTrue(quoted_in("Vaults stand", "Arches do not stand. Vaults stand under load."))

    def test_every_in_scope_essay_has_an_entry_and_nothing_else_does(self) -> None:
        self.assertEqual(len(SECTION_OF), 83)
        self.assertEqual(sorted(HEADLINES), sorted(SECTION_OF))
        counts = {s: sum(1 for v in SECTION_OF.values() if v == s) for s in set(SECTION_OF.values())}
        self.assertEqual(counts["bounties"], 6)
        self.assertEqual(counts["toolchain"], 8)
        self.assertEqual(sum(n for s, n in counts.items() if s not in ("bounties", "toolchain")), 69)
        for slug, entry in HEADLINES.items():
            self.assertEqual(sorted(entry), ["headline_en", "headline_es", "support_en", "support_es"], slug)
            for key, value in entry.items():
                if key.startswith("support_") and not isinstance(value, str):
                    # Two quotes where one sentence does not carry the whole headline; never a longer list.
                    self.assertIsInstance(value, tuple, f"{slug}.{key}")
                    self.assertEqual(len(value), 2, f"{slug}.{key}")
                    self.assertEqual(len(set(value)), 2, f"{slug}.{key}")
                for text in ((value,) if isinstance(value, str) else value):
                    self.assertIsInstance(text, str, f"{slug}.{key}")
                    self.assertEqual(text, text.strip(), f"{slug}.{key}")
                    self.assertNotIn("  ", text, f"{slug}.{key}")
            for lang in ("en", "es"):
                self.assertIsInstance(entry[f"headline_{lang}"], str, slug)
                self.assertGreaterEqual(len(supports(slug, lang)), 1, slug)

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
            "Safety in every vault", "A grid that solves itself", "Concrete that heals its cracks",
            "The healing of a cracked slab", "How to secure a lock", "A magical paint for cars",
            "Solving the arch", "A guaranteed dry basement",
        )
        planted_es = (
            "El secreto del arco de piedra", "Un problema por fin resuelto", "La prueba que garantiza el candado",
            "Cómo hacer una bóveda segura", "El primer techo que se enfría solo", "La losa que ganó un premio",
            "Puedes diseñar una bóveda hoy", "La verdad sobre los puentes", "Un tratamiento para el concreto",
            "El único modo de bombear concreto", "Pintura mágica para autos", "Imaginen ustedes un canal ruidoso",
            "Una garantía contra las grietas", "Cómo curar el concreto", "La losa que ganaron los ingenieros",
            "Pintura magica para autos", "El unico modo de bombear", "Seguridad total en la bóveda",
            "Los ingenieros que ganan con la losa", "Un concreto que se cura solo",
        )
        # Ordinary words that share letters with a stem stay allowed.
        for text in ("Aletas de fachada que se curvan sin motores", "Curved concrete roofs from ordinary flat lumber",
                     "Wood strips that curl open with the weather", "Una bicicleta tándem gigante",
                     "How do atomic bounces become smooth currents?", "El cuarto que se calienta"):
            self.assertIsNone(BANNED_EN.search(text), text)
            self.assertIsNone(BANNED_ES.search(text), text)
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

    def test_at_most_half_are_grammatical_questions_in_each_language(self) -> None:
        for key in ("headline_en", "headline_es"):
            questions = [slug for slug, e in HEADLINES.items() if is_question(e[key])]
            self.assertLessEqual(2 * len(questions), len(HEADLINES), f"{key}: {len(questions)} questions")
            self.assertGreater(len(questions), 0, key)
        self.assertTrue(is_question("¿Puede el agua cruzar una esponja de lado a lado?"))
        self.assertFalse(is_question("Why a stone arch stays up"))


class HeadlineGroundingTests(unittest.TestCase):
    def test_each_support_is_word_for_word_on_its_own_language_page(self) -> None:
        for slug in HEADLINES:
            for lang, prefix in LANGS:
                zones = support_zones(slug, prefix)
                for quote in supports(slug, lang):
                    self.assertGreaterEqual(len(quote), SUPPORT_MIN, f"{slug} {lang}: support is too short: {quote!r}")
                    # Every quote, not just one of them.
                    self.assertTrue(
                        any(quoted_in(quote, zone) for zone in zones),
                        f"{slug} {lang}: support is not in the h1, subtitle or plain-words box as whole words "
                        f"with no negation just before it: {quote!r}",
                    )

    def test_quote_match_needs_whole_words_and_no_negation_before_it(self) -> None:
        page = "The spores are unable to seal narrow gaps. Arches do not stand for centuries. Vaults stand for centuries."
        self.assertFalse(quoted_in("able to seal narrow gaps", page))  # starts inside a word
        self.assertFalse(quoted_in("The spores are unable to seal narrow ga", page))  # ends inside a word
        self.assertFalse(quoted_in("stand for centuries. Vaults", "Arches do not stand for centuries. Vaults"))
        self.assertTrue(quoted_in("Vaults stand for centuries.", page))
        self.assertFalse(quoted_in("el concreto sella sus fisuras", "No hay evidencia de que el concreto sella sus fisuras"))
        self.assertTrue(quoted_in("el concreto sella sus fisuras", "Se observa que el concreto sella sus fisuras"))
        self.assertTrue(quoted_in("al hacer un techo esbelto", "No obstante, al hacer un techo esbelto"))
        self.assertFalse(quoted_in("seal its own cracks", "Concrete doesn’t seal its own cracks"))
        self.assertFalse(quoted_in("reflective roof stays cool", "A non-reflective roof stays cool"))
        self.assertFalse(quoted_in("the concrete seals", "There is no evidence in any of the trials that the concrete seals"))
        self.assertTrue(quoted_in("the strips curl with the weather", "Without motors, the strips curl with the weather"))

    def test_every_page_has_one_h1_a_subtitle_and_a_plain_words_box(self) -> None:
        for slug in HEADLINES:
            for lang, prefix in LANGS:
                nodes = support_zone_nodes(slug, prefix)
                self.assertEqual(len(nodes["h1"]), 1, f"{slug} {lang}: exactly one h1 expected")
                self.assertGreaterEqual(len(nodes["standfirst"]), 1, f"{slug} {lang}: no subtitle")
                self.assertGreaterEqual(len(nodes["plain"]), 1, f"{slug} {lang}: no plain-words box")
                for kind, found in nodes.items():
                    for node in found:
                        self.assertGreater(len(node.text()), 20, f"{slug} {lang}: empty {kind}")

    def test_a_support_is_not_found_on_the_other_language_page_by_accident(self) -> None:
        """The two supports are chosen independently: each belongs to its own language's page."""
        for slug in HEADLINES:
            en, es = supports(slug, "en"), supports(slug, "es")
            self.assertFalse(set(en) & set(es), slug)
            for quote in es:
                self.assertFalse(any(quote in z for z in support_zones(slug, "")), f"{slug}: es support on the EN page")
            for quote in en:
                self.assertFalse(any(quote in z for z in support_zones(slug, "es-mx/")), f"{slug}: en support on the es-MX page")

    def test_no_support_is_a_hype_sentence(self) -> None:
        for slug in HEADLINES:
            for lang in ("en", "es"):
                for quote in supports(slug, lang):
                    hit = SUPPORT_HYPE.search(quote)
                    self.assertIsNone(hit, f"{slug} {lang}: {hit.group(0) if hit else ''!r} in the support")

    def test_the_support_is_not_the_headline_quoting_itself(self) -> None:
        """The headline is printed on the page too, as the line above the <h1>. A support has to come from the
        essay's own text: the headline line is outside every place a support is read from, and no quote is the
        headline handed back. (An essay sentence may contain the headline's words, as M.15's does; then the quote
        is that longer sentence.)"""
        for slug, entry in HEADLINES.items():
            for lang, prefix in LANGS:
                where = f"{slug} {lang}"
                headline = entry[f"headline_{lang}"]
                eyebrow = hero(slug, prefix).find("p", "tp-headline-eyebrow")
                self.assertIsNotNone(eyebrow, f"{where}: the page has no headline line")
                self.assertEqual(eyebrow.text(), headline, where)
                zone_nodes = [n for found in support_zone_nodes(slug, prefix).values() for n in found]
                for zone in zone_nodes:
                    self.assertIsNot(zone, eyebrow, where)
                    self.assertFalse(any(n is eyebrow for n in zone.walk()), f"{where}: the headline line is inside <{zone.tag}>")
                    self.assertNotIn("tp-headline-eyebrow", zone.classes, where)
                # The walk above can find a node: the eyebrow is found inside the hero it sits in.
                self.assertTrue(any(n is eyebrow for n in hero(slug, prefix).walk()), where)
                # Nothing but the eyebrow itself carries the headline as its whole text.
                for zone in zone_nodes:
                    self.assertNotEqual(zone.text().casefold(), headline.casefold(), where)
                for quote in supports(slug, lang):
                    self.assertNotEqual(quote.casefold().strip(" .?¿"), headline.casefold().strip(" .?¿"), where)
                    if headline.casefold() in quote.casefold():
                        self.assertGreater(len(quote), len(headline) + 10, f"{where}: the quote is only the headline")


class HeadlineSurfaceTests(unittest.TestCase):
    # The 60 essay cards left the cover in phase 2; the cover names essays on its four section fronts instead.
    COVERS = [(f"{prefix}index.html", lang) for lang, prefix in LANGS]
    HUBS = [(f"{prefix}{rel}", lang) for lang, prefix in LANGS for rel in (
        "engineering/index.html", "architecture/index.html", "physics/index.html", "math/index.html",
        "bounties/index.html", "toolchain/index.html",
    )]

    def _technical(self, slug: str) -> tuple[str, str]:
        h1 = hero(slug, "").find("h1")
        return h1.attrs["data-en"], h1.attrs["data-es"]

    def test_card_title_is_the_headline_with_one_plain_sentence_beneath(self) -> None:
        """An article card shows the headline and the article's own card sentence. Open-problem and toolbox cards,
        which have no card sentence yet, keep the technical title there."""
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
                if slug in B.NEXT_LINES:
                    self.assertEqual(dek.classes, ["tp-rack-dek"], f"{rel}: {slug}")
                    dek_en, dek_es = B.NEXT_LINES[slug]["en"], B.NEXT_LINES[slug]["es"]
                else:
                    self.assertEqual(dek.classes, ["tp-rack-dek", "tp-rack-dek-tech"], f"{rel}: {slug}")
                    dek_en, dek_es = self._technical(slug)
                self.assertEqual((dek.attrs["data-en"], dek.attrs["data-es"]), (dek_en, dek_es), f"{rel}: {slug}")
                self.assertEqual(dek.text(), dek_es if lang == "es" else dek_en, f"{rel}: {slug}")
                # In this order: headline, then the line beneath it straight after it, then the meta line.
                order = [c.classes[0] for c in card.elements() if "tp-rack-thumb-wrap" not in c.classes]
                # (Open-problem and toolbox hub cards keep their meta line first in the markup; CSS order places it.)
                family = (
                    ["tp-rack-top", "tp-rack-title", "tp-rack-dek"] if SECTION_OF[slug] in ("bounties", "toolchain")
                    else ["tp-rack-title", "tp-rack-dek", "tp-rack-top"]
                )
                self.assertEqual(order, family, f"{rel}: {slug}")
                kids = card.elements()
                self.assertIs(kids[kids.index(title) + 1], dek, f"{rel}: {slug}")
        self.assertEqual(sorted(seen), sorted(HEADLINES))
        for slug, n in seen.items():
            # Every essay has one card, on its own section's hub, in each language.
            self.assertEqual(n, 2, slug)
        for rel, _lang in self.COVERS:
            self.assertFalse(page(rel).find("main").find_all("a", "tp-rack-card"), f"{rel}: essay cards are back on the cover")

    def test_cover_section_fronts_show_the_headline_with_the_technical_title_beneath(self) -> None:
        """The four section fronts on the cover: the lead essay and each of the three links under it show the
        plain headline, and straight after it the essay's technical title (its own <h1>), as a card does."""
        seen: list[str] = []
        for rel, lang in self.COVERS:
            fronts = page(rel).find("section", "tp-fronts").find_all("section", "tp-front")
            self.assertEqual([f.attrs["data-track"] for f in fronts], list(B.COVER_FRONTS), rel)
            for front in fronts:
                pillar = front.attrs["data-track"]
                pick = B.COVER_FRONTS[pillar]
                lead = front.find("article", "tp-front-lead")
                rows = [(pick["lead"], lead.find("h3", "tp-front-title"), lead.find("p", "tp-front-tech"), lead)]
                items = front.find("ul", "tp-front-list").find_all("li", "tp-front-item")
                self.assertEqual(len(items), len(pick["links"]), rel)
                for slug, item in zip(pick["links"], items):
                    rows.append((slug, item.find("a", "tp-front-link"), item.find("span", "tp-front-tech"), item))
                for slug, head, tech, box in rows:
                    where = f"{rel}: {slug}"
                    self.assertIn(slug, HEADLINES, where)
                    seen.append(slug)
                    link = head if head.tag == "a" else head.find("a")
                    self.assertEqual(link.attrs["href"], f"{pillar}/{slug}/", where)
                    entry = HEADLINES[slug]
                    self.assertEqual((link.attrs["data-en"], link.attrs["data-es"]), (entry["headline_en"], entry["headline_es"]), where)
                    self.assertEqual(link.text(), entry[f"headline_{lang}"], where)
                    self.assertIsNotNone(tech, f"{where}: no technical title under the headline")
                    tech_en, tech_es = self._technical(slug)
                    self.assertEqual((tech.attrs["data-en"], tech.attrs["data-es"]), (tech_en, tech_es), where)
                    self.assertEqual(tech.text(), tech_es if lang == "es" else tech_en, where)
                    self.assertNotEqual(tech.text(), link.text(), where)
                    kids = box.elements()
                    self.assertIs(kids[kids.index(head) + 1], tech, f"{where}: technical title is not straight after the headline")
                    # One headline and one technical title for each essay named, no second copy.
                    self.assertEqual(len(box.find_all(None, "tp-front-tech")), 1, where)
                # The same words as that essay's card on its hub.
                hub = page(rel.replace("index.html", f"{pillar}/index.html"))
                cards = {c.attrs.get("data-folio-slug"): c for c in hub.find_all("a", "tp-rack-card")}
                for slug, head, tech, _box in rows:
                    card = cards[slug]
                    link = head if head.tag == "a" else head.find("a")
                    self.assertEqual(card.find("strong", "tp-rack-title").text(), link.text(), f"{rel}: {slug}")
                    self.assertEqual(card.find("span", "tp-rack-dek").text(), B.NEXT_LINES[slug][lang], f"{rel}: {slug}")
        self.assertEqual(len(seen), 2 * 4 * 4)
        self.assertEqual(len(set(seen)), 4 * 4)

    def test_feature_cards_for_open_problems_and_tools_lead_with_the_headline(self) -> None:
        """The feature cards (tp-bounty-card) on the Bounties and Toolbox hubs. They left the cover in phase 2."""
        for rel, _lang in self.COVERS:
            self.assertFalse(page(rel).find("main").find_all("article", "tp-bounty-card"), rel)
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
                kids = card.elements()
                self.assertIs(kids[kids.index(link.parent) + 1], tech, f"{rel}: {slug}: technical title is not straight after the headline")
        self.assertEqual(seen, 14 * 2)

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
                    # The technical title is the essay's own <h1>, the same words its card shows.
                    tech = self._technical(slug)
                    for node in (slide_tech, coming_tech):
                        self.assertEqual((node.attrs["data-en"], node.attrs["data-es"]), tech, slug)
                        self.assertEqual(node.text(), tech[1] if lang == "es" else tech[0], slug)
                    # Beneath, not above: the technical line comes straight after the title.
                    siblings = slide.find("div", "tp-spotlight-copy").elements()
                    self.assertIs(siblings[siblings.index(title.parent) + 1], slide_tech, slug)
                    siblings = item_node.elements()
                    self.assertIs(siblings[siblings.index(link) + 1], coming_tech, slug)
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
                self.assertEqual((shown["title_en"], shown["title_es"]), (HEADLINES[slug]["headline_en"], HEADLINES[slug]["headline_es"]))
                self.assertEqual((shown["tech_en"], shown["tech_es"]), self._technical(slug), slug)
            else:
                self.assertEqual(shown, {"title_en": item["title_en"], "title_es": item["title_es"], "tech_en": "", "tech_es": ""})

    def test_a_card_and_the_cover_feature_of_one_essay_show_the_same_technical_title(self) -> None:
        """The cover feature takes the technical title from the essay record, not from its own rotation list.
        Every essay has a card on its own section's hub; an open problem or a tool also has a feature
        card there, whose small line ends with the same title."""
        for rel, lang in self.COVERS:
            root = page(rel)
            on_cards, fronts = {}, {}
            for hub_rel, hub_lang in self.HUBS:
                if hub_lang != lang:
                    continue
                hub = page(hub_rel)
                for card in hub.find_all("a", "tp-rack-card"):
                    if card.attrs.get("data-folio-slug") in HEADLINES:
                        on_cards[card.attrs["data-folio-slug"]] = self._technical(card.attrs["data-folio-slug"])
                for card in hub.find_all("article", "tp-bounty-card"):
                    slug = card.find("h3", "tp-bounty-title").find("a").attrs["href"].rstrip("/").rpartition("/")[2]
                    fronts[slug] = card.find("p", "tp-bounty-tech")
            self.assertEqual(sorted(on_cards), sorted(HEADLINES), rel)
            desk = root.by_id("tp-featured-edition-desk")
            compared = 0
            for slide, item in zip(desk.find_all("article", "tp-spotlight-slide"), B.INFORMATICO_SPOTLIGHT_ROTATION):
                slug = item["href"].strip("/").rpartition("/")[2]
                if slug not in HEADLINES:
                    continue
                tech = slide.find("p", "tp-spotlight-tech")
                for at, key in enumerate(("data-en", "data-es")):
                    compared += 1
                    self.assertEqual(tech.attrs[key], on_cards[slug][at], f"{rel}: {slug}")
                    if slug in fronts:
                        self.assertTrue(fronts[slug].attrs[key].endswith(" · " + tech.attrs[key]), f"{rel}: {slug}")
            self.assertGreaterEqual(compared, 6, rel)

    @staticmethod
    def _contents_index() -> list[dict]:
        raw = (SRC / "modules" / "contents-index.mjs").read_text(encoding="utf-8")
        m = re.search(r"export const CONTENTS_INDEX = (\[.*\]);\s*\Z", raw, re.S)
        assert m is not None, "contents-index.mjs must export CONTENTS_INDEX"
        return json.loads(m.group(1))

    def test_contents_drawer_shows_the_headline_and_keeps_the_technical_title_searchable(self) -> None:
        pages = [
            ("index.html", "en"), ("es-mx/index.html", "es"), ("engineering/e07/index.html", "en"),
            ("es-mx/bounties/b01/index.html", "es"), ("toolchain/x03/index.html", "en"),
            ("timegravity/index.html", "en"), ("es-mx/engineering/golf-gti/index.html", "es"),
            ("essays/index.html", "en"), ("toolchain/ai-loop/index.html", "en"), ("about/index.html", "en"),
        ]
        for rel, _lang in pages:
            dialog = page(rel).by_id("tp-contents")
            self.assertIsNotNone(dialog, rel)
            groups = {ol.attrs.get("data-contents-group") for ol in dialog.find_all("ol") if "data-contents-group" in ol.attrs}
            for required_group in (
                "engineering", "eng-specials", "architecture", "arch-specials", "physics",
                "timegravity", "math", "essays", "space", "bounties", "toolchain", "city-tools",
            ):
                self.assertIn(required_group, groups, f"{rel}: missing group {required_group}")

        seen = set()
        for row in self._contents_index():
            slug = row["path"].rstrip("/").rpartition("/")[2]
            if slug not in HEADLINES:
                continue
            seen.add(slug)
            entry = HEADLINES[slug]
            self.assertEqual((row["en"], row["es"]), (entry["headline_en"], entry["headline_es"]), slug)
            search = row["search"]
            self.assertEqual(search, search.lower(), slug)
            tech_en, tech_es = self._technical(slug)
            for needle in (tech_en, tech_es, entry["headline_en"], entry["headline_es"]):
                self.assertIn(needle.lower(), search, f"{slug}: {needle!r} is not searchable")
            self.assertIsNotNone(FOLIO_CODE.search(row["id"]), slug)
        self.assertEqual(sorted(seen), sorted(HEADLINES))

    def test_out_of_scope_drawer_titles_are_unchanged(self) -> None:
        titles = {row["en"] for row in self._contents_index()}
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
        self.assertEqual(seen, 69)

    def test_small_type_for_the_technical_title_and_a_large_plain_headline(self) -> None:
        css = " ".join((SRC / "informatico.css").read_text(encoding="utf-8").split())

        def rule(selector: str) -> str:
            tail = css[css.rindex(selector):]
            return tail[: tail.index("}")]

        tech = rule(".tp-body .tp-rack-dek-tech {")
        self.assertIn("font-size: 0.78rem", tech)
        self.assertIn("color: var(--tp-slate)", tech)
        # Nothing clamps .tp-rack-dek since phase 2 (tests/test_magazine_cover.py holds that for every card
        # rule), so the technical title needs no reset of its own and is shown whole.
        for banned in ("line-clamp", "overflow", "max-height", "nowrap", "display: none"):
            self.assertNotIn(banned, tech)
        self.assertIn(
            " .tp-front-tech { margin: -0.25rem 0 0.6rem; max-width: 62ch; font-family: var(--tp-font-ui, system-ui, sans-serif); "
            "font-size: 0.8rem; line-height: 1.4; color: var(--tp-slate); }",
            css,
        )
        self.assertIn("display: block", rule(".tp-front-item .tp-front-tech {"))
        # Smaller than the headline it sits under, on a card and on a front.
        self.assertIn("font-size: 1.05rem", rule(".tp-front-link {"))
        eyebrow = css[css.index(".tp-hero .tp-headline-eyebrow {"):].split("}", 1)[0]  # the magazine look: large and plain
        self.assertIn("font-family: var(--tp-font-ui", eyebrow)
        self.assertNotIn("display: none", eyebrow)
        for selector in (".tp-this-week .tp-spotlight-tech {", ".tp-coming-tech {", ".tp-bounty-tech {"):
            self.assertIn("color: var(--tp-slate)", rule(selector), selector)


TECH_LINES_JS = """([lineSel, boxSel]) => [...document.querySelectorAll(lineSel)].map((dek) => {
  const card = dek.closest(boxSel), style = getComputedStyle(dek);
  const box = dek.getBoundingClientRect(), cardBox = card.getBoundingClientRect();
  const range = document.createRange();
  range.selectNodeContents(dek);
  const ink = range.getBoundingClientRect();
  return {
    slug: card.dataset.folioSlug || card.querySelector('a[href]').getAttribute('href').replace(/\\/$/, '').split('/').pop(),
    headPx: parseFloat(getComputedStyle(card.querySelector('.tp-rack-title, .tp-front-title, .tp-front-link')).fontSize),
    px: parseFloat(style.fontSize), text: dek.textContent.trim(), want: dek.dataset[document.documentElement.lang.startsWith('es') ? 'es' : 'en'],
    display: style.display, clamp: style.webkitLineClamp, overflow: style.overflowY, ellipsis: style.textOverflow,
    scrollHeight: dek.scrollHeight, clientHeight: dek.clientHeight, scrollWidth: dek.scrollWidth, clientWidth: dek.clientWidth,
    inkBottom: ink.bottom, inkRight: ink.right, bottom: box.bottom, right: box.right, height: box.height,
    cardBottom: cardBox.bottom, cardRight: cardBox.right, cardOverflow: getComputedStyle(card).overflowY,
  };
})"""


@unittest.skipIf(sync_playwright is None, "Playwright is not installed in this Python")
class TechnicalTitleNotClippedBrowserTests(unittest.TestCase):
    """Measured in a browser: on every hub card and on the cover's four section fronts, at phone and desktop
    width and in both languages, the technical title under the headline is shown whole (no line clamp, nothing
    cut by its own box or by the card) and is set smaller than the headline."""

    # (route, selector of the technical line, selector of the box that holds it, fewest lines expected)
    ROUTES = (
        ("", ".tp-front-lead .tp-front-tech, .tp-front-item .tp-front-tech", ".tp-front-lead, .tp-front-item", 16),
    ) + tuple(
        (hub, ".tp-rack-card .tp-rack-dek", ".tp-rack-card", 6)
        for hub in ("engineering/", "architecture/", "physics/", "math/", "bounties/", "toolchain/")
    )

    @classmethod
    def setUpClass(cls) -> None:
        cls.chrome = find_chrome()
        if not cls.chrome:
            raise unittest.SkipTest("no Chromium found (set CHROME_PATH)")
        cls.httpd, cls.base = serve_with_headers(SRC, {"Content-Security-Policy": _load_csp_header()})
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(
            executable_path=cls.chrome, headless=True, args=["--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1"]
        )

    @classmethod
    def tearDownClass(cls) -> None:
        cls.browser.close()
        cls.pw.stop()
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def test_no_technical_title_is_clipped_on_a_card(self) -> None:
        measured: set[tuple[str, str]] = set()
        on_cover: set[tuple[str, str]] = set()
        for viewport, mobile in ((PHONE, True), (DESKTOP, False)):
            self.assertIn(viewport["width"], (390, 1440))
            ctx = self.browser.new_context(viewport=viewport, is_mobile=mobile, has_touch=mobile)
            try:
                for prefix, lang in (("", "en"), ("es-mx/", "es")):
                    for route, line_sel, box_sel, fewest in self.ROUTES:
                        tab = ctx.new_page()
                        tab.goto(self.base + prefix + route, wait_until="load")
                        tab.wait_for_function("document.getElementById('tp-contents') && document.getElementById('tp-contents').dataset.bound === 'true'")
                        rows = tab.evaluate(TECH_LINES_JS, [line_sel, box_sel])
                        tab.close()
                        self.assertGreaterEqual(len(rows), fewest, f"{prefix}{route} at {viewport['width']}")
                        if not route:
                            self.assertEqual(len(rows), 16, f"{prefix}{route}: four fronts, a lead and three links each")
                        for r in rows:
                            where = f"{prefix}{route} at {viewport['width']}: {r['slug']}"
                            (measured if route else on_cover).add((r["slug"], lang))
                            self.assertLess(r["px"], r["headPx"], f"{where}: the technical title is not the smaller line")
                            self.assertEqual(r["text"], r["want"], where)
                            self.assertGreater(r["height"], 8, f"{where}: the technical title is not shown")
                            self.assertLessEqual(r["scrollHeight"], r["clientHeight"] + 1, f"{where}: cut off below")
                            self.assertEqual(r["clamp"], "none", where)
                            self.assertEqual(r["overflow"], "visible", where)
                            self.assertLessEqual(r["scrollWidth"], r["clientWidth"] + 1, f"{where}: cut off at the side")
                            self.assertLessEqual(r["inkBottom"], r["bottom"] + 1, f"{where}: text runs below its box")
                            self.assertLessEqual(r["inkRight"], r["right"] + 1, f"{where}: text runs past its box")
                            self.assertLessEqual(r["bottom"], r["cardBottom"] + 1, f"{where}: runs out of the card")
                            self.assertLessEqual(r["right"], r["cardRight"] + 1, f"{where}: runs out of the card")
            finally:
                ctx.close()
        self.assertEqual({s for s, _lang in measured}, set(HEADLINES))
        self.assertEqual(len(measured), 2 * len(HEADLINES))
        front_slugs = {s for pick in B.COVER_FRONTS.values() for s in (pick["lead"],) + tuple(pick["links"])}
        self.assertEqual(on_cover, {(s, lang) for s in front_slugs for lang in ("en", "es")})


if __name__ == "__main__":
    unittest.main()
