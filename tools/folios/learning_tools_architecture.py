#!/usr/bin/env python3
"""Law 25 Cognitive-Science Learning Tools metadata (LEARNING_TOOLS_ARCHITECTURE)."""
from __future__ import annotations

LEARNING_TOOLS_ARCHITECTURE: dict[str, dict] = {'a01': {'slug': 'a01',
         'folio_id': 'A.01',
         'poe': {'kicker_en': 'Predict Before You Play · Thrust Dynamics',
                 'kicker_es': 'Predice Antes de Jugar · Dinámica del Empuje',
                 'question_en': 'If you increase the Vault Crown Rise (f) while keeping the span and load '
                                'constant, what happens to the Horizontal Thrust (H)?',
                 'question_es': 'Si aumentas la Flecha de la Bóveda (f) manteniendo constantes el claro y la '
                                'carga, ¿qué pasa con el Empuje Horizontal (H)?',
                 'choices': [{'id': 'a',
                              'label_en': 'The thrust (H) increases',
                              'label_es': 'El empuje (H) aumenta',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The thrust (H) decreases',
                              'label_es': 'El empuje (H) disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The thrust (H) remains unchanged',
                              'label_es': 'El empuje (H) no cambia',
                              'correct': False}],
                 'explain_en': 'According to the formula H = qL² / (8f), the thrust is inversely '
                               'proportional to the rise. Increasing the denominator (f) results in a lower '
                               'horizontal force.',
                 'explain_es': 'Según la fórmula H = qL² / (8f), el empuje es inversamente proporcional a la '
                               'flecha. Al aumentar el denominador (f), la fuerza horizontal resultante es '
                               'menor.',
                 'try_cta_en': 'Adjust the rise slider in the playground to see the Horizontal Thrust '
                               'readout drop.',
                 'try_cta_es': 'Mueve el deslizador de la flecha en el simulador para ver cómo baja el valor '
                               'del Empuje Horizontal.'},
         'glossary': [{'id': 'horizontal-thrust',
                       'symbol': 'H',
                       'term_en': 'Horizontal Thrust',
                       'term_es': 'Empuje Horizontal',
                       'plain_en': 'The outward force that pushes the base of an arch apart, which must be '
                                   'resisted by abutments or ties.',
                       'plain_es': 'La fuerza hacia afuera que intenta separar la base de un arco y que debe '
                                   'ser resistida por los estribos o tirantes.'},
                      {'id': 'middle-third-rule',
                       'symbol': '|e| ≤ t/6',
                       'term_en': 'Middle-Third Rule',
                       'term_es': 'Regla del Tercio Medio',
                       'plain_en': 'A geometric guideline stating that the thrust line must stay within the '
                                   'central third of the masonry thickness to avoid tension.',
                       'plain_es': 'Una guía geométrica que indica que la línea de empuje debe quedarse en '
                                   'el tercio central del espesor del muro para evitar tensiones.'},
                      {'id': 'eccentricity',
                       'symbol': 'e',
                       'term_en': 'Eccentricity',
                       'term_es': 'Excentricidad',
                       'plain_en': 'The distance between the actual path of the thrust line and the center '
                                   'line of the structural element.',
                       'plain_es': 'La distancia entre la trayectoria real de la línea de empuje y la línea '
                                   'central del elemento estructural.'},
                      {'id': 'funicular-surface',
                       'symbol': 'funicular',
                       'term_en': 'Funicular Surface',
                       'term_es': 'Superficie Funicular',
                       'plain_en': 'The ideal shape that a structure takes to carry loads purely in '
                                   'compression, mirroring the shape of a hanging chain.',
                       'plain_es': 'La forma ideal que toma una estructura para cargar pesos solo a '
                                   'compresión, imitando la forma de una cadena colgante.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Thrust and Stability',
                            'title_es': 'Calcula el Empuje y la Estabilidad',
                            'intro_en': 'This example uses the governing relation H = qL² / (8f) and the '
                                        'geometric factor SF = t / (2|e|).',
                            'intro_es': 'Este ejemplo usa la relación H = qL² / (8f) y el factor geométrico '
                                        'SF = t / (2|e|).',
                            'step1_label_en': 'Step 1 · Full Example (Thrust)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Empuje)',
                            'step1_body_en': 'Given q = 24 kN/m, L = 18 m, and f = 4.5 m: H = (24 × 18²) / '
                                             '(8 × 4.5) = (24 × 324) / 36 = 7776 / 36 = 216.0 kN.',
                            'step1_body_es': 'Dados q = 24 kN/m, L = 18 m y f = 4.5 m: H = (24 × 18²) / (8 × '
                                             '4.5) = (24 × 324) / 36 = 7776 / 36 = 216.0 kN.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Stability)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Estabilidad)',
                            'step2_body_en': 'With thickness t = 600 mm and offset e = 32 mm, the geometric '
                                             'factor is SF = 600 / (2 × 32) = 600 / 64 = 9.38. Since 9.38 ≥ '
                                             '3.00, it is inside the middle third.',
                            'step2_body_es': 'Con un espesor t = 600 mm y un desplazamiento e = 32 mm, el '
                                             'factor geométrico es SF = 600 / (2 × 32) = 600 / 64 = 9.38. '
                                             'Como 9.38 ≥ 3.00, está dentro del tercio medio.',
                            'step3_label_en': 'Step 3 · Your Turn (Limit Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Chequeo de Límite)',
                            'step3_question_en': 'If the eccentricity (e) increases to the exact limit of '
                                                 'the middle-third rule (100 mm) for a 600 mm vault, what is '
                                                 'the resulting SF?',
                            'step3_question_es': 'Si la excentricidad (e) aumenta hasta el límite exacto de '
                                                 'la regla del tercio medio (100 mm) para una bóveda de 600 '
                                                 'mm, ¿cuál es el SF resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '3.00',
                                               'label_es': '3.00',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '6.00',
                                               'label_es': '6.00',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '1.00',
                                               'label_es': '1.00',
                                               'correct': False}],
                            'step3_explain_en': 'Using the formula SF = t / (2|e|), we calculate 600 / (2 × '
                                                '100) = 600 / 200 = 3.00.',
                            'step3_explain_es': 'Usando la fórmula SF = t / (2|e|), calculamos 600 / (2 × '
                                                '100) = 600 / 200 = 3.00.'},
         'micro_checks': [{'id': 'a01-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the stability of the vault if the eccentricity '
                                          '(e) is increased to 120 mm?',
                           'question_es': '¿Qué pasa con la estabilidad de la bóveda si la excentricidad (e) '
                                          'aumenta a 120 mm?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It remains inside the middle third',
                                        'label_es': 'Se mantiene dentro del tercio medio',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It moves outside the middle third',
                                        'label_es': 'Se sale del tercio medio',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The SF increases to 12.00',
                                        'label_es': 'El SF aumenta a 12.00',
                                        'correct': False}],
                           'explain_en': 'The middle-third limit for a 600 mm vault is t/6 = 100 mm. An '
                                         'eccentricity of 120 mm exceeds this limit.',
                           'explain_es': 'El límite del tercio medio para una bóveda de 600 mm es t/6 = 100 '
                                         'mm. Una excentricidad de 120 mm supera este límite.'},
                          {'id': 'a01-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which of these is a fixed illustrative value in the folio and NOT '
                                          'affected by the sliders?',
                           'question_es': '¿Cuál de estos es un valor ilustrativo fijo en el folio y NO se '
                                          've afectado por los deslizadores?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The Thermal Node temperature (T_si)',
                                        'label_es': 'La temperatura del Nodo Térmico (T_si)',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The Horizontal Thrust (H)',
                                        'label_es': 'El Empuje Horizontal (H)',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The Geometric Factor (SF)',
                                        'label_es': 'El Factor Geométrico (SF)',
                                        'correct': False}],
                           'explain_en': 'Readout 4 (T_si = 16.4 °C) is fixed text used for illustration and '
                                         'is not recomputed by the sliders.',
                           'explain_es': 'La lectura 4 (T_si = 16.4 °C) es un texto fijo usado para '
                                         'ilustración y no se recalcula con los deslizadores.'}]},
 'a02': {'slug': 'a02',
         'folio_id': 'A.02',
         'poe': {'kicker_en': 'Predict Before You Play · Lap Moments',
                 'kicker_es': 'Predice Antes de Jugar · Momentos de Solape',
                 'question_en': 'If you keep the shear force (V_lap) constant but increase the engagement '
                                'ratio (λ) from 0.25 to 0.35, what happens to the induced bending moment '
                                '(M_lap)?',
                 'question_es': '¿Qué pasa con el momento flector inducido (M_lap) si mantienes la fuerza '
                                'cortante (V_lap) constante pero aumentas la relación de enganche (λ) de '
                                '0.25 a 0.35?',
                 'choices': [{'id': 'a',
                              'label_en': 'It decreases',
                              'label_es': 'Disminuye',
                              'correct': False},
                             {'id': 'b', 'label_en': 'It increases', 'label_es': 'Aumenta', 'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains unchanged',
                              'label_es': 'Se mantiene igual',
                              'correct': False}],
                 'explain_en': 'The formula M_lap = V_lap a (1 − λ) shows that as λ increases (up to 0.5), '
                               'the lever arm a grows faster than the (1 − λ) term shrinks.',
                 'explain_es': 'La fórmula M_lap = V_lap a (1 − λ) muestra que mientras λ aumente (hasta '
                               '0.5), el brazo de palanca a crece más rápido de lo que el término (1 − λ) '
                               'disminuye.',
                 'try_cta_en': 'Test this prediction by adjusting the engagement ratio slider in the '
                               'playground below.',
                 'try_cta_es': 'Prueba esta predicción ajustando el deslizador de la relación de enganche en '
                               'el simulador de abajo.'},
         'glossary': [{'id': 'reciprocal-frame',
                       'symbol': 'Nexorade',
                       'term_en': 'Reciprocal Frame',
                       'term_es': 'Marco Recíproco',
                       'plain_en': 'A structure where each beam rests on the next in a closed loop, allowing '
                                   'the system to support itself without a central column.',
                       'plain_es': 'Una estructura donde cada viga se apoya en la siguiente en un ciclo '
                                   'cerrado, permitiendo que el sistema se sostenga solo sin columnas '
                                   'centrales.'},
                      {'id': 'engagement-ratio',
                       'symbol': 'λ',
                       'term_en': 'Engagement Ratio',
                       'term_es': 'Relación de Enganche',
                       'plain_en': 'The fraction of the total beam length that overlaps with its neighbor.',
                       'plain_es': 'La fracción de la longitud total de la viga que se solapa con la viga '
                                   'vecina.'},
                      {'id': 'lap-moment',
                       'symbol': 'M_lap',
                       'term_en': 'Lap Moment',
                       'term_es': 'Momento de Solape',
                       'plain_en': 'The bending force created at the joint where two beams overlap, acting '
                                   'like a lever.',
                       'plain_es': 'La fuerza de flexión que se crea en la unión donde dos vigas se solapan, '
                                   'funcionando como una palanca.'},
                      {'id': 'shear-block-joinery',
                       'symbol': '1:5 Block',
                       'term_en': 'Shear-Block Joinery',
                       'term_es': 'Uniones de Bloque de Cortante',
                       'plain_en': 'A conceptual method of using small blocks and dowels to prevent beams '
                                   'from sliding past each other.',
                       'plain_es': 'Un método conceptual que usa bloques pequeños y pernos para evitar que '
                                   'las vigas se deslicen una sobre otra.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Lap Moment',
                            'title_es': 'Calcula el Momento de Solape',
                            'intro_en': 'Use the relation M_lap = V_lap a (1 − λ) where a = λL and L = 1.493 '
                                        'm.',
                            'intro_es': 'Usa la relación M_lap = V_lap a (1 − λ) donde a = λL y L = 1.493 m.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'Given L = 1.493 m, λ = 0.25, and V_lap = 18.4 kN: First, find '
                                             'a = 0.25 × 1.493 = 0.373 m. Then, M_lap = 18.4 × 0.373 × (1 − '
                                             '0.25) = 5.15 kN·m.',
                            'step1_body_es': 'Dados L = 1.493 m, λ = 0.25 y V_lap = 18.4 kN: Primero, '
                                             'calcula a = 0.25 × 1.493 = 0.373 m. Luego, M_lap = 18.4 × '
                                             '0.373 × (1 − 0.25) = 5.15 kN·m.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Shifted Ratio)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Cambio de Ratio)',
                            'step2_body_en': 'Given L = 1.493 m, λ = 0.30, and V_lap = 20 kN: First, find a '
                                             '= 0.30 × 1.493 = 0.448 m. Now calculate M_lap = 20 × 0.448 × '
                                             '(1 − 0.30) = 6.27 kN·m.',
                            'step2_body_es': 'Dados L = 1.493 m, λ = 0.30 y V_lap = 20 kN: Primero, calcula '
                                             'a = 0.30 × 1.493 = 0.448 m. Ahora calcula M_lap = 20 × 0.448 × '
                                             '(1 − 0.30) = 6.27 kN·m.',
                            'step3_label_en': 'Step 3 · Your Turn (Force Increase)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Aumento de Fuerza)',
                            'step3_question_en': 'If you return to the baseline (L = 1.493 m, λ = 0.25) but '
                                                 'increase the shear force V_lap to 30 kN, what happens to '
                                                 'the bending moment M_lap?',
                            'step3_question_es': 'Si regresas a la base (L = 1.493 m, λ = 0.25) pero '
                                                 'aumentas la fuerza cortante V_lap a 30 kN, ¿qué pasa con '
                                                 'el momento flector M_lap?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It increases',
                                               'label_es': 'Aumenta',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It decreases',
                                               'label_es': 'Disminuye',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It stays at 5.15 kN·m',
                                               'label_es': 'Se queda en 5.15 kN·m',
                                               'correct': False}],
                            'step3_explain_en': 'Since V_lap is a direct multiplier in the equation, any '
                                                'increase in shear force linearly increases the resulting '
                                                'bending moment.',
                            'step3_explain_es': 'Como V_lap es un multiplicador directo en la ecuación, '
                                                'cualquier aumento en la fuerza cortante incrementa '
                                                'linealmente el momento flector resultante.'},
         'micro_checks': [{'id': 'a02-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the bending moment M_lap if the engagement ratio '
                                          'λ is reduced to 0?',
                           'question_es': '¿Qué pasa con el momento flector M_lap si la relación de enganche '
                                          'λ se reduce a 0?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It reaches its maximum value',
                                        'label_es': 'Alcanza su valor máximo',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It becomes infinite',
                                        'label_es': 'Se vuelve infinito',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It becomes zero',
                                        'label_es': 'Se vuelve cero',
                                        'correct': True}],
                           'explain_en': 'When λ is 0, the overlap length a becomes 0, which eliminates the '
                                         'lever arm and results in a bending moment of 0.',
                           'explain_es': 'Cuando λ es 0, la longitud de solape a se vuelve 0, lo que elimina '
                                         'el brazo de palanca y resulta en un momento flector de 0.'},
                          {'id': 'a02-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Why are the numbers provided in this folio (like the 5.15 kN·m '
                                          'moment) prohibited from being used in a real construction '
                                          'project?',
                           'question_es': '¿Por qué está prohibido usar los números de este folio (como el '
                                          'momento de 5.15 kN·m) en un proyecto de construcción real?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Because it is a teaching model, not a structural design '
                                                    'method',
                                        'label_es': 'Porque es un modelo educativo, no un método de diseño '
                                                    'estructural',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Because larch timber is too weak for these loads',
                                        'label_es': 'Porque la madera de alerce es muy débil para estas '
                                                    'cargas',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Because the beam length L is too short for real '
                                                    'buildings',
                                        'label_es': 'Porque la longitud de la viga L es muy corta para '
                                                    'edificios reales',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that this is an architectural '
                                         'explanation and a teaching model, not a structural design method.',
                           'explain_es': 'El folio indica explícitamente que esto es una explicación '
                                         'arquitectónica y un modelo educativo, no un método de diseño '
                                         'estructural.'}]},
 'a03': {'slug': 'a03',
         'folio_id': 'A.03',
         'poe': {'kicker_en': 'Predict Before You Play · Buoyancy Drive',
                 'kicker_es': 'Predice Antes de Jugar · Empuje por Flotabilidad',
                 'question_en': 'If you double the height (H) of the double-skin cavity while keeping the '
                                'temperature difference (ΔT) the same, what happens to the buoyancy stack '
                                'draft (Δp)?',
                 'question_es': 'Si duplicas la altura (H) de la cavidad de la fachada de doble piel pero '
                                'mantienes la misma diferencia de temperatura (ΔT), ¿qué pasa con la presión '
                                'de tiro (Δp)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It decreases by half',
                              'label_es': 'Disminuye a la mitad',
                              'correct': False},
                             {'id': 'b', 'label_en': 'It doubles', 'label_es': 'Se duplica', 'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains unchanged',
                              'label_es': 'Se queda igual',
                              'correct': False}],
                 'explain_en': 'The governing law Δp_stack = ρ_0 g H (ΔT / T_ext) shows that pressure is '
                               'directly proportional to height (H). Doubling H while other variables remain '
                               'constant results in a linear increase in Δp.',
                 'explain_es': 'La ley gobernante Δp_stack = ρ_0 g H (ΔT / T_ext) muestra que la presión es '
                               'directamente proporcional a la altura (H). Si duplicas H y lo demás se queda '
                               'igual, la Δp aumenta linealmente.',
                 'try_cta_en': 'Adjust the height slider in the playground to see how the Buoyancy Stack '
                               'Draft responds.',
                 'try_cta_es': 'Mueve el deslizador de altura en el simulador para ver cómo reacciona la '
                               'presión de tiro.'},
         'glossary': [{'id': 'buoyancy-stack-draft',
                       'symbol': 'Δp_stack',
                       'term_en': 'Buoyancy Stack Draft',
                       'term_es': 'Presión de Tiro por Flotabilidad',
                       'plain_en': 'The pressure difference created when warm air rises in a vertical shaft, '
                                   'pulling cooler air in from the bottom.',
                       'plain_es': 'Es la diferencia de presión que ocurre cuando el aire caliente sube por '
                                   'un ducto vertical, jalando aire más fresco desde abajo.'},
                      {'id': 'total-solar-factor',
                       'symbol': 'g_tot',
                       'term_en': 'Total Solar Factor',
                       'term_es': 'Factor Solar Total',
                       'plain_en': 'A value representing the fraction of solar energy that successfully '
                                   'passes through the facade system into the building.',
                       'plain_es': 'Un valor que indica qué tanta energía solar logra atravesar el sistema '
                                   'de la fachada para entrar al edificio.'},
                      {'id': 'loss-coefficient',
                       'symbol': 'ζ_tot',
                       'term_en': 'Total Loss Coefficient',
                       'term_es': 'Coeficiente de Pérdida Total',
                       'plain_en': 'A number that describes how much a vent or damper resists the flow of '
                                   'air.',
                       'plain_es': 'Un número que describe qué tanto se resiste el flujo de aire al pasar '
                                   'por una rejilla o amortiguador.'},
                      {'id': 'acoustic-baffle',
                       'symbol': 'R_w',
                       'term_en': 'Acoustic Baffle',
                       'term_es': 'Bafle Acústico',
                       'plain_en': 'A labyrinth-shaped vent lined with sound-absorbing material to let air '
                                   'through while blocking noise.',
                       'plain_es': 'Una rejilla en forma de laberinto forrada con material absorbente para '
                                   'dejar pasar el aire pero bloquear el ruido.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Stack Pressure',
                            'title_es': 'Calcula la Presión de Tiro',
                            'intro_en': 'This example uses the hydrostatic buoyancy pressure relation for an '
                                        'educational model.',
                            'intro_es': 'Este ejemplo usa la relación de presión hidrostática de '
                                        'flotabilidad para un modelo educativo.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'Given H = 9.0 m, ΔT = 11.2 K, ρ_0 = 1.2 kg/m³, and T_ext = 303 '
                                             'K: Δp = 1.2 × 9.81 × 9.0 × (11.2 / 303) = 3.92 Pa.',
                            'step1_body_es': 'Con H = 9.0 m, ΔT = 11.2 K, ρ_0 = 1.2 kg/m³ y T_ext = 303 K: '
                                             'Δp = 1.2 × 9.81 × 9.0 × (11.2 / 303) = 3.92 Pa.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Increased Height)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Mayor Altura)',
                            'step2_body_en': 'If we increase height to H = 18.0 m while keeping ΔT = 11.2 K: '
                                             'Δp = 1.2 × 9.81 × 18.0 × (11.2 / 303) ≈ 7.84 Pa. The pressure '
                                             'doubles because H doubled.',
                            'step2_body_es': 'Si aumentamos la altura a H = 18.0 m manteniendo ΔT = 11.2 K: '
                                             'Δp = 1.2 × 9.81 × 18.0 × (11.2 / 303) ≈ 7.84 Pa. La presión se '
                                             'duplica porque H se duplicó.',
                            'step3_label_en': 'Step 3 · Your Turn (No Temperature Rise)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Sin Aumento de Temperatura)',
                            'step3_question_en': 'Using the same baseline (H = 9.0 m, T_ext = 303 K), what '
                                                 'is the stack pressure (Δp) if there is no temperature rise '
                                                 '(ΔT = 0 K)?',
                            'step3_question_es': 'Usando la misma base (H = 9.0 m, T_ext = 303 K), ¿cuál es '
                                                 'la presión de tiro (Δp) si no hay aumento de temperatura '
                                                 '(ΔT = 0 K)?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '3.92 Pa',
                                               'label_es': '3.92 Pa',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '0 Pa',
                                               'label_es': '0 Pa',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '1.2 Pa',
                                               'label_es': '1.2 Pa',
                                               'correct': False}],
                            'step3_explain_en': 'Since ΔT is a multiplier in the equation, a value of 0 K '
                                                'results in a total pressure of 0 Pa, meaning no air will '
                                                'move via buoyancy.',
                            'step3_explain_es': 'Como ΔT es un multiplicador en la ecuación, un valor de 0 K '
                                                'resulta en una presión total de 0 Pa; es decir, no habrá '
                                                'movimiento de aire por flotabilidad.'},
         'micro_checks': [{'id': 'a03-c1',
                           'kicker_en': 'What Breaks If…? · Airflow Resistance',
                           'kicker_es': '¿Qué Se Rompe Si…? · Resistencia al Flujo',
                           'question_en': 'If the total loss coefficient (ζ_tot) increases from 9.3 to 18.6 '
                                          'while the pressure (Δp) stays the same, what happens to the '
                                          'induced cavity velocity (v)?',
                           'question_es': 'Si el coeficiente de pérdida total (ζ_tot) sube de 9.3 a 18.6 '
                                          'pero la presión (Δp) se queda igual, ¿qué pasa con la velocidad '
                                          'del aire (v)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The velocity increases',
                                        'label_es': 'La velocidad aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The velocity decreases',
                                        'label_es': 'La velocidad disminuye',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The velocity stays at 0.84 m/s',
                                        'label_es': 'La velocidad se queda en 0.84 m/s',
                                        'correct': False}],
                           'explain_en': 'Velocity is calculated as v = sqrt(2 Δp / (ζ_tot ρ_0)). Increasing '
                                         'the denominator (ζ_tot) reduces the resulting velocity.',
                           'explain_es': 'La velocidad se calcula como v = sqrt(2 Δp / (ζ_tot ρ_0)). Al '
                                         'aumentar el denominador (ζ_tot), la velocidad resultante '
                                         'disminuye.'},
                          {'id': 'a03-c2',
                           'kicker_en': 'What Breaks If…? · Model Limits',
                           'kicker_es': '¿Qué Se Rompe Si…? · Límites del Modelo',
                           'question_en': "Why is this specific model designated as 'educational only' "
                                          "rather than a 'facade design method'?",
                           'question_es': "¿Por qué este modelo se define como 'solo educativo' y no como un "
                                          "'método de diseño de fachadas'?",
                           'choices': [{'id': 'a',
                                        'label_en': 'It relies on assumed fixed values like ζ_tot ≈ 9.3 and '
                                                    'idealized hydrostatic draft',
                                        'label_es': 'Se basa en valores asumidos fijos como ζ_tot ≈ 9.3 y un '
                                                    'tiro hidrostático idealizado',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'It only works for buildings exactly 9.0 meters tall',
                                        'label_es': 'Solo funciona para edificios que miden exactamente 9.0 '
                                                    'metros',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It fails to account for the total solar factor (g_tot)',
                                        'label_es': 'No toma en cuenta el factor solar total (g_tot)',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states it is an explanatory model using '
                                         'assumed parameters and targets, not measured data for real-world '
                                         'engineering sizing.',
                           'explain_es': 'El folio indica explícitamente que es un modelo explicativo que '
                                         'usa parámetros y metas asumidas, no datos medidos para el '
                                         'dimensionamiento de ingeniería real.'}]},
 'a04': {'slug': 'a04',
         'folio_id': 'A.04',
         'poe': {'kicker_en': 'Predict Before You Play · Lever Statics',
                 'kicker_es': 'Predice Antes de Jugar · Estática de Palancas',
                 'question_en': 'If you increase the length of the Gerberette cantilever arm (a) while '
                                'keeping the tie-rod back-span (c) constant, what happens to the tension in '
                                'the tie-rod (T_tie)?',
                 'question_es': 'Si aumentas la longitud del brazo en voladizo de la gerberette (a) pero '
                                'mantienes igual la longitud del tirante (c), ¿qué pasa con la tensión del '
                                'tirante (T_tie)?',
                 'choices': [{'id': 'a',
                              'label_en': 'The tension decreases',
                              'label_es': 'La tensión disminuye',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The tension increases',
                              'label_es': 'La tensión aumenta',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The tension remains unchanged',
                              'label_es': 'La tensión se mantiene igual',
                              'correct': False}],
                 'explain_en': 'According to the relation T_tie = V_p · (a / c), the tension is directly '
                               'proportional to the length of the cantilever arm (a). A longer arm increases '
                               'the leverage effect, requiring more tension in the tie-rod to balance the '
                               'load.',
                 'explain_es': 'Según la relación T_tie = V_p · (a / c), la tensión es directamente '
                               'proporcional a la longitud del brazo en voladizo (a). Un brazo más largo '
                               'aumenta el efecto de palanca, por lo que el tirante necesita más tensión '
                               'para equilibrar la carga.',
                 'try_cta_en': 'Adjust the cantilever arm slider in the playground to see the tension value '
                               'react in real time.',
                 'try_cta_es': 'Mueve el deslizador del brazo en voladizo en el simulador para ver cómo '
                               'reacciona el valor de la tensión en tiempo real.'},
         'glossary': [{'id': 'gerberette-lever',
                       'symbol': 'a',
                       'term_en': 'Gerberette',
                       'term_es': 'Gerberette',
                       'plain_en': 'A cast-steel bracket that acts like a seesaw to transfer loads from a '
                                   'beam to a column using a tie-rod.',
                       'plain_es': 'Un soporte de acero fundido que funciona como un subibaja para '
                                   'transferir cargas de una viga a una columna usando un tirante.'},
                      {'id': 'maxwell-calladine-count',
                       'symbol': 'b − 3j + 6',
                       'term_en': 'Maxwell-Calladine Count',
                       'term_es': 'Conteo de Maxwell-Calladine',
                       'plain_en': 'A mathematical formula used to determine if a 3D space frame is stable, '
                                   'over-constrained, or flexible.',
                       'plain_es': 'Una fórmula matemática que sirve para saber si una estructura espacial '
                                   'en 3D es estable, está sobre-restringida o es flexible.'},
                      {'id': 'shearing-layers',
                       'symbol': 'τ_pod ≪ τ_frame',
                       'term_en': 'Shearing Layers',
                       'term_es': 'Capas de Cizallamiento',
                       'plain_en': 'The architectural idea of separating building parts by their lifespan, '
                                   'such as replacing a pod every 15 years while keeping the frame for 100.',
                       'plain_es': 'La idea arquitectónica de separar las partes de un edificio según cuánto '
                                   'duran, como cambiar un módulo cada 15 años mientras la estructura dura '
                                   '100.'},
                      {'id': 'tie-rod',
                       'symbol': 'T_tie',
                       'term_en': 'Tie-Rod',
                       'term_es': 'Tirante',
                       'plain_en': 'A structural member that resists pulling forces (tension) to prevent a '
                                   'cantilever from rotating downward.',
                       'plain_es': 'Un elemento estructural que resiste fuerzas de estiramiento (tensión) '
                                   'para evitar que un voladizo se rote hacia abajo.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Tie-Rod Tension',
                            'title_es': 'Calcula la Tensión del Tirante',
                            'intro_en': 'This example uses the illustrative relation T_tie = V_p · (a / c) '
                                        'for educational purposes.',
                            'intro_es': 'Este ejemplo usa la relación ilustrativa T_tie = V_p · (a / c) solo '
                                        'para fines educativos.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'Given V_p = 4,800 kN, a = 1.60 m, and c = 6.00 m: T_tie = '
                                             '4,800 · (1.60 / 6.00) = 1,280.0 kN.',
                            'step1_body_es': 'Dados V_p = 4,800 kN, a = 1.60 m y c = 6.00 m: T_tie = 4,800 · '
                                             '(1.60 / 6.00) = 1,280.0 kN.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Changing Arm Length)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Cambiando el Brazo)',
                            'step2_body_en': 'If we increase the cantilever arm (a) to 2.00 m while keeping '
                                             'V_p = 4,800 kN and c = 6.00 m: T_tie = 4,800 · (2.00 / 6.00) = '
                                             '1,600.0 kN.',
                            'step2_body_es': 'Si aumentamos el brazo en voladizo (a) a 2.00 m manteniendo '
                                             'V_p = 4,800 kN y c = 6.00 m: T_tie = 4,800 · (2.00 / 6.00) = '
                                             '1,600.0 kN.',
                            'step3_label_en': 'Step 3 · Your Turn (Changing Back-Span)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Cambiando el Tirante)',
                            'step3_question_en': 'Using the baseline V_p = 4,800 kN and a = 1.60 m, what is '
                                                 'the tension (T_tie) if the exterior tie-rod back-span (c) '
                                                 'is increased to 8.00 m?',
                            'step3_question_es': 'Usando la base de V_p = 4,800 kN y a = 1.60 m, ¿cuál es la '
                                                 'tensión (T_tie) si la longitud del tirante (c) aumenta a '
                                                 '8.00 m?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '960.0 kN',
                                               'label_es': '960.0 kN',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '1,280.0 kN',
                                               'label_es': '1,280.0 kN',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '1,600.0 kN',
                                               'label_es': '1,600.0 kN',
                                               'correct': False}],
                            'step3_explain_en': 'The calculation is T_tie = 4,800 · (1.60 / 8.00) = 4,800 · '
                                                '0.2 = 960.0 kN.',
                            'step3_explain_es': 'El cálculo es T_tie = 4,800 · (1.60 / 8.00) = 4,800 · 0.2 = '
                                                '960.0 kN.'},
         'micro_checks': [{'id': 'a04-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'In the Gerberette system, what would happen if the exterior '
                                          'tie-rod (T_tie) were to suddenly snap?',
                           'question_es': 'En el sistema de la gerberette, ¿qué pasaría si el tirante '
                                          'exterior (T_tie) se rompiera de repente?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The clear span would increase',
                                        'label_es': 'El claro estructural aumentaría',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The column would lose all compression',
                                        'label_es': 'La columna perdería toda la compresión',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The cantilever arm would rotate and collapse',
                                        'label_es': 'El brazo en voladizo rotaría y colapsaría',
                                        'correct': True}],
                           'explain_en': 'The tie-rod provides the necessary counter-moment to balance the '
                                         'floor load; without it, the lever rotates around the column pivot.',
                           'explain_es': 'El tirante proporciona el contra-momento necesario para equilibrar '
                                         'la carga del piso; sin él, la palanca rota sobre el pivote de la '
                                         'columna.'},
                          {'id': 'a04-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Based on the provided illustrative text, what is the assumed '
                                          'lifespan ratio between a service pod (τ_pod) and the main frame '
                                          '(τ_frame)?',
                           'question_es': 'Según el texto ilustrativo, ¿cuál es la relación de vida útil '
                                          'asumida entre un módulo de servicio (τ_pod) y la estructura '
                                          'principal (τ_frame)?',
                           'choices': [{'id': 'a',
                                        'label_en': '15 yr / 100 yr',
                                        'label_es': '15 años / 100 años',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '30 yr / 300 yr',
                                        'label_es': '30 años / 300 años',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '7 yr / 15 yr',
                                        'label_es': '7 años / 15 años',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly lists the fixed illustrative values as τ_pod '
                                         '= 15 yr and τ_frame = 100 yr.',
                           'explain_es': 'El folio indica explícitamente los valores ilustrativos fijos como '
                                         'τ_pod = 15 años y τ_frame = 100 años.'}]},
 'a05': {'slug': 'a05',
         'folio_id': 'A.05',
         'poe': {'kicker_en': 'Predict Before You Play · Acoustic Decay',
                 'kicker_es': 'Predice Antes de Jugar · Decaimiento Acústico',
                 'question_en': 'If you apply the Eyring formula instead of the Sabine formula to the model '
                                'room (α_bar = 0.44), how does the predicted reverberation time (T_60) '
                                'change?',
                 'question_es': 'Si aplicas la fórmula de Eyring en lugar de la de Sabine para el cuarto del '
                                'modelo (α_bar = 0.44), ¿cómo cambia el tiempo de reverberación (T_60) '
                                'predicho?',
                 'choices': [{'id': 'a', 'label_en': 'It increases', 'label_es': 'Aumenta', 'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases',
                              'label_es': 'Disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains exactly the same',
                              'label_es': 'Se queda exactamente igual',
                              'correct': False}],
                 'explain_en': "Eyring's logarithmic absorption predicts a shorter decay time of 0.62 s "
                               "compared to Sabine's linear estimate of 0.82 s for the same room parameters.",
                 'explain_es': 'La absorción logarítmica de Eyring predice un tiempo de decaimiento más '
                               'corto (0.62 s) comparado con la estimación lineal de Sabine (0.82 s) para '
                               'los mismos parámetros.',
                 'try_cta_en': 'Test this difference by adjusting the absorption slider in the playground '
                               'below.',
                 'try_cta_es': 'Prueba esta diferencia ajustando el deslizador de absorción en el simulador '
                               'de abajo.'},
         'glossary': [{'id': 't60-decay',
                       'symbol': 'T_60',
                       'term_en': 'Reverberation Time',
                       'term_es': 'Tiempo de Reverberación',
                       'plain_en': 'The time it takes for a sound to fade away by 60 decibels after the '
                                   'source stops.',
                       'plain_es': 'El tiempo que tarda un sonido en apagarse 60 decibeles después de que la '
                                   'fuente deja de sonar.'},
                      {'id': 'mean-absorption',
                       'symbol': 'α_bar',
                       'term_en': 'Mean Acoustic Absorption Coefficient',
                       'term_es': 'Coeficiente Medio de Absorción Acústica',
                       'plain_en': "A value between 0 and 1 representing how much sound energy a room's "
                                   'surfaces soak up rather than reflect.',
                       'plain_es': 'Un valor entre 0 y 1 que representa cuánta energía sonora absorben las '
                                   'superficies de un cuarto en lugar de reflejarla.'},
                      {'id': 'speech-index',
                       'symbol': 'STI',
                       'term_en': 'Speech Transmission Index',
                       'term_es': 'Índice de Transmisión del Habla',
                       'plain_en': 'A measure of how clear and intelligible speech is in a specific acoustic '
                                   'environment.',
                       'plain_es': 'Una medida de qué tan clara e inteligible es la voz en un entorno '
                                   'acústico específico.'},
                      {'id': 'qrd-modulus',
                       'symbol': 'p_QRD',
                       'term_en': 'Schroeder QRD Prime Modulus',
                       'term_es': 'Módulo Primo QRD de Schroeder',
                       'plain_en': 'A prime number used to calculate the depths of diffuser wells to scatter '
                                   'sound waves evenly.',
                       'plain_es': 'Un número primo usado para calcular la profundidad de los pozos de un '
                                   'difusor para dispersar las ondas sonoras de forma uniforme.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Reverberation Decay',
                            'title_es': 'Calcula el Decaimiento de la Reverberación',
                            'intro_en': 'This example uses the Eyring formula to relate room volume (V), '
                                        'surface area (S), and absorption (α).',
                            'intro_es': 'Este ejemplo usa la fórmula de Eyring para relacionar el volumen '
                                        'del cuarto (V), el área de superficie (S) y la absorción (α).',
                            'step1_label_en': 'Step 1 · Full Example (Model Room)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Cuarto Modelo)',
                            'step1_body_en': 'For V = 2,400 m³, S = 1,075 m², and α = 0.44: T_60 = '
                                             '0.161(2,400) / [−1,075 ln(1 − 0.44)]. This results in 386.4 / '
                                             '[−1,075 × (−0.58)], which equals 0.62 s.',
                            'step1_body_es': 'Para V = 2,400 m³, S = 1,075 m² y α = 0.44: T_60 = '
                                             '0.161(2,400) / [−1,075 ln(1 − 0.44)]. Esto resulta en 386.4 / '
                                             '[−1,075 × (−0.58)], que es igual a 0.62 s.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Increasing Absorption)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Aumentando la Absorción)',
                            'step2_body_en': 'If we increase α to 0.72 (the slider max), the term ln(1 − '
                                             '0.72) becomes more negative (−1.27). This increases the '
                                             'denominator, which forces the T_60 value to drop significantly '
                                             'below 0.62 s.',
                            'step2_body_es': 'Si aumentamos α a 0.72 (el máximo del deslizador), el término '
                                             'ln(1 − 0.72) se vuelve más negativo (−1.27). Esto aumenta el '
                                             'denominador, lo que obliga al valor de T_60 a bajar '
                                             'significativamente de los 0.62 s.',
                            'step3_label_en': 'Step 3 · Your Turn (Volume Change)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Cambio de Volumen)',
                            'step3_question_en': 'If the room volume (V) were to double to 4,800 m³ while '
                                                 'keeping the surface area and absorption constant, what '
                                                 'would happen to the T_60?',
                            'step3_question_es': 'Si el volumen del cuarto (V) se duplicara a 4,800 m³ '
                                                 'manteniendo constantes el área de superficie y la '
                                                 'absorción, ¿qué pasaría con el T_60?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It would double',
                                               'label_es': 'Se duplicaría',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It would be cut in half',
                                               'label_es': 'Se reduciría a la mitad',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It would remain 0.62 s',
                                               'label_es': 'Se quedaría en 0.62 s',
                                               'correct': False}],
                            'step3_explain_en': 'The reverberation time is directly proportional to the '
                                                'volume (V) in the numerator of the formula.',
                            'step3_explain_es': 'El tiempo de reverberación es directamente proporcional al '
                                                'volumen (V) en el numerador de la fórmula.'},
         'micro_checks': [{'id': 'a05-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the Speech Transmission Index (STI) if the '
                                          "reverberation time increases significantly beyond the model's "
                                          '0.62 s?',
                           'question_es': '¿Qué pasa con el Índice de Transmisión del Habla (STI) si el '
                                          'tiempo de reverberación aumenta significativamente más allá de '
                                          'los 0.62 s del modelo?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It improves',
                                        'label_es': 'Mejora',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It stays at 0.74',
                                        'label_es': 'Se queda en 0.74',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It decreases',
                                        'label_es': 'Disminuye',
                                        'correct': True}],
                           'explain_en': 'Higher reverberation times cause late reflections to smear '
                                         'consonants, reducing the STI and making speech harder to '
                                         'understand.',
                           'explain_es': 'Tiempos de reverberación más altos provocan que las reflexiones '
                                         'tardías emborronen las consonantes, reduciendo el STI y haciendo '
                                         'que el habla sea más difícil de entender.'},
                          {'id': 'a05-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which specific design element uses a prime modulus (p) to '
                                          'determine well depths for scattering sound reflections?',
                           'question_es': '¿Qué elemento de diseño específico usa un módulo primo (p) para '
                                          'determinar la profundidad de los pozos y dispersar las '
                                          'reflexiones sonoras?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Micro-perforated oak veneer',
                                        'label_es': 'Chapa de roble microperforada',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Schroeder QRD coffers',
                                        'label_es': 'Casetones QRD de Schroeder',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'Wool-backed absorbers',
                                        'label_es': 'Absorbedores con respaldo de lana',
                                        'correct': False}],
                           'explain_en': 'Schroeder diffusers use the formula d_n = (n² mod p)·λ_0/(2p) to '
                                         'create a sequence of depths that scatter sound.',
                           'explain_es': 'Los difusores de Schroeder usan la fórmula d_n = (n² mod '
                                         'p)·λ_0/(2p) para crear una secuencia de profundidades que '
                                         'dispersan el sonido.'}]},
 'a06': {'slug': 'a06',
         'folio_id': 'A.06',
         'poe': {'kicker_en': 'Predict Before You Play · Wetland Efficiency',
                 'kicker_es': 'Predice Antes de Jugar · Eficiencia del Humedal',
                 'question_en': 'If you reduce the Hydraulic Retention Time (τ) from 3.2 days to 1.8 days, '
                                'what happens to the BOD₅ removal efficiency?',
                 'question_es': 'Si reduces el Tiempo de Retención Hidráulica (τ) de 3.2 días a 1.8 días, '
                                '¿qué pasa con la eficiencia de remoción de BOD₅?',
                 'choices': [{'id': 'a',
                              'label_en': 'It remains above the 85% target',
                              'label_es': 'Se mantiene por encima del objetivo del 85%',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It drops below the 85% target',
                              'label_es': 'Cae por debajo del objetivo del 85%',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It increases toward 98% removal',
                              'label_es': 'Aumenta hacia una remoción del 98%',
                              'correct': False}],
                 'explain_en': 'At τ = 1.8 d, the model estimates 84.8% removal. The 85.0% target is only '
                               'met from τ = 2.0 d upward.',
                 'explain_es': 'Con τ = 1.8 d, el modelo estima una remoción del 84.8%. El objetivo del '
                               '85.0% solo se alcanza a partir de τ = 2.0 d en adelante.',
                 'try_cta_en': 'Adjust the τ slider in the playground to see the BOD reduction cross the 85% '
                               'threshold.',
                 'try_cta_es': 'Mueve el deslizador de τ en el simulador para ver en qué punto la reducción '
                               'de BOD cruza el umbral del 85%.'},
         'glossary': [{'id': 'bod5',
                       'symbol': 'BOD₅',
                       'term_en': 'Biochemical Oxygen Demand',
                       'term_es': 'Demanda Bioquímica de Oxígeno',
                       'plain_en': 'A measure of how much oxygen bacteria need to break down organic '
                                   'pollution in water.',
                       'plain_es': 'Es una medida de cuánto oxígeno necesitan las bacterias para descomponer '
                                   'la contaminación orgánica en el agua.'},
                      {'id': 'hydraulic-retention-time',
                       'symbol': 'τ',
                       'term_en': 'Hydraulic Retention Time',
                       'term_es': 'Tiempo de Retención Hidráulica',
                       'plain_en': 'The average time water spends flowing through the treatment system.',
                       'plain_es': 'El tiempo promedio que el agua pasa fluyendo a través del sistema de '
                                   'tratamiento.'},
                      {'id': 'uv-c-fluence',
                       'symbol': 'H_UV',
                       'term_en': 'UV-C Fluence',
                       'term_es': 'Fluencia UV-C',
                       'plain_en': 'The total amount of ultraviolet light energy delivered to a specific '
                                   'area of water.',
                       'plain_es': 'La cantidad total de energía de luz ultravioleta que llega a un área '
                                   'específica del agua.'},
                      {'id': 'log-reduction',
                       'symbol': 'Log Reduction',
                       'term_en': 'Log Reduction',
                       'term_es': 'Reducción Logarítmica',
                       'plain_en': 'A way to express how many zeros are added to the reduction of microbes '
                                   '(e.g., 4-Log is 99.99% removal).',
                       'plain_es': 'Una forma de expresar cuántos ceros se agregan a la reducción de '
                                   'microbios (por ejemplo, 4-Log es una remoción del 99.99%).'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate UV-C Log Reduction',
                            'title_es': 'Calcula la Reducción Logarítmica UV-C',
                            'intro_en': 'The model uses a single-slope arithmetic where Log Reduction = 0.12 '
                                        '× H_UV.',
                            'intro_es': 'El modelo usa una aritmética de pendiente única donde la Reducción '
                                        'Log = 0.12 × H_UV.',
                            'step1_label_en': 'Step 1 · Full Example (Target Fluence)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Fluencia Objetivo)',
                            'step1_body_en': 'For H_UV = 45 mJ/cm², the calculation is: 0.12 × 45 = 5.40-Log '
                                             'reduction.',
                            'step1_body_es': 'Para H_UV = 45 mJ/cm², el cálculo es: 0.12 × 45 = 5.40-Log de '
                                             'reducción.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Below Target)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Bajo el Objetivo)',
                            'step2_body_en': 'For H_UV = 33 mJ/cm², the calculation is: 0.12 × 33 = 3.96-Log '
                                             'reduction (which is below the 4.00-Log target).',
                            'step2_body_es': 'Para H_UV = 33 mJ/cm², el cálculo es: 0.12 × 33 = 3.96-Log de '
                                             'reducción (que está por debajo del objetivo de 4.00-Log).',
                            'step3_label_en': 'Step 3 · Your Turn (Threshold Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Chequeo de Umbral)',
                            'step3_question_en': 'If the fluence is increased to H_UV = 34 mJ/cm², does the '
                                                 'model meet the 4.00-Log target?',
                            'step3_question_es': 'Si la fluencia aumenta a H_UV = 34 mJ/cm², ¿el modelo '
                                                 'cumple con el objetivo de 4.00-Log?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'No, it results in 3.96-Log',
                                               'label_es': 'No, resulta en 3.96-Log',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'Yes, it results in 4.08-Log',
                                               'label_es': 'Sí, resulta en 4.08-Log',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'Yes, it results in 5.40-Log',
                                               'label_es': 'Sí, resulta en 5.40-Log',
                                               'correct': False}],
                            'step3_explain_en': 'Multiplying 0.12 × 34 equals 4.08, which is above the '
                                                '4.00-Log illustrative target.',
                            'step3_explain_es': 'Multiplicar 0.12 × 34 es igual a 4.08, lo cual está por '
                                                'encima del objetivo ilustrativo de 4.00-Log.'},
         'micro_checks': [{'id': 'a06-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the Potable Loop Target (60.0 °C, v = 0.65 m/s) '
                                          'if you move the UV-C or Wetland sliders?',
                           'question_es': '¿Qué pasa con el Objetivo del Circuito Potable (60.0 °C, v = 0.65 '
                                          'm/s) si mueves los deslizadores de UV-C o del Humedal?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The temperature increases proportionally',
                                        'label_es': 'La temperatura aumenta proporcionalmente',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The velocity v drops below 0.6 m/s',
                                        'label_es': 'La velocidad v cae por debajo de 0.6 m/s',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Nothing changes; it is fixed illustrative text',
                                        'label_es': 'No cambia nada; es texto ilustrativo fijo',
                                        'correct': True}],
                           'explain_en': 'Readout 3 is fixed text and is not recomputed by the sliders in '
                                         'this educational model.',
                           'explain_es': 'La lectura 3 es texto fijo y no es recalculada por los '
                                         'deslizadores en este modelo educativo.'},
                          {'id': 'a06-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Based on the model, what is the minimum Hydraulic Retention Time '
                                          '(τ) required to achieve at least 85.0% BOD₅ removal?',
                           'question_es': 'Según el modelo, ¿cuál es el Tiempo de Retención Hidráulica (τ) '
                                          'mínimo necesario para lograr al menos un 85.0% de remoción de '
                                          'BOD₅?',
                           'choices': [{'id': 'a',
                                        'label_en': '2.0 days',
                                        'label_es': '2.0 días',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '1.8 days',
                                        'label_es': '1.8 días',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '3.2 days',
                                        'label_es': '3.2 días',
                                        'correct': False}],
                           'explain_en': 'The model specifies that 85.0% removal is met from τ = 2.0 d '
                                         'upward, while 1.8 d only reaches 84.8%.',
                           'explain_es': 'El modelo especifica que la remoción del 85.0% se alcanza a partir '
                                         'de τ = 2.0 d, mientras que con 1.8 d solo llega al 84.8%.'}]},
 'a07': {'slug': 'a07',
         'folio_id': 'A.07',
         'poe': {'kicker_en': 'Predict Before You Play · Color & Light',
                 'kicker_es': 'Predice Antes de Jugar · Color y Luz',
                 'question_en': 'If you increase the Kubelka–Munk pigment ratio (K/S) of a wall, how will '
                                'the inter-reflection gain in the courtyard change?',
                 'question_es': 'Si aumentas la relación de pigmento Kubelka–Munk (K/S) de una pared, ¿cómo '
                                'cambiará la ganancia de inter-reflexión en el patio?',
                 'choices': [{'id': 'a',
                              'label_en': 'The gain will increase',
                              'label_es': 'La ganancia aumentará',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The gain will decrease',
                              'label_es': 'La ganancia disminuirá',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The gain will remain constant',
                              'label_es': 'La ganancia se mantendrá constante',
                              'correct': False}],
                 'explain_en': 'A higher K/S ratio increases absorption relative to scattering, which lowers '
                               'the reflectance R_∞. Since the gain depends on R_∞, a lower reflectance '
                               'reduces the amount of light bouncing between surfaces.',
                 'explain_es': 'Una relación K/S más alta aumenta la absorción frente a la dispersión, lo '
                               'que reduce la reflectancia R_∞. Como la ganancia depende de R_∞, una '
                               'reflectancia menor reduce la cantidad de luz que rebota entre las '
                               'superficies.',
                 'try_cta_en': 'Adjust the K/S slider in the playground to see how the bounce light '
                               'intensity shifts.',
                 'try_cta_es': 'Mueve el deslizador de K/S en el simulador para ver cómo cambia la '
                               'intensidad de la luz rebotada.'},
         'glossary': [{'id': 'kubelka-munk-ratio',
                       'symbol': 'K/S',
                       'term_en': 'Kubelka–Munk Ratio',
                       'term_es': 'Relación Kubelka–Munk',
                       'plain_en': 'A value representing the balance between how much light a pigment '
                                   'absorbs (K) versus how much it scatters (S).',
                       'plain_es': 'Un valor que representa el equilibrio entre cuánta luz absorbe un '
                                   'pigmento (K) y cuánta dispersa (S).'},
                      {'id': 'infinite-reflectance',
                       'symbol': 'R_∞',
                       'term_en': 'Infinite-thickness Reflectance',
                       'term_es': 'Reflectancia de Espesor Infinito',
                       'plain_en': 'The percentage of light reflected by a material layer so thick that no '
                                   'light passes through to the other side.',
                       'plain_es': 'El porcentaje de luz reflejada por una capa de material tan gruesa que '
                                   'ninguna luz logra atravesarla hacia el otro lado.'},
                      {'id': 'lambertian-surface',
                       'symbol': 'Lambertian',
                       'term_en': 'Lambertian Surface',
                       'term_es': 'Superficie Lambertiana',
                       'plain_en': 'An ideal matte surface that reflects light equally in all directions, '
                                   'avoiding shiny highlights or glare.',
                       'plain_es': 'Una superficie mate ideal que refleja la luz por igual en todas las '
                                   'direcciones, evitando brillos o reflejos especulares.'},
                      {'id': 'diffuse-radiosity',
                       'symbol': 'B(x,λ)',
                       'term_en': 'Diffuse Radiosity',
                       'term_es': 'Radiosidad Difusa',
                       'plain_en': 'The total light leaving a surface, including both the light hitting it '
                                   'directly and the light bouncing from other nearby surfaces.',
                       'plain_es': 'La luz total que sale de una superficie, incluyendo tanto la luz que le '
                                   'llega directamente como la que rebota de otras superficies cercanas.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Bounce Gain',
                            'title_es': 'Calcula la Ganancia de Rebote',
                            'intro_en': 'This example uses the diffuse radiosity balance to find the light '
                                        'multiplier in a simplified enclosure.',
                            'intro_es': 'Este ejemplo usa el balance de radiosidad difusa para encontrar el '
                                        'multiplicador de luz en un recinto simplificado.',
                            'step1_label_en': 'Step 1 · Full Example (Reflectance)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Reflectancia)',
                            'step1_body_en': 'For a pigment ratio K/S = 0.48, we calculate R_∞ = 1 + 0.48 − '
                                             '√((0.48)² + 2 × 0.48). This results in R_∞ = 0.389.',
                            'step1_body_es': 'Para una relación de pigmento K/S = 0.48, calculamos R_∞ = 1 + '
                                             '0.48 − √((0.48)² + 2 × 0.48). Esto resulta en R_∞ = 0.389.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Gain)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Ganancia)',
                            'step2_body_en': 'Using R_∞ = 0.389 and a return factor F_12 = 0.61, the gain is '
                                             'calculated as 1 / (1 − 0.389 × 0.61) − 1. This equals '
                                             'approximately +31.1%.',
                            'step2_body_es': 'Usando R_∞ = 0.389 y un factor de retorno F_12 = 0.61, la '
                                             'ganancia se calcula como 1 / (1 − 0.389 × 0.61) − 1. Esto es '
                                             'aproximadamente +31.1%.',
                            'step3_label_en': 'Step 3 · Your Turn (Sensitivity)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Sensibilidad)',
                            'step3_question_en': 'If the return factor F_12 decreases (meaning the surfaces '
                                                 'are further apart or less aligned), what happens to the '
                                                 'inter-reflection gain?',
                            'step3_question_es': 'Si el factor de retorno F_12 disminuye (lo que significa '
                                                 'que las superficies están más lejos o menos alineadas), '
                                                 '¿qué pasa con la ganancia de inter-reflexión?',
                            'step3_choices': [{'id': 'a',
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
                            'step3_explain_en': 'The gain formula 1 / (1 − R_∞ F_12) shows that as F_12 gets '
                                                'smaller, the denominator gets larger, which reduces the '
                                                'overall multiplier.',
                            'step3_explain_es': 'La fórmula de ganancia 1 / (1 − R_∞ F_12) muestra que '
                                                'conforme F_12 se hace más pequeño, el denominador aumenta, '
                                                'lo que reduce el multiplicador total.'},
         'micro_checks': [{'id': 'a07-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': "What happens to the model's validity if the wall surface is "
                                          'changed from matte lime plaster to a polished mirror?',
                           'question_es': '¿Qué pasa con la validez del modelo si cambias la superficie de '
                                          'la pared de un yeso de cal mate a un espejo pulido?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The Lambertian assumption fails',
                                        'label_es': 'La suposición Lambertiana deja de ser válida',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The K/S ratio becomes zero',
                                        'label_es': 'La relación K/S se vuelve cero',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The solar elevation θ_sun is ignored',
                                        'label_es': 'Se ignora la elevación solar θ_sun',
                                        'correct': False}],
                           'explain_en': 'The model assumes Lambertian surfaces, which reflect light equally '
                                         'in all directions. A mirror is specular, meaning it reflects light '
                                         'in a single direction, breaking the diffuse radiosity balance.',
                           'explain_es': 'El modelo asume superficies Lambertianas, que reflejan la luz por '
                                         'igual en todas las direcciones. Un espejo es especular, lo que '
                                         'significa que refleja la luz en una sola dirección, rompiendo el '
                                         'balance de radiosidad difusa.'},
                          {'id': 'a07-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the Casa Gilardi example, what occurs when daylight passes '
                                          'through the yellow glazing?',
                           'question_es': 'En el ejemplo de Casa Gilardi, ¿qué ocurre cuando la luz del día '
                                          'pasa a través del acristalamiento amarillo?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Short-wave blue light is added',
                                        'label_es': 'Se añade luz azul de onda corta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Short-wave blue light is lost',
                                        'label_es': 'Se pierde la luz azul de onda corta',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The light becomes purely infrared',
                                        'label_es': 'La luz se vuelve puramente infrarroja',
                                        'correct': False}],
                           'explain_en': 'The yellow glazing acts as a spectral filter, removing short-wave '
                                         'blue light and leaving a dominant wavelength of approximately 582 '
                                         'nm.',
                           'explain_es': 'El acristalamiento amarillo actúa como un filtro espectral, '
                                         'eliminando la luz azul de onda corta y dejando una longitud de '
                                         'onda dominante de aproximadamente 582 nm.'}]},
 'a08': {'slug': 'a08',
         'folio_id': 'A.08',
         'poe': {'kicker_en': 'Predict Before You Play · Thermal Balance',
                 'kicker_es': 'Predice Antes de Jugar · Balance Térmico',
                 'question_en': 'If you keep the sky-window emissivity at 0.95 but drop the solar '
                                'reflectance from 0.97 to 0.85, what happens to the net cooling power '
                                '(P_net)?',
                 'question_es': 'Si mantienes la emisividad de la ventana atmosférica en 0.95 pero bajas la '
                                'reflectancia solar de 0.97 a 0.85, ¿qué pasa con la potencia neta de '
                                'enfriamiento (P_net)?',
                 'choices': [{'id': 'a',
                              'label_en': 'The cooling power increases because the roof absorbs more energy.',
                              'label_es': 'La potencia de enfriamiento aumenta porque el techo absorbe más '
                                          'energía.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The roof stops cooling and begins to heat up (P_net becomes '
                                          'negative).',
                              'label_es': 'El techo deja de enfriar y empieza a calentarse (P_net se vuelve '
                                          'negativa).',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The cooling power remains exactly 86.4 W/m².',
                              'label_es': 'La potencia de enfriamiento se queda exactamente en 86.4 W/m².',
                              'correct': False}],
                 'explain_en': 'At 0.85 reflectance, absorbed solar flux (P_sun) jumps to 150.0 W/m², which '
                               'exceeds the 116.4 W/m² emitted to the sky, resulting in net heating.',
                 'explain_es': 'Con una reflectancia de 0.85, el flujo solar absorbido (P_sun) sube a 150.0 '
                               'W/m², lo que supera los 116.4 W/m² emitidos al espacio, resultando en un '
                               'calentamiento neto.',
                 'try_cta_en': 'Adjust the Solar Waveband Reflectance slider to see this transition in the '
                               'playground.',
                 'try_cta_es': 'Mueve el deslizador de Reflectancia de la Banda Solar para ver esta '
                               'transición en el simulador.'},
         'glossary': [{'id': 'solar-reflectance',
                       'symbol': 'R_solar',
                       'term_en': 'Solar Waveband Reflectance',
                       'term_es': 'Reflectancia de la Banda Solar',
                       'plain_en': 'The percentage of incoming sunlight that a surface bounces back instead '
                                   'of absorbing as heat.',
                       'plain_es': 'El porcentaje de luz solar que una superficie rebota en lugar de '
                                   'absorberlo como calor.'},
                      {'id': 'lwir-emissivity',
                       'symbol': 'ε_LWIR',
                       'term_en': 'Sky-Window Emissivity',
                       'term_es': 'Emisividad de la Ventana Atmosférica',
                       'plain_en': 'The ability of a material to emit heat specifically in the 8–13 μm '
                                   'infrared range, where the atmosphere is transparent.',
                       'plain_es': 'La capacidad de un material para emitir calor específicamente en el '
                                   'rango infrarrojo de 8–13 μm, donde la atmósfera es transparente.'},
                      {'id': 'net-cooling-power',
                       'symbol': 'P_net',
                       'term_en': 'Net Sky Cooling Power',
                       'term_es': 'Potencia Neta de Enfriamiento',
                       'plain_en': 'The final balance of energy leaving the roof via radiation minus the '
                                   'energy entering from the sun.',
                       'plain_es': 'El balance final de energía que sale del techo por radiación menos la '
                                   'energía que entra del sol.'},
                      {'id': 'sub-ambient-drop',
                       'symbol': 'ΔT_sub',
                       'term_en': 'Sub-Ambient Temp Drop',
                       'term_es': 'Caída de Temperatura Sub-ambiente',
                       'plain_en': "The difference between the roof's surface temperature and the "
                                   'surrounding air temperature.',
                       'plain_es': 'La diferencia entre la temperatura de la superficie del techo y la '
                                   'temperatura del aire que lo rodea.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Net Cooling Power',
                            'title_es': 'Calcula la Potencia Neta de Enfriamiento',
                            'intro_en': 'This example uses the linearized noon balance where P_net = P_sky − '
                                        'P_sun.',
                            'intro_es': 'Este ejemplo usa el balance linealizado del mediodía donde P_net = '
                                        'P_sky − P_sun.',
                            'step1_label_en': 'Step 1 · Full Example (High Performance)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Alto Rendimiento)',
                            'step1_body_en': 'For R_solar = 0.97 and ε_LWIR = 0.95: P_sun = (1 − 0.97) × '
                                             '1,000 = 30.0 W/m². P_sky = 116.4 × (0.95 / 0.95) = 116.4 W/m². '
                                             'P_net = 116.4 − 30.0 = +86.4 W/m².',
                            'step1_body_es': 'Para R_solar = 0.97 y ε_LWIR = 0.95: P_sun = (1 − 0.97) × '
                                             '1,000 = 30.0 W/m². P_sky = 116.4 × (0.95 / 0.95) = 116.4 W/m². '
                                             'P_net = 116.4 − 30.0 = +86.4 W/m².',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Lower Reflectance)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Menor Reflectancia)',
                            'step2_body_en': 'For R_solar = 0.88 and ε_LWIR = 0.95: P_sun = (1 − 0.88) × '
                                             '1,000 = 120.0 W/m². P_sky remains 116.4 W/m². P_net = 116.4 − '
                                             '120.0 = −3.6 W/m² (Net Heating).',
                            'step2_body_es': 'Para R_solar = 0.88 y ε_LWIR = 0.95: P_sun = (1 − 0.88) × '
                                             '1,000 = 120.0 W/m². P_sky se mantiene en 116.4 W/m². P_net = '
                                             '116.4 − 120.0 = −3.6 W/m² (Calentamiento Neto).',
                            'step3_label_en': 'Step 3 · Your Turn (Lower Emissivity)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Menor Emisividad)',
                            'step3_question_en': 'If R_solar is 0.97 but ε_LWIR drops to 0.65, what happens '
                                                 'to the P_sky value compared to the 116.4 W/m² baseline?',
                            'step3_question_es': 'Si R_solar es 0.97 pero ε_LWIR baja a 0.65, ¿qué pasa con '
                                                 'el valor de P_sky comparado con la base de 116.4 W/m²?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It increases because the roof is more '
                                                           'reflective.',
                                               'label_es': 'Aumenta porque el techo es más reflectante.',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It stays the same because R_solar is still 0.97.',
                                               'label_es': 'Se queda igual porque R_solar sigue siendo 0.97.',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It decreases because P_sky scales linearly with '
                                                           'ε_LWIR.',
                                               'label_es': 'Disminuye porque P_sky escala linealmente con '
                                                           'ε_LWIR.',
                                               'correct': True}],
                            'step3_explain_en': 'P_sky is calculated as 116.4 × (ε_LWIR / 0.95). Reducing '
                                                'ε_LWIR to 0.65 reduces the energy emitted to space.',
                            'step3_explain_es': 'P_sky se calcula como 116.4 × (ε_LWIR / 0.95). Reducir '
                                                'ε_LWIR a 0.65 reduce la energía emitida al espacio.'},
         'micro_checks': [{'id': 'a08-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the sub-ambient temperature drop (ΔT_sub) if the '
                                          'combined heat transfer coefficient (h_comb) increases from 13.9 '
                                          'W/(m²·K) to a higher value?',
                           'question_es': '¿Qué pasa con la caída de temperatura sub-ambiente (ΔT_sub) si el '
                                          'coeficiente de transferencia de calor combinado (h_comb) sube de '
                                          '13.9 W/(m²·K) a un valor más alto?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The temperature drop (ΔT_sub) becomes smaller (closer '
                                                    'to 0 °C).',
                                        'label_es': 'La caída de temperatura (ΔT_sub) se vuelve más pequeña '
                                                    '(más cercana a 0 °C).',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The temperature drop (ΔT_sub) becomes larger (more '
                                                    'negative).',
                                        'label_es': 'La caída de temperatura (ΔT_sub) se vuelve más grande '
                                                    '(más negativa).',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The roof immediately reaches the Stefan PCM temperature '
                                                    'of 21 °C.',
                                        'label_es': 'El techo alcanza inmediatamente la temperatura de 21 °C '
                                                    'del PCM de Stefan.',
                                        'correct': False}],
                           'explain_en': 'Since ΔT_sub = −P_net / h_comb, increasing the denominator '
                                         '(h_comb) reduces the magnitude of the temperature drop.',
                           'explain_es': 'Como ΔT_sub = −P_net / h_comb, aumentar el denominador (h_comb) '
                                         'reduce la magnitud de la caída de temperatura.'},
                          {'id': 'a08-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the provided model, which condition must be met for the roof '
                                          'to achieve a sub-ambient temperature drop?',
                           'question_es': 'En el modelo proporcionado, ¿qué condición debe cumplirse para '
                                          'que el techo logre una caída de temperatura sub-ambiente?',
                           'choices': [{'id': 'a',
                                        'label_en': 'P_sun must be greater than P_sky.',
                                        'label_es': 'P_sun debe ser mayor que P_sky.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The solar reflectance R_solar must be exactly 1.0.',
                                        'label_es': 'La reflectancia solar R_solar debe ser exactamente 1.0.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The net cooling power P_net must be greater than 0.',
                                        'label_es': 'La potencia neta de enfriamiento P_net debe ser mayor '
                                                    'que 0.',
                                        'correct': True}],
                           'explain_en': 'A positive P_net indicates that more energy is leaving the roof '
                                         'than entering, allowing the surface to cool below the ambient air '
                                         'temperature.',
                           'explain_es': 'Un P_net positivo indica que sale más energía del techo de la que '
                                         'entra, permitiendo que la superficie se enfríe por debajo de la '
                                         'temperatura del aire ambiente.'}]},
 'a09': {'slug': 'a09',
         'folio_id': 'A.09',
         'poe': {'kicker_en': 'Predict Before You Play · Material Thickness',
                 'kicker_es': 'Predice Antes de Jugar · Espesor del Material',
                 'question_en': 'If you keep the moisture shift (ΔMC) constant but increase the total timber '
                                'bilayer thickness (h), what happens to the curvature (κ)?',
                 'question_es': 'Si mantienes constante el cambio de humedad (ΔMC) pero aumentas el espesor '
                                'total de la bicapa de madera (h), ¿qué pasa con la curvatura (κ)?',
                 'choices': [{'id': 'a',
                              'label_en': 'The curvature increases',
                              'label_es': 'La curvatura aumenta',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The curvature decreases',
                              'label_es': 'La curvatura disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The curvature remains unchanged',
                              'label_es': 'La curvatura se mantiene igual',
                              'correct': False}],
                 'explain_en': 'In the Timoshenko formula, thickness (h) is in the denominator. Increasing h '
                               'reduces the resulting curvature (κ) for the same moisture shift.',
                 'explain_es': 'En la fórmula de Timoshenko, el espesor (h) está en el denominador. Aumentar '
                               'h reduce la curvatura resultante (κ) para el mismo cambio de humedad.',
                 'try_cta_en': 'Test this by increasing the thickness slider in the playground below.',
                 'try_cta_es': 'Prueba esto aumentando el deslizador de espesor en el simulador de abajo.'},
         'glossary': [{'id': 'timoshenko-curvature',
                       'symbol': 'κ',
                       'term_en': 'Timoshenko Curvature',
                       'term_es': 'Curvatura de Timoshenko',
                       'plain_en': 'A mathematical measure of how much a bilayer material bends into an arc '
                                   'based on the different expansion rates of its two layers.',
                       'plain_es': 'Una medida matemática de cuánto se dobla un material de dos capas para '
                                   'formar un arco, basada en las diferentes tasas de expansión de cada '
                                   'capa.'},
                      {'id': 'orthotropic-swelling',
                       'symbol': 'α',
                       'term_en': 'Orthotropic Swelling',
                       'term_es': 'Hinchamiento Ortótropo',
                       'plain_en': 'The property of wood to expand by different amounts in different '
                                   'directions (tangential vs longitudinal) when it absorbs water.',
                       'plain_es': 'La propiedad de la madera de expandirse en diferentes cantidades según '
                                   'la dirección (tangencial vs longitudinal) al absorber agua.'},
                      {'id': 'hygroscopic-actuation',
                       'symbol': 'ΔMC',
                       'term_en': 'Hygroscopic Actuation',
                       'term_es': 'Actuación Higroscópica',
                       'plain_en': 'Movement or shaping that happens automatically due to changes in '
                                   'environmental humidity, without needing motors or electricity.',
                       'plain_es': 'Movimiento o deformación que ocurre automáticamente debido a cambios en '
                                   'la humedad ambiental, sin necesidad de motores ni electricidad.'},
                      {'id': 'fiber-saturation-point',
                       'symbol': 'FSP',
                       'term_en': 'Fiber Saturation Point',
                       'term_es': 'Punto de Saturación de las Fibras',
                       'plain_en': 'The moisture level (roughly 28% for wood) above which the wood no longer '
                                   'swells or shrinks significantly.',
                       'plain_es': 'El nivel de humedad (aproximadamente 28% para la madera) por encima del '
                                   'cual la madera ya no se hincha ni se contrae significativamente.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Curvature Shifts',
                            'title_es': 'Calcula los Cambios de Curvatura',
                            'intro_en': 'This example uses the Timoshenko adaptation for wood bilayers, '
                                        'intended for educational modeling only.',
                            'intro_es': 'Este ejemplo usa la adaptación de Timoshenko para bicapas de '
                                        'madera, destinado únicamente a modelado educativo.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'With ΔMC = 6.0%, h = 6.0 mm, m = 2, and n = 10.6, the model '
                                             'calculates a curvature κ = 1.42 m⁻¹, resulting in a tip '
                                             'deflection δ_tip = 128.2 mm at L = 425 mm.',
                            'step1_body_es': 'Con ΔMC = 6.0%, h = 6.0 mm, m = 2 y n = 10.6, el modelo '
                                             'calcula una curvatura κ = 1.42 m⁻¹, resultando en una '
                                             'deflexión de punta δ_tip = 128.2 mm para L = 425 mm.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Moisture Shift)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Cambio de Humedad)',
                            'step2_body_en': 'If we double the moisture shift to ΔMC = 12.0% while keeping h '
                                             '= 6.0 mm and other constants, the curvature κ scales linearly. '
                                             'Therefore, κ becomes 1.42 m⁻¹ × 2 = 2.84 m⁻¹.',
                            'step2_body_es': 'Si duplicamos el cambio de humedad a ΔMC = 12.0% manteniendo h '
                                             '= 6.0 mm y las otras constantes, la curvatura κ escala '
                                             'linealmente. Por lo tanto, κ pasa a ser 1.42 m⁻¹ × 2 = 2.84 '
                                             'm⁻¹.',
                            'step3_label_en': 'Step 3 · Your Turn (Thickness Shift)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Cambio de Espesor)',
                            'step3_question_en': 'Returning to the baseline ΔMC = 6.0%, if you double the '
                                                 'total thickness to h = 12.0 mm, what is the new curvature '
                                                 'κ?',
                            'step3_question_es': 'Regresando a la base de ΔMC = 6.0%, si duplicas el espesor '
                                                 'total a h = 12.0 mm, ¿cuál es la nueva curvatura κ?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '2.84 m⁻¹',
                                               'label_es': '2.84 m⁻¹',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '1.42 m⁻¹',
                                               'label_es': '1.42 m⁻¹',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '0.71 m⁻¹',
                                               'label_es': '0.71 m⁻¹',
                                               'correct': True}],
                            'step3_explain_en': 'Since curvature κ is inversely proportional to thickness h, '
                                                'doubling the thickness halves the curvature: 1.42 m⁻¹ ÷ 2 = '
                                                '0.71 m⁻¹.',
                            'step3_explain_es': 'Como la curvatura κ es inversamente proporcional al espesor '
                                                'h, duplicar el espesor reduce la curvatura a la mitad: 1.42 '
                                                'm⁻¹ ÷ 2 = 0.71 m⁻¹.'},
         'micro_checks': [{'id': 'a09-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the validity of the swelling constants (α_T and '
                                          'α_L) if the wood moisture content rises above the fiber '
                                          'saturation point (~28%)?',
                           'question_es': '¿Qué pasa con la validez de las constantes de hinchamiento (α_T y '
                                          'α_L) si la humedad de la madera sube por encima del punto de '
                                          'saturación de las fibras (~28%)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The constants double in value',
                                        'label_es': 'Las constantes duplican su valor',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The curvature becomes infinite',
                                        'label_es': 'La curvatura se vuelve infinita',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The assumed round constants no longer apply',
                                        'label_es': 'Las constantes redondeadas asumidas ya no aplican',
                                        'correct': True}],
                           'explain_en': 'The model explicitly assumes these constants are valid only below '
                                         'the fiber saturation point of approximately 28% MC.',
                           'explain_es': 'El modelo asume explícitamente que estas constantes son válidas '
                                         'solo por debajo del punto de saturación de las fibras, '
                                         'aproximadamente al 28% de MC.'},
                          {'id': 'a09-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If the bilayer is modified so that the thickness ratio (m) and '
                                          'modulus ratio (n) both equal 1, how does the curvature compare to '
                                          'the model value of 1.42 m⁻¹?',
                           'question_es': 'Si la bicapa se modifica para que la relación de espesores (m) y '
                                          'la relación de módulos (n) sean ambas iguales a 1, ¿cómo se '
                                          'compara la curvatura con el valor del modelo de 1.42 m⁻¹?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It decreases to 0.5 m⁻¹',
                                        'label_es': 'Disminuye a 0.5 m⁻¹',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It increases to 4.62 m⁻¹',
                                        'label_es': 'Aumenta a 4.62 m⁻¹',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It stays exactly 1.42 m⁻¹',
                                        'label_es': 'Se queda exactamente en 1.42 m⁻¹',
                                        'correct': False}],
                           'explain_en': 'The folio states that when m = n = 1, the curvature increases '
                                         'significantly to 4.62 m⁻¹.',
                           'explain_es': 'El folio indica que cuando m = n = 1, la curvatura aumenta '
                                         'significativamente a 4.62 m⁻¹.'}]},
 'a10': {'slug': 'a10',
         'folio_id': 'A.10',
         'poe': {'kicker_en': 'Predict Before You Play · Auxetic Intuition',
                 'kicker_es': 'Predice Antes de Jugar · Intuición Auxética',
                 'question_en': 'If you pull the Miura-ori sheet to make it wider, what happens to its '
                                'length in the perpendicular direction?',
                 'question_es': 'Si jalas la hoja de Miura-ori para que se haga más ancha, ¿qué pasa con su '
                                'longitud en la dirección perpendicular?',
                 'choices': [{'id': 'a',
                              'label_en': 'It shrinks (like a rubber band)',
                              'label_es': 'Se encoge (como una liga)',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It expands (it grows taller)',
                              'label_es': 'Se expande (se hace más alta)',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains exactly the same',
                              'label_es': 'Se queda exactamente igual',
                              'correct': False}],
                 'explain_en': 'The model shows a negative Poisson ratio (ν_xy = −0.37), meaning the '
                               'material expands in both directions simultaneously.',
                 'explain_es': 'El modelo muestra un coeficiente de Poisson negativo (ν_xy = −0.37), lo que '
                               'significa que el material se expande en ambas direcciones al mismo tiempo.',
                 'try_cta_en': 'Drag the right edge in the playground to see this auxetic expansion in '
                               'action.',
                 'try_cta_es': 'Jala el borde derecho en el simulador para ver esta expansión auxética en '
                               'acción.'},
         'glossary': [{'id': 'poisson-ratio',
                       'symbol': 'ν_xy',
                       'term_en': 'In-Plane Poisson Ratio',
                       'term_es': 'Coeficiente de Poisson en el Plano',
                       'plain_en': 'A measure of how a material narrows when stretched; a negative value '
                                   'means it actually gets wider.',
                       'plain_es': 'Una medida de cuánto se estrecha un material al estirarlo; un valor '
                                   'negativo significa que, en realidad, se hace más ancho.'},
                      {'id': 'shgc',
                       'symbol': 'SHGC',
                       'term_en': 'Solar Heat Gain Coefficient',
                       'term_es': 'Coeficiente de Ganancia de Calor Solar',
                       'plain_en': 'The fraction of solar radiation that passes through a window or facade '
                                   'into a building.',
                       'plain_es': 'La fracción de radiación solar que atraviesa una ventana o fachada hacia '
                                   'el interior de un edificio.'},
                      {'id': 'dihedral-angle',
                       'symbol': 'γ_2',
                       'term_en': 'Coupled Dihedral Angle',
                       'term_es': 'Ángulo Diedro Acoplado',
                       'plain_en': 'The interior angle formed between two intersecting flat faces of the '
                                   'folded origami.',
                       'plain_es': 'El ángulo interior que se forma entre dos caras planas que se '
                                   'intersectan en el origami plegado.'},
                      {'id': 'kawasaki-theorem',
                       'symbol': '∑ α_{2i} = π',
                       'term_en': "Kawasaki's Theorem",
                       'term_es': 'Teorema de Kawasaki',
                       'plain_en': 'A rule stating that for a fold to be flat-foldable, the sum of '
                                   'alternating angles around a vertex must equal 180 degrees.',
                       'plain_es': 'Una regla que dice que para que un pliegue sea plegable en plano, la '
                                   'suma de los ángulos alternos alrededor de un vértice debe ser de 180 '
                                   'grados.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Estimate Solar Shading Performance',
                            'title_es': 'Estima el Desempeño del Sombreado Solar',
                            'intro_en': 'We use the illustrative rule SHGC = 0.60 · (1 − 0.845 cos θ) to '
                                        'find the effective solar gain.',
                            'intro_es': 'Usamos la regla ilustrativa SHGC = 0.60 · (1 − 0.845 cos θ) para '
                                        'encontrar la ganancia solar efectiva.',
                            'step1_label_en': 'Step 1 · Full Example (θ = 36.0°)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (θ = 36.0°)',
                            'step1_body_en': 'SHGC = 0.60 · (1 − 0.845 · cos 36.0°) = 0.60 · (1 − 0.845 · '
                                             '0.809) = 0.60 · (1 − 0.683) = 0.60 · 0.317 ≈ 0.19.',
                            'step1_body_es': 'SHGC = 0.60 · (1 − 0.845 · cos 36.0°) = 0.60 · (1 − 0.845 · '
                                             '0.809) = 0.60 · (1 − 0.683) = 0.60 · 0.317 ≈ 0.19.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (θ = 10.0°)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (θ = 10.0°)',
                            'step2_body_en': 'SHGC = 0.60 · (1 − 0.845 · cos 10.0°) = 0.60 · (1 − 0.845 · '
                                             '0.985) = 0.60 · (1 − 0.832) = 0.60 · 0.168 ≈ 0.10.',
                            'step2_body_es': 'SHGC = 0.60 · (1 − 0.845 · cos 10.0°) = 0.60 · (1 − 0.845 · '
                                             '0.985) = 0.60 · (1 − 0.832) = 0.60 · 0.168 ≈ 0.10.',
                            'step3_label_en': 'Step 3 · Your Turn (θ = 80.0°)',
                            'step3_label_es': 'Paso 3 · Tu Turno (θ = 80.0°)',
                            'step3_question_en': 'Using the same formula, what is the estimated SHGC when '
                                                 'the fold angle θ is 80.0°?',
                            'step3_question_es': 'Usando la misma fórmula, ¿cuál es el SHGC estimado cuando '
                                                 'el ángulo de pliegue θ es de 80.0°?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0.51',
                                               'label_es': '0.51',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '0.19',
                                               'label_es': '0.19',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '0.05',
                                               'label_es': '0.05',
                                               'correct': False}],
                            'step3_explain_en': 'At θ = 80.0°, cos(80°) is small (≈ 0.174), making the term '
                                                '(1 − 0.845 · 0.174) larger, resulting in an SHGC of 0.51.',
                            'step3_explain_es': 'Con θ = 80.0°, el cos(80°) es pequeño (≈ 0.174), lo que '
                                                'hace que el término (1 − 0.845 · 0.174) sea más grande, '
                                                'resultando en un SHGC de 0.51.'},
         'micro_checks': [{'id': 'a10-c1',
                           'kicker_en': 'What Breaks If…? · Material Thickness',
                           'kicker_es': '¿Qué Se Rompe Si…? · Espesor del Material',
                           'question_en': 'The model assumes an ideal zero-thickness sheet. What is required '
                                          'if you use actual thick facade panels?',
                           'question_es': 'El modelo asume una hoja ideal de espesor cero. ¿Qué se requiere '
                                          'si usas paneles de fachada reales que tengan espesor?',
                           'choices': [{'id': 'a',
                                        'label_en': 'A higher Poisson ratio',
                                        'label_es': 'Un coeficiente de Poisson más alto',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Removing the Miura-ori pattern',
                                        'label_es': 'Eliminar el patrón de Miura-ori',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Offset hinges',
                                        'label_es': 'Bisagras compensadas (offset hinges)',
                                        'correct': True}],
                           'explain_en': 'Thick panels require offset hinges to prevent binding and allow '
                                         'the kinematic motion described by Tachi (2011).',
                           'explain_es': 'Los paneles gruesos requieren bisagras compensadas para evitar que '
                                         'se traben y permitir el movimiento cinemático descrito por Tachi '
                                         '(2011).'},
                          {'id': 'a10-c2',
                           'kicker_en': 'What Breaks If…? · Solar Gain',
                           'kicker_es': '¿Qué Se Rompe Si…? · Ganancia Solar',
                           'question_en': 'Based on the model values, what happens to the solar heat gain '
                                          '(SHGC) as the fold angle θ increases from 10.0° to 80.0°?',
                           'question_es': 'Según los valores del modelo, ¿qué pasa con la ganancia de calor '
                                          'solar (SHGC) a medida que el ángulo de pliegue θ aumenta de 10.0° '
                                          'a 80.0°?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It remains constant at 0.19',
                                        'label_es': 'Se mantiene constante en 0.19',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It increases (from 0.10 to 0.51)',
                                        'label_es': 'Aumenta (de 0.10 a 0.51)',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It decreases (from 0.51 to 0.10)',
                                        'label_es': 'Disminuye (de 0.51 a 0.10)',
                                        'correct': False}],
                           'explain_en': 'As θ increases, the shading effect decreases, allowing more solar '
                                         'radiation to pass through, raising the SHGC from 0.10 to 0.51.',
                           'explain_es': 'A medida que θ aumenta, el efecto de sombreado disminuye, '
                                         'permitiendo que pase más radiación solar y elevando el SHGC de '
                                         '0.10 a 0.51.'}]},
 'a11': {'slug': 'a11',
         'folio_id': 'A.11',
         'poe': {'kicker_en': 'Predict Before You Play · Force Mapping',
                 'kicker_es': 'Predice Antes de Jugar · Mapeo de Fuerzas',
                 'question_en': 'In the 3D reciprocal force polyhedra model, if you increase the area '
                                '$A_i^*$ of a specific face in the dual polyhedron, what happens to the '
                                'axial force $N_i$ of the corresponding structural bar?',
                 'question_es': 'En el modelo de poliedros recíprocos de fuerzas 3D, si aumentas el área '
                                '$A_i^*$ de una cara específica en el poliedro dual, ¿qué pasa con la fuerza '
                                'axial $N_i$ de la barra estructural correspondiente?',
                 'choices': [{'id': 'a',
                              'label_en': 'The axial force $N_i$ decreases',
                              'label_es': 'La fuerza axial $N_i$ disminuye',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The axial force $N_i$ increases',
                              'label_es': 'La fuerza axial $N_i$ aumenta',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The axial force $N_i$ remains constant',
                              'label_es': 'La fuerza axial $N_i$ se mantiene constante',
                              'correct': False}],
                 'explain_en': 'The model establishes that axial force is proportional to the face area '
                               '($N_i \text{ ∝ } A_i^*$). Therefore, a larger area directly results in a '
                               'higher axial force.',
                 'explain_es': 'El modelo establece que la fuerza axial es proporcional al área de la cara '
                               '($N_i \text{ ∝ } A_i^*$). Por lo tanto, un área más grande resulta '
                               'directamente en una fuerza axial mayor.',
                 'try_cta_en': 'Test this relationship by adjusting the reciprocal force scale in the '
                               'playground below.',
                 'try_cta_es': 'Prueba esta relación ajustando la escala de fuerza recíproca en el simulador '
                               'de abajo.'},
         'glossary': [{'id': 'airy-stress-surface',
                       'symbol': 'Φ',
                       'term_en': 'Airy Stress Surface',
                       'term_es': 'Superficie de Esfuerzo de Airy',
                       'plain_en': 'A mathematical surface where the curvature (second derivatives) '
                                   'represents the internal stresses of a 2D membrane.',
                       'plain_es': 'Una superficie matemática donde la curvatura (segundas derivadas) '
                                   'representa los esfuerzos internos de una membrana 2D.'},
                      {'id': 'reciprocal-polyhedra',
                       'symbol': 'Γ ↔ Γ^*',
                       'term_en': 'Reciprocal Polyhedra',
                       'term_es': 'Poliedros Recíprocos',
                       'plain_en': 'A pair of 3D shapes where every edge in one is perpendicular to a face '
                                   'in the other, mapping geometry to force.',
                       'plain_es': 'Un par de formas 3D donde cada arista de uno es perpendicular a una cara '
                                   'del otro, mapeando la geometría a la fuerza.'},
                      {'id': 'hessian-determinant',
                       'symbol': 'det(H_Φ)',
                       'term_en': 'Hessian Determinant',
                       'term_es': 'Determinante del Hessiano',
                       'plain_en': 'A value used to check if a surface is consistently curved in one '
                                   'direction; here, a positive value indicates a compressive state.',
                       'plain_es': 'Un valor usado para revisar si una superficie tiene una curvatura '
                                   'constante en una dirección; aquí, un valor positivo indica un estado de '
                                   'compresión.'},
                      {'id': 'sky-cooling-flux',
                       'symbol': 'q_net(T_a)',
                       'term_en': 'Sky-Cooling Net Flux',
                       'term_es': 'Flujo Neto de Enfriamiento Atmosférico',
                       'plain_en': 'The total heat energy leaving a surface toward the sky, accounting for '
                                   'both solar absorption and radiative cooling.',
                       'plain_es': 'La energía térmica total que sale de una superficie hacia el cielo, '
                                   'considerando tanto la absorción solar como el enfriamiento radiativo.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Equilibrium Temperature Drop',
                            'title_es': 'Calcula la Caída de Temperatura de Equilibrio',
                            'intro_en': 'This example uses the relation $\\Delta T_{eq} = -q_{net}(T_a) / '
                                        'h_{comb}$ to find the temperature shift of an exposed roof.',
                            'intro_es': 'Este ejemplo usa la relación $\\Delta T_{eq} = -q_{net}(T_a) / '
                                        'h_{comb}$ para hallar el cambio de temperatura de un techo '
                                        'expuesto.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'Given $q_{net}(T_a) = 98.4 \text{ W/m}^2$ and $h_{comb} = '
                                             '13.9 \text{ W/(m}^2\text{·K)}$, the temperature drop is '
                                             '$\\Delta T_{eq} = -98.4 / 13.9 \text{ ≈ } -7.08 \text{ °C}$.',
                            'step1_body_es': 'Dados $q_{net}(T_a) = 98.4 \text{ W/m}^2$ y $h_{comb} = 13.9 \t'
                                             'ext{ W/(m}^2\text{·K)}$, la caída de temperatura es $\\Delta '
                                             'T_{eq} = -98.4 / 13.9 \text{ ≈ } -7.08 \text{ °C}$.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Variable Flux)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Flujo Variable)',
                            'step2_body_en': 'If the net flux $q_{net}(T_a)$ increases to $150 \text{ '
                                             'W/m}^2$ while $h_{comb}$ remains $13.9 \text{ W/(m}^2\t'
                                             'ext{·K)}$, the new $\\Delta T_{eq}$ is calculated as $-150 / '
                                             '13.9 \text{ ≈ } -10.79 \text{ °C}$.',
                            'step2_body_es': 'Si el flujo neto $q_{net}(T_a)$ aumenta a $150 \text{ W/m}^2$ '
                                             'mientras $h_{comb}$ se mantiene en $13.9 \text{ W/(m}^2\t'
                                             'ext{·K)}$, la nueva $\\Delta T_{eq}$ se calcula como $-150 / '
                                             '13.9 \text{ ≈ } -10.79 \text{ °C}$.',
                            'step3_label_en': 'Step 3 · Your Turn (Doubled Flux)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Flujo Duplicado)',
                            'step3_question_en': 'If the net flux $q_{net}(T_a)$ doubles from the baseline '
                                                 '$98.4 \text{ W/m}^2$ to $196.8 \text{ W/m}^2$, and '
                                                 '$h_{comb}$ stays $13.9 \text{ W/(m}^2\text{·K)}$, what is '
                                                 'the new $\\Delta T_{eq}$?',
                            'step3_question_es': 'Si el flujo neto $q_{net}(T_a)$ se duplica desde el valor '
                                                 'base de $98.4 \text{ W/m}^2$ a $196.8 \text{ W/m}^2$, y '
                                                 '$h_{comb}$ sigue siendo $13.9 \text{ W/(m}^2\text{·K)}$, '
                                                 '¿cuál es la nueva $\\Delta T_{eq}$?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '≈ −14.16 °C',
                                               'label_es': '≈ −14.16 °C',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '≈ −3.54 °C',
                                               'label_es': '≈ −3.54 °C',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '≈ 0 °C',
                                               'label_es': '≈ 0 °C',
                                               'correct': False}],
                            'step3_explain_en': 'Doubling the numerator in the equation $\\Delta T_{eq} = '
                                                '-196.8 / 13.9$ results in exactly double the original '
                                                'temperature drop of $-7.08 \text{ °C}$.',
                            'step3_explain_es': 'Duplicar el numerador en la ecuación $\\Delta T_{eq} = '
                                                '-196.8 / 13.9$ resulta exactamente en el doble de la caída '
                                                'de temperatura original de $-7.08 \text{ °C}$.'},
         'micro_checks': [{'id': 'a11-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'In the 2D Airy model, what happens to the structural state if the '
                                          'Hessian determinant $\\det(H_\\Phi)$ becomes negative while '
                                          '$\\Phi_{xx}$ and $\\Phi_{yy}$ are negative?',
                           'question_es': 'En el modelo 2D de Airy, ¿qué pasa con el estado estructural si '
                                          'el determinante del Hessiano $\\det(H_\\Phi)$ se vuelve negativo '
                                          'mientras $\\Phi_{xx}$ y $\\Phi_{yy}$ son negativos?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The structure becomes more stable',
                                        'label_es': 'La estructura se vuelve más estable',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The axial forces vanish',
                                        'label_es': 'Las fuerzas axiales desaparecen',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The model is no longer purely compressive',
                                        'label_es': 'El modelo ya no es puramente compresivo',
                                        'correct': True}],
                           'explain_en': 'A positive $\\det(H_\\Phi)$ combined with negative diagonal terms '
                                         'is required to ensure the 2D model is compressive under the load '
                                         'case.',
                           'explain_es': 'Se requiere un $\\det(H_\\Phi)$ positivo combinado con términos '
                                         'diagonales negativos para asegurar que el modelo 2D sea compresivo '
                                         'bajo el caso de carga.'},
                          {'id': 'a11-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'You find the value $t = 52 \text{ mm}$ in the folio. Can you use '
                                          'this thickness to design a real-world zero-rebar floor?',
                           'question_es': 'Encuentras el valor $t = 52 \text{ mm}$ en el folio. ¿Puedes usar '
                                          'este espesor para diseñar un piso sin varillas de acero en la '
                                          'vida real?',
                           'choices': [{'id': 'a',
                                        'label_en': 'No, this is an explanatory model, not a design method',
                                        'label_es': 'No, este es un modelo explicativo, no un método de '
                                                    'diseño',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Yes, provided the $\\det(H_\\Phi)$ is +1.84',
                                        'label_es': 'Sí, siempre que el $\\det(H_\\Phi)$ sea +1.84',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Yes, if the roof is exposed to the sky',
                                        'label_es': 'Sí, si el techo está expuesto al cielo',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states it is an explanatory model and that '
                                         'none of its untested numbers may be used on a real structure.',
                           'explain_es': 'El folio establece explícitamente que es un modelo explicativo y '
                                         'que ninguno de sus números no probados puede usarse en una '
                                         'estructura real.'}]},
 'a12': {'slug': 'a12',
         'folio_id': 'A.12',
         'poe': {'kicker_en': 'Predict Before You Play · Structural Stability',
                 'kicker_es': 'Predice Antes de Jugar · Estabilidad Estructural',
                 'question_en': 'If you increase the cable prestress t_0 from 185 kN to a higher value, what '
                                'happens to the stability of the floating struts?',
                 'question_es': 'Si aumentas el preestrés de los cables t_0 de 185 kN a un valor más alto, '
                                '¿qué pasa con la estabilidad de los puntales flotantes?',
                 'choices': [{'id': 'a',
                              'label_en': 'The structure becomes slack and loses its shape',
                              'label_es': 'La estructura se afloja y pierde su forma',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The aerial mass per square meter increases significantly',
                              'label_es': 'La masa aérea por metro cuadrado aumenta significativamente',
                              'correct': False},
                             {'id': 'c',
                              'label_en': 'The structure stiffens as K_G(t_0) becomes more positive on '
                                          'mechanism modes',
                              'label_es': 'La estructura se rigidiza ya que K_G(t_0) se vuelve más positiva '
                                          'en los modos de mecanismo',
                              'correct': True}],
                 'explain_en': 'Prestress t_0 makes the geometric stiffness matrix K_G(t_0) positive on '
                               'mechanism modes, which prevents the floating struts from collapsing. This is '
                               'an idealized model where t_0 = 185 kN provides a tangent stiffness of +42.8 '
                               'kN/m.',
                 'explain_es': 'El preestrés t_0 hace que la matriz de rigidez geométrica K_G(t_0) sea '
                               'positiva en los modos de mecanismo, evitando que los puntales flotantes '
                               'colapsen. En este modelo idealizado, un t_0 = 185 kN brinda una rigidez '
                               'tangente de +42.8 kN/m.',
                 'try_cta_en': 'Adjust the Cable Prestress slider in the playground to see how it affects '
                               "the dome's rigidity.",
                 'try_cta_es': 'Ajusta el deslizador de Preestrés de Cables en el simulador para ver cómo '
                               'afecta la rigidez del domo.'},
         'glossary': [{'id': 'tensegrity-framework',
                       'symbol': 'Tensegrity',
                       'term_en': 'Tensegrity Framework',
                       'term_es': 'Marco de Tensegridad',
                       'plain_en': 'A structural system where isolated compression struts are held in place '
                                   'by a continuous network of tensioned cables.',
                       'plain_es': 'Un sistema estructural donde puntales de compresión aislados se '
                                   'mantienen en su lugar mediante una red continua de cables tensados.'},
                      {'id': 'equilibrium-matrix-a',
                       'symbol': 'A',
                       'term_en': 'Equilibrium Matrix',
                       'term_es': 'Matriz de Equilibrio',
                       'plain_en': 'A mathematical tool used to identify both the self-stress states and the '
                                   'mechanisms (movements) of a structure.',
                       'plain_es': 'Una herramienta matemática usada para identificar tanto los estados de '
                                   'auto-estrés como los mecanismos (movimientos) de una estructura.'},
                      {'id': 'geometric-stiffness-kg',
                       'symbol': 'K_G',
                       'term_en': 'Geometric Stiffness',
                       'term_es': 'Rigidez Geométrica',
                       'plain_en': 'The additional stiffness a structure gains from the internal tension of '
                                   "its cables, rather than the material's own rigidity.",
                       'plain_es': 'La rigidez adicional que gana una estructura gracias a la tensión '
                                   'interna de sus cables, más allá de la rigidez propia del material.'},
                      {'id': 'radiative-sky-cooling',
                       'symbol': 'q_net',
                       'term_en': 'Radiative Sky-Cooling',
                       'term_es': 'Enfriamiento Radiativo del Cielo',
                       'plain_en': 'A process that cools a surface by emitting infrared heat through the '
                                   '8–13 μm atmospheric window into deep space.',
                       'plain_es': 'Un proceso que enfría una superficie emitiendo calor infrarrojo a través '
                                   'de la ventana atmosférica de 8–13 μm hacia el espacio profundo.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Net Cooling Flux',
                            'title_es': 'Calcula el Flujo Neto de Enfriamiento',
                            'intro_en': 'The net cooling flux q_net is the difference between the sky '
                                        'exchange and the solar heat absorbed.',
                            'intro_es': 'El flujo neto de enfriamiento q_net es la diferencia entre el '
                                        'intercambio con el cielo y el calor solar absorbido.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'Given: Sky exchange = 128.4 W/m², R_solar = 0.97, and I_sun = '
                                             '1,000 W/m². Absorption = (1 − 0.97) × 1,000 = 30 W/m². '
                                             'Therefore, q_net = 128.4 − 30 = 98.4 W/m².',
                            'step1_body_es': 'Datos: Intercambio con el cielo = 128.4 W/m², R_solar = 0.97 e '
                                             'I_sun = 1,000 W/m². Absorción = (1 − 0.97) × 1,000 = 30 W/m². '
                                             'Por lo tanto, q_net = 128.4 − 30 = 98.4 W/m².',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Absorption Focus)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Enfoque en Absorción)',
                            'step2_body_en': 'If R_solar is 0.97 and I_sun is 1,000 W/m², the absorption '
                                             'remains 30 W/m². To find q_net, subtract this 30 W/m² from the '
                                             'fixed sky exchange of 128.4 W/m².',
                            'step2_body_es': 'Si R_solar es 0.97 e I_sun es 1,000 W/m², la absorción sigue '
                                             'siendo 30 W/m². Para hallar q_net, resta estos 30 W/m² al '
                                             'intercambio fijo con el cielo de 128.4 W/m².',
                            'step3_label_en': 'Step 3 · Your Turn (Final Calculation)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Cálculo Final)',
                            'step3_question_en': 'Using the values from Step 1 and 2, what is the final net '
                                                 'daytime sky-cooling flux q_net?',
                            'step3_question_es': 'Usando los valores de los Pasos 1 y 2, ¿cuál es el flujo '
                                                 'neto final de enfriamiento diurno q_net?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '158.4 W/m²',
                                               'label_es': '158.4 W/m²',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '98.4 W/m²',
                                               'label_es': '98.4 W/m²',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '30.0 W/m²',
                                               'label_es': '30.0 W/m²',
                                               'correct': False}],
                            'step3_explain_en': 'The net flux is the sky exchange (128.4 W/m²) minus the '
                                                'solar absorption (30 W/m²), resulting in 98.4 W/m².',
                            'step3_explain_es': 'El flujo neto es el intercambio con el cielo (128.4 W/m²) '
                                                'menos la absorción solar (30 W/m²), resultando en 98.4 '
                                                'W/m².'},
         'micro_checks': [{'id': 'a12-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if a designer uses the 185 kN prestress value from '
                                          'this folio to build a real structure?',
                           'question_es': '¿Qué pasa si un diseñador usa el valor de preestrés de 185 kN de '
                                          'este folio para construir una estructura real?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The structure is guaranteed to be safe',
                                        'label_es': 'Se garantiza que la estructura sea segura',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The radiative cooling will fail',
                                        'label_es': 'El enfriamiento radiativo fallará',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It ignores critical risks like strut buckling and wind '
                                                    'flutter',
                                        'label_es': 'Ignora riesgos críticos como el pandeo de los puntales '
                                                    'y el flameo por viento',
                                        'correct': True}],
                           'explain_en': 'This folio is an explanatory model, not a design method; it omits '
                                         'real-world factors like strut buckling, cable slackening, and '
                                         'support movement.',
                           'explain_es': 'Este folio es un modelo explicativo, no un método de diseño; omite '
                                         'factores del mundo real como el pandeo de puntales, el '
                                         'aflojamiento de cables y el movimiento de los soportes.'},
                          {'id': 'a12-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If the solar reflectivity R_solar decreases (meaning the surface '
                                          'absorbs more heat), how is the net cooling flux q_net affected?',
                           'question_es': 'Si la reflectividad solar R_solar disminuye (lo que significa que '
                                          'la superficie absorbe más calor), ¿cómo se ve afectado el flujo '
                                          'neto de enfriamiento q_net?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The net cooling flux q_net decreases',
                                        'label_es': 'El flujo neto de enfriamiento q_net disminuye',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The net cooling flux q_net increases',
                                        'label_es': 'El flujo neto de enfriamiento q_net aumenta',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The temperature difference ΔT becomes more negative',
                                        'label_es': 'La diferencia de temperatura ΔT se vuelve más negativa',
                                        'correct': False}],
                           'explain_en': 'A lower R_solar increases the solar absorption term (1 − R_solar) '
                                         'I_sun, which subtracts more from the sky exchange, reducing the '
                                         'net cooling flux.',
                           'explain_es': 'Un R_solar más bajo aumenta el término de absorción solar (1 − '
                                         'R_solar) I_sun, lo que resta más al intercambio con el cielo y '
                                         'reduce el flujo neto de enfriamiento.'}]},
 'a13': {'slug': 'a13',
         'folio_id': 'A.13',
         'poe': {'kicker_en': 'Predict Before You Play · The Inversion Intuition',
                 'kicker_es': 'Predice Antes de Jugar · La Intuición de la Inversión',
                 'question_en': 'If you use a hanging cloth to find a shape and then flip it over to build a '
                                'concrete dome, what happens to the internal forces?',
                 'question_es': 'Si usas una tela colgada para encontrar una forma y luego la volteas para '
                                'construir una cúpula de concreto, ¿qué pasa con las fuerzas internas?',
                 'choices': [{'id': 'a',
                              'label_en': 'They transform into bending moments',
                              'label_es': 'Se transforman en momentos de flexión',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'Pure tension becomes pure compression',
                              'label_es': 'La tensión pura se convierte en compresión pura',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'Pure compression becomes pure tension',
                              'label_es': 'La compresión pura se convierte en tensión pura',
                              'correct': False}],
                 'explain_en': 'A hanging sheet carries gravity load in pure membrane tension. When '
                               'inverted, this rigid geometry channels the same load along compression-only '
                               'trajectories.',
                 'explain_es': 'Una tela colgada soporta la carga de gravedad en tensión pura de membrana. '
                               'Al invertirse, esta geometría rígida canaliza la misma carga a través de '
                               'trayectorias de solo compresión.',
                 'try_cta_en': 'Test this inversion logic in the playground below by freezing and flipping '
                               'the cloth.',
                 'try_cta_es': 'Prueba esta lógica de inversión en el simulador de abajo congelando y '
                               'volteando la tela.'},
         'glossary': [{'id': 'funicular-form',
                       'symbol': 'funicular',
                       'term_en': 'Funicular Form',
                       'term_es': 'Forma Funicular',
                       'plain_en': 'The natural shape a flexible cable takes under a load, which can be '
                                   'inverted to create a structure that only feels compression.',
                       'plain_es': 'La forma natural que toma un cable flexible bajo una carga, la cual '
                                   'puede invertirse para crear una estructura que solo siente compresión.'},
                      {'id': 'zoelly-buckling',
                       'symbol': 'p_cr^cl',
                       'term_en': 'Zoelly Classical Buckling',
                       'term_es': 'Pandeo Clásico de Zoelly',
                       'plain_en': 'The theoretical maximum pressure a perfectly smooth, ideal spherical '
                                   'shell can withstand before it suddenly snaps.',
                       'plain_es': 'La presión máxima teórica que una cáscara esférica ideal y perfectamente '
                                   'lisa puede soportar antes de colapsar repentinamente.'},
                      {'id': 'knockdown-factor',
                       'symbol': 'γ_kd',
                       'term_en': 'Knockdown Factor',
                       'term_es': 'Factor de Reducción (Knockdown)',
                       'plain_en': 'A multiplier used to lower the theoretical strength of a shell to '
                                   'account for real-world imperfections like tiny dents.',
                       'plain_es': 'Un multiplicador usado para reducir la resistencia teórica de una '
                                   'cáscara y así considerar imperfecciones reales, como pequeños '
                                   'hundimientos.'},
                      {'id': 'membrane-stress',
                       'symbol': 'σ_mem',
                       'term_en': 'Membrane Stress',
                       'term_es': 'Esfuerzo de Membrana',
                       'plain_en': 'Internal stress that acts parallel to the surface of the shell, avoiding '
                                   "the 'bending' that happens in thick beams.",
                       'plain_es': 'Esfuerzo interno que actúa paralelo a la superficie de la cáscara, '
                                   'evitando la flexión que ocurre en las vigas gruesas.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Buckling Pressure',
                            'title_es': 'Calcula la Presión de Pandeo',
                            'intro_en': 'This educational example uses the Zoelly sphere formula with E = 30.0 GPa '
                                        '= 30.0 × 10⁶ kN/m² and unrounded R = 3,341 / 105 ≈ 31.819 m (not a design '
                                        'check).',
                            'intro_es': 'Este ejemplo educativo usa la fórmula de esfera de Zoelly con E = 30.0 GPa '
                                        '= 30.0 × 10⁶ kN/m² y R = 3,341 / 105 ≈ 31.819 m sin truncar (no es diseño).',
                            'step1_label_en': 'Step 1 · Full Example (Baseline t = 90.0 mm)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base t = 90.0 mm)',
                            'step1_body_en': 'For E = 30.0 × 10⁶ kN/m², ν = 0.20, t = 0.090 m, and R = 31.819 m, '
                                             'classical buckling pressure is p_cr^cl = (2 × 30.0 × 10⁶ / '
                                             '√(3(1 − 0.20²))) × (0.090 / 31.819)² = 282.9 kN/m².',
                            'step1_body_es': 'Para E = 30.0 × 10⁶ kN/m², ν = 0.20, t = 0.090 m y R = 31.819 m, '
                                             'la presión de pandeo clásica es p_cr^cl = (2 × 30.0 × 10⁶ / '
                                             '√(3(1 − 0.20²))) × (0.090 / 31.819)² = 282.9 kN/m².',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Doubling 60.0 mm → 120.0 mm)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Duplicar 60.0 mm → 120.0 mm)',
                            'step2_body_en': 'At t = 60.0 mm, unrounded p_cr^cl = 125.714 kN/m² (125.7 kN/m²). '
                                             'Doubling thickness to t = 120.0 mm multiplies (t/R)² by 2² = 4, '
                                             'giving p_cr^cl = 4 × 125.714 = 502.9 kN/m² on the slider.',
                            'step2_body_es': 'Con t = 60.0 mm, p_cr^cl sin redondear vale 125.714 kN/m² (125.7 '
                                             'kN/m²). Al duplicar el espesor a t = 120.0 mm, (t/R)² sube por 2² = 4 '
                                             'y da p_cr^cl = 4 × 125.714 = 502.9 kN/m² en el deslizador.',
                            'step3_label_en': 'Step 3 · Your Turn (Thickness Decrease)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Reducción de Espesor)',
                            'step3_question_en': 'If the thickness is reduced to t = 45.0 mm (half of the '
                                                 'original 90.0 mm), what happens to the classical buckling '
                                                 'pressure p_cr^cl?',
                            'step3_question_es': 'Si el espesor se reduce a t = 45.0 mm (la mitad de los '
                                                 '90.0 mm originales), ¿qué pasa con la presión de pandeo '
                                                 'clásica p_cr^cl?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It is reduced by half',
                                               'label_es': 'Se reduce a la mitad',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'It remains unchanged',
                                               'label_es': 'Se mantiene sin cambios',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It drops to 1/4 of the original value',
                                               'label_es': 'Cae a 1/4 del valor original',
                                               'correct': True}],
                            'step3_explain_en': 'The buckling pressure scales quadratically with thickness '
                                                '(t²). Reducing thickness by half results in a factor of '
                                                '(0.5)² = 0.25.',
                            'step3_explain_es': 'La presión de pandeo escala cuadráticamente con el espesor '
                                                '(t²). Reducir el espesor a la mitad resulta en un factor de '
                                                '(0.5)² = 0.25.'},
         'micro_checks': [{'id': 'a13-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What is the primary effect of introducing tiny inward dimples '
                                          'into the spherical shell geometry?',
                           'question_es': '¿Cuál es el efecto principal de introducir pequeños hundimientos '
                                          '(dimples) en la geometría de la cáscara esférica?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The buckling capacity is sharply reduced',
                                        'label_es': 'La capacidad de pandeo se reduce drásticamente',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The material reaches its crushing strength faster',
                                        'label_es': 'El material alcanza su resistencia al aplastamiento más '
                                                    'rápido',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The shell becomes more resistant to snap-through',
                                        'label_es': 'La cáscara se vuelve más resistente al colapso '
                                                    'repentino',
                                        'correct': False}],
                           'explain_en': 'Small inward dimples disturb the curvature and trigger elastic '
                                         'snap-through buckling well before the Zoelly theoretical limit is '
                                         'reached.',
                           'explain_es': 'Los pequeños hundimientos internos perturban la curvatura y '
                                         'disparan el pandeo elástico mucho antes de alcanzar el límite '
                                         'teórico de Zoelly.'},
                          {'id': 'a13-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Why does material crushing not govern the failure of the '
                                          'idealized model described in the folio?',
                           'question_es': '¿Por qué el aplastamiento del material no gobierna la falla del '
                                          'modelo idealizado descrito en el folio?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The shell is too thick to crush',
                                        'label_es': 'La cáscara es demasiado gruesa para aplastarse',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The membrane stress (0.587 MPa) is under 2% of the '
                                                    'concrete strength (35 MPa)',
                                        'label_es': 'El esfuerzo de membrana (0.587 MPa) es menor al 2% de '
                                                    'la resistencia del concreto (35 MPa)',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The curvature radius is too large for crushing to occur',
                                        'label_es': 'El radio de curvatura es demasiado grande para que '
                                                    'ocurra el aplastamiento',
                                        'correct': False}],
                           'explain_en': 'The calculated membrane stress of 0.587 MPa is negligible compared '
                                         'to the assumed 35 MPa compressive strength of the concrete.',
                           'explain_es': 'El esfuerzo de membrana calculado de 0.587 MPa es insignificante '
                                         'comparado con la resistencia a la compresión asumida de 35 MPa del '
                                         'concreto.'}]},
 'a14': {'slug': 'a14',
         'folio_id': 'A.14',
         'poe': {'kicker_en': 'Predict Before You Play · Geometry vs. Force',
                 'kicker_es': 'Predice Antes de Jugar · Geometría vs. Fuerza',
                 'question_en': 'If you increase the corner rise (h) while keeping the semi-span (a, b) and '
                                'load (q₀) constant, what happens to the membrane shear force (Nₓᵧ)?',
                 'question_es': 'Si aumentas la altura de la esquina (h) manteniendo el semi-claro (a, b) y '
                                'la carga (q₀) constantes, ¿qué pasa con la fuerza de cortante de membrana '
                                '(Nₓᵧ)?',
                 'choices': [{'id': 'a', 'label_en': 'It increases', 'label_es': 'Aumenta', 'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases',
                              'label_es': 'Disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains unchanged',
                              'label_es': 'Se mantiene igual',
                              'correct': False}],
                 'explain_en': 'The formula Nₓᵧ = (q₀ a b) / (2 h) shows that the shear force is inversely '
                               'proportional to the rise h. Increasing the denominator reduces the resulting '
                               'force.',
                 'explain_es': 'La fórmula Nₓᵧ = (q₀ a b) / (2 h) muestra que la fuerza de cortante es '
                               'inversamente proporcional a la altura h. Al aumentar el denominador, la '
                               'fuerza resultante disminuye.',
                 'try_cta_en': 'Test this relationship by adjusting the rise slider in the playground below.',
                 'try_cta_es': 'Prueba esta relación ajustando el deslizador de altura en el simulador de '
                               'abajo.'},
         'glossary': [{'id': 'hyperbolic-paraboloid',
                       'symbol': 'Hypar',
                       'term_en': 'Hyperbolic Paraboloid',
                       'term_es': 'Paraboloide Hiperbólico',
                       'plain_en': 'A doubly curved surface shaped like a saddle, where every point has a '
                                   'negative Gaussian curvature.',
                       'plain_es': 'Una superficie con doble curvatura en forma de silla de montar, donde '
                                   'cada punto tiene una curvatura gaussiana negativa.'},
                      {'id': 'doubly-ruled-surface',
                       'symbol': 'Ruled Surface',
                       'term_en': 'Doubly-Ruled Surface',
                       'term_es': 'Superficie Doblemente Reglada',
                       'plain_en': 'A curved surface that can be created entirely by moving straight lines '
                                   'in two different directions.',
                       'plain_es': 'Una superficie curva que puede crearse totalmente moviendo líneas rectas '
                                   'en dos direcciones diferentes.'},
                      {'id': 'membrane-shear',
                       'symbol': 'Nₓᵧ',
                       'term_en': 'Membrane Shear',
                       'term_es': 'Cortante de Membrana',
                       'plain_en': 'The internal force acting parallel to the surface plane, which in hypars '
                                   'carries the gravity load without bending.',
                       'plain_es': 'La fuerza interna que actúa paralela al plano de la superficie, que en '
                                   'los hypars soporta la carga de gravedad sin doblarse.'},
                      {'id': 'anticlastic-curvature',
                       'symbol': 'κ < 0',
                       'term_en': 'Anticlastic Curvature',
                       'term_es': 'Curvatura Anticlástica',
                       'plain_en': 'A surface where the two principal curvatures bend in opposite '
                                   'directions, like a saddle or a Pringles chip.',
                       'plain_es': 'Una superficie donde las dos curvaturas principales se doblan en '
                                   'direcciones opuestas, como una silla de montar o una papa Pringle.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Shear and Stress',
                            'title_es': 'Calcula el Cortante y el Esfuerzo',
                            'intro_en': "This example uses Pucher's flat-projection model to find the "
                                        'internal forces of a 40 mm concrete shell.',
                            'intro_es': 'Este ejemplo usa el modelo de proyección plana de Pucher para '
                                        'hallar las fuerzas internas de una cascarón de concreto de 40 mm.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'For a = b = 12.0 m, h = 4.0 m, and q₀ = 1.741 kN/m², the shear '
                                             'is Nₓᵧ = (1.741 × 12 × 12) / (2 × 4) = 31.35 kN/m. The '
                                             'compressive stress is σ₂ = -Nₓᵧ / t = -31.35 / 0.040 = -783.75 '
                                             'kPa (≈ -0.784 MPa).',
                            'step1_body_es': 'Para a = b = 12.0 m, h = 4.0 m y q₀ = 1.741 kN/m², el cortante '
                                             'es Nₓᵧ = (1.741 × 12 × 12) / (2 × 4) = 31.35 kN/m. El esfuerzo '
                                             'de compresión es σ₂ = -Nₓᵧ / t = -31.35 / 0.040 = -783.75 kPa '
                                             '(≈ -0.784 MPa).',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Changing Rise)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Cambiando la Altura)',
                            'step2_body_en': 'If we reduce the rise to h = 2.0 m, the shear becomes Nₓᵧ = '
                                             '(1.741 × 12 × 12) / (2 × 2) = 62.7 kN/m. Now, calculate the '
                                             'new stress σ₂ using the same thickness t = 40 mm.',
                            'step2_body_es': 'Si reducimos la altura a h = 2.0 m, el cortante pasa a ser Nₓᵧ '
                                             '= (1.741 × 12 × 12) / (2 × 2) = 62.7 kN/m. Ahora, calcula el '
                                             'nuevo esfuerzo σ₂ usando el mismo espesor t = 40 mm.',
                            'step3_label_en': 'Step 3 · Your Turn (Stress Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Chequeo de Esfuerzo)',
                            'step3_question_en': 'Based on the shear force of 62.7 kN/m from Step 2, what is '
                                                 'the resulting principal compressive stress σ₂?',
                            'step3_question_es': 'Basándote en la fuerza de cortante de 62.7 kN/m del Paso '
                                                 '2, ¿cuál es el esfuerzo de compresión principal σ₂ '
                                                 'resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '≈ -1.57 MPa',
                                               'label_es': '≈ -1.57 MPa',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '≈ -0.78 MPa',
                                               'label_es': '≈ -0.78 MPa',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '≈ -0.39 MPa',
                                               'label_es': '≈ -0.39 MPa',
                                               'correct': False}],
                            'step3_explain_en': 'Stress is calculated as σ₂ = -Nₓᵧ / t. For Nₓᵧ = 62.7 kN/m '
                                                'and t = 0.040 m, σ₂ = -62.7 / 0.040 = -1567.5 kPa, which is '
                                                'approximately -1.57 MPa.',
                            'step3_explain_es': 'El esfuerzo se calcula como σ₂ = -Nₓᵧ / t. Para Nₓᵧ = 62.7 '
                                                'kN/m y t = 0.040 m, σ₂ = -62.7 / 0.040 = -1567.5 kPa, que '
                                                'es aproximadamente -1.57 MPa.'},
         'micro_checks': [{'id': 'a14-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'The Pucher flat-projection model assumes pure membrane behavior. '
                                          'Which physical factor falsifies this model in real cantilevered '
                                          'umbrellas?',
                           'question_es': 'El modelo de proyección plana de Pucher asume un comportamiento '
                                          'de membrana pura. ¿Qué factor físico invalida este modelo en '
                                          'sombrillas en voladizo reales?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The use of straight-line rulings',
                                        'label_es': 'El uso de reglas de líneas rectas',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Uniform plan-projected gravity loads',
                                        'label_es': 'Cargas de gravedad uniformes proyectadas en planta',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Free-edge boundary bending and buckling',
                                        'label_es': 'El pandeo y la flexión en los bordes libres',
                                        'correct': True}],
                           'explain_en': 'The idealized model ignores bending moments. In reality, free '
                                         'edges and thin-shell buckling govern the failure of physical hypar '
                                         'umbrellas.',
                           'explain_es': 'El modelo idealizado ignora los momentos flectores. En la '
                                         'realidad, los bordes libres y el pandeo de la cascarón delgada '
                                         'gobiernan la falla de las sombrillas hypar físicas.'},
                          {'id': 'a14-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Compared to a standard 200 mm solid flat slab, how much concrete '
                                          'volume does the 40 mm shell field save in the model?',
                           'question_es': 'Comparado con una losa plana sólida estándar de 200 mm, ¿cuánto '
                                          'volumen de concreto ahorra el campo de la cascarón de 40 mm en el '
                                          'modelo?',
                           'choices': [{'id': 'a', 'label_en': '80.0%', 'label_es': '80.0%', 'correct': True},
                                       {'id': 'b',
                                        'label_en': '20.1%',
                                        'label_es': '20.1%',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '40.0%',
                                        'label_es': '40.0%',
                                        'correct': False}],
                           'explain_en': 'The 40 mm shell thickness represents an 80.0% reduction in '
                                         'concrete volume compared to a 200 mm solid slab.',
                           'explain_es': 'El espesor de 40 mm de la cascarón representa una reducción del '
                                         '80.0% en el volumen de concreto comparado con una losa sólida de '
                                         '200 mm.'}]},
 'a15': {'slug': 'a15',
         'folio_id': 'A.15',
         'poe': {'kicker_en': 'Predict Before You Play · Intuition Check',
                 'kicker_es': 'Predice Antes de Jugar · Chequeo de Intuición',
                 'question_en': 'If you double the force density q from 10 kN/m to 20 kN/m while keeping the '
                                'roof load w constant, what happens to the center sag?',
                 'question_es': 'Si duplicas la densidad de fuerza q de 10 kN/m a 20 kN/m manteniendo '
                                'constante la carga del techo w, ¿qué pasa con la flecha central?',
                 'choices': [{'id': 'a', 'label_en': 'It increases', 'label_es': 'Aumenta', 'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases',
                              'label_es': 'Disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It stays the same',
                              'label_es': 'Se queda igual',
                              'correct': False}],
                 'explain_en': 'The continuous membrane sag is defined by z_c = 0.07367 w L² / q. Because q '
                               'is in the denominator, increasing the force density reduces the sag.',
                 'explain_es': 'La flecha de la membrana continua se define como z_c = 0.07367 w L² / q. '
                               'Como la q está en el denominador, aumentar la densidad de fuerza reduce la '
                               'flecha.',
                 'try_cta_en': 'Test this inverse relationship by adjusting the force density slider in the '
                               'playground below.',
                 'try_cta_es': 'Prueba esta relación inversa ajustando el deslizador de densidad de fuerza '
                               'en el simulador de abajo.'},
         'glossary': [{'id': 'force-density',
                       'symbol': 'q',
                       'term_en': 'Force Density',
                       'term_es': 'Densidad de Fuerza',
                       'plain_en': "The ratio of a cable's tension to its length, which simplifies complex "
                                   'shape-finding into a linear system.',
                       'plain_es': 'La relación entre la tensión de un cable y su longitud; sirve para '
                                   'simplificar la búsqueda de la forma en un sistema lineal.'},
                      {'id': 'branch-node-matrix',
                       'symbol': 'C',
                       'term_en': 'Branch–Node Matrix',
                       'term_es': 'Matriz Rama-Nodo',
                       'plain_en': 'A mathematical map that tells the computer which cables (branches) are '
                                   'connected to which joints (nodes).',
                       'plain_es': 'Un mapa matemático que le dice a la computadora qué cables (ramas) están '
                                   'conectados a qué nodos.'},
                      {'id': 'center-sag',
                       'symbol': 'z_max',
                       'term_en': 'Center Sag',
                       'term_es': 'Flecha Central',
                       'plain_en': 'The maximum vertical distance the center of the net drops from its '
                                   'supports.',
                       'plain_es': 'La distancia vertical máxima que cae el centro de la red respecto a sus '
                                   'apoyos.'},
                      {'id': 'membrane-limit',
                       'symbol': 'z_c',
                       'term_en': 'Continuous Membrane Limit',
                       'term_es': 'Límite de Membrana Continua',
                       'plain_en': 'The theoretical shape the net would take if it were a perfectly smooth '
                                   'sheet instead of individual cables.',
                       'plain_es': 'La forma teórica que tendría la red si fuera una hoja perfectamente lisa '
                                   'en lugar de cables individuales.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Continuous Membrane Sag',
                            'title_es': 'Calcula la Flecha de la Membrana Continua',
                            'intro_en': 'We use the relation z_c = 0.07367 w L² / q to find the theoretical '
                                        "limit of the net's sag.",
                            'intro_es': 'Usamos la relación z_c = 0.07367 w L² / q para encontrar el límite '
                                        'teórico de la flecha de la red.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'For L = 30.0 m, w = 0.30 kN/m², and q = 10 kN/m: z_c = 0.07367 '
                                             '× 0.30 × 30² / 10 = 1.989 m.',
                            'step1_body_es': 'Para L = 30.0 m, w = 0.30 kN/m² y q = 10 kN/m: z_c = 0.07367 × '
                                             '0.30 × 30² / 10 = 1.989 m.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Increased Load)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Carga Aumentada)',
                            'step2_body_en': 'If the roof load w increases to 0.60 kN/m² (double) while L '
                                             'and q stay the same: z_c = 0.07367 × 0.60 × 900 / 10 = 3.978 '
                                             'm.',
                            'step2_body_es': 'Si la carga del techo w aumenta a 0.60 kN/m² (el doble) '
                                             'mientras L y q se mantienen igual: z_c = 0.07367 × 0.60 × 900 '
                                             '/ 10 = 3.978 m.',
                            'step3_label_en': 'Step 3 · Your Turn (Increased Tension)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Tensión Aumentada)',
                            'step3_question_en': 'If you increase the force density q to 20 kN/m (keeping w '
                                                 '= 0.30 and L = 30), what is the new continuous membrane '
                                                 'sag z_c?',
                            'step3_question_es': 'Si aumentas la densidad de fuerza q a 20 kN/m (manteniendo '
                                                 'w = 0.30 y L = 30), ¿cuál es la nueva flecha de la '
                                                 'membrana continua z_c?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0.995 m',
                                               'label_es': '0.995 m',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '1.989 m',
                                               'label_es': '1.989 m',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '3.978 m',
                                               'label_es': '3.978 m',
                                               'correct': False}],
                            'step3_explain_en': 'Increasing the force density q to 20 kN/m halves the sag '
                                                'compared to the baseline of 10 kN/m: 0.07367 × 0.30 × 900 / '
                                                '20 = 0.9945 m.',
                            'step3_explain_es': 'Aumentar la densidad de fuerza q a 20 kN/m reduce la flecha '
                                                'a la mitad comparado con la base de 10 kN/m: 0.07367 × 0.30 '
                                                '× 900 / 20 = 0.9945 m.'},
         'micro_checks': [{'id': 'a15-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'If you set the force density q to a negative value for a bar, '
                                          'what happens to the physical state of that cable?',
                           'question_es': 'Si asignas un valor negativo a la densidad de fuerza q de un '
                                          'cable, ¿qué pasa con el estado físico de ese cable?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It stays in tension',
                                        'label_es': 'Se mantiene en tensión',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It enters compression',
                                        'label_es': 'Entra en compresión',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It vanishes from the model',
                                        'label_es': 'Desaparece del modelo',
                                        'correct': False}],
                           'explain_en': 'Cables can only carry tension (q > 0). A negative force density '
                                         'implies a compressive force, which a cable cannot support without '
                                         'buckling or collapsing.',
                           'explain_es': 'Los cables solo pueden soportar tensión (q > 0). Una densidad de '
                                         'fuerza negativa implica una fuerza de compresión, la cual un cable '
                                         'no puede soportar sin pandearse o colapsar.'},
                          {'id': 'a15-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'The ratio between the 10-bay net sag and the continuous membrane '
                                          'sag is 0.992. What happens to this ratio if you increase the '
                                          'number of bays to 20?',
                           'question_es': 'La relación entre la flecha de la red de 10 vanos y la de la '
                                          'membrana continua es 0.992. ¿Qué pasa con esta relación si '
                                          'aumentas el número de vanos a 20?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It decreases toward 0',
                                        'label_es': 'Disminuye hacia 0',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It stays exactly 0.992',
                                        'label_es': 'Se queda exactamente en 0.992',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It increases toward 1.0',
                                        'label_es': 'Aumenta hacia 1.0',
                                        'correct': True}],
                           'explain_en': 'The folio states that halving the spacing (increasing the number '
                                         'of bays) reduces the gap between the discrete net and the '
                                         'continuous limit, moving the ratio from 0.992 to 0.998.',
                           'explain_es': 'El folio indica que reducir la separación a la mitad (aumentar el '
                                         'número de vanos) reduce la brecha entre la red discreta y el '
                                         'límite continuo, moviendo la relación de 0.992 a 0.998.'}]},
 'a16': {'slug': 'a16',
         'folio_id': 'A.16',
         'poe': {'kicker_en': 'Predict Before You Play · Stability Logic',
                 'kicker_es': 'Predice Antes de Jugar · Lógica de Estabilidad',
                 'question_en': 'If you increase the fictitious mass m from 1 t to 2 t while keeping the '
                                'force density q constant, what happens to the maximum stable time step '
                                'Δt_max?',
                 'question_es': 'Si aumentas la masa ficticia m de 1 t a 2 t manteniendo constante la '
                                'densidad de fuerza q, ¿qué pasa con el paso de tiempo máximo estable '
                                'Δt_max?',
                 'choices': [{'id': 'a',
                              'label_en': 'It decreases, making the system more prone to explode.',
                              'label_es': 'Disminuye, haciendo que el sistema sea más propenso a explotar.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It increases, allowing for a larger time step without '
                                          'instability.',
                              'label_es': 'Aumenta, permitiendo un paso de tiempo más grande sin '
                                          'inestabilidad.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains unchanged because Δt_max only depends on q.',
                              'label_es': 'Se mantiene igual porque Δt_max solo depende de q.',
                              'correct': False}],
                 'explain_en': 'The stability limit is defined by Δt_max = 2 √(m / λ_max). Since mass m is '
                               'in the numerator, increasing it increases the value of the limit.',
                 'explain_es': 'El límite de estabilidad se define como Δt_max = 2 √(m / λ_max). Como la '
                               'masa m está en el numerador, al aumentarla, también aumenta el valor del '
                               'límite.',
                 'try_cta_en': 'Test this relationship by adjusting the mass slider in the playground below.',
                 'try_cta_es': 'Prueba esta relación ajustando el deslizador de masa en el simulador de '
                               'abajo.'},
         'glossary': [{'id': 'dynamic-relaxation',
                       'symbol': 'DR',
                       'term_en': 'Dynamic Relaxation',
                       'term_es': 'Relajación Dinámica',
                       'plain_en': 'A method that finds a stable shape by treating a structure as if it had '
                                   'mass and letting it swing until it stops.',
                       'plain_es': 'Un método para hallar una forma estable tratando a la estructura como si '
                                   'tuviera masa y dejándola oscilar hasta que se detenga.'},
                      {'id': 'fictitious-mass',
                       'symbol': 'm',
                       'term_en': 'Fictitious Mass',
                       'term_es': 'Masa Ficticia',
                       'plain_en': 'An imagined mass assigned to each connection point to turn a static '
                                   'equilibrium problem into a physics simulation.',
                       'plain_es': 'Una masa imaginaria asignada a cada nodo para convertir un problema de '
                                   'equilibrio estático en una simulación física.'},
                      {'id': 'time-step-limit',
                       'symbol': 'Δt_max',
                       'term_en': 'Time-Step Limit',
                       'term_es': 'Límite del Paso de Tiempo',
                       'plain_en': 'The maximum time interval allowed in each calculation step before the '
                                   'simulation becomes unstable and fails.',
                       'plain_es': 'El intervalo de tiempo máximo permitido en cada paso de cálculo antes de '
                                   'que la simulación se vuelva inestable y falle.'},
                      {'id': 'kinetic-damping',
                       'symbol': 'Damping',
                       'term_en': 'Kinetic Damping',
                       'term_es': 'Amortiguamiento Cinético',
                       'plain_en': 'A technique that removes energy by resetting the system to a previous '
                                   'position and zeroing velocities when a peak is reached.',
                       'plain_es': 'Una técnica que elimina energía regresando el sistema a una posición '
                                   'anterior y poniendo las velocidades en cero cuando se alcanza un pico.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Stability Limit',
                            'title_es': 'Calcula el Límite de Estabilidad',
                            'intro_en': 'The stability of the update is governed by the relation Δt_max = 2 '
                                        '√(m / λ_max).',
                            'intro_es': 'La estabilidad de la actualización se rige por la relación Δt_max = '
                                        '2 √(m / λ_max).',
                            'step1_label_en': 'Step 1 · Full Example (Standard Model)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Modelo Estándar)',
                            'step1_body_en': 'Given m = 1 t and λ_max = 78.042 kN/m: Δt_max = 2 √(1 / '
                                             '78.042) = 2 × 0.1131 = 0.2264 s.',
                            'step1_body_es': 'Dados m = 1 t y λ_max = 78.042 kN/m: Δt_max = 2 √(1 / 78.042) '
                                             '= 2 × 0.1131 = 0.2264 s.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Increased Mass)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Masa Aumentada)',
                            'step2_body_en': 'If we increase mass to m = 4 t, the limit becomes: Δt_max = 2 '
                                             '√(4 / 78.042) = 2 × 0.2264 = 0.4528 s.',
                            'step2_body_es': 'Si aumentamos la masa a m = 4 t, el límite se convierte en: '
                                             'Δt_max = 2 √(4 / 78.042) = 2 × 0.2264 = 0.4528 s.',
                            'step3_label_en': 'Step 3 · Your Turn (Increased Stiffness)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Rigidez Aumentada)',
                            'step3_question_en': 'If the force density q increases, the eigenvalue λ_max '
                                                 'also increases. How does this affect the stability limit '
                                                 'Δt_max?',
                            'step3_question_es': 'Si la densidad de fuerza q aumenta, el autovalor λ_max '
                                                 'también aumenta. ¿Cómo afecta esto al límite de '
                                                 'estabilidad Δt_max?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It decreases, requiring a smaller time step to '
                                                           'stay stable.',
                                               'label_es': 'Disminuye, requiriendo un paso de tiempo más '
                                                           'pequeño para mantenerse estable.',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It increases, allowing for a larger time step.',
                                               'label_es': 'Aumenta, permitiendo un paso de tiempo más '
                                                           'grande.',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It has no effect on the time step limit.',
                                               'label_es': 'No tiene ningún efecto sobre el límite del paso '
                                                           'de tiempo.',
                                               'correct': False}],
                            'step3_explain_en': 'Since λ_max is in the denominator of the square root, any '
                                                'increase in λ_max results in a smaller Δt_max.',
                            'step3_explain_es': 'Como λ_max está en el denominador de la raíz cuadrada, '
                                                'cualquier aumento en λ_max resulta en un Δt_max más '
                                                'pequeño.'},
         'micro_checks': [{'id': 'a16-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the simulation if you set the time step Δt to '
                                          '0.30 s while the calculated limit Δt_max is 0.2264 s?',
                           'question_es': '¿Qué pasa con la simulación si fijas el paso de tiempo Δt en 0.30 '
                                          's mientras que el límite calculado Δt_max es 0.2264 s?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The net converges to the correct sag faster.',
                                        'label_es': 'La red converge a la flecha correcta más rápido.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The kinetic damping automatically corrects the error.',
                                        'label_es': 'El amortiguamiento cinético corrige el error '
                                                    'automáticamente.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Numerical instability occurs and the system explodes.',
                                        'label_es': 'Ocurre una inestabilidad numérica y el sistema explota.',
                                        'correct': True}],
                           'explain_en': 'The update stays bounded only below Δt_max; exceeding this limit '
                                         'leads to divergent oscillations.',
                           'explain_es': 'La actualización solo se mantiene acotada por debajo de Δt_max; '
                                         'exceder este límite provoca oscilaciones divergentes.'},
                          {'id': 'a16-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Why is kinetic damping necessary instead of simply letting the '
                                          'fictitious system swing until it stops?',
                           'question_es': '¿Por qué es necesario el amortiguamiento cinético en lugar de '
                                          'simplemente dejar que el sistema ficticio oscile hasta detenerse?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Because the undamped run did not settle even after '
                                                    '3,000 steps.',
                                        'label_es': 'Porque la ejecución sin amortiguamiento no se asentó ni '
                                                    'siquiera después de 3,000 pasos.',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Because it is the only way to reach the 1.974 m centre '
                                                    'sag.',
                                        'label_es': 'Porque es la única forma de alcanzar la flecha central '
                                                    'de 1.974 m.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Because it increases the maximum stable time step '
                                                    'Δt_max.',
                                        'label_es': 'Porque aumenta el paso de tiempo máximo estable Δt_max.',
                                        'correct': False}],
                           'explain_en': 'Without energy removal, the system continues to swing '
                                         'indefinitely; kinetic damping forces convergence in 231 steps for '
                                         'the model case.',
                           'explain_es': 'Sin la eliminación de energía, el sistema sigue oscilando '
                                         'indefinidamente; el amortiguamiento cinético fuerza la '
                                         'convergencia en 231 pasos para el caso del modelo.'}]},
 'a17': {'slug': 'a17',
         'folio_id': 'A.17',
         'poe': {'kicker_en': 'Predict Before You Play · Biaxial Stress Peaks',
                 'kicker_es': 'Predice Antes de Jugar · Picos de Estrés Biaxial',
                 'question_en': 'During the erection of the dome, where is the peak biaxial forming stress '
                                'located?',
                 'question_es': 'Durante el montaje del domo, ¿en qué punto se encuentra el pico de estrés '
                                'biaxial de formación?',
                 'choices': [{'id': 'a',
                              'label_en': 'At the crown (center)',
                              'label_es': 'En la corona (centro)',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'At the orthogonal perimeter mid-edge',
                              'label_es': 'En la mitad del borde del perímetro ortogonal',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'At the scissored corners',
                              'label_es': 'En las esquinas cizalladas',
                              'correct': False}],
                 'explain_en': 'The peak biaxial stress of 17.88 MPa occurs at the mid-edge because geodesic '
                               'curvature |κ_g| peaks there at 0.02500 m⁻¹, slightly exceeding the corner '
                               'value of 0.02474 m⁻¹.',
                 'explain_es': 'El pico de estrés biaxial de 17.88 MPa ocurre en la mitad del borde porque '
                               'la curvatura geodésica |κ_g| llega a su máximo ahí con 0.02500 m⁻¹, '
                               'superando ligeramente el valor de las esquinas (0.02474 m⁻¹).',
                 'try_cta_en': 'Test this by adjusting the dome curvature in the playground below.',
                 'try_cta_es': 'Prueba esto ajustando la curvatura del domo en el simulador de abajo.'},
         'glossary': [{'id': 'chebyshev-compass-net',
                       'symbol': '∂²γ/(∂u ∂v)',
                       'term_en': 'Chebyshev Compass-Net',
                       'term_es': 'Red de Brújula de Chebyshev',
                       'plain_en': 'A geometric method for creating a grid that can bend into a curved shape '
                                   'without stretching the wooden beams.',
                       'plain_es': 'Un método geométrico para crear una malla que puede doblarse en una '
                                   'forma curva sin estirar las vigas de madera.'},
                      {'id': 'biaxial-forming-stress',
                       'symbol': 'σ_biax,max',
                       'term_en': 'Biaxial Forming Stress',
                       'term_es': 'Estrés de Formación Biaxial',
                       'plain_en': 'The combined stress on a beam caused by bending both normally (into the '
                                   'curve) and tangentially (along the curve).',
                       'plain_es': 'El estrés combinado en una viga causado por doblarse tanto normalmente '
                                   '(hacia la curva) como tangencialmente (a lo largo de la curva).'},
                      {'id': 'slip-coupled-stiffening',
                       'symbol': 'γ_eff',
                       'term_en': 'Slip-Coupled Stiffening',
                       'term_es': 'Rigidez por Acoplamiento de Deslizamiento',
                       'plain_en': 'The process where separate layers of wood become much stiffer once they '
                                   'are clamped together and can no longer slide.',
                       'plain_es': 'El proceso donde capas separadas de madera se vuelven mucho más rígidas '
                                   'una vez que se sujetan y ya no pueden deslizarse.'},
                      {'id': 'shear-block-slip-modulus',
                       'symbol': 'K_ser',
                       'term_en': 'Shear-Block Slip Modulus',
                       'term_es': 'Módulo de Deslizamiento de Bloque de Cortante',
                       'plain_en': 'A measure of how much the connection between two wooden layers resists '
                                   'sliding.',
                       'plain_es': 'Una medida de cuánto se resiste el deslizamiento en la conexión entre '
                                   'dos capas de madera.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Rib Stiffness',
                            'title_es': 'Calcula la Rigidez de la Costilla',
                            'intro_en': 'This example uses the Steiner efficiency relation to find the '
                                        'effective flexural rigidity (EI)_eff.',
                            'intro_es': 'Este ejemplo usa la relación de eficiencia de Steiner para '
                                        'encontrar la rigidez flexural efectiva (EI)_eff.',
                            'step1_label_en': 'Step 1 · Full Example (Locked State)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Estado Bloqueado)',
                            'step1_body_en': 'With K_ser = 6.0 kN/mm, the single-ply factor is γ_1 = 0.7343. '
                                             'The symmetric double-layer efficiency is γ_eff = 2(0.7343) / '
                                             '(1 + 0.7343) = 0.8468. This lifts the stiffness from (EI)_0 = '
                                             '5.867 kN·m² to (EI)_eff = 65.480 kN·m².',
                            'step1_body_es': 'Con K_ser = 6.0 kN/mm, el factor de capa simple es γ_1 = '
                                             '0.7343. La eficiencia de doble capa simétrica es γ_eff = '
                                             '2(0.7343) / (1 + 0.7343) = 0.8468. Esto eleva la rigidez de '
                                             '(EI)_0 = 5.867 kN·m² a (EI)_eff = 65.480 kN·m².',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Unlocked State)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Estado Desbloqueado)',
                            'step2_body_en': 'If the shear blocks are unlocked, K_ser = 0. This means γ_1 = '
                                             '0 and consequently γ_eff = 0. The effective stiffness (EI)_eff '
                                             'drops back to the sliding reference value of 5.867 kN·m².',
                            'step2_body_es': 'Si los bloques de cortante están desbloqueados, K_ser = 0. '
                                             'Esto significa que γ_1 = 0 y, por consecuencia, γ_eff = 0. La '
                                             'rigidez efectiva (EI)_eff cae al valor de referencia de '
                                             'deslizamiento de 5.867 kN·m².',
                            'step3_label_en': 'Step 3 · Your Turn (Increased Stiffness)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Aumento de Rigidez)',
                            'step3_question_en': 'If you increase the slip modulus K_ser from 6.0 to 20.0 '
                                                 'kN/mm, what happens to the effective stiffness (EI)_eff?',
                            'step3_question_es': 'Si aumentas el módulo de deslizamiento K_ser de 6.0 a 20.0 '
                                                 'kN/mm, ¿qué pasa con la rigidez efectiva (EI)_eff?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It increases toward the rigid ceiling of 76.267 '
                                                           'kN·m²',
                                               'label_es': 'Aumenta hacia el límite rígido de 76.267 kN·m²',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It decreases toward 5.867 kN·m²',
                                               'label_es': 'Disminuye hacia 5.867 kN·m²',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It remains constant at 65.480 kN·m²',
                                               'label_es': 'Se mantiene constante en 65.480 kN·m²',
                                               'correct': False}],
                            'step3_explain_en': 'Higher slip stiffness K_ser increases the efficiency factor '
                                                'γ_eff, pushing the composite stiffness closer to the '
                                                'theoretical rigid ceiling.',
                            'step3_explain_es': 'Una mayor rigidez de deslizamiento K_ser aumenta el factor '
                                                'de eficiencia γ_eff, acercando la rigidez compuesta al '
                                                'límite rígido teórico.'},
         'micro_checks': [{'id': 'a17-c1',
                           'kicker_en': 'What Breaks If…? · Stability Check',
                           'kicker_es': '¿Qué Se Rompe Si…? · Chequeo de Estabilidad',
                           'question_en': 'What happens to the safety factor (SF) against buckling if the '
                                          'shear blocks are left unlocked (K_ser = 0)?',
                           'question_es': '¿Qué pasa con el factor de seguridad (SF) contra el pandeo si los '
                                          'bloques de cortante se dejan desbloqueados (K_ser = 0)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It increases to 5.30',
                                        'label_es': 'Aumenta a 5.30',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It stays at 3.00',
                                        'label_es': 'Se queda en 3.00',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It drops to 1.59, falling below the required 3.00',
                                        'label_es': 'Cae a 1.59, quedando por debajo del 3.00 requerido',
                                        'correct': True}],
                           'explain_en': 'Without the slip-coupled stiffening provided by the shear blocks, '
                                         'the critical pressure p_cr^act drops, reducing the SF from 5.30 to '
                                         '1.59.',
                           'explain_es': 'Sin la rigidez por acoplamiento de deslizamiento que dan los '
                                         'bloques de cortante, la presión crítica p_cr^act cae, reduciendo '
                                         'el SF de 5.30 a 1.59.'},
                          {'id': 'a17-c2',
                           'kicker_en': 'What Breaks If…? · Stress Limit',
                           'kicker_es': '¿Qué Se Rompe Si…? · Límite de Estrés',
                           'question_en': 'Which value represents the assumed short-term stress limit for '
                                          'the timber laths in this model?',
                           'question_es': '¿Cuál valor representa el límite de estrés a corto plazo asumido '
                                          'para las lamas de madera en este modelo?',
                           'choices': [{'id': 'a',
                                        'label_en': '20.80 MPa',
                                        'label_es': '20.80 MPa',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '17.88 MPa',
                                        'label_es': '17.88 MPa',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '32.0 MPa',
                                        'label_es': '32.0 MPa',
                                        'correct': False}],
                           'explain_en': 'The model uses a limit of 0.65 f_mk, which equals 20.80 MPa (given '
                                         'f_mk = 32.0 MPa).',
                           'explain_es': 'El modelo usa un límite de 0.65 f_mk, que equivale a 20.80 MPa '
                                         '(dado que f_mk = 32.0 MPa).'}]},
 'a18': {'slug': 'a18',
         'folio_id': 'A.18',
         'poe': {'kicker_en': 'Predict Before You Play · Shadow vs. Mirror Glass',
                 'kicker_es': 'Predice Antes de Jugar · Sombra frente a Cristal Espejo',
                 'question_en': 'At W = 8.0 m and sun altitude β_⊥ = 45°, the left 12 m building casts shadow across '
                                '100% of the street floor. What happens to a walker in that shade if you replace matte '
                                'lime-washed walls with specular reflective glass curtain walls and dark asphalt?',
                 'question_es': 'Con W = 8.0 m y altura solar β_⊥ = 45°, el edificio izquierdo de 12 m proyecta sombra '
                                'sobre el 100% del piso. ¿Qué pasa con quien camina en esa sombra si cambias los muros '
                                'mates encalados por muros cortina de cristal especular y asfalto oscuro?',
                 'choices': [{'id': 'a',
                              'label_en': 'Walkway T_mrt drops because shiny glass reflects heat back to space.',
                              'label_es': 'La T_mrt baja porque el vidrio brillante devuelve el calor al espacio.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'Walkway T_mrt jumps +6.81 °C (41.91 → 48.73 °C) because vertical mirror glass folds the 45° solar beam downward into the shadow.',
                              'label_es': 'La T_mrt sube +6.81 °C (41.91 → 48.73 °C) porque el vidrio vertical dobla el haz solar de 45° hacia abajo dentro de la sombra.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'Nothing changes because 100% of the street floor is already in shadow.',
                              'label_es': 'No cambia nada porque el 100% del piso ya estaba en sombra.',
                              'correct': False}],
                 'explain_en': 'A vertical specular facade reverses the horizontal ray component while keeping the '
                               'downward vertical component (−sin β_⊥), folding upper-wall sunlight straight onto the '
                               'shaded walkway and dark pavement.',
                 'explain_es': 'Una fachada vertical especular invierte la componente horizontal del rayo pero conserva '
                               'su caída vertical (−sin β_⊥), doblando el sol de los pisos altos directo hacia la '
                               'banqueta sombreada y el pavimento.',
                 'try_cta_en': 'Flip Lime Courtyard vs. Glass Avenue at 45° in the canyon comparator right below.',
                 'try_cta_es': 'Alterna Patio Encalado y Avenida de Cristal a 45° en el comparador de abajo.'},
         'glossary': [{'id': 'sky-view-factor',
                       'symbol': 'ψ_sky',
                       'term_en': 'Floor Sky-View Factor',
                       'term_es': 'Factor de Visión de Cielo del Piso',
                       'plain_en': 'The fraction of hemispherical radiative flux leaving the street floor that escapes '
                                   'directly through the open top of the canyon: √(1 + [H/W]²) − H/W (0.3028 at H/W = 1.50).',
                       'plain_es': 'La fracción del flujo radiativo hemisférico que sale del piso y escapa directo por '
                                   'la abertura superior del cañón: √(1 + [H/W]²) − H/W (0.3028 con H/W = 1.50).'},
                      {'id': 'crossed-strings',
                       'symbol': 'F_{i→j}',
                       'term_en': 'Hottel Crossed-String Factor',
                       'term_es': 'Factor de Cuerdas Cruzadas de Hottel',
                       'plain_en': 'Exact 2D view factor between any two unoccluded strips: crossed diagonal string '
                                   'sum minus uncrossed side string sum, divided by twice the source strip length.',
                       'plain_es': 'Factor de vista exacto en 2D entre dos franjas sin bloqueo: suma de diagonales '
                                   'cruzadas menos suma de cuerdas laterales sin cruzar, dividida entre 2 L_i.'},
                      {'id': 'specular-downbounce',
                       'symbol': 'ρ_spec',
                       'term_en': 'Specular Mirror Down-Bounce',
                       'term_es': 'Rebote Especular Hacia Abajo',
                       'plain_en': 'Mirror-like facade reflection that preserves the downward angle of sunlight, '
                                   'redirecting upper-wall solar rays onto the shaded street floor below.',
                       'plain_es': 'Reflexión tipo espejo en fachada que conserva el ángulo descendente del sol y '
                                   'redirige rayos de los niveles altos hacia el piso en sombra.'},
                      {'id': 'tmrt',
                       'symbol': 'T_mrt',
                       'term_en': 'Mean Radiant Temperature',
                       'term_es': 'Temperatura Radiante Media',
                       'plain_en': 'The uniform blackbody enclosure temperature that would deliver the same combined '
                                   'shortwave and infrared radiant power absorbed by a standing pedestrian.',
                       'plain_es': 'La temperatura uniforme de recinto negro que entregaría la misma potencia radiante '
                                   'combinada de onda corta e infrarrojo absorbida por un peatón de pie.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Compute Floor Sky-View Factor ψ_sky From Canyon Aspect Ratio H/W',
                            'title_es': 'Calcula Paso a Paso la Visión de Cielo ψ_sky desde H/W',
                            'intro_en': 'Use Hottel\'s exact 2D floor formula ψ_sky = √(1 + [H/W]²) − H/W for fixed '
                                        'wall height H = 12.0 m (educational model only, not for site design).',
                            'intro_es': 'Usa la fórmula exacta 2D de Hottel ψ_sky = √(1 + [H/W]²) − H/W con altura '
                                        'fija H = 12.0 m (modelo educativo, no apto para diseño real).',
                            'step1_label_en': 'Step 1 · Full Example (Reference Courtyard W = 8.0 m)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Patio Base W = 8.0 m)',
                            'step1_body_en': 'Compute H/W = 12.0 / 8.0 = 1.50. Square and add 1: 1 + 1.50² = 3.25. '
                                             'Take the square root: √3.25 = 1.8028. Subtract H/W = 1.50 → ψ_sky = 0.3028.',
                            'step1_body_es': 'Calcula H/W = 12.0 / 8.0 = 1.50. Eleva al cuadrado y suma 1: 1 + 1.50² = '
                                             '3.25. Saca raíz cuadrada: √3.25 = 1.8028. Resta 1.50 → ψ_sky = 0.3028.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Square Canyon W = 12.0 m)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Cañón Cuadrado W = 12.0 m)',
                            'step2_body_en': 'Now H/W = 12.0 / 12.0 = 1.00. Inside the root: 1 + 1.00² = 2.00, so '
                                             '√2 = 1.4142. Subtract 1.00 → ψ_sky = 0.4142 (wider sky wedge, faster night cooling).',
                            'step2_body_es': 'Ahora H/W = 12.0 / 12.0 = 1.00. Dentro de la raíz: 1 + 1.00² = 2.00, así '
                                             'que √2 = 1.4142. Resta 1.00 → ψ_sky = 0.4142 (mayor apertura al cielo nocturno).',
                            'step3_label_en': 'Step 3 · Your Turn (Narrow Alley W = 5.0 m at H = 12.0 m)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Callejón Estrecho W = 5.0 m con H = 12.0 m)',
                            'step3_question_en': 'At W = 5.0 m, H/W = 12.0 / 5.0 = 2.40 (a 5-12-13 right triangle, so '
                                                 '√[1 + 2.40²] = 2.60 exact!). What is ψ_sky?',
                            'step3_question_es': 'Con W = 5.0 m, H/W = 12.0 / 5.0 = 2.40 (triángulo 5-12-13, por lo que '
                                                 '√[1 + 2.40²] = 2.60 exacto). ¿Cuánto vale ψ_sky?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0.2000 (2.60 − 2.40 = 0.20 exact)',
                                               'label_es': '0.2000 (2.60 − 2.40 = 0.20 exacto)',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '0.5000 (half the sky remains open)',
                                               'label_es': '0.5000 (queda abierta la mitad del cielo)',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '0.3846 (5 / 13 without subtracting H/W)',
                                               'label_es': '0.3846 (5 / 13 sin restar H/W)',
                                               'correct': False}],
                            'step3_explain_en': 'Because 5² + 12² = 13², √(1 + 2.40²) = 13/5 = 2.60, and subtracting '
                                                '12/5 = 2.40 gives ψ_sky = 1/5 = 0.2000 exact—triggering nocturnal heat trapping.',
                            'step3_explain_es': 'Como 5² + 12² = 13², √(1 + 2.40²) = 13/5 = 2.60, y al restar 12/5 = '
                                                '2.40 obtienes ψ_sky = 1/5 = 0.2000 exacto, entrando en encierro térmico nocturno.'},
         'micro_checks': [{'id': 'a18-c1',
                           'kicker_en': 'What Breaks If…? · Narrow-Alley Night Trap',
                           'kicker_es': '¿Qué Se Rompe Si…? · Trampa Nocturna',
                           'question_en': 'Why does squeezing the model canyon from W = 8.0 m down to W = 4.0 m fail '
                                          'the two-sided window even though daytime T_mrt cools to 37.27 °C?',
                           'question_es': '¿Por qué reducir el cañón del modelo de W = 8.0 m a W = 4.0 m incumple la '
                                          'ventana bilateral aunque la T_mrt diurna baje a 37.27 °C?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Floor sky view drops to ψ_sky = 0.1623, cutting nocturnal floor purge to 19.02 < 30.00 W/m².',
                                        'label_es': 'La visión de cielo cae a ψ_sky = 0.1623 y hunde la purga nocturna a 19.02 < 30.00 W/m².',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Narrow walls reflect more direct noon sunlight onto the floor.',
                                        'label_es': 'Los muros angostos reflejan más sol directo del mediodía al piso.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Hottel crossed strings stop summing to 1 below W = 5.0 m.',
                                        'label_es': 'Las cuerdas cruzadas de Hottel dejan de sumar 1 debajo de W = 5.0 m.',
                                        'correct': False}],
                           'explain_en': 'At W = 4.0 m (H/W = 3.00), warm opposing walls occupy 83.77% of the floor\'s '
                                         'radiative view, holding nighttime floor temperature at 24.94 °C.',
                           'explain_es': 'Con W = 4.0 m (H/W = 3.00), los muros tibios ocupan 83.77% de la vista '
                                         'radiativa del piso y retienen su temperatura nocturna en 24.94 °C.'},
                          {'id': 'a18-c2',
                           'kicker_en': 'What Breaks If…? · Unshaded High-Albedo Reversal',
                           'kicker_es': '¿Qué Se Rompe Si…? · Albedo Sin Sombra',
                           'question_en': 'On a wide W = 20.0 m boulevard at β_⊥ = 60° (only 34.6% floor shade), why '
                                          'does bright diffuse stone yield slightly higher walkway T_mrt (69.20 °C) '
                                          'than dark asphalt (64.82 °C) even though asphalt is +10.41 °C hotter?',
                           'question_es': 'En un bulevar ancho de W = 20.0 m a β_⊥ = 60° (solo 34.6% de sombra), ¿por '
                                          'qué la piedra clara da una T_mrt peatonal mayor (69.20 °C) que el asfalto '
                                          'oscuro (64.82 °C) aunque el asfalto esté +10.41 °C más caliente?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Pale stone has zero infrared emissivity at high temperatures.',
                                        'label_es': 'La piedra clara pierde su emisividad infrarroja al calentarse.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Without geometric shade, pale surfaces scatter extra upward shortwave radiation onto an already sun-exposed body.',
                                        'label_es': 'Sin sombra geométrica, las superficies claras dispersan onda corta adicional hacia un cuerpo ya expuesto al sol.',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'Wide streets block convective air movement completely.',
                                        'label_es': 'Las calles anchas bloquean por completo la convección del aire.',
                                        'correct': False}],
                           'explain_en': 'Reflective materials reduce absorbed heat best when paired with geometric '
                                         'shade; in unshaded sun they bounce shortwave directly onto pedestrians.',
                           'explain_es': 'Los acabados claros funcionan mejor junto con sombra geométrica; bajo sol '
                                         'abierto rebotan radiación solar corta directo hacia el peatón.'}]}}


