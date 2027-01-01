#!/usr/bin/env python3
"""Build The Frontier Atlas (/atlas/ and /es-mx/atlas/) from data/frontier_atlas.json.

Copies data/frontier_atlas.json -> src/data/frontier_atlas.json, computes SHA-256 integrity
hashes for the JSON payload and front-end assets, and renders bilingual static HTML pages with
an accessible fallback ledger table plus the strict-CSP Topographic Frontier Atlas workbench.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import build_longform_folios as B  # noqa: E402
from check_frontier_atlas import SQUEEZE_UNITS_ES, validate_atlas  # noqa: E402

ATLAS_DATE = "2026-12-01"


def _load_atlas_modified(atlas_path: Path | None = None, default: str = ATLAS_DATE) -> str:
    target = atlas_path or (TOOLS_DIR.parent / "data" / "frontier_atlas.json")
    try:
        obj = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return default
    upd = obj.get("updated") if isinstance(obj, dict) else None
    return upd if isinstance(upd, str) and upd.strip() else default


ATLAS_MODIFIED = _load_atlas_modified()
CSS_FILE = "frontier-atlas.css"
MODULE_FILE = "frontier-atlas.mjs"

# Checked against Informatico SEO budgets (title 20..60 chars, description 110..158 chars ending with '.').
ATLAS_SEO = (
    "The Frontier Atlas · Math & Physics",
    "Explore where AI and formal verifiers make measurable progress across mathematics and physics, what each step enables, and where open barriers stay.",
    "Atlas de Fronteras · Matemáticas y Física",
    "Explora dónde la IA y los verificadores formales logran avances medibles en matemáticas y física, qué habilita cada paso y qué barreras siguen abiertas.",
)

STATE_LABELS = {
    "PROVED_MEASURED": ("Machine-Checked / Measured", "Verificado en máquina / Medido"),
    "BOUND_CONSTRUCTED": ("Bound / Constructed", "Cota / Construido"),
    "SINGLE_RESULT_LEAD": ("Single Result / Lead", "Resultado único / Indicio"),
    "CONJECTURE_PROPOSED": ("Conjecture / Proposed", "Conjetura / Propuesta"),
    "OPEN_FRONTIER": ("Open Frontier", "Frontera abierta"),
}

WAITS_LABELS = {
    "PROOF": ("A proof, a formal check or a search", "Una demostración, una revisión formal o una búsqueda"),
    "THEORY": ("A theory nobody has yet", "Una teoría que nadie tiene todavía"),
    "MODEL": ("A fuller model", "Un modelo más completo"),
    "EXPERIMENT": ("An experiment or a detection still to come", "Un experimento o una detección que falta"),
    "BUILD": ("Full-scale hardware or a real-world test", "Equipo a escala completa o una prueba real"),
}

ORIGIN_LABELS = {
    "ai_verifier_frontier": ("AI + Verifier", "IA + verificador"),
    "human_landmark": ("Human Landmark", "Hito humano"),
    "open_quest": ("Open Quest", "Ruta abierta"),
}


def _bi(tag: str, en: str, es: str, cls: str = "", extra: str = "") -> str:
    cls_attr = f' class="{cls}"' if cls else ""
    extra_attr = f" {extra.strip()}" if extra.strip() else ""
    return f'<{tag}{cls_attr}{extra_attr} data-en="{B.esc(en)}" data-es="{B.esc(es)}">{B.esc(en)}</{tag}>'


def _sha256_hex(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _asset_version(rel: str) -> str:
    p = B.ROOT / "src" / rel
    return _sha256_hex(p)[:8] if p.is_file() else "dev"


def _sync_atlas_json() -> tuple[dict, str]:
    src_path = B.ROOT / "data" / "frontier_atlas.json"
    pub_dir = B.ROOT / "src" / "data"
    pub_dir.mkdir(parents=True, exist_ok=True)
    pub_path = pub_dir / "frontier_atlas.json"
    raw = src_path.read_bytes()
    data = json.loads(raw.decode("utf-8"))
    errors = validate_atlas(data, root=B.ROOT, check_built_routes=False)
    if errors:
        raise ValueError("frontier_atlas.json failed validation:\n" + "\n".join(errors))
    pub_path.write_bytes(raw)
    return data, hashlib.sha256(raw).hexdigest()


def _render_fallback_rows(data: dict, rel_res: str, lang: str) -> str:
    rows = []
    for n in data["nodes"]:
        st_en, st_es = STATE_LABELS[n["epistemic_state"]]
        orig_en, orig_es = ORIGIN_LABELS[n["origin"]]
        w_en, w_es = WAITS_LABELS[n["waits_on"]] if n["waits_on"] else ("—", "—")
        title_en, title_es = n["title_en"], n["title_es"]
        href = B._href(rel_res, n["href"])
        reps = ", ".join(n["representations"])
        doi_cell = (
            f'<a href="https://doi.org/{B.esc(n["primary_doi"])}" target="_blank" rel="noopener noreferrer">{B.esc(n["primary_doi"])}</a>'
            if n.get("primary_doi")
            else B.esc(n["source_ref"])
        )
        sq = n.get("squeeze")
        if sq:
            unit_en = sq["unit"]
            unit_es = SQUEEZE_UNITS_ES[unit_en]
            # Each end is named, so a bound computed on the page is not read as the published one.
            sq_en = f"{sq['floor_value']} ({sq['floor_label_en']}) to {sq['ceiling_value']} ({sq['ceiling_label_en']}); {unit_en}"
            sq_es = f"{sq['floor_value']} ({sq['floor_label_es']}) a {sq['ceiling_value']} ({sq['ceiling_label_es']}); {unit_es}"
        else:
            sq_en, sq_es = "—", "—"
        rows.append(
            f"""            <tr>
              <td><a href="{B.esc(href)}"><strong>{B.esc(n['code'])}</strong> · {_bi('span', title_en, title_es)}</a></td>
              <td>{_bi('span', st_en, st_es)}</td>
              <td>{_bi('span', orig_en, orig_es)}</td>
              <td>{_bi('span', w_en, w_es)}</td>
              <td><code>{B.esc(reps)}</code></td>
              <td>{_bi('span', sq_en, sq_es)}</td>
              <td>{doi_cell}</td>
            </tr>"""
        )
    return "\n".join(rows)


def render_atlas_page(catalog: dict, data: dict, data_sha256: str, lang: str = "en") -> str:
    rel_root, rel_res = "..", ".."
    es = lang == "es"
    t_en, d_en, t_es, d_es = ATLAS_SEO
    seo_title = f"{t_es if es else t_en} | {B.BRAND}"
    seo_desc = d_es if es else d_en
    canon = B.page_url("atlas/", lang)
    image = "https://informatico.ai/plates/m03.jpg"
    crumbs = [
        (B.BRAND, B.page_url("", lang)),
        ("Atlas de Fronteras" if es else "Frontier Atlas", canon),
    ]
    ld = B._ld(
        "WebPage",
        t_es if es else t_en,
        seo_desc,
        canon,
        lang,
        image=image,
        date_published=ATLAS_DATE,
        date_modified=str(data.get("updated") or ATLAS_MODIFIED),
        crumbs=crumbs,
    )
    css_ver = _asset_version(CSS_FILE)
    js_ver = _asset_version(f"modules/{MODULE_FILE}")
    head = B.render_head(
        seo_title,
        seo_desc,
        "atlas/",
        "website",
        image,
        rel_root,
        rel_res,
        ld,
        lang,
        extra_css=f"{CSS_FILE}?v={css_ver}",
    )

    n_nodes = len(data["nodes"])
    n_edges = len(data["edges"])
    n_quests = len(data["quests"])
    dc = data["drawing_choices"]
    cr = data["credits"]
    lbl_crumb = "Ruta de navegación" if es else "Breadcrumb"
    fallback_rows = _render_fallback_rows(data, rel_res, lang)

    return f"""{head}
