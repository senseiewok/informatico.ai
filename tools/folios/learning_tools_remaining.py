#!/usr/bin/env python3
"""Law 25: Cognitive-Science Learning Architecture metadata for remaining Informatico.ai tracks:
  - Time & Gravity (T.01-T.13, 13 folios)
  - Cross-Scale Essays (23 essays)
  - Toolchain Methodology Guides (proof-observatory, ai-loop)

All Spanish (`*_es`) prompts strictly use natural Mexico City `tú`-form Spanish (`es-MX`).
"""
from __future__ import annotations


def _mk(
    slug: str,
    fid: str,
    q_en: str,
    q_es: str,
    c_wrong1: tuple[str, str],
    c_right: tuple[str, str],
    c_wrong2: tuple[str, str],
    ex_en: str,
    ex_es: str,
    gloss: list[tuple[str, str, str, str, str]],
    we_title: tuple[str, str],
    we_s1: tuple[str, str],
    we_s2: tuple[str, str],
    we_q: tuple[str, str],
    we_right: tuple[str, str],
    we_w1: tuple[str, str],
    we_w2: tuple[str, str],
    we_ex: tuple[str, str],
    mc1: tuple[str, str, str, str, str, str, str, str, str, str],
    mc2: tuple[str, str, str, str, str, str, str, str, str, str],
) -> dict:
    return {
        "slug": slug,
        "folio_id": fid,
        "glossary": [
            {"id": f"{slug}-g{i+1}", "symbol": sym, "term_en": te, "term_es": ts, "plain_en": pe, "plain_es": ps}
            for i, (sym, te, ts, pe, ps) in enumerate(gloss)
        ],
    }


