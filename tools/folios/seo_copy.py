"""Search titles and descriptions for every Informatico.ai page, in English and Mexican Spanish.

Written by hand, one entry per essay, so search results show a whole idea instead of a fragment
cut at a fixed width (council SEO review, 2026-11-04). Each entry restates the essay's own title and
subtitle in plain words: no new claims, numbers only where the essay states them, no formulas.

Budgets, checked by tests/test_informatico_seo.py:
  - title: at most 53 characters, so "<title> | Informatico.ai" stays within 70;
  - description: 110 to 158 characters, one or two whole sentences ending with a period.
"""

from __future__ import annotations

BRAND = "Informatico.ai"

# slug -> (title_en, description_en, title_es, description_es)
FOLIO_SEO: dict[str, tuple[str, str, str, str]] = {
    # ---- Pillar I: Civil Engineering & Construction
    "e01": (
        "Stokes–Brinkman Flow in Porous Materials",
        "How viscous shear and Darcy drag balance over the Brinkman screening length in porous limestone and mortars, with a lattice percolation model.",
        "Flujo de Stokes–Brinkman en Materiales Porosos",
        "Cómo se equilibran el cortante viscoso y el arrastre de Darcy sobre la longitud de Brinkman en caliza porosa y morteros, con un modelo de percolación.",
    ),
    "e02": (
        "Herschel–Bulkley Rheology of Pumped Concrete",
        "How the yield-stress rheology of Bingham, Herschel and Bulkley describes pipe pressure, a central plug core and the risk of blockage when pumping concrete.",
        "Reología de Herschel–Bulkley del Concreto Bombeado",
        "Cómo la reología con esfuerzo de fluencia de Bingham, Herschel y Bulkley describe la presión en la tubería, el tapón central y el riesgo de bloqueo.",
    ),
    "e03": (
        "Acoustic Metamaterials: Helmholtz Sound Absorbers",
        "An explanatory model of coiled Helmholtz resonators and viscothermal tube losses in thin acoustic panels; explanation only, not a design method.",
        "Metamateriales Acústicos: Absorbedores de Helmholtz",
        "Modelo explicativo de resonadores enrollados de Helmholtz y pérdidas viscotérmicas en paneles delgados; explicación, no método de diseño.",
    ),
    "e04": (
        "Counter-Current Enthalpy Recovery Exchangers",
        "How membrane exchangers move heat and water vapor between exhaust and supply air, with model values of 88.2% sensible and 79.4% latent effectiveness.",
        "Recuperadores de Entalpía a Contracorriente",
        "Cómo los intercambiadores de membrana mueven calor y vapor entre el aire de extracción y el de suministro, con valores de modelo de 88.2% y 79.4%.",
    ),
    "e05": (
        "Terzaghi Soil Mechanics and CFA Deep Foundations",
        "An explanatory model of Karl Terzaghi's effective stress, consolidation, and continuous flight auger piles; explanation only, not a design method.",
        "Mecánica de Suelos de Terzaghi y Pilotes CFA",
        "Modelo explicativo del esfuerzo efectivo y la consolidación de Karl Terzaghi con pilotes de barrena continua CFA; explicación, no método de diseño.",
    ),
    "e06": (
        "Nonlinear Structural Dynamics and Seismic Isolation",
        "An explanatory model of Biot's earthquake spectra and lead-rubber seismic isolation for hospitals and laboratories; explanation only, not a design method.",
        "Dinámica Estructural No Lineal y Aislamiento Sísmico",
        "Modelo explicativo de los espectros sísmicos de Biot y el aislamiento con apoyos de plomo y caucho; explicación, no método de diseño.",
    ),
    "e07": (
        "Suspension Bridge Flutter and Scanlan Derivatives",
        "How Robert Scanlan's flutter derivatives describe wind forces on bridge decks, and how physics-informed neural networks might read stresses from few sensors.",
        "Flameo de Puentes Colgantes y Derivadas de Scanlan",
        "Cómo las derivadas de flameo de Robert Scanlan describen el viento sobre tableros de puentes, y cómo redes PINN podrían leer esfuerzos con pocos sensores.",
    ),
    "e08": (
        "EPB Tunnel Boring Machines and Settlement Troughs",
        "How the Peck–Mair Gaussian settlement trough models ground movement above city tunnels, with a graph-twin proposal; an explanation, not a design method.",
        "Tuneladoras EPB y Cubetas de Asentamiento",
        "Cómo la cubeta gaussiana de Peck y Mair modela el asentamiento sobre túneles urbanos y una propuesta con redes de grafos; explicación, no método de diseño.",
    ),
    "e09": (
        "Self-Healing Concrete: Bacterial and Crystalline",
        "How Bacillus spores (via calcite) and crystalline admixtures may seal concrete microcracks; an explanation, not a design method.",
        "Concreto Autocurativo Bacteriano y Cristalino",
        "Cómo esporas de Bacillus (con calcita) y aditivos cristalinos pueden sellar microfisuras en concreto; explicación, no método de diseño.",
    ),
    "e10": (
        "3D Concrete Printing: Extrusion and Buildability",
        "How Roussel's thixotropic build-up and Suiker's buckling analysis frame 3D concrete printing without formwork; an explanation, not a design method.",
        "Impresión 3D de Concreto: Extrusión e Imprimibilidad",
        "Cómo la tixotropía de Roussel y el pandeo de Suiker enmarcan la impresión 3D de concreto sin cimbra; una explicación, no un método de diseño.",
    ),
    "e11": (
        "SIMP Topology Optimization and Inerter Damping",
        "How SIMP topology optimization and Michell trusses could lighten floor slabs and flywheel inerters add inertia; explanation, not a design method.",
        "Optimización Topológica SIMP y Amortiguador Inerter",
        "Cómo la optimización SIMP y las armaduras de Michell podrían aligerar losas e inerters de volante aportar inercia; explicación, no método de diseño.",
    ),
    "e12": (
        "RISC-V Silicon and Firefly Grid Control Barriers",
        "How Control Barrier Functions and firefly-style phase-locking steady a model grid, with RISC-V proof precedents; explanation, not a design method.",
        "Silicio RISC-V y Barreras de Control en la Red",
        "Cómo las funciones de barrera y la sincronización tipo luciérnaga estabilizan un modelo de red con precedentes RISC-V; explicación, no método de diseño.",
    ),
    "e13": (
        "Biot 3D Poroelasticity and Fault Slip Margin",
        "How Biot consolidation, Skempton pore-pressure coupling and Mohr-Coulomb friction frame fault slip risk during geologic carbon dioxide storage, in a model.",
        "Poroelasticidad de Biot y Deslizamiento de Fallas",
        "Cómo la consolidación de Biot, el acoplamiento de Skempton y la fricción de Mohr-Coulomb acotan el deslizamiento de fallas al inyectar CO2, en un modelo.",
    ),
    "e14": (
        "Unsaturated Suction Stress and Slope Instability",
        "How van Genuchten retention, Mualem permeability and Lu-Godt-Wu suction stress model rainfall-induced slope collapse in silty loam and sand.",
        "Succión en Suelos No Saturados y Laderas",
        "Cómo la retención de van Genuchten, la permeabilidad de Mualem y el esfuerzo de succión de Lu-Godt-Wu modelan fallas de ladera por lluvia.",
    ),
    "e15": (
        "Quasi-Brittle Concrete Size Effect Scaling",
        "How Hillerborg's process zone and Bazant's Size Effect Law explain why deep concrete girders carry less nominal stress than small test beams.",
        "Efecto de Tamaño y Fractura en Concreto",
        "Cómo la zona de proceso de Hillerborg y la ley de Bažant explican por qué vigas profundas de concreto fallan a menor esfuerzo que probetas chicas.",
    ),
    "e16": (
        "Bridge Pier Local Scour and Flood Time Lag",
        "How Shields sediment threshold, Sheppard-Melville equilibrium scour and Melville-Chiew flood time lag model craters around river bridge piers.",
        "Socavación en Pilas de Puente y Avenidas",
        "Cómo el umbral de Shields, la socavación de Sheppard-Melville y el factor temporal de Melville-Chiew modelan fosas en pilas de puentes fluviales.",
    ),
    "e17": (
        "Marine Concrete Chloride Diffusion & Aging",
        "How time-integrated Fickian diffusion and aging exponents model salt ingress toward concrete steel bars; an explanation, not a design method.",
        "Difusión de Cloruros en Concreto Marino",
        "Cómo la difusión fickiana integrada en el tiempo modela el ingreso de sal hacia el acero del concreto; una explicación, no un método de diseño.",
    ),
    "e18": (
        "Heat Pump Efficiency and the Carnot Floor",
        "How close a home heat pump comes to the least electricity physics allows, and why its biggest loss depends on which one you fix first.",
        "Bombas de Calor y el Piso de Carnot",
        "Qué tan cerca está una bomba de calor del mínimo de electricidad que permite la física, y por qué su mayor pérdida depende del orden de arreglo.",
    ),
    # ---- Pillar II: Architecture
    "a01": (
        "Funicular Thrust Surfaces in Stone and Timber Shells",
        "How a compression-only stone vault stands when its thrust line stays inside the masonry, with a middle-third check and a modeled springer node.",
        "Superficies Funiculares de Empuje en Bóvedas",
        "Cómo se sostiene una bóveda de piedra a compresión pura cuando su línea de empuje queda dentro de la mampostería, con revisión del tercio medio.",
    ),
    "a02": (
        "Reciprocal Timber Gridshells (Nexorades)",
        "How bolt-free reciprocal timber frames, where each beam rests on its neighbor, turn shell thrust into local bending and span large roofs with short pieces.",
        "Retículas Recíprocas de Madera (Nexorades)",
        "Cómo los entramados recíprocos de madera sin herrajes, donde cada viga descansa sobre su vecina, cubren grandes claros con piezas cortas.",
    ),
    "a03": (
        "Double-Skin Facades and Buoyancy Stack Ventilation",
        "How the thermosiphon stack effect and solar shading inside multi-story ventilated glass cavities could reduce cooling loads, in a stack-draft model.",
        "Fachadas de Doble Piel y Ventilación por Flotabilidad",
        "Cómo el efecto chimenea por termosifón y el control solar en cavidades acristaladas ventiladas podrían reducir cargas de enfriamiento, en un modelo de tiro.",
    ),
    "a04": (
        "Archigram Plug-In Frames & Gerberette Lever Statics",
        "An explanatory model from Archigram's 1964 plug-in drawings to Centre Pompidou cast-steel gerberette levers and shearing layers; not a design method.",
        "Marcos Plug-In de Archigram y Palanca Gerberette",
        "Modelo explicativo de los dibujos enchufables de Archigram a la palanca gerberette del Centro Pompidou y capas de cambio; no es método de diseño.",
    ),
    "a05": (
        "Room Acoustics: Sabine–Eyring Reverberation",
        "An explanatory model of Sabine and Eyring reverberation decay and Manfred Schroeder prime-sequence coffers; explanation only, not a design method.",
        "Acústica de Salas: Reverberación de Sabine–Eyring",
        "Modelo explicativo de reverberación de Sabine y Eyring con casetones de números primos de Manfred Schroeder; explicación, no método de diseño.",
    ),
    "a06": (
        "Net-Zero Water and Greywater Constructed Wetlands",
        "An explanatory model of reed-bed greywater filtration paired with indoor 60 °C recirculation and UV-C; explanation only, not a design method.",
        "Agua Neta Cero y Humedales Construidos",
        "Modelo explicativo de filtración de aguas grises en carrizales con recirculación a 60 °C y UV-C interior; explicación, no método de diseño.",
    ),
    "a07": (
        "Luis Barragán's Chromatic Tectonics",
        "How Luis Barragán, with Chucho Reyes Ferreira, worked with saturated color and Mexican sunlight, and how Josef Albers taught color relativity.",
        "Tectónica Cromática de Luis Barragán",
        "Cómo Luis Barragán, con Chucho Reyes Ferreira, trabajó con color saturado y luz de México, y cómo Josef Albers enseñó la relatividad del color.",
    ),
    "a08": (
        "Radiative Sky-Cooling Roofs and Phase-Change Walls",
        "Explanatory building-physics model of daytime 8–13 μm radiative sky-cooling roofs and phase-change envelopes; not a roof or HVAC design method.",
        "Techos de Enfriamiento Radiativo y Cambio de Fase",
        "Modelo explicativo de enfriamiento radiativo diurno en la ventana de 8–13 μm y cambio de fase; no es método de diseño de cubiertas ni climatización.",
    ),
    "a09": (
        "Hygroscopic Programmable Timber Skins",
        "An explanatory model adapting Timoshenko's bilayer curvature formula to humidity-bent wood skins; explanation only, not a structural design method.",
        "Pieles Programables de Madera Higroscópica",
        "Modelo explicativo que adapta la curvatura bicapa de Timoshenko a pieles de madera que se curvan con la humedad; no es método de diseño estructural.",
    ),
    "a10": (
        "Miura-Ori Origami Deployable Facades",
        "An explanatory model of Koryo Miura's fold, Schenk and Guest's negative Poisson ratio, and adaptive solar screens; not a facade design method.",
        "Fachadas Desplegables de Origami Miura-Ori",
        "Modelo explicativo del pliegue de Koryo Miura, la razón de Poisson negativa de Schenk y Guest y celosías solares; no es método de diseño.",
    ),
    "a11": (
        "3D Polyhedral Graphic Statics and Stone Vaults",
        "An explanatory model of 2D Airy stress surfaces, 3D reciprocal force polyhedra, and exterior sky cooling; not a structural design method.",
        "Estática Gráfica Poliédrica 3D y Bóvedas de Piedra",
        "Modelo explicativo de superficies de Airy 2D, poliedros recíprocos 3D y enfriamiento radiativo exterior; no es un método de diseño estructural.",
    ),
    "a12": (
        "Tensegrity Cable Domes and Sky-Cooling Canopies",
        "An explanatory model pairing floating-compression tensegrity frameworks with an untested radiative sky-cooling roof calculation; not a design method.",
        "Domos de Tensegridad y Cubiertas de Enfriamiento",
        "Modelo explicativo que combina marcos de tensegridad en tensión con un cálculo hipotético de enfriamiento radiativo exterior; no es método de diseño.",
    ),
    "a13": (
        "Heinz Isler's Thin-Shell Domes and Buckling",
        "How inverted hanging cloth shapes compression concrete shells, and why inward dimples govern buckling. An explanation, not a design method.",
        "Domos Delgados de Heinz Isler y Pandeo Elástico",
        "Cómo una tela colgada invertida da forma a cáscaras en compresión, y por qué las abolladuras reducen el pandeo. Explicación, no método de diseño.",
    ),
    "a14": (
        "Felix Candela's Hypar Shells and Membrane Shear",
        "How straight timber boards form doubly curved hyperbolic paraboloid concrete umbrellas, and where Pucher's pure-shear model reaches its edge limits.",
        "Cascarones Reglados de Félix Candela y Cortante",
        "Cómo tablas rectas cimbran paraguas de concreto en paraboloide hiperbólico, y dónde el modelo de cortante de Pucher encuentra su límite de borde.",
    ),
    "a15": (
        "Cable Nets and the Force Density Method",
        "How fixing each cable's force per meter turns a tension net's hanging shape into linear equations, worked on a model net. An explanation, not a design method.",
        "Redes de Cables y Densidad de Fuerzas",
        "Cómo fijar la fuerza por metro de cada cable vuelve lineal la forma colgante de una red a tensión, con una red modelo. Explicación, no método de diseño.",
    ),
    "a16": (
        "Dynamic Relaxation for Cable Nets",
        "How a cable net's shape is found by letting it settle, with kinetic damping and a time-step limit, worked on a model net. An explanation, not a design method.",
        "Relajación Dinámica de Redes de Cables",
        "Cómo se encuentra la forma de una red de cables dejándola asentarse, con amortiguamiento cinético y un límite de paso. Explicación, no método de diseño.",
    ),
    "a17": (
        "Elastic Timber Gridshells and Interlayer Slip",
        "How thin timber laths bend onto a curved dome while sliding freely and stiffen after shear blocks clamp the layers; an explanation, not a design method.",
        "Retículas Elásticas de Madera y Bloques",
        "Cómo tiras delgadas de madera se curvan en domo deslizando libremente y se rigidizan al trabar bloques de cortante; explicación, no método de diseño.",
    ),
    "a18": (
        "Shaded Courtyard Streets vs. Glass Avenues",
        "How street-canyon aspect ratio, matte walls, mirror down-bounce and night sky view shape pedestrian radiant heat; an explanation, not a design method.",
        "Calles de Patio Encaladas vs. Avenidas Vítreas",
        "Cómo la proporción del cañón urbano, los muros mates, el rebote espejo y la visión de cielo rigen el calor radiante; explicación, no método de diseño.",
    ),
    "a19": (
        "Woven Bamboo and Timber Wind Joints and Ductile Fuses",
        "How woven lashings and slender pins flex in wind gusts before hollow bamboo culms split, in a simplified frame model; explanation, not a design method.",
        "Juntas Tejidas de Bambú y Madera ante el Viento",
        "Cómo los amarres tejidos y pasadores esbeltos ceden ante ráfagas antes de rajar el bambú hueco, en un modelo de marco; explicación, no método de diseño.",
    ),
    # ---- Pillar III: Physics
    "p01": (
        "Fluctuation–Dissipation and Allosteric Gating Energy",
        "How Keizer's fluctuation theory, Harada–Sasa dissipation and Hill cycle diagrams quantify the energy efficiency of ABC-transporter gating cycles.",
        "Fluctuación–Disipación y Energética Alostérica",
        "Cómo la teoría de fluctuaciones de Keizer, la disipación de Harada–Sasa y los diagramas de Hill cuantifican la eficiencia de los transportadores ABC.",
    ),
    "p02": (
        "Active Matter: Ciliary Metachronal Waves",
        "How low-Reynolds-number hydrodynamics and Kuramoto phase-lag synchronization make carpets of airway cilia beat in waves that move fluid together.",
        "Materia Activa: Ondas Metacrónicas Ciliares",
        "Cómo la hidrodinámica a bajo número de Reynolds y la sincronización de Kuramoto hacen que los cilios de las vías respiratorias latan en ondas coordinadas.",
    ),
    "p03": (
        "Mucin Hydrogel Rheology and Anomalous Subdiffusion",
        "How Carreau–Yasuda shear-thinning, reptation and anomalous subdiffusion describe the way gene-delivery nanoparticles move through the airway mucus mesh.",
        "Reología de Hidrogeles de Mucina y Subdifusión",
        "Cómo el adelgazamiento por corte de Carreau–Yasuda, la reptación y la subdifusión anómala describen a las nanopartículas en la malla de moco bronquial.",
    ),
    "p04": (
        "Electrokinetics of Airway Surface Hydration",
        "How ideal Donnan osmotic pressure, semi-dilute brush scaling and solute flux enter a teaching model of airway surface hydration.",
        "Electrocinética de la Hidratación de Vías Aéreas",
        "Cómo la presión osmótica de Donnan, el cepillo periciliar y el flujo de soluto entran en un modelo educativo de hidratación bronquial.",
    ),
    "p05": (
        "Quantum Tunneling: WKB Barrier Penetration",
        "How Gamow's WKB barrier integral, Bell's parabolic tunneling factor, and Marcus reorganization frame hydrogen and deuterium transfer.",
        "Tunelamiento Cuántico: Barreras WKB",
        "Cómo la integral WKB de Gamow, el factor parabólico de Bell y la reorganización de Marcus enmarcan la transferencia de hidrógeno y deuterio.",
    ),
    "p06": (
        "de Gennes Polymer Reptation in Entangled Gels",
        "How Pierre-Gilles de Gennes's tube model and Doi–Edwards relaxation describe the way long chains, such as a 4.5 kb mRNA, slither through entangled gels.",
        "Reptación de Polímeros de de Gennes en Geles",
        "Cómo el modelo de tubo de de Gennes y la relajación de Doi–Edwards describen el avance reptante de cadenas largas, como un ARNm de 4.5 kb, en geles.",
    ),
    "p07": (
        "Formula 1 Ground-Effect Venturi Aerodynamics",
        "How underfloor Venturi tunnels, edge vortices and the 2026 FIA active aerodynamics rules balance downforce against porpoising in Formula 1 cars.",
        "Aerodinámica Venturi de Efecto Suelo en Fórmula 1",
        "Cómo los túneles Venturi bajo el piso, los vórtices de borde y la aerodinámica activa FIA 2026 equilibran la carga aerodinámica frente al porpoising.",
    ),
    "p08": (
        "The Wave Physics of Color",
        "How light waves between 380 and 780 nm make pearlescent car paint shift color with angle, while Luis Barragán's lime walls keep a calm, steady hue.",
        "La Física Ondulatoria del Color",
        "Cómo las ondas de luz entre 380 y 780 nm hacen que la pintura perlada cambie de color con el ángulo, mientras los muros de cal de Barragán mantienen su tono.",
    ),
    "p09": (
        "Electrohydrodynamic Taylor Cones and Aerosols",
        "How Sir Geoffrey Taylor's 49.3° equilibrium cone and the Rayleigh charge limit govern electrospray, a way to turn a liquid into a fine aerosol.",
        "Conos de Taylor Electrohidrodinámicos y Aerosoles",
        "Cómo el cono de equilibrio de 49.3° de Sir Geoffrey Taylor y el límite de carga de Rayleigh gobiernan el electrospray para generar aerosoles finos.",
    ),
    "p10": (
        "Topological Photonics and Chern Numbers",
        "How Haldane and Raghu's Berry curvature and integer Chern numbers can route light around sharp defects with no backscatter, in an illustrative model.",
        "Fotónica Topológica y Números de Chern",
        "Cómo la curvatura de Berry de Haldane y Raghu y los números de Chern pueden guiar la luz alrededor de defectos sin retrodispersión, en un modelo ilustrativo.",
    ),
    "p11": (
        "Surface-Code Quantum Computing and FeMoCo",
        "How surface-code parity checks in Stim and PySCF quantum simulation could one day inform the search for ambient-temperature nitrogen fertilizer.",
        "Códigos de Superficie Cuánticos y FeMoCo",
        "Cómo los chequeos de paridad del código de superficie en Stim y la simulación en PySCF podrían informar la búsqueda de fertilizante a temperatura ambiente.",
    ),
    "p12": (
        "Hilbert's Sixth Problem: Atoms to Navier–Stokes",
        "How Yu Deng, Zaher Hani and Xiao Ma report, in preprints, a derivation of the incompressible Navier–Stokes equations from colliding Newtonian spheres.",
        "El Sexto Problema de Hilbert: Átomos a Navier–Stokes",
        "Cómo Yu Deng, Zaher Hani y Xiao Ma reportan, en preprints, una derivación de las ecuaciones de Navier–Stokes incompresibles a partir de esferas newtonianas.",
    ),
    "p13": (
        "Neural Weather Surrogates and Conservation Drift",
        "How neural weather models race ahead of grid solvers, where chained rollouts blur storms, and why checking energy and enstrophy catches hidden drift.",
        "Sustitutos Neuronales del Tiempo y Deriva Física",
        "Cómo los modelos neuronales aceleran el pronóstico frente a mallas, dónde difuminan tormentas y por qué vigilar energía y enstrofía atrapa la deriva.",
    ),
    # ---- Pillar IV: Mathematics
    "m01": (
        "Fermat's Last Theorem and a Public Lean 4 Repository",
        "A reading of the Taylor–Wiles patching argument behind Fermat's Last Theorem and of a public Lean 4 repository whose README says it formalises the proof.",
        "Último Teorema de Fermat y un Repositorio en Lean 4",
        "Una lectura del parchado de Taylor–Wiles detrás del Último Teorema de Fermat y de un repositorio público en Lean 4 que, según su README, formaliza la prueba.",
    ),
    "m02": (
        "Riemann Zeta Zero-Density Estimates",
        "Classical zero-density estimates for the Riemann zeta function, and what a public Lean 4 repository README states about a recent critical-line result.",
        "Densidad de Ceros de la Función Zeta de Riemann",
        "Estimaciones clásicas de densidad de ceros de la función zeta de Riemann y lo que afirma el README de un repositorio en Lean 4 sobre un resultado reciente.",
    ),
    "m03": (
        "Cap Sets, FunSearch and AlphaEvolve",
        "What Google DeepMind's FunSearch and AlphaEvolve papers report: a 512-point cap set in eight dimensions and 48 products for 4×4 complex matrices.",
        "Conjuntos Cap, FunSearch y AlphaEvolve",
        "Lo que reportan FunSearch y AlphaEvolve de Google DeepMind: un conjunto cap de 512 puntos en ocho dimensiones y 48 productos para matrices complejas 4×4.",
    ),
    "m04": (
        "Polynomial Freiman–Ruzsa and the Magma Graph",
        "How Gowers, Green, Manners and Tao settled PFR in characteristic 2 by entropy, with public Lean 4 projects around it and 4,694 magma laws.",
        "Freiman–Ruzsa Polinomial y el Grafo de Magmas",
        "Cómo Gowers, Green, Manners y Tao resolvieron PFR en característica 2 con entropía, con proyectos públicos en Lean 4 a su alrededor y 4,694 leyes de magmas.",
    ),
    "m05": (
        "AlphaGeometry 2: Neuro-Symbolic Deductive Search",
        "How AlphaGeometry pairs a symbolic deduction engine with a neural model that proposes auxiliary points, as reported in Nature and in an AlphaGeometry2 report.",
        "AlphaGeometry 2: Búsqueda Deductiva Neuro-Simbólica",
        "Cómo AlphaGeometry une un motor deductivo simbólico con un modelo neuronal que propone puntos auxiliares, según Nature y un informe sobre AlphaGeometry2.",
    ),
    "m06": (
        "Fine-Grained Complexity and Process Supervision",
        "Ryan Williams's circuit-complexity algorithm for all-pairs shortest paths, a repository's statement on 3SUM and APSP, and step-level process supervision.",
        "Complejidad de Grano Fino y Supervisión de Procesos",
        "El algoritmo de Ryan Williams para caminos más cortos entre todos los pares, lo que afirma un repositorio sobre 3SUM y APSP, y la supervisión por pasos.",
    ),
    "m07": (
        "Pontryagin Hybrid Energy Control & Neural Operators",
        "How Pontryagin's Maximum Principle models hybrid boost pacing on a finite battery, with neural flow surrogates proposed in a teaching model.",
        "Control Óptimo de Energía en F1: Pontryagin",
        "Cómo el Principio del Máximo de Pontryagin modela el reparto de impulso híbrido con batería finita y sustitutos neuronales propuestos.",
    ),
    "m08": (
        "The Riemannian Geometry of Color Perception",
        "How Grassmann's linear color matching creates metamers, and how a curved metric of the kind Schrödinger proposed in 1920 defines hue paths, in a model.",
        "Geometría Riemanniana de la Percepción del Color",
        "Cómo la mezcla lineal de colores de Grassmann crea metámeros, y cómo una métrica curva como la de Schrödinger (1920) traza caminos entre tonos, en un modelo.",
    ),
    "m09": (
        "Monge–Kantorovich Optimal Transport",
        "How Benamou and Brenier recast Wasserstein-2 optimal transport as a fluid flow of least kinetic energy, with Sinkhorn scaling in an illustrative model.",
        "Transporte Óptimo de Monge–Kantorovich",
        "Cómo Benamou y Brenier replantearon el transporte óptimo Wasserstein-2 como un flujo de mínima energía cinética, con Sinkhorn en un modelo ilustrativo.",
    ),
    "m10": (
        "Persistent Homology and Percolating Pores",
        "Explanatory model—not a design or clinical method—of persistent homology across scales, with fixed illustrative Betti barcodes.",
        "Homología Persistente y Poros Percolantes",
        "Modelo explicativo—no método de diseño ni guía clínica—de homología persistente entre escalas, con barras de Betti ilustrativas fijas.",
    ),
    "m11": (
        "The 3D Kakeya Conjecture and Riemann Zero Bounds",
        "Hong Wang and Joshua Zahl's preprint on 3D Kakeya sets and Guth and Maynard's zero-density estimate, two separate results read side by side.",
        "La Conjetura de Kakeya 3D y los Ceros de Riemann",
        "El preprint de Hong Wang y Joshua Zahl sobre Kakeya en 3D y la estimación de densidad de ceros de Guth y Maynard, dos resultados independientes.",
    ),
    "m12": (
        "Reading a Machine-Checked Proof",
        "How to inspect a Lean 4 proof too long to read: six concrete moves, what the 2026 Fermat formalization did, and who built the foundation.",
        "Cómo leer una demostración verificada por máquina",
        "Cómo revisar una demostración en Lean 4 demasiado larga para leerla: seis pasos concretos, lo que hizo la formalización de Fermat y sus autores.",
    ),
    "m13": (
        "Shannon Zero-Error Graph Capacity and Lovász Theta",
        "How Shannon zero-error block codes, Lovász's theta umbrella and Haemers's rank bound meet on odd cycles, with the seven-cycle limit still open.",
        "Capacidad de Error Cero de Shannon y Theta de Lovász",
        "Cómo los códigos sin error de Shannon, el paraguas de Lovász y el rango de Haemers se cruzan en ciclos impares, con la brecha del ciclo de siete abierta.",
    ),
    "m14": (
        "Sphere Packing, Cohn–Elkies Bounds & Open Gaps",
        "How Cohn–Elkies Fourier linear programming, Viazovska modular functions in dimensions 8 and 24, and Laguerre bounds meet open gaps in dimension four.",
        "Empaquetamiento de Esferas y Cotas Cohn–Elkies",
        "Cómo la programación lineal de Cohn–Elkies, las funciones modulares en dimensiones 8 y 24 y las cotas de Laguerre rodean la brecha de dimensión cuatro.",
    ),
    "m15": (
        "Diagonal Ramsey Numbers & the Book Algorithm",
        "How Paley quadratic residues, Erdős random coin-flip floors and the 2026 book algorithm frame diagonal Ramsey numbers, with R(5, 5) open in [43, 46].",
        "Números de Ramsey Diagonales y Algoritmo del Libro",
        "Cómo los residuos de Paley, los pisos aleatorios de Erdős y el algoritmo del libro de 2026 acotan los números de Ramsey, con R(5, 5) en [43, 46].",
    ),
    "m16": (
        "Three-Term Progressions & Behrend Spheres",
        "How Felix Behrend's curved high-dimensional shells, Klaus Roth's circle method and Kelley–Meka sifting bound sets free of three-term progressions.",
        "Progresiones de Tres Términos y Esferas",
        "Cómo los cascarones esféricos de Behrend, el método del círculo de Roth y el cribado de Kelley y Meka acotan conjuntos sin progresiones de tres términos.",
    ),
    "m17": (
        "Chromatic Number of the Plane & Moser Spindles",
        "How the seven-vertex Moser spindle, a seven-color hexagonal tiling and finite five-chromatic graphs frame the open Hadwiger–Nelson window.",
        "Número Cromático del Plano y Husos de Moser",
        "Cómo el huso de Moser de siete vértices, un mosaico hexagonal de siete colores y grafos finitos de cinco colores acotan la ventana de Hadwiger–Nelson.",
    ),
    "m18": (
        "Distinct Distances in the Plane & Lattice Bounds",
        "How square and hexagonal lattices, crossing-number incidences and rigid-motion line lifts in space frame the Erdős distinct distances problem.",
        "Distancias Distintas en el Plano y Redes",
        "Cómo las redes cuadradas y hexagonales, los cruces de grafos y los levantamientos de líneas en el espacio acotan las distancias de Erdős.",
    ),
    "m19": (
        "Post-Quantum Lattice Cryptography & ML-KEM",
        "How NIST FIPS 203 hides secret vectors inside 768-dimensional polynomial lattices with small binomial noise to resist quantum period-finding.",
        "Criptografía post-cuántica en retículos y ML-KEM",
        "Cómo NIST FIPS 203 oculta vectores secretos en retículos polinomiales de 768 dimensiones con ruido binomial pequeño frente a ataques cuánticos.",
    ),
}