<body class="tp-body tp-page-folio fa-page">
{B.render_masthead(rel_res, "", lang)}
{B.render_contents_dialog(rel_res, catalog, "atlas")}
  <main id="main" class="tp-shell fa-shell" tabindex="-1">
  <nav class="tp-breadcrumb-bar" aria-label="{B.esc(lbl_crumb)}">
    <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="{B._href(rel_res)}">Informatico.ai</a></li>
        <li class="tp-crumb-item" aria-current="page">{_bi("span", "Frontier Atlas", "Atlas de Fronteras")}</li>
    </ol>
  </nav>

  <section class="tp-hero fa-hero" aria-labelledby="fa-hero-title">
    <p class="tp-kicker">{_bi("span", f"Interactive Expedition Atlas · {n_nodes} Landmarks & Frontiers · {n_edges} Typed Links · {n_quests} Quest Paths", f"Atlas de expedición · {n_nodes} hitos y fronteras · {n_edges} vínculos tipados · {n_quests} rutas")}</p>
    {_bi("h1", "The Frontier Atlas: Math, Physics & What Search Opens", "Atlas de Fronteras: Matemáticas, Física y qué abre la búsqueda", "tp-h1", 'id="fa-hero-title"')}
    {_bi("p", "Topographic map of Informatico.ai's mathematical and physical frontiers. Explore where AI search and machine-checked tools make measurable headway, what each step enables, and where open barriers and failed attempts remain.", "Mapa topográfico de las fronteras matemáticas y físicas en Informatico.ai. Explora dónde la búsqueda por IA y la verificación en máquina logran avances medibles, qué habilita cada paso y dónde persisten barreras abiertas y callejones sin salida.", "tp-standfirst")}
  </section>

  <aside class="fa-boundary" role="note" aria-labelledby="fa-boundary-title">
    <h2 id="fa-boundary-title">{_bi("span", "Epistemic contract: no scores, no hype, typed links only", "Contrato epistémico: sin puntajes, sin exageración, solo vínculos tipados")}</h2>
    {_bi("p", "Every point carries one of five standing labels (Machine-Checked/Measured, Bound/Constructed, Single Result/Lead, Conjecture/Proposed, or Open Frontier) and at least one recorded failure or scope limit. Links between points use four typed relations — Formalizes, Reduces to, Bounds, or Transfers method — so heuristic ideas are kept separate from formal deductions. Educational exploration only, not structural engineering or medical advice.", "Cada punto lleva una de cinco etiquetas de estado (Verificado en máquina/Medido, Cota/Construido, Resultado único/Indicio, Conjetura/Propuesta o Frontera abierta) y al menos un límite o intento fallido documentado. Los enlaces entre puntos usan cuatro relaciones tipadas — Formaliza, Se reduce a, Acota o Transfiere método — para distinguir ideas heurísticas de deducciones formales. Solo exploración educativa; no constituye asesoría estructural ni médica.")}
    <details class="fa-drawing-choices">
      <summary>{_bi("span", "Drawing choices, map legend & taxonomy standards", "Decisiones de dibujo, leyenda y taxonomías")}</summary>
      {_bi("p", dc["en"], dc["es"])}
      {_bi("p", cr["en"], cr["es"], "fa-credits-note")}
    </details>
  </aside>

  <section id="tp-frontier-atlas" class="fa-stage" data-sha256="{B.esc(data_sha256)}" data-lang="{B.esc(lang)}" data-rel-res="{B.esc(rel_res)}" aria-labelledby="fa-atlas-heading">
    <div class="fa-stage-head">
      <div>
        <h2 id="fa-atlas-heading" class="tp-h2">{_bi("span", "Field Territories, Discovery Plane & Epistemic Atlas", "Territorios temáticos, Plano de descubrimiento y Atlas epistémico")}</h2>
        {_bi("p", "Switch between Field Territories (MSC2020 / PhySH), Discovery × Applications, and Epistemic Elevation views, trace Quest Paths, or inspect any landmark's Verifier Gap, Squeeze Bar, and Boundary Poke.", "Alterna entre Territorios temáticos (MSC2020 / PhySH), Descubrimiento × Aplicaciones y Elevación epistémica, sigue rutas o inspecciona brechas, cotas y pruebas de frontera.", "fa-stage-sub")}
      </div>
      <p class="fa-receipt-stamp">{_bi("span", "Data lock SHA-256:", "Sello de datos SHA-256:")} <code>{B.esc(data_sha256[:12])}</code></p>
    </div>

    <div id="fa-app-root" class="fa-app-root">
      <p class="fa-loading">{_bi("span", "Loading interactive Frontier Atlas...", "Cargando Atlas de Fronteras interactivo...")}</p>
    </div>

    <details class="fa-fallback-ledger">
      <summary>{_bi("span", f"Plain ledger table of all {n_nodes} landmarks and open frontiers (no-JS fallback)", f"Tabla completa de los {n_nodes} hitos y fronteras abiertas (respaldo sin JS)")}</summary>
      <div class="fa-table-wrap">
        <table class="fa-ledger-table">
          <thead>
            <tr>
              <th>{_bi("span", "Node", "Nodo")}</th>
              <th>{_bi("span", "Standing", "Estado")}</th>
              <th>{_bi("span", "Origin", "Origen")}</th>
              <th>{_bi("span", "Waits on", "Depende de")}</th>
              <th>{_bi("span", "Forms", "Formas")}</th>
              <th>{_bi("span", "Squeeze Bar", "Barra de acotación")}</th>
              <th>{_bi("span", "Primary Source", "Fuente primaria")}</th>
            </tr>
          </thead>
          <tbody>
{fallback_rows}
          </tbody>
        </table>
      </div>
    </details>
  </section>