# Pages with no quiz, glossary or worked example of their own. They used to get a stock card ("what drives the main
# change when you drag the control?", with joke wrong answers) and a glossary that defined nothing. They now carry only
# the slug, so the builders print the reading-mode switch and no cards. To give a page cards, write its own with _mk().
NO_OWN_CARDS: tuple[str, ...] = (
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

LEARNING_TOOLS_REMAINING: dict[str, dict] = {slug: {"slug": slug} for slug in NO_OWN_CARDS}

LEARNING_TOOLS_REMAINING["bigger-cooler-cools-less"] = _mk(
    "bigger-cooler-cools-less",
    "ES.20",
    "One curve below comes from a formula with a slip. How could you tell which, without knowing the right formula?",
    "Una de las curvas de abajo viene de una fórmula con un error. ¿Cómo sabrías cuál, sin conocer la fórmula correcta?",
    ("Pick the curve with the lower numbers.", "Elegir la curva con los números más bajos."),
    ("Look for the one that says a bigger cooler closes less of the gap.", "Buscar la que dice que un enfriador más grande cierra menos de la diferencia."),
    ("You cannot tell without the original paper.", "No se puede saber sin el artículo original."),
    "Solved directly, this cooler gains less and less from extra tube, but it does not lose. A curve that turns down needs an explanation, whatever its source.",
    "Resuelto directamente, este enfriador gana cada vez menos con el tubo extra, pero no pierde. Una curva que baja necesita explicación, venga de donde venga.",
    [
        ("NTU", "Size", "Tamaño", "Tube area times how easily heat crosses it, divided by the heat the air carries per degree.", "Área de tubo por la facilidad con que el calor la cruza, dividida entre el calor que lleva el aire por grado."),
        ("R", "Heat-carrying ratio", "Proporción de calor", "Heat the air carries per degree, divided by the same for the tube fluid.", "Calor que lleva el aire por grado, dividido entre el del fluido del tubo."),
        ("K", "Share closed in one row", "Parte cerrada en una fila", "How much of the gap to the tube the air closes while crossing one row.", "Cuánto de la diferencia con el tubo cierra el aire al cruzar una fila."),
        ("Lean", "Proof checker", "Revisor de demostraciones", "A program that checks each step of a mathematical argument.", "Un programa que revisa cada paso de un argumento matemático."),
    ],
    ("Check a Formula in Three Steps", "Revisa una Fórmula en Tres Pasos"),
    ("Set size 2 and R = 0.2. The package formula gives 79.4%.", "Pon tamaño 2 y R = 0.2. La fórmula del paquete da 79.4%."),
    ("Now set size 8 with the same R. It gives 74.1%, for four times the tube.", "Ahora pon tamaño 8 con la misma R. Da 74.1%, con cuatro veces más tubo."),
    ("What do those two numbers tell you?", "¿Qué te dicen esos dos números?"),
    ("At least one is wrong, because more tube should not cool less in this model.", "Al menos uno está mal, porque en este modelo más tubo no debe enfriar menos."),
    ("Size 2 is the best design.", "El tamaño 2 es el mejor diseño."),
    ("Both are right and coolers are surprising.", "Ambos están bien y los enfriadores son sorprendentes."),
    ("Two outputs can expose a formula even when you do not know either true value.", "Dos resultados pueden delatar una fórmula aunque no conozcas ninguno de los valores verdaderos."),
    (
        "The old test compared the formula with a number that matched the formula. What can such a test catch?",
        "La prueba anterior comparaba la fórmula con un número que coincidía con ella. ¿Qué puede detectar esa prueba?",
        "A later change to the formula, but not a mistake made on the first day.",
        "Un cambio posterior en la fórmula, pero no un error del primer día.",
        "Any mistake in the formula.",
        "Cualquier error en la fórmula.",
        "Nothing at all.",
        "Nada en absoluto.",
        "It freezes today's answer, right or wrong.",
        "Congela la respuesta de hoy, esté bien o mal.",
    ),
    (
        "The proof was accepted by Lean. What does that leave open?",
        "Lean aceptó la demostración. ¿Qué deja abierto?",
        "Whether the algebra is right.",
        "Si el álgebra es correcta.",
        "Whether a real cooler behaves like the ideal model.",
        "Si un enfriador real se comporta como el modelo ideal.",
        "Whether the formula works for large sizes.",
        "Si la fórmula sirve para tamaños grandes.",
        "The proof starts from the model's assumptions. Only measurements can test those.",
        "La demostración parte de los supuestos del modelo. Solo las mediciones pueden ponerlos a prueba.",
    ),
)

LEARNING_TOOLS_REMAINING["satellite-that-never-set"] = _mk(
    "satellite-that-never-set",
    "ES.21",
    "You move a satellite from your horizon to the far side of the Earth. What should happen to its height angle?",
    "Mueves un satélite desde tu horizonte hasta el otro lado de la Tierra. ¿Qué debe pasar con su ángulo de altura?",
    ("It climbs from 0 to 90 degrees.", "Sube de 0 a 90 grados."),
    ("It drops from 0 to 90 degrees below zero.", "Baja de 0 a 90 grados bajo cero."),
    ("It stays at 0.", "Se queda en 0."),
    "Below the horizon the angle is negative, all the way to straight down. The package's formula gives the first answer.",
    "Bajo el horizonte el ángulo es negativo, hasta quedar justo hacia abajo. La fórmula del paquete da la primera respuesta.",
    [
        ("E", "Height angle", "Ángulo de altura", "How far above the horizon something is. Straight up is 90 degrees.", "Qué tan arriba del horizonte está algo. Justo arriba son 90 grados."),
        ("γ", "Gap", "Separación", "The angle at the Earth's center between you and the point under the satellite.", "El ángulo, en el centro de la Tierra, entre tú y el punto debajo del satélite."),
        ("R/d", "Radius over distance", "Radio entre distancia", "The Earth's radius divided by the satellite's distance from the Earth's center.", "El radio de la Tierra dividido entre la distancia del satélite al centro."),
        ("Lean", "Proof checker", "Revisor de demostraciones", "A program that checks each step of a mathematical argument.", "Un programa que revisa cada paso de un argumento matemático."),
    ],
    ("Has It Set?", "¿Ya Se Ocultó?"),
    ("A GPS satellite is about 4.2 Earth radii from the center, so R/d is about 0.24.", "Un satélite GPS está a unos 4.2 radios terrestres del centro, así que R/d es cerca de 0.24."),
    ("Its gap from you is 100 degrees. The cosine of 100 degrees is about −0.17.", "Su separación contigo es de 100 grados. El coseno de 100 grados es cerca de −0.17."),
    ("Is it in your sky?", "¿Está en tu cielo?"),
    ("No. −0.17 is less than 0.24, so it is below the horizon.", "No. −0.17 es menor que 0.24, así que está bajo el horizonte."),
    ("Yes, GPS satellites are always in the sky.", "Sí, los satélites GPS siempre están en el cielo."),
    ("You cannot tell without the time of day.", "No se puede saber sin la hora del día."),
    ("Compare cos γ with R/d. Smaller means it has set.", "Compara cos γ con R/d. Si es menor, ya se ocultó."),
    (
        "A program keeps only satellites whose angle is over 5 degrees. Why did that not catch the error?",
        "Un programa conserva solo los satélites con un ángulo mayor que 5 grados. ¿Por qué eso no detectó el error?",
        "Because the package's formula gives hidden satellites large positive angles.",
        "Porque la fórmula del paquete da ángulos positivos grandes a los satélites ocultos.",
        "Because 5 degrees is too low a limit.",
        "Porque 5 grados es un límite demasiado bajo.",
        "Because the receiver was broken.",
        "Porque el receptor estaba descompuesto.",
        "A satellite 40 degrees below the horizon was reported 40 degrees above it, so it passed easily.",
        "Un satélite 40 grados bajo el horizonte aparecía 40 grados arriba, así que pasaba sin problema.",
    ),
    (
        "Which is the strongest evidence that a satellite was in the sky?",
        "¿Cuál es la evidencia más fuerte de que un satélite estaba en el cielo?",
        "Two formulas agree that it was.",
        "Dos fórmulas coinciden en que estaba.",
        "A receiver on the ground measured its signal.",
        "Un receptor en tierra midió su señal.",
        "Nobody reported that it was missing.",
        "Nadie reportó que faltara.",
        "Two formulas can share one mistake. A received signal does not depend on either.",
        "Dos fórmulas pueden compartir un mismo error. Una señal recibida no depende de ninguna.",
    ),
)

LEARNING_TOOLS_REMAINING["air-pressure-rises-as-you-climb"] = _mk(
    "air-pressure-rises-as-you-climb",
    "ES.22",
    "Satellite maps of water were made with the backwards code. Which place will change more when it is corrected?",
    "Unos mapas satelitales del agua se hicieron con el código al revés. ¿Qué lugar cambiará más al corregirlo?",
    ("A beach, like the Georgia coast.", "Una playa, como la costa de Georgia."),
    ("High country, like Colorado or Mexico City.", "Un lugar alto, como Colorado o la Ciudad de México."),
    ("Both the same.", "Los dos igual."),
    "At sea level the code and the formula agree, so a coast barely changes. The pressure gap grows with height.",
    "Al nivel del mar el código y la fórmula coinciden, así que la costa casi no cambia. La diferencia de presión crece con la altura.",
    [
        ("p", "Air pressure", "Presión del aire", "How hard the air above you presses on each square meter.", "Qué tan fuerte aprieta el aire de arriba sobre cada metro cuadrado."),
        ("T", "Temperature in kelvin", "Temperatura en kelvin", "Celsius plus 273.15. It is never below zero.", "Celsius más 273.15. Nunca es menor que cero."),
        ("hPa", "Hectopascal", "Hectopascal", "The unit on weather maps. Sea level is about 1013.", "La unidad de los mapas del tiempo. Al nivel del mar hay unos 1013."),
        ("Lean", "Proof checker", "Revisor de demostraciones", "A program that checks each step of a mathematical argument.", "Un programa que revisa cada paso de un argumento matemático."),
    ],
    ("Find the Sign", "Encuentra el Signo"),
    ("The air is at 20 degrees Celsius, so T should be 20 + 273.15 = 293.15.", "El aire está a 20 grados Celsius, así que T debe ser 20 + 273.15 = 293.15."),
    ("The code does 20 − 273.15 = −253.15.", "El código hace 20 − 273.15 = −253.15."),
    ("What happens to 1 − L h / T when T is negative?", "¿Qué le pasa a 1 − L h / T cuando T es negativa?"),
    ("It grows above 1, so the pressure rises with height.", "Crece por encima de 1, así que la presión sube con la altura."),
    ("It shrinks below 1, as it should.", "Se encoge por debajo de 1, como debe ser."),
    ("It becomes exactly 1 at every height.", "Vale exactamente 1 a cualquier altura."),
    ("Subtracting a negative number is adding.", "Restar un número negativo es sumar."),
    (
        "A tester checks the code at a beach and it passes. What should they try next?",
        "Alguien prueba el código en una playa y pasa. ¿Qué debería probar después?",
        "A mountain town whose pressure is known.",
        "Un pueblo de montaña con presión conocida.",
        "The same beach on another day.",
        "La misma playa otro día.",
        "The beach again, with more decimals.",
        "La playa otra vez, con más decimales.",
        "At height zero the temperature drops out of the formula, so no beach can show the mistake.",
        "Con altura cero la temperatura desaparece de la fórmula, así que ninguna playa puede mostrar el error.",
    ),
    (
        "The corrected model scores slightly worse against the towers. What does that tell you?",
        "El modelo corregido sale un poco peor contra las torres. ¿Qué te dice eso?",
        "That air really does get thicker as you climb.",
        "Que el aire de verdad se vuelve más denso al subir.",
        "That something else in the model may also be off.",
        "Que quizá otra cosa del modelo tampoco cuadra.",
        "That the towers are wrong.",
        "Que las torres están mal.",
        "The barometers settle the pressure. The score mixes many parts of the model at once.",
        "Los barómetros resuelven lo de la presión. La calificación mezcla muchas partes del modelo a la vez.",
    ),
)
