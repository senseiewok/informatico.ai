# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.25 · The Formula Where Humid Air Cools a Wet Cloth.

A widely cited symbolic-regression shortcut for wet-bulb temperature (Stull 2011) mixes Celsius temperature
and percent relative humidity inside an arctangent term, making its wet-bulb temperature fall as air gets
more humid in winter, rise above air temperature near saturation, and ignore station altitude. This module
holds the adiabatic-saturation enthalpy balance (over liquid water and over ice below freezing), Stull's
formula kept as the planted defect, and the bilingual (EN / es-MX tu-form) essay. Standard library only.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

CODE = "ES.25"
SLUG = "humid-air-cools-wet-cloth"
PLATE_SLUG = "essay25"
SKILL_DIR = Path(__file__).resolve().parents[3] / "skills" / "essays" / SLUG
STD_PRESSURE_HPA = 1013.25


def _check_inputs(temp_c: float, rh_pct: float, pressure_hpa: float = STD_PRESSURE_HPA) -> None:
    if not (math.isfinite(temp_c) and -50.0 <= temp_c <= 60.0):
        raise ValueError("air temperature must be finite and between -50 and 60 degrees Celsius")
    if not (math.isfinite(rh_pct) and 0.0 <= rh_pct <= 100.0):
        raise ValueError("relative humidity must be finite and between 0 and 100 percent")
    if not (math.isfinite(pressure_hpa) and 500.0 <= pressure_hpa <= 1100.0):
        raise ValueError("station pressure must be finite and between 500 and 1100 hPa")


def es_water_hpa(temp_c: float) -> float:
    """Saturation vapor pressure over liquid water in hPa (Hyland-Wexler / ASHRAE)."""
    t = temp_c + 273.15
    ln_p = (
        -5.8002206e3 / t
        + 1.3914993
        - 4.8640239e-2 * t
        + 4.1764768e-5 * t * t
        - 1.4452093e-8 * t * t * t
        + 6.5459673 * math.log(t)
    )
    return math.exp(ln_p) / 100.0


def es_ice_hpa(temp_c: float) -> float:
    """Saturation vapor pressure over ice in hPa (Hyland-Wexler / ASHRAE, temp_c <= 0)."""
    t = temp_c + 273.15
    ln_p = (
        -5.6745359e3 / t
        + 6.3925247
        - 9.6778430e-3 * t
        + 6.2215701e-7 * t * t
        + 2.0747825e-9 * t * t * t
        - 9.4840240e-13 * (t ** 4)
        + 4.1635019 * math.log(t)
    )
    return math.exp(ln_p) / 100.0


def dew_point(temp_c: float, rh_pct: float) -> float:
    """Dew-point temperature over liquid water in degrees Celsius."""
    _check_inputs(temp_c, rh_pct)
    if rh_pct <= 0.0:
        return -80.0
    if rh_pct >= 100.0:
        return temp_c
    e = (rh_pct / 100.0) * es_water_hpa(temp_c)
    lo, hi = -80.0, temp_c
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if es_water_hpa(mid) < e:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def wet_bulb(temp_c: float, rh_pct: float, pressure_hpa: float = STD_PRESSURE_HPA) -> float:
    """Adiabatic-saturation wet-bulb temperature over liquid water (supercooled below 0 C)."""
    _check_inputs(temp_c, rh_pct, pressure_hpa)
    e = (rh_pct / 100.0) * es_water_hpa(temp_c)
    w = 0.621945 * e / (pressure_hpa - e)
    lo, hi = -80.0, temp_c
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        esw = es_water_hpa(mid)
        if esw >= pressure_hpa:
            hi = mid
            continue
        ws = 0.621945 * esw / (pressure_hpa - esw)
        # h(T, w) + (ws - w) * h_w(Tw) = h(Tw, ws)
        residual = (1.006 + 1.86 * w) * (temp_c - mid) - (2501.0 + (1.86 - 4.186) * mid) * (ws - w)
        if residual > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def wet_bulb_ice(temp_c: float, rh_pct: float, pressure_hpa: float = STD_PRESSURE_HPA) -> float:
    """Ice-bulb adiabatic-saturation temperature when the bulb is at or below 0 C (liquid-referenced RH)."""
    _check_inputs(temp_c, rh_pct, pressure_hpa)
    if temp_c > 0.0 and wet_bulb(temp_c, rh_pct, pressure_hpa) > 0.0:
        return wet_bulb(temp_c, rh_pct, pressure_hpa)
    e = (rh_pct / 100.0) * es_water_hpa(temp_c)
    w = 0.621945 * e / (pressure_hpa - e)
    lo, hi = -80.0, min(0.0, temp_c + 2.0)
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        esi = es_ice_hpa(mid) if mid <= 0.0 else es_water_hpa(mid)
        if esi >= pressure_hpa:
            hi = mid
            continue
        ws = 0.621945 * esi / (pressure_hpa - esi)
        residual = (1.006 + 1.86 * w) * (temp_c - mid) - (2834.0 + (1.86 - 2.11) * mid) * (ws - w)
        if residual > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def wet_bulb_stull(temp_c: float, rh_pct: float, pressure_hpa: float = STD_PRESSURE_HPA) -> float:
    """Stull (2011) gene-expression approximation (pressure ignored). Kept as the planted defect."""
    _check_inputs(temp_c, rh_pct, pressure_hpa)
    return (
        temp_c * math.atan(0.151977 * math.sqrt(rh_pct + 8.313659))
        + math.atan(temp_c + rh_pct)
        - math.atan(rh_pct - 1.676331)
        + 0.00391838 * (rh_pct ** 1.5) * math.atan(0.023101 * rh_pct)
        - 4.686035
    )


