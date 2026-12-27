#!/usr/bin/env python3
"""Law 25: Cognitive-Science Learning Architecture metadata for Bounties (B.01-B.06) and Toolbox (X.01-X.08).

All Spanish (`*_es`) prompts strictly use natural Mexico City `tú`-form Spanish (`es-MX`).
"""
from __future__ import annotations

LEARNING_TOOLS_BOUNTIES_TOOLBOX: dict[str, dict] = {'b01': {'slug': 'b01',
         'folio_id': 'B.01',
         'glossary': [{'id': 'sidon-b2',
                       'symbol': 'B₂',
                       'term_en': 'Sidon B₂ Set',
                       'term_es': 'Conjunto de Sidon B₂',
                       'plain_en': 'A set where all pairwise sums are distinct.',
                       'plain_es': 'Un conjunto donde todas las sumas de pares son distintas.'},
                      {'id': 'mian-chowla',
                       'symbol': 'MC',
                       'term_en': 'Mian-Chowla Sequence',
                       'term_es': 'Sucesión de Mian-Chowla',
                       'plain_en': 'A greedy algorithm that builds a Sidon set by picking the smallest valid '
                                   'integer.',
                       'plain_es': 'Un algoritmo voraz que construye un conjunto de Sidon eligiendo el '
                                   'entero válido más pequeño.'},
                      {'id': 'golomb-ruler',
                       'symbol': 'GR',
                       'term_en': 'Golomb Ruler',
                       'term_es': 'Regla de Golomb',
                       'plain_en': 'A set of marks on a ruler such that no two pairs of marks are the same '
                                   'distance apart.',
                       'plain_es': 'Un conjunto de marcas en una regla tal que no haya dos pares de marcas '
                                   'con la misma distancia entre sí.'},
                      {'id': 'etl-bound',
                       'symbol': '√N + N^(1/4) + 1',
                       'term_en': 'Erdős-Turán-Lindström Bound',
                       'term_es': 'Límite de Erdős-Turán-Lindström',
                       'plain_en': 'A proven ceiling on how many elements a Sidon set can have within a range N; '
                                   'the true maximum can be lower.',
                       'plain_es': 'Un techo demostrado para la cantidad de elementos que puede tener un conjunto '
                                   'de Sidon dentro de un rango N; el máximo real puede ser menor.'}],
},
 'b02': {'slug': 'b02',
         'folio_id': 'B.02',
         'glossary': [{'id': 'p_phys',
                       'symbol': 'p_phys',
                       'term_en': 'Physical Gate Error Rate',
                       'term_es': 'Tasa de Error de Compuerta Física',
                       'plain_en': 'The probability that a single physical qubit operation fails.',
                       'plain_es': 'La probabilidad de que falle una sola operación de un qubit físico.'},
                      {'id': 'p_th',
                       'symbol': 'p_th',
                       'term_en': 'Surface-Code Threshold',
                       'term_es': 'Umbral del Código de Superficie',
                       'plain_en': 'The critical error rate (approx 0.01) below which increasing d actually '
                                   'reduces errors.',
                       'plain_es': 'La tasa de error crítica (aprox 0.01) por debajo de la cual aumentar d '
                                   'realmente reduce los errores.'},
                      {'id': 'd',
                       'symbol': 'd',
                       'term_en': 'Code Distance',
                       'term_es': 'Distancia del Código',
                       'plain_en': 'The size of the qubit lattice; larger d provides better protection but '
                                   'requires more qubits.',
                       'plain_es': 'El tamaño de la red de qubits; un d mayor ofrece mejor protección pero '
                                   'requiere más qubits.'},
                      {'id': 'P_L',
                       'symbol': 'P_L',
                       'term_en': 'Logical Error Rate',
                       'term_es': 'Tasa de Error Lógico',
                       'plain_en': 'The probability that the protected logical qubit fails per round.',
                       'plain_es': 'La probabilidad de que el qubit lógico protegido falle por ronda.'}],
},
 'b03': {'slug': 'b03',
         'folio_id': 'B.03',
         'glossary': [{'id': 'simp',
                       'symbol': 'SIMP',
                       'term_en': 'SIMP',
                       'term_es': 'SIMP',
                       'plain_en': 'A method to optimize material distribution by penalizing intermediate '
                                   'densities to create clear void/solid regions.',
                       'plain_es': 'Un método para optimizar la distribución de material penalizando '
                                   'densidades intermedias para crear regiones claras de vacío o sólido.'},
                      {'id': 'enet',
                       'symbol': 'e_net',
                       'term_en': 'Net Embodied Carbon',
                       'term_es': 'Carbono Embebido Neto',
                       'plain_en': 'The total carbon footprint of the material minus any carbon captured '
                                   'through mineralization.',
                       'plain_es': 'La huella de carbono total del material menos cualquier carbono '
                                   'capturado mediante mineralización.'},
                      {'id': 'cc0',
                       'symbol': 'c/c₀',
                       'term_en': 'Normalized Compliance',
                       'term_es': 'Cumplimiento Normalizado',
                       'plain_en': 'A ratio measuring how much a structure deforms compared to a solid '
                                   'reference; lower is stiffer.',
                       'plain_es': 'Una relación que mide cuánto se deforma una estructura comparada con una '
                                   'referencia sólida; mientras menor sea, más rígida es.'},
                      {'id': 'mco2',
                       'symbol': 'm_CO₂',
                       'term_en': 'Mineralized CO₂ Uptake',
                       'term_es': 'Captura de CO₂ Mineralizado',
                       'plain_en': 'The amount of carbon dioxide absorbed and chemically locked into the '
                                   'concrete per square meter.',
                       'plain_es': 'La cantidad de dióxido de carbono absorbido y bloqueado químicamente en '
                                   'el concreto por metro cuadrado.'}],
},
 'b04': {'slug': 'b04',
         'folio_id': 'B.04',
         'glossary': [{'id': 'horiz-thrust',
                       'symbol': 'H',
                       'term_en': 'Horizontal Thrust',
                       'term_es': 'Empuje Horizontal',
                       'plain_en': 'The outward sideways force exerted by an arch on its supports.',
                       'plain_es': 'La fuerza lateral hacia afuera que ejerce un arco sobre sus apoyos.'},
                      {'id': 'solar-alb',
                       'symbol': 'R_sol',
                       'term_en': 'Solar Reflectance (Albedo)',
                       'term_es': 'Reflectancia Solar (Albedo)',
                       'plain_en': 'The fraction of incoming sunlight reflected by a surface.',
                       'plain_es': 'La fracción de luz solar incidente que es reflejada por una superficie.'},
                      {'id': 'sky-cool',
                       'symbol': 'q_net',
                       'term_en': 'Net Sky Cooling',
                       'term_es': 'Enfriamiento Neto del Cielo',
                       'plain_en': 'The total heat flux lost to space via the atmospheric infrared window.',
                       'plain_es': 'El flujo total de calor perdido hacia el espacio a través de la ventana '
                                   'infrarroja atmosférica.'},
                      {'id': 'sub-amb',
                       'symbol': 'ΔT',
                       'term_en': 'Sub-Ambient Temperature',
                       'term_es': 'Temperatura Sub-ambiente',
                       'plain_en': 'The difference between the surface temperature and the surrounding air '
                                   'temperature.',
                       'plain_es': 'La diferencia entre la temperatura de la superficie y la temperatura del '
                                   'aire circundante.'}],
},
 'b05': {'slug': 'b05',
         'folio_id': 'B.05',
         'glossary': [{'id': 'stlsq',
                       'symbol': 'STLSQ',
                       'term_en': 'Sequentially Thresholded Least Squares',
                       'term_es': 'Mínimos Cuadrados con Umbral Secuencial',
                       'plain_en': 'An algorithm that removes small coefficients to find a sparse model.',
                       'plain_es': 'Un algoritmo que elimina coeficientes pequeños para encontrar un modelo '
                                   'simplificado.'},
                      {'id': 'mdl',
                       'symbol': 'L_MDL',
                       'term_en': 'Minimum Description Length',
                       'term_es': 'Longitud Mínima de Descripción',
                       'plain_en': 'A score balancing model accuracy against complexity to avoid '
                                   'overfitting.',
                       'plain_es': 'Una puntuación que equilibra la precisión del modelo con su complejidad '
                                   'para evitar el sobreajuste.'},
                      {'id': 'pysr',
                       'symbol': 'PySR',
                       'term_en': 'Pareto Symbolic Regression',
                       'term_es': 'Regresión Simbólica de Pareto',
                       'plain_en': 'A tool that searches for the best mathematical expression across a '
                                   'trade-off of complexity and error.',
                       'plain_es': 'Una herramienta que busca la mejor expresión matemática equilibrando la '
                                   'complejidad y el error.'},
                      {'id': 'burgers',
                       'symbol': 'u_t + u u_x = ν u_xx',
                       'term_en': 'Viscous Burgers Equation',
                       'term_es': 'Ecuación de Burgers Viscosa',
                       'plain_en': 'A fundamental PDE combining non-linear advection and diffusion.',
                       'plain_es': 'Una EDP fundamental que combina advección no lineal y difusión.'}],
},
 'b06': {'slug': 'b06',
         'folio_id': 'B.06',
         'glossary': [{'id': 'glos-y',
                       'symbol': 'Y',
                       'term_en': 'Hypercharge',
                       'term_es': 'Hipercarga',
                       'plain_en': 'A quantum number in the Standard Model that determines how particles '
                                   'interact via the U(1)_Y gauge field.',
                       'plain_es': 'Un número cuántico en el Modelo Estándar que determina cómo interactúan '
                                   'las partículas mediante el campo gauge U(1)_Y.'},
                      {'id': 'glos-svn',
                       'symbol': 'S_vN',
                       'term_en': 'von Neumann Entropy',
                       'term_es': 'Entropía de von Neumann',
                       'plain_en': 'A measure of quantum entanglement between two parts of a system.',
                       'plain_es': 'Una medida del entrelazamiento cuántico entre dos partes de un sistema.'},
                      {'id': 'glos-chi',
                       'symbol': 'χ',
                       'term_en': 'Bond Dimension',
                       'term_es': 'Dimensión del Enlace',
                       'plain_en': 'The size of the tensors in an MPS, limiting the amount of entanglement '
                                   'the state can represent.',
                       'plain_es': 'El tamaño de los tensores en un MPS, que limita la cantidad de '
                                   'entrelazamiento que el estado puede representar.'},
                      {'id': 'glos-tr',
                       'symbol': 'Tr[Y³]',
                       'term_en': 'Cubic Hypercharge Trace',
                       'term_es': 'Traza Cúbica de la Hipercarga',
                       'plain_en': 'A sum of the cubes of hypercharges that must equal zero to prevent gauge '
                                   'anomalies.',
                       'plain_es': 'Una suma de los cubos de las hipercargas que debe ser igual a cero para '
                                   'evitar anomalías gauge.'}],
},
 'x01': {'slug': 'x01',
         'folio_id': 'X.01',
         'glossary': [{'id': 'glb-bin',
                       'symbol': 'GLB',
                       'term_en': 'Binary glTF',
                       'term_es': 'glTF Binario',
                       'plain_en': 'A binary file format for 3D models that packs JSON and binary data into '
                                   'chunks.',
                       'plain_es': 'Un formato de archivo binario para modelos 3D que empaqueta datos JSON y '
                                   'binarios en bloques.'},
                      {'id': 'manifold-2',
                       'symbol': '2-Manifold',
                       'term_en': '2-Manifold',
                       'term_es': '2-Variedad',
                       'plain_en': 'A surface where every point has a neighborhood homeomorphic to a disk; '
                                   'essentially, a watertight surface.',
                       'plain_es': 'Una superficie donde cada punto tiene un entorno homeomorfo a un disco; '
                                   'básicamente, una superficie estanca.'},
                      {'id': 'euler-char',
                       'symbol': 'χ',
                       'term_en': 'Euler Characteristic',
                       'term_es': 'Característica de Euler',
                       'plain_en': 'A topological invariant calculated as V - E + F; for a sphere-like '
                                   'object, it equals 2.',
                       'plain_es': 'Un invariante topológico calculado como V - E + F; para un objeto '
                                   'similar a una esfera, es igual a 2.'},
                      {'id': 'half-edge',
                       'symbol': '{(u, v)}',
                       'term_en': 'Half-Edge',
                       'term_es': 'Media-Arista',
                       'plain_en': 'A directed edge that represents one side of an edge between two '
                                   'vertices.',
                       'plain_es': 'Una arista dirigida que representa un lado de una arista entre dos '
                                   'vértices.'}],
},
 'x02': {'slug': 'x02',
         'folio_id': 'X.02',
         'glossary': [{'id': 'sagitta',
                       'symbol': 'h',
                       'term_en': 'Chordal Sagitta',
                       'term_es': 'Sagita Cordal',
                       'plain_en': 'The maximum distance between a circular arc and the straight chord '
                                   'connecting its endpoints.',
                       'plain_es': 'La distancia máxima entre un arco circular y la cuerda recta que une sus '
                                   'extremos.'},
                      {'id': 'b-rep',
                       'symbol': 'B-Rep',
                       'term_en': 'Boundary Representation',
                       'term_es': 'Representación de Contorno',
                       'plain_en': 'A method of representing solids by defining their surfaces, edges, and '
                                   'vertices.',
                       'plain_es': 'Un método para representar sólidos definiendo sus superficies, aristas y '
                                   'vértices.'},
                      {'id': 'step-ap242',
                       'symbol': 'STEP',
                       'term_en': 'STEP AP242',
                       'term_es': 'STEP AP242',
                       'plain_en': 'An international standard for the exchange of 3D product model data.',
                       'plain_es': 'Un estándar internacional para el intercambio de datos de modelos de '
                                   'productos 3D.'},
                      {'id': 'manifold',
                       'symbol': '2-manifold',
                       'term_en': 'Closed 2-Manifold',
                       'term_es': 'Variedad 2-Cerrada',
                       'plain_en': 'A watertight mesh where every edge is shared by exactly two faces, '
                                   'leaving no holes.',
                       'plain_es': 'Una malla estanca donde cada arista es compartida por exactamente dos '
                                   'caras, sin dejar huecos.'}],
},
 'x03': {'slug': 'x03',
         'folio_id': 'X.03',
         'glossary': [{'id': 'kern',
                       'symbol': 't/6',
                       'term_en': 'Middle-Third Kern',
                       'term_es': 'Núcleo del Tercio Medio',
                       'plain_en': 'The central zone of a section where the thrust must stay to avoid '
                                   'tension in the joints.',
                       'plain_es': 'La zona central de una sección donde debe permanecer el empuje para '
                                   'evitar tensiones en las juntas.'},
                      {'id': 'voussoir',
                       'symbol': 'β_0',
                       'term_en': 'Voussoir',
                       'term_es': 'Dovela',
                       'plain_en': 'A wedge-shaped stone or block used to construct an arch.',
                       'plain_es': 'Un bloque o piedra en forma de cuña utilizado para construir un arco.'},
                      {'id': 'euler',
                       'symbol': 'χ',
                       'term_en': 'Euler Characteristic',
                       'term_es': 'Característica de Euler',
                       'plain_en': "A topological invariant that describes a shape's structure regardless of "
                                   'how it is bent.',
                       'plain_es': 'Un invariante topológico que describe la estructura de una forma sin '
                                   'importar cómo se doble.'},
                      {'id': 'q_net',
                       'symbol': 'q_net',
                       'term_en': 'Net Radiative Flux',
                       'term_es': 'Flujo Radiativo Neto',
                       'plain_en': 'The balance of heat exchange between the surface and the sky across '
                                   'specific spectral bands.',
                       'plain_es': 'El balance de intercambio de calor entre la superficie y el cielo en '
                                   'bandas espectrales específicas.'}],
},
 'x04': {'slug': 'x04',
         'folio_id': 'X.04',
         'glossary': [{'id': 'kawasaki',
                       'symbol': '∑(-1)^i α_i',
                       'term_en': 'Kawasaki-Justin Theorem',
                       'term_es': 'Teorema de Kawasaki-Justin',
                       'plain_en': 'A rule stating that a vertex folds flat if the alternating sum of its '
                                   'angles is zero.',
                       'plain_es': 'Una regla que indica que un vértice se pliega plano si la suma alternada '
                                   'de sus ángulos es cero.'},
                      {'id': 'maekawa',
                       'symbol': '|M - V| = 2',
                       'term_en': 'Maekawa Parity',
                       'term_es': 'Paridad de Maekawa',
                       'plain_en': 'The requirement that the difference between mountain and valley creases '
                                   'at a vertex must be exactly two.',
                       'plain_es': 'El requisito de que la diferencia entre los pliegues de montaña y valle '
                                   'en un vértice sea exactamente dos.'},
                      {'id': 'dxf',
                       'symbol': 'DXF',
                       'term_en': 'Drawing Exchange Format',
                       'term_es': 'Formato de Intercambio de Dibujo',
                       'plain_en': 'A standard file format for 2D vector data used in laser cutting and CNC '
                                   'fabrication.',
                       'plain_es': 'Un formato de archivo estándar para datos vectoriales 2D usado en corte '
                                   'láser y fabricación CNC.'},
                      {'id': 'cavalieri',
                       'symbol': 'V = A_xy · h',
                       'term_en': 'Cavalieri Volume Identity',
                       'term_es': 'Identidad de Volumen de Cavalieri',
                       'plain_en': 'The principle that the volume of a thickened shell equals its projected '
                                   'area times its thickness.',
                       'plain_es': 'El principio de que el volumen de una carcasa engrosada es igual a su '
                                   'área proyectada multiplicada por su espesor.'}],
},
 'x05': {'slug': 'x05',
         'folio_id': 'X.05',
         'glossary': [{'id': 'manifold',
                       'symbol': 'χ=2',
                       'term_en': '2-Manifold Closure',
                       'term_es': 'Cierre de Variedad 2',
                       'plain_en': 'A watertight mesh where every edge is shared by exactly two faces, '
                                   'leaving no holes.',
                       'plain_es': 'Una malla hermética donde cada arista es compartida por exactamente dos '
                                   'caras, sin dejar huecos.'},
                      {'id': 'frustum',
                       'symbol': 'V',
                       'term_en': 'Square Frustum',
                       'term_es': 'Frustón Cuadrado',
                       'plain_en': 'A pyramid with the top cut off by a plane parallel to the base.',
                       'plain_es': 'Una pirámide a la que se le ha cortado la punta con un plano paralelo a '
                                   'la base.'},
                      {'id': 'overhang',
                       'symbol': 'θ_wall',
                       'term_en': 'Overhang Angle',
                       'term_es': 'Ángulo de Voladizo',
                       'plain_en': 'The angle of a surface relative to the vertical build axis, critical for '
                                   '3D printing stability.',
                       'plain_es': 'El ángulo de una superficie respecto al eje vertical de construcción, '
                                   'crítico para la estabilidad en impresión 3D.'},
                      {'id': 'euler',
                       'symbol': 'V-E+F',
                       'term_en': 'Euler Characteristic',
                       'term_es': 'Característica de Euler',
                       'plain_en': 'A topological invariant (χ=2 for a sphere-like object) used to verify '
                                   'mesh integrity.',
                       'plain_es': 'Un invariante topológico (χ=2 para objetos similares a una esfera) usado '
                                   'para verificar la integridad de la malla.'}],
},
 'x06': {'slug': 'x06',
         'folio_id': 'X.06',
         'glossary': [{'id': 'euler-char',
                       'symbol': 'χ',
                       'term_en': 'Euler Characteristic',
                       'term_es': 'Característica de Euler',
                       'plain_en': "A topological invariant describing a shape's structure regardless of how "
                                   'it is bent.',
                       'plain_es': 'Un invariante topológico que describe la estructura de una forma sin '
                                   'importar cómo se doble.'},
                      {'id': 'genus',
                       'symbol': 'g',
                       'term_en': 'Genus',
                       'term_es': 'Género',
                       'plain_en': 'The number of holes in a surface; a torus has genus g = 1.',
                       'plain_es': 'El número de agujeros en una superficie; un toro tiene género g = 1.'},
                      {'id': 'betti-num',
                       'symbol': 'β',
                       'term_en': 'Betti Number',
                       'term_es': 'Número de Betti',
                       'plain_en': 'Numbers that count the number of d-dimensional holes in a topological '
                                   'space.',
                       'plain_es': 'Números que cuentan la cantidad de agujeros de dimensión d en un espacio '
                                   'topológico.'},
                      {'id': 'porosity',
                       'symbol': 'φ',
                       'term_en': 'Porosity',
                       'term_es': 'Porosidad',
                       'plain_en': 'The ratio of void volume to total volume in a material.',
                       'plain_es': 'La relación entre el volumen de vacío y el volumen total de un '
                                   'material.'}],
},
 'x07': {'slug': 'x07',
         'folio_id': 'X.07',
         'glossary': [{'id': 'angle-deficit',
                       'symbol': 'δ_v',
                       'term_en': 'Angle Deficit',
                       'term_es': 'Déficit Angular',
                       'plain_en': 'The difference between 2π and the sum of angles meeting at a vertex; it '
                                   'measures discrete curvature.',
                       'plain_es': 'La diferencia entre 2π y la suma de los ángulos que convergen en un '
                                   'vértice; mide la curvatura discreta.'},
                      {'id': 'euler-char',
                       'symbol': 'χ',
                       'term_en': 'Euler Characteristic',
                       'term_es': 'Característica de Euler',
                       'plain_en': 'A topological constant (V - E + F) that determines the total curvature '
                                   'of a closed surface.',
                       'plain_es': 'Una constante topológica (V - E + F) que determina la curvatura total de '
                                   'una superficie cerrada.'},
                      {'id': 'cot-weight',
                       'symbol': 'w_{ij}',
                       'term_en': 'Cotangent Weight',
                       'term_es': 'Peso Cotangente',
                       'plain_en': 'A value based on opposite angles of an edge used to calculate the '
                                   'Laplacian and mesh smoothness.',
                       'plain_es': 'Un valor basado en los ángulos opuestos de una arista, usado para '
                                   'calcular el Laplaciano y la suavidad de la malla.'},
                      {'id': 'voronoi-area',
                       'symbol': 'A_v^{mixed}',
                       'term_en': 'Mixed Voronoi Area',
                       'term_es': 'Área de Voronoi Mixta',
                       'plain_en': 'A vertex-centered area calculation that handles obtuse triangles by '
                                   'clamping to avoid negative areas.',
                       'plain_es': 'Un cálculo de área centrado en el vértice que ajusta los triángulos '
                                   'obtusos para evitar áreas negativas.'}],
},
 'x08': {'slug': 'x08',
         'folio_id': 'X.08',
         'glossary': [{'id': 'com',
                       'symbol': 'r_cm',
                       'term_en': 'Center of Mass',
                       'term_es': 'Centro de Masa',
                       'plain_en': 'The average position of all the mass in the object.',
                       'plain_es': 'La posición promedio de toda la masa del objeto.'},
                      {'id': 'm-tip',
                       'symbol': 'm_tip',
                       'term_en': 'Tip-Over Margin',
                       'term_es': 'Margen de Volcamiento',
                       'plain_en': 'The distance from the center of mass projection to the edge of the '
                                   'support base.',
                       'plain_es': 'La distancia desde la proyección del centro de masa hasta el borde de la '
                                   'base de apoyo.'},
                      {'id': 'i-geom',
                       'symbol': 'I_geom',
                       'term_en': 'Geometric Inertia',
                       'term_es': 'Inercia Geométrica',
                       'plain_en': 'A measure of how mass is distributed relative to an axis, independent of '
                                   'density.',
                       'plain_es': 'Una medida de cómo se distribuye la masa respecto a un eje, '
                                   'independientemente de la densidad.'},
                      {'id': 'hull',
                       'symbol': 'Hull',
                       'term_en': 'Convex Hull',
                       'term_es': 'Envolvente Convexa',
                       'plain_en': 'The smallest convex shape that encloses all the contact points on the '
                                   'base.',
                       'plain_es': 'La forma convexa más pequeña que encierra todos los puntos de contacto '
                                   'en la base.'}],
}}