# pillar -> (title_en, description_en, title_es, description_es); titles are complete (brand included).
PILLAR_SEO: dict[str, tuple[str, str, str, str]] = {
    "latest": (
        "Latest Essays, Newest First | Informatico.ai",
        "Every essay in the order it was published, newest first, across engineering, architecture, physics and mathematics, in English and Spanish.",
        "Lo nuevo: ensayos recientes | Informatico.ai",
        "Todos los ensayos en el orden en que se publicaron, del más nuevo al más antiguo: ingeniería, arquitectura, física y matemáticas.",
    ),
    "specials": (
        "Specials: Cars, a Basilica and Time | Informatico.ai",
        "Features built one at a time: the Sagrada Família, the Golf GTI, the MINI JCW and a step-by-step series on time and gravity, each with live models.",
        "Especiales: autos, una basílica y el tiempo | Informatico.ai",
        "Páginas hechas una por una: la Sagrada Família, el Golf GTI, el MINI JCW y una serie paso a paso sobre tiempo y gravedad, con modelos interactivos.",
    ),
    "engineering": (
        "Civil Engineering & Construction Essays | Informatico.ai",
        "Eighteen interactive essays on civil engineering and construction: concrete pumping, 3D printing, bridges, tunnel boring machines and geomechanics.",
        "Ensayos de Ingeniería Civil y Construcción | Informatico.ai",
        "Dieciocho ensayos interactivos de ingeniería civil y construcción: bombeo e impresión 3D de concreto, puentes, tuneladoras y geomecánica.",
    ),
    "architecture": (
        "Architecture Essays: Vaults, Color & Facades | Informatico.ai",
        "Nineteen interactive essays on architecture: stone vaults, timber gridshells, thin concrete shells, Barragán's color and radiative sky-cooling roofs.",
        "Ensayos de Arquitectura: Bóvedas, Color y Fachadas | Informatico.ai",
        "Diecinueve ensayos interactivos de arquitectura: bóvedas de piedra, retículas, cascarones delgados, color de Barragán y techos de enfriamiento pasivo.",
    ),
    "physics": (
        "Physics Essays: F1 Aero, Color & Waves | Informatico.ai",
        "Thirteen interactive essays on physics: Formula 1 aerodynamics, color waves, cilia and mucus, Taylor cones, photonics and neural weather surrogates.",
        "Ensayos de Física: Aerodinámica F1, Color y Ondas | Informatico.ai",
        "Trece ensayos interactivos de física: aerodinámica F1, ondas de color, cilios y moco, conos de Taylor, fotónica y sustitutos neuronales del tiempo.",
    ),
    "math": (
        "Mathematics Essays: Lean 4 Repositories & More | Informatico.ai",
        "Nineteen interactive essays on mathematics: Fermat's Last Theorem, diagonal Ramsey bounds, Behrend progression spheres, sphere packing and ML-KEM.",
        "Ensayos de Matemáticas: Repositorios Lean 4 y Más | Informatico.ai",
        "Diecinueve ensayos interactivos de matemáticas: Último Teorema de Fermat, números de Ramsey, esferas de Behrend, empaquetamiento de esferas y ML-KEM.",
    ),
    "bounties": (
        "Grand Challenges & Open Problems Crucible | Informatico.ai",
        "Six interactive folios with worked-example Python scripts and AI skills on Erdős Problem #30 and closed prize themes; independent studies, not entries.",
        "Crisol de Grandes Retos y Problemas Abiertos | Informatico.ai",
        "Seis folios interactivos con scripts en Python y habilidades de IA sobre Erdős #30 y grandes retos pasados; estudios independientes, sin participar.",
    ),
    "toolchain": (
        "Tech & Tools · The 3D CAD & Open Toolbox | Informatico.ai",
        "Eight interactive 3D CAD and open-tool folios with downloadable STEP, 3MF, GLB and DXF files, Python byte-level verifiers, and skills for small studios.",
        "Tecnología y Herramientas · Caja 3D y CAD | Informatico.ai",
        "Ocho folios interactivos de herramientas 3D y CAD abierto con archivos STEP, 3MF, GLB y DXF, verificadores en Python y habilidades para estudios.",
    ),
    # Time & Gravity hub (/timegravity/): the track pages' own copy lives in tools/folios/timegravity/<slug>.py ("seo").
    "timegravity": (
        "Time & Gravity · Fourteen Pages on an Open Problem | Informatico.ai",
        "A reading track from the measured slope in the rate of time to the open problem of time in quantum gravity, with instruments, verifiers and a ledger.",
        "Tiempo y Gravedad · Un Problema Abierto en 14 Páginas | Informatico.ai",
        "Una serie que va de la pendiente medida en el ritmo del tiempo al problema abierto del tiempo en la gravedad cuántica, con instrumentos y verificadores.",
    ),
    "about": (
        "About Informatico & the Verification Engine | Informatico.ai",
        "How an independent American open-source lab builds interactive engineering essays and checks their model values by script, in the open.",
        "Acerca de Informatico y el Motor de Verificación | Informatico.ai",
        "Cómo un laboratorio estadounidense independiente de código abierto crea ensayos interactivos y comprueba sus valores de modelo con scripts, en público.",
    ),
    "essays": (
        "Essays Across Scales · Shared Laws & Verification | Informatico.ai",
        "Twenty-five long-form essays where quantum decoherence, formal proofs, buckling, fracture, capillarity and waves connect clocks, stone and living matter.",
        "Ensayos entre Escalas · Leyes y Verificación | Informatico.ai",
        "Veinticinco ensayos donde decoherencia cuántica, pruebas formales, pandeo, fractura, capilaridad y ondas conectan relojes, piedra y materia viva.",
    ),
    "space": (
        "Space & Cosmos: Orbits, Horizons & Collapse | Informatico.ai",
        "Explore orbits, planetary air, relativistic clocks, gravitational-wave horizons and radiation collapse models with live interactive tools and checks.",
        "Espacio y Cosmos: Órbitas y Colapso | Informatico.ai",
        "Explora órbitas, atmósferas planetarias, relojes relativistas, horizontes y modelos de colapso de radiación con herramientas interactivas abiertas.",
    ),
}

