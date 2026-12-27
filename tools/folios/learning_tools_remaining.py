#!/usr/bin/env python3
"""Law 25: Cognitive-Science Learning Architecture metadata for remaining Informatico.ai tracks:
  - Time & Gravity (T.01-T.13, 13 folios)
  - Cross-Scale Essays (24 essays)
  - Toolchain Methodology Guides (proof-observatory, ai-loop)

All Spanish (`*_es`) prompts strictly use natural Mexico City `tú`-form Spanish (`es-MX`).
"""
from __future__ import annotations


def _mk(slug: str, fid: str, gloss: list[tuple[str, str, str, str, str]]) -> dict:
    """One page's word list: (symbol, English term, Spanish term, plain English, plain Spanish) for each word."""
    return {
        "slug": slug,
        "folio_id": fid,
        "glossary": [
            {"id": f"{slug}-g{i+1}", "symbol": sym, "term_en": te, "term_es": ts, "plain_en": pe, "plain_es": ps}
            for i, (sym, te, ts, pe, ps) in enumerate(gloss)
        ],
    }


# Pages with no word list written for them. They carry only their slug and print no list. To give a page one, use _mk().
NO_WORD_LIST: tuple[str, ...] = (
    # Time & Gravity (13)
    "t01",
    "t02",
    "t03",
    "t04",
    "t05",
    "t06",
    "t07",
    "t08",
    "t09",
    "t10",
    "t11",
    "t12",
    "t13",
    # Cross-Scale Essays (20)
    "barriers-pores-clocks",
    "coupled-constraints-formal-proof",
    "cycle-affinity-tur-gates",
    "damping-paradox-resonance-sieve",
    "derived-not-measured",
    "diffusive-lag-penetration-sieve",
    "embedding-winding-steric-sieve",
    "four-gate-operator-sieve",
    "islands-blinders-conditional-survival",
    "loophole-free-parallel-horizon",
    "mesoscopic-floor",
    "multipartite-witnesses-active-clocks",
    "porosity-throat-conductance-sieve",
    "schur-complements-nuisance-identifiability",
    "seven-gate-crown-sieve",
    "tensegrity-microcausality-zero-modes",
    "impedance-quarter-wave-bragg-sieve",
    "how-to-trust-this",
    "buckling-imperfection-snap-through-sieve",
    "fracture-size-effect-fatigue-sieve",
    # Toolchain guides (2)
    "proof-observatory",
    "ai-loop",
)

LEARNING_TOOLS_REMAINING: dict[str, dict] = {slug: {"slug": slug} for slug in NO_WORD_LIST}

LEARNING_TOOLS_REMAINING["bigger-cooler-cools-less"] = _mk(
    "bigger-cooler-cools-less",
    "ES.20",
    [
        ("NTU", "Size", "Tamaño", "Tube area times how easily heat crosses it, divided by the heat the air carries per degree.", "Área de tubo por la facilidad con que el calor la cruza, dividida entre el calor que lleva el aire por grado."),
        ("R", "Heat-carrying ratio", "Proporción de calor", "Heat the air carries per degree, divided by the same for the tube fluid.", "Calor que lleva el aire por grado, dividido entre el del fluido del tubo."),
        ("K", "Share closed in one row", "Parte cerrada en una fila", "How much of the gap to the tube the air closes while crossing one row.", "Cuánto de la diferencia con el tubo cierra el aire al cruzar una fila."),
        ("Lean", "Proof checker", "Revisor de demostraciones", "A program that checks each step of a mathematical argument.", "Un programa que revisa cada paso de un argumento matemático."),
    ],
)

LEARNING_TOOLS_REMAINING["satellite-that-never-set"] = _mk(
    "satellite-that-never-set",
    "ES.21",
    [
        ("E", "Height angle", "Ángulo de altura", "How far above the horizon something is. Straight up is 90 degrees.", "Qué tan arriba del horizonte está algo. Justo arriba son 90 grados."),
        ("γ", "Gap", "Separación", "The angle at the Earth's center between you and the point under the satellite.", "El ángulo, en el centro de la Tierra, entre tú y el punto debajo del satélite."),
        ("R/d", "Radius over distance", "Radio entre distancia", "The Earth's radius divided by the satellite's distance from the Earth's center.", "El radio de la Tierra dividido entre la distancia del satélite al centro."),
        ("Lean", "Proof checker", "Revisor de demostraciones", "A program that checks each step of a mathematical argument.", "Un programa que revisa cada paso de un argumento matemático."),
    ],
)

LEARNING_TOOLS_REMAINING["air-pressure-rises-as-you-climb"] = _mk(
    "air-pressure-rises-as-you-climb",
    "ES.22",
    [
        ("p", "Air pressure", "Presión del aire", "How hard the air above you presses on each square meter.", "Qué tan fuerte aprieta el aire de arriba sobre cada metro cuadrado."),
        ("T", "Temperature in kelvin", "Temperatura en kelvin", "Celsius plus 273.15. It is never below zero.", "Celsius más 273.15. Nunca es menor que cero."),
        ("hPa", "Hectopascal", "Hectopascal", "The unit on weather maps. Sea level is about 1013.", "La unidad de los mapas del tiempo. Al nivel del mar hay unos 1013."),
        ("Lean", "Proof checker", "Revisor de demostraciones", "A program that checks each step of a mathematical argument.", "Un programa que revisa cada paso de un argumento matemático."),
    ],
)

LEARNING_TOOLS_REMAINING["capillary-wicking-kelvin-hysteresis-sieve"] = _mk(
    "capillary-wicking-kelvin-hysteresis-sieve",
    "ES.24",
    [
        ("ΔP", "Young–Laplace pressure jump", "Salto de presión Young–Laplace", "2 γ cos θ / r across a spherical-cap meniscus; grows as 1/r and flips sign when θ > 90°.", "2 γ cos θ / r en un menisco esférico; crece como 1/r y cambia de signo cuando θ > 90°."),
        ("L²/t", "Lucas–Washburn rate", "Tasa de Lucas–Washburn", "Proportional to r (not 1/r) because Poiseuille conductance (r²) shrinks faster than Laplace pull (1/r) grows.", "Proporcional a r (no a 1/r) porque la conductancia de Poiseuille (r²) cae más rápido de lo que crece la succión (1/r)."),
        ("t_g", "Gravity timescale", "Escala gravitacional", "16 η γ cos θ / (ρ² g² r³); dividing radius by 4 lengthens t_g by 64×.", "16 η γ cos θ / (ρ² g² r³); dividir el radio entre 4 alarga t_g por 64×."),
        ("RH_evap", "Cohan emptying humidity", "Humedad de vaciado de Cohan", "Equals RH_cond² in an idealized smooth open cylinder with zero contact angle and zero adsorbed film.", "Equivale a RH_cond² en un cilindro abierto liso ideal con ángulo de contacto cero y sin película adsorbida."),
    ],
)
