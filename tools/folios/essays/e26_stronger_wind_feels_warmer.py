# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.26 · The Formula Where Stronger Wind Feels Warmer.

Siple and Passel's (1945) wind-chill cooling factor K(v) = 10 sqrt(v) + 10.45 - v equals
35.45 - (sqrt(v) - 5)^2: a downward parabola in sqrt(v) that peaks at 25 m/s (90 km/h),
turns backwards in stronger gales, and predicts warmer-than-air values in calm freezing air.
Even the 2001 NWS/Environment Canada regression needs a clamp below 4.8 km/h that creates a
step cliff and reverses slope above 28.68 C. This module holds the steady-state two-resistance
cylindrical cheek heat balance (Kreith forced convection + ambient radiation in series with
0.091 m^2 K/W facial tissue resistance), Siple & Passel kept as the planted defect, the 2001
NWS/EC regression, and the bilingual (EN / es-MX tu-form) essay. Standard library only.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

CODE = "ES.26"
SLUG = "stronger-wind-feels-warmer"
PLATE_SLUG = "essay26"
SKILL_DIR = Path(__file__).resolve().parents[3] / "skills" / "essays" / SLUG

CORE_TEMP_C = 38.0
TISSUE_RESISTANCE_M2KW = 0.091
CHEEK_DIAMETER_M = 0.18
CHEEK_ANGLE_DEG = 50.0
WALK_SPEED_MS = 1.34
SIPLE_REF_SPEED_MS = 1.78816  # 4 mph in m/s


def _check_inputs(temp_c: float, wind_ms: float) -> None:
    if not (math.isfinite(temp_c) and -60.0 <= temp_c <= 35.0):
        raise ValueError("air temperature must be finite and between -60 and 35 degrees Celsius")
    if not (math.isfinite(wind_ms) and 0.0 <= wind_ms <= 150.0):
        raise ValueError("wind speed must be finite and between 0 and 150 m/s")


def air_properties(temp_c: float) -> tuple[float, float, float]:
    """Dry-air thermal conductivity k (W/(m K)), kinematic viscosity nu (m^2/s), and Prandtl number."""
    t_k = temp_c + 273.15
    k = 0.0241 + 7.5e-5 * temp_c
    mu = 1.716e-5 * ((t_k / 273.15) ** 1.5) * (273.15 + 110.4) / (t_k + 110.4)
    rho = 101325.0 / (287.058 * t_k)
    return k, mu / rho, 0.71


def h_conv_cheek(
    v_face_ms: float,
    t_film_c: float,
    diameter_m: float = CHEEK_DIAMETER_M,
    theta_deg: float = CHEEK_ANGLE_DEG,
) -> float:
    """Local laminar forced-convection heat transfer coefficient on a cylinder (W/(m^2 K))."""
    k, nu, pr = air_properties(t_film_c)
    re = max(v_face_ms, 1e-6) * diameter_m / nu
    return 1.14 * (k / diameter_m) * (re ** 0.5) * (pr ** 0.4) * (1.0 - (theta_deg / 90.0) ** 3)


def h_rad_ambient(t_skin_c: float, t_air_c: float, emissivity: float = 0.98) -> float:
    """Linearized radiative heat transfer coefficient between skin and ambient surroundings (W/(m^2 K))."""
    sigma = 5.670374419e-8
    ts = t_skin_c + 273.15
    ta = t_air_c + 273.15
    return emissivity * sigma * (ts * ts + ta * ta) * (ts + ta)


def _skin_temp_raw(
    temp_c: float,
    v10_ms: float,
    r_tissue: float = TISSUE_RESISTANCE_M2KW,
    t_core: float = CORE_TEMP_C,
    v_walk_ms: float = WALK_SPEED_MS,
) -> float:
    v_face = v_walk_ms + (2.0 / 3.0) * v10_ms
    ts = 0.5 * (t_core + temp_c)
    for _ in range(50):
        tf = 0.5 * (ts + temp_c)
        hc = h_conv_cheek(v_face, tf)
        hr = h_rad_ambient(ts, temp_c)
        r_ext = 1.0 / (hc + hr)
        ts = t_core - (r_tissue / (r_tissue + r_ext)) * (t_core - temp_c)
    return ts


def skin_temp_cylinder(
    temp_c: float,
    v10_ms: float,
    r_tissue: float = TISSUE_RESISTANCE_M2KW,
    t_core: float = CORE_TEMP_C,
    v_walk_ms: float = WALK_SPEED_MS,
) -> float:
    """Steady-state cheek surface temperature in the two-resistance cylinder model (degrees Celsius)."""
    _check_inputs(temp_c, v10_ms)
    return _skin_temp_raw(temp_c, v10_ms, r_tissue, t_core, v_walk_ms)


def wcet_cylinder(
    temp_c: float,
    v10_ms: float,
    r_tissue: float = TISSUE_RESISTANCE_M2KW,
    t_core: float = CORE_TEMP_C,
    v_walk_ms: float = WALK_SPEED_MS,
) -> float:
    """Equivalent calm-walk temperature matching cheek skin temperature (two-resistance cylinder)."""
    _check_inputs(temp_c, v10_ms)
    if v10_ms == 0.0:
        return temp_c
    target_ts = _skin_temp_raw(temp_c, v10_ms, r_tissue, t_core, v_walk_ms)
    lo, hi = -160.0, t_core
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if _skin_temp_raw(mid, 0.0, r_tissue, t_core, v_walk_ms) < target_ts:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def wcet_cylinder_limit(
    temp_c: float,
    r_tissue: float = TISSUE_RESISTANCE_M2KW,
    t_core: float = CORE_TEMP_C,
    v_walk_ms: float = WALK_SPEED_MS,
) -> float:
    """Asymptotic R_ext -> 0 lower limit (T_skin -> temp_c) of the two-resistance cylinder model."""
    _check_inputs(temp_c, 0.0)
    lo, hi = -160.0, t_core
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if _skin_temp_raw(mid, 0.0, r_tissue, t_core, v_walk_ms) < temp_c:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def siple_cooling_factor(wind_ms: float) -> float:
    """Siple & Passel (1945) empirical cooling factor K(v) = 10*sqrt(v) + 10.45 - v."""
    if not (math.isfinite(wind_ms) and 0.0 <= wind_ms <= 150.0):
        raise ValueError("wind speed must be finite and between 0 and 150 m/s")
    return 10.0 * math.sqrt(wind_ms) + 10.45 - wind_ms


SIPLE_K0 = siple_cooling_factor(SIPLE_REF_SPEED_MS)


