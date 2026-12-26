# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.22 · The Code Where Air Pressure Rises as You Climb.

A helper in a published package (meteorology-conversion 1.0.3) turns Celsius into kelvin backwards, so its air pressure
rises with height. This module holds the formula, the formula as coded, and the bilingual (EN / es-MX tu-form) essay.
Standard library only. Proof, barometer readings and scene results live in skills/essays/air-pressure-rises-as-you-climb/.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

CODE = "ES.22"
SLUG = "air-pressure-rises-as-you-climb"
PLATE_SLUG = "essay22"
SKILL_DIR = Path(__file__).resolve().parents[3] / "skills" / "essays" / SLUG
SEA_HPA = 1013.25
COOLING = 0.0065  # kelvin per meter
POWER = 9.807 / (COOLING * 287.0)


def _hpa(height_m: float, kelvin: float) -> float:
    if not (math.isfinite(height_m) and math.isfinite(kelvin) and -500 <= height_m <= 9000):
        raise ValueError("height must be between -500 and 9000 meters")
    return SEA_HPA * (1 - COOLING * height_m / kelvin) ** POWER


def pressure(height_m: float, celsius: float) -> float:
    """Air pressure in hPa at a height, from the air temperature there."""
    return _hpa(height_m, celsius + 273.15)


def pressure_package(height_m: float, celsius: float) -> float:
    """The same line as coded in meteorology-conversion 1.0.3: it subtracts 273.15. Kept as the planted defect."""
    return _hpa(height_m, celsius - 273.15)


