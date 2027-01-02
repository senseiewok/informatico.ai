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
        ("ΔP", "Young–Laplace pressure jump", "Salto de presión Young–Laplace", "Cap pressure jump 2 γ cos θ / r; |ΔP| grows as 1/r and flips sign past 90°.", "Salto en el casquete 2 γ cos θ / r; |ΔP| crece como 1/r y cambia tras 90°."),
        ("L²/t", "Lucas–Washburn rate", "Tasa de Lucas–Washburn", "Wetting rate (θ < 90°): scales as r since mean-speed mobility (r²) drops faster than 1/r pull.", "Tasa humectable (θ < 90°): crece con r pues la movilidad media (r²) cae más que el jalón 1/r."),
        ("t_g", "Gravity timescale", "Tiempo gravitacional", "Gravity-slowing time (θ < 90°), 16 η γ cos θ / (ρ² g² r³); r/4 lengthens t_g 64×.", "Tiempo de freno por gravedad (θ < 90°), 16 η γ cos θ / (ρ² g² r³); r/4 alarga t_g 64×."),
        ("RH_evap", "Cohan emptying humidity", "Humedad de vaciado de Cohan", "Emptying humidity of a smooth open pore (θ = 0, no film): RH_cond², below RH_cond.", "Humedad donde vacía un poro abierto liso (θ = 0, sin película): RH_cond², menor a RH_cond."),
    ],
)

LEARNING_TOOLS_REMAINING["humid-air-cools-wet-cloth"] = _mk(
    "humid-air-cools-wet-cloth",
    "ES.25",
    [
        ("T_w", "Wet-bulb temperature", "Temperatura de bulbo húmedo", "Temperature of a wetted thermometer cooled by evaporation into passing air.", "Temperatura de un termómetro con mecha húmeda enfriado por evaporación."),
        ("w_s", "Saturation humidity ratio", "Razón de humedad de saturación", "Mass of water vapor per kilogram of dry air at saturation: rises with temperature and falls with air pressure.", "Masa de vapor por kilogramo de aire seco en saturación: sube con la temperatura y baja con la presión."),
        ("hPa", "Hectopascal", "Hectopascal", "Air pressure unit on weather maps: about 1013 at sea level and 774 in Mexico City.", "Unidad de presión en mapas del tiempo: cerca de 1013 al nivel del mar y 774 en Ciudad de México."),
        ("Le", "Lewis number", "Número de Lewis", "Ratio of thermal diffusivity to vapor diffusivity; near 0.85 to 0.9 for water vapor in air.", "Razón entre difusividad térmica y de vapor; cercana a 0.85 a 0.9 para vapor de agua en aire."),
    ],
)

LEARNING_TOOLS_REMAINING["stronger-wind-feels-warmer"] = _mk(
    "stronger-wind-feels-warmer",
    "ES.26",
    [
        ("R_t", "Cheek tissue thermal resistance", "Resistencia térmica del tejido facial", "Internal insulation between 38 °C core blood and cheek skin (0.091 m² K/W at the 95th percentile in Osczevski & Bluestein 2005).", "Aislamiento interno entre sangre profunda a 38 °C y la piel de la mejilla (0.091 m² K/W en el percentil 95 en Osczevski y Bluestein 2005)."),
        ("h_c", "Convective heat transfer coefficient", "Coeficiente de convección", "Rate of heat transfer from skin to moving air per square meter per degree; grows with wind speed rather than peaking.", "Ritmo de pérdida de calor de la piel al aire en movimiento por metro cuadrado y por grado; crece con el viento sin invertirse."),
        ("Re", "Reynolds number", "Número de Reynolds", "Dimensionless ratio of inertial air flow to viscosity across the 0.18 m face cylinder; crosses 220,000 on Mount Washington gales.", "Razón adimensional entre inercia y viscosidad del aire en el cilindro facial de 0.18 m; rebasa 220,000 en ventiscas del Monte Washington."),
        ("WCT", "Wind-chill equivalent temperature", "Temperatura equivalente por viento", "Still-walk air temperature that produces the same steady cheek skin temperature as the windy air.", "Temperatura de aire quieto al caminar que produce la misma temperatura estacionaria de mejilla que el aire con viento."),
    ],
)
