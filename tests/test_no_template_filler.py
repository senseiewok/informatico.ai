#!/usr/bin/env python3
"""Two faults a reader council found on 2026-12-25 and which must not come back:

1. machine-made paragraphs shared by every folio, with only a name swapped;
2. Deep Lab views that drew invented numbers under real-sounding axis names.
"""
from __future__ import annotations

import collections
import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))

from folios import FOLIOS_BY_PILLAR  # noqa: E402

FOLIO_PAGES = {
    lang: [SRC / prefix / pillar / folio["slug"] / "index.html"
           for pillar in ("engineering", "architecture", "physics", "math") for folio in FOLIOS_BY_PILLAR[pillar]]
    for lang, prefix in (("en", ""), ("es", "es-mx"))
}

# One phrase from each removed paragraph.
FILLER = (
    "Every enduring equation begins as a human question", "Toda ecuación duradera comienza con una pregunta humana",
    "structural phase boundary embedded", "frontera de fase incrustada",
    "Resolving that impasse required", "Superar ese estancamiento exigió",
    "from a qualitative summary to an executable", "de un resumen cualitativo a un tratado",
    "as a structured mathematical and physical exposition", "como una exposición matemática y física estructurada",
    "Crucially, well-posedness across", "De manera decisiva, la buena posición",
    "True scientific tools do not ask for blind trust", "Las herramientas científicas serias no piden fe ciega",
    "Operator Coupling & Invariant Closure", "Acoplamiento del operador y clausura",
    "evaluates this exact stage transfer function", "evalúa en tiempo real esta función de transferencia",
    "close the epistemic loop", "cierran el ciclo epistémico",
    "Necessity of the Full Operator", "Necesidad matemática y física del operador completo",
    "To verify the interactive observatory above by hand", "Para verificar a mano o en un cuaderno independiente",
    "Structural & Mathematical Isomorphism", "Isomorfismo estructural y matemático",
    "falsifiable building block", "pieza permanente y falsable",
    "Before diving into the formal equations", "Antes de pasar a las ecuaciones formales",
    "Este monográfico interactivo verifica la ley", "Este monográfico educativo expone la relación",
    "Este monográfico conecta el invariante", "las cuatro lentes del observatorio",
)
FILLER_ALLOWED_ON = {"e18": ("Before diving into the formal equations", "Antes de pasar a las ecuaciones formales")}  # E.18 rewrote that caption to fit

# Sentences many folios may share: limits, provenance and how to run the checker. Matched after normalize().
SHARED_ON_PURPOSE = (
    r"This AI-generated illustration is imagining what the concept would look like.*?Plate # -A below\.",
    r"Esta ilustración generada con IA imagina cómo se vería el concepto.*?Lámina determinista # -A\.",
    r"Investigación científica y educativa abierta, no es asesoría profesional\.",
    r"Folio # states \w+ rules? a careful reader can use.*?executes them yet:",
    r"El Folio # formula \w+ reglas? con las que cualquier lector.*?las ejecuta todavía:",
    r"Every quantitative claim in Folio # is tied to.*?executed by C :",
    r"Cada afirmación cuantitativa del Folio # está ligada a.*?ejecutadas por C :",
    r"The values above are the essay's reference values\..*?not yet part of this repository\.",
    r"Los valores anteriores corresponden a las cifras de referencia del ensayo\..*?desde la ley gobernante\.",
    r"Running C from the repository root recomputes these values, and its planted-defect mode must fail\.",
    r"Ejecutar C desde la raíz del repositorio recalcula estos valores, y su modo de defecto plantado debe fallar\.",
    r"Inspired by classic broadsheet crosswords.*?scientific vocabulary\.",
    r"Inspirado en los crucigramas de los grandes diarios.*?independiente del inglés\.",
    r"Give any AI agent or engineering pipeline the governing equations.*?(?:in this repository|telemetry as JSON)\.",
    r"Entrega a cualquier agente de IA o flujo de ingeniería.*?(?:en este repositorio|telemetría en vivo en JSON)\.",
    r"The verifier is one file and runs on its own: C\.?", r"El verificador es un solo archivo y corre por sí mismo: C\.?",
    r"These counts describe that one paper, not this folio\.",
    r"Decorative relief\. Not a plot of this page's model\.", r"Relieve decorativo\. No es una gráfica del modelo de esta página\.",
)
# Labels and page furniture that sit in a paragraph.
FURNITURE = (
    r"Actos I y II — Historia, ley gobernante e intuición cotidiana:", r"How the Two Sliders Work in Plain Words:",
    r"PLATE # -D · VISUAL INTUITION BRIDGE → GOVERNING OPERATOR:", r"LÁMINA # -D · PUENTE DE INTUICIÓN VISUAL → OPERADOR GOBERNANTE:",
    r"Select any cell or clue and type A–Z\..*?localStorage\.", r"Selecciona una celda o pista y escribe A–Z\..*?localStorage\.",
    r"(?:Anchor paper|Artículo ancla): C.*?Scite(?: verification)?: C", r"none of its numbers may be used on a real",
    r"\(?N supporting, N mentioning, N contrasting\) and no retraction notice\.",
    r"Long-form essays with live models.*?medical advice\.", r"Ensayos de largo aliento con modelos interactivos.*?asesoría profesional ni médica\.",
)
SHINGLE, MAX_PAGES = 9, 20