def barometers() -> list[dict[str, str]]:
    with (SKILL_DIR / "barometers.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def scenes() -> dict:
    return json.loads((SKILL_DIR / "scenes.json").read_text(encoding="utf-8"))


ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "search_words": "mountain montaña weather clima nasa ecostress evapotranspiration evapotranspiración altitude altitud mexico city ciudad de méxico celsius kelvin barometer barómetro water agua",
    "skill_dir": SLUG,
    "verifier": "verify_essay_pressure.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-25",
    "published": "2026-12-25",
    "instrument": {"kind": "water_bands"},
    "instrument_kind": "water_bands",
    "kicker_en": "Cross-Scale Essay · ES.22 · Movement VII · Mountains, Water & Code",
    "kicker_es": "Ensayo entre Escalas · ES.22 · Movimiento VII · Montañas, Agua y Código",
    "reading_time_en": "7 min read",
    "reading_time_es": "7 min de lectura",
    "seo": (
        "The Code Where Air Pressure Rises as You Climb",
        "Air gets thinner as you climb. One line of code said the opposite. Climb with it, then see satellite maps of water before and after the code is corrected.",
        "El Código Donde la Presión del Aire Sube al Subir",
        "El aire se adelgaza al subir. Una línea de código decía lo contrario. Sube con ella y mira mapas satelitales del agua antes y después de corregir el código.",
    ),
    "title_en": "The Code Where Air Pressure Rises as You Climb",
    "title_es": "El Código Donde la Presión del Aire Sube al Subir",
    "series_en": "One of three stories about answers that must never happen: a cooler, a satellite, a mountain.",
    "series_es": "Una de tres historias sobre respuestas que nunca deberían pasar: un enfriador, un satélite, una montaña.",
    "standfirst_en": (
        "Drive from the beach to the mountains and your ears pop, because the air is getting thinner. In one published program, the same trip "
        "makes the air thicker. We followed that one line of code into satellite maps of water, and then asked a barometer in Mexico City."
    ),
    "standfirst_es": (
        "Maneja de la playa a la montaña y se te tapan los oídos, porque el aire se va adelgazando. En un programa publicado, el mismo viaje "
        "vuelve el aire más denso. Seguimos esa línea de código hasta unos mapas satelitales del agua y luego le preguntamos a un barómetro de la Ciudad de México."
    ),
    "card_dek_en": "One backwards conversion made mountain air thicker than sea air. Climb, then slide across a real satellite map, before and after the code is corrected.",
    "card_dek_es": "Una conversión al revés hizo el aire de la montaña más denso que el del mar. Sube y luego recorre un mapa satelital real, antes y después de corregir el código.",
    "plate_alt_en": "A satellite map of water leaving the land over the Colorado Rockies, split down the middle. The left half, as published, is darker than the right half, with the code corrected",
    "plate_alt_es": "Un mapa satelital del agua que la tierra y las plantas le dan al aire en las Rocosas de Colorado, partido a la mitad. La mitad izquierda, tal como se publicó, es más oscura que la derecha, con el código corregido",
    "plate_credit_en": "Map: made by us from NASA ECOSTRESS data. Contains modified Copernicus Sentinel data 2026.",
    "plate_credit_es": "Mapa: hecho por nosotros con datos ECOSTRESS de la NASA. Contiene datos modificados de Copernicus Sentinel (Contains modified Copernicus Sentinel data 2026).",
    "predict": {
        "question_en": "You climb from a beach to a weather station in Mexico City, 2303 meters up. What happens to the air pressure?",
        "question_es": "Subes de una playa a una estación meteorológica en la Ciudad de México, a 2303 metros de altura. ¿Qué le pasa a la presión del aire?",
        "answer": "b",
        "choices": [
            {"id": "a", "en": "It rises by about a third.", "es": "Sube cerca de un tercio."},
            {"id": "b", "en": "It falls by about a quarter.", "es": "Baja cerca de una cuarta parte."},
            {"id": "c", "en": "It stays the same.", "es": "Se queda igual."},
        ],
        "explain_en": "There is less air above you, so it presses less. The code in this story gives the first answer.",
        "explain_es": "Hay menos aire encima de ti, así que aprieta menos. El código de esta historia da la primera respuesta.",
    },
    "sections": [
        {
            "id": "sec-line",
            "short_en": "One line",
            "short_es": "Una línea",
            "h2_en": "One Line, Backwards",
            "h2_es": "Una Línea al Revés",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Air has weight, and you live at the bottom of it. Climb, and there is less of it above you, so it presses on you less. A formula gives the pressure at any height, "
                        "but it needs the temperature in kelvin, a scale that starts at absolute zero. To get there from Celsius, you add 273.15."
                    ),
                    "es": (
                        "El aire pesa, y tú vives en el fondo. Si subes, queda menos aire encima de ti, así que te aprieta menos. Una fórmula da la presión a cualquier altura, "
                        "pero necesita la temperatura en kelvin, una escala que empieza en el cero absoluto. Para llegar ahí desde Celsius, se suma 273.15."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "A helper in a free Python package subtracted it instead. A mild day of 20 degrees became 253.15 below zero, on a scale that has nothing below zero. "
                        "That flips a minus sign deep in the formula, and the pressure starts to climb with the mountain."
                    ),
                    "es": (
                        "Una función de un paquete gratuito de Python lo restaba. Un día templado de 20 grados se volvía 253.15 bajo cero, en una escala donde no existe nada bajo cero. "
                        "Eso voltea un signo menos en el fondo de la fórmula, y la presión empieza a subir junto con la montaña."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Air pressure at a height",
                    "label_es": "La presión del aire a cierta altura",
                    "formula": "p = p₀ (1 − L h / T)^n",
                    "note_en": "p₀ is the pressure at the sea, h the height, L how fast the air cools as you go up, T a temperature in kelvin, and n a fixed number, about 5.26. This is the form the code uses, with T the air temperature where you are; textbooks start from the temperature at the sea. It is an approximation: at the four stations below it lands within 5 hectopascals. With T above zero, the bracket shrinks as you climb. With T below zero, it grows. At h = 0 the temperature drops out and both give p₀.",
                    "note_es": "p₀ es la presión al nivel del mar, h la altura, L qué tan rápido se enfría el aire al subir, T una temperatura en kelvin, y n un número fijo, cerca de 5.26. Esta es la forma que usa el código, con T como la temperatura del aire donde estás; los libros parten de la temperatura al nivel del mar. Es una aproximación: en las cuatro estaciones de abajo queda a no más de 5 hectopascales de la presión medida. Con T mayor que cero, el paréntesis se encoge al subir. Con T menor que cero, crece. En h = 0 la temperatura desaparece y las dos dan p₀.",
                },
            ],
        },
        {
            "id": "sec-barometer",
            "short_en": "Ask a barometer",
            "short_es": "Pregúntale a un barómetro",
            "h2_en": "Ask a Barometer",
            "h2_es": "Pregúntale a un Barómetro",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "You do not have to trust our formula either. Weather stations measure air pressure all day, and the United States weather archive gives the readings away. "
                        "We took four stations in or near the places on this page, each at a reading within 40 minutes of the moment a satellite instrument looked down."
                    ),
                    "es": (
                        "Tampoco tienes que creerle a nuestra fórmula. Las estaciones meteorológicas miden la presión todo el día, y el archivo meteorológico de Estados Unidos regala las lecturas. "
                        "Tomamos cuatro estaciones en los lugares de esta página o cerca de ellos, cada una con una lectura a no más de 40 minutos del momento en que pasó el instrumento satelital."
                    ),
                },
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "Air pressure in hectopascals: measured, by the formula, and by the formula as coded",
                    "caption_es": "Presión del aire en hectopascales: medida, según la fórmula y según la fórmula como estaba en el código",
                    "headers_en": ["Station", "Measured", "Formula", "Code"],
                    "headers_es": ["Estación", "Medida", "Fórmula", "Código"],
                    "rows": [
                        [("Savannah, Georgia, 9 m", "Savannah, Georgia, 9 m"), "1016", "1012", "1015"],
                        [("Denver airport, 1647 m", "Aeropuerto de Denver, 1647 m"), "840", "838", "1270"],
                        [("Mexico City station, 2303 m", "Estación en la Ciudad de México, 2303 m"), "774", "774", "1380"],
                        [("Toluca, 2720 m", "Toluca, 2720 m"), "739", "734", "1452"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Look at the first row. At the coast the code is as good as the formula. A test at sea level would pass, today and every day. "
                        "In Mexico City the code is 78 percent too high. Nowhere on the Earth's surface is the air like that."
                    ),
                    "es": (
                        "Mira el primer renglón. En la costa, el código es tan bueno como la fórmula. Una prueba al nivel del mar saldría bien, hoy y todos los días. "
                        "En la Ciudad de México el código se pasa por 78 por ciento. En ningún lugar de la superficie de la Tierra el aire es así."
                    ),
                },
            ],
        },
        {
            "id": "sec-map",
            "short_en": "The map",
            "short_es": "El mapa",
            "h2_en": "What It Does to a Map of Water",
            "h2_es": "Lo Que le Hace a un Mapa del Agua",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "ECOSTRESS is a NASA thermal camera on the space station. Plants cool themselves by letting water go, much as you do when you sweat, so their temperature helps scientists estimate how much water "
                        "a field or a forest gives to the air. Four models make that estimate, and the main map takes the middle value. One of the four uses the helper with the backwards line. "
                        "Its equations multiply by how thick the air is, so thicker air on paper carries off more water."
                    ),
                    "es": (
                        "ECOSTRESS es una cámara térmica de la NASA en la estación espacial. Las plantas se enfrían soltando agua, parecido a cuando tú sudas, así que su temperatura ayuda a estimar cuánta agua "
                        "le da al aire un campo o un bosque. Cuatro modelos hacen esa estimación, y el mapa principal toma el valor de en medio. Uno de los cuatro usa la función con la línea al revés. "
                        "Sus ecuaciones multiplican por la densidad del aire, así que un aire más denso en el papel se lleva más agua."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Another of the four has its own copy of the pressure formula, and that copy is correct. A mistake like this says little about the people. It says something about where we all test."
                    ),
                    "es": (
                        "Otro de los cuatro tiene su propia copia de la fórmula de la presión, y esa copia está bien. Un error así dice poco de las personas. Dice algo de dónde hacemos todos las pruebas."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "NASA publishes the maps, the ingredients and the code, which is the only reason anyone can do what comes next. We ran the model again from the published ingredients. "
                        "With the code as it was, we got NASA's own file back at every one of 8.3 million cloud-free readings over land, to within 0.00001 millimeters a day. Then we made two corrections, to this line and to a second spot explained below, and changed nothing else."
                    ),
                    "es": (
                        "La NASA publica los mapas, los ingredientes y el código, y es la única razón por la que alguien puede hacer lo que sigue. Volvimos a correr el modelo con los ingredientes publicados. "
                        "Con el código tal como estaba, recuperamos el archivo de la NASA en los 8.3 millones de lecturas sin nubes sobre tierra, con menos de 0.00001 milímetros al día de diferencia. Luego hicimos dos correcciones, en esta línea y en otro punto que explicamos más abajo, y no cambiamos nada más."
                    ),
                },
                {"type": "swipe_map"},
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "How much lower the water loss is with both corrections, for each satellite pass",
                    "caption_es": "Cuánto baja la pérdida de agua con las dos correcciones, en cada paso del satélite",
                    "headers_en": ["Place", "This model", "Main map"],
                    "headers_es": ["Lugar", "Este modelo", "Mapa principal"],
                    "rows": [
                        [("Colorado Rockies, June 2026", "Rocosas de Colorado, junio de 2026"), "35%", "17%"],
                        [("Colorado Rockies, August 2026", "Rocosas de Colorado, agosto de 2026"), "39%", "16%"],
                        [("Mexico City and Toluca, November 2019", "Ciudad de México y Toluca, noviembre de 2019"), "29%", "11%"],
                        [("Georgia coast, May 2026", "Costa de Georgia, mayo de 2026"), "2%", "1%"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Before opening the last two places, we wrote down what we expected: almost nothing at the coast, a clear drop around Mexico City. That is what came back. "
                        "Taking the middle of four models softened the error, which is a good reason to use four. It did not remove it."
                    ),
                    "es": (
                        "Antes de abrir los dos últimos lugares, anotamos lo que esperábamos: casi nada en la costa y una baja clara alrededor de la Ciudad de México. Eso fue lo que salió. "
                        "Tomar el valor de en medio de cuatro modelos suavizó el error, y esa es una buena razón para usar cuatro. No lo eliminó."
                    ),
                },
            ],
        },
        {
            "id": "sec-knob",
            "short_en": "The loose knob",
            "short_es": "La perilla suelta",
            "h2_en": "A Knob Connected to Nothing",
            "h2_es": "Una Perilla Conectada a Nada",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "There is a second, quieter surprise. The model works out another number from the pressure, called gamma, which helps decide how easily water leaves a leaf. Then it never hands that number to the equations that need it. "
                        "They use a fixed value that suits sea level. It may have been a choice: the older version of this product also used a fixed value. But the code computes the number and drops it."
                    ),
                    "es": (
                        "Hay una segunda sorpresa, más callada. A partir de la presión, el modelo calcula otro número, llamado gamma, que ayuda a decidir qué tan fácil sale el agua de una hoja. Pero nunca se lo pasa a las ecuaciones que lo necesitan. "
                        "Ellas usan un valor fijo que va bien al nivel del mar. Quizá fue una decisión: la versión anterior de este producto también usaba un valor fijo. Pero el código calcula el número y lo deja caer."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "The two do not simply add up. In the June scene, correcting only the pressure lowers this model's total by 49 percent. Correcting both lowers it by 35. "
                        "Fix only the pressure and you overshoot. Apart from that 49, every corrected map and total on this page has both."
                    ),
                    "es": (
                        "Los dos no se suman así nada más. En la escena de junio, corregir solo la presión baja el total de este modelo 49 por ciento. Corregir los dos lo baja 35. "
                        "Si corriges solo la presión, te pasas. Aparte de ese 49, todos los mapas y totales corregidos de esta página incluyen los dos."
                    ),
                },
            ],
        },
        {
            "id": "sec-proof",
            "short_en": "The proof",
            "short_es": "La demostración",
            "h2_en": "The Only Height Where It Is Right",
            "h2_es": "La Única Altura Donde Acierta",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Is there some temperature, or some mountain, where the backwards line happens to work? We wrote the question in Lean, a program that accepts a proof only if every step follows. "
                        "The answer, copied from the file:"
                    ),
                    "es": (
                        "¿Habrá alguna temperatura, o alguna montaña, donde la línea al revés funcione por casualidad? Escribimos la pregunta en Lean, un programa que acepta una demostración solo si cada paso se sigue del anterior. "
                        "La respuesta, copiada del archivo:"
                    ),
                },
                {
                    "type": "lean",
                    "label_en": "The theorem, in Lean",
                    "label_es": "El teorema, en Lean",
                    "file": f"skills/essays/{SLUG}/PressureWithHeight.lean",
                    "theorem": "agree_only_at_sea",
                    "link_en": "Open the full proof file on GitHub",
                    "link_es": "Abre el archivo completo de la demostración en GitHub",
                },
                {
                    "type": "p",
                    "en": (
                        "In words: for any temperature between 273.15 below zero and 273.15 above, and any height from the sea up as far as the formula reaches, the code and the formula agree only when the height is exactly zero. "
                        "Other theorems in the file say that the formula falls with every step up, and the code rises with every step up. So the easiest place to test is the one place where the mistake cannot be seen."
                    ),
                    "es": (
                        "En palabras: para cualquier temperatura entre 273.15 bajo cero y 273.15 sobre cero, y cualquier altura desde el mar hasta donde alcanza la fórmula, el código y la fórmula coinciden solo cuando la altura es exactamente cero. "
                        "Otros teoremas del archivo dicen que la fórmula baja con cada paso hacia arriba y que el código sube con cada paso hacia arriba. Así que el lugar más fácil para hacer la prueba es el único donde el error no se ve."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "What the proof does not say",
                    "kicker_es": "Lo que la demostración no dice",
                    "paras": [(
                        "It is about two formulas, not about real air. The barometers are what tie the right one to the world.",
                        "Trata de dos fórmulas, no del aire real. Los barómetros son los que conectan la correcta con el mundo.",
                    )],
                },
            ],
        },
        {
            "id": "sec-unknown",
            "short_en": "What we don't know",
            "short_es": "Lo que no sabemos",
            "h2_en": "What We Do Not Know",
            "h2_es": "Lo Que No Sabemos",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "The code's mountain pressure is wrong; three barometers in high places say so. Whether the corrected map is closer to the real water loss is a separate question, and we cannot answer it. "
                        "The project keeps a table of ground towers that measure water leaving the land. Against that table, this model's typical error gets slightly worse with both corrections (106.1 to 110.9, in the table's units), and the error of the four models together gets slightly better (93.0 to 92.3). Something else in the model may also be off."
                    ),
                    "es": (
                        "La presión que da el código en la montaña está mal; tres barómetros en lugares altos lo dicen. Si el mapa corregido se acerca más a la pérdida real de agua es otra pregunta, y no la podemos contestar. "
                        "El proyecto tiene una tabla de torres que miden el agua que la tierra y las plantas le dan al aire. Contra esa tabla, el error típico de este modelo empeora un poco con las dos correcciones (de 106.1 a 110.9, en las unidades de la tabla), y el de los cuatro modelos juntos mejora un poco (de 93.0 a 92.3). Quizá otra cosa del modelo tampoco cuadra."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "So the case for the correction is the barometer, not the score. We checked four satellite passes over three places, not the whole archive. We do not know of any decision about water that this has affected. "
                        "On December 25, 2026, we offered corrections with tests as three pull requests, a public way to propose a change: one for the pressure, one for the gamma that is worked out but never used, which may have been a choice, and one for some rows of the tower table that had landed on the wrong tower. The scores above use the table as published. The people who maintain the project decide whether and how to use them. As of that day, nobody on the project had reviewed them."
                    ),
                    "es": (
                        "Por eso el argumento a favor de la corrección es el barómetro, no la calificación. Revisamos cuatro pasos del satélite sobre tres lugares, no todo el archivo. No sabemos de ninguna decisión sobre el agua que esto haya afectado. "
                        "El 25 de diciembre de 2026 ofrecimos correcciones con pruebas como tres pull requests, una forma pública de proponer un cambio: uno para la presión, otro para el gamma que se calcula pero no se usa, que quizá fue una decisión, y otro para algunas filas de la tabla de torres que habían quedado en la torre equivocada. Las cifras de arriba usan la tabla tal como se publicó. Quienes mantienen el proyecto deciden si los usan y cómo. Hasta ese día, nadie del proyecto los había revisado."
                    ),
                },
                {
                    "type": "link",
                    "url": "https://github.com/JPL-Evapotranspiration-Algorithms/meteorology-conversion/pull/4",
                    "en": "See the proposed correction for the pressure",
                    "es": "Consulta la corrección propuesta para la presión",
                },
                {
                    "type": "link",
                    "url": "https://github.com/JPL-Evapotranspiration-Algorithms/PM-JPL/pull/28",
                    "en": "See the draft change for gamma",
                    "es": "Consulta el borrador del cambio para gamma",
                },
                {
                    "type": "link",
                    "url": "https://github.com/JPL-Evapotranspiration-Algorithms/JET3/pull/30",
                    "en": "See the proposed correction for the tower table",
                    "es": "Consulta la corrección propuesta para la tabla de torres",
                },
                {
                    "type": "link",
                    "url": "https://github.com/JPL-Evapotranspiration-Algorithms/meteorology-conversion",
                    "en": "See the open code on GitHub",
                    "es": "Consulta el código abierto en GitHub",
                },
            ],
        },
        {
            "id": "sec-yours",
            "short_en": "Your turn",
            "short_es": "Tu turno",
            "h2_en": "Carry a Bottle Down a Mountain",
            "h2_es": "Baja una Botella de la Montaña",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Next time you travel down from high ground, close an empty plastic bottle at the top. At the bottom it will be crushed a little, as if a hand had squeezed it. That hand is the extra air. "
                        "Many phones have a barometer inside, so you can also watch the number fall as you climb."
                    ),
                    "es": (
                        "La próxima vez que bajes de un lugar alto, cierra una botella de plástico vacía allá arriba. Al llegar abajo estará un poco aplastada, como si una mano la hubiera apretado. Esa mano es el aire de más. "
                        "Muchos teléfonos traen un barómetro adentro, así que también puedes ver cómo baja el número mientras subes."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Then try it on a program. Do not only ask it the easy question, where everything is zero. Ask one whose answer your ears already know. "
                        "An AI assistant asked what the pressure was in Mexico City. A barometer there had the answer all along."
                    ),
                    "es": (
                        "Después haz la prueba con un programa. No le hagas solo la pregunta fácil, donde todo vale cero. Hazle una cuya respuesta ya conozcan tus oídos. "
                        "Un asistente de IA preguntó cuál era la presión en la Ciudad de México. Un barómetro de ahí siempre tuvo la respuesta."
                    ),
                },
                {
                    "type": "link",
                    "url": "../satellite-that-never-set/",
                    "en": "Another answer that is right only part of the time: The Satellite That Never Set",
                    "es": "Otra respuesta que acierta solo una parte del tiempo: El Satélite Que Nunca Se Ocultaba",
                },
                {
                    "type": "link",
                    "url": "../bigger-cooler-cools-less/",
                    "en": "And one that fails when things get big: The Cooler That Got Worse as It Got Bigger",
                    "es": "Y una que falla cuando las cosas crecen: El Enfriador Que Empeoraba al Crecer",
                },
            ],
        },
    ],
    "boundary_en": "This page studies code. The corrected maps are our own reruns, not a NASA product. Do not use them to plan irrigation or share out water. NASA has not reviewed this page.",
    "boundary_es": "Esta página estudia código. Los mapas corregidos son cálculos nuestros, no un producto de la NASA. No los uses para planear riego ni repartir agua. La NASA no ha revisado esta página.",
    "sidenotes": [
        {
            "label_en": "What a hectopascal feels like",
            "label_es": "Cómo se siente un hectopascal",
            "en": "Going up one floor in a building lowers the pressure by about a third of a hectopascal. Weather maps use the same unit.",
            "es": "Subir un piso en un edificio baja la presión cerca de un tercio de hectopascal. Los mapas del tiempo usan la misma unidad.",
        },
        {
            "label_en": "A millimeter of water",
            "label_es": "Un milímetro de agua",
            "en": "One millimeter a day means one liter of water leaving every square meter of land.",
            "es": "Un milímetro al día quiere decir un litro de agua que sale de cada metro cuadrado de suelo.",
        },
        {
            "label_en": "How the rerun was done",
            "label_es": "Cómo se repitió el cálculo",
            "en": "We used the version of the model behind each file, with current versions of the packages it depends on, and one temperature input from NASA's weather analysis. The companion skill has the script.",
            "es": "Usamos la versión del modelo que produjo cada archivo, con las versiones actuales de los paquetes que necesita, y un dato de temperatura del análisis meteorológico de la NASA. La skill complementaria incluye el programa.",
        },
    ],
    "sources": [
        {
            "id": "ES22-FISHER2020",
            "citation": "Fisher, J. B., et al. — ECOSTRESS: NASA's Next Generation Mission to Measure Evapotranspiration From the International Space Station, Water Resources Research 56(4)",
            "doi": "10.1029/2019WR026058",
            "year": 2020,
            "role_en": "Describes the instrument and why it measures water leaving the land.",
            "role_es": "Describe el instrumento y por qué mide el agua que la tierra y las plantas le dan al aire.",
        },
        {
            "id": "ES22-MU2011",
            "citation": "Mu, Q., Zhao, M., & Running, S. W. — Improvements to a MODIS global terrestrial evapotranspiration algorithm, Remote Sensing of Environment 115(8), 1781–1800",
            "doi": "10.1016/j.rse.2011.02.019",
            "year": 2011,
            "role_en": "The method behind the model studied here.",
            "role_es": "El método en el que se basa el modelo que estudiamos.",
        },
        {
            "id": "ES22-ECOSTRESS",
            "citation": "Hook, S., Cawse-Nicholson, K., & Halverson, G. — ECOSTRESS Tiled Evapotranspiration PT-JPL Instantaneous and Daytime L3 Global 70 m v003 (ECO_L3T_JET), NASA Land Processes Distributed Active Archive Center, four scenes",
            "url": "https://doi.org/10.5067/ECOSTRESS/ECO_L3T_JET.003",
            "year": 2026,
            "role_en": "The published maps and the ingredients we reran. Retrieved December 25, 2026.",
            "role_es": "Los mapas publicados y los ingredientes con los que repetimos el cálculo. Consultado el 25 de diciembre de 2026.",
        },
        {
            "id": "ES22-STARS",
            "citation": "Hook, S., & Hulley, G. — ECOSTRESS plant and brightness layers, Version 3 (ECO_L2T_STARS), NASA Land Processes Distributed Active Archive Center",
            "url": "https://doi.org/10.5067/ECOSTRESS/ECO_L2T_STARS.003",
            "year": 2026,
            "role_en": "How green and how bright the land is, an input to the maps. NASA builds it from Landsat, Sentinel-2 and VIIRS images. Contains modified Copernicus Sentinel data 2019 and 2026.",
            "role_es": "Qué tan verde y qué tan brillante es el suelo, un dato de entrada de los mapas. La NASA lo arma con imágenes de Landsat, Sentinel-2 y VIIRS. Contiene datos modificados de Copernicus Sentinel, 2019 y 2026.",
        },
        {
            "id": "ES22-NCEI",
            "citation": "Menne, M., Noone, S., Casey, N., Dunn, R., et al. — Global Historical Climatology Network-hourly (GHCNh), Version 1, NOAA National Centers for Environmental Information; and its older hourly archive",
            "url": "https://doi.org/10.25921/jp3d-3v19",
            "year": 2024,
            "role_en": "The barometer readings: Savannah and Denver from GHCNh, Mexico City and Toluca from the older archive, which receives them through the international exchange of weather reports. Retrieved December 25, 2026.",
            "role_es": "Las lecturas de los barómetros: Savannah y Denver vienen de GHCNh; Ciudad de México y Toluca, del archivo anterior, que las recibe por el intercambio internacional de reportes del tiempo. Consultado el 25 de diciembre de 2026.",
        },
        {
            "id": "ES22-METCONV",
            "citation": "meteorology-conversion 1.0.3 — function calculate_surface_pressure, source code",
            "url": "https://github.com/JPL-Evapotranspiration-Algorithms/meteorology-conversion",
            "year": 2026,
            "role_en": "The helper with the reversed conversion.",
            "role_es": "La función con la conversión al revés.",
        },
        {
            "id": "ES22-PMJPL",
            "citation": "PM-JPL 1.7.0 and 1.11.0 — source code of the model",
            "url": "https://github.com/JPL-Evapotranspiration-Algorithms/PM-JPL",
            "year": 2026,
            "role_en": "The model we reran, in the two versions behind these scenes.",
            "role_es": "El modelo que volvimos a correr, en las dos versiones detrás de estas escenas.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_pressure.py",
    "ai_line_en": (
        "AI contribution: an AI assistant found the reversed line, reran the scenes, wrote the Lean proof and drafted this essay in both languages. "
        "The barometers, NASA's published files and the Lean checker decided what is stated here."
    ),
    "ai_line_es": (
        "Contribución de IA: un asistente de IA encontró la línea al revés, repitió el cálculo de las escenas, escribió la demostración en Lean y redactó este ensayo en ambos idiomas. "
        "Los barómetros, los archivos publicados por la NASA y el revisor Lean decidieron lo que aquí se afirma."
    ),
}
