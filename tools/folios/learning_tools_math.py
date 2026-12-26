#!/usr/bin/env python3
"""Law 25 Cognitive-Science Learning Tools metadata (LEARNING_TOOLS_MATH)."""
from __future__ import annotations

LEARNING_TOOLS_MATH: dict[str, dict] = {'m01': {'slug': 'm01',
         'folio_id': 'M.01',
         'poe': {'kicker_en': 'Predict Before You Play · The Cusp Space Gap',
                 'kicker_es': 'Predice Antes de Jugar · El Vacío del Espacio de Cúspides',
                 'question_en': "If Ribet's theorem forces the Galois representation into the weight-2 cusp "
                                'space at level N = 2, what is the dimension of that space according to '
                                "Shimura's genus formula?",
                 'question_es': 'Si el teorema de Ribet obliga a la representación de Galois a entrar en el '
                                'espacio de cúspides de peso 2 en el nivel N = 2, ¿cuál es la dimensión de '
                                'ese espacio según la fórmula del género de Shimura?',
                 'choices': [{'id': 'a',
                              'label_en': 'It is exactly 1, allowing a single form',
                              'label_es': 'Es exactamente 1, permitiendo una sola forma',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It is 0, meaning no such forms exist',
                              'label_es': 'Es 0, lo que significa que no existen tales formas',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It is 29,511, matching the Lean 4 theorems',
                              'label_es': 'Es 29,511, coincidiendo con los teoremas de Lean 4',
                              'correct': False}],
                 'explain_en': "Shimura's genus formula for N = 2 results in a dimension of 0. This "
                               'contradiction is what proves that the original Fermat equation cannot have a '
                               'solution for p ≥ 5.',
                 'explain_es': 'La fórmula del género de Shimura para N = 2 da como resultado una dimensión '
                               'de 0. Esta contradicción es lo que prueba que la ecuación original de Fermat '
                               'no puede tener solución para p ≥ 5.',
                 'try_cta_en': 'Test this contradiction in the playground by clicking the Cusp Form link '
                               'below.',
                 'try_cta_es': 'Prueba esta contradicción en el simulador haciendo clic en el enlace de '
                               'Formas de Cúspide aquí abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Cusp Space Dimension',
                            'title_es': 'Calcula la Dimensión del Espacio de Cúspides',
                            'intro_en': "We use Shimura's genus formula: 1 + μ(N)/12 − ν₂(N)/4 − ν₃(N)/3 − "
                                        'ν∞(N)/2.',
                            'intro_es': 'Usamos la fórmula del género de Shimura: 1 + μ(N)/12 − ν₂(N)/4 − '
                                        'ν₃(N)/3 − ν∞(N)/2.',
                            'step1_label_en': 'Step 1 · Full Example (N = 2)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (N = 2)',
                            'step1_body_en': 'For N = 2: μ = 3, ν₂ = 1, ν₃ = 0, ν∞ = 2. Calculation: 1 + '
                                             '(3/12) − (1/4) − (0/3) − (2/2) = 1 + 0.25 − 0.25 − 0 − 1 = 0.',
                            'step1_body_es': 'Para N = 2: μ = 3, ν₂ = 1, ν₃ = 0, ν∞ = 2. Cálculo: 1 + (3/12) '
                                             '− (1/4) − (0/3) − (2/2) = 1 + 0.25 − 0.25 − 0 − 1 = 0.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (N = 11)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (N = 11)',
                            'step2_body_en': 'At N = 11, the formula results in a value ≥ 1. This is the '
                                             'first level where nonzero cusp forms actually appear.',
                            'step2_body_es': 'En N = 11, la fórmula da un valor ≥ 1. Este es el primer nivel '
                                             'donde realmente aparecen formas de cúspide no nulas.',
                            'step3_label_en': 'Step 3 · Your Turn (The Contradiction)',
                            'step3_label_es': 'Paso 3 · Tu Turno (La Contradicción)',
                            'step3_question_en': 'If the proof forces the representation into S₂(Γ₀(2)), but '
                                                 'the dimension is 0, what is the logical conclusion?',
                            'step3_question_es': 'Si la prueba obliga a la representación a entrar en '
                                                 'S₂(Γ₀(2)), pero la dimensión es 0, ¿cuál es la conclusión '
                                                 'lógica?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'The representation cannot exist, so the Frey '
                                                           'curve cannot exist',
                                               'label_es': 'La representación no puede existir, por lo que '
                                                           'la curva de Frey no puede existir',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'The dimension must be increased to 1',
                                               'label_es': 'La dimensión debe aumentarse a 1',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'The level must be shifted to N = 11',
                                               'label_es': 'El nivel debe cambiarse a N = 11',
                                               'correct': False}],
                            'step3_explain_en': 'A dimension of 0 means the space is empty. Since the '
                                                'representation has nowhere to live, the assumption that a '
                                                "solution to Fermat's equation exists must be false.",
                            'step3_explain_es': 'Una dimensión de 0 significa que el espacio está vacío. '
                                                'Como la representación no tiene dónde existir, la '
                                                'suposición de que existe una solución a la ecuación de '
                                                'Fermat debe ser falsa.'},
         'micro_checks': [{'id': 'm01-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if you try to apply the Frey curve semistability '
                                          'argument to the case where p = 3?',
                           'question_es': '¿Qué pasa si intentas aplicar el argumento de semiestabilidad de '
                                          'la curva de Frey al caso donde p = 3?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It works perfectly and proves the case',
                                        'label_es': 'Funciona perfecto y prueba el caso',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Ribet level shifts to N = 11',
                                        'label_es': 'El nivel de Ribet cambia a N = 11',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It fails; classical cubic descent must be used instead',
                                        'label_es': 'Falla; en su lugar se debe usar el descenso cúbico '
                                                    'clásico',
                                        'correct': True}],
                           'explain_en': 'The Frey curve approach is for odd primes p ≥ 5. The case p = 3 is '
                                         'handled separately via classical cubic descent.',
                           'explain_es': 'El enfoque de la curva de Frey es para primos impares p ≥ 5. El '
                                         'caso p = 3 se maneja aparte mediante el descenso cúbico clásico.'},
                          {'id': 'm01-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the provided diagram, what is the status of the barrier values '
                                          '8.39 and 3.59?',
                           'question_es': 'En el diagrama proporcionado, ¿cuál es el estatus de los valores '
                                          'de barrera 8.39 y 3.59?',
                           'choices': [{'id': 'a',
                                        'label_en': 'They are exact constants from the Taylor-Wiles paper',
                                        'label_es': 'Son constantes exactas del artículo de Taylor-Wiles',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'They are illustrative model values, not actual paper '
                                                    'quantities',
                                        'label_es': 'Son valores ilustrativos del modelo, no cantidades '
                                                    'reales de los artículos',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'They represent the number of theorems in the Lean 4 '
                                                    'repo',
                                        'label_es': 'Representan el número de teoremas en el repositorio de '
                                                    'Lean 4',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that these figures are illustrative '
                                         'model values used for the diagram, not quantities derived from the '
                                         'mathematical papers.',
                           'explain_es': 'El folio indica explícitamente que estas cifras son valores '
                                         'ilustrativos del modelo usados para el diagrama, no cantidades '
                                         'derivadas de los artículos matemáticos.'}]},
 'm02': {'slug': 'm02',
         'folio_id': 'M.02',
         'poe': {'kicker_en': 'Predict Before You Play · Zero-Density',
                 'kicker_es': 'Predice Antes de Jugar · Densidad de Ceros',
                 'question_en': 'If you set the real part threshold σ to 3/4, what is the total zero-density '
                                'exponent c(1−σ) according to the Ingham and Huxley estimates?',
                 'question_es': 'Si ajustas el umbral de la parte real σ a 3/4, ¿cuál es el exponente total '
                                'de densidad de ceros c(1−σ) según las estimaciones de Ingham y Huxley?',
                 'choices': [{'id': 'a', 'label_en': '12/5', 'label_es': '12/5', 'correct': False},
                             {'id': 'b', 'label_en': '3/5', 'label_es': '3/5', 'correct': True},
                             {'id': 'c', 'label_en': '30/13', 'label_es': '30/13', 'correct': False}],
                 'explain_en': "At σ = 3/4, both Ingham and Huxley's constants result in a total exponent "
                               'c(1−σ) = 3/5.',
                 'explain_es': 'Cuando σ = 3/4, tanto la constante de Ingham como la de Huxley dan como '
                               'resultado un exponente total c(1−σ) = 3/5.',
                 'try_cta_en': 'Test this exponent by adjusting the σ slider in the playground below.',
                 'try_cta_es': 'Prueba este exponente ajustando el deslizador de σ en el simulador de '
                               'abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Zero-Density Exponent',
                            'title_es': 'Calcula el Exponente de Densidad de Ceros',
                            'intro_en': 'We use the governing relation N(σ, T) ≪ T^(c(1−σ)+ε) to find the '
                                        'total exponent.',
                            'intro_es': 'Usamos la relación gobernante N(σ, T) ≪ T^(c(1−σ)+ε) para hallar el '
                                        'exponente total.',
                            'step1_label_en': 'Step 1 · Full Example (Huxley)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Huxley)',
                            'step1_body_en': "For σ = 3/4 and Huxley's constant c = 12/5: Total Exponent = "
                                             '12/5 × (1 − 3/4) = 12/5 × 1/4 = 3/5.',
                            'step1_body_es': 'Para σ = 3/4 y la constante de Huxley c = 12/5: Exponente '
                                             'Total = 12/5 × (1 − 3/4) = 12/5 × 1/4 = 3/5.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Ingham)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Ingham)',
                            'step2_body_en': "For σ = 3/4 and Ingham's constant c = 3/(2−σ): First, "
                                             'calculate c = 3/(2 − 0.75) = 3/1.25 = 2.4. Then, Total '
                                             'Exponent = 2.4 × (1 − 0.75) = 0.6, which is 3/5.',
                            'step2_body_es': 'Para σ = 3/4 y la constante de Ingham c = 3/(2−σ): Primero, '
                                             'calcula c = 3/(2 − 0.75) = 3/1.25 = 2.4. Luego, Exponente '
                                             'Total = 2.4 × (1 − 0.75) = 0.6, que es 3/5.',
                            'step3_label_en': 'Step 3 · Your Turn (Guth-Maynard)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Guth-Maynard)',
                            'step3_question_en': 'Using the Guth-Maynard constant c = 30/13, what is the '
                                                 'total exponent c(1−σ) when σ = 3/4?',
                            'step3_question_es': 'Usando la constante de Guth-Maynard c = 30/13, ¿cuál es el '
                                                 'exponente total c(1−σ) cuando σ = 3/4?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '15/26',
                                               'label_es': '15/26',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '3/5',
                                               'label_es': '3/5',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '30/13',
                                               'label_es': '30/13',
                                               'correct': False}],
                            'step3_explain_en': 'The calculation is 30/13 × (1 − 3/4) = 30/13 × 1/4 = 30/52, '
                                                'which simplifies to 15/26.',
                            'step3_explain_es': 'El cálculo es 30/13 × (1 − 3/4) = 30/13 × 1/4 = 30/52, que '
                                                'se simplifica a 15/26.'},
         'micro_checks': [{'id': 'm02-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if the mollifier M(s) is not a short Dirichlet '
                                          'polynomial as required in Stage 1?',
                           'question_es': '¿Qué pasa si el molificador M(s) no es un polinomio de Dirichlet '
                                          'corto como se requiere en la Etapa 1?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The critical line shifts to σ = 1',
                                        'label_es': 'La línea crítica se desplaza a σ = 1',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Large Sieve becomes irrelevant',
                                        'label_es': 'El Cernidor Grande se vuelve irrelevante',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'ζ(s)M(s) may no longer stay close to 1 away from zeros',
                                        'label_es': 'ζ(s)M(s) podría dejar de mantenerse cerca de 1 lejos de '
                                                    'los ceros',
                                        'correct': True}],
                           'explain_en': 'The mollifier is specifically chosen as a short polynomial to '
                                         'ensure the product ζ(s)M(s) remains close to 1.',
                           'explain_es': 'El molificador se elige específicamente como un polinomio corto '
                                         'para asegurar que el producto ζ(s)M(s) se mantenga cerca de 1.'},
                          {'id': 'm02-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Regarding the Zeta23 Lean 4 repository, which of these statements '
                                          'is true based on the folio?',
                           'question_es': 'Sobre el repositorio de Lean 4 Zeta23, ¿cuál de estas '
                                          'afirmaciones es cierta según el folio?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The critical-line result is only stated in its README',
                                        'label_es': 'El resultado de la línea crítica solo está mencionado '
                                                    'en su README',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The code is verified as sorry-free',
                                        'label_es': "El código está verificado y no tiene 'sorry'",
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It implements the Ingham-Huxley bound exactly',
                                        'label_es': 'Implementa exactamente el límite de Ingham-Huxley',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that the result is stated by the '
                                         'README and has not been built or checked here.',
                           'explain_es': 'El folio indica explícitamente que el resultado está mencionado en '
                                         'el README y que no ha sido compilado ni verificado aquí.'}]},
 'm03': {'slug': 'm03',
         'folio_id': 'M.03',
         'poe': {'kicker_en': 'Predict Before You Play · Cap Set Logic',
                 'kicker_es': 'Predice Antes de Jugar · Lógica de Cap Sets',
                 'question_en': 'In the F₃⁸ grid of 6,561 points, what happens to the cap set status if you '
                                'add a third point that satisfies x + y + z = 0 (mod 3) for two points '
                                'already in the set?',
                 'question_es': 'En la cuadrícula F₃⁸ de 6,561 puntos, ¿qué pasa con el estado de cap set si '
                                'agregas un tercer punto que cumpla x + y + z = 0 (mod 3) con dos puntos que '
                                'ya están en el conjunto?',
                 'choices': [{'id': 'a',
                              'label_en': 'The set remains a cap set but increases in density',
                              'label_es': 'El conjunto sigue siendo un cap set pero aumenta su densidad',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The cap set property is broken because a three-point line is '
                                          'formed',
                              'label_es': 'Se rompe la propiedad de cap set porque se forma una línea de '
                                          'tres puntos',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The set automatically converts into a tensor rank matrix',
                              'label_es': 'El conjunto se convierte automáticamente en una matriz de rango '
                                          'tensorial',
                              'correct': False}],
                 'explain_en': 'A subset S is a cap set only when no three distinct vectors satisfy x + y + '
                               'z = 0 (mod 3). Adding a point that completes this equation creates an affine '
                               'line, violating the core constraint.',
                 'explain_es': 'Un subconjunto S es un cap set solo cuando ningún grupo de tres vectores '
                               'distintos cumple x + y + z = 0 (mod 3). Agregar un punto que complete esta '
                               'ecuación crea una línea afín, violando la restricción básica.',
                 'try_cta_en': 'Try to build a set without completing any lines in the playground below.',
                 'try_cta_es': 'Intenta armar un conjunto sin completar ninguna línea en el simulador de '
                               'abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Verify the Line-Free Constraint',
                            'title_es': 'Verifica la Restricción de Líneas',
                            'intro_en': 'We check if a set is a cap set by testing if any three points x, y, '
                                        'z satisfy x + y + z = 0 (mod 3).',
                            'intro_es': 'Checamos si un conjunto es un cap set probando si cualquier grupo '
                                        'de tres puntos x, y, z cumple x + y + z = 0 (mod 3).',
                            'step1_label_en': 'Step 1 · Full Example (Checking a Line)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Checando una Línea)',
                            'step1_body_en': 'Points: x=(0,0), y=(0,1), z=(0,2). Sum: (0+0+0, 0+1+2) = (0, '
                                             '3). Since 3 ≡ 0 (mod 3), the result is (0,0). This is a line; '
                                             'the set is NOT a cap set.',
                            'step1_body_es': 'Puntos: x=(0,0), y=(0,1), z=(0,2). Suma: (0+0+0, 0+1+2) = (0, '
                                             '3). Como 3 ≡ 0 (mod 3), el resultado es (0,0). Esto es una '
                                             'línea; el conjunto NO es un cap set.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Checking a Non-Line)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Checando una No-Línea)',
                            'step2_body_en': 'Points: x=(0,0), y=(1,0), z=(1,1). Sum: (0+1+1, 0+0+1) = (2, '
                                             '1). Since (2,1) ≠ (0,0), these three points do not form a '
                                             'line.',
                            'step2_body_es': 'Puntos: x=(0,0), y=(1,0), z=(1,1). Suma: (0+1+1, 0+0+1) = (2, '
                                             '1). Como (2,1) ≠ (0,0), estos tres puntos no forman una línea.',
                            'step3_label_en': 'Step 3 · Your Turn (Test the Constraint)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Prueba la Restricción)',
                            'step3_question_en': 'If you have points x=(0,0) and y=(1,0), which point z '
                                                 'would complete a line and break the cap set property?',
                            'step3_question_es': 'Si tienes los puntos x=(0,0) y y=(1,0), ¿qué punto z '
                                                 'completaría una línea y rompería la propiedad de cap set?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'z = (2,0)',
                                               'label_es': 'z = (2,0)',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'z = (1,1)',
                                               'label_es': 'z = (1,1)',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'z = (0,1)',
                                               'label_es': 'z = (0,1)',
                                               'correct': False}],
                            'step3_explain_en': 'For x=(0,0) and y=(1,0), the sum x + y + z = (0+1+z₁, '
                                                '0+0+z₁). For this to equal (0,0) mod 3, z₁ must be 2 and z₂ '
                                                'must be 0.',
                            'step3_explain_es': 'Para x=(0,0) y y=(1,0), la suma x + y + z = (0+1+z₁, '
                                                '0+0+z₂). Para que esto sea (0,0) mod 3, z₁ debe ser 2 y z₂ '
                                                'debe ser 0.'},
         'micro_checks': [{'id': 'm03-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'If you use the 1969 Strassen method for 4×4 complex matrix '
                                          'multiplication instead of the AlphaEvolve result, how many scalar '
                                          'products are required?',
                           'question_es': 'Si usas el método de Strassen de 1969 para la multiplicación de '
                                          'matrices complejas de 4×4 en lugar del resultado de AlphaEvolve, '
                                          '¿cuántos productos escalares se requieren?',
                           'choices': [{'id': 'a',
                                        'label_en': '46 products',
                                        'label_es': '46 productos',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': '48 products',
                                        'label_es': '48 productos',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '49 products',
                                        'label_es': '49 productos',
                                        'correct': True}],
                           'explain_en': 'The folio states that AlphaEvolve reported 48 products, which is '
                                         'an improvement over the 49 products from Strassen (1969).',
                           'explain_es': 'El folio indica que AlphaEvolve reportó 48 productos, lo cual es '
                                         'una mejora frente a los 49 productos de Strassen (1969).'},
                          {'id': 'm03-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which of these values represents the reported size of the cap set '
                                          'in F₃⁸ found by FunSearch?',
                           'question_es': '¿Cuál de estos valores representa el tamaño reportado del cap set '
                                          'en F₃⁸ encontrado por FunSearch?',
                           'choices': [{'id': 'a',
                                        'label_en': '512 points',
                                        'label_es': '512 puntos',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '20 points',
                                        'label_es': '20 puntos',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '6,561 points',
                                        'label_es': '6,561 puntos',
                                        'correct': False}],
                           'explain_en': 'FunSearch (Romera-Paredes et al. 2023) evolved priority functions '
                                         'to construct a 512-point cap set in F₃⁸.',
                           'explain_es': 'FunSearch (Romera-Paredes et al. 2023) evolucionó funciones de '
                                         'prioridad para construir un cap set de 512 puntos en F₃⁸.'}]},
 'm04': {'slug': 'm04',
         'folio_id': 'M.04',
         'poe': {'kicker_en': 'Predict Before You Play · Entropy Bounds',
                 'kicker_es': 'Predice Antes de Jugar · Límites de Entropía',
                 'question_en': 'If you pick a subset A in F₂ⁿ that is a perfect affine coset, what happens '
                                'to the Ruzsa entropic distance d_R(U_A, U_A)?',
                 'question_es': 'Si eliges un subconjunto A en F₂ⁿ que sea un coset afín perfecto, ¿qué pasa '
                                'con la distancia entrópica de Ruzsa d_R(U_A, U_A)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It reaches the maximum value of log₂ K',
                              'label_es': 'Alcanza el valor máximo de log₂ K',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It equals exactly 0',
                              'label_es': 'Es exactamente 0',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It exceeds the coset ceiling of 2·K¹²',
                              'label_es': 'Supera el techo de cosets de 2·K¹²',
                              'correct': False}],
                 'explain_en': 'In F₂ⁿ, the Ruzsa distance d_R(U_A, U_A) equals 0 if and only if A is an '
                               'affine coset. For any other subset where K > 1, the distance remains '
                               'strictly positive.',
                 'explain_es': 'En F₂ⁿ, la distancia de Ruzsa d_R(U_A, U_A) es 0 si y solo si A es un coset '
                               'afín. Para cualquier otro subconjunto donde K > 1, la distancia es '
                               'estrictamente positiva.',
                 'try_cta_en': 'Try building a small cluster in the playground to see how the doubling '
                               'constant K affects the entropy bound.',
                 'try_cta_es': 'Intenta armar un grupo pequeño en el simulador para ver cómo la constante de '
                               'duplicación K afecta el límite de entropía.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Entropy Bound',
                            'title_es': 'Calcula el Límite de Entropía',
                            'intro_en': 'We use the relation d_R(U_A, U_A) < log₂ K to find the upper bound '
                                        'of entropic distance.',
                            'intro_es': 'Usamos la relación d_R(U_A, U_A) < log₂ K para encontrar el límite '
                                        'superior de la distancia entrópica.',
                            'step1_label_en': 'Step 1 · Full Example (K = 2.0)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (K = 2.0)',
                            'step1_body_en': 'If |A| = 8 and |A + A| = 16, then K = 16 / 8 = 2.0. The '
                                             'entropy bound is log₂(2.0) = 1.0 bit.',
                            'step1_body_es': 'Si |A| = 8 y |A + A| = 16, entonces K = 16 / 8 = 2.0. El '
                                             'límite de entropía es log₂(2.0) = 1.0 bit.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (K = 4.0)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (K = 4.0)',
                            'step2_body_en': 'If |A| = 10 and |A + A| = 40, then K = 40 / 10 = 4.0. The '
                                             'entropy bound is log₂(4.0) = 2.0 bits.',
                            'step2_body_es': 'Si |A| = 10 y |A + A| = 40, entonces K = 40 / 10 = 4.0. El '
                                             'límite de entropía es log₂(4.0) = 2.0 bits.',
                            'step3_label_en': 'Step 3 · Your Turn (K = 1.0)',
                            'step3_label_es': 'Paso 3 · Tu Turno (K = 1.0)',
                            'step3_question_en': 'If A is an affine coset such that |A| = 16 and |A + A| = '
                                                 '16, what is the value of d_R(U_A, U_A)?',
                            'step3_question_es': 'Si A es un coset afín tal que |A| = 16 y |A + A| = 16, '
                                                 '¿cuál es el valor de d_R(U_A, U_A)?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0 bits',
                                               'label_es': '0 bits',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '1 bit',
                                               'label_es': '1 bit',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'log₂(16) bits',
                                               'label_es': 'log₂(16) bits',
                                               'correct': False}],
                            'step3_explain_en': 'When |A + A| = |A|, the doubling constant K is 1. For '
                                                'affine cosets, the Ruzsa distance d_R is exactly 0.',
                            'step3_explain_es': 'Cuando |A + A| = |A|, la constante de duplicación K es 1. '
                                                'Para los cosets afines, la distancia de Ruzsa d_R es '
                                                'exactamente 0.'},
         'micro_checks': [{'id': 'm04-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the Marton–PFR coset ceiling if the doubling '
                                          'constant K increases from 2.0 to 3.0?',
                           'question_es': '¿Qué pasa con el techo de cosets de Marton–PFR si la constante de '
                                          'duplicación K sube de 2.0 a 3.0?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It remains fixed at 307 cosets',
                                        'label_es': 'Se queda fijo en 307 cosets',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It increases polynomially according to 2·K¹²',
                                        'label_es': 'Aumenta polinomialmente según 2·K¹²',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It decreases because the set becomes more scattered',
                                        'label_es': 'Disminuye porque el conjunto se vuelve más disperso',
                                        'correct': False}],
                           'explain_en': 'The coset ceiling is defined as ⌊2·K¹²⌋ (or 2·K¹¹ via Liao), '
                                         'meaning it grows rapidly as K increases.',
                           'explain_es': 'El techo de cosets se define como ⌊2·K¹²⌋ (o 2·K¹¹ vía Liao), lo '
                                         'que significa que crece rápidamente conforme aumenta K.'},
                          {'id': 'm04-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'How many ordered pairs of magma laws are tracked in the '
                                          'Equational Theories project?',
                           'question_es': '¿Cuántos pares ordenados de leyes de magma se rastrean en el '
                                          'proyecto de Equational Theories?',
                           'choices': [{'id': 'a',
                                        'label_en': '22,028,942',
                                        'label_es': '22,028,942',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': '65,535',
                                        'label_es': '65,535',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': '4,694',
                                        'label_es': '4,694',
                                        'correct': False}],
                           'explain_en': 'The project tracks 4,694 laws, resulting in 4,694 × 4,693 = '
                                         '22,028,942 ordered pairs.',
                           'explain_es': 'El proyecto rastrea 4,694 leyes, lo que resulta en 4,694 × 4,693 = '
                                         '22,028,942 pares ordenados.'}]},
 'm05': {'slug': 'm05',
         'folio_id': 'M.05',
         'poe': {'kicker_en': 'Predict Before You Play · Neural Bridge',
                 'kicker_es': 'Predice Antes de Jugar · Puente Neural',
                 'question_en': 'If the symbolic DD+AR engine reaches a fixed-point closure but the proof is '
                                'still not complete, what is the next step in the AlphaGeometry process?',
                 'question_es': 'Si el motor simbólico DD+AR llega a un cierre de punto fijo pero la '
                                'demostración sigue incompleta, ¿cuál es el siguiente paso en el proceso de '
                                'AlphaGeometry?',
                 'choices': [{'id': 'a',
                              'label_en': 'Restart the premise graph encoding from Stage 1',
                              'label_es': 'Reiniciar la codificación del grafo de premisas desde la Etapa 1',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'Invoke the neural model to propose an auxiliary construction',
                              'label_es': 'Invocar el modelo neural para proponer una construcción auxiliar',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'Immediately apply the Cayley-Menger determinant check',
                              'label_es': 'Aplicar inmediatamente la verificación del determinante de '
                                          'Cayley-Menger',
                              'correct': False}],
                 'explain_en': 'Stage 3 specifically uses a neural model to propose missing auxiliary points '
                               'or circles that bridge disconnected deductive components when symbolic rules '
                               'saturate.',
                 'explain_es': 'La Etapa 3 usa específicamente un modelo neural para proponer puntos o '
                               'círculos auxiliares que conecten componentes deductivos aislados cuando las '
                               'reglas simbólicas se saturan.',
                 'try_cta_en': 'Try adding a helper line in the playground to see how it unlocks new '
                               'invariants.',
                 'try_cta_es': 'Prueba agregando una línea auxiliar en el simulador para ver cómo desbloquea '
                               'nuevos invariantes.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Unlocking Deductive Closure',
                            'title_es': 'Desbloqueando el Cierre Deductivo',
                            'intro_en': 'This example shows how adding an auxiliary anchor increases the '
                                        'number of known invariants via the DD+AR engine.',
                            'intro_es': 'Este ejemplo muestra cómo añadir un anclaje auxiliar aumenta el '
                                        'número de invariantes conocidos mediante el motor DD+AR.',
                            'step1_label_en': 'Step 1 · Full Example (Initial State)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Estado Inicial)',
                            'step1_body_en': 'The system starts with a premise graph G_0. The DD+AR engine '
                                             'runs and finds 14 invariants. The proof is stuck because no '
                                             'more symbolic rules apply.',
                            'step1_body_es': 'El sistema comienza con un grafo de premisas G_0. El motor '
                                             'DD+AR se ejecuta y encuentra 14 invariantes. La demostración '
                                             'se traba porque ya no aplican más reglas simbólicas.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Neural Intervention)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Intervención Neural)',
                            'step2_body_en': 'The neural model proposes an auxiliary point (k_aux = 1). This '
                                             'new point is added to the graph. Now, the DD+AR engine runs '
                                             'again and the invariants jump from 14 to 47.',
                            'step2_body_es': 'El modelo neural propone un punto auxiliar (k_aux = 1). Este '
                                             'nuevo punto se añade al grafo. Ahora, el motor DD+AR se '
                                             'ejecuta de nuevo y los invariantes saltan de 14 a 47.',
                            'step3_label_en': 'Step 3 · Your Turn (Scaling Depth)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Escalando la Profundidad)',
                            'step3_question_en': 'If you increase the Auxiliary Construction Depth (k_aux) '
                                                 'from 1 to 3, what is the most likely effect on the '
                                                 'Deductive Closure Gain?',
                            'step3_question_es': 'Si aumentas la Profundidad de Construcción Auxiliar '
                                                 '(k_aux) de 1 a 3, ¿cuál es el efecto más probable en la '
                                                 'Ganancia de Cierre Deductivo?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'It allows the DD+AR engine to find more '
                                                           'invariants by bridging more gaps',
                                               'label_es': 'Permite que el motor DD+AR encuentre más '
                                                           'invariantes al cerrar más brechas',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'It reduces the solve rate because the graph '
                                                           'becomes too dense',
                                               'label_es': 'Reduce la tasa de resolución porque el grafo se '
                                                           'vuelve demasiado denso',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'It forces the Cayley-Menger determinant to '
                                                           'become non-zero',
                                               'label_es': 'Fuerza a que el determinante de Cayley-Menger '
                                                           'sea distinto de cero',
                                               'correct': False}],
                            'step3_explain_en': 'Increasing k_aux provides more potential anchors for the '
                                                'symbolic engine to connect disconnected components, '
                                                'potentially increasing the total number of discovered '
                                                'invariants.',
                            'step3_explain_es': 'Aumentar k_aux proporciona más anclajes potenciales para '
                                                'que el motor simbólico conecte componentes aislados, '
                                                'incrementando potencialmente el total de invariantes '
                                                'descubiertos.'},
         'micro_checks': [{'id': 'm05-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if the system invokes the neural auxiliary proposal '
                                          'before saturating the symbolic DD+AR engine?',
                           'question_es': '¿Qué pasa si el sistema invoca la propuesta neural auxiliar antes '
                                          'de saturar el motor simbólico DD+AR?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The proof is solved faster',
                                        'label_es': 'La demostración se resuelve más rápido',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The Cayley-Menger check is bypassed',
                                        'label_es': 'Se omite la verificación de Cayley-Menger',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It violates the rule to saturate forward symbolic '
                                                    'deduction first',
                                        'label_es': 'Viola la regla de saturar primero la deducción '
                                                    'simbólica hacia adelante',
                                        'correct': True}],
                           'explain_en': 'The governing rules state that the system must saturate forward '
                                         'symbolic deduction and linear algebraic chasing before invoking '
                                         'neural auxiliary proposals.',
                           'explain_es': 'Las reglas gobernantes establecen que el sistema debe saturar la '
                                         'deducción simbólica y el rastreo algebraico lineal antes de '
                                         'invocar las propuestas neurales auxiliares.'},
                          {'id': 'm05-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the context of the rigidity condition for five points in 3D '
                                          'space, what value must the Cayley-Menger determinant det(B_5) '
                                          'take?',
                           'question_es': 'En el contexto de la condición de rigidez para cinco puntos en el '
                                          'espacio 3D, ¿qué valor debe tomar el determinante de '
                                          'Cayley-Menger det(B_5)?',
                           'choices': [{'id': 'a', 'label_en': '0', 'label_es': '0', 'correct': True},
                                       {'id': 'b', 'label_en': '1', 'label_es': '1', 'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The value of the constraint graph density α',
                                        'label_es': 'El valor de la densidad del grafo de restricciones α',
                                        'correct': False}],
                           'explain_en': 'For five points to exist in 3D Euclidean space, the Cayley-Menger '
                                         'determinant det(B_5) must equal 0.',
                           'explain_es': 'Para que cinco puntos existan en el espacio euclidiano 3D, el '
                                         'determinante de Cayley-Menger det(B_5) debe ser igual a 0.'}]},
 'm06': {'slug': 'm06',
         'folio_id': 'M.06',
         'poe': {'kicker_en': 'Predict Before You Play · Probability Decay',
                 'kicker_es': 'Predice Antes de Jugar · Decaimiento de Probabilidad',
                 'question_en': 'If a reasoning chain has 20 steps and each individual step has a '
                                'probability of 0.9566 of being correct, what is the total validity of the '
                                'entire chain?',
                 'question_es': 'Si una cadena de razonamiento tiene 20 pasos y cada paso individual tiene '
                                'una probabilidad de 0.9566 de ser correcto, ¿cuál es la validez total de '
                                'toda la cadena?',
                 'choices': [{'id': 'a',
                              'label_en': 'It remains at 95.66%',
                              'label_es': 'Se mantiene en 95.66%',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It drops to approximately 41.2%',
                              'label_es': 'Baja a aproximadamente 41.2%',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It increases to 100% due to averaging',
                              'label_es': 'Sube al 100% por el promedio',
                              'correct': False}],
                 'explain_en': 'The total validity is the product of per-step probabilities. For 20 steps at '
                               '0.9566, the calculation 0.9566²⁰ results in approximately 41.2%.',
                 'explain_es': 'La validez total es el producto de las probabilidades de cada paso. Para 20 '
                               'pasos con 0.9566, el cálculo 0.9566²⁰ resulta en aproximadamente 41.2%.',
                 'try_cta_en': 'Test how step-level probabilities impact total chain validity in the '
                               'simulator below.',
                 'try_cta_es': 'Prueba cómo las probabilidades por paso afectan la validez total de la '
                               'cadena en el simulador de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Chain Validity',
                            'title_es': 'Calcula la Validez de la Cadena',
                            'intro_en': 'The total validity of a reasoning chain is the product of the '
                                        'probabilities of its individual steps.',
                            'intro_es': 'La validez total de una cadena de razonamiento es el producto de '
                                        'las probabilidades de sus pasos individuales.',
                            'step1_label_en': 'Step 1 · Full Example (High Precision)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Alta Precisión)',
                            'step1_body_en': 'For a 20-step chain where each step has a probability of '
                                             '0.99723, the total validity is 0.99723²⁰ ≈ 94.6%.',
                            'step1_body_es': 'Para una cadena de 20 pasos donde cada paso tiene una '
                                             'probabilidad de 0.99723, la validez total es 0.99723²⁰ ≈ '
                                             '94.6%.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Lower Precision)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Menor Precisión)',
                            'step2_body_en': 'For a 20-step chain where each step has a probability of '
                                             '0.9566, the total validity is 0.9566²⁰ ≈ 41.2%.',
                            'step2_body_es': 'Para una cadena de 20 pasos donde cada paso tiene una '
                                             'probabilidad de 0.9566, la validez total es 0.9566²⁰ ≈ 41.2%.',
                            'step3_label_en': 'Step 3 · Your Turn (Reasoning Check)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Chequeo de Razonamiento)',
                            'step3_question_en': 'If you have a 20-step chain and the per-step probability '
                                                 'is 0.9566, what is the resulting total validity?',
                            'step3_question_es': 'Si tienes una cadena de 20 pasos y la probabilidad por '
                                                 'paso es 0.9566, ¿cuál es la validez total resultante?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '41.2%',
                                               'label_es': '41.2%',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '94.6%',
                                               'label_es': '94.6%',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '95.66%',
                                               'label_es': '95.66%',
                                               'correct': False}],
                            'step3_explain_en': 'The validity of a 20-step chain with a per-step probability '
                                                'of 0.9566 is calculated as 0.9566 to the power of 20, which '
                                                'equals 41.2%.',
                            'step3_explain_es': 'La validez de una cadena de 20 pasos con una probabilidad '
                                                'de 0.9566 por paso se calcula como 0.9566 elevado a la 20, '
                                                'lo que da 41.2%.'},
         'micro_checks': [{'id': 'm06-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the performance on the MATH dataset if you switch '
                                          'from process supervision to outcome supervision?',
                           'question_es': '¿Qué pasa con el desempeño en el conjunto de datos MATH si '
                                          'cambias la supervisión de proceso por la supervisión de '
                                          'resultado?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Performance increases',
                                        'label_es': 'El desempeño aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'Performance remains identical',
                                        'label_es': 'El desempeño se mantiene idéntico',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Performance significantly decreases',
                                        'label_es': 'El desempeño disminuye significativamente',
                                        'correct': True}],
                           'explain_en': 'Lightman et al. report that process supervision significantly '
                                         'outperformed outcome supervision on problems from the MATH '
                                         'dataset.',
                           'explain_es': 'Lightman et al. reportan que la supervisión de proceso superó '
                                         'significativamente a la supervisión de resultado en problemas del '
                                         'conjunto de datos MATH.'},
                          {'id': 'm06-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Does the asymptotic bound O(n³ / 2^{Ω(√log n)}) guarantee a '
                                          'practical speedup for a specific value of n?',
                           'question_es': '¿El límite asintótico O(n³ / 2^{Ω(√log n)}) garantiza una mejora '
                                          'de velocidad práctica para un valor específico de n?',
                           'choices': [{'id': 'a',
                                        'label_en': 'No, it is an asymptotic result with an unspecified '
                                                    'constant',
                                        'label_es': 'No, es un resultado asintótico con una constante no '
                                                    'especificada',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Yes, it guarantees a 2x speedup for n = 4,096',
                                        'label_es': 'Sí, garantiza una mejora de 2x para n = 4,096',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Yes, it refutes the ETH for all n',
                                        'label_es': 'Sí, refuta la ETH para todos los n',
                                        'correct': False}],
                           'explain_en': 'The bound is an asymptotic result with an unspecified constant, '
                                         'meaning no specific speedup at a given n follows from it.',
                           'explain_es': 'El límite es un resultado asintótico con una constante no '
                                         'especificada, por lo que no se puede deducir una mejora de '
                                         'velocidad para un n concreto.'}]},
 'm07': {'slug': 'm07',
         'folio_id': 'M.07',
         'poe': {'kicker_en': 'Predict Before You Play · Energy Strategy',
                 'kicker_es': 'Predice Antes de Jugar · Estrategia Energética',
                 'question_en': 'If you switch from a naive fixed-power clipping strategy to the optimal '
                                'taper model, what is the predicted effect on the lap time?',
                 'question_es': 'Si cambias una estrategia de recorte de potencia fija (clipping ingenuo) '
                                'por el modelo de reducción gradual (taper), ¿cuál es el efecto predicho en '
                                'el tiempo de vuelta?',
                 'choices': [{'id': 'a',
                              'label_en': 'The lap time increases by 0.42 s',
                              'label_es': 'El tiempo de vuelta aumenta 0.42 s',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The lap time decreases by 0.42 s',
                              'label_es': 'El tiempo de vuelta disminuye 0.42 s',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'There is no change in lap time',
                              'label_es': 'No hay ningún cambio en el tiempo de vuelta',
                              'correct': False}],
                 'explain_en': 'The illustrative model shows a straight-line lap gain of −0.42 s when using '
                               'the optimal taper compared to naive clipping.',
                 'explain_es': 'El modelo ilustrativo muestra una ganancia de −0.42 s en el tiempo de vuelta '
                               'al usar la reducción gradual (taper) en comparación con el recorte ingenuo.',
                 'try_cta_en': 'Test this energy pacing in the simulator below.',
                 'try_cta_es': 'Prueba este ritmo energético en el simulador de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Analyze Energy Deployment',
                            'title_es': 'Analiza el Despliegue de Energía',
                            'intro_en': 'This example uses the Hamiltonian relation to balance a 4.0 MJ '
                                        'energy budget against a 350 kW power ceiling.',
                            'intro_es': 'Este ejemplo usa la relación del Hamiltoniano para balancear un '
                                        'presupuesto de 4.0 MJ frente a un límite de potencia de 350 kW.',
                            'step1_label_en': 'Step 1 · Full Example (Energy Budget)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Presupuesto Energético)',
                            'step1_body_en': 'To minimize lap time with a finite battery, we assume a total '
                                             'energy budget ΔE_lap = 4.0 MJ. If the MGU-K deploys at a '
                                             'constant P_k = 350 kW, the energy is exhausted quickly, '
                                             'potentially leaving the car without boost for the rest of the '
                                             'lap.',
                            'step1_body_es': 'Para minimizar el tiempo de vuelta con una batería finita, '
                                             'asumimos un presupuesto total ΔE_lap = 4.0 MJ. Si el MGU-K '
                                             'despliega a una potencia constante P_k = 350 kW, la energía se '
                                             'agota rápido, dejando al coche sin boost el resto de la '
                                             'vuelta.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Taper Transition)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Transición de Taper)',
                            'step2_body_en': 'Instead of clipping, the model introduces a taper. The '
                                             'transition occurs at the optimal taper velocity v_switch = '
                                             '298.4 km/h. At this point, the power P_k begins to reduce '
                                             'gradually rather than dropping abruptly, optimizing the '
                                             'trade-off between acceleration and energy remaining.',
                            'step2_body_es': 'En lugar de un recorte brusco, el modelo introduce una '
                                             'reducción gradual (taper). La transición ocurre a la velocidad '
                                             'v_switch = 298.4 km/h. En este punto, la potencia P_k empieza '
                                             'a bajar gradualmente para optimizar el balance entre '
                                             'aceleración y energía restante.',
                            'step3_label_en': 'Step 3 · Your Turn (Model Gain)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Ganancia del Modelo)',
                            'step3_question_en': 'Based on the transition from naive clipping to the optimal '
                                                 'taper described in Steps 1 and 2, what is the resulting '
                                                 'illustrative lap time gain?',
                            'step3_question_es': 'Basándote en la transición del recorte ingenuo a la '
                                                 'reducción gradual descrita en los Pasos 1 y 2, ¿cuál es la '
                                                 'ganancia ilustrativa en el tiempo de vuelta?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '−0.42 s',
                                               'label_es': '−0.42 s',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': '0.82%',
                                               'label_es': '0.82%',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '4.0 MJ',
                                               'label_es': '4.0 MJ',
                                               'correct': False}],
                            'step3_explain_en': 'The illustrative figures in the folio specify a '
                                                'straight-line lap gain of −0.42 s when using the taper '
                                                'model over naive clipping.',
                            'step3_explain_es': 'Las cifras ilustrativas del folio especifican una ganancia '
                                                'de −0.42 s en el tiempo de vuelta al usar el modelo de '
                                                'taper sobre el recorte ingenuo.'},
         'micro_checks': [{'id': 'm07-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': "What happens to the model's assumptions if the energy budget "
                                          'ΔE_lap is exceeded during the lap?',
                           'question_es': '¿Qué pasa con las suposiciones del modelo si se excede el '
                                          'presupuesto de energía ΔE_lap durante la vuelta?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The FNO error decreases',
                                        'label_es': 'El error del FNO disminuye',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The taper velocity v_switch increases',
                                        'label_es': 'La velocidad de taper v_switch aumenta',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The interior battery arc constraint is violated',
                                        'label_es': 'Se viola la restricción del arco interior de la batería',
                                        'correct': True}],
                           'explain_en': 'The model assumes a finite battery budget (4.0 MJ); exceeding this '
                                         'violates the boundary conditions of the optimal control problem.',
                           'explain_es': 'El modelo asume un presupuesto de batería finito (4.0 MJ); '
                                         'excederlo viola las condiciones de frontera del problema de '
                                         'control óptimo.'},
                          {'id': 'm07-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the proposed FNO surrogate, what is the effect of reducing the '
                                          'number of spectral modes (k_max)?',
                           'question_es': 'En el sustituto FNO propuesto, ¿cuál es el efecto de reducir el '
                                          'número de modos espectrales (k_max)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It increases the MGU-K peak power',
                                        'label_es': 'Aumenta la potencia pico del MGU-K',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It increases the operator error',
                                        'label_es': 'Aumenta el error del operador',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It eliminates the need for the Hamiltonian',
                                        'label_es': 'Elimina la necesidad del Hamiltoniano',
                                        'correct': False}],
                           'explain_en': 'The FNO uses k_max modes to represent the flow field; fewer modes '
                                         'result in a coarser approximation and higher operator error.',
                           'explain_es': 'El FNO usa k_max modos para representar el campo de flujo; menos '
                                         'modos resultan en una aproximación más gruesa y un mayor error del '
                                         'operador.'}]},
 'm08': {'slug': 'm08',
         'folio_id': 'M.08',
         'poe': {'kicker_en': 'Predict Before You Play · Hue Paths',
                 'kicker_es': 'Predice Antes de Jugar · Rutas de Matiz',
                 'question_en': 'If you move between two colors using a straight digital line (a flat chord) '
                                "instead of the model's curved geodesic, what happens to the perceived hue "
                                'shift?',
                 'question_es': 'Si te mueves entre dos colores usando una línea digital recta (una cuerda '
                                'plana) en lugar de la geodésica curva del modelo, ¿qué pasa con el cambio '
                                'de matiz percibido?',
                 'choices': [{'id': 'a',
                              'label_en': 'The hue shift is eliminated completely.',
                              'label_es': 'El cambio de matiz desaparece por completo.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'There is a model shift (+9.40° at t = 0.50).',
                              'label_es': 'Hay un desplazamiento en el modelo (+9.40° en t = 0.50).',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The path becomes perfectly linear in 3D space.',
                              'label_es': 'La ruta se vuelve perfectamente lineal en el espacio 3D.',
                              'correct': False}],
                 'explain_en': 'At t = 0.50, the flat chord shifts chromaticity angle by +9.40° relative to '
                               'the c_k = 0 log-geodesic model—a model property, not a proof about human '
                               'vision.',
                 'explain_es': 'En t = 0.50, la cuerda plana desplaza el ángulo cromático +9.40° frente al '
                               'modelo log-geodésico (c_k = 0), una propiedad del modelo y no una prueba '
                               'sobre la visión humana.',
                 'try_cta_en': 'Drag across MacAdam ellipses in the playground below, or scrub t_geo and '
                               'T_illum in the Deep Lab drawer.',
                 'try_cta_es': 'Arrastra en las elipses de MacAdam abajo, o mueve t_geo y T_illum en el '
                               'cajón del Laboratorio Profundo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Log-Geodesic Midpoint',
                            'title_es': 'Calcula el Punto Medio de la Geodésica Logarítmica',
                            'intro_en': 'We use the relation x^k(t) = x^k(0)^(1−t) x^k(1)^t to find the '
                                        'perceived midpoint (t = 0.5) between two signal intensities.',
                            'intro_es': 'Usamos la relación x^k(t) = x^k(0)^(1−t) x^k(1)^t para encontrar el '
                                        'punto medio percibido (t = 0.5) entre dos intensidades de señal.',
                            'step1_label_en': 'Step 1 · Full Example (t = 0.5)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (t = 0.5)',
                            'step1_body_en': 'Given x(0) = 10 and x(1) = 20. At t = 0.5: x(0.5) = 10^(1−0.5) '
                                             '× 20^(0.5) = 10^0.5 × 20^0.5 = √200 ≈ 14.14.',
                            'step1_body_es': 'Si x(0) = 10 y x(1) = 20. Para t = 0.5: x(0.5) = 10^(1−0.5) × '
                                             '20^(0.5) = 10^0.5 × 20^0.5 = √200 ≈ 14.14.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (t = 0.5)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (t = 0.5)',
                            'step2_body_en': 'Given x(0) = 2 and x(1) = 8. At t = 0.5: x(0.5) = 2^0.5 × '
                                             '8^0.5 = √(2 × 8) = √16 = 4.',
                            'step2_body_es': 'Si x(0) = 2 y x(1) = 8. Para t = 0.5: x(0.5) = 2^0.5 × 8^0.5 = '
                                             '√(2 × 8) = √16 = 4.',
                            'step3_label_en': 'Step 3 · Your Turn (t = 0.5)',
                            'step3_label_es': 'Paso 3 · Tu Turno (t = 0.5)',
                            'step3_question_en': 'If the signal starts at x(0) = 1 and ends at x(1) = 100, '
                                                 'what is the value at the midpoint t = 0.5?',
                            'step3_question_es': 'Si la señal comienza en x(0) = 1 y termina en x(1) = 100, '
                                                 '¿cuál es el valor en el punto medio t = 0.5?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '50',
                                               'label_es': '50',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '10',
                                               'label_es': '10',
                                               'correct': True},
                                              {'id': 'c',
                                               'label_en': '25',
                                               'label_es': '25',
                                               'correct': False}],
                            'step3_explain_en': 'The calculation is √(1 × 100) = √100 = 10. This geometric '
                                                'mean is the hallmark of the log-geodesic path.',
                            'step3_explain_es': 'El cálculo es √(1 × 100) = √100 = 10. Esta media geométrica '
                                                'es la característica principal de la ruta geodésica '
                                                'logarítmica.'},
         'micro_checks': [{'id': 'm08-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the accuracy of the Riemannian model when the '
                                          'color intervals become very large, according to Bujack et al. '
                                          '(2022)?',
                           'question_es': '¿Qué pasa con la precisión del modelo Riemanniano cuando los '
                                          'intervalos de color se vuelven muy grandes, según Bujack et al. '
                                          '(2022)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The model shows diminishing returns.',
                                        'label_es': 'El modelo muestra rendimientos decrecientes.',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The model becomes perfectly linear.',
                                        'label_es': 'El modelo se vuelve perfectamente lineal.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The geodesic arc length drops to zero.',
                                        'label_es': 'La longitud del arco geodésico cae a cero.',
                                        'correct': False}],
                           'explain_en': 'Bujack et al. (2022) show diminishing returns across large steps, '
                                         'so summing local Riemannian thresholds overestimates wide color '
                                         'differences.',
                           'explain_es': 'Bujack et al. (2022) muestran rendimientos decrecientes en pasos '
                                         'grandes, por lo que sumar umbrales riemannianos locales '
                                         'sobreestima diferencias amplias.'},
                          {'id': 'm08-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'In the model ds² = ∑ a_k (dx^k / x^k)², what is the specific '
                                          'condition applied to the Helmholtz self-light offsets (c_k)?',
                           'question_es': 'En el modelo ds² = ∑ a_k (dx^k / x^k)², ¿cuál es la condición '
                                          'específica aplicada a los offsets de luz propia de Helmholtz '
                                          '(c_k)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'They are set to the maximum value of 1.',
                                        'label_es': 'Se establecen en el valor máximo de 1.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'They vary based on the blackbody temperature.',
                                        'label_es': 'Varían según la temperatura del cuerpo negro.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'They are set to zero (c_k = 0).',
                                        'label_es': 'Se establecen en cero (c_k = 0).',
                                        'correct': True}],
                           'explain_en': 'The folio specifies that the Weber–Fechner model metric combines '
                                         "zero self-light offsets (c_k = 0) with Stiles's Fechner weights.",
                           'explain_es': 'El folio especifica que la métrica del modelo Weber–Fechner '
                                         'combina offsets de luz propia en cero (c_k = 0) con los pesos de '
                                         'Fechner de Stiles.'}]},
 'm09': {'slug': 'm09',
         'folio_id': 'M.09',
         'poe': {'kicker_en': 'Predict Before You Play · Entropic Blur',
                 'kicker_es': 'Predice Antes de Jugar · Desenfoque Entrópico',
                 'question_en': 'If you increase the Sinkhorn regularization parameter ε, how does the '
                                'transport plan π change?',
                 'question_es': 'Si aumentas el parámetro de regularización de Sinkhorn ε, ¿cómo cambia el '
                                'plan de transporte π?',
                 'choices': [{'id': 'a',
                              'label_en': 'It becomes a sharper, more deterministic matching',
                              'label_es': 'Se vuelve un emparejamiento más nítido y determinista',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It becomes more blurred, spreading mass across more targets',
                              'label_es': 'Se vuelve más borroso, distribuyendo la masa entre más objetivos',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains unchanged as long as the distance W₂² is fixed',
                              'label_es': 'Se mantiene sin cambios mientras la distancia W₂² sea fija',
                              'correct': False}],
                 'explain_en': 'The penalty ε KL(π || μ₀⊗μ₁) encourages the transport plan to be more '
                               'diffuse. Higher ε values result in the Sinkhorn spreads mentioned in the '
                               'playground prompt.',
                 'explain_es': 'La penalización ε KL(π || μ₀⊗μ₁) incentiva que el plan de transporte sea más '
                               'difuso. Valores más altos de ε generan los desenfoques de Sinkhorn '
                               'mencionados en el simulador.',
                 'try_cta_en': 'Adjust the ε slider in the playground to see the sharp matchings soften into '
                               'spreads.',
                 'try_cta_es': 'Mueve el deslizador de ε en el simulador para ver cómo los emparejamientos '
                               'nítidos se suavizan.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Analyze Geodesic Midpoints',
                            'title_es': 'Analiza los Puntos Medios de la Geodésica',
                            'intro_en': 'This example uses the Benamou–Brenier fluid formulation to identify '
                                        'state values at a specific transport time t.',
                            'intro_es': 'Este ejemplo usa la formulación de fluido de Benamou–Brenier para '
                                        'identificar valores de estado en un tiempo de transporte t '
                                        'específico.',
                            'step1_label_en': 'Step 1 · Full Example (Total Effort)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Esfuerzo Total)',
                            'step1_body_en': 'For the model Gaussian pair N(−1.05, 0.83²) and N(1.05, 1.47²), the '
                                             'full squared distance W₂² equals 2.10² + 0.64² = 4.8196 (≈ 4.82), '
                                             'twice the minimum fluid kinetic action ½W₂² transforming μ₀ into μ₁.',
                            'step1_body_es': 'Para el par gaussiano del modelo N(−1.05, 0.83²) y N(1.05, 1.47²), '
                                             'la distancia cuadrada total W₂² es 2.10² + 0.64² = 4.8196 (≈ 4.82), '
                                             'el doble de la acción cinética mínima ½W₂² que transforma μ₀ en μ₁.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Midpoint State)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Estado Medio)',
                            'step2_body_en': 'At the midpoint of the McCann geodesic (t = 0.50), the model '
                                             'shows a mean μ₀.₅ = 0.00 and a spread σ₀.₅ = 1.15.',
                            'step2_body_es': 'En el punto medio de la geodésica de McCann (t = 0.50), el '
                                             'modelo muestra una media μ₀.₅ = 0.00 y una dispersión σ₀.₅ = '
                                             '1.15.',
                            'step3_label_en': 'Step 3 · Your Turn (Value Retrieval)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Recuperación de Valor)',
                            'step3_question_en': 'Based on the provided model readouts, what is the spread σ '
                                                 'at the exact midpoint (t = 0.50) of the transport?',
                            'step3_question_es': 'Según los datos del modelo, ¿cuál es la dispersión σ en el '
                                                 'punto medio exacto (t = 0.50) del transporte?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '0.05',
                                               'label_es': '0.05',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '4.82',
                                               'label_es': '4.82',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '1.15',
                                               'label_es': '1.15',
                                               'correct': True}],
                            'step3_explain_en': 'The readout for the midpoint (t = 0.50) explicitly lists '
                                                'the spread σ₀.₅ as 1.15.',
                            'step3_explain_es': 'El indicador para el punto medio (t = 0.50) indica '
                                                'explícitamente que la dispersión σ₀.₅ es 1.15.'},
         'micro_checks': [{'id': 'm09-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens to the assertion T = ∇Φ if the source distribution '
                                          'μ₀ does NOT vanish on Lebesgue-null sets?',
                           'question_es': '¿Qué pasa con la afirmación T = ∇Φ si la distribución de origen '
                                          'μ₀ NO desaparece en los conjuntos nulos de Lebesgue?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The existence of the Brenier map T = ∇Φ is no longer '
                                                    'guaranteed',
                                        'label_es': 'Ya no se garantiza la existencia del mapa de Brenier T '
                                                    '= ∇Φ',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The squared distance W₂² automatically drops to 0',
                                        'label_es': 'La distancia cuadrada W₂² cae automáticamente a 0',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The Sinkhorn regularization ε must be set to exactly '
                                                    '0.05',
                                        'label_es': 'La regularización de Sinkhorn ε debe fijarse '
                                                    'exactamente en 0.05',
                                        'correct': False}],
                           'explain_en': "Brenier's Polar Factorization requires μ₀ to vanish on "
                                         'Lebesgue-null sets to ensure the transport map is the gradient of '
                                         'a convex function.',
                           'explain_es': 'La Factorización Polar de Brenier requiere que μ₀ desaparezca en '
                                         'los conjuntos nulos de Lebesgue para asegurar que el mapa de '
                                         'transporte sea el gradiente de una función convexa.'},
                          {'id': 'm09-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'When using Sinkhorn scaling, what is the order of the bias '
                                          'introduced by the regularization parameter ε?',
                           'question_es': 'Al usar el escalado de Sinkhorn, ¿cuál es el orden del sesgo '
                                          'introducido por el parámetro de regularización ε?',
                           'choices': [{'id': 'a', 'label_en': 'O(1)', 'label_es': 'O(1)', 'correct': False},
                                       {'id': 'b', 'label_en': 'O(ε)', 'label_es': 'O(ε)', 'correct': True},
                                       {'id': 'c',
                                        'label_en': 'O(ε²)',
                                        'label_es': 'O(ε²)',
                                        'correct': False}],
                           'explain_en': 'The entropic regularization introduces a bias of order O(ε) '
                                         'relative to the true optimal transport plan.',
                           'explain_es': 'La regularización entrópica introduce un sesgo de orden O(ε) '
                                         'respecto al plan de transporte óptimo real.'}]},
 'm10': {'slug': 'm10',
         'folio_id': 'M.10',
         'poe': {'kicker_en': 'Predict Before You Play · Topological Connectivity',
                 'kicker_es': 'Predice Antes de Jugar · Conectividad Topológica',
                 'question_en': 'If you increase the Simplicial Filtration Scale in the playground, what '
                                'happens to the Betti number β₀ (the number of connected components)?',
                 'question_es': 'Si aumentas la escala de filtración simplicial en el simulador, ¿qué pasa '
                                'con el número de Betti β₀ (la cantidad de componentes conectados)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases as more simplices are added',
                              'label_es': 'Aumenta conforme se agregan más símplices',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases as separate islands merge into one',
                              'label_es': 'Disminuye conforme las islas separadas se fusionan en una sola',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant regardless of the scale',
                              'label_es': 'Se mantiene constante sin importar la escala',
                              'correct': False}],
                 'explain_en': 'The Betti number β₀ counts separate connected components. As the filtration '
                               'scale increases, the distance threshold for connecting points grows, causing '
                               'separate components to merge and reducing the total count.',
                 'explain_es': 'El número de Betti β₀ cuenta los componentes conectados independientes. Al '
                               'aumentar la escala de filtración, el umbral de distancia para conectar '
                               'puntos crece, haciendo que los componentes se fusionen y disminuya el conteo '
                               'total.',
                 'try_cta_en': 'Try increasing the bubble radius in the playground to see β₀ drop as dots '
                               'merge.',
                 'try_cta_es': 'Prueba aumentando el radio de las burbujas en el simulador para ver cómo '
                               'baja β₀ mientras los puntos se fusionan.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Euler Characteristic',
                            'title_es': 'Calcula la Característica de Euler',
                            'intro_en': 'Using the relation χ = β₀ − β₁ + β₂ for the fixed 7-vertex '
                                        '2-skeleton model.',
                            'intro_es': 'Usando la relación χ = β₀ − β₁ + β₂ para el modelo fijo de '
                                        '2-esqueleto de 7 vértices.',
                            'step1_label_en': 'Step 1 · Full Example (Fixed Model)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Modelo Fijo)',
                            'step1_body_en': 'Given the benchmarks: β₀ = 1, β₁ = 3, and β₂ = 0. The '
                                             'calculation is χ = 1 − 3 + 0 = −2.',
                            'step1_body_es': 'Dados los parámetros: β₀ = 1, β₁ = 3 y β₂ = 0. El cálculo es χ '
                                             '= 1 − 3 + 0 = −2.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Modified Loop)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Ciclo Modificado)',
                            'step2_body_en': 'Imagine a different complex where β₀ = 1, β₁ = 1, and β₂ = 0. '
                                             'The calculation becomes χ = 1 − 1 + 0 = 0.',
                            'step2_body_es': 'Imagina un complejo diferente donde β₀ = 1, β₁ = 1 y β₂ = 0. '
                                             'El cálculo resulta en χ = 1 − 1 + 0 = 0.',
                            'step3_label_en': 'Step 3 · Your Turn (Increased Complexity)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Complejidad Aumentada)',
                            'step3_question_en': 'If a point cloud filtration results in β₀ = 1, β₁ = 5, and '
                                                 'β₂ = 0, what is the Euler characteristic χ?',
                            'step3_question_es': 'Si una filtración de nube de puntos resulta en β₀ = 1, β₁ '
                                                 '= 5 y β₂ = 0, ¿cuál es la característica de Euler χ?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'χ = −4',
                                               'label_es': 'χ = −4',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'χ = 6',
                                               'label_es': 'χ = 6',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'χ = −6',
                                               'label_es': 'χ = −6',
                                               'correct': False}],
                            'step3_explain_en': 'The calculation is 1 − 5 + 0 = −4.',
                            'step3_explain_es': 'El cálculo es 1 − 5 + 0 = −4.'},
         'micro_checks': [{'id': 'm10-c1',
                           'kicker_en': 'What Breaks If…? · Noise Thresholds',
                           'kicker_es': '¿Qué Se Rompe Si…? · Umbrales de Ruido',
                           'question_en': 'According to bottleneck stability, what happens to a persistence '
                                          'bar if its length (d_i − b_i) is less than or equal to 2δ?',
                           'question_es': 'Según la estabilidad de bottleneck, ¿qué pasa con una barra de '
                                          'persistencia si su longitud (d_i − b_i) es menor o igual a 2δ?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It becomes a permanent topological feature',
                                        'label_es': 'Se convierte en una característica topológica '
                                                    'permanente',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It is indistinguishable from noise and may vanish',
                                        'label_es': 'Es indistinguible del ruido y puede desaparecer',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'It forces β₀ to increase to 7',
                                        'label_es': 'Fuerza a que β₀ aumente a 7',
                                        'correct': False}],
                           'explain_en': 'Bars with length d_i − b_i ≤ 2δ are considered noise under the '
                                         'stability bound d_B(D(f), D(g)) ≤ ||f − g||_∞.',
                           'explain_es': 'Las barras con longitud d_i − b_i ≤ 2δ se consideran ruido bajo el '
                                         'límite de estabilidad d_B(D(f), D(g)) ≤ ||f − g||_∞.'},
                          {'id': 'm10-c2',
                           'kicker_en': 'What Breaks If…? · Model Boundaries',
                           'kicker_es': '¿Qué Se Rompe Si…? · Límites del Modelo',
                           'question_en': 'Can the illustrative values in this folio (e.g., the 116 nm death '
                                          'scale) be used to design a real-world clinical filter?',
                           'question_es': '¿Se pueden usar los valores ilustrativos de este folio (por '
                                          'ejemplo, la escala de muerte de 116 nm) para diseñar un filtro '
                                          'clínico real?',
                           'choices': [{'id': 'a',
                                        'label_en': 'No, this is an explanatory model, not a design method',
                                        'label_es': 'No, este es un modelo explicativo, no un método de '
                                                    'diseño',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Yes, provided the noise σ is set to 0.08',
                                        'label_es': 'Sí, siempre que el ruido σ se ajuste a 0.08',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Yes, but only for sandstone samples',
                                        'label_es': 'Sí, pero solo para muestras de arenisca',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that the numerical readouts are fixed '
                                         'illustrative text and the model is not a structural, hydrological, '
                                         'or clinical design method.',
                           'explain_es': 'El folio establece explícitamente que las lecturas numéricas son '
                                         'texto ilustrativo fijo y que el modelo no es un método de diseño '
                                         'estructural, hidrológico ni clínico.'}]},
 'm11': {'slug': 'm11',
         'folio_id': 'M.11',
         'poe': {'kicker_en': 'Predict Before You Play · Dimension vs Volume',
                 'kicker_es': 'Predice Antes de Jugar · Dimensión vs Volumen',
                 'question_en': 'If a Kakeya set in 3D can have a volume of zero (measure zero), what does '
                                'the Wang–Zahl preprint claim about its Hausdorff dimension?',
                 'question_es': 'Si un conjunto de Kakeya en 3D puede tener un volumen de cero (medida '
                                'cero), ¿qué afirma el preprint de Wang–Zahl sobre su dimensión de '
                                'Hausdorff?',
                 'choices': [{'id': 'a',
                              'label_en': 'It drops to 2',
                              'label_es': 'Baja a 2',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It remains 3',
                              'label_es': 'Se mantiene en 3',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It is exactly 2.5',
                              'label_es': 'Es exactamente 2.5',
                              'correct': False}],
                 'explain_en': 'The Wang–Zahl preprint states that every Kakeya set in three-dimensional '
                               'space has Hausdorff dimension three, regardless of its volume.',
                 'explain_es': 'El preprint de Wang–Zahl afirma que cada conjunto de Kakeya en el espacio '
                               'tridimensional tiene una dimensión de Hausdorff de tres, sin importar su '
                               'volumen.',
                 'try_cta_en': 'Test this intuition by exploring the needle rotations in the playground '
                               'below.',
                 'try_cta_es': 'Prueba esta intuición explorando las rotaciones de la aguja en el simulador '
                               'de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Compare Zero-Density Exponents',
                            'title_es': 'Compara los Exponentes de Densidad Cero',
                            'intro_en': 'We compare the Guth–Maynard bound to the Huxley bound for a '
                                        'specific abscissa σ = 0.75.',
                            'intro_es': 'Comparamos el límite de Guth–Maynard con el de Huxley para una '
                                        'abscisa específica σ = 0.75.',
                            'step1_label_en': 'Step 1 · Full Example (Guth–Maynard)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Guth–Maynard)',
                            'step1_body_en': 'Using the formula (30/13)(1 − σ): (30/13) × (1 − 0.75) ≈ '
                                             '2.3077 × 0.25 = 0.5769.',
                            'step1_body_es': 'Usando la fórmula (30/13)(1 − σ): (30/13) × (1 − 0.75) ≈ '
                                             '2.3077 × 0.25 = 0.5769.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Huxley)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Huxley)',
                            'step2_body_en': 'Using the formula (12/5)(1 − σ): (12/5) × (1 − 0.75) = 2.400 × '
                                             '0.25 = 0.6000.',
                            'step2_body_es': 'Usando la fórmula (12/5)(1 − σ): (12/5) × (1 − 0.75) = 2.400 × '
                                             '0.25 = 0.6000.',
                            'step3_label_en': 'Step 3 · Your Turn (Analysis)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Análisis)',
                            'step3_question_en': 'If σ increases to 0.80, which bound will produce the '
                                                 'smaller (tighter) exponent?',
                            'step3_question_es': 'Si σ sube a 0.80, ¿cuál de los dos límites producirá el '
                                                 'exponente más pequeño (más ajustado)?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Ingham',
                                               'label_es': 'Ingham',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'Huxley',
                                               'label_es': 'Huxley',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'Guth–Maynard',
                                               'label_es': 'Guth–Maynard',
                                               'correct': True}],
                            'step3_explain_en': 'Since 30/13 (≈ 2.3077) is smaller than 12/5 (2.400), the '
                                                'Guth–Maynard exponent (30/13)(1 − σ) will always be smaller '
                                                'than the Huxley exponent for any σ < 1.',
                            'step3_explain_es': 'Como 30/13 (≈ 2.3077) es menor que 12/5 (2.400), el '
                                                'exponente de Guth–Maynard (30/13)(1 − σ) siempre será menor '
                                                'que el de Huxley para cualquier σ < 1.'},
         'micro_checks': [{'id': 'm11-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'According to the folio, what is the length of the short intervals '
                                          'for primes deduced by Guth and Maynard?',
                           'question_es': 'Según el folio, ¿cuál es la longitud de los intervalos cortos '
                                          'para primos deducida por Guth y Maynard?',
                           'choices': [{'id': 'a',
                                        'label_en': 'x^(17/30 + o(1))',
                                        'label_es': 'x^(17/30 + o(1))',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'x^(12/5 + o(1))',
                                        'label_es': 'x^(12/5 + o(1))',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'x^(3/4 + o(1))',
                                        'label_es': 'x^(3/4 + o(1))',
                                        'correct': False}],
                           'explain_en': 'The Guth–Maynard abstract specifically deduces prime estimates in '
                                         'short intervals of length x^(17/30 + o(1)).',
                           'explain_es': 'El resumen de Guth–Maynard deduce específicamente estimaciones de '
                                         'primos en intervalos cortos de longitud x^(17/30 + o(1)).'},
                          {'id': 'm11-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'If you check the anthropics/formal-math README on 2026-11-14, '
                                          'will you find the Wang–Zahl preprint listed?',
                           'question_es': 'Si revisas el README de anthropics/formal-math el 14 de noviembre '
                                          'de 2026, ¿encontrarás el preprint de Wang–Zahl en la lista?',
                           'choices': [{'id': 'a', 'label_en': 'No', 'label_es': 'No', 'correct': True},
                                       {'id': 'b', 'label_en': 'Yes', 'label_es': 'Sí', 'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Only as a draft',
                                        'label_es': 'Solo como borrador',
                                        'correct': False}],
                           'explain_en': 'The folio explicitly states that neither the Wang–Zahl nor the '
                                         'Guth–Maynard work appears in the anthropics/formal-math README '
                                         'read on 2026-11-14.',
                           'explain_es': 'El folio indica explícitamente que ni el trabajo de Wang–Zahl ni '
                                         'el de Guth–Maynard aparecen en el README de anthropics/formal-math '
                                         'leído el 14-11-2026.'}]},
 'm13': {'slug': 'm13',
         'folio_id': 'M.13',
         'poe': {'kicker_en': 'Predict Before You Play · The Power of Blocks',
                 'kicker_es': 'Predice Antes de Jugar · El Poder de los Bloques',
                 'question_en': 'If you use a single symbol on a 5-symbol noisy dial, you can only pick 2 '
                                'safe signals. If you switch to 2-symbol blocks, how many non-confusable '
                                'signals can you send?',
                 'question_es': 'Si usas un solo símbolo en un dial ruidoso de 5 símbolos, solo puedes '
                                'elegir 2 señales seguras. Si cambias a bloques de 2 símbolos, ¿cuántas '
                                'señales sin confusiones puedes enviar?',
                 'choices': [{'id': 'a', 'label_en': '4 signals', 'label_es': '4 señales', 'correct': False},
                             {'id': 'b', 'label_en': '5 signals', 'label_es': '5 señales', 'correct': True},
                             {'id': 'c', 'label_en': '6 signals', 'label_es': '6 señales', 'correct': False}],
                 'explain_en': 'While α(C₅) = 2, the strong product C₅² allows for an independent set of 5 '
                               'pairs. This increases the rate to 5^(1/2) ≈ 2.236.',
                 'explain_es': 'Aunque α(C₅) = 2, el producto fuerte C₅² permite un conjunto independiente '
                               'de 5 pares. Esto eleva la tasa a 5^(1/2) ≈ 2.236.',
                 'try_cta_en': 'Try to find these 5 non-touching squares in the playground below.',
                 'try_cta_es': 'Intenta encontrar estos 5 cuadrados que no se tocan en el simulador de '
                               'abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Lovász Bound',
                            'title_es': 'Calcula el Límite de Lovász',
                            'intro_en': 'We use the odd-cycle formula ϑ(Cₙ) = n cos(π/n) / [1 + cos(π/n)] to '
                                        'find the upper bound of capacity.',
                            'intro_es': 'Usamos la fórmula de ciclos impares ϑ(Cₙ) = n cos(π/n) / [1 + '
                                        'cos(π/n)] para hallar el límite superior de la capacidad.',
                            'step1_label_en': 'Step 1 · Full Example (C₅)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (C₅)',
                            'step1_body_en': 'For n = 5: ϑ(C₅) = 5 cos(π/5) / [1 + cos(π/5)]. This '
                                             'simplifies exactly to √5 ≈ 2.236068.',
                            'step1_body_es': 'Para n = 5: ϑ(C₅) = 5 cos(π/5) / [1 + cos(π/5)]. Esto se '
                                             'simplifica exactamente a √5 ≈ 2.236068.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (C₇)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (C₇)',
                            'step2_body_en': 'For n = 7: ϑ(C₇) = 7 cos(π/7) / [1 + cos(π/7)]. Calculating '
                                             'the cosine values gives ϑ(C₇) ≈ 3.317667.',
                            'step2_body_es': 'Para n = 7: ϑ(C₇) = 7 cos(π/7) / [1 + cos(π/7)]. Al calcular '
                                             'los valores del coseno, obtenemos ϑ(C₇) ≈ 3.317667.',
                            'step3_label_en': 'Step 3 · Your Turn (The C₇ Gap)',
                            'step3_label_es': 'Paso 3 · Tu Turno (La Brecha de C₇)',
                            'step3_question_en': 'If the best known block code for C₇ gives a rate of '
                                                 '367^(1/5) ≈ 3.257866, and the Lovász bound is ≈ 3.317667, '
                                                 'is the exact value of Θ(C₇) known?',
                            'step3_question_es': 'Si el mejor código de bloque conocido para C₇ da una tasa '
                                                 'de 367^(1/5) ≈ 3.257866, y el límite de Lovász es ≈ '
                                                 '3.317667, ¿se conoce el valor exacto de Θ(C₇)?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'No, it remains OPEN',
                                               'label_es': 'No, sigue ABIERTO',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'Yes, it is exactly 3.317667',
                                               'label_es': 'Sí, es exactamente 3.317667',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'Yes, it is exactly 3.257866',
                                               'label_es': 'Sí, es exactamente 3.257866',
                                               'correct': False}],
                            'step3_explain_en': 'The capacity Θ(C₇) is trapped between the lower floor of '
                                                '3.257866 and the upper ceiling of 3.317667, but the exact '
                                                'value is not yet determined.',
                            'step3_explain_es': 'La capacidad Θ(C₇) está atrapada entre el piso inferior de '
                                                '3.257866 y el techo superior de 3.317667, pero el valor '
                                                'exacto aún no se ha determinado.'},
         'micro_checks': [{'id': 'm13-c1',
                           'kicker_en': 'What Breaks If…? · Product Choice',
                           'kicker_es': '¿Qué Se Rompe Si…? · Elección del Producto',
                           'question_en': 'What happens if you model block codes using the Cartesian box '
                                          'product instead of the Strong product G^k?',
                           'question_es': '¿Qué pasa si modelas los códigos de bloque usando el producto '
                                          'cartesiano en lugar del producto fuerte G^k?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The capacity increases',
                                        'label_es': 'La capacidad aumenta',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The result remains the same',
                                        'label_es': 'El resultado es el mismo',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It fails to capture symbol confusability across '
                                                    'coordinates',
                                        'label_es': 'No logra capturar la confusión de símbolos entre '
                                                    'coordenadas',
                                        'correct': True}],
                           'explain_en': 'The strong product is required because it accounts for '
                                         'simultaneous coordinate confusability, which the Cartesian product '
                                         'ignores.',
                           'explain_es': 'Se requiere el producto fuerte porque contabiliza la confusión '
                                         'simultánea de coordenadas, algo que el producto cartesiano '
                                         'ignora.'},
                          {'id': 'm13-c2',
                           'kicker_en': 'What Breaks If…? · The Theta Gap',
                           'kicker_es': '¿Qué Se Rompe Si…? · La Brecha Theta',
                           'question_en': 'Haemers showed that for the Schläfli complement S_bar, Θ(S_bar) ≤ '
                                          '7 while ϑ(S_bar) = 9. What does this prove about the Lovász '
                                          'sandwich?',
                           'question_es': 'Haemers demostró que para el complemento de Schläfli S_bar, '
                                          'Θ(S_bar) ≤ 7 mientras que ϑ(S_bar) = 9. ¿Qué prueba esto sobre el '
                                          'sándwich de Lovász?',
                           'choices': [{'id': 'a',
                                        'label_en': 'ϑ(G) is always equal to Θ(G)',
                                        'label_es': 'ϑ(G) siempre es igual a Θ(G)',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'ϑ(G) can be a strict upper bound, not always equal to '
                                                    'Θ(G)',
                                        'label_es': 'ϑ(G) puede ser un límite superior estricto, no siempre '
                                                    'es igual a Θ(G)',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'The sandwich inequality is incorrect',
                                        'label_es': 'La desigualdad del sándwich es incorrecta',
                                        'correct': False}],
                           'explain_en': 'This separation proves that the Lovász Theta value ϑ(G) is not '
                                         'always the exact Shannon capacity Θ(G).',
                           'explain_es': 'Esta separación demuestra que el valor Theta de Lovász ϑ(G) no '
                                         'siempre es la capacidad exacta de Shannon Θ(G).'}]},
 'm14': {'slug': 'm14',
         'folio_id': 'M.14',
         'poe': {'kicker_en': 'Predict Before You Play · The Dimension 4 Gap',
                 'kicker_es': 'Predice Antes de Jugar · El hueco de la dimensión 4',
                 'question_en': 'If you apply the degree-5 Laguerre polynomial bound to dimension 4, will '
                                'the resulting value match the known density of the D_4 lattice?',
                 'question_es': 'Si aplicas la cota del polinomio de Laguerre de grado 5 a la dimensión 4, '
                                '¿el valor resultante coincidirá con la densidad conocida de la red D_4?',
                 'choices': [{'id': 'a',
                              'label_en': 'Yes, it will match exactly',
                              'label_es': 'Sí, coincidirá exactamente',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'No, there is a gap between the bound and the lattice',
                              'label_es': 'No, hay un hueco entre la cota y la red',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'Yes, but only if the kissing number is 24',
                              'label_es': 'Sí, pero solo si el número de contacto es 24',
                              'correct': False}],
                 'explain_en': 'The degree-5 bound in dimension 4 is 0.672477, while the D_4 lattice density '
                               'is approximately 0.616850. This leaves a gap of about 9.02%.',
                 'explain_es': 'La cota de grado 5 en la dimensión 4 es 0.672477, mientras que la densidad '
                               'de la red D_4 es aproximadamente 0.616850. Esto deja un hueco de unos 9.02%.',
                 'try_cta_en': 'Test this gap by adjusting the dimension and degree sliders in the '
                               'playground below.',
                 'try_cta_es': 'Prueba este hueco ajustando los deslizadores de dimensión y grado en el '
                               'simulador de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Compare Lattice Density to Bounds',
                            'title_es': 'Compara la densidad de la red con las cotas',
                            'intro_en': 'We compare the actual density of a known lattice (Δ_lattice) '
                                        'against the computed Cohn–Elkies bound (Δ_bound).',
                            'intro_es': 'Comparamos la densidad real de una red conocida (Δ_red) contra la '
                                        'cota de Cohn–Elkies calculada (Δ_cota).',
                            'step1_label_en': 'Step 1 · Full Example (Dimension 8)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (Dimensión 8)',
                            'step1_body_en': 'For d = 8, the E_8 lattice has a density Δ_8 = π⁴/384 ≈ '
                                             '0.253670. The degree-5 polynomial bound is 0.303541. Since '
                                             '0.253670 < 0.303541, the bound is valid but not tight.',
                            'step1_body_es': 'Para d = 8, la red E_8 tiene una densidad Δ_8 = π⁴/384 ≈ '
                                             '0.253670. La cota del polinomio de grado 5 es 0.303541. Como '
                                             '0.253670 < 0.303541, la cota es válida pero no es exacta.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (Dimension 24)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (Dimensión 24)',
                            'step2_body_en': 'For d = 24, the Leech lattice Λ_24 has a density Δ_24 = '
                                             'π¹²/12! ≈ 0.001930. The degree-5 bound is 0.008955. The ratio '
                                             'is 0.008955 / 0.001930 ≈ 4.63x.',
                            'step2_body_es': 'Para d = 24, la red de Leech Λ_24 tiene una densidad Δ_24 = '
                                             'π¹²/12! ≈ 0.001930. La cota de grado 5 es 0.008955. La razón '
                                             'es 0.008955 / 0.001930 ≈ 4.63x.',
                            'step3_label_en': 'Step 3 · Your Turn (Dimension 4)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Dimensión 4)',
                            'step3_question_en': 'In dimension 4, the D_4 lattice density is π²/16 ≈ '
                                                 '0.616850 and the degree-5 bound is 0.672477. Is the D_4 '
                                                 'lattice proven to be the absolute densest packing in ℝ⁴ '
                                                 'based on this bound?',
                            'step3_question_es': 'En la dimensión 4, la densidad de la red D_4 es π²/16 ≈ '
                                                 '0.616850 y la cota de grado 5 es 0.672477. ¿Se prueba que '
                                                 'la red D_4 es el empaquetamiento más denso en ℝ⁴ basándose '
                                                 'en esta cota?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'No, because the bound is higher than the lattice '
                                                           'density',
                                               'label_es': 'No, porque la cota es más alta que la densidad '
                                                           'de la red',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'Yes, because the bound is above the lattice',
                                               'label_es': 'Sí, porque la cota está por encima de la red',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'Yes, because the kissing number is 24',
                                               'label_es': 'Sí, porque el número de contacto es 24',
                                               'correct': False}],
                            'step3_explain_en': 'A bound only proves optimality if it matches the lattice '
                                                'density exactly. Since 0.672477 > 0.616850, there is still '
                                                'a gap where a denser packing could theoretically exist.',
                            'step3_explain_es': 'Una cota solo prueba la optimalidad si coincide exactamente '
                                                'con la densidad de la red. Como 0.672477 > 0.616850, '
                                                'todavía hay un hueco donde teóricamente podría existir un '
                                                'empaquetamiento más denso.'},
         'micro_checks': [{'id': 'm14-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What does it mean if a computed Cohn–Elkies bound for dimension 4 '
                                          'results in a value of 0.500000?',
                           'question_es': '¿Qué significa si una cota de Cohn–Elkies calculada para la '
                                          'dimensión 4 resulta en un valor de 0.500000?',
                           'choices': [{'id': 'a',
                                        'label_en': 'A new, denser packing has been discovered',
                                        'label_es': 'Se ha descubierto un empaquetamiento nuevo y más denso',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'The D_4 lattice is no longer optimal',
                                        'label_es': 'La red D_4 ya no es óptima',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'There is a bug in the computation',
                                        'label_es': 'Hay un error en el cálculo',
                                        'correct': True}],
                           'explain_en': 'An admissible bound cannot fall below the density of a known '
                                         'packing. Since D_4 attains π²/16 ≈ 0.616850, any bound below that '
                                         'is mathematically impossible and indicates a bug.',
                           'explain_es': 'Una cota admisible no puede caer por debajo de la densidad de un '
                                         'empaquetamiento conocido. Como la red D_4 alcanza π²/16 ≈ '
                                         '0.616850, cualquier cota menor a esa es matemáticamente imposible '
                                         'e indica un error.'},
                          {'id': 'm14-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which of these dimensions has a settled kissing number but an '
                                          'open packing density optimality?',
                           'question_es': '¿Cuál de estas dimensiones tiene un número de contacto ya resuelto '
                                          'pero una optimalidad de densidad de empaquetamiento abierta?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Dimension 4',
                                        'label_es': 'Dimensión 4',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Dimension 8',
                                        'label_es': 'Dimensión 8',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Dimension 24',
                                        'label_es': 'Dimensión 24',
                                        'correct': False}],
                           'explain_en': 'Musin (2008) settled the kissing number for dimension 4 at τ_4 = '
                                         '24, but whether the D_4 lattice is the densest packing remains '
                                         'open.',
                           'explain_es': 'Musin (2008) resolvió el número de contacto para la dimensión 4 en τ_4 '
                                         '= 24, pero sigue siendo una pregunta abierta si la red D_4 es el '
                                         'empaquetamiento más denso.'}]},
 'm15': {'slug': 'm15',
         'folio_id': 'M.15',
         'poe': {'kicker_en': 'Predict Before You Play · Probabilistic Floors',
                 'kicker_es': 'Predice Antes de Jugar · Pisos Probabilísticos',
                 'question_en': 'If you shift the red edge density (p) from 0.50 down to 0.20 for a clique '
                                'size of k = 10, what happens to the first-moment floor n_1(k, p)?',
                 'question_es': 'Si cambias la densidad de aristas rojas (p) de 0.50 a 0.20 para un tamaño '
                                'de clique k = 10, ¿qué pasa con el piso del primer momento n_1(k, p)?',
                 'choices': [{'id': 'a',
                              'label_en': 'It increases, as lower density makes cliques harder to form.',
                              'label_es': 'Aumenta, ya que una densidad menor hace que los cliques sean más '
                                          'difíciles de formar.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It decreases, dropping from 100 to 17.',
                              'label_es': 'Disminuye, bajando de 100 a 17.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It remains constant because k is fixed at 10.',
                              'label_es': 'Se mantiene constante porque k está fijo en 10.',
                              'correct': False}],
                 'explain_en': 'The folio states that skewing p off 0.50 drops n_1(k, p) for k = 10, '
                               'specifically from 100 at p = 0.50 to 17 at p = 0.20.',
                 'explain_es': 'El folio indica que desviar p de 0.50 reduce n_1(k, p) para k = 10, '
                               'específicamente de 100 en p = 0.50 a 17 en p = 0.20.',
                 'try_cta_en': 'Adjust the density slider in the playground to see how the first-moment '
                               'floor reacts.',
                 'try_cta_es': 'Mueve el deslizador de densidad en el simulador para ver cómo reacciona el '
                               'piso del primer momento.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the First-Moment Floor',
                            'title_es': 'Calcula el Piso del Primer Momento',
                            'intro_en': 'We use the expectation formula E[X_k(n, p)] = C(n, k)[p^C(k,2) + (1 '
                                        '− p)^C(k,2)] to find the witness n_1.',
                            'intro_es': 'Usamos la fórmula de esperanza E[X_k(n, p)] = C(n, k)[p^C(k,2) + (1 '
                                        '− p)^C(k,2)] para encontrar el testigo n_1.',
                            'step1_label_en': 'Step 1 · Full Example (k=3, n=4, p=0.50)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (k=3, n=4, p=0.50)',
                            'step1_body_en': 'C(4, 3) = 4 and C(3, 2) = 3. E = 4[0.5^3 + 0.5^3] = 4[0.125 + '
                                             '0.125] = 1. Since E is not strictly less than 1, n = 4 is not '
                                             'a witness for R(3, 3) > 4 via this method.',
                            'step1_body_es': 'C(4, 3) = 4 y C(3, 2) = 3. E = 4[0.5^3 + 0.5^3] = 4[0.125 + '
                                             '0.125] = 1. Como E no es estrictamente menor a 1, n = 4 no es '
                                             'un testigo para R(3, 3) > 4 mediante este método.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (k=5, n=11, p=0.50)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (k=5, n=11, p=0.50)',
                            'step2_body_en': 'C(11, 5) = 462 and C(5, 2) = 10. E = 462[0.5^10 + 0.5^10] = '
                                             '462[2 × 0.0009765] ≈ 0.902. Because 0.902 < 1, we conclude n_1 '
                                             '= 11, meaning R(5, 5) ≥ 12.',
                            'step2_body_es': 'C(11, 5) = 462 y C(5, 2) = 10. E = 462[0.5^10 + 0.5^10] = '
                                             '462[2 × 0.0009765] ≈ 0.902. Como 0.902 < 1, concluimos que n_1 '
                                             '= 11, lo que significa que R(5, 5) ≥ 12.',
                            'step3_label_en': 'Step 3 · Your Turn (The Logic of E < 1)',
                            'step3_label_es': 'Paso 3 · Tu Turno (La Lógica de E < 1)',
                            'step3_question_en': 'If a specific combination of n, k, and p results in an '
                                                 'expected value E[X_k] = 0.75, what does this imply about '
                                                 'the existence of a clique-free coloring?',
                            'step3_question_es': 'Si una combinación específica de n, k y p resulta en un '
                                                 'valor esperado E[X_k] = 0.75, ¿qué implica esto sobre la '
                                                 'existencia de un coloreo sin cliques?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'At least one coloring exists that avoids '
                                                           'monochromatic K_k.',
                                               'label_es': 'Existe al menos un coloreo que evita los K_k '
                                                           'monocromáticos.',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'Every possible coloring must contain at least '
                                                           'one monochromatic K_k.',
                                               'label_es': 'Cada coloreo posible debe contener al menos un '
                                                           'K_k monocromático.',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'The Ramsey number R(k, k) is exactly equal to n '
                                                           '+ 1.',
                                               'label_es': 'El número de Ramsey R(k, k) es exactamente igual '
                                                           'a n + 1.',
                                               'correct': False}],
                            'step3_explain_en': 'Whenever the expected number of monochromatic cliques is '
                                                'less than 1, there must be at least one instance in the '
                                                'probability space where the count is 0.',
                            'step3_explain_es': 'Siempre que el número esperado de cliques monocromáticos '
                                                'sea menor a 1, debe existir al menos un caso en el espacio '
                                                'de probabilidad donde el conteo sea 0.'},
         'micro_checks': [{'id': 'm15-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'If you use the Paley graph P(17) to color K_17, which of the '
                                          'following is true?',
                           'question_es': 'Si usas el grafo de Paley P(17) para colorear K_17, ¿cuál de las '
                                          'siguientes afirmaciones es cierta?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It creates a monochromatic K_4.',
                                        'label_es': 'Crea un K_4 monocromático.',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It proves R(4, 4) = 17.',
                                        'label_es': 'Prueba que R(4, 4) = 17.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It avoids monochromatic K_4, showing R(4, 4) > 17.',
                                        'label_es': 'Evita los K_4 monocromáticos, mostrando que R(4, 4) > '
                                                    '17.',
                                        'correct': True}],
                           'explain_en': 'The Paley graph P(17) is a strongly regular graph with zero '
                                         'monochromatic K_4 across all 2,380 four-subsets, which helps '
                                         'settle R(4, 4) = 18.',
                           'explain_es': 'El grafo de Paley P(17) es un grafo fuertemente regular con cero '
                                         'K_4 monocromáticos en los 2,380 subconjuntos de cuatro, lo que '
                                         'ayuda a fijar R(4, 4) = 18.'},
                          {'id': 'm15-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'What is the current published finite window for the value of R(5, '
                                          '5)?',
                           'question_es': '¿Cuál es la ventana finita publicada actualmente para el valor de '
                                          'R(5, 5)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Between 43 and 46.',
                                        'label_es': 'Entre 43 y 46.',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'Exactly 43.',
                                        'label_es': 'Exactamente 43.',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'Between 18 and 43.',
                                        'label_es': 'Entre 18 y 43.',
                                        'correct': False}],
                           'explain_en': 'The folio identifies the open finite window for R(5, 5) as [43, '
                                         '46], citing Exoo (1989) and Angeltveit–McKay (2026).',
                           'explain_es': 'El folio identifica la ventana finita abierta para R(5, 5) como '
                                         '[43, 46], citando a Exoo (1989) y Angeltveit–McKay (2026).'}]},
 'm16': {'slug': 'm16',
         'folio_id': 'M.16',
         'poe': {'kicker_en': 'Predict Before You Play · Density Intuition',
                 'kicker_es': 'Predice Antes de Jugar · Intuición de Densidad',
                 'question_en': 'If you are looking for the largest subset of {1, ..., 9} that contains no '
                                'three-term arithmetic progression, will the simple base-3 construction be '
                                'the absolute winner?',
                 'question_es': 'Si buscas el subconjunto más grande de {1, ..., 9} que no tenga '
                                'progresiones aritméticas de tres términos, ¿la construcción simple de base '
                                '3 será la ganadora absoluta?',
                 'choices': [{'id': 'a',
                              'label_en': 'Yes, the base-3 construction is optimal for N = 9',
                              'label_es': 'Sí, la construcción de base 3 es la óptima para N = 9',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'No, a larger set exists with r_3(9) = 5',
                              'label_es': 'No, existe un conjunto más grande donde r_3(9) = 5',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'No, the base-3 construction is too large for N = 9',
                              'label_es': 'No, la construcción de base 3 es demasiado grande para N = 9',
                              'correct': False}],
                 'explain_en': 'The base-3 construction C_3(9) only yields 4 elements. However, the set {1, '
                               '2, 4, 8, 9} contains no 3-APs and has 5 elements, meaning r_3(9) = 5.',
                 'explain_es': 'La construcción de base 3 C_3(9) solo da 4 elementos. Sin embargo, el '
                               'conjunto {1, 2, 4, 8, 9} no tiene 3-APs y tiene 5 elementos, por lo que '
                               'r_3(9) = 5.',
                 'try_cta_en': 'Try to pack 9 elements in the playground to see how density behaves as N '
                               'increases.',
                 'try_cta_es': 'Intenta acomodar 9 elementos en el simulador para ver cómo se comporta la '
                               'densidad conforme N aumenta.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Comparing Extremal Set Sizes',
                            'title_es': 'Comparando Tamaños de Conjuntos Extremales',
                            'intro_en': 'We compare the ternary baseline C_3(N) against the actual maximum '
                                        'size r_3(N) for small N.',
                            'intro_es': 'Comparamos la base ternaria C_3(N) contra el tamaño máximo real '
                                        'r_3(N) para valores pequeños de N.',
                            'step1_label_en': 'Step 1 · Full Example (N = 9)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (N = 9)',
                            'step1_body_en': 'The ternary construction C_3(9) uses digits {0, 1} in base 3, '
                                             'giving 2^2 = 4 elements. However, the set {1, 2, 4, 8, 9} is '
                                             '3-AP-free and has 5 elements. Thus, r_3(9) = 5, which is '
                                             'greater than |C_3(9)| = 4.',
                            'step1_body_es': 'La construcción ternaria C_3(9) usa los dígitos {0, 1} en base '
                                             '3, dando 2^2 = 4 elementos. Pero el conjunto {1, 2, 4, 8, 9} '
                                             'no tiene 3-APs y tiene 5 elementos. Por lo tanto, r_3(9) = 5, '
                                             'que es mayor que |C_3(9)| = 4.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (N = 20)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (N = 20)',
                            'step2_body_en': 'For N = 20, the ternary baseline |C_3(20)| is 8. Checking the '
                                             'actual maximum, we find the set {1, 2, 6, 7, 9, 14, 15, 18, '
                                             '20} is 3-AP-free. This means r_3(20) = 9, again exceeding the '
                                             'ternary baseline by 1.',
                            'step2_body_es': 'Para N = 20, la base ternaria |C_3(20)| es 8. Al revisar el '
                                             'máximo real, encontramos que el conjunto {1, 2, 6, 7, 9, 14, '
                                             '15, 18, 20} no tiene 3-APs. Esto significa que r_3(20) = 9, '
                                             'superando otra vez la base ternaria por 1.',
                            'step3_label_en': 'Step 3 · Your Turn (N = 24)',
                            'step3_label_es': 'Paso 3 · Tu Turno (N = 24)',
                            'step3_question_en': 'Based on the trend where r_3(N) often outgrows the ternary '
                                                 'baseline |C_3(N)| = 8 for N in this range, what is the '
                                                 'exact value of r_3(24)?',
                            'step3_question_es': 'Basándote en la tendencia donde r_3(N) suele superar la '
                                                 'base ternaria |C_3(N)| = 8 para N en este rango, ¿cuál es '
                                                 'el valor exacto de r_3(24)?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'r_3(24) = 8',
                                               'label_es': 'r_3(24) = 8',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': 'r_3(24) = 9',
                                               'label_es': 'r_3(24) = 9',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'r_3(24) = 10',
                                               'label_es': 'r_3(24) = 10',
                                               'correct': True}],
                            'step3_explain_en': 'Exhaustive search confirms that for N = 24, the maximum '
                                                'size of a 3-AP-free set is 10.',
                            'step3_explain_es': 'La búsqueda exhaustiva confirma que para N = 24, el tamaño '
                                                'máximo de un conjunto libre de 3-AP es 10.'},
         'micro_checks': [{'id': 'm16-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': "In Behrend's construction, what happens if you use a radix b = d "
                                          'instead of the required b = 2d − 1?',
                           'question_es': 'En la construcción de Behrend, ¿qué pasa si usas una base b = d '
                                          'en lugar de la requerida b = 2d − 1?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It allows base carries, which can create forbidden '
                                                    '3-APs',
                                        'label_es': 'Permite acarreos de base, lo que puede crear 3-APs '
                                                    'prohibidas',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'The set becomes larger but remains 3-AP-free',
                                        'label_es': 'El conjunto se vuelve más grande pero sigue libre de '
                                                    '3-APs',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The Euclidean norm no longer prevents collinearity',
                                        'label_es': 'La norma euclidiana ya no evita la colinealidad',
                                        'correct': False}],
                           'explain_en': 'The radix b = 2d − 1 is strictly necessary to block every base '
                                         'carry in the equation x_i + z_i = 2y_i, ensuring the projection '
                                         'remains 3-AP-free.',
                           'explain_es': 'La base b = 2d − 1 es estrictamente necesaria para bloquear cada '
                                         'acarreo de base en la ecuación x_i + z_i = 2y_i, asegurando que la '
                                         'proyección siga libre de 3-APs.'},
                          {'id': 'm16-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Which interval represents the currently OPEN gap for the '
                                          'asymptotic log-exponent β?',
                           'question_es': '¿Qué intervalo representa el hueco actualmente ABIERTO para el '
                                          'exponente logarítmico asintótico β?',
                           'choices': [{'id': 'a',
                                        'label_en': 'β ∈ [0, 1/12]',
                                        'label_es': 'β ∈ [0, 1/12]',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'β ∈ [1/9, 1/2]',
                                        'label_es': 'β ∈ [1/9, 1/2]',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'β ∈ [1/2, 1]',
                                        'label_es': 'β ∈ [1/2, 1]',
                                        'correct': False}],
                           'explain_en': 'The lower bound from Behrend is β = 1/2 and the current best upper '
                                         'bound is β = 1/9, leaving the interval [1/9, 1/2] open.',
                           'explain_es': 'El límite inferior de Behrend es β = 1/2 y el mejor límite '
                                         'superior actual es β = 1/9, dejando abierto el intervalo [1/9, '
                                         '1/2].'}]},
 'm17': {'slug': 'm17',
         'folio_id': 'M.17',
         'poe': {'kicker_en': 'Predict Before You Play · The Fragility of 4-Coloring',
                 'kicker_es': 'Predice Antes de Jugar · La Fragilidad del Coloreo de 4 Colores',
                 'question_en': 'The Moser Spindle requires 4 colors to ensure no two connected dots share a '
                                'color. What happens if you remove just one specific edge—the 11th '
                                'tip-to-tip chord?',
                 'question_es': 'El huso de Moser requiere 4 colores para que ningún par de puntos '
                                'conectados comparta color. ¿Qué pasa si quitas solo una arista específica: '
                                'la undécima cuerda de punta a punta?',
                 'choices': [{'id': 'a',
                              'label_en': 'It still requires 4 colors due to the remaining 10 edges.',
                              'label_es': 'Sigue requiriendo 4 colores por las 10 aristas restantes.',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'It immediately becomes 3-colorable.',
                              'label_es': 'Se vuelve coloreable con 3 colores inmediatamente.',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'It becomes 2-colorable as the graph collapses.',
                              'label_es': 'Se vuelve coloreable con 2 colores ya que el grafo colapsa.',
                              'correct': False}],
                 'explain_en': 'The Moser Spindle has 0 proper 3-colorings with 11 edges, but dropping the '
                               'eleventh tip-to-tip edge allows 12 proper 3-colorings.',
                 'explain_es': 'El huso de Moser tiene 0 coloreos válidos de 3 colores con 11 aristas, pero '
                               'al quitar la undécima cuerda de punta a punta, se permiten 12 coloreos '
                               'válidos de 3 colores.',
                 'try_cta_en': 'Try to color the 7 dots in the playground and see where the 4th color '
                               'becomes mandatory.',
                 'try_cta_es': 'Intenta colorear los 7 puntos en el simulador y fíjate dónde se vuelve '
                               'obligatorio el cuarto color.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Validate the 7-Color Hex Window',
                            'title_es': 'Valida la Ventana de 7 Colores Hexagonales',
                            'intro_en': 'A 7-color tiling is valid if the hexagon diameter d is less than 1, '
                                        'but the distance between same-colored hexagons d_same is greater '
                                        'than 1.',
                            'intro_es': 'Un mosaico de 7 colores es válido si el diámetro del hexágono d es '
                                        'menor a 1, pero la distancia entre hexágonos del mismo color d_same '
                                        'es mayor a 1.',
                            'step1_label_en': 'Step 1 · Full Example (d = 0.88)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (d = 0.88)',
                            'step1_body_en': 'Calculate d_same = (√7 / 2) × 0.88 ≈ 1.3229 × 0.88 = 1.1641. '
                                             'Check boundaries: 0.88 < 1 (True) and 1.1641 > 1 (True). The '
                                             'coloring is valid.',
                            'step1_body_es': 'Calcula d_same = (√7 / 2) × 0.88 ≈ 1.3229 × 0.88 = 1.1641. '
                                             'Revisa los límites: 0.88 < 1 (Cierto) y 1.1641 > 1 (Cierto). '
                                             'El coloreo es válido.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (d = 0.70)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (d = 0.70)',
                            'step2_body_en': 'Calculate d_same = 1.3229 × 0.70 ≈ 0.9260. Check boundaries: '
                                             '0.70 < 1 (True), but 0.9260 > 1 is False. The coloring fails '
                                             'because same-color tiles are too close.',
                            'step2_body_es': 'Calcula d_same = 1.3229 × 0.70 ≈ 0.9260. Revisa los límites: '
                                             '0.70 < 1 (Cierto), pero 0.9260 > 1 es Falso. El coloreo falla '
                                             'porque los azulejos del mismo color están muy cerca.',
                            'step3_label_en': 'Step 3 · Your Turn (d = 0.95)',
                            'step3_label_es': 'Paso 3 · Tu Turno (d = 0.95)',
                            'step3_question_en': 'If the hexagon diameter is d = 0.95, is the 7-color tiling '
                                                 'still a valid distance-avoiding coloring?',
                            'step3_question_es': 'Si el diámetro del hexágono es d = 0.95, ¿sigue siendo el '
                                                 'mosaico de 7 colores un coloreo válido que evita la '
                                                 'distancia unitaria?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': 'Yes, because d < 1 and d_same ≈ 1.256 > 1.',
                                               'label_es': 'Sí, porque d < 1 y d_same ≈ 1.256 > 1.',
                                               'correct': True},
                                              {'id': 'b',
                                               'label_en': 'No, because d is too close to 1.',
                                               'label_es': 'No, porque d está muy cerca de 1.',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': 'No, because d_same drops below 1.',
                                               'label_es': 'No, porque d_same cae por debajo de 1.',
                                               'correct': False}],
                            'step3_explain_en': 'With d = 0.95, d_same is 1.3229 × 0.95 ≈ 1.256. Since 0.95 '
                                                '< 1 < 1.256, the condition for a valid 7-coloring is '
                                                'satisfied.',
                            'step3_explain_es': 'Con d = 0.95, d_same es 1.3229 × 0.95 ≈ 1.256. Como 0.95 < '
                                                '1 < 1.256, se cumple la condición para un coloreo de 7 '
                                                'colores válido.'},
         'micro_checks': [{'id': 'm17-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'Comparing the Moser Spindle and the Golomb graph, which one has a '
                                          'higher independence number (α), meaning it can have more vertices '
                                          'of the same color without conflict?',
                           'question_es': 'Comparando el huso de Moser y el grafo de Golomb, ¿cuál tiene un '
                                          'número de independencia (α) más alto, es decir, puede tener más '
                                          'vértices del mismo color sin conflicto?',
                           'choices': [{'id': 'a',
                                        'label_en': 'The Moser Spindle (α = 2)',
                                        'label_es': 'El huso de Moser (α = 2)',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'They both have the same independence number',
                                        'label_es': 'Ambos tienen el mismo número de independencia',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'The Golomb graph (α = 4)',
                                        'label_es': 'El grafo de Golomb (α = 4)',
                                        'correct': True}],
                           'explain_en': 'The Moser spindle has α = 2, while the Golomb graph has α = 4, '
                                         'despite both forcing four colors.',
                           'explain_es': 'El huso de Moser tiene α = 2, mientras que el grafo de Golomb '
                                         'tiene α = 4, a pesar de que ambos obligan a usar cuatro colores.'},
                          {'id': 'm17-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Given the 7-color hexagonal tiling upper bound and Aubrey de '
                                          "Grey's 5-chromatic finite graphs, what is the current open window "
                                          'for the chromatic number of the plane χ(ℝ²)?',
                           'question_es': 'Dado el límite superior del mosaico hexagonal de 7 colores y los '
                                          'grafos finitos 5-cromáticos de Aubrey de Grey, ¿cuál es la '
                                          'ventana abierta actual para el número cromático del plano χ(ℝ²)?',
                           'choices': [{'id': 'a',
                                        'label_en': 'χ(ℝ²) ∈ {4, 5, 6}',
                                        'label_es': 'χ(ℝ²) ∈ {4, 5, 6}',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'χ(ℝ²) ∈ {5, 6, 7}',
                                        'label_es': 'χ(ℝ²) ∈ {5, 6, 7}',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'χ(ℝ²) ∈ {6, 7, 8}',
                                        'label_es': 'χ(ℝ²) ∈ {6, 7, 8}',
                                        'correct': False}],
                           'explain_en': 'De Grey lifted the lower bound to 5, and the hexagonal tiling '
                                         'provides an upper bound of 7, leaving the result as 5, 6, or 7.',
                           'explain_es': 'De Grey elevó el límite inferior a 5, y el mosaico hexagonal '
                                         'proporciona un límite superior de 7, dejando el resultado en 5, 6 '
                                         'o 7.'}]},
 'm18': {'slug': 'm18',
         'folio_id': 'M.18',
         'poe': {'kicker_en': 'Predict Before You Play · Lattice Efficiency',
                 'kicker_es': 'Predice Antes de Jugar · Eficiencia de Redes',
                 'question_en': 'If you compare a square grid of 36 points (S_6) with a symmetric hexagonal '
                                'patch of 37 points (H_3), which configuration results in fewer distinct '
                                'pairwise distances?',
                 'question_es': 'Si comparas una cuadrícula cuadrada de 36 puntos (S_6) con un parche '
                                'hexagonal simétrico de 37 puntos (H_3), ¿cuál configuración produce menos '
                                'distancias distintas entre pares de puntos?',
                 'choices': [{'id': 'a',
                              'label_en': 'The square grid (S_6)',
                              'label_es': 'La cuadrícula cuadrada (S_6)',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The hexagonal patch (H_3)',
                              'label_es': 'El parche hexagonal (H_3)',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'They both produce the same number',
                              'label_es': 'Ambos producen la misma cantidad',
                              'correct': False}],
                 'explain_en': 'The square grid S_6 has 19 distinct distances, while the hexagonal patch H_3 '
                               'has only 15, despite having one additional point.',
                 'explain_es': 'La cuadrícula cuadrada S_6 tiene 19 distancias distintas, mientras que el '
                               'parche hexagonal H_3 tiene solo 15, a pesar de tener un punto adicional.',
                 'try_cta_en': 'Test this efficiency gap by switching between Square and Honeycomb modes in '
                               'the playground below.',
                 'try_cta_es': 'Prueba esta diferencia de eficiencia cambiando entre los modos Square y '
                               'Honeycomb en el simulador de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate the Elementary Distance Floor',
                            'title_es': 'Calcula el Piso Elemental de Distancias',
                            'intro_en': 'The elementary lower bound for distinct distances is governed by '
                                        'the relation D(P) ≥ ⌈√((n − 2)/2)⌉.',
                            'intro_es': 'El límite inferior elemental para las distancias distintas se rige '
                                        'por la relación D(P) ≥ ⌈√((n − 2)/2)⌉.',
                            'step1_label_en': 'Step 1 · Full Example (S_6)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (S_6)',
                            'step1_body_en': 'For the square grid S_6, n = 36. Plugging this into the '
                                             'formula: D ≥ ⌈√((36 − 2)/2)⌉ = ⌈√34/2⌉ = ⌈√17⌉ ≈ ⌈4.12⌉ = 5. '
                                             'The actual D_sq is 19, which is well above this floor.',
                            'step1_body_es': 'Para la cuadrícula cuadrada S_6, n = 36. Al usar la fórmula: D '
                                             '≥ ⌈√((36 − 2)/2)⌉ = ⌈√34/2⌉ = ⌈√17⌉ ≈ ⌈4.12⌉ = 5. El D_sq real '
                                             'es 19, que está muy por encima de este piso.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (H_3)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (H_3)',
                            'step2_body_en': 'For the hexagonal patch H_3, n = 37. The calculation is D ≥ '
                                             '⌈√((37 − 2)/2)⌉ = ⌈√35/2⌉ = ⌈√17.5⌉. Since √17.5 is '
                                             'approximately 4.18, the ceiling ⌈4.18⌉ results in a floor of '
                                             '5.',
                            'step2_body_es': 'Para el parche hexagonal H_3, n = 37. El cálculo es D ≥ ⌈√((37 '
                                             '− 2)/2)⌉ = ⌈√35/2⌉ = ⌈√17.5⌉. Como √17.5 es aproximadamente '
                                             '4.18, el techo ⌈4.18⌉ resulta en un piso de 5.',
                            'step3_label_en': 'Step 3 · Your Turn (Custom Set)',
                            'step3_label_es': 'Paso 3 · Tu Turno (Conjunto Personalizado)',
                            'step3_question_en': 'If you have a point set P with n = 102 points, what is the '
                                                 'elementary distance floor D(P) based on this formula?',
                            'step3_question_es': 'Si tienes un conjunto de puntos P con n = 102 puntos, '
                                                 '¿cuál es el piso elemental de distancias D(P) basado en '
                                                 'esta fórmula?',
                            'step3_choices': [{'id': 'a', 'label_en': '8', 'label_es': '8', 'correct': True},
                                              {'id': 'b', 'label_en': '7', 'label_es': '7', 'correct': False},
                                              {'id': 'c',
                                               'label_en': '10',
                                               'label_es': '10',
                                               'correct': False}],
                            'step3_explain_en': 'Calculating ⌈√((102 − 2)/2)⌉ gives ⌈√100/2⌉ = ⌈√50⌉. Since '
                                                '√50 is approximately 7.07, the ceiling is 8.',
                            'step3_explain_es': 'Calcular ⌈√((102 − 2)/2)⌉ da ⌈√100/2⌉ = ⌈√50⌉. Como √50 es '
                                                'aproximadamente 7.07, el techo es 8.'},
         'micro_checks': [{'id': 'm18-c1',
                           'kicker_en': 'What Breaks If…? · Lattice Shape',
                           'kicker_es': '¿Qué Se Rompe Si…? · Forma de la Red',
                           'question_en': 'What happens to the number of distinct distances if you use an '
                                          'unclipped 6 × 6 rhombus instead of the symmetric hexagonal patch '
                                          'H_3?',
                           'question_es': '¿Qué pasa con la cantidad de distancias distintas si usas un '
                                          'rombo de 6 × 6 sin recortar en lugar del parche hexagonal '
                                          'simétrico H_3?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It decreases to 11',
                                        'label_es': 'Disminuye a 11',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'It stays at 15',
                                        'label_es': 'Se queda en 15',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It increases to 20',
                                        'label_es': 'Aumenta a 20',
                                        'correct': True}],
                           'explain_en': 'The unclipped rhombus stretches the obtuse diagonal to 3 × 5² = '
                                         '75, resulting in 20 distinct distances, which is worse than both '
                                         'H_3 and S_6.',
                           'explain_es': 'El rombo sin recortar estira la diagonal obtusa a 3 × 5² = 75, '
                                         'resultando en 20 distancias distintas, lo cual es peor que H_3 y '
                                         'S_6.'},
                          {'id': 'm18-c2',
                           'kicker_en': 'What Breaks If…? · 3D Lift Components',
                           'kicker_es': '¿Qué Se Rompe Si…? · Componentes de Elevación 3D',
                           'question_en': 'In the 3D rigid-motion lift of the S_3 grid, how many of the '
                                          '1,248 equal-length quadruples are identified as parallel '
                                          'translations?',
                           'question_es': 'En la elevación 3D de movimientos rígidos de la red S_3, ¿cuántos '
                                          'de los 1,248 cuádruples de longitud igual se identifican como '
                                          'traslaciones paralelas?',
                           'choices': [{'id': 'a', 'label_en': '280', 'label_es': '280', 'correct': True},
                                       {'id': 'b', 'label_en': '968', 'label_es': '968', 'correct': False},
                                       {'id': 'c',
                                        'label_en': '1,248',
                                        'label_es': '1,248',
                                        'correct': False}],
                           'explain_en': 'The rational verifier splits the 1,248 quadruples into 968 '
                                         'finite-z rotations and 280 parallel translations.',
                           'explain_es': 'El verificador racional divide los 1,248 cuádruples en 968 '
                                         'rotaciones de z finito y 280 traslaciones paralelas.'}]},
 'm19': {'slug': 'm19',
         'folio_id': 'M.19',
         'poe': {'kicker_en': 'Predict Before You Play · Lattice Security',
                 'kicker_es': 'Predice Antes de Jugar · Seguridad de Redes',
                 'question_en': 'If you increase the module rank k from 2 to 4, what happens to the '
                                'probability of a decapsulation failure?',
                 'question_es': 'Si aumentas el rango del módulo k de 2 a 4, ¿qué pasa con la probabilidad '
                                'de que falle la decapsulación?',
                 'choices': [{'id': 'a',
                              'label_en': 'The failure probability increases',
                              'label_es': 'La probabilidad de falla aumenta',
                              'correct': False},
                             {'id': 'b',
                              'label_en': 'The failure probability decreases',
                              'label_es': 'La probabilidad de falla disminuye',
                              'correct': True},
                             {'id': 'c',
                              'label_en': 'The failure probability remains constant at 2^−164.8',
                              'label_es': 'La probabilidad de falla se mantiene constante en 2^−164.8',
                              'correct': False}],
                 'explain_en': 'According to FIPS 203 Table 1, the failure probability drops from 2^−138.8 '
                               '(k=2) to 2^−174.8 (k=4) as the rank increases.',
                 'explain_es': 'Según la Tabla 1 de FIPS 203, la probabilidad de falla baja de 2^−138.8 '
                               '(k=2) a 2^−174.8 (k=4) conforme aumenta el rango.',
                 'try_cta_en': 'Test how different ranks affect the lattice structure in the playground '
                               'below.',
                 'try_cta_es': 'Prueba cómo afectan los diferentes rangos a la estructura de la red en el '
                               'simulador de abajo.'},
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
         'worked_example': {'kicker_en': 'Faded Worked Example · Full → Partial → Your Turn',
                            'kicker_es': 'Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno',
                            'title_en': 'Calculate Total Lattice Dimension',
                            'title_es': 'Calcula la Dimensión Total de la Red',
                            'intro_en': 'The total dimension of the lattice is the product of the module '
                                        'rank k and the polynomial degree n = 256.',
                            'intro_es': 'La dimensión total de la red es el producto del rango del módulo k '
                                        'y el grado del polinomio n = 256.',
                            'step1_label_en': 'Step 1 · Full Example (ML-KEM-512)',
                            'step1_label_es': 'Paso 1 · Ejemplo Completo (ML-KEM-512)',
                            'step1_body_en': 'For ML-KEM-512, the rank k = 2. Total dimension = k × n = 2 × '
                                             '256 = 512.',
                            'step1_body_es': 'Para ML-KEM-512, el rango k = 2. Dimensión total = k × n = 2 × '
                                             '256 = 512.',
                            'step2_label_en': 'Step 2 · Your Turn, With Help (ML-KEM-768)',
                            'step2_label_es': 'Paso 2 · Te Toca, con Ayuda (ML-KEM-768)',
                            'step2_body_en': 'For ML-KEM-768, the rank k = 3. Total dimension = 3 × 256 = '
                                             '768.',
                            'step2_body_es': 'Para ML-KEM-768, el rango k = 3. Dimensión total = 3 × 256 = '
                                             '768.',
                            'step3_label_en': 'Step 3 · Your Turn (ML-KEM-1024)',
                            'step3_label_es': 'Paso 3 · Tu Turno (ML-KEM-1024)',
                            'step3_question_en': 'Using the same logic, what is the total lattice dimension '
                                                 'for ML-KEM-1024 where k = 4?',
                            'step3_question_es': 'Usando la misma lógica, ¿cuál es la dimensión total de la '
                                                 'red para ML-KEM-1024 donde k = 4?',
                            'step3_choices': [{'id': 'a',
                                               'label_en': '768',
                                               'label_es': '768',
                                               'correct': False},
                                              {'id': 'b',
                                               'label_en': '512',
                                               'label_es': '512',
                                               'correct': False},
                                              {'id': 'c',
                                               'label_en': '1024',
                                               'label_es': '1024',
                                               'correct': True}],
                            'step3_explain_en': 'The total dimension is calculated as 4 × 256 = 1024.',
                            'step3_explain_es': 'La dimensión total se calcula como 4 × 256 = 1024.'},
         'micro_checks': [{'id': 'm19-c1',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 1',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 1',
                           'question_en': 'What happens if a large fault-tolerant quantum computer runs '
                                          "Shor's 1994 algorithm against classical RSA keys?",
                           'question_es': '¿Qué pasa si una computadora cuántica tolerante a fallas ejecuta '
                                          'el algoritmo de Shor de 1994 contra llaves RSA clásicas?',
                           'choices': [{'id': 'a',
                                        'label_en': 'It finds the period r of a^x mod N in polynomial time, '
                                                    'breaking the lock',
                                        'label_es': 'Encuentra el periodo r de a^x mod N en tiempo '
                                                    'polinomial, rompiendo el candado',
                                        'correct': True},
                                       {'id': 'b',
                                        'label_en': 'It increases the noise width η to make the key stronger',
                                        'label_es': 'Aumenta el ancho del ruido η para hacer la llave más '
                                                    'fuerte',
                                        'correct': False},
                                       {'id': 'c',
                                        'label_en': 'It fails because RSA is based on lattice problems',
                                        'label_es': 'Falla porque RSA se basa en problemas de redes',
                                        'correct': False}],
                           'explain_en': "Shor's algorithm efficiently finds the period of the modular "
                                         'exponentiation function, which allows for the factorization of the '
                                         'large integers used in RSA.',
                           'explain_es': 'El algoritmo de Shor encuentra eficientemente el periodo de la '
                                         'función de exponenciación modular, lo que permite factorizar los '
                                         'números grandes usados en RSA.'},
                          {'id': 'm19-c2',
                           'kicker_en': 'What Breaks If…? · Retrieval Check 2',
                           'kicker_es': '¿Qué Se Rompe Si…? · Reto de Memoria 2',
                           'question_en': 'Does a mathematical hardness reduction (like Regev 2009) '
                                          'guarantee that a C implementation of ML-KEM is bug-free?',
                           'question_es': '¿Una reducción de dureza matemática (como la de Regev 2009) '
                                          'garantiza que una implementación en C de ML-KEM no tenga errores?',
                           'choices': [{'id': 'a',
                                        'label_en': 'Yes, the math proof covers the code',
                                        'label_es': 'Sí, la prueba matemática cubre el código',
                                        'correct': False},
                                       {'id': 'b',
                                        'label_en': 'No, formal hardness and bug-free implementation are '
                                                    'separate engineering tasks',
                                        'label_es': 'No, la dureza formal y una implementación sin errores '
                                                    'son tareas de ingeniería distintas',
                                        'correct': True},
                                       {'id': 'c',
                                        'label_en': 'Yes, provided the modulus q is exactly 3329',
                                        'label_es': 'Sí, siempre y cuando el módulo q sea exactamente 3329',
                                        'correct': False}],
                           'explain_en': 'Hardness assumptions describe the difficulty of the mathematical '
                                         'problem, but they do not prevent implementation bugs or '
                                         'side-channel vulnerabilities.',
                           'explain_es': 'Las suposiciones de dureza describen la dificultad del problema '
                                         'matemático, pero no evitan errores de implementación o '
                                         'vulnerabilidades de canal lateral.'}]}}
