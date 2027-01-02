#!/usr/bin/env python3
"""Law 25 Cognitive-Science Learning Tools metadata (LEARNING_TOOLS_ARCHITECTURE)."""
from __future__ import annotations

LEARNING_TOOLS_ARCHITECTURE: dict[str, dict] = {'a01': {'slug': 'a01',
         'folio_id': 'A.01',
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
},
 'a02': {'slug': 'a02',
         'folio_id': 'A.02',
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
},
 'a03': {'slug': 'a03',
         'folio_id': 'A.03',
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
},
 'a04': {'slug': 'a04',
         'folio_id': 'A.04',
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
},
 'a05': {'slug': 'a05',
         'folio_id': 'A.05',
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
},
 'a06': {'slug': 'a06',
         'folio_id': 'A.06',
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
},
 'a07': {'slug': 'a07',
         'folio_id': 'A.07',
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
},
 'a08': {'slug': 'a08',
         'folio_id': 'A.08',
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
},
 'a09': {'slug': 'a09',
         'folio_id': 'A.09',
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
},
 'a10': {'slug': 'a10',
         'folio_id': 'A.10',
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
},
 'a11': {'slug': 'a11',
         'folio_id': 'A.11',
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
},
 'a12': {'slug': 'a12',
         'folio_id': 'A.12',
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
},
 'a13': {'slug': 'a13',
         'folio_id': 'A.13',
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
},
 'a14': {'slug': 'a14',
         'folio_id': 'A.14',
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
},
 'a15': {'slug': 'a15',
         'folio_id': 'A.15',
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
},
 'a16': {'slug': 'a16',
         'folio_id': 'A.16',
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
},
 'a17': {'slug': 'a17',
         'folio_id': 'A.17',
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
},
 'a18': {'slug': 'a18',
         'folio_id': 'A.18',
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
}}


LEARNING_TOOLS_ARCHITECTURE['a19'] = {
    'slug': 'a19',
    'folio_id': 'A.19',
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
}
