#!/usr/bin/env python3
"""Folio M.12, section "Reading a machine-checked proof": copy (English and es-MX) and static HTML.

The four figures are drawn in the browser by src/modules/m12-reading-proof.mjs from src/data/m12_reading_proof.json
(written by tools/build_m12_reading_proof_data.py, which runs Lean and reads the GitHub files). This module only
reads that JSON: it embeds the file's SHA-256 in the page (the script checks it before drawing), writes the table
twin of every figure, and writes the captions. Every number in a caption is taken from the JSON here, not typed in.

Bilingual elements carry data-en / data-es (plain text only: the Spanish page and the language switch replace the
element's text), so captions hold no inline markup.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA_PATH = ROOT / "src" / "data" / "m12_reading_proof.json"
SECTION_ID = "reading-proof-m12"
MODULE_FILE = "m12-reading-proof.mjs"
CSS_FILE = "m12-reading-proof.css"
STANDARD_AXIOMS = ("propext", "Classical.choice", "Quot.sound")

# Words that must not appear in this section (house rule: no superlatives) and overclaims the design brief
# (2026-11-29) removed from the prototype. tests/test_m12_reading_proof.py scans the source and the pages.
SUPERLATIVES = ("pinnacle", "best", "greatest", "finest", "ultimate", "most", "largest", "first-ever",
                "masterpiece", "revolutionary", "groundbreaking", "historic",
                "mejor", "máximo", "máxima", "insuperable", "obra maestra", "revolucionario", "revolucionaria", "histórico")
OVERCLAIMS = (
    "Every result shown here was produced by a real Lean",
    "verdicts come from the Lean runs",
    "no longer stand",
    "built from the rules alone",
    "blank cell in the notebook",
    "whole numbers",
    "números enteros",
    "13-million-line",
    "Mathlib halo",
    "in ten minutes",
    "lean4checker checked",
    "nanoda is lean4checker",
    "built in a sandbox",
    "Remove stepC",
    "Lean says so too",
    # Added with the credits, timeline and trust card (2026-11-29): nothing on the page may say more than a source.
    "as accepted by mathematicians",
    "accepted by mathematicians",
    "understood by mathematicians",
    "solved and settled",
    "peer-reviewed proof of the Riemann",
    "Anthropic's proof of the Riemann",
    "Anthropic released a proof of the Riemann",
    "in partnership with Anthropic",
    "affiliated with Anthropic",
    "endorsed by Wiles",
    "Fermat had a proof",
    "In 1637, Fermat",
    "this site checked the Fermat",
    "aceptada por los matemáticos",
    "entendida por los matemáticos",
)
# A number that may appear only inside a quotation attributed to its source (see quoted_numbers_defects()).
ATTRIBUTED_NUMBERS = (("13 million", "Anthropic"), ("17 million", "Lean FRO"))


def esc(text) -> str:
    return html.escape(str(text), quote=True)


def load_data() -> dict:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def data_sha256() -> str:
    return hashlib.sha256(DATA_PATH.read_bytes()).hexdigest()


def asset_version() -> str:
    """Cache-busting value for the module and stylesheet URLs: the first 12 hex digits of the data file's SHA-256, the
    same value the module appends to the data URL. (A change to the module or CSS alone does not change it.)"""
    return data_sha256()[:12]


NATIVE_RE = re.compile(r"\._native\.[^.\s]+\.ax_\S*$")


def axiom_kind(axiom: str) -> str:
    """standard (plain) / gap (sorryAx, red) / native (<decl>._native.<tactic>.ax_*, red) / author (amber): the same
    classes as classifyAxiom() in the module (council decision, 2026-11-29)."""
    if axiom == "sorryAx":
        return "gap"
    if NATIVE_RE.search(axiom):
        return "native"
    if axiom in STANDARD_AXIOMS:
        return "standard"
    return "author"


def is_red(axiom: str) -> bool:
    """Red only for sorryAx ("unfinished: a gap") and native axioms ("trusts compiled code")."""
    return axiom_kind(axiom) in ("gap", "native")


def is_amber(axiom: str) -> bool:
    """Amber for an axiom the author declared ("an extra assumption declared by the author")."""
    return axiom_kind(axiom) == "author"


def node_status(t: dict) -> str:
    """removed / breaks (Lean printed an error on this theorem's line) / gap (no error here, red axiom) / stands.
    An author-declared (amber) axiom does not make a gap: the label says it in words."""
    if not t["present"]:
        return "removed"
    if t["errors"]:
        return "breaks"
    if any(is_red(a) for a in (t["axioms"] or [])):
        return "gap"
    return "stands"


STATUS_WORDS = {
    "removed": ("removed", "quitado"),
    "breaks": ("breaks", "falla"),
    "gap": ("no error, gap", "sin error, hueco"),
    "stands": ("stands", "se sostiene"),
}
RUN_NAMES = {
    "none": ("Nothing removed", "Nada quitado"),
    "stepA": ("stepA removed", "stepA quitado"),
    "stepB": ("stepB removed", "stepB quitado"),
}


def bi(tag: str, en: str, es: str, cls: str = "", attrs: str = "") -> str:
    """One element whose text follows the page language (data-en / data-es)."""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-en="{esc(en)}" data-es="{esc(es)}">{esc(en)}</{tag}>'


def _axioms_cell(axioms) -> str:
    if axioms is None:
        return bi("span", "not in the file", "no está en el archivo")
    if not axioms:
        return bi("span", "no axioms", "sin axiomas")
    return "<code>[" + esc(", ".join(axioms)) + "]</code>"


def _list_cell(items, empty_en="none", empty_es="ninguno") -> str:
    if items is None:
        return bi("span", "not in the file", "no está en el archivo")
    if not items:
        return bi("span", empty_en, empty_es)
    return "<code>" + esc("; ".join(items)) + "</code>"


def reflow(text: str) -> str:
    """A Markdown paragraph as one line: hard wraps and their indents become single spaces (prose quotes only)."""
    return " ".join(text.split())


def mark_cut(text: str) -> str:
    """An ellipsis where an excerpt starts or stops mid-sentence (a quote is never silently cut)."""
    out = text
    if out[:1].islower():
        out = "… " + out
    if out.rstrip()[-1:] not in (".", "!", "?", "`", ")", ":", "”", '"'):
        out = out.rstrip() + " …"
    return out


def _quote_block(entry: dict, excerpt: str | None, label_en: str, label_es: str, commit: str, prose: bool = False) -> str:
    """An exact quotation with its file, line range, commit and hashes. prose=True reflows a README paragraph (its
    words and order unchanged) and marks a cut with an ellipsis; code keeps its lines exactly."""
    if excerpt:
        ex = entry["excerpts"][excerpt]
        text = mark_cut(reflow(ex["text"])) if prose else ex["text"]
        lines = f"{ex['line_start']}" if ex["line_start"] == ex["line_end"] else f"{ex['line_start']}–{ex['line_end']}"
        where_en, where_es = f"lines {lines}", f"líneas {lines}"
        plain = "?plain=1" if entry["path"].endswith(".md") else ""  # GitHub anchors lines of Markdown only in plain view
        url = f"{entry['url']}{plain}#L{ex['line_start']}" + (f"-L{ex['line_end']}" if ex["line_end"] != ex["line_start"] else "")
    else:
        text = entry["text"]
        where_en, where_es = "whole file", "archivo completo"
        url = entry["url"]
    return f"""          <div class="m12p-quote-wrap">
            {bi("p", label_en, label_es, "m12p-quote-label")}
            {f'<blockquote class="m12p-quote is-prose" lang="en" data-m12-quote="{esc(excerpt or entry["path"])}"><p>{esc(text)}</p></blockquote>' if prose else f'<pre class="m12p-quote" lang="en" data-m12-quote="{esc(excerpt or entry["path"])}"><code>{esc(text)}</code></pre>'}
            <p class="m12p-quote-src"><a href="{esc(url)}" rel="noopener noreferrer">{esc(entry['path'])}</a> · {bi("span", where_en, where_es)} · <span>commit <code>{esc(commit[:12])}</code></span> · {bi("span", f"{entry['size_bytes']:,} bytes (GitHub API)", f"{entry['size_bytes']:,} bytes (API de GitHub)")}</p>
          </div>"""


def _limit(en: str, es: str) -> str:
    return f"""          <p class="m12p-limit" data-m12-limit>{bi("span", "Honest limits.", "Límites honestos.", "m12p-limit-k")} {bi("span", en, es)}</p>"""


def _prov(en: str, es: str) -> str:
    return f"""          <p class="m12p-prov">{bi("span", "Where each mark comes from.", "De dónde viene cada trazo.", "m12p-prov-k")} {bi("span", en, es)}</p>"""


def _stage(kind: str, title: tuple[str, str], desc: tuple[str, str]) -> str:
    return (
        f'<div class="m12p-stage" data-m12-fig="{kind}" data-title-en="{esc(title[0])}" data-title-es="{esc(title[1])}" '
        f'data-desc-en="{esc(desc[0])}" data-desc-es="{esc(desc[1])}"></div>'
    )


def _twin(table_id: str, caption_en: str, caption_es: str, head: list[tuple[str, str]], rows: list[str]) -> str:
    ths = "".join(f'<th scope="col" data-en="{esc(en)}" data-es="{esc(es)}">{esc(en)}</th>' for en, es in head)
    body = "\n".join(rows)
    return f"""          <details class="m12p-twin">
            {bi("summary", "Table: the same values, cell by cell (arrow keys move between cells)", "Tabla: los mismos valores, celda por celda (las flechas mueven entre celdas)")}
            <div class="tp-table-wrap">
              <table class="tp-table m12p-table" id="{table_id}" data-m12-twin>
                {bi("caption", caption_en, caption_es)}
                <thead><tr>{ths}</tr></thead>
                <tbody>
{body}
                </tbody>
              </table>
            </div>
          </details>"""


def _yes_no(flag: bool) -> str:
    return bi("span", "yes", "sí") if flag else bi("span", "no", "no")


# ------------------------------------------------------------------ context blocks (credits, timeline, criteria,
# second checker, scale, trust card, people, sources). Every value comes from data["context"].

def _pair(v) -> tuple[str, str]:
    """A value that is either one string (same in both languages) or {"en", "es"}."""
    return (v["en"], v["es"]) if isinstance(v, dict) else (str(v), str(v))


def _src_index(ctx: dict) -> dict:
    return {s["id"]: s for s in ctx["sources"]}


def _src_links(ctx: dict, ids) -> str:
    idx = _src_index(ctx)
    return " · ".join(
        f'<a href="{esc(idx[i]["url"])}" rel="noopener noreferrer" data-m12-src="{esc(i)}">{esc(idx[i]["title"])}</a>' for i in ids
    )


APACHE_URL = "https://www.apache.org/licenses/LICENSE-2.0"


def _apache_link() -> str:
    """The Apache License 2.0 text, linked beside every 'Copyright 2026 Anthropic, PBC' credit (Apache-2.0 §4(a))."""
    return (f'<a href="{APACHE_URL}" rel="noopener noreferrer" data-m12-license-link>'
            f'{bi("span", "Apache License 2.0, full text (apache.org)", "Apache License 2.0, texto completo (apache.org)")}</a>')


def _move_label(ctx: dict, nums, figure: int, en_extra: str = "", es_extra: str = "") -> tuple[str, str, str]:
    """'Move 1 · Knock out a lemma' (or 'Moves 5 and 6 · …') from the data's move list, plus the data attributes a
    test uses to check that the label agrees with the data (tests/test_m12_reading_proof.py)."""
    moves = {m["n"]: m for m in ctx["moves"]}
    nums = list(nums)
    for n in nums:
        m = moves[n]
        if figure != m["figure"] and figure not in m.get("also", []):
            raise ValueError(f"move {n} is not on figure {figure} in the data")
    if len(nums) == 1:
        en = f"Move {nums[0]} · {moves[nums[0]]['name']['en']}"
        es = f"Paso {nums[0]} · {moves[nums[0]]['name']['es']}"
    else:
        en = "Moves " + ", ".join(str(n) for n in nums[:-1]) + f" and {nums[-1]}"
        es = "Pasos " + ", ".join(str(n) for n in nums[:-1]) + f" y {nums[-1]}"
    attrs = f' data-m12-move-label="{" ".join(str(n) for n in nums)}" data-m12-figure="{figure}"'
    return en + en_extra, es + es_extra, attrs


def _move_p(ctx: dict, nums, figure: int, en_extra: str = "", es_extra: str = "") -> str:
    """The move label as a small kicker paragraph (figure headings and cards)."""
    en, es, attrs = _move_label(ctx, nums, figure, en_extra, es_extra)
    return bi("p", en, es, "m12p-card-k m12p-move-k", attrs)


def _legend(figure: str) -> str:
    """Placeholder the module fills with the shared legend strip (marks and words) above this figure's caption."""
    return f'          <div class="m12p-legend" data-m12-legend="{esc(figure)}"></div>'


def _credit_fermat_backlink() -> str:
    """The short form of the Fermat-repository credit for a figure after the first full one."""
    return (f'{bi("span", "Fermat repository: Copyright 2026 Anthropic, PBC, Apache License 2.0; the full credit with its NOTICE names is under Credits and licenses below.", "Repositorio de Fermat: Copyright 2026 Anthropic, PBC, Apache License 2.0; el crédito completo con los nombres de su NOTICE está en Créditos y licencias, abajo.")} '
            f'<a href="#m12p-sources" data-m12-backlink>{bi("span", "Go to the full credit and its NOTICE names", "Ir al crédito completo y a los nombres de su NOTICE")}</a>.')


def _credit(ctx: dict, keys, notice: bool = False, changed: bool = False, commit: str = "", fermat_short: bool = False) -> str:
    """The inline credit line under a figure or card: license credit lines, the NOTICE note, our changes, commit.
    fermat_short=True replaces the full Fermat credit (already given above the figures) by a back-link."""
    keys = list(keys)
    en = [ctx["credit_lines"][k]["en"] for k in keys]
    es = [ctx["credit_lines"][k]["es"] for k in keys]
    if commit:
        en.append(f"Commit {commit[:12]}, read {ctx['read_on']}.")
        es.append(f"Commit {commit[:12]}, leído el {ctx['read_on']}.")
    if notice:
        en.append(ctx["notice_note"]["en"])
        es.append(ctx["notice_note"]["es"])
    if changed:
        en.append(ctx["changed"]["en"])
        es.append(ctx["changed"]["es"])
    short = f" {_credit_fermat_backlink()}" if fermat_short else ""
    body = f' {bi("span", " ".join(en), " ".join(es))}' if en else ""
    apache = f" {_apache_link()}" if any("Copyright 2026 Anthropic, PBC" in x for x in en) or fermat_short else ""
    label = ",".join(keys + (["flt-short"] if fermat_short else []))
    return (f'          <p class="m12p-credit" data-m12-credit="{esc(label)}">'
            f'{bi("span", "Credit.", "Crédito.", "m12p-credit-k")}{short}{body}{apache}</p>')


KIND_WORDS = {"claim": ("claim", "afirmación"), "check": ("check by someone else", "revisión de alguien más"),
              "toolfix": ("tool fix", "arreglo de herramienta")}
VALUE_WORDS = {"yes": ("yes", "sí"), "no": ("no", "no"), "partial": ("in part", "en parte"),
               "not stated": ("not stated", "no se indica"), "quoted": ("quoted", "citado")}


def _series_nav(ctx: dict) -> str:
    items = []
    for s in ctx["series"]:
        en, es = _pair(s["title"])
        if s.get("hub"):
            items.append(f'<li aria-current="page"><strong>{esc(s["id"])}</strong> {bi("span", en + " (this page, the hub)", es + " (esta página, el centro)")}</li>')
        else:
            items.append(f'<li><a href="../{esc(s["slug"])}/">{esc(s["id"])} · {bi("span", en, es)}</a></li>')
    return f"""      <nav class="m12p-series" aria-label="A linked series" data-aria-en="A linked series" data-aria-es="Una serie enlazada" data-m12-series>
        {bi("p", "A linked series. This page is the hub; each page below uses its toolkit on one story.", "Una serie enlazada. Esta página es el centro; cada página de abajo usa sus herramientas en una historia.", "m12p-series-k")}
        <ul>{"".join(items)}</ul>
      </nav>"""


def _tour_nav() -> str:
    parts = [
        ("m12p-fig-timeline", "Part 1 · 2026 Context & Map", "Parte 1 · Contexto y mapa 2026"),
        ("m12p-fig-knockout", "Part 2 · Moves 1–2: Knockouts & Axioms", "Parte 2 · Pasos 1–2: Lemas y axiomas"),
        ("m12p-fig-misstated", "Part 3 · Moves 3–4: Meaning & Statement", "Parte 3 · Pasos 3–4: Sentido y enunciado"),
        ("m12p-fig-checkers", "Part 4 · Moves 5–6: Checkers, Scale & People", "Parte 4 · Pasos 5–6: Verificadores y personas"),
    ]
    links = "".join(
        f'<a class="m12p-tour-link" href="#{esc(fid)}" data-m12-tour-link="{esc(fid)}" '
        f'data-en="{esc(en)}" data-es="{esc(es)}">{esc(en)}</a>'
        for fid, en, es in parts
    )
    return (
        f'      <nav class="m12p-tour-nav" aria-label="Guided walkthrough parts" '
        f'data-aria-en="Guided walkthrough parts" data-aria-es="Partes del recorrido guiado" data-m12-tour-nav>\n'
        f'        {bi("span", "Guided tour", "Recorrido guiado", "m12p-tour-k")}\n'
        f'        <div class="m12p-tour-links">{links}</div>\n'
        f'      </nav>'
    )


def _chapter_band(part_en: str, part_es: str, lead_en: str, lead_es: str) -> str:
    return (
        f'        <div class="m12p-chapter-band">\n'
        f'          {bi("p", part_en, part_es, "m12p-chapter-k")}\n'
        f'          {bi("p", lead_en, lead_es, "m12p-chapter-lead")}\n'
        f'        </div>'
    )


def _bridge_note(en: str, es: str) -> str:
    return f'        <p class="m12p-bridge-note">{bi("span", en, es)}</p>'


def _src_links_titled(ctx: dict, ids) -> str:
    """Source links that show the source title; the long description of each goes in its title attribute."""
    idx = _src_index(ctx)
    out = []
    for i in ids:
        s = idx[i]
        note_en = _pair(s["note"])[0] if s.get("note") else ""
        tip = f' title="{esc(s["owner"])} · {esc(note_en)}"' if note_en else f' title="{esc(s["owner"])}"'
        out.append(f'<a href="{esc(s["url"])}" rel="noopener noreferrer" data-m12-src="{esc(i)}"{tip}>{esc(s["title"])}</a>')
    return " · ".join(out)


def _credits_block(ctx: dict) -> str:
    groups = []
    strip = []
    for n, g in enumerate(ctx["credit_groups"]):
        gen, ges = _pair(g["title"])
        rows = []
        members = [c for c in ctx["credits"] if c["group"] == g["id"]]
        for c in members:
            nen, nes = _pair(c["name"])
            if c["licence"]:
                len_, les = _pair(c["licence"])
                lic = f' · {bi("span", "license: " + len_, "licencia: " + les, "m12p-lic")}'
            else:
                lic = ""
            rows.append(
                f'          <li data-m12-credit-id="{esc(c["id"])}" data-m12-sources="{esc(" ".join(c["sources"]))}">'
                f'{bi("strong", nen, nes)} {bi("span", c["line"]["en"], c["line"]["es"])}{lic}'
                + (f" {_apache_link()}" if "Copyright 2026 Anthropic, PBC" in c["line"]["en"] else "")
                + ""
                f'<span class="m12p-credit-src"> · {_src_links_titled(ctx, c["sources"])}</span></li>'
            )
        gid = f"m12p-credits-{esc(g['id'])}"
        strip.append(f'<li><a href="#{gid}">{bi("span", f"{gen} ({len(members)})", f"{ges} ({len(members)})")}</a></li>')
        # Keep credit groups collapsed by default so phones reach Figure 1 well under 2,000 px.
        groups.append(f'        <details class="m12p-credit-group" id="{gid}" data-m12-credit-group="{esc(g["id"])}">\n'
                      f'          {bi("summary", gen, ges)}\n        <ul class="m12p-credit-list">\n' + "\n".join(rows) + "\n        </ul>\n        </details>")
    body = "\n".join(groups)
    return f"""      <section class="m12p-credits" id="m12p-credits" aria-labelledby="m12p-credits-h" data-m12-credits>
        {bi("h3", "Who this page stands on", "En quiénes se apoya esta página", attrs=' id="m12p-credits-h"')}
        {bi("p", "A machine-checked proof is the work of many people: the mathematicians whose ideas it follows, the volunteers who wrote the library under it, the builders of the checkers, and the people who read and re-ran the results. Each line below says what one of them did, as far as the linked source says, and the license where one applies. Every figure below carries its own credit line, and the full list of sources closes the section.", "Una demostración verificada por máquina es obra de muchas personas: los matemáticos cuyas ideas sigue, los voluntarios que escribieron la biblioteca sobre la que se apoya, quienes construyeron los verificadores y quienes leyeron y volvieron a correr los resultados. Cada línea de abajo dice lo que hizo cada quien, hasta donde lo dice la fuente enlazada, y la licencia cuando aplica. Cada figura de abajo trae su propia línea de crédito, y la lista completa de fuentes cierra la sección.")}
        <nav aria-label="Credit groups" data-aria-en="Credit groups" data-aria-es="Grupos de créditos"><ul class="m12p-credit-strip" data-m12-credit-strip>{"".join(strip)}</ul></nav>
{body}
        {bi("p", "Fermat's note in the 1670 edition reads, in part: “Hanc marginis exiguitas non caperet.” Our translation: “The narrowness of the margin would not hold it.”", "La nota de Fermat en la edición de 1670 dice, en parte: “Hanc marginis exiguitas non caperet.” Nuestra traducción: “Lo estrecho del margen no la contendría.”", "m12p-note", attrs=' data-m12-latin')}
      </section>"""


def _timeline_figure(ctx: dict, n: int) -> str:
    rh = ctx["rh"]
    rows = []
    for t in ctx["timeline"]:
        ken, kes = KIND_WORDS[t["kind"]]
        quote = f'<q lang="en">{esc(t["quote"])}</q> ' if t.get("quote") else ""
        rows.append(
            f'                  <tr data-m12-event="{esc(t["id"])}" data-m12-kind="{esc(t["kind"])}"><th scope="row"><time datetime="{esc(t["date"])}">{esc(t["date"])}</time></th>'
            f'<td>{bi("span", t["title"]["en"], t["title"]["es"])}</td><td>{bi("span", ken, kes)}</td>'
            f'<td><a href="{esc(t["where"])}" rel="noopener noreferrer" data-m12-where>{esc(t["where_label"])}</a></td>'
            f'<td>{quote}{bi("span", t["line"]["en"], t["line"]["es"])}</td>'
            f'<td data-m12-careful>{bi("span", t["careful"]["en"], t["careful"]["es"])}</td></tr>'
        )
    table = _twin("m12p-table-timeline", f"What happened, oldest first, as read on {ctx['read_on']}",
                  f"Lo que pasó, de lo más antiguo a lo más reciente, según lo leído el {ctx['read_on']}",
                  [("Date", "Fecha"), ("What", "Qué"), ("Kind", "Tipo"), ("Where it was published", "Dónde se publicó"),
                   ("In one line", "En una línea"), ("What to be careful about", "Con qué tener cuidado")], rows)
    return f"""      <section class="m12p-figure" id="m12p-fig-timeline" aria-labelledby="m12p-fig-timeline-h">
{_chapter_band("Part 1 · 2026 Context & Reading Map", "Parte 1 · Contexto 2026 y mapa de lectura", "First, see what arrived in late 2026 and which reading move answers each verification question.", "Primero, mira lo que llegó a fines de 2026 y qué paso de lectura responde a cada pregunta de verificación.")}
        {bi("h3", f"{n} · What is happening now", f"{n} · Lo que está pasando ahora", attrs=' id="m12p-fig-timeline-h"')}
        {bi("p", "Between August and November 2026, machine-checked proofs of famous problems arrived one after another, some found with an AI model, and the checking tools were tested and fixed along the way. Each item below names the page where it was published, so you can read the source yourself. A claim is not a review: a ring marks a check by someone other than the claimant.", "Entre agosto y noviembre de 2026 llegaron, una tras otra, demostraciones verificadas por máquina de problemas famosos, algunas encontradas con un modelo de IA, y en el camino se pusieron a prueba y se corrigieron las herramientas de verificación. Cada punto de abajo nombra la página donde se publicó, para que leas la fuente por tu cuenta. Una afirmación no es una revisión: un anillo marca una revisión de alguien distinto de quien afirma.")}
        <aside class="m12p-callout" data-m12-rh aria-labelledby="m12p-rh-h">
          {bi("p", f"The Riemann Hypothesis, as of {rh['as_of']}", f"La hipótesis de Riemann, al {rh['as_of']}", "m12p-card-k", attrs=' id="m12p-rh-h"')}
          <blockquote cite="{esc(rh['url'])}" lang="en"><p>{esc(rh['quote'])}</p></blockquote>
          <p class="m12p-quote-src"><a href="{esc(rh['url'])}" rel="noopener noreferrer">{esc(rh['by'])}, {esc(rh['date'])}</a></p>
          {bi("p", "The joint statement is by the Lean FRO and the Mathlib Initiative. It says the Lean and Mathlib communities rallied to verify the proof against four criteria, and it reads: “We hereby certify that both the statement and the proof … are correct.” Levent Alpöge released the proof on his personal site; Anthropic's August post calls him one of “Anthropic's own mathematicians”, and his own site names Anthropic. Nobody in the sources read here claims that mathematicians yet understand the argument; the statement itself looks forward to work that will help explain its new ideas.", "La declaración conjunta es del Lean FRO y la Mathlib Initiative. Dice que las comunidades de Lean y Mathlib se unieron para verificar la demostración según cuatro criterios, y afirma (en inglés): “We hereby certify that both the statement and the proof … are correct.” Levent Alpöge publicó la demostración en su sitio personal; la publicación de Anthropic de agosto lo llama uno de “Anthropic's own mathematicians”, y su propio sitio nombra a Anthropic. En las fuentes leídas aquí nadie dice que los matemáticos ya entiendan el argumento; la propia declaración espera el trabajo que ayude a explicar sus ideas nuevas.", "m12p-note")}
          <p class="m12p-quote-src">{_src_links(ctx, ["rh_statement", "zeta_post", "alpoge_site"])}</p>
        </aside>
        <figure class="m12p-fig">
          <div class="m12p-controls" data-m12-controls="timeline" hidden>
            {bi("button", "Draw the lines from checks to claims", "Dibujar las líneas de las revisiones a las afirmaciones", "m12p-btn", ' type="button" data-m12-rings aria-pressed="false"')}
          </div>
          {_stage("timeline", ("What happened in formal mathematics, August to November 2026", "Lo que pasó en las matemáticas formales, de agosto a noviembre de 2026"), ("A vertical rail, oldest at the top. A filled circle marks a claim, a ring marks a check by someone other than the claimant, a small square marks a fix to the checking tools. Each mark is labelled with its date, a short title and where it was published.", "Un riel vertical, lo más antiguo arriba. Un círculo relleno marca una afirmación, un anillo marca una revisión de alguien distinto de quien afirma y un cuadrado pequeño marca un arreglo de las herramientas de verificación. Cada marca lleva su fecha, un título breve y dónde se publicó."))}
          <p class="m12p-live" aria-live="polite" data-m12-live="timeline"></p>
{table}
{_legend("timeline")}
          <figcaption>
{_prov("Every date, title and link comes from the data file, which records the page each item was published on; each page was re-opened on " + ctx['read_on'] + ". Shapes, not colors, tell the kinds apart. The table also lists the 3SUM and APSP paper, which the drawing leaves out to keep October readable.", "Cada fecha, título y enlace sale del archivo de datos, que registra la página donde se publicó cada punto; cada página se volvió a abrir el " + ctx['read_on'] + ". Las formas, no los colores, distinguen los tipos. La tabla también incluye el artículo de 3SUM y APSP, que el dibujo omite para que octubre se pueda leer.")}
{_limit("A claim is not a review, and a machine check covers only the statement typed in. News stories and search summaries were left out; only pages that the claimants, checkers or tool makers published themselves are listed. Anthropic's items are another party's announced work, described from its own pages.", "Una afirmación no es una revisión, y una verificación por máquina solo cubre el enunciado tal como se escribió. Se dejaron fuera notas periodísticas y resúmenes de buscadores; solo aparecen páginas que publicaron quienes afirman, quienes revisan o quienes hacen las herramientas. Los puntos de Anthropic son trabajo anunciado por otra parte, descrito a partir de sus propias páginas.")}
{_credit(ctx, ["formal_math"])}
          </figcaption>
        </figure>
      </section>"""


def _criteria_figure(ctx: dict, n: int) -> str:
    moves = {m["n"]: m for m in ctx["moves"]}
    c_letters = {1: "A", 2: "B", 3: "C", 4: "D"}
    rows = []
    for c in ctx["criteria"]:
        cid = c_letters.get(c["n"], str(c["n"]))
        mv_en = "; ".join(f"Move {m} · {moves[m]['name']['en']} (figure {moves[m]['figure']})" for m in c["moves"]) or "none on this page"
        mv_es = "; ".join(f"Paso {m} · {moves[m]['name']['es']} (figura {moves[m]['figure']})" for m in c["moves"]) or "ninguno en esta página"
        rows.append(
            f'                  <tr data-m12-criterion="{esc(c["n"])}"><th scope="row">{esc(cid)}</th><td lang="en"><q>{esc(c["statement"])}</q></td>'
            f'<td lang="en"><q>{esc(c["xena"])}</q></td><td>{bi("span", c["plain"]["en"], c["plain"]["es"])}</td>'
            f'<td data-m12-moves="{esc(json.dumps(c["moves"]))}">{bi("span", mv_en, mv_es)}</td></tr>'
        )
    table = _twin("m12p-table-criteria", "The four criteria of the joint statement, the Xena Project questions they cite, and the moves on this page",
                  "Los cuatro criterios de la declaración conjunta, las preguntas del blog Xena Project que citan y los pasos de esta página",
                  [("Question", "Pregunta"), ("Joint statement (quoted)", "Declaración conjunta (cita)"), ("Xena Project question (quoted)", "Pregunta de Xena Project (cita)"),
                   ("In plain words", "En palabras sencillas"), ("Moves on this page (our mapping)", "Pasos en esta página (nuestra correspondencia)")], rows)
    return f"""      <section class="m12p-figure" id="m12p-fig-criteria" aria-labelledby="m12p-fig-criteria-h">
        {bi("h3", f"{n} · Four questions, six moves", f"{n} · Cuatro preguntas, seis pasos", attrs=' id="m12p-fig-criteria-h"')}
        {bi("p", "The Lean FRO and Mathlib statement on the Riemann Hypothesis rests on four criteria, which it takes from a Xena Project post of 12 November 2026. This page teaches six moves a reader can make, labelled M1 to M6 in the order the figures below present them. The strip shows which moves help with which question (A to D). Question B has no move of its own here, so no line leaves it: nothing on this page can run a whole library build for you. Move 1 (M1) answers none of the four on its own: it shows how the ingredient label of Move 2 (M2) reacts when a lemma is missing.", "La declaración del Lean FRO y Mathlib sobre la hipótesis de Riemann se apoya en cuatro criterios, que toma de una entrada del blog Xena Project del 12 de noviembre de 2026. Esta página enseña seis pasos que puede dar quien lee, etiquetados P1 a P6 en el orden en que los presentan las figuras de abajo. La franja muestra qué pasos ayudan con cada pregunta (A a D). La pregunta B no tiene un paso propio aquí, así que de ella no sale ninguna línea: nada en esta página puede compilar una biblioteca completa por ti. El paso 1 (P1) no responde por sí solo a ninguna de las cuatro: muestra cómo reacciona la etiqueta de ingredientes del paso 2 (P2) cuando falta un lema.")}
        <figure class="m12p-fig">
          {_stage("criteria", ("Four questions joined to six reading moves", "Cuatro preguntas unidas a seis pasos de lectura"), ("Left column, Questions: the four criteria of the joint statement, labelled A to D. Right column, Moves: the six moves of this page, labelled M1 to M6 in page order. A line joins a question to each move that helps a reader with it; Question B has no line.", "Columna izquierda, Preguntas: los cuatro criterios de la declaración conjunta, de la A a la D. Columna derecha, Pasos: los seis pasos de esta página, de P1 a P6 en el orden de la página. Una línea une cada pregunta con cada paso que ayuda a revisarla; la pregunta B no tiene línea."))}
{table}
          <figcaption>
{_prov("The four criteria are quoted from the joint statement and the questions from the Xena Project post it cites. Which move helps with which criterion is this site's reading, not theirs.", "Los cuatro criterios se citan de la declaración conjunta y las preguntas, de la entrada de Xena Project que esta cita. Qué paso ayuda con cada criterio es la lectura de este sitio, no la de ellos.")}
{_limit("Question B (Criterion 2, the library compiles) needs the full build, which this site did not run for any of these proofs; the moves here only show what to look for. Passing all four means Lean accepts a proof of that statement, not that a person understands it.", "La pregunta B (criterio 2, la biblioteca compila) requiere la compilación completa, que este sitio no corrió para ninguna de estas demostraciones; aquí los pasos solo muestran qué buscar. Cumplir los cuatro significa que Lean acepta una demostración de ese enunciado, no que una persona la entienda.")}
          <p class="m12p-credit" data-m12-credit="rh_statement,xena_check">{bi("span", "Credit.", "Crédito.", "m12p-credit-k")} {bi("span", "Criteria quoted from the joint statement of the Lean FRO and the Mathlib Initiative (2026-11-21); questions quoted from the Xena Project post it cites, “…and the proof is checked in Lean” (2026-11-12). Short quotations with links; no license is stated on either page.", "Criterios citados de la declaración conjunta del Lean FRO y la Mathlib Initiative (2026-11-21); preguntas citadas de la entrada de Xena Project que esta cita, “…and the proof is checked in Lean” (2026-11-12). Citas breves con enlace; ninguna de las dos páginas indica una licencia.")} {_src_links(ctx, ["rh_statement", "xena_check"])}</p>
          </figcaption>
        </figure>
      </section>"""


def _lanes_figure(ctx: dict, d: dict, n: int) -> str:
    lc = ctx["leanchecker"]
    rows = []
    for r in lc["runs"]:
        rows.append(
            f'                  <tr data-m12-lc="{esc(r["label"])}"><th scope="row"><code>{esc(r["command"])}</code></th>'
            f'<td data-m12-exit="{esc(r["exit"])}"><code>{esc(r["exit"])}</code></td><td><code>{esc(r["output"])}</code></td><td>{esc(r["seconds"])} s</td></tr>'
        )
    men, mes, mattrs = _move_label(ctx, [5], n, ", tried here on the toy chain", ", probado aquí sobre la cadena de juguete")
    none_ax = ", ".join(f"{k}: {'no axioms' if not v['axioms'] else v['axioms']}" for k, v in d["chain"]["runs"]["none"]["theorems"].items())
    table = _twin("m12p-table-lanes", f"leanchecker runs on the compiled toy chain ({d['lean_version'].split(',')[0].replace('Lean (version ', 'Lean ')}, run {d['run_date']})",
                  f"Corridas de leanchecker sobre la cadena de juguete compilada ({d['lean_version'].split(',')[0].replace('Lean (version ', 'Lean ')}, corrida del {d['run_date']})",
                  [("Command", "Comando"), ("Exit code", "Código de salida"), ("Printed", "Impreso"), ("Time", "Tiempo")], rows)
    doc = lc["doc"]
    doc_display = doc["text"].replace('"environment hacking"', "‘environment hacking’")
    return f"""      <section class="m12p-figure" id="m12p-fig-lanes" aria-labelledby="m12p-fig-lanes-h">
        {bi("h3", f"{n} · A second checker, run here on the toy chain", f"{n} · Un segundo verificador, corrido aquí sobre la cadena de juguete", attrs=' id="m12p-fig-lanes-h"')}
        {bi("p", men, mes, "m12p-card-k m12p-move-k", mattrs)}
        {bi("p", "Lean ships a second checking program, leanchecker (formerly lean4checker). It takes a compiled file and replays every declaration in it through Lean's kernel again. This site compiled the unchanged toy chain from figure 3 and ran it, three ways, on this machine. Its output is short: it names the module it replays and exits with 0 when nothing is wrong.", "Lean incluye un segundo programa de verificación, leanchecker (antes lean4checker). Toma un archivo compilado y vuelve a pasar cada declaración por el núcleo de Lean. Este sitio compiló la cadena de juguete de la figura 3, sin cambios, y la corrió de tres maneras en esta máquina. Su salida es breve: nombra el módulo que vuelve a pasar y termina con 0 cuando no hay ningún problema.")}
        <figure class="m12p-fig">
          {_stage("lanes", ("Lean and leanchecker, side by side, on the same toy chain", "Lean y leanchecker, lado a lado, sobre la misma cadena de juguete"), ("Left lane: Lean compiled Chain.lean and printed that stepA, stepB and stepC use no axioms. Right lane: leanchecker replayed the compiled module three ways and exited with 0 each time; a control run on a missing module exited with 1. A shared band underneath says both trust Lean's logic.", "Carril izquierdo: Lean compiló Chain.lean e imprimió que stepA, stepB y stepC no usan axiomas. Carril derecho: leanchecker volvió a pasar el módulo compilado de tres maneras y terminó con 0 cada vez; una corrida de control sobre un módulo que no existe terminó con 1. Una banda compartida abajo dice que ambos confían en la lógica de Lean."))}
{table}
          <figcaption>
{_prov(f"Every line is a recorded run: the command, its exit code, what it printed and how long it took. The compile step was {lc['compile']['command']} (exit {lc['compile']['exit']}); Lean printed {none_ax} for the same file in figure 3.", f"Cada línea es una corrida registrada: el comando, su código de salida, lo que imprimió y cuánto tardó. La compilación fue {lc['compile']['command']} (salida {lc['compile']['exit']}); Lean imprimió los axiomas del mismo archivo en la figura 3.")}
{_limit(f"leanchecker uses Lean's own kernel, so it is not an independent kernel like nanoda; its own source says: “{doc_display}” ({doc['file']}, line {doc['line']}). A toy chain of three theorems shows how the tool is used, not that any large proof is correct.", f"leanchecker usa el propio núcleo de Lean, así que no es un núcleo independiente como nanoda; su propio código dice (en inglés): “{doc_display}” ({doc['file']}, línea {doc['line']}). Una cadena de juguete de tres teoremas muestra cómo se usa la herramienta, no que una demostración grande sea correcta.")}
{_credit(ctx, ["leanchecker", "site_lean"])}
          </figcaption>
        </figure>
      </section>"""


def _fmt(v: int) -> str:
    return f"{v:,}"


def _scale_shown(s: dict) -> str:
    """A number as its source states it: "13 million" stays words, an exact count gets thousands separators."""
    return bi("span", s["display"]["en"], s["display"]["es"]) if s.get("display") else _fmt(s["value"])


def _scale_figure(ctx: dict, commit: str, n: int) -> str:
    idx = _src_index(ctx)
    rows = []
    for s in ctx["scale"]:
        chk = s["check"]
        how = {"file_size": ("file size from the GitHub API, re-checked against the data file", "tamaño del archivo según la API de GitHub, revisado contra el archivo de datos"),
               "readme": ("found in the quoted README line, re-checked in the browser", "aparece en la línea citada del README, revisado en el navegador"),
               "cited": ("as the cited page states it; not re-counted here", "como lo dice la página citada; no se volvió a contar aquí")}[chk["kind"]]
        rows.append(
            f'                  <tr data-m12-scale="{esc(s["id"])}"><th scope="row">{bi("span", s["label"]["en"], s["label"]["es"])}</th>'
            f'<td data-m12-value="{esc(s["value"])}">{_scale_shown(s)}</td><td>{bi("span", s["unit"]["en"], s["unit"]["es"])}</td>'
            f'<td><a href="{esc(idx[s["source"]]["url"])}" rel="noopener noreferrer">{esc(idx[s["source"]]["title"])}</a></td>'
            f'<td>{bi("span", *how)}</td></tr>'
        )
    table = _twin("m12p-table-scale", "The numbers on the ruler, with their sources", "Los números de la regla, con sus fuentes",
                  [("What", "Qué"), ("Number", "Número"), ("Unit", "Unidad"), ("Source", "Fuente"), ("How it is checked", "Cómo se revisa")], rows)
    return f"""      <section class="m12p-figure" id="m12p-fig-scale" aria-labelledby="m12p-fig-scale-h">
        {bi("h3", f"{n} · How big is too big to read?", f"{n} · ¿Qué tan grande es demasiado grande para leer?", attrs=' id="m12p-fig-scale-h"')}
        {bi("p", "The part a person reads can be tiny next to the part a machine checks. The ruler puts the numbers on one logarithmic scale, where each step down is ten times more. They count different things (bytes, theorems, modules, declarations, lines), so read each mark with its unit.", "La parte que lee una persona puede ser diminuta junto a la que revisa una máquina. La regla pone los números en una sola escala logarítmica, donde cada paso hacia abajo vale diez veces más. Cuentan cosas distintas (bytes, teoremas, módulos, declaraciones, líneas), así que lee cada marca con su unidad.")}
        <figure class="m12p-fig">
          {_stage("scale", ("The sizes behind two machine-checked proofs, on a logarithmic ruler", "Los tamaños detrás de dos demostraciones verificadas por máquina, en una regla logarítmica"), ("A ruler from one hundred to one hundred million, each tick ten times the last. Seven marks, from the 868-byte statement file to the line count of the Riemann Hypothesis library as its cited pages give it, each labelled with its number, its unit and what it counts.", "Una regla de cien a cien millones, cada marca diez veces la anterior. Siete marcas, del archivo de enunciado de 868 bytes al conteo de líneas de la biblioteca de la hipótesis de Riemann según sus páginas citadas, cada una con su número, su unidad y lo que cuenta."))}
{table}
{_legend("scale")}
          <figcaption>
{_prov("Five numbers come from the Fermat repository at the pinned commit (two file sizes from the GitHub API, three from README lines the page quotes and re-checks). The two line counts are drawn only as the cited pages state them.", "Cinco números salen del repositorio de Fermat en el commit fijado (dos tamaños de archivo de la API de GitHub y tres de líneas del README que la página cita y revisa). Los dos conteos de líneas se dibujan solo como los dicen las páginas citadas.")}
{_limit("Size is not difficulty, and a line count depends on how a program is written. The Fermat and Riemann numbers come from different projects and counts, so the ruler compares orders of magnitude, nothing finer.", "El tamaño no es dificultad, y un conteo de líneas depende de cómo se escribe un programa. Los números de Fermat y de Riemann vienen de proyectos y conteos distintos, así que la regla compara órdenes de magnitud y nada más fino.")}
{_credit(ctx, [], changed=True, commit=commit, fermat_short=True)}
          </figcaption>
        </figure>
      </section>"""


def _trust_figure(ctx: dict, n: int) -> str:
    idx = _src_index(ctx)
    cols = ctx["trust"]["columns"]
    head = [("Result", "Resultado")] + [_pair(c["title"]) for c in cols]
    rows = []
    for r in ctx["trust"]["rows"]:
        cells = []
        for c in cols:
            v = r["cells"][c["id"]]
            ven, ves = VALUE_WORDS[v["value"]]
            mark = "" if v["value"] == "quoted" else f'{bi("strong", ven, ves)} '
            links = "".join(
                f' <a href="{esc(idx[sid]["url"])}" rel="noopener noreferrer" class="m12p-srcmark" data-m12-srcmark="{esc(sid)}" '
                f'aria-label="source: {esc(idx[sid]["title"])}" data-aria-en="source: {esc(idx[sid]["title"])}" '
                f'data-aria-es="fuente: {esc(idx[sid]["title"])}"><span aria-hidden="true">↗</span></a>'
                for sid in [v["source"]] + v.get("also", []))
            cells.append(f'<td data-m12-trust="{esc(c["id"])}" data-m12-value="{esc(v["value"])}">{mark}{bi("span", v["text"]["en"], v["text"]["es"])}{links}</td>')
        rows.append(f'                  <tr data-m12-row="{esc(r["id"])}"><th scope="row">{bi("span", r["label"]["en"], r["label"]["es"])}</th>{"".join(cells)}</tr>')
    table = _twin("m12p-table-trust", f"Trust card: what each primary page says, as of {ctx['as_of']}", f"Tarjeta de confianza: lo que dice cada página primaria, al {ctx['as_of']}",
                  head, rows)
    return f"""      <section class="m12p-figure" id="m12p-fig-trust" aria-labelledby="m12p-fig-trust-h">
        {bi("h3", f"{n} · The trust card", f"{n} · La tarjeta de confianza", attrs=' id="m12p-fig-trust-h"')}
        {bi("p", "Six results from 2026, and six questions you can ask of each. Every cell says only what the result's own pages say; where they are silent, the cell says not stated. The same card is planned for the other pages of this series.", "Seis resultados de 2026 y seis preguntas que puedes hacerle a cada uno. Cada celda dice solo lo que dicen las páginas del propio resultado; donde no dicen nada, la celda dice no se indica. Está previsto que la misma tarjeta aparezca en las otras páginas de esta serie.")}
        <figure class="m12p-fig">
          {_stage("trust", ("Trust card: six results and five verification columns", "Tarjeta de confianza: seis resultados y cinco columnas de verificación"), ("A grid with one row per result and five columns (Lean, 2nd kernel, compared, human, refereed). Each cell says its answer in words: yes, in part, no, or not stated. The fill repeats the answer: solid for yes, light for in part, an outline for no, a dashed outline for not stated. The full six-column table below adds who found each result.", "Una cuadrícula con una fila por resultado y cinco columnas (Lean, 2.º núcleo, cotejado, humano, arbitrado). Cada celda dice su respuesta con palabras: sí, en parte, no o no se indica. El relleno repite la respuesta: sólido para sí, claro para en parte, solo contorno para no, contorno punteado para no se indica. La tabla completa de seis columnas abajo añade quién encontró cada resultado."))}
          {bi("p", "The full wording of every cell, with its source link, is in the table below.", "El texto completo de cada celda, con el enlace a su fuente, está en la tabla de abajo.", "m12p-note")}
{table}
{_legend("trust")}
          <figcaption>
{_prov("Each cell quotes or closely paraphrases one primary page: a repository README or metadata file at the pinned commit, a paper, or the post of the people who ran the check. Quotations are kept under fifteen words.", "Cada celda cita o parafrasea de cerca una página primaria: un README o un archivo de metadatos del repositorio en el commit fijado, un artículo o la publicación de quienes corrieron la revisión. Las citas tienen menos de quince palabras.")}
{_limit("A yes in one column says nothing about the others: a proof can pass every machine check and still be unread by any mathematician, and a statement can be compared exactly and still say something other than what was meant. Refereed means journal peer review; none of these six records it as done.", "Un sí en una columna no dice nada de las otras: una demostración puede pasar todas las verificaciones por máquina y aun así no haberla leído ningún matemático, y un enunciado puede compararse con exactitud y aun así decir algo distinto de lo que se quería. Arbitrado significa revisión por pares de una revista; ninguno de estos seis la registra como hecha.")}
{_credit(ctx, ["formal_math"], fermat_short=True)}
          </figcaption>
        </figure>
      </section>"""


def _people_list(ctx: dict) -> str:
    idx = _src_index(ctx)
    nodes = ctx["people"]["nodes"]
    edges = ctx["people"]["edges"]
    by_id = {nd["id"]: nd for nd in nodes}
    shape_words = {"person": ("person", "persona"), "group": ("group", "grupo"), "tool": ("AI or tool", "IA o herramienta")}
    bands = []
    for band in ctx["people"]["bands"]:
        items = []
        for nd in (x for x in nodes if x["band"] == band["id"]):
            sen, ses = shape_words[nd["shape"]]
            out_edges = [e for e in edges if e["from"] == nd["id"] or e["to"] == nd["id"]]
            ed = "".join(
                (lambda target: (
                    f'<li data-m12-edge="{esc(e["from"])}->{esc(e["to"])}">{bi("span", e["verb"]["en"], e["verb"]["es"])}: '
                    f'{bi("span", target["label"], target.get("label_es", target["label"]))}</li>'
                ))(by_id[e["to"] if e["from"] == nd["id"] else e["from"]])
                for e in out_edges)
            edges_html = f'<ul class="m12p-edges">{ed}</ul>' if ed else ""
            note = f' {bi("span", nd["note"]["en"], nd["note"]["es"], "m12p-muted")}' if nd.get("note") else ""
            yen, yes_ = _pair(nd["year"])
            name_en, name_es = _pair(nd["name"])
            head = (f'{bi("strong", nd["label"], nd.get("label_es", nd["label"]))} <span class="m12p-muted">({bi("span", f"{sen}, {yen}", f"{ses}, {yes_}")})</span> '
                    f'{bi("span", name_en, name_es)}: {bi("span", nd["role"]["en"], nd["role"]["es"])}.{note} '
                    f'<a href="{esc(idx[nd["source"]]["url"])}" rel="noopener noreferrer">{bi("span", "source: " + idx[nd["source"]]["title"], "fuente: " + idx[nd["source"]]["title"])}</a>')
            if nd.get("members"):
                # The entry's first line stays on the list number; the names open below it.
                k = len(nd["members"])
                mem = "".join(f'<li>{bi("span", *_pair(m))}</li>' if isinstance(m, dict) else f"<li>{esc(m)}</li>" for m in nd["members"])
                if nd["id"] == "imperial":
                    sum_en = "Show the 17 names and group line its source prints"
                    sum_es = "Mostrar los 17 nombres y la línea de grupo que imprime su fuente"
                else:
                    sum_en = f"Show the {k} names its source prints"
                    sum_es = f"Mostrar los {k} nombres que imprime su fuente"
                items.append(f'          <li data-m12-person="{esc(nd["id"])}" data-m12-shape="{esc(nd["shape"])}">{head}'
                             f'<details>{bi("summary", sum_en, sum_es)}<ul class="m12p-members">{mem}</ul></details>{edges_html}</li>')
            else:
                items.append(f'          <li data-m12-person="{esc(nd["id"])}" data-m12-shape="{esc(nd["shape"])}">{head}{edges_html}</li>')
        ten, tes = _pair(band["title"])
        bands.append(f'        <li data-m12-band="{esc(band["id"])}">{bi("h4", f"{ten} ({band["years"]})", f"{tes} ({band["years"]})")}\n        <ol class="m12p-people-band">\n' + "\n".join(items) + "\n        </ol></li>")
    inner_ol = '      <ol class="m12p-people-list" id="m12p-people-list" data-m12-people-list>\n' + "\n".join(bands) + "\n      </ol>"
    return (
        '      <details class="m12p-twin m12p-people-twin" id="m12p-people-details" open>\n'
        f'        {bi("summary", "Ordered list: people, groups and repository links", "Lista ordenada: personas, grupos y enlaces al repositorio")}\n'
        f'{inner_ol}\n      </details>'
    )


def _people_figure(ctx: dict, n: int) -> str:
    return f"""      <section class="m12p-figure" id="m12p-fig-people" aria-labelledby="m12p-fig-people-h">
        {bi("h3", f"{n} · The people behind one proof", f"{n} · Las personas detrás de una demostración", attrs=' id="m12p-fig-people-h"')}
        {bi("p", "From a note in a 1670 book to a machine check in 2026: who made the Fermat proof and its Lean check possible. Every mark is the same size, because no ranking is meant. People are circles, groups are circles with a dot, and AI models and tools are rounded squares. A line joins two marks only where a file of the Fermat repository states the link, and the list below says which file.", "De una nota en un libro de 1670 a una verificación por máquina en 2026: quiénes hicieron posible la demostración de Fermat y su verificación en Lean. Todas las marcas tienen el mismo tamaño, porque no se pretende ningún orden de importancia. Las personas son círculos, los grupos son círculos con un punto, y los modelos de IA y las herramientas son cuadrados redondeados. Una línea une dos marcas solo donde un archivo del repositorio de Fermat dice el vínculo, y la lista de abajo dice cuál archivo.")}
        <figure class="m12p-fig">
          <div class="m12p-stage m12p-people-stage" data-m12-fig="people" data-title-en="Who made the Fermat proof and its machine check: four groups, 1670 to 2026" data-title-es="Quiénes hicieron la demostración de Fermat y su verificación por máquina: cuatro grupos, de 1670 a 2026" data-desc-en="Four columns in time order: the record, the proof, the formal library and the machine-checked proof. Equal-size marks; circles for people, circles with a dot for groups, rounded squares for AI and tools. Lines run to the Lean proof only where a repository file states the link. The ordered list after the picture holds the same entries." data-desc-es="Cuatro columnas en orden de tiempo: el registro, la demostración, la biblioteca formal y la demostración verificada por máquina. Marcas del mismo tamaño; círculos para personas, círculos con un punto para grupos, cuadrados redondeados para IA y herramientas. Las líneas van a la demostración en Lean solo donde un archivo del repositorio dice el vínculo. La lista ordenada después del dibujo tiene las mismas entradas." data-describedby="m12p-people-list"></div>
{_people_list(ctx)}
{_legend("people")}
          <figcaption>
{_prov("One list in the data file draws both the picture and the ordered list, so they cannot drift apart. Groups open to show every name their source prints. Edges come from formalization.yaml, NOTICE, README and PROOF-PATH.md of the Fermat repository; Kevin Buzzard's review and Tianyi Peng's role come from Anthropic's post, so they carry no line.", "Una sola lista del archivo de datos dibuja la imagen y la lista ordenada, así que no pueden separarse. Los grupos se abren para mostrar cada nombre que imprime su fuente. Las líneas salen de formalization.yaml, NOTICE, README y PROOF-PATH.md del repositorio de Fermat; la revisión de Kevin Buzzard y el papel de Tianyi Peng salen de la publicación de Anthropic, así que no llevan línea.")}
{_limit("A line means a file names the link, not that one person influenced another; no influence between the historical mathematicians is drawn. The one-line descriptions of Frey, Serre, Ribet and Wiles are this site's plain summaries and are awaiting a mathematician's reading. Wiles, Taylor and Wiles, and Darmon, Diamond and Taylor are marked not-contacted by the repository: they did not review the formalization.", "Una línea significa que un archivo nombra el vínculo, no que una persona influyera en otra; no se dibuja ninguna influencia entre los matemáticos históricos. Las descripciones de una línea de Frey, Serre, Ribet y Wiles son resúmenes sencillos de este sitio y esperan la lectura de un matemático. El repositorio marca como not-contacted a Wiles, a Taylor y Wiles, y a Darmon, Diamond y Taylor: no revisaron la formalización.")}
{_credit(ctx, ["imperial", "mathlib"], commit=FLT_COMMIT_FOR_CREDIT, fermat_short=True)}
          </figcaption>
        </figure>
      </section>"""


FLT_COMMIT_FOR_CREDIT = "6e837e75355538c7f80bab5b956861e86c4eacc2"


def _sources_block(ctx: dict) -> str:
    items = []
    for s in ctx["sources"]:
        if s.get("note"):
            nen, nes = _pair(s["note"])
            note = f' · {bi("span", nen, nes)}'
        else:
            note = ""
        len_, les = _pair(s["licence"])
        pub_en = f'published {s["published"]}' if s["published"] != "not stated" else "published: not stated"
        if isinstance(s["published"], dict):
            pub_en = f'published: {s["published"]["en"]}'
            pub_es = f'publicado: {s["published"]["es"]}'
        else:
            pub_en = f'published {s["published"]}'
            pub_es = f'publicado: no se indica' if s["published"] == "not stated" else f'publicado el {s["published"]}'
        items.append(
            f'        <li data-m12-source="{esc(s["id"])}"><a href="{esc(s["url"])}" rel="noopener noreferrer">{esc(s["title"])}</a> · '
            f'{esc(s["owner"])} · {bi("span", "license: " + len_, "licencia: " + les)} · '
            f'{bi("span", pub_en, pub_es)} · {bi("span", "read " + s["read_on"], "leído el " + s["read_on"])}{note}</li>'
        )
    lines = "".join(
        f'<li>{bi("span", v["en"], v["es"])}'
        + (f' {bi("span", ctx["notice_note"]["en"], ctx["notice_note"]["es"])} {_apache_link()}' if k == "flt" else "")
        + (f" {_apache_link()}" if k == "formal_math" else "")
        + "</li>"
        for k, v in ctx["credit_lines"].items())
    return f"""      <section class="m12p-sources" id="m12p-sources" aria-labelledby="m12p-sources-h" data-m12-sources-list>
        {bi("h3", "Credits and licenses", "Créditos y licencias", attrs=' id="m12p-sources-h"')}
        {bi("p", "Every source this section quotes or draws from, with its license as stated and the date it was read. Quotations are short and linked. Lean names, code and quoted text stay in English.", "Cada fuente que esta sección cita o dibuja, con su licencia tal como se indica y la fecha en que se leyó. Las citas son breves y llevan enlace. Los nombres de Lean, el código y el texto citado se quedan en inglés.")}
        <ol class="m12p-source-list">
{chr(10).join(items)}
        </ol>
        {bi("p", "Credit lines used under the figures:", "Líneas de crédito usadas bajo las figuras:", "m12p-card-k")}
        <ul class="m12p-credit-lines">{lines}</ul>
        <p class="m12p-note">{bi("span", "The Fermat repository's NOTICE and ATTRIBUTION.md list every credited file and author. The license text:", "El NOTICE y el ATTRIBUTION.md del repositorio de Fermat enumeran cada archivo y autor con crédito. El texto de la licencia:")} {_apache_link()}</p>
      </section>"""


# The hero's "Why it matters" box for the retitled page (proof reading); the ML-KEM text that used to sit there moves
# to the start of the second topic (render_second_topic_intro).
WHY_EN = ("A proof that runs to millions of lines can be checked by a machine, but no person reads it all. Trust then "
          "rests on a few things a reader can look at: the statement, the axioms it uses, a second checker, and a check "
          "that the proved statement is the one that was meant.")
WHY_ES = ("Una demostración de millones de líneas la puede verificar una máquina, pero ninguna persona la lee completa. "
          "La confianza descansa entonces en unas cuantas cosas que quien lee puede revisar: el enunciado, los axiomas "
          "que usa, un segundo verificador y una comprobación de que el enunciado demostrado es el que se quería.")


def render_second_topic_intro(why_en: str, why_es: str) -> str:
    """Where the second topic (the ML-KEM acts) begins: its own heading and its 'Why it matters' text."""
    return f"""    <div class="m12p m12p-topic-wrap">
    <aside class="m12p-second-topic" aria-labelledby="m12p-second-topic-h" data-m12-second-topic>
      {bi("h2", "Second topic: the ML-KEM lattice standard", "Segundo tema: el estándar de retículos ML-KEM", attrs=' id="m12p-second-topic-h"')}
      {bi("p", "Why it matters", "Por qué importa", "m12p-card-k")}
      {bi("p", why_en, why_es)}
    </aside>
    </div>
"""


def render_reading_proof_section(rel_res: str = "../..") -> str:
    d = load_data()
    ctx = d["context"]
    sha = data_sha256()
    ver = d["lean_version"].split(",")[0].replace("Lean (version ", "Lean ")
    run_date = d["run_date"]
    repo = d["repository"]
    files = repo["files"]
    commit = repo["commit"]
    readme = files["readme"]["excerpts"]
    chain = d["chain"]
    omega = chain["omega_variant"]["theorems"]
    labels = d["labels"]
    mis = d["misstated"]
    vals = mis["values"]
    read, meant, witness = vals["read"], vals["meant"], mis["statement"]["witness"]
    read_txt = ", ".join(str(x) for x in read)
    xs = [p[0] for p in vals["pairs"]]
    modules_n = readme["modules"]["text"].split()[1]  # "All 60,475 modules ..." -> "60,475"
    omega_c = ", ".join(omega["stepC"]["axioms"])

    # ---------- figure 1: knockout map + ingredient labels ----------
    chain_rows = []
    for key, run in chain["runs"].items():
        for name in chain["theorems"]:
            t = run["theorems"][name]
            st = node_status(t)
            chain_rows.append(
                f'                  <tr data-m12-run="{esc(key)}" data-m12-theorem="{esc(name)}">'
                f'<td>{bi("span", *RUN_NAMES[key])}</td><th scope="row"><code>{esc(name)}</code></th>'
                f'<td data-m12-status="{st}">{bi("span", *STATUS_WORDS[st])}</td>'
                f'<td>{_list_cell(t["errors"] if t["present"] else None)}</td>'
                f'<td data-m12-axioms="{esc(json.dumps(t["axioms"]))}">{_axioms_cell(t["axioms"])}</td>'
                f'<td>{_list_cell(t["uses"])}</td></tr>'
            )
    chain_table = _twin(
        "m12p-table-chain",
        f"Lean output for the three runs of Chain.lean ({ver}, run {run_date})",
        f"Salida de Lean de las tres corridas de Chain.lean ({ver}, corrida del {run_date})",
        [("Run", "Corrida"), ("Theorem", "Teorema"), ("Status (computed here)", "Estado (calculado aquí)"),
         ("Lean errors on its line", "Errores de Lean en su línea"), ("#print axioms (Lean printed)", "#print axioms (impreso por Lean)"),
         ("Names its proof mentions (Lean printed)", "Nombres que menciona su demostración (impreso por Lean)")],
        chain_rows,
    )
    label_rows = []
    for row in labels["rows"] + [{"name": "looks_like_x_is_five", "axioms": mis["statement"]["axioms"]}]:
        red = [a for a in row["axioms"] if is_red(a)]
        amber = [a for a in row["axioms"] if is_amber(a)]
        parts_en = (["red: " + ", ".join(red)] if red else []) + (["amber: " + ", ".join(amber)] if amber else [])
        parts_es = (["rojo: " + ", ".join(red)] if red else []) + (["ámbar: " + ", ".join(amber)] if amber else [])
        drawn = bi("span", "; ".join(parts_en), "; ".join(parts_es)) if parts_en else bi("span", "plain", "sin color")
        label_rows.append(
            f'                  <tr data-m12-label="{esc(row["name"])}"><th scope="row"><code>{esc(row["name"])}</code></th>'
            f'<td data-m12-axioms="{esc(json.dumps(row["axioms"]))}">{_axioms_cell(row["axioms"])}</td><td>{drawn}</td></tr>'
        )
    label_table = _twin(
        "m12p-table-labels",
        f"Ingredient labels Lean printed for Labels.lean and Misstated.lean ({ver})",
        f"Etiquetas de ingredientes que Lean imprimió para Labels.lean y Misstated.lean ({ver})",
        [("Theorem", "Teorema"), ("#print axioms (Lean printed)", "#print axioms (impreso por Lean)"), ("Drawn as", "Se dibuja")],
        label_rows,
    )
    none_run = chain["runs"]["none"]

    fig1 = f"""      <section class="m12p-figure" id="m12p-fig-knockout" aria-labelledby="m12p-fig-knockout-h">
{_chapter_band("Part 2 · Moves 1 and 2: Lemma Knockouts & Axiom Ingredient Labels", "Parte 2 · Pasos 1 y 2: Quitar lemas y leer etiquetas de axiomas", "Try knocking out a helper theorem yourself and watch how sorryAx travels down the chain without raising an error on the final theorem.", "Prueba quitar un teorema auxiliar y observa cómo sorryAx baja por la cadena sin provocar un error en el teorema final.")}
        {bi("h3", "3 · Knock out a lemma, then read the ingredient label", "3 · Quita un lema y luego lee la etiqueta de ingredientes", attrs=' id="m12p-fig-knockout-h"')}
        {_move_p(ctx, [1, 2], 3)}
        {bi("p", "Three toy theorems form a chain: the proof of stepB names stepA, and the proof of stepC names stepB. Lean's #print axioms command lists what a finished theorem rests on, like an ingredient label. Remove one lemma from the file, run Lean again, and watch which labels change.", "Tres teoremas de juguete forman una cadena: la demostración de stepB nombra a stepA, y la demostración de stepC nombra a stepB. El comando #print axioms de Lean enumera aquello en lo que descansa un teorema terminado, como una etiqueta de ingredientes. Quita un lema del archivo, vuelve a correr Lean y observa qué etiquetas cambian.")}
        <figure class="m12p-fig">
          <div class="m12p-controls" role="group" aria-label="Choose which lemma to remove" data-aria-en="Choose which lemma to remove" data-aria-es="Elige qué lema quitar" data-m12-controls="chain" hidden>
            {bi("button", "Nothing removed", "Nada quitado", "m12p-btn", ' type="button" data-m12-ko="none" aria-pressed="true"')}
            {bi("button", "Remove stepA", "Quitar stepA", "m12p-btn", ' type="button" data-m12-ko="stepA" aria-pressed="false"')}
            {bi("button", "Remove stepB", "Quitar stepB", "m12p-btn", ' type="button" data-m12-ko="stepB" aria-pressed="false"')}
          </div>
          {_stage("chain", ("Three theorems, the names their proofs mention, and their ingredient labels", "Tres teoremas, los nombres que mencionan sus demostraciones y sus etiquetas de ingredientes"), ("stepA, stepB and stepC stacked from top to bottom. An arrow points from a theorem to the proof that names it, as Lean printed. Each box shows a status word and the axioms Lean printed for that theorem in the current run.", "stepA, stepB y stepC apilados de arriba abajo. Una flecha va de un teorema a la demostración que lo nombra, tal como Lean lo imprimió. Cada caja muestra una palabra de estado y los axiomas que Lean imprimió para ese teorema en la corrida actual."))}
          <p class="m12p-live" aria-live="polite" data-m12-live="chain"></p>
          {bi("p", "What Lean printed for this run", "Lo que Lean imprimió en esta corrida", "m12p-console-k")}
          <pre class="m12p-console" lang="en" data-m12-console="chain"><code>{esc(none_run["output"].lstrip())}</code></pre>
{chain_table}
          <figcaption>
{_prov("Lean printed the axiom badges (#print axioms), the arrows (a short metaprogram in the same file prints the chain names each proof term mentions) and the console text. Which box says breaks is computed here, by matching the line number of each Lean error to the theorem declared on that line.", "Lean imprimió las insignias de axiomas (#print axioms), las flechas (un metaprograma breve en el mismo archivo imprime los nombres de la cadena que menciona cada término de demostración) y el texto de la consola. Qué caja dice falla se calcula aquí, haciendo coincidir el número de línea de cada error de Lean con el teorema declarado en esa línea.")}
{_limit(f"A knockout tests which names a proof mentions, not what is logically needed. In a variant also run for this page, stepC is proved by omega and never names stepB: with stepA removed, stepB still breaks, but Lean prints [{omega_c}] for stepC and no sorryAx. A machine check covers the statement typed in, and every checker trusts Lean's logic.", f"Quitar un lema revela qué nombres menciona una demostración, no qué hace falta lógicamente. En una variante que también se corrió para esta página, stepC se demuestra con omega y nunca nombra a stepB: sin stepA, stepB sigue fallando, pero Lean imprime [{omega_c}] para stepC y ningún sorryAx. Una verificación por máquina cubre el enunciado tal como se escribió, y todo verificador confía en la lógica de Lean.")}
{_credit(ctx, ["site_lean"])}
          </figcaption>
        </figure>
        <figure class="m12p-fig">
          {_stage("labels", ("Ingredient labels Lean printed for five small theorems", "Etiquetas de ingredientes que Lean imprimió para cinco teoremas pequeños"), ("One row per theorem with the axioms Lean printed. Lean's three standard axioms are drawn plain; sorryAx and the native axiom are drawn red and named in full. looks_like_x_is_five has no axioms and is still not the statement x = 5.", "Una fila por teorema con los axiomas que Lean imprimió. Los tres axiomas estándar de Lean se dibujan sin color; sorryAx y el axioma nativo se dibujan en rojo y con su nombre completo. looks_like_x_is_five no tiene axiomas y aun así no es el enunciado x = 5."))}
{label_table}
          <figcaption>
{_prov("Every badge is a line Lean printed for Labels.lean or Misstated.lean. Lean's three standard axioms (propext, Classical.choice, Quot.sound) are drawn plain; the Fermat repository's README says its build fails unless the proof rests on exactly these. sorryAx and native axioms are drawn red, and their names are written out, so color is never the only signal.", "Cada insignia es una línea que Lean imprimió para Labels.lean o Misstated.lean. Los tres axiomas estándar de Lean (propext, Classical.choice, Quot.sound) se dibujan sin color; el README del repositorio de Fermat dice que su compilación falla salvo que la demostración descanse exactamente en estos. sorryAx y los axiomas nativos se dibujan en rojo y con su nombre escrito, para que el color nunca sea la única señal.")}
{_limit("sorryAx marks a gap: a step someone left blank, or one Lean filled in after an error (stepB above shows the second kind, with no sorry warning). Either way the theorem is not proved. No axioms means no extra axioms: the proof uses only Lean's built-in logic, and the label still cannot say whether the statement means what you intended.", "sorryAx marca un hueco: un paso que alguien dejó en blanco, o uno que Lean rellenó tras un error (stepB, arriba, muestra el segundo tipo, sin aviso de sorry). En ambos casos el teorema no está demostrado. Sin axiomas significa sin axiomas adicionales: la demostración usa solo la lógica integrada de Lean, y la etiqueta aun así no puede decir si el enunciado significa lo que querías.")}
{_credit(ctx, ["site_lean"])}
          </figcaption>
        </figure>
{_bridge_note("What you just saw: a clean ingredient label catches missing proofs (sorryAx) and compiled-code shortcuts. Next move: see why even a theorem with zero axioms can still say something other than what you meant.", "Lo que acabas de ver: una etiqueta limpia detecta demostraciones faltantes (sorryAx) y atajos de código compilado. Siguiente paso: mira por qué incluso un teorema sin axiomas puede decir algo distinto de lo que querías.")}
      </section>"""

    # ---------- figure 2: the misstated-statement strip ----------
    strip_rows = []
    for x, v in vals["pairs"]:
        strip_rows.append(
            f'                  <tr data-m12-x="{esc(x)}"><th scope="row"><code>{esc(x)}</code></th><td data-m12-value="{esc(v)}"><code>{esc(v)}</code></td>'
            f"<td>{_yes_no(x in meant)}</td><td>{_yes_no(x in read)}</td></tr>"
        )
    strip_table = _twin(
        "m12p-table-strip",
        f"Lean #eval output for x from {xs[0]} to {xs[-1]} ({ver})",
        f"Salida de #eval de Lean para x de {xs[0]} a {xs[-1]} ({ver})",
        [("x", "x"), ("x − 5 (Lean #eval)", "x − 5 (#eval de Lean)"), ("x = 5 (what you meant)", "x = 5 (lo que querías)"),
         ("x − 5 = 0 (what Lean read)", "x − 5 = 0 (lo que Lean leyó)")],
        strip_rows,
    )
    fig2 = f"""      <section class="m12p-figure" id="m12p-fig-misstated" aria-labelledby="m12p-fig-misstated-h">
{_chapter_band("Part 3 · Moves 3 and 4: Checking Meaning & Reading the Statement", "Parte 3 · Pasos 3 y 4: Comprobar el sentido y leer el enunciado", "An empty axiom list cannot tell whether the typed statement matches your intention. Test natural-number subtraction below, then read the 868-byte Challenge.lean file directly.", "Una lista de axiomas vacía no distingue si el enunciado escrito coincide con tu intención. Prueba abajo la resta en números naturales y luego lee el archivo Challenge.lean de 868 bytes.")}
        {bi("h3", "4 · Is it the statement you meant?", "4 · ¿Es el enunciado que querías?", attrs=' id="m12p-fig-misstated-h"')}
        {_move_p(ctx, [3], 4)}
        {bi("p", f"Lean accepted looks_like_x_is_five: there is an x with x − 5 = 0 and x ≠ 5. The proof gives the witness x = {witness}. On Lean's natural numbers (0, 1, 2, …) subtraction stops at zero, so x − 5 = 0 does not mean x = 5.", f"Lean aceptó looks_like_x_is_five: existe un x con x − 5 = 0 y x ≠ 5. La demostración da el testigo x = {witness}. En los números naturales de Lean (0, 1, 2, …) la resta se detiene en cero, así que x − 5 = 0 no significa x = 5.")}
        <figure class="m12p-fig">
          <div class="m12p-controls" data-m12-controls="strip" hidden>
            {bi("button", "Show what Lean read", "Mostrar lo que Lean leyó", "m12p-btn", ' type="button" data-m12-read aria-pressed="false"')}
          </div>
          {_stage("strip", (f"What you meant and what Lean read, for x from {xs[0]} to {xs[-1]}", f"Lo que querías y lo que Lean leyó, para x de {xs[0]} a {xs[-1]}"), (f"Top: x − 5 as Lean computes it on natural numbers. Middle row, what you meant: x = 5, true only at {', '.join(map(str, meant))}. Bottom row, what Lean read: x − 5 = 0, true for x = {read_txt}.", f"Arriba: x − 5 como lo calcula Lean en los números naturales. Fila central, lo que querías: x = 5, verdadero solo en {', '.join(map(str, meant))}. Fila inferior, lo que Lean leyó: x − 5 = 0, verdadero para x = {read_txt}."))}
          <p class="m12p-live" aria-live="polite" data-m12-live="strip"></p>
{strip_table}
          <figcaption>
{_prov(f"Every value is Lean #eval output recorded in the data file: x − 5 for x from {xs[0]} to {xs[-1]}, and the two lists of x for which each statement is true. The page draws these values and computes none of them. A value of 0 is drawn as a tick on the baseline, not as a bar.", f"Cada valor es salida de #eval de Lean guardada en el archivo de datos: x − 5 para x de {xs[0]} a {xs[-1]}, y las dos listas de x para las que cada enunciado es verdadero. La página dibuja estos valores y no calcula ninguno. Un valor de 0 se dibuja como una marca sobre la línea base, no como una barra.")}
{_limit("A clean ingredient label does not mean the statement says what you meant: looks_like_x_is_five uses no axioms and is still not the statement x = 5. Only a reader who compares the Lean text with the intended meaning can catch this.", "Una etiqueta de ingredientes limpia no significa que el enunciado diga lo que querías: looks_like_x_is_five no usa axiomas y aun así no es el enunciado x = 5. Solo una persona que compare el texto de Lean con el significado buscado puede notarlo.")}
{_credit(ctx, ["site_lean"])}
          </figcaption>
        </figure>
{_bridge_note("Next move: now that you see how subtraction traps a statement, inspect the entire 868-byte Fermat challenge file that a human actually reads.", "Siguiente paso: ahora que ves cómo la resta atrapa un enunciado, revisa completo el archivo de 868 bytes del reto de Fermat que sí puede leer una persona.")}
      </section>"""

    # ---------- figure 3: the quoted statement card ----------
    ch = files["challenge"]
    intree = files["intree"]
    fig3 = f"""      <section class="m12p-figure" id="m12p-fig-statement" aria-labelledby="m12p-fig-statement-h">
        {bi("h3", "5 · The statement, quoted", "5 · El enunciado, citado", attrs=' id="m12p-fig-statement-h"')}
        {_move_p(ctx, [4], 5)}
        {bi("p", "Before trusting a proof, read what it proves. Below is the whole file verification/comparator/Challenge.lean from anthropics/fermats-last-theorem, quoted exactly as it was read. Its two theorems end in sorry on purpose: the file's own comment says the proofs are deliberately sorry, because this file only states the theorem for comparator.", "Antes de confiar en una demostración, lee lo que demuestra. Abajo está el archivo completo verification/comparator/Challenge.lean de anthropics/fermats-last-theorem, citado tal como se leyó. Sus dos teoremas terminan en sorry a propósito: el comentario del propio archivo dice que las demostraciones son sorry deliberadamente, porque este archivo solo enuncia el teorema para comparator.")}
        <figure class="m12p-fig m12p-card" data-m12-card="statement">
{_quote_block(ch, None, "Challenge.lean, quoted in full", "Challenge.lean, citado completo", commit)}
          <p class="m12p-hashline">{bi("span", "SHA-256 of the bytes read", "SHA-256 de los bytes leídos")} <code data-m12-sha="challenge">{esc(ch["sha256"])}</code> · {bi("span", "git blob", "blob de git")} <code>{esc(ch["git_blob_sha"][:12])}</code> · {bi("span", f"read {repo['read_on']} with gh api", f"leído el {repo['read_on']} con gh api")}</p>
          {bi("p", f"The statement file inside the proof tree, Theorems/Thm_fermat_last_theorem.lean, is {intree['size_bytes']:,} bytes at the same commit (GitHub API), against {ch['size_bytes']:,} bytes here. The README says comparator confirmed that the proved statement is identical to this challenge (figure 6).", f"El archivo del enunciado dentro del árbol de la demostración, Theorems/Thm_fermat_last_theorem.lean, mide {intree['size_bytes']:,} bytes en el mismo commit (API de GitHub), contra {ch['size_bytes']:,} bytes aquí. El README dice que comparator confirmó que el enunciado demostrado es idéntico a este reto (figura 6).", "m12p-note")}
{_quote_block(files["readme"], "no_tool", "What the README says no tool can check", "Lo que el README dice que ninguna herramienta puede verificar", commit, prose=True)}
          <figcaption>
{_prov("The text is the file's bytes as the GitHub contents API returned them at the pinned commit; the browser re-checks their SHA-256 and byte count against the values recorded here.", "El texto son los bytes del archivo tal como los devolvió la API de contenidos de GitHub en el commit fijado; el navegador vuelve a verificar su SHA-256 y su número de bytes contra los valores guardados aquí.")}
{_limit("A machine check covers the statement typed in. Whether this Lean text is Fermat's Last Theorem as a mathematician means it is a reader's judgment. This site read the file; it did not build the repository or run Lean on it.", "Una verificación por máquina cubre el enunciado tal como se escribió. Si este texto de Lean es el Último Teorema de Fermat tal como lo entiende un matemático es un juicio de quien lee. Este sitio leyó el archivo; no compiló el repositorio ni corrió Lean sobre él.")}
{_credit(ctx, ["flt"], notice=True, commit=commit)}
          </figcaption>
        </figure>
{_bridge_note("Next move: once you have read Challenge.lean yourself, see how comparator matches it against the 60,475-module proof tree and how independent kernels guard against checker bugs.", "Siguiente paso: ya que leíste Challenge.lean por tu cuenta, mira cómo comparator lo coteja con el árbol de 60,475 módulos y cómo los núcleos independientes protegen contra errores del verificador.")}
      </section>"""

    # ---------- figure 4: second checker and sealed statement ----------
    cfg = files["config"]
    fig4 = f"""      <section class="m12p-figure" id="m12p-fig-checkers" aria-labelledby="m12p-fig-checkers-h">
{_chapter_band("Part 4 · Moves 5 and 6: Second Checkers, Sealed Statements, Scale & People", "Parte 4 · Pasos 5 y 6: Segundos verificadores, enunciado sellado, escala y personas", "In the five closing figures, check nanoda and comparator notes on Fermat, compare Lean and leanchecker on the toy chain, put file and line counts on one logarithmic ruler, review the six-question Trust Card, and meet the people behind the proof.", "En las cinco figuras finales, revisa las notas de nanoda y comparator sobre Fermat, compara Lean y leanchecker en la cadena de juguete, pon los tamaños en una regla logarítmica, revisa la Tarjeta de confianza y conoce a las personas detrás de la demostración.")}
        {bi("h3", "6 · A second checker and a sealed statement", "6 · Un segundo verificador y un enunciado sellado", attrs=' id="m12p-fig-checkers-h"')}
        {_move_p(ctx, [5, 6], 6)}
        {bi("p", "The repository's README describes two more checks. This site ran neither of them: the cards below quote the README and the scripts, with line numbers at the pinned commit, and draw nothing from nanoda's or comparator's output.", "El README del repositorio describe dos verificaciones más. Este sitio no corrió ninguna: las tarjetas de abajo citan el README y los scripts, con números de línea en el commit fijado, y no dibujan nada a partir de la salida de nanoda ni de comparator.")}
        <figure class="m12p-fig m12p-cards">
          <div class="m12p-card" data-m12-card="second-kernel">
            {_move_p(ctx, [5], 6, ": a second kernel", ": un segundo núcleo")}
{_quote_block(files["readme"], "nanoda", "README, quoted", "README, citado", commit, prose=True)}
          </div>
          <div class="m12p-card" data-m12-card="sealed">
            {_move_p(ctx, [6], 6, ": a sealed statement", ": un enunciado sellado")}
{_quote_block(files["readme"], "comparator", "README, quoted", "README, citado", commit, prose=True)}
{_quote_block(cfg, None, "comparator's settings, quoted in full", "La configuración de comparator, citada completa", commit)}
{_quote_block(files["runsh"], "sandbox", "From the comment at the top of run.sh", "Del comentario al inicio de run.sh", commit)}
          </div>
          <div class="m12p-card m12p-band" data-m12-card="trust">
            {bi("p", "What both checks rest on", "En qué descansan ambas verificaciones", "m12p-card-k")}
{_quote_block(files["readme"], "trust", "README, quoted", "README, citado", commit, prose=True)}
          </div>
          <figcaption>
{_prov("Every line in these cards is quoted from a file read at the pinned commit; the comparator settings file is quoted whole and its SHA-256 is re-checked in the browser. Nothing here is drawn from a run.", "Cada línea de estas tarjetas se cita de un archivo leído en el commit fijado; el archivo de configuración de comparator se cita completo y su SHA-256 se vuelve a verificar en el navegador. Nada aquí se dibuja a partir de una corrida.")}
{_limit("A second kernel guards against a bug in one checking program. Both kernels implement Lean's logic, so both trust it, and neither can say whether the statement means what was intended. The recorded comparator run had no sandbox; run.sh adds that the sandbox guards against an untrusted solution, which is moot when you built the tree yourself.", "Un segundo núcleo protege contra un error en un programa verificador. Ambos núcleos implementan la lógica de Lean, así que ambos confían en ella, y ninguno puede decir si el enunciado significa lo que se buscaba. La corrida registrada de comparator no tuvo sandbox (entorno aislado); run.sh agrega que el sandbox protege contra una solución no confiable, lo que no aplica cuando compilaste el árbol tú mismo.")}
{_credit(ctx, ["flt", "comparator", "nanoda"], notice=True, commit=commit)}
          </figcaption>
        </figure>
      </section>"""

    return f"""<section class="m12p" id="{SECTION_ID}" aria-labelledby="{SECTION_ID}-h" data-m12-proof data-sha256="{sha}">
      {bi("h2", "Reading a machine-checked proof", "Cómo leer una demostración verificada por máquina", attrs=f' id="{SECTION_ID}-h"')}
      {bi("p", "How can anyone trust a proof too long for a person to read? Not by reading every line. A reader can look at a few things around the proof, and each of them can be checked by someone other than the proof's author. This section shows those things with pictures you can try, tells what happened in 2026, and names the people and projects the work stands on.", "¿Cómo puede alguien confiar en una demostración demasiado larga para que una persona la lea? No leyendo cada línea. Quien lee puede revisar unas cuantas cosas alrededor de la demostración, y cada una la puede comprobar alguien distinto de quien la escribió. Esta sección muestra esas cosas con dibujos que puedes probar, cuenta lo que pasó en 2026 y nombra a las personas y los proyectos sobre los que se apoya este trabajo.", "m12p-lead")}
{_series_nav(ctx)}
      {bi("p", f"The worked example is Fermat's Last Theorem. The README of anthropics/fermats-last-theorem says all {modules_n} modules of its Lean proof built. Each figure is drawn from something a tool printed ({ver} run on small files written for this page, or files read from that repository at one fixed commit) or from a page whose link it gives.", f"El ejemplo trabajado es el Último Teorema de Fermat. El README de anthropics/fermats-last-theorem dice que se compilaron los {modules_n} módulos de su demostración en Lean. Cada figura se dibuja a partir de algo que imprimió una herramienta ({ver} corrido sobre archivos pequeños escritos para esta página, o archivos leídos de ese repositorio en un commit fijo) o de una página cuyo enlace da.")}
      {bi("p", "This site did not rebuild that proof. Its README says the check needs Linux or macOS, and that its own build took 5 h 32 min at 96 jobs with a peak of 153 GB of memory. So the page quotes those checks and runs Lean only on toy files.", "Este sitio no volvió a compilar esa demostración. Su README dice que la verificación necesita Linux o macOS, y que su propia compilación tardó 5 h 32 min con 96 procesos y un pico de 153 GB de memoria. Por eso la página cita esas verificaciones y corre Lean solo sobre archivos de juguete.")}
      <p class="m12p-status" data-m12-status>{bi("span", "A script draws the figures after it checks the data file against the SHA-256 below. The table under each figure holds the same values and works without the script.", "Un script dibuja las figuras después de comprobar el archivo de datos contra el SHA-256 de abajo. La tabla bajo cada figura tiene los mismos valores y funciona sin el script.", attrs=" data-m12-status-text")}</p>
      <p class="m12p-hashline">{bi("span", "Data file", "Archivo de datos")} <a href="{rel_res}/data/m12_reading_proof.json?v={sha[:12]}"><code>m12_reading_proof.json</code></a> · SHA-256 <code data-m12-expected>{sha}</code> · <span>{esc(ver)}</span> · {bi("span", f"Lean runs and repository reads on {run_date}", f"corridas de Lean y lecturas del repositorio el {run_date}")}</p>
{_credits_block(ctx)}
{_tour_nav()}
{_timeline_figure(ctx, 1)}
{_criteria_figure(ctx, 2)}
{fig1}
{fig2}
{fig3}
{fig4}
{_lanes_figure(ctx, d, 7)}
{_scale_figure(ctx, commit, 8)}
{_trust_figure(ctx, 9)}
{_people_figure(ctx, 10)}
{_sources_block(ctx)}
    </section><!-- /m12p -->
"""