# Dedicated Tech & Tools · The Toolbox Folios (x01..x08) under /toolchain/<slug>/ and /es-mx/toolchain/<slug>/
TOOLCHAIN_SEO: dict[str, tuple[str, str, str, str]] = {
    "x01": (
        "Zero-Build WebGL2 GLB Viewer and Manifold Validator",
        "How a zero-dependency WebGL2 loader parses binary glTF 2.0 files while a Python stdlib verifier checks watertight topology and signed mesh volume.",
        "Visor WebGL2 GLB y Validador de Mallas Herméticas",
        "Cómo un cargador WebGL2 sin dependencias analiza archivos glTF 2.0 binarios mientras un verificador en Python comprueba la topología y el volumen.",
    ),
    "x02": (
        "Code-First Parametric Solids: STEP, 3MF and GLB",
        "How independent engineers generate parametric B-rep solids in Python and audit what survives across STEP AP242, 3MF and GLB with chordal tolerances.",
        "Sólidos Paramétricos en Código: STEP, 3MF y GLB",
        "Cómo los ingenieros independientes generan sólidos B-rep en Python y auditan qué se conserva entre STEP AP242, 3MF y GLB con tolerancias cordales.",
    ),
    "x03": (
        "Small Architect's Vault, Timber and Open BIM Kit",
        "How small architecture studios generate compression-only stone and timber voussoir arches in Python and export STEP, 3MF, DXF and GLB files checked by script.",
        "Kit de Bóvedas y Madera para Estudios de Arquitectura",
        "Cómo los pequeños estudios de arquitectura generan arcos funiculares de piedra y madera en Python y exportan archivos STEP, 3MF, DXF y GLB.",
    ),
    "x04": (
        "Miura-Ori Kinetic Screens: 3D GLB to Laser-Cut DXF",
        "How small studios and makers generate deployable Miura-ori facade shells in 3D GLB and 3MF alongside layered 2D laser-cutter DXF crease patterns.",
        "Pantallas Cinéticas Miura-Ori: GLB 3D a Corte DXF",
        "Cómo estudios y talleres generan envolventes plegables Miura-ori en GLB y 3MF junto con patrones planos DXF por capas para corte láser.",
    ),
    "x05": (
        "Tapered Strut Meshes: Watertight 3MF & Overhangs",
        "How an illustrative four-station tapered strut is exported to closed 2-manifold 3MF, GLB and STEP files with Python frustum volume and overhang checks.",
        "Puntales Ahusados: Mallas 3MF Herméticas y Voladizo",
        "Cómo un puntal ahusado ilustrativo de cuatro estaciones se exporta a archivos cerrados 3MF, GLB y STEP con verificación de volumen y voladizo en Python.",
    ),
    "x06": (
        "Topological Metamaterial Cells and Betti Verifier",
        "How pierced genus-one acoustic metamaterial unit cells are exported to GLB, 3MF and STEP while a Python verifier checks Euler and Betti invariants.",
        "Celdas de Metamateriales Topológicos y Betti 3D",
        "Cómo se exportan celdas unitarias de metamateriales acústicos de género uno a GLB, 3MF y STEP verificando sus invariantes de Euler y Betti en Python.",
    ),
    "x07": (
        "Gauss–Bonnet Curvature & Cotangent Mesh Audit",
        "How pure Python checks discrete Gauss–Bonnet closure, Meyer mixed Voronoi areas, and cotangent edge weights across GLB, 3MF, and STEP.",
        "Curvatura Gauss–Bonnet y Auditoría Cotangente",
        "Cómo Python comprueba el cierre de Gauss–Bonnet, las áreas mixtas de Meyer y los pesos cotangentes en archivos GLB, 3MF y STEP.",
    ),
    "x08": (
        "Polyhedral Inertia & Tip-Over Balance Audit",
        "How pure Python computes signed simplex volume, center of mass, principal inertia moments and base support tip-over margin across GLB, 3MF and STEP.",
        "Inercia Poliédrica y Equilibrio al Volcamiento",
        "Cómo Python calcula el volumen por símplices, el centro de masa, los momentos principales de inercia y el margen de volcamiento en GLB, 3MF y STEP.",
    ),
}

