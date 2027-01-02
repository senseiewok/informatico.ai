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
from space_starflight import (  # noqa: E402
    STARFLIGHT_CITES,
    STARFLIGHT_DATE,
    STARFLIGHT_FOLIO,
    STARFLIGHT_PATH,
    STARFLIGHT_SEO,
    STARFLIGHT_SLUG,
    plate_picture,
    render_record,
    render_ruler_plate_svg,
    render_sky_plate_svg,
    render_starflight,
)

SPACE_HUB_DATE = "2027-01-01"
MONOGRAPH_SLUG = "radiation-collapse-spiral-ladder"
MONOGRAPH_PATH = f"space/{MONOGRAPH_SLUG}/"
MONOGRAPH_DATE = "2027-01-01"
MONOGRAPH_MODIFIED = "2027-01-01"
# Populate with an 11-character video ID once uploaded to activate click-to-play playback via film-facade.mjs.
SPACE_FILM_YT_ID = ""

LUNAR_SLUG = "lunar-base-oxygen-vaults-mobility"
LUNAR_PATH = f"space/{LUNAR_SLUG}/"
LUNAR_DATE = "2027-01-01"
LUNAR_MODIFIED = "2027-01-01"

LUNAR_SEO = (
    "Lunar Base, Oxygen ISRU & 1/6-g Mobility | Informatico.ai",
    "An interactive systems guide to lunar oxygen ISRU, funicular farming vaults, vacuum radiators, 1/6-g rover mobility, and a 2-manifold CAD kit.",
    "Base Lunar, Oxígeno ISRU y Movilidad 1/6 g | Informatico.ai",
    "Guía interactiva sobre oxígeno lunar ISRU, bóvedas funiculares de cultivo, radiadores en vacío, movilidad a 1/6 g y un kit CAD de 8 cuerpos.",
)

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
        "Chavanis (2008), Astron. Astrophys. 483, 673, ",
        "Chavanis (2008), Astron. Astrophys. 483, 673, ",
        "10.1051/0004-6361:20078287",
        "static spheres of light and other stiff matter: the spiral and the published spacing of its crossings.",
        "esferas estáticas de luz y otra materia rígida: la espiral y la separación publicada de sus cruces.",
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

LUNAR_CITES = [
    (
        "Leger, Ghaffari-Tabrizi, Shaw & Rasera (2025), PNAS, ",
        "Leger, Ghaffari-Tabrizi, Shaw y Rasera (2025), PNAS, ",
        "10.1073/pnas.2306146122",
        "system-level energy modeling framework for lunar regolith oxygen extraction.",
        "marco de modelado energético para la extracción de oxígeno del regolito lunar.",
    ),
    (
        "Schreiner, Sibille, Dominguez & Hoffman (2016), Adv. Space Res., ",
        "Schreiner, Sibille, Dominguez y Hoffman (2016), Adv. Space Res., ",
        "10.1016/j.asr.2016.01.006",
        "parametric sizing architecture for molten regolith electrolysis (MRE) reactors.",
        "arquitectura de dimensionamiento paramétrico para reactores de electrólisis de regolito fundido (MRE).",
    ),
    (
        "Wheeler (2017), Open Agriculture, ",
        "Wheeler (2017), Open Agriculture, ",
        "10.1515/opag-2017-0002",
        "closed-environment photosynthetic crop systems for oxygen and food production.",
        "sistemas agrícolas fotosintéticos cerrados para producción de oxígeno y alimento.",
    ),
    (
        "Marshall Porterfield, Tulodziecki, Wheeler & Davis Cross (2025), npj Microgravity, ",
        "Marshall Porterfield, Tulodziecki, Wheeler y Davis Cross (2025), npj Microgravity, ",
        "10.1038/s41526-025-00518-4",
        "strategic capabilities and gaps in bioregenerative lunar life-support systems.",
        "capacidades estratégicas y brechas en sistemas biorregenerativos de soporte vital lunar.",
    ),
    (
        "Cesaretti, Dini, De Kestelier & Colla (2014), Acta Astronautica, ",
        "Cesaretti, Dini, De Kestelier y Colla (2014), Acta Astronautica, ",
        "10.1016/j.actaastro.2013.07.034",
        "decoupled inner inflatable membrane shielded by a 3D-printed regolith shell.",
        "membrana inflable interior desacoplada protegida por una cáscara impresa de regolito.",
    ),
    (
        "Meurisse, Makaya, Willsch & Sperl (2018), Acta Astronautica, ",
        "Meurisse, Makaya, Willsch y Sperl (2018), Acta Astronautica, ",
        "10.1016/j.actaastro.2018.06.063",
        "solar sintering paradigm for additive manufacturing of lunar regolith blocks.",
        "paradigma de sinterización solar para manufactura aditiva con regolito lunar.",
    ),
    (
        "Akisheva, Gourinat, Guatelli & Dossat (2024), CEAS Space Journal, ",
        "Akisheva, Gourinat, Guatelli y Dossat (2024), CEAS Space Journal, ",
        "10.1007/s12567-024-00540-4",
        "engineering approach to radiation shielding with regolith-based lunar habitats.",
        "enfoque de ingeniería para blindaje contra radiación en hábitats lunares de regolito.",
    ),
    (
        "Lopez-Arreguin, Gundlach & Stoll (2019), Results in Physics, ",
        "Lopez-Arreguin, Gundlach y Stoll (2019), Results in Physics, ",
        "10.1016/j.rinp.2019.102617",
        "reduced-gravity wheel sinkage scaling between Earth tests and lunar terrain.",
        "escalamiento de hundimiento de ruedas entre pruebas terrestres y terreno lunar.",
    ),
    (
        "Nakashima, Fujii, Oida & Momozu (2010), J. Terramechanics, ",
        "Nakashima, Fujii, Oida y Momozu (2010), J. Terramechanics, ",
        "10.1016/j.jterra.2010.04.001",
        "discrete-element analysis of small lunar rover wheels on sloped regolith.",
        "análisis de elementos discretos de ruedas lunares pequeñas en pendientes de regolito.",
    ),
    (
        "Mazarico, Neumann, Smith & Zuber (2011), Icarus, ",
        "Mazarico, Neumann, Smith y Zuber (2011), Icarus, ",
        "10.1016/j.icarus.2010.10.030",
        "lunar polar solar illumination mapping method using LOLA topography.",
        "método de mapeo de iluminación solar polar lunar usando topografía LOLA.",
    ),
    (
        "Zuber, Head, Smith & Neumann (2012), Nature, ",
        "Zuber, Head, Smith y Neumann (2012), Nature, ",
        "10.1038/nature11216",
        "constraints on volatile distribution inside Shackleton crater at the south pole.",
        "restricciones sobre la distribución de volátiles dentro del cráter Shackleton en el polo sur.",
    ),
]

LUNAR_SOURCES_EN = [f"{a}{ref} — {d}" for a, _ae, ref, d, _de in LUNAR_CITES]
LUNAR_SOURCES_ES = [f"{ae}{ref} — {de}" for _a, ae, ref, _d, de in LUNAR_CITES]

