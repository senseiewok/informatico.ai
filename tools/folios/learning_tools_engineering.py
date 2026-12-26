#!/usr/bin/env python3
"""Law 25 Cognitive-Science Learning Tools metadata (LEARNING_TOOLS_ENGINEERING)."""
from __future__ import annotations

LEARNING_TOOLS_ENGINEERING: dict[str, dict] = {'e02': {'slug': 'e02',
         'folio_id': 'E.02',
         'poe': {'kicker_en': 'Predict Before You Play · Flow Dynamics',
                 'kicker_es': 'Predice Antes de Jugar · Dinámica de Flujo',
                 'question_en': 'If you increase the pumping pressure gradient (ΔP/L) while keeping the '
                                "concrete's yield stress (τ₀) constant, what happens to the size of the "
                                'central plug core?',
                 'question_es': 'Si aumentas el gradiente de presión de bombeo (ΔP/L) manteniendo constante '
                                'el esfuerzo de fluencia (τ₀) del concreto, ¿qué pasa con el tamaño del '
                                'núcleo del tapón central?',
                 'choices': [{'id': 'a',
                              'label_en': 'The plug core expands',
                              'label_es': 'El núcleo del tapón se expande',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The plug core shrinks',
                              'label_es': 'El núcleo del tapón se reduce',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The plug core size remains unchanged',
                              'label_es': 'El tamaño del núcleo del tapón no cambia',
                              'correct': False}],
                 'explain_en': 'The plug radius ratio is defined as rₚ/R = τ₀/τᵥ. Since increasing ΔP/L '
                               'increases the wall shear stress (τᵥ), the denominator grows, causing the '
                               'ratio to decrease.',
                 'explain_es': 'La relación del radio del tapón se define como rₚ/R = τ₀/τᵥ. Como aumentar '
                               'ΔP/L incrementa el esfuerzo cortante en la pared (τᵥ), el denominador crece '
                               'y la relación disminuye.',
                 'try_cta_en': 'Test this by sliding the Pressure Gradient up in the playground below.',
                 'try_cta_es': 'Prueba esto subiendo el Gradiente de Presión en el simulador de abajo.'},
         'glossary': [{'id': 'yield-stress',
                       'symbol': 'τ₀',
                       'term_en': 'Yield Stress',
                       'term_es': 'Esfuerzo de Fluencia',
                       'plain_en': 'The minimum amount of force required to make a thick fluid start moving '
                                   'instead of acting like a solid.',
                       'plain_es': 'La fuerza mínima necesaria para que un fluido espeso empiece a moverse '
                                   'en lugar de comportarse como un sólido.'},
                      {'id': 'wall-shear-stress',
                       'symbol': 'τᵥ',
                       'term_en': 'Wall Shear Stress',
                       'term_es': 'Esfuerzo Cortante en la Pared',
                       'plain_en': 'The frictional force exerted by the fluid against the inner surface of '
                                   'the pipe wall.',
                       'plain_es': 'La fuerza de fricción que el fluido ejerce contra la superficie interna '
                                   'de la pared de la tubería.'},
                      {'id': 'plug-ratio',
                       'symbol': 'rₚ/R',
                       'term_en': 'Plug Core Radius Ratio',
                       'term_es': 'Relación del Radio del Núcleo del Tapón',
                       'plain_en': "The fraction of the pipe's center that moves as a solid cylinder without "
                                   'internal deformation.',
                       'plain_es': 'La fracción del centro de la tubería que se mueve como un cilindro '
                                   'sólido sin deformarse internamente.'},
                      {'id': 'consistency-index',
                       'symbol': 'K',
                       'term_en': 'Consistency Index',
                       'term_es': 'Índice de Consistencia',
                       'plain_en': "A measure of the fluid's thickness or resistance to flow once it has "
                                   'already started moving.',
                       'plain_es': 'Una medida de qué tan espeso es el fluido o cuánta resistencia opone al '
                                   'flujo una vez que ya empezó a moverse.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Plug Core Ratio',
                            'title_es': 'Calcula la Relación del Núcleo del Tapón',
                            'intro_en': 'The plug core ratio is governed by the relation rₚ/R = τ₀/τᵥ within '
                                        'the homogeneous pipe model.',
                            'intro_es': 'La relación del núcleo del tapón se rige por la relación rₚ/R = '
                                        'τ₀/τᵥ dentro del modelo de tubería homogénea.',
                            'step1_label_en': 'Step 1 · Full Example (Default Values)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Valores por Defecto)',
                            'step1_body_en': 'Given τ₀ = 28.0 Pa and τᵥ = 75.0 Pa, the ratio is calculated '
                                             'as: rₚ/R = 28.0 / 75.0 = 0.373, or 37.3%.',
                            'step1_body_es': 'Dados τ₀ = 28.0 Pa y τᵥ = 75.0 Pa, la relación se calcula así: '
                                             'rₚ/R = 28.0 / 75.0 = 0.373, o 37.3%.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Higher Yield)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Mayor Fluencia)',
                            'step2_body_en': 'If the concrete is stiffer with τ₀ = 40.0 Pa and the pump '
                                             'provides τᵥ = 100.0 Pa, the ratio becomes: rₚ/R = 40.0 / 100.0 '
                                             '= 0.40, or 40%.',
                            'step2_body_es': 'Si el concreto es más rígido con τ₀ = 40.0 Pa y la bomba '
                                             'entrega τᵥ = 100.0 Pa, la relación queda: rₚ/R = 40.0 / 100.0 '
                                             '= 0.40, o 40%.',
                            'step3_label_en': 'Step 3 · Your Turn (Custom Case)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Caso Personalizado)',
                            'step3_question_en': 'If you have a mix with τ₀ = 30.0 Pa and the wall shear '
                                                 'stress is measured at τᵥ = 60.0 Pa, what is the plug core '
                                                 'radius ratio?',
                            'step3_question_es': 'Si tienes una mezcla con τ₀ = 30.0 Pa y el esfuerzo '
                                                 'cortante en la pared es de τᵥ = 60.0 Pa, ¿cuál es la '
                                                 'relación del radio del núcleo del tapón?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '30%',
                                               'label_es': '30%',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '60%',
                                               'label_es': '60%',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '50%',
                                               'label_es': '50%',
                                               'correct': True}],
                            'step3_explain_en': 'The ratio is 30.0 / 60.0 = 0.50, which equals 50%.',
                            'step3_explain_es': 'La relación es 30.0 / 60.0 = 0.50, lo que equivale al 50%.'},
         'micro_checks': [{'id': 'e02-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the discharge output in the model if the wall '
                                          'shear stress (τᵥ) is less than or equal to the yield stress (τ₀)?',
                           'question_es': '¿Qué pasa con la salida de descarga en el modelo si el esfuerzo '
                                          'cortante en la pared (τᵥ) es menor o igual al esfuerzo de '
                                          'fluencia (τ₀)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The flow remains at zero (Solid Arrest)',
                                        'label_es': 'El flujo se mantiene en cero (Arresto Sólido)',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The flow becomes purely turbulent',
                                        'label_es': 'El flujo se vuelve puramente turbulento',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The plug core disappears completely',
                                        'label_es': 'El núcleo del tapón desaparece por completo',
                                        'correct': False}],
                           'explain_en': 'Flow only occurs when τᵥ > τ₀; otherwise, the material remains in '
                                         'a state of solid arrest with zero discharge.',
                           'explain_es': 'El flujo solo ocurre cuando τᵥ > τ₀; de lo contrario, el material '
                                         'permanece en estado de arresto sólido con descarga cero.'},
                          {'id': 'e02-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which real-world physical phenomenon is explicitly omitted from '
                                          'this homogeneous pipe model?',
                           'question_es': '¿Qué fenómeno físico del mundo real se omite explícitamente en '
                                          'este modelo de tubería homogénea?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The effect of the consistency index K',
                                        'label_es': 'El efecto del índice de consistencia K',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The pressure gradient ΔP/L',
                                        'label_es': 'El gradiente de presión ΔP/L',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The paste-rich wall lubrication layer',
                                        'label_es': 'La capa de lubricación de pasta en la pared',
                                        'correct': True}],
                           'explain_en': 'The folio notes that while real pumped concrete forms a paste wall '
                                         'film, this specific model omits it.',
                           'explain_es': 'El folio señala que, aunque el concreto bombeado real forma una '
                                         'película de pasta en la pared, este modelo específico la omite.'}]},
 'e03': {'slug': 'e03',
         'folio_id': 'E.03',
         'poe': {'kicker_en': 'Predict Before You Play · Frequency Shift',
                 'kicker_es': 'Predice Antes de Jugar · Cambio de Frecuencia',
                 'question_en': 'If you shift the drive frequency from 160 Hz to 200 Hz, what happens to the '
                                'absorption coefficient α?',
                 'question_es': 'Si cambias la frecuencia de 160 Hz a 200 Hz, ¿qué pasa con el coeficiente '
                                'de absorción α?',
                 'choices': [{'id': 'a', 'label_en': 'It increases', 'label_es': 'Aumenta', 'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases',
                              'label_es': 'Disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant',
                              'label_es': 'Se mantiene constante',
                              'correct': False}],
                 'explain_en': 'The model reaches a critical match at 160 Hz where the imaginary impedance '
                               'is 0. Shifting the frequency increases the imaginary part of the impedance, '
                               'which reduces the absorption coefficient α.',
                 'explain_es': 'El modelo alcanza un acoplamiento crítico a 160 Hz, donde la impedancia '
                               'imaginaria es 0. Al cambiar la frecuencia, aumenta la parte imaginaria de la '
                               'impedancia y esto reduce el coeficiente de absorción α.',
                 'try_cta_en': 'Adjust the Drive Frequency slider to see how α drops as you move away from '
                               '160 Hz.',
                 'try_cta_es': 'Mueve el deslizador de Frecuencia (f) para ver cómo cae α al alejarte de los '
                               '160 Hz.'},
         'glossary': [{'id': 'viscous-boundary-layer',
                       'symbol': 'δ_v',
                       'term_en': 'Viscous Boundary Layer',
                       'term_es': 'Capa Límite Viscosa',
                       'plain_en': 'A microscopic layer of air near a wall where friction turns sound energy '
                                   'into a tiny amount of heat.',
                       'plain_es': 'Una capa microscópica de aire junto a la pared donde la fricción '
                                   'convierte la energía del sonido en una pequeña cantidad de calor.'},
                      {'id': 'absorption-coefficient',
                       'symbol': 'α',
                       'term_en': 'Absorption Coefficient',
                       'term_es': 'Coeficiente de Absorción',
                       'plain_en': 'A value from 0 to 1 that describes how much sound is absorbed by a '
                                   'material instead of bouncing back.',
                       'plain_es': 'Un valor de 0 a 1 que indica qué tanto sonido absorbe un material en '
                                   'lugar de rebotarlo.'},
                      {'id': 'surface-impedance',
                       'symbol': 'Z_s',
                       'term_en': 'Surface Impedance',
                       'term_es': 'Impedancia Superficial',
                       'plain_en': 'The resistance a surface offers to the movement of air particles caused '
                                   'by sound waves.',
                       'plain_es': 'La resistencia que ofrece una superficie al movimiento de las partículas '
                                   'de aire causado por las ondas sonoras.'},
                      {'id': 'critical-coupling',
                       'symbol': 'Z_s ≈ ρ_0 c_0',
                       'term_en': 'Critical Coupling',
                       'term_es': 'Acoplamiento Crítico',
                       'plain_en': 'The perfect balance where internal energy loss in the resonator matches '
                                   'the energy loss to the surrounding air.',
                       'plain_es': 'El equilibrio perfecto donde la pérdida de energía interna del resonador '
                                   'coincide con la pérdida de energía hacia el aire circundante.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Boundary Layer and Womersley Number',
                            'title_es': 'Calcula la Capa Límite y el Número de Womersley',
                            'intro_en': 'This example uses the relation between frequency, viscosity, and '
                                        'neck radius to determine damping regimes.',
                            'intro_es': 'Este ejemplo usa la relación entre frecuencia, viscosidad y el '
                                        'radio del cuello para determinar los regímenes de amortiguamiento.',
                            'step1_label_en': 'Step 1 · Full Example (δ_v at 160 Hz)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (δ_v a 160 Hz)',
                            'step1_body_en': 'For dry air (ν = 1.516 × 10⁻⁵ m²/s) at f = 160 Hz: δ_v = √(ν / '
                                             '(π × f)) = √(1.516 × 10⁻⁵ / (π × 160)) ≈ 0.000174 m, which is '
                                             '0.174 mm.',
                            'step1_body_es': 'Para aire seco (ν = 1.516 × 10⁻⁵ m²/s) a f = 160 Hz: δ_v = √(ν '
                                             '/ (π × f)) = √(1.516 × 10⁻⁵ / (π × 160)) ≈ 0.000174 m, que son '
                                             '0.174 mm.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Womersley Number Wo)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Número de Womersley Wo)',
                            'step2_body_en': 'Using r_neck = 0.65 mm and δ_v = 0.174 mm: Wo = √2 × (r_neck / '
                                             'δ_v) = √2 × (0.65 / 0.174) ≈ 5.29.',
                            'step2_body_es': 'Usando r_neck = 0.65 mm y δ_v = 0.174 mm: Wo = √2 × (r_neck / '
                                             'δ_v) = √2 × (0.65 / 0.174) ≈ 5.29.',
                            'step3_label_en': 'Step 3 · Your Turn (Effect of Radius)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Efecto del Radio)',
                            'step3_question_en': 'If you double the neck radius (r_neck) to 1.30 mm while '
                                                 'keeping the frequency at 160 Hz, what happens to the '
                                                 'Womersley number Wo?',
                            'step3_question_es': 'Si duplicas el radio del cuello (r_neck) a 1.30 mm '
                                                 'manteniendo la frecuencia en 160 Hz, ¿qué pasa con el '
                                                 'número de Womersley Wo?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It doubles to ≈ 10.58',
                                               'label_es': 'Se duplica a ≈ 10.58',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It is halved to ≈ 2.65',
                                               'label_es': 'Se reduce a la mitad a ≈ 2.65',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It remains 5.29',
                                               'label_es': 'Se mantiene en 5.29',
                                               'correct': False}],
                            'step3_explain_en': 'The Womersley number Wo is directly proportional to the '
                                                'neck radius r_neck. Doubling the radius while δ_v remains '
                                                'constant results in a doubling of Wo.',
                            'step3_explain_es': 'El número de Womersley Wo es directamente proporcional al '
                                                'radio del cuello r_neck. Duplicar el radio mientras δ_v se '
                                                'mantiene constante resulta en que Wo se duplique.'},
         'micro_checks': [{'id': 'e03-c1',
                           'kicker_en': 'What Breaks If…? · Impedance Match',
                           'kicker_es': '¿Qué Se Rompe Si…? · Acoplamiento de Impedancia',
                           'question_en': 'What happens to the absorption α if the neck radius r_neck is '
                                          'increased significantly beyond 0.65 mm?',
                           'question_es': '¿Qué pasa con la absorción α si el radio del cuello r_neck '
                                          'aumenta significativamente más allá de 0.65 mm?',
                           'choices': [{'id': 'a',
                                        'label_en': 'α increases toward 1.0',
                                        'label_es': 'α aumenta hacia 1.0',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'α remains exactly 0.9996',
                                        'label_es': 'α se mantiene exactamente en 0.9996',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'α decreases due to impedance mismatch',
                                        'label_es': 'α disminuye debido al desajuste de impedancia',
                                        'correct': True}],
                           'explain_en': 'The real part of the impedance Re(Z_s/Z_0) depends on '
                                         '(r_neck/0.65)^1.35. Increasing the radius changes this value away '
                                         'from the critical match of 1.04, reducing absorption.',
                           'explain_es': 'La parte real de la impedancia Re(Z_s/Z_0) depende de '
                                         '(r_neck/0.65)^1.35. Aumentar el radio aleja este valor del '
                                         'acoplamiento crítico de 1.04, lo que reduce la absorción.'},
                          {'id': 'e03-c2',
                           'kicker_en': 'What Breaks If…? · Bandwidth',
                           'kicker_es': '¿Qué Se Rompe Si…? · Ancho de Banda',
                           'question_en': 'According to the multi-cavity concept, why would a designer use a '
                                          'coiled array of detuned cavities instead of a single resonator?',
                           'question_es': 'Según el concepto de cavidades múltiples, ¿por qué un diseñador '
                                          'usaría un arreglo enrollado de cavidades desintonizadas en lugar '
                                          'de un solo resonador?',
                           'choices': [{'id': 'a',
                                        'label_en': 'To achieve a wider absorption band',
                                        'label_es': 'Para lograr una banda de absorción más amplia',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'To eliminate the viscous boundary layer',
                                        'label_es': 'Para eliminar la capa límite viscosa',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'To increase the resonance frequency',
                                        'label_es': 'Para aumentar la frecuencia de resonancia',
                                        'correct': False}],
                           'explain_en': 'Single resonators are narrow-band. Pairing detuned cavities in a '
                                         'coiled array allows the system to target a wider range of '
                                         'frequencies, such as the 125–315 Hz range mentioned in the folio.',
                           'explain_es': 'Los resonadores individuales tienen un ancho de banda estrecho. '
                                         'Emparejar cavidades desintonizadas en un arreglo enrollado permite '
                                         'al sistema cubrir un rango más amplio de frecuencias, como el '
                                         'rango de 125–315 Hz mencionado en el folio.'}]},
 'e04': {'slug': 'e04',
         'folio_id': 'E.04',
         'poe': {'kicker_en': 'Predict Before You Play · Sensible Heat',
                 'kicker_es': 'Predice Antes de Jugar · Calor Sensible',
                 'question_en': 'If you increase the Sensible Transfer Units (NTU) from 7.5 to 12.0, what '
                                'happens to the sensible effectiveness (ε_s)?',
                 'question_es': 'Si subes las Unidades de Transferencia Sensible (NTU) de 7.5 a 12.0, ¿qué '
                                'pasa con la efectividad sensible (ε_s)?',
                 'choices': [{'id': 'a', 'label_en': 'It decreases', 'label_es': 'Baja', 'correct': False},
                             {'id': 'b', 'label_en': 'It increases', 'label_es': 'Sube', 'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant',
                              'label_es': 'Se queda igual',
                              'correct': False}],
                 'explain_en': 'According to the relation ε = NTU / (1 + NTU), as the NTU value grows, the '
                               'fraction approaches 1. For example, increasing NTU from 7.5 to 12.0 raises '
                               'ε_s from 88.2% to approximately 92.3%.',
                 'explain_es': 'Según la relación ε = NTU / (1 + NTU), conforme el valor de NTU crece, la '
                               'fracción se acerca a 1. Por ejemplo, subir el NTU de 7.5 a 12.0 eleva la ε_s '
                               'del 88.2% a aproximadamente 92.3%.',
                 'try_cta_en': 'Test this prediction by adjusting the NTU slider in the playground below.',
                 'try_cta_es': 'Prueba esta predicción moviendo el deslizador de NTU en el simulador de '
                               'abajo.'},
         'glossary': [{'id': 'ntu-sensible',
                       'symbol': 'NTU',
                       'term_en': 'Number of Transfer Units',
                       'term_es': 'Número de Unidades de Transferencia',
                       'plain_en': 'A dimensionless parameter that represents the overall heat transfer '
                                   'capability of the exchanger.',
                       'plain_es': 'Un parámetro sin dimensiones que representa la capacidad total de '
                                   'transferencia de calor del intercambiador.'},
                      {'id': 'effectiveness-sensible',
                       'symbol': 'ε_s',
                       'term_en': 'Sensible Effectiveness',
                       'term_es': 'Efectividad Sensible',
                       'plain_en': 'The ratio of actual heat transferred to the maximum possible heat that '
                                   'could be transferred.',
                       'plain_es': 'La relación entre el calor que realmente se transfiere y el máximo calor '
                                   'que se podría transferir.'},
                      {'id': 'effectiveness-latent',
                       'symbol': 'ε_l',
                       'term_en': 'Latent Effectiveness',
                       'term_es': 'Efectividad Latente',
                       'plain_en': 'The efficiency of recovering moisture (water vapor) from the exhaust air '
                                   'stream.',
                       'plain_es': 'La eficiencia con la que se recupera la humedad (vapor de agua) del '
                                   'flujo de aire de escape.'},
                      {'id': 'membrane-biot',
                       'symbol': 'Bi_m',
                       'term_en': 'Membrane Biot Number',
                       'term_es': 'Número de Biot de la Membrana',
                       'plain_en': 'A ratio comparing the resistance to moisture transport inside the '
                                   'membrane versus the resistance at the surface.',
                       'plain_es': 'Una relación que compara la resistencia al transporte de humedad dentro '
                                   'de la membrana frente a la resistencia en la superficie.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Sensible Effectiveness',
                            'title_es': 'Calcula la Efectividad Sensible',
                            'intro_en': 'For balanced counter-current flow (Cr = 1), effectiveness is '
                                        'governed by ε = NTU / (1 + NTU).',
                            'intro_es': 'Para un flujo contracorriente balanceado (Cr = 1), la efectividad '
                                        'se rige por ε = NTU / (1 + NTU).',
                            'step1_label_en': 'Step 1 · Full Example (Default)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Predeterminado)',
                            'step1_body_en': 'Given NTU = 7.5, the effectiveness is ε_s = 7.5 / (1 + 7.5) = '
                                             '7.5 / 8.5 = 0.882, or 88.2%.',
                            'step1_body_es': 'Dado que NTU = 7.5, la efectividad es ε_s = 7.5 / (1 + 7.5) = '
                                             '7.5 / 8.5 = 0.882, o 88.2%.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (High NTU)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (NTU Alto)',
                            'step2_body_en': 'If NTU is increased to 11.0, the calculation becomes ε_s = '
                                             '11.0 / (1 + 11.0) = 11 / 12 ≈ 0.917, or 91.7%.',
                            'step2_body_es': 'Si el NTU sube a 11.0, el cálculo queda como ε_s = 11.0 / (1 + '
                                             '11.0) = 11 / 12 ≈ 0.917, o 91.7%.',
                            'step3_label_en': 'Step 3 · Your Turn (Low NTU)',
                            'step3_label_es': 'Paso 3 · Tu Turno (NTU Bajo)',
                            'step3_question_en': 'Using the same formula, what is the sensible effectiveness '
                                                 '(ε_s) if the NTU is reduced to 4.0?',
                            'step3_question_es': 'Usando la misma fórmula, ¿cuál es la efectividad sensible '
                                                 '(ε_s) si el NTU baja a 4.0?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '80%',
                                               'label_es': '80%',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '66.7%',
                                               'label_es': '66.7%',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '100%',
                                               'label_es': '100%',
                                               'correct': False}],
                            'step3_explain_en': 'The calculation is ε_s = 4.0 / (1 + 4.0) = 4 / 5 = 0.80, '
                                                'which equals 80%.',
                            'step3_explain_es': 'El cálculo es ε_s = 4.0 / (1 + 4.0) = 4 / 5 = 0.80, que '
                                                'equivale al 80%.'},
         'micro_checks': [{'id': 'e04-c1',
                           'kicker_en': 'What Breaks If…? · Frost Limits',
                           'kicker_es': '¿Qué Se Rompe Si…? · Límites de Escarcha',
                           'question_en': 'Based on the illustrative linear estimate T_frost = −3.0 − 9.5 (ε_l / ε_l,ref) with ε_l,ref = 3.85 / 4.85 ≈ 79.4%, '
                                          'what happens to the modeled frost-free outdoor limit if latent '
                                          'moisture recovery (ε_l) increases?',
                           'question_es': 'Según la estimación lineal ilustrativa T_frost = −3.0 − 9.5 (ε_l / ε_l,ref) con ε_l,ref = 3.85 / 4.85 ≈ 79.4%, '
                                          '¿qué pasa con el límite exterior modelado libre de escarcha si la '
                                          'recuperación de humedad latente (ε_l) aumenta?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The limit temperature rises (becomes warmer)',
                                        'label_es': 'La temperatura límite sube (se vuelve más cálida)',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The limit temperature remains at −3.0 °C',
                                        'label_es': 'La temperatura límite se queda en −3.0 °C',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The limit temperature drops (becomes colder)',
                                        'label_es': 'La temperatura límite baja (se vuelve más fría)',
                                        'correct': True}],
                           'explain_en': 'Increasing ε_l increases the value subtracted from −3.0, making '
                                         'the resulting T_frost more negative. In this uncalibrated linear '
                                         'illustration (not a real-equipment frost rating), higher modeled '
                                         'latent recovery shifts the estimated threshold toward colder outdoor '
                                         'temperatures.',
                           'explain_es': 'Aumentar ε_l incrementa el valor que se resta de −3.0, haciendo '
                                         'que la T_frost resultante sea más negativa. En esta ilustración '
                                         'lineal no calibrada (no una clasificación de equipo real), una mayor '
                                         'recuperación latente modelada desplaza el umbral estimado hacia '
                                         'temperaturas exteriores más frías.'},
                          {'id': 'e04-c2',
                           'kicker_en': 'What Breaks If…? · Membrane Thickness',
                           'kicker_es': '¿Qué Se Rompe Si…? · Espesor de Membrana',
                           'question_en': 'If the membrane thickness (δ_m) is increased while keeping other '
                                          'parameters constant, how is the latent effectiveness (ε_l) '
                                          'affected?',
                           'question_es': 'Si el espesor de la membrana (δ_m) aumenta mientras los demás '
                                          'parámetros se mantienen constantes, ¿cómo se ve afectada la '
                                          'efectividad latente (ε_l)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It increases',
                                        'label_es': 'Sube',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It decreases',
                                        'label_es': 'Baja',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It has no effect',
                                        'label_es': 'No tiene efecto',
                                        'correct': False}],
                           'explain_en': 'The total resistance to moisture transfer is 1/U_m = 2/h_m + δ_m / '
                                         'D_w (with sorption-partitioned air-equivalent diffusivity D_w). '
                                         'Increasing δ_m increases the resistance, which lowers U_m and '
                                         'consequently reduces modeled ε_l.',
                           'explain_es': 'La resistencia total a la transferencia de humedad es 1/U_m = '
                                         '2/h_m + δ_m / D_w (con difusividad equivalente en aire D_w). '
                                         'Aumentar δ_m incrementa la resistencia, lo que reduce U_m y, por '
                                         'consecuencia, baja la ε_l modelada.'}]},
 'e05': {'slug': 'e05',
         'folio_id': 'E.05',
         'poe': {'kicker_en': 'Predict Before You Play · Surcharge vs. Pore Pressure',
                 'kicker_es': 'Predice Antes de Jugar · Sobrecarga vs. Presión de Poros',
                 'question_en': 'If you increase the foundation surcharge load from 120 kPa to 200 kPa while '
                                'keeping time and soil properties constant, what happens to the pore '
                                'pressure ratio (ru)?',
                 'question_es': 'Si aumentas la carga de sobrecarga de la cimentación de 120 kPa a 200 kPa, '
                                'manteniendo el tiempo y las propiedades del suelo constantes, ¿qué pasa con '
                                'la relación de presión de poros (ru)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It decreases',
                              'label_es': 'Disminuye',
                              'correct': False},
                             {'id': 'b', 'label_en': 'It increases', 'label_es': 'Aumenta', 'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains unchanged',
                              'label_es': 'Se queda igual',
                              'correct': False}],
                 'explain_en': "The ratio ru is calculated as Δu / σ'_{v0}, where Δu is derived from the "
                               'surcharge Δq. Increasing Δq directly increases the excess pore pressure, '
                               'which raises the ru value.',
                 'explain_es': "La relación ru se calcula como Δu / σ'_{v0}, donde Δu proviene de la "
                               'sobrecarga Δq. Al aumentar Δq, aumenta la presión de poros excedente y, por '
                               'lo tanto, sube el valor de ru.',
                 'try_cta_en': 'Adjust the surcharge slider in the playground to see how ru reacts in real '
                               'time.',
                 'try_cta_es': 'Mueve el deslizador de sobrecarga en el simulador para ver cómo reacciona ru '
                               'en tiempo real.'},
         'glossary': [{'id': 'excess-pore-pressure',
                       'symbol': 'Δu',
                       'term_en': 'Excess Pore Pressure',
                       'term_es': 'Presión de Poros Excedente',
                       'plain_en': 'The additional water pressure that builds up in the gaps between soil '
                                   'particles when a new load is applied.',
                       'plain_es': 'Es la presión extra del agua que se acumula en los huecos entre las '
                                   'partículas del suelo cuando aplicas una carga nueva.'},
                      {'id': 'consolidation-coefficient',
                       'symbol': 'c_v',
                       'term_en': 'Consolidation Coefficient',
                       'term_es': 'Coeficiente de Consolidación',
                       'plain_en': 'A value that describes how quickly water can be squeezed out of a soil '
                                   'layer under pressure.',
                       'plain_es': 'Un valor que indica qué tan rápido puede salir el agua de una capa de '
                                   'suelo cuando se le aplica presión.'},
                      {'id': 'pore-pressure-ratio',
                       'symbol': 'r_u',
                       'term_en': 'Pore Pressure Ratio',
                       'term_es': 'Relación de Presión de Poros',
                       'plain_en': 'A ratio comparing the current excess water pressure to the initial '
                                   'effective pressure of the soil.',
                       'plain_es': 'Una relación que compara la presión actual del agua excedente con la '
                                   'presión efectiva inicial del suelo.'},
                      {'id': 'cfa-pile',
                       'symbol': 'CFA',
                       'term_en': 'Continuous Flight Auger Pile',
                       'term_es': 'Pilote de Tornillo Continuo (CFA)',
                       'plain_en': 'A deep foundation pile created by drilling a continuous auger into the '
                                   'ground and filling it with grout.',
                       'plain_es': 'Un pilote de cimentación profunda que se hace perforando con un tornillo '
                                   'continuo y rellenándolo con lechada de cemento.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Settlement and Design Load',
                            'title_es': 'Calcula el Asentamiento y la Carga de Diseño',
                            'intro_en': 'This example uses the Terzaghi consolidation model and the '
                                        'illustrative CFA capacity formula.',
                            'intro_es': 'Este ejemplo usa el modelo de consolidación de Terzaghi y la '
                                        'fórmula ilustrativa de capacidad CFA.',
                            'step1_label_en': 'Step 1 · Full Example (Settlement)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Asentamiento)',
                            'step1_body_en': 'For Δq = 120 kPa and U_avg = 63.2%, the assumed settlement is '
                                             'S_c = (120 / 120) × 66.7 × 0.632 = 42.2 mm.',
                            'step1_body_es': 'Para Δq = 120 kPa y U_avg = 63.2%, el asentamiento asumido es '
                                             'S_c = (120 / 120) × 66.7 × 0.632 = 42.2 mm.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Design Load)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Carga de Diseño)',
                            'step2_body_en': 'If Δq increases to 240 kPa, the settlement doubles to 84.4 mm. '
                                             'Now calculate the design load: P_design = 1,400 + 1.25 × (240) '
                                             '= 1,700 kN.',
                            'step2_body_es': 'Si Δq sube a 240 kPa, el asentamiento se duplica a 84.4 mm. '
                                             'Ahora calcula la carga de diseño: P_design = 1,400 + 1.25 × '
                                             '(240) = 1,700 kN.',
                            'step3_label_en': 'Step 3 · Your Turn (Verification)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Verificación)',
                            'step3_question_en': 'Using the formula from Step 2, what is the assumed '
                                                 'P_design when the surcharge Δq is 120 kPa?',
                            'step3_question_es': 'Usando la fórmula del Paso 2, ¿cuál es la P_design asumida '
                                                 'cuando la sobrecarga Δq es de 120 kPa?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '1,400 kN',
                                               'label_es': '1,400 kN',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '1,550 kN',
                                               'label_es': '1,550 kN',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '1,650 kN',
                                               'label_es': '1,650 kN',
                                               'correct': False}],
                            'step3_explain_en': 'P_design = 1,400 + 1.25 × (120) = 1,400 + 150 = 1,550 kN.',
                            'step3_explain_es': 'P_design = 1,400 + 1.25 × (120) = 1,400 + 150 = 1,550 kN.'},
         'micro_checks': [{'id': 'e05-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'If the pore pressure ratio (ru) increases because water is '
                                          'draining slowly, how does this affect the illustrative CFA pile '
                                          'capacity (Q_ult)?',
                           'question_es': 'Si la relación de presión de poros (ru) aumenta porque el agua '
                                          'drena lento, ¿cómo afecta esto la capacidad ilustrativa del '
                                          'pilote CFA (Q_ult)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Q_ult increases',
                                        'label_es': 'Q_ult aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Q_ult decreases',
                                        'label_es': 'Q_ult disminuye',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'Q_ult remains constant',
                                        'label_es': 'Q_ult se queda igual',
                                        'correct': False}],
                           'explain_en': 'The formula Q_ult = 2,380 × (1 − 0.65 ru) + 1,980 × (1 − 0.35 ru) '
                                         'shows that as ru increases, the capacity terms decrease.',
                           'explain_es': 'La fórmula Q_ult = 2,380 × (1 − 0.65 ru) + 1,980 × (1 − 0.35 ru) '
                                         'muestra que conforme ru aumenta, los términos de capacidad '
                                         'disminuyen.'},
                          {'id': 'e05-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'According to the model rules, at what value of the pore pressure '
                                          'ratio (ru) is an illustrative alert triggered?',
                           'question_es': 'Según las reglas del modelo, ¿en qué valor de la relación de '
                                          'presión de poros (ru) se activa una alerta ilustrativa?',
                           'choices': [{'id': 'a',
                                        'label_en': 'ru ≥ 0.70',
                                        'label_es': 'ru ≥ 0.70',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'ru ≥ 0.32',
                                        'label_es': 'ru ≥ 0.32',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'ru ≥ 0.22',
                                        'label_es': 'ru ≥ 0.22',
                                        'correct': False}],
                           'explain_en': 'The rules explicitly state that ru ≥ 0.70 or FS < 2.0 is treated '
                                         'as an illustrative alert.',
                           'explain_es': 'Las reglas indican explícitamente que ru ≥ 0.70 o FS < 2.0 se '
                                         'considera una alerta ilustrativa.'}]},
 'e06': {'slug': 'e06',
         'folio_id': 'E.06',
         'poe': {'kicker_en': 'Predict Before You Play · Seismic Isolation',
                 'kicker_es': 'Predice Antes de Jugar · Aislamiento Sísmico',
                 'question_en': 'If you transition a building from a fixed-base to an isolated-base system '
                                'with a period of 2.85 s, what happens to the seismic base shear ratio (V_b '
                                '/ W)?',
                 'question_es': 'Si pasas un edificio de base fija a un sistema de base aislada con un '
                                'periodo de 2.85 s, ¿qué pasa con la relación de cortante basal sísmico (V_b '
                                '/ W)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases because the building becomes more flexible.',
                              'label_es': 'Aumenta porque el edificio se vuelve más flexible.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases significantly, potentially reducing the force by '
                                          'over 80%.',
                              'label_es': 'Disminuye significativamente, reduciendo la fuerza potencialmente '
                                          'en más del 80%.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant as long as the building weight is the same.',
                              'label_es': 'Se mantiene constante siempre y cuando el peso del edificio sea '
                                          'el mismo.',
                              'correct': False}],
                 'explain_en': 'The model shows that while a fixed-base response is high, an isolated system '
                               'with T_M = 2.85 s and B_M = 1.54 results in a base shear ratio of 0.137, '
                               'which is 86% lower than the S_DS value of 1.00 g.',
                 'explain_es': 'El modelo muestra que mientras la respuesta de base fija es alta, un sistema '
                               'aislado con T_M = 2.85 s y B_M = 1.54 resulta en una relación de cortante '
                               'basal de 0.137, que es 86% menor que el valor S_DS de 1.00 g.',
                 'try_cta_en': 'Trigger a quake in the playground to see the isolated hospital glide while '
                               'the fixed one whips.',
                 'try_cta_es': 'Activa un sismo en el simulador para ver cómo el hospital aislado se desliza '
                               'mientras el de base fija se sacude violentamente.'},
         'glossary': [{'id': 'isolated-period',
                       'symbol': 'T_M',
                       'term_en': 'Isolated Period',
                       'term_es': 'Periodo Aislado',
                       'plain_en': 'The time it takes for the isolated building to complete one full '
                                   'back-and-forth swing during an earthquake.',
                       'plain_es': 'El tiempo que tarda el edificio aislado en completar un balanceo '
                                   'completo de ida y vuelta durante un sismo.'},
                      {'id': 'damping-factor',
                       'symbol': 'B_M',
                       'term_en': 'Damping Factor',
                       'term_es': 'Factor de Amortiguamiento',
                       'plain_en': "A multiplier that reduces the earthquake's effect based on how much "
                                   'energy the rubber bearings absorb.',
                       'plain_es': 'Un multiplicador que reduce el efecto del sismo basándose en cuánta '
                                   'energía absorben los apoyos de goma.'},
                      {'id': 'isolator-displacement',
                       'symbol': 'D_M',
                       'term_en': 'Isolator Displacement',
                       'term_es': 'Desplazamiento del Aislador',
                       'plain_en': 'The maximum distance the base bearings stretch or shift during the '
                                   'seismic event.',
                       'plain_es': 'La distancia máxima que los apoyos de la base se estiran o desplazan '
                                   'durante el evento sísmico.'},
                      {'id': 'base-shear-ratio',
                       'symbol': 'C_s',
                       'term_en': 'Seismic Base Shear Ratio',
                       'term_es': 'Relación de Cortante Basal Sísmico',
                       'plain_en': "The fraction of the building's total weight that is pushed horizontally "
                                   'by the earthquake.',
                       'plain_es': 'La fracción del peso total del edificio que es empujada horizontalmente '
                                   'por el sismo.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Base Shear Ratio',
                            'title_es': 'Calcula la Relación de Cortante Basal',
                            'intro_en': 'This example uses the relation C_s = S_D1 / (T_M B_M) within the '
                                        'boundaries of the provided model values.',
                            'intro_es': 'Este ejemplo usa la relación C_s = S_D1 / (T_M B_M) dentro de los '
                                        'límites de los valores del modelo proporcionados.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Línea Base)',
                            'step1_body_en': 'Given S_D1 = 0.60 g, T_M = 2.85 s, and B_M = 1.54: C_s = 0.60 '
                                             '/ (2.85 × 1.54) = 0.60 / 4.389 = 0.137.',
                            'step1_body_es': 'Dados S_D1 = 0.60 g, T_M = 2.85 s y B_M = 1.54: C_s = 0.60 / '
                                             '(2.85 × 1.54) = 0.60 / 4.389 = 0.137.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Increased Intensity)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Intensidad Aumentada)',
                            'step2_body_en': 'If the earthquake intensity S_D1 increases to 1.20 g while T_M '
                                             'and B_M stay the same: C_s = 1.20 / (2.85 × 1.54) = 1.20 / '
                                             '4.389 = 0.273.',
                            'step2_body_es': 'Si la intensidad del sismo S_D1 aumenta a 1.20 g mientras T_M '
                                             'y B_M se mantienen iguales: C_s = 1.20 / (2.85 × 1.54) = 1.20 '
                                             '/ 4.389 = 0.273.',
                            'step3_label_en': 'Step 3 · Your Turn (Increased Damping)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Amortiguamiento Aumentado)',
                            'step3_question_en': 'If you keep S_D1 = 0.60 g and T_M = 2.85 s, but increase '
                                                 'the damping factor B_M to 2.0, what happens to the base '
                                                 'shear ratio C_s?',
                            'step3_question_es': 'Si mantienes S_D1 = 0.60 g y T_M = 2.85 s, pero aumentas '
                                                 'el factor de amortiguamiento B_M a 2.0, ¿qué pasa con la '
                                                 'relación de cortante basal C_s?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'C_s increases because the system is stiffer.',
                                               'label_es': 'C_s aumenta porque el sistema es más rígido.',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'C_s decreases because B_M is in the denominator.',
                                               'label_es': 'C_s disminuye porque B_M está en el denominador.',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': 'C_s remains 0.137 because S_D1 is unchanged.',
                                               'label_es': 'C_s se mantiene en 0.137 porque S_D1 no cambió.',
                                               'correct': False}],
                            'step3_explain_en': 'Since B_M is in the denominator of the formula C_s = S_D1 / '
                                                '(T_M B_M), increasing the damping factor reduces the '
                                                'resulting base shear ratio.',
                            'step3_explain_es': 'Como B_M está en el denominador de la fórmula C_s = S_D1 / '
                                                '(T_M B_M), aumentar el factor de amortiguamiento reduce la '
                                                'relación de cortante basal resultante.'},
         'micro_checks': [{'id': 'e06-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What is the physical consequence if the calculated isolator '
                                          'displacement D_M exceeds the assumed 400 mm moat clearance?',
                           'question_es': '¿Cuál es la consecuencia física si el desplazamiento calculado '
                                          'del aislador D_M excede la fosa de separación asumida de 400 mm?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The building will automatically increase its period '
                                                    'T_M.',
                                        'label_es': 'El edificio aumentará automáticamente su periodo T_M.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The building will collide with the surrounding moat '
                                                    'wall (pounding).',
                                        'label_es': 'El edificio chocará contra la pared de la fosa '
                                                    '(golpeteo).',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The base shear ratio C_s will immediately drop to zero.',
                                        'label_es': 'La relación de cortante basal C_s caerá inmediatamente '
                                                    'a cero.',
                                        'correct': False}],
                           'explain_en': 'The moat is the physical gap allowed for the building to move; if '
                                         'D_M exceeds this gap, the structure hits the boundary.',
                           'explain_es': 'La fosa es el espacio físico permitido para que el edificio se '
                                         'mueva; si D_M excede este espacio, la estructura choca contra el '
                                         'límite.'},
                          {'id': 'e06-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Can the specific numbers in this folio (e.g., T_M = 2.85 s, B_M = '
                                          '1.54) be used directly to design a real-world hospital?',
                           'question_es': '¿Se pueden usar los números específicos de este folio (ej. T_M = '
                                          '2.85 s, B_M = 1.54) directamente para diseñar un hospital real?',
                           'choices': [{'id': 'a',
                                        'label_en': 'No, this is an educational model and not a certified '
                                                    'design method.',
                                        'label_es': 'No, este es un modelo educativo y no un método de '
                                                    'diseño certificado.',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Yes, as long as the moat is at least 400 mm.',
                                        'label_es': 'Sí, siempre y cuando la fosa sea de al menos 400 mm.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Yes, because it follows ASCE 7-22 benchmarks.',
                                        'label_es': 'Sí, porque sigue los parámetros de referencia de ASCE '
                                                    '7-22.',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states it is an explanation, not a design '
                                         'method, and that assumed numbers must not be used on real '
                                         'structures.',
                           'explain_es': 'El folio establece explícitamente que es una explicación, no un '
                                         'método de diseño, y que los números asumidos no deben usarse en '
                                         'estructuras reales.'}]},
 'e07': {'slug': 'e07',
         'folio_id': 'E.07',
         'poe': {'kicker_en': 'Predict Before You Play · Stability Thresholds',
                 'kicker_es': 'Predice Antes de Jugar · Umbrales de Estabilidad',
                 'question_en': 'If you increase the mean wind velocity from 52.0 m/s toward the critical '
                                'value of 76.4 m/s, what happens to the net torsional damping (ζ_net)?',
                 'question_es': 'Si aumentas la velocidad media del viento de 52.0 m/s hacia el valor '
                                'crítico de 76.4 m/s, ¿qué pasa con el amortiguamiento torsional neto '
                                '(ζ_net)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases, making the bridge more stable.',
                              'label_es': 'Aumenta, haciendo que el puente sea más estable.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases until it reaches zero, triggering flutter.',
                              'label_es': 'Disminuye hasta llegar a cero, detonando el flutter.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant regardless of wind speed.',
                              'label_es': 'Se mantiene constante sin importar la velocidad del viento.',
                              'correct': False}],
                 'explain_en': 'Stability depends on ζ_net > 0. As wind speed approaches U_crit = 76.4 m/s, '
                               'the aerodynamic forces counteract the structural damping until the net value '
                               'hits zero.',
                 'explain_es': 'La estabilidad depende de que ζ_net sea mayor a 0. Conforme la velocidad del '
                               'viento se acerca a U_crit = 76.4 m/s, las fuerzas aerodinámicas '
                               'contrarrestan el amortiguamiento estructural hasta que el valor neto llega a '
                               'cero.',
                 'try_cta_en': 'Adjust the wind velocity slider to see the stability verdict change in the '
                               'playground.',
                 'try_cta_es': 'Mueve el deslizador de velocidad del viento para ver cómo cambia el '
                               'veredicto de estabilidad en el simulador.'},
         'glossary': [{'id': 'aeroelastic-flutter',
                       'symbol': 'Flutter',
                       'term_en': 'Aeroelastic Flutter',
                       'term_es': 'Flutter Aeroelástico',
                       'plain_en': 'A dangerous condition where wind forces cause a bridge to vibrate with '
                                   'increasing amplitude until it potentially collapses.',
                       'plain_es': 'Una condición peligrosa donde las fuerzas del viento hacen que un puente '
                                   'vibre con amplitudes cada vez mayores hasta que podría colapsar.'},
                      {'id': 'scanlan-derivatives',
                       'symbol': 'A_2*',
                       'term_en': 'Scanlan Derivatives',
                       'term_es': 'Derivadas de Scanlan',
                       'plain_en': 'Mathematical coefficients that describe how the shape of a bridge deck '
                                   'affects the wind forces acting on it during motion.',
                       'plain_es': 'Coeficientes matemáticos que describen cómo la forma del tablero de un '
                                   'puente afecta las fuerzas del viento cuando el puente se mueve.'},
                      {'id': 'pinn-digital-twin',
                       'symbol': 'PINN',
                       'term_en': 'Physics-Informed Neural Network',
                       'term_es': 'Red Neuronal Informada por la Física',
                       'plain_en': 'An AI model that predicts structural stress by combining sparse sensor '
                                   'data with the actual laws of physics (PDEs).',
                       'plain_es': 'Un modelo de IA que predice el estrés estructural combinando datos de '
                                   'pocos sensores con las leyes reales de la física (EDPs).'},
                      {'id': 'reduced-velocity',
                       'symbol': 'U_red',
                       'term_en': 'Reduced Wind Velocity',
                       'term_es': 'Velocidad Reducida del Viento',
                       'plain_en': "A non-dimensional number that relates wind speed to the bridge's width "
                                   'and natural frequency to determine stability.',
                       'plain_es': 'Un número adimensional que relaciona la velocidad del viento con el '
                                   'ancho y la frecuencia natural del puente para determinar la '
                                   'estabilidad.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Reduced Velocity',
                            'title_es': 'Calcula la Velocidad Reducida',
                            'intro_en': 'The reduced velocity U_red governs the aeroelastic regime based on '
                                        'the relation U_red = U / (f_α B).',
                            'intro_es': 'La velocidad reducida U_red gobierna el régimen aeroelástico '
                                        'basándose en la relación U_red = U / (f_α B).',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Base)',
                            'step1_body_en': 'For U = 52.0 m/s, f_α = 0.235 Hz, and B = 36 m: U_red = 52.0 / '
                                             '(0.235 × 36) = 52.0 / 8.46 ≈ 6.15.',
                            'step1_body_es': 'Para U = 52.0 m/s, f_α = 0.235 Hz y B = 36 m: U_red = 52.0 / '
                                             '(0.235 × 36) = 52.0 / 8.46 ≈ 6.15.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Critical Speed)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Velocidad Crítica)',
                            'step2_body_en': 'At the critical velocity U = 76.4 m/s, with the same f_α and '
                                             'B: U_red = 76.4 / (0.235 × 36) = 76.4 / 8.46 ≈ 9.03.',
                            'step2_body_es': 'En la velocidad crítica U = 76.4 m/s, con el mismo f_α y B: '
                                             'U_red = 76.4 / (0.235 × 36) = 76.4 / 8.46 ≈ 9.03.',
                            'step3_label_en': 'Step 3 · Your Turn (Geometry Change)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Cambio de Geometría)',
                            'step3_question_en': 'If the bridge width B is increased to 40 m while keeping U '
                                                 '= 52.0 m/s and f_α = 0.235 Hz, what happens to the reduced '
                                                 'velocity U_red?',
                            'step3_question_es': 'Si el ancho del puente B aumenta a 40 m manteniendo U = '
                                                 '52.0 m/s y f_α = 0.235 Hz, ¿qué pasa con la velocidad '
                                                 'reducida U_red?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It decreases.',
                                               'label_es': 'Disminuye.',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It increases.',
                                               'label_es': 'Aumenta.',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It stays the same.',
                                               'label_es': 'Se queda igual.',
                                               'correct': False}],
                            'step3_explain_en': 'Since B is in the denominator of the formula U_red = U / '
                                                '(f_α B), increasing the width increases the denominator, '
                                                'which reduces the overall value of U_red.',
                            'step3_explain_es': 'Como B está en el denominador de la fórmula U_red = U / '
                                                '(f_α B), aumentar el ancho incrementa el denominador, lo '
                                                'que reduce el valor total de U_red.'},
         'micro_checks': [{'id': 'e07-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the PINN total loss (L_total) if the physics loss '
                                          'weight (λ_pde) is reduced to a very small value like 0.1?',
                           'question_es': '¿Qué pasa con la pérdida total de la PINN (L_total) si el peso de '
                                          'la pérdida física (λ_pde) se reduce a un valor muy pequeño como '
                                          '0.1?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The model ignores the sensor data.',
                                        'label_es': 'El modelo ignora los datos de los sensores.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The PDE residuals are completely eliminated.',
                                        'label_es': 'Los residuales de la EDP se eliminan por completo.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The influence of the physics laws on the total loss '
                                                    'decreases.',
                                        'label_es': 'La influencia de las leyes físicas en la pérdida total '
                                                    'disminuye.',
                                        'correct': True}],
                           'explain_en': 'The total loss is the sum of data loss and the weighted physics '
                                         'loss (λ_pde ‖R_pde‖²). A smaller λ_pde reduces the penalty for '
                                         'violating the PDE.',
                           'explain_es': 'La pérdida total es la suma de la pérdida de datos y la pérdida '
                                         'física ponderada (λ_pde ‖R_pde‖²). Un λ_pde más pequeño reduce la '
                                         'penalización por violar la EDP.'},
                          {'id': 'e07-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If a calculation shows the net torsional damping (ζ_net) is '
                                          '−1.2%, what is the aeroelastic verdict for the bridge?',
                           'question_es': 'Si un cálculo muestra que el amortiguamiento torsional neto '
                                          '(ζ_net) es de −1.2%, ¿cuál es el veredicto aeroelástico para el '
                                          'puente?',
                           'choices': [{'id': 'a',
                                        'label_en': 'STABLE',
                                        'label_es': 'ESTABLE',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'UNSTABLE (Flutter)',
                                        'label_es': 'INESTABLE (Flutter)',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'NEUTRAL',
                                        'label_es': 'NEUTRO',
                                        'correct': False}],
                           'explain_en': 'Flutter begins when ζ_net ≤ 0. A negative value indicates that the '
                                         'system is adding energy to the oscillations rather than '
                                         'dissipating it.',
                           'explain_es': 'El flutter comienza cuando ζ_net ≤ 0. Un valor negativo indica que '
                                         'el sistema está añadiendo energía a las oscilaciones en lugar de '
                                         'disiparla.'}]},
 'e08': {'slug': 'e08',
         'folio_id': 'E.08',
         'poe': {'kicker_en': 'Predict Before You Play · Surface Impact',
                 'kicker_es': 'Predice Antes de Jugar · Impacto en Superficie',
                 'question_en': 'If you increase the Geotechnical Volume Loss Ratio (V_L) in the simulator, '
                                'what happens to the Centerline Max Settlement (S_max)?',
                 'question_es': 'Si aumentas la Relación de Pérdida de Volumen (V_L) en el simulador, ¿qué '
                                'pasa con el Asentamiento Máximo en la Línea Central (S_max)?',
                 'choices': [{'id': 'a',
                              'label_en': 'The settlement decreases',
                              'label_es': 'El asentamiento disminuye',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The settlement increases',
                              'label_es': 'El asentamiento aumenta',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The settlement remains constant',
                              'label_es': 'El asentamiento se mantiene constante',
                              'correct': False}],
                 'explain_en': 'S_max is directly proportional to V_L. According to the governing law, a '
                               'higher volume loss ratio increases the amount of soil moving into the void, '
                               'deepening the Gaussian trough.',
                 'explain_es': 'S_max es directamente proporcional a V_L. Según la ley gobernante, una mayor '
                               'relación de pérdida de volumen aumenta la cantidad de suelo que se desplaza '
                               'hacia el vacío, profundizando la cubeta gaussiana.',
                 'try_cta_en': 'Adjust the V_L slider in the playground to see the street surface dip in '
                               'real time.',
                 'try_cta_es': 'Mueve el deslizador de V_L en el simulador para ver cómo se hunde la calle '
                               'en tiempo real.'},
         'glossary': [{'id': 'volume-loss-ratio',
                       'symbol': 'V_L',
                       'term_en': 'Volume Loss Ratio',
                       'term_es': 'Relación de Pérdida de Volumen',
                       'plain_en': "The percentage of the tunnel's excavated volume that results in surface "
                                   'settlement.',
                       'plain_es': 'El porcentaje del volumen excavado por el túnel que se traduce en un '
                                   'hundimiento de la superficie.'},
                      {'id': 'inflection-width',
                       'symbol': 'i',
                       'term_en': 'Trough Inflection Width',
                       'term_es': 'Ancho de Inflexión de la Cubeta',
                       'plain_en': 'The horizontal distance from the tunnel center to the point where the '
                                   'settlement curve is steepest.',
                       'plain_es': 'La distancia horizontal desde el centro del túnel hasta el punto donde '
                                   'la curva de asentamiento es más pronunciada.'},
                      {'id': 'max-settlement',
                       'symbol': 'S_max',
                       'term_en': 'Centerline Max Settlement',
                       'term_es': 'Asentamiento Máximo en la Línea Central',
                       'plain_en': "The maximum vertical dip measured directly above the tunnel's path.",
                       'plain_es': 'El hundimiento vertical máximo medido directamente arriba de la '
                                   'trayectoria del túnel.'},
                      {'id': 'face-pressure',
                       'symbol': 'P_face',
                       'term_en': 'TBM Face Support Pressure',
                       'term_es': 'Presión de Soporte del Frente de la TBM',
                       'plain_en': 'The pressure the machine applies to the soil at the cutting head to '
                                   'prevent the ground from collapsing.',
                       'plain_es': 'La presión que la máquina aplica al suelo en el cabezal de corte para '
                                   'evitar que el terreno colapse.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Surface Settlement',
                            'title_es': 'Calcula el Asentamiento de Superficie',
                            'intro_en': 'This example uses the relation S_max = (V_L × A_t) / (√2π × i) '
                                        'within the limits of a constant-volume Gaussian model.',
                            'intro_es': 'Este ejemplo usa la relación S_max = (V_L × A_t) / (√2π × i) dentro '
                                        'de los límites de un modelo gaussiano de volumen constante.',
                            'step1_label_en': 'Step 1 · Full Example (Baseline)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Línea Base)',
                            'step1_body_en': 'For D = 9.8 m, the area A_t = π(9.8)² / 4 ≈ 75.43 m². With V_L '
                                             '= 0.75% (0.0075) and i = 12.0 m, S_max = (0.0075 × 75.43) / '
                                             '(2.506 × 12.0) ≈ 0.0188 m, which is 18.8 mm.',
                            'step1_body_es': 'Para D = 9.8 m, el área A_t = π(9.8)² / 4 ≈ 75.43 m². Con V_L '
                                             '= 0.75% (0.0075) e i = 12.0 m, S_max = (0.0075 × 75.43) / '
                                             '(2.506 × 12.0) ≈ 0.0188 m, que son 18.8 mm.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Scaling)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Escalamiento)',
                            'step2_body_en': 'If the Volume Loss Ratio (V_L) doubles to 1.5% while D and i '
                                             'remain constant, the S_max will also double: 18.8 mm × 2 = '
                                             '37.6 mm.',
                            'step2_body_es': 'Si la Relación de Pérdida de Volumen (V_L) se duplica a 1.5% '
                                             'mientras D e i se mantienen constantes, el S_max también se '
                                             'duplicará: 18.8 mm × 2 = 37.6 mm.',
                            'step3_label_en': 'Step 3 · Your Turn (Reduction)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Reducción)',
                            'step3_question_en': 'If you successfully reduce the Volume Loss Ratio (V_L) to '
                                                 '0.375% (half of the baseline 0.75%), what is the new '
                                                 'S_max?',
                            'step3_question_es': 'Si logras reducir la Relación de Pérdida de Volumen (V_L) '
                                                 'a 0.375% (la mitad del 0.75% base), ¿cuál es el nuevo '
                                                 'S_max?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '18.8 mm',
                                               'label_es': '18.8 mm',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '9.4 mm',
                                               'label_es': '9.4 mm',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '4.7 mm',
                                               'label_es': '4.7 mm',
                                               'correct': False}],
                            'step3_explain_en': 'Since S_max is linearly proportional to V_L, reducing V_L '
                                                'by half reduces the maximum settlement by half: 18.8 mm / 2 '
                                                '= 9.4 mm.',
                            'step3_explain_es': 'Como S_max es linealmente proporcional a V_L, reducir V_L a '
                                                'la mitad reduce el asentamiento máximo a la mitad: 18.8 mm '
                                                '/ 2 = 9.4 mm.'},
         'micro_checks': [{'id': 'e08-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the surface if the TBM face pressure (P_face) '
                                          'drops significantly below the balanced point?',
                           'question_es': '¿Qué pasa en la superficie si la presión de soporte del frente '
                                          '(P_face) cae significativamente por debajo del punto de '
                                          'equilibrio?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The surface bulges upward',
                                        'label_es': 'La superficie se abomba hacia arriba',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The inflection width (i) increases',
                                        'label_es': 'El ancho de inflexión (i) aumenta',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'V_L increases, deepening the settlement trough',
                                        'label_es': 'V_L aumenta, profundizando la cubeta de asentamiento',
                                        'correct': True}],
                           'explain_en': 'Under-pressurized digging allows more soil to move toward the TBM '
                                         'face, increasing the volume loss ratio (V_L) and causing a deeper '
                                         'surface dip.',
                           'explain_es': 'Excavar con baja presión permite que más suelo se mueva hacia el '
                                         'frente de la TBM, aumentando la relación de pérdida de volumen '
                                         '(V_L) y provocando un hundimiento más profundo.'},
                          {'id': 'e08-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'According to the provided benchmarks, what is the model limit for '
                                          'the maximum trough slope (β_max) to avoid excessive structural '
                                          'risk?',
                           'question_es': 'Según los parámetros proporcionados, ¿cuál es el límite del '
                                          'modelo para la pendiente máxima de la cubeta (β_max) para evitar '
                                          'un riesgo estructural excesivo?',
                           'choices': [{'id': 'a', 'label_en': '1/500', 'label_es': '1/500', 'correct': True},
                                       {'id': 'b',
                                        'label_en': '1/100',
                                        'label_es': '1/100',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '1/1000',
                                        'label_es': '1/1000',
                                        'correct': False}],
                           'explain_en': 'The folio specifies a model limit of β_max < 1/500; the current '
                                         'benchmark of 1/1,050 is safely within this window.',
                           'explain_es': 'El folio especifica un límite de modelo de β_max < 1/500; el valor '
                                         'de referencia actual de 1/1,050 está cómodamente dentro de este '
                                         'margen.'}]},
 'e09': {'slug': 'e09',
         'folio_id': 'E.09',
         'poe': {'kicker_en': 'Predict Before You Play · The Power of Cubes',
                 'kicker_es': 'Predice Antes de Jugar · El Poder de los Cubos',
                 'question_en': "If the bacterial calcite precipitation reduces a crack's width by 94%, how "
                                'much of the original liquid flow is blocked?',
                 'question_es': 'Si la precipitación de calcita bacteriana reduce el ancho de una grieta en '
                                'un 94%, ¿qué porcentaje del flujo original de líquido se bloquea?',
                 'choices': [{'id': 'a',
                              'label_en': 'Approximately 94%',
                              'label_es': 'Aproximadamente el 94%',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'Approximately 99.98%',
                              'label_es': 'Aproximadamente el 99.98%',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'Approximately 6%',
                              'label_es': 'Aproximadamente el 6%',
                              'correct': False}],
                 'explain_en': 'Flow in parallel-plate cracks follows a cubic law (Q ∝ w³). Reducing width '
                               'from 0.30 mm to 0.018 mm results in a flow ratio of (0.018/0.30)³ = 2.2 × '
                               '10⁻⁴, which is a 99.98% reduction.',
                 'explain_es': 'El flujo en grietas de placas paralelas sigue una ley cúbica (Q ∝ w³). '
                               'Reducir el ancho de 0.30 mm a 0.018 mm resulta en una relación de flujo de '
                               '(0.018/0.30)³ = 2.2 × 10⁻⁴, lo que equivale a una reducción del 99.98%.',
                 'try_cta_en': 'Adjust the crack aperture and catalyst activity in the playground to see the '
                               'seal in action.',
                 'try_cta_es': 'Ajusta la apertura de la grieta y la actividad del catalizador en el '
                               'simulador para ver el sellado en acción.'},
         'glossary': [{'id': 'lucas-washburn',
                       'symbol': 'z(t)',
                       'term_en': 'Lucas–Washburn Capillary Imbibition',
                       'term_es': 'Imbibición Capilar de Lucas–Washburn',
                       'plain_en': 'The process where liquid is spontaneously drawn into a narrow gap or '
                                   'pore due to surface tension.',
                       'plain_es': 'El proceso donde un líquido es absorbido espontáneamente en un espacio '
                                   'estrecho o poro debido a la tensión superficial.'},
                      {'id': 'calcite-precipitation',
                       'symbol': 'CaCO₃',
                       'term_en': 'Calcite Precipitation',
                       'term_es': 'Precipitación de Calcita',
                       'plain_en': 'The formation of solid calcium carbonate crystals that act as a '
                                   'biological filler to plug cracks.',
                       'plain_es': 'La formación de cristales sólidos de carbonato de calcio que actúan como '
                                   'un relleno biológico para tapar grietas.'},
                      {'id': 'cubic-flow-law',
                       'symbol': 'Q ∝ w³',
                       'term_en': 'Cubic Flow Law',
                       'term_es': 'Ley de Flujo Cúbico',
                       'plain_en': 'A principle stating that the amount of fluid leaking through a crack '
                                   'drops drastically as the crack narrows, proportional to the cube of the '
                                   'width.',
                       'plain_es': 'Un principio que indica que la cantidad de fluido que se filtra por una '
                                   'grieta cae drásticamente a medida que esta se estrecha, proporcional al '
                                   'cubo del ancho.'},
                      {'id': 'coda-wave-interferometry',
                       'symbol': 'Δv/v',
                       'term_en': 'Coda-Wave Interferometry (CWI)',
                       'term_es': 'Interferometría de Ondas Coda (CWI)',
                       'plain_en': 'A sensing method using scattered ultrasonic waves to detect tiny changes '
                                   'in the stiffness or integrity of a material.',
                       'plain_es': 'Un método de detección que usa ondas ultrasónicas dispersas para notar '
                                   'cambios diminutos en la rigidez o integridad de un material.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Leakage Reduction',
                            'title_es': 'Calcula la Reducción de Filtraciones',
                            'intro_en': 'This example uses the cubic parallel-plate flow model to determine '
                                        'how much leakage is stopped after healing.',
                            'intro_es': 'Este ejemplo usa el modelo de flujo cúbico de placas paralelas para '
                                        'determinar cuánta filtración se detiene tras la reparación.',
                            'step1_label_en': 'Step 1 · Full Example (94% Closure)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (94% de Cierre)',
                            'step1_body_en': 'Initial width w₀ = 0.30 mm. Remaining width w_rem = 0.018 mm. '
                                             'The flow ratio is (w_rem / w₀)³ = (0.018 / 0.30)³ = 0.06³ = '
                                             '0.000216. The reduction is 1 − 0.000216 = 99.9784%, rounded to '
                                             '99.98%.',
                            'step1_body_es': 'Ancho inicial w₀ = 0.30 mm. Ancho remanente w_rem = 0.018 mm. '
                                             'La relación de flujo es (w_rem / w₀)³ = (0.018 / 0.30)³ = '
                                             '0.06³ = 0.000216. La reducción es 1 − 0.000216 = 99.9784%, '
                                             'redondeado a 99.98%.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (90% Closure)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (90% de Cierre)',
                            'step2_body_en': 'Initial width w₀ = 0.30 mm. If closure is 90%, the remaining '
                                             'width w_rem is 0.03 mm. The flow ratio is (0.03 / 0.30)³ = '
                                             '(0.1)³ = 0.001. This means only 0.1% of the original flow '
                                             'remains.',
                            'step2_body_es': 'Ancho inicial w₀ = 0.30 mm. Si el cierre es del 90%, el ancho '
                                             'remanente w_rem es 0.03 mm. La relación de flujo es (0.03 / '
                                             '0.30)³ = (0.1)³ = 0.001. Esto significa que solo queda el 0.1% '
                                             'del flujo original.',
                            'step3_label_en': 'Step 3 · Your Turn (50% Closure)',
                            'step3_label_es': 'Paso 3 · Tu Turno (50% de Cierre)',
                            'step3_question_en': 'If a crack of 0.30 mm is only 50% closed (w_rem = 0.15 '
                                                 'mm), what is the remaining flow ratio compared to the '
                                                 'original?',
                            'step3_question_es': 'Si una grieta de 0.30 mm solo se cierra en un 50% (w_rem = '
                                                 '0.15 mm), ¿cuál es la relación de flujo remanente '
                                                 'comparada con la original?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0.50 (50%)',
                                               'label_es': '0.50 (50%)',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '0.25 (25%)',
                                               'label_es': '0.25 (25%)',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '0.125 (12.5%)',
                                               'label_es': '0.125 (12.5%)',
                                               'correct': True}],
                            'step3_explain_en': 'The ratio is (0.15 / 0.30)³ = (0.5)³ = 0.125. This '
                                                'demonstrates that even a partial closure significantly '
                                                'reduces flow due to the cubic relationship.',
                            'step3_explain_es': 'La relación es (0.15 / 0.30)³ = (0.5)³ = 0.125. Esto '
                                                'demuestra que incluso un cierre parcial reduce '
                                                'significativamente el flujo debido a la relación cúbica.'},
         'micro_checks': [{'id': 'e09-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if the initial flexural crack aperture (w₀) is 0.60 '
                                          'mm?',
                           'question_es': '¿Qué pasa si la apertura inicial de la grieta flexural (w₀) es de '
                                          '0.60 mm?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The healing process becomes faster',
                                        'label_es': 'El proceso de reparación se vuelve más rápido',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': "It exceeds the model's design target for sealing (w₀ ≤ "
                                                    '0.45 mm)',
                                        'label_es': 'Excede el objetivo de diseño del modelo para el sellado '
                                                    '(w₀ ≤ 0.45 mm)',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The Coda-Wave Interferometry becomes 100% accurate',
                                        'label_es': 'La Interferometría de Ondas Coda se vuelve 100% precisa',
                                        'correct': False}],
                           'explain_en': 'The model specifies a design target where healing is effective for '
                                         'crack widths w₀ ≤ 0.45 mm.',
                           'explain_es': 'El modelo especifica un objetivo de diseño donde la reparación es '
                                         'efectiva para anchos de grieta w₀ ≤ 0.45 mm.'},
                          {'id': 'e09-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Why is the 99.98% flow reduction described as an upper-bound '
                                          'idealization rather than a guaranteed measurement?',
                           'question_es': '¿Por qué la reducción de flujo del 99.98% se describe como una '
                                          'idealización de límite superior en lugar de una medición '
                                          'garantizada?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Because real healed cracks are rough and only partly '
                                                    'filled',
                                        'label_es': 'Porque las grietas reparadas en la realidad son rugosas '
                                                    'y solo están llenas parcialmente',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Because Bacillus pseudofirmus cannot survive in '
                                                    'concrete',
                                        'label_es': 'Porque la Bacillus pseudofirmus no puede sobrevivir en '
                                                    'el concreto',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Because the Lucas-Washburn law only applies to vacuum '
                                                    'conditions',
                                        'label_es': 'Porque la ley de Lucas-Washburn solo aplica en '
                                                    'condiciones de vacío',
                                        'correct': False}],
                           'explain_en': 'The cubic law assumes smooth parallel plates; however, real-world '
                                         'calcite precipitation creates rough, irregular fills that differ '
                                         'from the ideal model.',
                           'explain_es': 'La ley cúbica asume placas paralelas lisas; sin embargo, la '
                                         'precipitación de calcita en el mundo real crea rellenos '
                                         'irregulares y rugosos que difieren del modelo ideal.'}]},
 'e10': {'slug': 'e10',
         'folio_id': 'E.10',
         'poe': {'kicker_en': 'Predict Before You Play · Buildability',
                 'kicker_es': 'Predice Antes de Jugar · Construibilidad',
                 'question_en': 'If you increase the robotic build rate (v_build) while keeping the '
                                'thixotropic structuration rate (A_thix) constant, what happens to the '
                                'plastic collapse height (H)?',
                 'question_es': 'Si aumentas la velocidad de construcción (v_build) pero mantienes igual la '
                                'tasa de estructuración tixotrópica (A_thix), ¿qué pasa con la altura de '
                                'colapso plástico (H)?',
                 'choices': [{'id': 'a',
                              'label_en': 'The collapse height increases',
                              'label_es': 'La altura de colapso aumenta',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The collapse height decreases',
                              'label_es': 'La altura de colapso disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The collapse height remains unchanged',
                              'label_es': 'La altura de colapso no cambia',
                              'correct': False}],
                 'explain_en': 'A higher v_build increases the gravity shear rate (ρgv/√3). When this rate '
                               'exceeds the structuration rate (A_thix), the base yields faster, reducing '
                               'the maximum height H.',
                 'explain_es': 'Una v_build más alta aumenta la tasa de corte por gravedad (ρgv/√3). Cuando '
                               'esta tasa supera la tasa de estructuración (A_thix), la base cede más rápido '
                               'y reduce la altura máxima H.',
                 'try_cta_en': 'Test this by cranking up the build rate in the playground below.',
                 'try_cta_es': 'Prueba esto subiendo la velocidad de construcción en el simulador de abajo.'},
         'glossary': [{'id': 'thixotropic-structuration-rate',
                       'symbol': 'A_thix',
                       'term_en': 'Thixotropic Structuration Rate',
                       'term_es': 'Tasa de Estructuración Tixotrópica',
                       'plain_en': 'The speed at which the concrete regains its internal strength and '
                                   'stiffness while resting after being pumped.',
                       'plain_es': 'La velocidad con la que el concreto recupera su fuerza y rigidez interna '
                                   'mientras descansa después de ser bombeado.'},
                      {'id': 'initial-static-yield-stress',
                       'symbol': 'τ_{0,0}',
                       'term_en': 'Initial Static Yield Stress',
                       'term_es': 'Esfuerzo de Fluencia Estático Inicial',
                       'plain_en': 'The baseline strength of the material the very instant it leaves the '
                                   'nozzle and hits the build plate.',
                       'plain_es': 'La fuerza base del material en el instante exacto en que sale de la '
                                   'boquilla y toca la base de construcción.'},
                      {'id': 'plastic-collapse',
                       'symbol': 'H_plast',
                       'term_en': 'Plastic Collapse',
                       'term_es': 'Colapso Plástico',
                       'plain_en': 'A failure where the bottom of the wall squashes outward because the '
                                   'weight of the layers above exceeds the material strength.',
                       'plain_es': 'Una falla donde la base de la pared se aplasta hacia afuera porque el '
                                   'peso de las capas superiores supera la resistencia del material.'},
                      {'id': 'elastic-buckling',
                       'symbol': 'Suiker 2018',
                       'term_en': 'Elastic Buckling',
                       'term_es': 'Pandeo Elástico',
                       'plain_en': 'A structural failure where a tall, thin wall suddenly bends or snaps due '
                                   'to its own slenderness, regardless of material strength.',
                       'plain_es': 'Una falla estructural donde una pared alta y delgada se dobla o se rompe '
                                   'repentinamente debido a su propia esbeltez, sin importar la resistencia '
                                   'del material.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Plastic Collapse Height',
                            'title_es': 'Calcula la Altura de Colapso Plástico',
                            'intro_en': 'This example uses the linear thixotropic model to determine if a '
                                        'wall will slump under its own weight.',
                            'intro_es': 'Este ejemplo usa el modelo tixotrópico lineal para determinar si '
                                        'una pared se colapsará bajo su propio peso.',
                            'step1_label_en': 'Step 1 · Full Example (Benchmark Case)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Caso de Referencia)',
                            'step1_body_en': 'Given ρ = 2,200 kg/m³, g = 9.81 m/s², τ_{0,0} = 420 Pa, A_thix '
                                             '= 0.85 Pa/s, and v_build = 1.6 m/hr. The gravity shear rate is '
                                             '≈ 5.5 Pa/s. Since A_thix (0.85) < 5.5, the base yields. '
                                             'H_plast = (1.6/3600 * 420) / (5.5 - 0.85) ≈ 0.04 m.',
                            'step1_body_es': 'Dados ρ = 2,200 kg/m³, g = 9.81 m/s², τ_{0,0} = 420 Pa, A_thix '
                                             '= 0.85 Pa/s y v_build = 1.6 m/hr. La tasa de corte por '
                                             'gravedad es ≈ 5.5 Pa/s. Como A_thix (0.85) < 5.5, la base '
                                             'cede. H_plast = (1.6/3600 * 420) / (5.5 - 0.85) ≈ 0.04 m.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (High Structuration)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Alta Estructuración)',
                            'step2_body_en': 'Now imagine A_thix is increased to 6.0 Pa/s while keeping '
                                             'other values the same. Compare A_thix (6.0) to the gravity '
                                             'shear rate (5.5). Since A_thix > 5.5, the material stiffens '
                                             'faster than the weight adds stress, meaning the base will not '
                                             'yield plastically.',
                            'step2_body_es': 'Ahora imagina que A_thix aumenta a 6.0 Pa/s manteniendo los '
                                             'demás valores igual. Compara A_thix (6.0) con la tasa de corte '
                                             'por gravedad (5.5). Como A_thix > 5.5, el material se endurece '
                                             'más rápido de lo que el peso añade estrés, por lo que la base '
                                             'no cederá plásticamente.',
                            'step3_label_en': 'Step 3 · Your Turn (Stability Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Chequeo de Estabilidad)',
                            'step3_question_en': 'If you increase A_thix to 10 Pa/s and keep v_build at 1.6 '
                                                 'm/hr, what is the status of the buildability regarding '
                                                 'plastic collapse?',
                            'step3_question_es': 'Si aumentas A_thix a 10 Pa/s y mantienes v_build en 1.6 '
                                                 'm/hr, ¿cuál es el estado de la construibilidad respecto al '
                                                 'colapso plástico?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It is buildable (no plastic collapse)',
                                               'label_es': 'Es construible (no hay colapso plástico)',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It still collapses at 0.04 m',
                                               'label_es': 'Sigue colapsando a los 0.04 m',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It collapses instantly',
                                               'label_es': 'Colapsa instantáneamente',
                                               'correct': False}],
                            'step3_explain_en': 'Because A_thix (10 Pa/s) is significantly greater than the '
                                                'gravity shear rate (5.5 Pa/s), the material gains strength '
                                                'faster than the load increases.',
                            'step3_explain_es': 'Debido a que A_thix (10 Pa/s) es significativamente mayor '
                                                'que la tasa de corte por gravedad (5.5 Pa/s), el material '
                                                'gana resistencia más rápido de lo que aumenta la carga.'},
         'micro_checks': [{'id': 'e10-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the buildability if the initial static yield '
                                          'stress (τ_{0,0}) is drastically reduced to 10 Pa?',
                           'question_es': '¿Qué pasa con la construibilidad si el esfuerzo de fluencia '
                                          'estático inicial (τ_{0,0}) se reduce drásticamente a 10 Pa?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The wall becomes more stable',
                                        'label_es': 'La pared se vuelve más estable',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The wall will buckle elastically',
                                        'label_es': 'La pared sufrirá pandeo elástico',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The plastic collapse height (H) will decrease',
                                        'label_es': 'La altura de colapso plástico (H) disminuirá',
                                        'correct': True}],
                           'explain_en': 'A lower τ_{0,0} means the material starts with less strength, '
                                         'making it easier for the gravity shear to exceed the yield point '
                                         'almost immediately.',
                           'explain_es': 'Un τ_{0,0} más bajo significa que el material comienza con menos '
                                         'resistencia, facilitando que el corte por gravedad supere el punto '
                                         'de fluencia casi inmediatamente.'},
                          {'id': 'e10-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Does the provided model solver calculate the height limit imposed '
                                          "by Suiker's elastic buckling?",
                           'question_es': '¿El simulador del modelo proporcionado calcula el límite de '
                                          'altura impuesto por el pandeo elástico de Suiker?',
                           'choices': [{'id': 'a',
                                        'label_en': 'No, it only computes plastic collapse (H_plast)',
                                        'label_es': 'No, solo computa el colapso plástico (H_plast)',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Yes, it computes both buckling and collapse',
                                        'label_es': 'Sí, computa tanto el pandeo como el colapso',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Yes, but only for high build rates',
                                        'label_es': 'Sí, pero solo para velocidades de construcción altas',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that elastic buckling is not computed '
                                         'and the solver reports H_plast only.',
                           'explain_es': 'El folio indica explícitamente que el pandeo elástico no se '
                                         'computa y que el simulador solo reporta H_plast.'}]},
 'e11': {'slug': 'e11',
         'folio_id': 'E.11',
         'poe': {'kicker_en': 'Predict Before You Play · Material Efficiency',
                 'kicker_es': 'Predice Antes de Jugar · Eficiencia de Material',
                 'question_en': 'If you set the Target Material Volume Fraction (V/V₀) to 0.35, what happens '
                                'to the slab concrete volume and the compliance ratio?',
                 'question_es': 'Si ajustas la Fracción de Volumen de Material (V/V₀) a 0.35, ¿qué pasa con '
                                'el volumen de concreto de la losa y la relación de cumplimiento?',
                 'choices': [{'id': 'a',
                              'label_en': 'Volume increases by 35% and compliance decreases.',
                              'label_es': 'El volumen aumenta un 35% y el cumplimiento disminuye.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'Volume decreases by 65% and compliance increases to ≈ 2.9×.',
                              'label_es': 'El volumen disminuye un 65% y el cumplimiento aumenta a ≈ 2.9×.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'Volume decreases by 35% and compliance remains 1.0×.',
                              'label_es': 'El volumen disminuye un 35% y el cumplimiento se queda en 1.0×.',
                              'correct': False}],
                 'explain_en': 'A volume fraction of 0.35 means only 35% of the original volume is kept, '
                               'resulting in a 65% reduction. The compliance ratio scales as 1 / (V/V₀), so '
                               '1 / 0.35 ≈ 2.9×.',
                 'explain_es': 'Una fracción de volumen de 0.35 significa que solo se conserva el 35% del '
                               'volumen original, lo que resulta en una reducción del 65%. La relación de '
                               'cumplimiento escala como 1 / (V/V₀), por lo que 1 / 0.35 ≈ 2.9×.',
                 'try_cta_en': 'Test this volume-to-compliance trade-off in the playground below.',
                 'try_cta_es': 'Prueba este intercambio entre volumen y cumplimiento en el simulador de '
                               'abajo.'},
         'glossary': [{'id': 'simp-penalization',
                       'symbol': 'p = 3.0',
                       'term_en': 'SIMP Penalization',
                       'term_es': 'Penalización SIMP',
                       'plain_en': 'A mathematical trick that forces the computer to choose either solid '
                                   "material or empty space, avoiding unrealistic 'gray' areas.",
                       'plain_es': 'Un truco matemático que obliga a la computadora a elegir entre material '
                                   'sólido o espacio vacío, evitando zonas grises poco realistas.'},
                      {'id': 'compliance-ratio',
                       'symbol': 'c / c₀',
                       'term_en': 'Compliance Ratio',
                       'term_es': 'Relación de Cumplimiento',
                       'plain_en': 'A measure of how much a structure bends or deforms under load compared '
                                   'to a solid block.',
                       'plain_es': 'Una medida de cuánto se dobla o deforma una estructura bajo carga en '
                                   'comparación con un bloque sólido.'},
                      {'id': 'apparent-mass',
                       'symbol': 'b',
                       'term_en': 'Apparent Mass',
                       'term_es': 'Masa Aparente',
                       'plain_en': 'The effective inertia provided by an inerter, which can be hundreds of '
                                   'times larger than the actual physical mass of the device.',
                       'plain_es': 'La inercia efectiva que proporciona un inerter, la cual puede ser '
                                   'cientos de veces mayor que la masa física real del dispositivo.'},
                      {'id': 'volume-fraction',
                       'symbol': 'V / V₀',
                       'term_en': 'Volume Fraction',
                       'term_es': 'Fracción de Volumen',
                       'plain_en': 'The ratio of the final optimized material volume compared to the '
                                   'original solid design space.',
                       'plain_es': 'La proporción del volumen de material optimizado final comparado con el '
                                   'espacio de diseño sólido original.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Material Savings',
                            'title_es': 'Calcula el Ahorro de Material',
                            'intro_en': 'This example uses the linear relation between volume fraction '
                                        '(V/V₀) and concrete reduction.',
                            'intro_es': 'Este ejemplo usa la relación lineal entre la fracción de volumen '
                                        '(V/V₀) y la reducción de concreto.',
                            'step1_label_en': 'Step 1 · Full Example (V/V₀ = 0.35)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (V/V₀ = 0.35)',
                            'step1_body_en': 'Reduction = 1 − (V/V₀) = 1 − 0.35 = 0.65. This equals a 65% '
                                             'reduction in slab-zone volume.',
                            'step1_body_es': 'Reducción = 1 − (V/V₀) = 1 − 0.35 = 0.65. Esto equivale a una '
                                             'reducción del 65% en el volumen de la zona de la losa.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (V/V₀ = 0.20)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (V/V₀ = 0.20)',
                            'step2_body_en': 'Reduction = 1 − 0.20 = 0.80. The volume is reduced by 80%, '
                                             'though compliance will increase significantly.',
                            'step2_body_es': 'Reducción = 1 − 0.20 = 0.80. El volumen se reduce en un 80%, '
                                             'aunque el cumplimiento aumentará significativamente.',
                            'step3_label_en': 'Step 3 · Your Turn (V/V₀ = 0.50)',
                            'step3_label_es': 'Paso 3 · Tu Turno (V/V₀ = 0.50)',
                            'step3_question_en': 'If you increase the target volume fraction to 0.50, what '
                                                 'is the resulting slab concrete volume reduction?',
                            'step3_question_es': 'Si aumentas la fracción de volumen objetivo a 0.50, ¿cuál '
                                                 'es la reducción resultante del volumen de concreto de la '
                                                 'losa?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '50%',
                                               'label_es': '50%',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '35%',
                                               'label_es': '35%',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '65%',
                                               'label_es': '65%',
                                               'correct': False}],
                            'step3_explain_en': 'The reduction is 1 − 0.50 = 0.50, which is exactly 50%.',
                            'step3_explain_es': 'La reducción es 1 − 0.50 = 0.50, que es exactamente el '
                                                '50%.'},
         'micro_checks': [{'id': 'e11-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the apparent mass (b) if the flywheel design is '
                                          'changed from a thin-ring to a solid disk?',
                           'question_es': '¿Qué pasa con la masa aparente (b) si el diseño del volante '
                                          'cambia de un anillo delgado a un disco sólido?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It increases to 400× the flywheel mass.',
                                        'label_es': 'Aumenta a 400× la masa del volante.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It remains exactly 200× the flywheel mass.',
                                        'label_es': 'Se queda exactamente en 200× la masa del volante.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It drops from ≈ 200× to ≈ 100× the flywheel mass.',
                                        'label_es': 'Cae de ≈ 200× a ≈ 100× la masa del volante.',
                                        'correct': True}],
                           'explain_en': 'The thin-ring configuration (r = 45 mm, P = 20 mm) provides b ≈ '
                                         '200× m_fly, while a solid disk provides only ≈ 100×.',
                           'explain_es': 'La configuración de anillo delgado (r = 45 mm, P = 20 mm) '
                                         'proporciona b ≈ 200× m_fly, mientras que un disco sólido solo '
                                         'proporciona ≈ 100×.'},
                          {'id': 'e11-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Can the numerical values in this folio (like V/V₀ = 0.35 or b ≈ '
                                          '200×) be used directly for a real skyscraper design?',
                           'question_es': '¿Se pueden usar los valores numéricos de este folio (como V/V₀ = '
                                          '0.35 o b ≈ 200×) directamente para el diseño de un rascacielos '
                                          'real?',
                           'choices': [{'id': 'a',
                                        'label_en': 'No, this is an explanatory model, not a structural '
                                                    'design method.',
                                        'label_es': 'No, este es un modelo explicativo, no un método de '
                                                    'diseño estructural.',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Yes, provided the concrete is high-strength.',
                                        'label_es': 'Sí, siempre y cuando el concreto sea de alta '
                                                    'resistencia.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Yes, because it follows the Bendsøe–Sigmund method.',
                                        'label_es': 'Sí, porque sigue el método de Bendsøe–Sigmund.',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that these values are for an '
                                         'explanatory model and must not be used on real structures.',
                           'explain_es': 'El folio establece explícitamente que estos valores son para un '
                                         'modelo explicativo y no deben usarse en estructuras reales.'}]},
 'e12': {'slug': 'e12',
         'folio_id': 'E.12',
         'poe': {'kicker_en': 'Predict Before You Play · Frequency Stability',
                 'kicker_es': 'Predice Antes de Jugar · Estabilidad de Frecuencia',
                 'question_en': 'If you decrease the Virtual Synchronous Inertia Constant (H_virt) to 3.0 s, '
                                'what happens to the initial RoCoF?',
                 'question_es': 'Si bajas la Constante de Inercia Sincrónica Virtual (H_virt) a 3.0 s, ¿qué '
                                'pasa con el RoCoF inicial?',
                 'choices': [{'id': 'a',
                              'label_en': 'It decreases, staying below 0.42 Hz/s',
                              'label_es': 'Disminuye, manteniéndose por debajo de 0.42 Hz/s',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It increases and exceeds the 0.50 Hz/s model limit',
                              'label_es': 'Aumenta y supera el límite del modelo de 0.50 Hz/s',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant at 0.42 Hz/s',
                              'label_es': 'Se mantiene constante en 0.42 Hz/s',
                              'correct': False}],
                 'explain_en': 'The initial RoCoF is calculated as 2.016 / H_virt. At 3.0 s, the value is '
                               '0.672 Hz/s, which exceeds the 0.50 Hz/s limit.',
                 'explain_es': 'El RoCoF inicial se calcula como 2.016 / H_virt. Con 3.0 s, el valor es '
                               '0.672 Hz/s, lo que supera el límite de 0.50 Hz/s.',
                 'try_cta_en': 'Adjust the H_virt slider in the playground to see the RoCoF change in real '
                               'time.',
                 'try_cta_es': 'Mueve el deslizador de H_virt en el simulador para ver cómo cambia el RoCoF '
                               'en tiempo real.'},
         'glossary': [{'id': 'virtual-inertia',
                       'symbol': 'H_virt',
                       'term_en': 'Virtual Synchronous Inertia Constant',
                       'term_es': 'Constante de Inercia Sincrónica Virtual',
                       'plain_en': 'A software-simulated weight that mimics the physical momentum of heavy '
                                   'spinning turbines to prevent sudden frequency drops.',
                       'plain_es': 'Un peso simulado por software que imita el impulso físico de las '
                                   'turbinas pesadas para evitar caídas bruscas de frecuencia.'},
                      {'id': 'rocof',
                       'symbol': 'RoCoF',
                       'term_en': 'Rate of Change of Frequency',
                       'term_es': 'Tasa de Cambio de Frecuencia',
                       'plain_en': 'A measure of how fast the grid frequency is falling or rising, '
                                   'indicating the severity of a power imbalance.',
                       'plain_es': 'Una medida de qué tan rápido cae o sube la frecuencia de la red, lo que '
                                   'indica la gravedad de un desbalance de potencia.'},
                      {'id': 'cbf',
                       'symbol': 'CBF',
                       'term_en': 'Control Barrier Function',
                       'term_es': 'Función de Barrera de Control',
                       'plain_en': 'A mathematical safety filter that prevents a system from entering a '
                                   'dangerous state, like a virtual guardrail for frequency.',
                       'plain_es': 'Un filtro de seguridad matemático que evita que el sistema entre en un '
                                   'estado peligroso, como un guardrail virtual para la frecuencia.'},
                      {'id': 'rv32i',
                       'symbol': 'RV32I',
                       'term_en': 'RISC-V Base Integer Instruction Set',
                       'term_es': 'Conjunto de Instrucciones Enteras Base de RISC-V',
                       'plain_en': 'The simplest set of core commands a RISC-V processor can execute, used '
                                   'here as the basis for formal verification proofs.',
                       'plain_es': 'El conjunto más simple de comandos básicos que puede ejecutar un '
                                   'procesador RISC-V, usado aquí como base para las pruebas de verificación '
                                   'formal.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Initial RoCoF',
                            'title_es': 'Calcula el RoCoF Inicial',
                            'intro_en': 'The relationship is defined by RoCoF_0 = 2.016 / H_virt, based on a '
                                        '1.2 GW imbalance on a 17.86 GW base.',
                            'intro_es': 'La relación se define como RoCoF_0 = 2.016 / H_virt, basada en un '
                                        'desbalance de 1.2 GW sobre una base de 17.86 GW.',
                            'step1_label_en': 'Step 1 · Full Example (H_virt = 4.8 s)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (H_virt = 4.8 s)',
                            'step1_body_en': 'RoCoF_0 = 2.016 / 4.8 = 0.42 Hz/s. This is below the 0.50 Hz/s '
                                             'limit, so the system is stable.',
                            'step1_body_es': 'RoCoF_0 = 2.016 / 4.8 = 0.42 Hz/s. Esto está por debajo del '
                                             'límite de 0.50 Hz/s, por lo que el sistema es estable.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (H_virt = 5.0 s)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (H_virt = 5.0 s)',
                            'step2_body_en': 'RoCoF_0 = 2.016 / 5.0 = 0.4032 Hz/s. Since 0.4032 < 0.50, the '
                                             'stability limit is still respected.',
                            'step2_body_es': 'RoCoF_0 = 2.016 / 5.0 = 0.4032 Hz/s. Como 0.4032 < 0.50, se '
                                             'sigue respetando el límite de estabilidad.',
                            'step3_label_en': 'Step 3 · Your Turn (H_virt = 2.0 s)',
                            'step3_label_es': 'Paso 3 · Tu Turno (H_virt = 2.0 s)',
                            'step3_question_en': 'If you set H_virt to 2.0 s, does the initial RoCoF stay '
                                                 'within the 0.50 Hz/s limit?',
                            'step3_question_es': 'Si ajustas H_virt a 2.0 s, ¿el RoCoF inicial se mantiene '
                                                 'dentro del límite de 0.50 Hz/s?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'No, it increases to 1.008 Hz/s',
                                               'label_es': 'No, aumenta a 1.008 Hz/s',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'Yes, it stays at 0.42 Hz/s',
                                               'label_es': 'Sí, se queda en 0.42 Hz/s',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'No, it decreases to 0.20 Hz/s',
                                               'label_es': 'No, disminuye a 0.20 Hz/s',
                                               'correct': False}],
                            'step3_explain_en': 'Dividing 2.016 by 2.0 results in 1.008 Hz/s, which is more '
                                                'than double the allowed limit of 0.50 Hz/s.',
                            'step3_explain_es': 'Dividir 2.016 entre 2.0 da como resultado 1.008 Hz/s, lo '
                                                'cual es más del doble del límite permitido de 0.50 Hz/s.'},
         'micro_checks': [{'id': 'e12-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if the CBF filter is disabled and the grid frequency '
                                          'drops to 59.1 Hz?',
                           'question_es': '¿Qué pasa si desactivas el filtro CBF y la frecuencia de la red '
                                          'cae a 59.1 Hz?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The system automatically increases H_virt',
                                        'label_es': 'El sistema aumenta automáticamente el H_virt',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The frequency nadir improves to 60 Hz',
                                        'label_es': 'El nadir de frecuencia mejora a 60 Hz',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The system hits the trip threshold',
                                        'label_es': 'El sistema alcanza el umbral de disparo (trip)',
                                        'correct': True}],
                           'explain_en': 'The folio defines 59.1 Hz as the trip threshold; without the CBF '
                                         'to keep the state in h(x) ≥ 0, the system trips.',
                           'explain_es': 'El folio define los 59.1 Hz como el umbral de disparo; sin el CBF '
                                         'para mantener el estado en h(x) ≥ 0, el sistema se dispara.'},
                          {'id': 'e12-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Regarding the silicon layer, which of these is a fact according '
                                          'to the folio?',
                           'question_es': 'Sobre la capa de silicio, ¿cuál de estas es una realidad según el '
                                          'folio?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The grid relay is a commercially verified product',
                                        'label_es': 'El relé de la red es un producto comercialmente '
                                                    'verificado',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The verified relay processor is an unbuilt assumption',
                                        'label_es': 'El procesador de relé verificado es una suposición no '
                                                    'construida',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'Coq proofs have been applied to the full power grid',
                                        'label_es': 'Las pruebas de Coq se han aplicado a toda la red '
                                                    'eléctrica',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that the verified protection-relay '
                                         'processor is assumed, not shown, and that Coq proofs cover '
                                         'base-integer RV32I systems.',
                           'explain_es': 'El folio indica explícitamente que el procesador de relé de '
                                         'protección verificado es una suposición, no una realidad, y que '
                                         'las pruebas de Coq cubren sistemas RV32I básicos.'}]},
 'e13': {'slug': 'e13',
         'folio_id': 'E.13',
         'poe': {'kicker_en': 'Predict Before You Play · Fluid Compressibility',
                 'kicker_es': 'Predice Antes de Jugar · Compresibilidad de Fluidos',
                 'question_en': 'If you replace the brine in the reservoir with supercritical CO2, how does '
                                'the Skempton coefficient B change?',
                 'question_es': 'Si cambias la salmuera del reservorio por CO2 supercrítico, ¿cómo cambia el '
                                'coeficiente de Skempton B?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases because CO2 is more compressible',
                              'label_es': 'Aumenta porque el CO2 es más compresible',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases because CO2 has a lower bulk modulus',
                              'label_es': 'Disminuye porque el CO2 tiene un módulo volumétrico más bajo',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant as it only depends on the rock matrix',
                              'label_es': 'Se mantiene constante ya que solo depende de la matriz de la roca',
                              'correct': False}],
                 'explain_en': 'The Skempton coefficient B depends on the fluid bulk modulus Kf. In the '
                               'model, replacing brine (Kf = 2.2 GPa) with CO2 (Kf = 0.20 GPa) drops B from '
                               '0.394 to 0.053.',
                 'explain_es': 'El coeficiente de Skempton B depende del módulo volumétrico del fluido Kf. '
                               'En el modelo, cambiar salmuera (Kf = 2.2 GPa) por CO2 (Kf = 0.20 GPa) reduce '
                               'B de 0.394 a 0.053.',
                 'try_cta_en': 'Adjust the fluid type in the playground to see how the pore-pressure '
                               'response shifts.',
                 'try_cta_es': 'Cambia el tipo de fluido en el simulador para ver cómo se desplaza la '
                               'respuesta de la presión de poro.'},
         'glossary': [{'id': 'biot-alpha',
                       'symbol': 'α',
                       'term_en': 'Biot Coefficient',
                       'term_es': 'Coeficiente de Biot',
                       'plain_en': 'A value that describes how much of the total stress is carried by the '
                                   'fluid versus the solid rock skeleton.',
                       'plain_es': 'Un valor que describe qué tanta parte del esfuerzo total la soporta el '
                                   'fluido frente al esqueleto sólido de la roca.'},
                      {'id': 'skempton-b',
                       'symbol': 'B',
                       'term_en': 'Skempton Coefficient',
                       'term_es': 'Coeficiente de Skempton',
                       'plain_en': 'A measure of how much the pore pressure increases when the rock is '
                                   'squeezed under undrained conditions.',
                       'plain_es': 'Una medida de cuánto aumenta la presión de poro cuando aprietas la roca '
                                   'en condiciones no drenadas.'},
                      {'id': 'slip-tendency',
                       'symbol': "τ/σ'_n",
                       'term_en': 'Slip Tendency',
                       'term_es': 'Tendencia al Deslizamiento',
                       'plain_en': 'The ratio of shear stress to effective normal stress; if this exceeds '
                                   'the friction coefficient, the fault slips.',
                       'plain_es': 'La relación entre el esfuerzo cortante y el esfuerzo normal efectivo; si '
                                   'esto supera el coeficiente de fricción, la falla se desliza.'},
                      {'id': 'stress-ratio',
                       'symbol': 'k_0',
                       'term_en': 'Horizontal-to-Vertical Stress Ratio',
                       'term_es': 'Relación de Esfuerzo Horizontal-Vertical',
                       'plain_en': 'The ratio between the horizontal stress and the vertical stress in the '
                                   'subsurface.',
                       'plain_es': 'La relación entre el esfuerzo horizontal y el esfuerzo vertical en el '
                                   'subsuelo.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Stability Margin',
                            'title_es': 'Calcula el Margen de Estabilidad',
                            'intro_en': 'This example uses the Biot-Willis relation and Mohr-Coulomb slip '
                                        'criteria for a cohesionless fault.',
                            'intro_es': 'Este ejemplo usa la relación de Biot-Willis y los criterios de '
                                        'deslizamiento de Mohr-Coulomb para una falla sin cohesión.',
                            'step1_label_en': 'Step 1 · Full Example (Biot α)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (α de Biot)',
                            'step1_body_en': 'Given drained bulk modulus Kd = 12.0 GPa and solid grain '
                                             'modulus Ks = 36.0 GPa, the Biot coefficient is α = 1 − (12.0 / '
                                             '36.0) = 1 − 0.333 = 0.667.',
                            'step1_body_es': 'Dados el módulo volumétrico drenado Kd = 12.0 GPa y el módulo '
                                             'del grano sólido Ks = 36.0 GPa, el coeficiente de Biot es α = '
                                             '1 − (12.0 / 36.0) = 1 − 0.333 = 0.667.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Slip Tendency)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Tendencia al Deslizamiento)',
                            'step2_body_en': 'With k_0 = 0.72 and Δp_inj = 4.5 MPa, the model calculates a '
                                             "slip tendency τ/σ'_n = 0.404. Since the friction coefficient "
                                             'μ_f = 0.60, the fault is stable because 0.404 < 0.60.',
                            'step2_body_es': 'Con k_0 = 0.72 y Δp_inj = 4.5 MPa, el modelo calcula una '
                                             "tendencia al deslizamiento τ/σ'_n = 0.404. Como el coeficiente "
                                             'de fricción μ_f = 0.60, la falla es estable porque 0.404 < '
                                             '0.60.',
                            'step3_label_en': 'Step 3 · Your Turn (Basement Risk)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Riesgo en el Basamento)',
                            'step3_question_en': 'If you move the injection to a critically stressed '
                                                 'crystalline basement where k_0 drops to 0.60, what happens '
                                                 'to the slip tendency at the same Δp_inj = 4.5 MPa?',
                            'step3_question_es': 'Si mueves la inyección a un basamento cristalino '
                                                 'críticamente estresado donde k_0 baja a 0.60, ¿qué pasa '
                                                 'con la tendencia al deslizamiento con la misma Δp_inj = '
                                                 '4.5 MPa?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It increases to 0.825, exceeding the 0.60 '
                                                           'threshold',
                                               'label_es': 'Aumenta a 0.825, superando el umbral de 0.60',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It decreases because the basement is stiffer',
                                               'label_es': 'Disminuye porque el basamento es más rígido',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It stays at 0.404 because Δp_inj is unchanged',
                                               'label_es': 'Se queda en 0.404 porque Δp_inj no cambió',
                                               'correct': False}],
                            'step3_explain_en': 'A lower k_0 reduces the normal stress σ_n on the fault, '
                                                "which increases the slip tendency τ/σ'_n to 0.825, "
                                                'triggering failure.',
                            'step3_explain_es': 'Un k_0 más bajo reduce el esfuerzo normal σ_n en la falla, '
                                                "lo que aumenta la tendencia al deslizamiento τ/σ'_n a "
                                                '0.825, provocando la falla.'},
         'micro_checks': [{'id': 'e13-c1',
                           'kicker_en': 'What Breaks If…? · Pressure Limits',
                           'kicker_es': '¿Qué Se Rompe Si…? · Límites de Presión',
                           'question_en': 'What occurs if the injection overpressure Δp_inj exceeds the '
                                          'critical pressure Δp_crit = 9.40 MPa in the sedimentary model?',
                           'question_es': '¿Qué pasa si la sobrepresión de inyección Δp_inj supera la '
                                          'presión crítica Δp_crit = 9.40 MPa en el modelo sedimentario?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The Biot coefficient α increases to 1.0',
                                        'label_es': 'El coeficiente de Biot α aumenta a 1.0',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Skempton B coefficient drops to zero',
                                        'label_es': 'El coeficiente de Skempton B cae a cero',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': "The slip tendency τ/σ'_n exceeds μ_f, causing fault "
                                                    'slip',
                                        'label_es': "La tendencia al deslizamiento τ/σ'_n supera μ_f, "
                                                    'causando el deslizamiento de la falla',
                                        'correct': True}],
                           'explain_en': 'Δp_crit is the specific pressure threshold where the effective '
                                         'normal stress is reduced enough that the shear stress overcomes '
                                         'friction.',
                           'explain_es': 'Δp_crit es el umbral de presión específico donde el esfuerzo '
                                         'normal efectivo se reduce lo suficiente para que el esfuerzo '
                                         'cortante venza la fricción.'},
                          {'id': 'e13-c2',
                           'kicker_en': 'What Breaks If…? · Material Limits',
                           'kicker_es': '¿Qué Se Rompe Si…? · Límites de Material',
                           'question_en': 'If the solid mineral grains were perfectly incompressible (Ks → '
                                          '∞), what would happen to the Biot coefficient α?',
                           'question_es': 'Si los granos minerales sólidos fueran perfectamente '
                                          'incompresibles (Ks → ∞), ¿qué pasaría con el coeficiente de Biot '
                                          'α?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It would approach 1.0',
                                        'label_es': 'Se acercaría a 1.0',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'It would drop to 0.0',
                                        'label_es': 'Caería a 0.0',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It would become equal to the Skempton B coefficient',
                                        'label_es': 'Se volvería igual al coeficiente de Skempton B',
                                        'correct': False}],
                           'explain_en': 'As Ks becomes infinitely large, the term Kd/Ks approaches 0, '
                                         'leaving α = 1 − 0 = 1, which is the Terzaghi limit.',
                           'explain_es': 'Cuando Ks se vuelve infinitamente grande, el término Kd/Ks se '
                                         'acerca a 0, dejando α = 1 − 0 = 1, que es el límite de '
                                         'Terzaghi.'}]},
 'e14': {'slug': 'e14',
         'folio_id': 'E.14',
         'poe': {'kicker_en': 'Predict Before You Play · Slope Stability',
                 'kicker_es': 'Predice Antes de Jugar · Estabilidad de Taludes',
                 'question_en': 'If a silty loam slope with a Factor of Safety (FS) of 1.557 at ψ = 24.0 kPa '
                                'is hit by rain that reduces suction to ψ = 2.0 kPa, what happens to the '
                                'slope?',
                 'question_es': 'Si un talud de limo arcilloso con un Factor de Seguridad (FS) de 1.557 a ψ '
                                '= 24.0 kPa recibe lluvia que reduce la succión a ψ = 2.0 kPa, ¿qué pasa con '
                                'el talud?',
                 'choices': [{'id': 'a',
                              'label_en': 'It becomes more stable as water adds weight',
                              'label_es': 'Se vuelve más estable porque el agua añade peso',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It collapses because FS drops to 0.962',
                              'label_es': 'Colapsa porque el FS cae a 0.962',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains stable since it is still unsaturated',
                              'label_es': 'Se mantiene estable ya que sigue sin estar saturado',
                              'correct': False}],
                 'explain_en': 'At ψ = 24.0 kPa, the suction stress σ^s = −21.69 kPa provides stability. '
                               'When rain reduces suction to ψ = 2.0 kPa, the FS drops from 1.557 to 0.962, '
                               'which is below the failure threshold of 1.0.',
                 'explain_es': 'A ψ = 24.0 kPa, el esfuerzo de succión σ^s = −21.69 kPa aporta estabilidad. '
                               'Cuando la lluvia reduce la succión a ψ = 2.0 kPa, el FS cae de 1.557 a '
                               '0.962, quedando por debajo del umbral de falla de 1.0.',
                 'try_cta_en': 'Pick Monsoon Rain (ψ = 2.0 kPa) below—or set 2.0 kPa in Deep Lab—to watch collapse.',
                 'try_cta_es': 'Elige Lluvia Monzónica (ψ = 2.0 kPa) abajo —o fija 2.0 kPa en Laboratorio Profundo— para ver el colapso.'},
         'glossary': [{'id': 'matric-suction',
                       'symbol': 'ψ',
                       'term_en': 'Matric Suction',
                       'term_es': 'Succión Matricial',
                       'plain_en': 'The difference between the pressure of the air in the soil and the '
                                   'pressure of the water in the pores.',
                       'plain_es': 'La diferencia entre la presión del aire en el suelo y la presión del '
                                   'agua en los poros.'},
                      {'id': 'effective-saturation',
                       'symbol': 'S_e',
                       'term_en': 'Effective Saturation',
                       'term_es': 'Saturación Efectiva',
                       'plain_en': "A measure of how much of the soil's pore space is actually filled with "
                                   'water.',
                       'plain_es': 'Una medida de qué tanto del espacio de los poros del suelo está '
                                   'realmente lleno de agua.'},
                      {'id': 'suction-stress',
                       'symbol': 'σ^s',
                       'term_en': 'Suction Stress',
                       'term_es': 'Esfuerzo de Succión',
                       'plain_en': 'The internal tension that acts like a capillary glue, pulling soil '
                                   'grains together to increase strength.',
                       'plain_es': 'La tensión interna que actúa como un pegamento capilar, jalando los '
                                   'granos del suelo para aumentar la resistencia.'},
                      {'id': 'factor-of-safety',
                       'symbol': 'FS',
                       'term_en': 'Factor of Safety',
                       'term_es': 'Factor de Seguridad',
                       'plain_en': 'A ratio comparing the strength of the slope to the forces trying to make '
                                   'it slide; below 1.0 means failure.',
                       'plain_es': 'Una relación que compara la resistencia del talud contra las fuerzas que '
                                   'intentan deslizarlo; si es menor a 1.0, hay falla.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Evaluate Slope Stability',
                            'title_es': 'Evalúa la Estabilidad del Talud',
                            'intro_en': 'Using the infinite-slope limit equilibrium relation for unsaturated '
                                        'silty loam.',
                            'intro_es': 'Usando la relación de equilibrio límite de talud infinito para limo '
                                        'arcilloso no saturado.',
                            'step1_label_en': 'Step 1 · Full Example (Dry-ish State)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Estado Seco)',
                            'step1_body_en': 'For ψ = 24.0 kPa, S_e = 0.904. The suction stress is σ^s = '
                                             '−S_e ψ = −0.904 × 24.0 = −21.69 kPa. Plugging this into the FS '
                                             "formula with β = 34.0°, γ = 19.0 kN/m³, c' = 2.0 kPa, and φ' = "
                                             '28.0° yields FS = 1.557.',
                            'step1_body_es': 'Para ψ = 24.0 kPa, S_e = 0.904. El esfuerzo de succión es σ^s '
                                             '= −S_e ψ = −0.904 × 24.0 = −21.69 kPa. Al meter esto en la '
                                             "fórmula de FS con β = 34.0°, γ = 19.0 kN/m³, c' = 2.0 kPa y φ' "
                                             '= 28.0°, obtenemos FS = 1.557.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Wetting Transition)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Transición de Humedecido)',
                            'step2_body_en': 'Rain reduces suction to ψ = 2.0 kPa. S_e changes, and the '
                                             'suction stress σ^s becomes much smaller in magnitude (closer '
                                             'to 0). This loss of capillary glue reduces the resisting '
                                             'force, causing the FS to drop to 0.962.',
                            'step2_body_es': 'La lluvia reduce la succión a ψ = 2.0 kPa. S_e cambia y el '
                                             'esfuerzo de succión σ^s se vuelve mucho menor en magnitud (más '
                                             'cerca de 0). Esta pérdida del pegamento capilar reduce la '
                                             'fuerza resistente, haciendo que el FS caiga a 0.962.',
                            'step3_label_en': 'Step 3 · Your Turn (Full Saturation)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Saturación Total)',
                            'step3_question_en': 'If the soil becomes fully saturated (ψ = 0 kPa), what is '
                                                 'the resulting suction stress σ^s?',
                            'step3_question_es': 'Si el suelo se satura totalmente (ψ = 0 kPa), ¿cuál es el '
                                                 'esfuerzo de succión σ^s resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0 kPa',
                                               'label_es': '0 kPa',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '−21.69 kPa',
                                               'label_es': '−21.69 kPa',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'Positive 2.0 kPa',
                                               'label_es': '2.0 kPa positivo',
                                               'correct': False}],
                            'step3_explain_en': 'Suction stress is defined as σ^s = −S_e ψ. When ψ = 0, the '
                                                'product is 0 regardless of the saturation value.',
                            'step3_explain_es': 'El esfuerzo de succión se define como σ^s = −S_e ψ. Cuando '
                                                'ψ = 0, el producto es 0 sin importar el valor de la '
                                                'saturación.'},
         'micro_checks': [{'id': 'e14-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': "What happens if you incorrectly apply Terzaghi's effective stress "
                                          '(setting Bishop χ = 1.0) to dry clean sand at ψ = 40.0 kPa?',
                           'question_es': '¿Qué pasa si aplicas incorrectamente el esfuerzo efectivo de '
                                          'Terzaghi (poniendo Bishop χ = 1.0) a arena limpia seca a ψ = 40.0 '
                                          'kPa?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The FS remains exactly the same',
                                        'label_es': 'El FS se queda exactamente igual',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The FS is falsely inflated from 0.936 to 2.320',
                                        'label_es': 'El FS se infla falsamente de 0.936 a 2.320',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The FS drops to 0.0',
                                        'label_es': 'El FS cae a 0.0',
                                        'correct': False}],
                           'explain_en': 'Using χ = 1.0 ignores the actual water retention of the sand, '
                                         'leading to a massive overestimation of stability in dry '
                                         'conditions.',
                           'explain_es': 'Usar χ = 1.0 ignora la retención de agua real de la arena, lo que '
                                         'lleva a una sobreestimación masiva de la estabilidad en '
                                         'condiciones secas.'},
                          {'id': 'e14-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In clean sand (n = 2.68), how does the magnitude of suction '
                                          'stress |σ^s| behave as suction ψ increases significantly beyond '
                                          '8.0 kPa?',
                           'question_es': 'En arena limpia (n = 2.68), ¿cómo se comporta la magnitud del '
                                          'esfuerzo de succión |σ^s| conforme la succión ψ aumenta '
                                          'significativamente más allá de 8.0 kPa?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It continues to increase linearly',
                                        'label_es': 'Sigue aumentando linealmente',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It stays constant at the peak value',
                                        'label_es': 'Se queda constante en el valor pico',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It declines toward zero',
                                        'label_es': 'Declina hacia cero',
                                        'correct': True}],
                           'explain_en': 'For coarse-grained soils with n > 2, suction stress is '
                                         'non-monotonic; it peaks at ψ_peak (7.964 kPa for clean sand) and '
                                         'then declines as the soil dries.',
                           'explain_es': 'Para suelos de grano grueso con n > 2, el esfuerzo de succión no '
                                         'es monotónico; alcanza un pico en ψ_peak (7.964 kPa para arena '
                                         'limpia) y luego declina conforme el suelo se seca.'}]},
 'e15': {'slug': 'e15',
         'folio_id': 'E.15',
         'poe': {'kicker_en': 'Predict Before You Play · Size Effect',
                 'kicker_es': 'Predice Antes de Jugar · Efecto de Tamaño',
                 'question_en': 'If you use the exact same concrete mix but increase the structural depth '
                                '(D) of a notched beam, what happens to the nominal strength (σ_N)?',
                 'question_es': 'Si usas la misma mezcla de concreto pero aumentas la profundidad '
                                'estructural (D) de una viga entallada, ¿qué pasa con la resistencia nominal '
                                '(σ_N)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases because the beam is bulkier.',
                              'label_es': 'Aumenta porque la viga es más robusta.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases as the structure becomes more brittle.',
                              'label_es': 'Disminuye a medida que la estructura se vuelve más frágil.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant regardless of depth.',
                              'label_es': 'Se mantiene constante sin importar la profundidad.',
                              'correct': False}],
                 'explain_en': "According to Bažant's Law, σ_N = B f'_t / √(1 + D / D_0). As depth D "
                               'increases, the denominator grows, which reduces the nominal strength.',
                 'explain_es': "Según la Ley de Bažant, σ_N = B f'_t / √(1 + D / D_0). Conforme la "
                               'profundidad D aumenta, el denominador crece y eso reduce la resistencia '
                               'nominal.',
                 'try_cta_en': 'Test this by sliding the Structural Depth (D) in the playground below.',
                 'try_cta_es': 'Prueba esto moviendo el deslizador de Profundidad Estructural (D) en el '
                               'simulador de abajo.'},
         'glossary': [{'id': 'brittleness-number',
                       'symbol': 'β_B',
                       'term_en': 'Brittleness Number',
                       'term_es': 'Número de Fragilidad',
                       'plain_en': 'A ratio (D / D_0) that tells you if a concrete member behaves more like '
                                   'a plastic material or a brittle one.',
                       'plain_es': 'Es la relación (D / D_0) que te dice si un elemento de concreto se '
                                   'comporta más como un material plástico o como uno frágil.'},
                      {'id': 'fracture-energy',
                       'symbol': 'G_f',
                       'term_en': 'Fracture Energy',
                       'term_es': 'Energía de Fractura',
                       'plain_en': 'The amount of energy required to fully create a unit area of a crack in '
                                   'the concrete.',
                       'plain_es': 'Es la cantidad de energía necesaria para crear completamente una unidad '
                                   'de área de grieta en el concreto.'},
                      {'id': 'process-zone-length',
                       'symbol': 'c_f',
                       'term_en': 'FPZ Length',
                       'term_es': 'Longitud de la ZPF',
                       'plain_en': 'The length of the Fracture Process Zone where microcracks and aggregate '
                                   'bridging happen before the main crack opens.',
                       'plain_es': 'Es la longitud de la Zona de Proceso de Fractura donde ocurren '
                                   'microgrietas y puentes de agregado antes de que se abra la grieta '
                                   'principal.'},
                      {'id': 'transitional-size',
                       'symbol': 'D_0',
                       'term_en': 'Transitional Size',
                       'term_es': 'Tamaño de Transición',
                       'plain_en': 'A characteristic depth that marks the boundary between plastic behavior '
                                   'and brittle fracture scaling.',
                       'plain_es': 'Es una profundidad característica que marca el límite entre el '
                                   'comportamiento plástico y el escalamiento de fractura frágil.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Nominal Strength',
                            'title_es': 'Calcula la Resistencia Nominal',
                            'intro_en': "We use Bažant's Type II Law: σ_N = B f'_t / √(1 + D / D_0).",
                            'intro_es': "Usamos la Ley de Bažant Tipo II: σ_N = B f'_t / √(1 + D / D_0).",
                            'step1_label_en': 'Step 1 · Full Example (Medium Beam)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Viga Mediana)',
                            'step1_body_en': "For D = 400.0 mm, D_0 = 220.0 mm, and B f'_t = 4.20 MPa: σ_N = "
                                             '4.20 / √(1 + 400/220) = 4.20 / √2.818 = 2.502 MPa.',
                            'step1_body_es': "Para D = 400.0 mm, D_0 = 220.0 mm y B f'_t = 4.20 MPa: σ_N = "
                                             '4.20 / √(1 + 400/220) = 4.20 / √2.818 = 2.502 MPa.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Small Beam)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Viga Pequeña)',
                            'step2_body_en': 'For D = 100.0 mm and D_0 = 220.0 mm: σ_N = 4.20 / √(1 + '
                                             '100/220) = 4.20 / √1.455 = 3.482 MPa.',
                            'step2_body_es': 'Para D = 100.0 mm y D_0 = 220.0 mm: σ_N = 4.20 / √(1 + '
                                             '100/220) = 4.20 / √1.455 = 3.482 MPa.',
                            'step3_label_en': 'Step 3 · Your Turn (Giant Beam)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Viga Gigante)',
                            'step3_question_en': 'If the depth increases to D = 2000 mm (with D_0 = 220 mm), '
                                                 'what is the resulting nominal strength σ_N?',
                            'step3_question_es': 'Si la profundidad aumenta a D = 2000 mm (con D_0 = 220 '
                                                 'mm), ¿cuál es la resistencia nominal σ_N resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '1.322 MPa',
                                               'label_es': '1.322 MPa',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '2.502 MPa',
                                               'label_es': '2.502 MPa',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '3.482 MPa',
                                               'label_es': '3.482 MPa',
                                               'correct': False}],
                            'step3_explain_en': 'As D increases to 2000 mm, the brittleness number β_B rises '
                                                'to 9.091, causing σ_N to drop to 1.322 MPa.',
                            'step3_explain_es': 'Cuando D aumenta a 2000 mm, el número de fragilidad β_B '
                                                'sube a 9.091, lo que hace que σ_N caiga a 1.322 MPa.'},
         'micro_checks': [{'id': 'e15-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the validity of the Type II Size Effect Law if '
                                          'the beam is unnotched (Type I)?',
                           'question_es': '¿Qué pasa con la validez de la Ley de Efecto de Tamaño Tipo II si '
                                          'la viga no tiene entalla (Tipo I)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It becomes more accurate.',
                                        'label_es': 'Se vuelve más precisa.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It predicts higher strength than actual.',
                                        'label_es': 'Predice una resistencia mayor a la real.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It is falsified by Weibull boundary-layer strength.',
                                        'label_es': 'Queda invalidada por la resistencia de capa límite de '
                                                    'Weibull.',
                                        'correct': True}],
                           'explain_en': 'Type II scaling applies to notched members; unnotched beams follow '
                                         'Type I scaling governed by Weibull statistics.',
                           'explain_es': 'El escalamiento Tipo II aplica a elementos entallados; las vigas '
                                         'sin entalla siguen el escalamiento Tipo I gobernado por la '
                                         'estadística de Weibull.'},
                          {'id': 'e15-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If you double the transitional size (D_0) from 220 mm to 440 mm, '
                                          'how does this affect the fracture energy (G_f)?',
                           'question_es': 'Si duplicas el tamaño de transición (D_0) de 220 mm a 440 mm, '
                                          '¿cómo afecta esto a la energía de fractura (G_f)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'G_f increases (e.g., from 127.84 to 255.68 N/m).',
                                        'label_es': 'G_f aumenta (por ejemplo, de 127.84 a 255.68 N/m).',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'G_f decreases because the material is softer.',
                                        'label_es': 'G_f disminuye porque el material es más blando.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': "G_f remains unchanged as it only depends on f'_t.",
                                        'label_es': "G_f no cambia ya que solo depende de f'_t.",
                                        'correct': False}],
                           'explain_en': 'G_f is directly proportional to D_0. Doubling D_0 increases G_f '
                                         'from 127.84 N/m to 255.68 N/m.',
                           'explain_es': 'G_f es directamente proporcional a D_0. Duplicar D_0 aumenta G_f '
                                         'de 127.84 N/m a 255.68 N/m.'}]},
 'e16': {'slug': 'e16',
         'folio_id': 'E.16',
         'poe': {'kicker_en': 'Predict Before You Play · Time vs. Depth',
                 'kicker_es': 'Predice Antes de Jugar · Tiempo vs. Profundidad',
                 'question_en': 'If a flash flood lasts only 2 hours instead of 24, how does the resulting '
                                'scour depth compare to the 24-hour storm case?',
                 'question_es': 'Si una inundación relámpago dura solo 2 horas en lugar de 24, ¿cómo queda '
                                'la profundidad de la socavación comparada con el caso de la tormenta de 24 '
                                'horas?',
                 'choices': [{'id': 'a',
                              'label_en': 'It reaches the same equilibrium depth instantly',
                              'label_es': 'Llega a la misma profundidad de equilibrio al instante',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It is significantly lower due to the time-scale lag',
                              'label_es': 'Es significativamente menor debido al desfase de la escala '
                                          'temporal',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It is deeper because the flow is more concentrated',
                              'label_es': 'Es más profunda porque el flujo está más concentrado',
                              'correct': False}],
                 'explain_en': 'The model shows a 2.0 h flood reaches a depth of 1.213 m, while a 24.0 h '
                               'storm reaches 1.817 m. This happens because the transient factor Kt is only '
                               '0.4841 for the shorter event.',
                 'explain_es': 'El modelo muestra que una inundación de 2.0 h alcanza una profundidad de '
                               '1.213 m, mientras que una tormenta de 24.0 h llega a 1.817 m. Esto pasa '
                               'porque el factor transitorio Kt es de solo 0.4841 para el evento más corto.',
                 'try_cta_en': 'Adjust the Peak Flood Duration slider to see how the scour depth climbs '
                               'toward equilibrium.',
                 'try_cta_es': 'Mueve el deslizador de Duración del Pico de Inundación para ver cómo la '
                               'profundidad de la socavación sube hacia el equilibrio.'},
         'glossary': [{'id': 'threshold-velocity',
                       'symbol': 'Vc',
                       'term_en': 'Threshold Velocity',
                       'term_es': 'Velocidad Umbral',
                       'plain_en': 'The minimum water speed required to start moving sediment grains on the '
                                   'riverbed.',
                       'plain_es': 'La velocidad mínima del agua necesaria para empezar a mover los granos '
                                   'de sedimento en el lecho del río.'},
                      {'id': 'equilibrium-scour',
                       'symbol': 'ys,SM',
                       'term_en': 'Equilibrium Scour Depth',
                       'term_es': 'Profundidad de Socavación de Equilibrio',
                       'plain_en': 'The maximum depth a scour hole reaches when the swirling water can no '
                                   'longer remove more sand.',
                       'plain_es': 'La profundidad máxima que alcanza un hoyo de socavación cuando el agua '
                                   'giratoria ya no puede remover más arena.'},
                      {'id': 'equilibrium-time',
                       'symbol': 'te',
                       'term_en': 'Equilibrium Time',
                       'term_es': 'Tiempo de Equilibrio',
                       'plain_en': 'The total time a flood must persist for the scour hole to reach its full '
                                   'theoretical depth.',
                       'plain_es': 'El tiempo total que debe persistir una inundación para que el hoyo de '
                                   'socavación alcance su profundidad teórica completa.'},
                      {'id': 'transient-factor',
                       'symbol': 'Kt',
                       'term_en': 'Transient Factor',
                       'term_es': 'Factor Transitorio',
                       'plain_en': 'A percentage (from 0 to 1) that describes how much of the final scour '
                                   'depth is actually reached during a short flood.',
                       'plain_es': 'Un porcentaje (de 0 a 1) que describe qué tanta parte de la profundidad '
                                   'final de socavación se alcanza realmente durante una inundación corta.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Transient Scour Depth',
                            'title_es': 'Calcula la Profundidad de Socavación Transitoria',
                            'intro_en': 'This example uses the relation ys(td) = Kt(td) ys,SM to find depth '
                                        'based on flood duration.',
                            'intro_es': 'Este ejemplo usa la relación ys(td) = Kt(td) ys,SM para hallar la '
                                        'profundidad basada en la duración de la inundación.',
                            'step1_label_en': 'Step 1 · Full Example (24h Storm)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Tormenta de 24h)',
                            'step1_body_en': 'For a 2.00 m pier with V1/Vc = 0.85, the equilibrium depth '
                                             'ys,SM is 2.505 m. For a duration td = 24.0 h, the transient '
                                             'factor Kt is 0.7254. The actual depth is 0.7254 × 2.505 m = '
                                             '1.817 m.',
                            'step1_body_es': 'Para una pila de 2.00 m con V1/Vc = 0.85, la profundidad de '
                                             'equilibrio ys,SM es 2.505 m. Para una duración td = 24.0 h, el '
                                             'factor transitorio Kt es 0.7254. La profundidad real es 0.7254 '
                                             '× 2.505 m = 1.817 m.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (2h Flash Flood)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Inundación Relámpago de 2h)',
                            'step2_body_en': 'Using the same pier and flow (ys,SM = 2.505 m), but changing '
                                             'duration to td = 2.0 h, the transient factor Kt drops to '
                                             '0.4841. The depth is 0.4841 × 2.505 m = 1.213 m.',
                            'step2_body_es': 'Usando la misma pila y flujo (ys,SM = 2.505 m), pero cambiando '
                                             'la duración a td = 2.0 h, el factor transitorio Kt baja a '
                                             '0.4841. La profundidad es 0.4841 × 2.505 m = 1.213 m.',
                            'step3_label_en': 'Step 3 · Your Turn (Long Duration)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Duración Prolongada)',
                            'step3_question_en': 'If the flood duration td is equal to or greater than the '
                                                 'equilibrium time te (42.09 days), what is the value of the '
                                                 'transient factor Kt?',
                            'step3_question_es': 'Si la duración de la inundación td es igual o mayor que el '
                                                 'tiempo de equilibrio te (42.09 días), ¿cuál es el valor '
                                                 'del factor transitorio Kt?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '1.0',
                                               'label_es': '1.0',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '0.7254',
                                               'label_es': '0.7254',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '0.4841',
                                               'label_es': '0.4841',
                                               'correct': False}],
                            'step3_explain_en': 'The transient factor Kt is clamped to 1.0 once the flood '
                                                'duration reaches or exceeds the equilibrium time te, '
                                                'meaning the hole has reached its full equilibrium depth.',
                            'step3_explain_es': 'El factor transitorio Kt se fija en 1.0 una vez que la '
                                                'duración de la inundación alcanza o supera el tiempo de '
                                                'equilibrio te, lo que significa que el hoyo llegó a su '
                                                'profundidad de equilibrio total.'},
         'micro_checks': [{'id': 'e16-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the validity of this transient scour model if the '
                                          'flow intensity V1/Vc exceeds 1.0?',
                           'question_es': '¿Qué pasa con la validez de este modelo de socavación transitoria '
                                          'si la intensidad del flujo V1/Vc supera 1.0?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The scour depth increases linearly',
                                        'label_es': 'La profundidad de la socavación aumenta linealmente',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The equilibrium time te becomes zero',
                                        'label_es': 'El tiempo de equilibrio te se vuelve cero',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The model is falsified by live-bed sediment transport',
                                        'label_es': 'El modelo queda invalidado por el transporte de '
                                                    'sedimentos en lecho vivo',
                                        'correct': True}],
                           'explain_en': 'The hypothesis is specifically for clear-water flow (0.45 ≤ V1/Vc '
                                         '≤ 1.00); once V1/Vc > 1.0, the regime shifts to live-bed '
                                         'transport, changing the physics of the scour.',
                           'explain_es': 'La hipótesis es específicamente para flujo de agua clara (0.45 ≤ '
                                         'V1/Vc ≤ 1.00); una vez que V1/Vc > 1.0, el régimen cambia a '
                                         'transporte de lecho vivo, alterando la física de la socavación.'},
                          {'id': 'e16-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'At low flow intensities (e.g., V1/Vc = 0.45), why is the CSU '
                                          'equilibrium depth (1.629 m) so much higher than the S/M depth '
                                          '(0.608 m)?',
                           'question_es': 'A intensidades de flujo bajas (ej. V1/Vc = 0.45), ¿por qué la '
                                          'profundidad de equilibrio CSU (1.629 m) es mucho más alta que la '
                                          'de S/M (0.608 m)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'CSU accounts for grain size better',
                                        'label_es': 'CSU considera mejor el tamaño del grano',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'CSU assumes a square pier by default',
                                        'label_es': 'CSU asume una pila cuadrada por defecto',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'S/M ignores the Froude number',
                                        'label_es': 'S/M ignora el número de Froude',
                                        'correct': False}],
                           'explain_en': 'The CSU formula is based on Froude envelopes and omits the '
                                         'critical threshold velocity Vc, leading to significant '
                                         'overestimations in clear-water regimes compared to the S/M '
                                         'approach.',
                           'explain_es': 'La fórmula CSU se basa en envolventes de Froude y omite la '
                                         'velocidad umbral crítica Vc, lo que provoca sobreestimaciones '
                                         'significativas en regímenes de agua clara comparado con el enfoque '
                                         'S/M.'}]},
 'e17': {'slug': 'e17',
         'folio_id': 'E.17',
         'poe': {'kicker_en': 'Predict Before You Play · The Aging Trap',
                 'kicker_es': 'Predice Antes de Jugar · La Trampa del Envejecimiento',
                 'question_en': 'If you use the instantaneous diffusion coefficient D(t) as a shortcut (the '
                                'plug-in method) instead of integrating the aging law over time, how will '
                                'your prediction of chloride concentration at the rebar be affected?',
                 'question_es': 'Si usas el coeficiente de difusión instantáneo D(t) como un atajo (el '
                                'método plug-in) en lugar de integrar la ley de envejecimiento a través del '
                                'tiempo, ¿cómo se verá afectada tu predicción de la concentración de '
                                'cloruros en la varilla?',
                 'choices': [{'id': 'a',
                              'label_en': 'It will overpredict the concentration, suggesting the concrete is '
                                          'less durable than it is.',
                              'label_es': 'Sobreestimará la concentración, sugiriendo que el concreto es '
                                          'menos duradero de lo que realmente es.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It will underpredict the concentration, potentially '
                                          'overestimating the time until the chloride marker is reached.',
                              'label_es': 'Subestimará la concentración, pudiendo sobreestimar el tiempo '
                                          'necesario para alcanzar el marcador de cloruros.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It will have no effect because D(t) is the average value over the '
                                          'exposure duration.',
                              'label_es': 'No tendrá ningún efecto porque D(t) es el valor promedio durante '
                                          'la duración de la exposición.',
                              'correct': False}],
                 'explain_en': 'The plug-in method omits the 1 / (1 − m) integral factor, resulting in a '
                               'lower cumulative diffusion (τ_plug = 2,257.12 mm² vs τ_int = 3,194.83 mm²). '
                               'This leads to a predicted concentration of 0.3926% instead of the integrated '
                               '0.4487%.',
                 'explain_es': 'El método plug-in omite el factor integral 1 / (1 − m), resultando en una '
                               'difusión acumulada menor (τ_plug = 2,257.12 mm² frente a τ_int = 3,194.83 '
                               'mm²). Esto lleva a una concentración predicha de 0.3926% en lugar del '
                               '0.4487% integrado.',
                 'try_cta_en': 'Test this discrepancy by adjusting the Aging Exponent in the playground '
                               'below.',
                 'try_cta_es': 'Prueba esta discrepancia ajustando el Exponente de Envejecimiento en el '
                               'simulador de abajo.'},
         'glossary': [{'id': 'aging-exponent',
                       'symbol': 'm',
                       'term_en': 'Aging Exponent',
                       'term_es': 'Exponente de Envejecimiento',
                       'plain_en': "A number that describes how quickly the concrete's permeability drops as "
                                   'it cures and hardens over time.',
                       'plain_es': 'Un número que describe qué tan rápido cae la permeabilidad del concreto '
                                   'mientras cura y endurece con el tiempo.'},
                      {'id': 'cumulative-diffusion',
                       'symbol': 'τ_int',
                       'term_en': 'Cumulative Diffusion',
                       'term_es': 'Difusión Acumulada',
                       'plain_en': 'The total amount of chloride movement that has occurred over a period, '
                                   'calculated by summing up the changing diffusion rates.',
                       'plain_es': 'La cantidad total de movimiento de cloruros que ha ocurrido en un '
                                   'periodo, calculada sumando las tasas de difusión cambiantes.'},
                      {'id': 'complementary-error-function',
                       'symbol': 'erfc',
                       'term_en': 'Complementary Error Function',
                       'term_es': 'Función de Error Complementaria',
                       'plain_en': 'A mathematical tool used to calculate how a substance spreads from a '
                                   'high-concentration area into a low-concentration area.',
                       'plain_es': 'Una herramienta matemática usada para calcular cómo una sustancia se '
                                   'desplaza de un área de alta concentración a una de baja concentración.'},
                      {'id': 'hydration-plateau',
                       'symbol': 't_plat',
                       'term_en': 'Hydration Plateau',
                       'term_es': 'Meseta de Hidratación',
                       'plain_en': 'The point in time when the concrete stops becoming denser, and the '
                                   'diffusion rate stops slowing down.',
                       'plain_es': 'El momento en el tiempo donde el concreto deja de volverse más denso y '
                                   'la tasa de difusión deja de disminuir.'}],
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Diffusion Gap',
                            'title_es': 'Calcula la Brecha de Difusión',
                            'intro_en': 'This example compares the integrated aging law against the plug-in '
                                        'shortcut for a 50-year exposure.',
                            'intro_es': 'Este ejemplo compara la ley de envejecimiento integrada contra el '
                                        'atajo plug-in para una exposición de 50 años.',
                            'step1_label_en': 'Step 1 · Full Example (Integrated τ)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (τ Integrado)',
                            'step1_body_en': 'For m = 0.30, t_0 = 28 d, and Δt = 50 yr, we integrate D(s) '
                                             'from t_0 to t. Using τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) '
                                             '− t_0^(1−m)), we find τ_int = 3,194.83 mm². This results in a '
                                             'cover chloride concentration C_int = 0.4487%.',
                            'step1_body_es': 'Para m = 0.30, t_0 = 28 d y Δt = 50 años, integramos D(s) '
                                             'desde t_0 hasta t. Usando τ_int(t) = [D_0 t_0^m / (1 − m)] '
                                             '(t^(1−m) − t_0^(1−m)), obtenemos τ_int = 3,194.83 mm². Esto '
                                             'resulta en una concentración de cloruros en el recubrimiento '
                                             'C_int = 0.4487%.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Plug-in τ)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (τ Plug-in)',
                            'step2_body_en': 'Now we use the shortcut: τ_plug = D(t) Δt. Substituting the '
                                             'instantaneous value at 50 years, we get τ_plug = 2,257.12 mm². '
                                             'Comparing this to Step 1, the ratio τ_plug / τ_int is '
                                             'approximately 0.706, which is close to the theoretical limit '
                                             'of 1 − m (1 − 0.30 = 0.70).',
                            'step2_body_es': 'Ahora usamos el atajo: τ_plug = D(t) Δt. Sustituyendo el valor '
                                             'instantáneo a los 50 años, obtenemos τ_plug = 2,257.12 mm². '
                                             'Comparando esto con el Paso 1, la razón τ_plug / τ_int es '
                                             'aproximadamente 0.706, lo cual está cerca del límite teórico '
                                             'de 1 − m (1 − 0.30 = 0.70).',
                            'step3_label_en': 'Step 3 · Your Turn (Effect of m)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Efecto de m)',
                            'step3_question_en': 'If the aging exponent m increases from 0.30 to 0.50, what '
                                                 'happens to the gap between the integrated prediction and '
                                                 'the plug-in shortcut?',
                            'step3_question_es': 'Si el exponente de envejecimiento m aumenta de 0.30 a '
                                                 '0.50, ¿qué pasa con la brecha entre la predicción '
                                                 'integrada y el atajo plug-in?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'The gap increases because the ratio τ_plug / '
                                                           'τ_int (≈ 1 − m) decreases.',
                                               'label_es': 'La brecha aumenta porque la razón τ_plug / τ_int '
                                                           '(≈ 1 − m) disminuye.',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'The gap disappears because a higher m makes the '
                                                           'diffusion constant.',
                                               'label_es': 'La brecha desaparece porque un m más alto hace '
                                                           'que la difusión sea constante.',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'The gap decreases because the plug-in method '
                                                           'becomes more accurate at higher m.',
                                               'label_es': 'La brecha disminuye porque el método plug-in se '
                                                           'vuelve más preciso con un m más alto.',
                                               'correct': False}],
                            'step3_explain_en': 'As m increases, the term 1 − m becomes smaller, meaning the '
                                                'plug-in shortcut captures an even smaller fraction of the '
                                                'total integrated diffusion.',
                            'step3_explain_es': 'A medida que m aumenta, el término 1 − m se vuelve más '
                                                'pequeño, lo que significa que el atajo plug-in captura una '
                                                'fracción aún menor de la difusión total integrada.'},
         'micro_checks': [{'id': 'e17-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the 50-year chloride concentration if you assume '
                                          'the hydration decay stops (plateaus) at 25 years instead of '
                                          'continuing to decay forever?',
                           'question_es': '¿Qué pasa con la concentración de cloruros a los 50 años si '
                                          'asumes que el decaimiento de la hidratación se detiene (meseta) a '
                                          'los 25 años en lugar de seguir decayendo siempre?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The concentration decreases because the concrete '
                                                    'becomes more stable.',
                                        'label_es': 'La concentración disminuye porque el concreto se vuelve '
                                                    'más estable.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The concentration remains exactly 0.4487% because the '
                                                    'plateau occurs too early.',
                                        'label_es': 'La concentración se mantiene exactamente en 0.4487% '
                                                    'porque la meseta ocurre demasiado pronto.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The concentration increases to 0.4558% because the '
                                                    'diffusion rate stops slowing down.',
                                        'label_es': 'La concentración aumenta a 0.4558% porque la tasa de '
                                                    'difusión deja de disminuir.',
                                        'correct': True}],
                           'explain_en': 'Arresting the hydration decay at t_plat = 25.0 yr prevents further '
                                         'reductions in diffusivity, allowing more chlorides to enter the '
                                         'concrete compared to the continuous decay model.',
                           'explain_es': 'Detener el decaimiento de la hidratación a t_plat = 25.0 años '
                                         'evita reducciones adicionales en la difusividad, permitiendo que '
                                         'entren más cloruros al concreto comparado con el modelo de '
                                         'decaimiento continuo.'},
                          {'id': 'e17-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Why is the 1D Fickian model provided in this folio insufficient '
                                          'for predicting the actual service life of a real marine '
                                          'structure?',
                           'question_es': '¿Por qué el modelo Fickiano 1D proporcionado en este folio es '
                                          'insuficiente para predecir la vida útil real de una estructura '
                                          'marina?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It ignores physical realities like crack width, dry-wet '
                                                    'cycles, and test-method dispersion.',
                                        'label_es': 'Ignora realidades físicas como el ancho de las grietas, '
                                                    'los ciclos de seco-húmedo y la dispersión de los '
                                                    'métodos de prueba.',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The erfc function is mathematically incompatible with '
                                                    'concrete pores.',
                                        'label_es': 'La función erfc es matemáticamente incompatible con los '
                                                    'poros del concreto.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It only works for concrete ages less than 28 days.',
                                        'label_es': 'Solo funciona para edades del concreto menores a 28 '
                                                    'días.',
                                        'correct': False}],
                           'explain_en': 'Real-world durability is affected by environmental factors (Xu et '
                                         'al. 2024), significant test dispersion (Szweda et al. 2023), and '
                                         'variable depassivation thresholds (Angst et al. 2009).',
                           'explain_es': 'La durabilidad en el mundo real se ve afectada por factores '
                                         'ambientales (Xu et al. 2024), una dispersión significativa en las '
                                         'pruebas (Szweda et al. 2023) y umbrales de despasivación variables '
                                         '(Angst et al. 2009).'}]},
 'e18': {'slug': 'e18',
          'folio_id': 'E.18',
          'poe': {'kicker_en': 'Predict Before You Play · The Floor',
                  'kicker_es': 'Predice Antes de Jugar · El Piso',
                  'question_en': 'A plain heater turns 10 units of electricity into 10 units of heat. With 5 °C air '
                                 'outside and a 20 °C room, what is the least electricity physics allows for the same '
                                 'heat?',
                  'question_es': 'Un calentador común convierte 10 unidades de electricidad en 10 de calor. Con aire '
                                 'a 5 °C afuera y un cuarto a 20 °C, ¿cuál es la electricidad mínima que permite la '
                                 'física para el mismo calor?',
                  'choices': [{'id': 'a',
                               'label_en': 'About 5 units',
                               'label_es': 'Unas 5 unidades',
                               'correct': False},
                              {'id': 'b',
                               'label_en': 'About 2 units',
                               'label_es': 'Unas 2 unidades',
                               'correct': False},
                              {'id': 'c',
                               'label_en': 'About half a unit',
                               'label_es': 'Más o menos media unidad',
                               'correct': True}],
                  'explain_en': 'The floor is 0.51 units, because the heat only has to climb 15 °C and most of it '
                                'comes free from the outdoor air. The typical machine in this model uses 3.00.',
                  'explain_es': 'El piso es 0.51 unidades, porque el calor solo tiene que subir 15 °C y casi todo '
                                'viene gratis del aire exterior. La máquina típica de este modelo usa 3.00.',
                  'try_cta_en': 'Find the dotted floor line below, then see how close a bigger radiator can bring '
                                'you.',
                  'try_cta_es': 'Busca abajo la línea punteada del piso y mira qué tanto te acerca un radiador más '
                                'grande.'},
          'glossary': [{'id': 'carnot-floor',
                        'symbol': 'W_min',
                        'term_en': 'Carnot Floor',
                        'term_es': 'Piso de Carnot',
                        'plain_en': 'The least electricity any machine could use to move this heat between these two '
                                    'temperatures.',
                        'plain_es': 'La electricidad mínima que cualquier máquina podría usar para mover este calor '
                                    'entre estas dos temperaturas.'},
                       {'id': 'share-of-ideal',
                        'symbol': 'η',
                        'term_en': 'Share of Ideal',
                        'term_es': 'Fracción del Ideal',
                        'plain_en': 'How well the machine does against a perfect one working across the same '
                                    'temperatures. Here it is assumed to be one half.',
                        'plain_es': 'Qué tan bien trabaja la máquina frente a una perfecta entre las mismas '
                                    'temperaturas. Aquí se supone que es la mitad.'},
                       {'id': 'cop',
                        'symbol': 'COP',
                        'term_en': 'Heat per Unit of Electricity',
                        'term_es': 'Calor por Unidad de Electricidad',
                        'plain_en': 'Units of heat delivered for each unit of electricity used. Its usual name is '
                                    'coefficient of performance.',
                        'plain_es': 'Unidades de calor entregadas por cada unidad de electricidad. Su nombre usual es '
                                    'coeficiente de desempeño.'},
                       {'id': 'entropy-made',
                        'symbol': 'S_gen',
                        'term_en': 'Entropy Made',
                        'term_es': 'Entropía Creada',
                        'plain_en': 'A measure of waste that cannot be undone. Friction makes it, and so does heat '
                                    'falling from hot to cold.',
                        'plain_es': 'Una medida del desperdicio que no se puede deshacer. La crea la fricción, y '
                                    'también el calor que cae de lo caliente a lo frío.'}],
          'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                             'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                             'title_en': 'Fix Two Losses in Two Orders',
                             'title_es': 'Arregla Dos Pérdidas en Dos Órdenes',
                             'intro_en': 'Water at 45 °C, air at 5 °C, ten units of heat. We keep the heat-exchanger '
                                         'gaps and fix the other two losses.',
                             'intro_es': 'Agua a 45 °C, aire a 5 °C, diez unidades de calor. Dejamos los saltos de '
                                         'los intercambiadores y arreglamos las otras dos pérdidas.',
                             'step1_label_en': 'Step 1 · Full Example (Water First)',
                             'step1_label_es': 'Paso 1 · Ejemplo Completo (Primero el Agua)',
                             'step1_body_en': 'The start is 2.999 units. Water at 20 °C brings it to 1.559, a saving '
                                              'of 1.440. Perfecting the machine then halves 1.559 to 0.779, a further '
                                              'saving of 0.779.',
                             'step1_body_es': 'El inicio es 2.999 unidades. Con agua a 20 °C baja a 1.559, un ahorro '
                                              'de 1.440. Luego perfeccionar la máquina reduce 1.559 a la mitad, '
                                              '0.779, y ahorra otros 0.779.',
                             'step2_label_en': 'Step 2 · Your Turn, With Help (Machine First)',
                             'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Primero la Máquina)',
                             'step2_body_en': 'Start again at 2.999. A perfect machine halves it to 1.499, a saving '
                                              'of 1.499. Now cool the water: the end point must again be 0.779.',
                             'step2_body_es': 'Empieza otra vez en 2.999. Una máquina perfecta lo reduce a la mitad, '
                                              '1.499, y ahorra 1.499. Ahora enfría el agua: el punto final otra vez '
                                              'debe ser 0.779.',
                             'step3_label_en': 'Step 3 · Your Turn (What Is the Water Worth Now?)',
                             'step3_label_es': 'Paso 3 · Tu Turno (¿Cuánto Vale Ahora el Agua?)',
                             'step3_question_en': 'With the machine already perfect, how much does cooling the water '
                                                  'save?',
                             'step3_question_es': 'Con la máquina ya perfecta, ¿cuánto ahorra enfriar el agua?',
                             'step3_choices': [{'id': 'a',
                                                'label_en': '1.440 units, the same as before',
                                                'label_es': '1.440 unidades, igual que antes',
                                                'correct': False},
                                               {'id': 'b',
                                                'label_en': '0.720 units, half as much',
                                                'label_es': '0.720 unidades, la mitad',
                                                'correct': True},
                                               {'id': 'c',
                                                'label_en': 'Nothing, because the machine is already perfect',
                                                'label_es': 'Nada, porque la máquina ya es perfecta',
                                                'correct': False}],
                             'step3_explain_en': '1.499 − 0.779 = 0.720. Both orders end at the same place and save '
                                                 '2.219 together, but each fix gets a different share of the credit.',
                             'step3_explain_es': '1.499 − 0.779 = 0.720. Los dos órdenes terminan en el mismo lugar y '
                                                 'ahorran 2.219 en total, pero cada arreglo recibe una parte distinta '
                                                 'del mérito.'},
          'micro_checks': [{'id': 'e18-c1',
                            'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                            'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                            'question_en': 'What breaks if you add up what each of the three fixes saves when done '
                                           'first?',
                            'question_es': '¿Qué se rompe si sumas lo que ahorra cada uno de los tres arreglos cuando '
                                           'va primero?',
                            'choices': [{'id': 'a',
                                         'label_en': 'Nothing; the sum is exactly the gap above the floor.',
                                         'label_es': 'Nada; la suma es justo la diferencia sobre el piso.',
                                         'correct': False},
                                        {'id': 'b',
                                         'label_en': 'You promise 3.42 units of savings from a gap of 2.49.',
                                         'label_es': 'Prometes 3.42 unidades de ahorro de una diferencia de 2.49.',
                                         'correct': True},
                                        {'id': 'c',
                                         'label_en': 'The floor drops below zero.',
                                         'label_es': 'El piso baja de cero.',
                                         'correct': False}],
                            'explain_en': 'The machine fix makes the other two worth less, and they make it worth less, so the three first-fix savings count some of the waste more than once.',
                            'explain_es': 'El arreglo de la máquina les quita valor a los otros dos, y ellos a él, así que los tres ahorros de primer arreglo cuentan parte del desperdicio más de una vez.'},
                           {'id': 'e18-c2',
                            'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                            'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                            'question_en': 'Radiators become endless, so the water runs at room temperature. Does the '
                                           'heat pump reach the floor?',
                            'question_es': 'Los radiadores se vuelven infinitos y el agua corre a la temperatura del '
                                           'cuarto. ¿Llega la bomba de calor al piso?',
                            'choices': [{'id': 'a',
                                         'label_en': 'Yes, the hot water was the only loss.',
                                         'label_es': 'Sí, el agua caliente era la única pérdida.',
                                         'correct': False},
                                        {'id': 'b',
                                         'label_en': 'No, it goes below the floor.',
                                         'label_es': 'No, baja más allá del piso.',
                                         'correct': False},
                                        {'id': 'c',
                                         'label_en': 'No, it stops at 1.56 units, about three times the floor.',
                                         'label_es': 'No, se detiene en 1.56 unidades, unas tres veces el piso.',
                                         'correct': True}],
                            'explain_en': 'The heat-exchanger gaps and the losses inside the machine remain, so 1.56 '
                                          'units are still needed at 5 °C outdoors.',
                            'explain_es': 'Quedan los saltos de los intercambiadores y las pérdidas dentro de la '
                                          'máquina, así que todavía se necesitan 1.56 unidades con 5 °C afuera.'}]}}
