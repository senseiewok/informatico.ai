#!/usr/bin/env python3
"""The Latest page (/latest/ and /es-mx/latest/) and the "New" strip on the cover.

One list feeds both: every essay with its own publication date, newest first. The date is always the day an essay was
first published, never the day it was last revised, so an old essay with a fix does not come back as new."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_longform_folios as B  # noqa: E402
from folios.essays import ESSAYS, essay_headline, first_published, same_day_rank  # noqa: E402

STRIP_COUNT = 4
# The titles the Contents dialog gives the three classics.
CLASSIC_TITLES = {
    "golf-gti": ("One Brief, Eight Answers: the Golf GTI", "Un reto, ocho respuestas: el Golf GTI"),
    "mini-jcw": ("Wheels at the Corners: MINI to F56 JCW", "Ruedas en las esquinas: del Mini al F56 JCW"),
    "sagrada-familia": ("One Stone Forest, Eight Moves: La Sagrada Família", "Un bosque de piedra, ocho hitos: Sagrada Família"),
}
# The classics' own DATE moves with a revision, so the day they first appeared is kept here.
CLASSICS_FIRST_PUBLISHED = "2026-11-15"
MONTHS_EN = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
MONTHS_ES = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")


def date_words(iso: str) -> tuple[str, str]:
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{MONTHS_EN[m - 1]} {d}, {y}", f"{d} de {MONTHS_ES[m - 1]} de {y}"


def month_words(iso: str) -> tuple[str, str]:
    y, m = (int(x) for x in iso.split("-")[:2])
    return f"{MONTHS_EN[m - 1]} {y}", f"{MONTHS_ES[m - 1].capitalize()} de {y}"


def _row(slug: str, path: str, date: str, title: tuple[str, str], seo: tuple, section: str, png: str = "") -> dict:
    return {"slug": slug, "path": path, "date": date, "title_en": title[0], "title_es": title[1],
            "line_en": seo[1], "line_es": seo[3], "section": section, "png": png}


PLATES_DIR = B.ROOT / "src" / "plates"
CLASSIC_PLATES = {"golf-gti": "cc01", "sagrada-familia": "cc02", "mini-jcw": "cc03"}


def latest_articles(catalog: dict) -> list[dict]:
    """Every dated essay of the four sections, the classics, the essays across scales and Space, newest first."""
    from build_space_section import SPACE_FOLIOS  # noqa: E402  (lazy: it imports the same builder)
    from folios.classics import cc01, cc02, cc03  # noqa: E402

    rows = []
    for pillar, folios in catalog["pillars"].items():
        for f in folios:
            if f.get("date_published"):
                rows.append(_row(f["slug"], f"{pillar}/{f['slug']}/", f["date_published"],
                                 B.plain_headline(f["slug"]), B.FOLIO_SEO[f["slug"]], pillar))
    for cc in (cc01, cc02, cc03):
        section = B.SPECIAL_FEATURES[cc.SLUG]
        path = f"{section}/{cc.SLUG}/"
        rows.append(_row(cc.SLUG, path, CLASSICS_FIRST_PUBLISHED, CLASSIC_TITLES[cc.SLUG], cc.SEO, section, CLASSIC_PLATES[cc.SLUG]))
    for e in ESSAYS:
        rows.append(_row(e["slug"], f"essays/{e['slug']}/", first_published(e), essay_headline(e), e["seo"], e["pillar"],
                         str(e.get("plate_slug") or e["plate"])))
    for sp in SPACE_FOLIOS:
        rows.append(_row(sp["slug"], f"space/{sp['slug']}/", sp["date_published"], sp["headline"], sp["seo"], "space", sp["picture"]))
    rows.reverse()
    rows.sort(key=lambda r: same_day_rank(r["slug"]))
    rows.sort(key=lambda r: r["date"], reverse=True)
    return rows


def _time(row: dict) -> str:
    en, es = date_words(row["date"])
    return f'<time class="tp-latest-date" datetime="{row["date"]}" data-en="{en}" data-es="{es}">{en}</time>'


def _section(row: dict) -> str:
    en, es = B.PILLAR_NAV_LABELS[row["section"]]
    return f'<span class="tp-latest-section" data-en="{B.esc(en)}" data-es="{B.esc(es)}">{B.esc(en)}</span>'


def _title(row: dict, rel_res: str) -> str:
    return (
        f'<a class="tp-latest-title" href="{B._href(rel_res, row["path"])}" data-en="{B.esc(row["title_en"])}" '
        f'data-es="{B.esc(row["title_es"])}">{B.esc(row["title_en"])}</a>'
    )


def _picture(row: dict, rel_res: str) -> str:
    """The article's own lead picture. Decorative here: the title beside it says what it is."""
    if row["png"]:
        src, w, h = f"{rel_res}/plates/{row['png']}.png?v={B._png_sha8(row['png'])}", 1200, 630
    elif B.plate_exists(row["slug"]):
        src, w, h = B.plate_src(f"{rel_res}/plates/", row["slug"]), 1280, 720
    else:
        return ""
    img = f'<img class="tp-latest-img" src="{src}" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">'
    thumb = PLATES_DIR / f"{row['png']}-560.avif" if row["png"] else None
    if thumb and thumb.is_file():  # a drawn PNG plate: its small copy, made by tools/build_plate_variants.py --thumbs
        sha = hashlib.sha256(thumb.read_bytes()).hexdigest()[:8]
        return (f'<span class="tp-latest-pic"><picture><source type="image/avif" srcset="{rel_res}/plates/{thumb.name}?v={sha} 560w" sizes="(min-width: 981px) 280px, 104px">'
                f"{img}</picture></span>")
    return f'<span class="tp-latest-pic">{B.picturize_plates(img)}</span>'


