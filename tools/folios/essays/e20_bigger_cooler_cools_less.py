# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.20 · The Cooler That Got Worse as It Got Bigger.

A published engineering package gave a wrong formula for an air cooler with four tube rows and four passes.
This module holds the corrected formula, the formula as it stood in the package (ht 1.2.0), and a direct
row-by-row solution that uses neither, plus the bilingual (EN / es-MX tu-form) essay.
Standard library only. The Lean 4 proof lives in skills/essays/bigger-cooler-cools-less/FourRowCooler.lean.
"""
from __future__ import annotations

import math

CODE = "ES.20"
SLUG = "bigger-cooler-cools-less"
PLATE_SLUG = "essay20"


def _check(ntu: float, r: float) -> None:
    if not (ntu > 0 and r > 0 and math.isfinite(ntu) and math.isfinite(r)):
        raise ValueError("size and capacity ratio must be positive and finite")


def xi_corrected(ntu: float, r: float) -> float:
    """Tube inlet over tube outlet temperature (both above the air inlet), corrected formula."""
    _check(ntu, r)
    k = -math.expm1(-ntu / 4)
    u = 1 - k / 2
    return (k / 2 * (1 - k / 2 + k * k / 4)
            + k * u * (1 - 2 * r * k * u) * math.exp(2 * k * r)
            + math.exp(4 * k * r) * u ** 3)


def xi_package(ntu: float, r: float) -> float:
    """The same quantity as coded in ht 1.2.0 for 4 rows and 4 passes. Wrong; kept as the planted defect."""
    _check(ntu, r)
    k = -math.expm1(-ntu / 4)
    u = 1 - k / 2
    return (k / 2 * (1 - k / 2 + k * k / 4)
            + k * u * (1 - r / 8 * k * u * math.exp(2 * k * r))
            + math.exp(4 * k * r) * u ** 3)


def effectiveness(xi: float, r: float) -> float:
    """Share of the starting temperature gap that the air closes."""
    return (1 - 1 / xi) / r


def solve_rows(ntu: float, r: float, rows: int = 4, steps: int = 800) -> float:
    """Effectiveness from the heat balance alone, marching against the tube flow. No formula is used."""
    _check(ntu, r)
    k = -math.expm1(-ntu / rows)
    a = r * k / steps
    air = [0.0] * (steps + 1)
    t = 1.0  # tube outlet temperature; the air enters at 0
    for row in range(rows):
        order = range(steps + 1) if row % 2 == 0 else range(steps, -1, -1)
        tube = [0.0] * (steps + 1)
        prev = None
        for i in order:
            if prev is not None:
                t = (t * (1 + a / 2) - a * (air[prev] + air[i]) / 2) / (1 - a / 2)
            tube[i] = t
            prev = i
        air = [(1 - k) * g + k * w for g, w in zip(air, tube)]
    mean = (sum(air) - (air[0] + air[-1]) / 2) / steps
    return mean / t


ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_bigger_cooler.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-25",
    "published": "2026-12-24",
    "instrument": {"kind": "cooler_rows"},
    "instrument_kind": "cooler_rows",
    "kicker_en": "Cross-Scale Essay · ES.20 · Movement VII · Heat, Software & Proof",
    "kicker_es": "Ensayo entre Escalas · ES.20 · Movimiento VII · Calor, Software y Demostración",
    "reading_time_en": "12 min read",
    "reading_time_es": "12 min de lectura",
    "seo": (
        "The Cooler That Got Worse as It Got Bigger",
        "A formula said a bigger air cooler would cool less. We solved the cooler row by row, proved the right formula in Lean, and explain what the proof means.",
        "El Enfriador Que Empeoraba al Crecer",
        "Una fórmula decía que un enfriador más grande enfría menos. Lo resolvimos fila por fila, demostramos la correcta en Lean y explicamos qué significa.",
    ),
    "title_en": "The Cooler That Got Worse as It Got Bigger",
    "title_es": "El Enfriador Que Empeoraba al Crecer",
    "standfirst_en": (
        "Add more tube to this cooler, on paper, and it should not cool less. One formula in a widely used engineering "
        "package said it would. Nothing crashed and every test passed. Here is how a simple question caught it, and "
        "how a computer-checked proof settles what the formula should be for the textbook model of this cooler."
    ),
    "standfirst_es": (
        "Si a este enfriador le agregas tubo, en el papel, no debería enfriar menos. Una fórmula en un paquete de ingeniería muy usado decía lo contrario. Nada falló y todas las pruebas pasaban. Aquí está cómo una pregunta "
        "sencilla lo descubrió, y cómo una demostración revisada por computadora deja en claro cuál es la fórmula correcta para el modelo ideal de este enfriador."
    ),
    "card_dek_en": (
        "A formula with one slipped term, a common-sense question that exposed it, and a proof you can check. "
        "Drag the size and watch the wrong curve turn down."
    ),
    "card_dek_es": (
        "Una fórmula con un término equivocado, una pregunta de sentido común que la delató y una "
        "demostración que puedes revisar. Mueve el tamaño y mira cómo la curva equivocada se dobla hacia abajo."
    ),
    "plate_caption_en": "A tube passing through four rows, and two curves that should have been one.",
    "plate_caption_es": "Un tubo que cruza cuatro filas y dos curvas que debieron ser una sola.",
    "predict": {
        "question_en": (
            "Air blows across four rows of hot tubes that carry plenty of heat. You double the amount of tube and change "
            "nothing else. What should happen to the share of the temperature gap that the air closes?"
        ),
        "question_es": (
            "El aire sopla sobre cuatro filas de tubos calientes que llevan mucho calor. Duplicas la cantidad de tubo y no "
            "cambias nada más. ¿Qué debe pasar con la parte de la diferencia de temperatura que cierra el aire?"
        ),
        "answer": "a",
        "choices": [
            {"id": "a", "en": "It goes up, then levels off.", "es": "Sube y luego se aplana."},
            {"id": "b", "en": "It goes up and then comes back down.", "es": "Sube y luego vuelve a bajar."},
            {"id": "c", "en": "It doubles.", "es": "Se duplica."},
        ],
        "explain_en": (
            "The closer the air gets to the temperature of the tubes, the less each extra bit of tube has to give. We solved this arrangement over a wide range of sizes, and the curve flattened without turning back. The package formula drew the second answer instead."
        ),
        "explain_es": (
            "Mientras más se acerca el aire a la temperatura de los tubos, menos tiene que dar cada tramo extra. Resolvimos este arreglo en una amplia gama de tamaños y la curva se aplanó sin regresarse. La fórmula del paquete dibujaba la segunda respuesta."
        ),
    },
    "sections": [
        {
            "id": "sec-question",
            "short_en": "The question",
            "short_es": "La pregunta",
            "h2_en": "A Question Anyone Can Ask",
            "h2_es": "Una Pregunta Que Cualquiera Puede Hacer",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Some things should never happen. The Moon should not stay in your sky forever. A cooler should not cool less because you gave it more tube. In December 2026, formulas in free software that people use for real work gave both of those answers. Nothing visibly failed. We found them by asking questions a child could ask. This is mostly the story of the cooler, and of what it takes to settle such a thing: a calculation that follows the heat, a machine inside a dam, and a proof that a computer checks line by line."
                    ),
                    "es": (
                        "Hay cosas que nunca deberían pasar. La Luna no debería quedarse para siempre en tu cielo. Un enfriador no debería enfriar menos porque le pusiste más tubo. En diciembre de 2026, fórmulas de programas gratuitos que la gente usa para trabajar de verdad daban esas dos respuestas. Nada falló a la vista. Las encontramos con preguntas que podría hacer una niña o un niño. Esta es sobre todo la historia del enfriador, y de lo que hace falta para resolver algo así: un cálculo que sigue el calor, una máquina dentro de una presa y una demostración que una computadora revisa línea por línea."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Behind a supermarket, a refinery or an office tower there is often a box of finned tubes with a fan. "
                        "Hot fluid runs through the tubes. Air blows across them and carries the heat away. To choose how much "
                        "tube to buy, an engineer needs one number: what share of the starting temperature gap the air will close."
                    ),
                    "es": (
                        "Detrás de un supermercado, una refinería o una torre de oficinas suele haber una caja de tubos con aletas "
                        "y un ventilador. Un fluido caliente corre por los tubos. El aire sopla sobre ellos y se lleva el calor. Para "
                        "decidir cuánto tubo comprar hace falta un número: qué parte de la diferencia inicial de temperatura cerrará el aire."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Few people work that number out by hand. They call a function. One place to find it is ht, a free Python "
                        "package that gathers heat-transfer formulas from handbooks and papers. It is careful, generous "
                        "work, and we were checking its formulas by asking each one plain questions. For the cooler with four rows of "
                        "tube and four passes, the question was: if I make it bigger, does it get worse?"
                    ),
                    "es": (
                        "Casi nadie calcula ese número a mano. La gente llama a una función. Un lugar para encontrarla es ht, un paquete "
                        "gratuito de Python que reúne fórmulas de transferencia de calor de manuales y artículos. Es un "
                        "trabajo cuidadoso y generoso, y nosotros revisábamos sus fórmulas haciéndole a cada una preguntas sencillas. "
                        "Para el enfriador con cuatro filas de tubo y cuatro pasos, la pregunta fue: si lo hago más grande, ¿empeora?"
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "The formula said yes. In one setting, with a tube fluid that carries 5 times as much heat per degree as the "
                        "air, the answer climbed to 85% and then sank. Past that peak, the model promised less cooling for more metal."
                    ),
                    "es": (
                        "La fórmula dijo que sí. En un caso, con un fluido en los tubos que lleva 5 veces más calor por grado que el "
                        "aire, la respuesta subió hasta 85% y luego bajó. Después de ese máximo, el modelo prometía menos enfriamiento "
                        "por más metal."
                    ),
                },
                {
                    "type": "analogy",
                    "kicker_en": "Think of it this way",
                    "kicker_es": "Piénsalo así",
                    "paras": [(
                        "Hang wet clothes on a longer line and they do not come back wetter. You may gain little from the extra line, "
                        "but if your sums say you lose, check the sums. The picture stops there: some real coolers do lose out when they "
                        "grow, because fans struggle or air leaks around the tubes. The formula includes none of that, so a falling curve here needs explaining.",
                        "Si cuelgas la ropa mojada en un tendedero más largo, no regresa más mojada. Quizá ganes poco con la cuerda extra, "
                        "pero si tus cuentas dicen que pierdes, revisa las cuentas. Hasta ahí llega la comparación: algunos enfriadores reales sí "
                        "empeoran al crecer, porque el ventilador batalla o el aire se escapa por los lados. La fórmula no incluye nada de eso, así que aquí una curva que baja necesita explicación.",
                    )],
                },
            ],
        },
        {
            "id": "sec-solve",
            "short_en": "Solve it",
            "short_es": "Resolverlo",
            "h2_en": "Put the Formula Away and Solve the Cooler",
            "h2_es": "Guarda la Fórmula y Resuelve el Enfriador",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "A strange answer is a clue, not a verdict. To learn who was wrong, we set the formula aside and followed the "
                        "heat. Air enters cold and meets the four rows in turn. In each row it closes a fixed share of the gap to the "
                        "tube beside it. Whatever heat the air gains, the tube loses. Repeat along the tube, row by row, and add up."
                    ),
                    "es": (
                        "Una respuesta rara es una pista, no un veredicto. Para saber quién se equivocaba, dejamos la fórmula a un lado y "
                        "seguimos el calor. El aire entra frío y se topa con las cuatro filas, una tras otra. En cada fila cierra una parte "
                        "fija de la diferencia con el tubo que tiene al lado. El calor que gana el aire lo pierde el tubo. Repite a lo largo "
                        "del tubo, fila por fila, y suma."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "That short calculation agreed with the package for two, three and five rows with as many passes. For four it "
                        "did not. The table shows the same setting as before, a tube fluid carrying 5 times the heat per degree of the air."
                    ),
                    "es": (
                        "Ese cálculo corto coincidió con el paquete para dos, tres y cinco filas con igual número de pasos. Para cuatro "
                        "no. La tabla muestra el mismo caso de antes, un fluido que lleva 5 veces el calor por grado del aire."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Share of the temperature gap closed by the air. Size is the usual engineering measure, NTU.",
                    "caption_es": "Parte de la diferencia de temperatura que cierra el aire. El tamaño es la medida usual en ingeniería, NTU.",
                    "headers_en": ["Size", "Solved row by row", "Corrected formula", "Package formula"],
                    "headers_es": ["Tamaño", "Resuelto fila por fila", "Fórmula corregida", "Fórmula del paquete"],
                    "rows": [
                        ["2", "82.9%", "82.9%", "79.4%"],
                        ["4", "96.3%", "96.3%", "84.9%"],
                        ["6", "99.1%", "99.1%", "79.6%"],
                        ["8", "99.7%", "99.7%", "74.1%"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "The slip sits in one term. A factor that should be 2 was 1/8, and an exponential that should multiply the "
                        "whole bracket multiplied only its last part."
                    ),
                    "es": (
                        "El error está en un solo término. Un factor que debía ser 2 era 1/8, y una exponencial que debía multiplicar todo "
                        "el paréntesis multiplicaba solo su última parte."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "We could not read the older sources the package cites, so we do not know whether the slip began in one of them or while copying. The right version is in print: a 2026 paper on power-plant coolers shows this same term and credits it to a design handbook, which we have not read. We repaired a copy. We did not discover the formula."
                    ),
                    "es": (
                        "No pudimos leer las fuentes antiguas que cita el paquete, así que no sabemos si el error nació en una de ellas o al copiar. La versión correcta está publicada: un artículo de 2026 sobre enfriadores de una central eléctrica muestra este mismo término y lo atribuye a un manual de diseño que no hemos leído. Reparamos una copia. No descubrimos la fórmula."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "The middle term, as it should be",
                    "label_es": "El término de en medio, como debe ser",
                    "formula": "K (1 − K/2) [1 − 2 R K (1 − K/2)] exp(2 K R)",
                    "note_en": (
                        "K is the share of the gap the air closes in one row. R is the heat the air carries per degree, divided by "
                        "the heat the tube fluid carries per degree."
                    ),
                    "note_es": (
                        "K es la parte de la diferencia que el aire cierra en una fila. R es el calor que lleva el aire por grado, "
                        "dividido entre el calor que lleva el fluido del tubo por grado."
                    ),
                },
            ],
        },
        {
            "id": "sec-proof",
            "short_en": "Why prove it",
            "short_es": "Por qué demostrar",
            "h2_en": "From “It Matches” to “It Must Be”",
            "h2_es": "De “Coincide” a “Tiene Que Ser”",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Matching numbers are strong evidence, but only at the sizes you try. Where the two "
                        "formulas nearly agree, a few checks look fine. There are endless sizes and flow ratios. Nobody can try them "
                        "all. A proof covers every one at once."
                    ),
                    "es": (
                        "Que los números coincidan es buena evidencia, pero solo en los tamaños que pruebas. Donde "
                        "las dos fórmulas casi coinciden, unas cuantas pruebas se ven bien. Hay una infinidad de tamaños y "
                        "proporciones de flujo. Nadie puede probarlos todos. Una demostración los cubre todos a la vez."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "A proof can hold a mistake too, above all a long one written by an AI, as this one was. So we wrote it in Lean. "
                        "Lean is a language for mathematics in which a small, strict program checks each step. It does not "
                        "care who wrote the proof or how sure they sound. If one step does not follow, the file is refused."
                    ),
                    "es": (
                        "Una demostración también puede tener un error, sobre todo si es larga y la escribió una IA, como esta. Por eso la "
                        "escribimos en Lean. Lean es un lenguaje para matemáticas en el que un programa pequeño y estricto revisa cada paso. "
                        "No le importa quién escribió la demostración ni qué tan seguro suena. Si un paso no se sigue, rechaza el archivo."
                    ),
                },
                {
                    "type": "analogy",
                    "kicker_en": "Think of it this way",
                    "kicker_es": "Piénsalo así",
                    "paras": [(
                        "Testing a bridge means driving trucks over it. A proof is closer to checking every bolt against the drawing. Lean is "
                        "the inspector who checks each bolt and never gets tired. But the inspector works from the drawing. If the drawing "
                        "shows the wrong bridge, every bolt can pass. That is why you should read what was proved, not just that it was.",
                        "Probar un puente es pasarle camiones encima. Una demostración se parece más a revisar cada tornillo contra el plano. "
                        "Lean es quien inspecciona cada tornillo y nunca se cansa. Pero trabaja con el plano. Si el plano muestra el puente "
                        "equivocado, todos los tornillos pueden pasar. Por eso conviene leer qué se demostró, no solo que se demostró.",
                    )],
                },
            ],
        },
        {
            "id": "sec-read",
            "short_en": "Read the proof",
            "short_es": "Lee la demostración",
            "h2_en": "Read the Theorem, One Piece at a Time",
            "h2_es": "Lee el Teorema, una Pieza a la Vez",
            "blocks": [
                {
                    "type": "p",
                    "en": "Here is the statement Lean accepted, copied from the file. It looks dense, but it is one sentence: if these things are true, then this follows.",
                    "es": "Este es el enunciado que Lean aceptó, copiado del archivo. Se ve denso, pero es una sola oración: si se cumplen estas cosas, entonces se sigue esta otra.",
                },
                {
                    "type": "lean",
                    "label_en": "The theorem, in Lean",
                    "label_es": "El teorema, en Lean",
                    "file": f"skills/essays/{SLUG}/FourRowCooler.lean",
                    "theorem": "four_row_four_pass",
                    "link_en": "Open the full proof file on GitHub",
                    "link_es": "Abre el archivo completo de la demostración en GitHub",
                },
                {
                    "type": "table",
                    "caption_en": "What each piece says",
                    "caption_es": "Qué dice cada pieza",
                    "headers_en": ["In Lean", "In plain words"],
                    "headers_es": ["En Lean", "En palabras sencillas"],
                    "rows": [
                        ["0 < N, 0 < R", ("Pick any size N and any flow ratio R, as long as both are above zero.", "Elige cualquier tamaño N y cualquier proporción de flujos R, siempre que ambos sean mayores que cero.")],
                        ["1 - exp (-N / 4)", ("The share of the gap closed in one row. This is K in the formula above.", "La parte de la diferencia que se cierra en una fila. Es la K de la fórmula de arriba.")],
                        ["h : … T1 T2 T3 T4", ("T1 to T4 are the tube temperatures in the four rows. The word Exchanger means they obey the heat balance: what the air gains, the tube loses.", "T1 a T4 son las temperaturas del tubo en las cuatro filas. La palabra Exchanger significa que cumplen el balance de calor: lo que gana el aire, lo pierde el tubo.")],
                        ["T1 0 ≠ 0", ("The tube fluid leaves at a different temperature from the incoming air, so there is a gap to close.", "El fluido del tubo sale a una temperatura distinta de la del aire que entra, así que hay una diferencia que cerrar.")],
                        ["(∫ … air4 …) / T4 1", ("The mean temperature of the air leaving, divided by the tube fluid's at its entrance, both counted from the temperature of the incoming air. That is the share of the gap closed.", "La temperatura media del aire que sale, dividida entre la del fluido al entrar al tubo, ambas contadas desde la temperatura del aire que entra. Esa es la parte de la diferencia que se cierra.")],
                        ["= (1 - 1 / xi …) / R", ("That share is the corrected formula. xi is the full expression that holds the repaired term.", "Esa parte es la fórmula corregida. xi es la expresión completa que contiene el término reparado.")],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "The argument itself follows the pipe. In the first row the heat balance allows only one temperature pattern. That "
                        "fixes the second row, then the third, then the fourth. Add up the air at the end and the formula falls out. "
                        "Nothing in it was fitted to our numbers."
                    ),
                    "es": (
                        "El argumento sigue el tubo. En la primera fila, el balance de calor permite un solo patrón de temperaturas. Eso fija "
                        "la segunda fila, luego la tercera y luego la cuarta. Suma el aire al final y aparece la fórmula. Nada se "
                        "ajustó a nuestros números."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Two more theorems guard against fooling ourselves. One shows that such temperatures exist, because a statement about "
                        "nothing is true and useless. The other is a counterexample: a cooler that obeys the heat balance and does not give the "
                        "package's number. That second one is what shows the package's formula is wrong for this model."
                    ),
                    "es": (
                        "Otros dos teoremas cuidan que no nos engañemos. Uno muestra que esas temperaturas existen, porque un enunciado sobre "
                        "nada es verdadero e inútil. El otro es un contraejemplo: un enfriador que cumple el balance de calor y no da el número "
                        "del paquete. Este segundo es el que muestra que la fórmula del paquete está mal para este modelo."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "What the proof does not say",
                    "kicker_es": "Lo que la demostración no dice",
                    "paras": [(
                        "It does not say real coolers behave this way. The model assumes even air flow, steady conditions, no leaks, air that does not mix sideways between rows, and properties that do not change with temperature. It does not say we typed the package's formula "
                        "correctly either, so we also ran the package itself. And it is about one arrangement, not the rest of the library.",
                        "No dice que los enfriadores reales se comporten así. El modelo supone aire parejo, condiciones estables, sin fugas, aire que no se mezcla hacia los lados entre filas y propiedades que no cambian con la temperatura. Tampoco dice que copiamos bien la fórmula del "
                        "paquete, por eso además ejecutamos el paquete mismo. Y trata de un solo arreglo, no del resto de la biblioteca.",
                    )],
                },
                {
                    "type": "p",
                    "en": "You do not have to trust us. The file is public. With Lean installed you can run it, change the 2 in the repaired term back to 1/8, and watch the proof break.",
                    "es": "No tienes que confiar en nosotros. El archivo es público. Con Lean instalado puedes ejecutarlo, cambiar el 2 del término reparado otra vez por 1/8 y ver cómo se rompe la demostración.",
                },
            ],
        },
        {
            "id": "sec-real",
            "short_en": "A real cooler",
            "short_es": "Un enfriador real",
            "h2_en": "Now Ask a Real Cooler",
            "h2_es": "Ahora Pregúntale a un Enfriador Real",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "A proof is about a model. So we looked for a machine. At Rocky Reach Dam in Washington State, a generator is "
                        "cooled by 12 identical coolers with four rows of tube and four passes, like ours. Here "
                        "the air is hot and water runs in the tubes. The heat goes the other way, but the formula does not care: "
                        "it only counts what share of the gap is closed. Researchers published the maker's rating."
                    ),
                    "es": (
                        "Una demostración trata de un modelo. Así que buscamos una máquina. En la presa Rocky Reach, en el estado de "
                        "Washington, un generador se enfría con 12 enfriadores idénticos de cuatro filas de tubo y cuatro pasos, como el "
                        "nuestro. Ahí el aire es el caliente y por los tubos corre agua. El calor va al revés, pero a la "
                        "fórmula no le importa: solo cuenta qué parte de la diferencia se cierra. Un equipo de investigación publicó los "
                        "datos nominales del fabricante."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "One generator cooler, at the maker's rated condition",
                    "caption_es": "Un enfriador del generador, en la condición nominal del fabricante",
                    "headers_en": ["Quantity", "Value"],
                    "headers_es": ["Cantidad", "Valor"],
                    "rows": [
                        [("Air, in and out", "Aire, entrada y salida"), "61.3 → 28.7 °C"],
                        [("Water, in and out", "Agua, entrada y salida"), "25.0 → 31.3 °C"],
                        [("Share of the gap the air closes", "Parte de la diferencia que cierra el aire"), "89.8%"],
                        [("Most the package formula allows, at any size", "Lo máximo que permite la fórmula del paquete, con cualquier tamaño"), "85.3%"],
                        [("Coolest air the package formula allows", "Aire más frío que permite la fórmula del paquete"), "30.3 °C"],
                        [("Size the corrected formula asks for", "Tamaño que pide la fórmula corregida"), "2.63"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "The package formula says no cooler of this kind could do what this one is rated to do. The corrected formula "
                        "gives it an ordinary size. This was not a test we ran: the rating is the maker's, and one rating does not show that "
                        "the ideal model fits every cooler. But it does show the old curve failing on a real machine's numbers, not only on ours."
                    ),
                    "es": (
                        "La fórmula del paquete dice que ningún enfriador de este tipo podría hacer lo que el fabricante declara para este. La "
                        "corregida le da un tamaño común. No fue una prueba nuestra: el dato es del fabricante, y un solo dato no demuestra que el "
                        "modelo ideal sirva para todos los enfriadores. Pero sí muestra que la curva anterior falla con los números de una "
                        "máquina real, no solo con los nuestros."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "The paper's table does not say which side the water enters, but in our model the rating does. If it entered where the hot air arrives, our calculation says the air could close at most 83.8% of the gap. So, by that model, it enters on the far side. The paper prints the corrected formula, so the package's slip is not in it."
                    ),
                    "es": (
                        "La tabla del artículo no dice de qué lado entra el agua, pero en nuestro modelo el dato nominal sí. Si entrara por donde llega el aire caliente, según nuestro cálculo el aire cerraría como máximo 83.8% de la diferencia. Así que, según ese modelo, entra por el lado opuesto. El artículo muestra la fórmula corregida, así que el error del paquete no está ahí."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "There is a catch, and it matters if you use the package. The formula follows one of the two streams. Our calculation shows it must be the air, so we "
                        "used it that way. The package's help text points to the process fluid instead, the one in the tubes. Follow that advice here and the trouble hides: "
                        "the sizes the two formulas ask for differ by less than 1%. So the slip mostly bites those who follow the air."
                    ),
                    "es": (
                        "Hay un detalle, y te importa si usas el paquete. La fórmula sigue a uno de los dos flujos. Nuestro cálculo muestra que debe ser el aire, y así la "
                        "usamos. La ayuda del paquete señala en cambio al fluido de proceso, el que va por los tubos. Si sigues ese consejo aquí, el problema se esconde: "
                        "los tamaños que piden las dos fórmulas difieren en menos de 1%. Así que el error afecta sobre todo a quien sigue al aire."
                    ),
                },
            ],
        },
        {
            "id": "sec-measured",
            "short_en": "Measurements",
            "short_es": "Mediciones",
            "h2_en": "What Measurements Can Say, and What They Cannot",
            "h2_es": "Lo Que las Mediciones Dicen y Lo Que No",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "A rating is a promise, so we also looked at measurements. The same paper gives sensor readings from four of the 12 coolers with the plant running. Taking the middle of each printed range, they closed between 65.9% and 70.1% of the gap. Take the sizes that make the corrected formula match, and the package formula lands less than one point lower. The sensor readings themselves are wider than that, so they do not pick a winner."
                    ),
                    "es": (
                        "Un dato nominal es una promesa, así que también buscamos mediciones. El mismo artículo da lecturas de sensores de cuatro de los 12 enfriadores con la planta en marcha. Con el punto medio de cada rango publicado, cerraban entre 65.9% y 70.1% de la diferencia. Con los tamaños que hacen coincidir a la fórmula corregida, la del paquete queda menos de un punto abajo. Las propias lecturas varían más que eso, así que no eligen a la ganadora."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "That is how a slip like this goes unnoticed. At shares like these, the wrong answer looks fine. The gap widens as a buyer asks for more from one cooler, and near 90% the package formula gives out. At these water flows, a measured share above 91% would settle it, because the package formula cannot go that high."
                    ),
                    "es": (
                        "Así pasa inadvertido un error como este. Con partes como estas, la respuesta equivocada parece correcta. La diferencia crece cuando se le pide más a un solo enfriador, y cerca de 90% la fórmula del paquete ya no alcanza. Con estos flujos de agua, una parte medida de más de 91% lo resolvería, porque la fórmula del paquete no puede llegar tan alto."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Could another cooler decide? At the Autonomous University of the State of Morelos, in Mexico, researchers "
                        "built a small one for the laboratory: four rows of ten tubes, with hot air outside and water inside. A 2019 doctoral thesis "
                        "gives nine tests with copper tubes. One difference matters. There the water crosses once, not four times. So this cooler "
                        "cannot test the four-pass formula. But it lets us put a fair question to that formula."
                    ),
                    "es": (
                        "¿Podría decidirlo otro enfriador? En la Universidad Autónoma del Estado de Morelos, en México, construyeron "
                        "uno pequeño para el laboratorio: cuatro filas de diez tubos, con aire caliente por fuera y agua por dentro. Una tesis doctoral de 2019 "
                        "da nueve pruebas con tubos de cobre. Hay una diferencia importante. Ahí el agua cruza una vez, no cuatro. Así que este "
                        "enfriador no puede probar la fórmula de cuatro pasos. Pero nos deja hacerle una pregunta justa a esa fórmula."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Keep the same cooler, the same air and the same water. Now send the water through four times, against the air. "
                        "Should it cool less? In the row-by-row calculation it never does, at any size or flow we tried. We took the size that fits each test and asked both formulas."
                    ),
                    "es": (
                        "Deja el mismo enfriador, el mismo aire y la misma agua. Ahora haz pasar el agua cuatro veces, en contra del aire. "
                        "¿Debería enfriar menos? En el cálculo fila por fila nunca pasa, con ningún tamaño ni flujo de los que probamos. Tomamos el tamaño que corresponde a cada prueba y les preguntamos a las dos fórmulas."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Four of the nine tests. Share of the gap closed: measured with one pass, and given by the package formula for four passes at the same size",
                    "caption_es": "Cuatro de las nueve pruebas. Parte de la diferencia que se cierra: medida con un paso y según la fórmula del paquete para cuatro pasos con el mismo tamaño",
                    "headers_en": ["Air in the test", "Measured", "Package"],
                    "headers_es": ["Aire en la prueba", "Medida", "Paquete"],
                    "rows": [
                        ["58.6 → 39.2 °C", "50.9%", "50.3%"],
                        ["58.1 → 34.4 °C", "61.8%", "60.7%"],
                        ["60.8 → 34.3 °C", "64.5%", "63.0%"],
                        ["58.6 → 34.2 °C", "62.5%", "61.1%"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "The corrected formula says the change would help a little, by less than 0.3 points. The package formula says it would hurt, in all nine tests. The loss is small, "
                        "under 2 points, and nobody ran that second experiment. But the direction is wrong. This is the same question as before, asked "
                        "of a machine someone built: what must never happen?"
                    ),
                    "es": (
                        "La fórmula corregida dice que el cambio ayudaría un poco, menos de 0.3 puntos. La del paquete dice que perjudicaría, en las nueve pruebas. La pérdida es pequeña, "
                        "de menos de 2 puntos, y nadie hizo ese segundo experimento. Pero la dirección está mal. Es la misma pregunta de antes, hecha "
                        "a una máquina que alguien construyó: ¿qué nunca debe pasar?"
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "We looked for a measurement that decides, in English, Spanish and several other languages. We found leads from Brazil and Korea, and none that settles it. If you have one, it is worth more than our argument."
                    ),
                    "es": (
                        "Buscamos una medición que lo decida, en inglés, español y varios idiomas más. Encontramos pistas de Brasil y de Corea, y ninguna lo resuelve. Si tienes una, vale más que nuestro argumento."
                    ),
                },
            ],
        },
        {
            "id": "sec-matters",
            "short_en": "Does it matter?",
            "short_es": "¿Importa?",
            "h2_en": "When It Matters, and When It Does Not",
            "h2_es": "Cuándo Importa y Cuándo No",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Often it matters little. When the air and the tube fluid carry similar amounts of heat, the package was within 1% "
                        "at the sizes we checked. The gap opens when the tube fluid carries far more, as with a strong water flow. "
                        "With 5 times the heat per degree, a design that must close 80% of the gap came out 14% larger than needed. "
                        "Ask for 90% and the package says no size will do. By our calculation, a size of 2.67 does it."
                    ),
                    "es": (
                        "Muchas veces importa poco. Cuando el aire y el fluido del tubo llevan cantidades parecidas de calor, el paquete "
                        "quedaba a menos de 1% en los tamaños que revisamos. La diferencia crece cuando el fluido lleva mucho más, como con "
                        "un flujo fuerte de agua. Con 5 veces el calor por grado, un diseño que debe cerrar 80% de la diferencia salía 14% "
                        "más grande de lo necesario. Pide 90% y el paquete dice que ningún tamaño alcanza. Según nuestro cálculo, un tamaño de 2.67 alcanza."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "We know of no real cooler that was sized wrongly because of this, and we are not suggesting there is one. The error "
                        "was in version 1.2.0 of the package on December 24, 2026. "
                        "If you used this one function for four rows and four passes, it is worth running your case again."
                    ),
                    "es": (
                        "No sabemos de ningún enfriador real mal dimensionado por esto, y no sugerimos que lo haya. El error estaba en la "
                        "versión 1.2.0 del paquete el 24 de diciembre de 2026. "
                        "Si usaste esta función para cuatro filas y cuatro pasos, vale la pena volver a correr tu caso."
                    ),
                },
            ],
        },
        {
            "id": "sec-elsewhere",
            "short_en": "Ask another program",
            "short_es": "Pregúntale a otro",
            "h2_en": "Was It a One-Off?",
            "h2_es": "¿Fue un Caso Aislado?",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "We took the question to other open programs. EnergyPlus is a free simulator that engineers use to "
                        "estimate how much energy a building will need. It has a part that passes heat between two loops of water, with several settings for how the streams cross. "
                        "So we asked: if the exchanger has almost no surface, how much heat should it pass? Almost none."
                    ),
                    "es": (
                        "Llevamos la pregunta a otros programas abiertos. EnergyPlus es un simulador gratuito que se usa en ingeniería para "
                        "estimar cuánta energía necesitará un edificio. Tiene una parte que pasa calor entre dos circuitos de agua, con varias opciones para el cruce de los flujos. "
                        "Entonces preguntamos: si el intercambiador casi no tiene superficie, ¿cuánto calor debe pasar? Casi nada."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Share of the gap closed when one stream carries twice the heat per degree of the other, and the larger one mixes as it flows",
                    "caption_es": "Parte de la diferencia que se cierra cuando un flujo lleva el doble de calor por grado que el otro y el mayor se mezcla al avanzar",
                    "headers_en": ["Size", "Solved", "Program"],
                    "headers_es": ["Tamaño", "Resuelto", "Programa"],
                    "rows": [
                        ["0.01", "1.0%", "79.3%"],
                        ["0.5", "35.7%", "100.0%"],
                        ["1", "54.2%", "100.0%"],
                        ["2", "70.2%", "100.0%"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "In that one setting, an exchanger with next to no surface closes 79.3% of the gap. The cause is small: a closing parenthesis in the wrong place. "
                        "The program's own manual prints the right equation, and another of its files codes it correctly. When both streams carry the same heat per degree, "
                        "the slip cancels out and the answer is right."
                    ),
                    "es": (
                        "Con esa opción, un intercambiador casi sin superficie cierra 79.3% de la diferencia. La causa es pequeña: un paréntesis que se cierra en el lugar equivocado. "
                        "El propio manual del programa muestra la ecuación correcta y otro de sus archivos la tiene bien. Cuando los dos flujos llevan el mismo calor por grado, "
                        "el error se cancela y la respuesta es correcta."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Three more settings of that function go wrong in narrower cases. One, for streams that run in opposite directions, gives 63.2% where the answer is 50.0%, but only when the two are exactly balanced. The other two jump straight to 100% when the exchanger is very large for its flow, where the answer can be 51.3%. Our Lean file works out the right share for three of the four settings from the heat balance. For the fourth, it shows that the manual's own equation never reaches 100%. The table comes from this one function, taken from version 26.2.0 and run alone."
                    ),
                    "es": (
                        "Otras tres opciones de esa función fallan en casos más limitados. Una, para flujos en direcciones opuestas, da 63.2% donde la respuesta es 50.0%, pero solo cuando los dos están exactamente equilibrados. Las otras dos saltan directo a 100% cuando el intercambiador es muy grande para su flujo, donde la respuesta puede ser 51.3%. Nuestro archivo de Lean obtiene la parte correcta en tres de las cuatro opciones a partir del balance de calor. Para la cuarta, muestra que la ecuación del propio manual nunca llega a 100%. La tabla sale de esta sola función, tomada de la versión 26.2.0 y ejecutada aparte."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Then we ran the whole program, version 26.1.0, on one of its own example models. In all 230 steps with that exchanger working, it reported 100%, where the right share is between 81% and 82%. Yet the water still left at the 75 °C the model asks for, because the controls simply adjust the flow. An error can sit in plain sight."
                    ),
                    "es": (
                        "Después corrimos el programa completo, versión 26.1.0, con uno de sus propios modelos de ejemplo. En los 230 pasos en que ese intercambiador trabajó, reportó 100%, cuando la parte correcta está entre 81% y 82%. Aun así, el agua salía a los 75 °C que pide el modelo, porque los controles simplemente ajustan el flujo. Un error puede estar a plena vista sin que nadie lo note."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Does it reach the energy bill? We gave the program's own examples a year of Chicago weather, with and without the corrections. Of the 23 that ran, seven changed. The largest change was 3.3% more purchased heat, in a simple test model. In one large office the exchanger's average fell from 93% to 69%, yet the building's electricity for the year hardly moved. These are models, not buildings, and we do not know of any study the error has spoiled."
                    ),
                    "es": (
                        "¿Llega a la cuenta de energía? Les dimos a los propios ejemplos del programa un año de clima de Chicago, con y sin las correcciones. De los 23 que corrieron, siete cambiaron. El mayor cambio fue 3.3% más de calor comprado, en un modelo de prueba sencillo. En una oficina grande, el promedio del intercambiador bajó de 93% a 69%, pero la electricidad del edificio en el año casi no se movió. Son modelos, no edificios, y no sabemos de ningún estudio que el error haya echado a perder."
                    ),
                },
            ],
        },
        {
            "id": "sec-sky",
            "short_en": "Ask the sky",
            "short_es": "Pregúntale al cielo",
            "h2_en": "The Moon That Never Set",
            "h2_es": "La Luna Que Nunca Se Ocultaba",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "And the Moon? itur is a free package that estimates how much rain and air weaken a satellite's signal. One of its helpers works out how high something stands in your sky. We asked about a satellite on the exact opposite side of the Earth. It answered 90 degrees: straight up. The helper finds how steep the line is and loses whether it points up or down. So nothing ever sets. Give that formula the Moon's position over Mexico City, minute by minute for a day, and the Moon is up in all 1441 readings. NASA's calculation has it up in 599."
                    ),
                    "es": (
                        "¿Y la Luna? itur es un paquete gratuito que estima cuánto debilitan la lluvia y el aire la señal de un satélite. Una de sus funciones calcula a qué altura está algo en tu cielo. Le preguntamos por un satélite justo del lado opuesto de la Tierra. Respondió 90 grados: justo arriba. La función encuentra qué tan inclinada está la línea y olvida si apunta hacia arriba o hacia abajo. Así, nada se oculta nunca. Dale a esa fórmula la posición de la Luna sobre la Ciudad de México, minuto a minuto durante un día, y la Luna está arriba en las 1441 lecturas. Según el cálculo de la NASA, está arriba en 599."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Here we had what the cooler lacked: measurements that tell the two formulas apart. Radio receivers in Maryland and Texas had been listening to real satellites all day."
                    ),
                    "es": (
                        "Aquí teníamos lo que le faltaba al enfriador: mediciones que distinguen a las dos fórmulas. Unos receptores de radio en Maryland y Texas llevaban todo el día escuchando satélites de verdad."
                    ),
                },
                {
                    "type": "link",
                    "url": "https://informatico.ai/essays/satellite-that-never-set/",
                    "en": "Read what the receivers heard: The Satellite That Never Set",
                    "es": "Lee lo que escucharon los receptores: El Satélite Que Nunca Se Ocultaba",
                },
            ],
        },
        {
            "id": "sec-fix",
            "short_en": "Where the fix goes",
            "short_es": "A dónde va la corrección",
            "h2_en": "Where the Fix Goes",
            "h2_es": "A Dónde Va la Corrección",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "An essay does not repair a formula. The repair belongs in the program, where people will use it without reading this. In December 2026, ht was being downloaded about 100 thousand times a month, a count that includes automatic installs. A fourth program, RocketPy 1.14.0, places the air's force on elliptical rocket fins too far out: 52.9% of the way out from the body, where the balance point of the fin's area is at 42.4%. In the flight we simulated, with fins tilted half a degree, that changed how fast the rocket spun and not how high it climbed."
                    ),
                    "es": (
                        "Un ensayo no repara una fórmula. La corrección debe ir en el programa, donde la gente la usará sin leer esto. En diciembre de 2026, ht se descargaba unas 100 mil veces al mes, una cifra que incluye instalaciones automáticas. Un cuarto programa, RocketPy 1.14.0, coloca demasiado lejos la fuerza del aire en las aletas elípticas de un cohete: a 52.9% de la distancia desde el cuerpo, cuando el punto de equilibrio del área de la aleta está a 42.4%. En el vuelo que simulamos, con aletas inclinadas medio grado, eso cambió qué tan rápido giraba el cohete y no qué tan alto subía."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "What we found and can offer, as of December 25, 2026.",
                    "caption_es": "Lo que encontramos y podemos ofrecer, al 25 de diciembre de 2026.",
                    "headers_en": ["Project", "What we found and can offer"],
                    "headers_es": ["Proyecto", "Qué encontramos y podemos ofrecer"],
                    "rows": [
                        [{"url": "https://github.com/CalebBell/ht", "en": "ht", "es": "ht"},
                         ("The wrong term in this essay. We can offer the correction, a test that uses no formula, the proof, and a note on which stream the help text names.",
                          "El término equivocado de este ensayo. Podemos ofrecer la corrección, una prueba que no usa ninguna fórmula, la demostración y una nota sobre cuál flujo señala la ayuda.")],
                        [{"url": "https://github.com/NatLabRockies/EnergyPlus", "en": "EnergyPlus", "es": "EnergyPlus"},
                         ("Two wrong formulas in the exchanger between water loops, and two bad shortcuts when it is large for its flow. We can offer the corrections, a test, and the proofs.",
                          "Dos fórmulas equivocadas en el intercambiador entre circuitos de agua y dos atajos erróneos cuando es grande para su flujo. Podemos ofrecer las correcciones, una prueba y las demostraciones.")],
                        [{"url": "https://github.com/RocketPy-Team/RocketPy", "en": "RocketPy", "es": "RocketPy"},
                         ("The point where the air's force acts on elliptical fins. We can offer the correction, a test and the proof.",
                          "El punto donde actúa la fuerza del aire en las aletas elípticas. Podemos ofrecer la corrección, una prueba y la demostración.")],
                        [{"url": "https://github.com/inigodelportillo/ITU-Rpy", "en": "itur", "es": "itur"},
                         ("Satellites below the horizon that seem to be above it. We can offer the correction, a test, the proof, and a day of real receiver data to try it on.",
                          "Satélites bajo el horizonte que parecen estar arriba. Podemos ofrecer la corrección, una prueba, la demostración y un día de datos reales de receptores para comprobarla.")],
                    ],
                },
                {
                    "type": "link",
                    "url": "https://github.com/senseiewok/informatico.ai/blob/main/skills/essays/bigger-cooler-cools-less/FourRowCooler.lean",
                    "en": "Lean proof for ht: four rows, four passes",
                    "es": "Demostración en Lean para ht: cuatro filas, cuatro pasos",
                },
                {
                    "type": "link",
                    "url": "https://github.com/senseiewok/informatico.ai/blob/main/skills/essays/bigger-cooler-cools-less/OnePassExchanger.lean",
                    "en": "Lean proofs for EnergyPlus: four settings of the exchanger",
                    "es": "Demostraciones en Lean para EnergyPlus: cuatro opciones del intercambiador",
                },
                {
                    "type": "link",
                    "url": "https://github.com/senseiewok/informatico.ai/blob/main/skills/essays/bigger-cooler-cools-less/EllipticalFin.lean",
                    "en": "Lean proof for RocketPy: where an elliptical fin balances",
                    "es": "Demostración en Lean para RocketPy: dónde se equilibra una aleta elíptica",
                },
                {
                    "type": "link",
                    "url": "https://github.com/senseiewok/informatico.ai/blob/main/skills/essays/satellite-that-never-set/SatelliteElevation.lean",
                    "en": "Lean proof for itur: how high a satellite stands in the sky",
                    "es": "Demostración en Lean para itur: a qué altura está un satélite en el cielo",
                },
                {
                    "type": "p",
                    "en": (
                        "As of December 25, 2026, none of these corrections is under review by the projects. We also compared formulas of the same kind in TESPy and in the Modelica Buildings library, and found no error there. We could check all of this only because the people who build these tools let everyone read their work."
                    ),
                    "es": (
                        "Al 25 de diciembre de 2026, ninguna de estas correcciones está en revisión en los proyectos. También comparamos fórmulas del mismo tipo en TESPy y en la biblioteca Buildings de Modelica, y ahí no encontramos ningún error. Pudimos revisar todo esto solo porque quienes crean estas herramientas dejan que todos lean su trabajo."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Why send a proof with a small fix? Because the people who maintain free software get many confident messages, more of them written by AI every year. They should not have to trust this one. They can run the test, run the proof, and decide."
                    ),
                    "es": (
                        "¿Por qué acompañar una corrección pequeña con una demostración? Porque quienes mantienen software libre reciben muchos mensajes muy seguros de sí mismos, cada vez más escritos por IA. No deberían tener que confiar en este. Pueden correr la prueba, correr la demostración y decidir."
                    ),
                },
            ],
        },
        {
            "id": "sec-yours",
            "short_en": "Your turn",
            "short_es": "Tu turno",
            "h2_en": "Three Questions for Any Formula You Copy",
            "h2_es": "Tres Preguntas para Cualquier Fórmula Que Copies",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "The old test for this case compared the formula with a number that matched the formula. We do not know where that number came from. A test like that catches a change. It cannot catch a mistake that was there on the first day. Better tests come from outside the "
                        "formula, and you do not need to be an expert to think of them."
                    ),
                    "es": (
                        "La prueba anterior de este caso comparaba la fórmula con un número que coincidía con ella. No sabemos de dónde salió ese número. Una prueba así detecta un cambio. No puede detectar un error que estaba ahí desde el primer día. Las mejores pruebas vienen "
                        "de fuera de la fórmula, y no necesitas ser especialista para imaginarlas."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Questions that come from outside the formula",
                    "caption_es": "Preguntas que vienen de fuera de la fórmula",
                    "headers_en": ["Ask", "What it caught here"],
                    "headers_es": ["Pregunta", "Qué descubrió aquí"],
                    "rows": [
                        [("What must never happen?", "¿Qué nunca debe pasar?"),
                         ("More tube should not cool less here. It did.", "Aquí, más tubo no debe enfriar menos. Enfriaba menos.")],
                        [("What happens at the extremes?", "¿Qué pasa en los extremos?"),
                         ("With a huge tube flow, a very large cooler should close the whole gap. It did not.", "Con un flujo enorme en el tubo, un enfriador muy grande debe cerrar toda la diferencia. No la cerraba.")],
                        [("Can I get the answer another way?", "¿Puedo llegar a la respuesta por otro camino?"),
                         ("Following the heat row by row gave a different number.", "Seguir el calor fila por fila daba otro número.")],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "This is how we would like AI to be used, too. An AI assistant put these questions to many formulas. "
                        "Then a direct calculation, a proof checker and the package itself had the last word, not the assistant. Speed finds "
                        "the suspect. The verdict has to come from something that cannot be talked into agreeing."
                    ),
                    "es": (
                        "Así nos gustaría que se usara también la IA. Un asistente de IA le hizo estas preguntas a muchas fórmulas. "
                        "Después, un cálculo directo, un revisor de demostraciones y el propio paquete tuvieron la última palabra, no el "
                        "asistente. La velocidad encuentra al sospechoso. El veredicto tiene que darlo algo que no se deje convencer."
                    ),
                },
                {
                    "type": "p",
                    "en": "So pick a formula you rely on. Ask what it must never do. Then try to make it do that.",
                    "es": "Así que elige una fórmula en la que confíes. Pregúntate qué nunca debería hacer. Luego intenta que lo haga.",
                },
            ],
        },
    ],
    "boundary_en": "This page studies formulas. It is not design advice. Size real equipment with a qualified engineer and the maker's data.",
    "boundary_es": "Esta página estudia fórmulas. No es una guía de diseño. Dimensiona equipo real con una persona ingeniera calificada y los datos del fabricante.",
    "sidenotes": [
        {
            "label_en": "Size, or NTU",
            "label_es": "Tamaño, o NTU",
            "en": "Tube area times how easily heat crosses it, divided by the heat the air carries per degree. Double the tube and it doubles.",
            "es": "Área de tubo por la facilidad con que el calor la cruza, dividida entre el calor que lleva el aire por grado. Si duplicas el tubo, se duplica.",
        },
        {
            "label_en": "The package's tests",
            "label_es": "Las pruebas del paquete",
            "en": "The package's own tests still pass with the correction, once one expected number that matched the old formula is updated.",
            "es": "Las pruebas del propio paquete siguen pasando con la corrección, una vez que se actualiza un número esperado que coincidía con la fórmula anterior.",
        },
        {
            "label_en": "Limits of this page",
            "label_es": "Límites de esta página",
            "en": "This is a study of a formula, not design advice. Size real equipment with a qualified engineer and the maker's data.",
            "es": "Este es el estudio de una fórmula, no una guía de diseño. Dimensiona equipo real con una persona ingeniera calificada y los datos del fabricante.",
        },
    ],
    "sources": [
        {
            "id": "ES20-PIGNOTTI1983A",
            "citation": "Pignotti, A., & Cordero, G. O. — Mean Temperature Difference in Multipass Crossflow, Journal of Heat Transfer 105(3), 584–591",
            "doi": "10.1115/1.3245625",
            "year": 1983,
            "role_en": "A paper on this family of arrangements. We could not read its formulas; a reader with access can compare them with ours.",
            "role_es": "Un artículo sobre esta familia de arreglos. No pudimos leer sus fórmulas; quien tenga acceso puede compararlas con la nuestra.",
        },
        {
            "id": "ES20-PIGNOTTI1983B",
            "citation": "Pignotti, A., & Cordero, G. O. — Mean Temperature Difference Charts for Air Coolers, Journal of Heat Transfer 105(3), 592–597",
            "doi": "10.1115/1.3245626",
            "year": 1983,
            "role_en": "Charts for air coolers by the same authors. Listed for comparison; not read by us.",
            "role_es": "Gráficas para enfriadores de aire, de los mismos autores. Se incluye para comparar; no lo leímos.",
        },
        {
            "id": "ES20-NAVARRO2007",
            "citation": "Navarro, H. A., & Cabezas-Gómez, L. — Effectiveness-NTU computation with a mathematical model for cross-flow heat exchangers, Brazilian Journal of Chemical Engineering 24(4), 509–521",
            "doi": "10.1590/s0104-66322007000400005",
            "year": 2007,
            "role_en": "Further reading: computing crossflow exchangers with a mathematical model instead of one closed formula.",
            "role_es": "Lectura adicional: calcular intercambiadores de flujo cruzado con un modelo matemático en vez de una sola fórmula cerrada.",
        },
        {
            "id": "ES20-CABEZAS2014",
            "citation": "Cabezas-Gómez, L., Saiz-Jabardo, J. M., Navarro, H. A., & Barbieri, P. E. L. — New thermal effectiveness data and formulae for some cross-flow arrangements of practical interest, International Journal of Heat and Mass Transfer 69, 237–246",
            "doi": "10.1016/j.ijheatmasstransfer.2013.10.022",
            "year": 2014,
            "role_en": "Further reading on crossflow arrangements. Not used in our calculation.",
            "role_es": "Lectura adicional sobre arreglos de flujo cruzado. No se usó en nuestro cálculo.",
        },
        {
            "id": "ES20-VADDI2026",
            "citation": "Vaddi, P. K., Jia, W., & Wang, H. — Physics-Based Dynamic Modeling of Hydro Generator Cooling System Using Plant Data, Empirical Heat Transfer Correlations and Reduced Parameter Estimation, Dynamics 6(4), 43",
            "doi": "10.3390/dynamics6040043",
            "year": 2026,
            "role_en": "The real cooler: rated temperatures from Table 2 and sensor ranges from Table 9. Its Equation 32 prints the same corrected formula, credited to the Heat Exchanger Design Handbook, which we have not read.",
            "role_es": "El enfriador real: temperaturas nominales de la Tabla 2 y rangos de sensores de la Tabla 9. Su Ecuación 32 muestra la misma fórmula corregida, atribuida al Heat Exchanger Design Handbook, que no hemos leído.",
        },
        {
            "id": "ES20-ZEZATTI2019",
            "citation": "Zezatti Flores, V. M. — Evaluación del comportamiento térmico de un intercambiador de calor considerando problemas de corrosión y recubrimiento de NiP, doctoral thesis, Universidad Autónoma del Estado de Morelos",
            "url": "https://riaa.uaem.mx/xmlui/bitstream/handle/20.500.12055/810/ZEFVLC02T.pdf?sequence=1&isAllowed=y",
            "year": 2019,
            "role_en": "The laboratory cooler in Morelos: temperatures from Table 4.2, copper tubes. The four-pass values are ours.",
            "role_es": "El enfriador de laboratorio en Morelos: temperaturas de la Tabla 4.2, tubos de cobre. Los valores de cuatro pasos son nuestros.",
        },
        {
            "id": "ES20-SINISCALCHI2009",
            "citation": "Siniscalchi, R. T. — Determinação do rendimento de hidrogeradores utilizando técnicas de termografia infravermelha, master's thesis, Universidade Federal de Itajubá",
            "url": "https://repositorio.unifei.edu.br/jspui/bitstream/123456789/1732/1/dissertacao_0035449.pdf",
            "year": 2009,
            "role_en": "The Brazilian lead: measured generator coolers at Manso and Furnas. It does not settle the question.",
            "role_es": "La pista de Brasil: enfriadores de generadores medidos en Manso y Furnas. No resuelve la pregunta.",
        },
        {
            "id": "ES20-KIM2015",
            "citation": "Kim, N.-H., & Byun, H.-W. — Thermal Design of a Cooling Coil for Building Air Conditioning, Journal of the Korea Academia-Industrial Cooperation Society 16(10), 6445–6452",
            "doi": "10.5762/kais.2015.16.10.6445",
            "year": 2015,
            "role_en": "The Korean coil test, Table 2. A lead we could not use as evidence.",
            "role_es": "La prueba coreana del serpentín, Tabla 2. Una pista que no pudimos usar como evidencia.",
        },
        {
            "id": "ES20-MOURA2021",
            "citation": "de Moura, L., & Ullrich, S. — The Lean 4 Theorem Prover and Programming Language, Lecture Notes in Computer Science 12699, 625–635",
            "doi": "10.1007/978-3-030-79876-5_37",
            "year": 2021,
            "role_en": "The proof checker used for the formula.",
            "role_es": "El revisor de demostraciones que se usó para la fórmula.",
        },
        {
            "id": "ES20-MATHLIB2020",
            "citation": "The mathlib Community — The Lean mathematical library, Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs",
            "doi": "10.1145/3372885.3373824",
            "year": 2020,
            "role_en": "The shared library of calculus facts the proof builds on.",
            "role_es": "La biblioteca compartida de hechos de cálculo en la que se apoya la demostración.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_bigger_cooler.py",
    "ai_line_en": (
        "AI contribution: an AI assistant found the mismatch, wrote the solver and the Lean proof, and drafted this essay in "
        "both languages. The direct solution, the Lean checker and runs of the package itself decided what is stated here. "
        "No engineer has reviewed it yet."
    ),
    "ai_line_es": (
        "Contribución de IA: un asistente de IA encontró la diferencia, escribió el cálculo directo y la demostración en Lean, y "
        "redactó este ensayo en ambos idiomas. El cálculo directo, el revisor Lean y las corridas del propio paquete decidieron lo "
        "que aquí se afirma. Ninguna persona ingeniera lo ha revisado todavía."
    ),
}
