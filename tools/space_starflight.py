"""S.03, "The rainbow a starship would not see", and the Space page's record of what held and what failed.

Every number on the page comes from simulations/space_frontier_sim.py (--mode starbow), so the page, the
downloadable program and the live picture cannot drift apart. build_space_section.py calls into this file.
"""
from __future__ import annotations

import hashlib
import importlib.util
import math
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_longform_folios as B  # noqa: E402

STARFLIGHT_SLUG = "relativistic-starflight-starbow-metric-shells"
STARFLIGHT_PATH = f"space/{STARFLIGHT_SLUG}/"
STARFLIGHT_DATE = "2027-01-01"
STARFLIGHT_MODIFIED = "2027-01-01"

TITLE_EN = "The rainbow a starship would not see"
TITLE_ES = "El arcoíris que una nave no vería"
DECK_EN = "Near light speed the stars crowd ahead and change color and brightness, but they never form a rainbow."
DECK_ES = "Casi a la velocidad de la luz, las estrellas se juntan al frente y cambian de color y brillo, pero nunca forman un arcoíris."

STARFLIGHT_SEO = (
    "The Sky Near Light Speed Has No Rainbow | Informatico.ai",
    "What would you see near light speed? Stars crowd ahead and change color, but no rainbow forms. Move the speed and compare a warp bubble on paper.",
    "El cielo casi a la luz, sin arcoíris | Informatico.ai",
    "¿Qué verías casi a la velocidad de la luz? Las estrellas se juntan al frente y cambian de color, sin arcoíris. Compara una nave con una burbuja de papel.",
)

STARFLIGHT_CITES = [
    ("McKinley & Doherty (1979), Am. J. Phys. 47, 309, ", "McKinley y Doherty (1979), Am. J. Phys. 47, 309, ", "10.1119/1.11834",
     "the computed sky at several speeds; its abstract says a starbow does not appear. We could read only the abstract.",
     "el cielo calculado a varias velocidades; su resumen dice que el starbow no aparece. Solo pudimos leer el resumen."),
    ("Alcubierre (1994), Class. Quantum Grav. 11, L73, ", "Alcubierre (1994), Class. Quantum Grav. 11, L73, ", "10.1088/0264-9381/11/5/001",
     "the warp bubble, and the negative energy it needs.", "la burbuja de curvatura y la energía negativa que necesita."),
    ("Clark, Hiscock & Larson (1999), Class. Quantum Grav. 16, 3965, ", "Clark, Hiscock y Larson (1999), Class. Quantum Grav. 16, 3965, ", "10.1088/0264-9381/16/12/313",
     "how the stars look from the center of that bubble.", "cómo se ven las estrellas desde el centro de esa burbuja."),
    ("Bobrick & Martire (2021), Class. Quantum Grav. 38, 105009, ", "Bobrick y Martire (2021), Class. Quantum Grav. 38, 105009, ", "10.1088/1361-6382/abdf6e",
     "any warp drive is a shell of material coasting along, so it still needs an engine.", "todo motor de curvatura es una cáscara de material que avanza por inercia, así que aún necesita un motor."),
    ("Fuchs et al. (2024), Class. Quantum Grav. 41, 095013, ", "Fuchs et al. (2024), Class. Quantum Grav. 41, 095013, ", "10.1088/1361-6382/ad26aa",
     "a slower-than-light shell of ordinary positive energy, at constant speed.", "una cáscara más lenta que la luz, con energía positiva común, a velocidad constante."),
    ("Forward (1984), J. Spacecraft and Rockets 21, 187, ", "Forward (1984), J. Spacecraft and Rockets 21, 187, ", "10.2514/3.8632",
     "sails pushed by lasers that stay at home.", "velas empujadas por láseres que se quedan en casa."),
]
STARFLIGHT_SOURCES_EN = [f"{a}{ref} — {d}" for a, _ae, ref, d, _de in STARFLIGHT_CITES]
STARFLIGHT_SOURCES_ES = [f"{ae}{ref} — {de}" for _a, ae, ref, _d, de in STARFLIGHT_CITES]

STARFLIGHT_FOLIO = {
    "folio_id": "S.03",
    "slug": STARFLIGHT_SLUG,
    "path": STARFLIGHT_PATH,
    "date_modified": STARFLIGHT_MODIFIED,
    "seo": STARFLIGHT_SEO,
    "headline": (TITLE_EN, TITLE_ES),
    "picture": "s03",
    "date_published": STARFLIGHT_DATE,
    "title": TITLE_EN,
    "title_es": TITLE_ES,
    "primary_doi": "10.1119/1.11834",
    "sources": STARFLIGHT_SOURCES_EN,
    "sources_es": STARFLIGHT_SOURCES_ES,
    "search_words": "space starship near light speed starbow rainbow relativity aberration doppler warp bubble alcubierre rocket equation tsiolkovsky laser sail nave estelar velocidad de la luz arcoiris relatividad burbuja curvatura cohete vela laser",
}