def wcet_siple(temp_c: float, wind_ms: float) -> float:
    """Legacy Siple & Passel (1945) equivalent temperature referenced to 4 mph (1.788 m/s). Planted defect."""
    _check_inputs(temp_c, wind_ms)
    return 33.0 - (siple_cooling_factor(wind_ms) / SIPLE_K0) * (33.0 - temp_c)


def wcet_nws_raw(temp_c: float, v10_ms: float) -> float:
    """2001 NWS/Environment Canada operational wind-chill regression without calm clamping."""
    _check_inputs(temp_c, v10_ms)
    v_kmh = v10_ms * 3.6
    return 13.12 + 0.6215 * temp_c - 11.37 * (v_kmh ** 0.16) + 0.3965 * temp_c * (v_kmh ** 0.16)


def wcet_nws_clamped(temp_c: float, v10_ms: float) -> float:
    """2001 NWS/Environment Canada operational wind-chill regression with the standard 4.8 km/h clamp."""
    _check_inputs(temp_c, v10_ms)
    if v10_ms * 3.6 < 4.8:
        return temp_c
    return wcet_nws_raw(temp_c, v10_ms)


ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "search_words": "wind chill sensación térmica siple passel osczevski bluestein mount washington convection convección blizzard ventisca heat transfer",
    "skill_dir": SLUG,
    "verifier": "verify_essay_wind_chill.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2027-01-02",
    "published": "2027-01-02",
    "instrument": {"kind": "wind_chill_curves"},
    "instrument_kind": "wind_chill_curves",
    "kicker_en": "Cross-Scale Essay · ES.26 · Movement VII · Wind, Heat Transfer & Code",
    "kicker_es": "Ensayo entre Escalas · ES.26 · Movimiento VII · Viento, Transferencia de Calor y Código",
    "reading_time_en": "9 min read",
    "reading_time_es": "9 min de lectura",
    "seo": (
        "The Formula Where Stronger Wind Feels Warmer",
        "Cold wind strips heat from bare skin; faster wind should feel colder. A classic formula reverses at 25 m/s and warms still winter air.",
        "La Fórmula Donde el Viento Fuerte Da Menos Frío",
        "El viento frío quita calor a la piel; más viento debería sentirse más frío. Una fórmula clásica se invierte en 25 m/s y calienta la calma.",
    ),
    "title_en": "The Formula Where Stronger Wind Feels Warmer",
    "title_es": "La Fórmula Donde el Viento Fuerte Da Menos Frío",
    "standfirst_en": (
        "Step outside on a freezing morning and every gust bites harder than the last, because moving air strips warmth off your cheek faster than still air. "
        "Yet the wind-chill formula broadcast across North America for half a century turns backwards in a gale: past 25 meters per second, stronger wind makes its reading climb warmer. "
        "We traced that reversal to a parabola hidden in one square-root term, checked both the old and modern formulas on 2026 Mount Washington and Arctic weather readings, and wrote down the heat-balance bounds in Lean."
    ),
    "standfirst_es": (
        "Sal a la calle en una mañana helada y cada ráfaga muerde más que la anterior, porque el aire en movimiento le arranca calor a tu mejilla más rápido que el aire quieto. "
        "Sin embargo, la fórmula de sensación térmica transmitida durante medio siglo en Norteamérica da marcha atrás en una ventisca: arriba de 25 metros por segundo, más viento hace subir su lectura. "
        "Rastreamos ese giro hasta una parábola oculta en un término con raíz cuadrada, revisamos la fórmula antigua y la moderna con lecturas de 2026 del Monte Washington y el Ártico, y escribimos las cotas del balance de calor en Lean."
    ),
    "card_dek_en": (
        "A classic parabola in square-root wind speed reverses past 25 m/s and predicts springlike warmth in dead-calm subzero air. "
        "Slide the wind speed and watch the curves diverge."
    ),
    "card_dek_es": (
        "Una parábola clásica en raíz de velocidad se invierte arriba de 25 m/s y da lecturas templadas en aire helado y quieto. "
        "Mueve el viento y observa separarse las curvas."
    ),
    "plate_alt_en": "Wind-chill equivalent temperature curves against wind speed at minus twenty degrees Celsius: the two-resistance cheek balance and the 2001 operational curve drop steadily while Siple and Passel bottoms out at 25 meters per second and climbs back up into hurricane winds",
    "plate_alt_es": "Curvas de temperatura equivalente por viento frente a la velocidad del viento a menos veinte grados Celsius: el balance de dos resistencias y la curva operativa de 2001 bajan de forma constante mientras la de Siple y Passel toca fondo en 25 metros por segundo y vuelve a subir en vientos huracanados",
    "plate_credit_en": "Picture: drawn by us from the page's own equations at minus 20 degrees Celsius. Free to reuse with credit, CC BY 4.0.",
    "plate_credit_es": "Imagen: dibujada por nosotros con las ecuaciones de esta página a menos 20 grados Celsius. Puedes reutilizarla si das crédito, CC BY 4.0.",
    "plate_caption_en": "At minus 20 degrees Celsius, faster wind should keep lowering the equivalent temperature (light curve, two-resistance cylinder). Siple and Passel's formula (copper) bottoms out at 25 meters per second and climbs back upward.",
    "plate_caption_es": "A menos 20 grados Celsius, un viento más fuerte debe seguir bajando la temperatura equivalente (curva clara, cilindro de dos resistencias). La fórmula de Siple y Passel (cobre) toca fondo en 25 metros por segundo y vuelve a subir.",
    "pause_en": "At minus 20 degrees Celsius, Siple and Passel's formula assigns the same reading (minus 42.65 degrees) to a 9 m/s breeze and a 49 m/s hurricane wind—and reads plus 7.86 degrees in still air.",
    "pause_es": "A menos 20 grados Celsius, la fórmula de Siple y Passel asigna la misma lectura (menos 42.65 grados) a una brisa de 9 m/s y a un viento huracanado de 49 m/s, y marca más 7.86 grados en aire quieto.",
    "sections": [
        {
            "id": "sec-question",
            "short_en": "The question",
            "short_es": "La pregunta",
            "h2_en": "Two Plain Tests for a Freezing Wind",
            "h2_es": "Dos Pruebas Sencillas Para un Viento Helado",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Stand outside when the thermometer reads minus 20 degrees Celsius. Your warm cheek loses heat to a thin cushion of air clinging to the skin. "
                        "When wind blows, it sweeps that warm cushion away and pulls heat out faster, so your face cools as if you were walking in still, colder air. "
                        "Weather agencies summarize that extra heat loss as a wind-chill equivalent temperature."
                    ),
                    "es": (
                        "Sal cuando el termómetro marca menos 20 grados Celsius. Tu mejilla tibia pierde calor hacia una capa delgada de aire pegada a la piel. "
                        "Cuando sopla el viento, barre esa capa tibia y saca calor más rápido, así que tu rostro se enfría como si caminaras en aire quieto y más frío. "
                        "Los servicios meteorológicos resumen esa pérdida adicional como una temperatura equivalente por viento."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Ask two plain questions before opening any textbook. First: in freezing air at a fixed temperature, can faster wind make bare skin feel warmer? "
                        "No. Faster moving air thins the boundary layer and carries away more heat, so the equivalent temperature has to keep dropping. "
                        "Second: if the wind stops completely, can still air feel warmer than the thermometer? No. Zero wind adds zero convective chill, so the reading should land on the air temperature itself."
                    ),
                    "es": (
                        "Haz dos preguntas sencillas antes de abrir un libro. Primera: en aire helado a temperatura fija, ¿puede un viento más rápido hacer que la piel expuesta se sienta más cálida? "
                        "No. El aire más veloz adelgaza la capa límite y se lleva más calor, así que la temperatura equivalente tiene que seguir bajando. "
                        "Segunda: si el viento se detiene por completo, ¿puede el aire quieto sentirse más cálido que el termómetro? No. Cero viento añade cero enfriamiento convectivo, así que la lectura debe caer sobre la temperatura del aire."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "During the 1939–1941 Antarctic expedition at Little America, Paul Siple and Charles Passel hung a plastic cylinder holding 250 grams of water outdoors and timed how fast it froze. "
                        "In 1945 they published an empirical cooling-rate index K(v) multiplied by (33 minus T), where 33 degrees Celsius stood for warm skin. "
                        "Weather offices later mapped that cooling rate to an equivalent temperature anchored at a 4-mile-per-hour breeze (1.79 m/s) and used it across North America until November 2001. "
                        "That legacy equation still lives in spreadsheets, outdoor guides, and software snippets."
                    ),
                    "es": (
                        "Durante la expedición antártica de 1939 a 1941 en Little America, Paul Siple y Charles Passel colgaron afuera un cilindro de plástico con 250 gramos de agua y midieron cuánto tardaba en congelarse. "
                        "En 1945 publicaron un índice empírico de enfriamiento K(v) multiplicado por (33 menos T), tomando 33 grados Celsius como piel tibia. "
                        "Más tarde, las oficinas meteorológicas tradujeron ese ritmo de enfriamiento a una temperatura equivalente anclada a una brisa de 4 millas por hora (1.79 m/s) y la usaron en Norteamérica hasta noviembre de 2001. "
                        "Esa ecuación heredada sigue circulando en hojas de cálculo, guías de montaña y fragmentos de código."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Tested against our two plain questions at minus 20 degrees Celsius, the legacy formula fails both. "
                        "At zero wind it outputs plus 7.86 degrees Celsius—nearly 28 degrees warmer than the freezing air. "
                        "As wind rises, it drops to a bottom of minus 52.27 degrees at 25 meters per second (90 km/h) and then climbs upward: minus 49.86 degrees at 36 m/s, minus 42.65 at 49 m/s, and back to plus 7.86 degrees at 100 m/s."
                    ),
                    "es": (
                        "Puesta frente a nuestras dos preguntas sencillas a menos 20 grados Celsius, la fórmula heredada falla en ambas. "
                        "Con viento cero entrega más 7.86 grados Celsius, casi 28 grados por encima del aire helado. "
                        "Cuando sube el viento, cae hasta un mínimo de menos 52.27 grados en 25 metros por segundo (90 km/h) y luego vuelve a subir: menos 49.86 grados en 36 m/s, menos 42.65 en 49 m/s y de vuelta a más 7.86 grados en 100 m/s."
                    ),
                },
                {
                    "type": "analogy",
                    "kicker_en": "Think of it this way",
                    "kicker_es": "Piénsalo así",
                    "paras": [(
                        "Fitting a downward arch to cooling measurements is like drawing a rainbow over a rising staircase: it hugs the first few steps, reaches a peak, and then dives back toward the floor while the stairs keep climbing. The comparison stops at the material: a bare water bottle has no living blood supply beneath its wall, whereas a human cheek has warm internal tissue that limits how cold the skin can drop.",
                        "Ajustar un arco invertido a mediciones de enfriamiento es como trazar un arcoíris sobre una escalera que sube: abraza los primeros escalones, llega a una cima y luego vuelve a caer hacia el piso mientras la escalera sigue subiendo. Hasta ahí llega la comparación: una botella de agua no tiene sangre tibia bajo la pared, mientras que una mejilla humana tiene tejido interno que limita cuánto puede bajar la piel.",
                    )],
                },
            ],
        },
        {
            "id": "sec-cause",
            "short_en": "The hidden parabola",
            "short_es": "La parábola oculta",
            "h2_en": "Completing the Square on a Wind-Chill Formula",
            "h2_es": "Completar el Cuadrado en una Fórmula de Viento",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "You do not need calculus to spot why Siple and Passel's formula reverses. Write u for the square root of wind speed v (in meters per second). "
                        "Then v equals u squared, and their cooling factor 10 sqrt(v) + 10.45 − v rewrites by completing the square."
                    ),
                    "es": (
                        "No necesitas cálculo para ver por qué se invierte la fórmula de Siple y Passel. Escribe u para la raíz cuadrada de la velocidad del viento v (en metros por segundo). "
                        "Entonces v vale u al cuadrado, y su factor de enfriamiento 10 sqrt(v) + 10.45 − v se reescribe completando el cuadrado."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Siple & Passel cooling factor (completed square)",
                    "label_es": "Factor de enfriamiento de Siple y Passel (cuadrado completo)",
                    "formula": "K_SP(v) = 10 √v + 10.45 − v = 35.45 − (√v − 5)²",
                    "note_en": "Here v is wind speed in m/s and K_SP carries empirical units of kcal/(m² h °C). Because (√v − 5)² is nonnegative and vanishes at √v = 5, K_SP peaks at v = 25 m/s (90 km/h) with value 35.45, is symmetric in √v around 5, crosses below the 4 mph reference K_0 ≈ 22.03 both below 1.79 m/s and above 75.04 m/s, and turns negative above 119.99 m/s.",
                    "note_es": "Aquí v es la velocidad del viento en m/s y K_SP lleva unidades empíricas de kcal/(m² h °C). Como (√v − 5)² no es negativo y se anula en √v = 5, K_SP alcanza su máximo de 35.45 en v = 25 m/s (90 km/h), es simétrico en √v alrededor de 5, cae debajo de la referencia de 4 mph (K_0 ≈ 22.03) tanto bajo 1.79 m/s como arriba de 75.04 m/s, y se vuelve negativo arriba de 119.99 m/s.",
                },
                {
                    "type": "p",
                    "en": (
                        "The squared term exposes the symmetry right away. Step two units below 5 (u = 3, a 9 m/s breeze) or two units above 5 (u = 7, a 49 m/s hurricane-force wind), and (u − 5)² equals 4 either way, giving K = 31.45 in both cases. "
                        "Step five units away (u = 0, dead calm, or u = 10, a 100 m/s wind) and both give K = 10.45. "
                        "Notice also that the three additive pieces—10 sqrt(v), 10.45, and minus v—mix three distinct powers of velocity, hiding dimensional constants inside empirical numbers fit over moderate Antarctic winds."
                    ),
                    "es": (
                        "El término al cuadrado deja ver la simetría al instante. Si te mueves dos unidades abajo de 5 (u = 3, brisa de 9 m/s) o dos arriba (u = 7, viento huracanado de 49 m/s), (u − 5)² vale 4 en ambos lados y entrega K = 31.45. "
                        "Si te alejas cinco unidades (u = 0, calma total, o u = 10, viento de 100 m/s), los dos dan K = 10.45. "
                        "Fíjate también en que las tres piezas sumadas —10 sqrt(v), 10.45 y menos v— mezclan tres potencias distintas de la velocidad, ocultando constantes dimensionales dentro de coeficientes empíricos ajustados a vientos antárticos moderados."
                    ),
                },
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "Wind-chill equivalent temperature at minus 20 degrees Celsius across wind speeds (degrees Celsius)",
                    "caption_es": "Temperatura equivalente por viento a menos 20 grados Celsius según velocidad del viento (grados Celsius)",
                    "headers_en": ["Wind speed", "K_SP", "Two-res. cylinder", "NWS 2001 (clamped)", "Siple & Passel"],
                    "headers_es": ["Viento", "K_SP", "Cilindro 2 res.", "NWS 2001 (acotada)", "Siple y Passel"],
                    "rows": [
                        ["0.0 m/s (0 km/h)", "10.45", "-20.00", "-20.00", "+7.86"],
                        ["1.0 m/s (3.6 km/h)", "19.45", "-23.46", "-20.00", "-13.78"],
                        ["1.79 m/s (6.4 km/h)", "22.04", "-25.45", "-25.31", "-20.01"],
                        ["9.0 m/s (32.4 km/h)", "31.45", "-34.01", "-32.98", "-42.65"],
                        ["25.0 m/s (90.0 km/h)", "35.45", "-40.09", "-38.96", "-52.27"],
                        ["36.0 m/s (129.6 km/h)", "34.45", "-42.05", "-41.34", "-49.86"],
                        ["49.0 m/s (176.4 km/h)", "31.45", "-43.59", "-43.47", "-42.65"],
                        ["100.0 m/s (360.0 km/h)", "10.45", "-46.66", "-48.81", "+7.86"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Look at the legacy column between 9 and 25 m/s as well: Siple and Passel also predicts much colder temperatures than modern facial heat transfer (minus 52.27 versus minus 40.09 at 25 m/s). "
                        "A plastic bottle of freezing water has no warm arterial core behind insulating skin, so its outer wall drops straight toward air temperature while a real cheek stays buffered by tissue resistance."
                    ),
                    "es": (
                        "Mira también la columna heredada entre 9 y 25 m/s: Siple y Passel predice temperaturas mucho más frías que la transferencia de calor facial moderna (menos 52.27 frente a menos 40.09 en 25 m/s). "
                        "Una botella de plástico con agua congelándose no tiene un núcleo arterial tibio detrás de piel aislante, así que su pared exterior cae directo hacia el aire mientras una mejilla real queda amortiguada por la resistencia del tejido."
                    ),
                },
            ],
        },
        {
            "id": "sec-balance",
            "short_en": "Two resistances",
            "short_es": "Dos resistencias",
            "h2_en": "Two Thermal Resistances in Series",
            "h2_es": "Dos Resistencias Térmicas en Serie",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "To replace Siple and Passel, Randall Osczevski (1995), Maurice Bluestein and Jack Zecher (1999), and Osczevski and Bluestein (2005) modeled the exposed cheek as the side of a 0.18-meter cylinder facing into the wind. "
                        "Heat flows from warm deep tissue (38 degrees Celsius) through internal cheek resistance R_t = 0.091 m² K/W (the 95th percentile from cold wind-tunnel human trials) and then leaves the skin across an external resistance R_ext(v) = 1 / (h_c(v) + h_r) set by forced convection and thermal radiation."
                    ),
                    "es": (
                        "Para reemplazar a Siple y Passel, Randall Osczevski (1995), Maurice Bluestein y Jack Zecher (1999), y Osczevski y Bluestein (2005) modelaron la mejilla expuesta como el costado de un cilindro de 0.18 metros de frente al viento. "
                        "El calor fluye desde el tejido profundo tibio (38 grados Celsius) a través de la resistencia interna R_t = 0.091 m² K/W (el percentil 95 medido en pruebas humanas en túnel de viento) y luego sale de la piel por una resistencia externa R_ext(v) = 1 / (h_c(v) + h_r) fijada por convección forzada y radiación térmica."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Two-resistance steady cheek balance & equivalent calm-walk temperature",
                    "label_es": "Balance estacionario de dos resistencias y temperatura equivalente al caminar",
                    "formula": "T_core − T_eq = [ (R_t + R_0) / (R_t + R_ext(v)) ] · (T_core − T_a)",
                    "note_en": "Here T_core = 38 °C, R_t = 0.091 m² K/W, and face-level airspeed is v_face = 1.34 + (2/3) v_10 m/s (walking at 1.34 m/s into two-thirds of the 10 m wind). R_ext(v) = 1 / (h_c(v_face) + h_r) uses Kreith's cylinder convection coefficient h_c = 1.14 (k/D) Re^0.5 Pr^0.4 [1 − (50/90)³] at D = 0.18 m plus ambient-air linearized radiation h_r (emissivity 0.98). In the numerical solver, calm-walk resistance R_0 is re-evaluated at the film temperature of T_eq (whereas our closed-form display and Lean bounds treat R_0 as constant). Note our radiation simplification: Osczevski and Bluestein (2005) radiate to a colder clear night sky, whereas our solver radiates to ambient air temperature T_a; across T = −30 to 0 °C and V = 10 to 60 km/h the two stay within 1.10 °C mean absolute difference (max 2.12 °C).",
                    "note_es": "Aquí T_core = 38 °C, R_t = 0.091 m² K/W y la velocidad del aire en el rostro es v_face = 1.34 + (2/3) v_10 m/s (caminar a 1.34 m/s frente a dos tercios del viento a 10 m). R_ext(v) = 1 / (h_c(v_face) + h_r) usa la convección cilíndrica de Kreith h_c = 1.14 (k/D) Re^0.5 Pr^0.4 [1 − (50/90)³] con D = 0.18 m más radiación linealizada al aire ambiente h_r (emisividad 0.98). En el solucionador numérico, la resistencia en calma R_0 se reevalúa a la temperatura de película de T_eq (mientras la forma cerrada y las cotas en Lean toman R_0 constante). Aclaración de radiación: Osczevski y Bluestein (2005) irradian hacia un cielo nocturno despejado más frío, mientras nuestro solucionador irradia a la temperatura ambiente T_a; entre T = −30 y 0 °C y V = 10 a 60 km/h ambos mantienen una diferencia media absoluta de 1.10 °C (máxima de 2.12 °C).",
                },
                {
                    "type": "p",
                    "en": (
                        "Look at what that ratio (R_t + R_0) / (R_t + R_ext(v)) does automatically. "
                        "At zero 10-meter wind, v_face equals the walking speed 1.34 m/s, so R_ext(0) matches R_0 and T_eq lands on T_a with no jump or artificial patch. "
                        "As wind rises, h_c grows as the square root of speed, R_ext(v) shrinks smoothly toward zero, and T_eq falls at every speed without turning back. "
                        "Even in an impossibly fast wind (R_ext approaching zero), T_skin stays above T_a and T_eq stays above a finite tissue floor (minus 55.58 degrees Celsius when T_a is minus 20 degrees) because internal cheek resistance R_t still sits in the denominator."
                    ),
                    "es": (
                        "Mira lo que logra automáticamente esa razón (R_t + R_0) / (R_t + R_ext(v)). "
                        "Con viento cero a 10 metros, v_face iguala la velocidad de caminata de 1.34 m/s, así que R_ext(0) iguala R_0 y T_eq cae sobre T_a sin saltos ni parches. "
                        "Cuando sube el viento, h_c crece con la raíz de la velocidad, R_ext(v) baja de forma suave hacia cero y T_eq desciende en toda velocidad sin dar marcha atrás. "
                        "Incluso en un viento descomunal (R_ext tendiendo a cero), T_skin queda por encima de T_a y T_eq queda sobre un piso finito de tejido (menos 55.58 grados Celsius cuando T_a vale menos 20 grados) porque la resistencia interna R_t sigue en el denominador."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "In 2001, the U.S. National Weather Service and Environment Canada fit a fast power-law regression to Osczevski and Bluestein's table: "
                        "WCT = 13.12 + 0.6215 T − 11.37 V^0.16 + 0.3965 T V^0.16 (T in °C, V in km/h). "
                        "That operational equation fixes the 25 m/s turnaround, yet it carries two edge traps when code calls it without guards. "
                        "First, without a calm clamp, it crosses above air temperature below 1.22 km/h at minus 45 °C, below 1.54 km/h at minus 20 °C, and below 2.45 km/h at 0 °C; clamping below 4.8 km/h stops the inversion but creates a temperature-dependent step cliff at 4.8 km/h (1.49 °C at 0 °C, 4.12 °C at minus 20 °C, and 7.39 °C at minus 45 °C) because walking into a 4.8 km/h breeze jumps face speed from 1.34 to 2.23 m/s. "
                        "Second, its wind slope (0.3965 T − 11.37) flips sign above 28.68 °C—below dry skin temperature—so the operational chart stops at 10 °C."
                    ),
                    "es": (
                        "En 2001, el Servicio Meteorológico Nacional de Estados Unidos y Environment Canada ajustaron una regresión rápida de potencia a la tabla de Osczevski y Bluestein: "
                        "WCT = 13.12 + 0.6215 T − 11.37 V^0.16 + 0.3965 T V^0.16 (T en °C, V en km/h). "
                        "Esa ecuación operativa corrige el giro de 25 m/s, pero tiene dos trampas de borde si un programa la llama sin filtros. "
                        "Primero, sin acotarla en calma, cruza por encima de la temperatura del aire por debajo de 1.22 km/h a menos 45 °C, de 1.54 km/h a menos 20 °C y de 2.45 km/h a 0 °C; acotarla debajo de 4.8 km/h evita esa inversión pero crea un escalón dependiente de la temperatura en 4.8 km/h (1.49 °C a 0 °C, 4.12 °C a menos 20 °C y 7.39 °C a menos 45 °C) porque caminar frente a una brisa de 4.8 km/h sube el aire en el rostro de 1.34 a 2.23 m/s. "
                        "Segundo, su pendiente con el viento (0.3965 T − 11.37) cambia de signo arriba de 28.68 °C —por debajo de la piel seca— por lo que la tabla operativa termina en 10 °C."
                    ),
                },
            ],
        },
        {
            "id": "sec-measured",
            "short_en": "Real winter winds",
            "short_es": "Vientos invernales reales",
            "h2_en": "Checked Against 2026 Mount Washington and Arctic Readings",
            "h2_es": "Contraste Con Lecturas de 2026 en Monte Washington y el Ártico",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Does real weather actually reach the wind speeds where Siple and Passel goes backwards? "
                        "We queried January through March 2026 hourly observations from NOAA's Global Historical Climatology Network (GHCNh), keeping quality-code-1 readings that passed automated checks. "
                        "On Mount Washington in New Hampshire (station USW00014755, elevation 1,911.7 m), 327 quality-code-1 hours in those three months combined subfreezing air (at or below minus 5 °C) with sustained wind above 25 m/s."
                    ),
                    "es": (
                        "¿El clima real llega de verdad a las velocidades donde Siple y Passel va hacia atrás? "
                        "Consultamos observaciones horarias de enero a marzo de 2026 de la red GHCNh de la NOAA, conservando lecturas con código de calidad 1 que pasaron las revisiones automáticas. "
                        "En el Monte Washington en New Hampshire (estación USW00014755, elevación 1,911.7 m), 327 horas con código de calidad 1 en esos tres meses combinaron aire bajo cero (igual o menor a menos 5 °C) con viento sostenido arriba de 25 m/s."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Five of those Mount Washington readings share the same measured air temperature of minus 20.0 degrees Celsius while wind ramps from 2.6 to 36.0 m/s (9.4 to 129.6 km/h). "
                        "Between 25.2 m/s on January 5 and 36.0 m/s on January 12, our two-resistance cylinder cools by another 1.92 degrees (from minus 40.13 to minus 42.05 °C) and the 2001 NWS equation cools by 2.33 degrees, "
                        "while Siple and Passel warms by 2.40 degrees (from minus 52.27 up to minus 49.86 °C). "
                        "On January 24 at minus 28.0 °C and 39.6 m/s (142.6 km/h), Siple and Passel sits 4.63 degrees warmer than it would at 25.0 m/s in the same air."
                    ),
                    "es": (
                        "Cinco de esas lecturas del Monte Washington comparten la misma temperatura medida de menos 20.0 grados Celsius mientras el viento sube de 2.6 a 36.0 m/s (9.4 a 129.6 km/h). "
                        "Entre 25.2 m/s el 5 de enero y 36.0 m/s el 12 de enero, nuestro cilindro de dos resistencias enfría otros 1.92 grados (de menos 40.13 a menos 42.05 °C) y la ecuación NWS de 2001 enfría 2.33 grados, "
                        "mientras Siple y Passel se calienta 2.40 grados (de menos 52.27 a menos 49.86 °C). "
                        "El 24 de enero a menos 28.0 °C y 39.6 m/s (142.6 km/h), Siple y Passel queda 4.63 grados más cálido que a 25.0 m/s en ese mismo aire."
                    ),
                },
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "Nine 2026 NOAA GHCNh quality-code-1 winter readings (illustrative sea-level formula outputs in degrees Celsius)",
                    "caption_es": "Nueve lecturas invernales NOAA GHCNh de 2026 con código de calidad 1 (salidas ilustrativas a nivel del mar en grados Celsius)",
                    "headers_en": ["Station (2026 UTC)", "T / Wind", "Cylinder", "NWS (clamped)", "NWS (raw)", "Siple 1945"],
                    "headers_es": ["Estación (2026 UTC)", "T / Viento", "Cilindro", "NWS (acotada)", "NWS (cruda)", "Siple 1945"],
                    "rows": [
                        [("Mt. Washington · Jan 25", "Mte. Washington · 25 ene"), "-20.0 °C · 2.6 m/s", "-27.08", "-26.91", "-26.91", "-24.67"],
                        [("Mt. Washington · Feb 7", "Mte. Washington · 7 feb"), "-20.0 °C · 9.8 m/s", "-34.53", "-33.44", "-33.44", "-43.86"],
                        [("Mt. Washington · Jan 5", "Mte. Washington · 5 ene"), "-20.0 °C · 25.2 m/s", "-40.13", "-39.01", "-39.01", "-52.27"],
                        [("Mt. Washington · Jan 4", "Mte. Washington · 4 ene"), "-20.0 °C · 34.0 m/s", "-41.76", "-40.96", "-40.96", "-50.61"],
                        [("Mt. Washington · Jan 12", "Mte. Washington · 12 ene"), "-20.0 °C · 36.0 m/s", "-42.05", "-41.34", "-41.34", "-49.86"],
                        [("Mt. Washington · Jan 24", "Mte. Washington · 24 ene"), "-28.0 °C · 39.6 m/s", "-54.22", "-53.97", "-53.97", "-60.51"],
                        [("Fairbanks, AK · Jan 4", "Fairbanks, AK · 4 ene"), "-45.0 °C · 0.0 m/s", "-45.00", "-45.00", "-14.85", "-3.99"],
                        [("Utqiagvik, AK · Jan 11", "Utqiagvik, AK · 11 ene"), "-36.0 °C · 0.0 m/s", "-36.00", "-36.00", "-9.25", "+0.28"],
                        [("Fargo, ND · Jan 1", "Fargo, ND · 1 ene"), "-18.9 °C · 0.0 m/s", "-18.90", "-18.90", "+1.37", "+8.39"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Look at the bottom three calm rows too. In Fairbanks on January 4, 2026 (minus 45.0 °C, zero wind), Siple and Passel outputs minus 3.99 °C—41.01 degrees warmer than the thermometer—while an unclamped 2001 NWS call outputs minus 14.85 °C (30.15 degrees too warm). "
                        "In Utqiagvik (minus 36.0 °C, calm) and Fargo (minus 18.9 °C, calm), Siple and Passel climbs above freezing, and in Fargo the unclamped NWS formula climbs above freezing too (+1.37 °C). "
                        "One provenance boundary matters for Mount Washington: its summit sits at 1,911.7 m (roughly 83 percent of sea-level air density in a standard atmosphere, which lowers convective transfer by roughly 9 percent), its anemometer sits on a summit tower rather than a flat 10-meter airport field, and 25 to 40 m/s across a 0.18 m cylinder pushes Reynolds number past 220,000 into the cylinder transition zone. "
                        "The table therefore shows illustrative sea-level model comparisons on real summit winds rather than site-calibrated mountain heat flux."
                    ),
                    "es": (
                        "Mira también las tres filas en calma de abajo. En Fairbanks el 4 de enero de 2026 (menos 45.0 °C, viento cero), Siple y Passel marca menos 3.99 °C —41.01 grados arriba del termómetro— mientras la ecuación NWS de 2001 sin acotar marca menos 14.85 °C (30.15 grados por encima). "
                        "En Utqiagvik (menos 36.0 °C, calma) y Fargo (menos 18.9 °C, calma), Siple y Passel sube arriba de cero grados, y en Fargo la ecuación NWS sin acotar también rebasa cero (+1.37 °C). "
                        "Una frontera de procedencia importa para el Monte Washington: su cima está a 1,911.7 m (cerca de 83 por ciento de la densidad del aire al nivel del mar en atmósfera estándar, lo que reduce la convección alrededor de 9 por ciento), su anemómetro está en una torre de cumbre y no en un llano de aeropuerto a 10 metros, y vientos de 25 a 40 m/s en un cilindro de 0.18 m llevan el número de Reynolds arriba de 220,000 hacia la zona de transición del cilindro. "
                        "Por eso la tabla muestra comparaciones ilustrativas de modelos a nivel del mar sobre vientos reales de cumbre, no flujo de calor calibrado en la montaña."
                    ),
                },
            ],
        },
        {
            "id": "sec-proof",
            "short_en": "The bounds in Lean",
            "short_es": "Las cotas en Lean",
            "h2_en": "Algebraic Bounds in Lean 4",
            "h2_es": "Cotas Algebraicas en Lean 4",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Both the breakdown of Siple and Passel and the monotonicity of the two-resistance series model follow from elementary algebra. "
                        "We wrote thirteen theorems in Lean 4 (zero external imports, zero sorry, zero custom axioms) covering the completed square, the peak at u = 5 (25 m/s), strict reversal above 25 m/s, parabola symmetry, SI velocity-dimension mismatch, and the two-resistance calm identity, ceiling, strict wind monotonicity, and finite tissue floor. "
                        "Here is the wind monotonicity theorem copied from the file:"
                    ),
                    "es": (
                        "Tanto el quiebre de Siple y Passel como la monotonía del modelo en serie de dos resistencias se siguen de álgebra elemental. "
                        "Escribimos trece teoremas principales en Lean 4 (sin importaciones externas, sin sorry y sin axiomas propios) que cubren el cuadrado completo, el máximo en u = 5 (25 m/s), el descenso estricto de K_SP arriba de 25 m/s, la simetría parabólica, la mezcla de dimensiones de velocidad en el SI, y la identidad en calma, techo, monotonía estricta en viento y piso finito de tejido del modelo de dos resistencias. "
                        "Este es el teorema de monotonía en viento copiado del archivo:"
                    ),
                },
                {
                    "type": "lean",
                    "label_en": "Faster wind lowers equivalent temperature, in Lean 4",
                    "label_es": "Más viento baja la temperatura equivalente, en Lean 4",
                    "file": f"skills/essays/{SLUG}/WindChillBounds.lean",
                    "theorem": "two_res_faster_wind_cools_more",
                    "link_en": "Open the full Lean file on GitHub",
                    "link_es": "Abre el archivo Lean completo en GitHub",
                },
                {
                    "type": "bridge",
                    "kicker_en": "What the Lean file does not check",
                    "kicker_es": "Lo que el archivo Lean no revisa",
                    "paras": [(
                        "The Lean file checks the integer-scaled parabolic algebra and the abstract constant-resistance balance (R_t + R_ext)(T_core − T_eq) = (R_t + R_0)(T_core − T_a). It does not evaluate temperature-dependent air viscosity, Kreith's laminar cylinder correlation, or Stefan–Boltzmann radiation; our Python verifier checks those numerically alongside the nine 2026 NOAA station readings.",
                        "El archivo Lean revisa el álgebra parabólica escalada en enteros y el balance abstracto de resistencias constantes (R_t + R_ext)(T_core − T_eq) = (R_t + R_0)(T_core − T_a). No evalúa la viscosidad dependiente de la temperatura, la correlación laminar de Kreith ni la radiación de Stefan–Boltzmann; nuestro verificador en Python revisa esos cálculos numéricamente junto con las nueve lecturas NOAA de 2026.",
                    )],
                },
            ],
        },
        {
            "id": "sec-limits",
            "short_en": "Limits",
            "short_es": "Límites",
            "h2_en": "What These Formulas Leave Out",
            "h2_es": "Lo Que Estas Fórmulas Dejan Fuera",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "No single-number wind-chill index captures real human cold exposure completely. "
                        "Osczevski and Bluestein's model treats dry, bare cheek skin at a fixed 95th-percentile tissue resistance (0.091 m² K/W) under steady clear-night conditions, with no sunlight, no wet skin evaporation, no clothing insulation, and no dynamic vasoconstriction over time. "
                        "For transient cooling of real faces, Tikuisis and Osczevski (2002) solved a time-dependent tissue model, and multi-node biometeorological indices such as UTCI (Blazejczyk et al. 2012) add clothing, posture, and solar load."
                    ),
                    "es": (
                        "Ningún índice de un solo número captura por completo la exposición humana real al frío. "
                        "El modelo de Osczevski y Bluestein trata piel seca y descubierta de la mejilla con una resistencia fija de tejido en el percentil 95 (0.091 m² K/W) en noche despejada estacionaria, sin sol, sin evaporación en piel mojada, sin ropa aislante y sin vasoconstricción dinámica en el tiempo. "
                        "Para el enfriamiento transitorio de rostros reales, Tikuisis y Osczevski (2002) resolvieron un modelo dependiente del tiempo, e índices biometeorológicos multinodo como UTCI (Blazejczyk y colaboradores, 2012) incorporan ropa, postura y carga solar."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Recent studies continue refining both physiology and climate risk: Kim et al. (2025) tracked changing Alaska wind-chill hazards across decades of station records, and Kim et al. (2026) measured human thermoregulatory responses to mild cold at minus 5 °C across wind speeds. "
                        "The practical lesson for software is simpler: before shipping an empirical weather formula, check its sign at zero and its slope at strong winds, because an unguarded curve fit can fail right where the weather gets harsh."
                    ),
                    "es": (
                        "Estudios recientes siguen afinando tanto la fisiología como el riesgo climático: Kim y colaboradores (2025) rastrearon los cambios en el riesgo por viento frío en Alaska a lo largo de décadas de registros, y Kim y colaboradores (2026) midieron respuestas termorreguladoras humanas al frío moderado de menos 5 °C con distintas velocidades de viento. "
                        "La lección práctica para el código es más directa: antes de publicar una fórmula empírica del clima, revisa su signo en cero y su pendiente en vientos fuertes, porque un ajuste sin resguardos puede fallar justo donde el clima se endurece."
                    ),
                },
                {
                    "type": "link",
                    "url": "../humid-air-cools-wet-cloth/",
                    "en": "Another weather shortcut caught going backwards: The Formula Where Humid Air Cools a Wet Cloth",
                    "es": "Otro atajo meteorológico que iba al revés: La Fórmula Donde la Humedad Enfría un Paño",
                },
                {
                    "type": "link",
                    "url": "../air-pressure-rises-as-you-climb/",
                    "en": "Related weather-code bug on mountain stations: The Code Where Air Pressure Rises as You Climb",
                    "es": "Error relacionado en código meteorológico de montaña: El Código Donde la Presión del Aire Sube al Subir",
                },
            ],
        },
    ],
    "boundary_en": "This page studies heat-transfer equations and public weather records for research and education. Do not use it for medical cold-exposure guidance, frostbite prediction, or workplace safety limits.",
    "boundary_es": "Esta página estudia ecuaciones de transferencia de calor y registros públicos del clima con fines de investigación y educación. No la uses como guía médica de exposición al frío, predicción de congelamiento ni límites de seguridad laboral.",
    "sidenotes": [
        {
            "label_en": "Why 25 m/s is 90 km/h",
            "label_es": "Por qué 25 m/s son 90 km/h",
            "en": "Multiply meters per second by 3.6 to get kilometers per hour: 25 m/s equals 90 km/h (about 55.9 mph), a wind speed reached hundreds of winter hours each year on Mount Washington.",
            "es": "Multiplica metros por segundo por 3.6 para obtener kilómetros por hora: 25 m/s son 90 km/h (cerca de 55.9 mph), una velocidad que el Monte Washington alcanza cientos de horas cada invierno.",
        },
        {
            "label_en": "Why the face sees two-thirds of tower wind",
            "label_es": "Por qué el rostro recibe dos tercios del viento de torre",
            "en": "Meteorological anemometers sit 10 meters above open ground. Surface friction slows the wind at face height (1.5 meters) to roughly two-thirds of the 10-meter speed.",
            "es": "Los anemómetros meteorológicos se colocan a 10 metros sobre terreno abierto. La fricción del suelo frena el viento a la altura del rostro (1.5 metros) a cerca de dos tercios de la lectura a 10 metros.",
        },
        {
            "label_en": "Why the 2001 curve jumps at 4.8 km/h",
            "label_es": "Por qué la curva de 2001 salta en 4.8 km/h",
            "en": "Walking at 4.8 km/h (1.34 m/s) into a 4.8 km/h breeze raises face airspeed from 1.34 to 2.23 m/s. Clamping below 4.8 km/h to T creates a 4.12 °C step at minus 20 °C.",
            "es": "Caminar a 4.8 km/h (1.34 m/s) contra una brisa de 4.8 km/h sube el aire en el rostro de 1.34 a 2.23 m/s. Acotar debajo de 4.8 km/h en T crea un escalón de 4.12 °C a menos 20 °C.",
        },
    ],
    "sources": [
        {
            "id": "ES26-OSCZEVSKI2005",
            "citation": "Osczevski, R. J., & Bluestein, M. — The New Wind Chill Equivalent Temperature Chart, Bulletin of the American Meteorological Society 86(10), 1453–1458",
            "doi": "10.1175/BAMS-86-10-1453",
            "year": 2005,
            "role_en": "Primary specification of the 2001 cylindrical cheek model (D = 0.18 m, R_t = 0.091 m² K/W, T_core = 38 °C, 1.34 m/s walking speed) and the operational regression.",
            "role_es": "Especificación primaria del modelo cilíndrico de mejilla de 2001 (D = 0.18 m, R_t = 0.091 m² K/W, T_core = 38 °C, caminata a 1.34 m/s) y la regresión operativa.",
        },
        {
            "id": "ES26-OSCZEVSKI1995",
            "citation": "Osczevski, R. J. — The Basis of Wind Chill, Arctic 48(4), 372–382",
            "doi": "10.14430/arctic1262",
            "year": 1995,
            "role_en": "Wind-tunnel measurements on a heated head model linking facial heat transfer to a cylinder in crossflow and auditing Siple and Passel's 1945 index.",
            "role_es": "Mediciones en túnel de viento sobre un modelo térmico de cabeza que vinculan la transferencia facial con un cilindro en flujo cruzado y revisan el índice de Siple y Passel de 1945.",
        },
        {
            "id": "ES26-BLUESTEIN1999",
            "citation": "Bluestein, M., & Zecher, J. — A New Approach to an Accurate Wind Chill Factor, Bulletin of the American Meteorological Society 80(9), 1893–1900",
            "doi": "10.1175/1520-0477(1999)080<1893:ANATAA>2.0.CO;2",
            "year": 1999,
            "role_en": "Develops the heated hollow-cylinder heat-transfer approach to facial wind chill and contrasts it with the legacy 1945 formula.",
            "role_es": "Desarrolla el enfoque de cilindro hueco calefactado para la sensación térmica facial y lo contrasta con la fórmula heredada de 1945.",
        },
        {
            "id": "ES26-TIKUISIS2002",
            "citation": "Tikuisis, P., & Osczevski, R. J. — Dynamic Model of Facial Cooling, Journal of Applied Meteorology 41(12), 1241–1246",
            "doi": "10.1175/1520-0450(2002)041<1241:DMOFC>2.0.CO;2",
            "year": 2002,
            "role_en": "Time-dependent facial cooling model documenting limits of steady-state wind-chill estimates.",
            "role_es": "Modelo dinámico de enfriamiento facial que documenta los límites de las estimaciones estacionarias de sensación térmica.",
        },
        {
            "id": "ES26-BLAZEJCZYK2012",
            "citation": "Blazejczyk, K., Epstein, Y., Jendritzky, G., Staiger, H., & Tinz, B. — Comparison of UTCI to selected thermal indices, International Journal of Biometeorology 56(3), 515–535",
            "doi": "10.1007/s00484-011-0453-2",
            "year": 2012,
            "role_en": "Compares wind chill with multi-node human thermal indices including clothing and radiation.",
            "role_es": "Compara la sensación térmica por viento con índices térmicos multinodo que incluyen ropa y radiación.",
        },
        {
            "id": "ES26-KIM2025",
            "citation": "Kim, K., et al. — Climate change reduces the wind chill hazard across Alaska, Communications Earth & Environment 6",
            "doi": "10.1038/s43247-025-02193-5",
            "year": 2025,
            "role_en": "Recent analysis of Arctic wind-chill records using the modern index across Alaska stations.",
            "role_es": "Análisis reciente de registros árticos de sensación térmica por viento con el índice moderno en estaciones de Alaska.",
        },
        {
            "id": "ES26-KIM2026",
            "citation": "Kim, H., et al. — Thermoregulatory responses to air temperature of −5 °C at different wind speeds: significance of strong wind in a mild cold environment, Journal of Physiological Anthropology 45",
            "doi": "10.1186/s40101-025-00419-1",
            "year": 2026,
            "role_en": "Recent human physiological measurements under cold wind exposure at minus 5 degrees Celsius.",
            "role_es": "Mediciones fisiológicas recientes en personas bajo exposición a viento frío a menos 5 grados Celsius.",
        },
        {
            "id": "ES26-NCEI",
            "citation": "Menne, M., Noone, S., Casey, N., Dunn, R., et al. — Global Historical Climatology Network-hourly (GHCNh), Version 1, NOAA National Centers for Environmental Information",
            "url": "https://doi.org/10.25921/jp3d-3v19",
            "year": 2024,
            "role_en": "Source of the nine quality-code-1 2026 hourly winter observations for Mount Washington, Fairbanks, Utqiagvik, and Fargo (retrieved January 2, 2027).",
            "role_es": "Fuente de las nueve observaciones invernales horarias de 2026 con código de calidad 1 para Monte Washington, Fairbanks, Utqiagvik y Fargo (consultado el 2 de enero de 2027).",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_wind_chill.py",
    "ai_line_en": (
        "AI contribution: an AI assistant completed the square on Siple and Passel's expression, checked the two-resistance cylinder balance and 2001 NWS regression against 2026 NOAA GHCNh winter station files, wrote the Lean 4 companion, and drafted this essay in both languages. "
        "The NOAA station files, Lean checker, and Python verifier decided every number stated here."
    ),
    "ai_line_es": (
        "Contribución de IA: un asistente de IA completó el cuadrado en la expresión de Siple y Passel, revisó el balance cilíndrico de dos resistencias y la regresión NWS de 2001 frente a archivos invernales NOAA GHCNh de 2026, escribió el archivo Lean 4 y redactó este ensayo en ambos idiomas. "
        "Los archivos de estaciones de la NOAA, el revisor Lean y el verificador en Python decidieron cada cifra aquí escrita."
    ),
}
