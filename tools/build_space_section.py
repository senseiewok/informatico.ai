#!/usr/bin/env python3
"""Build the Informatico.ai Space & Cosmos section (/space/ and /es-mx/space/).

Curates existing orbital, planetary-atmosphere, Earth-observation, relativistic-clock,
gravitational-wave, sky-window, and deployable-array folios IN PLACE (zero existing URL moves),
and publishes the flagship bilingual Living Monograph:
  /space/radiation-collapse-spiral-ladder/
  /es-mx/space/radiation-collapse-spiral-ladder/
"""
from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_longform_folios as B  # noqa: E402
from folios.seo_copy import BRAND, PILLAR_SEO  # noqa: E402

SPACE_HUB_DATE = "2027-01-01"
MONOGRAPH_SLUG = "radiation-collapse-spiral-ladder"
MONOGRAPH_PATH = f"space/{MONOGRAPH_SLUG}/"
MONOGRAPH_DATE = "2027-01-01"
MONOGRAPH_MODIFIED = "2027-01-01"
# Populate with an 11-character video ID once uploaded to activate click-to-play playback via film-facade.mjs.
SPACE_FILM_YT_ID = ""

MONOGRAPH_SEO = (
    "Radiation Collapse & the √47 Spiral Ladder | Informatico.ai",
    "An interactive guide to the self-similar radiation collapse threshold, the spiral eigenvalue ladder, sonic-horizon regularity and open checks.",
    "El umbral del colapso de radiación y √47 | Informatico.ai",
    "Guía interactiva sobre el umbral de colapso de radiación autosimilar, la escalera espiral, la regularidad en el horizonte sónico y pruebas abiertas.",
)

# Curated in-place Space & Cosmos index (zero moved URLs).
CURATED_ITEMS = [
    {
        "code": "ES.21",
        "path": "essays/satellite-that-never-set/",
        "group": "orbits",
        "plate": "essay21.png",
        "title_en": "The Satellite That Never Set",
        "title_es": "El Satélite Que Nunca Se Ocultaba",
        "line_en": "Orbital geometry, ground tracks, and how choosing altitude keeps a satellite locked above the horizon.",
        "line_es": "Geometría orbital, trazas terrestres y cómo elegir la altura mantiene un satélite sobre el horizonte.",
    },
    {
        "code": "ES.22",
        "path": "essays/air-pressure-rises-as-you-climb/",
        "group": "orbits",
        "plate": "essay22.png",
        "title_en": "The Code Where Air Pressure Rises as You Climb",
        "title_es": "El Código Donde la Presión del Aire Sube al Subir",
        "line_en": "Hydrostatic atmosphere scaling, barometric tests, and catching a sign error before trusting a model.",
        "line_es": "Escalamiento hidrostático atmosférico, pruebas barométricas y cómo detectar un signo invertido.",
    },
    {
        "code": "P.13",
        "path": "physics/p13/",
        "group": "orbits",
        "plate": "p13.jpg",
        "title_en": "Neural storm forecasts, and where they drift",
        "title_es": "Pronósticos neuronales de tormentas y su deriva",
        "line_en": "Earth-observation weather surrogates, spectral blurring in chained rollouts, and energy–enstrophy guards.",
        "line_es": "Sustitutos neuronales para observación terrestre, desenfoque espectral y guardas de energía y enstrofía.",
    },
    {
        "code": "T.02",
        "path": "timegravity/t02/",
        "group": "gravity",
        "plate": "t02.png",
        "title_en": "Everyone Moves at One Rate",
        "title_es": "Todos Avanzamos a un Mismo Ritmo",
        "line_en": "Why GPS satellites adjust atomic clock rates between orbit height and Earth's surface.",
        "line_es": "Por qué los satélites GPS corrigen el ritmo de sus relojes atómicos entre la órbita y la superficie.",
    },
    {
        "code": "T.09",
        "path": "timegravity/t09/",
        "group": "gravity",
        "plate": "t09.png",
        "title_en": "A Horizon Rings Like a Bell",
        "title_es": "Un Horizonte Resuena Como una Campana",
        "line_en": "Black-hole horizon ringdown frequencies and how spacetime vibrations carry mass and spin outward.",
        "line_es": "Frecuencias de oscilación en horizontes de agujeros negros y ondas gravitacionales que revelan masa y giro.",
    },
    {
        "code": "T.12",
        "path": "timegravity/t12/",
        "group": "gravity",
        "plate": "t12.png",
        "title_en": "Two Clocks That Only Meet in Gravity",
        "title_es": "Dos Relojes que Solo se Encuentran en la Gravedad",
        "line_en": "Comparing thermal and gravitational clocks where quantum uncertainty meets spacetime curvature.",
        "line_es": "Comparación entre relojes térmicos y gravitatorios donde la incertidumbre cuántica cruza la curvatura.",
    },
    {
        "code": "T.13",
        "path": "timegravity/t13/",
        "group": "gravity",
        "plate": "t13.png",
        "title_en": "Where Infrared Gravity Meets Gauge Theory",
        "title_es": "Donde la Gravedad Infrarroja Toca las Teorías Gauge",
        "line_en": "Soft-graviton theorems, celestial symmetries, and the long-wavelength memory left behind by passing waves.",
        "line_es": "Teoremas de gravitones suaves, simetrías celestes y la memoria que deja el paso de una onda gravitacional.",
    },
    {
        "code": "A.08",
        "path": "architecture/a08/",
        "group": "hardware",
        "plate": "a08.jpg",
        "title_en": "The sky window where heat escapes to space",
        "title_es": "La ventana por donde el calor escapa al espacio",
        "line_en": "Daytime radiative heat transfer through the transparent 8–13 μm atmospheric window toward deep space.",
        "line_es": "Transferencia radiativa diurna a través de la ventana atmosférica de 8–13 μm hacia el espacio frío.",
    },
    {
        "code": "A.10",
        "path": "architecture/a10/",
        "group": "hardware",
        "plate": "a10.jpg",
        "title_en": "Could one push unfold a facade's solar shading?",
        "title_es": "¿Puede un solo actuador mover toda una pantalla solar?",
        "line_en": "Miura-ori deployable crease kinematics used in both adaptive solar screens and compact spacecraft arrays.",
        "line_es": "Cinemática desplegable Miura-ori usada tanto en celosías solares como en paneles espaciales compactos.",
    },
    {
        "code": "X.04",
        "path": "toolchain/x04/",
        "group": "hardware",
        "plate": "x04.jpg",
        "title_en": "How simple creases turn a sheet into a facade",
        "title_es": "Pliegues que convierten una hoja en una celosía rígida",
        "line_en": "Downloadable Miura-ori 3D GLB/3MF geometry paired with flat laser-cut DXF crease patterns.",
        "line_es": "Geometría Miura-ori descargable en GLB/3MF junto con patrones planos DXF para corte láser.",
    },
]

RUNG_ROWS = [
    ("0", "FRW (flat radiation)", "FRW (radiación plana)", "0.375", "0", "0", "—", "Analytic baseline", "Referencia analítica base"),
    ("1", "Evans–Coleman", "Evans–Coleman", "8.9013232778", "1", "1", "2.810552549", "Published γ ≈ 0.3558; extended digits from unreviewed shooting", "γ ≈ 0.3558 publicado; dígitos extra de disparo sin revisión"),
    ("2", "Rung 2", "Peldaño 2", "102.78426105", "3", "3", "8.45591, 3.46349, 1.66543", "Q₂/Q₁ ≈ 11.5471 (unreviewed)", "Q₂/Q₁ ≈ 11.5471 (sin revisión por pares)"),
    ("3", "Rung 3", "Peldaño 3", "3234.5032892", "5", "5", "43.5154, 15.7974, 7.0133, 3.2179, 1.5134", "Q₃/Q₂ ≈ 31.4689 (unreviewed)", "Q₃/Q₂ ≈ 31.4689 (sin revisión por pares)"),
    ("4", "Rung 4", "Peldaño 4", "124185.72742", "7", "7", "264.575, 92.884, 38.771, 15.951, 6.921, 3.197, 1.501", "Q₄/Q₃ ≈ 38.3941 → 39.0947 (unreviewed)", "Q₄/Q₃ ≈ 38.3941 → 39.0947 (sin revisión por pares)"),
]

