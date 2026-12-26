#!/usr/bin/env python3
"""The Specials page (/specials/ and /es-mx/specials/).

A special is a one-off feature built its own way: it belongs to one of the four sections and keeps its own address.
This page only gathers them. Nothing here moves a page, and tests/test_addresses_frozen.py holds every address."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_longform_folios as B  # noqa: E402
from build_latest import CLASSIC_TITLES  # noqa: E402


def specials() -> list[dict]:
    """The specials with a picture, in the order the page shows them."""
    from folios.classics import cc01, cc02, cc03  # noqa: E402

    def row(path: str, section: str, image: str, size: tuple[int, int], title: tuple[str, str], line: tuple[str, str], credit=None) -> dict:
        return {"path": path, "section": section, "image": image, "size": size, "credit": credit, "title_en": title[0], "title_es": title[1],
                "line_en": line[0], "line_es": line[1]}

    # Photographs already on each special's own page: (page, file, size, who took it and the license, its source there).
    photos = ((cc02, "images/sagrada-familia/photo-passion-facade.jpg", (1280, 853), "Richard Mortel, CC BY 2.0", "commons-passion"),
              (cc01, "images/golf-gti/photo-mk8-gti.jpg", (1280, 853), "OWS Photography, CC BY 4.0", "commons-mk8"),
              (cc03, "images/mini-jcw/photo-1964-monte-carlo-33ejb.jpg", (1280, 862), "Tony Hisgett, CC BY 2.0", "commons-1964-33ejb"))
    rows = [row(f"{B.SPECIAL_FEATURES[c.SLUG]}/{c.SLUG}/", B.SPECIAL_FEATURES[c.SLUG], image, size, CLASSIC_TITLES[c.SLUG], (c.SEO[1], c.SEO[3]),
                (who, c.SOURCES[key]["url"])) for c, image, size, who, key in photos]
    steps = B._tg_steps()
    rows.insert(1, row("timegravity/", "physics", f"plates/t00.png?v={B._png_sha8('t00')}", (1200, 630), B.COVER_SECTION_NAMES["timegravity"],
                       (f"Why a higher clock runs faster, told in {steps} steps.",
                        f"Por qué un reloj a mayor altura avanza más rápido, contado en {steps} pasos.")))
    return rows


# The specials with no picture of their own: (address, title, line), each in both languages.
MORE = (
    ("fool-our-checker/", ("Fool our checker", "Engaña a nuestro verificador"),
     ("A puzzle: find a wrong answer that our checking program lets through.",
      "Un acertijo: encuentra una respuesta equivocada que nuestro programa verificador deje pasar.")),
    ("atlas/", B.PILLAR_NAV_LABELS["atlas"],
     ("A map of questions that are still open, and what each one is waiting for.",
      "Un mapa de preguntas que siguen abiertas y de lo que espera cada una.")),
    ("bounties/", B.PILLAR_NAV_LABELS["bounties"],
     ("Open problems and prize challenges, explained.", "Problemas abiertos y retos con premio, explicados.")),
)


def render_page(catalog: dict, lang: str = "en") -> str:
    rel = ".."
    t_en, d_en, t_es, d_es = B.PILLAR_SEO["specials"]
    seo_t, seo_d = (t_es, d_es) if lang == "es" else (t_en, d_en)
    name = B.PILLAR_NAV_LABELS["specials"][lang == "es"]
    canon = B.page_url("specials/", lang)
    image = "https://informatico.ai/images/sagrada-familia/photo-passion-facade.jpg"
    ld = B._ld("CollectionPage", name, seo_d, canon, lang, image=image, crumbs=[(B.BRAND, B.page_url("", lang)), (name, canon)])
    head = B.render_head(seo_t, seo_d, "specials/", "website", image, rel, rel, ld, lang)

    def both(en: str, es: str) -> str:
        return f'data-en="{B.esc(en)}" data-es="{B.esc(es)}">{B.esc(en)}'

    def credit(r: dict) -> str:
        if not r["credit"]:
            return ""
        who, url = r["credit"]
        return (f'\n          <p class="tp-special-credit"><a href="{B.esc(url)}" target="_blank" rel="noopener noreferrer" '
                f'{both(f"Photo: {who}, cropped", f"Foto: {who}, recortada")}</a></p>')

    big = "\n".join(
        f"""        <li class="tp-special">
          <img class="tp-special-img" src="{B._href(rel, r['image'])}" width="{r['size'][0]}" height="{r['size'][1]}" alt="" loading="{'eager' if i < 2 else 'lazy'}" decoding="async">
          <p class="tp-latest-meta"><span class="tp-latest-section" {both(*B.PILLAR_NAV_LABELS[r['section']])}</span></p>
          <h2 class="tp-special-head"><a class="tp-special-title" href="{B._href(rel, r['path'])}" {both(r['title_en'], r['title_es'])}</a></h2>
          <p class="tp-special-line" {both(r['line_en'], r['line_es'])}</p>{credit(r)}
        </li>"""
        for i, r in enumerate(specials())
    )
    small = "\n".join(
        f"""        <li class="tp-latest-item">
          <h3 class="tp-latest-head"><a class="tp-latest-title" href="{B._href(rel, path)}" {both(*title)}</a></h3>
          <p class="tp-latest-line" {both(*line)}</p>
        </li>"""
        for path, title, line in MORE
    )
    return f"""{head}
<body class="tp-body tp-page-hub tp-page-specials">
{B.render_masthead(rel, "specials", lang)}
{B.render_contents_dialog(rel, catalog, active_pillar="specials")}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="Breadcrumb" data-aria-en="Breadcrumb" data-aria-es="Ruta de navegación">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../">Informatico.ai</a></li>
        <li class="tp-crumb-item" aria-current="page"><span data-en="Specials" data-es="Especiales">Specials</span></li>
      </ol>
    </nav>
    <section class="tp-pillar-hero" aria-labelledby="specials-heading">
      <h1 id="specials-heading" class="tp-h1" data-en="Specials" data-es="Especiales">Specials</h1>
      <p class="tp-standfirst" data-en="One building, two cars, and time itself. Each one gets a page built only for it." data-es="Un edificio, dos autos y el tiempo mismo. Cada uno tiene una página hecha solo para él.">One building, two cars, and time itself. Each one gets a page built only for it.</p>
    </section>
      <ol class="tp-specials">
{big}
      </ol>
      <section class="tp-latest-month" aria-labelledby="specials-more">
        <h2 id="specials-more" class="tp-this-week-label" data-en="Puzzles and open questions" data-es="Acertijos y preguntas abiertas">Puzzles and open questions</h2>
        <ul class="tp-latest-list">
{small}
        </ul>
      </section>
{B.render_site_footer(rel)}
  </main>
  <script type="module" src="{rel}/modules/main.mjs"></script>
</body>
</html>
"""


def write_pages(catalog: dict) -> list[Path]:
    out = []
    for lang, folder in (("en", ROOT / "src" / "specials"), ("es", ROOT / "src" / B.ES_PREFIX.strip("/") / "specials")):
        page = render_page(catalog, lang)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(B.to_spanish_static(page) if lang == "es" else page, encoding="utf-8", newline="\n")
        out.append(folder / "index.html")
    return out


if __name__ == "__main__":
    print(f"PASS: Built {len(write_pages(B.update_catalogs()))} Specials pages (EN/ES-MX).")