SPACE_FOLIOS = [
    {
        "folio_id": "S.01",
        "slug": MONOGRAPH_SLUG,
        "path": MONOGRAPH_PATH,
        "date_modified": MONOGRAPH_MODIFIED,
        "seo": MONOGRAPH_SEO,
        "headline": ("When light almost becomes a black hole", "Cuando la luz casi forma un agujero negro"),
        "picture": "s01",
        "date_published": MONOGRAPH_DATE,
        "title": "The Radiation Collapse Threshold and the √47 Spiral Ladder",
        "title_es": "El umbral del colapso de radiación y la escalera espiral de √47",
        "primary_doi": "10.1103/PhysRevLett.72.1782",
        "sources": SPACE_SOURCES_EN,
        "sources_es": SPACE_SOURCES_ES,
        "search_words": "space cosmos radiation collapse evans coleman spiral sqrt47 sonic horizon black hole espacio colapso radiacion espiral",
    },
    {
        "folio_id": "S.02",
        "slug": LUNAR_SLUG,
        "path": LUNAR_PATH,
        "date_modified": LUNAR_MODIFIED,
        "seo": LUNAR_SEO,
        "headline": ("A home at the Moon's south pole", "Un hogar en el polo sur de la Luna"),
        "picture": "s02",
        "date_published": LUNAR_DATE,
        "title": "Lunar South Pole Base, Oxygen ISRU, Funicular Vaults & 1/6-g Mobility",
        "title_es": "Base en el Polo Sur Lunar, Oxígeno ISRU, Bóvedas y Movilidad 1/6 g",
        "primary_doi": "10.1073/pnas.2306146122",
        "sources": LUNAR_SOURCES_EN,
        "sources_es": LUNAR_SOURCES_ES,
        "search_words": "space lunar moon shackleton oxygen isru mre ilmenite funicular vault farming radiator rover mobility cad glb 3mf luna oxigeno boveda cultivo",
    },
    STARFLIGHT_FOLIO,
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
    """Deterministic inline SVG cosmic scale poster (the seven stops of the film)."""
    es = lang == "es"
    aria_en = "Poster for What Survives the Fire: seven stops from a Moon base and a warp bubble on paper to the near-light sky, a dark-matter halo, a neutron star, a proton and a spiral of collapsing light."
    aria_es = "Póster de Lo que Sobrevive al Fuego: siete paradas, de una base lunar y una burbuja de curvatura en papel al cielo casi a la luz, un halo de materia oscura, una estrella de neutrones, un protón y una espiral de luz que colapsa."
    aria = aria_es if es else aria_en
    spiral_d = _spiral_points(564, 178, 44, 0.24, 1.7139, 10.5, 110)
    scales = [
        (56, "1/6 g", "1/6 g", "Moon base", "base lunar"),
        (140, "paper", "papel", "warp bubble", "burbuja"),
        (224, "99.4% c", "99.4% c", "sky", "cielo"),
        (308, "55 km/s", "55 km/s", "dark halo", "halo oscuro"),
        (392, "12 km", "12 km", "neutron star", "est. neutrones"),
        (476, "0.84 fm", "0.84 fm", "proton", "protón"),
        (564, "√47", "√47", "spiral", "espiral"),
    ]
    nodes = []
    for idx, (cx, top_en, top_es, en_sub, es_sub) in enumerate(scales):
        r = 38 - idx * 4
        nodes.append(
            f'        <circle cx="{cx}" cy="178" r="{r}" class="tp-space-film-ring tp-space-film-ring-{idx}"/>'
        )
        nodes.append(
            f'        <circle cx="{cx}" cy="178" r="{max(3, 12 - idx * 1.5):.1f}" class="tp-space-film-core tp-space-film-core-{idx % 3}"/>'
        )
        nodes.append(
            f'        <text x="{cx}" y="{112 + (idx % 2) * 16}" text-anchor="middle" class="tp-space-film-val" data-en="{B.esc(top_en)}" data-es="{B.esc(top_es)}">{B.esc(top_en)}</text>'
        )
        nodes.append(
            f'        <text x="{cx}" y="{258 - (idx % 2) * 14}" text-anchor="middle" class="tp-space-film-lbl" data-en="{B.esc(en_sub)}" data-es="{B.esc(es_sub)}">{B.esc(en_sub)}</text>'
        )
    kicker_en, kicker_es = "A FILM IN SEVEN STOPS", "UNA PELÍCULA EN SIETE PARADAS"
    title_en, title_es = "What Survives the Fire", "Lo que Sobrevive al Fuego"
    sub_en = "Coming soon"
    sub_es = "Próximamente"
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
    frame_en = "What Survives the Fire, our film about space"
    frame_es = "Lo que Sobrevive al Fuego, nuestra película sobre el espacio"
    play_en = "Play frontier film preview"
    play_es = "Reproducir adelanto del documental"
    priv_en = "Nothing from the video host loads until you press play."
    priv_es = "No se carga nada del servidor de video hasta que oprimas reproducir."
    note_en = "Our narrated film, about four minutes long in 4K, is being finished now. It follows a rocket through a twilight sky to a base at the Moon's south pole, looks at a warp bubble that exists only on paper, and then at the real sky at 99.4% of light speed. Four particle simulations follow, and the ideas that failed our own limits stay in. It closes by saying what we made up."
    note_es = "Nuestra película narrada, de unos cuatro minutos en 4K, está por terminarse. Sigue a un cohete por un cielo de atardecer hasta una base en el polo sur de la Luna, mira una burbuja de curvatura que solo existe en papel y luego el cielo real al 99.4% de la velocidad de la luz. Siguen cuatro simulaciones de partículas, y las ideas que no pasaron nuestros propios límites se quedan. Cierra diciendo qué inventamos."
    return f"""    <section class="tp-space-film" id="space-film" aria-labelledby="space-film-heading">
      <div class="tp-space-film-copy">
        <p class="tp-latest-meta"><span class="tp-latest-section" data-en="Film · coming soon" data-es="Película · próximamente">Film · coming soon</span></p>
        {_bi("h2", "What Survives the Fire", "Lo que Sobrevive al Fuego", "tp-space-film-heading", 'id="space-film-heading"')}
        {_bi("p", note_en, note_es, "tp-space-film-dek")}
        <p class="tp-space-film-links">
          <a class="tp-text-link" href="{LUNAR_SLUG}/" data-en="The Moon base" data-es="La base lunar">The Moon base</a>
          <span aria-hidden="true"> · </span>
          <a class="tp-text-link" href="{STARFLIGHT_SLUG}/" data-en="The near-light sky" data-es="El cielo casi a la luz">The near-light sky</a>
          <span aria-hidden="true"> · </span>
          <a class="tp-text-link" href="{MONOGRAPH_SLUG}/" data-en="The collapsing light" data-es="La luz que colapsa">The collapsing light</a>
          <span aria-hidden="true"> · </span>
          <a class="tp-text-link" href="#space-falsification-ledger" data-en="What failed" data-es="Lo que falló">What failed</a>
          <span aria-hidden="true"> · </span>
          <a class="tp-text-link" href="#space-sim-lab" data-en="Run the physics" data-es="Corre la física">Run the physics</a>
        </p>
        <p class="tp-space-film-status" data-en="The player stays off until the film is out. Nothing loads from a video site before you press play." data-es="El reproductor está apagado hasta que salga la película. Nada se carga de un sitio de video antes de que oprimas reproducir.">The player stays off until the film is out. Nothing loads from a video site before you press play.</p>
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


def render_space_sim_card(lang: str = "en") -> str:
    """Swiss-editorial runnable Python stdlib simulation lab with 3-way breadcrumbs."""
    es = lang == "es"
    # to_spanish_static() prepends one extra "../" on ES-MX pages
    sim_href = "../space/files/space_frontier_sim.py.txt" if es else "./files/space_frontier_sim.py.txt"
    repo_file = "https://github.com/senseiewok/informatico.ai/blob/main/simulations/space_frontier_sim.py"
    repo_dir = "https://github.com/senseiewok/informatico.ai/tree/main/simulations"
    return f"""    <section class="tp-space-sim" id="space-sim-lab" aria-labelledby="space-sim-heading">
      <div class="tp-space-sim-copy">
        <p class="tp-latest-meta"><span class="tp-latest-section" data-en="Runnable Simulation Lab · Zero Dependencies" data-es="Laboratorio Ejecutable · Cero Dependencias">Runnable Simulation Lab · Zero Dependencies</span></p>
        {_bi("h2", "Run the Simulations Yourself", "Ejecuta las Simulaciones Tú Mismo", "tp-space-sim-heading", 'id="space-sim-heading"')}
        {_bi("p", "One pure Python 3.10+ standard-library file connects the film, the three articles and the code on GitHub. It runs every check in about a second and exports 3D XYZRGB point clouds (.ply) for Blender or MeshLab plus standalone SVG charts.", "Un solo archivo en Python 3.10+ (solo librería estándar) conecta la película, los tres artículos y el código en GitHub. Ejecuta todas las verificaciones en cerca de un segundo y exporta nubes de puntos 3D (.ply) para Blender o MeshLab y gráficas SVG independientes.", "tp-space-sim-dek")}
        <p class="tp-space-sim-actions">
          <a class="tp-cta tp-cta-primary" href="{sim_href}" download="space_frontier_sim.py" data-en="Download space_frontier_sim.py ↓" data-es="Descargar space_frontier_sim.py ↓">Download space_frontier_sim.py ↓</a>
          <a class="tp-text-link" href="{repo_file}" target="_blank" rel="noopener noreferrer" data-en="View on GitHub →" data-es="Ver en GitHub →">View on GitHub →</a>
          <a class="tp-text-link" href="{repo_dir}" target="_blank" rel="noopener noreferrer" data-en="README &amp; shot index →" data-es="README e índice de tomas →">README &amp; shot index →</a>
        </p>
      </div>
      <div class="tp-space-sim-code">
        <pre class="tp-code-block" tabindex="0" role="region" aria-label="Commands to run" data-aria-en="Commands to run" data-aria-es="Comandos para correr"><code>python space_frontier_sim.py
python space_frontier_sim.py --shot 1 --export-ply dwarf_halo_recoil.ply
python space_frontier_sim.py --shot 2 --export-ply neutron_star_shell.ply
python space_frontier_sim.py --shot 4 --export-ply sqrt47_spiral.ply
python space_frontier_sim.py --mode lunar --export-svg space_results.svg
python space_frontier_sim.py --mode starbow
python space_frontier_sim.py --falsify</code></pre>
        <ul class="tp-space-sim-crumbs">
          <li><a class="tp-text-link" href="#space-film" data-en="Shot 1 (--shot 1) · Dwarf-Halo 55 km/s Recoil" data-es="Toma 1 (--shot 1) · Retroceso de Halo 55 km/s">Shot 1 (--shot 1) · Dwarf-Halo 55 km/s Recoil</a></li>
          <li><a class="tp-text-link" href="#space-film" data-en="Shot 2 (--shot 2) · TOV Neutron Star &amp; 0.841 fm Nucleon" data-es="Toma 2 (--shot 2) · Estrella de Neutrones y Nucleón 0.841 fm">Shot 2 (--shot 2) · TOV Neutron Star &amp; 0.841 fm Nucleon</a></li>
          <li><a class="tp-text-link" href="{MONOGRAPH_SLUG}/" data-en="Shots 3 &amp; 4 (--shot 3 / 4) · Skyrmion &amp; S.01 √47 Spiral →" data-es="Tomas 3 y 4 (--shot 3 / 4) · Skyrmion y Espiral √47 S.01 →">Shots 3 &amp; 4 (--shot 3 / 4) · Skyrmion &amp; S.01 √47 Spiral →</a></li>
          <li><a class="tp-text-link" href="{LUNAR_SLUG}/" data-en="Lunar (--mode lunar) · S.02 720-h Shackleton Month →" data-es="Lunar (--mode lunar) · S.02 Mes de 720 h en Shackleton →">Lunar (--mode lunar) · S.02 720-h Shackleton Month →</a></li>
          <li><a class="tp-text-link" href="{STARFLIGHT_SLUG}/" data-en="Near-light sky (--mode starbow) · S.03 →" data-es="Cielo casi a la luz (--mode starbow) · S.03 →">Near-light sky (--mode starbow) · S.03 →</a></li>
          <li><a class="tp-text-link" href="#space-falsification-ledger" data-en="What held, what failed →" data-es="Lo que se sostuvo y lo que falló →">What held, what failed →</a></li>
        </ul>
      </div>
    </section>"""


# The seven live scenes, grouped by where you look. The number is the scene's mode in space-observatory.mjs.
SCENE_GROUPS = (
    ("Look inside", "Mira adentro", ((0, "Collapsing light", "Luz que colapsa"), (4, "Neutron star", "Estrella de neutrones"), (6, "Proton", "Protón"))),
    ("Look out", "Mira lejos", ((1, "Dark matter", "Materia oscura"), (2, "Exploding stars", "Estrellas que explotan"))),
    ("Travel", "Viaja", ((3, "Moon base", "Base lunar"), (5, "Near-light sky", "Cielo casi a la luz"))),
)


def render_scene_buttons() -> str:
    out = []
    for g_en, g_es, scenes in SCENE_GROUPS:
        out.append(f'          <div class="tp-space-stage-group tp-space-scene-row" role="group" aria-label="{g_en}" data-aria-en="{g_en}" data-aria-es="{g_es}">')
        out.append(f'            {_bi("span", g_en, g_es, "tp-space-row-name", 'aria-hidden="true"')}')
        for mode, en, es in scenes:
            out.append(f'            {_bi("button", en, es, "tp-space-pill", f'type="button" data-space-scene="{mode}" aria-pressed="{"true" if mode == 0 else "false"}"')}')
        out.append("          </div>")
    return "\n".join(out)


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
{render_scene_buttons()}
          <div class="tp-space-stage-group" role="group" aria-label="View mode" data-aria-en="View mode" data-aria-es="Modo de vista">
            <button type="button" class="tp-space-pill" data-space-view="3d" aria-pressed="false" data-en="3D View" data-es="Vista 3D">3D View</button>
            <button type="button" class="tp-space-pill" data-space-view="2d" aria-pressed="true" data-en="2D Diagram" data-es="Diagrama 2D">2D Diagram</button>
            <button type="button" class="tp-space-pill" data-space-pause aria-pressed="false" data-en="Pause" data-es="Pausar">Pause</button>
            <button type="button" class="tp-space-pill" data-space-hop aria-pressed="true" data-en="Rover hop" data-es="Salto del vehículo" hidden>Rover hop</button>
            <button type="button" class="tp-space-pill" data-space-ruler aria-pressed="true" data-en="Ruler" data-es="Regla" hidden>Ruler</button>
            <button type="button" class="tp-space-pill" data-space-reset data-en="Reset" data-es="Reiniciar">Reset</button>
          </div>
        </div>
        <div class="tp-space-stage-stack">
{render_hero_spiral_svg(lang)}
{render_sky_plate_svg(lang)}
{render_ruler_plate_svg(lang)}
          <div class="tp-space-gl-wrap" tabindex="0" role="region" aria-label="Interactive 3D space observatory. Drag or use arrow keys to orbit, plus or minus to zoom, R to reset, Space to pause." data-aria-en="Interactive 3D space observatory. Drag or use arrow keys to orbit, plus or minus to zoom, R to reset, Space to pause." data-aria-es="Observatorio espacial 3D interactivo. Arrastra o usa flechas para orbitar, más o menos para acercar, R para reiniciar, Espacio para pausar." hidden>
            <canvas class="tp-space-gl-canvas" width="760" height="400"></canvas>
          </div>
        </div>
        <p class="tp-space-stage-caption" role="status" aria-live="polite" data-en="Deterministic 2D SVG diagram: static core spiral 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) and Q_n ratios approaching exp(8π/√47) ≈ 39.0947 (Rungs 2–4 unreviewed)." data-es="Diagrama SVG 2D determinista: espiral del núcleo estático 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) y razones Q_n hacia exp(8π/√47) ≈ 39.0947 (peldaños 2–4 sin revisión).">Deterministic 2D SVG diagram: static core spiral 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) and Q_n ratios approaching exp(8π/√47) ≈ 39.0947 (Rungs 2–4 unreviewed).</p>
{render_how_drawn()}
      </div>
    </section>

    <section class="tp-space-flagship tp-space-flagship-s02" aria-labelledby="space-s02-heading">
      <div class="tp-space-flagship-copy">
        <p class="tp-latest-meta"><span class="tp-latest-section" data-en="S.02 · Flagship Monograph &amp; 8-Body CAD Kit" data-es="S.02 · Monografía Insignia y Kit CAD">S.02 · Flagship Monograph &amp; 8-Body CAD Kit</span></p>
        <h2 id="space-s02-heading" class="tp-space-flagship-title"><a href="{LUNAR_SLUG}/" data-en="Lunar South Pole Base, Oxygen ISRU, Funicular Vaults &amp; 1/6-g Mobility" data-es="Base en el Polo Sur Lunar, Oxígeno ISRU, Bóvedas y Movilidad 1/6 g">Lunar South Pole Base, Oxygen ISRU, Funicular Vaults &amp; 1/6-g Mobility</a></h2>
        {_bi("p", "At Shackleton's rim, sunlight grazes the ground and 1/6-g turns cabin air pressure into an uplift force nine times stronger than 2.5 meters of rock shield. Test oxygen stoichiometry, decoupled funicular vaults, vacuum radiators, crest lift-off speed, and download an 8-body 2-manifold GLB/3MF kit.", "En el borde de Shackleton, la luz solar roza el suelo y 1/6 g convierte la presión interior en un empuje nueve veces mayor que 2.5 metros de blindaje de roca. Prueba estequiometría de oxígeno, bóvedas desacopladas, radiadores en vacío, velocidad de despegue en cresta y descarga un kit CAD GLB/3MF de 8 cuerpos.", "tp-space-flagship-dek")}
        <p class="tp-space-flagship-cta"><a class="tp-cta tp-cta-primary" href="{LUNAR_SLUG}/" data-en="Open S.02 lunar lab &amp; CAD kit →" data-es="Abrir laboratorio lunar S.02 y kit CAD →">Open S.02 lunar lab &amp; CAD kit →</a></p>
      </div>
      <div class="tp-space-flagship-art">
{render_lunar_plate_svg(lang)}
      </div>
    </section>

    <section class="tp-space-flagship tp-space-flagship-s02" aria-labelledby="space-s03-heading">
      <div class="tp-space-flagship-copy">
        <p class="tp-latest-meta"><span class="tp-latest-section">S.03</span></p>
        <h2 id="space-s03-heading" class="tp-space-flagship-title"><a href="{STARFLIGHT_SLUG}/" data-en="{STARFLIGHT_FOLIO['title']}" data-es="{STARFLIGHT_FOLIO['title_es']}">{STARFLIGHT_FOLIO['title']}</a></h2>
        {_bi("p", "Near light speed the stars crowd ahead and change color and brightness. Why can no rocket take you there, what would a bubble of bent space show you, and why is there no rainbow? Move the speed yourself and compare two skies.", "Casi a la velocidad de la luz, las estrellas se juntan al frente y cambian de color y brillo. ¿Por qué ningún cohete puede llevarte, qué te mostraría una burbuja de espacio curvado y por qué no hay arcoíris? Mueve tú la velocidad y compara dos cielos.", "tp-space-flagship-dek")}
        <p class="tp-space-flagship-cta"><a class="tp-cta tp-cta-primary" href="{STARFLIGHT_SLUG}/" data-en="Read and move the speed →" data-es="Lee y mueve la velocidad →">Read and move the speed →</a></p>
      </div>
      <div class="tp-space-flagship-art">
        {plate_picture(rel, lang, "tp-starflight-picture")}
      </div>
    </section>

{render_space_film_card(lang)}

{render_record()}

{render_space_sim_card(lang)}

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


# What each live scene computes and what it only draws. Sources were checked against their records on 2027-01-01.
HOW_DRAWN = (
    ("Collapsing light", "Luz que colapsa",
     "A static ball of radiation has 2Gm/(rc²) = 3/7 at every radius. A small ripple on it goes as r^(−3/4) · cos((√47/4) · ln r), so its crests and troughs are exp(4π/√47) = 6.25 times farther out each time. A black hole's photon ring needs r·dν/dr = 1; this core has 1/2, so none is drawn.",
     "Una bola estática de radiación tiene 2Gm/(rc²) = 3/7 en todos los radios. Una onda pequeña sobre ella sigue r^(−3/4) · cos((√47/4) · ln r), así que sus crestas y valles quedan exp(4π/√47) = 6.25 veces más lejos cada vez. El anillo de fotones de un agujero negro necesita r·dν/dr = 1; este núcleo tiene 1/2, por eso no dibujamos ninguno.",
     (f"{MONOGRAPH_SLUG}/", "Our article", "Nuestro artículo")),
    ("Dark matter", "Materia oscura",
     "Each particle moves from its starting place q to x = q − D · Σ aⱼnⱼ sin(kⱼnⱼ·q + pⱼ)/kⱼ. Where an eigenvalue of dx/dq has turned negative, the sheet has folded over itself. The six waves are an example we chose, not a measured sky.",
     "Cada partícula va de su lugar inicial q a x = q − D · Σ aⱼnⱼ sen(kⱼnⱼ·q + pⱼ)/kⱼ. Donde un valor propio de dx/dq se volvió negativo, la lámina se plegó sobre sí misma. Las seis ondas son un ejemplo que elegimos, no un cielo medido.",
     ("https://doi.org/10.1103/RevModPhys.61.185", "Shandarin and Zeldovich, 1989", "Shandarin y Zeldovich, 1989")),
    ("Moon base", "Base lunar",
     "The rover leaves at 6 m/s and 35° under g = 1.625 m/s²: range v² sin(2θ)/g = 20.8 m, height 3.6 m, 4.2 s in the air. Dust follows the same law with no drag.",
     "El vehículo sale a 6 m/s y 35° con g = 1.625 m/s²: alcance v² sen(2θ)/g = 20.8 m, altura 3.6 m, 4.2 s en el aire. El polvo sigue la misma ley, sin fricción del aire.",
     (f"{LUNAR_SLUG}/", "Our article", "Nuestro artículo")),
    ("Neutron star", "Estrella de neutrones",
     "Inside the light cylinder R = c/Ω, field lines follow r = L sin²θ around a magnet tilted 40°. Outside it, the current sheet sits where cos α cos θ + sin α sin θ cos(φ − Ωt + Ω(r − R)/v) = 0. Brightness goes as δ³/γ with δ = 1/(γ(1 − β cos θ)), the rule for thin glowing gas seen at one moment.",
     "Dentro del cilindro de luz R = c/Ω, las líneas de campo siguen r = L sen²θ alrededor de un imán inclinado 40°. Afuera, la lámina de corriente está donde cos α cos θ + sen α sen θ cos(φ − Ωt + Ω(r − R)/v) = 0. El brillo va como δ³/γ con δ = 1/(γ(1 − β cos θ)), la regla para un gas tenue que brilla, visto en un instante.",
     ("https://arxiv.org/abs/astro-ph/9907051", "Bogovalov, 1999", "Bogovalov, 1999")),
    ("Near-light sky", "Cielo casi a la luz",
     "A star at angle θ from ahead is seen at cos θ′ = (cos θ + β)/(1 + β cos θ), and its light gains δ = γ(1 + β cos θ). A hot body at temperature T becomes one at δT, so its color never splits into bands. Its brightness in green light follows from that, divided by δ² because its picture shrinks. The stars and their band are random.",
     "Una estrella a un ángulo θ del frente se ve en cos θ′ = (cos θ + β)/(1 + β cos θ), y su luz gana δ = γ(1 + β cos θ). Un cuerpo caliente a temperatura T pasa a ser uno a δT, así que su color nunca se separa en bandas. De ahí sale su brillo en luz verde, dividido entre δ² porque su imagen se encoge. Las estrellas y su banda son al azar.",
     (f"{STARFLIGHT_SLUG}/", "Our article", "Nuestro artículo")),
    ("Proton", "Protón",
     "The circles are the Hopf map's fibers, brought into ordinary space by a nearly stereographic projection, so they look slightly oval; any two link once. The Y joins three quarks at 120°, as computer studies of the strong force support. A knot of size L has energy L·E₂ + E₄/L, lowest at L = √(E₄/E₂). Remove E₄ and there is no lowest point. This shows a preferred size under stretching, not full stability.",
     "Los círculos son las fibras del mapa de Hopf, llevadas al espacio común con una proyección casi estereográfica, por eso se ven un poco ovalados; cada par se enlaza una vez. La Y une tres quarks a 120°, como apoyan los estudios por computadora de la fuerza fuerte. Un nudo de tamaño L tiene energía L·E₂ + E₄/L, mínima en L = √(E₄/E₂). Quita E₄ y no hay punto más bajo. Esto muestra un tamaño preferido al estirarlo, no estabilidad completa.",
     ("https://doi.org/10.1103/PhysRevLett.86.18", "Takahashi and others, 2001", "Takahashi y otros, 2001")),
)


def render_how_drawn() -> str:
    items = []
    for t_en, t_es, en, es, (href, l_en, l_es) in HOW_DRAWN:
        items.append(f"""            <dt data-en="{t_en}" data-es="{t_es}">{t_en}</dt>
            <dd><span data-en="{B.esc(en)}" data-es="{B.esc(es)}">{B.esc(en)}</span> <a href="{href}" data-en="{l_en}" data-es="{l_es}">{l_en}</a></dd>""")
    body = "\n".join(items)
    return f"""        <details class="tp-space-how">
          <summary data-en="How each scene is drawn" data-es="Cómo se dibuja cada escena">How each scene is drawn</summary>
          <dl>
{body}
          </dl>
        </details>"""


def render_cover_space(rel_res: str = ".", lang: str = "en") -> str:
    """The cover's Space section: one large live picture, a still until it nears the screen.

    main.mjs loads the WebGL2 module only then, and only on Play for readers who asked for less motion or less data."""
    href = lambda path: B._href(rel_res, path)  # noqa: E731
    png = f"{rel_res}/plates/s01.png?v={B._png_sha8('s01')}"
    srcset = ", ".join(f"{rel_res}/plates/s01-{w}.avif?v={hashlib.sha256((ROOT / 'src' / 'plates' / f's01-{w}.avif').read_bytes()).hexdigest()[:8]} {w}w" for w in (560, 1200))
    region_en = "Live 3D picture. Drag or use the arrow keys to turn it, plus or minus to zoom, R to reset, Space to pause."
    region_es = "Imagen 3D en vivo. Arrastra o usa las flechas para girarla, más o menos para acercarla, R para reiniciar, Espacio para pausar."
    alt_en = "Glowing rings of gas sinking into a funnel that stands for bent space, drawn from our own model."
    alt_es = "Anillos brillantes de gas que se hunden en un embudo que representa el espacio curvado, dibujados con nuestro propio modelo."
    dek_en = "Watch light gather at the edge of becoming a black hole, then visit a shelter on the Moon. Drag to turn the picture. The colors and glow are drawn, not measured."
    dek_es = "Mira cómo la luz se junta al borde de formar un agujero negro y luego visita un refugio en la Luna. Arrastra para girar la imagen. Los colores y el brillo son dibujados, no medidos."
    return f"""    <section class="tp-cover-space" aria-labelledby="cover-space-heading" data-space-hero-stage data-space-lazy data-space-view="2d">
      <p class="tp-kicker" data-en="Space &amp; Cosmos" data-es="Espacio y Cosmos">Space &amp; Cosmos</p>
      <h2 id="cover-space-heading" class="tp-cover-space-title" data-en="Space you can turn with your hand" data-es="El espacio, para girarlo con la mano">Space you can turn with your hand</h2>
      <div class="tp-space-stage-stack tp-cover-space-stage">
        <picture class="tp-space-poster"><source type="image/avif" srcset="{srcset}" sizes="(min-width: 1248px) 1200px, 100vw"><img src="{png}" width="1200" height="630" loading="lazy" decoding="async" alt="{B.esc(alt_es if lang == 'es' else alt_en)}"></picture>
        <div class="tp-space-gl-wrap" tabindex="0" role="region" aria-label="{region_en}" data-aria-en="{region_en}" data-aria-es="{region_es}" hidden>
          <canvas class="tp-space-gl-canvas" width="1200" height="630"></canvas>
        </div>
      </div>
      <div class="tp-cover-space-bar">
        <div role="group" aria-label="Choose a scene" data-aria-en="Choose a scene" data-aria-es="Elige una escena">
          <button type="button" class="tp-space-pill" data-space-scene="0" aria-pressed="true" data-en="Collapsing light" data-es="Luz que colapsa">Collapsing light</button>
          <button type="button" class="tp-space-pill" data-space-scene="3" aria-pressed="false" data-en="Moon base" data-es="Base lunar">Moon base</button>
        </div>
        <button type="button" class="tp-space-pill" data-space-pause data-en="Play" data-es="Reproducir">Play</button>
      </div>
      <div class="tp-cover-space-text">
        <div>
          <p class="tp-cover-space-dek" data-en="{B.esc(dek_en)}" data-es="{B.esc(dek_es)}">{B.esc(dek_en)}</p>
          <p class="tp-cover-space-note" data-en="Some curves are our own unreviewed estimates." data-es="Algunas curvas son estimaciones nuestras sin revisar.">Some curves are our own unreviewed estimates.</p>
          <p><a class="tp-cta tp-cta-primary" href="{href('space/')}" data-en="Explore Space" data-es="Explora el espacio">Explore Space</a></p>
        </div>
        <ul class="tp-cover-space-links">
          <li><a class="tp-text-link" href="{href(MONOGRAPH_PATH)}" data-en="Read about the collapse →" data-es="Lee sobre el colapso →">Read about the collapse →</a></li>
          <li><a class="tp-text-link" href="{href(LUNAR_PATH)}" data-en="Read about the Moon base →" data-es="Lee sobre la base lunar →">Read about the Moon base →</a></li>
          <li><a class="tp-text-link" href="{href('space/')}#space-sim-lab" data-en="Run it in Python →" data-es="Córrelo en Python →">Run it in Python →</a></li>
        </ul>
      </div>
    </section>"""


def render_monograph(catalog: dict, lang: str = "en") -> str:
    rel = "../.."
    es = lang == "es"
    # to_spanish_static() prepends one extra "../" on ES-MX pages
    sim_href = "../../space/files/space_frontier_sim.py.txt" if es else "../files/space_frontier_sim.py.txt"
    t_en, d_en, t_es, d_es = MONOGRAPH_SEO
    seo_t, seo_d = (t_es, d_es) if es else (t_en, d_en)
    canon = B.page_url(MONOGRAPH_PATH, lang)
    space_name = B.PILLAR_NAV_LABELS["space"][es]
    headline = "El umbral del colapso de radiación y la escalera espiral de √47" if es else "The Radiation Collapse Threshold and the √47 Spiral Ladder"
    image = "https://informatico.ai/plates/s01.png"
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
          <p class="tp-space-pg-note" data-en="3D Metric &amp; Sonic Cone view renders the conformal gravitational funnel (2Gm/(rc^2) → 3/7), glowing shells at the crests and troughs of the ripple, tilting acoustic sonic cone (tan α = √k), and Rung 1–4 velocity-zero shells directly in WebGL2; glow colors are schematic." data-es="La vista Métrica 3D y Cono Sónico dibuja en WebGL2 el embudo gravitacional conforme (2Gm/(rc^2) → 3/7), anillos brillantes en las crestas y los valles de la onda, el cono sónico (tan α = √k) y las capas de cero velocidad de los peldaños 1–4; los colores de brillo son esquemáticos.">3D Metric &amp; Sonic Cone view renders the conformal gravitational funnel (2Gm/(rc^2) → 3/7), glowing shells at the crests and troughs of the ripple, tilting acoustic sonic cone (tan α = √k), and Rung 1–4 velocity-zero shells directly in WebGL2; glow colors are schematic.</p>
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
          <pre class="tp-code-block" tabindex="0" role="region" aria-label="Commands to run" data-aria-en="Commands to run" data-aria-es="Comandos para correr"><code>python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py
python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py --planted-defect</code></pre>
          <aside class="tp-space-crumb-callout" aria-label="Companion simulation and film breadcrumb" data-aria-en="Companion simulation and film breadcrumb" data-aria-es="Simulación compañera y ruta al documental">
            <span class="tp-kicker" data-en="Companion Simulation &amp; Film Breadcrumb" data-es="Simulación Compañera y Ruta al Documental">Companion Simulation &amp; Film Breadcrumb</span>
            <p data-en="This monograph pairs directly with Shots 3 &amp; 4 of &quot;What Survives the Fire&quot;. Download the zero-dependency simulator to run the Derrick Skyrmion check, twin-stiffness symmetry, ASCII √47 spiral, and 3D .ply funnel locally." data-es="Esta monografía se enlaza directamente con las Tomas 3 y 4 de «Lo que Sobrevive al Fuego». Descarga el simulador sin dependencias para ejecutar el chequeo Skyrmion de Derrick, la simetría de rigidez gemela, la espiral √47 en ASCII y el embudo 3D .ply en local.">This monograph pairs directly with Shots 3 &amp; 4 of &quot;What Survives the Fire&quot;. Download the zero-dependency simulator to run the Derrick Skyrmion check, twin-stiffness symmetry, ASCII √47 spiral, and 3D .ply funnel locally.</p>
            <pre class="tp-code-block" tabindex="0" role="region" aria-label="Commands to run" data-aria-en="Commands to run" data-aria-es="Comandos para correr"><code>python space_frontier_sim.py --shot 4 --export-ply sqrt47_spiral.ply</code></pre>
            <p class="tp-space-crumb-links">
              <a class="tp-text-link" href="{sim_href}" download="space_frontier_sim.py" data-en="Download space_frontier_sim.py ↓" data-es="Descargar space_frontier_sim.py ↓">Download space_frontier_sim.py ↓</a>
              <span aria-hidden="true"> · </span>
              <a class="tp-text-link" href="../#space-film" data-en="Film stage (#space-film) →" data-es="Escenario del documental (#space-film) →">Film stage (#space-film) →</a>
              <span aria-hidden="true"> · </span>
              <a class="tp-text-link" href="../#space-sim-lab" data-en="All simulation modes →" data-es="Todos los modos →">All simulation modes →</a>
              <span aria-hidden="true"> · </span>
              <a class="tp-text-link" href="https://github.com/senseiewok/informatico.ai/tree/main/simulations" target="_blank" rel="noopener noreferrer" data-en="GitHub simulations/ →" data-es="GitHub simulations/ →">GitHub simulations/ →</a>
            </p>
          </aside>
          <ul class="tp-sources-list">
{cites_html}
          </ul>
          <nav class="tp-space-back-nav" aria-label="Space navigation" data-aria-en="Space navigation" data-aria-es="Navegación de Espacio">
            <a class="tp-text-link" href="../" data-en="← All Space &amp; Cosmos" data-es="← Todo Espacio y Cosmos">← All Space &amp; Cosmos</a>
            <a class="tp-text-link" href="../../timegravity/t09/" data-en="Related: T.09 Horizon Ringdown →" data-es="Relacionado: T.09 Oscilación del Horizonte →">Related: T.09 Horizon Ringdown →</a>
            <a class="tp-text-link" href="../{STARFLIGHT_SLUG}/" data-en="S.03 The rainbow a starship would not see →" data-es="S.03 El arcoíris que una nave no vería →">S.03 The rainbow a starship would not see →</a>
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


def render_lunar_plate_svg(lang: str = "en") -> str:
    """Deterministic inline SVG cross-section of S.02 funicular habitat, farming wing, MRE & 1/6-g rover."""
    es = lang == "es"
    aria_en = "Cross-section diagram of a sintered regolith funicular lunar vault, decoupled inner pressure bladder, farming wing, MRE oxygen reactor, and 1/6-g wheel-hopper rover."
    aria_es = "Diagrama en corte de una bóveda lunar funicular de regolito sinterizado, vejiga de presión interior desacoplada, ala de cultivo, reactor MRE y vehículo 1/6 g."
    aria = aria_es if es else aria_en
    outer_pts = []
    inner_pts = []
    for i in range(41):
        u = -1.0 + 2.0 * (i / 40.0)
        x = 290.0 + u * 165.0
        yi = 248.0 - 122.0 * (1.0 - u * u)
        yo = yi - 42.0
        inner_pts.append(f"{'M' if i == 0 else 'L'}{x:.1f},{yi:.1f}")
        outer_pts.append(f"{'M' if i == 0 else 'L'}{x:.1f},{yo:.1f}")
    return f"""      <svg class="tp-space-plate-svg" viewBox="0 0 760 320" role="img" aria-label="{B.esc(aria)}" data-aria-en="{B.esc(aria_en)}" data-aria-es="{B.esc(aria_es)}">
        <rect x="0" y="0" width="760" height="320" class="tp-space-svg-bg"/>
        <rect x="18" y="18" width="724" height="284" class="tp-space-svg-panel"/>
        <line x1="36" y1="248" x2="724" y2="248" class="tp-space-svg-axis"/>
        <rect x="52" y="152" width="52" height="96" class="tp-space-svg-bar-muted"/>
        <rect x="58" y="180" width="40" height="18" class="tp-space-svg-accent-dot"/>
        <path d="{' '.join(outer_pts)}" fill="none" class="tp-space-svg-curve"/>
        <path d="{' '.join(inner_pts)}" fill="none" class="tp-space-svg-limit"/>
        <rect x="492" y="172" width="108" height="76" class="tp-space-svg-bar-mid"/>
        <rect x="630" y="210" width="66" height="26" class="tp-space-svg-bar"/>
        <circle cx="644" cy="240" r="9" class="tp-space-svg-dot"/>
        <circle cx="682" cy="240" r="9" class="tp-space-svg-dot"/>
        <text x="78" y="140" text-anchor="middle" class="tp-space-svg-mono-sm">MRE</text>
        <text x="290" y="64" text-anchor="middle" class="tp-space-svg-kicker" data-en="2.5 m sintered regolith · Σ = 450 g/cm²" data-es="2.5 m regolito sinterizado · Σ = 450 g/cm²">2.5 m sintered regolith · Σ = 450 g/cm²</text>
        <text x="290" y="226" text-anchor="middle" class="tp-space-svg-mono-sm" data-en="Bladder 68 kPa &gt; q_reg 7.31 kPa" data-es="Vejiga 68 kPa &gt; q_reg 7.31 kPa">Bladder 68 kPa &gt; q_reg 7.31 kPa</text>
        <text x="546" y="160" text-anchor="middle" class="tp-space-svg-mono-sm" data-en="Crop Vault" data-es="Invernadero">Crop Vault</text>
        <text x="663" y="198" text-anchor="middle" class="tp-space-svg-mono-sm" data-en="1/6-g Rover" data-es="Vehículo 1/6 g">1/6-g Rover</text>
        <text x="36" y="282" class="tp-space-svg-mono" data-en="Educational parametric cross-section · 8-body 2-manifold GLB/3MF kit included" data-es="Corte paramétrico educativo · Kit CAD GLB/3MF de 8 cuerpos cerrados incluido">Educational parametric cross-section · 8-body 2-manifold GLB/3MF kit included</text>
      </svg>"""


def render_lunar_monograph(catalog: dict, lang: str = "en") -> str:
    rel = "../.."
    es = lang == "es"
    t_en, d_en, t_es, d_es = LUNAR_SEO
    seo_t, seo_d = (t_es, d_es) if es else (t_en, d_en)
    canon = B.page_url(LUNAR_PATH, lang)
    space_name = B.PILLAR_NAV_LABELS["space"][es]
    headline = "Base en el Polo Sur Lunar, Oxígeno ISRU, Bóvedas y Movilidad 1/6 g" if es else "Lunar South Pole Base, Oxygen ISRU, Funicular Vaults & 1/6-g Mobility"
    image = "https://informatico.ai/plates/s02.png"
    ld = B._ld(
        "ScholarlyArticle",
        headline,
        seo_d,
        canon,
        lang,
        image=image,
        date_published=LUNAR_DATE,
        date_modified=LUNAR_MODIFIED,
        crumbs=[(B.BRAND, B.page_url("", lang)), (space_name, B.page_url("space/", lang)), (headline, canon)],
    )
    head = B.render_head(seo_t, seo_d, LUNAR_PATH, "article", image, rel, rel, ld, lang)
    # to_spanish_static() prepends one extra "../" to relative links on ES-MX pages
    cad_base = f"../../space/{LUNAR_SLUG}/files/" if es else "./files/"
    sim_href = "../../space/files/space_frontier_sim.py.txt" if es else "../files/space_frontier_sim.py.txt"

    cite_lis = []
    for auth_en, auth_es, ref, desc_en, desc_es in LUNAR_CITES:
        ref_html = B.linkify_citations(B.esc(ref))
        lead_html = f'<span data-en="{B.esc(auth_en)}" data-es="{B.esc(auth_es)}">{B.esc(auth_en)}</span>'
        tail_html = f' — <span data-en="{B.esc(desc_en)}" data-es="{B.esc(desc_es)}">{B.esc(desc_en)}</span>'
        cite_lis.append(f"          <li>{lead_html}{ref_html}{tail_html}</li>")
    cites_html = "\n".join(cite_lis)

    page = f"""{head}
<body class="tp-body tp-page-folio tp-page-space">
{B.render_masthead(rel, "space", lang)}
{B.render_contents_dialog(rel, catalog, active_slug=LUNAR_SLUG, active_pillar="space")}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="Breadcrumb" data-aria-en="Breadcrumb" data-aria-es="Ruta de navegación">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../../">Informatico.ai</a></li>
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../" data-en="Space &amp; Cosmos" data-es="Espacio y Cosmos">Space &amp; Cosmos</a></li>
        <li class="tp-crumb-item" aria-current="page">S.02</li>
      </ol>
    </nav>

    <article class="tp-layout">
      <div class="tp-main">
        <section class="tp-hero">
          <p class="tp-kicker" data-en="S.02 · Space &amp; Cosmos · Living Systems Monograph" data-es="S.02 · Espacio y Cosmos · Monografía de Sistemas">S.02 · Space &amp; Cosmos · Living Systems Monograph</p>
          <h1 class="tp-h1" data-en="Lunar South Pole Base, Oxygen ISRU, Funicular Vaults &amp; 1/6-g Mobility" data-es="Base en el Polo Sur Lunar, Oxígeno ISRU, Bóvedas y Movilidad 1/6 g">Lunar South Pole Base, Oxygen ISRU, Funicular Vaults &amp; 1/6-g Mobility</h1>
          <p class="tp-standfirst" data-en="Four coupled systems govern survival on a polar crater rim: pulling oxygen out of rock, shielding pressurized air under weak gravity, dumping greenhouse heat into vacuum, and keeping wheels planted across sunlit crests." data-es="Cuatro sistemas acoplados gobiernan la vida en el borde de un cráter polar: extraer oxígeno de la roca, blindar aire presurizado bajo baja gravedad, expulsar calor del invernadero al vacío y mantener las ruedas pegadas a las crestas.">Four coupled systems govern survival on a polar crater rim: pulling oxygen out of rock, shielding pressurized air under weak gravity, dumping greenhouse heat into vacuum, and keeping wheels planted across sunlit crests.</p>

          <aside class="tp-space-epistemic-banner" aria-label="Educational engineering boundary" data-aria-en="Educational engineering boundary" data-aria-es="Frontera educativa de ingeniería">
            <strong data-en="Educational Engineering Boundary — read first:" data-es="Frontera Educativa de Ingeniería — leer primero:">Educational Engineering Boundary — read first:</strong>
            <span data-en="Educational parametric systems model and geometric CAD kit — nothing on this page is certified for flight, structural, pressure-vessel, radiation-protection, or life-support design. The eleven peer-reviewed papers below establish methods, mechanisms, and engineering paradigms; all numeric defaults and slider values are explicit first-principles stoichiometry or parametric design inputs." data-es="Modelo educativo paramétrico de sistemas y kit CAD geométrico — nada en esta página está certificado para vuelo, diseño estructural, recipientes a presión, protección radiológica ni soporte vital. Los once artículos citados respaldan métodos, mecanismos y paradigmas; todos los valores de referencia y controles son entradas paramétricas educativas.">Educational parametric systems model and geometric CAD kit — nothing on this page is certified for flight, structural, pressure-vessel, radiation-protection, or life-support design. The eleven peer-reviewed papers below establish methods, mechanisms, and engineering paradigms; all numeric defaults and slider values are explicit first-principles stoichiometry or parametric design inputs.</span>
          </aside>
        </section>

        <section class="tp-prose" aria-labelledby="s02-pace1-heading">
          <h2 id="s02-pace1-heading" data-en="I · Why gravity changes the rules on a polar ridge" data-es="I · Por qué la gravedad cambia las reglas en una cresta polar">I · Why gravity changes the rules on a polar ridge</h2>
          <p class="tp-dropcap" data-en="Stand on the 21-kilometer rim of Shackleton Crater near the lunar south pole and the sun moves sideways instead of overhead. Long shadows sweep across basalt ridges while permanently dark crater floors sit beside near-continuous sunlit peaks. Every engineering habit borrowed from Earth flips upside down here. Regolith weighs one-sixth as much, so piling 2.5 meters of sintered dust on a roof gives heavy radiation shielding yet barely presses down against cabin air pressure. Meanwhile, there is no breeze to carry away heat from indoor plant LEDs, and a rover cresting a crater ridge can lose wheel grip at modest highway speeds." data-es="Párate en el borde de 21 kilómetros del cráter Shackleton cerca del polo sur lunar y verás al Sol moverse de lado en lugar de subir. Largas sombras barren las crestas mientras el fondo perpetuamente oscuro descansa junto a cumbres casi siempre iluminadas. Aquí cada hábito terrestre se invierte. El regolito pesa la sexta parte, así que apilar 2.5 metros de polvo sinterizado protege contra radiación pero apenas compensa la presión del aire interior. No existe viento que enfríe las lámparas del invernadero y un vehículo puede perder agarre en una cresta a velocidades modestas.">Stand on the 21-kilometer rim of Shackleton Crater near the lunar south pole and the sun moves sideways instead of overhead. Long shadows sweep across basalt ridges while permanently dark crater floors sit beside near-continuous sunlit peaks. Every engineering habit borrowed from Earth flips upside down here. Regolith weighs one-sixth as much, so piling 2.5 meters of sintered dust on a roof gives heavy radiation shielding yet barely presses down against cabin air pressure. Meanwhile, there is no breeze to carry away heat from indoor plant LEDs, and a rover cresting a crater ridge can lose wheel grip at modest highway speeds.</p>

          <div class="tp-plain-bridge-box">
            <span class="tp-kicker" data-en="In plain words" data-es="En palabras sencillas">In plain words</span>
            <p data-en="Breathable oxygen sits locked inside dusty lunar rocks as metal oxides. Heating ilmenite with recycled hydrogen pulls out one oxygen atom per molecule, while molten regolith electrolysis breaks wider silicate rock directly at higher temperature. Above ground, the cabin acts like a tough fabric balloon hidden inside an arched stone shell — the balloon holds air tension while the sintered stone arch only carries its own downward weight. Inside a farming wing, plants trade light for food and oxygen, yet almost all lamp electricity turns into warm water vapor and heat that must glow away into space through radiator panels. Out on the slopes, weak gravity lets a rover leap further, yet also lifts its wheels off rounded ridges much sooner." data-es="El oxígeno respirable vive atrapado dentro de rocas lunares en forma de óxidos metálicos. Calentar ilmenita con hidrógeno reciclado extrae un átomo de oxígeno por molécula, mientras la electrólisis de regolito fundido descompone silicatos a mayor temperatura. En la superficie, la cabina funciona como un globo resistente dentro de una bóveda de piedra: el globo soporta la tensión del aire y el arco sinterizado solo carga su propio peso. En el invernadero, casi toda la electricidad de las lámparas termina como calor que debe irradiarse al vacío mediante paneles. En las pendientes, la baja gravedad permite saltos más largos pero también despega las ruedas de las crestas mucho antes.">Breathable oxygen sits locked inside dusty lunar rocks as metal oxides. Heating ilmenite with recycled hydrogen pulls out one oxygen atom per molecule, while molten regolith electrolysis breaks wider silicate rock directly at higher temperature. Above ground, the cabin acts like a tough fabric balloon hidden inside an arched stone shell — the balloon holds air tension while the sintered stone arch only carries its own downward weight. Inside a farming wing, plants trade light for food and oxygen, yet almost all lamp electricity turns into warm water vapor and heat that must glow away into space through radiator panels. Out on the slopes, weak gravity lets a rover leap further, yet also lifts its wheels off rounded ridges much sooner.</p>
          </div>

          <figure class="tp-distill-figure">
{render_lunar_plate_svg(lang)}
            <figcaption data-en="Plate S.02-A · Parametric cross-section pairing an MRE oxygen reactor, decoupled sintered-regolith funicular habitat vault (Σ = 450 g/cm²), closed-loop crop wing, and 1/6-g wheel-hopper rover. Schematic educational illustration." data-es="Lámina S.02-A · Corte paramétrico que integra un reactor MRE de oxígeno, bóveda funicular de regolito sinterizado desacoplada (Σ = 450 g/cm²), ala de cultivo cerrada y vehículo 1/6 g. Ilustración educativa esquemática.">Plate S.02-A · Parametric cross-section pairing an MRE oxygen reactor, decoupled sintered-regolith funicular habitat vault (Σ = 450 g/cm²), closed-loop crop wing, and 1/6-g wheel-hopper rover. Schematic educational illustration.</figcaption>
          </figure>
        </section>

        <section class="tp-playground" data-playground-slug="{LUNAR_SLUG}" data-playground-pillar="space" data-playground-mode="svg" aria-labelledby="s02-pg-heading">
          <div class="tp-pg-head">
            <span class="tp-kicker" data-en="II · Interactive 2D &amp; 3D Lunar Systems Lab" data-es="II · Laboratorio Lunar Interactivo 2D y 3D">II · Interactive 2D &amp; 3D Lunar Systems Lab</span>
            <h2 id="s02-pg-heading" class="tp-h2" data-en="Test ISRU oxygen, funicular uplift, farming radiators, and 1/6-g lift-off" data-es="Prueba oxígeno ISRU, levantamiento funicular, radiadores y despegue a 1/6 g">Test ISRU oxygen, funicular uplift, farming radiators, and 1/6-g lift-off</h2>
          </div>
          <div class="tp-pg-frame">
            <div class="tp-pg-svg-host"></div>
          </div>
          <div class="tp-pg-bar" role="toolbar" aria-label="Lunar systems controls" data-aria-en="Lunar systems controls" data-aria-es="Controles de sistemas lunares"></div>
          <p class="tp-pg-insight" role="status" aria-live="polite" aria-atomic="true"></p>
          <p class="tp-space-pg-note" data-en="3D Lunar Base &amp; Rover CAD renders a procedural WebGL2 view matching the 8-body 2-manifold kit (habitat vault, farming wing, MRE reactor, polar solar fins, and 1/6-g rover) under low polar sunlight, with the rover hopping as it would at 6 m/s and 35° (20.8 m)." data-es="La vista 3D muestra una escena procedural WebGL2 alineada con el kit CAD de 8 cuerpos cerrados (bóvedas, reactor MRE, aletas solares polares y vehículo 1/6 g) bajo la luz baja del Sol polar, con el vehículo saltando como lo haría a 6 m/s y 35° (20.8 m).">3D Lunar Base &amp; Rover CAD renders a procedural WebGL2 view matching the 8-body 2-manifold kit (habitat vault, farming wing, MRE reactor, polar solar fins, and 1/6-g rover) under low polar sunlight, with the rover hopping as it would at 6 m/s and 35° (20.8 m).</p>
        </section>

        <section class="tp-prose" aria-labelledby="s02-eq-heading">
          <h2 id="s02-eq-heading" data-en="III · Coupled equations &amp; parametric defaults" data-es="III · Ecuaciones acopladas y valores paramétricos">III · Coupled equations &amp; parametric defaults</h2>
          <p data-en="Oxygen ISRU compares pure ilmenite reduction (FeTiO₃ + H₂ → Fe + TiO₂ + H₂O, followed by electrolysis recycling H₂), whose exact reducible oxygen mass fraction is 15.999 / 151.709 = 10.546 wt%, against molten regolith electrolysis (MRE) acting on bulk silicate oxides (f_O,bulk = 0.43 parametric input). Polar array sizing scales continuous demand by eclipse buffering: P_array = P_avg [1 + (1 − η_illum)(1/η_rt − 1)] / η_illum." data-es="El módulo ISRU compara la reducción de ilmenita (FeTiO₃ + H₂ → Fe + TiO₂ + H₂O, reciclando H₂ por electrólisis), cuya fracción exacta de oxígeno reducible es 15.999 / 151.709 = 10.546%, frente a la electrólisis de regolito fundido (MRE) sobre silicatos (f_O,bulk = 0.43 paramétrico). La potencia solar polar escala la demanda con el amortiguamiento de eclipses.">Oxygen ISRU compares pure ilmenite reduction (FeTiO₃ + H₂ → Fe + TiO₂ + H₂O, followed by electrolysis recycling H₂), whose exact reducible oxygen mass fraction is 15.999 / 151.709 = 10.546 wt%, against molten regolith electrolysis (MRE) acting on bulk silicate oxides (f_O,bulk = 0.43 parametric input). Polar array sizing scales continuous demand by eclipse buffering: P_array = P_avg [1 + (1 − η_illum)(1/η_rt − 1)] / η_illum.</p>
          <p data-en="In pure dead-load funicular arch equilibrium z(x) = f(1 − 4x²/L²), lunar gravity g_Moon cancels out of the arch shape while scaling the horizontal thrust H₀ = qL²/(8f). Yet against gravity-independent cabin pressure (68 kPa parametric), 2.5 m of 1800 kg/m³ sintered regolith supplies Σ = 450 g/cm² radiation mass while weighing only q_reg = 7.3125 kPa — demonstrating why a separate inner tensile bladder (Cesaretti 2014 paradigm) keeps the outer shell purely compressive inside Heyman's middle-third kern |e| ≤ t/6." data-es="En equilibrio funicular por peso propio z(x) = f(1 − 4x²/L²), g_Moon se cancela en la forma del arco y escala el empuje horizontal H₀ = qL²/(8f). Frente a 68 kPa de presión interior, 2.5 m de regolito a 1800 kg/m³ aportan Σ = 450 g/cm² de blindaje pero solo q_reg = 7.3125 kPa de peso, exigiendo desacoplar la vejiga de tensión interior.">In pure dead-load funicular arch equilibrium z(x) = f(1 − 4x²/L²), lunar gravity g_Moon cancels out of the arch shape while scaling the horizontal thrust H₀ = qL²/(8f). Yet against gravity-independent cabin pressure (68 kPa parametric), 2.5 m of 1800 kg/m³ sintered regolith supplies Σ = 450 g/cm² radiation mass while weighing only q_reg = 7.3125 kPa — demonstrating why a separate inner tensile bladder (Cesaretti 2014 paradigm) keeps the outer shell purely compressive inside Heyman's middle-third kern |e| ≤ t/6.</p>
          <p data-en="Closed-loop farming traps transpiration latent heat inside the cabin through internal condensation, so vacuum radiators must dump full LED electrical load plus crew heat minus stored biomass enthalpy: Q_rej = P_LED + Q_crew − m_bio ΔH_bio, with area A_rad = Q_rej / [η_fin F_space ε σ (T_rad⁴ − T_sink⁴)]. On curved slopes of radius R_crest, centrifugal unloading reduces normal load N_w(v) = max(0, (m/N_w)(g_Moon cos θ − v²/R_crest)), hitting zero rolling traction at crest lift-off speed v_crit = √(g_Moon R_crest cos θ)." data-es="El cultivo cerrado retiene el calor latente de transpiración al condensar agua dentro de la cabina, por lo que los radiadores en vacío disipan Q_rej = P_LED + Q_crew − m_bio ΔH_bio. En crestas de radio R_crest, la descarga centrífuga anula la carga normal y la tracción en la velocidad crítica de despegue v_crit = √(g_Moon R_crest cos θ).">Closed-loop farming traps transpiration latent heat inside the cabin through internal condensation, so vacuum radiators must dump full LED electrical load plus crew heat minus stored biomass enthalpy: Q_rej = P_LED + Q_crew − m_bio ΔH_bio, with area A_rad = Q_rej / [η_fin F_space ε σ (T_rad⁴ − T_sink⁴)]. On curved slopes of radius R_crest, centrifugal unloading reduces normal load N_w(v) = max(0, (m/N_w)(g_Moon cos θ − v²/R_crest)), hitting zero rolling traction at crest lift-off speed v_crit = √(g_Moon R_crest cos θ).</p>
          <div class="tp-essay-table-wrap">
            <table class="tp-telemetry-benchmark-table">
              <thead>
                <tr>
                  <th data-en="Subsystem" data-es="Subsistema">Subsystem</th>
                  <th data-en="Baseline output (computed)" data-es="Salida base (calculada)">Baseline output (computed)</th>
                  <th data-en="Key parametric input" data-es="Entrada paramétrica">Key parametric input</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td data-en="ISRU Oxygen (MRE vs H₂)" data-es="Oxígeno ISRU (MRE vs H₂)">ISRU Oxygen (MRE vs H₂)</td>
                  <td><code>35.78 vs 2634.0 kg/day · 8.04 kW</code></td>
                  <td data-en="10 kg O₂/d, 8% ilmenite, 86% sun" data-es="10 kg O₂/d, 8% ilmenita, 86% sol">10 kg O₂/d, 8% ilmenite, 86% sun</td>
                </tr>
                <tr>
                  <td data-en="Funicular Vault &amp; Shield" data-es="Bóveda Funicular y Blindaje">Funicular Vault &amp; Shield</td>
                  <td><code>Σ = 450 g/cm² · q = 7.31 kPa</code></td>
                  <td data-en="h = 2.5 m, ρ = 1800 kg/m³, P = 68 kPa" data-es="h = 2.5 m, ρ = 1800 kg/m³, P = 68 kPa">h = 2.5 m, ρ = 1800 kg/m³, P = 68 kPa</td>
                </tr>
                <tr>
                  <td data-en="Farming &amp; Vacuum Radiator" data-es="Cultivo y Radiador en Vacío">Farming &amp; Vacuum Radiator</td>
                  <td><code>O₂ 100% · kcal 80% · 205.1 m²</code></td>
                  <td data-en="4 crew, 160 m² LED canopy, F_space = 0.72" data-es="4 trip., 160 m² dosel LED, F_space = 0.72">4 crew, 160 m² LED canopy, F_space = 0.72</td>
                </tr>
                <tr>
                  <td data-en="1/6-g Wheel-Hopper Mobility" data-es="Movilidad 1/6 g">1/6-g Wheel-Hopper Mobility</td>
                  <td><code>v_crit = 6.69 m/s · hop 20.8 m</code></td>
                  <td data-en="m = 1600 kg, R_crest = 28 m, θ = 10°" data-es="m = 1600 kg, R_crest = 28 m, θ = 10°">m = 1600 kg, R_crest = 28 m, θ = 10°</td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <section class="tp-prose" aria-labelledby="s02-cad-heading">
          <h2 id="s02-cad-heading" data-en="IV · Download the 8-body closed 2-manifold CAD kit (CC0)" data-es="IV · Descarga el kit CAD de 8 cuerpos cerrados (CC0)">IV · Download the 8-body closed 2-manifold CAD kit (CC0)</h2>
          <p data-en="Generated purely with Python's standard library and checked for watertight 2-manifold closure (8 disjoint genus-0 bodies, Euler χ = 2 each, total χ = 16, positive signed volume, zero bad edges, 32.6 KiB total). Educational conceptual geometry — not flight or structural hardware." data-es="Generado solo con la librería estándar de Python y revisado como 2-variedad cerrada (8 cuerpos disjuntos de género 0, χ = 2 cada uno, total χ = 16, volumen positivo, cero aristas defectuosas, 32.6 KiB). Geometría educativa conceptual.">Generated purely with Python's standard library and checked for watertight 2-manifold closure (8 disjoint genus-0 bodies, Euler χ = 2 each, total χ = 16, positive signed volume, zero bad edges, 32.6 KiB total). Educational conceptual geometry — not flight or structural hardware.</p>
          <ul class="tp-sources-list">
            <li><a class="tp-text-link" href="{cad_base}lunar_base_rover_kit.glb" download data-en="lunar_base_rover_kit.glb (23.9 KB · glTF 2.0, Y-up meters)" data-es="lunar_base_rover_kit.glb (23.9 KB · glTF 2.0, metros Y arriba)">lunar_base_rover_kit.glb (23.9 KB · glTF 2.0, Y-up meters)</a></li>
            <li><a class="tp-text-link" href="{cad_base}lunar_base_rover_kit.3mf" download data-en="lunar_base_rover_kit.3mf (7.5 KB · 3MF, Z-up millimeters)" data-es="lunar_base_rover_kit.3mf (7.5 KB · 3MF, milímetros Z arriba)">lunar_base_rover_kit.3mf (7.5 KB · 3MF, Z-up millimeters)</a></li>
            <li><a class="tp-text-link" href="{cad_base}manifest.json" download data-en="manifest.json (SHA-256 digests, per-body Euler &amp; volume stats)" data-es="manifest.json (resúmenes SHA-256 y estadísticas Euler por cuerpo)">manifest.json (SHA-256 digests, per-body Euler &amp; volume stats)</a></li>
          </ul>
          <pre class="tp-code-block" tabindex="0" role="region" aria-label="Commands to run" data-aria-en="Commands to run" data-aria-es="Comandos para correr"><code>python -X utf8 skills/space/lunar-base-oxygen-vaults-mobility/verify_space_lunar_base_oxygen_vaults_mobility.py
python -X utf8 skills/space/lunar-base-oxygen-vaults-mobility/verify_space_lunar_base_oxygen_vaults_mobility.py --planted-defect</code></pre>
          <aside class="tp-space-crumb-callout" aria-label="Paired synodic-month simulation breadcrumb" data-aria-en="Paired synodic-month simulation breadcrumb" data-aria-es="Ruta a la simulación sinódica">
            <span class="tp-kicker" data-en="Paired 720-Hour Synodic Simulation" data-es="Simulación Sinódica Emparejada de 720 Horas">Paired 720-Hour Synodic Simulation</span>
            <p data-en="Run the coupled 720-hour Shackleton sunlit/eclipse battery cycle, MRE vs. ilmenite oxygen balance, Heyman vault kern, and Bekker 1/6-g mobility check locally, then export a standalone summary SVG." data-es="Ejecuta en local el ciclo solar/eclipse de 720 horas en Shackleton, el balance de oxígeno MRE frente a ilmenita, el núcleo funicular de Heyman y la movilidad Bekker 1/6 g, y exporta una gráfica SVG.">Run the coupled 720-hour Shackleton sunlit/eclipse battery cycle, MRE vs. ilmenite oxygen balance, Heyman vault kern, and Bekker 1/6-g mobility check locally, then export a standalone summary SVG.</p>
            <pre class="tp-code-block" tabindex="0" role="region" aria-label="Commands to run" data-aria-en="Commands to run" data-aria-es="Comandos para correr"><code>python space_frontier_sim.py --mode lunar --export-svg lunar_synodic_month.svg</code></pre>
            <p class="tp-space-crumb-links">
              <a class="tp-text-link" href="{sim_href}" download="space_frontier_sim.py" data-en="Download space_frontier_sim.py ↓" data-es="Descargar space_frontier_sim.py ↓">Download space_frontier_sim.py ↓</a>
              <span aria-hidden="true"> · </span>
              <a class="tp-text-link" href="../#space-sim-lab" data-en="Space Simulation Lab (#space-sim-lab) →" data-es="Laboratorio Espacial (#space-sim-lab) →">Space Simulation Lab (#space-sim-lab) →</a>
              <span aria-hidden="true"> · </span>
              <a class="tp-text-link" href="https://github.com/senseiewok/informatico.ai/tree/main/simulations" target="_blank" rel="noopener noreferrer" data-en="GitHub simulations/ →" data-es="GitHub simulations/ →">GitHub simulations/ →</a>
            </p>
          </aside>
        </section>

        <section class="tp-prose" aria-labelledby="s02-sources-heading">
          <h2 id="s02-sources-heading" data-en="V · Primary literature (methods &amp; paradigms)" data-es="V · Literatura primaria (métodos y paradigmas)">V · Primary literature (methods &amp; paradigms)</h2>
          <ul class="tp-sources-list">
{cites_html}
          </ul>
          <nav class="tp-space-back-nav" aria-label="Space navigation" data-aria-en="Space navigation" data-aria-es="Navegación de Espacio">
            <a class="tp-text-link" href="../" data-en="← All Space &amp; Cosmos" data-es="← Todo Espacio y Cosmos">← All Space &amp; Cosmos</a>
            <a class="tp-text-link" href="../{MONOGRAPH_SLUG}/" data-en="← S.01 √47 Collapse Spiral" data-es="← S.01 Espiral √47">← S.01 √47 Collapse Spiral</a>
            <a class="tp-text-link" href="../{STARFLIGHT_SLUG}/" data-en="S.03 The rainbow a starship would not see →" data-es="S.03 El arcoíris que una nave no vería →">S.03 The rainbow a starship would not see →</a>
          </nav>
        </section>
      </div>

      <aside class="tp-rail" aria-label="Margin notes" data-aria-en="Margin notes" data-aria-es="Notas al margen">
        <div class="tp-rail-note">
          <div class="tp-sidenote">
            <span class="tp-kicker" data-en="Key ratios" data-es="Razones clave">Key ratios</span>
            <p data-en="FeTiO₃ reducible O = 10.546 wt% · Σ = 450 g/cm² · q_reg = 7.3125 kPa vs P_hab = 68 kPa · v_crit = 6.69 m/s on R = 28 m, 10° crest." data-es="O reducible en FeTiO₃ = 10.546% · Σ = 450 g/cm² · q_reg = 7.3125 kPa vs P_hab = 68 kPa · v_crit = 6.69 m/s en cresta R = 28 m, 10°.">FeTiO₃ reducible O = 10.546 wt% · Σ = 450 g/cm² · q_reg = 7.3125 kPa vs P_hab = 68 kPa · v_crit = 6.69 m/s on R = 28 m, 10° crest.</p>
          </div>
        </div>
        <div class="tp-rail-note">
          <div class="tp-spec-plate">
            <span class="tp-kicker" data-en="Planted defect" data-es="Defecto plantado">Planted defect</span>
            <p data-en="Removing inner bladder decoupling creates +60.69 kPa net tensile uplift and pushes |e| to 0.202 m (&gt; t/6 = 0.120 m), failing the verifier." data-es="Quitar la vejiga interior crea +60.69 kPa de levantamiento neto y lleva |e| a 0.202 m (&gt; t/6 = 0.120 m), haciendo fallar el verificador.">Removing inner bladder decoupling creates +60.69 kPa net tensile uplift and pushes |e| to 0.202 m (&gt; t/6 = 0.120 m), failing the verifier.</p>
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


PAGE_RENDERERS = {MONOGRAPH_SLUG: render_monograph, LUNAR_SLUG: render_lunar_monograph, STARFLIGHT_SLUG: render_starflight}


def write_pages(catalog: dict | None = None) -> list[Path]:
    if catalog is None:
        catalog = B.update_catalogs()
    B.write_contents_index_module(catalog)
    res = ROOT / "src"
    es_root = res / B.ES_PREFIX.strip("/")
    written: list[Path] = []

    sim_src = ROOT / "simulations" / "space_frontier_sim.py"
    sim_dst = res / "space" / "files" / "space_frontier_sim.py.txt"
    if sim_src.is_file():
        sim_dst.parent.mkdir(parents=True, exist_ok=True)
        sim_dst.write_bytes(sim_src.read_bytes())

    for lang, base in (("en", res / "space"), ("es", es_root / "space")):
        base.mkdir(parents=True, exist_ok=True)
        hub = render_space_hub(catalog, lang)
        hub_path = base / "index.html"
        hub_path.write_text(B.to_spanish_static(hub) if lang == "es" else hub, encoding="utf-8", newline="\n")
        written.append(hub_path)

        for sp in SPACE_FOLIOS:
            mdir = base / sp["slug"]
            mdir.mkdir(parents=True, exist_ok=True)
            mono = PAGE_RENDERERS[sp["slug"]](catalog, lang)
            mono_path = mdir / "index.html"
            mono_path.write_text(B.to_spanish_static(mono) if lang == "es" else mono, encoding="utf-8", newline="\n")
            written.append(mono_path)

    return written


if __name__ == "__main__":
    cat = B.update_catalogs()
    paths = write_pages(cat)
    print(f"PASS: Built {len(paths)} Space & Cosmos pages (EN/ES-MX).")