SPACE_CITES = [
    (
        "Misner & Zapolsky (1964), Phys. Rev. Lett. 12, 635",
        "Misner y Zapolsky (1964), Phys. Rev. Lett. 12, 635",
        "",
        "singular static radiation sphere compactness 2Gm/r = 3/7.",
        "compacidad 2Gm/r = 3/7 de la esfera estática singular de radiación.",
    ),
    (
        "Ori & Piran (1990), Phys. Rev. D 42, 1068, ",
        "Ori y Piran (1990), Phys. Rev. D 42, 1068, ",
        "10.1103/PhysRevD.42.1068",
        "general relativistic self-similar fluid collapse.",
        "colapso autosimilar de fluidos en relatividad general.",
    ),
    (
        "Evans & Coleman (1994), Phys. Rev. Lett. 72, 1782, ",
        "Evans y Coleman (1994), Phys. Rev. Lett. 72, 1782, ",
        "10.1103/PhysRevLett.72.1782",
        "critical radiation collapse and self-similarity.",
        "colapso crítico de radiación y autosimilitud.",
    ),
    (
        "Koike, Hara & Adachi (1995), Phys. Rev. Lett. 74, 5170, ",
        "Koike, Hara y Adachi (1995), Phys. Rev. Lett. 74, 5170, ",
        "10.1103/PhysRevLett.74.5170",
        "renormalization-group eigenmode picture of critical collapse.",
        "análisis de grupo de renormalización del colapso crítico.",
    ),
    (
        "Goliath, Nilsson & Uggla (1998), Class. Quantum Grav. 15, 2841, ",
        "Goliath, Nilsson y Uggla (1998), Class. Quantum Grav. 15, 2841, ",
        "10.1088/0264-9381/15/9/028",
        "dynamical-systems structure of spherically symmetric self-similar fluids.",
        "estructura de sistemas dinámicos en fluidos autosimilares esféricos.",
    ),
    (
        "Gundlach (2002), Phys. Rev. D 65, 084021, ",
        "Gundlach (2002), Phys. Rev. D 65, 084021, ",
        "10.1103/PhysRevD.65.084021",
        "nonspherical perturbations and angular-momentum decay on the critical fluid solution.",
        "perturbaciones no esféricas y decaimiento de momento angular en la solución crítica.",
    ),
    (
        "Clark & Pimentel (Dec 2026 preprint, not peer-reviewed), ",
        "Clark y Pimentel (preprint dic. 2026, sin revisión por pares), ",
        "arXiv:2612.11898",
        "A Guide to the Critical Collapse of a Perfect Fluid (p = wρ across spacetime dimensions D, numerical shooting for 4 ≤ D ≤ 6).",
        "guía del colapso crítico de un fluido perfecto (p = wρ en dimensión D, disparo numérico para 4 ≤ D ≤ 6).",
    ),
]

SPACE_SOURCES_EN = [f"{a}{ref + ' — ' if ref else ' — '}{d}" for a, _ae, ref, d, _de in SPACE_CITES]
SPACE_SOURCES_ES = [f"{ae}{ref + ' — ' if ref else ' — '}{de}" for _a, ae, ref, _d, de in SPACE_CITES]

SPACE_FOLIOS = [
    {
        "folio_id": "S.01",
        "slug": MONOGRAPH_SLUG,
        "title": "The Radiation Collapse Threshold and the √47 Spiral Ladder",
        "title_es": "El umbral del colapso de radiación y la escalera espiral de √47",
        "primary_doi": "10.1103/PhysRevLett.72.1782",
        "sources": SPACE_SOURCES_EN,
        "sources_es": SPACE_SOURCES_ES,
        "search_words": "space cosmos radiation collapse evans coleman spiral sqrt47 sonic horizon black hole espacio colapso radiacion espiral",
    }
]