@lru_cache(maxsize=1)
def sim():
    spec = importlib.util.spec_from_file_location("space_frontier_sim", ROOT / "simulations" / "space_frontier_sim.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault("space_frontier_sim", mod)
    spec.loader.exec_module(mod)
    return mod


@lru_cache(maxsize=1)
def results() -> dict:
    data, failures, _cloud = sim().run_starbow()
    if failures:
        raise SystemExit(f"S.03 numbers failed their own checks: {failures}")
    return data


def bi(tag: str, en: str, es: str, cls: str = "", extra: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    x = f" {extra.strip()}" if extra.strip() else ""
    return f'<{tag}{c}{x} data-en="{B.esc(en)}" data-es="{B.esc(es)}">{B.esc(en)}</{tag}>'


def tons_cell(log10_ratio: float) -> str:
    """Table cell: the starting mass, in tons, for one ton that arrives."""
    if log10_ratio < 3:
        v = 10**log10_ratio
        return f"<td>{v:.1f}</td>"
    return f'<td>{bi("span", "about", "cerca de")} 10<sup>{round(log10_ratio)}</sup></td>'


# ---------------------------------------------------------------------------- drawings

def body_color(temp_k: float) -> str:
    """Hue of a glowing body, the same three-point rule as the live picture (bodyColor in space-observatory.mjs)."""
    lum = [a / math.expm1(min(60.0, x / temp_k)) for x, a in ((23587, 0.3553), (26160, 0.5956), (30942, 1.3777))]
    top = max(lum)
    return "#" + "".join(f"{round(255 * (v / top) ** (1 / 2.2)):02x}" for v in lum)


def _sky_disc(cx: float, cy: float, r: float, beta: float) -> str:
    s, out = sim(), [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0b101b"/>']
    for deg in range(0, 181, 10):
        c = math.cos(math.radians(deg))
        seen = math.acos(max(-1.0, min(1.0, s._ship_cos(c, beta))))
        delta = s._doppler_from_star(c, beta)
        gain = s.visible_gain(5800, delta)
        for sgn in ((1,) if deg % 180 == 0 else (1, -1)):
            x, y = cx + sgn * r * 0.84 * math.sin(seen), cy - r * 0.84 * math.cos(seen)
            if gain < 0.02:
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="none" stroke="#8a97ad"/>')
            else:
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{min(9.0, 3.3 * gain**0.4):.1f}" fill="{body_color(5800 * delta)}"/>')
    seen = math.acos(s._ship_cos(0.0, beta))
    out.append(f'<circle cx="{cx + r * 0.84 * math.sin(seen):.1f}" cy="{cy - r * 0.84 * math.cos(seen):.1f}" r="12" fill="none" stroke="#ffb46b" stroke-width="2"/>')
    return "\n          ".join(out)


def render_sky_plate_svg(lang: str = "en") -> str:
    """Flat diagram for the near-light scene: the same 36 stars at rest and at 99.4% of light speed."""
    a_en = "Two round maps of the same 36 stars, straight ahead at the top. At rest they are evenly spread and one star at the side is circled. At 99.4% of light speed most of them crowd near the top, and the circled star is 6.3 degrees from straight ahead."
    a_es = "Dos mapas redondos de las mismas 36 estrellas, con el frente arriba. Sin moverse están repartidas por igual y una estrella a un lado está en un círculo. Al 99.4% de la velocidad de la luz casi todas se juntan arriba, y la estrella en círculo está a 6.3 grados del frente."
    return f"""      <svg class="tp-space-plate-svg is-stage-inactive" data-space-plate="5" viewBox="0 0 760 400" role="img" aria-label="{B.esc(a_es if lang == 'es' else a_en)}" data-aria-en="{B.esc(a_en)}" data-aria-es="{B.esc(a_es)}">
        <rect x="0" y="0" width="760" height="400" class="tp-space-svg-bg"/>
        {bi("text", "Standing still", "Sin moverse", "tp-space-svg-name", 'x="200" y="28" text-anchor="middle"')}
        {bi("text", "99.4% of light speed", "al 99.4% de la luz", "tp-space-svg-name", 'x="560" y="28" text-anchor="middle"')}
        {bi("text", "ahead ↑", "al frente ↑", "tp-space-svg-note", 'x="200" y="56" text-anchor="middle"')}
        {bi("text", "ahead ↑", "al frente ↑", "tp-space-svg-note", 'x="560" y="56" text-anchor="middle"')}
        <g>
          {_sky_disc(200, 214, 148, 0.0)}
        </g>
        <g>
          {_sky_disc(560, 214, 148, sim().BETA_S03)}
        </g>
        {bi("text", "circled star at 90°", "estrella en círculo, a 90°", "tp-space-svg-note", 'x="200" y="388" text-anchor="middle"')}
        {bi("text", "same star, now at 6.3°", "la misma, ahora a 6.3°", "tp-space-svg-note", 'x="560" y="388" text-anchor="middle"')}
      </svg>"""


def render_ruler_plate_svg(lang: str = "en") -> str:
    """Flat diagram for the proton scene: E(L) = L·E2 + E4/L with the ruler term on, and L·E2 alone."""
    x0, y0, w, h, lmax, emax = 92.0, 322.0, 600.0, 268.0, 3.0, 4.0
    px = lambda v: x0 + w * v / lmax  # noqa: E731
    py = lambda e: y0 - h * min(e, emax) / emax  # noqa: E731

    def path(f, lo: float) -> str:
        pts = [(lo + (lmax - lo) * i / 80) for i in range(81)]
        return "M" + " L".join(f"{px(v):.1f},{py(f(v)):.1f}" for v in pts)

    lo_sum = 2.0 - math.sqrt(3.0)  # where L + 1/L = 4, the top of the chart
    a_en = "Energy of a knot against its size. With the ruler on, the total dips to a lowest point at one size. With the ruler off, the energy falls all the way to zero size."
    a_es = "Energía de un nudo según su tamaño. Con la regla encendida, el total baja hasta un punto mínimo en un tamaño. Con la regla apagada, la energía baja hasta el tamaño cero."
    return f"""      <svg class="tp-space-plate-svg is-stage-inactive" data-space-plate="6" viewBox="0 0 760 400" role="img" aria-label="{B.esc(a_es if lang == 'es' else a_en)}" data-aria-en="{B.esc(a_en)}" data-aria-es="{B.esc(a_es)}">
        <rect x="0" y="0" width="760" height="400" class="tp-space-svg-bg"/>
        <line x1="{x0}" y1="{y0}" x2="{x0 + w}" y2="{y0}" class="tp-space-svg-axis"/>
        <line x1="{x0}" y1="{y0 - h}" x2="{x0}" y2="{y0}" class="tp-space-svg-axis"/>
        {bi("text", "energy", "energía", "tp-space-svg-note", f'x="{x0}" y="36" text-anchor="middle"')}
        {bi("text", "size of the knot, L →", "tamaño del nudo, L →", "tp-space-svg-note", f'x="{x0 + w}" y="352" text-anchor="end"')}
        <g data-ruler-state="on">
          <path d="{path(lambda v: v, 0.0)}" class="tp-space-svg-part"/>
          <path d="{path(lambda v: 1 / v, 0.25)}" class="tp-space-svg-part"/>
          <path d="{path(lambda v: v + 1 / v, lo_sum)}" class="tp-space-svg-curve"/>
          <line x1="{px(1):.1f}" y1="{py(2):.1f}" x2="{px(1):.1f}" y2="{y0}" class="tp-space-svg-limit"/>
          <circle cx="{px(1):.1f}" cy="{py(2):.1f}" r="7" class="tp-space-svg-dot"/>
          {bi("text", "lowest point: it has a size", "punto más bajo: tiene un tamaño", "tp-space-svg-name", f'x="{px(1) + 4:.1f}" y="58"')}
          {bi("text", "E = L·E₂ + E₄/L", "E = L·E₂ + E₄/L", "tp-space-svg-note", f'x="{px(1) + 4:.1f}" y="86"')}
          {bi("text", "L·E₂, pulls inward", "L·E₂, jala hacia adentro", "tp-space-svg-note", f'x="{px(2.95):.1f}" y="{py(1.35):.1f}" text-anchor="end"')}
          {bi("text", "E₄/L, the ruler, pushes out", "E₄/L, la regla, empuja afuera", "tp-space-svg-note", f'x="{px(2.95):.1f}" y="{py(0.78):.1f}" text-anchor="end"')}
        </g>
        <g data-ruler-state="off" visibility="hidden">
          <path d="{path(lambda v: v, 0.0)}" class="tp-space-svg-curve"/>
          <circle cx="{px(0)}" cy="{py(0)}" r="7" class="tp-space-svg-dot"/>
          {bi("text", "no lowest point: it shrinks away", "sin punto más bajo: se encoge", "tp-space-svg-name", f'x="{px(0.12):.1f}" y="{py(3.1):.1f}"')}
          {bi("text", "E = L·E₂", "E = L·E₂", "tp-space-svg-note", f'x="{px(0.12):.1f}" y="{py(2.75):.1f}"')}
        </g>
      </svg>"""


@lru_cache(maxsize=4)
def _bubble_curve(sigma: float) -> tuple[tuple[float, float], ...]:
    """(star's own angle, seen angle) traced through the bubble wall at 0.994c."""
    return tuple((sim().trace_bubble_ray(float(seen), sim().BETA_S03, sigma)[0], float(seen)) for seen in (0.001, *range(10, 180, 10), 175))


def render_where_svg(lang: str = "en") -> str:
    """Where each star appears: ship, bubble with a soft wall, bubble with a very thin wall."""
    x0, y0, w, h = 96.0, 392.0, 420.0, 340.0
    px = lambda d: x0 + w * d / 180.0  # noqa: E731
    py = lambda d: y0 - h * d / 180.0  # noqa: E731
    s = sim()
    ship = []
    for i in range(181):
        ship.append((float(i), math.degrees(math.acos(max(-1.0, min(1.0, s._ship_cos(math.cos(math.radians(i)), s.BETA_S03)))))))
    line = lambda pts: "M" + " L".join(f"{px(a):.1f},{py(b):.1f}" for a, b in pts)  # noqa: E731
    ticks = []
    for d in (0, 90, 180):
        ticks.append(f'<text x="{px(d):.1f}" y="{y0 + 22}" text-anchor="middle" class="tp-space-svg-note">{d}°</text>')
        ticks.append(f'<text x="{x0 - 10}" y="{py(d) + 5:.1f}" text-anchor="end" class="tp-space-svg-note">{d}°</text>')
    a_en = "Chart of where a star is seen against where it really is, at 99.4% of light speed. From the ship almost every star is seen close to straight ahead. From a bubble with a thin wall each star is seen where it is. A bubble with a soft wall is only slightly different."
    a_es = "Gráfica de dónde se ve una estrella según dónde está en realidad, al 99.4% de la velocidad de la luz. Desde la nave casi todas se ven cerca del frente. Desde una burbuja de pared delgada cada estrella se ve donde está. Una burbuja de pared suave cambia muy poco."
    return f"""<svg class="tp-space-where-svg" viewBox="0 0 540 452" role="img" aria-label="{B.esc(a_es if lang == 'es' else a_en)}" data-aria-en="{B.esc(a_en)}" data-aria-es="{B.esc(a_es)}">
              <line x1="{x0}" y1="{y0}" x2="{x0 + w}" y2="{y0}" class="tp-space-svg-axis"/>
              <line x1="{x0}" y1="{y0 - h}" x2="{x0}" y2="{y0}" class="tp-space-svg-axis"/>
              {' '.join(ticks)}
              {bi("text", "seen at", "se ve a", "tp-space-svg-note", f'x="{x0 - 10}" y="26" text-anchor="middle"')}
              {bi("text", "where the star is, measured from straight ahead", "dónde está la estrella, medido desde el frente", "tp-space-svg-note", f'x="{x0 + w}" y="{y0 + 54}" text-anchor="end"')}
              <path d="{line([(0, 0), (180, 180)])}" class="tp-space-svg-part"/>
              <path d="{line(_bubble_curve(1.0))}" class="tp-space-svg-limit" fill="none"/>
              <path d="{line(ship)}" class="tp-space-svg-curve"/>
              {bi("text", "bubble, thin wall", "burbuja, pared fina", "tp-space-svg-note", f'x="{px(100):.1f}" y="{py(84):.1f}"')}
              {bi("text", "bubble, soft wall", "burbuja, pared suave", "tp-space-svg-note", f'x="{px(124):.1f}" y="{py(150):.1f}" text-anchor="end"')}
              {bi("text", "ship", "nave", "tp-space-svg-name", f'x="{px(120):.1f}" y="{py(20):.1f}" text-anchor="middle"')}
            </svg>"""


# ---------------------------------------------------------------------------- the article

def plate_picture(rel_res: str, lang: str, cls: str) -> str:
    plates = ROOT / "src" / "plates"
    srcset = ", ".join(f"{rel_res}/plates/s03-{w}.avif?v={hashlib.sha256((plates / f's03-{w}.avif').read_bytes()).hexdigest()[:8]} {w}w" for w in (560, 1200))
    alt_en = "The sky straight ahead at 99.4% of light speed, drawn by our own model: thousands of blue-white stars crowded into a bright patch, with darkness around it."
    alt_es = "El cielo justo al frente al 99.4% de la velocidad de la luz, dibujado con nuestro modelo: miles de estrellas blanco azuladas juntas en una zona brillante, con oscuridad alrededor."
    return f'<picture class="{cls}"><source type="image/avif" srcset="{srcset}" sizes="(min-width: 1248px) 1200px, 100vw"><img src="{rel_res}/plates/s03.png?v={B._png_sha8("s03")}" width="1200" height="630" decoding="async" alt="{B.esc(alt_es if lang == "es" else alt_en)}"></picture>'


def _rocket_rows() -> str:
    names = [
        ("Chemical, the best that flies", "Químico, el mejor que vuela hoy", "4.4 km/s"),
        ("Splitting atoms, ideal", "Fisión de átomos, ideal", "3% c"),
        ("Fusing atoms, ideal", "Fusión de átomos, ideal", "8% c"),
        ("Pure light, ideal", "Luz pura, ideal", "100% c"),
    ]
    rows = []
    for (en, es, ve), r in zip(names, results()["rockets"]):
        rows.append(f"""                <tr>
                  {bi("th", en, es, "", 'scope="row"')}
                  <td>{ve}</td>
                  {tons_cell(r["log10_ratio_0.1c"])}
                  {tons_cell(r["log10_ratio_0.994c"])}
                </tr>""")
    return "\n".join(rows)


def render_starflight(catalog: dict, lang: str = "en") -> str:
    rel = "../.."
    es = lang == "es"
    r = results()
    sim_href = "../../space/files/space_frontier_sim.py.txt" if es else "../files/space_frontier_sim.py.txt"
    t_en, d_en, t_es, d_es = STARFLIGHT_SEO
    seo_t, seo_d = (t_es, d_es) if es else (t_en, d_en)
    canon = B.page_url(STARFLIGHT_PATH, lang)
    space_name = B.PILLAR_NAV_LABELS["space"][es]
    headline = TITLE_ES if es else TITLE_EN
    image = "https://informatico.ai/plates/s03.png"
    ld = B._ld("ScholarlyArticle", headline, seo_d, canon, lang, image=image, date_published=STARFLIGHT_DATE, date_modified=STARFLIGHT_MODIFIED,
               crumbs=[(B.BRAND, B.page_url("", lang)), (space_name, B.page_url("space/", lang)), (headline, canon)])
    head = B.render_head(seo_t, seo_d, STARFLIGHT_PATH, "article", image, rel, rel, ld, lang)

    cites = []
    for a_en, a_es, ref, de, ds in STARFLIGHT_CITES:
        cites.append(f'            <li>{bi("span", a_en, a_es)}{B.linkify_citations(B.esc(ref))} — {bi("span", de, ds)}</li>')
    cites_html = "\n".join(cites)
    g = r["visible_gain_550nm"]

    return f"""{head}
<body class="tp-body tp-page-folio tp-page-space tp-page-starflight">
{B.render_masthead(rel, "space", lang)}
{B.render_contents_dialog(rel, catalog, active_slug=STARFLIGHT_SLUG, active_pillar="space")}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="Breadcrumb" data-aria-en="Breadcrumb" data-aria-es="Ruta de navegación">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../../">Informatico.ai</a></li>
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../" data-en="Space &amp; Cosmos" data-es="Espacio y Cosmos">Space &amp; Cosmos</a></li>
        <li class="tp-crumb-item" aria-current="page">S.03</li>
      </ol>
    </nav>

    <article class="tp-starflight">
      <header class="tp-starflight-head">
        {bi("h1", TITLE_EN, TITLE_ES, "tp-h1")}
        {bi("p", DECK_EN, DECK_ES, "tp-standfirst")}
        {bi("p", "The rockets and the ship's sky are tested physics. The bubble exists only in equations. The pictures are our own model.", "Los cohetes y el cielo de la nave son física comprobada. La burbuja solo existe en ecuaciones. Las imágenes son de nuestro propio modelo.", "tp-starflight-kinds")}
      </header>
      <figure class="tp-starflight-lead">
        {plate_picture(rel, lang, "tp-starflight-picture")}
        {bi("figcaption", "Straight ahead at 99.4% of light speed. The ring marks where a star at your side is now seen. Star places, colors and brightness are computed. The stars themselves are made up.", "Justo al frente, al 99.4% de la velocidad de la luz. El anillo marca dónde se ve ahora una estrella que está a tu lado. Los lugares, los colores y el brillo son calculados. Las estrellas son inventadas.")}
      </figure>

      <section class="tp-prose">
        {bi("p", "In 1979, John McKinley and Paul Doherty used a computer to draw the night sky as a crew near light speed would see it. A popular idea promised that crew a starbow, a ring of rainbow color around the front of the ship. The two authors worked out how the light of each star would shift in place, color and brightness. Then they drew the sky at one speed after another. Their summary ends with a flat sentence: a starbow does not appear. The reason is simple. A glowing body seen from a fast ship still looks like a glowing body, only hotter or cooler, and hot bodies never shine in bands of green and violet. So what would fill the window? And could any ship get you there, a rocket, a sail, or a bubble of bent space? This article works through each question with numbers you can run yourself.",
            "En 1979, John McKinley y Paul Doherty usaron una computadora para dibujar el cielo nocturno como lo vería una tripulación casi a la velocidad de la luz. Una idea popular le prometía a esa tripulación un starbow, un anillo con los colores del arcoíris alrededor del frente de la nave. Los dos autores calcularon cómo cambiaría la luz de cada estrella en lugar, color y brillo. Luego dibujaron el cielo a una velocidad tras otra. Su resumen termina con una frase seca: el starbow no aparece. La razón es sencilla. Un cuerpo que brilla, visto desde una nave rápida, sigue pareciendo un cuerpo que brilla, solo más caliente o más frío, y los cuerpos calientes nunca brillan en bandas de verde y violeta. Entonces, ¿qué llenaría la ventana? ¿Y podría llevarte alguna nave, un cohete, una vela o una burbuja de espacio curvado? Este artículo responde cada pregunta con números que tú puedes calcular.", "tp-dropcap")}

        <div class="tp-plain-bridge-box">
          {bi("span", "In plain words", "En palabras sencillas", "tp-plain-bridge-kicker")}
          {bi("p", "From a fast ship, the stars do not streak past. They slide. Those beside you drift toward the front. Soon most of the sky is gathered in a patch ahead, and the view behind goes dark. Light from ahead arrives with more energy, so those stars look hotter and bluer. Light from behind arrives with less, so those stars redden and then fade from sight. Getting to that speed is the hard part. A rocket has to lift its own fuel, and every extra bit of speed multiplies the fuel it needs. Some physicists have asked whether space itself could carry a ship inside a bubble. The equations do allow bubbles like that. Nobody knows how to make one, or how to set one moving. Inside it you would feel no push, and the stars would sit almost where they were. So the window alone would tell you which kind of ship you were on.",
              "Desde una nave rápida, las estrellas no pasan como rayas. Se deslizan. Las que están a tu lado se mueven hacia el frente. Pronto casi todo el cielo queda reunido en una zona adelante, y la vista de atrás se oscurece. La luz del frente llega con más energía, así que esas estrellas se ven más calientes y azules. La luz de atrás llega con menos, así que esas estrellas se enrojecen y luego se pierden de vista. Lo difícil es llegar a esa velocidad. Un cohete tiene que levantar su propio combustible, y cada poquito más de velocidad multiplica el combustible que necesita. Algunos físicos se han preguntado si el espacio mismo podría llevar una nave dentro de una burbuja. Las ecuaciones sí permiten burbujas así. Nadie sabe cómo hacer una, ni cómo ponerla en marcha. Adentro no sentirías ningún empujón, y las estrellas quedarían casi donde estaban. Así que la pura ventana te diría en qué tipo de nave vas.")}
        </div>

        <div class="tp-analogy-box">
          {bi("span", "Think of rain", "Piensa en la lluvia", "tp-plain-bridge-kicker")}
          {bi("p", "Stand in rain that falls straight down and you hold the umbrella straight up. Run, and you have to tilt it forward. The rain did not change; you did. Starlight leans toward a moving ship in the same way, and the faster you go, the more it leans. The bubble is different. It is closer to riding in a glass elevator while the drops still fall straight past. The picture stops working at one point: you can run into raindrops faster and faster, but light always meets you at the same speed. The extra energy has to show up as color instead.",
              "Párate bajo una lluvia que cae derecho y sostienes el paraguas derecho. Corre, y tienes que inclinarlo hacia adelante. La lluvia no cambió; cambiaste tú. La luz de las estrellas se inclina igual hacia una nave en movimiento, y mientras más rápido vas, más se inclina. La burbuja es distinta. Se parece más a ir en un elevador de vidrio mientras las gotas siguen cayendo derecho. La comparación deja de servir en un punto: puedes chocar con las gotas cada vez más rápido, pero la luz siempre te encuentra a la misma velocidad. La energía extra tiene que aparecer como color.")}
        </div>

        <figure class="tp-distill-figure">
            {render_where_svg(lang)}
            {bi("figcaption", "Where each star is seen at 99.4% of light speed. From the ship, a star at the side is seen 6.3° from ahead. In the bubble it does not move. Our calculation; the bubble curves have not been reviewed.", "Dónde se ve cada estrella al 99.4% de la velocidad de la luz. Desde la nave, una estrella a un lado se ve a 6.3° del frente. En la burbuja no se mueve. Cálculo nuestro; las curvas de la burbuja no han sido revisadas.")}
        </figure>
      </section>

      <section class="tp-playground" data-playground-slug="{STARFLIGHT_SLUG}" data-playground-pillar="space" data-playground-mode="svg" aria-labelledby="s03-pg-heading">
        <div class="tp-pg-head">
          {bi("h2", "Two ships, one speed", "Dos naves, una velocidad", "tp-h2", 'id="s03-pg-heading"')}
          {bi("p", "Slow down with the slider and watch the two skies become the same.", "Frena con el control y mira cómo los dos cielos se vuelven iguales.", "tp-pg-lead")}
        </div>
        <div class="tp-pg-frame">
          <div class="tp-pg-svg-host"></div>
        </div>
        <div class="tp-pg-bar" role="toolbar" aria-label="Starflight controls" data-aria-en="Starflight controls" data-aria-es="Controles del vuelo estelar"></div>
        <p class="tp-pg-insight" role="status" aria-live="polite" aria-atomic="true"></p>
        {bi("p", "The diagram treats every star as Sun-like and the bubble as having a very thin wall. Hollow dots are too dim to see.", "El diagrama trata a cada estrella como si fuera igual al Sol, y a la burbuja como si tuviera una pared muy delgada. Los puntos huecos son demasiado tenues para verse.", "tp-space-pg-note")}
      </section>

      <div class="tp-starflight-body tp-proof-spine">
      <section class="tp-prose" aria-labelledby="s03-rocket">
        {bi("h2", "I · The rocket wall", "I · El muro del cohete", "", 'id="s03-rocket"')}
        {bi("p", "A rocket moves by throwing mass backward. How much faster it ends up depends on two things: how fast the exhaust leaves, and how much of the ship was fuel. Konstantin Tsiolkovsky's equation ties them together.", "Un cohete avanza lanzando masa hacia atrás. Cuánta velocidad gana depende de dos cosas: qué tan rápido sale el escape y qué parte de la nave era combustible. La ecuación de Konstantín Tsiolkovski las une.")}
        <p class="tp-space-eq">Δv = I<sub>sp</sub> · g₀ · ln(m₀ / m<sub>f</sub>)</p>
        {bi("p", f"The logarithm is the wall. To double the speed you must square the mass ratio. Near home that is bearable. Going one way from low Earth orbit to the Moon's surface takes about 5.9 km/s, our planning number. With a good hydrogen engine, every ton that lands starts out as {r['moon_trip_mass_ratio']:.1f} tons. That is the trip behind our Moon base article.", f"El logaritmo es el muro. Para duplicar la velocidad tienes que elevar al cuadrado la razón de masas. Cerca de casa eso se puede pagar. Ir de la órbita baja a la superficie de la Luna, solo de ida, pide cerca de 5.9 km/s, nuestro número de planeación. Con un buen motor de hidrógeno, cada tonelada que aterriza empieza como {r['moon_trip_mass_ratio']:.1f} toneladas. Ese es el viaje detrás de nuestro artículo de la base lunar.")}
        {bi("p", "For the stars the same rule turns cruel. The table uses its exact version for speeds near light and asks how many tons must leave for one ton to arrive, without stopping at the end.", "Para las estrellas, la misma regla se vuelve cruel. La tabla usa su versión exacta para velocidades cercanas a la luz y pregunta cuántas toneladas deben salir para que llegue una, sin frenar al final.")}
        <div class="tp-essay-table-wrap">
          <table class="tp-space-rockets">
            {bi("caption", "Tons at the start for each ton that arrives", "Toneladas al salir por cada tonelada que llega")}
            <thead>
              <tr>
                {bi("th", "Engine", "Motor", "", 'scope="col"')}
                {bi("th", "Exhaust speed", "Velocidad del escape", "", 'scope="col"')}
                {bi("th", "To 10% of light speed", "Hasta 10% de la luz", "", 'scope="col"')}
                {bi("th", "To 99.4%", "Hasta 99.4%", "", 'scope="col"')}
              </tr>
            </thead>
            <tbody>
{_rocket_rows()}
            </tbody>
          </table>
        </div>
        {bi("p", "The last three exhaust speeds are ideal values we chose; no such engine exists. The first number is a one followed by 2,960 zeros. A common estimate for all the atoms in the universe we can see has only 80 zeros. So the first row is not a hard engineering problem. It is a no.", "Las tres últimas velocidades de escape son valores ideales que elegimos; no existe un motor así. El primer número es un uno seguido de 2,960 ceros. Una estimación común de todos los átomos en el universo que podemos ver tiene solo 80 ceros. Así que la primera fila no es un problema difícil de ingeniería. Es un no.")}
        {bi("p", f"One way out is to leave the engine at home. In 1984 Robert Forward worked out how lasers could push a thin sail across space. The sail carries no fuel, so the rocket wall is gone. The light bill is steep, though. A perfect mirror needs {r['light_sail_mw_per_newton']:.0f} megawatts for every newton of push, about the weight of a small apple. Worse, the beam weakens as the sail runs away from it. At 99.4% of light speed the same beam pushes {r['beam_weakening']:.0f} times less.", f"Una salida es dejar el motor en casa. En 1984 Robert Forward calculó cómo unos láseres podrían empujar una vela delgada por el espacio. La vela no lleva combustible, así que el muro del cohete desaparece. Pero la cuenta de luz es alta. Un espejo perfecto necesita {r['light_sail_mw_per_newton']:.0f} megawatts por cada newton de empuje, más o menos el peso de una manzana chica. Peor aún, el rayo se debilita conforme la vela se aleja. Al 99.4% de la velocidad de la luz, el mismo rayo empuja {r['beam_weakening']:.0f} veces menos.")}
      </section>

      <section class="tp-prose" aria-labelledby="s03-bubble">
        {bi("h2", "II · Bubbles on paper", "II · Burbujas en papel", "", 'id="s03-bubble"')}
        {bi("p", "In 1994 Miguel Alcubierre wrote down a different kind of trip. Space shrinks in front of a bubble and grows behind it. Inside, space is flat and the ship simply floats, at rest in its own surroundings. Nothing in his equations stops the bubble from outrunning light. But they also show the price: the wall must be made of negative energy, and nobody knows how to gather that in bulk.", "En 1994 Miguel Alcubierre escribió otro tipo de viaje. El espacio se encoge delante de una burbuja y crece detrás. Adentro, el espacio es plano y la nave solo flota, en reposo en su propio entorno. Nada en sus ecuaciones impide que la burbuja le gane a la luz. Pero también muestran el precio: la pared tiene que ser de energía negativa, y nadie sabe cómo reunirla en grandes cantidades.")}
        {bi("p", "Later work asked what is left if you insist on ordinary, positive energy. Alexey Bobrick and Gianni Martire showed in 2021 that every warp drive is a shell of material coasting along, so it needs an engine like anything else. In 2024 a team led by Jared Fuchs computed an example that stays below light speed. Its shell is 10 meters in radius inside and 20 outside, and it weighs 2.4 times as much as Jupiter. It moves at constant speed. How to get it moving is still open.", "Trabajos posteriores preguntaron qué queda si insistes en usar energía común, positiva. Alexey Bobrick y Gianni Martire mostraron en 2021 que todo motor de curvatura es una cáscara de material que avanza por inercia, así que necesita un motor como cualquier otra cosa. En 2024 un equipo encabezado por Jared Fuchs calculó un ejemplo que va más lento que la luz. Su cáscara mide 10 metros de radio por dentro y 20 por fuera, y pesa 2.4 veces lo que Júpiter. Se mueve a velocidad constante. Cómo ponerla en marcha sigue abierto.")}
        {bi("p", "What would the passengers see? Inside the bubble the ship is not moving through its own space, so the crowding of stars you get from real speed is missing. Any bending has to happen in the wall. The light does change energy as it crosses, by a simple rule.", "¿Qué verían los pasajeros? Dentro de la burbuja la nave no se mueve en su propio espacio, así que falta el amontonamiento de estrellas que da la velocidad real. Cualquier desvío tiene que ocurrir en la pared. La luz sí cambia de energía al cruzar, con una regla sencilla.")}
        <p class="tp-space-eq">E<sub>{bi("span", "seen", "vista")}</sub> / E<sub>{bi("span", "sent", "enviada")}</sub> = 1 + (v/c) · cos θ</p>
        {bi("p", "Here θ is the star's own angle from straight ahead. At 99.4% of light speed the stars ahead gain a factor of 1.99, where the ship's gain is 18.23. In 1999 Chad Clark, William Hiscock and Shane Larson traced light through Alcubierre's bubble. They found that stars ahead do crowd forward, while a star at the side stays put. Our own tracing, not yet reviewed, gives the same color rule and finds that the crowding fades as the wall gets thinner. It holds for someone exactly at the center, below light speed.", "Aquí θ es el ángulo propio de la estrella, medido desde el frente. Al 99.4% de la velocidad de la luz, las estrellas de adelante ganan un factor de 1.99, mientras que en la nave ganan 18.23. En 1999 Chad Clark, William Hiscock y Shane Larson siguieron la luz a través de la burbuja de Alcubierre. Encontraron que las estrellas de adelante sí se juntan hacia el frente, mientras que una estrella a un lado no se mueve. Nuestro propio cálculo, aún sin revisar, da la misma regla de color y encuentra que el amontonamiento se desvanece cuando la pared se hace más delgada. Vale para alguien justo en el centro, por debajo de la velocidad de la luz.")}
      </section>

      <section class="tp-prose" aria-labelledby="s03-sky">
        {bi("h2", "III · The real sky", "III · El cielo real", "", 'id="s03-sky"')}
        {bi("p", "Back on the real ship, two effects do all the work. The first moves the stars. If a star sits at angle θ from straight ahead for someone at rest, the crew sees it at a smaller angle θ′. Here β is the ship's speed as a share of light speed.", "De vuelta en la nave real, dos efectos hacen todo el trabajo. El primero mueve las estrellas. Si una estrella está a un ángulo θ del frente para alguien en reposo, la tripulación la ve a un ángulo menor, θ′. Aquí β es la velocidad de la nave como parte de la velocidad de la luz.")}
        <p class="tp-space-eq">cos θ′ = (cos θ + β) / (1 + β · cos θ)</p>
        {bi("p", "At 99.4%, a star at the side, 90° away, is seen 6.28° from ahead. Half of the whole sky fits in that small cone. The second effect changes the light's energy by a factor δ.", "Al 99.4%, una estrella a un lado, a 90°, se ve a 6.28° del frente. La mitad de todo el cielo cabe en ese cono pequeño. El segundo efecto cambia la energía de la luz por un factor δ.")}
        <p class="tp-space-eq">δ = γ · (1 + β · cos θ) = 1 / [γ · (1 − β · cos θ′)]<br>γ = 1 / √(1 − β²)</p>
        {bi("p", "The two forms use different angles, and mixing them up is an easy mistake: the first takes the star's own angle, the second the angle seen from the ship. At this speed γ is 9.14. Light from straight ahead gains 18.23 times its energy. Light from straight behind keeps about 5% of it.", "Las dos formas usan ángulos distintos, y confundirlos es un error fácil: la primera usa el ángulo propio de la estrella, la segunda el ángulo visto desde la nave. A esta velocidad γ es 9.14. La luz que viene justo del frente gana 18.23 veces su energía. La que viene justo de atrás conserva cerca del 5%.")}
        {bi("p", f"Now the missing rainbow. An ideal star glows like any hot body, with a smooth spread of colors set by its temperature alone. Shift all of that light by δ and the result is again a hot body, at δ times the temperature. So each star keeps an ordinary star color. The sky shades from dim red to blue-white, and nowhere does one color stand alone in a band. Brightness follows an odd path. In green light a cool star at 3,000 kelvin straight ahead looks about {g['3000']['ahead']:.0f} times brighter. A Sun-like star ends almost where it began, at {g['5800']['ahead']:.2f} times. A hot star at 9,500 kelvin drops to {g['9500']['ahead']:.2f} times, because its light has moved on past what eyes can see. Dust and the fine lines in real starlight would change the details.", f"Ahora, el arcoíris que falta. Una estrella ideal brilla como cualquier cuerpo caliente, con una mezcla suave de colores que depende solo de su temperatura. Cambia toda esa luz por δ y el resultado es otra vez un cuerpo caliente, a δ veces la temperatura. Así que cada estrella conserva un color común de estrella. El cielo va del rojo tenue al blanco azulado, y en ninguna parte un color queda solo en una banda. El brillo sigue un camino raro. En luz verde, una estrella fría de 3,000 kelvin justo al frente se ve unas {g['3000']['ahead']:.0f} veces más brillante. Una como el Sol termina casi donde empezó, a {g['5800']['ahead']:.2f} veces. Una caliente de 9,500 kelvin baja a {g['9500']['ahead']:.2f} veces, porque su luz ya pasó más allá de lo que ven los ojos. El polvo y las líneas finas de la luz real cambiarían los detalles.")}
        {bi("p", "The movies get one more thing wrong. White streaks racing outward from the center would mean the stars slide backward past the ship. As a ship speeds up, they slide the other way, toward the front.", "Las películas se equivocan en algo más. Las rayas blancas que salen del centro querrían decir que las estrellas se deslizan hacia atrás de la nave. Cuando una nave acelera, se deslizan al revés, hacia el frente.")}
        <blockquote class="tp-pullquote">{bi("p", "A perfect rocket of pure light needs 18.23 tons at the start for each ton it brings to 99.4% of light speed. Starlight from ahead gains exactly the same factor.", "Un cohete perfecto de luz pura necesita 18.23 toneladas al salir por cada tonelada que lleva al 99.4% de la velocidad de la luz. La luz de las estrellas de adelante gana justo el mismo factor.")}</blockquote>
      </section>
      </div>

      <section class="tp-prose" aria-labelledby="s03-drawn">
        {bi("h2", "What we drew, what we computed", "Qué dibujamos, qué calculamos", "", 'id="s03-drawn"')}
        {bi("p", "Computed: where each star is seen, how its color shifts, and how bright it is in green light. The table and the paths of light through the bubble are computed too. Drawn: the stars and their band are random, their glow is softened, and the picture takes in less light as the sky crowds, as a camera would. We left out dust, the glow of the sky between the stars, and the gas that would hit a real ship like a beam.", "Calculado: dónde se ve cada estrella, cómo cambia su color, y qué tan brillante es en luz verde. La tabla y los caminos de la luz por la burbuja también son calculados. Dibujado: las estrellas y su banda son al azar, su brillo está suavizado y la imagen deja entrar menos luz cuando el cielo se junta, como lo haría una cámara. Dejamos fuera el polvo, el brillo del cielo entre las estrellas y el gas que golpearía a una nave real como un haz de partículas.")}
        {bi("p", "An artificial intelligence did these calculations and checked them in more than one way. No outside physicist has reviewed them. If you find a mistake, we want to hear about it.", "Una inteligencia artificial hizo estos cálculos y los comprobó de más de una manera. Ningún físico externo los ha revisado. Si encuentras un error, queremos saberlo.")}
        <pre class="tp-code-block" tabindex="0" role="region" aria-label="Commands to run" data-aria-en="Commands to run" data-aria-es="Comandos para correr"><code>python space_frontier_sim.py --mode starbow
python space_frontier_sim.py --mode starbow --falsify</code></pre>
        {bi("p", "The second line breaks one formula on purpose. The program must notice and fail.", "La segunda línea rompe una fórmula a propósito. El programa debe notarlo y fallar.")}
        <p><a class="tp-text-link" href="{sim_href}" download="space_frontier_sim.py" data-en="Download the program ↓" data-es="Descarga el programa ↓">Download the program ↓</a> <a class="tp-text-link" href="../#space-sim-lab" data-en="All five simulations →" data-es="Las cinco simulaciones →">All five simulations →</a></p>
      </section>

      <section class="tp-prose" aria-labelledby="s03-sources">
        {bi("h2", "Sources", "Fuentes", "", 'id="s03-sources"')}
        <ul class="tp-sources-list">
{cites_html}
        </ul>
        <nav class="tp-starflight-next" aria-label="Keep reading" data-aria-en="Keep reading" data-aria-es="Sigue leyendo">
          <p><a class="tp-text-link" href="../lunar-base-oxygen-vaults-mobility/" data-en="A home at the Moon's south pole" data-es="Un hogar en el polo sur de la Luna">A home at the Moon's south pole</a> {bi("span", "The one trip on this page a rocket can make today, and what it takes to stay.", "El único viaje de esta página que un cohete puede hacer hoy, y lo que se necesita para quedarse.")}</p>
          <p><a class="tp-text-link" href="../#space-falsification-ledger" data-en="What held, what failed" data-es="Lo que se sostuvo y lo que falló">What held, what failed</a> {bi("span", "Our ideas about space, next to the limits we set before testing them.", "Nuestras ideas sobre el espacio, junto a los límites que fijamos antes de ponerlas a prueba.")}</p>
          <p><a class="tp-text-link" href="../#space-film" data-en="The film" data-es="La película">The film</a> {bi("span", "About four minutes, from a Moon base to this sky. The poster is up now; the film comes later.", "Unos cuatro minutos, de una base lunar a este cielo. El póster ya está; la película llega después.")}</p>
        </nav>
      </section>
    </article>

{B.render_site_footer(rel)}
  </main>
  <script type="module" src="{rel}/modules/main.mjs"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------- the record on /space/

KNOWN = ("Known physics", "Física conocida")
OURS = ("Ours, not reviewed", "Nuestro, sin revisar")

HELD = [
    (KNOWN, "One special ball of light at rest has the same ratio of mass to size, 2Gm/(rc²) = 3/7, at every depth. It has no ring where light circles, because that needs a slope of 1 and this one has 1/2.",
     "Una bola de luz en reposo muy especial tiene la misma razón de masa a tamaño, 2Gm/(rc²) = 3/7, a cualquier profundidad. No tiene un anillo donde la luz dé vueltas, porque eso pide una pendiente de 1 y esta tiene 1/2.", "10.1103/PhysRevLett.12.635"),
    (KNOWN, "A collapsing cloud of light can pass smoothly through the point where it falls at the speed of sound (y = 3).",
     "Una nube de luz que colapsa puede pasar sin saltos por el punto donde cae a la velocidad del sonido (y = 3).", "10.1103/PhysRevLett.72.1782"),
    (KNOWN, "Any other ball of light at rest settles toward that shape in ripples as you move outward, λ = (−3 ± i√47)/4. One full ripple spans a factor of 39.0947 in distance.",
     "Cualquier otra bola de luz en reposo se acerca a esa forma en ondas conforme vas hacia afuera, λ = (−3 ± i√47)/4. Una onda completa abarca un factor de 39.0947 en distancia.", "10.1051/0004-6361:20078287"),
    (OURS, "Change how stiff the matter is, and the same formula gives the tightest ripples at k = 7/11. There one full ripple spans a factor of 35.242.",
     "Cambia qué tan rígida es la materia, y la misma fórmula da las ondas más apretadas en k = 7/11. Ahí una onda completa abarca un factor de 35.242.", ""),
]

FAILED = [
    (("Neutron stars held up by crowded matter alone", "Estrellas de neutrones sostenidas solo por materia amontonada"),
     ("A star of 1.4 suns should be about 11.5 to 13.9 km in radius, the 68% range for one pulsar of about 1.34 suns", "Una estrella de 1.4 soles debería medir de unos 11.5 a 13.9 km de radio, el rango del 68% para un pulsar de unos 1.34 soles"),
     ("Too big: 15.3 to 18.8 km", "Demasiado grande: de 15.3 a 18.8 km"), "10.3847/2041-8213/ab481c"),
    (("The same stars with a softer push, at the top of the range heavy-ion collisions allow", "Las mismas estrellas con un empuje más suave, en lo más alto que permiten los choques de iones pesados"),
     ("Must hold up 2.01 suns, like a pulsar we can see", "Debe sostener 2.01 soles, como un pulsar que podemos ver"),
     ("Gives way at 1.74 suns", "Cede a los 1.74 soles"), "10.1126/science.1078070 10.1126/science.1233232"),
    (("A second, long-range voice of gravity", "Una segunda voz de la gravedad, de largo alcance"),
     ("We asked for silence up to 1.6 suns, the top of the range for the heavier star in the first neutron-star merger heard in gravitational waves", "Pedimos silencio hasta 1.6 soles, lo más alto del rango para la estrella más pesada del primer choque de estrellas de neutrones oído en ondas gravitacionales"),
     ("Wakes at 1.43 to 1.51 suns", "Despierta entre 1.43 y 1.51 soles"), "10.1103/PhysRevLett.119.161101"),
    (("How strong that voice would be", "Qué tan fuerte sería esa voz"),
     ("At most about 0.006, from pulsar timing", "Cuando mucho 0.006, por el ritmo de los pulsares"),
     ("About 0.36", "Cerca de 0.36"), "10.1088/1361-6382/ac69a3"),
    (("Warp bubbles as an engine for a trip", "Burbujas de curvatura como motor de un viaje"),
     ("Not a limit of ours; this comes from published papers", "No es un límite nuestro; viene de artículos publicados"),
     ("They need negative energy, or a shell heavier than Jupiter that still needs its own engine", "Piden energía negativa, o una cáscara más pesada que Júpiter que aún necesita su propio motor"), "10.1088/0264-9381/11/5/001 10.1088/1361-6382/ad26aa"),
]

OPEN = [
    ("A second voice of gravity that fades before it reaches a companion star. A heavy field can escape the pulsar limits. Ours passed one more test, which does not mean it exists.",
     "Una segunda voz de la gravedad que se apaga antes de llegar a la estrella compañera. Un campo pesado puede escapar de los límites de los pulsares. El nuestro pasó una prueba más, lo que no significa que exista.", "10.1088/1475-7516/2019/03/013"),
    ("The next steps of the spiral ladder, rungs 2 to 4. Our computer found them; nobody has checked them.",
     "Los siguientes pasos de la escalera espiral, los peldaños 2 a 4. Nuestra computadora los encontró; nadie los ha comprobado.", ""),
    ("How close the collapse comes to the smallest scale in physics before quantum effects take over. Our rough first estimate is about 1.14 Planck times, scaled by the number of kinds of matter.",
     "Qué tan cerca llega el colapso de la escala más chica de la física antes de que manden los efectos cuánticos. Nuestra primera estimación burda es de unos 1.14 tiempos de Planck, ajustados por el número de tipos de materia.", ""),
]


def _dois(refs: str) -> str:
    return " ".join(f'<a class="tp-cite-link" href="https://doi.org/{d}">{d}</a>' for d in refs.split())


def render_record() -> str:
    held = []
    for (k_en, k_es), en, es, doi in HELD:
        held.append(f'          <li>{bi("span", k_en, k_es, "tp-record-kind")} {bi("span", en, es)} {_dois(doi)}</li>')
    rows = []
    for idea, mark, got, doi in FAILED:
        rows.append(f"""            <tr>
              {bi("th", *idea, "", 'scope="row"')}
              <td>{bi("span", "Mark set first", "Límite fijado antes", "tp-record-label", 'aria-hidden="true"')}{bi("span", *mark)}</td>
              <td>{bi("span", "Result", "Resultado", "tp-record-label", 'aria-hidden="true"')}{bi("span", *got)} {_dois(doi)}</td>
            </tr>""")
    opens = [f'          <li>{bi("span", en, es)} {_dois(doi)}</li>' for en, es, doi in OPEN]
    nl = "\n"
    return f"""    <section class="tp-record" id="space-falsification-ledger" aria-labelledby="space-record-heading">
      {bi("h2", "What held, what failed", "Lo que se sostuvo y lo que falló", "tp-record-title", 'id="space-record-heading"')}
      {bi("p", "Before we test an idea we write down the limit that would sink it. Held means our checks did not break it. It does not mean proven.", "Antes de probar una idea escribimos el límite que la hundiría. Se sostuvo significa que nuestras pruebas no la rompieron. No significa que esté demostrada.", "tp-record-dek")}
      <div class="tp-record-filter" role="group" aria-label="Show" data-aria-en="Show" data-aria-es="Mostrar" data-record-filter hidden>
        {bi("button", "Everything", "Todo", "tp-space-pill", 'type="button" data-record-show="all" aria-pressed="true"')}
        {bi("button", "Held", "Se sostuvo", "tp-space-pill", 'type="button" data-record-show="held" aria-pressed="false"')}
        {bi("button", "Failed", "Falló", "tp-space-pill", 'type="button" data-record-show="failed" aria-pressed="false"')}
        {bi("button", "Still open", "Sigue abierto", "tp-space-pill", 'type="button" data-record-show="open" aria-pressed="false"')}
      </div>
      <div class="tp-record-band" data-record-band="held">
        {bi("h3", "Held", "Se sostuvo")}
        <ul class="tp-record-list">
{nl.join(held)}
        </ul>
      </div>
      <div class="tp-record-band" data-record-band="failed">
        {bi("h3", "Failed", "Falló")}
        <div>
        <table class="tp-record-table">
          <thead>
            <tr>
              {bi("th", "Idea", "Idea", "", 'scope="col"')}
              {bi("th", "Mark set first", "Límite fijado antes", "", 'scope="col"')}
              {bi("th", "Result", "Resultado", "", 'scope="col"')}
            </tr>
          </thead>
          <tbody>
{nl.join(rows)}
          </tbody>
        </table>
        {bi("p", "These versions, with these settings, missed the marks. That does not rule out their wider families. Other ideas of ours failed too. One input was read by eye from a published graph, and nobody outside has reviewed the numbers. We have not published these runs yet.", "Estas versiones, con estos ajustes, no pasaron los límites. Eso no descarta a sus familias más amplias. Otras ideas nuestras también fallaron. Un dato se leyó a ojo de una gráfica publicada, y nadie externo ha revisado los números. Aún no publicamos estos cálculos.", "tp-record-note")}
        </div>
      </div>
      <div class="tp-record-band" data-record-band="open">
        {bi("h3", "Still open", "Sigue abierto")}
        <ul class="tp-record-list">
{nl.join(opens)}
        </ul>
      </div>
    </section>"""
