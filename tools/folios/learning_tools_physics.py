#!/usr/bin/env python3
"""Law 25 Cognitive-Science Learning Tools metadata (LEARNING_TOOLS_PHYSICS)."""
from __future__ import annotations

LEARNING_TOOLS_PHYSICS: dict[str, dict] = {'p01': {'slug': 'p01',
         'folio_id': 'P.01',
         'poe': {'kicker_en': 'Predict Before You Play · Gating Efficiency',
                 'kicker_es': 'Predice Antes de Jugar · Eficiencia de Apertura',
                 'question_en': 'If a protein switches from the Wild Type (WT) state to the G551D mutation, '
                                'what happens to its coupling efficiency?',
                 'question_es': 'Si una proteína pasa del estado silvestre (WT) a la mutación G551D, ¿qué '
                                'pasa con su eficiencia de acoplamiento?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases to 0.88',
                              'label_es': 'Aumenta a 0.88',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It drops to 0.08',
                              'label_es': 'Cae a 0.08',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It stabilizes at 0.84',
                              'label_es': 'Se estabiliza en 0.84',
                              'correct': False}],
                 'explain_en': 'The WT state maintains a coupling efficiency of 0.88, but the G551D mutation '
                               'reduces this to 0.08, creating an uncoupled kinetic trap.',
                 'explain_es': 'El estado WT mantiene una eficiencia de acoplamiento de 0.88, pero la '
                               'mutación G551D la reduce a 0.08, creando una trampa cinética desacoplada.',
                 'try_cta_en': 'Test this drop in efficiency in the playground below.',
                 'try_cta_es': 'Prueba esta caída de eficiencia en el simulador de abajo.'},
         'glossary': [{'id': 'coupling-efficiency',
                       'symbol': 'η',
                       'term_en': 'Coupling Efficiency',
                       'term_es': 'Eficiencia de Acoplamiento',
                       'plain_en': 'A measure of how well chemical energy (like ATP) is converted into a '
                                   'physical action (like opening a pore).',
                       'plain_es': 'Una medida de qué tan bien se convierte la energía química (como el ATP) '
                                   'en una acción física (como abrir un poro).'},
                      {'id': 'dissipation-fluctuation-ratio',
                       'symbol': 'R_df',
                       'term_en': 'Dissipation-Fluctuation Ratio',
                       'term_es': 'Relación Disipación-Fluctuación',
                       'plain_en': 'The balance between energy lost as heat and the random thermal jiggling '
                                   'of the molecule.',
                       'plain_es': 'El equilibrio entre la energía perdida como calor y el movimiento '
                                   'térmico aleatorio de la molécula.'},
                      {'id': 'ness-cycle',
                       'symbol': 'NESS',
                       'term_en': 'Non-Equilibrium Steady State',
                       'term_es': 'Estado Estacionario de No Equilibrio',
                       'plain_en': 'A stable state where a system is constantly flowing and consuming '
                                   'energy, rather than sitting still.',
                       'plain_es': 'Un estado estable donde el sistema fluye y consume energía '
                                   'constantemente, en lugar de estar quieto.'},
                      {'id': 'allosteric-rescue',
                       'symbol': 'ΔG^‡',
                       'term_en': 'Allosteric Rescue',
                       'term_es': 'Rescate Alostérico',
                       'plain_en': 'Using a drug to lower an energy barrier, allowing a broken molecular '
                                   'gate to function again.',
                       'plain_es': 'El uso de un fármaco para bajar una barrera energética, permitiendo que '
                                   'una compuerta molecular rota vuelva a funcionar.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Evaluate Gating States',
                            'title_es': 'Evalúa los Estados de Apertura',
                            'intro_en': 'We use coupling efficiency and the dissipation-fluctuation ratio to '
                                        'determine if a gate is functional or trapped.',
                            'intro_es': 'Usamos la eficiencia de acoplamiento y la relación '
                                        'disipación-fluctuación para saber si una compuerta funciona o está '
                                        'atrapada.',
                            'step1_label_en': 'Step 1 · Full Example (Wild Type)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Tipo Silvestre)',
                            'step1_body_en': 'For WT, the coupling efficiency is 0.88 (which is ≥ 0.75) and '
                                             'the dissipation-fluctuation ratio is 1.12 (which is ≤ 2.0). '
                                             'Result: Stable Coupled Cycle.',
                            'step1_body_es': 'Para el WT, la eficiencia de acoplamiento es 0.88 (que es ≥ '
                                             '0.75) y la relación disipación-fluctuación es 1.12 (que es ≤ '
                                             '2.0). Resultado: Ciclo Acoplado Estable.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (G551D Mutation)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Mutación G551D)',
                            'step2_body_en': 'For G551D, the coupling efficiency is 0.08 (which is < 0.75) '
                                             'and the cross-covariance σ_ATP,Cl is ≈ 0.05. Result: Uncoupled '
                                             'Kinetic Trap.',
                            'step2_body_es': 'Para G551D, la eficiencia de acoplamiento es 0.08 (que es < '
                                             '0.75) y la covariancia cruzada σ_ATP,Cl es ≈ 0.05. Resultado: '
                                             'Trampa Cinética Desacoplada.',
                            'step3_label_en': 'Step 3 · Your Turn (Potentiator Rescue)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Rescate con Potenciador)',
                            'step3_question_en': 'If a potentiator like ivacaftor is applied to the G551D '
                                                 'mutation, what is the resulting modelled coupling '
                                                 'efficiency?',
                            'step3_question_es': 'Si aplicas un potenciador como ivacaftor a la mutación '
                                                 'G551D, ¿cuál es la eficiencia de acoplamiento modelada '
                                                 'resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0.05',
                                               'label_es': '0.05',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '0.84',
                                               'label_es': '0.84',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '1.12',
                                               'label_es': '1.12',
                                               'correct': False}],
                            'step3_explain_en': 'The potentiator lowers the activation barrier ΔG^‡ and '
                                                'restores the modelled coupling efficiency to 0.84.',
                            'step3_explain_es': 'El potenciador baja la barrera de activación ΔG^‡ y '
                                                'restaura la eficiencia de acoplamiento modelada a 0.84.'},
         'micro_checks': [{'id': 'p01-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the gating regime if the dissipation-fluctuation '
                                          'ratio exceeds 2.0?',
                           'question_es': '¿Qué pasa con el régimen de apertura si la relación '
                                          'disipación-fluctuación supera el 2.0?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The system enters a kinetic trap',
                                        'label_es': 'El sistema entra en una trampa cinética',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The coupling efficiency increases',
                                        'label_es': 'La eficiencia de acoplamiento aumenta',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The system reaches a WT state',
                                        'label_es': 'El sistema alcanza un estado WT',
                                        'correct': False}],
                           'explain_en': 'A dissipation-fluctuation ratio ≤ 2.0 is required to exclude '
                                         'kinetic traps and maintain a stable cycle.',
                           'explain_es': 'Se requiere una relación disipación-fluctuación ≤ 2.0 para excluir '
                                         'trampas cinéticas y mantener un ciclo estable.'},
                          {'id': 'p01-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the G551D mutation, why does the chemical affinity fail to '
                                          'open the pore?',
                           'question_es': 'En la mutación G551D, ¿por qué la afinidad química no logra abrir '
                                          'el poro?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The ATP affinity is too high',
                                        'label_es': 'La afinidad de ATP es demasiado alta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The transmembrane potential is 0 mV',
                                        'label_es': 'El potencial transmembrana es de 0 mV',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The gating cross-covariance σ_ATP,Cl is too low (≈ '
                                                    '0.05)',
                                        'label_es': 'La covariancia cruzada de apertura σ_ATP,Cl es muy baja '
                                                    '(≈ 0.05)',
                                        'correct': True}],
                           'explain_en': 'A low cross-covariance of 0.05 means the chemical energy from ATP '
                                         'is not being transmitted into the physical dilation of the pore.',
                           'explain_es': 'Una covariancia cruzada baja de 0.05 significa que la energía '
                                         'química del ATP no se está transmitiendo a la dilatación física '
                                         'del poro.'}]},
 'p02': {'slug': 'p02',
         'folio_id': 'P.02',
         'poe': {'kicker_en': 'Predict Before You Play · Fluid Dynamics',
                 'kicker_es': 'Predice Antes de Jugar · Dinámica de Fluidos',
                 'question_en': 'If you reduce the Periciliary Layer (PCL) height to 5 μm, what happens to '
                                'the metachronal wave velocity?',
                 'question_es': 'Si reduces la altura de la capa periciliar (PCL) a 5 μm, ¿qué pasa con la '
                                'velocidad de la onda metacronal?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases due to higher mucus concentration',
                              'label_es': 'Aumenta debido a la mayor concentración de moco',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It collapses to zero',
                              'label_es': 'Colapsa a cero',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant at 336 μm/s',
                              'label_es': 'Se mantiene constante en 336 μm/s',
                              'correct': False}],
                 'explain_en': 'Desiccation below 7 μm causes cilia tips to catch on the overlying mucus '
                               'gel. This steric arrest stops the wave velocity entirely.',
                 'explain_es': 'La desecación por debajo de los 7 μm hace que las puntas de los cilios se '
                               'enganchen en el gel de moco. Este arresto estérico detiene la velocidad de '
                               'la onda por completo.',
                 'try_cta_en': 'Adjust the PCL height slider in the playground to see the wave stop.',
                 'try_cta_es': 'Ajusta el deslizador de la altura de la PCL en el simulador para ver cómo se '
                               'detiene la onda.'},
         'glossary': [{'id': 'kuramoto-order-parameter',
                       'symbol': 'r',
                       'term_en': 'Kuramoto Order Parameter',
                       'term_es': 'Parámetro de Orden de Kuramoto',
                       'plain_en': 'A number from 0 to 1 that measures how synchronized a group of '
                                   'oscillators is; 1 means perfect harmony.',
                       'plain_es': 'Un número del 0 al 1 que mide qué tan sincronizado está un grupo de '
                                   'osciladores; el 1 significa armonía perfecta.'},
                      {'id': 'metachronal-wave',
                       'symbol': 'v_wave',
                       'term_en': 'Metachronal Wave',
                       'term_es': 'Onda Metacronal',
                       'plain_en': 'A coordinated wave of movement where neighboring cilia beat with a '
                                   'slight time delay, like a stadium wave.',
                       'plain_es': 'Una onda de movimiento coordinado donde los cilios vecinos laten con un '
                                   'ligero retraso, como la ola en un estadio.'},
                      {'id': 'periciliary-layer',
                       'symbol': 'h_PCL',
                       'term_en': 'Periciliary Layer',
                       'term_es': 'Capa Periciliar',
                       'plain_en': 'The thin layer of low-viscosity fluid that cushions the cilia and allows '
                                   'them to beat freely.',
                       'plain_es': 'La capa delgada de fluido de baja viscosidad que amortigua los cilios y '
                                   'permite que se muevan libremente.'},
                      {'id': 'stokesian-hydrodynamics',
                       'symbol': 'Re ≪ 1',
                       'term_en': 'Stokesian Hydrodynamics',
                       'term_es': 'Hidrodinámica Stokesiana',
                       'plain_en': 'Fluid flow where viscosity is so dominant that inertia is negligible, '
                                   'typical for microscopic objects in water.',
                       'plain_es': 'Flujo de fluido donde la viscosidad domina tanto que la inercia es '
                                   'despreciable, típico de objetos microscópicos en agua.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Wave Velocity',
                            'title_es': 'Calcula la Velocidad de la Onda',
                            'intro_en': 'The wave velocity is governed by the relation v_wave = λ f_beat, '
                                        'assuming the PCL height is sufficient.',
                            'intro_es': 'La velocidad de la onda se rige por la relación v_wave = λ f_beat, '
                                        'asumiendo que la altura de la PCL es suficiente.',
                            'step1_label_en': 'Step 1 · Full Example (Healthy State)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Estado Saludable)',
                            'step1_body_en': 'Given a beating frequency f_beat = 14 Hz and a wavelength λ = '
                                             '24 μm, the velocity is v = 24 μm × 14 Hz = 336 μm/s.',
                            'step1_body_es': 'Dada una frecuencia de latido f_beat = 14 Hz y una longitud de '
                                             'onda λ = 24 μm, la velocidad es v = 24 μm × 14 Hz = 336 μm/s.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (Lower Frequency)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Frecuencia Baja)',
                            'step2_body_en': 'If the frequency drops to the lower healthy bound of 12 Hz, '
                                             'the velocity becomes v = 24 μm × 12 Hz = 288 μm/s.',
                            'step2_body_es': 'Si la frecuencia cae al límite saludable inferior de 12 Hz, la '
                                             'velocidad se convierte en v = 24 μm × 12 Hz = 288 μm/s.',
                            'step3_label_en': 'Step 3 · Your Turn (Boundary Condition)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Condición de Frontera)',
                            'step3_question_en': 'If the beating frequency is 14 Hz but the PCL height '
                                                 '(h_PCL) is reduced to 5 μm, what is the resulting wave '
                                                 'velocity?',
                            'step3_question_es': 'Si la frecuencia de latido es de 14 Hz pero la altura de '
                                                 'la PCL (h_PCL) se reduce a 5 μm, ¿cuál es la velocidad '
                                                 'resultante de la onda?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0 μm/s',
                                               'label_es': '0 μm/s',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '336 μm/s',
                                               'label_es': '336 μm/s',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '288 μm/s',
                                               'label_es': '288 μm/s',
                                               'correct': False}],
                            'step3_explain_en': 'Regardless of the frequency, any PCL height below 7 μm '
                                                'causes steric arrest, which collapses the wave velocity to '
                                                'zero.',
                            'step3_explain_es': 'Independientemente de la frecuencia, cualquier altura de '
                                                'PCL inferior a 7 μm provoca un arresto estérico, lo que '
                                                'colapsa la velocidad de la onda a cero.'},
         'micro_checks': [{'id': 'p02-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the transport of mucus if the Kuramoto order '
                                          'parameter (r) drops to 0.50?',
                           'question_es': '¿Qué pasa con el transporte de moco si el parámetro de orden de '
                                          'Kuramoto (r) cae a 0.50?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The wave velocity doubles',
                                        'label_es': 'La velocidad de la onda se duplica',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The cilia stop beating entirely',
                                        'label_es': 'Los cilios dejan de latir por completo',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Wave coherence is lost, failing to propel mucus',
                                        'label_es': 'Se pierde la coherencia de la onda, fallando en '
                                                    'propulsar el moco',
                                        'correct': True}],
                           'explain_en': 'Coherence requires a Kuramoto order parameter r ≥ 0.70. A value of '
                                         '0.50 indicates insufficient synchronization to maintain a '
                                         'traveling wave.',
                           'explain_es': 'La coherencia requiere un parámetro de orden de Kuramoto r ≥ 0.70. '
                                         'Un valor de 0.50 indica una sincronización insuficiente para '
                                         'mantener una onda viajera.'},
                          {'id': 'p02-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'At what specific PCL height threshold is a complete ciliary '
                                          'collapse flagged?',
                           'question_es': '¿En qué umbral específico de altura de la PCL se marca un colapso '
                                          'ciliar completo?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Below 3.5 μm',
                                        'label_es': 'Por debajo de 3.5 μm',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Below 7.0 μm',
                                        'label_es': 'Por debajo de 7.0 μm',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Below 2.0 μm',
                                        'label_es': 'Por debajo de 2.0 μm',
                                        'correct': False}],
                           'explain_en': 'While velocity drops at 7 μm, the rules specifically flag complete '
                                         'ciliary collapse when h_PCL falls below 3.5 μm.',
                           'explain_es': 'Aunque la velocidad cae a los 7 μm, las reglas marcan '
                                         'específicamente el colapso ciliar completo cuando la h_PCL cae por '
                                         'debajo de 3.5 μm.'}]},
 'p03': {'slug': 'p03',
         'folio_id': 'P.03',
         'poe': {'kicker_en': 'Predict Before You Play · Diffusion Dynamics',
                 'kicker_es': 'Predice Antes de Jugar · Dinámica de Difusión',
                 'question_en': 'If you increase the mucin solids fraction from 2% (healthy) to 8% (CF '
                                'sputum), what happens to the subdiffusion exponent α for a 65 nm '
                                'nanoparticle?',
                 'question_es': 'Si aumentas la fracción de sólidos de mucina del 2% (saludable) al 8% '
                                '(esputo de fibrosis quística), ¿qué pasa con el exponente de subdifusión α '
                                'para una nanopartícula de 65 nm?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases, indicating faster movement',
                              'label_es': 'Aumenta, lo que indica un movimiento más rápido',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases, indicating the particle is becoming trapped',
                              'label_es': 'Disminuye, lo que indica que la partícula se está quedando '
                                          'atrapada',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant at 0.814',
                              'label_es': 'Se mantiene constante en 0.814',
                              'correct': False}],
                 'explain_en': 'In healthy mucus (2% solids), α is approximately 0.814. In CF sputum (8% '
                               'solids), the mesh pore size drops to 49.5 nm, causing α to collapse to less '
                               'than 0.20 for particles larger than 50 nm.',
                 'explain_es': 'En el moco saludable (2% de sólidos), α es aproximadamente 0.814. En el '
                               'esputo de fibrosis quística (8% de sólidos), el tamaño del poro cae a 49.5 '
                               'nm, haciendo que α colapse a menos de 0.20 para partículas mayores a 50 nm.',
                 'try_cta_en': 'Adjust the solids fraction slider to 8% in the playground to see the '
                               'subdiffusion exponent drop.',
                 'try_cta_es': 'Mueve el deslizador de fracción de sólidos al 8% en el simulador para ver '
                               'cómo cae el exponente de subdifusión.'},
         'glossary': [{'id': 'subdiffusion-exponent',
                       'symbol': 'α',
                       'term_en': 'Subdiffusion Exponent',
                       'term_es': 'Exponente de Subdifusión',
                       'plain_en': "A number that describes how much a particle's movement is hindered "
                                   'compared to a free random walk in water.',
                       'plain_es': 'Un número que describe qué tanto se frena el movimiento de una partícula '
                                   'comparado con un camino aleatorio libre en el agua.'},
                      {'id': 'shear-thinning',
                       'symbol': 'η(γ̇)',
                       'term_en': 'Shear-Thinning',
                       'term_es': 'Adelgazamiento por Cizallamiento',
                       'plain_en': 'The property of a fluid where it becomes less viscous (thinner) as it is '
                                   'stirred or sheared.',
                       'plain_es': 'La propiedad de un fluido que hace que se vuelva menos viscoso (más '
                                   'fluido) conforme se agita o se le aplica cizallamiento.'},
                      {'id': 'mucin-solids-fraction',
                       'symbol': 'w',
                       'term_en': 'Mucin Solids Fraction',
                       'term_es': 'Fracción de Sólidos de Mucina',
                       'plain_en': 'The percentage of the total volume that consists of mucin protein '
                                   'strands.',
                       'plain_es': 'El porcentaje del volumen total que está compuesto por hebras de '
                                   'proteína de mucina.'},
                      {'id': 'mesh-pore-size',
                       'symbol': 'ξ_mesh',
                       'term_en': 'Mesh Pore Size',
                       'term_es': 'Tamaño del Poro de la Malla',
                       'plain_en': 'The average gap between the entangled protein fibers in the mucus gel.',
                       'plain_es': 'El espacio promedio entre las fibras de proteína entrelazadas en el gel '
                                   'de moco.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Mesh Pore Size',
                            'title_es': 'Calcula el Tamaño del Poro de la Malla',
                            'intro_en': 'The mesh pore size ξ scales with the solids fraction w according to '
                                        'the relation ξ = 140 × (2.0 / w)^0.75 nm.',
                            'intro_es': 'El tamaño del poro ξ escala con la fracción de sólidos w según la '
                                        'relación ξ = 140 × (2.0 / w)^0.75 nm.',
                            'step1_label_en': 'Step 1 · Full Example (Healthy)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Saludable)',
                            'step1_body_en': 'For a healthy state where w = 2.0%: ξ = 140 × (2.0 / 2.0)^0.75 '
                                             '= 140 × (1)^0.75 = 140 nm.',
                            'step1_body_es': 'Para un estado saludable donde w = 2.0%: ξ = 140 × (2.0 / '
                                             '2.0)^0.75 = 140 × (1)^0.75 = 140 nm.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (CF Sputum)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Esputo de FC)',
                            'step2_body_en': 'For CF sputum where w = 8.0%: ξ = 140 × (2.0 / 8.0)^0.75 = 140 '
                                             '× (0.25)^0.75 ≈ 49.5 nm.',
                            'step2_body_es': 'Para el esputo de FC donde w = 8.0%: ξ = 140 × (2.0 / '
                                             '8.0)^0.75 = 140 × (0.25)^0.75 ≈ 49.5 nm.',
                            'step3_label_en': 'Step 3 · Your Turn (Steric Locking)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Bloqueo Estérico)',
                            'step3_question_en': 'Based on the result from Step 2, what happens to a 65 nm '
                                                 'nanoparticle when the solids fraction is 8%?',
                            'step3_question_es': 'Basándote en el resultado del Paso 2, ¿qué le pasa a una '
                                                 'nanopartícula de 65 nm cuando la fracción de sólidos es '
                                                 'del 8%?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It is sterically locked because 65 nm > 49.5 nm',
                                               'label_es': 'Se bloquea estéricamente porque 65 nm > 49.5 nm',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It diffuses freely because 65 nm < 140 nm',
                                               'label_es': 'Difunde libremente porque 65 nm < 140 nm',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It increases in size to match the pore',
                                               'label_es': 'Aumenta su tamaño para coincidir con el poro',
                                               'correct': False}],
                            'step3_explain_en': 'The particle diameter (65 nm) exceeds the calculated mesh '
                                                'pore size (49.5 nm), preventing it from navigating the '
                                                'mesh.',
                            'step3_explain_es': 'El diámetro de la partícula (65 nm) excede el tamaño del '
                                                'poro calculado (49.5 nm), impidiendo que navegue por la '
                                                'malla.'},
         'micro_checks': [{'id': 'p03-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What critical event is triggered in the model when the mucin '
                                          'solids fraction w reaches or exceeds 7.0%?',
                           'question_es': '¿Qué evento crítico se activa en el modelo cuando la fracción de '
                                          'sólidos de mucina w alcanza o supera el 7.0%?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The viscosity drops to zero',
                                        'label_es': 'La viscosidad cae a cero',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The pore size increases to 200 nm',
                                        'label_es': 'El tamaño del poro aumenta a 200 nm',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'A mucus plug alert is triggered',
                                        'label_es': 'Se activa una alerta de tapón de moco',
                                        'correct': True}],
                           'explain_en': 'The model rules explicitly trigger a mucus plug alert when the '
                                         'solids fraction w ≥ 7.0%.',
                           'explain_es': 'Las reglas del modelo activan explícitamente una alerta de tapón '
                                         'de moco cuando la fracción de sólidos w ≥ 7.0%.'},
                          {'id': 'p03-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'How does the local gel viscosity respond to ciliary shear rates '
                                          'of approximately 10 s⁻¹?',
                           'question_es': '¿Cómo responde la viscosidad local del gel a tasas de '
                                          'cizallamiento ciliar de aproximadamente 10 s⁻¹?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It increases, making the gel stiffer',
                                        'label_es': 'Aumenta, haciendo que el gel sea más rígido',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It reduces by an order of magnitude',
                                        'label_es': 'Se reduce en un orden de magnitud',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It remains constant regardless of shear',
                                        'label_es': 'Se mantiene constante sin importar el cizallamiento',
                                        'correct': False}],
                           'explain_en': 'Via Carreau-Yasuda dynamics, ciliary shear rates reduce the local '
                                         'gel viscosity by an order of magnitude.',
                           'explain_es': 'A través de la dinámica de Carreau-Yasuda, las tasas de '
                                         'cizallamiento ciliar reducen la viscosidad local del gel en un '
                                         'orden de magnitud.'}]},
 'p04': {'slug': 'p04',
         'folio_id': 'P.04',
         'poe': {'kicker_en': 'Predict Before You Play · Osmotic Balance',
                 'kicker_es': 'Predice Antes de Jugar · Balance Osmótico',
                 'question_en': 'If CFTR conductance is lost and ENaC activity increases to 2.5x, what '
                                'happens to the PCL height?',
                 'question_es': 'Si el CFTR deja de funcionar y la actividad del ENaC sube a 2.5 veces, ¿qué '
                                'pasa con la altura de la PCL?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases beyond 8.80 μm',
                              'label_es': 'Aumenta más allá de los 8.80 μm',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It collapses toward 1.50 μm',
                              'label_es': 'Colapsa hacia los 1.50 μm',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains stable at 7.0 μm',
                              'label_es': 'Se mantiene estable en 7.0 μm',
                              'correct': False}],
                 'explain_en': 'Loss of Cl− secretion combined with 2.5x ENaC activity creates a '
                               'hyperosmolar reabsorptive drive. This drains water from the periciliary '
                               'space, reducing height from 7.0 μm to 1.50 μm.',
                 'explain_es': 'La pérdida de secreción de Cl− junto con un ENaC 2.5 veces más activo crea '
                               'una fuerza reabsortiva hiperosmolar. Esto drena el agua del espacio '
                               'periciliar, bajando la altura de 7.0 μm a 1.50 μm.',
                 'try_cta_en': 'Adjust the CFTR and ENaC sliders in the playground to see this collapse in '
                               'real time.',
                 'try_cta_es': 'Mueve los deslizadores de CFTR y ENaC en el simulador para ver este colapso '
                               'en tiempo real.'},
         'glossary': [{'id': 'periciliary-layer',
                       'symbol': 'PCL',
                       'term_en': 'Periciliary Layer',
                       'term_es': 'Capa Periciliar',
                       'plain_en': 'A thin layer of water that keeps the cilia upright so they can push '
                                   'mucus out of the lungs.',
                       'plain_es': 'Una capa delgada de agua que mantiene los cilios erguidos para que '
                                   'puedan empujar el moco fuera de los pulmones.'},
                      {'id': 'donnan-equilibrium',
                       'symbol': 'Π_osm',
                       'term_en': 'Donnan Equilibrium',
                       'term_es': 'Equilibrio de Donnan',
                       'plain_en': 'A state where ions distribute themselves across a membrane based on '
                                   'their charge and the presence of non-diffusible particles.',
                       'plain_es': 'Un estado donde los iones se distribuyen a través de una membrana según '
                                   'su carga y la presencia de partículas que no pueden atravesarla.'},
                      {'id': 'cftr-protein',
                       'symbol': 'CFTR',
                       'term_en': 'CFTR Channel',
                       'term_es': 'Canal CFTR',
                       'plain_en': 'A protein channel that lets chloride ions move out of the cell to pull '
                                   'water into the airway surface.',
                       'plain_es': 'Un canal de proteína que permite que los iones de cloruro salgan de la '
                                   'célula para atraer agua hacia la superficie respiratoria.'},
                      {'id': 'enac-channel',
                       'symbol': 'ENaC',
                       'term_en': 'ENaC Channel',
                       'term_es': 'Canal ENaC',
                       'plain_en': 'A channel that absorbs sodium into the cell, which can pull water away '
                                   'from the airway surface if overactive.',
                       'plain_es': 'Un canal que absorbe sodio hacia la célula, lo que puede quitarle agua a '
                                   'la superficie respiratoria si está hiperactivo.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Determine PCL Hydration Status',
                            'title_es': 'Determina el Estado de Hidratación de la PCL',
                            'intro_en': 'The hydration status depends on whether the PCL height h_PCL meets '
                                        'the minimum healthy threshold.',
                            'intro_es': 'El estado de hidratación depende de si la altura de la PCL (h_PCL) '
                                        'cumple con el umbral mínimo saludable.',
                            'step1_label_en': 'Step 1 · Full Example (Healthy)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Saludable)',
                            'step1_body_en': 'In a healthy state, CFTR Cl− secretion balances ENaC Na+ '
                                             'absorption. The resulting PCL height is h ≈ 7.0 μm. Since 7.0 '
                                             'μm ≥ 6.5 μm, the status is HEALTHY_HYDRATED_PCL.',
                            'step1_body_es': 'En un estado saludable, la secreción de Cl− del CFTR equilibra '
                                             'la absorción de Na+ del ENaC. La altura resultante de la PCL '
                                             'es h ≈ 7.0 μm. Como 7.0 μm ≥ 6.5 μm, el estado es '
                                             'HEALTHY_HYDRATED_PCL.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (CF Defect)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Defecto de CF)',
                            'step2_body_en': 'With a CFTR defect and 2.5x ENaC activity, net solute '
                                             'reabsorption exceeds 1.5 μEq/(cm²·h). This causes water flux '
                                             'to drain the PCL until the height drops to 1.50 μm.',
                            'step2_body_es': 'Con un defecto de CFTR y un ENaC 2.5 veces más activo, la '
                                             'reabsorción neta de solutos supera los 1.5 μEq/(cm²·h). Esto '
                                             'hace que el flujo de agua drene la PCL hasta que la altura '
                                             'baje a 1.50 μm.',
                            'step3_label_en': 'Step 3 · Your Turn (Classification)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Clasificación)',
                            'step3_question_en': 'Based on the threshold in Step 1, how is a PCL height of '
                                                 '1.50 μm classified?',
                            'step3_question_es': 'Basándote en el umbral del Paso 1, ¿cómo se clasifica una '
                                                 'altura de PCL de 1.50 μm?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Healthy Hydrated',
                                               'label_es': 'Hidratado Saludable',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'Hyper-hydrated',
                                               'label_es': 'Hiper-hidratado',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'Osmotic Collapse',
                                               'label_es': 'Colapso Osmótico',
                                               'correct': True}],
                            'step3_explain_en': 'A height of 1.50 μm is well below the 6.5 μm minimum '
                                                'required for a healthy classification, indicating a '
                                                'collapsed state.',
                            'step3_explain_es': 'Una altura de 1.50 μm está muy por debajo del mínimo de 6.5 '
                                                'μm requerido para una clasificación saludable, lo que '
                                                'indica un estado colapsado.'},
         'micro_checks': [{'id': 'p04-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the PCL if net solute reabsorption exceeds 1.5 '
                                          'μEq/(cm²·h)?',
                           'question_es': '¿Qué pasa con la PCL si la reabsorción neta de solutos supera los '
                                          '1.5 μEq/(cm²·h)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It triggers osmotic collapse',
                                        'label_es': 'Provoca un colapso osmótico',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'It increases PCL height to 8.80 μm',
                                        'label_es': 'Aumenta la altura de la PCL a 8.80 μm',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It stabilizes the molecular brush',
                                        'label_es': 'Estabiliza el cepillo molecular',
                                        'correct': False}],
                           'explain_en': 'Net solute reabsorption above 1.5 μEq/(cm²·h) creates the osmotic '
                                         'drive that drains the periciliary space.',
                           'explain_es': 'La reabsorción neta de solutos por encima de 1.5 μEq/(cm²·h) crea '
                                         'la fuerza osmótica que drena el espacio periciliar.'},
                          {'id': 'p04-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'What is the minimum PCL height required to be classified as '
                                          'healthy?',
                           'question_es': '¿Cuál es la altura mínima de la PCL para ser clasificada como '
                                          'saludable?',
                           'choices': [{'id': 'a',
                                        'label_en': '1.50 μm',
                                        'label_es': '1.50 μm',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': '6.5 μm',
                                        'label_es': '6.5 μm',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': '0.7 kPa',
                                        'label_es': '0.7 kPa',
                                        'correct': False}],
                           'explain_en': 'The rules specify that a steady-state thickness h_PCL ≥ 6.5 μm is '
                                         'required for a healthy classification.',
                           'explain_es': 'Las reglas especifican que se requiere un espesor en estado '
                                         'estacionario h_PCL ≥ 6.5 μm para una clasificación saludable.'}]},
 'p05': {'slug': 'p05',
         'folio_id': 'P.05',
         'poe': {'kicker_en': 'Predict Before You Play · Quantum Leakage',
                 'kicker_es': 'Predice Antes de Jugar · Fuga Cuántica',
                 'question_en': 'If the protein breathing modes fail to compress the hydrogen-bond bridge '
                                'from 2.90 Å to 2.58 Å, what happens to the tunneling probability?',
                 'question_es': 'Si los modos de respiración de la proteína no logran comprimir el puente de '
                                'enlace de hidrógeno de 2.90 Å a 2.58 Å, ¿qué pasa con la probabilidad de '
                                'tunelización?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases because the barrier is wider',
                              'label_es': 'Aumenta porque la barrera es más ancha',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It drops exponentially due to the increased barrier width Δx',
                              'label_es': 'Cae exponencialmente debido al incremento en el ancho de la '
                                          'barrera Δx',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant as long as the energy E is the same',
                              'label_es': 'Se mantiene constante siempre que la energía E sea la misma',
                              'correct': False}],
                 'explain_en': 'The WKB transmission probability T is an exponential function of the barrier '
                               'width. Increasing the distance from 2.58 Å back to 2.90 Å increases the '
                               'action integral, making penetration significantly less likely.',
                 'explain_es': 'La probabilidad de transmisión T de WKB es una función exponencial del ancho '
                               'de la barrera. Aumentar la distancia de 2.58 Å a 2.90 Å incrementa la '
                               'integral de acción, haciendo que la penetración sea mucho menos probable.',
                 'try_cta_en': 'Test how barrier width affects the wavepacket in the playground below.',
                 'try_cta_es': 'Prueba cómo el ancho de la barrera afecta el paquete de ondas en el '
                               'simulador de abajo.'},
         'glossary': [{'id': 'wkb-approximation',
                       'symbol': 'T_WKB',
                       'term_en': 'WKB Approximation',
                       'term_es': 'Aproximación WKB',
                       'plain_en': 'A semiclassical method used to calculate the probability of a particle '
                                   'tunneling through a potential barrier it classically cannot cross.',
                       'plain_es': 'Un método semiclasico para calcular la probabilidad de que una partícula '
                                   'atraviese una barrera de potencial que, según la física clásica, no '
                                   'podría cruzar.'},
                      {'id': 'kinetic-isotope-effect',
                       'symbol': 'k_H/k_D',
                       'term_en': 'Kinetic Isotope Effect (KIE)',
                       'term_es': 'Efecto Isotópico Cinético (KIE)',
                       'plain_en': 'The change in reaction rate when an atom is replaced by its isotope; a '
                                   'high ratio (like 6.84) suggests quantum tunneling is happening.',
                       'plain_es': 'El cambio en la velocidad de una reacción cuando un átomo es reemplazado '
                                   'por su isótopo; una razón alta (como 6.84) sugiere que hay tunelización '
                                   'cuántica.'},
                      {'id': 'marcus-reorganization',
                       'symbol': 'λ',
                       'term_en': 'Marcus Reorganization Energy',
                       'term_es': 'Energía de Reorganización de Marcus',
                       'plain_en': 'The energy required to rearrange the surrounding environment (like '
                                   'solvent or protein) so that electron or proton transfer can occur.',
                       'plain_es': 'La energía necesaria para reorganizar el entorno (como el solvente o la '
                                   'proteína) para que pueda ocurrir la transferencia de electrones o '
                                   'protones.'},
                      {'id': 'bell-correction',
                       'symbol': 'κ_tun',
                       'term_en': 'Bell Correction',
                       'term_es': 'Corrección de Bell',
                       'plain_en': 'A mathematical factor that adjusts classical reaction rates to account '
                                   'for quantum tunneling at specific temperatures.',
                       'plain_es': 'Un factor matemático que ajusta las velocidades de reacción clásicas '
                                   'para tomar en cuenta la tunelización cuántica a temperaturas '
                                   'específicas.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Analyze the Tunneling Boost',
                            'title_es': 'Analiza el Impulso de Tunelización',
                            'intro_en': 'This example uses the WKB relation to show how physical compression '
                                        'enables base-editing catalysis.',
                            'intro_es': 'Este ejemplo usa la relación WKB para mostrar cómo la compresión '
                                        'física permite la catálisis de edición de bases.',
                            'step1_label_en': 'Step 1 · Full Example (Barrier Compression)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Compresión de Barrera)',
                            'step1_body_en': 'The protein breathing mode compresses the bridge from 2.90 Å '
                                             'to 2.58 Å. This results in a barrier width Δx = 0.52 Å, which '
                                             'provides a 42× boost in tunneling efficiency compared to the '
                                             'uncompressed state.',
                            'step1_body_es': 'El modo de respiración de la proteína comprime el puente de '
                                             '2.90 Å a 2.58 Å. Esto resulta en un ancho de barrera Δx = 0.52 '
                                             'Å, lo que da un impulso de 42× en la eficiencia de '
                                             'tunelización comparado con el estado sin comprimir.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (Isotope Verification)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Verificación Isotópica)',
                            'step2_body_en': 'To confirm tunneling, we check the KIE. For this system, the '
                                             'ratio k_H/k_D is 6.84. Because this value is significantly '
                                             'higher than classical limits, it confirms the proton is '
                                             'tunneling through the 16.4 kcal/mol barrier.',
                            'step2_body_es': 'Para confirmar la tunelización, revisamos el KIE. Para este '
                                             'sistema, la razón k_H/k_D es 6.84. Como este valor es '
                                             'significativamente más alto que los límites clásicos, confirma '
                                             'que el protón está tunelizando a través de la barrera de 16.4 '
                                             'kcal/mol.',
                            'step3_label_en': 'Step 3 · Your Turn (Predicting the Shift)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Predice el Cambio)',
                            'step3_question_en': 'If you replace the proton (H) with a heavier deuteron (D), '
                                                 'how does the reaction rate change based on the KIE of '
                                                 '6.84?',
                            'step3_question_es': 'Si reemplazas el protón (H) con un deuterón (D) más '
                                                 'pesado, ¿cómo cambia la velocidad de reacción basándote en '
                                                 'el KIE de 6.84?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'The rate decreases by a factor of approximately '
                                                           '6.84',
                                               'label_es': 'La velocidad disminuye por un factor de '
                                                           'aproximadamente 6.84',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'The rate increases because D is more stable',
                                               'label_es': 'La velocidad aumenta porque el D es más estable',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'The rate stays the same because the barrier '
                                                           'height is 16.4 kcal/mol',
                                               'label_es': 'La velocidad se mantiene igual porque la altura '
                                                           'de la barrera es 16.4 kcal/mol',
                                               'correct': False}],
                            'step3_explain_en': 'The KIE ratio k_H/k_D = 6.84 means the hydrogen reaction is '
                                                '6.84 times faster than the deuterium reaction due to the '
                                                'mass difference affecting the WKB tunneling probability.',
                            'step3_explain_es': 'La razón KIE k_H/k_D = 6.84 significa que la reacción del '
                                                'hidrógeno es 6.84 veces más rápida que la del deuterio, ya '
                                                'que la diferencia de masa afecta la probabilidad de '
                                                'tunelización WKB.'},
         'micro_checks': [{'id': 'p05-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the catalytic cycle if the Marcus environmental '
                                          'reorganization (Stage 1) fails to align the dipoles?',
                           'question_es': '¿Qué pasa con el ciclo catalítico si la reorganización ambiental '
                                          'de Marcus (Etapa 1) no logra alinear los dipolos?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Tunneling increases to compensate',
                                        'label_es': 'La tunelización aumenta para compensar',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The barrier width Δx automatically shrinks',
                                        'label_es': 'El ancho de la barrera Δx se encoge automáticamente',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Donor and acceptor orbitals fail to reach degeneracy, '
                                                    'blocking the process',
                                        'label_es': 'Los orbitales donador y aceptor no alcanzan la '
                                                    'degeneración, bloqueando el proceso',
                                        'correct': True}],
                           'explain_en': 'Stage 1 is the prerequisite; without thermal fluctuations aligning '
                                         'the solvent and zinc dipoles, the orbitals cannot reach the '
                                         'degeneracy required for the subsequent tunneling steps.',
                           'explain_es': 'La Etapa 1 es el prerrequisito; sin las fluctuaciones térmicas que '
                                         'alineen los dipolos del solvente y el zinc, los orbitales no '
                                         'pueden alcanzar la degeneración necesaria para los pasos de '
                                         'tunelización siguientes.'},
                          {'id': 'p05-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which value from the folio specifically identifies that the '
                                          'proton is tunneling rather than jumping over the barrier '
                                          'classically?',
                           'question_es': '¿Qué valor del folio identifica específicamente que el protón '
                                          'está tunelizando en lugar de saltar la barrera de forma clásica?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The KIE ratio k_H/k_D = 6.84',
                                        'label_es': 'La razón KIE k_H/k_D = 6.84',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The barrier height of 16.4 kcal/mol',
                                        'label_es': 'La altura de la barrera de 16.4 kcal/mol',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The final bridge distance of 2.58 Å',
                                        'label_es': 'La distancia final del puente de 2.58 Å',
                                        'correct': False}],
                           'explain_en': 'A primary kinetic isotope effect of 6.84 is a hallmark of quantum '
                                         'tunneling, as classical over-the-barrier activation typically '
                                         'yields much lower ratios.',
                           'explain_es': 'Un efecto isotópico cinético primario de 6.84 es una marca '
                                         'característica de la tunelización cuántica, ya que la activación '
                                         'clásica sobre la barrera suele dar razones mucho más bajas.'}]},
 'p06': {'slug': 'p06',
         'folio_id': 'P.06',
         'poe': {'kicker_en': 'Predict Before You Play · Scaling Laws',
                 'kicker_es': 'Predice Antes de Jugar · Leyes de Escalamiento',
                 'question_en': 'If you double the length (N) of the mRNA polyplex while keeping the tube '
                                'diameter constant, what happens to its reptation diffusion coefficient '
                                '(D_rep)?',
                 'question_es': 'Si duplicas la longitud (N) del poliplexo de mRNA manteniendo el diámetro '
                                'del tubo constante, ¿qué pasa con su coeficiente de difusión por reptación '
                                '(D_rep)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It decreases by half (1/2)',
                              'label_es': 'Disminuye a la mitad (1/2)',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases by a factor of four (1/4)',
                              'label_es': 'Disminuye por un factor de cuatro (1/4)',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains unchanged',
                              'label_es': 'Se queda igual',
                              'correct': False}],
                 'explain_en': 'The governing law states D_rep ~ N⁻². Therefore, doubling the length (2N) '
                               'results in a diffusion rate of 2⁻² or 1/4 of the original value.',
                 'explain_es': 'La ley gobernante indica que D_rep ~ N⁻². Por lo tanto, duplicar la longitud '
                               '(2N) resulta en una tasa de difusión de 2⁻², es decir, 1/4 del valor '
                               'original.',
                 'try_cta_en': 'Test this inverse-square relationship in the playground below.',
                 'try_cta_es': 'Prueba esta relación de cuadrado inverso en el simulador de abajo.'},
         'glossary': [{'id': 'reptation-diffusion',
                       'symbol': 'D_rep',
                       'term_en': 'Reptation Diffusion',
                       'term_es': 'Difusión por Reptación',
                       'plain_en': 'The way a long polymer chain moves by slithering back and forth along '
                                   'its own path, like a snake in a narrow tunnel.',
                       'plain_es': 'La forma en que una cadena larga de polímero se mueve deslizándose hacia '
                                   'adelante y hacia atrás en su propio camino, como una serpiente en un '
                                   'túnel estrecho.'},
                      {'id': 'tube-diameter',
                       'symbol': 'a_tube',
                       'term_en': 'Confining Tube Diameter',
                       'term_es': 'Diámetro del Tubo de Confinamiento',
                       'plain_en': 'The effective width of the virtual cylinder created by surrounding '
                                   "entangled fibers that restricts the polymer's side-to-side movement.",
                       'plain_es': 'El ancho efectivo del cilindro virtual creado por las fibras enredadas '
                                   'que limitan el movimiento lateral del polímero.'},
                      {'id': 'disengagement-time',
                       'symbol': 'τ_d',
                       'term_en': 'Tube Disengagement Time',
                       'term_es': 'Tiempo de Desenganche del Tubo',
                       'plain_en': 'The total time it takes for a polymer chain to completely slide out of '
                                   'its original confining tube.',
                       'plain_es': 'El tiempo total que le toma a una cadena de polímero deslizarse '
                                   'completamente fuera de su tubo de confinamiento original.'},
                      {'id': 'primitive-path',
                       'symbol': 'L_tube',
                       'term_en': 'Primitive Path',
                       'term_es': 'Camino Primitivo',
                       'plain_en': 'The shortest possible contour length the polymer chain follows as it '
                                   'slithers through the entangled network.',
                       'plain_es': 'La longitud de contorno más corta posible que sigue la cadena del '
                                   'polímero mientras se desliza a través de la red enredada.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Tube Escape Time',
                            'title_es': 'Calcula el Tiempo de Escape del Tubo',
                            'intro_en': 'We use the relation τ_d = L_tube² / (π² D_curv) to determine how '
                                        'long a 4.5 kb mRNA polyplex stays trapped.',
                            'intro_es': 'Usamos la relación τ_d = L_tube² / (π² D_curv) para determinar '
                                        'cuánto tiempo permanece atrapado un poliplexo de mRNA de 4.5 kb.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'Given L_tube = 100 nm and D_curv = 10 nm²/s: τ_d = (100)² / '
                                             '(π² × 10) = 10,000 / 98.7 ≈ 101.3 seconds.',
                            'step1_body_es': 'Si L_tube = 100 nm y D_curv = 10 nm²/s: τ_d = (100)² / (π² × '
                                             '10) = 10,000 / 98.7 ≈ 101.3 segundos.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (Length Increase)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Aumento de Longitud)',
                            'step2_body_en': 'If the chain length increases such that L_tube becomes 200 nm '
                                             '(2×), and D_curv remains 10 nm²/s: τ_d = (200)² / (π² × 10) = '
                                             '40,000 / 98.7 ≈ 405.2 seconds. The time increased by 4×.',
                            'step2_body_es': 'Si la longitud de la cadena aumenta y L_tube llega a 200 nm '
                                             '(2×), y D_curv sigue siendo 10 nm²/s: τ_d = (200)² / (π² × 10) '
                                             '= 40,000 / 98.7 ≈ 405.2 segundos. El tiempo aumentó 4 veces.',
                            'step3_label_en': 'Step 3 · Your Turn (Scaling Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Chequeo de Escalamiento)',
                            'step3_question_en': 'Based on the relation τ_d ~ N³ (where N is chain length), '
                                                 'if you increase the mRNA polyplex length by 4×, by what '
                                                 'factor does the disengagement time τ_d increase?',
                            'step3_question_es': 'Basándote en la relación τ_d ~ N³ (donde N es la longitud '
                                                 'de la cadena), si aumentas la longitud del poliplexo de '
                                                 'mRNA 4 veces, ¿por qué factor aumenta el tiempo de '
                                                 'desenganche τ_d?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '16×',
                                               'label_es': '16 veces',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '64×',
                                               'label_es': '64 veces',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '4×',
                                               'label_es': '4 veces',
                                               'correct': False}],
                            'step3_explain_en': 'Since τ_d scales with the cube of the length (N³), a 4× '
                                                'increase in N results in 4³ = 64× increase in time.',
                            'step3_explain_es': 'Como τ_d escala con el cubo de la longitud (N³), un aumento '
                                                'de 4× en N resulta en un aumento de 4³ = 64× en el tiempo.'},
         'micro_checks': [{'id': 'p06-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the transport dynamics if the polymer chain '
                                          'length (N) falls below the entanglement threshold (N < N_e)?',
                           'question_es': '¿Qué pasa con la dinámica de transporte si la longitud de la '
                                          'cadena del polímero (N) cae por debajo del umbral de enredo (N < '
                                          'N_e)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It shifts from reptation (D ~ N⁻²) to Rouse dynamics (D '
                                                    '~ N⁻¹)',
                                        'label_es': 'Cambia de reptación (D ~ N⁻²) a dinámica de Rouse (D ~ '
                                                    'N⁻¹)',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The chain becomes permanently trapped in the tube',
                                        'label_es': 'La cadena se queda atrapada permanentemente en el tubo',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The diffusion coefficient becomes independent of N',
                                        'label_es': 'El coeficiente de difusión se vuelve independiente de N',
                                        'correct': False}],
                           'explain_en': 'Below the entanglement threshold N_e, the chain is too short to be '
                                         'confined by a tube, meaning it follows Rouse dynamics instead of '
                                         'de Gennes reptation.',
                           'explain_es': 'Por debajo del umbral de enredo N_e, la cadena es demasiado corta '
                                         'para estar confinada en un tubo, por lo que sigue la dinámica de '
                                         'Rouse en lugar de la reptación de de Gennes.'},
                          {'id': 'p06-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If the confining tube diameter (a_tube) were to increase '
                                          'significantly, how would this affect the primitive path length '
                                          '(L_tube)?',
                           'question_es': 'Si el diámetro del tubo de confinamiento (a_tube) aumentara '
                                          'significativamente, ¿cómo afectaría esto a la longitud del camino '
                                          'primitivo (L_tube)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'L_tube would increase',
                                        'label_es': 'L_tube aumentaría',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'L_tube would remain constant',
                                        'label_es': 'L_tube se quedaría constante',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'L_tube would decrease',
                                        'label_es': 'L_tube disminuiría',
                                        'correct': True}],
                           'explain_en': 'The primitive path length L_tube = N b² / a_tube. Because a_tube '
                                         'is in the denominator, increasing the tube diameter reduces the '
                                         'length of the primitive path.',
                           'explain_es': 'La longitud del camino primitivo es L_tube = N b² / a_tube. Como '
                                         'a_tube está en el denominador, aumentar el diámetro del tubo '
                                         'reduce la longitud del camino primitivo.'}]},
 'p07': {'slug': 'p07',
         'folio_id': 'P.07',
         'poe': {'kicker_en': 'Predict Before You Play · Aerodynamic Stability',
                 'kicker_es': 'Predice Antes de Jugar · Estabilidad Aerodinámica',
                 'question_en': 'If you lower the ride height (h_ride) from 26 mm to 15 mm, what happens to '
                                'the underfloor suction peak (−C_p)?',
                 'question_es': 'Si bajas la altura del piso (h_ride) de 26 mm a 15 mm, ¿qué pasa con el '
                                'pico de succión (−C_p)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases linearly as the car gets closer to the ground.',
                              'label_es': 'Aumenta linealmente conforme el coche se acerca al suelo.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It bursts due to Stratford separation and vortex breakdown.',
                              'label_es': 'Se rompe debido a la separación de Stratford y la ruptura del '
                                          'vórtice.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant at 2.84 regardless of the height.',
                              'label_es': 'Se mantiene constante en 2.84 sin importar la altura.',
                              'correct': False}],
                 'explain_en': 'Choking the throat below 19 mm bursts the Lamb–Oseen sealing vortex. This '
                               'triggers a Stratford separation, causing the suction to vanish and the car '
                               'to bounce.',
                 'explain_es': 'Al estrangular el túnel por debajo de los 19 mm, el vórtice de sellado de '
                               'Lamb–Oseen se rompe. Esto provoca una separación de Stratford, haciendo que '
                               'la succión desaparezca y el coche rebote.',
                 'try_cta_en': 'Lower the ride height slider below 19 mm in the playground to see the '
                               'porpoising start.',
                 'try_cta_es': 'Baja el deslizador de altura por debajo de 19 mm en el simulador para ver '
                               'cómo empieza el porpoising.'},
         'glossary': [{'id': 'venturi-tunnel',
                       'symbol': 'C_p',
                       'term_en': 'Venturi Tunnel',
                       'term_es': 'Túnel Venturi',
                       'plain_en': 'A converging–diverging floor shape that speeds up air to create a '
                                   'low-pressure zone, pulling the car downward.',
                       'plain_es': 'Una forma de piso convergente-divergente que acelera el aire para crear '
                                   'una zona de baja presión que succiona el coche hacia abajo.'},
                      {'id': 'porpoising-cycle',
                       'symbol': '5.8 Hz',
                       'term_en': 'Porpoising',
                       'term_es': 'Porpoising (Rebote)',
                       'plain_en': 'A rapid bouncing motion caused by the sudden loss and recovery of '
                                   'downforce when the floor gets too close to the track.',
                       'plain_es': 'Un movimiento de rebote rápido causado por la pérdida y recuperación '
                                   'súbita de la carga aerodinámica cuando el piso está muy cerca de la '
                                   'pista.'},
                      {'id': 'z-mode',
                       'symbol': 'Z-Mode',
                       'term_en': 'Z-Mode',
                       'term_es': 'Modo Z',
                       'plain_en': 'The high-downforce wing configuration used during cornering to maximize '
                                   'grip.',
                       'plain_es': 'La configuración de alerones de alta carga aerodinámica que se usa en '
                                   'las curvas para maximizar el agarre.'},
                      {'id': 'x-mode',
                       'symbol': 'X-Mode',
                       'term_en': 'X-Mode',
                       'term_es': 'Modo X',
                       'plain_en': 'The low-drag wing configuration used on straights to increase top speed '
                                   'by flattening the flaps.',
                       'plain_es': 'La configuración de alerones de baja resistencia que se usa en las '
                                   'rectas para aumentar la velocidad punta aplanando los flaps.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Analyze Downforce and Drag Transitions',
                            'title_es': 'Analiza las Transiciones de Carga y Resistencia',
                            'intro_en': 'This example evaluates the shift between maximum suction and drag '
                                        'reduction using the 2026 active aero model.',
                            'intro_es': 'Este ejemplo evalúa el cambio entre la succión máxima y la '
                                        'reducción de resistencia usando el modelo de aero activa 2026.',
                            'step1_label_en': 'Step 1 · Full Example (Z-Mode Stability)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Estabilidad en Modo Z)',
                            'step1_body_en': 'At a ride height of h_ride = 26 mm in Z-Mode, the flow '
                                             'accelerates to 1.96 U_∞. This results in a peak suction −C_p = '
                                             '2.84 and a total downforce coefficient −C_L = 3.38.',
                            'step1_body_es': 'Con una altura de h_ride = 26 mm en Modo Z, el flujo se '
                                             'acelera a 1.96 U_∞. Esto resulta en un pico de succión −C_p = '
                                             '2.84 y un coeficiente de carga total −C_L = 3.38.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (X-Mode Transition)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Transición a Modo X)',
                            'step2_body_en': 'To increase speed on straights, the flaps flatten to δ_wing = '
                                             '6°. This transition to X-Mode sheds 38% of the aerodynamic '
                                             'drag compared to the Z-Mode configuration.',
                            'step2_body_es': 'Para aumentar la velocidad en las rectas, los flaps se aplanan '
                                             'a δ_wing = 6°. Esta transición al Modo X reduce la resistencia '
                                             'aerodinámica en un 38% comparado con la configuración de Modo '
                                             'Z.',
                            'step3_label_en': 'Step 3 · Your Turn (Stability Limit)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Límite de Estabilidad)',
                            'step3_question_en': 'If the driver maintains Z-Mode but the ride height drops '
                                                 'to 15 mm, what is the resulting aero-elastic state?',
                            'step3_question_es': 'Si el piloto mantiene el Modo Z pero la altura del piso '
                                                 'baja a 15 mm, ¿cuál es el estado aero-elástico resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Maximum suction is maintained at −C_p = 2.84.',
                                               'label_es': 'Se mantiene la succión máxima en −C_p = 2.84.',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'The car enters a 5.8 Hz porpoising limit cycle.',
                                               'label_es': 'El coche entra en un ciclo límite de porpoising '
                                                           'de 5.8 Hz.',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'Drag is reduced by 40% automatically.',
                                               'label_es': 'La resistencia se reduce automáticamente en un '
                                                           '40%.',
                                               'correct': False}],
                            'step3_explain_en': 'Ride heights below the critical threshold of 19 mm trigger '
                                                'the Stratford separation, leading to unstable aero-elastic '
                                                'oscillations (porpoising).',
                            'step3_explain_es': 'Las alturas de piso por debajo del umbral crítico de 19 mm '
                                                'disparan la separación de Stratford, provocando '
                                                'oscilaciones aero-elásticas inestables (porpoising).'},
         'micro_checks': [{'id': 'p07-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the Lamb–Oseen edge vortices when the ride height '
                                          'falls below 19 mm?',
                           'question_es': '¿Qué pasa con los vórtices de borde de Lamb–Oseen cuando la '
                                          'altura del piso cae por debajo de 19 mm?',
                           'choices': [{'id': 'a',
                                        'label_en': 'They burst, causing the sealing of the underfloor to '
                                                    'fail.',
                                        'label_es': 'Se rompen, provocando que falle el sellado del piso.',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'They strengthen, increasing the suction peak to −C_p = '
                                                    '4.0.',
                                        'label_es': 'Se fortalecen, aumentando el pico de succión a −C_p = '
                                                    '4.0.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'They shift the car into X-Mode automatically.',
                                        'label_es': 'Cambian el coche a Modo X automáticamente.',
                                        'correct': False}],
                           'explain_en': 'The sealing vortex bursts below 19 mm, which destroys the '
                                         'low-pressure zone and triggers the porpoising effect.',
                           'explain_es': 'El vórtice de sellado se rompe por debajo de los 19 mm, lo que '
                                         'destruye la zona de baja presión y dispara el efecto de '
                                         'porpoising.'},
                          {'id': 'p07-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which configuration is specifically designed to shed 38% of '
                                          'aerodynamic drag on straights?',
                           'question_es': '¿Qué configuración está diseñada específicamente para reducir la '
                                          'resistencia aerodinámica en un 38% en las rectas?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Z-Mode with δ_wing = 18°',
                                        'label_es': 'Modo Z con δ_wing = 18°',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Stratford Separation regime',
                                        'label_es': 'El régimen de Separación de Stratford',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'X-Mode with δ_wing = 6°',
                                        'label_es': 'Modo X con δ_wing = 6°',
                                        'correct': True}],
                           'explain_en': 'X-Mode flattens the flaps to 6° to minimize drag and prevent the '
                                         'floor from bottoming out at high speeds.',
                           'explain_es': 'El Modo X aplana los flaps a 6° para minimizar la resistencia y '
                                         'evitar que el piso toque el suelo a altas velocidades.'}]},
 'p08': {'slug': 'p08',
         'folio_id': 'P.08',
         'poe': {'kicker_en': 'Predict Before You Play · Color Shift',
                 'kicker_es': 'Predice Antes de Jugar · Cambio de Color',
                 'question_en': 'If you tilt your viewing angle from 0° to 28° on a 240 nm TiO₂ pearlescent '
                                'finish, what happens to the reflected peak wavelength?',
                 'question_es': 'Si cambias el ángulo de visión de 0° a 28° en un acabado perlado de TiO₂ de '
                                '240 nm, ¿qué pasa con la longitud de onda pico reflejada?',
                 'choices': [{'id': 'a',
                              'label_en': 'It shifts toward the red end of the spectrum',
                              'label_es': 'Se desplaza hacia el rojo del espectro',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It shifts blueward by approximately 10.9 nm',
                              'label_es': 'Se desplaza hacia el azul aproximadamente 10.9 nm',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The color remains constant at 588 nm',
                              'label_es': 'El color se mantiene constante en 588 nm',
                              'correct': False}],
                 'explain_en': 'Increasing the viewing angle θ_i reduces the term √(n_f² − sin²θ_i), which '
                               'shrinks the optical path difference. This causes a blue shift of −10.9 nm at '
                               '28° for a 240 nm film.',
                 'explain_es': 'Al aumentar el ángulo de visión θ_i, el término √(n_f² − sin²θ_i) disminuye, '
                               'lo que reduce la diferencia de camino óptico. Esto provoca un desplazamiento '
                               'hacia el azul de −10.9 nm a 28° para una película de 240 nm.',
                 'try_cta_en': 'Adjust the viewing angle slider in the playground to see this blue shift in '
                               'action.',
                 'try_cta_es': 'Mueve el deslizador del ángulo de visión en el simulador para ver este '
                               'desplazamiento al azul en acción.'},
         'glossary': [{'id': 'optical-path-difference',
                       'symbol': 'Δ_OPD',
                       'term_en': 'Optical Path Difference',
                       'term_es': 'Diferencia de Camino Óptico',
                       'plain_en': 'The extra distance light travels when bouncing off the bottom of a thin '
                                   'film compared to the top.',
                       'plain_es': 'La distancia extra que recorre la luz al rebotar en el fondo de una '
                                   'película delgada en comparación con la superficie.'},
                      {'id': 'refractive-index',
                       'symbol': 'n_f',
                       'term_en': 'Refractive Index',
                       'term_es': 'Índice de Refracción',
                       'plain_en': 'A measure of how much a material slows down light; for TiO₂ in this '
                                   'model, it is 2.45.',
                       'plain_es': 'Una medida de cuánto frena un material la luz; para el TiO₂ en este '
                                   'modelo, es de 2.45.'},
                      {'id': 'color-flop',
                       'symbol': 'Δλ',
                       'term_en': 'Color Flop',
                       'term_es': 'Color Flop (Cambio Gonioaparente)',
                       'plain_en': 'The phenomenon where a surface appears to change color depending on the '
                                   'angle you look at it.',
                       'plain_es': 'El fenómeno donde una superficie parece cambiar de color dependiendo del '
                                   'ángulo desde el cual la veas.'},
                      {'id': 'microfacet-roughness',
                       'symbol': 'α_r',
                       'term_en': 'Microfacet Roughness',
                       'term_es': 'Rugosidad de Microfacetas',
                       'plain_en': "How 'bumpy' a surface is at a microscopic level, determining if light "
                                   'reflects like a mirror or scatters like plaster.',
                       'plain_es': "Qué tan 'rugosa' es una superficie a nivel microscópico, lo que "
                                   'determina si la luz rebota como espejo o se dispersa como el yeso.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Peak Wavelength',
                            'title_es': 'Calcula la Longitud de Onda Pico',
                            'intro_en': 'We use the Bragg interference relation Δ_OPD = m λ to find the '
                                        'reinforced color.',
                            'intro_es': 'Usamos la relación de interferencia de Bragg Δ_OPD = m λ para '
                                        'encontrar el color reforzado.',
                            'step1_label_en': 'Step 1 · Full Example (Normal Incidence)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Incidencia Normal)',
                            'step1_body_en': 'At θ_i = 0°, d = 240 nm, and n_f = 2.45: Δ_OPD = 2 × 240 × '
                                             '√(2.45² − 0) = 480 × 2.45 = 1176 nm. For second order (m = 2), '
                                             'λ_peak = 1176 / 2 = 588 nm.',
                            'step1_body_es': 'Con θ_i = 0°, d = 240 nm y n_f = 2.45: Δ_OPD = 2 × 240 × '
                                             '√(2.45² − 0) = 480 × 2.45 = 1176 nm. Para el segundo orden (m '
                                             '= 2), λ_peak = 1176 / 2 = 588 nm.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (Angular Shift)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Desplazamiento Angular)',
                            'step2_body_en': 'At θ_i = 28°, the system exhibits a blue shift Δλ = −10.9 nm. '
                                             'To find the new peak: λ_new = λ_peak(0°) + Δλ = 588 nm − 10.9 '
                                             'nm = 577.1 nm.',
                            'step2_body_es': 'A 28°, el sistema muestra un desplazamiento al azul Δλ = −10.9 '
                                             'nm. Para hallar el nuevo pico: λ_nuevo = λ_peak(0°) + Δλ = 588 '
                                             'nm − 10.9 nm = 577.1 nm.',
                            'step3_label_en': 'Step 3 · Your Turn (Thickness Change)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Cambio de Espesor)',
                            'step3_question_en': 'If you increase the film thickness (d) from 240 nm to 300 '
                                                 'nm while keeping the angle at 0°, what happens to the peak '
                                                 'wavelength λ?',
                            'step3_question_es': 'Si aumentas el espesor de la película (d) de 240 nm a 300 '
                                                 'nm manteniendo el ángulo en 0°, ¿qué pasa con la longitud '
                                                 'de onda pico λ?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It shifts blueward (shorter λ)',
                                               'label_es': 'Se desplaza al azul (λ más corta)',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It shifts redward (longer λ)',
                                               'label_es': 'Se desplaza al rojo (λ más larga)',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'It remains exactly 588 nm',
                                               'label_es': 'Se queda exactamente en 588 nm',
                                               'correct': False}],
                            'step3_explain_en': 'Since Δ_OPD = 2 d √(n_f² − sin²θ_i), increasing the '
                                                'thickness d directly increases the optical path difference, '
                                                'which results in a longer (redder) peak wavelength.',
                            'step3_explain_es': 'Como Δ_OPD = 2 d √(n_f² − sin²θ_i), aumentar el espesor d '
                                                'incrementa directamente la diferencia de camino óptico, lo '
                                                'que resulta en una longitud de onda pico más larga (más '
                                                'roja).'},
         'micro_checks': [{'id': 'p08-c1',
                           'kicker_en': 'What Breaks If…? · Material Index',
                           'kicker_es': '¿Qué Se Rompe Si…? · Índice del Material',
                           'question_en': 'What would happen to the peak wavelength λ if you replaced TiO₂ '
                                          '(n_f = 2.45) with a material that has a lower refractive index, '
                                          'keeping thickness and angle constant?',
                           'question_es': '¿Qué pasaría con la longitud de onda pico λ si cambiaras el TiO₂ '
                                          '(n_f = 2.45) por un material con un índice de refracción más '
                                          'bajo, manteniendo el espesor y el ángulo constantes?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The peak wavelength would shift blueward',
                                        'label_es': 'La longitud de onda pico se desplazaría al azul',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The peak wavelength would shift redward',
                                        'label_es': 'La longitud de onda pico se desplazaría al rojo',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The color would become angle-invariant',
                                        'label_es': 'El color se volvería invariante al ángulo',
                                        'correct': False}],
                           'explain_en': 'A lower n_f reduces the value of √(n_f² − sin²θ_i), which '
                                         'decreases the optical path difference Δ_OPD and shifts the '
                                         'reinforced wavelength λ toward the blue end.',
                           'explain_es': 'Un n_f más bajo reduce el valor de √(n_f² − sin²θ_i), lo que '
                                         'disminuye la diferencia de camino óptico Δ_OPD y desplaza la '
                                         'longitud de onda λ reforzada hacia el azul.'},
                          {'id': 'p08-c2',
                           'kicker_en': 'What Breaks If…? · Surface Texture',
                           'kicker_es': '¿Qué Se Rompe Si…? · Textura de Superficie',
                           'question_en': "Why does Luis Barragán's mineral lime stucco (α_r = 0.88) avoid "
                                          "the 'color flop' seen in automotive paints (α_r = 0.04)?",
                           'question_es': '¿Por qué el estuco de cal mineral de Luis Barragán (α_r = 0.88) '
                                          "evita el 'color flop' que se ve en las pinturas automotrices (α_r "
                                          '= 0.04)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Because it has a higher refractive index than TiO₂',
                                        'label_es': 'Porque tiene un índice de refracción más alto que el '
                                                    'TiO₂',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Because it uses a thicker film than 240 nm',
                                        'label_es': 'Porque usa una película más gruesa de 240 nm',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Because high microfacet roughness scatters light '
                                                    'uniformly',
                                        'label_es': 'Porque la alta rugosidad de las microfacetas dispersa '
                                                    'la luz uniformemente',
                                        'correct': True}],
                           'explain_en': 'High roughness (α_r = 0.88) creates a Lambertian-like limit where '
                                         'light is scattered in many directions, masking the angle-dependent '
                                         'interference effects seen in smooth, low-roughness surfaces.',
                           'explain_es': 'La alta rugosidad (α_r = 0.88) crea un límite tipo Lambertiano '
                                         'donde la luz se dispersa en muchas direcciones, ocultando los '
                                         'efectos de interferencia dependientes del ángulo que se ven en '
                                         'superficies lisas.'}]},
 'p09': {'slug': 'p09',
         'folio_id': 'P.09',
         'poe': {'kicker_en': 'Predict Before You Play · The Magic Angle',
                 'kicker_es': 'Predice Antes de Jugar · El Ángulo Mágico',
                 'question_en': 'If you increase the voltage on a hanging liquid drop until it just begins '
                                'to spray, what specific geometry will the liquid tip assume?',
                 'question_es': 'Si le subes el voltaje a una gota de líquido colgante hasta que empiece a '
                                'rociar, ¿qué geometría específica tomará la punta del líquido?',
                 'choices': [{'id': 'a',
                              'label_en': 'It remains a perfect sphere',
                              'label_es': 'Se queda como una esfera perfecta',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It forms a cone with a half-angle of 49.3°',
                              'label_es': 'Forma un cono con un semi-ángulo de 49.3°',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It flattens into a thin disk',
                              'label_es': 'Se aplana hasta convertirse en un disco delgado',
                              'correct': False}],
                 'explain_en': 'The balance between Maxwell electrostatic stress and Laplace pressure fixes '
                               'the equilibrium half-angle at 49.3°.',
                 'explain_es': 'El equilibrio entre el estrés electrostático de Maxwell y la presión de '
                               'Laplace fija el semi-ángulo de equilibrio en 49.3°.',
                 'try_cta_en': 'Test this prediction by increasing the voltage in the playground below.',
                 'try_cta_es': 'Prueba esta predicción subiendo el voltaje en el simulador de abajo.'},
         'glossary': [{'id': 'taylor-cone',
                       'symbol': 'θ_T',
                       'term_en': 'Taylor Cone',
                       'term_es': 'Cono de Taylor',
                       'plain_en': 'A conical shape formed when an electric field pulls a liquid drop into a '
                                   'sharp point before it sprays.',
                       'plain_es': 'Una forma cónica que se crea cuando un campo eléctrico jala una gota de '
                                   'líquido hasta formar una punta afilada antes de rociar.'},
                      {'id': 'rayleigh-limit',
                       'symbol': 'q_R',
                       'term_en': 'Rayleigh Limit',
                       'term_es': 'Límite de Rayleigh',
                       'plain_en': 'The maximum amount of electric charge a droplet can hold before the '
                                   'electric repulsion overcomes surface tension and breaks it apart.',
                       'plain_es': 'La cantidad máxima de carga eléctrica que puede soportar una gota antes '
                                   'de que la repulsión eléctrica venza la tensión superficial y la rompa.'},
                      {'id': 'formulation-conductivity',
                       'symbol': 'K',
                       'term_en': 'Formulation Conductivity',
                       'term_es': 'Conductividad de la Formulación',
                       'plain_en': 'A measure of how easily electricity flows through the liquid, which '
                                   'determines how fast charges move to the surface.',
                       'plain_es': 'Una medida de qué tan fácil fluye la electricidad por el líquido, lo que '
                                   'determina qué tan rápido se mueven las cargas hacia la superficie.'},
                      {'id': 'monodisperse-aerosol',
                       'symbol': 'd_drop',
                       'term_en': 'Monodisperse Aerosol',
                       'term_es': 'Aerosol Monodisperso',
                       'plain_en': 'A mist where all the droplets are nearly the same size, rather than a '
                                   'mix of large and small ones.',
                       'plain_es': 'Una niebla donde todas las gotas tienen casi el mismo tamaño, en lugar '
                                   'de ser una mezcla de gotas grandes y chicas.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Analyze Droplet Stability',
                            'title_es': 'Analiza la Estabilidad de la Gota',
                            'intro_en': 'We use the Rayleigh charge ratio q/q_R to determine if a droplet '
                                        'remains intact or undergoes fission.',
                            'intro_es': 'Usamos la relación de carga de Rayleigh q/q_R para determinar si '
                                        'una gota se mantiene intacta o sufre fisión.',
                            'step1_label_en': 'Step 1 · Full Example (Stability Check)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Chequeo de Estabilidad)',
                            'step1_body_en': 'The folio assumes a charge ratio q/q_R = 0.68. Since 0.68 is '
                                             'less than 1.00, the droplet is stable and does not break '
                                             'apart.',
                            'step1_body_es': 'El folio asume una relación de carga q/q_R = 0.68. Como 0.68 '
                                             'es menor que 1.00, la gota es estable y no se rompe.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (Scaling Relation)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Relación de Escalamiento)',
                            'step2_body_en': 'Droplet size scales as d_drop ∝ Q^(1/2) K^(-1/6). If the flow '
                                             'rate Q increases while conductivity K stays constant, the '
                                             'droplet size will increase.',
                            'step2_body_es': 'El tamaño de la gota escala como d_drop ∝ Q^(1/2) K^(-1/6). Si '
                                             'el flujo Q aumenta mientras la conductividad K se mantiene '
                                             'constante, el tamaño de la gota aumentará.',
                            'step3_label_en': 'Step 3 · Your Turn (Boundary Logic)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Lógica de Frontera)',
                            'step3_question_en': 'If the charge ratio q/q_R were to increase from 0.68 to '
                                                 '1.15, what would happen to the droplet?',
                            'step3_question_es': 'Si la relación de carga q/q_R aumentara de 0.68 a 1.15, '
                                                 '¿qué pasaría con la gota?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It would become more stable',
                                               'label_es': 'Se volvería más estable',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It would exceed the Rayleigh limit and undergo '
                                                           'fission',
                                               'label_es': 'Excedería el límite de Rayleigh y sufriría '
                                                           'fisión',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'It would instantly turn into a Taylor cone',
                                               'label_es': 'Se convertiría instantáneamente en un cono de '
                                                           'Taylor',
                                               'correct': False}],
                            'step3_explain_en': 'Any charge ratio q/q_R > 1.00 means the electrostatic '
                                                'repulsion exceeds the surface tension holding the drop '
                                                'together.',
                            'step3_explain_es': 'Cualquier relación de carga q/q_R > 1.00 significa que la '
                                                'repulsión electrostática vence la tensión superficial que '
                                                'mantiene unida a la gota.'},
         'micro_checks': [{'id': 'p09-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the droplet if the charge q exceeds the Rayleigh '
                                          'limit q_R?',
                           'question_es': '¿Qué pasa con la gota si la carga q excede el límite de Rayleigh '
                                          'q_R?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The droplet undergoes fission',
                                        'label_es': 'La gota sufre fisión',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The droplet size decreases to 0.36 μm',
                                        'label_es': 'El tamaño de la gota baja a 0.36 μm',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The Taylor angle shifts to 30°',
                                        'label_es': 'El ángulo de Taylor cambia a 30°',
                                        'correct': False}],
                           'explain_en': 'Exceeding the Rayleigh limit (q/q_R > 1) causes the droplet to '
                                         'break apart due to excessive electric repulsion.',
                           'explain_es': 'Exceder el límite de Rayleigh (q/q_R > 1) provoca que la gota se '
                                         'rompa debido a la excesiva repulsión eléctrica.'},
                          {'id': 'p09-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If you change the volumetric flow rate Q, what happens to the '
                                          'equilibrium Taylor half-angle θ_T?',
                           'question_es': 'Si cambias el flujo volumétrico Q, ¿qué pasa con el semi-ángulo '
                                          'de equilibrio de Taylor θ_T?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It increases proportionally to Q',
                                        'label_es': 'Aumenta proporcionalmente a Q',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It decreases as the jet narrows',
                                        'label_es': 'Disminuye a medida que el chorro se estrecha',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It remains fixed at 49.3°',
                                        'label_es': 'Se mantiene fijo en 49.3°',
                                        'correct': True}],
                           'explain_en': 'The Taylor half-angle is a fixed equilibrium value determined by '
                                         'the balance of stresses, independent of the flow rate.',
                           'explain_es': 'El semi-ángulo de Taylor es un valor de equilibrio fijo '
                                         'determinado por el balance de tensiones, independientemente del '
                                         'flujo.'}]},
 'p10': {'slug': 'p10',
         'folio_id': 'P.10',
         'poe': {'kicker_en': 'Predict Before You Play · Topological Routing',
                 'kicker_es': 'Predice Antes de Jugar · Enrutamiento Topológico',
                 'question_en': 'If you place a defect boulder (σ = 0.3) in a waveguide where |m_T| > |m_P|, '
                                'how will the light behave compared to a standard waveguide?',
                 'question_es': 'Si pones una piedra (defecto σ = 0.3) en una guía de onda donde |m_T| > '
                                '|m_P|, ¿cómo se comportará la luz comparada con una guía estándar?',
                 'choices': [{'id': 'a',
                              'label_en': 'It will reflect backward toward the source.',
                              'label_es': 'Rebotará hacia atrás, regresando a la fuente.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It will glide around the defect with almost no reflection.',
                              'label_es': 'Rodeará el defecto casi sin reflejarse.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It will be completely absorbed by the defect.',
                              'label_es': 'Será absorbida completamente por el defecto.',
                              'correct': False}],
                 'explain_en': 'When |m_T| > |m_P|, the system enters a topological phase with a Chern '
                               'number |C| = 1. This creates chiral edge modes that are immune to '
                               'backscattering, allowing 99.8% forward transmission even with defects.',
                 'explain_es': 'Cuando |m_T| > |m_P|, el sistema entra en una fase topológica con un número '
                               'de Chern |C| = 1. Esto crea modos de borde quirales inmunes al '
                               'retrodispersión, permitiendo una transmisión hacia adelante del 99.8% '
                               'incluso con defectos.',
                 'try_cta_en': 'Drop a boulder in the playground to see if the light detours cleanly!',
                 'try_cta_es': '¡Suelta una piedra en el simulador para ver si la luz la rodea sin '
                               'problemas!'},
         'glossary': [{'id': 'berry-curvature',
                       'symbol': 'Ω_n(k)',
                       'term_en': 'Berry Curvature',
                       'term_es': 'Curvatura de Berry',
                       'plain_en': "A property of the wave's geometry in momentum space that acts like an "
                                   'internal magnetic field, pushing the light in a specific direction.',
                       'plain_es': 'Una propiedad de la geometría de la onda en el espacio de momento que '
                                   'actúa como un campo magnético interno, empujando la luz en una dirección '
                                   'específica.'},
                      {'id': 'chern-number',
                       'symbol': 'C',
                       'term_en': 'Chern Number',
                       'term_es': 'Número de Chern',
                       'plain_en': 'An integer that describes the global topology of the band; if it is '
                                   'non-zero, the material must have conducting states on its edges.',
                       'plain_es': 'Un número entero que describe la topología global de la banda; si no es '
                                   'cero, el material debe tener estados conductores en sus bordes.'},
                      {'id': 'tr-breaking-mass',
                       'symbol': 'm_T',
                       'term_en': 'Time-Reversal Breaking Mass',
                       'term_es': 'Masa de Ruptura de Simetría Temporal',
                       'plain_en': 'A parameter that breaks the symmetry of time-reversal, which is '
                                   'necessary to open the topological bandgap.',
                       'plain_es': 'Un parámetro que rompe la simetría de inversión temporal, lo cual es '
                                   'necesario para abrir la brecha de banda topológica.'},
                      {'id': 'bulk-boundary-correspondence',
                       'symbol': 'Δ_C',
                       'term_en': 'Bulk-Boundary Correspondence',
                       'term_es': 'Correspondencia Bulk-Borde',
                       'plain_en': 'The mathematical rule that links the internal properties of a material '
                                   '(the bulk) to the existence of special states at its surface (the '
                                   'boundary).',
                       'plain_es': 'La regla matemática que vincula las propiedades internas de un material '
                                   '(el bulk) con la existencia de estados especiales en su superficie (el '
                                   'borde).'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Determine the Topological Phase',
                            'title_es': 'Determina la Fase Topológica',
                            'intro_en': 'The topological phase is governed by the relation between the '
                                        'time-reversal breaking mass (m_T) and the inversion mass (m_P).',
                            'intro_es': 'La fase topológica se rige por la relación entre la masa de ruptura '
                                        'de simetría temporal (m_T) y la masa de inversión (m_P).',
                            'step1_label_en': 'Step 1 · Full Example (Topological)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Topológico)',
                            'step1_body_en': 'Given m_T = 0.55 and m_P = 0.25. We check the condition |m_T| '
                                             '> |m_P|. Since 0.55 > 0.25, the condition is met. The Chern '
                                             'number |C| = 1, and the system is in a topological phase.',
                            'step1_body_es': 'Dados m_T = 0.55 y m_P = 0.25. Revisamos la condición |m_T| > '
                                             '|m_P|. Como 0.55 > 0.25, se cumple la condición. El número de '
                                             'Chern |C| = 1 y el sistema está en una fase topológica.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (Trivial)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Trivial)',
                            'step2_body_en': 'Given m_T = 0.10 and m_P = 0.25. We check the condition |m_T| '
                                             '> |m_P|. Since 0.10 is NOT greater than 0.25, the condition '
                                             'fails. The Chern number C = 0, meaning the system is in a '
                                             'trivial phase.',
                            'step2_body_es': 'Dados m_T = 0.10 y m_P = 0.25. Revisamos la condición |m_T| > '
                                             '|m_P|. Como 0.10 NO es mayor que 0.25, la condición falla. El '
                                             'número de Chern C = 0, lo que significa que el sistema está en '
                                             'una fase trivial.',
                            'step3_label_en': 'Step 3 · Your Turn (Analysis)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Análisis)',
                            'step3_question_en': 'If you increase the time-reversal breaking mass to m_T = '
                                                 '0.80 while keeping m_P = 0.25, what is the resulting '
                                                 'topological state?',
                            'step3_question_es': 'Si aumentas la masa de ruptura de simetría temporal a m_T '
                                                 '= 0.80 manteniendo m_P = 0.25, ¿cuál es el estado '
                                                 'topológico resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Trivial phase (C = 0)',
                                               'label_es': 'Fase trivial (C = 0)',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'Unstable phase',
                                               'label_es': 'Fase inestable',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'Topological phase (|C| = 1)',
                                               'label_es': 'Fase topológica (|C| = 1)',
                                               'correct': True}],
                            'step3_explain_en': 'Because |0.80| > |0.25|, the condition for a non-zero Chern '
                                                'number is satisfied, placing the system in the topological '
                                                'regime.',
                            'step3_explain_es': 'Debido a que |0.80| > |0.25|, se cumple la condición para '
                                                'un número de Chern distinto de cero, situando al sistema en '
                                                'el régimen topológico.'},
         'micro_checks': [{'id': 'p10-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the edge wave transmission if m_T is decreased '
                                          'until it is smaller than m_P?',
                           'question_es': '¿Qué pasa con la transmisión de la onda de borde si m_T disminuye '
                                          'hasta ser menor que m_P?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The wave continues to glide around defects.',
                                        'label_es': 'La onda sigue rodeando los defectos.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The topological protection vanishes and backscattering '
                                                    'occurs.',
                                        'label_es': 'La protección topológica desaparece y ocurre la '
                                                    'retrodispersión.',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The relative bandgap increases to 20%.',
                                        'label_es': 'La brecha de banda relativa aumenta al 20%.',
                                        'correct': False}],
                           'explain_en': 'The condition |m_T| > |m_P| is required for |C| = 1. If |m_T| < '
                                         '|m_P|, the Chern number becomes 0, and the edge modes are no '
                                         'longer protected from reflecting off defects.',
                           'explain_es': 'Se requiere la condición |m_T| > |m_P| para que |C| = 1. Si |m_T| '
                                         '< |m_P|, el número de Chern se vuelve 0 y los modos de borde ya no '
                                         'están protegidos contra la reflexión en los defectos.'},
                          {'id': 'p10-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'According to the illustrative model, what is the forward '
                                          'transmission (T_forward) when the system is topological and the '
                                          'defect perturbation is σ = 0.30?',
                           'question_es': 'Según el modelo ilustrativo, ¿cuál es la transmisión hacia '
                                          'adelante (T_forward) cuando el sistema es topológico y la '
                                          'perturbación del defecto es σ = 0.30?',
                           'choices': [{'id': 'a',
                                        'label_en': '14.2%',
                                        'label_es': '14.2%',
                                        'correct': False},
                                       {'id': 'b', 'label_en': '99.8%', 'label_es': '99.8%', 'correct': True},
                                       {'id': 'c',
                                        'label_en': '55.0%',
                                        'label_es': '55.0%',
                                        'correct': False}],
                           'explain_en': 'The folio benchmarks specify that for the illustrative model with '
                                         'σ_def = 0.30, the forward transmission is 99.8%.',
                           'explain_es': 'Los puntos de referencia del folio especifican que para el modelo '
                                         'ilustrativo con σ_def = 0.30, la transmisión hacia adelante es del '
                                         '99.8%.'}]},
 'p11': {'slug': 'p11',
         'folio_id': 'P.11',
         'poe': {'kicker_en': 'Predict Before You Play · Error Suppression',
                 'kicker_es': 'Predice Antes de Jugar · Supresión de Errores',
                 'question_en': 'If you increase the surface-code distance d while keeping the physical '
                                'error rate p constant, what happens to the logical error rate p_L?',
                 'question_es': 'Si aumentas la distancia del código d mientras mantienes constante la tasa '
                                'de error físico p, ¿qué pasa con la tasa de error lógico p_L?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases linearly',
                              'label_es': 'Aumenta de forma lineal',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases exponentially',
                              'label_es': 'Disminuye exponencialmente',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant',
                              'label_es': 'Se mantiene constante',
                              'correct': False}],
                 'explain_en': 'The formula p_L ≈ 0.03 (p / p_th)^((d+1)/2) shows that as d increases, the '
                               'ratio (p/p_th) is raised to a higher power. Since p is below the threshold '
                               'p_th, this results in an exponential drop in the logical error rate.',
                 'explain_es': 'La fórmula p_L ≈ 0.03 (p / p_th)^((d+1)/2) muestra que al aumentar d, la '
                               'razón (p/p_th) se eleva a una potencia mayor. Como p está por debajo del '
                               'umbral p_th, esto provoca que la tasa de error lógico caiga '
                               'exponencialmente.',
                 'try_cta_en': 'Test this by adjusting the distance slider in the playground below.',
                 'try_cta_es': 'Prueba esto ajustando el deslizador de distancia en el simulador de abajo.'},
         'glossary': [{'id': 'surface-code-distance',
                       'symbol': 'd',
                       'term_en': 'Surface-Code Distance',
                       'term_es': 'Distancia del Código de Superficie',
                       'plain_en': 'The number of physical qubits along one edge of the code lattice; a '
                                   'larger distance provides more protection against errors.',
                       'plain_es': 'Es el número de qubits físicos a lo largo de un borde de la red del '
                                   'código; a mayor distancia, más protección tienes contra errores.'},
                      {'id': 'physical-error-rate',
                       'symbol': 'p_phys',
                       'term_en': 'Physical Error Rate',
                       'term_es': 'Tasa de Error Físico',
                       'plain_en': 'The probability that a single quantum operation or qubit fails during a '
                                   'cycle.',
                       'plain_es': 'Es la probabilidad de que una sola operación cuántica o un qubit falle '
                                   'durante un ciclo.'},
                      {'id': 'stabilizer-parity-check',
                       'symbol': 'A_s, B_p',
                       'term_en': 'Stabilizer Parity Check',
                       'term_es': 'Chequeo de Paridad del Estabilizador',
                       'plain_en': 'A measurement that detects if neighboring qubits are in harmony without '
                                   'destroying the overall quantum state.',
                       'plain_es': 'Es una medición que detecta si los qubits vecinos están en armonía sin '
                                   'destruir el estado cuántico general.'},
                      {'id': 'chemical-accuracy',
                       'symbol': 'ΔE ≤ 1.0 kcal/mol',
                       'term_en': 'Chemical Accuracy',
                       'term_es': 'Precisión Química',
                       'plain_en': 'The energy precision threshold required to reliably predict chemical '
                                   'reaction rates and stability.',
                       'plain_es': 'Es el umbral de precisión energética necesario para predecir con '
                                   'confianza la estabilidad y velocidad de las reacciones químicas.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Logical Error Rate',
                            'title_es': 'Calcula la Tasa de Error Lógico',
                            'intro_en': 'The logical error rate p_L is governed by the ratio of physical '
                                        'error p to the threshold p_th = 0.01.',
                            'intro_es': 'La tasa de error lógico p_L se rige por la razón entre el error '
                                        'físico p y el umbral p_th = 0.01.',
                            'step1_label_en': 'Step 1 · Full Example (d = 27)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (d = 27)',
                            'step1_body_en': 'Given p = 0.001 and p_th = 0.01, the ratio is 0.1. For d = 27, '
                                             'p_L = 0.03 × (0.1)^((27+1)/2) = 0.03 × (0.1)^14 = 3.0 × 10⁻¹⁶.',
                            'step1_body_es': 'Si p = 0.001 y p_th = 0.01, la razón es 0.1. Para d = 27, p_L '
                                             '= 0.03 × (0.1)^((27+1)/2) = 0.03 × (0.1)^14 = 3.0 × 10⁻¹⁶.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (d = 29)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (d = 29)',
                            'step2_body_en': 'Using the same p = 0.001, increasing d to 29 changes the '
                                             'exponent to (29+1)/2 = 15. Thus, p_L = 0.03 × (0.1)^15 = 3.0 × '
                                             '10⁻¹⁷.',
                            'step2_body_es': 'Usando el mismo p = 0.001, aumentar d a 29 cambia el exponente '
                                             'a (29+1)/2 = 15. Por lo tanto, p_L = 0.03 × (0.1)^15 = 3.0 × '
                                             '10⁻¹⁷.',
                            'step3_label_en': 'Step 3 · Your Turn (d = 31)',
                            'step3_label_es': 'Paso 3 · Tu Turno (d = 31)',
                            'step3_question_en': 'If you increase the distance to d = 31 while keeping p = '
                                                 '0.001, what is the new logical error rate p_L?',
                            'step3_question_es': 'Si aumentas la distancia a d = 31 manteniendo p = 0.001, '
                                                 '¿cuál es la nueva tasa de error lógico p_L?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '3.0 × 10⁻¹⁸',
                                               'label_es': '3.0 × 10⁻¹⁸',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '3.0 × 10⁻¹⁶',
                                               'label_es': '3.0 × 10⁻¹⁶',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '3.0 × 10⁻¹⁵',
                                               'label_es': '3.0 × 10⁻¹⁵',
                                               'correct': False}],
                            'step3_explain_en': 'Increasing d by 2 increases the exponent by 1, which '
                                                'multiplies the previous result by the ratio (p/p_th) = 0.1, '
                                                'moving the decimal one place further.',
                            'step3_explain_es': 'Aumentar d en 2 incrementa el exponente en 1, lo que '
                                                'multiplica el resultado anterior por la razón (p/p_th) = '
                                                '0.1, moviendo el decimal un lugar más.'},
         'micro_checks': [{'id': 'p11-c1',
                           'kicker_en': 'What Breaks If…? · Threshold Breach',
                           'kicker_es': '¿Qué Se Rompe Si…? · Ruptura del Umbral',
                           'question_en': 'What happens to the logical error rate p_L if the physical error '
                                          'p rises to 0.02, exceeding the threshold p_th = 0.01?',
                           'question_es': '¿Qué pasa con la tasa de error lógico p_L si el error físico p '
                                          'sube a 0.02, superando el umbral p_th = 0.01?',
                           'choices': [{'id': 'a',
                                        'label_en': 'p_L decreases as d increases',
                                        'label_es': 'p_L disminuye conforme d aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'p_L remains constant',
                                        'label_es': 'p_L se mantiene constante',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'p_L increases as d increases',
                                        'label_es': 'p_L aumenta conforme d aumenta',
                                        'correct': True}],
                           'explain_en': 'When p > p_th, the ratio (p/p_th) is greater than 1. Raising a '
                                         'number greater than 1 to a higher power (increasing d) causes the '
                                         'result to grow rather than shrink.',
                           'explain_es': 'Cuando p > p_th, la razón (p/p_th) es mayor que 1. Elevar un '
                                         'número mayor que 1 a una potencia más alta (aumentar d) hace que '
                                         'el resultado crezca en lugar de disminuir.'},
                          {'id': 'p11-c2',
                           'kicker_en': 'What Breaks If…? · Qubit Footprint',
                           'kicker_es': '¿Qué Se Rompe Si…? · Huella de Qubits',
                           'question_en': 'For a surface code with distance d = 27, how many physical qubits '
                                          'are required per logical qubit?',
                           'question_es': 'Para un código de superficie con distancia d = 27, ¿cuántos '
                                          'qubits físicos se requieren por cada qubit lógico?',
                           'choices': [{'id': 'a', 'label_en': '729', 'label_es': '729', 'correct': False},
                                       {'id': 'b', 'label_en': '1,458', 'label_es': '1,458', 'correct': True},
                                       {'id': 'c',
                                        'label_en': '2,187',
                                        'label_es': '2,187',
                                        'correct': False}],
                           'explain_en': 'The physical qubit footprint is calculated as 2d². For d = 27, '
                                         'this is 2 × 27² = 2 × 729 = 1,458.',
                           'explain_es': 'La huella de qubits físicos se calcula como 2d². Para d = 27, esto '
                                         'es 2 × 27² = 2 × 729 = 1,458.'}]},
 'p12': {'slug': 'p12',
         'folio_id': 'P.12',
         'poe': {'kicker_en': 'Predict Before You Play · Convergence Scaling',
                 'kicker_es': 'Predice Antes de Jugar · Escalamiento de Convergencia',
                 'question_en': 'If you increase the value of −log10 Kn from 4.0 to 5.0 in the simulator, '
                                'what happens to the Hydrodynamic Convergence Error?',
                 'question_es': 'Si subes el valor de −log10 Kn de 4.0 a 5.0 en el simulador, ¿qué pasa con '
                                'el Error de Convergencia Hidrodinámica?',
                 'choices': [{'id': 'a',
                              'label_en': 'The error increases',
                              'label_es': 'El error aumenta',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The error decreases',
                              'label_es': 'El error disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The error remains constant',
                              'label_es': 'El error se queda igual',
                              'correct': False}],
                 'explain_en': 'The folio defines the convergence error as O(Kn). Increasing −log10 Kn means '
                               'the Knudsen number Kn becomes smaller, which directly reduces the error.',
                 'explain_es': 'El folio define el error de convergencia como O(Kn). Aumentar −log10 Kn '
                               'significa que el número de Knudsen Kn se vuelve más pequeño, lo que reduce '
                               'directamente el error.',
                 'try_cta_en': 'Adjust the Knudsen slider in the playground to see the error scale in real '
                               'time.',
                 'try_cta_es': 'Mueve el deslizador de Knudsen en el simulador para ver cómo escala el error '
                               'en tiempo real.'},
         'glossary': [{'id': 'q-tur',
                       'symbol': 'Q_TUR',
                       'term_en': 'Thermodynamic Uncertainty Relation',
                       'term_es': 'Relación de Incertidumbre Termodinámica',
                       'plain_en': 'A limit that relates the precision of a current to the entropy produced '
                                   'in a steady-state system.',
                       'plain_es': 'Un límite que relaciona la precisión de una corriente con la entropía '
                                   'producida en un sistema en estado estacionario.'},
                      {'id': 'knudsen-number',
                       'symbol': 'Kn',
                       'term_en': 'Knudsen Number',
                       'term_es': 'Número de Knudsen',
                       'plain_en': 'A dimensionless number representing the ratio of the molecular mean free '
                                   'path to a physical length scale.',
                       'plain_es': 'Un número adimensional que representa la razón entre el camino libre '
                                   'medio molecular y una escala de longitud física.'},
                      {'id': 'viscous-entropy',
                       'symbol': 'σ_visc',
                       'term_en': 'Viscous Entropy Production',
                       'term_es': 'Producción de Entropía Viscosa',
                       'plain_en': 'The rate at which entropy is generated due to internal friction '
                                   '(viscosity) in a fluid.',
                       'plain_es': 'La velocidad a la que se genera entropía debido a la fricción interna '
                                   '(viscosidad) en un fluido.'},
                      {'id': 'boltzmann-grad',
                       'symbol': 'N ε^(d−1) = 1/Kn',
                       'term_en': 'Boltzmann-Grad Scaling',
                       'term_es': 'Escalamiento de Boltzmann-Grad',
                       'plain_en': 'A specific mathematical limit where the number of particles increases '
                                   'while their size decreases to keep collisions consistent.',
                       'plain_es': 'Un límite matemático específico donde el número de partículas aumenta '
                                   'mientras su tamaño disminuye para mantener las colisiones constantes.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Convergence Error',
                            'title_es': 'Calcula el Error de Convergencia',
                            'intro_en': 'The convergence error follows the model scaling O(Kn), where Kn = '
                                        '10^(−log10 Kn).',
                            'intro_es': 'El error de convergencia sigue el escalamiento del modelo O(Kn), '
                                        'donde Kn = 10^(−log10 Kn).',
                            'step1_label_en': 'Step 1 · Full Example (Kn = 10⁻⁴)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Kn = 10⁻⁴)',
                            'step1_body_en': 'Given −log10 Kn = 4.0, then Kn = 10⁻⁴. The convergence error '
                                             'is O(Kn), resulting in 1.0 × 10⁻⁴.',
                            'step1_body_es': 'Si −log10 Kn = 4.0, entonces Kn = 10⁻⁴. El error de '
                                             'convergencia es O(Kn), resultando en 1.0 × 10⁻⁴.',
                            'step2_label_en': 'Step 2 · Partial Scaffold (Kn = 10⁻⁵)',
                            'step2_label_es': 'Paso 2 · Andamiaje Parcial (Kn = 10⁻⁵)',
                            'step2_body_en': 'If you set −log10 Kn = 5.0, then Kn = 10⁻⁵. Following the '
                                             'O(Kn) scaling, the error becomes 1.0 × 10⁻⁵.',
                            'step2_body_es': 'Si ajustas −log10 Kn = 5.0, entonces Kn = 10⁻⁵. Siguiendo el '
                                             'escalamiento O(Kn), el error se convierte en 1.0 × 10⁻⁵.',
                            'step3_label_en': 'Step 3 · Your Turn (Kn = 10⁻³)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Kn = 10⁻³)',
                            'step3_question_en': 'If the slider is set to −log10 Kn = 3.0, what is the '
                                                 'resulting Hydrodynamic Convergence Error?',
                            'step3_question_es': 'Si el deslizador está en −log10 Kn = 3.0, ¿cuál es el '
                                                 'Error de Convergencia Hidrodinámica resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '1.0 × 10⁻³',
                                               'label_es': '1.0 × 10⁻³',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '1.0 × 10⁻⁴',
                                               'label_es': '1.0 × 10⁻⁴',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '1.0 × 10⁻⁵',
                                               'label_es': '1.0 × 10⁻⁵',
                                               'correct': False}],
                            'step3_explain_en': 'A −log10 Kn of 3.0 corresponds to Kn = 10⁻³, and since the '
                                                'error is O(Kn), the result is 1.0 × 10⁻³.',
                            'step3_explain_es': 'Un −log10 Kn de 3.0 equivale a Kn = 10⁻³, y como el error '
                                                'es O(Kn), el resultado es 1.0 × 10⁻³.'},
         'micro_checks': [{'id': 'p12-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What is the consequence if a system reports a TUR value of Q_TUR '
                                          '< 2?',
                           'question_es': '¿Qué pasa si un sistema reporta un valor de TUR de Q_TUR < 2?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The fluid becomes a superfluid',
                                        'label_es': 'El fluido se vuelve un superfluido',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Boltzmann-Grad scaling fails',
                                        'label_es': 'El escalamiento de Boltzmann-Grad falla',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It violates the Barato-Seifert TUR for NESS Markovian '
                                                    'jump networks',
                                        'label_es': 'Viola la TUR de Barato-Seifert para redes de saltos '
                                                    'Markovianos NESS',
                                        'correct': True}],
                           'explain_en': 'The Barato-Seifert TUR explicitly requires Q_TUR ≥ 2 within the '
                                         'scope of time-homogeneous NESS Markovian jump networks.',
                           'explain_es': 'La TUR de Barato-Seifert exige explícitamente que Q_TUR ≥ 2 dentro '
                                         'del alcance de las redes de saltos Markovianos NESS homogéneos en '
                                         'el tiempo.'},
                          {'id': 'p12-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If the viscosity coefficient μ were negative, which folio rule '
                                          'would be violated?',
                           'question_es': 'Si el coeficiente de viscosidad μ fuera negativo, ¿qué regla del '
                                          'folio se rompería?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The requirement that σ_visc ≥ 0',
                                        'label_es': 'El requisito de que σ_visc ≥ 0',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The Boltzmann-Grad scaling N ε^(d−1) = 1/Kn',
                                        'label_es': 'El escalamiento de Boltzmann-Grad N ε^(d−1) = 1/Kn',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The convergence to the Maxwellian distribution',
                                        'label_es': 'La convergencia a la distribución de Maxwell',
                                        'correct': False}],
                           'explain_en': 'The Chapman-Enskog viscous entropy production is defined as σ_visc '
                                         '= (2μ/T) S_ij S_ij; if μ < 0, the production becomes negative, '
                                         'violating the second law of thermodynamics.',
                           'explain_es': 'La producción de entropía viscosa de Chapman-Enskog se define como '
                                         'σ_visc = (2μ/T) S_ij S_ij; si μ < 0, la producción se vuelve '
                                         'negativa, violando la segunda ley de la termodinámica.'}]}}
