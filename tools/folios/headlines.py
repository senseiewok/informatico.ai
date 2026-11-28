#!/usr/bin/env python3
"""Plain headlines for the 72 essays a first-time reader meets on a card (magazine pass, phase 3, 2026-11-28).

One entry per essay: 58 pillar essays (E, A, P, M), 6 open-problem essays (B) and 8 toolbox guides (X). The
classics, the Time & Gravity steps and the cross-scale essays keep their own titles and have no entry here.

Each entry holds four strings:

  headline_en   what a card, the cover and the Contents list show first, in English (at most 48 characters)
  headline_es   the same for es-MX, written on its own from the Spanish essay text (at most 56 characters)
  support_en    a sentence or clause copied word for word from the English essay page: its plain-words box,
                its subtitle, or its technical title. It has to carry the headline, key word included.
  support_es    the same from the Spanish page. The two boxes are not translations of each other, so the two
                supports are chosen independently.

The technical title (FOLIO['title'], the page <h1>) and the SEO title (seo_copy.py: <title>, og:title, JSON-LD,
llms.txt) are not changed by anything in this file. tests/test_headlines.py checks the lengths, the word list a
headline may not use, that each support is found word for word on the built page, and that every surface shows
the headline. Whether a support really carries its headline is a reading judgment: a person reviews it.

es-MX: draft, pending maintainer review (Mexican Spanish).
"""
from __future__ import annotations

EN_MAX = 48
ES_MAX = 56
SUPPORT_MIN = 40

