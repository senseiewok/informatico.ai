#!/usr/bin/env python3
"""Plain headlines for the 83 essays a first-time reader meets on a card (magazine pass, phase 3, 2026-11-28).

One entry per essay: 69 pillar essays (E, A, P, M), 6 open-problem essays (B) and 8 toolbox guides (X). The
classics, the Time & Gravity steps and the cross-scale essays keep their own titles and have no entry here.

Each entry holds four fields:

  headline_en   what a card, the cover and the Contents list show first, in English (at most 48 characters)
  headline_es   the same for es-MX, written on its own from the Spanish essay text (at most 56 characters)
  support_en    a sentence or clause copied word for word from the English essay page: its plain-words box,
                its subtitle, or its technical title. It has to carry the headline, key word included. Where
                one sentence does not carry the whole headline, the value is a tuple of two quotes, and every
                quote has to be on the page word for word.
  support_es    the same from the Spanish page. The two boxes are not translations of each other, so the two
                supports are chosen independently.

The English and the Spanish headline of one essay tell the same idea, each in its own words.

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

HEADLINES: dict[str, dict[str, str | tuple[str, ...]]] = {
    # ------------------------------------------------------------------ Engineering & construction
    "e01": {
        "headline_en": "How water seeps through a sponge or a brick",
        "headline_es": "Cómo se mueve el agua en una esponja o un ladrillo",
        "support_en": "Think of how water seeps through a kitchen sponge, a sandy garden bed, or an antique limestone brick after heavy rain.",
        "support_es": "piensa en cómo se mueve el agua dentro de una esponja de cocina o en un ladrillo de barro después de una lluvia intensa.",
    },
    "e02": {
        "headline_en": "Why pumped concrete can lock into a solid plug",
        "headline_es": "Por qué puede bloquearse el concreto al bombearlo",
        "support_en": "But if the pump pressure drops too low, or if the mix becomes too stiff during a pause, the concrete can lock into a solid plug.",
        "support_es": "Cómo la reología de esfuerzo de fluencia de Bingham y de Herschel y Bulkley describe las caídas de presión en tuberías, los núcleos de flujo tapón y el riesgo de bloqueo al bombear concreto.",
    },
    "e03": {
        "headline_en": "Thin panels that absorb deep sound",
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
        "headline_en": "Why soft wet ground sinks slowly under a load",
        "headline_es": "Por qué la arcilla saturada se asienta poco a poco",
        "support_en": (
            "Imagine setting a heavy stone block onto soft river mud whose tiny spaces are brimming with groundwater.",
            "Over months or years, water seeps out and solid grains press closer together, lowering the ground surface.",
        ),
        "support_es": "Bajo una sobrecarga sobre arcilla saturada, el agua casi incompresible recibe primero el peso porque los poros frenan su salida; conforme drena, los granos se reacomodan y producen asentamiento.",
    },
    "e06": {
        "headline_en": "Giving a building something like bent knees",
        "headline_es": "Darle a un edificio algo parecido a rodillas flexionadas",
        "support_en": "Base isolation gives a building something like bent knees: it sits on rubber-and-lead bearings that are stiff under its weight and soft sideways, so the ground can move more beneath it while the floors above move less.",
        "support_es": (
            "con las rodillas flexionadas, el piso se mueve debajo y el cuerpo se mueve menos.",
            "Los aisladores dan al edificio algo parecido a esas rodillas: son rígidos bajo su peso y flexibles en dirección horizontal, así que el suelo puede moverse más abajo mientras los pisos de arriba se mueven menos.",
        ),
    },
    "e07": {
        "headline_en": "Why do bridges twist in the wind?",
        "headline_es": "¿Por qué el viento puede torcer un puente?",
        "support_en": "The twisting deck then changes how the air pushes on it, and that push feeds the next twist, adding energy on every cycle.",
        "support_es": (
            "Las ráfagas cotidianas tuercen el tablero y el amortiguamiento del acero suele apagarlas.",
            "Sobre una velocidad crítica ese margen puede perderse",
        ),
    },
    "e08": {
        "headline_en": "Digging a subway is like draining an hourglass",
        "headline_es": "Excavar el metro se parece a vaciar un reloj de arena",
        "support_en": "Digging a subway tunnel under a busy city works like drawing sand from an hourglass base.",
        "support_es": "Excavar un túnel de metro bajo una ciudad activa se parece a sacar arena de la base de un reloj de arena.",
    },
    "e09": {
        "headline_en": "Can dormant bacteria seal cracks in concrete?",
        "headline_es": "¿Pueden unas esporas sellar las fisuras del concreto?",
        "support_en": (
            "Self-healing concrete adds dormant mineral-forming bacteria and a calcium lactate nutrient to the mix",
            "When a crack admits water, spores may germinate and deposit calcium carbonate that could help seal narrow gaps",
        ),
        "support_es": "cómo esporas de Bacillus (Jonkers et al. 2010) y aditivos cristalinos (Van Tittelboom & De Belie 2013) pueden sellar microfisuras",
    },
    "e10": {
        "headline_en": "Printing with mortar, layer upon layer, no mold",
        "headline_es": "Imprimir con mortero, capa por capa y sin cimbra",
        "support_en": "Robotic printing eliminates the mold entirely by squeezing fresh mortar through a robotic nozzle layer upon layer.",
        "support_es": "La impresión robótica elimina la cimbra por completo depositando cordones de mortero capa por capa.",
    },
    "e11": {
        "headline_en": "Why flat concrete floors are so heavy",
        "headline_es": "Por qué pesan tanto las losas macizas",
        "support_en": "Flat concrete floor slabs are heavy because simple plywood molds pour concrete everywhere, even where stress stays low.",
        "support_es": "Las losas macizas pesan porque una cimbra plana vacía concreto incluso donde el esfuerzo es bajo.",
    },
    "e12": {
        "headline_en": "Teaching batteries to act like spinning machines",
        "headline_es": "Baterías que se comportan como máquinas giratorias",
        "support_en": "To keep the lights on, electrical engineers program battery inverters to behave like spinning machines and to fall into step with each other, creating synthetic momentum out of digital control.",
        "support_es": "los ingenieros programan los inversores de baterías para que se comporten como máquinas giratorias y se acompasen entre sí, creando inercia sintética mediante software.",
    },
    "e13": {
        "headline_en": "When does pressure let a brittle fault slip?",
        "headline_es": "¿Cuándo puede ceder la fricción de una falla frágil?",
        "support_en": "If the pressure reaches a nearby brittle fault that is already close to its breaking point, the drop in clamping force can let the fault slip and produce an earthquake.",
        "support_es": "si la presión alcanza una falla frágil ya cercana a su límite, la fricción puede ceder y disparar microsismos.",
    },
    "e14": {
        "headline_en": "Why damp soil can hold a steep hillside",
        "headline_es": "El tirón capilar que puede sostener una ladera empinada",
        "support_en": "As long as the soil stays damp but not saturated, those capillary bridges supply extra clamping force—called suction stress—that can hold a hillside steeper than loose sand or silt could otherwise stand.",
        "support_es": "Ese tirón capilar aporta resistencia adicional que puede sostener una ladera más empinada que su ángulo de fricción drenado.",
    },
    "e15": {
        "headline_en": "The cushion concrete keeps ahead of a crack",
        "headline_es": "El colchón que el concreto guarda ante una grieta",
        "support_en": "Concrete carries a hidden cushion ahead of a growing crack.",
        "support_es": "El concreto guarda un colchón de resistencia justo delante de la punta de una grieta.",
    },
    "e16": {
        "headline_en": "The horseshoe of water that sweeps riverbed sand",
        "headline_es": "La herradura de agua que arrastra la arena del lecho",
        "support_en": (
            "That stalled water plunges straight down toward the riverbed.",
            "At the bottom, the downward jet curls around both flanks like a horseshoe and sweeps loose sand grains out of the hole.",
        ),
        "support_es": "Esa columna de agua baja hacia el lecho, gira alrededor de ambos costados como una herradura y arrastra la arena suelta fuera del hueco.",
    },
    "e17": {
        "headline_en": "Sea salt creeps faster when concrete is young",
        "headline_es": "La sal marina entra más rápido en concreto joven",
        "support_en": "Fresh concrete lets dissolved sea salt move inward relatively quickly through open water-filled pores during early years.",
        "support_es": "El concreto joven deja pasar la sal marina disuelta con relativa rapidez por sus poros llenos de agua en los primeros años.",
    },
    "e18": {
        "headline_en": "A heat pump is a fridge turned around",
        "headline_es": "Una bomba de calor es un refrigerador al revés",
        "support_en": "A heat pump is a fridge turned around. It gathers warmth from cold outdoor air and passes it, hotter, to the water in your radiators.",
        "support_es": "Una bomba de calor es un refrigerador puesto al revés. Junta calor del aire frío de afuera y lo entrega, más caliente, al agua de tus radiadores.",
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
        "headline_es": "Salas amplias techadas con tablas cortas, sin troncos",
        "support_en": "Timber builders apply the same weave to roof halls with short boards instead of giant tree trunks.",
        "support_es": "En la arquitectura en madera se aplica el mismo tejido para cubrir salas amplias con tablas cortas en lugar de troncos enormes.",
    },
    "a03": {
        "headline_en": "Can warm air rise out before it heats the room?",
        "headline_es": "¿Sube el aire caliente antes de calentar el cuarto?",
        "support_en": "The surrounding cavity air heats up, becomes lighter than outdoor air, and could rise out through top vents before warming the room.",
        "support_es": "El aire cercano en la cavidad se calienta, se vuelve más ligero que el aire exterior y puede subir hacia las rejillas superiores antes de calentar el cuarto.",
    },
    "a04": {
        "headline_en": "Why some buildings are built inside out",
        "headline_es": "Por qué algunos edificios llevan el esqueleto por fuera",
        "support_en": "Moving columns, braces, and service shafts outside the glass wall turns that layout inside out.",
        "support_es": "Al llevar columnas y ductos fuera de la fachada (Rice 1994), el esqueleto se separa del relleno cambiante",
    },
    "a05": {
        "headline_en": "Why talking in a tiled bathroom is tiring",
        "headline_es": "Por qué cansa platicar en un baño con azulejos",
        "support_en": "Anyone who has tried to talk inside a tiled bathroom or a crowded cafeteria knows how tiring lingering sound can be.",
        "support_es": "Conversar en un baño con azulejos o en una cafetería llena cansa pronto cuando el sonido tarda en apagarse.",
    },
    "a06": {
        "headline_en": "A reed bed that filters sink and shower water",
        "headline_es": "Carrizos que filtran el agua gris con sus raíces",
        "support_en": "Outside, buried gravel beds planted with sturdy reeds filter sink and shower water through their root zones.",
        "support_es": "Afuera, lechos enterrados de grava con carrizos filtran el agua gris mediante sus raíces para reutilizarla en inodoros y riego.",
    },
    "a07": {
        "headline_en": "Can two walls lend each other color?",
        "headline_es": "¿Pueden dos muros prestarse el color?",
        "support_en": "When two matte colored walls face each other across a courtyard or pool (Zanco 2001), mutual diffuse reflection could transfer color between surfaces",
        "support_es": "Cuando dos muros mate se enfrentan en un patio o alberca como la Casa Gilardi (Zanco 2001), la reflexión difusa mutua podría transferir color entre superficies",
    },
    "a08": {
        "headline_en": "The sky window where heat escapes to space",
        "headline_es": "La ventana por donde el calor escapa al espacio",
        "support_en": "however, clear air is partly transparent, creating a sky window toward cold outer space",
        "support_es": "Entre 8 y 13 micrómetros existe una ventana transparente por donde ese calor escapa al espacio frío",
    },
    "a09": {
        "headline_en": "Wood strips that curl open with the weather",
        "headline_es": "Aletas de fachada que se curvan con el clima",
        "support_en": "Shaped as small exterior facade flaps, such wooden strips curl open and closed with changing weather using no motor, sensor, or wire.",
        "support_es": "Colocadas como aletas de fachada, esas tiras se curvan con el clima sin motores ni cables.",
    },
    "a10": {
        "headline_en": "Could one push unfold a facade's solar shading?",
        "headline_es": "¿Puede un solo actuador mover toda una pantalla solar?",
        "support_en": (
            "Because every crease in the ideal rigid pattern moves in lockstep, one edge displacement could unfold the whole array instead of driving separate blinds",
            "could drive mashrabiya-inspired solar shading",
        ),
        "support_es": "Este folio explora una pantalla solar plegable movida por un solo actuador en lugar de decenas de motores",
    },
    "a11": {
        "headline_en": "The vault that makes its blocks press together",
        "headline_es": "La bóveda que hace que sus bloques se empujen",
        "support_en": "An arched vault redirects weight along curved paths so neighboring blocks press together in compression.",
        "support_es": "Una bóveda curva dirige el peso por trayectorias curvas para que los bloques se empujen en compresión.",
    },
    "a12": {
        "headline_en": "A canopy of short struts and taut cables",
        "headline_es": "Una cubierta de barras cortas y una red de cables",
        "support_en": "In a prestressed cable canopy, short compression struts push outward against a continuous net of taut cables anchored at a perimeter ring.",
        "support_es": "En una cubierta pretensada de cables y puntales, barras cortas empujan contra una red continua de cables anclada en un anillo perimetral.",
    },
    "a13": {
        "headline_en": "Why a thin dome can snap like a soda can",
        "headline_es": "Por qué un techo muy esbelto puede pandearse de golpe",
        "support_en": "Like an aluminum soda can pressed from above, a small inward dent can make a thin dome snap inward early.",
        "support_es": "Como una lata de aluminio presionada desde arriba, una pequeña abolladura puede hacer que un techo esbelto se pandee de golpe.",
    },
    "a14": {
        "headline_en": "Curved concrete roofs from ordinary flat lumber",
        "headline_es": "Cascarones de concreto colados sobre tablas rectas",
        "support_en": "That geometric trick let Candela's crews build dramatic curved concrete roofs using ordinary flat lumber instead of custom curved carpentry.",
        "support_es": "Ese principio geométrico permitió que las cuadrillas de Félix Candela en México armaran cimbras con tablas comunes de pino rectas para colar cascarones de concreto de apenas 40 mm de espesor.",
    },
    "a15": {
        "headline_en": "A hanging net's shape from straight-line math",
        "headline_es": "La forma de una red colgante con ecuaciones lineales",
        "support_en": "The whole bowl comes out of one set of straight-line equations, with no trial and error.",
        "support_es": "Toda la forma sale de un solo sistema de ecuaciones lineales, sin tanteos.",
    },
    "a16": {
        "headline_en": "Let a hanging net settle on its own",
        "headline_es": "Dejar que una red colgante se acomode sola",
        "support_en": "Let the net swing, and each time it is moving fastest, stop it dead and let it go again.",
        "support_es": "Se suelta la red, y cada vez que va más rápido, se detiene en seco y se vuelve a soltar.",
    },
    "a17": {
        "headline_en": "Thin wood strips bend easily, then clamp stiff",
        "headline_es": "Tiras de madera que se curvan y luego se traban",
        "support_en": "Thin wood strips bend into a smooth dome while sliding freely, then stiffen once wooden blocks clamp the stacked layers together.",
        "support_es": "Las tiras delgadas de madera se curvan en un domo suave mientras deslizan libremente y luego se rigidizan cuando los bloques de madera traban las capas apiladas.",
    },
    "a18": {
        "headline_en": "Matte walls shade noon, open sky cools night",
        "headline_es": "Muros altos sombrean el día y el cielo purga la noche",
        "support_en": "Tall matte walls block high noon sun and scatter gentle light upward, while a modest sky opening lets warm paving stones release stored heat after sunset.",
        "support_es": "Los muros mates altos bloquean el sol del mediodía y dispersan luz suave hacia arriba, mientras una franja moderada de cielo deja que el pavimento libere calor al anochecer.",
    },
    "a19": {
        "headline_en": "Woven joints that bend before the bamboo splits",
        "headline_es": "Una junta tejida que cede antes de rajar el bambú",
        "support_en": "When a fierce storm gust hits, the lashing gives slightly and the pin bends before the wall cracks.",
        "support_es": "Cuando golpea una ráfaga fuerte, el amarre cede un poco y el pasador se dobla antes de rajar la pared.",
    },
    # ------------------------------------------------------------------ Physics
    "p01": {
        "headline_en": "A cell gate that runs like a tiny motor",
        "headline_es": "La compuerta celular que funciona como un motor pequeño",
        "support_en": "The cell operates this gate like a tiny motor that runs on chemical fuel.",
        "support_es": (
            "Imagina una compuerta microscópica en la pared de una célula que deja pasar sales minerales indispensables.",
            "Esta compuerta funciona como un motor pequeño que consume combustible químico.",
        ),
    },
    "p02": {
        "headline_en": "Tiny hairs that coordinate without nerves",
        "headline_es": "Pelitos diminutos que se coordinan sin nervios",
        "support_en": (
            "Millions of microscopic hairs line our breathing passages like a living carpet whose job is to sweep dust and debris up toward the throat.",
            "No nerve connects them. When one hair pushes water during its power stroke, that small wake nudges nearby hairs to follow a split second later.",
        ),
        "support_es": (
            "Millones de pelitos microscópicos cubren nuestras vías respiratorias como una alfombra viva.",
            "Ningún nervio conecta un pelito con otro. Cuando uno empuja el agua, su pequeña corriente invita al vecino a seguirlo.",
        ),
    },
    "p03": {
        "headline_en": "Mucus as a dense, tangled fishing net",
        "headline_es": "El moco como una red de pescar enredada",
        "support_en": "picture the protective mucus blanket as a dense tangled fishing net.",
        "support_es": "imagina que el moco protector es como una red de pescar enredada.",
    },
    "p04": {
        "headline_en": "How an airway brush resists overlying mucus",
        "headline_es": "Cómo un cepillo en las vías resiste al moco",
        "support_en": (
            "Your airways clear dust and microbes by riding a slippery mucus layer atop microscopic beating hairs called cilia.",
            "Water stays inside the tethered brush as long as its own osmotic swelling resists the overlying mucus gel.",
        ),
        "support_es": (
            "Tus vías respiratorias limpian polvo y microbios deslizando una capa de moco sobre vellos microscópicos llamados cilios.",
            "El agua se queda dentro del cepillo anclado mientras su propia presión osmótica resiste el empuje del gel de moco superior.",
        ),
    },
    "p05": {
        "headline_en": "How a proton leaks through a thinned barrier",
        "headline_es": "El protón que cruza como onda una barrera delgada",
        "support_en": "Across a thin energy barrier, part of that matter wave leaks through to the far side without climbing over.",
        "support_es": "Frente a una barrera de energía delgada, una fracción de esa onda cruza al otro lado.",
    },
    "p06": {
        "headline_en": "The garden hose that glides through bamboo",
        "headline_es": "La manguera que se desliza entre los bambúes",
        "support_en": (
            "Picture walking into a dense bamboo grove with two tools.",
            "Now pull a fifty-foot flexible garden hose along its own length, letting it bend around every stalk and follow the trail of its leading end straight through the grove.",
        ),
        "support_es": (
            "Imagina entrar a un bosque tupido de bambú con dos herramientas.",
            "Ahora jala una manguera de jardín flexible de quince metros a lo largo, dejando que rodee cada tallo y siga el rastro de su punta hasta cruzar el bosque.",
        ),
    },
    "p07": {
        "headline_en": "Why race cars stick to the road",
        "headline_es": "Por qué un auto de carreras se pega al suelo",
        "support_en": (
            "Think of a modern race car as an upside-down airplane that hugs the highway.",
            "Fast-moving air creates low pressure, pulling the tires firmly into the asphalt.",
        ),
        "support_es": (
            "Imagina un auto de carreras moderno como un avión que vuela de cabeza sobre el asfalto.",
            "El aire rápido baja su presión y crea succión que pega las llantas al pavimento.",
        ),
    },
    "p08": {
        "headline_en": "The color that changes as you walk past",
        "headline_es": "El color que cambia según el ángulo desde donde mires",
        "support_en": "Because the wave path inside the film depends on your viewing angle, tilting your head changes which color survives.",
        "support_es": "Como el trayecto dentro de la película depende del ángulo desde donde miras, inclinar la cabeza cambia el color que sobrevive.",
    },
    "p09": {
        "headline_en": "A fine thread that breaks into even drops",
        "headline_es": "Un hilo finísimo que se divide en gotas casi uniformes",
        "support_en": "Once the pull balances liquid surface tension, an ultra-fine thread whispers from the cone tip, breaking into a mist of droplets of nearly one size.",
        "support_es": "la punta emite un hilo finísimo que se divide en gotas de tamaño casi uniforme.",
    },
    "p10": {
        "headline_en": "A one-way channel for light",
        "headline_es": "Un canal de un solo sentido para la luz",
        "support_en": "Topological photonics addresses this by building a one-way boundary channel for light.",
        "support_es": "La fotónica topológica aborda este límite creando un canal de borde en un solo sentido para la luz.",
    },
    "p11": {
        "headline_en": "The soil microbes that make fertilizer gently",
        "headline_es": "Bacterias que hacen fertilizante a temperatura ambiente",
        "support_en": "Yet right under our feet, tiny soil microbes make that same fertilizer gently at room temperature.",
        "support_es": (
            "Considera que la mitad del nitrógeno en nuestros cuerpos proviene de gigantescas fábricas industriales que queman combustibles fósiles a cuatrocientos cincuenta grados para producir fertilizantes.",
            "Sin embargo, bajo nuestros pies, diminutas bacterias del suelo realizan esa misma tarea química a temperatura ambiente y sin contaminar.",
        ),
    },
    "p12": {
        "headline_en": "How do atomic bounces become smooth currents?",
        "headline_es": "¿Cómo se convierten los choques de átomos en un fluido?",
        "support_en": "For one hundred and twenty-five years, there was no rigorous derivation of how reversible atomic bounces produce smooth, irreversible fluid currents.",
        "support_es": "Durante ciento veinticinco años, la ciencia no tenía una derivación matemáticamente rigurosa de cómo los choques reversibles de átomos individuales se transforman en las ecuaciones continuas e irreversibles de los fluidos.",
    },
    "p13": {
        "headline_en": "Neural storm forecasts, and where they drift",
        "headline_es": "Pronósticos neuronales de tormentas y su deriva",
        "support_en": "Unsure of a storm's precise path, a model trained on average error tends to smear sharp wind peaks flat.",
        "support_es": "Ante la duda sobre la trayectoria de una tormenta, un modelo entrenado con error cuadrático medio tiende a difuminar los picos de viento.",
    },
    # ------------------------------------------------------------------ Mathematics
    "m01": {
        "headline_en": "Two cubes never sum to a cube, but three can",
        "headline_es": "Dos cubos nunca suman otro cubo, pero tres sí pueden",
        "support_en": "But no two positive whole-number cubes add up to a third cube, even though three cubes can (3³ + 4³ + 5³ = 6³)",
        "support_es": "No obstante, la suma de dos cubos de números enteros positivos nunca da otro cubo, aunque con tres cubos sí se puede (3³ + 4³ + 5³ = 6³)",
    },
    "m02": {
        "headline_en": "How are the primes spread along the number line?",
        "headline_es": "¿Cómo se reparten los primos en la recta numérica?",
        "support_en": "Riemann asked how the primes are spread along the number line.",
        "support_es": "Bernhard Riemann se preguntó cómo están distribuidos los números primos a lo largo de la recta numérica.",
    },
    "m03": {
        "headline_en": "How many items before a pattern is unavoidable?",
        "headline_es": "¿Con cuántos objetos un patrón se vuelve inevitable?",
        "support_en": "The cap set problem asks how many items you can put together before an unwanted pattern becomes unavoidable.",
        "support_es": "¿cuántos objetos podemos reunir sin que un patrón no deseado se vuelva inevitable?",
    },
    "m04": {
        "headline_en": "How much must a messy set resemble a tidy grid?",
        "headline_es": "¿Qué tanto se parece el desorden a una cuadrícula?",
        "support_en": "This puzzle asks how closely a messy collection of points must resemble a tidy, organized grid.",
        "support_es": "Este acertijo pregunta qué tanto debe parecerse una colección desordenada de puntos a una cuadrícula ordenada.",
    },
    "m05": {
        "headline_en": "A helper line, and the rules apply again",
        "headline_es": "Una línea auxiliar y las reglas vuelven a servir",
        "support_en": "Sometimes the way forward is to add a helper line or point to the drawing, after which the rules you already have apply again.",
        "support_es": "A veces el camino es añadir una línea o un punto auxiliar al dibujo, y entonces las reglas que ya teníamos vuelven a servir.",
    },
    "m06": {
        "headline_en": "The shortest route between every pair of towns",
        "headline_es": "La ruta más corta entre cada par de ciudades",
        "support_en": "This research is about the shortest route between every pair of towns in a large road network.",
        "support_es": "Esta investigación trata de la ruta más corta entre cada par de ciudades en una red grande de caminos.",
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
        "support_es": "¿Te ha pasado que un suéter combina con tus pantalones bajo las lámparas de una tienda, pero desentona al salir al sol?",
    },
    "m09": {
        "headline_en": "Sliding each grain of sand along a straight path",
        "headline_es": "Deslizar cada grano de arena en línea recta",
        "support_en": "Optimal transport instead treats brightness or probability weight like fine sand and slides each grain along a straight path.",
        "support_es": "El transporte óptimo trata el peso de cada imagen como arena fina y desliza cada grano en línea recta.",
    },
    "m10": {
        "headline_en": "Can water cross a sponge from side to side?",
        "headline_es": "¿Puede el agua cruzar una esponja de lado a lado?",
        "support_en": "Hold a dry sponge toward light. Can water cross from side to side?",
        "support_es": "Sostén una esponja de cocina seca frente a una lámpara de escritorio. ¿Puede cruzar el agua de un lado al otro?",
    },
    "m11": {
        "headline_en": "How tightly can lines in every direction pack?",
        "headline_es": "¿Qué tanto se encogen agujas que apuntan a todos lados?",
        "support_en": "In three dimensions, this question asks how tightly you can pack lines pointing in every conceivable direction.",
        "support_es": "los matemáticos se preguntaron si en tres dimensiones este conjunto de agujas apuntando en todas direcciones podía encogerse en una superficie plana",
    },
    "m12": {
        "headline_en": "How can you trust a proof too long to read?",
        "headline_es": "¿Cómo confiar en una demostración demasiado larga?",
        "support_en": "How can you trust a proof too long to read without taking anyone on faith?",
        "support_es": "¿Cómo confiar en una demostración demasiado larga sin aceptarla por fe?",
    },
    "m13": {
        "headline_en": "For zero mistakes, skip the neighboring letters",
        "headline_es": "Para transmitir sin error, evita las letras vecinas",
        "support_en": "When you want zero mistakes, you must skip neighbors and pick letters that do not overlap at the receiver.",
        "support_es": (
            "Imagina un canal ruidoso donde cada letra enviada puede confundirse con sus letras vecinas.",
            "Si deseas transmitir sin un solo error, debes evitar vecinos contiguos.",
        ),
    },
    "m14": {
        "headline_en": "How tightly can you cram marbles into a room?",
        "headline_es": "¿Qué fracción de una sala puedes llenar con canicas?",
        "support_en": "Sphere packing asks how tightly you can cram identical marbles into a huge room without squashing any of them.",
        "support_es": "El empaquetamiento de esferas pregunta qué fracción de una sala enorme puedes llenar con canicas idénticas sin aplastarlas.",
    },
    "m15": {
        "headline_en": "Chaos has a size limit",
        "headline_es": "El desorden tiene un tamaño máximo",
        "support_en": "Chaos has a size limit: paint every link between enough dots in red or blue, and a single-color cluster of your chosen size will appear.",
        "support_es": "El desorden tiene un tamaño máximo: si pintas de rojo o azul cada enlace entre suficientes puntos, aparecerá un grupo de un solo color del tamaño elegido.",
    },
    "m16": {
        "headline_en": "How many numbers before an evenly spaced trio?",
        "headline_es": "¿Cuántos números caben sin un trío equiespaciado?",
        "support_en": "How many whole numbers from one up to a chosen ceiling can we keep without forming even a single evenly spaced trio?",
        "support_es": "¿Cuántos números desde uno hasta un tope elegido podemos conservar sin formar ni un solo trío equiespaciado?",
    },
    "m17": {
        "headline_en": "How many colors keep unit-spaced points apart?",
        "headline_es": "¿Cuántos colores separan puntos a distancia uno?",
        "support_en": "Seven hexagonal tiles narrower than one unit keep every matching pair farther apart, while finite unit-distance graphs push the floor to five colors.",
        "support_es": "Siete losetas hexagonales más estrechas que una unidad mantienen más lejos a cada par del mismo color, mientras grafos finitos de distancia unidad elevan el piso a cinco colores.",
    },
    "m18": {
        "headline_en": "Honeycomb pegs share more spans than squares",
        "headline_es": "Las clavijas en panal repiten más distancias",
        "support_en": "Thirty-seven pegs in a compact honeycomb patch share even more lengths than thirty-six pegs on a square grid, leaving fifteen spans instead of nineteen.",
        "support_es": "Treinta y siete clavijas en un parche de panal repiten más distancias que treinta y seis clavijas en una cuadrícula cuadrada, dejando quince tramos en vez de diecinueve.",
    },
    "m19": {
        "headline_en": "Hiding a marble in 768 dimensions of fog",
        "headline_es": "Ocultar una canica en 768 dimensiones de niebla",
        "support_en": "Picture a giant egg carton floating in 768 dimensions and hidden behind thick fog. Dropping a marble near a private grid point is fast, while recovering that specific valley from the foggy coordinates alone has resisted known quantum algorithms.",
        "support_es": "Imagina un enorme cartón de huevos en 768 dimensiones cubierto por una densa niebla. Soltar una canica cerca de un punto privado de la malla es fácil, pero recuperar ese valle específico desde las coordenadas con niebla ha resistido los algoritmos cuánticos conocidos.",
    },
    # ------------------------------------------------------------------ Open problems
    "b01": {
        "headline_en": "How many numbers fit before two sums collide?",
        "headline_es": "¿Cuántos números caben sin que choquen dos sumas?",
        "support_en": "what is the absolute maximum number of integers you can cram into a given interval without triggering a single sum collision?",
        "support_es": "cuántos números caben como máximo sin provocar un solo choque.",
    },
    "b02": {
        "headline_en": "The soil bacteria scientists cannot simply copy",
        "headline_es": "La bacteria que los científicos no logran imitar",
        "support_en": (
            "humble bacteria living quietly in ordinary garden soil",
            "Why can't human scientists simply copy the bacteria?",
        ),
        "support_es": "Los científicos no han podido imitar a la bacteria porque muchos electrones dentro de FeMoCo actúan en conjunto y su reacción completa sigue siendo muy difícil de calcular.",
    },
    "b03": {
        "headline_en": "The middle of a slab carries little stress",
        "headline_es": "El centro de la losa casi no trabaja",
        "support_en": "Inside a bending floor plate, concrete near the middle layer carries far less stress than concrete near the top and bottom surfaces.",
        "support_es": "En una losa a flexión, la capa central soporta mucho menos esfuerzo que las caras superior e inferior.",
    },
    "b04": {
        "headline_en": "Can a roof cool itself with zero electricity?",
        "headline_es": "¿Puede un techo enfriarse sin gastar electricidad?",
        "support_en": "In this linearized noon model, a roof surface reflecting ninety-seven percent of sunlight while radiating infrared heat to deep space stays five degrees cooler than outdoor air using zero electricity.",
        "support_es": "En este modelo linealizado al mediodía, una superficie que refleja el noventa y siete por ciento del sol e irradia calor infrarrojo al espacio queda cinco grados bajo el aire exterior sin gastar electricidad.",
    },
    "b05": {
        "headline_en": "Separating real nature from sensor clutter",
        "headline_es": "Descartar el ruido de los sensores, conservar la física",
        "support_en": "The core challenge of physics discovery is separating real nature from sensor clutter.",
        "support_es": (
            "mientras el ruido eléctrico de los sensores, la temperatura y la vibración agregan estática a cada lectura",
            "De este modo, el algoritmo descarta el ruido engañoso y conserva solo los términos fundamentales del fluido",
        ),
    },
    "b06": {
        "headline_en": "Proton and electron charges, equal and opposite",
        "headline_es": "Protón y electrón: cargas iguales y de signo opuesto",
        "support_en": "Yet the proton and electron charges are equal and opposite.",
        "support_es": "Un protón en el núcleo atómico contiene tres quarks con cargas fraccionarias de +2/3 o -1/3, mientras que un electrón orbita con carga -1, y ambas cargas se compensan con igual magnitud y signo opuesto.",
    },
    # ------------------------------------------------------------------ For makers: 3D tools
    "x01": {
        "headline_en": "A 3D model is a paper lantern of triangles",
        "headline_es": "Un modelo 3D: una linterna hueca de triángulos planos",
        "support_en": "Think of a digital three-dimensional model like a hollow paper lantern built from flat triangles.",
        "support_es": (
            "Imagina una linterna hueca armada con pequeños triángulos planos de cartulina.",
            "En geometría digital, esa cáscara continua se llama malla hermética.",
        ),
    },
    "x02": {
        "headline_en": "Designing a bracket like writing a recipe",
        "headline_es": "Diseñar un soporte como quien escribe una receta",
        "support_en": "Designing a metal bracket in code works much like writing a clear workshop recipe.",
        "support_es": "Diseñar un soporte metálico mediante código funciona como escribir una receta clara de taller.",
    },
    "x03": {
        "headline_en": "A vault kit for the small architecture studio",
        "headline_es": "Un kit de bóvedas para pequeños estudios de arquitectura",
        "support_en": "The Small Architecture Studio's Vault, Timber & Reciprocal Frame Kit: Equilibrium to Open CAD",
        "support_es": "El Kit de Bóvedas, Madera y Marcos Recíprocos para Pequeños Estudios de Arquitectura",
    },
    "x04": {
        "headline_en": "How simple creases turn a sheet into a facade",
        "headline_es": "Pliegues que convierten una hoja en una celosía rígida",
        "support_en": "Folding a flat sheet along zigzag creases turns a limp surface into a stiff corrugated shell.",
        "support_es": "Doblar una hoja plana en pliegues en zigzag convierte una superficie flexible en una carcasa corrugada rígida.",
    },
    "x05": {
        "headline_en": "Why a 3D print needs every seam closed",
        "headline_es": "Por qué una impresión 3D necesita cada arista sellada",
        "support_en": "Think of a digital part for a three-dimensional printer like a cardboard shell taped along every corner, where one open seam or flipped triangle leaves slicing software unable to separate solid interior from empty air.",
        "support_es": "Piensa en una pieza digital para impresión tridimensional como una maqueta de cartón sellada en cada arista, donde una unión abierta o un triángulo invertido impide distinguir el interior sólido del aire vacío.",
    },
    "x06": {
        "headline_en": "The tunnel that turns a block into a resonator",
        "headline_es": "El túnel que convierte un bloque en un resonador",
        "support_en": "Piercing a solid block with one straight tunnel turns its surface from a sphere into a torus for resonator cells.",
        "support_es": "Perforar un bloque macizo con un túnel recto convierte su superficie de una esfera en un toro para celdas de resonador.",
    },
    "x07": {
        "headline_en": "Wrapping a basketball in flat paper triangles",
        "headline_es": "Envolver un balón con triángulos planos de papel",
        "support_en": "Imagine wrapping a basketball with flat paper triangles taped neatly edge to edge.",
        "support_es": "Imagina envolver un balón con pequeños triángulos planos de papel pegados cuidadosamente borde con borde.",
    },
    "x08": {
        "headline_en": "Why a watertight 3D file can still tip over",
        "headline_es": "Un archivo 3D sin huecos, y aun así la pieza se cae",
        "support_en": "A three-dimensional computer file can be completely watertight, free of holes, and still fall flat on its face the moment you set the physical object on a table.",
        "support_es": "un archivo tridimensional puede estar completamente cerrado, sin huecos en su malla, y aun así caerse de frente al colocar la pieza física sobre una mesa.",
    },
}


def headline(slug: str) -> tuple[str, str] | None:
    """(English, es-MX) headline for an in-scope essay, or None for a page that keeps its own title."""
    entry = HEADLINES.get(slug)
    return (entry["headline_en"], entry["headline_es"]) if entry else None


def supports(slug: str, lang: str) -> tuple[str, ...]:
    """Every quote that supports an essay's headline in one language ("en" or "es"), as a tuple."""
    value = HEADLINES[slug][f"support_{lang}"]
    return (value,) if isinstance(value, str) else tuple(value)
