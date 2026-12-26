#!/usr/bin/env python3
"""Law 25 Cognitive-Science Learning Tools metadata (LEARNING_TOOLS_MATH)."""
from __future__ import annotations

LEARNING_TOOLS_MATH: dict[str, dict] = {'m01': {'slug': 'm01',
         'folio_id': 'M.01',
         'glossary': [{'id': 'frey-curve',
                       'symbol': 'Δ_E',
                       'term_en': 'Frey Curve',
                       'term_es': 'Curva de Frey',
                       'plain_en': 'A hypothetical elliptic curve constructed from a potential solution to '
                                   "Fermat's equation, designed to have very strange properties.",
                       'plain_es': 'Una curva elíptica hipotética construida a partir de una posible '
                                   'solución a la ecuación de Fermat, diseñada para tener propiedades muy '
                                   'extrañas.'},
                      {'id': 'ribet-level',
                       'symbol': 'N = 2',
                       'term_en': 'Ribet Level',
                       'term_es': 'Nivel de Ribet',
                       'plain_en': 'The specific mathematical level where a modular form would have to exist '
                                   'if the Frey curve were modular.',
                       'plain_es': 'El nivel matemático específico donde tendría que existir una forma '
                                   'modular si la curva de Frey fuera modular.'},
                      {'id': 'taylor-wiles-patching',
                       'symbol': 'R = T',
                       'term_en': 'Taylor-Wiles Patching',
                       'term_es': 'Parcheo de Taylor-Wiles',
                       'plain_en': 'A method using auxiliary primes to bridge the gap between deformation '
                                   'rings (R) and Hecke algebras (T).',
                       'plain_es': 'Un método que usa primos auxiliares para cerrar la brecha entre los '
                                   'anillos de deformación (R) y las álgebras de Hecke (T).'},
                      {'id': 'cusp-space-dim',
                       'symbol': 'dim S₂(Γ₀(N))',
                       'term_en': 'Cusp Space Dimension',
                       'term_es': 'Dimensión del Espacio de Cúspides',
                       'plain_en': 'A count of how many independent cusp forms exist at a given level N; if '
                                   'it is 0, the space is empty.',
                       'plain_es': 'El conteo de cuántas formas de cúspide independientes existen en un '
                                   'nivel N dado; si es 0, el espacio está vacío.'}],
},
 'm02': {'slug': 'm02',
         'folio_id': 'M.02',
         'glossary': [{'id': 'zero-density-estimate',
                       'symbol': 'N(σ, T)',
                       'term_en': 'Zero-Density Estimate',
                       'term_es': 'Estimación de Densidad de Ceros',
                       'plain_en': 'A bound on how many zeros of the Riemann zeta function can exist off the '
                                   'critical line within a certain height T.',
                       'plain_es': 'Un límite sobre cuántos ceros de la función zeta de Riemann pueden '
                                   'existir fuera de la línea crítica hasta una altura T.'},
                      {'id': 'large-sieve',
                       'symbol': 'Large Sieve',
                       'term_en': 'Large Sieve Inequality',
                       'term_es': 'Desigualdad del Cernidor Grande',
                       'plain_en': 'A mathematical tool used to bound the average size of Dirichlet '
                                   'polynomials over a set of well-spaced points.',
                       'plain_es': 'Una herramienta matemática para limitar el tamaño promedio de los '
                                   'polinomios de Dirichlet sobre un conjunto de puntos bien espaciados.'},
                      {'id': 'mollifier',
                       'symbol': 'M(s)',
                       'term_en': 'Mollifier',
                       'term_es': 'Molificador',
                       'plain_en': 'A short polynomial designed to multiply the zeta function to smooth out '
                                   'its behavior and keep it close to 1.',
                       'plain_es': 'Un polinomio corto diseñado para multiplicar la función zeta, suavizar '
                                   'su comportamiento y mantenerla cerca de 1.'},
                      {'id': 'spectral-gap',
                       'symbol': 'λ₂',
                       'term_en': 'Spectral Gap',
                       'term_es': 'Brecha Espectral',
                       'plain_en': 'The difference between the first and second eigenvalues of a graph, used '
                                   'here as an analogy for how zeros are distributed.',
                       'plain_es': 'La diferencia entre el primer y segundo autovalor de un grafo, usada '
                                   'aquí como analogía de cómo se distribuyen los ceros.'}],
},
 'm03': {'slug': 'm03',
         'folio_id': 'M.03',
         'glossary': [{'id': 'cap-set',
                       'symbol': 'S ⊂ F₃ⁿ',
                       'term_en': 'Cap Set',
                       'term_es': 'Cap Set',
                       'plain_en': 'A collection of points in a ternary grid where no three points lie on '
                                   'the same straight line.',
                       'plain_es': 'Una colección de puntos en una cuadrícula ternaria donde no hay tres '
                                   'puntos que estén en la misma línea recta.'},
                      {'id': 'affine-line',
                       'symbol': 'x + y + z = 0',
                       'term_en': 'Affine Line',
                       'term_es': 'Línea Afín',
                       'plain_en': 'A set of three points in F₃ⁿ that satisfy a specific linear equation '
                                   'modulo 3.',
                       'plain_es': 'Un conjunto de tres puntos en F₃ⁿ que cumplen una ecuación lineal '
                                   'específica módulo 3.'},
                      {'id': 'polynomial-method',
                       'symbol': 'o(2.756ⁿ)',
                       'term_en': 'Polynomial Method',
                       'term_es': 'Método Polinomial',
                       'plain_en': 'A mathematical technique used to find the maximum possible size of a cap '
                                   'set.',
                       'plain_es': 'Una técnica matemática usada para encontrar el tamaño máximo posible de '
                                   'un cap set.'},
                      {'id': 'tensor-rank',
                       'symbol': 'R',
                       'term_en': 'Tensor Rank',
                       'term_es': 'Rango Tensorial',
                       'plain_en': 'The minimum number of scalar multiplications needed to compute a matrix '
                                   'product.',
                       'plain_es': 'El número mínimo de multiplicaciones escalares necesarias para calcular '
                                   'el producto de dos matrices.'}],
},
 'm04': {'slug': 'm04',
         'folio_id': 'M.04',
         'glossary': [{'id': 'additive-doubling-constant',
                       'symbol': 'K',
                       'term_en': 'Additive Doubling Constant',
                       'term_es': 'Constante de Duplicación Aditiva',
                       'plain_en': 'A ratio that measures how much a set grows when you add all its elements '
                                   'to each other.',
                       'plain_es': 'Es un cociente que mide cuánto crece un conjunto cuando sumas todos sus '
                                   'elementos entre sí.'},
                      {'id': 'ruzsa-distance',
                       'symbol': 'd_R',
                       'term_en': 'Ruzsa Entropic Distance',
                       'term_es': 'Distancia Entrópica de Ruzsa',
                       'plain_en': 'A way to measure the distance between two probability distributions '
                                   'using Shannon entropy.',
                       'plain_es': 'Una forma de medir la distancia entre dos distribuciones de probabilidad '
                                   'usando la entropía de Shannon.'},
                      {'id': 'affine-coset',
                       'symbol': 'x₀ + H',
                       'term_en': 'Affine Coset',
                       'term_es': 'Coset Afín',
                       'plain_en': 'A subspace that has been shifted by a constant vector; the most '
                                   'structured type of set in this context.',
                       'plain_es': 'Un subespacio que ha sido desplazado por un vector constante; es el tipo '
                                   'de conjunto más estructurado en este contexto.'},
                      {'id': 'magma',
                       'symbol': 'M',
                       'term_en': 'Magma',
                       'term_es': 'Magma',
                       'plain_en': 'The simplest algebraic structure, consisting of a set and a single '
                                   'binary operation with no required properties like associativity.',
                       'plain_es': 'La estructura algebraica más simple: un conjunto y una sola operación '
                                   'binaria que no requiere propiedades como la asociatividad.'}],
},
 'm05': {'slug': 'm05',
         'folio_id': 'M.05',
         'glossary': [{'id': 'dd-ar-engine',
                       'symbol': 'DD+AR',
                       'term_en': 'Deductive Database + Algebraic Rules',
                       'term_es': 'Base de Datos Deductiva + Reglas Algebraicas',
                       'plain_en': 'A symbolic system that applies known geometric rules and algebraic '
                                   'chasing to find all possible facts from a set of premises.',
                       'plain_es': 'Un sistema simbólico que aplica reglas geométricas conocidas y rastreo '
                                   'algebraico para hallar todos los hechos posibles a partir de unas '
                                   'premisas.'},
                      {'id': 'auxiliary-construction',
                       'symbol': 'X_aux',
                       'term_en': 'Auxiliary Construction',
                       'term_es': 'Construcción Auxiliar',
                       'plain_en': 'The act of adding a new point or line to a geometric figure to make a '
                                   'hidden relationship obvious.',
                       'plain_es': 'El acto de añadir un punto o línea nueva a una figura geométrica para '
                                   'hacer evidente una relación que estaba oculta.'},
                      {'id': 'cayley-menger-det',
                       'symbol': 'det(B_5)',
                       'term_en': 'Cayley-Menger Determinant',
                       'term_es': 'Determinante de Cayley-Menger',
                       'plain_en': 'A mathematical formula using squared distances to check if a set of '
                                   'points can actually exist in a specific dimensional space.',
                       'plain_es': 'Una fórmula matemática que usa distancias al cuadrado para revisar si un '
                                   'grupo de puntos puede existir realmente en un espacio dimensional '
                                   'específico.'},
                      {'id': 'symbolic-hypergraph',
                       'symbol': 'G_0',
                       'term_en': 'Symbolic Hypergraph',
                       'term_es': 'Hipergrafo Simbólico',
                       'plain_en': 'A way of representing geometric connections, like points on a line or '
                                   'points on a circle, as a network of nodes and edges.',
                       'plain_es': 'Una forma de representar conexiones geométricas, como puntos en una '
                                   'línea o puntos en un círculo, como una red de nodos y aristas.'}],
},
 'm06': {'slug': 'm06',
         'folio_id': 'M.06',
         'glossary': [{'id': 'apsp-algorithm',
                       'symbol': 'APSP',
                       'term_en': 'All-Pairs Shortest Paths',
                       'term_es': 'Caminos más Cortos entre Todos los Pares',
                       'plain_en': 'A problem of finding the shortest distance between every single pair of '
                                   'vertices in a graph.',
                       'plain_es': 'El problema de encontrar la distancia más corta entre cada uno de los '
                                   'pares de vértices en un grafo.'},
                      {'id': 'min-plus-product',
                       'symbol': 'A ⋆ B',
                       'term_en': 'Min-Plus Distance Product',
                       'term_es': 'Producto de Distancia Min-Plus',
                       'plain_en': 'A matrix-like operation where you replace multiplication with addition '
                                   'and addition with the minimum value.',
                       'plain_es': 'Una operación similar a la multiplicación de matrices donde cambias la '
                                   'multiplicación por suma y la suma por el valor mínimo.'},
                      {'id': 'process-reward-model',
                       'symbol': 'PRM',
                       'term_en': 'Process Reward Model',
                       'term_es': 'Modelo de Recompensa de Proceso',
                       'plain_en': 'A system that scores every individual step of a solution rather than '
                                   'just the final answer.',
                       'plain_es': 'Un sistema que califica cada paso individual de una solución en lugar de '
                                   'solo el resultado final.'},
                      {'id': 'razborov-smolensky',
                       'symbol': 'F₂ polynomials',
                       'term_en': 'Razborov-Smolensky Polynomials',
                       'term_es': 'Polinomios de Razborov-Smolensky',
                       'plain_en': 'Special mathematical functions used to simplify complex logic circuits '
                                   'into polynomial forms over a finite field.',
                       'plain_es': 'Funciones matemáticas especiales usadas para simplificar circuitos '
                                   'lógicos complejos en formas polinómicas sobre un campo finito.'}],
},
 'm07': {'slug': 'm07',
         'folio_id': 'M.07',
         'glossary': [{'id': 'mgu-k',
                       'symbol': 'P_k',
                       'term_en': 'MGU-K',
                       'term_es': 'MGU-K',
                       'plain_en': 'The Motor Generator Unit-Kinetic, which recovers energy under braking '
                                   'and deploys it to the wheels.',
                       'plain_es': 'La Unidad Generadora de Motor Cinético, que recupera energía al frenar y '
                                   'la entrega a las ruedas.'},
                      {'id': 'fno-surrogate',
                       'symbol': 'u_{l+1}',
                       'term_en': 'Fourier Neural Operator',
                       'term_es': 'Operador Neuronal de Fourier',
                       'plain_en': 'A machine learning model that uses Fourier transforms to simulate '
                                   'complex fluid flows faster than traditional methods.',
                       'plain_es': 'Un modelo de aprendizaje automático que usa transformadas de Fourier '
                                   'para simular flujos de fluidos más rápido que los métodos '
                                   'tradicionales.'},
                      {'id': 'pontryagin-max',
                       'symbol': 'H',
                       'term_en': "Pontryagin's Maximum Principle",
                       'term_es': 'Principio del Máximo de Pontryagin',
                       'plain_en': 'A mathematical framework used to find the best way to control a system '
                                   'to minimize a cost, like lap time.',
                       'plain_es': 'Un marco matemático usado para encontrar la mejor forma de controlar un '
                                   'sistema y minimizar un costo, como el tiempo de vuelta.'},
                      {'id': 'hamiltonian-h',
                       'symbol': 'H(x, u, λ)',
                       'term_en': 'Hamiltonian',
                       'term_es': 'Hamiltoniano',
                       'plain_en': 'A function that summarizes the total energy and cost of a system, used '
                                   'here to balance speed versus battery drain.',
                       'plain_es': 'Una función que resume la energía total y el costo de un sistema; aquí '
                                   'se usa para balancear la velocidad frente al consumo de batería.'}],
},
 'm08': {'slug': 'm08',
         'folio_id': 'M.08',
         'glossary': [{'id': 'grassmann-projection',
                       'symbol': 'Π_T',
                       'term_en': 'Grassmann Projection',
                       'term_es': 'Proyección de Grassmann',
                       'plain_en': 'The process of compressing a complex light spectrum into just three '
                                   'signals that our cone cells can understand.',
                       'plain_es': 'El proceso de comprimir un espectro de luz complejo en solo tres señales '
                                   'que nuestras células cono pueden entender.'},
                      {'id': 'metamer',
                       'symbol': 'ker(Π_T)',
                       'term_en': 'Metamer',
                       'term_es': 'Metámero',
                       'plain_en': 'Two different light spectra that look exactly the same to a human '
                                   'observer because they project to the same 3D point.',
                       'plain_es': 'Dos espectros de luz diferentes que se ven exactamente igual para un '
                                   'humano porque se proyectan al mismo punto 3D.'},
                      {'id': 'riemannian-metric',
                       'symbol': 'ds²',
                       'term_en': 'Riemannian Metric',
                       'term_es': 'Métrica Riemanniana',
                       'plain_en': 'A mathematical ruler that measures distance on a curved surface, '
                                   'accounting for how our sensitivity changes across different colors.',
                       'plain_es': 'Una regla matemática que mide la distancia en una superficie curva, '
                                   'tomando en cuenta cómo cambia nuestra sensibilidad entre colores.'},
                      {'id': 'geodesic',
                       'symbol': 'ẍ^k + Γ^k_ij ẋ^i ẋ^j = 0',
                       'term_en': 'Geodesic',
                       'term_es': 'Geodésica',
                       'plain_en': 'The shortest possible path between two points on a curved space, similar '
                                   'to how planes fly arcs over the Earth.',
                       'plain_es': 'La ruta más corta posible entre dos puntos en un espacio curvo, similar '
                                   'a cómo los aviones vuelan en arco sobre la Tierra.'}],
},
 'm09': {'slug': 'm09',
         'folio_id': 'M.09',
         'glossary': [{'id': 'wasserstein-dist',
                       'symbol': 'W₂²',
                       'term_en': 'Squared Wasserstein-2 Distance',
                       'term_es': 'Distancia Wasserstein-2 al Cuadrado',
                       'plain_en': 'A measure of the minimum total effort needed to move one distribution of '
                                   'mass into another.',
                       'plain_es': 'Una medida del esfuerzo total mínimo necesario para mover una '
                                   'distribución de masa a otra.'},
                      {'id': 'sinkhorn-reg',
                       'symbol': 'ε',
                       'term_en': 'Entropic Regularization',
                       'term_es': 'Regularización Entrópica',
                       'plain_en': 'A smoothing parameter that makes the optimal transport problem easier to '
                                   'solve numerically by adding a blur effect.',
                       'plain_es': 'Un parámetro de suavizado que hace que el problema de transporte óptimo '
                                   'sea más fácil de resolver numéricamente al añadir un efecto de '
                                   'desenfoque.'},
                      {'id': 'brenier-map',
                       'symbol': '∇Φ',
                       'term_en': 'Brenier Map',
                       'term_es': 'Mapa de Brenier',
                       'plain_en': 'The optimal way to move mass, which can be expressed as the gradient of '
                                   'a convex function.',
                       'plain_es': 'La forma óptima de mover la masa, que puede expresarse como el gradiente '
                                   'de una función convexa.'},
                      {'id': 'density-rho',
                       'symbol': 'ρ',
                       'term_en': 'Mass Density',
                       'term_es': 'Densidad de Masa',
                       'plain_en': 'The amount of material present at a specific point in space at a given '
                                   'time.',
                       'plain_es': 'La cantidad de material presente en un punto específico del espacio en '
                                   'un momento dado.'}],
},
 'm10': {'slug': 'm10',
         'folio_id': 'M.10',
         'glossary': [{'id': 'betti-numbers',
                       'symbol': 'β_k',
                       'term_en': 'Betti Numbers',
                       'term_es': 'Números de Betti',
                       'plain_en': 'Numbers that count the holes in a shape: β₀ counts connected pieces, β₁ '
                                   'counts circular loops, and β₂ counts voids or cavities.',
                       'plain_es': 'Números que cuentan los huecos de una forma: β₀ cuenta las piezas '
                                   'conectadas, β₁ cuenta los ciclos o anillos, y β₂ cuenta los vacíos o '
                                   'cavidades.'},
                      {'id': 'vietoris-rips-filtration',
                       'symbol': 'VR(t)',
                       'term_en': 'Vietoris–Rips Filtration',
                       'term_es': 'Filtración de Vietoris–Rips',
                       'plain_en': 'A process of connecting dots with edges and faces whenever the distance '
                                   'between them is less than a growing threshold t.',
                       'plain_es': 'Un proceso de conectar puntos con aristas y caras siempre que la '
                                   'distancia entre ellos sea menor a un umbral t que va creciendo.'},
                      {'id': 'euler-poincare-invariant',
                       'symbol': 'χ',
                       'term_en': 'Euler–Poincaré Invariant',
                       'term_es': 'Invariante de Euler–Poincaré',
                       'plain_en': "A single number that describes a shape's structure by alternating the "
                                   'sum of its Betti numbers (β₀ − β₁ + β₂).',
                       'plain_es': 'Un solo número que describe la estructura de una forma mediante la suma '
                                   'alternada de sus números de Betti (β₀ − β₁ + β₂).'},
                      {'id': 'bottleneck-stability',
                       'symbol': 'd_B',
                       'term_en': 'Bottleneck Stability',
                       'term_es': 'Estabilidad de Bottleneck',
                       'plain_en': "A guarantee that small changes or noise in the input data won't "
                                   'drastically change the resulting persistence barcodes.',
                       'plain_es': 'Una garantía de que cambios pequeños o ruido en los datos de entrada no '
                                   'alterarán drásticamente los códigos de barras de persistencia '
                                   'resultantes.'}],
},
 'm11': {'slug': 'm11',
         'folio_id': 'M.11',
         'glossary': [{'id': 'hausdorff-dimension',
                       'symbol': 'dim_H',
                       'term_en': 'Hausdorff Dimension',
                       'term_es': 'Dimensión de Hausdorff',
                       'plain_en': 'A way to measure the size of a set that allows for fractional values, '
                                   'which is essential for describing fractals.',
                       'plain_es': 'Una forma de medir el tamaño de un conjunto que permite valores '
                                   'fraccionarios, lo cual es esencial para describir fractales.'},
                      {'id': 'kakeya-set',
                       'symbol': 'K',
                       'term_en': 'Kakeya Set',
                       'term_es': 'Conjunto de Kakeya',
                       'plain_en': 'A set in space that contains a unit line segment pointing in every '
                                   'possible direction.',
                       'plain_es': 'Un conjunto en el espacio que contiene un segmento de línea unitario '
                                   'apuntando en todas las direcciones posibles.'},
                      {'id': 'zero-density-estimate',
                       'symbol': 'N(σ, T)',
                       'term_en': 'Zero-Density Estimate',
                       'term_es': 'Estimación de Densidad Cero',
                       'plain_en': 'A mathematical bound on how many zeros of the Riemann zeta function can '
                                   'exist in a specific region of the critical strip.',
                       'plain_es': 'Un límite matemático sobre cuántos ceros de la función zeta de Riemann '
                                   'pueden existir en una región específica de la franja crítica.'},
                      {'id': 'delta-tube',
                       'symbol': 'δ-tube',
                       'term_en': 'Delta-Tube',
                       'term_es': 'Tubo Delta',
                       'plain_en': 'A very thin cylinder of radius δ used to approximate line segments when '
                                   'calculating volumes in Kakeya problems.',
                       'plain_es': 'Un cilindro muy delgado de radio δ que se usa para aproximar segmentos '
                                   'de línea al calcular volúmenes en problemas de Kakeya.'}],
},
 'm13': {'slug': 'm13',
         'folio_id': 'M.13',
         'glossary': [{'id': 'independence-number',
                       'symbol': 'α(G)',
                       'term_en': 'Independence Number',
                       'term_es': 'Número de Independencia',
                       'plain_en': 'The size of the largest set of vertices in a graph where no two vertices '
                                   'are connected by an edge.',
                       'plain_es': 'El tamaño del conjunto más grande de vértices en un grafo donde ninguno '
                                   'está conectado con otro por una arista.'},
                      {'id': 'shannon-capacity',
                       'symbol': 'Θ(G)',
                       'term_en': 'Shannon Capacity',
                       'term_es': 'Capacidad de Shannon',
                       'plain_en': 'The maximum rate of error-free information transmission per symbol as '
                                   'the block length grows toward infinity.',
                       'plain_es': 'La tasa máxima de transmisión de información sin errores por símbolo a '
                                   'medida que la longitud del bloque crece al infinito.'},
                      {'id': 'lovasz-theta',
                       'symbol': 'ϑ(G)',
                       'term_en': 'Lovász Theta',
                       'term_es': 'Theta de Lovász',
                       'plain_en': 'A mathematical value that acts as an upper bound for Shannon capacity, '
                                   'calculated using vectors in Euclidean space.',
                       'plain_es': 'Un valor matemático que sirve como límite superior para la capacidad de '
                                   'Shannon, calculado usando vectores en el espacio euclidiano.'},
                      {'id': 'strong-product',
                       'symbol': 'G ⊠ H',
                       'term_en': 'Strong Product',
                       'term_es': 'Producto Fuerte',
                       'plain_en': 'A way to combine two graphs where vertices are adjacent if they are '
                                   'adjacent or identical in both original graphs.',
                       'plain_es': 'Una forma de combinar dos grafos donde los vértices son adyacentes si '
                                   'son adyacentes o idénticos en ambos grafos originales.'}],
},
 'm14': {'slug': 'm14',
         'folio_id': 'M.14',
         'glossary': [{'id': 'sphere-packing-density',
                       'symbol': 'Δ_d',
                       'term_en': 'Sphere Packing Density',
                       'term_es': 'Densidad de Empaquetamiento de Esferas',
                       'plain_en': 'The fraction of a space that is filled by non-overlapping spheres of '
                                   'equal size.',
                       'plain_es': 'La fracción de un espacio que queda llena por esferas del mismo tamaño '
                                   'que no se enciman.'},
                      {'id': 'kissing-number',
                       'symbol': 'τ',
                       'term_en': 'Kissing Number',
                       'term_es': 'Número de Contacto (o de Beso)',
                       'plain_en': 'The maximum number of spheres that can touch a single central sphere at '
                                   'the same time.',
                       'plain_es': 'El número máximo de esferas que pueden tocar a una esfera central al '
                                   'mismo tiempo.'},
                      {'id': 'cohn-elkies-bound',
                       'symbol': 'f(x)',
                       'term_en': 'Cohn–Elkies Bound',
                       'term_es': 'Cota de Cohn–Elkies',
                       'plain_en': 'A mathematical ceiling on density calculated using Fourier transforms '
                                   'and linear programming.',
                       'plain_es': 'Un techo matemático para la densidad que se calcula usando transformadas '
                                   'de Fourier y programación lineal.'},
                      {'id': 'leech-lattice',
                       'symbol': 'Λ_24',
                       'term_en': 'Leech Lattice',
                       'term_es': 'Red de Leech',
                       'plain_en': 'An exceptionally dense and symmetric arrangement of spheres in '
                                   '24-dimensional space.',
                       'plain_es': 'Una organización de esferas en el espacio de 24 dimensiones que es '
                                   'excepcionalmente densa y simétrica.'}],
},
 'm15': {'slug': 'm15',
         'folio_id': 'M.15',
         'glossary': [{'id': 'diagonal-ramsey-number',
                       'symbol': 'R(k, k)',
                       'term_en': 'Diagonal Ramsey Number',
                       'term_es': 'Número de Ramsey Diagonal',
                       'plain_en': 'The minimum number of people you need in a room to guarantee that either '
                                   'k people all know each other or k people are all strangers.',
                       'plain_es': 'El número mínimo de personas que necesitas en un cuarto para garantizar '
                                   'que k personas se conozcan entre sí o que k personas sean completas '
                                   'desconocidas.'},
                      {'id': 'paley-graph',
                       'symbol': 'P(17)',
                       'term_en': 'Paley Graph',
                       'term_es': 'Grafo de Paley',
                       'plain_en': 'A specific way of coloring a graph using quadratic residues in finite '
                                   'fields to avoid monochromatic cliques.',
                       'plain_es': 'Una forma específica de colorear un grafo usando residuos cuadráticos en '
                                   'campos finitos para evitar cliques monocromáticos.'},
                      {'id': 'first-moment-floor',
                       'symbol': 'n_1(k, p)',
                       'term_en': 'First-Moment Floor',
                       'term_es': 'Piso del Primer Momento',
                       'plain_en': 'A lower bound for Ramsey numbers calculated by finding where the '
                                   'expected number of monochromatic cliques is less than 1.',
                       'plain_es': 'Un límite inferior para los números de Ramsey que se calcula buscando '
                                   'dónde el número esperado de cliques monocromáticos es menor a 1.'},
                      {'id': 'monochromatic-clique',
                       'symbol': 'K_k',
                       'term_en': 'Monochromatic Clique',
                       'term_es': 'Clique Monocromático',
                       'plain_en': 'A group of k vertices where every single connection between them is the '
                                   'exact same color.',
                       'plain_es': 'Un grupo de k vértices donde cada una de las conexiones entre ellos es '
                                   'exactamente del mismo color.'}],
},
 'm16': {'slug': 'm16',
         'folio_id': 'M.16',
         'glossary': [{'id': 'r3-n',
                       'symbol': 'r_3(N)',
                       'term_en': 'Maximum 3-AP-free Size',
                       'term_es': 'Tamaño Máximo Libre de 3-AP',
                       'plain_en': 'The largest possible size of a set of numbers up to N that contains no '
                                   'three numbers spaced equally apart.',
                       'plain_es': 'El tamaño más grande posible de un conjunto de números hasta N que no '
                                   'contenga tres números con la misma distancia entre ellos.'},
                      {'id': 'ternary-cantor',
                       'symbol': 'C_3(N)',
                       'term_en': 'Ternary Cantor Construction',
                       'term_es': 'Construcción de Cantor Ternaria',
                       'plain_en': 'A method of building 3-AP-free sets by using only digits 0 and 1 in base '
                                   '3, scaling as N^0.63093.',
                       'plain_es': 'Un método para crear conjuntos libres de 3-AP usando solo los dígitos 0 '
                                   'y 1 en base 3, creciendo como N^0.63093.'},
                      {'id': 'behrend-shell',
                       'symbol': 'B(d, m)',
                       'term_en': 'Behrend Spherical Shell',
                       'term_es': 'Capa Esférica de Behrend',
                       'plain_en': 'A dense 3-AP-free set created by projecting points from a '
                                   'high-dimensional sphere onto a line.',
                       'plain_es': 'Un conjunto libre de 3-AP muy denso creado al proyectar puntos de una '
                                   'esfera de alta dimensión sobre una línea.'},
                      {'id': 'log-exponent',
                       'symbol': 'β',
                       'term_en': 'Logarithmic Exponent',
                       'term_es': 'Exponente Logarítmico',
                       'plain_en': 'The value in the exponent of the density bound that determines how fast '
                                   'the maximum set size shrinks relative to N.',
                       'plain_es': 'El valor en el exponente del límite de densidad que determina qué tan '
                                   'rápido disminuye el tamaño máximo del conjunto respecto a N.'}],
},
 'm17': {'slug': 'm17',
         'folio_id': 'M.17',
         'glossary': [{'id': 'chromatic-number',
                       'symbol': 'χ(ℝ²)',
                       'term_en': 'Chromatic Number of the Plane',
                       'term_es': 'Número Cromático del Plano',
                       'plain_en': 'The minimum number of colors needed to color every point in a 2D plane '
                                   'so that no two points exactly 1 unit apart have the same color.',
                       'plain_es': 'El número mínimo de colores necesarios para pintar cada punto de un '
                                   'plano 2D, de modo que ningún par de puntos a una distancia exacta de 1 '
                                   'unidad tenga el mismo color.'},
                      {'id': 'moser-spindle',
                       'symbol': 'Moser Spindle',
                       'term_en': 'Moser Spindle',
                       'term_es': 'Huso de Moser',
                       'plain_en': 'A specific arrangement of 7 vertices and 11 edges that proves the plane '
                                   'cannot be colored with only 3 colors.',
                       'plain_es': 'Una configuración específica de 7 vértices y 11 aristas que demuestra '
                                   'que el plano no puede colorearse usando solo 3 colores.'},
                      {'id': 'independence-number',
                       'symbol': 'α',
                       'term_en': 'Independence Number',
                       'term_es': 'Número de Independencia',
                       'plain_en': 'The size of the largest set of vertices in a graph where no two vertices '
                                   'in the set are connected by an edge.',
                       'plain_es': 'El tamaño del conjunto más grande de vértices en un grafo donde ningún '
                                   'par de vértices del conjunto esté conectado por una arista.'},
                      {'id': 'unit-distance-graph',
                       'symbol': 'UDG',
                       'term_en': 'Unit-Distance Graph',
                       'term_es': 'Grafo de Distancia Unitaria',
                       'plain_en': 'A graph where an edge exists between two vertices if and only if the '
                                   'distance between them is exactly 1.',
                       'plain_es': 'Un grafo donde existe una arista entre dos vértices si, y solo si, la '
                                   'distancia entre ellos es exactamente 1.'}],
},
 'm18': {'slug': 'm18',
         'folio_id': 'M.18',
         'glossary': [{'id': 'distinct-distances',
                       'symbol': 'D(P)',
                       'term_en': 'Distinct Distances',
                       'term_es': 'Distancias Distintas',
                       'plain_en': 'The number of unique lengths found when measuring the distance between '
                                   'every possible pair of points in a set.',
                       'plain_es': 'La cantidad de longitudes únicas que encuentras al medir la distancia '
                                   'entre cada par posible de puntos en un conjunto.'},
                      {'id': 'equal-length-quadruples',
                       'symbol': 'Q(P)',
                       'term_en': 'Equal-Length Quadruples',
                       'term_es': 'Cuádruples de Longitud Igual',
                       'plain_en': 'A count of how many sets of four points form two pairs that share the '
                                   'exact same distance.',
                       'plain_es': 'El conteo de cuántos grupos de cuatro puntos forman dos pares que '
                                   'comparten exactamente la misma distancia.'},
                      {'id': 'hexagonal-patch',
                       'symbol': 'H_R',
                       'term_en': 'Symmetric Hexagonal Patch',
                       'term_es': 'Parche Hexagonal Simétrico',
                       'plain_en': 'A specific clipping of a 60-degree triangular lattice that minimizes the '
                                   'number of distinct distances by keeping the shape compact.',
                       'plain_es': 'Un recorte específico de una red triangular de 60 grados que minimiza '
                                   'las distancias distintas al mantener la forma compacta.'},
                      {'id': 'rigid-motion-lift',
                       'symbol': "ℓ_{p,p'}(z)",
                       'term_en': 'Rigid-Motion Line Lift',
                       'term_es': 'Elevación de Línea de Movimiento Rígido',
                       'plain_en': 'A method of representing 2D rotations and translations as lines in 3D '
                                   'space to find equal-distance pairs.',
                       'plain_es': 'Un método para representar rotaciones y traslaciones 2D como líneas en '
                                   'un espacio 3D para encontrar pares con la misma distancia.'}],
},
 'm19': {'slug': 'm19',
         'folio_id': 'M.19',
         'glossary': [{'id': 'module-lwe',
                       'symbol': 'MLWE',
                       'term_en': 'Module Learning With Errors',
                       'term_es': 'Aprendizaje con Errores en Módulos',
                       'plain_en': 'A mathematical puzzle where you try to find a secret vector in a '
                                   'high-dimensional grid, but the points are slightly shifted by random '
                                   'noise.',
                       'plain_es': 'Un acertijo matemático donde intentas hallar un vector secreto en una '
                                   'red de dimensiones altas, pero los puntos están ligeramente movidos por '
                                   'ruido aleatorio.'},
                      {'id': 'polynomial-ring',
                       'symbol': 'R_q',
                       'term_en': 'Polynomial Ring',
                       'term_es': 'Anillo de Polinomios',
                       'plain_en': 'A system for doing math with polynomials where results are kept within a '
                                   'fixed size and wrapped around a prime number q = 3329.',
                       'plain_es': 'Un sistema para hacer cálculos con polinomios donde los resultados se '
                                   'mantienen en un tamaño fijo y se ajustan mediante el número primo q = '
                                   '3329.'},
                      {'id': 'binomial-noise',
                       'symbol': 'η',
                       'term_en': 'Centered Binomial Noise',
                       'term_es': 'Ruido Binomial Centrado',
                       'plain_en': 'Small, random errors added to the public key to hide the secret; it acts '
                                   'like a digital fog that only the private key can clear.',
                       'plain_es': 'Errores pequeños y aleatorios que se añaden a la llave pública para '
                                   'esconder el secreto; funciona como una niebla digital que solo la llave '
                                   'privada puede despejar.'},
                      {'id': 'decapsulation-failure',
                       'symbol': 'δ',
                       'term_en': 'Decapsulation Failure',
                       'term_es': 'Falla de Decapsulación',
                       'plain_en': 'The rare event where the noise is so large that the receiver cannot '
                                   'correctly recover the original secret key.',
                       'plain_es': 'El evento poco común donde el ruido es tan grande que quien recibe el '
                                   'mensaje no puede recuperar la llave secreta original.'}],
}}