HEADLINES: dict[str, dict[str, str]] = {
    # ------------------------------------------------------------------ Engineering & construction
    "e01": {
        "headline_en": "How water seeps through a sponge or a brick",
        "headline_es": "El límite donde el agua queda atrapada",
        "support_en": "Think of how water seeps through a kitchen sponge, a sandy garden bed, or an antique limestone brick after heavy rain.",
        "support_es": "No obstante, cuando el espacio vacío disminuye y cruza un límite crítico, los caminos continuos se rompen por completo y el agua queda atrapada en rincones aislados.",
    },
    "e02": {
        "headline_en": "Why pumped concrete can lock into a solid plug",
        "headline_es": "Por qué puede bloquearse el concreto al bombearlo",
        "support_en": "But if the pump pressure drops too low, or if the mix becomes too stiff during a pause, the concrete can lock into a solid plug.",
        "support_es": "Cómo la reología de esfuerzo de fluencia de Bingham y de Herschel y Bulkley describe las caídas de presión en tuberías, los núcleos de flujo tapón y el riesgo de bloqueo al bombear concreto.",
    },
    "e03": {
        "headline_en": "The spiral maze that absorbs deep sound",
        "headline_es": "Paneles delgados que absorben el sonido grave",
        "support_en": "But by folding long, narrow passages into spiral mazes inside a compact wall panel, researchers have shown that deep sound can be absorbed in much thinner structures.",
        "support_es": "Al enrollar canales largos y delgados en paneles compactos, los investigadores han mostrado que el sonido grave puede absorberse en estructuras mucho más delgadas.",
    },
    "e04": {
        "headline_en": "How stale air warms the fresh air coming in",
        "headline_es": "El aire que sale le deja su calor al que entra",
        "support_en": "Stale, warm indoor air leaving the building warms and humidifies fresh, chilly outdoor air entering the rooms through thin membrane sheets.",
        "support_es": "El aire viciado que sale transfiere su calor y humedad al aire fresco que entra del exterior, sin que las corrientes se mezclen en ningún momento.",
    },
    "e05": {
        "headline_en": "Why the ground keeps sinking for years",
        "headline_es": "Por qué la arcilla saturada se asienta poco a poco",
        "support_en": "Over months or years, water seeps out and solid grains press closer together, lowering the ground surface.",
        "support_es": "Bajo una sobrecarga sobre arcilla saturada, el agua casi incompresible recibe primero el peso porque los poros frenan su salida; conforme drena, los granos se reacomodan y producen asentamiento.",
    },
    "e06": {
        "headline_en": "Giving a building something like bent knees",
        "headline_es": "Aisladores que dan al edificio algo parecido a rodillas",
        "support_en": "Base isolation gives a building something like bent knees: it sits on rubber-and-lead bearings that are stiff under its weight and soft sideways, so the ground can move more beneath it while the floors above move less.",
        "support_es": "Los aisladores dan al edificio algo parecido a esas rodillas: son rígidos bajo su peso y flexibles en dirección horizontal, así que el suelo puede moverse más abajo mientras los pisos de arriba se mueven menos.",
    },
    "e07": {
        "headline_en": "Why do bridges twist in the wind?",
        "headline_es": "¿Por qué las ráfagas tuercen el tablero de un puente?",
        "support_en": "Swirling air starts pushing in rhythm with the natural twist of the deck, adding energy on every cycle.",
        "support_es": "Las ráfagas cotidianas tuercen el tablero y el amortiguamiento del acero suele apagarlas.",
    },
    "e08": {
        "headline_en": "Digging a subway is like draining an hourglass",
        "headline_es": "Un túnel de metro se parece a un reloj de arena",
        "support_en": "digging a subway tunnel under a busy city works like drawing sand from an hourglass base.",
        "support_es": "excavar un túnel de metro bajo una ciudad activa se parece a sacar arena de la base de un reloj de arena.",
    },
    "e09": {
        "headline_en": "Can dormant bacteria make concrete self-healing?",
        "headline_es": "¿Pueden unas esporas sellar las fisuras del concreto?",
        "support_en": "Self-healing concrete adds dormant mineral-forming bacteria and a calcium lactate nutrient to the mix",
        "support_es": "cómo esporas de Bacillus (Jonkers et al. 2010) y aditivos cristalinos (Van Tittelboom & De Belie 2013) pueden sellar microfisuras",
    },
    "e10": {
        "headline_en": "A glue gun the size of a construction crane",
        "headline_es": "Imprimir con mortero, capa por capa y sin cimbra",
        "support_en": "three-dimensional concrete printing is like using an industrial hot glue gun the size of a construction crane.",
        "support_es": "La impresión robótica elimina la cimbra por completo depositando cordones de mortero capa por capa.",
    },
    "e11": {
        "headline_en": "Why flat concrete floors are so heavy",
        "headline_es": "Por qué pesan tanto las losas macizas",
        "support_en": "flat concrete floor slabs are heavy because simple plywood molds pour concrete everywhere, even where stress stays low.",
        "support_es": "las losas macizas pesan porque una cimbra plana vacía concreto incluso donde el esfuerzo es bajo.",
    },
    "e12": {
        "headline_en": "Teaching batteries to act like spinning machines",
        "headline_es": "La red eléctrica es una bicicleta tándem gigante",
        "support_en": "To keep the lights on, electrical engineers program battery inverters to behave like spinning machines and to fall into step with each other, creating synthetic momentum out of digital control.",
        "support_es": "una red eléctrica continental es como una bicicleta tándem gigante pedaleada por millones de generadores al mismo tiempo.",
    },
    "e13": {
        "headline_en": "When does pressure let a brittle fault slip?",
        "headline_es": "¿Cuándo puede ceder la fricción de una falla frágil?",
        "support_en": "If the pressure reaches a nearby brittle fault that is already close to its breaking point, the drop in clamping force can let the fault slip and produce an earthquake.",
        "support_es": "si la presión alcanza una falla frágil ya cercana a su límite, la fricción puede ceder y disparar microsismos.",
    },
    "e14": {
        "headline_en": "Why damp soil can hold a steep hillside",
        "headline_es": "El tirón capilar que sostiene una ladera empinada",
        "support_en": "As long as the soil stays damp but not saturated, those capillary bridges supply extra clamping force—called suction stress—that can hold a hillside steeper than loose sand or silt could otherwise stand.",
        "support_es": "Ese tirón capilar aporta resistencia adicional que puede sostener una ladera más empinada que su ángulo de fricción drenado.",
    },
    "e15": {
        "headline_en": "Why a big girder splits at lower stress",
        "headline_es": "El colchón que el concreto guarda ante una grieta",
        "support_en": "As a result, a two-meter girder splits at a lower average stress than a small beam from the same batch, even with matching notch proportions.",
        "support_es": "el concreto guarda un colchón de resistencia justo delante de la punta de una grieta.",
    },
    "e16": {
        "headline_en": "What a bridge pier does to the river around it",
        "headline_es": "La herradura de agua que arrastra la arena del lecho",
        "support_en": "a bridge pier standing in a river forces oncoming water to brake against its front face.",
        "support_es": "Esa columna de agua baja hacia el lecho, gira alrededor de ambos costados como una herradura y arrastra la arena suelta fuera del hueco.",
    },
    # ------------------------------------------------------------------ Architecture
    "a01": {
        "headline_en": "Why a stone arch stays up",
        "headline_es": "Por qué no se cae un arco de piedra",
        "support_en": "Without steel ties, the line of squeezing force must stay inside the middle third of each block so the whole joint stays compressed.",
        "support_es": "Sin tirantes de acero, la línea de compresión debe quedar en el tercio central de cada bloque para mantener toda la junta comprimida.",
    },
    "a02": {
        "headline_en": "A hall roofed with short boards, not trunks",
        "headline_es": "Tramos cortos que juntos salvan un claro mayor",
        "support_en": "Timber builders apply the same weave to roof halls with short boards instead of giant tree trunks.",
        "support_es": "Juntos, varios tramos cortos salvan un claro mayor.",
    },
    "a03": {
        "headline_en": "Can a ventilated glass cavity carry heat away?",
        "headline_es": "¿Sube el aire caliente antes de calentar el cuarto?",
        "support_en": "An explanatory model—not a facade design method—of buoyancy stack draft and solar shading position inside multi-story ventilated glass cavities, and how such a cavity could carry heat away.",
        "support_es": "El aire cercano en la cavidad se calienta, se vuelve más ligero que el aire exterior y puede subir hacia las rejillas superiores antes de calentar el cuarto.",
    },
    "a04": {
        "headline_en": "Why some buildings are built inside out",
        "headline_es": "Columnas y ductos por fuera de la fachada",
        "support_en": "Moving columns, braces, and service shafts outside the glass wall turns that layout inside out.",
        "support_es": "Al llevar columnas y ductos fuera de la fachada (Rice 1994), el esqueleto se separa del relleno cambiante",
    },
    "a05": {
        "headline_en": "Why talking in a tiled bathroom is tiring",
        "headline_es": "El eco largo que no deja seguir una plática",
        "support_en": "Anyone who has tried to talk inside a tiled bathroom or a crowded cafeteria knows how tiring lingering sound can be.",
        "support_es": "En hospitales, aulas y salas públicas, el eco largo y el ruido de fondo dificultan seguir una plática sencilla.",
    },
    "a06": {
        "headline_en": "A reed bed that filters sink and shower water",
        "headline_es": "Carrizos que filtran el agua gris para el riego",
        "support_en": "Outside, buried gravel beds planted with sturdy reeds filter sink and shower water through their root zones.",
        "support_es": "Afuera, lechos enterrados de grava con carrizos filtran el agua gris mediante sus raíces para reutilizarla en inodoros y riego.",
    },
    "a07": {
        "headline_en": "Can two walls lend each other color?",
        "headline_es": "¿Pueden dos muros prestarse el color?",
        "support_en": "When two matte colored walls face each other across a courtyard or pool (Zanco 2001; Coelho 2015, DOI 10.4000/ambiances.606), mutual diffuse reflection could transfer color between surfaces",
        "support_es": "Cuando dos muros mate se enfrentan en un patio o alberca como la Casa Gilardi (Zanco 2001; Coelho 2015, DOI 10.4000/ambiances.606), la reflexión difusa mutua podría transferir color entre superficies",
    },
    "a08": {
        "headline_en": "Can a roof stay cooler than the air at noon?",
        "headline_es": "La ventana por donde el calor escapa al espacio",
        "support_en": "A roof that reflects about 97% of sunlight while emitting strongly in that 8–13 μm band could radiate more heat outward than it absorbs at noon, settling below outdoor air temperature with no compressor",
        "support_es": "Entre 8 y 13 micrómetros existe una ventana transparente por donde ese calor escapa al espacio frío",
    },
    "a09": {
        "headline_en": "Wood strips that curl open with the weather",
        "headline_es": "Aletas de fachada que se curvan sin motores",
        "support_en": "Shaped as small exterior facade flaps, such wooden strips curl open and closed with changing weather using no motor, sensor, or wire.",
        "support_es": "Colocadas como aletas de fachada, esas tiras se curvan con el clima sin motores ni cables.",
    },
    "a10": {
        "headline_en": "Could one push unfold every blind at once?",
        "headline_es": "Una pantalla solar plegable con un solo actuador",
        "support_en": "Because every crease in the ideal rigid pattern moves in lockstep, one edge displacement could unfold the whole array instead of driving separate blinds",
        "support_es": "Este folio explora una pantalla solar plegable movida por un solo actuador en lugar de decenas de motores",
    },
    "a11": {
        "headline_en": "Why a flat concrete slab needs steel bars",
        "headline_es": "La bóveda que hace que sus bloques se empujen",
        "support_en": "A flat concrete slab bends under gravity, stretching its bottom face and requiring steel bars to resist that tension.",
        "support_es": "Una bóveda curva dirige el peso por trayectorias curvas para que los bloques se empujen en compresión.",
    },
    "a12": {
        "headline_en": "A canopy of short struts and taut cables",
        "headline_es": "Cables delgados, gran tracción y poco peso",
        "support_en": "In a prestressed cable canopy, short compression struts push outward against a continuous net of taut cables anchored at a perimeter ring.",
        "support_es": "Los cables delgados de acero no resisten compresión, pero soportan gran tracción con poco peso.",
    },
    "a13": {
        "headline_en": "Why a thin dome can snap like a soda can",
        "headline_es": "Cómo buscó Heinz Isler la geometría de sus cubiertas",
        "support_en": "A thin concrete dome rarely crushes under its own weight; instead, like an aluminum soda can pressed from the top, a tiny inward dent can make the whole dome suddenly snap inward long before the concrete itself is stressed.",
        "support_es": "Así buscó Heinz Isler la geometría de sus cubiertas delgadas de concreto.",
    },
    "a14": {
        "headline_en": "Curved concrete roofs from ordinary flat lumber",
        "headline_es": "Cascarones de concreto colados sobre tablas rectas",
        "support_en": "That geometric trick let Candela's crews build dramatic curved concrete roofs using ordinary flat lumber instead of custom curved carpentry.",
        "support_es": "Ese principio geométrico permitió que las cuadrillas de Félix Candela en México armaran cimbras con tablas comunes de pino rectas para colar cascarones de concreto de apenas 40 mm de espesor.",
    },
    # ------------------------------------------------------------------ Physics
    "p01": {
        "headline_en": "A cell gate that runs like a tiny motor",
        "headline_es": "Una compuerta con motor y cadena de bicicleta",
        "support_en": "The cell operates this gate like a tiny motor that runs on chemical fuel.",
        "support_es": "Esta compuerta funciona exactamente como un motor pequeño con una cadena de bicicleta.",
    },
    "p02": {
        "headline_en": "Tiny hairs that coordinate without nerves",
        "headline_es": "Una ola coordinada como la del estadio de futbol",
        "support_en": "Because these tiny hairs have no nerves connecting them, they coordinate purely through the liquid between them.",
        "support_es": "Esto crea una ola coordinada que viaja por la superficie, muy parecida a la 'ola' que hacen los aficionados en un estadio de futbol.",
    },
    "p03": {
        "headline_en": "Mucus as a dense, tangled fishing net",
        "headline_es": "Cuando la malla abierta se vuelve fieltro tupido",
        "support_en": "picture the protective mucus blanket as a dense tangled fishing net.",
        "support_es": "Los orificios de la red se cierran drásticamente, convirtiendo la malla abierta en un fieltro tupido que atrapa cualquier partícula mayor a cincuenta nanómetros.",
    },
    "p04": {
        "headline_en": "The airway surface as a mattress and a blanket",
        "headline_es": "La esponja que le quita el agua al colchón",
        "support_en": "To visualize the airway surface, imagine a springy memory-foam mattress covered by a soft blanket.",
        "support_es": "Esta esponja ejerce una succión osmótica tan potente que absorbe el agua del colchón de resortes, aplastándolo por completo y dejando a los cilios inmovilizados contra el suelo celular.",
    },
    "p05": {
        "headline_en": "How a proton ghosts through a thinned wall",
        "headline_es": "Un protón tan ligero que actúa como una onda",
        "support_en": "Squeezing the bridge thins the wall, allowing the proton to ghost directly through the barrier to perform the edit in a millisecond.",
        "support_es": "Pero a nivel subatómico, un protón es tan ligero que actúa como una onda de sonido.",
    },
    "p06": {
        "headline_en": "The garden hose that glides through bamboo",
        "headline_es": "Cómo una cadena se desliza como una serpiente",
        "support_en": "But if you carry a fifty-foot flexible garden hose and pull it along its length, it glides through the exact same bamboo grove with ease.",
        "support_es": "el concepto de reptación, que describe cómo una cadena se desliza como una serpiente.",
    },
    "p07": {
        "headline_en": "Why race cars stick to the road",
        "headline_es": "Por qué un auto de carreras se pega al asfalto",
        "support_en": "Fast-moving air creates low pressure, creating a strong suction that pulls the tires firmly into the asphalt.",
        "support_es": "Cuando el aire viaja más rápido, su presión cae en picada y crea una poderosa succión que pega las llantas al suelo.",
    },
    "p08": {
        "headline_en": "The color that changes as you walk past",
        "headline_es": "Pinturas de auto que cambian de color con el ángulo",
        "support_en": "Because the distance through that thin film changes depending on the angle you look from, the color shifts as you walk past.",
        "support_es": "Cómo las ondas electromagnéticas transversales (λ ∈ [380, 780] nm) producen cambio de color angular en pinturas automotrices de mica-TiO₂ frente a la serenidad invariante de los muros de cal de Luis Barragán.",
    },
    "p09": {
        "headline_en": "A fine thread that breaks into identical drops",
        "headline_es": "La gota que se estira hasta formar un cono",
        "support_en": "Once the pull balances liquid surface tension, an ultra-fine thread whispers from the cone tip, breaking cleanly into millions of identical droplets.",
        "support_es": "Conforme el campo eléctrico aumenta, la punta de la gota se estira hasta formar un cono geométrico perfecto de cuarenta y nueve punto tres grados.",
    },
    "p10": {
        "headline_en": "A one-way highway for light",
        "headline_es": "La luz que rodea un obstáculo y sigue su camino",
        "support_en": "Topological photonics solves this by creating an absolute one-way highway for light.",
        "support_es": "Cuando el haz de luz se topa con un obstáculo o una esquina cerrada de noventa grados, simplemente lo rodea con total fluidez y continúa su camino sin perder energía.",
    },
    "p11": {
        "headline_en": "The soil microbes that make fertilizer gently",
        "headline_es": "Bacterias del suelo que trabajan a temperatura ambiente",
        "support_en": "Yet right under our feet, tiny soil microbes make that same fertilizer gently at room temperature.",
        "support_es": "Sin embargo, bajo nuestros pies, diminutas bacterias del suelo realizan esa misma tarea química a temperatura ambiente y sin contaminar.",
    },
    "p12": {
        "headline_en": "How do atomic bounces become smooth currents?",
        "headline_es": "¿Cómo pasan los choques de átomos a ser un fluido?",
        "support_en": "For one hundred and twenty-five years, there was no rigorous derivation of how reversible atomic bounces produce smooth, irreversible fluid currents.",
        "support_es": "Durante ciento veinticinco años, la ciencia no tenía una derivación matemáticamente rigurosa de cómo los choques reversibles de átomos individuales se transforman en las ecuaciones continuas e irreversibles de los fluidos.",
    },
    # ------------------------------------------------------------------ Mathematics
    "m01": {
        "headline_en": "The gaps you get when packing cubes into a cube",
        "headline_es": "Los huecos inevitables al apilar bloques en un cubo",
        "support_en": "But if you try to pack cubic blocks into a larger cube, solid geometry creates unavoidable corners and gaps.",
        "support_es": "No obstante, al intentar apilar bloques tridimensionales para formar un cubo perfecto más grande, la geometría rígida deja huecos inevitables.",
    },
    "m02": {
        "headline_en": "How are the primes spread along the number line?",
        "headline_es": "Los primos, ladrillos de los números enteros",
        "support_en": "Riemann asked how the primes are spread along the number line.",
        "support_es": "Los primos, como dos, tres, cinco y siete, son los ladrillos de los números enteros, porque todo entero se forma multiplicándolos.",
    },
    "m03": {
        "headline_en": "How many items before a pattern is unavoidable?",
        "headline_es": "Entre más cartas eliges, más difícil es evitar un trío",
        "support_en": "the cap set problem asks how many items you can put together before an unwanted pattern becomes unavoidable.",
        "support_es": "Imaginen que eligen cartas del juego SET de modo que ningún trío forme una combinación válida; entre más cartas eligen, más difícil es evitarla.",
    },
    "m04": {
        "headline_en": "How much must a messy set resemble a tidy grid?",
        "headline_es": "¿Qué tanto se parece el desorden a una cuadrícula?",
        "support_en": "this puzzle asks how closely a messy collection of points must resemble a tidy, organized grid.",
        "support_es": "este acertijo pregunta qué tanto debe parecerse una colección desordenada de puntos a una cuadrícula ordenada.",
    },
    "m05": {
        "headline_en": "A helper line, and the rules apply again",
        "headline_es": "Un motor que aplica reglas y otro que sugiere puntos",
        "support_en": "Sometimes the way forward is to add a helper line or point to the drawing, after which the rules you already have apply again.",
        "support_es": "AlphaGeometry combina un motor que aplica reglas con un modelo neuronal que sugiere puntos auxiliares.",
    },
    "m06": {
        "headline_en": "The shortest route between every pair of towns",
        "headline_es": "Cuando revisar cada conexión se vuelve un problema",
        "support_en": "this research is about the shortest route between every pair of towns in a large road network.",
        "support_es": "Revisar cada conexión posible una por una toma un número de pasos que crece aproximadamente con el cubo del número de ciudades, y eso se vuelve un problema en redes grandes.",
    },
    "m07": {
        "headline_en": "Spending finite energy to finish in least time",
        "headline_es": "¿Cómo repartir una energía finita para llegar antes?",
        "support_en": "Optimal control asks a direct question: how might finite energy be spent to finish in least time?",
        "support_es": "El control óptimo pregunta cómo repartir energía finita para llegar en el menor tiempo.",
    },
    "m08": {
        "headline_en": "Why colors match indoors and clash outside",
        "headline_es": "Por qué un color combina en la tienda y afuera no",
        "support_en": "Have you noticed a sweater match a pair of pants under bright store lamps, yet clash outdoors in afternoon sunlight?",
        "support_es": "¿Les ha pasado que un suéter combina con sus pantalones bajo las lámparas de una tienda, pero desentona al salir al sol?",
    },
    "m09": {
        "headline_en": "Sliding each grain of sand along a straight path",
        "headline_es": "Tratar una imagen como arena fina",
        "support_en": "Optimal transport instead treats brightness or probability weight like fine sand and slides each grain along a straight path.",
        "support_es": "El transporte óptimo trata el peso de cada imagen como arena fina y desliza cada grano en línea recta.",
    },
    "m10": {
        "headline_en": "How wide passages stand out as longer bars",
        "headline_es": "Los conductos amplios dejan barras más largas",
        "support_en": "Wider passages remain open across many steps and stand out as much longer horizontal bars beside the short clutter.",
        "support_es": "Los conductos amplios siguen abiertos durante muchos pasos y destacan como barras horizontales más largas junto al ruido corto.",
    },
    "m11": {
        "headline_en": "Can you turn a car around on a postage stamp?",
        "headline_es": "¿Cuánto espacio necesita una aguja para girar?",
        "support_en": "By making thousands of microscopic forward and backward maneuvers, could you turn your car all the way around without ever leaving a patch of pavement smaller than a postage stamp?",
        "support_es": "En 1917, Sōichi Kakeya preguntó qué tan pequeña puede ser una región donde se pueda girar una aguja por completo",
    },
    "m12": {
        "headline_en": "What a proof checker can and cannot promise",
        "headline_es": "Lo que un verificador de pruebas promete, y lo que no",
        "support_en": "Machine-checked proof systems can inspect mathematical arguments step by step, but they check only what has been formalised; no tool guarantees that a lock will never fail.",
        "support_es": "Los asistentes de demostración formal como Lean 4 revisan paso a paso los argumentos que alguien ha formalizado, pero no garantizan que un candado nunca falle.",
    },
    "m13": {
        "headline_en": "For zero mistakes, skip the neighboring letters",
        "headline_es": "Un canal ruidoso que confunde letras vecinas",
        "support_en": "When you want zero mistakes, you must skip neighbors and pick letters that do not overlap at the receiver.",
        "support_es": "imaginen un canal ruidoso donde cada letra enviada puede confundirse con sus letras vecinas.",
    },
    "m14": {
        "headline_en": "How tightly can you cram marbles into a room?",
        "headline_es": "¿Qué fracción de una sala puedes llenar con canicas?",
        "support_en": "sphere packing asks how tightly you can cram identical marbles into a huge room without squashing any of them.",
        "support_es": "el empaquetamiento de esferas pregunta qué fracción de una sala enorme puedes llenar con canicas idénticas sin aplastarlas.",
    },
    "m15": {
        "headline_en": "Chaos has a size limit",
        "headline_es": "Entre suficientes puntos aparece un grupo de un color",
        "support_en": "Chaos has a size limit: paint every link between enough dots in red or blue, and a single-color cluster of your chosen size will appear.",
        "support_es": "El desorden tiene un tamaño máximo: si pintan de rojo o azul cada enlace entre suficientes puntos, aparecerá un grupo de un solo color del tamaño elegido.",
    },
    "m16": {
        "headline_en": "How many numbers before an evenly spaced trio?",
        "headline_es": "Tres números con el de en medio justo a la mitad",
        "support_en": "How many whole numbers from one up to a chosen ceiling can we keep without forming even a single evenly spaced trio?",
        "support_es": "tres enteros forman un trío equiespaciado cuando el número central queda justo a mitad de camino entre los extremos, como cinco, ocho y once.",
    },
    # ------------------------------------------------------------------ Open problems
    "b01": {
        "headline_en": "How many numbers fit before two sums collide?",
        "headline_es": "¿Cuántos números caben sin que choquen dos sumas?",
        "support_en": "what is the absolute maximum number of integers you can cram into a given interval without triggering a single sum collision?",
        "support_es": "cuántos números caben como máximo sin provocar un solo choque.",
    },
    "b02": {
        "headline_en": "Why can't scientists simply copy the bacteria?",
        "headline_es": "La bacteria que los científicos no logran imitar",
        "support_en": "Why can't human scientists simply copy the bacteria?",
        "support_es": "Los científicos no han podido imitar a la bacteria porque sus electrones están tan entrelazados que ni la supercomputadora más veloz del mundo puede calcular cómo funciona.",
    },
    "b03": {
        "headline_en": "Concrete in a slab that carries little stress",
        "headline_es": "El centro de una losa que casi no trabaja",
        "support_en": "Inside a solid bending slab, concrete near the middle carries little stress compared with the top and bottom faces.",
        "support_es": "No obstante, en una losa plana convencional, la mayor parte del material en el centro casi no realiza trabajo estructural",
    },
    "b04": {
        "headline_en": "Old stone arches that stand with zero steel",
        "headline_es": "¿Puede un techo enfriarse sin gastar electricidad?",
        "support_en": "First, ancient stone arches and Catalan tile vaults have stood for hundreds of years using zero steel rebar",
        "support_es": "el techo se enfría más de cinco grados por debajo del aire ambiente al mediodía sin gastar electricidad.",
    },
    "b05": {
        "headline_en": "Separating real nature from sensor clutter",
        "headline_es": "Un jardinero que poda el huerto tras la tormenta",
        "support_en": "The core challenge of physics discovery is separating real nature from sensor clutter.",
        "support_es": "imaginen a un jardinero que poda un huerto frutal después de una fuerte tormenta.",
    },
    "b06": {
        "headline_en": "Proton and electron charges, equal and opposite",
        "headline_es": "Dos cargas que se compensan con signo opuesto",
        "support_en": "Yet the proton and electron charges are equal and opposite.",
        "support_es": "mientras que un electrón orbita con carga -1, y ambas cargas se compensan con igual magnitud y signo opuesto.",
    },
    # ------------------------------------------------------------------ For makers: 3D tools
    "x01": {
        "headline_en": "A 3D model is a paper lantern of triangles",
        "headline_es": "Los fallos silenciosos al exportar archivos",
        "support_en": "Think of a digital three-dimensional model like a hollow paper lantern built from flat triangles.",
        "support_es": "Al exportar archivos entre programas de diseño, suelen aparecer fallos silenciosos",
    },
    "x02": {
        "headline_en": "Designing a bracket like writing a recipe",
        "headline_es": "Cambias un número y toda la pieza se actualiza",
        "support_en": "Designing a metal bracket in code works much like writing a clear workshop recipe.",
        "support_es": "Cambian un número y toda la pieza se actualiza junta.",
    },
    "x03": {
        "headline_en": "A vault kit for the small architecture studio",
        "headline_es": "Bóvedas sin licencias caras, para talleres chicos",
        "support_en": "The Small Architecture Studio's Vault, Timber & Reciprocal Frame Kit: Equilibrium to Open CAD",
        "support_es": "Para un taller independiente de arquitectura de una a cinco personas, calcular una bóveda curva o una cubierta recíproca de madera solía requerir costosas licencias de software privativo fuera del alcance presupuestal.",
    },
    "x04": {
        "headline_en": "How simple creases turn a sheet into a facade",
        "headline_es": "De una hoja de papel a una celosía rígida",
        "support_en": "Folding a flat sheet of paper into a three-dimensional accordion screen reveals how simple geometric creases can transform a flexible surface into a rigid, self-supporting facade.",
        "support_es": "Doblar una hoja de papel en pliegues tipo acordeón revela cómo trazos geométricos precisos transforman una lámina flexible en una celosía rígida y autoportante.",
    },
    "x05": {
        "headline_en": "Why a 3D print needs every seam closed",
        "headline_es": "Las paredes muy inclinadas ceden sin soportes",
        "support_en": "Think of a digital part for a three-dimensional printer like a cardboard shell taped along every corner, where one open seam or flipped triangle leaves slicing software unable to separate solid interior from empty air.",
        "support_es": "Las paredes muy inclinadas ceden sin soportes temporales debajo.",
    },
    "x06": {
        "headline_en": "The tunnel that turns a block into a resonator",
        "headline_es": "Materiales que desvían el sonido con su forma",
        "support_en": "When you pierce a solid block with a hollow central tunnel, you transform a simple solid block into a toroidal acoustic resonator capable of silencing harsh engine hums or guiding ultrasound waves.",
        "support_es": "Controlar las ondas acústicas y las vibraciones mecánicas dentro de equipos modernos requiere diseñar materiales capaces de absorber o desviar el sonido mediante su forma geométrica.",
    },
    "x07": {
        "headline_en": "Wrapping a basketball in flat paper triangles",
        "headline_es": "Las rebanadas faltantes siempre suman lo mismo",
        "support_en": "imagine wrapping a basketball with flat paper triangles taped neatly edge to edge.",
        "support_es": "Al sumar todas esas rebanadas faltantes en cada esquina del balón cerrado, el total da exactamente la misma cantidad sin importar cuántos triángulos usen.",
    },
    "x08": {
        "headline_en": "Why a watertight 3D file can still tip over",
        "headline_es": "La plomada que dice si una pieza se vuelca",
        "support_en": "a three-dimensional computer file can be completely watertight, free of holes, and still fall flat on its face the moment you set the physical object on a table.",
        "support_es": "Mientras la plomada vertical que baja desde el centro de masa caiga dentro de esa huella, la pieza descansa estable; si el brazo superior se alarga demasiado y cruza el borde, se vuelca.",
    },
}


def headline(slug: str) -> tuple[str, str] | None:
    """(English, es-MX) headline for an in-scope essay, or None for a page that keeps its own title."""
    entry = HEADLINES.get(slug)
    return (entry["headline_en"], entry["headline_es"]) if entry else None
