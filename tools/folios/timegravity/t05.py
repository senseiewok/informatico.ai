# -*- coding: utf-8 -*-
"""Time & Gravity · T.05 — Does gravity entangle, and would that settle it?

A proposal, a dispute, and no result: the Bose–Marletto–Vedral experiment. Two masses, each in two places, interact
only through gravity; if the mediator is quantum the pair ends up entangled, with a phase the instrument recomputes live.
Three channels are drawn at equal weight (quantum, classical LOCC, disputed classical non-LOCC). Knockout: switch the
channel. Planted defect: a LOCC channel that entangles. Page label OPEN; T.05 ships last by council decision.
Verifier: skills/timegravity/t05/verify_t05_entanglement_channels.py.
"""
from __future__ import annotations

from ._model import C, P, T

SLUG = "t05"
CODE = "T.05"

BOSE = "T05-BOSE2017"
MV = "T05-MARLETTO2017"
WEST = "T05-WESTPHAL2021"
FUCHS = "T05-FUCHS2024"
AGAF = "T05-AGAFONOVA2026"
TROY = "T05-TROYER2026"
KTM = "T05-KTM2014"
PERES = "T05-PERES1996"
WOOT = "T05-WOOTTERS1998"
AZIZ = "T05-AZIZ2025"
TRILLO = "T05-TRILLO2025"
SCHN = "T05-SCHNEIDER2026"
MV25 = "T05-MARLETTO2025"
DIOSI25 = "T05-DIOSI2025"
TOBAR = "T05-TOBAR2026"
TILLOY = "T05-TILLOY2016"
VDK = "T05-VANDEKAMP2020"
LEE = "T05-LEE2020"
TAN = "T05-TAN2020"
DIOSI87 = "T06-DIOSI1987"
PENROSE96 = "T06-PENROSE1996"
DONADI21 = "T06-DONADI2021"
LEE21 = "T05-LEE2021"
MURATA = "T05-MURATA2026"
RIJAVEC = "T05-RIJAVEC2021"
FENG = "T05-FENG2025"
CHEV = "T05-CHEVALIER2020"
SCHUT = "T05-SCHUT2024"
HORN = "T05-HORNBERGER2003"
HACK = "T05-HACKERMULLER2004"
ROMERO = "T05-ROMEROISART2011"
SELLNER = "T05-SELLNER2017"
DANIA = "T05-DANIA2024"
MAGRINI = "T05-MAGRINI2021"
BRACCINI = "T05-BRACCINI2026"
FABIANO = "T05-FABIANO2026"