{B.render_site_footer(rel_res)}
  </main>
  <script type="module" src="{rel_res}/modules/main.mjs"></script>
  <script type="module" src="{rel_res}/modules/{MODULE_FILE}?v={js_ver}"></script>
</body>
</html>
"""


def write_pages(catalog: dict | None = None) -> list[Path]:
    catalog = catalog or B.update_catalogs()
    data, data_sha256 = _sync_atlas_json()
    res_dir = B.ROOT / "src"
    es_dir = res_dir / B.ES_PREFIX.strip("/")
    en_dir = res_dir / "atlas"
    es_adir = es_dir / "atlas"
    en_dir.mkdir(parents=True, exist_ok=True)
    es_adir.mkdir(parents=True, exist_ok=True)
    en_file = en_dir / "index.html"
    es_file = es_adir / "index.html"
    en_file.write_text(render_atlas_page(catalog, data, data_sha256, "en"), encoding="utf-8", newline="\n")
    es_file.write_text(B.to_spanish_static(render_atlas_page(catalog, data, data_sha256, "es")), encoding="utf-8", newline="\n")
    return [en_file, es_file]


def main() -> int:
    catalog = B.update_catalogs()
    written = write_pages(catalog)
    print(f"PASS: Built {len(written)} Frontier Atlas pages (EN + ES-MX).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