# Dedicated Bounty Folios (b01..b06) under /bounties/<slug>/ and /es-mx/bounties/<slug>/
BOUNTY_SEO: dict[str, tuple[str, str, str, str]] = {
    "b01": (
        "Erdős Sidon Sets and Lean 4 Formalization Bounties",
        "How Mian–Chowla greedy sequences, the Erdős–Turán upper bound and Lean 4 blueprints bear on Sidon sets, with a Python worked example of the check.",
        "Conjuntos de Sidon de Erdős y Pruebas en Lean 4",
        "Cómo la sucesión voraz de Mian–Chowla, la cota de Erdős–Turán y los planos en Lean 4 se relacionan con los conjuntos de Sidon, con un ejemplo en Python.",
    ),
    "b02": (
        "Surface Codes and FeMoCo: XPRIZE Quantum Context",
        "A worked example of how surface-code stabilizers in Stim and PySCF active-space models give a qubit-count estimate for nitrogen fixation; not a prize entry.",
        "Códigos de Superficie y FeMoCo: Contexto XPRIZE",
        "Un ejemplo resuelto de cómo estabilizadores de código de superficie en Stim y modelos de PySCF dan una estimación de qubits; no es participación en un premio.",
    ),
    "b03": (
        "SIMP Floor Slab Model: XPRIZE Carbon Context",
        "How SIMP topology optimization and carbonated curing model floor slabs below 45 kg CO2e/m2; model values only, not a design method or prize entry.",
        "Modelo de Losas SIMP: Contexto XPRIZE Carbon",
        "Explicación de cómo la optimización SIMP y el curado carbonatado modelan losas bajo 45 kg CO2e/m2; solo valores de modelo, no un método de diseño.",
    ),
    "b04": (
        "Zero-Rebar Vaults and Sky-Cooling: Prize Context",
        "How Rankine and Maxwell’s polyhedral statics in COMPAS and 8–13 μm sky-cooling roofs model zero-rebar vaults; model values only, not a prize entry.",
        "Bóvedas sin Acero y Enfriamiento: Contexto de Premios",
        "Una explicación de la estática gráfica poliédrica en COMPAS y cubiertas de enfriamiento de 8–13 μm para bóvedas sin acero; solo valores de modelo.",
    ),
    "b05": (
        "PySR Symbolic Regression and PySINDy PDE Discovery",
        "How thresholded least-squares pruning and description-length scoring pick viscous Burgers terms on synthetic weights; not a prize entry.",
        "Regresión Simbólica PySR y Descubrimiento PySINDy",
        "Cómo la poda por mínimos cuadrados y la longitud de descripción eligen términos de Burgers en pesos sintéticos; sin participar en premios.",
    ),
    "b06": (
        "PhysLean Gauge Anomaly & ITensors.jl Entanglement",
        "How HEPLean/PhysLean treats Standard Model gauge anomaly cancellation in Lean 4, with ITensors.jl and NetKet entanglement bounds, in a worked Python example.",
        "Anomalía Gauge en PhysLean y Redes en ITensors.jl",
        "Cómo HEPLean/PhysLean trata en Lean 4 la cancelación de anomalías gauge del Modelo Estándar, con cotas de entrelazamiento de ITensors.jl y NetKet.",
    ),
}

# The cover page; "{total}" is replaced with the number of essays.
HUB_SEO: tuple[str, str, str, str] = (
    "Informatico.ai — {total} interactive essays on how the built world works",
    "{total} interactive long-form essays on civil engineering, architecture, physics and mathematics, in English and Spanish, each with a live model to explore.",
    "Informatico.ai — {total} ensayos sobre cómo funciona el mundo construido",
    "{total} ensayos interactivos de largo aliento sobre ingeniería civil, arquitectura, física y matemáticas, en español e inglés, cada uno con un modelo vivo.",
)