CODE_RE = r"\b(?:ES|[EAPMTBXG])\.\d\d\b"


def visible(text: str) -> str:
    text = re.sub(r"<(script|style|svg|pre|math)\b.*?</\1>", " ", text, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())


def mount(page_html: str) -> str:
    return page_html.split('id="tp-folio-mount"', 1)[1].split("</main>")[0]


def normalize(paragraph: str) -> str:
    """Blank out what a template swaps: code, folio numbers, numbers."""
    text = visible(re.sub(r"<code[^>]*>.*?</code>", " C ", paragraph, flags=re.S))
    return " ".join(re.sub(r"\d[\d,.]*", "N", re.sub(CODE_RE, " # ", text)).split())


def shared_runs(pages: dict[str, str]) -> dict[str, set[str]]:
    """Runs of SHINGLE words that more than MAX_PAGES pages print inside a paragraph, minus the shared notes."""
    seen: dict[str, set[str]] = collections.defaultdict(set)
    for slug, text in pages.items():
        for paragraph in re.findall(r"<p\b[^>]*>(.*?)</p>", mount(text), re.S):
            body = normalize(paragraph)
            for pattern in SHARED_ON_PURPOSE + FURNITURE:
                body = re.sub(pattern, " | ", body)
            for part in body.split(" | "):
                words = part.split()
                for i in range(len(words) - SHINGLE + 1):
                    seen[" ".join(words[i:i + SHINGLE])].add(slug)
    return {run: slugs for run, slugs in seen.items() if len(slugs) > MAX_PAGES}


def empty_headings(page_html: str) -> list[str]:
    """Headings followed by another heading of the same or a higher level, or by nothing."""
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", mount(page_html), flags=re.S)
    parts = re.split(r"(<h[2-6]\b[^>]*>.*?</h[2-6]>)", body, flags=re.S)
    bad = []
    for i in range(1, len(parts), 2):
        after = parts[i + 1]
        if visible(after) or re.search(r"<(svg|canvas|img|table)|tp-cw-clues-list", after):  # the crossword module fills its clue lists
            continue
        following = parts[i + 2] if i + 2 < len(parts) else "<h1"
        if int(following[2]) <= int(parts[i][2]):
            bad.append(visible(parts[i]))
    return bad


class TemplateFillerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pages = {lang: {p.parent.name: p.read_text(encoding="utf-8") for p in paths} for lang, paths in FOLIO_PAGES.items()}

    def test_removed_paragraphs_stay_removed(self) -> None:
        for lang, pages in self.pages.items():
            self.assertGreaterEqual(len(pages), 69)
            for slug, text in pages.items():
                body = visible(mount(text))
                found = [f for f in FILLER if f in body and f not in FILLER_ALLOWED_ON.get(slug, ())]
                self.assertEqual(found, [], f"{lang}/{slug}")

    def test_no_new_paragraph_is_shared_across_folios(self) -> None:
        for lang, pages in self.pages.items():
            runs = shared_runs(pages)
            self.assertEqual({r: len(s) for r, s in list(runs.items())[:10]}, {}, lang)

    def test_the_detector_catches_a_name_swapped_paragraph(self) -> None:
        planted = {
            slug: text.replace("</main>", f"<p>The story of Folio {slug[0].upper()}.{slug[1:]} shows why older methods for <code>{slug}</code> always stalled at a hard wall.</p></main>", 1)
            for slug, text in self.pages["en"].items()
        }
        self.assertTrue(shared_runs(planted))

    def test_section_i1_opens_with_the_folios_own_material(self) -> None:
        for lang, pages in self.pages.items():
            for slug, text in pages.items():
                self.assertIn('id="ch-i-1-', text, f"{lang}/{slug}: links to § I.1 keep working")
                self.assertEqual(len(re.findall(r"<h3[^>]*>(?:§|&sect;) I\.1 ", text)), 1, f"{lang}/{slug}: one § I.1")

    def test_no_heading_is_left_without_a_body(self) -> None:
        for lang, pages in self.pages.items():
            for slug, text in pages.items():
                self.assertEqual(empty_headings(text), [], f"{lang}/{slug}")
        planted = self.pages["en"]["e01"].replace("</main>", "<h3>Lonely</h3><h3>Next</h3><p>x</p></main>", 1)
        self.assertIn("Lonely", empty_headings(planted))

    def test_word_count_and_reading_time_describe_the_page_as_it_is(self) -> None:
        """Both numbers were set when a third of the words were filler. Rule: 250 words a minute, the pace E.18 prints."""
        for pillar, folios in FOLIOS_BY_PILLAR.items():
            for folio in folios:
                slug = folio["slug"]
                if slug == "e18":  # hand-set: 4,300 words, 19 minutes
                    continue
                text = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", self.pages["en"][slug], flags=re.S)
                words = sum(len(visible(p).split()) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", text, re.S))
                declared = int(re.sub(r"\D", "", folio["word_count"]))
                minutes = int(re.sub(r"\D", "", folio["reading_time"]))
                self.assertLessEqual(abs(minutes - declared / 250), 0.51, slug)
                self.assertLessEqual(abs(words - declared), 0.1 * words, f"{slug}: declared {declared}, page has {words}")


class DeepLabTests(unittest.TestCase):
    def test_no_invented_views_in_pages_or_modules(self) -> None:
        for lang, paths in FOLIO_PAGES.items():
            note = "Decorative relief. Not a plot of this page's model." if lang == "en" else "Relieve decorativo. No es una gráfica del modelo de esta página."
            for path in paths:
                text = path.read_text(encoding="utf-8")
                for gone in ("data-lens-mode", "tp-lens-svg", "3D Surface Axes", "Kirchhoff Ribbon", "Polar Radar", "data-webgl-axis-hud", "4-Lens"):
                    self.assertNotIn(gone, text, path)
                self.assertEqual(text.count('class="tp-webgl-canvas"'), 1, path)
                self.assertIn(note, visible(text), path)
                self.assertIn('class="tp-svg-wrap"', text, path)
        for module in (SRC / "modules").glob("*.mjs"):
            source = module.read_text(encoding="utf-8")
            for gone in ("Benchmark (68%)", "renderMultiLensSvg", "PILLAR_RADAR_AXES", "data-lens-mode"):
                self.assertNotIn(gone, source, module.name)


if __name__ == "__main__":
    unittest.main()