PAGE: dict = {
    "slug": SLUG,
    "code": CODE,
    "date": "2026-11-09",
    "order_label_en": "Step 6 of 14",
    "order_label_es": "Paso 6 de 14",
    "kicker_en": "Time & Gravity · T.05 · A proposal, a dispute and no result yet; page label OPEN",
    "kicker_es": "Tiempo y Gravedad · T.05 · Una propuesta, una disputa y todavía ningún resultado; etiqueta de página ABIERTO",
    "title_en": "Does Gravity Entangle, and Would That Settle It?",
    "title_es": "¿La Gravedad Entrelaza, y Eso Bastaría?",
    "standfirst_en": (
        "Put two small masses each into two places at once and let them pull on each other through gravity alone. If the pull is "
        "carried by something quantum, the pair comes back entangled, by a phase this page recomputes from G, the masses, the distances "
        "and the time. Nobody has run the experiment. And since 2025, into 2026, the literature disputes what a positive result would settle. This page "
        "draws the three answers at equal weight and labels the whole question OPEN."
    ),
    "standfirst_es": (
        "Pon dos masas pequeñas, cada una en dos lugares a la vez, y deja que se atraigan solo por gravedad. Si la atracción la lleva "
        "algo cuántico, el par regresa entrelazado, por una fase que esta página recalcula desde G, las masas, las distancias y el tiempo. "
        "Nadie ha corrido el experimento. Y desde 2025, ya en 2026, la literatura disputa qué zanjaría un resultado positivo. Esta página dibuja las "
        "tres respuestas con el mismo peso y etiqueta toda la pregunta como ABIERTA."
    ),
    "seo": (
        "Does Gravity Entangle? Three Channels, One Question",
        "Bose-Marletto-Vedral recomputed: the entanglement phase of two masses, a classical channel that entangles nothing, and the 2025 dispute, at equal weight.",
        "¿La Gravedad Entrelaza? Tres Canales, Una Pregunta",
        "Bose, Marletto y Vedral recalculados: la fase de entrelazamiento de dos masas, un canal clásico que no entrelaza nada, y la disputa de 2025, con el mismo peso.",
    ),
    "reading_time_en": "14 min read",
    "reading_time_es": "14 min de lectura",
    "central_number_en": "For the 2017 proposal's own geometry (10⁻¹⁴ kg, 450 µm apart, each split by 250 µm, held 2.5 s): entanglement phase Δφ = 0.31 rad, concurrence |sin(Δφ/2)| = 0.16 recomputed two ways within 1e-12; full entanglement at 25.0 s; a classical mean-field channel entangles nothing (< 1e-12); the band's edges computed: the classical-channel rate KΔx²/2ħ is this page's dephasing threshold (ratio 1.000 in the small-split limit), and the Diósi–Penrose model predicts entanglement only below 0.8508σ (the 2025 letter: 0.8501σ); on the 2020 Eöt-Wash wedge pattern that model's smeared pull removes 17 % of the 120-fold torque at 52 µm for σ = 75 µm, where the Yukawa at the published edge removes 2.5 %",
    "central_number_es": "Para la geometría de la propuesta de 2017 (10⁻¹⁴ kg, a 450 µm, cada una dividida 250 µm, sostenidas 2.5 s): fase de entrelazamiento Δφ = 0.31 rad, concurrencia |sin(Δφ/2)| = 0.16 recalculada de dos maneras dentro de 1e-12; entrelazamiento completo a 25.0 s; un canal clásico de campo medio no entrelaza nada (< 1e-12); los bordes de la banda calculados: la tasa del canal clásico KΔx²/2ħ es el umbral de desfase de esta página (razón 1.000 en el límite de división pequeña), y el modelo de Diósi–Penrose predice entrelazamiento solo por debajo de 0.8508σ (la carta de 2025: 0.8501σ); en el patrón de cuñas de Eöt-Wash de 2020 la atracción suavizada de ese modelo quita 17 % del par de 120 pliegues a 52 µm para σ = 75 µm, donde el Yukawa del borde publicado quita 2.5 %",
    "verifier": "skills/timegravity/t05/verify_t05_entanglement_channels.py",
    "generator": "skills/timegravity/t05/make_t05.py",
    "skill": "skills/timegravity/t05/SKILL.md",
    "skill_filename": "timegravity-t05-entanglement-channels.SKILL.md",
    "open_question_en": "If a classical slope can entangle, what would count as quantum gravity?",
    "open_question_es": "Si una pendiente clásica puede entrelazar, ¿qué contaría como gravedad cuántica?",
    "ledger_ids": [BOSE, MV, WEST, FUCHS, AGAF, TROY, KTM, PERES, WOOT, AZIZ, TRILLO, SCHN, MV25, DIOSI25, TOBAR, TILLOY, VDK, LEE, TAN, LEE21, MURATA, DIOSI87, PENROSE96, DONADI21, RIJAVEC, FENG, CHEV, SCHUT, HORN, HACK, ROMERO, SELLNER, DANIA, MAGRINI, BRACCINI, FABIANO],
    "ai_line_en": (
        "AI contribution to the cited results: one source declares it. The authors of the November 2026 preprint (Braccini et al.) state that AI models were used in numerical evaluations, in checking the proofs, in some steps towards two bounds and in editing. This page knows of no AI contribution to the other cited results. "
        "The page text, instrument and verifier were drafted with AI assistance and checked by the site maintainer against the primary sources listed below."
    ),
    "ai_line_es": (
        "Contribución de IA a los resultados citados: una fuente la declara. Los autores de la prepublicación de noviembre de 2026 (Braccini et al.) dicen que usaron modelos de IA en evaluaciones numéricas, en la revisión de las demostraciones, en algunos pasos hacia dos cotas y en la edición. Esta página no conoce contribución de IA en los demás resultados citados. "
        "El texto, el instrumento y el verificador se redactaron con asistencia de IA y los revisó quien mantiene el sitio contra las fuentes primarias listadas abajo."
    ),
    "instrument": {
        "kind": "bmv",
        "title_en": "Instrument · Two masses in two places, three channels at equal weight",
        "title_es": "Instrumento · Dos masas en dos lugares, tres canales con el mismo peso",
        "how_en": (
            "Left: mass A and mass B, each in a superposition of a left and a right position; the four lines are the four branches, each "
            "with its own separation and its own phase G m² t/(ħ d). Right: entanglement against hold time, drawn for all three channels at "
            "once and at the same stroke weight: the quantum channel's curve |sin(Δφ/2)|, the classical LOCC channel's flat zero, and the "
            "disputed classical non-LOCC channel as a hatched band between them, because the literature gives two answers and this page "
            "picks neither; inside the band a dotted curve is what one named classical model, the Diósi–Penrose model with its smearing σ, "
            "predicts for the chosen σ, and the readouts give the band's two computed edges and what the smeared pull would do to the 120-fold torque of the 2020 Eöt-Wash plates at 52 µm, and the σ above which the quantum witness would survive pure collapse at this geometry and hold time. Sliders set the mass, the separation, the split, "
            "the hold time, a local dephasing rate and the model's σ. The knockout switches "
            "which channel the readouts follow. The planted defect is a classical LOCC channel that entangles, which the verifier rejects. "
            "Keyboard: Tab and arrows. With reduced motion on, nothing animates."
        ),
        "how_es": (
            "Izquierda: la masa A y la masa B, cada una en superposición de una posición izquierda y una derecha; las cuatro líneas son las "
            "cuatro ramas, cada una con su propia separación y su propia fase G m² t/(ħ d). Derecha: entrelazamiento frente al tiempo de "
            "espera, dibujado para los tres canales a la vez y con el mismo grosor de trazo: la curva |sin(Δφ/2)| del canal cuántico, el cero "
            "plano del canal clásico LOCC, y el canal clásico no-LOCC en disputa como una banda rayada entre ambos, porque la literatura da dos "
            "respuestas y esta página no elige ninguna; dentro de la banda una curva punteada es lo que un modelo clásico con nombre, el modelo de "
            "Diósi–Penrose con su suavizado σ, predice para la σ elegida, y las lecturas dan los dos bordes calculados de la banda y lo que la atracción suavizada haría al par de 120 pliegues de las placas de Eöt-Wash de 2020 a 52 µm, y la σ por encima de la cual el testigo cuántico sobreviviría al colapso puro en esta geometría y tiempo de espera. Los deslizadores "
            "fijan la masa, la separación, la división, el tiempo de espera, una tasa local de desfase y la σ del modelo. El apagado cambia qué canal siguen las lecturas. El defecto plantado es un canal clásico LOCC que entrelaza, "
            "que el verificador rechaza. Teclado: Tab y flechas. Con movimiento reducido, nada se anima."
        ),
    },
    "predict": {
        "q_en": "Before you move the sliders: the 2017 geometry, held for 2.5 s, if the mediator is quantum. How entangled are the two masses, on a scale where 0 is none and 1 is maximal?",
        "q_es": "Antes de mover los deslizadores: la geometría de 2017, sostenida 2.5 s, si el mediador es cuántico. ¿Qué tan entrelazadas quedan las dos masas, en una escala donde 0 es nada y 1 es máximo?",
        "options": [("About 0.16", "Alrededor de 0.16"), ("About 0.9", "Alrededor de 0.9"), ("Exactly zero: gravity is too weak", "Exactamente cero: la gravedad es demasiado débil")],
        "answer": 0,
        "reveal_en": "Concurrence 0.16, from an entanglement phase of 0.31 rad. The same geometry held for 25 s would reach 1. Weak is not zero; what the proposal needs is isolation, not strength.",
        "reveal_es": "Concurrencia 0.16, por una fase de entrelazamiento de 0.31 rad. La misma geometría sostenida 25 s llegaría a 1. Débil no es cero; lo que la propuesta necesita es aislamiento, no fuerza.",
    },
    "sections": [
        {"type": "h2", "id": "proposal", "en": "I · The proposal, and the phase it predicts", "es": "I · La propuesta, y la fase que predice", "short_en": "I · Proposal", "short_es": "I · Propuesta"},
        P(
            C("PROPOSED", [BOSE, MV],
              "In 2017 two papers proposed the same test: hold two micron-size masses, each in a superposition of two positions, close enough "
              "to pull on each other through gravity and far enough that Casimir–Polder forces stay a tenth of the gravitational pull; if the two masses "
              "come back entangled, the field that connected them is, on the papers' argument, a quantum entity.",
              "En 2017 dos artículos propusieron la misma prueba: sostener dos masas de tamaño micrométrico, cada una en superposición de dos "
              "posiciones, lo bastante cerca para atraerse por gravedad y lo bastante lejos para que las fuerzas de Casimir-Polder queden en un décimo "
              "de la atracción gravitatoria; si las dos masas regresan entrelazadas, el campo que las conectó es, según el argumento de los artículos, "
              "una entidad cuántica."),
            T(" The first paper gives a geometry: masses of 10⁻¹⁴ kg, traps 450 µm apart, each mass split by 250 µm, a hold of 2.5 s, "
              "a pressure of 10⁻¹⁵ Pa and an internal temperature of 0.15 K. The second gives the general argument for why entanglement would be "
              "sufficient evidence. Both are proposals, and both rows are labelled so.",
              " El primer artículo da una geometría: masas de 10⁻¹⁴ kg, trampas a 450 µm, cada masa dividida 250 µm, una espera de 2.5 s, una "
              "presión de 10⁻¹⁵ Pa y una temperatura interna de 0.15 K. El segundo da el argumento general de por qué el entrelazamiento sería "
              "evidencia suficiente. Ambos son propuestas, y ambas filas están etiquetadas así."),
        ),
        P(
            C("DERIVED", [WOOT, WEST, BOSE],
              "Each of the four branches (left–left, left–right, right–left, right–right) accumulates the Newtonian phase φ = G m² t/(ħ d) for its own "
              "separation d; the two-mass state is a product exactly when Δφ = φ_LR + φ_RL − φ_LL − φ_RR is a multiple of 2π, and otherwise its "
              "concurrence is |sin(Δφ/2)|.",
              "Cada una de las cuatro ramas (izquierda-izquierda, izquierda-derecha, derecha-izquierda, derecha-derecha) acumula la fase newtoniana "
              "φ = G m² t/(ħ d) para su propia separación d; el estado de las dos masas es un producto exactamente cuando Δφ = φ_LR + φ_RL − φ_LL − φ_RR "
              "es un múltiplo de 2π, y de otro modo su concurrencia es |sin(Δφ/2)|.",
              parent=WEST),
            T(" The label is DERIVED: the concurrence formula is Wootters's for a pure two-qubit state, and the potential it is fed is the "
              "Newtonian one, the law the parent MEASURED row tested between millimetre gold spheres at a surface distance of 400 µm. For the 2017 geometry the kernel finds "
              "the RL and LR branch phases to exceed the LL phase by 0.44 rad and −0.13 rad (the paper's order-of-magnitude 0.7 and −0.2), an entanglement phase of 0.31 rad and "
              "a concurrence of 0.16; the verifier recomputes the concurrence from the reduced state's purity and requires agreement to one part in 10¹².",
              " La etiqueta es DERIVADO: la fórmula de la concurrencia es la de Wootters para un estado puro de dos qubits, y el potencial que se "
              "le da es el newtoniano, la ley que la fila madre MEDIDA puso a prueba entre esferas de oro milimétricas a una distancia entre superficies de 400 µm. Para la geometría de 2017 el núcleo encuentra "
              "que las fases de las ramas RL y LR exceden la fase LL por 0.44 rad y −0.13 rad (los 0.7 y −0.2 de orden de magnitud del artículo), una fase de entrelazamiento de 0.31 rad "
              "y una concurrencia de 0.16; el verificador recalcula la concurrencia desde la pureza del estado reducido y exige coincidencia a una parte en 10¹²."),
        ),
        P(
            C("DERIVED", [PERES, WEST, WOOT],
              "A local dephasing rate γ on each mass shrinks the off-diagonal terms by e^{−γt}; the Peres negativity of the resulting mixed state, "
              "computed from the partial transpose, equals half the concurrence when γ = 0 and reaches zero for the 2017 geometry at γt = 0.16, so "
              "the entanglement survives only while the dephasing phase budget stays below the entanglement phase's own order.",
              "Una tasa local de desfase γ en cada masa encoge los términos fuera de la diagonal por e^{−γt}; la negatividad de Peres del estado "
              "mixto resultante, calculada desde la transpuesta parcial, iguala la mitad de la concurrencia cuando γ = 0 y llega a cero para la geometría "
              "de 2017 en γt = 0.16, así que el entrelazamiento sobrevive solo mientras el presupuesto de fase del desfase se queda por debajo del orden "
              "de la propia fase de entrelazamiento.",
              parent=WEST),
            T(" The paper's own requirement reads the same way: at 10⁻¹⁵ Pa and 0.15 K it estimates a collisional decoherence time of the order "
              "of the 3.5 s the masses spend falling, and a witness value of about 1.16 against a threshold of 1. This page's dephasing model "
              "is a single rate, not a laboratory budget; the paper's witness and the kernel's negativity are different measures of the same state.",
              " El requisito del propio artículo se lee igual: a 10⁻¹⁵ Pa y 0.15 K estima un tiempo de decoherencia por colisiones del orden de los "
              "3.5 s que las masas pasan cayendo, y un valor del testigo de alrededor de 1.16 frente a un umbral de 1. El modelo de desfase de esta "
              "página es una sola tasa, no un presupuesto de laboratorio; el testigo del artículo y la negatividad del núcleo son medidas distintas del mismo estado."),
        ),
        {"type": "bridge",
         "kicker_en": "In Plain Words · Extra-Easy Explanation",
         "kicker_es": "En Palabras Sencillas · Explicación Extra Fácil",
         "paras": [
             P(T("Two things are entangled when neither has a state of its own, only the pair does. Gravity is a pull that depends on distance. "
                 "If each mass is in two places, there are four distances, and each pair of positions collects a slightly different amount of "
                 "'gravitational time'. Those four amounts do not add up to something each mass could carry alone; the leftover is the "
                 "entanglement phase. On this page it is 0.31 radians after 2.5 seconds, and the dial would read 1 after 25 seconds.",
                 "Dos cosas están entrelazadas cuando ninguna tiene un estado propio, solo el par lo tiene. La gravedad es una atracción que "
                 "depende de la distancia. Si cada masa está en dos lugares, hay cuatro distancias, y cada par de posiciones acumula una cantidad "
                 "ligeramente distinta de 'tiempo gravitatorio'. Esas cuatro cantidades no se reparten en algo que cada masa pudiera llevar sola; "
                 "el sobrante es la fase de entrelazamiento. En esta página es 0.31 radianes tras 2.5 segundos, y el dial marcaría 1 tras 25 segundos.")),
             P(T("The hard part is not the pull, which is there. The hard part is keeping two specks of matter in two places for seconds without a "
                 "single gas molecule or a single photon noticing where they are. Nobody has done it yet. And a second hard part appeared in 2025: "
                 "physicists disagree about whether seeing the entanglement would settle whether gravity is quantum. So the page says OPEN, twice.",
                 "Lo difícil no es la atracción, que está ahí. Lo difícil es mantener dos motas de materia en dos lugares durante segundos sin que "
                 "una sola molécula de gas o un solo fotón note dónde están. Nadie lo ha hecho todavía. Y en 2025 apareció una segunda dificultad: "
                 "los físicos no concuerdan en si ver el entrelazamiento zanjaría que la gravedad es cuántica. Por eso la página dice ABIERTO, dos veces.")),
         ]},
        {"type": "analogy",
         "kicker_en": "Everyday Analogy & Controls Primer",
         "kicker_es": "Analogía Cotidiana y Guía de Controles",
         "paras": [
             P(T("Everyday analogy: two dancers each step left or right, and a rope between them tightens by an amount that depends on how far "
                 "apart they land. If the rope is a real rope, the four possible tightenings leave a trace that neither dancer could have made alone, "
                 "and the two are coupled. If a stagehand only watches each dancer and tugs the other by hand according to the average, the dancers "
                 "feel a pull, but no trace of the pair survives. The third case, a rope nobody agrees is real, is what the 2025 papers argue about.",
                 "Analogía cotidiana: dos bailarines dan cada uno un paso a la izquierda o a la derecha, y una cuerda entre ambos se tensa según qué "
                 "tan lejos caigan. Si la cuerda es una cuerda real, las cuatro tensiones posibles dejan una huella que ninguno de los dos pudo hacer "
                 "solo, y los dos quedan acoplados. Si un tramoyista solo observa a cada bailarín y jala al otro a mano según el promedio, los bailarines "
                 "sienten un tirón, pero ninguna huella del par sobrevive. El tercer caso, una cuerda que nadie concuerda en si es real, es lo que discuten "
                 "los artículos de 2025.")),
             P(T("How the controls work in plain words: the mass slider makes the rope stronger as the square of the mass; the separation slider "
                 "weakens it; the split slider makes the four distances more different, which is what entangles; the hold-time slider lets the phase "
                 "grow; the dephasing slider lets the room look. The channel buttons are the knockout: the same rope seen as quantum, as classical "
                 "LOCC, or as disputed. The planted defect lets the classical LOCC channel copy the quantum curve, which the verifier refuses.",
                 "Cómo funcionan los controles en palabras sencillas: el deslizador de masa hace la cuerda más fuerte con el cuadrado de la masa; el de "
                 "separación la debilita; el de división hace las cuatro distancias más distintas, que es lo que entrelaza; el de tiempo de espera deja "
                 "crecer la fase; el de desfase deja que el cuarto mire. Los botones de canal son el apagado: la misma cuerda vista como cuántica, como "
                 "clásica LOCC, o como disputada. El defecto plantado deja que el canal clásico LOCC copie la curva cuántica, lo que el verificador rechaza.")),
         ]},
        {"type": "plate_d"},
        {"type": "h2", "id": "channels", "en": "II · Three channels, equal weight", "es": "II · Tres canales, el mismo peso", "short_en": "II · Channels", "short_es": "II · Canales"},
        P(
            C("PROPOSED", [KTM, MV],
              "A classical channel can carry the force without carrying the entanglement: in the 2014 classical-channel model gravity acts as a "
              "continuous measurement of each mass's position fed back as a force on the other, which reproduces Newton's law on average, adds a "
              "minimum decoherence, and, being local operations with classical communication, can create no entanglement at all.",
              "Un canal clásico puede llevar la fuerza sin llevar el entrelazamiento: en el modelo de canal clásico de 2014 la gravedad actúa como "
              "una medición continua de la posición de cada masa retroalimentada como fuerza sobre la otra, lo que reproduce la ley de Newton en "
              "promedio, añade una decoherencia mínima y, siendo operaciones locales con comunicación clásica, no puede crear entrelazamiento alguno."),
            T(" That is the second channel of the instrument, drawn at the same stroke weight as the first. The kernel builds it as a mean field: "
              "each mass feels the average of the other's two positions, the four phases take the product form α_i + β_j, and the entanglement phase is "
              "zero to one part in 10¹² on a grid of twenty-seven geometries. In the 2017 argument this is the case a positive result would exclude.",
              " Ese es el segundo canal del instrumento, dibujado con el mismo grosor de trazo que el primero. El núcleo lo construye como campo "
              "medio: cada masa siente el promedio de las dos posiciones de la otra, las cuatro fases toman la forma producto α_i + β_j, y la fase de "
              "entrelazamiento es cero a una parte en 10¹² sobre una malla de veintisiete geometrías. En el argumento de 2017 este es el caso que un "
              "resultado positivo excluiría."),
        ),
        P(
            C("OPEN", [AZIZ, TRILLO, SCHN, MV25, DIOSI25, FENG],
              "Whether every classical account of gravity falls into that second channel is disputed: a 2025 paper argues that a classical gravitational "
              "interaction can transmit quantum information and generate entanglement through physically local processes when matter is treated by quantum "
              "field theory, and a 2025 letter finds that the Diósi–Penrose dynamics with classical gravity entangles two separate particles, so that "
              "'GIE detection is not enough to validate quantum gravity'; two preprints and a 2026 paper reply that classical gravity cannot mediate "
              "entanglement by local means and that the perturbative result is precluded by an exact derivation, and a 2026 paper by the witness's own "
              "proposers argues that the collapse-based models which entangle do so through nonlocal features and do not escape the witness.",
              "Si toda descripción clásica de la gravedad cae en ese segundo canal está en disputa: un artículo de 2025 sostiene que una interacción "
              "gravitatoria clásica puede transmitir información cuántica y generar entrelazamiento mediante procesos físicamente locales cuando la "
              "materia se trata con teoría cuántica de campos, y una carta de 2025 encuentra que la dinámica de Diósi-Penrose con gravedad clásica "
              "entrelaza dos partículas separadas, de modo que 'detectar GIE no basta para validar la gravedad cuántica'; dos prepublicaciones y un "
              "artículo de 2026 responden que la gravedad clásica no puede mediar entrelazamiento por medios locales y que el resultado perturbativo "
              "queda excluido por una derivación exacta, y un artículo de 2026 de los propios proponentes del testigo sostiene que los modelos basados "
              "en colapso que entrelazan lo hacen mediante rasgos no locales y no escapan al testigo."),
            T(" This is the third channel. The kernel gives it no curve of its own, only the interval between the two published answers, no entanglement at all and "
              "as much as the quantum channel gives, drawn as a hatched band with neither edge marked as the expected one; the page does not pick a side, and the row labels say why: the papers are young, two are "
              "preprints, and none is a measurement.",
              " Este es el tercer canal. El núcleo no le da una curva propia, solo el intervalo entre las dos respuestas publicadas, ningún entrelazamiento y tanto como da el "
              "canal cuántico, dibujado como banda rayada sin marcar ningún borde como el esperado; la página no toma partido, y las etiquetas de las filas dicen por qué: los artículos son jóvenes, "
              "dos son prepublicaciones y ninguno es una medición."),
        ),
        P(
            C("PROPOSED", [TRILLO, TILLOY, VDK],
              "The band's upper edge can be computed. In the Diósi–Penrose model as the 2025 letter writes it, gravity is classical, matter is "
              "quantum, and the mass density is smeared over a width σ, the model's only free parameter and the same R0 that T.06 bounded from "
              "below; with the free motion switched off the model integrates in closed form, and the kernel reproduces the letter's result: the "
              "model predicts entanglement only when the masses' nearest separation is below 0.8508σ (the letter: 0.8501σ in its text, 0.850872σ in its appendix), "
              "that entanglement is transient, and for the letter's example geometry (10⁻¹⁵ kg, split 23 µm, 24 µm apart) nothing is entangled at "
              "σ = 50 µm while at σ = 75, 100 and 250 µm the negativity lasts about 5 hours, 16 hours and 20 days.",
              "El borde superior de la banda se puede calcular. En el modelo de Diósi–Penrose tal como lo escribe la carta de 2025, la gravedad es "
              "clásica, la materia es cuántica, y la densidad de masa se suaviza sobre un ancho σ, el único parámetro libre del modelo y el mismo R0 "
              "que T.06 acotó por abajo; con el movimiento libre apagado el modelo se integra en forma cerrada, y el núcleo reproduce el resultado de "
              "la carta: el modelo predice entrelazamiento solo cuando la separación más cercana de las masas queda por debajo de 0.8508σ (la carta: 0.8501σ en su texto, "
              "0.850872σ en su apéndice), el entrelazamiento es transitorio, y para la geometría de ejemplo de la carta (10⁻¹⁵ kg, división de 23 µm, a 24 µm) "
              "nada se entrelaza a σ = 50 µm mientras que a σ = 75, 100 y 250 µm la negatividad dura unas 5 horas, 16 horas y 20 días."),
            T(" On the same model the smearing softens gravity itself below about 2σ: at σ = 75 µm it leaves the potential energy of those two masses at 24 µm at "
              "18 % of Newton's, and the force at 0.3 %. For the 2017 geometry, with a split of 250 µm, the model entangles only for σ above 525 µm and shows less than one part in a "
              "thousand of negativity at 2.5 s, because its entanglement takes hours to build. The page's planted defect for this kernel drops the model's own "
              "decoherence and keeps its phases; the critical separation then disappears, and the verifier rejects it. All of this is one model's arithmetic; the label is PROPOSED.",
              " En el mismo modelo el suavizado ablanda la gravedad misma por debajo de unas 2σ: a σ = 75 µm deja la energía potencial de esas dos masas a 24 µm "
              "en el 18 % de la de Newton, y la fuerza en el 0.3 %. Para la geometría de 2017, con una división de 250 µm, el modelo entrelaza solo para σ por encima de 525 µm y "
              "muestra menos de una parte en mil de negatividad a 2.5 s, porque su entrelazamiento tarda horas en formarse. El defecto plantado de la página para este núcleo quita la "
              "decoherencia propia del modelo y conserva sus fases; la separación crítica entonces desaparece, y el verificador lo rechaza. Todo esto es "
              "la aritmética de un modelo; la etiqueta es PROPUESTO."),
        ),
        P(
            C("PROPOSED", [TRILLO, TILLOY, MV25],
              "The kernel can also say where the model's entangling power sits. Its generator has two parts: an imaginary part, a commutator with the "
              "smeared pair potential −Gm₁m₂ erf(d/2σ)/d, and a real part, the model's own noise. With the noise switched off and only the potential "
              "kept, the evolution is unitary, the four-branch state stays pure, and the negativity is that of the smeared phase, exactly this page's "
              "quantum channel, 0.078 for the 2017 geometry, as σ → 0; with the potential switched off and only the noise kept, the negativity is zero "
              "wherever the kernel looks, as expected of a dephasing channel in the position basis. In full the model gives less than its potential "
              "alone: for the letter's geometry at σ = 75 µm, 0.024 against 0.152 after 10⁴ s, and at σ = 50 µm nothing against 0.363, the noise, "
              "stronger at smaller σ, having removed it all.",
              "El núcleo también puede decir dónde está el poder de entrelazar del modelo. Su generador tiene dos partes: una imaginaria, un conmutador con "
              "el potencial de par suavizado −Gm₁m₂ erf(d/2σ)/d, y una real, el ruido propio del modelo. Con el ruido apagado y solo el potencial, el "
              "evolución es unitaria, el estado de cuatro ramas sigue puro, y la negatividad es la de la fase suavizada, exactamente el canal cuántico de "
              "esta página, 0.078 para la geometría de 2017, cuando σ → 0; con el potencial apagado y solo el ruido, la negatividad es cero dondequiera "
              "que mire el núcleo, como se espera de un canal de desfase en la base de posición. Completo, el modelo da menos que su potencial solo: "
              "para la geometría de la carta a σ = 75 µm, 0.024 frente a 0.152 tras 10⁴ s, y a σ = 50 µm nada frente a 0.363, pues el ruido, más fuerte "
              "a σ menor, lo ha quitado todo."),
            T(" In this construction the entangling term is the commutator with the smeared pair potential, the term left once the classical field is "
              "traced out; the noise term only takes away. Whether such a term counts as classical mediation is the dispute itself, and the page "
              "states the decomposition and no more.",
              " En esta construcción el término que entrelaza es el conmutador con el potencial de par suavizado, el término que queda una vez trazado "
              "el campo clásico; el término de ruido solo quita. Si tal término cuenta como mediación clásica es la disputa misma, y la página enuncia "
              "la descomposición y nada más."),
        ),
        P(
            C("DERIVED", [KTM, MV, RIJAVEC, WEST],
              "The band's lower edge is computed from the classical-channel rate: in the 2014 model the measurement-and-feedback channel reproduces the linearised "
              "gravitational spring K = 2Gm²/d³ and adds position decoherence at KΔx²/(2ħ) per mass, 'minimal in the sense that, if it were any "
              "smaller, evolution ... would immediately entangle'; the kernel finds that the dephasing threshold at which this page's negativity "
              "vanishes is exactly that rate in the small-split limit (ratio 1.000 at a 2 µm split, 1.43 at the 2017 split of 250 µm, where the "
              "linearisation is 30 % low on the phase). The same threshold, 0.156 over 2.5 s or 0.062 per second, is within 1 % of the 1/τ_G of a 2021 "
              "decoherence study of these proposals, 0.0628 per second on its formula with the 2017 numbers, which it rounds to ≃0.06 s⁻¹ and above "
              "which it finds the pair separable at all times.",
              "El borde inferior de la banda se calcula desde la tasa del canal clásico: en el modelo de 2014 el canal de medición y retroalimentación reproduce el "
              "resorte gravitatorio linealizado K = 2Gm²/d³ y añade decoherencia de posición a KΔx²/(2ħ) por masa, 'mínima en el sentido de que, si "
              "fuera un poco menor, la evolución ... entrelazaría de inmediato'; el núcleo encuentra que el umbral de desfase al que se anula la "
              "negatividad de esta página es exactamente esa tasa en el límite de división pequeña (razón 1.000 a una división de 2 µm, 1.43 a la "
              "división de 250 µm de 2017, donde la linealización se queda 30 % corta en la fase). El mismo umbral, 0.156 en 2.5 s o 0.062 por segundo, está a "
              "menos de 1 % del 1/τ_G de un estudio de decoherencia de 2021 sobre estas propuestas, 0.0628 por segundo con su fórmula y los números de "
              "2017, que el estudio redondea a ≃0.06 s⁻¹ y por encima del cual encuentra el par separable en todo momento.",
              parent=WEST),
            T(" So the two edges are computed, not chosen: the lower one is the least noise a classical channel of that kind must add on its own "
              "model, the upper one is what one named classical model predicts, and between them the page still picks no side.",
              " Así que los dos bordes se calculan, no se eligen: el inferior es el ruido mínimo que debe añadir un canal clásico de ese tipo en su propio "
              "modelo, el superior es lo que predice un modelo clásico con nombre, y entre ambos la página sigue sin tomar partido."),
        ),
        P(
            C("MEASURED", [LEE, TAN],
              "Newton's inverse-square law has been tested in the laboratory at separations down to 52 µm, with any gravitational-strength Yukawa "
              "interaction limited to ranges below 38.6 µm at 95 % confidence, and shown by a second group to hold with |α| ≤ 1 down to a length "
              "scale of 48 µm.",
              "La ley del inverso del cuadrado de Newton se ha puesto a prueba en el laboratorio a separaciones de hasta 52 µm, con cualquier "
              "interacción de Yukawa de intensidad gravitatoria limitada a alcances por debajo de 38.6 µm al 95 % de confianza, y un segundo grupo "
              "mostró que se cumple con |α| ≤ 1 hasta una escala de longitud de 48 µm."),
            T(" The smearing that lets the model entangle softens its pull below about 2σ, and the same pull must act between the test bodies of these experiments.",
              " El suavizado que permite al modelo entrelazar ablanda su atracción por debajo de unas 2σ, y la misma atracción debe actuar entre los cuerpos de prueba de estos experimentos."),
            C("DERIVED", [TRILLO, TAN, LEE21, MURATA],
              "The second group's 2020 apparatus is described in a 2026 review: tungsten plates 0.2 mm thick on the pendulum facing a 1.8 mm plate at a "
              "surface gap of 210 µm, with a rotating eight-plate source farther away; its modulation scheme is not in open text, and the site does not "
              "model it. At the pair level, between a test-mass element and a source element at that gap, the smeared potential removes erfc(210 µm/2σ) "
              "of Newton's pull, 4.8 % at σ = 75 µm, where the α = 1, λ = 48 µm Yukawa at that group's 95 % edge would remove 1.3 % of the same pull; "
              "the two match at σ ≈ 60 µm, so at this gap the shape sits under that Yukawa for smaller σ and above it beyond, and the 52 µm test is the "
              "more sensitive of the two for it.",
              "El aparato de 2020 del segundo grupo se describe en una revisión de 2026: placas de tungsteno de 0.2 mm de espesor en el péndulo frente a "
              "una placa de 1.8 mm a un hueco entre superficies de 210 µm, con una fuente giratoria de ocho placas más lejos; su esquema de modulación no "
              "está en texto abierto, y el sitio no lo modela. A nivel de par, entre un elemento de la masa de prueba y uno de la fuente a ese hueco, el "
              "potencial suavizado quita erfc(210 µm/2σ) de la atracción de Newton, 4.8 % a σ = 75 µm, donde el Yukawa de α = 1 y λ = 48 µm en el borde "
              "al 95 % de ese grupo quitaría 1.3 % de la misma atracción; los dos coinciden en σ ≈ 60 µm, así que a este hueco la forma queda bajo ese "
              "Yukawa para σ menores y por encima más allá, y la prueba a 52 µm es la más sensible de las dos para ella.",
              parent=TAN),
        ),
        P(
            C("DERIVED", [TRILLO, LEE, LEE21],
              "The kernel can redo the comparison with the experiment's own method. Between two patterned plates each in-plane mode of the mass "
              "pattern with wavenumber q contributes to the pull across a gap s in proportion to e^(−qs) under Newton, and to ½[erfc(qσ − s/2σ) + "
              "e^(2qs) erfc(qσ + s/2σ)] of that under the smeared potential, a closed form checked against direct quadrature; the 2020 test bodies are two concentric sets of glue-filled "
              "wedges cut from platinum foils, 120 wedges between 13.00 and 23.00 mm and 18 between 23.51 and 26.00 mm at 50 % duty, 54 and 99 µm thick, "
              "measured to the micrometre in the 2020 dissertation, and the Fourier–Bessel expansion the collaboration published in 2021 turns the torque at "
              "each harmonic into one integral over wavenumber. The kernel rebuilds that integral with its own Bessel functions, checked against their "
              "integral representation, and gets the Newtonian 120-fold torque at 1.5 fN·m at 72 µm, where the letter's magnetic subtraction of 0.0165 fN·m, "
              "'roughly 1 %' of the signal, implies by arithmetic about 1.6. On the same integral the smeared potential removes 17 % of the 120-fold torque at 52 µm for "
              "σ = 75 µm (4.3 % at 50 µm, 0.3 % at 30 µm, 6.3 % at 55 µm, the smallest σ at which that model entangles the letter's own geometry), 13 % at 72 µm, 3.8 % at "
              "150 µm and 0.1 % at 300 µm, while a Yukawa at the published 95 % edge, α = −1 at λ = 38.6 µm, removes 2.5 % at 52 µm.",
              "El núcleo puede rehacer la comparación con el método propio del experimento. Entre dos placas con patrón, cada modo en el plano del patrón "
              "de masa con número de onda q contribuye a la atracción a través de un hueco s en proporción a e^(−qs) según Newton, y a ½[erfc(qσ − s/2σ) + "
              "e^(2qs) erfc(qσ + s/2σ)] de eso con el potencial suavizado, una forma cerrada comprobada contra cuadratura directa; los cuerpos de prueba de 2020 son dos conjuntos "
              "concéntricos de cuñas rellenas de pegamento cortadas en láminas de platino, 120 cuñas entre 13.00 y 23.00 mm y 18 entre 23.51 y 26.00 mm con "
              "50 % de relleno, de 54 y 99 µm de espesor, medidas al micrómetro en la tesis doctoral de 2020, y la expansión de Fourier–Bessel que la "
              "colaboración publicó en 2021 convierte el par de cada armónico en una sola integral sobre el número de onda. El núcleo reconstruye esa "
              "integral con sus propias funciones de Bessel, comprobadas contra su representación integral, y obtiene el par newtoniano de 120 pliegues en "
              "1.5 fN·m a 72 µm, donde la resta magnética de la carta, 0.0165 fN·m, 'alrededor del 1 %' de la señal, implica por aritmética unos 1.6. Sobre la misma integral "
              "el potencial suavizado quita 17 % del par de 120 pliegues a 52 µm para σ = 75 µm (4.3 % a 50 µm, 0.3 % a 30 µm, 6.3 % a 55 µm, la σ más "
              "pequeña a la que ese modelo entrelaza la geometría propia de la carta), 13 % a 72 µm, 3.8 % a 150 µm y 0.1 % a 300 µm, mientras que un Yukawa en el borde "
              "publicado al 95 %, α = −1 con λ = 38.6 µm, quita 2.5 % a 52 µm.",
              parent=LEE),
            T(" That sets two predicted signal sizes side by side; it is not a bound on σ, because the experiment's fit, with its floating offset, roughness "
              "correction and calibrated scale, is not recomputed here. The one-mode lower bound at the pattern's lowest wavenumber had given 44.4 µm, and the Yukawa shape closest to the "
              "σ = 75 µm curve has a range near 49 µm and about three times gravity's strength, a curve match with no data behind it.",
              " Eso pone lado a lado dos tamaños de señal predichos; no es una cota sobre σ, porque el ajuste del experimento, con su desplazamiento libre, "
              "su corrección de rugosidad y su escala calibrada, no se recalcula aquí. La cota inferior de un modo al número de onda más bajo del patrón había dado 44.4 µm, y la forma de "
              "Yukawa más parecida a la curva de σ = 75 µm tiene un alcance cerca de 49 µm y unas tres veces la intensidad de la gravedad, un ajuste de "
              "curva sin datos detrás."),
            C("DERIVED", [LEE, LEE21, TRILLO],
              "The published limits can be recast onto the smeared pull. The 2020 experiment's dissertation tabulates, for 66 Yukawa ranges from 5 µm to 9 mm, "
              "the fitted strength with its uncertainty and the signed 95 % limits. On this page's full-pattern kernel the smeared pull is an excellent Yukawa "
              "mimic, within 2 to 4 % in shape at a range near 0.55 σ and a strength of several, and at those ranges the published limit is far below "
              "gravitational strength; the experiment's own best fit there leans slightly towards a stronger pull, so the signed limit the smeared pull faces "
              "is the tight one. Projecting the smeared signal onto each tabulated shape and comparing with the signed limit at the shape it mimics best, "
              "the published limits exclude σ above 33 µm at 95 %: 33.1 µm on three separation weightings, on an absolute-torque weighting and on both "
              "measured harmonics, 33.6 µm on a linear weighting. At 33 µm the effective strength is −7.3 against a limit of −7.4 at an 18 µm range; at 35 µm it is −10.2, excluded.",
              "Los límites publicados pueden recastearse sobre la atracción suavizada. La tesis del experimento de 2020 tabula, para 66 alcances de Yukawa de 5 µm "
              "a 9 mm, la intensidad ajustada con su incertidumbre y los límites al 95 % con signo. En el núcleo de patrón completo de esta página la atracción "
              "suavizada imita de forma excelente a un Yukawa, con una forma a 2–4 % a un alcance cercano a 0.55 σ y una intensidad de varias unidades, y a esos "
              "alcances el límite publicado está muy por debajo de la intensidad gravitatoria; el propio mejor ajuste del experimento allí se inclina un poco "
              "hacia una atracción más fuerte, así que el límite con signo que enfrenta la atracción suavizada es el estrecho. Proyectando la señal suavizada "
              "sobre cada forma tabulada y comparando con el límite con signo en la forma que mejor imita, los límites publicados excluyen σ por encima de 33 µm "
              "al 95 %: 33.1 µm con tres ponderaciones de la separación, con una ponderación por par absoluto y con los dos armónicos medidos, 33.6 µm con una "
              "ponderación lineal. A 33 µm la intensidad efectiva es −7.3 frente a "
              "un límite de −7.4 a un alcance de 18 µm; a 35 µm es −10.2, excluida.",
              parent=LEE, kernel="ew_recast_sigma_um"),
            T(" This is a recast of published limits, not a refit of the data: it assumes the smeared shape shares its mimic's degeneracy with the fitted offset "
              "and scale, which the shape agreement supports; a direct refit of the raw torque data, requested from the authors, is the only check that closes "
              "this, and the weighting of the experiment's 95 runs is not public, hence the several weightings. The earlier figure on this page, 44 µm from "
              "matching the gravitational-strength edge at one separation, was a looser reading and is superseded; the change box keeps it. With σ below 33 µm "
              "the model reaches, in the collinear layout, only pairs closer than 27 µm at small splits, and for the letter's 23 µm split only separations "
              "below 6 µm, not its own geometry 24 µm apart. Below the limit the mimic range drops under 10 µm, where the published limit sits hundreds "
              "to thousands of times above the smeared pull's effective strength; that, not a gap in the data, is what keeps the region open.",
              " Esto es un recast de límites publicados, no un reajuste de los datos: supone que la forma suavizada comparte con su imitación la degeneración con "
              "el desplazamiento y la escala ajustados, lo que el acuerdo de forma respalda; un reajuste directo de los datos crudos de par, solicitado a los "
              "autores, es la única comprobación que lo cierra, y la ponderación de las 95 corridas del experimento no es pública, de ahí las varias "
              "ponderaciones. La cifra anterior de esta página, 44 µm por igualar el borde de intensidad gravitatoria a una sola separación, era una lectura "
              "más laxa y queda superada; la caja de cambios la conserva. Con σ por debajo de 33 µm el modelo alcanza, en la disposición colineal, solo pares a "
              "menos de 27 µm con divisiones pequeñas, y para la división de 23 µm de la carta solo separaciones por debajo de 6 µm, no su propia geometría a 24 µm. Por debajo del límite el alcance imitado "
              "baja de 10 µm, donde el límite publicado queda de cientos a miles de veces por encima de la intensidad efectiva de la atracción suavizada; eso, "
              "y no un hueco en los datos, es lo que mantiene abierta la región."),
            T(" The proposal the letter took its geometry from screens the Casimir force with a conducting plate 1 µm wide and demands that the Casimir pull of "
              "each mass toward the plate stay below a tenth of the magnetic pull that closes the interferometer; on that condition, with its own "
              "numbers, the inner states must keep 8 µm from the plate at 10⁻¹⁵ kg, so the nearest separation cannot fall below 17 µm (27 µm at "
              "10⁻¹⁴ kg; the proposal's own 24 µm clears the floor). Under that floor the window for the letter's 23 µm split, 15 µm, is closed; "
              "for splits of 10 µm and less it stays open, between 17 and 27 µm, with a negativity peaking at 0.01 to 0.04 after five hours to "
              "five weeks at 10⁻¹⁵ kg.",
              " La propuesta de la que la carta tomó su geometría apantalla la fuerza de Casimir con una placa conductora de 1 µm de ancho y exige que la "
              "atracción de Casimir de cada masa hacia la placa quede por debajo de una décima de la atracción magnética que cierra el "
              "interferómetro; con esa condición, y sus propios números, los estados interiores deben quedar a 8 µm de la placa a 10⁻¹⁵ kg, así "
              "que la separación más cercana no puede bajar de 17 µm (27 µm a 10⁻¹⁴ kg; los 24 µm propios de la propuesta libran el piso). Bajo ese "
              "piso la ventana para la división de 23 µm de la carta, 15 µm, está cerrada; para divisiones de 10 µm o menos sigue abierta, entre "
              "17 y 27 µm, con una negatividad que alcanza 0.01 a 0.04 tras cinco horas a cinco semanas a 10⁻¹⁵ kg."),
            C("OPEN", [TRILLO, LEE, TAN],
              "Whether the published analysis, run on its own data, would reject the smeared shape is for the experiment to say, and the second group's bound "
              "at 48 µm is stated as published because its geometry is not in the open text; the letter calls the entangling range of σ 'previously untested' "
              "and its main text does not mention these tests. The page notes the question and leaves it open.",
              "Si el análisis publicado, corrido sobre sus propios datos, rechazaría la forma suavizada es algo que debe decir el experimento, y la cota del "
              "segundo grupo a 48 µm se enuncia tal como se publicó porque su geometría no está en el texto abierto; la carta llama al rango de σ que "
              "entrelaza 'no probado antes' y su texto principal no menciona estas pruebas. La página anota la pregunta y la deja abierta."),
        ),
        P(
            C("PROPOSED", [BOSE, DIOSI87, PENROSE96, DONADI21, RIJAVEC],
              "The proposed experiment is also a collapse test. If gravity is quantum and the Diósi–Penrose collapse exists besides, with Newton's law "
              "untouched, the collapse decoheres the two masses on the same two-body kernel the hybrid model uses for its noise, at a rate that grows "
              "with the mass squared and falls as the smearing grows; on this page's kernel the quantum channel's negativity of 0.078 for the 2017 "
              "geometry is reduced to zero at 2.5 s unless σ is above 130 µm, and to half unless σ is above 177 µm, while the letter's closer geometry "
              "keeps some unless σ is below 14 µm. The threshold is set by the geometry's size and barely by the mass or the hold time while the "
              "entangling phase stays small, since both the phases and the collapse damping grow as m²t: scaling the 2017 geometry by a half or by two "
              "moves it to 66 and 259 µm, while a tenfold change of mass at fixed geometry leaves it at 130 µm. The 2017 proposal named spontaneous collapse as a mechanism that 'will typically lead to a strong loss "
              "of coherence' and gave no number; these are the numbers this page computes on that model.",
              "El experimento propuesto es también una prueba de colapso. Si la gravedad es cuántica y además existe el colapso de Diósi–Penrose, con "
              "la ley de Newton intacta, el colapso decohere las dos masas sobre el mismo núcleo de dos cuerpos que el modelo híbrido usa para su ruido, "
              "a un ritmo que crece con el cuadrado de la masa y cae al crecer el suavizado; en el núcleo de esta página la negatividad de 0.078 del canal "
              "cuántico para la geometría de 2017 se reduce a cero a los 2.5 s salvo que σ esté por encima de 130 µm, y a la mitad salvo que esté por "
              "encima de 177 µm, mientras que la geometría más cercana de la carta conserva algo salvo que σ baje de 14 µm. El umbral lo fija el tamaño de la "
              "geometría y apenas la masa o el tiempo de retención mientras la fase que entrelaza sigue siendo pequeña, porque tanto las fases como el "
              "amortiguamiento del colapso crecen como m²t: escalar la geometría de 2017 a la mitad o al doble lo lleva a 66 y 259 µm, mientras que "
              "un cambio de masa de diez veces a geometría fija lo deja en 130 µm. La propuesta de 2017 nombró el "
              "colapso espontáneo como un mecanismo que 'típicamente llevará a una fuerte pérdida de coherencia' y no dio número; estos son los números "
              "que esta página calcula en ese modelo."),
            T(" A positive witness at the 2017 geometry would therefore set a lower bound of 130 µm on the collapse length, more than five orders of "
              "magnitude above the radiation detectors' 4.9 Å; in that scenario Newton's law is untouched, so the hybrid form's Eöt-Wash estimate does "
              "not apply to it. A null result would not by itself separate classical gravity from quantum gravity with collapse. A 2021 study of decoherence "
              "in these proposals found that the other collapse model, CSL, would hinder the entanglement for any value of its parameters; it did not "
              "treat the Diósi–Penrose case, which is this page's computation.",
              " Un testigo positivo en la geometría de 2017 fijaría por tanto una cota inferior de 130 µm a la longitud de colapso, más de cinco órdenes "
              "de magnitud por encima de los 4.9 Å de los detectores de radiación; en ese escenario la ley de Newton queda intacta, así que la estimación "
              "de Eöt-Wash de la forma híbrida no le aplica. Un resultado nulo no separaría por sí solo la gravedad clásica de la gravedad cuántica con colapso. "
              "Un estudio de decoherencia de 2021 sobre estas propuestas halló que el otro modelo de colapso, CSL, impediría el entrelazamiento para "
              "cualquier valor de sus parámetros; no trató el caso de Diósi–Penrose, que es el cálculo de esta página."),
        ),
        P(
            C("PROPOSED", [TRILLO, BOSE, DIOSI87, PENROSE96],
              "The two laboratory uses of σ sit on one geometric axis. For any geometry both thresholds scale with the nearest approach d and depend "
              "otherwise only on the ratio of split to nearest approach: the letter's hybrid dynamics entangles the pair only for σ above 1.2 to 38 times d "
              "as the split grows from a thirtieth of d to thirty-two times it, while quantum gravity with pure collapse keeps a surviving witness for σ "
              "above 0.37 to 1.0 times d over the same range.",
              "Los dos usos de laboratorio de σ se sitúan sobre un mismo eje geométrico. Para cualquier geometría ambos umbrales escalan con la aproximación "
              "más cercana d y dependen, aparte de eso, solo de la razón entre la división y la aproximación más cercana: la dinámica híbrida de la carta "
              "entrelaza el par solo para σ por encima de 1.2 a 38 veces d conforme la división crece de un treintavo de d a treinta y dos veces d, "
              "mientras que la gravedad cuántica con colapso puro conserva un testigo superviviente para σ por encima de 0.37 a 1.0 veces d en el mismo rango."),
            T(" So a positive witness would read as a lower bound on σ in either model, and the two bounds differ by a factor of 3.3 at small splits, 3.8 at "
              "the letter's geometry, 4.1 at the 2017 geometry and about 11 at a split eight times the gap; the page computes the two curves and draws no "
              "conclusion from the gap between them, since no witness has been measured. At the T.05 recast limit of 33 µm the hybrid dynamics would entangle only "
              "geometries whose nearest approach is below 27 µm at tiny splits and below 14 µm at equal split and gap, against a Casimir floor of 17 µm for "
              "10⁻¹⁵ kg; at equal split and gap the window is closed, it opens only for splits below about half the gap, and whether anything sits in it is not determined by this page.",
              " Así que un testigo positivo se leería como una cota inferior de σ en cualquiera de los dos modelos, y las dos cotas difieren por un factor de "
              "3.3 a divisiones pequeñas, 3.8 en la geometría de la carta, 4.1 en la geometría de 2017 y cerca de 11 a una división ocho veces la separación; "
              "la página calcula las dos curvas y no saca conclusión alguna de la brecha entre ellas, pues ningún testigo se ha medido. En el límite recast de "
              "33 µm de T.05 la dinámica híbrida entrelazaría solo geometrías cuya aproximación más cercana quede por debajo de 27 µm a divisiones diminutas "
              "y de 14 µm a división igual a la separación, frente a un piso de Casimir de 17 µm para 10⁻¹⁵ kg; a división igual a la separación la ventana "
              "está cerrada, se abre solo para divisiones por debajo de la mitad de la separación, y si algo se sitúa en ella no lo determina esta página."),
        ),
        {"type": "threshold_map"},
        P(
            C("DERIVED", [TRILLO, LEE, LEE21, VDK, BOSE, AZIZ],
              "Read together with the 2020 inverse-square data, the map says where the one explicit classical model on the page could still reach the "
              "witness. At the 2017 geometry the hybrid dynamics needs σ above 525 µm, a smearing that on this site's full-pattern kernel would remove the "
              "whole 120-fold torque the 2020 experiment measured at its Newtonian value at 52 µm; at the letter's own geometry it needs 55 µm, at which "
              "the smeared pull would take 6 % off that torque where the published exclusion edge corresponds to 2.5 %.",
              "Leído junto con los datos de 2020 sobre la ley del inverso del cuadrado, el mapa dice hasta dónde podría llegar al testigo el único modelo "
              "clásico explícito de esta página. En la geometría de 2017 la dinámica híbrida necesita σ por encima de 525 µm, un suavizado que en el "
              "núcleo de patrón completo de este sitio eliminaría todo el par de 120 pliegues que el experimento de 2020 midió en su valor newtoniano a "
              "52 µm; en la geometría de la propia carta necesita 55 µm, con lo que la atracción suavizada quitaría 6 % de ese par donde el borde de "
              "exclusión publicado corresponde a 2.5 %.",
              parent=LEE),
            T(" At this site's recast limit of 33 µm, in the collinear layout of the 2017 proposal, the model reaches only pairs closer than 27 µm at a split a thirtieth of the gap and 14 µm at equal split and "
              "gap, against a Casimir floor of 17.1 µm for 10⁻¹⁵ kg and 26.5 µm for 10⁻¹⁴ kg. No hold time widens that reach and heavier masses only narrow "
              "it, since the hybrid threshold is geometric while the floor rises with mass: at 10⁻¹⁴ kg the reach clears the floor only at the smallest splits, and at 10⁻¹³ kg the floor of 41.5 µm lies above the 27 µm reach. "
              "What stays open on the recast is a region of masses up to about 10⁻¹⁴ kg, splits below about half the gap, nearest approaches between the floor and 27 µm, "
              "and σ between about 21 and 33 µm. So a witness at a nearest approach beyond that reach could be attributed to this model only with a "
              "smearing that contradicts the 2020 torque on this site's kernel. What such a witness would say about gravity remains the dispute above, "
              "since other classical accounts are argued in the literature and this page assesses none of them; and whether the 33 µm recast holds as a bound "
              "waits on a refit of the 2020 data with the smeared kernel.",
              " En el límite recast de 33 µm de este sitio, en la disposición colineal de la propuesta de 2017, el modelo alcanza solo pares a menos de 27 µm con una división de un treintavo de la separación y "
              "de 14 µm a división igual a la separación, frente a un piso de Casimir de 17.1 µm para 10⁻¹⁵ kg y de 26.5 µm para 10⁻¹⁴ kg. Ningún tiempo "
              "de espera amplía ese alcance y las masas mayores solo lo estrechan, porque el umbral híbrido es geométrico mientras el piso sube con la "
              "masa: a 10⁻¹⁴ kg el alcance supera el piso solo a las divisiones más pequeñas, y a 10⁻¹³ kg el piso de 41.5 µm queda por encima del alcance de 27 µm. Lo que sigue abierto en el recast es una región de masas "
              "hasta unos 10⁻¹⁴ kg, divisiones por debajo de la mitad de la separación, aproximaciones más cercanas entre el piso y 27 µm, y σ entre unos 21 y 33 µm. Así que un "
              "testigo a una aproximación más cercana mayor que ese alcance solo podría atribuirse a este modelo con un suavizado que contradiga el par "
              "de 2020 en el núcleo de este sitio. Qué diría tal testigo sobre la gravedad sigue siendo la disputa de arriba, pues en la literatura se "
              "defienden otras descripciones clásicas y esta página no evalúa ninguna; y si el recast de 33 µm se sostiene como cota depende de un reajuste "
              "de los datos de 2020 con el núcleo suavizado."),
        ),
        P(
            C("PROPOSED", [TRILLO, BOSE, MV],
              "Inside that region, in that layout, time does the separating. For a 10⁻¹⁵ kg pair at the 17 µm floor with a split a thirtieth of the gap, the quantum "
              "channel reaches full entanglement in 14 hours; at that moment the hybrid dynamics at σ = 33 µm shows a negativity of 0.0013, and its own "
              "peak of 0.037 comes after about five weeks. At the 10⁻¹⁴ kg floor, where 33 µm barely clears the hybrid threshold of 32 µm, the quantum "
              "channel takes 13 minutes and the hybrid dynamics shows 0.0004 then and never exceeds 0.001.",
              "Dentro de esa región, en esa disposición, el tiempo es lo que separa. Para un par de 10⁻¹⁵ kg en el piso de 17 µm con una división de un treintavo de la "
              "separación, el canal cuántico alcanza el entrelazamiento completo en 14 horas; en ese momento la dinámica híbrida a σ = 33 µm muestra una "
              "negatividad de 0.0013, y su propio máximo de 0.037 llega tras unas cinco semanas. En el piso de 10⁻¹⁴ kg, donde 33 µm apenas supera el umbral "
              "híbrido de 32 µm, el canal cuántico tarda 13 minutos y la dinámica híbrida muestra 0.0004 entonces y nunca pasa de 0.001."),
            T(" Across the region the hybrid peak arrives roughly four to sixty times later than the quantum channel's full entanglement and stays well "
              "under a tenth of it. So the hybrid dynamics does not predict a witness of the quantum channel's size on the quantum channel's "
              "timescale, and the quantum channel does not predict a peak of a few hundredths after days of coherence; the page states the two "
              "predictions, and no witness has been measured.",
              " En toda la región el máximo híbrido llega entre unas cuatro y unas sesenta veces más tarde que el entrelazamiento completo del canal cuántico y "
              "se queda muy por debajo de una décima de él. Así que la dinámica híbrida no predice un testigo del tamaño del canal cuántico en la "
              "escala de tiempo del canal cuántico, y el canal cuántico no predice un máximo de unas centésimas tras días de coherencia; la página enuncia "
              "las dos predicciones, y ningún testigo se ha medido."),
        ),
        P(
            C("DERIVED", [TRILLO, BOSE, CHEV, VDK, SCHUT, LEE, LEE21],
              "The map and the data, applied to the geometries the literature has actually proposed. In the collinear layout the 2017 proposal needs σ "
              "above 525 µm from the hybrid dynamics and a 2020 refinement with the masses 100 µm apart at closest approach needs 406 µm, both erasing "
              "the 52 µm torque; the 2020 Casimir-screened proposal, a 23 µm split 47 µm from its partner behind a 1 µm plate, needs 82 µm, a 22 % "
              "deficit against a published edge at 2.5 %. That paper calls 47 µm an initial separation without saying whether it is the centre distance or "
              "the nearest approach; read as the centre distance, as the 2025 letter reads it, the nearest approach is 24 µm and the threshold 55 µm, a 6 % "
              "deficit, so the table carries both readings. Side by side the threshold drops: with the two superpositions parallel rather than in line, "
              "the hybrid dynamics entangles above 0.65 times the gap at small splits and down to 0.45 times the gap in the large-split limit (putting the parallel hybrid reach at 51.2 µm to 73.2 µm for the 33.1 µm recast, derived in Essay ES.07), while the pure-collapse witness survives "
              "above 0.44 to 0.47 times it. So the 2024 proposal of micrometre superpositions of 10⁻¹⁴ kg diamonds beside a screening plate, 1.7 µm "
              "splits 21 µm apart, needs only σ above 13.6 µm, a smearing that leaves the 2020 torque untouched: among the geometries mapped here it is "
              "the only one the hybrid dynamics could entangle without contradicting the inverse-square data. Its 21 µm gap sits below the 26.5 µm "
              "floor this page computes from the free-fall formula; the 2024 scheme traps and screens instead, and the page takes its geometry as published.",
              "El mapa y los datos, aplicados a las geometrías que la literatura ha propuesto de verdad. En la disposición colineal la propuesta de 2017 "
              "necesita de la dinámica híbrida σ por encima de 525 µm y un refinamiento de 2020 con las masas a 100 µm en su mayor acercamiento necesita "
              "406 µm, ambas borrando el par a 52 µm; la propuesta de 2020 apantallada contra Casimir, una división de 23 µm a 47 µm de su pareja tras una "
              "placa de 1 µm, necesita 82 µm, un déficit de 22 % frente a un borde publicado de 2.5 %. Ese artículo llama a los 47 µm una separación inicial sin "
              "decir si es la distancia entre centros o la aproximación más cercana; leída como distancia entre centros, como la lee la carta de 2025, la "
              "aproximación más cercana es de 24 µm y el umbral de 55 µm, un déficit de 6 %, así que la tabla lleva ambas lecturas. Lado a lado el umbral baja: con las dos "
              "superposiciones paralelas en vez de en línea, la dinámica híbrida entrelaza por encima de 0.65 veces la separación a divisiones pequeñas y hasta 0.45 veces la separación en el límite de gran división (situando el alcance híbrido paralelo entre 51.2 µm y 73.2 µm para el recast de 33.1 µm, derivado en el Ensayo ES.07), mientras el testigo de colapso puro sobrevive por encima de 0.44 a 0.47 veces ella. Así que la propuesta de 2024 de "
              "superposiciones micrométricas de diamantes de 10⁻¹⁴ kg junto a una placa de apantallamiento, divisiones de 1.7 µm a 21 µm de distancia, "
              "necesita solo σ por encima de 13.6 µm, un suavizado que deja intacto el par de 2020: entre las geometrías mapeadas aquí es la única que la "
              "dinámica híbrida podría entrelazar sin contradecir los datos del inverso del cuadrado. Su separación de 21 µm queda por debajo del piso de "
              "26.5 µm que esta página calcula con la fórmula de caída libre; el esquema de 2024 atrapa y apantalla en su lugar, y la página toma su "
              "geometría tal como se publicó.",
              parent=LEE,
              kernel="parallel_hybrid_horizon_um"),
            T(" Time still separates the two there. That geometry is designed for an entangling rate of 0.01 per second, so the quantum channel reaches full "
              "entanglement in about 160 s; at that moment the hybrid dynamics at σ = 33 µm shows a negativity of 0.0062 (0.0078 at 30 µm), and its peak of "
              "0.059 comes after about 53 minutes (0.054 after half an hour at 30 µm). The 61 µm spacing needs 39 µm, above the recast limit, so it closes.",
              " El tiempo sigue separando a los dos allí. Esa geometría está diseñada para una tasa de entrelazamiento de 0.01 por segundo, así que el canal "
              "cuántico alcanza el entrelazamiento completo en unos 160 s; en ese momento la dinámica híbrida a σ = 33 µm muestra una negatividad de 0.0062 "
              "(0.0078 a 30 µm), y su máximo de 0.059 llega tras unos 53 minutos (0.054 tras media hora a 30 µm). La separación de 61 µm necesita 39 µm, "
              "por encima del límite recast, así que se cierra."),
        ),
        {"type": "proposals_table"},
        P(
            C("DERIVED", [TRILLO, SCHUT, RIJAVEC, BOSE, PERES, LEE],
              "Decoherence enters the same way for both models. With the local dephasing the instrument applies, the quantum channel at that geometry "
              "keeps some entanglement for decoherence rates below 0.0098 per second, the proposal's own criterion reproduced to a part in a million; the hybrid dynamics keeps "
              "some only below 0.00008 per second at σ = 33 µm, 0.0001 at 30 µm and 0.0002 at 20 µm, forty-five to a hundred and twenty-five times lower.",
              "La decoherencia entra del mismo modo en los dos modelos. Con el desfase local que aplica el instrumento, el canal cuántico en esa geometría "
              "conserva algo de entrelazamiento para tasas de decoherencia por debajo de 0.0098 por segundo, el propio criterio de la propuesta reproducido "
              "a una parte en un millón; la dinámica híbrida conserva algo solo por debajo de 0.00008 por segundo a σ = 33 µm, 0.0001 a 30 µm y 0.0002 a 20 µm, entre cuarenta y "
              "cinco y ciento veinticinco veces menos.",
              parent=LEE),
            T(" At a thousandth per second, ten times below the rate the proposal budgets for gas and black-body scattering, the hybrid dynamics shows no "
              "entanglement at any time in that geometry while the quantum channel still reaches 0.34. So within the one geometry the data leave it, the "
              "hybrid dynamics shows entanglement only at decoherence rates fifty to a hundred and thirty times below the proposal's own budget; the page "
              "computes the two thresholds and measures neither.",
              " A una milésima por segundo, diez veces por debajo de la tasa que la propuesta presupuesta para la dispersión por gas y por radiación de cuerpo "
              "negro, la dinámica híbrida no muestra entrelazamiento en ningún momento en esa geometría mientras el canal cuántico aún alcanza 0.34. Así que, "
              "dentro de la única geometría que los datos le dejan, la dinámica híbrida muestra entrelazamiento solo a tasas de decoherencia entre cincuenta y "
              "ciento treinta veces por debajo del propio presupuesto de la propuesta; la página calcula los dos umbrales y no mide ninguno."),
        ),
        P(
            C("DERIVED", [HORN, ROMERO, RIJAVEC, VDK],
              "The single rate this page's instrument applies has two standard physical sources. Residual gas first. For a sphere far larger than the "
              "gas's thermal wavelength, split far wider than that wavelength, each hard collision already resolves the split, so the rate no longer "
              "depends on it: it is proportional to the pressure and to the square of the radius, and inversely to the square root of the gas atom's mass "
              "times the temperature, so that at a fixed pressure a colder gas dephases faster.",
              "La única tasa que aplica el instrumento de esta página tiene dos fuentes físicas estándar. Primero el gas residual. Para una esfera mucho "
              "mayor que la longitud de onda térmica del gas, dividida mucho más que esa longitud de onda, cada colisión dura ya resuelve la división, así "
              "que la tasa deja de depender de ella: es proporcional a la presión y al cuadrado del radio, e inversamente proporcional a la raíz cuadrada "
              "de la masa del átomo de gas por la temperatura, de modo que a presión fija un gas más frío desfasa más rápido.",
              parent=HORN),
            T(" That is a rate per mass, with the terms in which both masses differ decaying twice as fast: the convention of the 2024 proposal, of the "
              "2021 decoherence analysis and of this page's instrument, so no factor of two separates them. The measured parent tested this theory on C₇₀ "
              "molecules, about ten orders of magnitude lighter and at room temperature; no decoherence measurement at micron scale or at a few kelvin is "
              "among this page's sources, so every number below is an extrapolation of the theory, not a measurement. Two saturated rates are carried. The "
              "rate at which helium atoms at 4 K strike a 10⁻¹⁴ kg diamond sphere is 6.4 × 10¹² per second for each pascal; it is the lowest defensible "
              "rate, so the ceiling it sets is the necessary one. The closed form the proposals cite is an interpolation that exceeds it by exactly 8π/3, "
              "about 8.4, and gives 5.4 × 10¹³; its ceilings are the proposals' own stricter working figures. At the 2017 proposal's 10⁻¹⁵ Pa and 0.15 K the "
              "cited form gives 2.8 s for helium, beside the 3.5 s fall that paper calls the same order; that reproduces the paper's own formula and "
              "tests no physics.",
              " Es una tasa por masa, y los términos en que las dos masas difieren decaen al doble: la convención de la propuesta de 2024, del análisis de "
              "decoherencia de 2021 y del instrumento de esta página, de modo que ningún factor de dos los separa. La fila medida madre probó esta teoría "
              "con moléculas de C₇₀, unos diez órdenes de magnitud más ligeras y a temperatura ambiente; entre las fuentes de esta página no hay ninguna "
              "medición de decoherencia a escala micrométrica ni a unos pocos kelvin, así que cada número de abajo es una extrapolación de la teoría, no una "
              "medición. Se llevan dos tasas saturadas. La tasa a la que átomos de helio a 4 K golpean una esfera de diamante de 10⁻¹⁴ kg es de 6.4 × 10¹² por "
              "segundo por cada pascal; es la tasa defendible más baja, así que el techo que fija es el necesario. La forma cerrada que citan las propuestas "
              "es una interpolación que la supera por exactamente 8π/3, cerca de 8.4, y da 5.4 × 10¹³; sus techos son las cifras de trabajo, más estrictas, "
              "de las propias propuestas. Con los 10⁻¹⁵ Pa y 0.15 K de la propuesta de 2017 la forma citada da 2.8 s para helio, junto a la caída de 3.5 s "
              "que ese artículo llama del mismo orden; eso reproduce la fórmula del propio artículo y no prueba física alguna."),
            C("MEASURED", [DANIA, MAGRINI],
              " Two measurements sit closer in scale. The damping of a silica nanoparticle levitated in a Paul trap follows the gas pressure in "
              "proportion from 10⁻⁴ down to 7 × 10⁻¹¹ mbar; and, in a separate experiment, the heating of a silica sphere of 71.5 nm radius by gas "
              "collisions has been measured in re-heating runs at 9 × 10⁻⁹ mbar.",
              " Dos mediciones quedan más cerca en escala. El amortiguamiento de una nanopartícula de sílice levitada en una trampa de Paul sigue "
              "a la presión del gas en proporción desde 10⁻⁴ hasta 7 × 10⁻¹¹ mbar; y, en un experimento distinto, se ha medido el calentamiento por "
              "colisiones de gas de una esfera de sílice de 71.5 nm de radio en corridas de recalentamiento a 9 × 10⁻⁹ mbar."),
            T(" The first experiment's own heating rates exceeded what gas alone predicts, so only its damping is cited. Both measure the momentum "
              "the gas hands over, in particles hundreds to thousands of times lighter than the spheres here; neither prepares a spatial "
              "superposition, and its loss to gas at any size above a large molecule is not among the measurements this page found.",
              " Las tasas de calentamiento del propio primer experimento superaron lo que predice el gas solo, así que solo se cita su "
              "amortiguamiento. Las dos miden el momento que entrega el gas, en partículas de cientos a miles de veces más ligeras que las esferas "
              "de aquí; ninguna prepara una superposición espacial, y su pérdida por el gas a cualquier tamaño por encima de una molécula grande no "
              "está entre las mediciones que esta página encontró."),
        ),
        P(
            C("DERIVED", [HACK, ROMERO, RIJAVEC],
              "Thermal photons work the other way round. At a few kelvin their wavelength is a fraction of a millimetre, far longer than any split here, so "
              "a single photon resolves little and the rate grows as the square of the split; for emission it also grows as the cube of the radius and the "
              "sixth power of the sphere's internal temperature, and for photons scattered from the surroundings as the sixth power of the radius and the "
              "ninth of their temperature.",
              "Los fotones térmicos funcionan al revés. A unos pocos kelvin su longitud de onda es una fracción de milímetro, mucho mayor que cualquier "
              "división de aquí, así que un solo fotón resuelve poco y la tasa crece como el cuadrado de la división; para la emisión crece además como el "
              "cubo del radio y la sexta potencia de la temperatura interna de la esfera, y para los fotones dispersados del entorno como la sexta potencia "
              "del radio y la novena de su temperatura.",
              parent=HACK),
            T(" The measured parent is again C₇₀, hot molecules whose interference faded as the theory of thermal emission predicts; a cold micron sphere "
              "of bulk diamond is an extrapolation of that theory. For the same sphere split by 1.7 µm, emission at 4 K dephases at 2 × 10⁻⁶ per second, on "
              "an assumed absorption: diamond's far-infrared loss is poorly known, the page takes the imaginary part of the dielectric constant that the "
              "2021 analysis takes, 10⁻⁴, and carries a decade either side, which with cold surroundings moves a temperature ceiling by a factor of 1.5. On "
              "the same forms the 2021 analysis's own geometry reaches its separability rate at 3.5 K, where the paper says 'lower than 4 K'; the kernel "
              "is stricter there by about a factor of two in rate. The kernel takes the internal and ambient temperatures as given; how a trapped sphere "
              "reaches and holds an internal temperature is not computed here.",
              " La fila medida madre es otra vez el C₇₀, moléculas calientes cuya interferencia se apagó como predice la teoría de la emisión térmica; una "
              "esfera micrométrica fría de diamante macizo es una extrapolación de esa teoría. Para la misma esfera dividida 1.7 µm, la emisión a 4 K desfasa "
              "a 2 × 10⁻⁶ por segundo, con una absorción supuesta: la pérdida del diamante en el infrarrojo lejano se conoce mal, la página toma la parte "
              "imaginaria de la constante dieléctrica que toma el análisis de 2021, 10⁻⁴, y lleva una década a cada lado, lo que con un entorno frío mueve un "
              "techo de temperatura por un factor de 1.5. Con las mismas formas, la geometría propia del análisis de 2021 alcanza su tasa de separabilidad a "
              "3.5 K, donde el artículo dice 'menor que 4 K'; el núcleo es ahí más estricto por cerca de un factor de dos en la tasa. El núcleo toma como "
              "dadas la temperatura interna y la del entorno; cómo una esfera atrapada alcanza y mantiene una temperatura interna no se calcula aquí."),
        ),
        {"type": "hardware_table"},
        P(
            C("DERIVED", [SCHUT, TRILLO, ROMERO, RIJAVEC, HORN, HACK],
              "Set against the two thresholds of the 2024 geometry, those rates translate into ceilings on two environmental parameters. For the quantum "
              "channel to keep any entanglement, helium at 4 K must stay below 1.5 × 10⁻¹⁵ Pa, about 28 atoms in a cubic centimetre, and the sphere's "
              "internal temperature below about 16 K with the surroundings at 1 K. For the hybrid dynamics at σ = 33 µm the pressure ceiling is "
              "1.2 × 10⁻¹⁷ Pa, about one atom in five cubic centimetres, and the internal-temperature ceiling 7.3 K. On the form the proposals cite the two "
              "pressure ceilings are 1.8 × 10⁻¹⁶ Pa and 1.5 × 10⁻¹⁸ Pa.",
              "Puestas frente a los dos umbrales de la geometría de 2024, esas tasas se traducen en techos sobre dos parámetros del entorno. Para que el "
              "canal cuántico conserve algo de entrelazamiento, el helio a 4 K debe quedar por debajo de 1.5 × 10⁻¹⁵ Pa, unos 28 átomos en un centímetro "
              "cúbico, y la temperatura interna de la esfera por debajo de unos 16 K con el entorno a 1 K. Para la dinámica híbrida a σ = 33 µm el techo de "
              "presión es 1.2 × 10⁻¹⁷ Pa, cerca de un átomo en cinco centímetros cúbicos, y el techo de temperatura interna 7.3 K. En la forma que citan las "
              "propuestas los dos techos de presión son 1.8 × 10⁻¹⁶ Pa y 1.5 × 10⁻¹⁸ Pa.",
              parent=HORN),
            T(" With cold surroundings the pressure ceiling scales with the threshold itself and the internal-temperature ceiling with its sixth root, so "
              "the 125-fold stricter threshold of the hybrid dynamics appears as a 125-fold lower pressure ceiling and a 2.2-fold lower temperature "
              "ceiling. With surroundings as warm as the sphere, scattered photons join in, the sixth-root rule no longer holds, and the two temperature "
              "ceilings are 12 K and 6.3 K. The 2024 proposal budgets about 0.01 per second 'for the ambient temperatures of ∼1 K' and states no pressure; "
              "that rate is helium at 8 × 10⁻¹⁶ Pa on the kinetic rate and 9 × 10⁻¹⁷ Pa on the cited form. Each ceiling lets one source use the whole "
              "threshold, with the full split held throughout; together the sources must share it, hydrogen would add to helium, with a collision rate 1.4 times higher at the same pressure, and dipole and Casimir "
              "couplings, gravity gradients, phonons and the trap are not counted. These are necessary conditions, not a budget, and the page pronounces on "
              "no experiment's feasibility.",
              " Con un entorno frío el techo de presión escala con el umbral mismo y el techo de temperatura interna con su raíz sexta, así que el umbral "
              "125 veces más estricto de la dinámica híbrida aparece como un techo de presión 125 veces menor y un techo de temperatura 2.2 veces menor. "
              "Con un entorno tan caliente como la esfera se suman los fotones dispersados, la regla de la raíz sexta deja de valer y los dos techos de "
              "temperatura son 12 K y 6.3 K. La propuesta de 2024 presupuesta cerca de 0.01 por segundo 'para temperaturas ambiente de ∼1 K' y no declara "
              "presión alguna; esa tasa es helio a 8 × 10⁻¹⁶ Pa en la tasa cinética y a 9 × 10⁻¹⁷ Pa en la forma citada. Cada techo deja que una sola fuente "
              "use todo el umbral, con la división completa mantenida todo el tiempo; juntas, las fuentes deben repartírselo, el hidrógeno se sumaría al "
              "helio, con una tasa de colisiones 1.4 veces mayor a la misma presión, y los acoplamientos dipolares y de Casimir, los gradientes de gravedad, los fonones y la trampa no se cuentan. Son condiciones "
              "necesarias, no un presupuesto, y la página no se pronuncia sobre la factibilidad de experimento alguno."),
            C("SINGLE RESULT", [SELLNER],
              " One published figure for a cryogenic vacuum can be set beside them: from how long antiprotons survived in a cryogenic Penning trap, its "
              "collaboration infers that the hydrogen and helium partial pressures there were below 1.2 × 10⁻¹⁶ Pa and 2.7 × 10⁻¹⁶ Pa at 68 % confidence.",
              " Junto a ellos puede ponerse una cifra publicada para un vacío criogénico: de cuánto tiempo sobrevivieron antiprotones en una trampa de "
              "Penning criogénica, su colaboración infiere que las presiones parciales de hidrógeno y de helio allí estaban por debajo de 1.2 × 10⁻¹⁶ Pa y "
              "2.7 × 10⁻¹⁶ Pa con 68 % de confianza."),
            T(" These are model-dependent upper limits for that trap at its own temperature, not measured pressures and not a statement about an "
              "interferometer's chamber. Read as helium at 4 K, that helium limit is about a fifth of the quantum channel's necessary ceiling and one and a "
              "half times its cited one; the hybrid dynamics' two ceilings lie about 20 and about 180 times below the limit.",
              " Son límites superiores dependientes de un modelo, para esa trampa a su propia temperatura, no presiones medidas ni un enunciado sobre la "
              "cámara de un interferómetro. Leído como helio a 4 K, ese límite de helio es cerca de una quinta parte del techo necesario del canal cuántico "
              "y una vez y media su techo citado; los dos techos de la dinámica híbrida quedan unas 20 y unas 180 veces por debajo del límite."),
        ),
        P(
            C("PROPOSED", [AZIZ, BOSE, CHEV, VDK, SCHUT],
              "The dispute's other classical route can be put on the same map. The 2025 Nature paper that argues classical gravity entangles quantum fields "
              "gives its entangling term in closed form: it grows as the sixth power of the object's mass and the fourth power of Newton's constant (its "
              "square root as the cube and the square), and its authors write that at 10⁻¹⁴ kg it is 'substantially smaller' than the quantum phase and "
              "becomes significant for masses 'approaching the Planck mass and beyond'.",
              "La otra ruta clásica de la disputa puede ponerse en el mismo mapa. El artículo de Nature de 2025 que sostiene que la gravedad clásica entrelaza "
              "campos cuánticos da su término de entrelazamiento en forma cerrada: crece como la sexta potencia de la masa del objeto y la cuarta potencia de la "
              "constante de Newton (su raíz cuadrada como el cubo y el cuadrado), y sus autores escriben que a 10⁻¹⁴ kg es 'sustancialmente menor' que la fase "
              "cuántica y se vuelve significativo para masas 'que se acercan a la masa de Planck y más allá'."),
            T(" Evaluated by this page on their formula for diamond spheres, the proposals' material, the ratio of that term to the quantum phase is 2 × 10⁻²⁹ "
              "at the 2017 geometry, 5 × 10⁻³⁰ at the 2020 refinement, 7 × 10⁻³⁴ at the screened 2020 geometry and 8 × 10⁻²⁹ at the 2024 side-by-side one; "
              "ytterbium, the paper's material, gives about ten thousand times more. For a Planck-mass ytterbium sphere ten radii apart, the paper's own "
              "setting, the term lies far above the 0.1 the paper calls significant. The formula is a leading-order one that assumes a small quantum phase and "
              "a nearest approach well inside the split, conditions these geometries meet only partly, so the ratios are order-of-magnitude readings, not a "
              "finding about any experiment; whether the mechanism is right is the dispute above.",
              " Evaluada por esta página con su fórmula para esferas de diamante, el material de las propuestas, la razón entre ese término y la fase cuántica "
              "es de 2 × 10⁻²⁹ en la geometría de 2017, 5 × 10⁻³⁰ en el refinamiento de 2020, 7 × 10⁻³⁴ en la geometría apantallada de 2020 y 8 × 10⁻²⁹ en la "
              "lado a lado de 2024; el iterbio, el material del artículo, da unas diez mil veces más. Para una esfera de iterbio de masa de Planck a diez radios "
              "de distancia, el escenario del propio artículo, el término queda muy por encima del 0.1 que el artículo llama significativo. La fórmula es de "
              "primer orden y supone una fase cuántica pequeña y una aproximación más cercana bien dentro de la división, condiciones que estas geometrías "
              "cumplen solo en parte, así que las razones son lecturas de orden de magnitud, no un hallazgo sobre experimento alguno; si el mecanismo es "
              "correcto es la disputa de arriba."),
        ),
        {"type": "h2", "id": "labs", "en": "III · How far the laboratories are", "es": "III · Qué tan lejos están los laboratorios", "short_en": "III · Labs", "short_es": "III · Laboratorios"},
        P(
            C("MEASURED", [WEST, FUCHS],
              "Gravity has been measured on the table with milligram-scale masses by two groups: in 2021 between two gold spheres of about 1 mm "
              "radius and 90 mg, on a torsion pendulum at 12.7 mHz over 350 hours, down to a surface distance of 400 µm; and in 2024 by a levitated "
              "0.4 mg magnetic particle at 26.7 Hz with a force noise of 0.5 fN/√Hz, sensing kilogram source masses about half a metre away.",
              "La gravedad se ha medido en la mesa con masas de escala de miligramos por dos grupos: en 2021 entre dos esferas de oro de alrededor "
              "de 1 mm de radio y 90 mg, en un péndulo de torsión a 12.7 mHz durante 350 horas, hasta una distancia entre superficies de 400 µm; y en "
              "2024 por una partícula magnética levitada de 0.4 mg a 26.7 Hz con un ruido de fuerza de 0.5 fN/√Hz, sintiendo masas fuente de kilogramos "
              "a alrededor de medio metro."),
            T(" Both are classical measurements of a classical pull, by different collaborations, which is what MEASURED requires. Neither mass was "
              "in two places; the proposal's masses are between seven and ten orders of magnitude lighter still.",
              " Ambas son mediciones clásicas de una atracción clásica, por colaboraciones distintas, que es lo que MEDIDO exige. Ninguna masa estuvo "
              "en dos lugares; las masas de la propuesta son todavía entre siete y diez órdenes de magnitud más ligeras."),
        ),
        P(
            C("SINGLE RESULT", [AGAF],
              "In 2026 a one-milligram torsional pendulum at 18 Hz was laser-cooled from room temperature to 240 µK, more than twenty times colder than "
              "earlier oscillators from micrograms to kilograms; the paper presents it as a platform for the quantum–gravity interface, not as a measurement of gravity.",
              "En 2026 un péndulo de torsión de un miligramo a 18 Hz se enfrió con láser desde temperatura ambiente hasta 240 µK, más de veinte veces "
              "más frío que osciladores previos de microgramos a kilogramos; el artículo lo presenta como plataforma para la interfaz cuántico-gravitatoria, "
              "no como medición de la gravedad."),
            T(" ", " "),
            C("SINGLE RESULT", [TROY],
              "The same year two librational modes of a levitated silica nanorotor were cooled to occupation numbers of 0.21 ± 0.03 and 0.54 ± 0.32 one at a "
              "time, and 1.02 ± 0.08 and 0.73 ± 0.22 together, with the rotor aligned to better than 20 µrad.",
              "El mismo año dos modos libracionales de un nanorrotor de sílice levitado se enfriaron a números de ocupación de 0.21 ± 0.03 y 0.54 ± 0.32 "
              "uno a la vez, y 1.02 ± 0.08 y 0.73 ± 0.22 juntos, con el rotor alineado a mejor que 20 µrad."),
            T(" Both rows are young and each is one laboratory's result, so each carries SINGLE RESULT; neither put a mass in two places, and the "
              "proposal's mass sits between them. The page lists them as distance covered, not as the experiment.",
              " Ambas filas son jóvenes y cada una es el resultado de un laboratorio, así que cada una lleva RESULTADO ÚNICO; ninguna puso una masa en "
              "dos lugares, y la masa de la propuesta queda entre ambas. La página las lista como distancia recorrida, no como el experimento."),
        ),
        P(
            C("PROPOSED", [TOBAR, BOSE],
              "A 2026 preprint proposes to replace the second mass by an array of quantum clocks and ask whether a levitated particle's gravity entangles "
              "with them, noting that the quantised active gravitational mass has not been tested in any prior experiment.",
              "Una prepublicación de 2026 propone sustituir la segunda masa por un arreglo de relojes cuánticos y preguntar si la gravedad de una "
              "partícula levitada se entrelaza con ellos, señalando que la masa gravitatoria activa cuantizada no se ha probado en ningún experimento previo."),
            T(" A preprint stays PROPOSED whatever it proposes. The page records it because it ties this question back to T.04: the second mass becomes a clock.",
              " Una prepublicación se queda en PROPUESTO proponga lo que proponga. La página la registra porque devuelve esta pregunta a T.04: la segunda masa se vuelve un reloj."),
        ),
        {"type": "spine"},
        {"type": "h2", "id": "settle", "en": "IV · What would count, and what this page does not say", "es": "IV · Qué contaría, y qué no dice esta página", "short_en": "IV · Settle?", "short_es": "IV · ¿Bastaría?"},
        P(
            C("OPEN", [MV, SCHN, TRILLO],
              "What a positive result would settle depends on assumptions the dispute is about: the 2017 sufficiency argument needs the field to be a "
              "mediator acting locally, the 2026 paper grants both and concludes that an observed entanglement would then have to come from something "
              "other than classical gravity, and the 2025 letter answers that a specific classical model entangles anyway, so that the experiment would "
              "test that model rather than the quantum nature of gravity.",
              "Qué zanjaría un resultado positivo depende de supuestos sobre los que versa la disputa: el argumento de suficiencia de 2017 necesita que "
              "el campo sea un mediador que actúa localmente, el artículo de 2026 concede ambos y concluye que un entrelazamiento observado tendría entonces "
              "que venir de algo distinto de la gravedad clásica, y la carta de 2025 responde que un modelo clásico específico entrelaza de todos modos, "
              "de modo que el experimento pondría a prueba ese modelo más que la naturaleza cuántica de la gravedad."),
            T(" The page does not say gravity is quantum, or that it is not; it does not say the experiment will run, or what it will show. It says "
              "which published statement each channel rests on, and that no channel has a measurement behind it.",
              " La página no dice que la gravedad sea cuántica, ni que no lo sea; no dice que el experimento se correrá, ni qué mostrará. Dice en qué "
              "afirmación publicada descansa cada canal, y que ningún canal tiene una medición detrás."),
        ),
        {"type": "h3", "id": "order", "en": "Easier tests that could come first", "es": "Pruebas más fáciles que podrían venir antes"},
        P(
            C("PROPOSED", [BRACCINI],
              "A November 2026 preprint argues that, for classical gravity that acts continuously and keeps no memory, two identical bodies, each "
              "split in two along the line between them, cannot become entangled if a flat screen fits between them in every branch, unless the mass "
              "that gravity responds to is smeared over a distance comparable to their separation.",
              "Una prepublicación de noviembre de 2026 sostiene que, para una gravedad clásica que actúa de forma continua y no guarda memoria, dos "
              "cuerpos idénticos, cada uno dividido en dos a lo largo de la línea que los une, no pueden entrelazarse si cabe una pantalla plana entre "
              "ellos en cada rama, salvo que la masa a la que responde la gravedad esté suavizada sobre una distancia comparable a su separación."),
            T(" The model of the 2025 letter is smeared in that way and, on the preprint's account, that is how it entangles in the map above. ",
              " El modelo de la carta de 2025 está suavizado de esa manera y, según la prepublicación, por eso entrelaza en el mapa de arriba. "),
            C("PROPOSED", [BRACCINI],
              "The smearing would show in a force measurement made at that same separation: for spheres split along the line between them, and for any smearing that is the same in "
              "every direction, the preprint puts the force at 16 % of Newton's or less wherever such a model can entangle.",
              "El suavizado se notaría en una medición de fuerza hecha a esa misma separación: para esferas divididas a lo largo de la línea que las une, y para cualquier "
              "suavizado igual en todas las direcciones, la prepublicación pone la fuerza en 16 % de la de Newton o menos dondequiera que un modelo así pueda entrelazar."),
            T(" ", " "),
            C("PROPOSED", [TRILLO, TILLOY],
              "For the one smeared model this page computes, the force at its entangling edge, 0.8508σ, is 5.2 % of Newton's.",
              "Para el único modelo suavizado que calcula esta página, la fuerza en su borde de entrelazamiento, 0.8508σ, es 5.2 % de la de Newton."),
            T(" The 16 % bound is not shown for bodies split side by side, the layout of the 2024 proposal above.",
              " La cota del 16 % no está mostrada para cuerpos divididos lado a lado, la disposición de la propuesta de 2024 de arriba."),
        ),
        P(
            C("PROPOSED", [FABIANO, BRACCINI, KTM],
              "The second test listens for noise, and builds on the same trade-off as the minimum decoherence of the 2014 channel. A 2026 preprint finds that if gravity is not "
              "quantized, keeps no memory, looks the same to observers in steady motion, follows Newton's law on average and entangles nothing, it must shake matter by a "
              "minimum amount: roughly 10⁻¹⁸ m/s² per root hertz for two masses 1 mm apart, about a thousand times below the level LISA Pathfinder reached. The November "
              "preprint, which allows for smearing, works out the floor for LISA Pathfinder's own test masses: about five orders of magnitude below what that mission reached, "
              "once existing force tests cap the smearing length at 1.7 mm.",
              "La segunda prueba escucha el ruido, y parte del mismo compromiso que la decoherencia mínima del canal de 2014. Una prepublicación de 2026 encuentra que si la "
              "gravedad no está cuantizada, no guarda memoria, se ve igual para observadores en movimiento uniforme, sigue la ley de Newton en promedio y no entrelaza nada, "
              "tiene que sacudir la materia en una cantidad mínima: alrededor de 10⁻¹⁸ m/s² por raíz de hertz para dos masas a 1 mm, unas mil veces por debajo del nivel que "
              "alcanzó LISA Pathfinder. La prepublicación de noviembre, que admite el suavizado, calcula el piso para las propias masas de prueba de LISA Pathfinder: unos cinco "
              "órdenes de magnitud por debajo de lo que alcanzó esa misión, una vez que las pruebas de fuerza existentes limitan la longitud de suavizado a 1.7 mm."),
            T(" On the preprint's argument, noise measured below that floor would leave no room for these models, before anyone saw entanglement; how low the floor sits "
              "depends on how much smearing the force tests still allow.",
              " Según el argumento de la prepublicación, un ruido medido por debajo de ese piso ya no dejaría lugar a estos modelos, antes de que nadie viera entrelazamiento; "
              "qué tan bajo queda el piso depende de cuánto suavizado permiten todavía las pruebas de fuerza."),
        ),
        {"type": "quiet_ladder"},
        P(T("The two papers this part rests on are preprints, not peer reviewed. The November result leaves out theories with memory, theories that act in jumps, "
            "entropic gravity and the Schrödinger–Newton equation, which earlier work finds does not entangle; its authors expect it to extend to the first two but have "
            "not shown it. They also state that AI models were used in numerical evaluations, in checking the proofs, in some steps towards the force and phase bounds, "
            "and in editing, and that the ideas and proofs are their own. The 16 % above is that force bound.",
            "Los dos artículos en que se apoya esta parte son prepublicaciones, sin revisión por pares. El resultado de noviembre deja fuera las teorías con memoria, las que "
            "actúan a saltos, la gravedad entrópica y la ecuación de Schrödinger–Newton, que según trabajos anteriores no entrelaza; sus autores esperan que se extienda a las "
            "dos primeras, pero no lo han demostrado. También declaran que usaron modelos de IA en evaluaciones numéricas, en la revisión de las demostraciones, en algunos "
            "pasos hacia las cotas de fuerza y de fase y en la edición, y que las ideas y las demostraciones son suyas. El 16 % de arriba es esa cota de fuerza.")),
        {"type": "bridge",
         "kicker_en": "In Plain Words · Does this unite relativity and quantum theory?",
         "kicker_es": "En Palabras Sencillas · ¿Esto une la relatividad y la teoría cuántica?",
         "paras": [
             P(T("No, but it would test one place where they meet. General relativity describes gravity as the shape of spacetime. Quantum theory lets matter be in "
                 "two places at once. No experiment has yet shown what gravity does when the thing that causes it is in two places. The two-mass experiment asks one narrow part of "
                 "that: can gravity link two objects in the way quantum theory calls entanglement? It uses only slow, weak, Newtonian gravity, so nothing in it "
                 "tests Einstein's equations.",
                 "No, pero pondría a prueba un lugar donde se encuentran. La relatividad general describe la gravedad como la forma del espacio-tiempo. La teoría "
                 "cuántica permite que la materia esté en dos lugares a la vez. Ningún experimento ha mostrado todavía qué hace la gravedad cuando aquello que la causa está en dos lugares. "
                 "El experimento de dos masas pregunta una parte pequeña de eso: ¿puede la gravedad enlazar dos objetos de la manera que la teoría cuántica llama entrelazamiento? "
                 "Usa solo gravedad newtoniana, lenta y débil, así que nada en él pone a prueba las ecuaciones de Einstein.")),
             P(T("If the answer is yes, and Newton's law also holds at the same distance, the November preprint argues that a large class of theories in which "
                 "spacetime stays classical would no longer fit. That would still not join the two theories. It would not say which theory of quantum gravity is right, "
                 "would not show a graviton, and would not reach the Planck scale, where the two are expected to clash. A clear no, where quantum gravity "
                 "predicts a yes, would matter just as much.",
                 "Si la respuesta es sí, y la ley de Newton también se cumple a la misma distancia, la prepublicación de noviembre sostiene que ya no encajaría una "
                 "clase amplia de teorías en las que el espacio-tiempo sigue siendo clásico. Eso todavía no uniría las dos teorías. No diría cuál teoría de "
                 "gravedad cuántica es la correcta, no mostraría un gravitón y no llegaría a la escala de Planck, donde se espera que las dos choquen. Un no claro, "
                 "donde la gravedad cuántica predice un sí, importaría lo mismo.")),
         ]},
        {"type": "change_box",
         "items": [
             ("A performed experiment that witnessed entanglement would move the quantum channel's row from PROPOSED to SINGLE RESULT, then MEASURED after a second collaboration; the page label would stay OPEN until the dispute over what it settles is resolved in the peer-reviewed record.",
              "Un experimento realizado que atestiguara entrelazamiento movería la fila del canal cuántico de PROPUESTO a RESULTADO ÚNICO, y luego a MEDIDO tras una segunda colaboración; la etiqueta de página seguiría ABIERTO hasta que la disputa sobre qué zanja se resuelva en el registro revisado por pares."),
             ("A performed experiment that found no entanglement where the quantum channel predicts it would be reported as a BOUND on the mediator, and the page rewritten around it.",
              "Un experimento realizado que no encontrara entrelazamiento donde el canal cuántico lo predice se reportaría como una COTA sobre el mediador, y la página se reescribiría alrededor de ella."),
             ("A sub-millimetre test of Newton's law analysed by its own collaboration for the smeared potential erf(r/2σ)/r would turn the σ question from OPEN into a BOUND on the model, in either direction; the page's one-mode estimate is not that analysis.",
              "Una prueba submilimétrica de la ley de Newton analizada por su propia colaboración para el potencial suavizado erf(r/2σ)/r convertiría la pregunta sobre σ de ABIERTO en una COTA sobre el modelo, en cualquier dirección; la estimación de un modo de la página no es ese análisis."),
             ("Until November 2026 this page estimated the smearing the inverse-square tests leave room for at 44 µm, by matching the gravitational-strength edge at one separation; the recast of the published 95 % limits onto the smeared pull superseded it at 33 µm, and a refit of the data by the experiment's authors would settle it as a BOUND in either direction.",
              "Hasta noviembre de 2026 esta página estimó en 44 µm el suavizado para el que dejan sitio las pruebas del inverso del cuadrado, igualando el borde de intensidad gravitatoria a una sola separación; el recast de los límites publicados al 95 % sobre la atracción suavizada lo sustituyó en 33 µm, y un reajuste de los datos por los autores del experimento lo zanjaría como COTA en cualquier dirección."),
             ("Peer review of the November 2026 preprint would strengthen the order of tests above, and an error found in its argument would remove it.",
              "La revisión por pares de la prepublicación de noviembre de 2026 reforzaría el orden de pruebas de arriba, y un error hallado en su argumento lo quitaría."),
             ("Peer-reviewed resolution of the 2025 dispute in either direction would collapse the hatched band onto one of its edges and relabel the third channel.",
              "Una resolución revisada por pares de la disputa de 2025 en cualquier dirección colapsaría la banda rayada sobre uno de sus bordes y reetiquetaría el tercer canal."),
         ]},
        {"type": "ledger_table"},
    ],
    "stages": [
        ("Stage 1 · Four separations, four phases", "Etapa 1 · Cuatro separaciones, cuatro fases",
         "Mass A at ∓Δx/2, mass B at d ∓ Δx/2: d_LL = d_RR = d, d_LR = d + Δx, d_RL = d − Δx. Each branch accumulates φ = G m² t/(ħ d). For the 2017 geometry: 0.352, 0.226, 0.791 and 0.352 rad.",
         "Masa A en ∓Δx/2, masa B en d ∓ Δx/2: d_LL = d_RR = d, d_LR = d + Δx, d_RL = d − Δx. Cada rama acumula φ = G m² t/(ħ d). Para la geometría de 2017: 0.352, 0.226, 0.791 y 0.352 rad."),
        ("Stage 2 · The entanglement phase", "Etapa 2 · La fase de entrelazamiento",
         "Δφ = φ_LR + φ_RL − φ_LL − φ_RR = 0.314 rad. The state ½ Σ e^{iφ_ij}|ij⟩ factorises exactly when Δφ ≡ 0 (mod 2π); concurrence 2|ad − bc| = |sin(Δφ/2)| = 0.156; it reaches 1 at Δφ = π, t = 25.0 s.",
         "Δφ = φ_LR + φ_RL − φ_LL − φ_RR = 0.314 rad. El estado ½ Σ e^{iφ_ij}|ij⟩ se factoriza exactamente cuando Δφ ≡ 0 (mod 2π); concurrencia 2|ad − bc| = |sin(Δφ/2)| = 0.156; llega a 1 en Δφ = π, t = 25.0 s."),
        ("Stage 3 · Negativity under dephasing", "Etapa 3 · Negatividad bajo desfase",
         "Local dephasing multiplies off-diagonal terms by e^{−γt} per mass. The partial transpose is Hermitian; its eigenvalues come from the real 8×8 embedding and the track's Jacobi solver. N = C/2 = 0.078 at γ = 0; N = 0 at γt = 0.156.",
         "El desfase local multiplica los términos fuera de la diagonal por e^{−γt} por masa. La transpuesta parcial es hermitiana; sus valores propios salen de la inmersión real 8×8 y del solucionador de Jacobi de la serie. N = C/2 = 0.078 en γ = 0; N = 0 en γt = 0.156."),
        ("Stage 4 · The classical channel and the defect", "Etapa 4 · El canal clásico y el defecto",
         "Mean field: φ_ij = ½(α_i + β_j) with α_i the average of A's phases on branch i and β_j likewise for B. Δφ = 0 to 1e-12 over 27 geometries. The planted defect hands the LOCC channel the quantum phases: concurrence 0.156 where zero is required, and the verifier fails, as it must. A second kernel computes the band's edges: the Diósi–Penrose master equation ⟨x|ρ(t)|y⟩ = exp[(G/2ħ) g(x,y) t]⟨x|ρ(0)|y⟩ with the smeared kernel f̃(z) = erf(z/2σ)/z (critical separation 0.8508σ, its own planted defect drops the decoherence), and the classical-channel rate KΔx²/2ħ against this page's threshold.",
         "Campo medio: φ_ij = ½(α_i + β_j) con α_i el promedio de las fases de A en la rama i y β_j lo mismo para B. Δφ = 0 a 1e-12 sobre 27 geometrías. El defecto plantado le da al canal LOCC las fases cuánticas: concurrencia 0.156 donde se exige cero, y el verificador falla, como debe. Un segundo núcleo calcula los bordes de la banda: la ecuación maestra de Diósi–Penrose ⟨x|ρ(t)|y⟩ = exp[(G/2ħ) g(x,y) t]⟨x|ρ(0)|y⟩ con el núcleo suavizado f̃(z) = erf(z/2σ)/z (separación crítica 0.8508σ, su propio defecto plantado quita la decoherencia), y la tasa del canal clásico KΔx²/2ħ frente al umbral de esta página."),
    ],
    "sidenotes": [
        ("SIDENOTE T.05-A · WHY THE PAGE LABEL IS OPEN", "NOTA T.05-A · POR QUÉ LA ETIQUETA DE PÁGINA ES ABIERTO",
         "Two reasons, and the second would hold even if the first fell. No gravitationally induced entanglement has been measured. And the peer-reviewed record of 2025 and 2026 disagrees about what measuring it would settle. A page cannot carry a label higher than its weakest load-bearing claim, and the load-bearing claim here is the dispute.",
         "Dos razones, y la segunda se sostendría aunque cayera la primera. No se ha medido ningún entrelazamiento inducido por gravedad. Y el registro revisado por pares de 2025 y 2026 no concuerda en qué zanjaría medirlo. Una página no puede llevar una etiqueta más alta que su afirmación portante más débil, y la afirmación portante aquí es la disputa."),
        ("SIDENOTE T.05-B · WEAK IS NOT ZERO", "NOTA T.05-B · DÉBIL NO ES CERO",
         "The gravitational coupling is some forty-three orders of magnitude below the electromagnetic one, as the 2017 sufficiency paper notes, yet the phase after 2.5 s is a third of a radian. The experiment's problem is isolation: 10⁻¹⁵ Pa and 0.15 K, with no stray field, for seconds. That is why the page lists cooling records as distance covered.",
         "El acoplamiento gravitatorio está unos cuarenta y tres órdenes de magnitud por debajo del electromagnético, como señala el artículo de suficiencia de 2017, y aun así la fase tras 2.5 s es un tercio de radián. El problema del experimento es el aislamiento: 10⁻¹⁵ Pa y 0.15 K, sin campo parásito, durante segundos. Por eso la página lista los récords de enfriamiento como distancia recorrida."),
    ],
    "sources": [
        ("Murata, J., Fujiie, T., & Suzuki, S. (2026). Short-range tests of the gravitational inverse-square law. arXiv:2605.18212.", "10.48550/arXiv.2605.18212"),
        ("Rijavec, S., Carlesso, M., Bassi, A., Vedral, V., & Marletto, C. (2021). Decoherence effects in non-classicality tests of gravity. New Journal of Physics, 23, 043040.", "10.1088/1367-2630/abf3eb"),
        ("Feng, T., Vedral, V., & Marletto, C. (2026). Collapse-based models for gravity do not violate the entanglement-based witness of nonclassicality. Physical Review D, 113, 104055.", "10.1103/83rl-nygv"),
        ("Chevalier, H., Paige, A. J., & Kim, M. S. (2020). Witnessing the nonclassical nature of gravity in the presence of unknown interactions. Physical Review A, 102(2), 022428.", "10.1103/PhysRevA.102.022428"),
        ("Schut, M., Geraci, A., Bose, S., & Mazumdar, A. (2024). Micrometer-size spatial superpositions for the QGEM protocol via screening and trapping. Physical Review Research, 6(1), 013199.", "10.1103/PhysRevResearch.6.013199"),
        ("Bose, S., Mazumdar, A., Morley, G. W., Ulbricht, H., Toroš, M., Paternostro, M., Geraci, A. A., Barker, P. F., Kim, M. S., & Milburn, G. (2017). Spin entanglement witness for quantum gravity. Physical Review Letters, 119(24), 240401.", "10.1103/PhysRevLett.119.240401"),
        ("Marletto, C., & Vedral, V. (2017). Gravitationally induced entanglement between two massive particles is sufficient evidence of quantum effects in gravity. Physical Review Letters, 119(24), 240402.", "10.1103/PhysRevLett.119.240402"),
        ("Westphal, T., Hepach, H., Pfaff, J., & Aspelmeyer, M. (2021). Measurement of gravitational coupling between millimetre-sized masses. Nature, 591, 225–228.", "10.1038/s41586-021-03250-7"),
        ("Fuchs, T. M., Uitenbroek, D. G., Plugge, J., van Halteren, N., van Soest, J.-P., Vinante, A., Ulbricht, H., & Oosterkamp, T. H. (2024). Measuring gravity with milligram levitated masses. Science Advances, 10(8), eadk2949.", "10.1126/sciadv.adk2949"),
        ("Agafonova, S., Rossello, P., Mekonnen, M., & Hosten, O. (2026). One-milligram torsional pendulum toward experiments at the quantum-gravity interface. Communications Physics, 9, 80.", "10.1038/s42005-026-02514-w"),
        ("Troyer, S., Fechtel, F., Hummer, L., Rudolph, H., Stickler, B. A., Delić, U., & Arndt, M. (2026). Quantum ground-state cooling of two librational modes of a nanorotor. Nature Physics, 22, 584–590.", "10.1038/s41567-026-03219-1"),
        ("Kafri, D., Taylor, J. M., & Milburn, G. J. (2014). A classical channel model for gravitational decoherence. New Journal of Physics, 16, 065020.", "10.1088/1367-2630/16/6/065020"),
        ("Peres, A. (1996). Separability criterion for density matrices. Physical Review Letters, 77(8), 1413–1415.", "10.1103/PhysRevLett.77.1413"),
        ("Wootters, W. K. (1998). Entanglement of formation of an arbitrary state of two qubits. Physical Review Letters, 80(10), 2245–2248.", "10.1103/PhysRevLett.80.2245"),
        ("Aziz, J., & Howl, R. (2025). Classical theories of gravity produce entanglement. Nature, 646, 813–817.", "10.1038/s41586-025-09595-7"),
        ("Trillo, D., & Navascués, M. (2025). Diósi-Penrose model of classical gravity predicts gravitationally induced entanglement. Physical Review D, 111, L121101.", "10.1103/PhysRevD.111.L121101"),
        ("Schneider, M. D., Huggett, N., & Linnemann, N. (2026). A demonstration that classical gravity does not produce entanglement. Classical and Quantum Gravity, 43(17), 177001.", "10.1088/1361-6382/ae6f62"),
        ("Marletto, C., & Vedral, V. (2025). Classical gravity cannot mediate entanglement by local means. arXiv:2510.19969 (preprint).", "10.48550/arXiv.2510.19969"),
        ("Diósi, L. (2025). No, classical gravity does not entangle quantized matter fields. arXiv:2511.00852 (preprint).", "10.48550/arXiv.2511.00852"),
        ("Tobar, G., Aspelmeyer, M., & Zych, M. (2026). Testing gravitationally-induced-entanglement with massive particles and quantum clocks. arXiv:2611.08313 (preprint).", "10.48550/arXiv.2611.08313"),
        ("Braccini, L., Panella, E., Serafini, A., Bose, S., & Oppenheim, J. (2026). Millimetre-scale experiments can test the quantum nature of spacetime. arXiv:2611.38148 (preprint).", "10.48550/arXiv.2611.38148"),
        ("Fabiano, G., Fujita, T., Matsumura, A., & Carney, D. (2026). Minimal noise in non-quantized gravity. arXiv:2603.26075 (preprint).", "10.48550/arXiv.2603.26075"),
        ("Tilloy, A., & Diósi, L. (2016). Sourcing semiclassical gravity from spontaneously localized quantum matter. Physical Review D, 93, 024026.", "10.1103/PhysRevD.93.024026"),
        ("van de Kamp, T. W., Marshman, R. J., Bose, S., & Mazumdar, A. (2020). Quantum gravity witness via entanglement of masses: Casimir screening. Physical Review A, 102, 062807.", "10.1103/PhysRevA.102.062807"),
        ("Lee, J. G., Adelberger, E. G., Cook, T. S., Fleischer, S. M., & Heckel, B. R. (2020). New test of the gravitational 1/r² law at separations down to 52 µm. Physical Review Letters, 124, 101101.", "10.1103/PhysRevLett.124.101101"),
        ("Lee, J. G., Adelberger, E. G., Fleming, D., Heckel, B. R., & Shaw, E. A. (2021). The Fourier–Bessel expansion: application to experimental probes of gravity and feeble short-range interactions. Classical and Quantum Gravity, 38, 085020.", "10.1088/1361-6382/abebf2"),
        ("Tan, W.-H., et al. (2020). Improvement for testing the gravitational inverse-square law at the submillimeter range. Physical Review Letters, 124, 051301.", "10.1103/PhysRevLett.124.051301"),
        ("Diósi, L. (1987). A universal master equation for the gravitational violation of quantum mechanics. Physics Letters A, 120(8), 377–381.", "10.1016/0375-9601(87)90681-5"),
        ("Penrose, R. (1996). On gravity's role in quantum state reduction. General Relativity and Gravitation, 28(5), 581–600.", "10.1007/BF02105068"),
        ("Donadi, S., Piscicchia, K., Curceanu, C., Diósi, L., Laubenstein, M., & Bassi, A. (2021). Underground test of gravity-related wave function collapse. Nature Physics, 17, 74–78.", "10.1038/s41567-020-1008-4"),
        ("Hornberger, K., Uttenthaler, S., Brezger, B., Hackermüller, L., Arndt, M., & Zeilinger, A. (2003). Collisional decoherence observed in matter wave interferometry. Physical Review Letters, 90(16), 160401.", "10.1103/PhysRevLett.90.160401"),
        ("Hackermüller, L., Hornberger, K., Brezger, B., Zeilinger, A., & Arndt, M. (2004). Decoherence of matter waves by thermal emission of radiation. Nature, 427, 711–714.", "10.1038/nature02276"),
        ("Romero-Isart, O. (2011). Quantum superposition of massive objects and collapse models. Physical Review A, 84(5), 052121.", "10.1103/PhysRevA.84.052121"),
        ("Sellner, S., et al. (BASE Collaboration) (2017). Improved limit on the directly measured antiproton lifetime. New Journal of Physics, 19, 083023.", "10.1088/1367-2630/aa7e73"),
        ("Dania, L., Bykov, D. S., Goschin, M., Teller, M., Kassid, A., & Northup, T. E. (2024). Ultrahigh quality factor of a levitated nanomechanical oscillator. Physical Review Letters, 132(13), 133602.", "10.1103/PhysRevLett.132.133602"),
        ("Magrini, L., Rosenzweig, P., Bach, C., Deutschmann-Olek, A., Hofer, S. G., Hong, S., Kiesel, N., Kugi, A., & Aspelmeyer, M. (2021). Real-time optimal quantum control of mechanical motion at room temperature. Nature, 595, 373–377.", "10.1038/s41586-021-03602-3"),
    ],
}