def nbs_runs() -> list[dict[str, str]]:
    with (SKILL_DIR / "nbs_psychrometer_1968.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def noaa_rows() -> list[dict[str, str]]:
    with (SKILL_DIR / "noaa_stations_2026.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "search_words": "wet-bulb termómetro húmedo humidity humedad stull psychrometer psicrómetro evaporation evaporación altitude altitud snowmaking",
    "skill_dir": SLUG,
    "verifier": "verify_essay_wet_bulb.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2027-01-01",
    "published": "2027-01-01",
    "instrument": {"kind": "wet_bulb_curves"},
    "instrument_kind": "wet_bulb_curves",
    "kicker_en": "Cross-Scale Essay · ES.25 · Movement VII · Humidity, Code & Thermodynamics",
    "kicker_es": "Ensayo entre Escalas · ES.25 · Movimiento VII · Humedad, Código y Termodinámica",
    "reading_time_en": "9 min read",
    "reading_time_es": "9 min de lectura",
    "seo": (
        "The Formula Where Humid Air Cools a Wet Cloth",
        "Evaporation cools a wet cloth; humid air should slow it down. A widely cited formula goes backwards in winter and misses mountain pressure.",
        "La Fórmula Donde la Humedad Enfría un Paño",
        "La evaporación enfría un paño húmedo; más humedad debería frenarla. Una fórmula muy citada va al revés en invierno e ignora la altitud.",
    ),
    "title_en": "The Formula Where Humid Air Cools a Wet Cloth",
    "title_es": "La Fórmula Donde la Humedad Enfría un Paño",
    "standfirst_en": (
        "Step out of a pool into sticky air and you feel warmer than in dry air, because damp air slows evaporation. "
        "A popular one-line weather formula says the opposite on a cold winter afternoon: add moisture to the air, and its wet thermometer drops. "
        "We traced that slide to one unit-mixing term, checked the heat balance against a 1968 laboratory psychrometer, and wrote down the bounds in Lean."
    ),
    "standfirst_es": (
        "Sal de una alberca hacia aire pegajoso y sientes más calor que en aire seco, porque la humedad frena la evaporación. "
        "Una fórmula meteorológica muy popular dice lo contrario en una tarde fría de invierno: agrega humedad al aire y su termómetro húmedo baja. "
        "Rastreamos esa caída hasta un término que mezcla unidades, comparamos el balance de calor con un psicrómetro de laboratorio de 1968 y escribimos las cotas en Lean."
    ),
    "card_dek_en": (
        "A shortcut formula that adds degrees Celsius to percent humidity, dips backwards as air gets wetter, and ignores mountain altitude. "
        "Slide the humidity and watch the two curves part ways."
    ),
    "card_dek_es": (
        "Una fórmula corta que suma grados Celsius con porcentaje de humedad, baja cuando el aire se vuelve más húmedo e ignora la altitud. "
        "Mueve la humedad y mira separarse las dos curvas."
    ),
    "plate_alt_en": "Two wet-bulb temperature curves against relative humidity at minus ten degrees Celsius: the heat balance rises steadily toward the air temperature while the Stull approximation peaks near thirteen percent and dips down to forty-six percent",
    "plate_alt_es": "Dos curvas de temperatura de bulbo húmedo frente a la humedad relativa a menos diez grados Celsius: el balance de calor sube de forma constante hacia la temperatura del aire mientras la aproximación de Stull alcanza un pico cerca de trece por ciento y baja hasta cuarenta y seis por ciento",
    "plate_credit_en": "Picture: drawn by us from the page's own equations at minus 10 degrees Celsius. Free to reuse with credit, CC BY 4.0.",
    "plate_credit_es": "Imagen: dibujada por nosotros con las ecuaciones de esta página a menos 10 grados Celsius. Puedes reutilizarla si das crédito, CC BY 4.0.",
    "plate_caption_en": "At minus 10 degrees Celsius, adding moisture should steadily raise the wet-bulb temperature (light curve). The shortcut formula (copper) slides downwards from 14 to 46 percent humidity.",
    "plate_caption_es": "A menos 10 grados Celsius, agregar humedad debe subir la temperatura de bulbo húmedo de forma constante (curva clara). La fórmula corta (cobre) baja entre 14 y 46 por ciento de humedad.",
    "pause_en": "At minus 10 degrees Celsius and sea level, raising relative humidity from 14 to 46 percent raises the heat-balance wet-bulb temperature by 1.10 degrees. Stull's formula drops by 1.10 degrees across the same span.",
    "pause_es": "A menos 10 grados Celsius y nivel del mar, subir la humedad relativa de 14 a 46 por ciento sube 1.10 grados la temperatura de bulbo húmedo del balance de calor. La fórmula de Stull baja 1.10 grados en el mismo tramo.",
    "sections": [
        {
            "id": "sec-question",
            "short_en": "The question",
            "short_es": "La pregunta",
            "h2_en": "Two Questions About a Wet Cloth",
            "h2_es": "Dos Preguntas Sobre un Paño Húmedo",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Wrap a damp cloth around a thermometer bulb and wave it in the breeze. Water evaporates from the cloth, taking heat out of the glass, "
                        "so the reading falls below the dry air temperature. Meteorologists call that cooler reading the wet-bulb temperature. "
                        "It decides whether evaporative coolers work in desert homes, whether snow cannons can make snow on a cold night, and how hard human bodies must work to shed heat."
                    ),
                    "es": (
                        "Envuelve el bulbo de un termómetro con un paño húmedo y agítalo en el aire. El agua se evapora del paño y se lleva calor del vidrio, "
                        "así que la lectura baja por debajo de la temperatura del aire seco. En meteorología esa lectura más fría se llama temperatura de bulbo húmedo. "
                        "Define si un enfriador evaporativo sirve en una casa seca, si un cañón de nieve puede fabricar nieve en una noche fría y cuánto le cuesta al cuerpo humano liberar calor."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Ask two plain questions before writing any equation. First: if the air stays at the same temperature and becomes more humid, can a wet cloth get colder? "
                        "No. Wetter air slows evaporation, so less heat leaves the cloth and the wet thermometer must warm up. "
                        "Second: if the wick holds liquid water in unsaturated air, can evaporation leave the cloth warmer than the air around it? "
                        "No. Evaporation removes heat until the air is full of vapor, where evaporation stops and the wet bulb matches the air."
                    ),
                    "es": (
                        "Haz dos preguntas sencillas antes de escribir una sola ecuación. Primera: si el aire sigue a la misma temperatura y se vuelve más húmedo, ¿puede enfriarse más un paño mojado? "
                        "No. El aire más húmedo frena la evaporación, así que sale menos calor del paño y el termómetro húmedo tiene que subir. "
                        "Segunda: si la mecha tiene agua líquida en aire sin saturar, ¿puede la evaporación dejar el paño más caliente que el aire que lo rodea? "
                        "No. La evaporación quita calor hasta que el aire se llena de vapor, momento en que se detiene y el bulbo húmedo iguala al aire."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "In 2011, Roland Stull published a one-line approximation for wet-bulb temperature from air temperature and relative humidity. "
                        "Because it needs no iteration, the expression spread across meteorology notes, snowmaking guides, and code libraries such as NCAR's NCL function wetbulb_stull. "
                        "Stull fit the formula using gene-expression programming over sea-level psychrometric tables between minus 20 and 50 degrees Celsius and 5 to 99 percent humidity, while explicitly warning that it is not valid when air is both cold and dry."
                    ),
                    "es": (
                        "En 2011, Roland Stull publicó una aproximación de una sola línea para la temperatura de bulbo húmedo a partir de la temperatura del aire y la humedad relativa. "
                        "Como no requiere iteraciones, la expresión se extendió en notas de meteorología, guías de fabricación de nieve y bibliotecas de código como la función wetbulb_stull de NCL de NCAR. "
                        "Stull ajustó la fórmula con programación de expresión génica sobre tablas psicrométricas al nivel del mar entre menos 20 y 50 grados Celsius y de 5 a 99 por ciento de humedad, advirtiendo explícitamente que no es válida cuando el aire es a la vez frío y seco."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "We tested Stull's published coefficients against both plain questions. At minus 10 degrees Celsius, well inside the stated temperature range, "
                        "Stull peaks at 12.9 percent humidity (minus 10.98 degrees) and then drops from minus 11.01 at 14 percent to minus 12.11 degrees Celsius at 46 percent. "
                        "At minus 5 degrees Celsius, it drops from minus 7.59 at 9 percent humidity to minus 8.08 at 31 percent. "
                        "At the hot, damp corner of the stated range (43 to 50 degrees Celsius and 99 percent humidity) and at full saturation from 19 degrees Celsius upward, the formula reports a wet bulb warmer than the air."
                    ),
                    "es": (
                        "Probamos los coeficientes publicados de Stull frente a ambas preguntas sencillas. A menos 10 grados Celsius, bien dentro del rango de temperatura indicado, "
                        "Stull alcanza un pico en 12.9 por ciento de humedad (menos 10.98 grados) y luego baja de menos 11.01 en 14 por ciento a menos 12.11 grados Celsius en 46 por ciento. "
                        "A menos 5 grados Celsius, baja de menos 7.59 con 9 por ciento de humedad a menos 8.08 con 31 por ciento. "
                        "En el extremo cálido y húmedo del rango declarado (43 a 50 grados Celsius y 99 por ciento de humedad) y en saturación plena desde 19 grados Celsius en adelante, la fórmula da un bulbo húmedo más caliente que el aire."
                    ),
                },
                {
                    "type": "analogy",
                    "kicker_en": "Think of it this way",
                    "kicker_es": "Piénsalo así",
                    "paras": [(
                        "A curve-fit program is like a tailor who pins a suit to a mannequin at twelve points without checking whether the sleeves bend at the elbow. Between the pins, the cloth can buckle backwards. The comparison stops at the material: below freezing, a real wick can freeze into ice, and then water vapor can turn directly into frost and warm the bulb slightly above the air—a physical effect we check separately below.",
                        "Un programa de ajuste de curvas es como un sastre que fija un traje con alfileres en doce puntos sin revisar si las mangas doblan en el codo. Entre un alfiler y otro, la tela puede doblarse al revés. Hasta ahí llega la comparación: bajo cero, una mecha real puede congelarse, y entonces el vapor puede formar escarcha y calentar ligeramente el bulbo por encima del aire, un efecto físico que revisamos aparte más abajo.",
                    )],
                },
            ],
        },
        {
            "id": "sec-cause",
            "short_en": "The mixed term",
            "short_es": "El término mezclado",
            "h2_en": "Adding Degrees Celsius to Percent Humidity",
            "h2_es": "Sumar Grados Celsius Con Porcentaje de Humedad",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Look closely at the second term of Stull's expression: arctan(T + RH). It adds air temperature in degrees Celsius directly to relative humidity in percent. "
                        "Those two quantities do not share physical units. When air temperature is negative and humidity approaches the opposite number—such as minus 10 degrees and 10 percent humidity, "
                        "or minus 15 degrees and 15 percent—the sum T + RH crosses zero. Across that narrow crossing, arctan(T + RH) jumps rapidly upward by nearly three radians (roughly three degrees in the output)."
                    ),
                    "es": (
                        "Mira con cuidado el segundo término de la expresión de Stull: arctan(T + RH). Suma la temperatura del aire en grados Celsius directamente con la humedad relativa en porcentaje. "
                        "Esas dos cantidades no comparten unidades físicas. Cada vez que la temperatura del aire es negativa y la humedad se acerca al número opuesto —como menos 10 grados y 10 por ciento de humedad, "
                        "o menos 15 grados y 15 por ciento— la suma T + RH cruza por cero. En ese cruce estrecho, arctan(T + RH) da un salto rápido hacia arriba de casi tres radianes (alrededor de tres grados en el resultado)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Once RH passes the crossing, the jump flattens out. Meanwhile the first term, T times arctan(0.151977 sqrt(RH + 8.313659)), multiplies a negative temperature T by an increasing function of RH, "
                        "so it pulls the curve downward. Until the fourth term (+0.00391838 RH^1.5 arctan(0.023101 RH)) catches up around 46 percent humidity, the whole formula slides downhill as the air gets wetter. "
                        "At minus 20 degrees Celsius and 5 percent humidity—inside Stull's cold-and-dry caveat zone—the formula outputs minus 17.59 degrees, which is 2.41 degrees warmer than the air."
                    ),
                    "es": (
                        "En cuanto RH rebasa ese cruce, el salto se aplana. Mientras tanto, el primer término, T por arctan(0.151977 sqrt(RH + 8.313659)), multiplica una temperatura negativa T por una función creciente de RH, "
                        "así que jala la curva hacia abajo. Hasta que el cuarto término (+0.00391838 RH^1.5 arctan(0.023101 RH)) la alcanza cerca de 46 por ciento de humedad, toda la fórmula resbala cuesta abajo conforme el aire se humedece. "
                        "A menos 20 grados Celsius y 5 por ciento de humedad —dentro de la esquina fría y seca sobre la que Stull advirtió— la fórmula arroja menos 17.59 grados, es decir 2.41 grados más caliente que el aire."
                    ),
                },
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "Wet-bulb temperature at minus 10 degrees Celsius and sea-level pressure (1013.25 hPa), in degrees Celsius",
                    "caption_es": "Temperatura de bulbo húmedo a menos 10 grados Celsius y presión al nivel del mar (1013.25 hPa), en grados Celsius",
                    "headers_en": ["Relative humidity", "Heat balance (liquid)", "Heat balance (ice)", "Stull formula"],
                    "headers_es": ["Humedad relativa", "Balance de calor (líquido)", "Balance de calor (hielo)", "Fórmula de Stull"],
                    "rows": [
                        ["10%", "-13.04", "-12.96", "-11.88"],
                        ["14%", "-12.90", "-12.81", "-11.01"],
                        ["20%", "-12.69", "-12.58", "-11.38"],
                        ["30%", "-12.35", "-12.21", "-11.86"],
                        ["46%", "-11.80", "-11.62", "-12.11"],
                        ["70%", "-10.99", "-10.74", "-11.67"],
                        ["95%", "-10.16", "-9.85", "-10.50"],
                        ["100%", "-10.00", "-9.67", "-10.20"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Look at the third column of that table too. Meteorological relative humidity below freezing is defined against liquid water, and Stull's fit targets liquid water as well. "
                        "If a thermometer wick freezes into ice instead, the vapor pressure over ice is lower than over supercooled liquid water. "
                        "At minus 10 degrees Celsius, air reaches ice saturation at 90.7 percent liquid-referenced humidity. Above that point, frost deposits onto an ice-coated bulb and releases latent heat, "
                        "warming the frozen bulb to minus 9.67 degrees at 100 percent humidity. You can flip between the liquid wick and the frozen wick in the Deep Lab on this page."
                    ),
                    "es": (
                        "Mira también la tercera columna de esa tabla. Bajo cero, la humedad relativa en meteorología se define respecto al agua líquida, y el ajuste de Stull también apunta al agua líquida. "
                        "Si la mecha del termómetro se congela, la presión de vapor sobre hielo es menor que sobre agua líquida sobreenfriada. "
                        "A menos 10 grados Celsius, el aire satura respecto al hielo en 90.7 por ciento de humedad referida a líquido. Arriba de ese punto, se deposita escarcha sobre el bulbo helado y libera calor latente, "
                        "calentando el bulbo congelado hasta menos 9.67 grados en saturación plena. Puedes alternar entre mecha líquida y mecha congelada en el Laboratorio Profundo de esta página."
                    ),
                },
            ],
        },
        {
            "id": "sec-balance",
            "short_en": "Heat balance",
            "short_es": "Balance de calor",
            "h2_en": "Follow the Energy Instead of Fitting a Curve",
            "h2_es": "Seguir la Energía en Vez de Ajustar una Curva",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "You do not need a complicated curve fit to compute wet-bulb temperature. In an insulated channel where air passes over liquid water until the air saturates at constant pressure, "
                        "the sensible heat the air loses in cooling from T down to Tw equals the latent heat needed to evaporate enough water to raise its humidity ratio from w up to the saturation value ws(Tw, P)."
                    ),
                    "es": (
                        "No hace falta un ajuste de curvas complicado para calcular la temperatura de bulbo húmedo. En un conducto aislado donde el aire pasa sobre agua líquida hasta saturarse a presión constante, "
                        "el calor sensible que pierde el aire al enfriarse de T hasta Tw iguala al calor latente necesario para evaporar el agua que sube su razón de humedad de w hasta el valor de saturación ws(Tw, P)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Adiabatic-saturation enthalpy balance",
                    "label_es": "Balance de entalpía de saturación adiabática",
                    "formula": "(c_p + w c_pv)(T − T_w) = L_v(T_w) · [w_s(T_w, P) − w]",
                    "note_en": "T is dry-bulb temperature, Tw wet-bulb temperature, P station pressure, w the air's humidity ratio (mass of vapor per mass of dry air), ws(Tw, P) = 0.621945 e_s(Tw) / (P − e_s(Tw)) the saturation humidity ratio, c_p = 1.006 kJ/(kg K), c_pv = 1.86 kJ/(kg K), and L_v(Tw) = 2501 + (1.86 − 4.186) Tw kJ/kg using Hyland–Wexler saturation vapor pressure. Because the left side falls strictly with Tw and the right side rises strictly with Tw, 70 steps of bisection find the unique root in pure standard-library Python or JavaScript.",
                    "note_es": "T es la temperatura seca, Tw la de bulbo húmedo, P la presión de la estación, w la razón de humedad del aire (masa de vapor por masa de aire seco), ws(Tw, P) = 0.621945 e_s(Tw) / (P − e_s(Tw)) la razón de humedad de saturación, c_p = 1.006 kJ/(kg K), c_pv = 1.86 kJ/(kg K) y L_v(Tw) = 2501 + (1.86 − 4.186) Tw kJ/kg con la presión de vapor de Hyland–Wexler. Como el lado izquierdo baja de forma estricta con Tw y el derecho sube, 70 pasos de bisección encuentran la raíz única en Python o JavaScript estándar.",
                },
                {
                    "type": "p",
                    "en": (
                        "Notice that station pressure P sits right inside ws(Tw, P). Climb to a mountain city, and P drops while the saturation vapor pressure e_s(Tw) stays fixed by temperature. "
                        "So each kilogram of thinner air can hold more grams of water vapor before saturating. More evaporation takes place before the cloth reaches balance, and the wet bulb cools further. "
                        "Stull's formula takes no pressure input at all, because it was fit only at sea level (1013.25 hPa)."
                    ),
                    "es": (
                        "Fíjate que la presión de la estación P aparece justo dentro de ws(Tw, P). Sube a una ciudad de montaña y P baja mientras la presión de vapor de saturación e_s(Tw) sigue fija por la temperatura. "
                        "Así cada kilogramo de aire más delgado puede cargar más gramos de vapor antes de saturarse. Se evapora más agua antes de llegar al equilibrio y el bulbo húmedo se enfría más. "
                        "La fórmula de Stull ni siquiera acepta presión como entrada, porque se ajustó solo al nivel del mar (1013.25 hPa)."
                    ),
                },
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "Wet-bulb temperature at 25 degrees Celsius and 30 percent humidity across elevation (degrees Celsius)",
                    "caption_es": "Temperatura de bulbo húmedo a 25 grados Celsius y 30 por ciento de humedad según la altitud (grados Celsius)",
                    "headers_en": ["Place", "Pressure (hPa)", "Heat balance", "Stull formula", "Difference"],
                    "headers_es": ["Lugar", "Presión (hPa)", "Balance de calor", "Fórmula de Stull", "Diferencia"],
                    "rows": [
                        [("Sea level", "Nivel del mar"), "1013.2", "14.42", "14.59", "+0.17"],
                        [("Albuquerque, 1619 m", "Albuquerque, 1619 m"), "842.0", "13.67", "14.59", "+0.92"],
                        [("Denver, 1647 m", "Denver, 1647 m"), "830.0", "13.62", "14.59", "+0.98"],
                        [("Mexico City, 2303 m", "Ciudad de México, 2303 m"), "774.3", "13.34", "14.59", "+1.25"],
                        [("Toluca, 2720 m", "Toluca, 2720 m"), "738.5", "13.15", "14.59", "+1.44"],
                    ],
                },
            ],
        },
        {
            "id": "sec-measured",
            "short_en": "Ask an instrument",
            "short_es": "Pregúntale al instrumento",
            "h2_en": "Check Against a Laboratory Psychrometer and Weather Stations",
            "h2_es": "Contrastar Con un Psicrómetro de Laboratorio y Estaciones",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "An equation should be tested against real thermometers, not only against another equation. In 1968, Lewis Greenspan and Arnold Wexler at the U.S. National Bureau of Standards "
                        "built a laboratory adiabatic saturation psychrometer and published 16 directly measured water-air runs at room and warm temperatures (24.6 to 37.1 degrees Celsius, pressures 0.9737 to 1.0008 bar, dry inlet air). "
                        "Two runs at the highest gas flow (6.2 liters per minute) failed their own saturation check and were set aside in their restricted-flow summary."
                    ),
                    "es": (
                        "Una ecuación debe ponerse a prueba frente a termómetros reales, no solo frente a otra ecuación. En 1968, Lewis Greenspan y Arnold Wexler, en la Oficina Nacional de Normas de Estados Unidos, "
                        "construyeron un psicrómetro de saturación adiabática en laboratorio y publicaron 16 corridas medidas directamente con aire y agua (24.6 a 37.1 grados Celsius, presiones de 0.9737 a 1.0008 bar, aire seco a la entrada). "
                        "Dos corridas al flujo más alto (6.2 litros por minuto) fallaron su propio criterio de saturación completa y quedaron aparte en su resumen de flujo restringido."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Across the 14 restricted-flow laboratory runs (1.4 and 2.1 liters per minute), our 15-line enthalpy-balance solver matches the directly measured wet-bulb thermometer to a mean absolute difference of 0.023 degrees Celsius "
                        "and a largest difference of 0.070 degrees Celsius. Including the 2 rejected high-flow runs, the 16-run mean absolute difference is 0.036 degrees Celsius (max 0.140 degrees). "
                        "Because those laboratory runs used dry inlet air (0 percent humidity), Stull's formula is outside its 5 percent lower boundary there and is not scored on them."
                    ),
                    "es": (
                        "En las 14 corridas de flujo restringido (1.4 y 2.1 litros por minuto), nuestro solucionador de balance de entalpía de 15 líneas coincide con el termómetro húmedo medido directamente con una diferencia media absoluta de 0.023 grados Celsius "
                        "y una diferencia máxima de 0.070 grados Celsius. Incluyendo las 2 corridas descartadas de flujo alto, la diferencia media de las 16 corridas es de 0.036 grados Celsius (máxima de 0.140 grados). "
                        "Como esas pruebas usaron aire seco a la entrada (0 por ciento de humedad), la fórmula de Stull queda fuera de su límite inferior de 5 por ciento y no se califica en ellas."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "To see how Stull behaves on real weather inside its stated domain, we inspected 2026 hourly observations from NOAA's Global Historical Climatology Network across five climates. "
                        "An important provenance boundary applies: in modern automated NOAA station files, air temperature, dew point, and station pressure are measured by station sensors, while the wet_bulb_temperature column carries Measurement_Code D, "
                        "meaning NOAA derives it from those measured inputs using a ventilated-psychrometer equation. As Greenspan and Wexler showed in their Table 5, an open ventilated wick differs slightly from an insulated adiabatic saturator because water vapor diffuses slightly faster in air than heat does (Lewis number near 0.85 to 0.9), and that gap grows with the wet-bulb depression."
                    ),
                    "es": (
                        "Para ver cómo se comporta Stull en clima real dentro de su dominio declarado, revisamos observaciones horarias de 2026 de la red GHCNh de la NOAA en cinco climas. "
                        "Aquí importa una frontera clara de procedencia: en los archivos modernos automatizados de la NOAA, la temperatura del aire, el punto de rocío y la presión de estación los miden sensores físicos, mientras que la columna wet_bulb_temperature lleva el código de medición D, "
                        "lo que indica que la NOAA la deriva de esas lecturas medidas mediante una ecuación de psicrómetro ventilado. Como mostraron Greenspan y Wexler en su Tabla 5, una mecha ventilada abierta difiere un poco de un saturador adiabático aislado porque el vapor de agua difunde algo más rápido que el calor en el aire (número de Lewis cercano a 0.85 a 0.9), y esa brecha crece con el enfriamiento del bulbo."
                    ),
                },
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "Six real 2026 hourly NOAA GHCNh readings (T, dew point and pressure measured; NOAA wet bulb carries code D)",
                    "caption_es": "Seis lecturas horarias reales de NOAA GHCNh de 2026 (T, punto de rocío y presión medidos; bulbo húmedo NOAA con código D)",
                    "headers_en": ["Station (2026 UTC)", "T / RH / P", "NOAA (D)", "Heat balance", "Stull"],
                    "headers_es": ["Estación (2026 UTC)", "T / RH / P", "NOAA (D)", "Balance", "Stull"],
                    "rows": [
                        [("Fairbanks, AK · Mar 17", "Fairbanks, AK · 17 mar"), "-20.0 °C · 38.4% · 996.5 hPa", "-20.8", "-21.05", "-20.12"],
                        [("Fairbanks, AK · Mar 21", "Fairbanks, AK · 21 mar"), "-12.8 °C · 37.3% · 1002.8 hPa", "-14.6", "-14.57", "-14.28"],
                        [("Denver, CO · Dec 13", "Denver, CO · 13 dic"), "2.2 °C · 12.0% · 829.6 hPa", "-4.7", "-4.45", "-3.29"],
                        [("Albuquerque, NM · Dec 24", "Albuquerque, NM · 24 dic"), "0.6 °C · 20.7% · 842.0 hPa", "-5.1", "-4.86", "-4.10"],
                        [("Savannah, GA · May 18", "Savannah, GA · 18 may"), "19.4 °C · 100.0% · 1020.6 hPa", "19.4", "19.40", "19.41"],
                        [("Phoenix, AZ · Jul 2", "Phoenix, AZ · 2 jul"), "37.8 °C · 5.0% · 970.8 hPa", "15.6", "15.29", "14.73"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Look at the Denver reading on December 13, 2026: cold, dry air at 829.6 hPa. The enthalpy balance lands within 0.25 degrees of NOAA's station-pressure calculation, "
                        "while Stull sits 1.41 degrees too high because it knows neither the altitude nor the low-humidity curve shape. "
                        "And in the Savannah reading on May 18, 2026 at 100 percent saturation and 19.4 degrees Celsius, NOAA's value and the heat balance match the dry-bulb temperature while Stull creeps above it at 19.41 degrees."
                    ),
                    "es": (
                        "Mira la lectura de Denver del 13 de diciembre de 2026: aire frío y seco a 829.6 hPa. El balance de entalpía queda a 0.25 grados del cálculo con presión de estación de la NOAA, "
                        "mientras Stull queda 1.41 grados por arriba porque ignora tanto la altitud como la forma de la curva a baja humedad. "
                        "Y en la lectura de Savannah del 18 de mayo de 2026 con 100 por ciento de saturación y 19.4 grados Celsius, el valor de la NOAA y el balance igualan la temperatura seca mientras Stull se pasa a 19.41 grados."
                    ),
                },
            ],
        },
        {
            "id": "sec-proof",
            "short_en": "The proof",
            "short_es": "La demostración",
            "h2_en": "Bounds From the Enthalpy Balance",
            "h2_es": "Cotas Del Balance de Entalpía",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Why can the enthalpy balance not slide backwards with humidity or climb above the air temperature for a liquid wick? "
                        "Because those properties do not depend on delicate curve-fit constants. They follow from one structural fact: saturation humidity ratio increases strictly with temperature and decreases strictly with pressure. "
                        "We formalized the abstract integer-scaled balance and SI dimension check in Lean 4 (zero external imports, no sorry, no custom axioms). Here is the monotonicity theorem copied from the file:"
                    ),
                    "es": (
                        "¿Por qué el balance de entalpía no puede bajar con la humedad ni subir por encima de la temperatura del aire en una mecha líquida? "
                        "Porque esas propiedades no dependen de constantes delicadas de un ajuste. Se siguen de un hecho estructural: la razón de humedad de saturación sube estrictamente con la temperatura y baja estrictamente con la presión. "
                        "Formalizamos el balance abstracto en enteros escalados y la revisión de dimensiones SI en Lean 4 (sin importaciones externas, sin sorry y sin axiomas propios). Este es el teorema de monotonía copiado del archivo:"
                    ),
                },
                {
                    "type": "lean",
                    "label_en": "Humidity monotonicity, in Lean 4",
                    "label_es": "Monotonía en humedad, en Lean 4",
                    "file": f"skills/essays/{SLUG}/WetBulbBounds.lean",
                    "theorem": "wetter_air_raises_wet_bulb",
                    "link_en": "Open the full proof file on GitHub",
                    "link_es": "Abre el archivo completo de la demostración en GitHub",
                },
                {
                    "type": "p",
                    "en": (
                        "The same Lean file contains twelve main theorems (plus four helper lemmas): the cooling ceiling (Tw <= T), the dew-point floor (Td <= Tw), uniqueness at saturation (Tw = T when w = ws(T)), "
                        "strict rise with humidity, strict drop when lower pressure raises the saturation curve in unsaturated air, and the dimensional check showing that temperature and relative humidity carry unequal SI exponents."
                    ),
                    "es": (
                        "El mismo archivo Lean contiene doce teoremas principales (más cuatro lemas auxiliares): el techo de enfriamiento (Tw <= T), el piso del punto de rocío (Td <= Tw), unicidad en saturación (Tw = T cuando w = ws(T)), "
                        "subida estricta con la humedad, bajada estricta cuando menor presión eleva la curva de saturación en aire sin saturar, y la revisión dimensional que muestra que la temperatura y la humedad relativa tienen exponentes SI distintos."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "What the Lean file does not check",
                    "kicker_es": "Lo que el archivo Lean no revisa",
                    "paras": [(
                        "The Lean file checks the constant-heat-capacity, constant-latent-heat abstract monotone enthalpy balance (assuming a root exists) and SI dimensions. It does not evaluate Stull's arctangent curve or Hyland–Wexler exponentials; our Python verifier checks those numerically against the NBS 1968 laboratory runs and the NOAA 2026 rows.",
                        "El archivo Lean revisa el balance de entalpía monótono abstracto con calor específico y calor latente constantes (suponiendo que existe raíz) y las dimensiones SI. No evalúa la curva arcotangente de Stull ni las exponenciales de Hyland–Wexler; nuestro verificador en Python revisa esas cifras contra las corridas de laboratorio NBS de 1968 y las filas NOAA de 2026.",
                    )],
                },
            ],
        },
        {
            "id": "sec-limits",
            "short_en": "Limits",
            "short_es": "Límites",
            "h2_en": "What We Did Not Measure and Where to Use Care",
            "h2_es": "Lo Que No Medimos y Dónde Tener Cuidado",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Stull's 2011 paper was candid about its own purpose: a fast sea-level shortcut with mean absolute error below 0.3 degrees Celsius across most warm, sea-level conditions, "
                        "not a pressure-aware or sub-freezing thermodynamic solver. Within warm coastal air between 15 and 95 percent humidity, it stays close to the enthalpy balance. "
                        "The hazard arrives when code copies the formula into mountain cities, winter snowmaking scripts, or boundary checks without enforcing its sea-level and warm-air limits."
                    ),
                    "es": (
                        "El artículo de Stull de 2011 fue franco sobre su propósito: un atajo rápido al nivel del mar con error medio absoluto menor de 0.3 grados Celsius en la mayoría de las condiciones templadas a nivel del mar, "
                        "no un solucionador termodinámico para altitud ni temperaturas bajo cero. En aire costero templado entre 15 y 95 por ciento de humedad, se mantiene cerca del balance de entalpía. "
                        "El riesgo aparece cuando un programa copia la fórmula para ciudades de montaña, guías de nieve invernal o revisiones de límites sin exigir sus condiciones de nivel del mar y aire templado."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Our enthalpy balance has boundaries too. It models ideal adiabatic saturation (Lewis number equal to 1) with constant specific heats and no real-gas virial enhancement factor. "
                        "In very dry desert heat, an unshielded sling psychrometer can read a few tenths of a degree higher than adiabatic saturation because of radiation and Lewis-number transport, "
                        "and for climate heat-stress assessments Davies-Jones (2008) or Buzan et al. (2015) evaluate pseudoadiabatic wet-bulb temperature along moist adiabats rather than constant-pressure mixing."
                    ),
                    "es": (
                        "Nuestro balance de entalpía también tiene límites. Modela saturación adiabática ideal (número de Lewis igual a 1) con calores específicos constantes y sin factor de mejora de gas real. "
                        "En calor desértico muy seco, un psicrómetro de honda sin pantalla puede marcar unas décimas de grado más que la saturación adiabática por radiación y transporte de Lewis, "
                        "y para evaluaciones climáticas de estrés térmico Davies-Jones (2008) o Buzan y colaboradores (2015) calculan el bulbo húmedo pseudoadiabático a lo largo de adiabáticas húmedas en lugar de mezcla a presión constante."
                    ),
                },
                {
                    "type": "link",
                    "url": "../air-pressure-rises-as-you-climb/",
                    "en": "Related story on mountain pressure in weather code: The Code Where Air Pressure Rises as You Climb",
                    "es": "Historia relacionada sobre presión en montaña en código meteorológico: El Código Donde la Presión del Aire Sube al Subir",
                },
                {
                    "type": "link",
                    "url": "../bigger-cooler-cools-less/",
                    "en": "Another formula caught by a monotonicity question: The Cooler That Got Worse as It Got Bigger",
                    "es": "Otra fórmula delatada por una pregunta de monotonía: El Enfriador Que Empeoraba al Crecer",
                },
            ],
        },
    ],
    "boundary_en": "This page studies psychrometric equations and public observations for research and education. Do not use it for clinical heat-stress guidance, occupational safety limits, or HVAC engineering design.",
    "boundary_es": "Esta página estudia ecuaciones psicrométricas y observaciones públicas con fines de investigación y educación. No la uses para orientación clínica de golpe de calor, límites de seguridad laboral ni diseño de climatización.",
    "sidenotes": [
        {
            "label_en": "Why 70 bisection steps are enough",
            "label_es": "Por qué bastan 70 pasos de bisección",
            "en": "Cutting a 130-degree bracket in half 70 times narrows the wet-bulb root to less than 10⁻¹⁸ degrees—beyond 64-bit floating-point precision—with zero risk of Newton overshoot.",
            "es": "Partir a la mitad un intervalo de 130 grados 70 veces estrecha la raíz de bulbo húmedo a menos de 10⁻¹⁸ grados —más allá de la precisión de punto flotante de 64 bits— sin riesgo de sobrepaso de Newton.",
        },
        {
            "label_en": "Adiabatic vs. ventilated psychrometer",
            "label_es": "Psicrómetro adiabático frente a ventilado",
            "en": "Greenspan and Wexler (1968) insulated their saturator so exit air reached full saturation at the wet-bulb temperature, removing radiation error and bringing the psychrometric ratio to 1.000.",
            "es": "Greenspan y Wexler (1968) aislaron su saturador para que el aire de salida llegara a saturación plena a la temperatura de bulbo húmedo, quitando el error por radiación y llevando la razón psicrométrica a 1.000.",
        },
        {
            "label_en": "Liquid vs. ice below 0 °C",
            "label_es": "Líquido frente a hielo bajo 0 °C",
            "en": "Because water molecules escape ice less easily than supercooled water, air at minus 10 degrees Celsius and 95 percent liquid-referenced humidity is already supersaturated over ice.",
            "es": "Como las moléculas de agua escapan del hielo con menos facilidad que del agua sobreenfriada, el aire a menos 10 grados Celsius y 95 por ciento de humedad referida a líquido ya está sobresaturado respecto al hielo.",
        },
    ],
    "sources": [
        {
            "id": "ES25-STULL2011",
            "citation": "Stull, R. — Wet-Bulb Temperature from Relative Humidity and Air Temperature, Journal of Applied Meteorology and Climatology 50(11), 2267–2269",
            "doi": "10.1175/JAMC-D-11-0143.1",
            "year": 2011,
            "role_en": "Source of the gene-expression approximation tested on this page, including its stated sea-level domain and cold-dry caveat.",
            "role_es": "Fuente de la aproximación por expresión génica probada en esta página, incluyendo su dominio declarado al nivel del mar y su advertencia en frío seco.",
        },
        {
            "id": "ES25-GREENSPAN1968",
            "citation": "Greenspan, L., & Wexler, A. — An adiabatic saturation psychrometer, Journal of Research of the National Bureau of Standards, Section C: Engineering and Instrumentation 72C(1), 33–47",
            "doi": "10.6028/jres.072c.004",
            "year": 1968,
            "role_en": "Primary laboratory psychrometer measurements (Table 1, 16 water-air runs) and enthalpy-balance equation (Eq. 1) used to check our solver.",
            "role_es": "Mediciones primarias de psicrómetro de laboratorio (Tabla 1, 16 corridas aire-agua) y ecuación de balance de entalpía (Ec. 1) usadas para revisar nuestro solucionador.",
        },
        {
            "id": "ES25-DAVIESJONES2008",
            "citation": "Davies-Jones, R. — An Efficient and Accurate Method for Computing the Wet-Bulb Temperature along Pseudoadiabats, Monthly Weather Review 136(7), 2764–2785",
            "doi": "10.1175/2007MWR2224.1",
            "year": 2008,
            "role_en": "Standard meteorological method for pseudoadiabatic wet-bulb temperature contrasted with constant-pressure adiabatic saturation.",
            "role_es": "Método meteorológico estándar para temperatura de bulbo húmedo pseudoadiabática contrastado con saturación adiabática a presión constante.",
        },
        {
            "id": "ES25-BUZAN2015",
            "citation": "Buzan, J. R., Oleson, K., & Huber, M. — Implementation and comparison of a suite of heat stress metrics within the Community Land Model version 4.5, Geoscientific Model Development 8(2), 151–170",
            "doi": "10.5194/gmd-8-151-2015",
            "year": 2015,
            "role_en": "Compares wet-bulb algorithms in climate-model heat stress pipelines.",
            "role_es": "Compara algoritmos de bulbo húmedo en cálculos climáticos de estrés térmico.",
        },
        {
            "id": "ES25-CORPART2024",
            "citation": "Corpart, M., Restagno, F., & Boulogne, F. — Measuring relative humidity from evaporation with a wet-bulb thermometer: The psychrometer, American Journal of Physics 92(1), 36–42",
            "doi": "10.1119/5.0154559",
            "year": 2024,
            "role_en": "Modern physical derivation of wet-bulb evaporation and Lewis-number effects.",
            "role_es": "Derivación física moderna de la evaporación en bulbo húmedo y los efectos del número de Lewis.",
        },
        {
            "id": "ES25-ALDUCHOV1996",
            "citation": "Alduchov, O. A., & Eskridge, R. E. — Improved Magnus Form Approximation of Saturation Vapor Pressure, Journal of Applied Meteorology 35(4), 601–609",
            "doi": "10.1175/1520-0450(1996)035<0601:IMFAOS>2.0.CO;2",
            "year": 1996,
            "role_en": "Reference comparison of saturation vapor pressure formulations over liquid water and ice.",
            "role_es": "Comparación de referencia de formulaciones de presión de vapor de saturación sobre agua líquida y hielo.",
        },
        {
            "id": "ES25-KONG2024",
            "citation": "Kong, Q., & Huber, M. — A New, Zero-Iteration Analytic Implementation of Wet-Bulb Globe Temperature: Development, Validation, and Comparison With Other Methods, GeoHealth 8(10)",
            "doi": "10.1029/2024GH001068",
            "year": 2024,
            "role_en": "Recent comparison of analytic and iterative wet-bulb methods across climate regimes.",
            "role_es": "Comparación reciente de métodos analíticos e iterativos de bulbo húmedo en distintos regímenes climáticos.",
        },
        {
            "id": "ES25-NCEI",
            "citation": "Menne, M., Noone, S., Casey, N., Dunn, R., et al. — Global Historical Climatology Network-hourly (GHCNh), Version 1, NOAA National Centers for Environmental Information",
            "url": "https://doi.org/10.25921/jp3d-3v19",
            "year": 2024,
            "role_en": "Source of the 2026 hourly station observations for Fairbanks, Denver, Albuquerque, Savannah, and Phoenix (retrieved January 1, 2027).",
            "role_es": "Fuente de las observaciones horarias de 2026 de Fairbanks, Denver, Albuquerque, Savannah y Phoenix (consultado el 1 de enero de 2027).",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_wet_bulb.py",
    "ai_line_en": (
        "AI contribution: an AI assistant tested Stull's coefficients against monotonicity and altitude bounds, checked the enthalpy balance against Greenspan and Wexler's 1968 table and 2026 NOAA station files, wrote the Lean 4 companion, and drafted this essay in both languages. "
        "The NBS 1968 measurements, NOAA station files, Lean checker, and Python verifier decided every number stated here."
    ),
    "ai_line_es": (
        "Contribución de IA: un asistente de IA probó los coeficientes de Stull contra cotas de monotonía y altitud, revisó el balance de entalpía frente a la tabla de Greenspan y Wexler de 1968 y archivos de estaciones NOAA de 2026, escribió el archivo Lean 4 y redactó este ensayo en ambos idiomas. "
        "Las mediciones NBS de 1968, los archivos de la NOAA, el revisor Lean y el verificador en Python decidieron cada cifra aquí escrita."
    ),
}