def _bi(tag: str, en: str, es: str, cls: str = "", extra: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    x = f" {extra.strip()}" if extra.strip() else ""
    return f'<{tag}{c}{x} data-en="{B.esc(en)}" data-es="{B.esc(es)}">{B.esc(en)}</{tag}>'


def _plate_url(rel_res: str, filename: str) -> str:
    stem = filename.rsplit(".", 1)[0]
    p = ROOT / "src" / "plates" / filename
    sha8 = hashlib.sha256(p.read_bytes()).hexdigest()[:8] if p.is_file() else "00000000"
    if filename.endswith(".jpg"):
        return B.plate_src(f"{rel_res}/plates/", stem)
    return f"{rel_res}/plates/{filename}?v={sha8}"


def _spiral_points(cx: float, cy: float, r0: float, decay: float, omega: float, tmax: float, steps: int = 180) -> str:
    pts = []
    for i in range(steps + 1):
        t = (i / steps) * tmax
        rad = r0 * math.exp(-decay * t)
        x = cx + rad * math.cos(omega * t)
        y = cy - rad * math.sin(omega * t)
        pts.append(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}")
    return " ".join(pts)


def render_hero_spiral_svg(lang: str = "en") -> str:
    """Pure deterministic inline SVG showing the static core spiral, sonic horizon y = 3, and rungs."""
    es = lang == "es"
    d_spiral = _spiral_points(195, 165, 122, 0.24, 1.7139, 13.5, 220)
    aria_en = "Schematic illustration of the static radiation core spiral, the y = 3 sonic horizon, and the rung ladder."
    aria_es = "Diagrama esquemático de la espiral del núcleo estático de radiación, el horizonte sónico y = 3 y la escalera de peldaños."
    aria = aria_es if es else aria_en
    lbl_core_en, lbl_core_es = "Static core: 2Gm/r = 3/7", "Núcleo estático: 2Gm/r = 3/7"
    lbl_sonic_en, lbl_sonic_es = "Sonic horizon y = 3", "Horizonte sónico y = 3"
    lbl_ratio_en, lbl_ratio_es = "Density limit: exp(8π/√47) ≈ 39.0947", "Límite de densidad: exp(8π/√47) ≈ 39.0947"
    return f"""      <svg class="tp-space-plate-svg" viewBox="0 0 760 320" role="img" aria-label="{B.esc(aria)}" data-aria-en="{B.esc(aria_en)}" data-aria-es="{B.esc(aria_es)}">
        <rect x="0" y="0" width="760" height="320" class="tp-space-svg-bg"/>
        <rect x="18" y="18" width="356" height="284" class="tp-space-svg-panel"/>
        <line x1="40" y1="165" x2="352" y2="165" class="tp-space-svg-axis"/>
        <line x1="195" y1="42" x2="195" y2="288" class="tp-space-svg-axis"/>
        <path d="{d_spiral}" class="tp-space-svg-curve"/>
        <circle cx="195" cy="165" r="5" class="tp-space-svg-accent-dot"/>
        <circle cx="195" cy="43" r="4" class="tp-space-svg-dot"/>
        <circle cx="195" cy="241" r="4" class="tp-space-svg-dot"/>
        <circle cx="195" cy="117" r="4" class="tp-space-svg-dot"/>
        <text x="34" y="42" class="tp-space-svg-kicker" data-en="{B.esc(lbl_core_en)}" data-es="{B.esc(lbl_core_es)}">{B.esc(lbl_core_en)}</text>
        <text x="34" y="286" class="tp-space-svg-mono">λ = (−3 ± i√47) / 4</text>

        <rect x="392" y="18" width="350" height="284" class="tp-space-svg-panel"/>
        <line x1="424" y1="256" x2="718" y2="256" class="tp-space-svg-axis"/>
        <line x1="424" y1="54" x2="424" y2="256" class="tp-space-svg-axis"/>
        <line x1="424" y1="84" x2="718" y2="84" class="tp-space-svg-limit"/>
        <rect x="454" y="160" width="46" height="96" class="tp-space-svg-bar-muted"/>
        <rect x="522" y="114" width="46" height="142" class="tp-space-svg-bar-mid"/>
        <rect x="590" y="90" width="46" height="166" class="tp-space-svg-bar"/>
        <rect x="658" y="84" width="46" height="172" class="tp-space-svg-limit-bar"/>
        <text x="477" y="152" text-anchor="middle" class="tp-space-svg-mono-sm">11.55</text>
        <text x="545" y="106" text-anchor="middle" class="tp-space-svg-mono-sm">31.47</text>
        <text x="613" y="82" text-anchor="middle" class="tp-space-svg-mono-sm">38.39</text>
        <text x="681" y="76" text-anchor="middle" class="tp-space-svg-mono-sm">39.09</text>
        <text x="477" y="274" text-anchor="middle" class="tp-space-svg-mono-sm">Q₂/Q₁</text>
        <text x="545" y="274" text-anchor="middle" class="tp-space-svg-mono-sm">Q₃/Q₂</text>
        <text x="613" y="274" text-anchor="middle" class="tp-space-svg-mono-sm">Q₄/Q₃</text>
        <text x="681" y="274" text-anchor="middle" class="tp-space-svg-mono-sm" data-en="limit" data-es="límite">limit</text>
        <text x="408" y="42" class="tp-space-svg-kicker" data-en="{B.esc(lbl_sonic_en)}" data-es="{B.esc(lbl_sonic_es)}">{B.esc(lbl_sonic_en)}</text>
        <text x="408" y="294" class="tp-space-svg-mono" data-en="{B.esc(lbl_ratio_en)}" data-es="{B.esc(lbl_ratio_es)}">{B.esc(lbl_ratio_en)}</text>
      </svg>"""


def render_space_film_poster_svg(lang: str = "en") -> str:
    """Deterministic inline SVG cosmic scale poster (7 nested physical scales)."""
    es = lang == "es"
    aria_en = "Cosmic scale poster preview spanning seven nested scales from 67 million sky positions to the Planck horizon."
    aria_es = "Póster de escala cósmica que recorre siete escalas anidadas desde 67 millones de posiciones celestes hasta el horizonte de Planck."
    aria = aria_es if es else aria_en
    spiral_d = _spiral_points(522, 178, 58, 0.24, 1.7139, 10.5, 110)
    scales = [
        (56, "67M", "sky", "cielo"),
        (140, "1,309", "SNe Ia", "SNe Ia"),
        (224, "300k", "halo", "halo"),
        (308, "quarks", "NS core", "núcleo EN"),
        (392, "knot", "Skyrmion", "Skyrmion"),
        (476, "√47", "spiral", "espiral"),
        (564, "1.14 tP", "trace", "traza"),
    ]
    nodes = []
    for idx, (cx, top_lbl, en_sub, es_sub) in enumerate(scales):
        r = 38 - idx * 4
        nodes.append(
            f'        <circle cx="{cx}" cy="178" r="{r}" class="tp-space-film-ring tp-space-film-ring-{idx}"/>'
        )
        nodes.append(
            f'        <circle cx="{cx}" cy="178" r="{max(3, 12 - idx * 1.5):.1f}" class="tp-space-film-core tp-space-film-core-{idx % 3}"/>'
        )
        nodes.append(
            f'        <text x="{cx}" y="{112 + (idx % 2) * 16}" text-anchor="middle" class="tp-space-film-val">{B.esc(top_lbl)}</text>'
        )
        nodes.append(
            f'        <text x="{cx}" y="{258 - (idx % 2) * 14}" text-anchor="middle" class="tp-space-film-lbl" data-en="{B.esc(en_sub)}" data-es="{B.esc(es_sub)}">{B.esc(en_sub)}</text>'
        )
    kicker_en, kicker_es = "FRONTIER FILM · SEVEN SCALES", "DOCUMENTAL DE FRONTERA · SIETE ESCALAS"
    title_en, title_es = "From the Sky Down to the Core", "Del Cielo Profundo al Núcleo"
    sub_en = "Coming soon · Zero requests before play"
    sub_es = "Próximamente · Cero peticiones previas"
    return f"""        <svg class="tp-space-film-svg" viewBox="0 0 640 360" role="img" aria-label="{B.esc(aria)}" data-aria-en="{B.esc(aria_en)}" data-aria-es="{B.esc(aria_es)}">
          <rect x="0" y="0" width="640" height="360" class="tp-space-film-bg"/>
          <line x1="28" y1="178" x2="612" y2="178" class="tp-space-film-axis"/>
          <line x1="28" y1="68" x2="612" y2="68" class="tp-space-film-rule"/>
          <line x1="28" y1="294" x2="612" y2="294" class="tp-space-film-rule"/>
          <path d="{spiral_d}" class="tp-space-film-spiral"/>
{chr(10).join(nodes)}
          <text x="28" y="48" class="tp-space-film-kicker" data-en="{B.esc(kicker_en)}" data-es="{B.esc(kicker_es)}">{B.esc(kicker_en)}</text>
          <text x="28" y="328" class="tp-space-film-caption" data-en="{B.esc(title_en)}" data-es="{B.esc(title_es)}">{B.esc(title_en)}</text>
          <text x="612" y="328" text-anchor="end" class="tp-space-film-meta" data-en="{B.esc(sub_en)}" data-es="{B.esc(sub_es)}">{B.esc(sub_en)}</text>
        </svg>"""


def render_space_film_card(lang: str = "en") -> str:
    """Dormant zero-tracking click-to-play film premiere showcase card."""
    yt_id = SPACE_FILM_YT_ID.strip()
    if yt_id and not B.YOUTUBE_ID_RE.fullmatch(yt_id):
        raise ValueError(f"SPACE_FILM_YT_ID must be empty or 11 characters, got {yt_id!r}")
    frame_en = "From the Sky Down to the Core: seven scales in one frontier film"
    frame_es = "Del Cielo Profundo al Núcleo: siete escalas en un documental de frontera"
    play_en = "Play frontier film preview"
    play_es = "Reproducir adelanto del documental"
    priv_en = "Nothing from the video host loads until you press play."
    priv_es = "No se carga nada del servidor de video hasta que oprimas reproducir."
    note_en = "In production now: real Pantheon+ supernovae, 300k-particle dwarf-halo recoil simulations, quark-cloud cores, a Skyrmion knot, the √47 radiation-collapse spiral, and the Planck trace horizon."
    note_es = "En producción ahora: supernovas reales Pantheon+, simulaciones de halo enano con 300 mil partículas, núcleos de materia de quarks, un nudo Skyrmion, la espiral √47 de colapso de radiación y el horizonte de traza de Planck."
    return f"""    <section class="tp-space-film" aria-labelledby="space-film-heading">
      <div class="tp-space-film-copy">
        <p class="tp-latest-meta"><span class="tp-latest-section" data-en="Frontier Film in Production · Coming Soon" data-es="Documental de Frontera en Producción · Próximamente">Frontier Film in Production · Coming Soon</span></p>
        {_bi("h2", "Seven Scales, One Continuous Cut", "Siete Escalas, Un Solo Plano Continuo", "tp-space-film-heading", 'id="space-film-heading"')}
        {_bi("p", note_en, note_es, "tp-space-film-dek")}
        <p class="tp-space-film-status" data-en="Dormant privacy-enhanced player slot — zero tracking requests before playback." data-es="Reproductor latente de privacidad mejorada — cero rastreo antes de reproducir.">Dormant privacy-enhanced player slot — zero tracking requests before playback.</p>
      </div>
      <figure class="tp-space-film-figure">
        <div class="tp-film-facade" data-yt="{B.esc(yt_id)}" data-title-en="{B.esc(frame_en)}" data-title-es="{B.esc(frame_es)}">
{render_space_film_poster_svg(lang)}
          <button type="button" class="tp-film-play" aria-describedby="film-privacy-space-cosmos" hidden>
            <span class="tp-film-play-glyph" aria-hidden="true"></span>
            <span class="tp-sr-only" data-en="{B.esc(play_en)}" data-es="{B.esc(play_es)}">{B.esc(play_en)}</span>
          </button>
        </div>
        <figcaption class="tp-space-film-figcap">
          <span class="tp-film-privacy" id="film-privacy-space-cosmos" data-en="{B.esc(priv_en)}" data-es="{B.esc(priv_es)}" hidden>{B.esc(priv_en)}</span>
        </figcaption>
      </figure>
    </section>"""


def render_space_hub(catalog: dict, lang: str = "en") -> str:
    rel = ".."
    es = lang == "es"
    t_en, d_en, t_es, d_es = PILLAR_SEO["space"]
    seo_t, seo_d = (t_es, d_es) if es else (t_en, d_en)
    name = B.PILLAR_NAV_LABELS["space"][es]
    canon = B.page_url("space/", lang)
    image = "https://informatico.ai/plates/p13.jpg"
    ld = B._ld("CollectionPage", name, seo_d, canon, lang, image=image, crumbs=[(B.BRAND, B.page_url("", lang)), (name, canon)])
    head = B.render_head(seo_t, seo_d, "space/", "website", image, rel, rel, ld, lang)

    def render_group(group_key: str, heading_en: str, heading_es: str) -> str:
        cards = []
        for item in CURATED_ITEMS:
            if item["group"] != group_key:
                continue
            src = _plate_url(rel, item["plate"])
            cards.append(
                f"""          <li class="tp-space-card">
            <img class="tp-space-card-img tp-rack-thumb" src="{src}" alt="" width="640" height="360" loading="lazy" decoding="async">
            <p class="tp-latest-meta"><span class="tp-latest-section">{B.esc(item["code"])}</span></p>
            <h3 class="tp-space-card-head"><a class="tp-space-card-title" href="{B._href(rel, item['path'])}" data-en="{B.esc(item['title_en'])}" data-es="{B.esc(item['title_es'])}">{B.esc(item['title_en'])}</a></h3>
            <p class="tp-latest-line" data-en="{B.esc(item['line_en'])}" data-es="{B.esc(item['line_es'])}">{B.esc(item['line_en'])}</p>
          </li>"""
            )
        return f"""      <section class="tp-space-group" aria-labelledby="space-{group_key}">
        {_bi("h2", heading_en, heading_es, "tp-this-week-label", f'id="space-{group_key}"')}
        <ul class="tp-space-grid">
{chr(10).join(cards)}
        </ul>
      </section>"""

    page = f"""{head}
<body class="tp-body tp-page-hub tp-page-space">
{B.render_masthead(rel, "space", lang)}
{B.render_contents_dialog(rel, catalog, active_pillar="space")}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="Breadcrumb" data-aria-en="Breadcrumb" data-aria-es="Ruta de navegación">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../">Informatico.ai</a></li>
        <li class="tp-crumb-item" aria-current="page"><span data-en="Space &amp; Cosmos" data-es="Espacio y Cosmos">Space &amp; Cosmos</span></li>
      </ol>
    </nav>
    <section class="tp-pillar-hero" aria-labelledby="space-heading">
      {_bi("h1", "Space & Cosmos", "Espacio y Cosmos", "tp-h1", 'id="space-heading"')}
      {_bi("p", "Gravity, orbits, atmospheres, and the hardware built to face the sky. Existing essays keep their permanent addresses; new cosmic monographs open right here.", "Gravedad, órbitas, atmósferas y el hardware diseñado para mirar al cielo. Los ensayos previos conservan sus direcciones permanentes; las nuevas monografías cósmicas nacen aquí.", "tp-standfirst")}
    </section>

    <section class="tp-space-flagship" aria-labelledby="space-flagship-heading">
      <div class="tp-space-flagship-copy">
        <p class="tp-latest-meta"><span class="tp-latest-section" data-en="S.01 · Flagship Monograph" data-es="S.01 · Monografía Insignia">S.01 · Flagship Monograph</span></p>
        <h2 id="space-flagship-heading" class="tp-space-flagship-title"><a href="{MONOGRAPH_SLUG}/" data-en="The Radiation Collapse Threshold and the √47 Spiral Ladder" data-es="El umbral del colapso de radiación y la escalera espiral de √47">The Radiation Collapse Threshold and the √47 Spiral Ladder</a></h2>
        {_bi("p", "When a cloud of pure light teeters between bouncing back out and collapsing into a black hole, its center winds along a logarithmic spiral governed by √47. Explore the stiffness curve, rungs 0–4, and the sonic-horizon pole in a live 2D SVG and 3D WebGL2 observatory.", "Cuando una nube de radiación oscila entre dispersarse o colapsar en un agujero negro, su centro gira por una espiral logarítmica regida por √47. Explora la curva de rigidez, los peldaños 0–4 y el polo del horizonte sónico en un observatorio vivo SVG 2D y WebGL2 3D.", "tp-space-flagship-dek")}
        <p class="tp-space-flagship-cta"><a class="tp-cta tp-cta-primary" href="{MONOGRAPH_SLUG}/" data-en="Read monograph &amp; open live lab →" data-es="Leer monografía y abrir laboratorio vivo →">Read monograph &amp; open live lab →</a></p>
      </div>
      <div class="tp-space-flagship-art" data-space-hero-stage data-space-view="2d">
        <div class="tp-space-stage-bar" role="toolbar" aria-label="Space observatory controls" data-aria-en="Space observatory controls" data-aria-es="Controles del observatorio espacial">
          <div class="tp-space-stage-group" role="group" aria-label="Scene selector" data-aria-en="Scene selector" data-aria-es="Selector de escena">
            <button type="button" class="tp-space-pill" data-space-scene="0" aria-pressed="true" data-en="√47 Collapse Spiral" data-es="Espiral √47">√47 Collapse Spiral</button>
            <button type="button" class="tp-space-pill" data-space-scene="1" aria-pressed="false" data-en="Dwarf-Halo Recoil" data-es="Retroceso de Halo">Dwarf-Halo Recoil</button>
            <button type="button" class="tp-space-pill" data-space-scene="2" aria-pressed="false" data-en="Supernova Sky &amp; CMB" data-es="Supernovas y CMB">Supernova Sky &amp; CMB</button>
          </div>
          <div class="tp-space-stage-group" role="group" aria-label="View mode" data-aria-en="View mode" data-aria-es="Modo de vista">
            <button type="button" class="tp-space-pill" data-space-view="3d" aria-pressed="false" data-en="3D View" data-es="Vista 3D">3D View</button>
            <button type="button" class="tp-space-pill" data-space-view="2d" aria-pressed="true" data-en="2D Diagram" data-es="Diagrama 2D">2D Diagram</button>
            <button type="button" class="tp-space-pill" data-space-pause aria-pressed="false" data-en="Pause" data-es="Pausar">Pause</button>
            <button type="button" class="tp-space-pill" data-space-reset data-en="Reset" data-es="Reiniciar">Reset</button>
          </div>
        </div>
        <div class="tp-space-stage-stack">
{render_hero_spiral_svg(lang)}
          <div class="tp-space-gl-wrap" tabindex="0" role="region" aria-label="Interactive 3D space observatory. Drag or use arrow keys to orbit, plus or minus to zoom, R to reset, Space to pause." data-aria-en="Interactive 3D space observatory. Drag or use arrow keys to orbit, plus or minus to zoom, R to reset, Space to pause." data-aria-es="Observatorio espacial 3D interactivo. Arrastra o usa flechas para orbitar, más o menos para acercar, R para reiniciar, Espacio para pausar." hidden>
            <canvas class="tp-space-gl-canvas" width="760" height="400"></canvas>
          </div>
        </div>
        <p class="tp-space-stage-caption" role="status" aria-live="polite" data-en="Deterministic 2D SVG diagram: static core spiral 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) and Q_n ratios approaching exp(8π/√47) ≈ 39.0947 (Rungs 2–4 unreviewed)." data-es="Diagrama SVG 2D determinista: espiral del núcleo estático 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) y razones Q_n hacia exp(8π/√47) ≈ 39.0947 (peldaños 2–4 sin revisión).">Deterministic 2D SVG diagram: static core spiral 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) and Q_n ratios approaching exp(8π/√47) ≈ 39.0947 (Rungs 2–4 unreviewed).</p>
      </div>
    </section>

{render_space_film_card(lang)}

{render_group("orbits", "Orbits, Atmospheres & Earth Observation", "Órbitas, Atmósferas y Observación Terrestre")}
{render_group("gravity", "Relativistic Clocks & Horizons", "Relojes Relativistas y Horizontes")}
{render_group("hardware", "Sky Windows & Deployable Arrays", "Ventanas al Cielo y Estructuras Desplegables")}

{B.render_site_footer(rel)}
  </main>
  <script type="module" src="{rel}/modules/main.mjs"></script>
</body>
</html>
"""
    return B.picturize_plates(page)


def render_monograph(catalog: dict, lang: str = "en") -> str:
    rel = "../.."
    es = lang == "es"
    t_en, d_en, t_es, d_es = MONOGRAPH_SEO
    seo_t, seo_d = (t_es, d_es) if es else (t_en, d_en)
    canon = B.page_url(MONOGRAPH_PATH, lang)
    space_name = B.PILLAR_NAV_LABELS["space"][es]
    headline = "El umbral del colapso de radiación y la escalera espiral de √47" if es else "The Radiation Collapse Threshold and the √47 Spiral Ladder"
    image = "https://informatico.ai/plates/t09.png"
    ld = B._ld(
        "ScholarlyArticle",
        headline,
        seo_d,
        canon,
        lang,
        image=image,
        date_published=MONOGRAPH_DATE,
        date_modified=MONOGRAPH_MODIFIED,
        crumbs=[(B.BRAND, B.page_url("", lang)), (space_name, B.page_url("space/", lang)), (headline, canon)],
    )
    head = B.render_head(seo_t, seo_d, MONOGRAPH_PATH, "article", image, rel, rel, ld, lang)

    rung_trs = []
    for n_s, name_en, name_es, q_val, zeros, modes_n, modes_str, note_en, note_es in RUNG_ROWS:
        rung_trs.append(
            f"""              <tr>
                <td><strong>{B.esc(n_s)}</strong></td>
                <td data-en="{B.esc(name_en)}" data-es="{B.esc(name_es)}">{B.esc(name_en)}</td>
                <td><code>{B.esc(q_val)}</code></td>
                <td>{B.esc(zeros)}</td>
                <td>{B.esc(modes_n)}</td>
                <td><code>{B.esc(modes_str)}</code></td>
                <td data-en="{B.esc(note_en)}" data-es="{B.esc(note_es)}">{B.esc(note_en)}</td>
              </tr>"""
        )

    cite_lis = []
    for auth_en, auth_es, ref, desc_en, desc_es in SPACE_CITES:
        ref_html = B.linkify_citations(B.esc(ref)) if ref else ""
        lead_html = f'<span data-en="{B.esc(auth_en)}" data-es="{B.esc(auth_es)}">{B.esc(auth_en)}</span>'
        tail_html = f' — <span data-en="{B.esc(desc_en)}" data-es="{B.esc(desc_es)}">{B.esc(desc_en)}</span>'
        cite_lis.append(f"          <li>{lead_html}{ref_html}{tail_html}</li>")
    cites_html = "\n".join(cite_lis)

    page = f"""{head}
<body class="tp-body tp-page-folio tp-page-space">
{B.render_masthead(rel, "space", lang)}
{B.render_contents_dialog(rel, catalog, active_slug=MONOGRAPH_SLUG, active_pillar="space")}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="Breadcrumb" data-aria-en="Breadcrumb" data-aria-es="Ruta de navegación">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../../">Informatico.ai</a></li>
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../" data-en="Space &amp; Cosmos" data-es="Espacio y Cosmos">Space &amp; Cosmos</a></li>
        <li class="tp-crumb-item" aria-current="page">S.01</li>
      </ol>
    </nav>

    <article class="tp-layout">
      <div class="tp-main">
        <section class="tp-hero">
          <p class="tp-kicker" data-en="S.01 · Space &amp; Cosmos · Living Monograph" data-es="S.01 · Espacio y Cosmos · Monografía Viva">S.01 · Space &amp; Cosmos · Living Monograph</p>
          <h1 class="tp-h1" data-en="The Radiation Collapse Threshold and the √47 Spiral Ladder" data-es="El umbral del colapso de radiación y la escalera espiral de √47">The Radiation Collapse Threshold and the √47 Spiral Ladder</h1>
          <p class="tp-standfirst" data-en="Between dispersing into empty space and snapping into a black hole sits a knife-edge family of self-similar radiation spheres wound around a √47 logarithmic spiral." data-es="Entre dispersarse hacia el vacío y cerrarse en un agujero negro vive una familia crítica de esferas de radiación autosimilares enrolladas alrededor de una espiral logarítmica de √47.">Between dispersing into empty space and snapping into a black hole sits a knife-edge family of self-similar radiation spheres wound around a √47 logarithmic spiral.</p>

          <aside class="tp-space-epistemic-banner" aria-label="Epistemic status" data-aria-en="Epistemic status" data-aria-es="Estado epistémico">
            <strong data-en="Epistemic status — read first:" data-es="Estado epistémico — leer primero:">Epistemic status — read first:</strong>
            <span data-en="The classical radiation collapse threshold, static sphere, renormalization-group picture, and spin decay come from established literature (Misner–Zapolsky 1964, Ori–Piran 1990, Evans–Coleman 1994, Koike–Hara–Adachi 1995, Goliath–Nilsson–Uggla 1998, Gundlach 2002) and the cited Clark &amp; Pimentel Dec 2026 preprint (arXiv:2612.11898, not peer-reviewed). Extended-digit Rung 1 shooting values and Rung 2–4 estimates are UNVERIFIED computer-assisted calculations not yet peer-reviewed by a human specialist — NOT A PUBLISHED PROOF." data-es="El umbral clásico del colapso de radiación, la esfera estática, el enfoque de grupo de renormalización y el decaimiento del giro provienen de literatura establecida y del preprint de Clark y Pimentel (dic. 2026, arXiv:2612.11898, sin revisión por pares). Los dígitos extendidos del peldaño 1 y las estimaciones de los peldaños 2–4 son cálculos asistidos por computadora SIN VERIFICAR por un especialista humano y no constituyen una demostración publicada.">The classical radiation collapse threshold, static sphere, renormalization-group picture, and spin decay come from established literature (Misner–Zapolsky 1964, Ori–Piran 1990, Evans–Coleman 1994, Koike–Hara–Adachi 1995, Goliath–Nilsson–Uggla 1998, Gundlach 2002) and the cited Clark &amp; Pimentel Dec 2026 preprint (arXiv:2612.11898, not peer-reviewed). Extended-digit Rung 1 shooting values and Rung 2–4 estimates are UNVERIFIED computer-assisted calculations not yet peer-reviewed by a human specialist — NOT A PUBLISHED PROOF.</span>
          </aside>
        </section>

        <section class="tp-prose" aria-labelledby="pace1-heading">
          <h2 id="pace1-heading" data-en="I · The knife edge between bounce and black hole" data-es="I · El filo entre el rebote y el agujero negro">I · The knife edge between bounce and black hole</h2>
          <p class="tp-dropcap" data-en="In the early nineteen-nineties, Charles Evans and Jason Coleman sat in front of a computer simulation of pure light pressing inward under its own weight. If the burst started slightly too weak, every wave bounced off the middle and raced back out to infinity. If the burst started slightly too strong, gravity won and a dark horizon snapped shut around the core. Tuning the dial between those two fates revealed something startling. Right at the dividing line, the wave stopped behaving like a single flash and paused as a self-repeating pattern that looked identical at smaller and smaller scales." data-es="A inicios de los años noventa, Charles Evans y Jason Coleman observaron frente a una computadora una simulación de luz pura comprimiéndose bajo su propio peso. Si el pulso arrancaba un poco débil, cada onda rebotaba en el centro y escapaba al infinito. Si arrancaba un poco más fuerte, la gravedad ganaba y un horizonte oscuro se cerraba alrededor del núcleo. Ajustar el dial entre ambos destinos reveló una sorpresa. Justo en la frontera, la onda dejaba de comportarse como un destello único y quedaba suspendida en un patrón que se repetía idéntico a escalas cada vez más pequeñas.">In the early nineteen-nineties, Charles Evans and Jason Coleman sat in front of a computer simulation of pure light pressing inward under its own weight. If the burst started slightly too weak, every wave bounced off the middle and raced back out to infinity. If the burst started slightly too strong, gravity won and a dark horizon snapped shut around the core. Tuning the dial between those two fates revealed something startling. Right at the dividing line, the wave stopped behaving like a single flash and paused as a self-repeating pattern that looked identical at smaller and smaller scales.</p>

          <div class="tp-plain-bridge-box">
            <span class="tp-kicker" data-en="In plain words" data-es="En palabras sencillas">In plain words</span>
            <p data-en="Gravity pulls a glowing cloud inward while pressure pushes back out. When those two forces balance on a moving knife edge, the cloud neither explodes nor collapses right away. Instead, its shape turns into a family of nested solutions stacked like rungs on a ladder. Each new rung squeezes the center harder and adds two more ways a tiny nudge can push it off balance. The first rung sets how tiny black holes grow when you nudge the burst just past threshold. The upper rungs climb toward an older static star solution whose center winds inward along a fixed spiral. A single number controls how tightly that spiral turns: the square root of forty-seven. Every time you walk one half-turn deeper into the core, the central density climbs by nearly fortyfold." data-es="La gravedad atrae una nube luminosa hacia adentro mientras la presión empuja hacia afuera. Cuando ambas fuerzas se equilibran sobre un filo móvil, la nube ni explota ni colapsa de inmediato. Su forma pasa a ser una familia de soluciones apiladas como peldaños de una escalera. Cada peldaño comprime más el centro y añade dos formas nuevas en que un empujón mínimo rompe el equilibrio. El primer peldaño fija cómo crecen los agujeros negros pequeños al cruzar apenas el umbral. Los peldaños superiores se acercan a una estrella estática clásica cuyo centro gira en una espiral fija. Un solo número dicta qué tan rápido se cierra esa espiral: la raíz cuadrada de cuarenta y siete. Cada media vuelta más profunda multiplica la densidad central casi por cuarenta.">Gravity pulls a glowing cloud inward while pressure pushes back out. When those two forces balance on a moving knife edge, the cloud neither explodes nor collapses right away. Instead, its shape turns into a family of nested solutions stacked like rungs on a ladder. Each new rung squeezes the center harder and adds two more ways a tiny nudge can push it off balance. The first rung sets how tiny black holes grow when you nudge the burst just past threshold. The upper rungs climb toward an older static star solution whose center winds inward along a fixed spiral. A single number controls how tightly that spiral turns: the square root of forty-seven. Every time you walk one half-turn deeper into the core, the central density climbs by nearly fortyfold.</p>
          </div>

          <div class="tp-analogy-box">
            <span class="tp-kicker" data-en="Tactile analogy" data-es="Analogía cotidiana">Tactile analogy</span>
            <p data-en="Picture walking down a spiral staircase inside a lighthouse where every half-turn shrinks the hallway by the exact same percentage. Each time you face the opposite wall, the view matches the floor above, only zoomed in. The ladder of radiation collapse works like extra landings placed along that stairwell before the center disappears. Where the analogy stops: a real staircase has fixed stone steps and holds still, whereas these solutions are evolving spacetime geometries whose balance is unstable — any tiny push sends the fluid either flying apart or falling inside a horizon." data-es="Imagina bajar una escalera de caracol dentro de un faro donde cada media vuelta reduce el pasillo en exactamente el mismo porcentaje. Cada vez que miras la pared opuesta, la vista coincide con el piso superior, solo que ampliada. La escalera del colapso de radiación funciona como descansos adicionales colocados antes de que el centro desaparezca. Dónde termina la analogía: una escalera real tiene escalones fijos e inmóviles, mientras que estas soluciones son geometrías dinámicas del espaciotiempo cuyo equilibrio es inestable: cualquier empujón mínimo dispersa el fluido o forma un horizonte.">Picture walking down a spiral staircase inside a lighthouse where every half-turn shrinks the hallway by the exact same percentage. Each time you face the opposite wall, the view matches the floor above, only zoomed in. The ladder of radiation collapse works like extra landings placed along that stairwell before the center disappears. Where the analogy stops: a real staircase has fixed stone steps and holds still, whereas these solutions are evolving spacetime geometries whose balance is unstable — any tiny push sends the fluid either flying apart or falling inside a horizon.</p>
          </div>

          <figure class="tp-distill-figure">
{render_hero_spiral_svg(lang)}
            <figcaption data-en="Plate S.01-D · Static radiation core spiral (left) with eigenvalues (−3 ± i√47)/4 and ratio of consecutive reported central-density parameters Q_n approaching exp(8π/√47) ≈ 39.0947 (right). Note: Rung 2–4 ratios are unreviewed computer-assisted values." data-es="Lámina S.01-D · Espiral del núcleo estático de radiación (izquierda) con eigenvalores (−3 ± i√47)/4 y razón entre parámetros de densidad central Q_n acercándose a exp(8π/√47) ≈ 39.0947 (derecha). Nota: las razones de los peldaños 2–4 son valores asistidos por computadora sin revisión por pares.">Plate S.01-D · Static radiation core spiral (left) with eigenvalues (−3 ± i√47)/4 and ratio of consecutive reported central-density parameters Q_n approaching exp(8π/√47) ≈ 39.0947 (right). Note: Rung 2–4 ratios are unreviewed computer-assisted values.</figcaption>
          </figure>
        </section>

        <section class="tp-playground" data-playground-slug="{MONOGRAPH_SLUG}" data-playground-pillar="space" data-playground-mode="svg" aria-labelledby="space-pg-heading">
          <div class="tp-pg-head">
            <span class="tp-kicker" data-en="II · Interactive SVG Observatory" data-es="II · Observatorio SVG Interactivo">II · Interactive SVG Observatory</span>
            <h2 id="space-pg-heading" class="tp-h2" data-en="Explore stiffness k, rungs 0–4, and the sonic horizon" data-es="Explora la rigidez k, los peldaños 0–4 y el horizonte sónico">Explore stiffness k, rungs 0–4, and the sonic horizon</h2>
          </div>
          <div class="tp-pg-frame">
            <div class="tp-pg-svg-host"></div>
          </div>
          <div class="tp-pg-bar" role="toolbar" aria-label="Interactive controls" data-aria-en="Interactive controls" data-aria-es="Controles interactivos"></div>
          <p class="tp-pg-insight" role="status" aria-live="polite" aria-atomic="true"></p>
          <p class="tp-space-pg-note" data-en="3D Metric &amp; Sonic Cone view renders the conformal gravitational funnel (2Gm/(rc^2) → 3/7), photon sphere ring, tilting acoustic sonic cone (tan α = √k), and Rung 1–4 velocity-zero shells directly in WebGL2; glow colors are schematic." data-es="La vista Métrica 3D y Cono Sónico dibuja en WebGL2 el embudo gravitacional conforme (2Gm/(rc^2) → 3/7), el anillo de fotones, el cono sónico (tan α = √k) y las capas de cero velocidad de los peldaños 1–4; los colores de brillo son esquemáticos.">3D Metric &amp; Sonic Cone view renders the conformal gravitational funnel (2Gm/(rc^2) → 3/7), photon sphere ring, tilting acoustic sonic cone (tan α = √k), and Rung 1–4 velocity-zero shells directly in WebGL2; glow colors are schematic.</p>
        </section>

        <section class="tp-prose" aria-labelledby="derivation-heading">
          <h2 id="derivation-heading" data-en="III · The √47 core and the sonic-horizon equation" data-es="III · El núcleo de √47 y la ecuación del horizonte sónico">III · The √47 core and the sonic-horizon equation</h2>
          <p data-en="A radiation fluid obeys the stiff equation of state p = ρ/3, which generalizes to p = kρ across barotropic fluids. For any stiffness k, the singular static Tolman–Oppenheimer–Volkoff sphere has constant compactness 2Gm/r = 4k/(1 + 6k + k²). Setting k = 1/3 recovers the Misner–Zapolsky compactness 2Gm/r = 3/7." data-es="Un fluido de radiación obedece la ecuación de estado p = ρ/3, que se generaliza a p = kρ para fluidos barotrópicos. Para cualquier rigidez k, la esfera estática singular de Tolman–Oppenheimer–Volkoff tiene compacidad constante 2Gm/r = 4k/(1 + 6k + k²). Con k = 1/3 se recupera el valor 2Gm/r = 3/7 de Misner y Zapolsky.">A radiation fluid obeys the stiff equation of state p = ρ/3, which generalizes to p = kρ across barotropic fluids. For any stiffness k, the singular static Tolman–Oppenheimer–Volkoff sphere has constant compactness 2Gm/r = 4k/(1 + 6k + k²). Setting k = 1/3 recovers the Misner–Zapolsky compactness 2Gm/r = 3/7.</p>
          <p data-en="Linearizing the static equations around the inverse-square profile in log-radius ln(r) gives a 2×2 matrix [[−1, 1], [−3, −1/2]] whose trace is −3/2 and determinant is 7/2. Its discriminant is 9/4 − 14 = −47/4, producing spiral eigenvalues λ = (−3 ± i√47)/4. A half-turn of phase (Δθ = π) shifts ln(r) by 4π/√47, so the radial scale factor is exp(4π/√47) ≈ 6.2525760249 and the central-density multiplier (ρ ∝ r⁻²) is exp(8π/√47) ≈ 39.0947069477 (computed in 70-digit Decimal arithmetic by our companion script; note that squaring 6.2525760249 reproduces 39.0947069477)." data-es="Al linealizar las ecuaciones estáticas alrededor del perfil de inverso del cuadrado en ln(r) se obtiene la matriz 2×2 [[−1, 1], [−3, −1/2]], con traza −3/2 y determinante 7/2. Su discriminante vale 9/4 − 14 = −47/4, produciendo los eigenvalores espirales λ = (−3 ± i√47)/4. Media vuelta de fase (Δθ = π) desplaza ln(r) en 4π/√47, así que el factor radial es exp(4π/√47) ≈ 6.2525760249 y el multiplicador de densidad central (ρ ∝ r⁻²) es exp(8π/√47) ≈ 39.0947069477.">Linearizing the static equations around the inverse-square profile in log-radius ln(r) gives a 2×2 matrix [[−1, 1], [−3, −1/2]] whose trace is −3/2 and determinant is 7/2. Its discriminant is 9/4 − 14 = −47/4, producing spiral eigenvalues λ = (−3 ± i√47)/4. A half-turn of phase (Δθ = π) shifts ln(r) by 4π/√47, so the radial scale factor is exp(4π/√47) ≈ 6.2525760249 and the central-density multiplier (ρ ∝ r⁻²) is exp(8π/√47) ≈ 39.0947069477 (computed in 70-digit Decimal arithmetic by our companion script; note that squaring 6.2525760249 reproduces 39.0947069477).</p>
          <p data-en="For general fluid stiffness k = p/ρ, the spiral discriminant generalizes to s(k) = √(7 + 42k − k²). The zoom step exp(4π(1+k)/s(k)) and density curve exp(8π(1−k)/s(k)) intersect at k = 1/3 at 39.0947069477. Differentiating (1+k)/s(k) yields numerator 22k − 14 = 0, placing the unique minimum zoom step of 35.2417421009 at k = 7/11 ≈ 0.636364." data-es="Para una rigidez general k = p/ρ, el discriminante espiral pasa a s(k) = √(7 + 42k − k²). El salto de zoom exp(4π(1+k)/s(k)) y la curva de densidad exp(8π(1−k)/s(k)) se cruzan en k = 1/3 con valor 39.0947069477. Al derivar (1+k)/s(k) el numerador es 22k − 14 = 0, lo que fija el mínimo único del salto de zoom en 35.2417421009 para k = 7/11 ≈ 0.636364.">For general fluid stiffness k = p/ρ, the spiral discriminant generalizes to s(k) = √(7 + 42k − k²). The zoom step exp(4π(1+k)/s(k)) and density curve exp(8π(1−k)/s(k)) intersect at k = 1/3 at 39.0947069477. Differentiating (1+k)/s(k) yields numerator 22k − 14 = 0, placing the unique minimum zoom step of 35.2417421009 at k = 7/11 ≈ 0.636364.</p>
          <p data-en="Moving outward around the static radiation star in coordinate y = N² = 3e⁻ˣ with U = NV and q = w − 3/8 yields the linear system −yU_y = −U/2 − y(4q+U)/(3−y) and −yq_y = (−15U/8 + 2yq + 9yU/8)/(3−y). As y → ∞, its matrix [[1/2, 4], [−9/8, −2]] shares the exact same eigenvalues (−3 ± i√47)/4. Smoothly crossing the sonic horizon at y = 3 forces U(3) = 0, q(3) = 0, and lim U/q = −2, reducing the system via U(y) = 2y(1 − y/3)H(1 − y/3) to Gauss's hypergeometric equation with a, b = (5 ± i√47)/4 and c = 2. At N = 3 (y = 9, z = −2), both the Pfaff-transformed hypergeometric series and 4th-order RK4 agree on V/(w − 3/8) = −0.1149813875 to 9.4 × 10⁻¹³." data-es="Al avanzar hacia afuera en la coordenada y = N² = 3e⁻ˣ con U = NV y q = w − 3/8 se obtiene el sistema lineal −yU_y = −U/2 − y(4q+U)/(3−y) y −yq_y = (−15U/8 + 2yq + 9yU/8)/(3−y). Cuando y → ∞, su matriz [[1/2, 4], [−9/8, −2]] comparte los mismos eigenvalores (−3 ± i√47)/4. Cruzar suavemente el horizonte sónico y = 3 exige U(3) = 0, q(3) = 0 y lím U/q = −2, reduciendo el sistema mediante U(y) = 2y(1 − y/3)H(1 − y/3) a la ecuación hipergeométrica de Gauss con a, b = (5 ± i√47)/4 y c = 2. En N = 3 (y = 9, z = −2), tanto la serie transformada de Pfaff como RK4 coinciden en V/(w − 3/8) = −0.1149813875 con diferencia de 9.4 × 10⁻¹³.">Moving outward around the static radiation star in coordinate y = N² = 3e⁻ˣ with U = NV and q = w − 3/8 yields the linear system −yU_y = −U/2 − y(4q+U)/(3−y) and −yq_y = (−15U/8 + 2yq + 9yU/8)/(3−y). As y → ∞, its matrix [[1/2, 4], [−9/8, −2]] shares the exact same eigenvalues (−3 ± i√47)/4. Smoothly crossing the sonic horizon at y = 3 forces U(3) = 0, q(3) = 0, and lim U/q = −2, reducing the system via U(y) = 2y(1 − y/3)H(1 − y/3) to Gauss's hypergeometric equation with a, b = (5 ± i√47)/4 and c = 2. At N = 3 (y = 9, z = −2), both the Pfaff-transformed hypergeometric series and 4th-order RK4 agree on V/(w − 3/8) = −0.1149813875 to 9.4 × 10⁻¹³.</p>
        </section>

        <section class="tp-prose" aria-labelledby="rungs-heading">
          <h2 id="rungs-heading" data-en="IV · Rungs 0–4 and the unreviewed higher-rung table" data-es="IV · Peldaños 0–4 y tabla superior sin revisión">IV · Rungs 0–4 and the unreviewed higher-rung table</h2>
          <p data-en="Each rung is indexed by its central-density parameter Q_n = 4πGρ(0,t)(−t)². Flat radiation Friedmann sits at Q₀ = 3/8. Rung 1 (Evans–Coleman) has one velocity zero and one spherical growing mode κ₁ ≈ 2.810552549, yielding the Choptuik mass-scaling exponent γ = 1/κ₁ ≈ 0.3558019 and axial spin decay exponent 2.5/κ₁ ≈ 0.88950 (Gundlach 2002). Values for Rungs 2–4 below are unreviewed computer-assisted estimates showing 2n − 1 velocity zeros, 2n − 1 spherical growing modes, Q₄/Q₃ ≈ 38.3941 approaching 39.0947, and top-mode ratio κ₄,₁/κ₃,₁ ≈ 6.0800 approaching exp(4π/√47) ≈ 6.2526." data-es="Cada peldaño se indexa por su parámetro de densidad central Q_n = 4πGρ(0,t)(−t)². La solución plana de Friedmann de radiación está en Q₀ = 3/8. El peldaño 1 (Evans–Coleman) posee un cero de velocidad y un modo creciente κ₁ ≈ 2.810552549, dando el exponente de escala γ = 1/κ₁ ≈ 0.3558019 y el exponente de giro axial 2.5/κ₁ ≈ 0.88950 (Gundlach 2002). Los valores de los peldaños 2–4 son estimaciones asistidas por computadora sin revisión humana que muestran 2n − 1 ceros, 2n − 1 modos crecientes, Q₄/Q₃ ≈ 38.3941 acercándose a 39.0947 y κ₄,₁/κ₃,₁ ≈ 6.0800 acercándose a exp(4π/√47) ≈ 6.2526.">Each rung is indexed by its central-density parameter Q_n = 4πGρ(0,t)(−t)². Flat radiation Friedmann sits at Q₀ = 3/8. Rung 1 (Evans–Coleman) has one velocity zero and one spherical growing mode κ₁ ≈ 2.810552549, yielding the Choptuik mass-scaling exponent γ = 1/κ₁ ≈ 0.3558019 and axial spin decay exponent 2.5/κ₁ ≈ 0.88950 (Gundlach 2002). Values for Rungs 2–4 below are unreviewed computer-assisted estimates showing 2n − 1 velocity zeros, 2n − 1 spherical growing modes, Q₄/Q₃ ≈ 38.3941 approaching 39.0947, and top-mode ratio κ₄,₁/κ₃,₁ ≈ 6.0800 approaching exp(4π/√47) ≈ 6.2526.</p>
          <div class="tp-essay-table-wrap">
            <table class="tp-telemetry-benchmark-table">
              <thead>
                <tr>
                  <th>n</th>
                  <th data-en="Solution" data-es="Solución">Solution</th>
                  <th>Q_n</th>
                  <th data-en="Velocity zeros" data-es="Ceros vel.">Velocity zeros</th>
                  <th data-en="Modes" data-es="Modos">Modes</th>
                  <th data-en="Growing modes κ" data-es="Modos crecientes κ">Growing modes κ</th>
                  <th data-en="Status / notes" data-es="Estado / notas">Status / notes</th>
                </tr>
              </thead>
              <tbody>
{chr(10).join(rung_trs)}
              </tbody>
            </table>
          </div>
          <p data-en="Important boundary: the companion stdlib verifier checks the static core, the k = 7/11 extremum, the Pfaff-vs-RK4 N = 3 sonic tangent (and rejects the δ = 0.05 logarithmic Frobenius shock mode), and algebraic consistency ratios across this table. It does not solve the full nonlinear Einstein boundary-value problem for Q₁–Q₄, and it does not compute Krawczyk or Rouché interval enclosures." data-es="Límite importante: el verificador en stdlib comprueba el núcleo estático, el mínimo en k = 7/11, la tangente sónica en N = 3 (Pfaff frente a RK4, rechazando el modo logarítmico de Frobenius δ = 0.05) y las razones algebraicas de la tabla. No resuelve el problema no lineal completo de Einstein para Q₁–Q₄, y no calcula envolturas de intervalos Krawczyk ni Rouché.">Important boundary: the companion stdlib verifier checks the static core, the k = 7/11 extremum, the Pfaff-vs-RK4 N = 3 sonic tangent (and rejects the δ = 0.05 logarithmic Frobenius shock mode), and algebraic consistency ratios across this table. It does not solve the full nonlinear Einstein boundary-value problem for Q₁–Q₄, and it does not compute Krawczyk or Rouché interval enclosures.</p>
        </section>

        <section class="tp-prose" aria-labelledby="sources-heading">
          <h2 id="sources-heading" data-en="V · Independent Python check &amp; primary sources" data-es="V · Verificación independiente en Python y fuentes">V · Independent Python check &amp; primary sources</h2>
          <p data-en="Run the standalone Python 3 standard-library checker and its planted-defect test from the repository root:" data-es="Ejecuta el verificador autónomo en Python 3 (solo librería estándar) y su prueba de defecto plantado desde la raíz del repositorio:">Run the standalone Python 3 standard-library checker and its planted-defect test from the repository root:</p>
          <pre class="tp-code-block"><code>python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py
python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py --planted-defect</code></pre>
          <ul class="tp-sources-list">
{cites_html}
          </ul>
          <nav class="tp-space-back-nav" aria-label="Space navigation" data-aria-en="Space navigation" data-aria-es="Navegación de Espacio">
            <a class="tp-text-link" href="../" data-en="← All Space &amp; Cosmos" data-es="← Todo Espacio y Cosmos">← All Space &amp; Cosmos</a>
            <a class="tp-text-link" href="../../timegravity/t09/" data-en="Related: T.09 Horizon Ringdown →" data-es="Relacionado: T.09 Oscilación del Horizonte →">Related: T.09 Horizon Ringdown →</a>
          </nav>
        </section>
      </div>

      <aside class="tp-rail" aria-label="Margin notes" data-aria-en="Margin notes" data-aria-es="Notas al margen">
        <div class="tp-rail-note">
          <div class="tp-sidenote">
            <span class="tp-kicker" data-en="Quick numbers" data-es="Cifras rápidas">Quick numbers</span>
            <p data-en="Static 2Gm/r = 3/7 · eigenvalues (−3 ± i√47)/4 · exp(4π/√47) ≈ 6.2525760 · exp(8π/√47) ≈ 39.0947069 · k_min = 7/11 (zoom 35.2417)." data-es="Estática 2Gm/r = 3/7 · eigenvalores (−3 ± i√47)/4 · exp(4π/√47) ≈ 6.2525760 · exp(8π/√47) ≈ 39.0947069 · k_min = 7/11 (zoom 35.2417).">Static 2Gm/r = 3/7 · eigenvalues (−3 ± i√47)/4 · exp(4π/√47) ≈ 6.2525760 · exp(8π/√47) ≈ 39.0947069 · k_min = 7/11 (zoom 35.2417).</p>
          </div>
        </div>
        <div class="tp-rail-note">
          <div class="tp-spec-plate">
            <span class="tp-kicker" data-en="Companion verifier" data-es="Verificador compañero">Companion verifier</span>
            <p data-en="Uses Pfaff-transformed ₂F₁ series vs. 4th-order RK4 on the outer linear ODE. Difference at N = 3: 9.4 × 10⁻¹³." data-es="Compara serie ₂F₁ con transformación de Pfaff frente a RK4 en la EDO exterior lineal. Diferencia en N = 3: 9.4 × 10⁻¹³.">Uses Pfaff-transformed ₂F₁ series vs. 4th-order RK4 on the outer linear ODE. Difference at N = 3: 9.4 × 10⁻¹³.</p>
          </div>
        </div>
      </aside>
    </article>

{B.render_site_footer(rel)}
  </main>
  <script type="module" src="{rel}/modules/main.mjs"></script>
</body>
</html>
"""
    return page


def write_pages(catalog: dict | None = None) -> list[Path]:
    if catalog is None:
        catalog = B.update_catalogs()
    res = ROOT / "src"
    es_root = res / B.ES_PREFIX.strip("/")
    written: list[Path] = []

    for lang, base in (("en", res / "space"), ("es", es_root / "space")):
        base.mkdir(parents=True, exist_ok=True)
        hub = render_space_hub(catalog, lang)
        hub_path = base / "index.html"
        hub_path.write_text(B.to_spanish_static(hub) if lang == "es" else hub, encoding="utf-8", newline="\n")
        written.append(hub_path)

        mdir = base / MONOGRAPH_SLUG
        mdir.mkdir(parents=True, exist_ok=True)
        mono = render_monograph(catalog, lang)
        mono_path = mdir / "index.html"
        mono_path.write_text(B.to_spanish_static(mono) if lang == "es" else mono, encoding="utf-8", newline="\n")
        written.append(mono_path)

    return written


if __name__ == "__main__":
    cat = B.update_catalogs()
    paths = write_pages(cat)
    print(f"PASS: Built {len(paths)} Space & Cosmos pages (EN/ES-MX).")
