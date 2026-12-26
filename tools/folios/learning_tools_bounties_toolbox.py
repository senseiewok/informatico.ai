#!/usr/bin/env python3
"""Law 25: Cognitive-Science Learning Architecture metadata for Bounties (B.01-B.06) and Toolbox (X.01-X.08).

All Spanish (`*_es`) prompts strictly use natural Mexico City `tú`-form Spanish (`es-MX`).
"""
from __future__ import annotations

LEARNING_TOOLS_BOUNTIES_TOOLBOX: dict[str, dict] = {'b01': {'slug': 'b01',
         'folio_id': 'B.01',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you have a set of numbers in the range [1, 500], what happens if you try '
                                'to pick 30 numbers such that every possible pair sum is unique?',
                 'question_es': 'Si tienes un conjunto de números en el rango [1, 500], ¿qué pasa si '
                                'intentas elegir 30 números de modo que cada suma de pares sea única?',
                 'choices': [{'id': 'a',
                              'label_en': 'It is always possible using the Mian-Chowla greedy method',
                              'label_es': 'Siempre es posible usando el método voraz de Mian-Chowla',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It is impossible because it exceeds the Erdős-Turán-Lindström '
                                          'bound',
                              'label_es': 'Es imposible porque excede el límite de Erdős-Turán-Lindström',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The set will have exactly 210 unique sums',
                              'label_es': 'El conjunto tendrá exactamente 210 sumas únicas',
                              'correct': False}],
                 'explain_en': 'For N = 500, the upper bound is approximately 28.0894; picking 30 elements '
                               'forces at least one duplicate sum.',
                 'explain_es': 'Para N = 500, el límite superior es aproximadamente 28.0894; elegir 30 '
                               'elementos fuerza que haya al menos una suma duplicada.',
                 'try_cta_en': 'Test the bound and the greedy construction in the workbench below!',
                 'try_cta_es': '¡Prueba el límite y la construcción voraz en el banco de trabajo de abajo!'},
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
                       'plain_en': 'The theoretical maximum number of elements a Sidon set can have within a '
                                   'range N.',
                       'plain_es': 'El máximo teórico de elementos que puede tener un conjunto de Sidon '
                                   'dentro de un rango N.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Verifying the B₂ Invariant',
                            'title_es': 'Verificando el Invariante B₂',
                            'intro_en': 'We check if a set A is a Sidon set by ensuring the number of unique '
                                        'sums equals the total number of unordered pairs.',
                            'intro_es': 'Verificamos si un conjunto A es un conjunto de Sidon asegurando que '
                                        'el número de sumas únicas sea igual al total de pares no ordenados.',
                            'step1_label_en': 'Step 1 · Full Example (Set A = {1, 2, 5})',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Conjunto A = {1, 2, 5})',
                            'step1_body_en': 'Pairs: (1,1)=2, (1,2)=3, (1,5)=6, (2,2)=4, (2,5)=7, (5,5)=10. '
                                             'Total sums: 6. Formula: 3(3+1)/2 = 6. Result: PASS.',
                            'step1_body_es': 'Pares: (1,1)=2, (1,2)=3, (1,5)=6, (2,2)=4, (2,5)=7, (5,5)=10. '
                                             'Sumas totales: 6. Fórmula: 3(3+1)/2 = 6. Resultado: PASA.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Set A = {1, 3, 4})',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Conjunto A = {1, 3, 4})',
                            'step2_body_en': 'Pairs: (1,1)=2, (1,3)=4, (1,4)=5, (3,3)=6, (3,4)=7, (4,4)=8. '
                                             'All sums are unique. Total sums: 6. Formula: 3(3+1)/2 = 6. '
                                             'Result: PASS.',
                            'step2_body_es': 'Pares: (1,1)=2, (1,3)=4, (1,4)=5, (3,3)=6, (3,4)=7, (4,4)=8. '
                                             'Todas las sumas son únicas. Sumas totales: 6. Fórmula: '
                                             '3(3+1)/2 = 6. Resultado: PASA.',
                            'step3_label_en': 'Step 3 · Your Turn (Set A = {1, 2, 3})',
                            'step3_label_es': 'Paso 3 · Tu Turno (Conjunto A = {1, 2, 3})',
                            'step3_question_en': 'Does the set {1, 2, 3} satisfy the Sidon B₂ property?',
                            'step3_question_es': '¿El conjunto {1, 2, 3} cumple con la propiedad de Sidon '
                                                 'B₂?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Yes, it has 6 unique sums',
                                               'label_es': 'Sí, tiene 6 sumas únicas',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'No, because 1+3 = 2+2',
                                               'label_es': 'No, porque 1+3 = 2+2',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'Yes, because it is within the ETL bound',
                                               'label_es': 'Sí, porque está dentro del límite ETL',
                                               'correct': False}],
                            'step3_explain_en': 'The sums are {2, 3, 4, 4, 5, 6}. The duplicate sum 4 breaks '
                                                'the B₂ invariant.',
                            'step3_explain_es': 'Las sumas son {2, 3, 4, 4, 5, 6}. La suma duplicada 4 rompe '
                                                'el invariante B₂.'},
         'micro_checks': [{'id': 'b01-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'If you increase the Interval Horizon N from 500 to 900, what '
                                          'happens to the Erdős-Turán-Lindström upper bound?',
                           'question_es': 'Si aumentas el Horizonte de Intervalo N de 500 a 900, ¿qué pasa '
                                          'con el límite superior de Erdős-Turán-Lindström?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It decreases',
                                        'label_es': 'Disminuye',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It stays the same',
                                        'label_es': 'Se mantiene igual',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It increases (from ~28 to ~36)',
                                        'label_es': 'Aumenta (de ~28 a ~36)',
                                        'correct': True}],
                           'explain_en': 'The bound √N + N^(1/4) + 1 grows as N increases, allowing for '
                                         'larger Sidon sets.',
                           'explain_es': 'El límite √N + N^(1/4) + 1 crece a medida que N aumenta, '
                                         'permitiendo conjuntos de Sidon más grandes.'},
                          {'id': 'b01-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'According to the B₂ rule, if you have a set of size k, how many '
                                          'unique pairwise sums must you have to avoid a collision?',
                           'question_es': 'Según la regla B₂, si tienes un conjunto de tamaño k, ¿cuántas '
                                          'sumas de pares únicas debes tener para evitar una colisión?',
                           'choices': [{'id': 'a',
                                        'label_en': 'k(k+1)/2',
                                        'label_es': 'k(k+1)/2',
                                        'correct': True},
                                       {'id': 'b', 'label_en': 'k^2', 'label_es': 'k^2', 'correct': False},
                                       {'id': 'c',
                                        'label_en': '√N + N^(1/4) + 1',
                                        'label_es': '√N + N^(1/4) + 1',
                                        'correct': False}],
                           'explain_en': 'A Sidon set must have exactly k(k+1)/2 distinct sums for its '
                                         'unordered pairs.',
                           'explain_es': 'Un conjunto de Sidon debe tener exactamente k(k+1)/2 sumas '
                                         'distintas para sus pares no ordenados.'}]},
 'b02': {'slug': 'b02',
         'folio_id': 'B.02',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If your physical gate error rate p_phys is below the threshold p_th (0.01), '
                                'what happens to the logical error rate P_L as you increase the code '
                                'distance d?',
                 'question_es': 'Si tu tasa de error físico p_phys está por debajo del umbral p_th (0.01), '
                                '¿qué pasa con la tasa de error lógico P_L conforme aumentas la distancia '
                                'del código d?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases linearly',
                              'label_es': 'Aumenta linealmente',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases exponentially',
                              'label_es': 'Disminuye exponencialmente',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant',
                              'label_es': 'Se mantiene constante',
                              'correct': False}],
                 'explain_en': 'When p_phys < p_th, increasing the odd distance d drives the logical error '
                               'rate P_L down exponentially according to the scaling law.',
                 'explain_es': 'Cuando p_phys < p_th, aumentar la distancia impar d reduce la tasa de error '
                               'lógico P_L de forma exponencial según la ley de escalado.',
                 'try_cta_en': 'Test the exponential suppression in the workbench below!',
                 'try_cta_es': '¡Prueba la supresión exponencial en el workbench de abajo!'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculating the Qubit Footprint for FeMoCo',
                            'title_es': 'Calculando la Huella de Qubits para FeMoCo',
                            'intro_en': "Let's determine the total physical qubits needed to simulate the "
                                        'FeMoCo enzyme with a specific error target.',
                            'intro_es': 'Vamos a determinar el total de qubits físicos necesarios para '
                                        'simular la enzima FeMoCo con un objetivo de error específico.',
                            'step1_label_en': 'Step 1 · Full Example (Logical Error)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Error Lógico)',
                            'step1_body_en': 'Given p_phys = 0.001, p_th = 0.01, and d = 27: P_L = 0.03 * '
                                             '(0.001 / 0.01)^((27+1)/2) = 0.03 * (0.1)^14 = 3.00 * 10^-16. '
                                             'This is well below the 10^-12 ceiling.',
                            'step1_body_es': 'Dados p_phys = 0.001, p_th = 0.01 y d = 27: P_L = 0.03 * '
                                             '(0.001 / 0.01)^((27+1)/2) = 0.03 * (0.1)^14 = 3.00 * 10^-16. '
                                             'Esto está muy por debajo del límite de 10^-12.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Physical Footprint)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Huella Física)',
                            'step2_body_en': 'To find the total qubits (Q_phys), we use the formula Q_phys = '
                                             '2 * N_tiles * d^2. With N_tiles = 294 and d = 27, the '
                                             'calculation is: 2 * 294 * 27^2 = 2 * 294 * 729 = 428,652 '
                                             'physical qubits.',
                            'step2_body_es': 'Para hallar los qubits totales (Q_phys), usamos la fórmula '
                                             'Q_phys = 2 * N_tiles * d^2. Con N_tiles = 294 y d = 27, el '
                                             'cálculo es: 2 * 294 * 27^2 = 2 * 294 * 729 = 428,652 qubits '
                                             'físicos.',
                            'step3_label_en': 'Step 3 · Your Turn (Threshold Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Verificación de Umbral)',
                            'step3_question_en': 'If you increase the code distance d while the physical '
                                                 'error rate p_phys is 0.015 (above the threshold p_th = '
                                                 '0.01), what happens to the logical error rate P_L?',
                            'step3_question_es': 'Si aumentas la distancia del código d mientras la tasa de '
                                                 'error físico p_phys es 0.015 (por encima del umbral p_th = '
                                                 '0.01), ¿qué pasa con la tasa de error lógico P_L?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It continues to drop exponentially',
                                               'label_es': 'Sigue bajando exponencialmente',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It fails to be suppressed (the condition is '
                                                           'broken)',
                                               'label_es': 'No se logra suprimir (se rompe la condición)',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'It drops linearly',
                                               'label_es': 'Baja linealmente',
                                               'correct': False}],
                            'step3_explain_en': 'Exponential suppression only occurs when p_phys < p_th; if '
                                                'the error rate is above the threshold, widening the lattice '
                                                'fails to reduce the error.',
                            'step3_explain_es': 'La supresión exponencial solo ocurre cuando p_phys < p_th; '
                                                'si la tasa de error está por encima del umbral, ampliar la '
                                                'red no reduce el error.'},
         'micro_checks': [{'id': 'b02-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'According to the physical qubit footprint formula, if you double '
                                          'the code distance d, by what factor does the number of physical '
                                          'qubits increase?',
                           'question_es': 'Según la fórmula de la huella de qubits físicos, si duplicas la '
                                          'distancia del código d, ¿por qué factor aumenta el número de '
                                          'qubits físicos?',
                           'choices': [{'id': 'a', 'label_en': '2x', 'label_es': '2 veces', 'correct': False},
                                       {'id': 'b', 'label_en': '4x', 'label_es': '4 veces', 'correct': True},
                                       {'id': 'c',
                                        'label_en': '8x',
                                        'label_es': '8 veces',
                                        'correct': False}],
                           'explain_en': 'Since Q_phys scales with d^2, doubling d (2^2) results in a '
                                         'fourfold increase in the total physical qubit count.',
                           'explain_es': 'Como Q_phys escala con d^2, duplicar d (2^2) resulta en un aumento '
                                         'de cuatro veces en el conteo total de qubits físicos.'},
                          {'id': 'b02-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the reference layout for FeMoCo, how many logical tiles are '
                                          'dedicated specifically to magic-state distillation (factories)?',
                           'question_es': 'En el diseño de referencia para FeMoCo, ¿cuántos tiles lógicos '
                                          'están dedicados específicamente a la destilación de estados '
                                          'mágicos (factorías)?',
                           'choices': [{'id': 'a', 'label_en': '180', 'label_es': '180', 'correct': True},
                                       {'id': 'b', 'label_en': '114', 'label_es': '114', 'correct': False},
                                       {'id': 'c', 'label_en': '294', 'label_es': '294', 'correct': False}],
                           'explain_en': 'The total of 294 tiles is split into 114 data/routing tiles and '
                                         '180 factory tiles.',
                           'explain_es': 'El total de 294 tiles se divide en 114 tiles de datos/enrutamiento '
                                         'y 180 tiles de factoría.'}]},
 'b03': {'slug': 'b03',
         'folio_id': 'B.03',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you reduce the concrete volume fraction (V/V₀) to 0.35 and assume a CO₂ '
                                'uptake of 12.4 kg/m², will the net embodied carbon (e_net) stay below the '
                                '45.0 kg CO₂e/m² target?',
                 'question_es': 'Si reduces la fracción de volumen de concreto (V/V₀) a 0.35 y asumes una '
                                'captura de CO₂ de 12.4 kg/m², ¿el carbono embebido neto (e_net) se '
                                'mantendrá por debajo del objetivo de 45.0 kg CO₂e/m²?',
                 'choices': [{'id': 'a',
                              'label_en': 'No, it will exceed 45.0 kg CO₂e/m²',
                              'label_es': 'No, superará los 45.0 kg CO₂e/m²',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'Yes, it will be approximately 39.40 kg CO₂e/m²',
                              'label_es': 'Sí, será aproximadamente 39.40 kg CO₂e/m²',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'Yes, but only if V/V₀ is increased to 0.70',
                              'label_es': 'Sí, pero solo si aumentas V/V₀ a 0.70',
                              'correct': False}],
                 'explain_en': 'With V/V₀ = 0.35, the initial carbon is 51.80 kg; subtracting the 12.4 kg '
                               'CO₂ uptake results in a net value of 39.40 kg CO₂e/m².',
                 'explain_es': 'Con V/V₀ = 0.35, el carbono inicial es de 51.80 kg; al restar la captura de '
                               '12.4 kg de CO₂, el resultado neto es de 39.40 kg CO₂e/m².',
                 'try_cta_en': 'Test this balance in the workbench below!',
                 'try_cta_es': '¡Prueba este balance en el workbench de abajo!'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculating Net Carbon and Compliance',
                            'title_es': 'Cálculo de Carbono Neto y Cumplimiento',
                            'intro_en': 'Follow the logic from volume reduction to final carbon '
                                        'verification.',
                            'intro_es': 'Sigue la lógica desde la reducción de volumen hasta la verificación '
                                        'final de carbono.',
                            'step1_label_en': 'Step 1 · Full Example (Net Carbon)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Carbono Neto)',
                            'step1_body_en': 'Given V/V₀ = 0.35 and m_CO₂ = 12.4: e_net = (148.0 * 0.35) - '
                                             '12.4 = 51.80 - 12.4 = 39.40 kg CO₂e/m².',
                            'step1_body_es': 'Dado V/V₀ = 0.35 y m_CO₂ = 12.4: e_net = (148.0 * 0.35) - 12.4 '
                                             '= 51.80 - 12.4 = 39.40 kg CO₂e/m².',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Compliance)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Cumplimiento)',
                            'step2_body_en': 'Using the surrogate formula: c/c₀ = 1.0 + 0.40(1 - 0.35)^1.35. '
                                             'Calculating (0.65)^1.35 ≈ 0.56, so c/c₀ = 1.0 + (0.40 * 0.56) '
                                             '= 1.224.',
                            'step2_body_es': 'Usando la fórmula sustituta: c/c₀ = 1.0 + 0.40(1 - 0.35)^1.35. '
                                             'Calculando (0.65)^1.35 ≈ 0.56, entonces c/c₀ = 1.0 + (0.40 * '
                                             '0.56) = 1.224.',
                            'step3_label_en': 'Step 3 · Your Turn (Verification)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Verificación)',
                            'step3_question_en': 'If you increase the volume fraction V/V₀ to 0.50 but keep '
                                                 'm_CO₂ at 12.4, what happens to the net carbon e_net?',
                            'step3_question_es': 'Si aumentas la fracción de volumen V/V₀ a 0.50 pero '
                                                 'mantienes m_CO₂ en 12.4, ¿qué pasa con el carbono neto '
                                                 'e_net?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It decreases',
                                               'label_es': 'Disminuye',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It increases to 61.60 kg CO₂e/m²',
                                               'label_es': 'Aumenta a 61.60 kg CO₂e/m²',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'It stays at 39.40 kg CO₂e/m²',
                                               'label_es': 'Se queda en 39.40 kg CO₂e/m²',
                                               'correct': False}],
                            'step3_explain_en': 'Increasing V/V₀ to 0.50 raises the base carbon to 74.0 (148 '
                                                '* 0.5); subtracting 12.4 results in 61.60 kg CO₂e/m².',
                            'step3_explain_es': 'Aumentar V/V₀ a 0.50 eleva el carbono base a 74.0 (148 * '
                                                '0.5); al restar 12.4 el resultado es 61.60 kg CO₂e/m².'},
         'micro_checks': [{'id': 'b03-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'According to the model, what is the maximum allowed value for the '
                                          'normalized compliance (c/c₀) to pass the model bound?',
                           'question_es': 'Según el modelo, ¿cuál es el valor máximo permitido para el '
                                          'cumplimiento normalizado (c/c₀) para pasar el límite del modelo?',
                           'choices': [{'id': 'a', 'label_en': '1.35', 'label_es': '1.35', 'correct': True},
                                       {'id': 'b',
                                        'label_en': '1.224',
                                        'label_es': '1.224',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '0.3878',
                                        'label_es': '0.3878',
                                        'correct': False}],
                           'explain_en': 'The model target specifically defines the compliance surrogate '
                                         'bound as c/c₀ < 1.35.',
                           'explain_es': 'El objetivo del modelo define específicamente que el límite del '
                                         'sustituto de cumplimiento es c/c₀ < 1.35.'},
                          {'id': 'b03-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If the CO₂ uptake (m_CO₂) drops to 0.0, what is the maximum V/V₀ '
                                          'allowed to keep e_net under 45.0 kg CO₂e/m²?',
                           'question_es': 'Si la captura de CO₂ (m_CO₂) cae a 0.0, ¿cuál es el V/V₀ máximo '
                                          'permitido para mantener e_net bajo 45.0 kg CO₂e/m²?',
                           'choices': [{'id': 'a', 'label_en': '0.35', 'label_es': '0.35', 'correct': False},
                                       {'id': 'b', 'label_en': '0.50', 'label_es': '0.50', 'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Approximately 0.304',
                                        'label_es': 'Aproximadamente 0.304',
                                        'correct': True}],
                           'explain_en': 'With m_CO₂ = 0, the limit is 45.0 / 148.0, which is approximately '
                                         '0.304.',
                           'explain_es': 'Con m_CO₂ = 0, el límite es 45.0 / 148.0, lo que es '
                                         'aproximadamente 0.304.'}]},
 'b04': {'slug': 'b04',
         'folio_id': 'B.04',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you lower the crown rise (f) of the parabolic vault while keeping the '
                                'span constant, what happens to the horizontal thrust (H) pushing against '
                                'the abutments?',
                 'question_es': 'Si bajas la altura de la corona (f) de la bóveda parabólica manteniendo el '
                                'claro constante, ¿qué pasa con el empuje horizontal (H) que presiona los '
                                'apoyos?',
                 'choices': [{'id': 'a',
                              'label_en': 'The thrust decreases',
                              'label_es': 'El empuje disminuye',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The thrust increases',
                              'label_es': 'El empuje aumenta',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The thrust remains unchanged',
                              'label_es': 'El empuje se mantiene igual',
                              'correct': False}],
                 'explain_en': 'Horizontal thrust H is inversely proportional to the rise f (H = qL²/8f), '
                               'meaning a flatter arch pushes harder against its supports.',
                 'explain_es': 'El empuje horizontal H es inversamente proporcional a la altura f (H = '
                               'qL²/8f), lo que significa que un arco más plano empuja con más fuerza sus '
                               'apoyos.',
                 'try_cta_en': 'Adjust the Vault Crown Rise slider to see the thrust change in real-time.',
                 'try_cta_es': 'Mueve el deslizador de Altura de la Corona para ver cómo cambia el empuje en '
                               'tiempo real.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculating Vault Thrust and Cooling',
                            'title_es': 'Cálculo de Empuje de Bóveda y Enfriamiento',
                            'intro_en': "Let's calculate the structural push and the thermal drop for a 16m "
                                        'span vault.',
                            'intro_es': 'Vamos a calcular el empuje estructural y la caída térmica para una '
                                        'bóveda de 16m de claro.',
                            'step1_label_en': 'Step 1 · Full Example (Thrust)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Empuje)',
                            'step1_body_en': 'For L = 16m, q = 8.0 kN/m, and f = 2.56m: H = (8.0 * 16^2) / '
                                             '(8 * 2.56) = 2048 / 20.48 = 100.00 kN.',
                            'step1_body_es': 'Para L = 16m, q = 8.0 kN/m y f = 2.56m: H = (8.0 * 16^2) / (8 '
                                             '* 2.56) = 2048 / 20.48 = 100.00 kN.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Net Flux)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Flujo Neto)',
                            'step2_body_en': 'Given ε_IR = 0.96, R_sol = 0.97, and I_sol = 1000 W/m²: q_net '
                                             '= (158.0 * 0.96) - 23.3 - (1 - 0.97) * 1000 = 151.68 - 23.3 - '
                                             '30.0 = 98.38 W/m².',
                            'step2_body_es': 'Dados ε_IR = 0.96, R_sol = 0.97 e I_sol = 1000 W/m²: q_net = '
                                             '(158.0 * 0.96) - 23.3 - (1 - 0.97) * 1000 = 151.68 - 23.3 - '
                                             '30.0 = 98.38 W/m².',
                            'step3_label_en': 'Step 3 · Your Turn (Temperature Drop)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Caída de Temperatura)',
                            'step3_question_en': 'Using q_net = 98.38 W/m² and h_c = 18.9 W/(m²·K), what is '
                                                 'the estimated ΔT?',
                            'step3_question_es': 'Usando q_net = 98.38 W/m² y h_c = 18.9 W/(m²·K), ¿cuál es '
                                                 'la ΔT estimada?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '-2.1 °C',
                                               'label_es': '-2.1 °C',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '-5.2 °C',
                                               'label_es': '-5.2 °C',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '-8.7 °C',
                                               'label_es': '-8.7 °C',
                                               'correct': False}],
                            'step3_explain_en': 'ΔT is calculated by dividing the net flux by the '
                                                'coefficient: -98.38 / 18.9 = -5.2 °C.',
                            'step3_explain_es': 'La ΔT se calcula dividiendo el flujo neto entre el '
                                                'coeficiente: -98.38 / 18.9 = -5.2 °C.'},
         'micro_checks': [{'id': 'b04-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'To keep the horizontal thrust H below 160.0 kN for the given 16m '
                                          'span and 8.0 kN/m load, what is the minimum required crown rise '
                                          '(f)?',
                           'question_es': 'Para mantener el empuje horizontal H por debajo de 160.0 kN para '
                                          'el claro de 16m y carga de 8.0 kN/m, ¿cuál es la altura mínima de '
                                          'la corona (f)?',
                           'choices': [{'id': 'a',
                                        'label_en': '1.60 m',
                                        'label_es': '1.60 m',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '2.56 m',
                                        'label_es': '2.56 m',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '0.80 m',
                                        'label_es': '0.80 m',
                                        'correct': False}],
                           'explain_en': 'The rules state that f ≥ 1.60 m (f/L ≥ 0.100) keeps the thrust H ≤ '
                                         '160.0 kN.',
                           'explain_es': 'Las reglas indican que f ≥ 1.60 m (f/L ≥ 0.100) mantiene el empuje '
                                         'H ≤ 160.0 kN.'},
                          {'id': 'b04-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If the solar reflectance (R_sol) drops to 0.90, what happens to '
                                          'the net cooling flux (q_net)?',
                           'question_es': 'Si la reflectancia solar (R_sol) cae a 0.90, ¿qué pasa con el '
                                          'flujo de enfriamiento neto (q_net)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It increases',
                                        'label_es': 'Aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It stays the same',
                                        'label_es': 'Se mantiene igual',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It decreases',
                                        'label_es': 'Disminuye',
                                        'correct': True}],
                           'explain_en': 'Lowering R_sol increases the amount of solar energy absorbed (1 - '
                                         'R_sol), which subtracts more from the net cooling flux.',
                           'explain_es': 'Bajar la R_sol aumenta la energía solar absorbida (1 - R_sol), lo '
                                         'que resta más al flujo de enfriamiento neto.'}]},
 'b05': {'slug': 'b05',
         'folio_id': 'B.05',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you increase the sensor noise (σ) while keeping the sparsity threshold '
                                '(λ) fixed at 0.05, what happens to the discovered PDE?',
                 'question_es': 'Si aumentas el ruido del sensor (σ) pero mantienes el umbral de dispersión '
                                '(λ) fijo en 0.05, ¿qué pasa con la EDP descubierta?',
                 'choices': [{'id': 'a',
                              'label_en': 'The PDE becomes simpler as noise cancels out the terms',
                              'label_es': 'La EDP se vuelve más simple porque el ruido cancela los términos',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'Spurious terms like u³ may leak into the equation',
                              'label_es': 'Términos espurios como u³ podrían filtrarse en la ecuación',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The viscosity term (u_xx) automatically increases in value',
                              'label_es': 'El término de viscosidad (u_xx) aumenta su valor automáticamente',
                              'correct': False}],
                 'explain_en': 'When noise σ increases such that 0.25 σ ≥ λ, the noise-induced weights '
                               'exceed the threshold, causing spurious terms to be retained instead of '
                               'pruned.',
                 'explain_es': 'Cuando el ruido σ aumenta hasta que 0.25 σ ≥ λ, los pesos inducidos por el '
                               'ruido superan el umbral, haciendo que se conserven términos espurios en '
                               'lugar de eliminarlos.',
                 'try_cta_en': 'Try raising σ above 0.20 in the workbench to see the discovery gate fail.',
                 'try_cta_es': 'Sube σ por encima de 0.20 en el workbench para ver cómo falla la compuerta '
                               'de descubrimiento.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Recovering the Viscous Burgers Equation',
                            'title_es': 'Recuperando la Ecuación de Burgers Viscosa',
                            'intro_en': "Let's trace how the system filters noise to find the true physics.",
                            'intro_es': 'Veamos cómo el sistema filtra el ruido para encontrar la física '
                                        'real.',
                            'step1_label_en': 'Step 1 · Full Example (Operator Library)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Librería de Operadores)',
                            'step1_body_en': 'We start with a library Θ(u) = [1, u, u_x, u·u_x, u_xx, u³]. '
                                             'With σ = 0.02, the raw weights for the physical terms are '
                                             'approx -0.9992 (u·u_x) and 0.0996 (u_xx), while noise terms '
                                             'are very small (e.g., 0.0036).',
                            'step1_body_es': 'Empezamos con una librería Θ(u) = [1, u, u_x, u·u_x, u_xx, '
                                             'u³]. Con σ = 0.02, los pesos brutos de los términos físicos '
                                             'son aprox -0.9992 (u·u_x) y 0.0996 (u_xx), mientras que los '
                                             'términos de ruido son muy pequeños (ej. 0.0036).',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (STLSQ Pruning)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Poda STLSQ)',
                            'step2_body_en': 'Apply the threshold λ = 0.05. Any weight |ξ_k| < 0.05 is set '
                                             'to zero. The noise terms [0.0036, -0.0044, 0.0030, 0.0050] are '
                                             "pruned, leaving only the support ['u*u_x', 'u_xx'].",
                            'step2_body_es': 'Aplica el umbral λ = 0.05. Cualquier peso |ξ_k| < 0.05 se '
                                             'vuelve cero. Los términos de ruido [0.0036, -0.0044, 0.0030, '
                                             "0.0050] se eliminan, dejando solo el soporte ['u*u_x', "
                                             "'u_xx'].",
                            'step3_label_en': 'Step 3 · Your Turn (Underfitting Risk)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Riesgo de Subajuste)',
                            'step3_question_en': 'If you set the threshold λ = 0.12, what happens to the '
                                                 'viscosity term (u_xx) which has a weight of 0.0996?',
                            'step3_question_es': 'Si fijas el umbral λ = 0.12, ¿qué pasa con el término de '
                                                 'viscosidad (u_xx) que tiene un peso de 0.0996?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It is retained because it is a physical term',
                                               'label_es': 'Se conserva porque es un término físico',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It is pruned to zero, leaving an inviscid '
                                                           'equation',
                                               'label_es': 'Se elimina a cero, dejando una ecuación '
                                                           'inviscida',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'It increases in value to match the threshold',
                                               'label_es': 'Aumenta su valor para coincidir con el umbral',
                                               'correct': False}],
                            'step3_explain_en': 'Since 0.0996 < 0.12, the STLSQ algorithm treats the '
                                                'viscosity term as noise and prunes it, resulting in an '
                                                'underfitted model.',
                            'step3_explain_es': 'Como 0.0996 < 0.12, el algoritmo STLSQ trata el término de '
                                                'viscosidad como ruido y lo elimina, resultando en un modelo '
                                                'subajustado.'},
         'micro_checks': [{'id': 'b05-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': "Which MDL score is selected as the optimal 'knee' for the model "
                                          'at σ = 0.02?',
                           'question_es': "¿Qué puntuación MDL se selecciona como el 'codo' óptimo para el "
                                          'modelo con σ = 0.02?',
                           'choices': [{'id': 'a',
                                        'label_en': '−1073.45 nats',
                                        'label_es': '−1073.45 nats',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '0.00 nats',
                                        'label_es': '0.00 nats',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '−10.73 nats',
                                        'label_es': '−10.73 nats',
                                        'correct': False}],
                           'explain_en': 'The Pareto MDL selection identifies the knee at C_tree = 6 with a '
                                         'value of -1073.45 nats.',
                           'explain_es': 'La selección de Pareto MDL identifica el codo en C_tree = 6 con un '
                                         'valor de -1073.45 nats.'},
                          {'id': 'b05-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'According to the Noise Rejection Bound, at what noise level (σ) '
                                          'does the threshold λ = 0.05 fail to stop spurious terms?',
                           'question_es': 'Según el Límite de Rechazo de Ruido, ¿en qué nivel de ruido (σ) '
                                          'el umbral λ = 0.05 deja de detener los términos espurios?',
                           'choices': [{'id': 'a',
                                        'label_en': 'σ = 0.02',
                                        'label_es': 'σ = 0.02',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'σ = 0.05',
                                        'label_es': 'σ = 0.05',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'σ = 0.20',
                                        'label_es': 'σ = 0.20',
                                        'correct': True}],
                           'explain_en': 'The bound is 0.25 σ < λ. For λ = 0.05, the limit is σ < 0.20; at σ '
                                         '= 0.20, spurious terms begin to leak.',
                           'explain_es': 'El límite es 0.25 σ < λ. Para λ = 0.05, el límite es σ < 0.20; a '
                                         'partir de σ = 0.20, los términos espurios empiezan a filtrarse.'}]},
 'b06': {'slug': 'b06',
         'folio_id': 'B.06',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you increase the MPS bond dimension χ from 64 to 128, what happens to '
                                'the capacity to represent the entanglement entropy S_vN?',
                 'question_es': 'Si aumentas la dimensión del enlace MPS χ de 64 a 128, ¿qué pasa con la '
                                'capacidad para representar la entropía de entrelazamiento S_vN?',
                 'choices': [{'id': 'a',
                              'label_en': 'The capacity decreases because the system becomes too complex',
                              'label_es': 'La capacidad disminuye porque el sistema se vuelve demasiado '
                                          'complejo',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The capacity increases because ln(χ) grows, providing a larger '
                                          'bound for S_vN',
                              'label_es': 'La capacidad aumenta porque ln(χ) crece, proporcionando un límite '
                                          'mayor para S_vN',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The capacity remains constant as S_vN depends only on chain '
                                          'length L',
                              'label_es': 'La capacidad se mantiene constante ya que S_vN depende solo de la '
                                          'longitud de la cadena L',
                              'correct': False}],
                 'explain_en': 'The bond dimension χ determines the maximum entanglement entropy a state can '
                               'carry, defined by the bound ln(χ).',
                 'explain_es': 'La dimensión del enlace χ determina la entropía de entrelazamiento máxima '
                               'que un estado puede transportar, definida por el límite ln(χ).',
                 'try_cta_en': 'Adjust the χ slider in the workbench to see how it bounds the CFT '
                               'entanglement.',
                 'try_cta_es': 'Ajusta el deslizador de χ en el banco de trabajo para ver cómo limita el '
                               'entrelazamiento CFT.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Verifying Gauge Stability and Entanglement',
                            'title_es': 'Verificación de Estabilidad Gauge y Entrelazamiento',
                            'intro_en': "Let's verify if a system is anomaly-free and if the MPS can "
                                        'represent its entanglement.',
                            'intro_es': 'Vamos a verificar si un sistema está libre de anomalías y si el MPS '
                                        'puede representar su entrelazamiento.',
                            'step1_label_en': 'Step 1 · Full Example (Anomaly Check)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Chequeo de Anomalía)',
                            'step1_body_en': 'We sum the cubic hypercharges of the Weyl multiplets. For the '
                                             'Standard Model, Tr[Y³] = 0. Since 0 < 10⁻¹², the system is '
                                             'anomaly-free.',
                            'step1_body_es': 'Sumamos las hipercargas cúbicas de los multipletes de Weyl. '
                                             'Para el Modelo Estándar, Tr[Y³] = 0. Como 0 < 10⁻¹², el '
                                             'sistema está libre de anomalías.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Entanglement Bound)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Límite de Entrelazamiento)',
                            'step2_body_en': 'Given S_vN = 0.8828 nats and χ = 64, we calculate the '
                                             'capacity: ln(64) = 4.1589. Since 4.1589 ≥ 0.8828, the MPS can '
                                             'represent the state.',
                            'step2_body_es': 'Dado S_vN = 0.8828 nats y χ = 64, calculamos la capacidad: '
                                             'ln(64) = 4.1589. Como 4.1589 ≥ 0.8828, el MPS puede '
                                             'representar el estado.',
                            'step3_label_en': 'Step 3 · Your Turn (Perturbation Effect)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Efecto de Perturbación)',
                            'step3_question_en': 'If a hypercharge perturbation δY is introduced such that '
                                                 'Tr[Y³] becomes 0.05, what is the verdict?',
                            'step3_question_es': 'Si se introduce una perturbación de hipercarga δY tal que '
                                                 'Tr[Y³] sea 0.05, ¿cuál es el veredicto?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'The system remains stable',
                                               'label_es': 'El sistema permanece estable',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'The system is anomaly-free',
                                               'label_es': 'El sistema está libre de anomalías',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'Quantum gauge invariance is broken',
                                               'label_es': 'Se rompe la invarianza gauge cuántica',
                                               'correct': True}],
                            'step3_explain_en': 'Any hypercharge drift δY ≠ 0 that makes the trace exceed '
                                                'the 10⁻¹² tolerance breaks gauge invariance.',
                            'step3_explain_es': 'Cualquier deriva de hipercarga δY ≠ 0 que haga que la traza '
                                                'supere la tolerancia de 10⁻¹² rompe la invarianza gauge.'},
         'micro_checks': [{'id': 'b06-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if you set the bond dimension χ = 1 (a product '
                                          'state)?',
                           'question_es': '¿Qué pasa si fijas la dimensión del enlace χ = 1 (un estado '
                                          'producto)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It captures zero entanglement entropy',
                                        'label_es': 'Captura cero entropía de entrelazamiento',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'It perfectly represents the critical Ising state',
                                        'label_es': 'Representa perfectamente el estado crítico de Ising',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The bond capacity becomes 4.1589 nats',
                                        'label_es': 'La capacidad del enlace se vuelve 4.1589 nats',
                                        'correct': False}],
                           'explain_en': 'A product state has χ = 1, and since ln(1) = 0, it cannot capture '
                                         'any entanglement entropy.',
                           'explain_es': 'Un estado producto tiene χ = 1, y como ln(1) = 0, no puede '
                                         'capturar ninguna entropía de entrelazamiento.'},
                          {'id': 'b06-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which value represents the exact ground-state energy per site for '
                                          'the critical TFIM?',
                           'question_es': '¿Qué valor representa la energía exacta del estado fundamental '
                                          'por sitio para el TFIM crítico?',
                           'choices': [{'id': 'a',
                                        'label_en': '0.8828',
                                        'label_es': '0.8828',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': '4.1589',
                                        'label_es': '4.1589',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '-4/π (approx -1.2732)',
                                        'label_es': '-4/π (aprox -1.2732)',
                                        'correct': True}],
                           'explain_en': 'The Pfeuty invariant states that the critical TFIM energy per site '
                                         'at g = J = 1 is exactly -4/π.',
                           'explain_es': 'El invariante de Pfeuty establece que la energía crítica del TFIM '
                                         'por sitio en g = J = 1 es exactamente -4/π.'}]},
 'x01': {'slug': 'x01',
         'folio_id': 'X.01',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you flip the winding order of a single triangle in a watertight mesh, '
                                'what happens to the signed volume calculation?',
                 'question_es': 'Si inviertes el orden de los vértices de un solo triángulo en una malla '
                                'cerrada, ¿qué pasa con el cálculo del volumen firmado?',
                 'choices': [{'id': 'a',
                              'label_en': 'The volume remains identical because the area is the same',
                              'label_es': 'El volumen sigue siendo idéntico porque el área es la misma',
                              'correct': False},
                             {'id': 'b',
                              'label_en': "The volume changes because the triangle's flux contribution flips "
                                          'sign',
                              'label_es': 'El volumen cambia porque la contribución del flujo del triángulo '
                                          'cambia de signo',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The volume becomes zero immediately',
                              'label_es': 'El volumen se vuelve cero inmediatamente',
                              'correct': False}],
                 'explain_en': "Flipping a triangle's normal changes its signed volume contribution, which "
                               'reduces the total volume (e.g., from 24,000 to 22,000 mm³).',
                 'explain_es': 'Invertir la normal de un triángulo cambia el signo de su contribución al '
                               'volumen, lo que reduce el volumen total (por ejemplo, de 24,000 a 22,000 '
                               'mm³).',
                 'try_cta_en': 'Test this sensitivity in the live workbench below.',
                 'try_cta_es': 'Prueba esta sensibilidad en el workbench de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Verifying Mesh Integrity',
                            'title_es': 'Verificación de Integridad de Malla',
                            'intro_en': "Let's verify if a mesh is a watertight 2-manifold using the "
                                        'provided invariants.',
                            'intro_es': 'Vamos a verificar si una malla es una 2-variedad estanca usando los '
                                        'invariantes proporcionados.',
                            'step1_label_en': 'Step 1 · Full Example (Topology Check)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Chequeo Topológico)',
                            'step1_body_en': 'Given V=14, E=36, and F=24: Calculate χ = 14 - 36 + 24 = 2. '
                                             'Since χ=2 and 3F=2E (3*24=72, 2*36=72), the mesh is a closed '
                                             'genus-zero manifold.',
                            'step1_body_es': 'Dados V=14, E=36 y F=24: Calcula χ = 14 - 36 + 24 = 2. Como '
                                             'χ=2 y 3F=2E (3*24=72, 2*36=72), la malla es una variedad '
                                             'cerrada de género cero.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Volume Calculation)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Cálculo de Volumen)',
                            'step2_body_en': 'To find the volume, we sum the signed tetrahedra: V = (1/6) ∑ '
                                             'v_0 · (v_1 × v_2). For the x01 artifact, this sum results in '
                                             '24,000.0 mm³.',
                            'step2_body_es': 'Para hallar el volumen, sumamos los tetraedros firmados: V = '
                                             '(1/6) ∑ v_0 · (v_1 × v_2). Para el artefacto x01, esta suma '
                                             'resulta en 24,000.0 mm³.',
                            'step3_label_en': 'Step 3 · Your Turn (Defect Analysis)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Análisis de Defectos)',
                            'step3_question_en': 'If you flip Triangle 0 from (0, 3, 8) to (0, 8, 3), what '
                                                 'happens to the half-edge pairing?',
                            'step3_question_es': 'Si inviertes el Triángulo 0 de (0, 3, 8) a (0, 8, 3), ¿qué '
                                                 'pasa con el emparejamiento de medias-aristas?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'The pairing remains perfect',
                                               'label_es': 'El emparejamiento sigue siendo perfecto',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It creates 3 duplicate and 3 unpaired half-edges',
                                               'label_es': 'Crea 3 medias-aristas duplicadas y 3 no '
                                                           'emparejadas',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'The number of vertices (V) increases',
                                               'label_es': 'El número de vértices (V) aumenta',
                                               'correct': False}],
                            'step3_explain_en': 'Flipping the winding order breaks the reverse twin pairing '
                                                '(v, u) for the three edges of that triangle.',
                            'step3_explain_es': 'Invertir el orden de enrollado rompe el emparejamiento de '
                                                'gemelo inverso (v, u) para las tres aristas de ese '
                                                'triángulo.'},
         'micro_checks': [{'id': 'x01-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'Which of these is a requirement for the Binary Chunk Containment '
                                          'Invariant?',
                           'question_es': '¿Cuál de estos es un requisito para el Invariante de Contención '
                                          'de Bloques Binarios?',
                           'choices': [{'id': 'a',
                                        'label_en': 'JSON and BIN chunks must be 4-byte aligned',
                                        'label_es': 'Los bloques JSON y BIN deben estar alineados a 4 bytes',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The header must be exactly 2,716 bytes',
                                        'label_es': 'El encabezado debe medir exactamente 2,716 bytes',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The mesh must have exactly 14 vertices',
                                        'label_es': 'La malla debe tener exactamente 14 vértices',
                                        'correct': False}],
                           'explain_en': 'The governing rule for GLB binary structure requires 4-byte '
                                         'alignment for both JSON and BIN chunks.',
                           'explain_es': 'La regla gobernante para la estructura binaria de GLB requiere '
                                         'alineación de 4 bytes tanto para los bloques JSON como para los '
                                         'BIN.'},
                          {'id': 'x01-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In a single-shell 2-manifold, what is the relationship between '
                                          'Faces (F) and Edges (E)?',
                           'question_es': 'En una 2-variedad de una sola capa, ¿cuál es la relación entre '
                                          'Caras (F) y Aristas (E)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'F = 2E',
                                        'label_es': 'F = 2E',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'V + F = E',
                                        'label_es': 'V + F = E',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '3F = 2E',
                                        'label_es': '3F = 2E',
                                        'correct': True}],
                           'explain_en': 'For a closed triangular mesh, every face has 3 edges and every '
                                         'edge is shared by 2 faces, leading to 3F = 2E.',
                           'explain_es': 'Para una malla triangular cerrada, cada cara tiene 3 aristas y '
                                         'cada arista es compartida por 2 caras, lo que resulta en 3F = '
                                         '2E.'}]},
 'x02': {'slug': 'x02',
         'folio_id': 'X.02',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you reduce the number of facets (N) used to approximate a circular bore, '
                                'what happens to the chordal sagitta error (h)?',
                 'question_es': 'Si reduces el número de facetas (N) para aproximar un barreno circular, '
                                '¿qué pasa con el error de la sagita cordal (h)?',
                 'choices': [{'id': 'a',
                              'label_en': 'The error decreases',
                              'label_es': 'El error disminuye',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The error increases',
                              'label_es': 'El error aumenta',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The error remains constant',
                              'label_es': 'El error se mantiene constante',
                              'correct': False}],
                 'explain_en': 'Lowering N creates flatter chords that deviate further from the ideal '
                               'circular arc, increasing the sagitta distance h.',
                 'explain_es': 'Al bajar N, las cuerdas son más planas y se alejan más del arco circular '
                               'ideal, lo que aumenta la distancia de la sagita h.',
                 'try_cta_en': 'Adjust the tessellation facets in the workbench to see the error change in '
                               'real-time.',
                 'try_cta_es': 'Ajusta las facetas de teselación en el workbench para ver cómo cambia el '
                               'error en tiempo real.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculating Volume Parity',
                            'title_es': 'Cálculo de Paridad de Volumen',
                            'intro_en': 'Ensure the total volume of the stepped pedestal matches across all '
                                        'exported formats.',
                            'intro_es': 'Asegúrate de que el volumen total del pedestal escalonado coincida '
                                        'en todos los formatos exportados.',
                            'step1_label_en': 'Step 1 · Full Example (Summing Components)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Suma de Componentes)',
                            'step1_body_en': 'The pedestal consists of a base flange (60 x 40 x 12 mm = '
                                             '28,800 mm³) and a boss (40 x 20 x 18 mm = 14,400 mm³). Total '
                                             'Volume = 28,800 + 14,400 = 43,200 mm³.',
                            'step1_body_es': 'El pedestal consta de una brida base (60 x 40 x 12 mm = 28,800 '
                                             'mm³) y un saliente (40 x 20 x 18 mm = 14,400 mm³). Volumen '
                                             'Total = 28,800 + 14,400 = 43,200 mm³.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Verifying Parity)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Verificación de Paridad)',
                            'step2_body_en': 'To verify parity, we check if the parsed volume from the STEP, '
                                             '3MF, and GLB files equals 43,200 mm³. If the difference ΔV / V '
                                             'is less than 10⁻⁶, the parity check passes.',
                            'step2_body_es': 'Para verificar la paridad, revisamos si el volumen analizado '
                                             'de los archivos STEP, 3MF y GLB es igual a 43,200 mm³. Si la '
                                             'diferencia ΔV / V es menor a 10⁻⁶, la verificación de paridad '
                                             'pasa.',
                            'step3_label_en': 'Step 3 · Your Turn (Tolerance Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Chequeo de Tolerancia)',
                            'step3_question_en': 'If a reference bore has a radius R = 15 mm, what is the '
                                                 'minimum number of facets (N) required to keep the sagitta '
                                                 'error h ≤ 0.10 mm?',
                            'step3_question_es': 'Si un barreno de referencia tiene un radio R = 15 mm, '
                                                 '¿cuál es el número mínimo de facetas (N) necesario para '
                                                 'mantener el error de la sagita h ≤ 0.10 mm?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'N = 8',
                                               'label_es': 'N = 8',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'N = 12',
                                               'label_es': 'N = 12',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'N = 28',
                                               'label_es': 'N = 28',
                                               'correct': True}],
                            'step3_explain_en': 'According to the rules, N = 8 yields 1.1418 mm and N = 12 '
                                                'yields 0.5111 mm, while N ≥ 28 is required to stay under '
                                                '0.10 mm.',
                            'step3_explain_es': 'Según las reglas, N = 8 produce 1.1418 mm y N = 12 produce '
                                                '0.5111 mm, mientras que se requiere N ≥ 28 para mantenerse '
                                                'por debajo de 0.10 mm.'},
         'micro_checks': [{'id': 'x02-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': "What happens to the 'Parity Verdict' if a single triangle normal "
                                          'is flipped in the GLB file?',
                           'question_es': "¿Qué pasa con el 'Veredicto de Paridad' si se invierte la normal "
                                          'de un solo triángulo en el archivo GLB?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The verdict remains PASS',
                                        'label_es': 'El veredicto sigue siendo PASS',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The volume remains 43,200 mm³',
                                        'label_es': 'El volumen sigue siendo 43,200 mm³',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The verify_x02 gate rejects the artifact',
                                        'label_es': 'La compuerta verify_x02 rechaza el artefacto',
                                        'correct': True}],
                           'explain_en': 'The provenance gate is designed to reject artifacts with flipped '
                                         'triangle normals or dropped faces to ensure geometric integrity.',
                           'explain_es': 'La compuerta de procedencia está diseñada para rechazar artefactos '
                                         'con normales de triángulo invertidas o caras omitidas para '
                                         'asegurar la integridad geométrica.'},
                          {'id': 'x02-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which of these values represents the exact analytical volume of '
                                          'the stepped pedestal?',
                           'question_es': '¿Cuál de estos valores representa el volumen analítico exacto del '
                                          'pedestal escalonado?',
                           'choices': [{'id': 'a',
                                        'label_en': '43,200.0 mm³',
                                        'label_es': '43,200.0 mm³',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '28,800.0 mm³',
                                        'label_es': '28,800.0 mm³',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '14,400.0 mm³',
                                        'label_es': '14,400.0 mm³',
                                        'correct': False}],
                           'explain_en': 'The total volume is the sum of the base flange (28,800) and the '
                                         'boss (14,400), totaling 43,200.0 mm³.',
                           'explain_es': 'El volumen total es la suma de la brida base (28,800) y el '
                                         'saliente (14,400), sumando 43,200.0 mm³.'}]},
 'x03': {'slug': 'x03',
         'folio_id': 'X.03',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you increase the Vault Crown Rise (f), what happens to the horizontal '
                                'thrust (H) acting on the supports?',
                 'question_es': 'Si aumentas la altura de la corona de la bóveda (f), ¿qué pasa con el '
                                'empuje horizontal (H) que actúa sobre los soportes?',
                 'choices': [{'id': 'a',
                              'label_en': 'The thrust H increases',
                              'label_es': 'El empuje H aumenta',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The thrust H decreases',
                              'label_es': 'El empuje H disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The thrust H remains constant',
                              'label_es': 'El empuje H se mantiene constante',
                              'correct': False}],
                 'explain_en': 'Based on the law H = q L² / (8 f), the thrust is inversely proportional to '
                               'the rise; a taller arch reduces the horizontal force.',
                 'explain_es': 'Según la ley H = q L² / (8 f), el empuje es inversamente proporcional a la '
                               'altura; un arco más alto reduce la fuerza horizontal.',
                 'try_cta_en': 'Adjust the Crown Rise slider in the workbench to see the thrust update in '
                               'real-time.',
                 'try_cta_es': 'Ajusta el deslizador de Vault Crown Rise en el banco de trabajo para ver '
                               'cómo cambia el empuje en tiempo real.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Verifying Arch Stability',
                            'title_es': 'Verificación de Estabilidad del Arco',
                            'intro_en': "Let's check if the thrust line stays within the safe zone (Kern) to "
                                        'prevent the arch from opening.',
                            'intro_es': 'Vamos a revisar si la línea de empuje se mantiene dentro de la zona '
                                        'segura (Kern) para evitar que el arco se abra.',
                            'step1_label_en': 'Step 1 · Full Example (Calculating Kern)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Cálculo del Kern)',
                            'step1_body_en': 'For a block thickness t = 400 mm, the Kern limit is t / 6. '
                                             'Calculation: 400 / 6 = 66.67 mm. Any eccentricity |e| ≤ 66.67 '
                                             'mm is stable.',
                            'step1_body_es': 'Para un espesor de bloque t = 400 mm, el límite del Kern es t '
                                             '/ 6. Cálculo: 400 / 6 = 66.67 mm. Cualquier excentricidad |e| '
                                             '≤ 66.67 mm es estable.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Checking Eccentricity)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Revisión de Excentricidad)',
                            'step2_body_en': 'If the current thrust eccentricity |e| is 18 mm, we compare it '
                                             'to the limit: 18 mm ≤ 66.67 mm. Since this is true, the joint '
                                             'remains in compression.',
                            'step2_body_es': 'Si la excentricidad actual del empuje |e| es de 18 mm, la '
                                             'comparamos con el límite: 18 mm ≤ 66.67 mm. Como esto es '
                                             'cierto, la junta permanece en compresión.',
                            'step3_label_en': 'Step 3 · Your Turn (Stability Test)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Prueba de Estabilidad)',
                            'step3_question_en': 'If the eccentricity |e| increases to 85 mm, does the arch '
                                                 'still satisfy the Heyman Kern bound?',
                            'step3_question_es': 'Si la excentricidad |e| aumenta a 85 mm, ¿sigue cumpliendo '
                                                 'el arco con el límite del Kern de Heyman?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Yes, it is still stable',
                                               'label_es': 'Sí, sigue siendo estable',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'No, it exceeds the 66.67 mm limit',
                                               'label_es': 'No, excede el límite de 66.67 mm',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'Yes, because the rise f compensates',
                                               'label_es': 'Sí, porque la altura f lo compensa',
                                               'correct': False}],
                            'step3_explain_en': 'The limit is strictly 66.67 mm; 85 mm exceeds this, meaning '
                                                'the thrust line has left the middle third and tension '
                                                'occurs.',
                            'step3_explain_es': 'El límite es estrictamente 66.67 mm; 85 mm excede este '
                                                'valor, lo que significa que la línea de empuje salió del '
                                                'tercio medio y ocurre tensión.'},
         'micro_checks': [{'id': 'x03-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What is the total Euler Characteristic (χ) for the complete '
                                          '7-voussoir assembly in the GLB/STEP files?',
                           'question_es': '¿Cuál es la Característica de Euler (χ) total para el ensamblaje '
                                          'completo de 7 dovelas en los archivos GLB/STEP?',
                           'choices': [{'id': 'a',
                                        'label_en': 'χ = 2',
                                        'label_es': 'χ = 2',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'χ = 7',
                                        'label_es': 'χ = 7',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'χ = 14',
                                        'label_es': 'χ = 14',
                                        'correct': True}],
                           'explain_en': 'Each of the 7 hexahedral blocks has χ = 2, resulting in a total '
                                         'aggregate χ = 14.',
                           'explain_es': 'Cada uno de los 7 bloques hexaédricos tiene χ = 2, lo que resulta '
                                         'en un total agregado de χ = 14.'},
                          {'id': 'x03-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'To pass the radiative balance audit, the net flux q_net must be '
                                          'at least what value?',
                           'question_es': 'Para pasar la auditoría de balance radiativo, ¿cuál debe ser el '
                                          'valor mínimo del flujo neto q_net?',
                           'choices': [{'id': 'a',
                                        'label_en': '80 W/m²',
                                        'label_es': '80 W/m²',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '98.4 W/m²',
                                        'label_es': '98.4 W/m²',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '4.5 W/m²',
                                        'label_es': '4.5 W/m²',
                                        'correct': False}],
                           'explain_en': 'The governing rules specify that the two-band radiative balance '
                                         'must satisfy q_net ≥ 80 W/m².',
                           'explain_es': 'Las reglas gobernantes especifican que el balance radiativo de dos '
                                         'bandas debe cumplir con q_net ≥ 80 W/m².'}]},
 'x04': {'slug': 'x04',
         'folio_id': 'X.04',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you change the sector angles of a Miura-ori vertex to 78° and 102°, what '
                                'must happen to the alternating sum of these angles for the screen to fold '
                                'completely flat?',
                 'question_es': 'Si cambias los ángulos de sector de un vértice Miura-ori a 78° y 102°, ¿qué '
                                'debe pasar con la suma alternada de estos ángulos para que la pantalla se '
                                'pliegue completamente plana?',
                 'choices': [{'id': 'a',
                              'label_en': 'It must equal 180°',
                              'label_es': 'Debe ser igual a 180°',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It must equal 0°',
                              'label_es': 'Debe ser igual a 0°',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It must equal 360°',
                              'label_es': 'Debe ser igual a 360°',
                              'correct': False}],
                 'explain_en': 'According to the Kawasaki-Justin theorem, flat-foldability requires the '
                               'alternating sum of sector angles around an interior vertex to vanish (equal '
                               '0°).',
                 'explain_es': 'Según el teorema de Kawasaki-Justin, para que el plegado sea plano, la suma '
                               'alternada de los ángulos de sector alrededor de un vértice interior debe '
                               'anularse (ser igual a 0°).',
                 'try_cta_en': 'Test the angle invariants in the workbench below!',
                 'try_cta_es': '¡Prueba los invariantes de ángulo en el banco de trabajo de abajo!'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Verifying Flat-Foldability',
                            'title_es': 'Verificación de Plegado Plano',
                            'intro_en': "Let's verify if a vertex with sector angles 78° and 102° is "
                                        'physically foldable.',
                            'intro_es': 'Vamos a verificar si un vértice con ángulos de sector de 78° y 102° '
                                        'es físicamente plegable.',
                            'step1_label_en': 'Step 1 · Full Example (Kawasaki Sum)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Suma de Kawasaki)',
                            'step1_body_en': 'We calculate the alternating sum: 78° - 102° + 102° - 78° = '
                                             '0°. Since the result is 0°, the vertex satisfies the '
                                             'Kawasaki-Justin theorem.',
                            'step1_body_es': 'Calculamos la suma alternada: 78° - 102° + 102° - 78° = 0°. '
                                             'Como el resultado es 0°, el vértice cumple con el teorema de '
                                             'Kawasaki-Justin.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Maekawa Parity)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Paridad de Maekawa)',
                            'step2_body_en': 'With 3 Mountain (M) and 1 Valley (V) creases, we check the '
                                             'parity: |3 - 1| = __. This equals 2, confirming it is '
                                             'flat-foldable.',
                            'step2_body_es': 'Con 3 pliegues de Montaña (M) y 1 de Valle (V), revisamos la '
                                             'paridad: |3 - 1| = __. Esto es igual a 2, confirmando que es '
                                             'plegable plano.',
                            'step3_label_en': 'Step 3 · Your Turn (Volume Calculation)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Cálculo de Volumen)',
                            'step3_question_en': 'If the projected area A_xy is 24,000 mm² and the thickness '
                                                 'h is 6 mm, what is the total volume V?',
                            'step3_question_es': 'Si el área proyectada A_xy es 24,000 mm² y el espesor h es '
                                                 '6 mm, ¿cuál es el volumen total V?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '120,000 mm³',
                                               'label_es': '120,000 mm³',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '144,000 mm³',
                                               'label_es': '144,000 mm³',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '156,000 mm³',
                                               'label_es': '156,000 mm³',
                                               'correct': False}],
                            'step3_explain_en': 'The volume is calculated as V = A_xy * h, so 24,000 * 6 = '
                                                '144,000 mm³.',
                            'step3_explain_es': 'El volumen se calcula como V = A_xy * h, por lo que 24,000 '
                                                '* 6 = 144,000 mm³.'},
         'micro_checks': [{'id': 'x04-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the Miura-ori screen if the Maekawa parity |M - '
                                          'V| equals 0 instead of 2?',
                           'question_es': '¿Qué pasa con la pantalla Miura-ori si la paridad de Maekawa |M - '
                                          'V| es igual a 0 en lugar de 2?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It becomes flat-foldable',
                                        'label_es': 'Se vuelve plegable plano',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The volume increases',
                                        'label_es': 'El volumen aumenta',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It loses flat-foldability',
                                        'label_es': 'Pierde la capacidad de plegado plano',
                                        'correct': True}],
                           'explain_en': "Maekawa's theorem requires |M - V| = 2 for a vertex to be "
                                         'flat-foldable; a value of 0 would violate this topological '
                                         'requirement.',
                           'explain_es': 'El teorema de Maekawa requiere que |M - V| = 2 para que un vértice '
                                         'sea plegable plano; un valor de 0 violaría este requisito '
                                         'topológico.'},
                          {'id': 'x04-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the DXF fabrication file, which layer should be used for the '
                                          "creases that fold 'downward' (valleys)?",
                           'question_es': 'En el archivo de fabricación DXF, ¿qué capa se debe usar para los '
                                          "pliegues que van hacia 'abajo' (valles)?",
                           'choices': [{'id': 'a',
                                        'label_en': 'VALLEY',
                                        'label_es': 'VALLEY',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'MOUNTAIN',
                                        'label_es': 'MOUNTAIN',
                                        'correct': False},
                                       {'id': 'c', 'label_en': 'CUT', 'label_es': 'CUT', 'correct': False}],
                           'explain_en': 'The DXF is structured into three specific layers: CUT for the '
                                         'perimeter, MOUNTAIN for ridges, and VALLEY for valleys.',
                           'explain_es': 'El DXF está estructurado en tres capas específicas: CUT para el '
                                         'perímetro, MOUNTAIN para las crestas y VALLEY para los valles.'}]},
 'x05': {'slug': 'x05',
         'folio_id': 'X.05',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you increase the Upper Head Flare on the strut, what happens to the Max '
                                'Wall Overhang Angle θ?',
                 'question_es': 'Si aumentas el Flare de la Cabeza Superior (Upper Head Flare) en el puntal, '
                                '¿qué pasa con el Ángulo Máximo de Voladizo θ?',
                 'choices': [{'id': 'a',
                              'label_en': 'It decreases toward 0°',
                              'label_es': 'Disminuye hacia los 0°',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It increases, potentially exceeding 45°',
                              'label_es': 'Aumenta, pudiendo superar los 45°',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant at 14.04°',
                              'label_es': 'Se mantiene constante en 14.04°',
                              'correct': False}],
                 'explain_en': 'The overhang angle is calculated as arctan(Δhw / Δz); increasing the flare '
                               'increases the horizontal offset (Δhw), which raises the angle.',
                 'explain_es': 'El ángulo de voladizo se calcula como arctan(Δhw / Δz); al aumentar el '
                               'flare, incrementas el desplazamiento horizontal (Δhw), lo que eleva el '
                               'ángulo.',
                 'try_cta_en': 'Adjust the flare slider in the workbench to see the angle change in '
                               'real-time.',
                 'try_cta_es': 'Ajusta el deslizador de flare en el workbench para ver cómo cambia el ángulo '
                               'en tiempo real.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculating Strut Volume',
                            'title_es': 'Calculando el Volumen del Puntal',
                            'intro_en': 'We use the frustum volume formula for three segments of height '
                                        'h=16mm.',
                            'intro_es': 'Usamos la fórmula de volumen de frustón para tres segmentos de '
                                        'altura h=16mm.',
                            'step1_label_en': 'Step 1 · Full Example (Segment 1)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Segmento 1)',
                            'step1_body_en': 'For A0=1600 and A1=1024: V1 = (16/3)(1600 + 1024 + '
                                             '√(1600*1024)) = 20,821.33 mm³.',
                            'step1_body_es': 'Para A0=1600 y A1=1024: V1 = (16/3)(1600 + 1024 + '
                                             '√(1600*1024)) = 20,821.33 mm³.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Segment 2)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Segmento 2)',
                            'step2_body_en': 'For A1=1024 and A2=576: V2 = (16/3)(1024 + 576 + √(1024*576)) '
                                             '= 12,629.33 mm³.',
                            'step2_body_es': 'Para A1=1024 y A2=576: V2 = (16/3)(1024 + 576 + √(1024*576)) = '
                                             '12,629.33 mm³.',
                            'step3_label_en': 'Step 3 · Your Turn (Total Volume)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Volumen Total)',
                            'step3_question_en': 'If Segment 3 is identical to Segment 2 (12,629.33 mm³), '
                                                 'what is the total volume V of the strut?',
                            'step3_question_es': 'Si el Segmento 3 es idéntico al Segmento 2 (12,629.33 '
                                                 'mm³), ¿cuál es el volumen total V del puntal?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '33,450.66 mm³',
                                               'label_es': '33,450.66 mm³',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '46,080.00 mm³',
                                               'label_es': '46,080.00 mm³',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '58,910.00 mm³',
                                               'label_es': '58,910.00 mm³',
                                               'correct': False}],
                            'step3_explain_en': 'Summing the three segments: 20,821.33 + 12,629.33 + '
                                                '12,629.33 = 46,080.0 mm³.',
                            'step3_explain_es': 'Sumando los tres segmentos: 20,821.33 + 12,629.33 + '
                                                '12,629.33 = 46,080.0 mm³.'},
         'micro_checks': [{'id': 'x05-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the 3MF/GLB Gate if the mesh has a flipped normal '
                                          'on a non-base facet?',
                           'question_es': '¿Qué pasa con la Puerta de 3MF/GLB si la malla tiene una normal '
                                          'invertida en una cara que no sea la base?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The volume increases',
                                        'label_es': 'El volumen aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Euler characteristic becomes χ=0',
                                        'label_es': 'La característica de Euler se vuelve χ=0',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The gate returns DEFECT REJECTED',
                                        'label_es': 'La puerta devuelve DEFECT REJECTED',
                                        'correct': True}],
                           'explain_en': 'The Elevation-Gated Overhang Audit explicitly rejects flipped '
                                         'normals to ensure geometric validity.',
                           'explain_es': 'La Auditoría de Voladizo con Puerta de Elevación rechaza '
                                         'explícitamente las normales invertidas para asegurar la validez '
                                         'geométrica.'},
                          {'id': 'x05-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which of these is a requirement for the mesh to be considered a '
                                          'closed 2-manifold in this folio?',
                           'question_es': '¿Cuál de estos es un requisito para que la malla sea considerada '
                                          'una variedad 2 cerrada en este folio?',
                           'choices': [{'id': 'a',
                                        'label_en': 'V=16, E=42, F=28, χ=2',
                                        'label_es': 'V=16, E=42, F=28, χ=2',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'A total volume of exactly 10,000 mm³',
                                        'label_es': 'Un volumen total de exactamente 10,000 mm³',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'An overhang angle of exactly 0°',
                                        'label_es': 'Un ángulo de voladizo de exactamente 0°',
                                        'correct': False}],
                           'explain_en': 'The folio defines the closed 2-manifold triangulation for this '
                                         'specific strut as having 16 vertices, 42 edges, 28 faces, and an '
                                         'Euler characteristic of 2.',
                           'explain_es': 'El folio define la triangulación de variedad 2 cerrada para este '
                                         'puntal específico con 16 vértices, 42 aristas, 28 caras y una '
                                         'característica de Euler de 2.'}]},
 'x06': {'slug': 'x06',
         'folio_id': 'X.06',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you pierce a hole through a solid cube to create a channel for acoustic '
                                'waves, how does the Euler characteristic (χ) of the surface change?',
                 'question_es': 'Si perforas un agujero en un cubo sólido para crear un canal de ondas '
                                'acústicas, ¿cómo cambia la característica de Euler (χ) de la superficie?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases from 0 to 2',
                              'label_es': 'Aumenta de 0 a 2',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases from 2 to 0',
                              'label_es': 'Disminuye de 2 a 0',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant at 2',
                              'label_es': 'Se mantiene constante en 2',
                              'correct': False}],
                 'explain_en': 'A solid sphere or cube has a genus g = 0 and χ = 2; piercing a hole '
                               'transforms it into a torus with genus g = 1 and χ = 0.',
                 'explain_es': 'Una esfera o cubo sólido tiene un género g = 0 y χ = 2; perforar un agujero '
                               'lo transforma en un toro con género g = 1 y χ = 0.',
                 'try_cta_en': 'Test the topological invariants in the workbench below.',
                 'try_cta_es': 'Prueba los invariantes topológicos en el banco de trabajo de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Verifying the Toroidal Mesh',
                            'title_es': 'Verificación de la Malla Toroidal',
                            'intro_en': "Let's verify the topological integrity of the unit cell using the "
                                        'Euler-Poincaré formula.',
                            'intro_es': 'Vamos a verificar la integridad topológica de la celda unitaria '
                                        'usando la fórmula de Euler-Poincaré.',
                            'step1_label_en': 'Step 1 · Full Example (Calculating χ)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Calculando χ)',
                            'step1_body_en': 'Given V = 16, E = 48, and F = 32, we calculate χ = V − E + F. '
                                             'So, 16 − 48 + 32 = 0. Since χ = 2 − 2g, then 0 = 2 − 2g, '
                                             'meaning g = 1.',
                            'step1_body_es': 'Dados V = 16, E = 48 y F = 32, calculamos χ = V − E + F. '
                                             'Entonces, 16 − 48 + 32 = 0. Como χ = 2 − 2g, entonces 0 = 2 − '
                                             '2g, lo que significa que g = 1.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Calculating Volume)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Calculando Volumen)',
                            'step2_body_en': 'To find the solid volume V, use the formula V = (L_o² − L_i²) '
                                             'H. With L_o = 80, L_i = 24, and H = 60: V = (80² − 24²) × 60 = '
                                             '(6400 − 576) × 60 = 5824 × 60 = 349,440 mm³.',
                            'step2_body_es': 'Para hallar el volumen sólido V, usa la fórmula V = (L_o² − '
                                             'L_i²) H. Con L_o = 80, L_i = 24 y H = 60: V = (80² − 24²) × 60 '
                                             '= (6400 − 576) × 60 = 5824 × 60 = 349,440 mm³.',
                            'step3_label_en': 'Step 3 · Your Turn (Betti Numbers)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Números de Betti)',
                            'step3_question_en': 'For this genus g = 1 unit cell, what is the value of the '
                                                 'first Betti number (β₁)?',
                            'step3_question_es': 'Para esta celda unitaria de género g = 1, ¿cuál es el '
                                                 'valor del primer número de Betti (β₁)?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'β₁ = 0',
                                               'label_es': 'β₁ = 0',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'β₁ = 1',
                                               'label_es': 'β₁ = 1',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'β₁ = 2',
                                               'label_es': 'β₁ = 2',
                                               'correct': True}],
                            'step3_explain_en': 'For a torus (g = 1), the first Betti number β₁ = 2g, which '
                                                'equals 2.',
                            'step3_explain_es': 'Para un toro (g = 1), el primer número de Betti β₁ = 2g, '
                                                'que es igual a 2.'},
         'micro_checks': [{'id': 'x06-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': "What happens to the 'verify_x06' audit if you flip a single "
                                          'triangle on the annular terrace?',
                           'question_es': "¿Qué pasa con la auditoría 'verify_x06' si inviertes un solo "
                                          'triángulo en la terraza anular?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The volume increases',
                                        'label_es': 'El volumen aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Betti numbers double',
                                        'label_es': 'Los números de Betti se duplican',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Half-edge closure breaks and the audit fails',
                                        'label_es': 'Se rompe el cierre de media arista y la auditoría falla',
                                        'correct': True}],
                           'explain_en': "Flipping a triangle breaks the manifold's closure, triggering the "
                                         'planted-defect topological sensitivity.',
                           'explain_es': 'Invertir un triángulo rompe el cierre de la variedad, activando la '
                                         'sensibilidad topológica a defectos plantados.'},
                          {'id': 'x06-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which of these combinations of V, E, and F satisfies the toroidal '
                                          'invariant χ = 0?',
                           'question_es': '¿Cuál de estas combinaciones de V, E y F satisface el invariante '
                                          'toroidal χ = 0?',
                           'choices': [{'id': 'a',
                                        'label_en': 'V=16, E=48, F=32',
                                        'label_es': 'V=16, E=48, F=32',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'V=16, E=32, F=16',
                                        'label_es': 'V=16, E=32, F=16',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'V=10, E=20, F=10',
                                        'label_es': 'V=10, E=20, F=10',
                                        'correct': False}],
                           'explain_en': 'Using χ = V − E + F, we get 16 − 48 + 32 = 0, which is the '
                                         'required value for a genus g = 1 surface.',
                           'explain_es': 'Usando χ = V − E + F, obtenemos 16 − 48 + 32 = 0, que es el valor '
                                         'requerido para una superficie de género g = 1.'}]},
 'x07': {'slug': 'x07',
         'folio_id': 'X.07',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you squash a smooth geodesic dome into a flat pancake without changing '
                                'the number of triangles, what happens to the cotangent weights of the edges '
                                'along the rim?',
                 'question_es': 'Si aplastas un domo geodésico suave hasta dejarlo como un panqueque sin '
                                'cambiar el número de triángulos, ¿qué pasa con los pesos cotangentes de las '
                                'aristas en el borde?',
                 'choices': [{'id': 'a',
                              'label_en': 'They remain positive and constant',
                              'label_es': 'Se mantienen positivos y constantes',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'They shift toward negative values due to sliver triangles',
                              'label_es': 'Cambian a valores negativos debido a la formación de triángulos '
                                          'sliver',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'They automatically sum to zero',
                              'label_es': 'Suman cero automáticamente',
                              'correct': False}],
                 'explain_en': 'Compressing the geometry creates narrow sliver facets, which triggers '
                               'negative cotangent weights (w_ij < 0) as the opposite angles change.',
                 'explain_es': 'Comprimir la geometría crea facetas extremadamente delgadas (sliver), lo que '
                               'provoca que los pesos cotangentes se vuelvan negativos (w_ij < 0) al cambiar '
                               'los ángulos opuestos.',
                 'try_cta_en': 'Test this by lowering the Z Height in the workbench below.',
                 'try_cta_es': 'Pruébalo bajando la altura Z en el workbench de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Auditing Mesh Integrity',
                            'title_es': 'Auditoría de Integridad de Malla',
                            'intro_en': "Let's verify if a mesh is topologically sound and geometrically "
                                        'stable.',
                            'intro_es': 'Vamos a verificar si una malla es topológicamente sólida y '
                                        'geométricamente estable.',
                            'step1_label_en': 'Step 1 · Full Example (Gauss-Bonnet Check)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Chequeo de Gauss-Bonnet)',
                            'step1_body_en': 'For a closed dome with χ = 2, we sum the angle deficits δ_v at '
                                             'all 42 vertices. The total must be 2π(2) = 4π ≈ 12.5664 rad. '
                                             'If the sum is 12.5664, the topology is closed and consistent.',
                            'step1_body_es': 'Para un domo cerrado con χ = 2, sumamos los déficits angulares '
                                             'δ_v en los 42 vértices. El total debe ser 2π(2) = 4π ≈ 12.5664 '
                                             'rad. Si la suma es 12.5664, la topología es cerrada y '
                                             'consistente.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Weight Audit)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Auditoría de Pesos)',
                            'step2_body_en': 'To check for sliver triangles, we examine the cotangent '
                                             'weights w_{ij} = ½(cot α + cot β). In a healthy dome, all 120 '
                                             'edges should have w_{ij} ≥ 0. If we find w_{ij} < 0, the mesh '
                                             'is considered non-Delaunay and potentially unstable.',
                            'step2_body_es': 'Para buscar triángulos sliver, examinamos los pesos '
                                             'cotangentes w_{ij} = ½(cot α + cot β). En un domo sano, las '
                                             '120 aristas deben tener w_{ij} ≥ 0. Si encontramos w_{ij} < 0, '
                                             'la malla se considera no-Delaunay y potencialmente inestable.',
                            'step3_label_en': 'Step 3 · Your Turn (Defect Detection)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Detección de Defectos)',
                            'step3_question_en': 'If the audit reports 16/120 negative cotangent weights '
                                                 'after compressing the Z height to 9 mm, what is the status '
                                                 'of the mesh?',
                            'step3_question_es': 'Si la auditoría reporta 16/120 pesos cotangentes negativos '
                                                 'después de comprimir la altura Z a 9 mm, ¿cuál es el '
                                                 'estado de la malla?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Topologically broken (χ ≠ 2)',
                                               'label_es': 'Topológicamente rota (χ ≠ 2)',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'Geometrically degraded (Non-Delaunay)',
                                               'label_es': 'Geométricamente degradada (No-Delaunay)',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'Perfectly optimized',
                                               'label_es': 'Perfectamente optimizada',
                                               'correct': False}],
                            'step3_explain_en': 'Negative weights indicate the presence of sliver triangles, '
                                                'meaning the mesh is no longer Delaunay, even if the '
                                                'topology (χ) remains the same.',
                            'step3_explain_es': 'Los pesos negativos indican la presencia de triángulos '
                                                'sliver, lo que significa que la malla ya no es Delaunay, '
                                                'aunque la topología (χ) siga siendo la misma.'},
         'micro_checks': [{'id': 'x07-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the Gauss-Bonnet sum (∑ δ_v) if you move the '
                                          'vertices around without adding or removing any faces or edges?',
                           'question_es': '¿Qué pasa con la suma de Gauss-Bonnet (∑ δ_v) si mueves los '
                                          'vértices sin agregar ni quitar caras o aristas?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It changes based on the new vertex positions',
                                        'label_es': 'Cambia según las nuevas posiciones de los vértices',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It remains exactly 4π for a χ = 2 manifold',
                                        'label_es': 'Se mantiene exactamente en 4π para una variedad con χ = '
                                                    '2',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It drops to zero',
                                        'label_es': 'Cae a cero',
                                        'correct': False}],
                           'explain_en': 'The Gauss-Bonnet sum is a topological invariant; it depends only '
                                         'on the Euler characteristic (χ), not on the specific coordinates '
                                         'of the vertices.',
                           'explain_es': 'La suma de Gauss-Bonnet es un invariante topológico; depende solo '
                                         'de la característica de Euler (χ), no de las coordenadas '
                                         'específicas de los vértices.'},
                          {'id': 'x07-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which specific action is guaranteed to trigger a failure in the '
                                          "verify_x07 audit regardless of the dome's dimensions?",
                           'question_es': '¿Qué acción específica garantiza que falle la auditoría '
                                          'verify_x07, sin importar las dimensiones del domo?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Flipping the winding of triangle 0',
                                        'label_es': 'Invertir el sentido del enrollado (winding) del '
                                                    'triángulo 0',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Increasing the X radius to 48 mm',
                                        'label_es': 'Aumentar el radio X a 48 mm',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Scaling the Z height to 28 mm',
                                        'label_es': 'Escalar la altura Z a 28 mm',
                                        'correct': False}],
                           'explain_en': 'Flipping the winding of a triangle creates an orientation defect, '
                                         'which violates the manifold requirements and triggers the '
                                         'planted-defect knockout.',
                           'explain_es': 'Invertir el sentido del enrollado de un triángulo crea un defecto '
                                         'de orientación, lo que viola los requisitos de la variedad y '
                                         'activa el rechazo por defecto plantado.'}]},
 'x08': {'slug': 'x08',
         'folio_id': 'X.08',
         'poe': {'kicker_en': 'Predict Before You Play · 1-Click Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Prueba Tu Intuición',
                 'question_en': 'If you increase the Cantilever Reach (L_c) while keeping the base '
                                'dimensions the same, what happens to the Tip-Over Margin (m_tip)?',
                 'question_es': 'Si aumentas el alcance del voladizo (L_c) manteniendo las dimensiones de la '
                                'base iguales, ¿qué pasa con el margen de volcamiento (m_tip)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases, making the object more stable',
                              'label_es': 'Aumenta, haciendo que el objeto sea más estable',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases, moving the center of mass closer to the edge',
                              'label_es': 'Disminuye, moviendo el centro de masa más cerca del borde',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant as long as the cap thickness is fixed',
                              'label_es': 'Se mantiene constante siempre que el grosor de la tapa sea fijo',
                              'correct': False}],
                 'explain_en': 'Increasing the cantilever reach shifts the center of mass further from the '
                               'base center, reducing the distance to the tipping edge.',
                 'explain_es': 'Aumentar el alcance del voladizo desplaza el centro de masa lejos del centro '
                               'de la base, reduciendo la distancia hacia el borde de volcamiento.',
                 'try_cta_en': 'Test this by adjusting the L_c slider in the workbench below!',
                 'try_cta_es': '¡Prueba esto ajustando el deslizador L_c en el banco de trabajo de abajo!'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Stability Audit Calculation',
                            'title_es': 'Cálculo de Auditoría de Estabilidad',
                            'intro_en': "Let's determine if a part stands or tips based on the center of "
                                        'mass (x_cm) and the base boundary.',
                            'intro_es': 'Vamos a determinar si una pieza se mantiene en pie o se vuelca '
                                        'basándonos en el centro de masa (x_cm) y el límite de la base.',
                            'step1_label_en': 'Step 1 · Full Example (Calculating m_tip)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Calculando m_tip)',
                            'step1_body_en': 'Given x_cm = 16.20 mm and a base edge at 24.00 mm, the margin '
                                             'm_tip = 24.00 - 16.20 = +7.80 mm. Since m_tip > 0, the object '
                                             'stands.',
                            'step1_body_es': 'Dado x_cm = 16.20 mm y un borde de base en 24.00 mm, el margen '
                                             'm_tip = 24.00 - 16.20 = +7.80 mm. Como m_tip > 0, el objeto se '
                                             'mantiene en pie.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Analyzing Overhang)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Analizando el Voladizo)',
                            'step2_body_en': 'If the cantilever reach increases such that x_cm becomes 28.00 '
                                             'mm, and the base edge remains at 24.00 mm, then m_tip = 24.00 '
                                             '- 28.00 = [Calculate this value].',
                            'step2_body_es': 'Si el alcance del voladizo aumenta tal que x_cm sea 28.00 mm, '
                                             'y el borde de la base sigue en 24.00 mm, entonces m_tip = '
                                             '24.00 - 28.00 = [Calcula este valor].',
                            'step3_label_en': 'Step 3 · Your Turn (Predicting Failure)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Prediciendo la Falla)',
                            'step3_question_en': 'Based on the folio data, what happens to the equilibrium '
                                                 'status if the tip margin m_tip is -4.00 mm?',
                            'step3_question_es': 'Según los datos del folio, ¿qué pasa con el estado de '
                                                 'equilibrio si el margen de volcamiento m_tip es -4.00 mm?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It remains stable',
                                               'label_es': 'Se mantiene estable',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It fails the knockout gate and tips over',
                                               'label_es': 'Falla la compuerta de descarte y se vuelca',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'It enters a neutral equilibrium',
                                               'label_es': 'Entra en un equilibrio neutro',
                                               'correct': False}],
                            'step3_explain_en': 'A negative tip margin (m_tip < 0) means the center of mass '
                                                'projection falls outside the support hull, causing the '
                                                'object to tip.',
                            'step3_explain_es': 'Un margen de volcamiento negativo (m_tip < 0) significa que '
                                                'la proyección del centro de masa cae fuera de la envolvente '
                                                'de soporte, provocando que el objeto se vuelque.'},
         'micro_checks': [{'id': 'x08-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'Which condition must the principal moments of inertia satisfy to '
                                          'be physically realizable?',
                           'question_es': '¿Qué condición deben cumplir los momentos principales de inercia '
                                          'para ser físicamente realizables?',
                           'choices': [{'id': 'a',
                                        'label_en': 'I_1 + I_2 - I_3 must be exactly zero',
                                        'label_es': 'I_1 + I_2 - I_3 debe ser exactamente cero',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'I_1 must be negative',
                                        'label_es': 'I_1 debe ser negativo',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'I_1 > 0 and I_1 + I_2 - I_3 >= 0',
                                        'label_es': 'I_1 > 0 y I_1 + I_2 - I_3 >= 0',
                                        'correct': True}],
                           'explain_en': 'The triangle inequality for principal moments (I_1 + I_2 >= I_3) '
                                         'and the requirement that moments be positive are fundamental '
                                         'invariants for any real rigid body.',
                           'explain_es': 'La desigualdad triangular para los momentos principales (I_1 + I_2 '
                                         '>= I_3) y el requisito de que los momentos sean positivos son '
                                         'invariantes fundamentales para cualquier cuerpo rígido real.'},
                          {'id': 'x08-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'How does the tool identify which vertices belong to the support '
                                          'hull?',
                           'question_es': '¿Cómo identifica la herramienta qué vértices pertenecen a la '
                                          'envolvente de soporte?',
                           'choices': [{'id': 'a',
                                        'label_en': 'By selecting vertices from downward-oriented faces (n_z '
                                                    '<= -1 + 1e-7)',
                                        'label_es': 'Seleccionando vértices de caras orientadas hacia abajo '
                                                    '(n_z <= -1 + 1e-7)',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'By taking all vertices with the lowest Z coordinate '
                                                    'regardless of face normal',
                                        'label_es': 'Tomando todos los vértices con la coordenada Z más baja '
                                                    'sin importar la normal de la cara',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'By calculating the average of all boundary vertices',
                                        'label_es': 'Calculando el promedio de todos los vértices del límite',
                                        'correct': False}],
                           'explain_en': 'The tool strictly extracts contact vertices from triangles with '
                                         'downward-facing normals to ensure only the bottom surface is '
                                         'considered for support.',
                           'explain_es': 'La herramienta extrae estrictamente los vértices de contacto de '
                                         'triángulos con normales orientadas hacia abajo para asegurar que '
                                         'solo la superficie inferior se considere para el soporte.'}]}}
