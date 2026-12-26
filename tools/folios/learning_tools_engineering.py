#!/usr/bin/env python3
"""Law 25 Cognitive-Science Learning Tools metadata (LEARNING_TOOLS_ENGINEERING)."""
from __future__ import annotations

LEARNING_TOOLS_ENGINEERING: dict[str, dict] = {'e02': {'slug': 'e02',
         'folio_id': 'E.02',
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
},
 'e03': {'slug': 'e03',
         'folio_id': 'E.03',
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
},
 'e04': {'slug': 'e04',
         'folio_id': 'E.04',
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
},
 'e05': {'slug': 'e05',
         'folio_id': 'E.05',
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
},
 'e06': {'slug': 'e06',
         'folio_id': 'E.06',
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
},
 'e07': {'slug': 'e07',
         'folio_id': 'E.07',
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
},
 'e08': {'slug': 'e08',
         'folio_id': 'E.08',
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
},
 'e09': {'slug': 'e09',
         'folio_id': 'E.09',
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
},
 'e10': {'slug': 'e10',
         'folio_id': 'E.10',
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
},
 'e11': {'slug': 'e11',
         'folio_id': 'E.11',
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
},
 'e12': {'slug': 'e12',
         'folio_id': 'E.12',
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
},
 'e13': {'slug': 'e13',
         'folio_id': 'E.13',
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
},
 'e14': {'slug': 'e14',
         'folio_id': 'E.14',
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
},
 'e15': {'slug': 'e15',
         'folio_id': 'E.15',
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
},
 'e16': {'slug': 'e16',
         'folio_id': 'E.16',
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
},
 'e17': {'slug': 'e17',
         'folio_id': 'E.17',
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
},
 'e18': {'slug': 'e18',
          'folio_id': 'E.18',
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
}}