def render_strip(catalog: dict, rel_res: str = ".") -> str:
    """The four newest essays, right under the cover's hero."""
    items = "\n".join(
        f"""        <li class="tp-latest-item">
          {_title(r, rel_res)}
          <p class="tp-latest-meta">{_section(r)} {_time(r)}</p>
        </li>"""
        for r in latest_articles(catalog)[:STRIP_COUNT]
    )
    return f"""    <section class="tp-newest" aria-labelledby="newest-heading">
      <h2 id="newest-heading" class="tp-this-week-label" data-en="New" data-es="Nuevo">New</h2>
      <ol class="tp-newest-list">
{items}
      </ol>
      <p class="tp-newest-all"><a class="tp-text-link" href="{B._href(rel_res, 'latest/')}" data-en="All new essays →" data-es="Todos los ensayos nuevos →">All new essays →</a></p>
    </section>"""


def render_page(catalog: dict, lang: str = "en") -> str:
    es = lang == "es"
    rel = ".."
    t_en, d_en, t_es, d_es = B.PILLAR_SEO["latest"]
    seo_t, seo_d = (t_es, d_es) if es else (t_en, d_en)
    name = "Lo nuevo" if es else "Latest"
    canon = B.page_url("latest/", lang)
    rows = latest_articles(catalog)
    image = "https://informatico.ai/plates/utopian-city-future.jpg"
    ld = B._ld("CollectionPage", name, seo_d, canon, lang, image=image,
               crumbs=[(B.BRAND, B.page_url("", lang)), (name, canon)])
    head = B.render_head(seo_t, seo_d, "latest/", "website", image, rel, rel, ld, lang)
    groups: list[str] = []
    for month in dict.fromkeys(r["date"][:7] for r in rows):
        m_en, m_es = month_words(month)
        items = "\n".join(
            f"""          <li class="tp-latest-item">
            {_picture(r, rel)}
            <p class="tp-latest-meta">{_time(r)} {_section(r)}</p>
            <h3 class="tp-latest-head">{_title(r, rel)}</h3>
            <p class="tp-latest-line" data-en="{B.esc(r['line_en'])}" data-es="{B.esc(r['line_es'])}">{B.esc(r['line_en'])}</p>
          </li>"""
            for r in rows if r["date"].startswith(month)
        )
        groups.append(f"""      <section class="tp-latest-month" aria-labelledby="latest-{month}">
        <h2 id="latest-{month}" class="tp-this-week-label" data-en="{m_en}" data-es="{m_es}">{m_en}</h2>
        <ol class="tp-latest-list">
{items}
        </ol>
      </section>""")
    groups_html = "\n".join(groups)
    return f"""{head}
<body class="tp-body tp-page-hub tp-page-latest">
{B.render_masthead(rel, "latest", lang)}
{B.render_contents_dialog(rel, catalog, active_pillar="latest")}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="Breadcrumb" data-aria-en="Breadcrumb" data-aria-es="Ruta de navegación">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../">Informatico.ai</a></li>
        <li class="tp-crumb-item" aria-current="page"><span data-en="Latest" data-es="Lo nuevo">Latest</span></li>
      </ol>
    </nav>
    <section class="tp-pillar-hero" aria-labelledby="latest-heading">
      <p class="tp-kicker" data-en="Newest first" data-es="Lo más reciente primero">Newest first</p>
      <h1 id="latest-heading" class="tp-h1" data-en="Latest essays" data-es="Ensayos nuevos">Latest essays</h1>
    </section>
    <div class="tp-latest">
{groups_html}
    </div>
{B.render_site_footer(rel)}
  </main>
  <script type="module" src="{rel}/modules/main.mjs"></script>
</body>
</html>
"""


def write_pages(catalog: dict) -> list[Path]:
    out = []
    for lang, folder in (("en", ROOT / "src" / "latest"), ("es", ROOT / "src" / B.ES_PREFIX.strip("/") / "latest")):
        page = render_page(catalog, lang)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(B.to_spanish_static(page) if lang == "es" else page, encoding="utf-8", newline="\n")
        out.append(folder / "index.html")
    return out


if __name__ == "__main__":
    print(f"PASS: Built {len(write_pages(B.update_catalogs()))} Latest pages (EN/ES-MX).")