LEARNING_TOOLS_ARCHITECTURE['a19'] = {
    'slug': 'a19',
    'folio_id': 'A.19',
    'poe': {
        'kicker_en': 'Predict Before You Play · Brittle Split vs. Ductile Fuse',
        'kicker_es': 'Predice Antes de Jugar · Rajadura Frágil vs. Fusible Dúctil',
        'question_en': (
            'At a 42 m/s storm gust (M_corner = 2.10 kN·m), if you replace the M_y = 1.15 kN·m '
            'woven-and-dowel fuse with a rigid bolt (M_y = 2.20 kN·m, above the culm\'s M_split = '
            '1.60 kN·m longitudinal split ceiling), what happens to roof drift and damping?'
        ),
        'question_es': (
            'Ante una ráfaga de 42 m/s (M_corner = 2.10 kN·m), si cambias el fusible tejido de '
            'M_y = 1.15 kN·m por un perno rígido (M_y = 2.20 kN·m, arriba del techo de rajadura '
            'M_split = 1.60 kN·m del culmo), ¿qué pasa con la deriva del techo y el amortiguamiento?'
        ),
        'choices': [
            {
                'id': 'a',
                'label_en': 'Drift drops and cyclic damping rises because stiffer bolts absorb more energy.',
                'label_es': 'La deriva baja y el amortiguamiento sube porque un perno más rígido absorbe más energía.',
                'correct': False,
            },
            {
                'id': 'b',
                'label_en': 'The culm splits longitudinally before the bolt yields, jumping drift to 68.00 mrad (176.8 mm) and dropping ξ_eq to 2.0%.',
                'label_es': 'El culmo se raja antes de que el perno fluya, disparando la deriva a 68.00 mrad (176.8 mm) y bajando ξ_eq a 2.0%.',
                'correct': True,
            },
            {
                'id': 'c',
                'label_en': 'Drift stays at 31.64 mrad because wind overturning depends only on eave height.',
                'label_es': 'La deriva se queda en 31.64 mrad porque el vuelco por viento solo depende de la altura.',
                'correct': False,
            },
        ],
        'explain_en': (
            'Elastic joint demand reaches M_split = 1.60 kN·m at 40.30 m/s before reaching M_y = 2.20 kN·m; '
            'at 42 m/s corner capacity drops to M_res = 0.40 kN·m, driving drift to 68.00 mrad and E_D,bay to 0.0 J/cycle.'
        ),
        'explain_es': (
            'La demanda elástica alcanza M_split = 1.60 kN·m a 40.30 m/s antes de llegar a M_y = 2.20 kN·m; '
            'a 42 m/s la esquina cae a M_res = 0.40 kN·m, subiendo la deriva a 68.00 mrad y bajando E_D,bay a 0.0 J/ciclo.'
        ),
        'try_cta_en': 'Click the three joint presets or drag Joint Yield Moment across the 1.60 kN·m split line.',
        'try_cta_es': 'Pulsa los tres preajustes o mueve el Momento de Fluencia a través del límite de 1.60 kN·m.',
    },
    'glossary': [
        {
            'id': 'fuse-yield-moment',
            'symbol': 'M_y',
            'term_en': 'Rotational Fuse Yield Moment',
            'term_es': 'Momento de Fluencia del Fusible Rotacional',
            'plain_en': 'The corner bending moment at which the lashing-and-dowel connection begins controlled plastic slip and pin bending.',
            'plain_es': 'El momento en la esquina donde la unión tejida con pasador inicia su deslizamiento plástico controlado.',
        },
        {
            'id': 'culm-split-ceiling',
            'symbol': 'M_split',
            'term_en': 'Hollow-Culm Longitudinal Split Ceiling',
            'term_es': 'Techo de Rajadura Longitudinal del Culmo',
            'plain_en': 'The moment threshold (1.60 kN·m in the model) where parallel bamboo fibers crack along the culm wall under concentrated prying.',
            'plain_es': 'El umbral de momento (1.60 kN·m en el modelo) donde las fibras paralelas del bambú se abren a lo largo del culmo.',
        },
        {
            'id': 'hysteretic-energy',
            'symbol': 'E_D,bay',
            'term_en': 'Stabilized Cyclic Loop Energy',
            'term_es': 'Energía Cíclica Histerética por Crujía',
            'plain_en': 'Mechanical work dissipated as heat across all four corners during one stabilized ±θ_max wind sway cycle.',
            'plain_es': 'Trabajo mecánico disipado en las cuatro esquinas durante un ciclo estabilizado de oscilación ±θ_max.',
        },
        {
            'id': 'jacobsen-damping',
            'symbol': 'ξ_eq',
            'term_en': 'Jacobsen Equivalent Viscous Damping',
            'term_es': 'Amortiguamiento Viscoso Equivalente de Jacobsen',
            'plain_en': 'Baseline damping ξ_0 plus E_D,bay / (4π E_S,bay), comparing cyclic loop area against peak secant strain energy.',
            'plain_es': 'Amortiguamiento base ξ_0 más E_D,bay / (4π E_S,bay), comparando el lazo histerético con la energía secante máxima.',
        },
    ],
    'worked_example': {
        'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
        'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
        'title_en': 'Check Corner Split Margin and Bay Drift at 42 m/s',
        'title_es': 'Verifica Margen contra Rajadura y Deriva a 42 m/s',
        'intro_en': (
            'At v_g = 42 m/s, dynamic pressure is q_g = 1,080.45 Pa, eave load is F_w = 3.2305 kN, '
            'and each of the 4 portal corners shares M_corner = 2.0999 kN·m (educational model only).'
        ),
        'intro_es': (
            'Con v_g = 42 m/s, la presión dinámica es q_g = 1,080.45 Pa, la carga de alero es F_w = 3.2305 kN '
            'y cada una de las 4 esquinas recibe M_corner = 2.0999 kN·m (solo modelo educativo).'
        ),
        'step1_label_en': 'Step 1 · Full Example (Woven Fuse, M_y = 1.15 kN·m)',
        'step1_label_es': 'Paso 1 · Ejemplo Completo (Fusible Tejido, M_y = 1.15 kN·m)',
        'step1_body_en': (
            'Yield rotation is θ_y = 1.15 / 120 = 9.58 mrad (M_at_y = 145 × 0.009583 = 1.3896 kN·m). '
            'Post-yield stiffness is 25.0 + 0.06 × 120 = 32.2 kN·m/rad, giving θ = 31.64 mrad (82.3 mm ≤ 130.0 mm) '
            'and M_j = 1.309 ≤ 1.600 kN·m (E_D,bay = 381.52 J/cycle, ξ_eq = 24.85%).'
        ),
        'step1_body_es': (
            'La rotación de fluencia es θ_y = 1.15 / 120 = 9.58 mrad (M_at_y = 145 × 0.009583 = 1.3896 kN·m). '
            'La rigidez posfluencia es 25.0 + 0.06 × 120 = 32.2 kN·m/rad, dando θ = 31.64 mrad (82.3 mm ≤ 130.0 mm) '
            'y M_j = 1.309 ≤ 1.600 kN·m (E_D,bay = 381.52 J/ciclo, ξ_eq = 24.85%).'
        ),
        'step2_label_en': 'Step 2 · Your Turn, With Help (Rigid Bolt, M_y = 2.20 kN·m)',
        'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Perno Rígido, M_y = 2.20 kN·m)',
        'step2_body_en': (
            'Elastic joint share (120 / 145) × 2.0999 = 1.7378 kN·m crosses M_split = 1.60 kN·m before M_y = 2.20 kN·m. '
            'With corner resistance dropped to M_res = 0.40 kN·m, the frame carries the rest: θ = (2.0999 − 0.40) / 25.0 = 68.00 mrad (176.8 mm > 130.0 mm).'
        ),
        'step2_body_es': (
            'La fracción elástica de la junta (120 / 145) × 2.0999 = 1.7378 kN·m rebasa M_split = 1.60 kN·m antes de M_y = 2.20 kN·m. '
            'Al caer la esquina a M_res = 0.40 kN·m, el marco toma el resto: θ = (2.0999 − 0.40) / 25.0 = 68.00 mrad (176.8 mm > 130.0 mm).'
        ),
        'step3_label_en': 'Step 3 · Your Turn (Slack Lashing, M_y = 0.50 kN·m)',
        'step3_label_es': 'Paso 3 · Tu Turno (Amarre Flojo, M_y = 0.50 kN·m)',
        'step3_question_en': (
            'At M_y = 0.50 kN·m (θ_y = 4.17 mrad, M_at_y = 0.6042 kN·m), θ = 50.62 mrad (131.6 mm) and M_j = 0.834 kN·m. Why does it fail the window?'
        ),
        'step3_question_es': (
            'Con M_y = 0.50 kN·m (θ_y = 4.17 mrad, M_at_y = 0.6042 kN·m), θ = 50.62 mrad (131.6 mm) y M_j = 0.834 kN·m. ¿Por qué sale de la ventana?'
        ),
        'step3_choices': [
            {
                'id': 'a',
                'label_en': 'The culm stays unsplit (0.834 ≤ 1.600 kN·m), but bay rotation 50.62 mrad exceeds the 50.00 mrad (130.0 mm) drift cap.',
                'label_es': 'El culmo no se raja (0.834 ≤ 1.600 kN·m), pero la rotación de 50.62 mrad rebasa el tope de deriva de 50.00 mrad (130.0 mm).',
                'correct': True,
            },
            {
                'id': 'b',
                'label_en': 'The hollow culm splits longitudinally because M_y = 0.50 kN·m exceeds M_split = 1.60 kN·m.',
                'label_es': 'El culmo hueco se raja porque M_y = 0.50 kN·m supera M_split = 1.60 kN·m.',
                'correct': False,
            },
            {
                'id': 'c',
                'label_en': 'Cyclic hysteretic energy drops to 0.0 J/cycle whenever a lashing yields early.',
                'label_es': 'La energía histerética cae a 0.0 J/ciclo siempre que un amarre fluye temprano.',
                'correct': False,
            },
        ],
        'step3_explain_en': (
            'At 42 m/s the half-open M_y window is [0.5211, 1.5490) kN·m (0.55 to 1.50 kN·m on 0.05 steps): '
            'below 0.5211 kN·m drift exceeds 50.00 mrad, and at or above 1.5490 kN·m hardened M_j reaches M_split = 1.60 kN·m.'
        ),
        'step3_explain_es': (
            'A 42 m/s la ventana semiabierta de M_y es [0.5211, 1.5490) kN·m (0.55 a 1.50 kN·m en pasos de 0.05): '
            'debajo de 0.5211 kN·m la deriva supera 50.00 mrad y desde 1.5490 kN·m el momento endurecido alcanza M_split = 1.60 kN·m.'
        ),
    },
    'micro_checks': [
        {
            'id': 'a19-c1',
            'kicker_en': 'What Breaks If…? · Interior Damping Peak',
            'kicker_es': '¿Qué Se Rompe Si…? · Pico Interior de Amortiguamiento',
            'question_en': (
                'Why does Jacobsen equivalent damping ξ_eq for M_y = 1.15 kN·m peak near v_g = 41 m/s (24.86%) '
                'and then decline to 20.29% at 52 m/s as drift grows?'
            ),
            'question_es': (
                '¿Por qué el amortiguamiento equivalente ξ_eq con M_y = 1.15 kN·m alcanza un máximo cerca de v_g = 41 m/s (24.86%) '
                'y luego baja a 20.29% a 52 m/s al crecer la deriva?'
            ),
            'choices': [
                {
                    'id': 'a',
                    'label_en': 'Hysteretic loop area grows linearly with θ while elastic post storage 2 K_f θ² inside E_S,bay grows quadratically.',
                    'label_es': 'El área histerética crece linealmente con θ mientras la energía elástica de los postes 2 K_f θ² dentro de E_S,bay crece con θ².',
                    'correct': True,
                },
                {
                    'id': 'b',
                    'label_en': 'Wind pressure q_g drops to zero whenever gust speed passes 41 m/s.',
                    'label_es': 'La presión dinámica del viento q_g cae a cero cuando la ráfaga pasa de 41 m/s.',
                    'correct': False,
                },
                {
                    'id': 'c',
                    'label_en': 'The continuous posts lose all elastic stiffness K_f above 35 m/s.',
                    'label_es': 'Los postes continuos pierden toda su rigidez elástica K_f arriba de 35 m/s.',
                    'correct': False,
                },
            ],
            'explain_en': 'Once drift exceeds roughly 3.1 θ_y, quadratic post strain energy 2 K_f θ² grows faster than linear fuse loop dissipation.',
            'explain_es': 'Cuando el giro rebasa ~3.1 θ_y, la energía elástica cuadrática 2 K_f θ² de los postes crece más rápido que el lazo lineal.',
        },
        {
            'id': 'a19-c2',
            'kicker_en': 'What Breaks If…? · Kinematic Hardening Factor',
            'kicker_es': '¿Qué Se Rompe Si…? · Factor de Endurecimiento Cinemático',
            'question_en': 'In a stabilized ±θ kinematic-hardening cycle, what error occurs if you omit the (1 − α_h) factor from E_D,bay = 16 M_y (1 − α_h)(θ − θ_y)?',
            'question_es': 'En un ciclo estabilizado ±θ con endurecimiento cinemático, ¿qué error cometes si omites el factor (1 − α_h) en E_D,bay = 16 M_y (1 − α_h)(θ − θ_y)?',
            'choices': [
                {
                    'id': 'a',
                    'label_en': 'You overestimate dissipated loop energy (405.87 vs. 381.52 J/cycle at default) and disagree with the closed-loop ∮ M_bay dθ integral.',
                    'label_es': 'Sobrestimas la energía disipada (405.87 vs. 381.52 J/ciclo en la base) y discrepas de la integral cerrada ∮ M_bay dθ.',
                    'correct': True,
                },
                {
                    'id': 'b',
                    'label_en': 'The culm split threshold M_split doubles from 1.60 to 3.20 kN·m.',
                    'label_es': 'El techo de rajadura M_split se duplica de 1.60 a 3.20 kN·m.',
                    'correct': False,
                },
                {
                    'id': 'c',
                    'label_en': 'Elastic post strain energy becomes negative.',
                    'label_es': 'La energía elástica de los postes se vuelve negativa.',
                    'correct': False,
                },
            ],
            'explain_en': 'Backstress keeps elastic unloading span equal to 2 θ_y, making vertical loop height 2 M_y (1 − α_h), matching Method B.',
            'explain_es': 'El esfuerzo de retroceso mantiene la descarga elástica en 2 θ_y, fijando la altura vertical en 2 M_y (1 − α_h), igual que el Método B.',
        },
    ],
}
