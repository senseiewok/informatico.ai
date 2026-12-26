#!/usr/bin/env python3
"""Folio M.05 (MATH): Neuro-Symbolic Deductive Search (AlphaGeometry 2): Auxiliary Constructions and Cayley–Menger Distance Geometry."""
from __future__ import annotations

SLUG = 'm05'

PILLAR = 'math'

_SCITE = {'doi': '10.1038/s41586-023-06747-5',
          'fetched_on': '2026-12-23',
          'citing_publications': 1143,
          'total_smart_citations': 156,
          'supporting': 0,
          'mentioning': 156,
          'contrasting': 0,
          'unclassified': 0,
          'retracted': False,
          'summary': 'Scite index entry for Trinh et al. 2024 (DOI 10.1038/s41586-023-06747-5), '
                     'checked 2026-12-23 [observed: Scite ML citation classification, accessed '
                     '2026-12-23]: 1,143 citing publications and 156 classified citation statements '
                     '(0 supporting, 156 mentioning, 0 contrasting, 0 unclassified), no retraction '
                     'notice, and an Author Correction notice (DOI 10.1038/s41586-024-07115-7). '
                     'These counts describe that one paper, not this folio.'}

FOLIO = {'folio_id': 'M.05',
 'slug': 'm05',
 'pillar': 'math',
 'category_code': 'M',
 'title': 'Neuro-Symbolic Deductive Search (AlphaGeometry 2): Auxiliary Constructions and '
          'Cayley–Menger Distance Geometry',
 'subtitle': 'How AlphaGeometry pairs a symbolic Deductive Database and Algebraic Rules (DD+AR) '
             'engine with a neural model that suggests auxiliary points, as reported in Nature '
             'and in AlphaGeometry2. Fixing a frame by adding one support point is this '
             "folio's own picture, and any comparison to protein structure is an analogy.",
 'date_published': '2026-11-01',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.2',
 'status_badge': 'REDATED REV 1.2',
 'primary_kernel': 'tools/folios/math/m05.py',
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'colophon': {'identifier': 'M.05 · Synthetic & Distance Geometry',
              'kernels': 'DD+AR Closure · Cayley-Menger det(B_5)=0',
              'benchmarks': 'AlphaGeometry 25 of 30 (Nature) · AlphaGeometry2 84% of IMO 2000-2024 geometry (arXiv)',
              'bridge': 'Auxiliary point ↔ added support point (analogy only)'},
 'sliders': [{'label': 'Auxiliary Construction Depth (k_aux Anchors)',
              'min': 1,
              'max': 8,
              'step': 1,
              'value': 3,
              'unit': 'k_aux = '},
             {'label': 'Constraint Graph Density (α = m / n)',
              'min': 2.5,
              'max': 6.0,
              'step': 0.02,
              'value': 4.26,
              'unit': 'α = '}],
 'steps': ['Stage 1 (Premise Graph Encoding): Translates geometric incidences (collinearity, '
           'concyclicity, distance ratios) into a symbolic hypergraph G_0.',
           'Stage 2 (Symbolic DD+AR Fixed-Point Closure): Runs deductive database rules and '
           'algebraic angle, ratio, and distance chasing until saturation.',
           'Stage 3 (Neural Auxiliary Construction X_aux): Proposes an auxiliary '
           'point or circle that connects separated deductive components.',
           'Stage 4 (Cayley-Menger Check): Five points in three-dimensional space satisfy '
           'det(B_5) = 0 for their squared distances. The page uses this only to illustrate a '
           'classical rigidity condition; it is not a protein calculation.'],
 'readouts': [{'label': 'Deductive Closure Gain (Fixed Text)', 'value': 'Fixed Text · 14 → 47 invariants (illustrative values)'},
              {'label': 'IMO Geometry Solve Rate (Fixed Text)', 'value': 'Fixed Text · 84% of IMO 2000-2024 geometry (AlphaGeometry2 report)'},
              {'label': 'Cayley-Menger Condition (Fixed Text)', 'value': 'Fixed Text · det(B_5) = 0 for five points in R^3'},
              {'label': 'Symbolic Kernel Run (Fixed Text)', 'value': 'Fixed Text · not run here (reported by the papers)'}],
 'sidenote_1': {'kicker': 'SIDENOTE M.05-A · NATURE DOI 10.1038/s41586-023-06747-5',
                'body': 'The Nature paper reports training on about 100 million synthetic '
                        'theorems and proofs, with no human demonstrations, and that '
                        'AlphaGeometry solved 25 of 30 olympiad-level test problems, against 10 '
                        'for the previous best method.'},
 'sidenote_2': {'kicker': 'SIDENOTE M.05-B · A LOOSE ANALOGY',
                'body': 'Adding one support point can fix the shape of a wobbly frame, which is '
                        'the picture behind an auxiliary construction. The folio draws this '
                        'picture beside protein structures only as an analogy and makes no claim '
                        'about how any drug works.'},
 'skill': {'filename': 'neuro-symbolic-geometry-SKILL.md',
           'name': 'neuro-symbolic-geometry',
           'description': 'AI-agnostic skill for neuro-symbolic DD+AR deductive closure, auxiliary '
                          'construction search, and Cayley-Menger 3D distance geometry.',
           'rules': ['Saturate forward symbolic deduction (DD) and linear algebraic angle, ratio, '
                     'and distance chasing (AR) before invoking neural auxiliary proposals.',
                     'Check 3D Euclidean squared-distance matrices with the five-point Cayley-Menger '
                     'determinant det(B_5) = 0 and alternating-sign k-point minors (k = 2, 3, 4).',
                     'Say plainly when a geometric picture is only an analogy for a biological '
                     'structure, and make no claim about how any drug works.']},
 'revisions': [{'edition': 'REV 1.2',
                'date': '2026-11-14',
                'summary': 'REV 1.2 (Redated 2026-11-14): Grounding revision. Earlier editions '
                           'said that AlphaGeometry reached IMO gold-medal level (the Nature '
                           'paper says 25 of 30 problems, approaching an average gold medallist; '
                           'the 84% figure is from the separate AlphaGeometry2 report, '
                           'arXiv:2502.03544), presented the numbers 14 to 47 and 0.42 Å as '
                           'results, and said that neuro-symbolic triangulation identifies how '
                           'elexacaftor and vanzacaftor hold the CFTR helices TM2, TM8 and TM11 '
                           'in place. None of those statements is supported by the sources; the '
                           'invented opening scene of Euclid in Alexandria, the claims about '
                           'robotic surgery and self-driving cars, and the "QED verified" labels '
                           'are removed. The numbers 14 and 47 are marked as fixed illustrative '
                           'values, the 0.42 Å figure is withdrawn, and the Cystic Fibrosis '
                           'section is shortened to a labeled analogy.',
                'opus': 'Review: DOIs checked in Crossref and the Scite index on 2026-11-14; the '
                        '25 of 30 result, the 100 million synthetic theorems and the 84% versus '
                        '54% figures were read in the Nature abstract and the arXiv abstract. '
                        'Chervonyi et al. 2025 (arXiv:2502.03544) was added to the source list.'},
               {'edition': 'REV 1.1',
                'date': '2026-11-02',
                'summary': 'REV 1.1 (Redated 2026-11-02): AlphaGeometry 2 neuro-symbolic '
                           'DD+AR deductive closure and Cayley-Menger 3D distance geometry with '
                           '4-Seat Frontier Council review. (REV 1.2: "certified" wording '
                           'withdrawn.)',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'Cayley-Menger determinant det(B_5) = 0 and auxiliary anchor triangulation '
                        'to transmembrane helices TM2-TM8-TM11. (REV 1.2: "verified" wording '
                        'withdrawn; the helix claim has no source.)'},
               {'edition': 'REV 1.0',
                'date': '2026-11-01',
                'summary': 'REV 1.0 (Published 2026-11-01): Initial 5-Act monograph on '
                           'neuro-symbolic DD+AR auxiliary construction and Cayley-Menger 3D '
                           'pocket rigidity.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'Cayley-Menger determinant rank conditions and DD+AR fixed-point '
                        'termination. (REV 1.2: "verified" wording withdrawn.)'}],
 'governing_law': 'DD+AR Closure · Cayley-Menger det(B_5) = 0',
 'governing_law_latex': r"\mathrm{DD}+\mathrm{AR}\;\text{Closure}, \\ \det(B_5) = 0 \;(\text{Cayley–Menger})",
 'volume': 3,
 'volume_code': 'VOL. 03',
 'reading_time': '8 MIN READ',
 'word_count': '2,070 WORDS',
 'scite': dict(_SCITE)}

LONGFORM_DATA = {'reading_time': '8 MIN READ',
 'word_count': '2,070 WORDS',
 'scite': dict(_SCITE),
 'why_it_matters': 'A loose four-bar wooden frame sways out of square until one diagonal slat braces opposite corners into two rigid triangles—an everyday picture for how an added helper line can unlock a stalled geometry argument.',
 'act1_title': (
     'Act I — Choosing which extra line to draw'
 ),
 'act1_dropcap': "In Book I, Proposition 47 of Euclid's Elements, the square on a right triangle's hypotenuse equals the sum of the squares on the other two sides. The classical argument draws extra lines from vertices of the squares to opposite corners, forming pairs of triangles with equal area. Choosing which extra line to draw is the inventive step that automated geometry programs struggled to find.",
 'act1_plain_bridge': 'In plain words, tackling a hard geometry problem can feel like walking through a dark house. Familiar rules for angles, parallel lines, and circles may not open the next door. Sometimes the way forward is to add a helper line or point to the drawing, after which the rules you already have apply again. A program limited to what is already drawn cannot add that point. AlphaGeometry pairs a rule-applying engine with a neural model that suggests helper points. This folio makes no claim beyond plane geometry problems.',
 'act1_body': 'In January 2024, Trieu Trinh, Yuhuai Wu, Quoc Le, He He, and Thang Luong reported AlphaGeometry in Nature (DOI 10.1038/s41586-023-06747-5). A neural language model, trained from scratch on about 100 million synthetic theorems and deductions, guides a symbolic engine. The engine combines a Deductive Database with Algebraic Rules (DD+AR) to derive consequences from the premises; when it stalls, the neural model proposes an auxiliary construction and deduction resumes. On 30 olympiad-level test problems, the paper reports 25 solved against 10 for the previous best method, approaching an average International Mathematical Olympiad gold medalist. In 2025, Chervonyi et al. reported AlphaGeometry2 (arXiv:2502.03544), raising the solve rate on IMO 2000–2024 geometry problems from 54% to 84%.',
 'act1_stakes': 'Automated geometry deduction has followed two main routes. Algebraic methods, developed by Wu Wen-Tsun, turn geometric statements into polynomial equations. Synthetic methods apply step-by-step rules closer to human arguments. Chou, Gao, and Zhang (1994) aimed at automated proofs that people can read. AlphaGeometry keeps deductions inside a symbolic engine while delegating auxiliary point proposals to a neural model, producing human-readable steps that can be checked line by line.',
 'pullquote': 'Symbolic deduction can only use objects that are already in the diagram; a neural '
              'model proposes an auxiliary point, and the symbolic engine then checks whether it '
              'helps.',
 'chronology': [('300 BCE',
                 "Euclid's Elements uses auxiliary constructions in Book I, Proposition 47 "
                 "('Bride's Chair')."),
                ('1841 and 1928',
                 'Arthur Cayley (1841) and Karl Menger (1928) give determinant criteria for '
                 'realizing pairwise distances in Euclidean space.'),
                ('Late 1970s',
                 'Wu Wen-Tsun develops algebraic methods for automated geometry deductions via '
                 'characteristic sets.'),
                ('2024',
                 'Trinh et al. publish AlphaGeometry in Nature (DOI 10.1038/s41586-023-06747-5), '
                 'reporting 25 of 30 olympiad-level problems solved.'),
                ('2025',
                 'Chervonyi et al. report AlphaGeometry2 solving 84% of IMO geometry problems from '
                 '2000 to 2024, against 54% for the first version (arXiv:2502.03544).')],
 'act2_title': 'Act II — How It Works: DD+AR Closure and Cayley–Menger Distance Geometry',
 'act2_analogy': 'A four-bar wooden picture frame pinned loosely at its corners tilts into a leaning rhombus when you nudge the top rail. Nail one diagonal slat across opposite corners, and the frame locks into two rigid triangles. Where the analogy stops: a wooden slat blocks physical motion in a frame, whereas an auxiliary point in plane geometry only adds incidences for deduction rules to test.',
 'act2_plain_primer': 'On this page, Slider 1 (Auxiliary Construction Depth, 1 to 8, default k_aux = 3) and Slider 2 (Constraint Graph Density, 2.5 to 6.0, default α = 4.26) adjust the live parameter labels and the illustrative 3D view in Act III. The four readout cards stay fixed reference text from the cited papers and illustrative counts (14 to 47 invariants). Neither slider runs AlphaGeometry or crosses a calculated phase threshold.',
 'distill_diagram': {'analogy_title': 'Diagonal Cross-Braced Frame',
                     'analogy_sub': 'One diagonal slat locks a loose four-bar frame into rigid triangles',
                     'force_a_title': 'Neural Auxiliary Proposal (X_aux)',
                     'force_a_sub': 'Adds a point or circle so stalled DD+AR forward chaining can resume',
                     'force_b_title': 'Premise-Only Saturation',
                     'force_b_sub': 'Rules restricted to initial points stall at an incomplete fixed point',
                     'threshold_title': 'Symbolic Closure Contrast (Illustrative)',
                     'threshold_pass': 'Closure grows from 14 to 47 invariants after X_aux (fixed illustrative values)',
                     'threshold_fail': 'Premise-only graph stalls before reaching the target relation'},
 'act2_intuition': 'Inside AlphaGeometry, the symbolic engine tracks collinearities, concyclic points, and angle or ratio relations by forward chaining. When premise rules saturate at an incomplete fixed point, the neural model proposes an auxiliary construction X_aux—such as a point or circle—and symbolic deduction resumes. The counts 14 and 47 shown here are fixed illustrative values for a closure before and after adding one point, not figures from Trinh et al.',
 'act2_deepening': 'Within DD+AR, the Deductive Database applies incidence rules while Algebraic Rules handle linear angle, ratio, and distance relations. Separately, classical distance geometry uses the Cayley–Menger determinant (Cayley 1841; Menger 1928): five points in three-dimensional Euclidean space satisfy det(B_5) = 0 for their pairwise squared distances. Here det(B_5) = 0 serves only as a textbook rigidity illustration, not an AlphaGeometry calculation.',
 'walkthrough': ['Experiment 1 (Fixed Reference Readouts): Read how adding one auxiliary '
                 'point X_aux is illustrated by fixed closure counts (14 base incidences to '
                 '47 invariants; fixed text).',
                 'Experiment 2 (Depth & Density Sliders): Move Slider 1 (k_aux) and Slider 2 (α) '
                 'to update the parameter labels and 3D view while the four readout cards stay fixed text.',
                 'Experiment 3 (Cayley–Menger Condition): Step through Stages 1 to 4 to compare '
                 'DD+AR plane deduction with the 3D distance relation det(B_5) = 0.'],
 'act4_title': 'Act IV — Formal Theorem Libraries & Analogy Limits',
 'act4_human_ai': 'Step-by-step geometric arguments can also be formalized in interactive theorem provers such as Lean. Readers interested in machine-checked mathematics and physics libraries could look at Mathlib (DOI 10.1145/3372885.3373824) and PhysLib, introduced as HepLean (DOI 10.1016/j.cpc.2024.109457; hosted at leanprover-community/physlib). This folio ran no Lean formalization and makes no claim about structural biology or civil engineering.',
 'act4_deepening': "Translating synthetic geometry traces from a neuro-symbolic search engine into Lean 4 terms remains a separate engineering task not performed or reported on this page. Open problems—such as extending auxiliary-construction search beyond Euclidean plane geometry—lie outside this folio's scope.",
 'cf_bridge': 'This bridge is an analogy the folio draws and nothing more. Fiedorczuk & Chen '
              '(2022, DOI 10.1126/science.ade2216; PDB 8EIQ) report cryo-electron microscopy '
              'structures of Δ508 CFTR with modulators. The folio borrows only the picture of an '
              'added point fixing a shape. It makes no claim about how any drug works, and nothing '
              'here is medical advice.',
 'sources': ['Trinh, T. H., Wu, Y., Le, Q. V., He, H., & Luong, T. (2024). Solving olympiad '
             'geometry without human demonstrations. Nature, 625, 476–482. DOI: '
             '10.1038/s41586-023-06747-5.',
             'Chervonyi, Y., Trinh, T. H., Olšák, M., et al. (2025). Gold-medalist performance in '
             'solving olympiad geometry with AlphaGeometry2. arXiv:2502.03544.',
             'Chou, S. C., Gao, X. S., & Zhang, J. Z. (1994). Machine Proofs in Geometry: '
             'Automated Production of Readable Proofs for Geometry Theorems. World Scientific.',
             'Fiedorczuk, K., & Chen, J. (2022). Molecular structures reveal synergistic rescue '
             'of Δ508 CFTR by Trikafta modulators (PDB 8EIQ). Science, 378(6617), 284–290. '
             'DOI: 10.1126/science.ade2216.',
             'Tooby-Smith, J. (2025). HepLean: Digitalising high energy physics. Computer Physics '
             'Communications, 308, 109457. DOI: 10.1016/j.cpc.2024.109457 (repository now '
             'leanprover-community/physlib, formerly HEPLean/PhysLean).',
             'The mathlib Community (2020). The Lean mathematical library (CPP 2020), '
             '367–381. DOI: 10.1145/3372885.3373824.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Neuro-symbolic '
        'auxiliary construction X_aux fixing a triangle (illustration, not data)">\n'
        '            <circle cx="220" cy="112" r="78" fill="none" stroke="currentColor" '
        'stroke-opacity="0.35" stroke-width="1.5"/>\n'
        '            <polygon points="155,152 285,152 220,42" fill="var(--tp-prussian)" '
        'fill-opacity="0.12" stroke="var(--tp-prussian)" stroke-width="2.5"/>\n'
        '            <circle cx="220" cy="112" r="6" fill="var(--tp-minium)"/>\n'
        '            <line x1="155" y1="152" x2="220" y2="112" stroke="var(--tp-minium)" '
        'stroke-width="2" stroke-dasharray="4,3"/>\n'
        '            <line x1="285" y1="152" x2="220" y2="112" stroke="var(--tp-minium)" '
        'stroke-width="2" stroke-dasharray="4,3"/>\n'
        '            <line x1="220" y1="42" x2="220" y2="112" stroke="var(--tp-minium)" '
        'stroke-width="2" stroke-dasharray="4,3"/>\n'
        '            <text x="132" y="162" text-anchor="end" font-size="12" fill="currentColor">Point A</text>\n'
        '            <text x="308" y="162" font-size="12" fill="currentColor">Point B</text>\n'
        '            <text x="220" y="24" text-anchor="middle" font-size="12" fill="currentColor">Point C</text>\n'
        '            <text x="220" y="142" text-anchor="middle" font-size="12" fill="var(--tp-minium)">X_aux</text>\n'
        '            <rect x="375" y="45" width="285" height="130" fill="none" '
        'stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '            <text x="390" y="72" font-size="12" fill="var(--tp-verdigris)">DD+AR + '
        'Cayley-Menger Closure</text>\n'
        '            <text x="390" y="98" font-size="12" fill="currentColor">Incidences: 14 → '
        '47 (illustrative)</text>\n'
        '            <text x="390" y="122" font-size="12" fill="currentColor">det(B_5) = 0 for '
        '5 points in R^3</text>\n'
        '            <text x="390" y="146" font-size="12" fill="var(--tp-prussian)">Fixed illustration, '
        'not a measurement</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Clear glass disc on a white plinth etched with a circle and inscribed triangle crossed by one fine amber line.',
 'caption': 'Conceptual Vision Plate M.05-V (Imagining What It Would Look Like) · Artistic '
            'geometric visualization imagining brass compass-and-straightedge circles and a '
            'crimson auxiliary point locking a 3D triangulated truss.'}

DISPATCH = {'kicker': 'REPORTED RESULTS · DEEPMIND ALPHAGEOMETRY AND ALPHAGEOMETRY2',
 'headline': 'AlphaGeometry Reports 25 of 30 Olympiad Problems; AlphaGeometry2 Reports 84% of IMO '
             'Geometry 2000–2024',
 'body': 'Published in Nature by Trinh, Wu, Le, He & Luong (DOI 10.1038/s41586-023-06747-5), '
         'AlphaGeometry pairs a symbolic deduction engine with a neural model, trained on about '
         '100 million synthetic theorems, that proposes auxiliary constructions, and reports 25 '
         'of 30 olympiad-level test problems solved. A follow-up report on AlphaGeometry2 '
         '(arXiv:2502.03544) states an 84% solving rate on IMO geometry problems from 2000 to '
         '2024. This site reports these results and did not reproduce them.'}

META_3D = ('Auxiliary Construction Polyhedral Surface (illustration, not data)',
 'X/Z: Illustrative Parameter Grid · Y: Piecewise-Linear Cone Surface (illustration, not data)')

ES_TRANSLATION = {'title_es': 'Búsqueda Deductiva Neuro-Simbólica (AlphaGeometry 2): Construcciones Auxiliares y '
             'Geometría de Distancias de Cayley–Menger',
 'subtitle_es': 'Cómo AlphaGeometry une un motor simbólico de Base de Datos Deductiva y Reglas '
                'Algebraicas (DD+AR) con un modelo neuronal que sugiere puntos auxiliares, según '
                'Nature y el informe de AlphaGeometry2. Fijar un marco con un punto de apoyo es '
                'una imagen propia de este folio, y cualquier paralelo con proteínas es solo analogía.',
 'why_es': 'Un marco suelto de cuatro barras se inclina fuera de escuadra hasta que un listón '
           'diagonal une dos esquinas opuestas en triángulos rígidos: una imagen cotidiana de '
           'cómo un trazo auxiliar puede destrabar un argumento geométrico.',
 'bridge_es': 'Es solo una analogía de este folio: Fiedorczuk y Chen (2022, DOI '
              '10.1126/science.ade2216; PDB 8EIQ) reportan estructuras de crio-microscopía '
              'electrónica de la CFTR Δ508 con moduladores. El folio toma prestada únicamente la '
              'imagen de un punto añadido que fija una forma. No afirma nada sobre cómo actúa '
              'ningún medicamento, y nada de esto es asesoría médica.',
 'plain_es': 'En palabras sencillas, abordar un problema difícil de geometría se parece a recorrer una casa a oscuras. Las reglas conocidas sobre ángulos, rectas paralelas y círculos pueden no abrir la siguiente puerta. A veces el camino es añadir una línea o un punto auxiliar al dibujo, y entonces las reglas que ya teníamos vuelven a servir. Un programa limitado a lo ya trazado no puede agregar ese punto. AlphaGeometry combina un motor de reglas con un modelo neuronal que sugiere puntos auxiliares. Este folio no afirma usos fuera de la geometría plana.',
 'deep_es': '',
 'act1_title_es': (
     'Acto I — Elegir qué línea auxiliar trazar'
 ),
 'act1_dropcap_es': 'En el Libro I, Proposición 47 de los Elementos de Euclides, el cuadrado sobre la hipotenusa de un triángulo rectángulo equivale a la suma de los cuadrados sobre los otros dos lados. El argumento clásico traza líneas adicionales desde los vértices de los cuadrados hacia las esquinas opuestas, formando pares de triángulos de igual área. Elegir qué línea auxiliar trazar es el paso creativo que más costó automatizar en geometría.',
 'act1_body_es': 'En enero de 2024, Trieu Trinh, Yuhuai Wu, Quoc Le, He He y Thang Luong presentaron AlphaGeometry en Nature (DOI 10.1038/s41586-023-06747-5). Un modelo neuronal de lenguaje, entrenado desde cero con unos 100 millones de teoremas y deducciones sintéticas, guía a un motor simbólico. El motor combina una Base de Datos Deductiva con Reglas Algebraicas (DD+AR); cuando se estanca, el modelo neuronal propone una construcción auxiliar y la deducción continúa. En 30 problemas de nivel olímpico, el artículo reporta 25 resueltos frente a 10 del mejor método previo, acercándose al desempeño promedio de una medalla de oro en la Olimpiada Internacional de Matemática. En 2025, Chervonyi et al. reportaron AlphaGeometry2 (arXiv:2502.03544), elevando la tasa de resolución en geometría de la IMO (2000–2024) del 54% al 84%.',
 'act1_stakes_es': 'La deducción automática en geometría ha seguido dos vías principales. Los métodos algebraicos, desarrollados por Wu Wen-Tsun, traducen enunciados geométricos a ecuaciones polinómicas. Los métodos sintéticos aplican reglas paso a paso cercanas a un argumento humano. Chou, Gao y Zhang (1994) buscaron demostraciones automáticas que una persona pudiera leer. AlphaGeometry mantiene cada deducción en el motor simbólico y delega al modelo neuronal las propuestas auxiliares, generando pasos legibles y verificables línea por línea.',
 'pullquote_es': 'La deducción simbólica solo puede usar objetos que ya estén en el diagrama; un modelo neuronal propone un punto auxiliar y luego el motor simbólico verifica si este ayuda.',
 'act2_analogy_es': 'Un marco de madera de cuatro barras articuladas en las esquinas se inclina como un rombo en cuanto empujas el travesaño superior. Si fijas un listón diagonal entre dos esquinas opuestas, el marco queda bloqueado en dos triángulos rígidos. Donde termina la analogía: un listón bloquea el movimiento físico de un marco, mientras que un punto auxiliar en geometría plana solo aporta nuevas incidencias para que las reglas deductivas las evalúen.',
 'act2_plain_primer_es': 'En esta página, el Deslizador 1 (profundidad de construcción auxiliar, de 1 a 8, valor inicial k_aux = 3) y el Deslizador 2 (densidad del grafo de restricciones, de 2.5 a 6.0, valor inicial α = 4.26) ajustan las etiquetas en vivo y la vista 3D ilustrativa del Acto III. Las cuatro tarjetas de lectura permanecen como texto fijo de referencia; ningún deslizador ejecuta AlphaGeometry ni calcula un umbral crítico.',
 'act2_intuition_es': 'Dentro de AlphaGeometry, el motor simbólico registra colinealidades, puntos concíclicos y relaciones de ángulos o razones mediante encadenamiento hacia adelante. Cuando las reglas sobre las premisas se saturan en un punto fijo incompleto, el modelo neuronal propone una construcción auxiliar X_aux —como un punto o círculo— y la deducción simbólica continúa. Las cifras 14 y 47 de esta página son valores ilustrativos fijos antes y después de añadir un punto, no datos de Trinh et al.',
 'act2_deepening_es': 'En DD+AR, la Base de Datos Deductiva aplica reglas de incidencia mientras que las Reglas Algebraicas manejan relaciones lineales de ángulos, razones y distancias. Aparte, la geometría de distancias usa el determinante de Cayley–Menger (Cayley 1841; Menger 1928): cinco puntos en el espacio euclidiano tridimensional cumplen det(B_5) = 0 para sus distancias al cuadrado. Aquí det(B_5) = 0 ilustra una condición clásica de rigidez y no un cálculo de AlphaGeometry.',
 'act4_human_ai_es': 'Los argumentos geométricos paso a paso también pueden formalizarse en asistentes como Lean. Quienes deseen explorar bibliotecas verificadas por computadora en matemáticas y física pueden consultar Mathlib (DOI 10.1145/3372885.3373824) y PhysLib, presentada como HepLean (DOI 10.1016/j.cpc.2024.109457; alojada en leanprover-community/physlib). Este folio no ejecutó formalizaciones en Lean ni formula afirmaciones sobre biología estructural o ingeniería civil.',
 'act4_deepening_es': 'Traducir trazas sintéticas de un buscador neuro-simbólico a términos de Lean 4 sigue siendo una tarea de ingeniería aparte, no realizada ni reportada en esta página. Problemas abiertos, como llevar la búsqueda de construcciones auxiliares más allá de la geometría plana euclidiana, quedan fuera del alcance de este folio.',
 'disc_body_es': 'Publicado en Nature por Trinh, Wu, Le, He & Luong (DOI 10.1038/s41586-023-06747-5), AlphaGeometry combina un motor de deducción simbólica con un modelo neuronal, entrenado con unos 100 millones de teoremas sintéticos, que propone construcciones auxiliares, y reporta la resolución de 25 de 30 problemas de prueba de nivel de olimpiada. Un informe posterior sobre AlphaGeometry2 (arXiv:2502.03544) indica una tasa de resolución del 84% en problemas de geometría de la IMO de 2000 a 2024. Este sitio reporta estos resultados y no los reprodujo.',
 'steps_es': [
     'Etapa 1 (Codificación del grafo de premisas): Traduce incidencias geométricas (colinealidad, conciclicidad, razones de distancia) en un hipergrafo simbólico G_0.',
     'Etapa 2 (Cierre de punto fijo simbólico DD+AR): Ejecuta reglas de la base de datos deductiva y rastreo algebraico de ángulos, razones y distancias hasta la saturación.',
     'Etapa 3 (Construcción auxiliar neuronal X_aux): Propone un punto o círculo auxiliar que conecta componentes deductivos separados.',
     'Etapa 4 (Condición de Cayley-Menger): Cinco puntos en el espacio tridimensional cumplen det(B_5) = 0 para sus distancias al cuadrado. La página usa esto solo para ilustrar una condición clásica de rigidez; no es un cálculo de proteínas.',
 ],
 'rules_es': [
     'Satura la deducción simbólica hacia adelante (DD) y el rastreo lineal algebraico de ángulos, razones y distancias (AR) antes de invocar propuestas auxiliares neuronales.',
     'Revisa las matrices 3D de distancias euclidianas al cuadrado mediante el determinante de Cayley-Menger de cinco puntos det(B_5) = 0 y los menores de k puntos con signo alternante (k = 2, 3, 4).',
     'Di claramente cuando una imagen geométrica es solo una analogía de una estructura biológica, y no hagas ninguna afirmación sobre cómo funciona cualquier fármaco.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Lecturas fijas de referencia): Revisa cómo añadir un punto auxiliar X_aux se ilustra con el conteo fijo de 14 incidencias base a 47 invariantes (texto fijo).',
     'Experimento 2 (Deslizadores de profundidad y densidad): Mueve el Deslizador 1 (k_aux) y el Deslizador 2 (α) para actualizar las etiquetas y la vista 3D mientras las cuatro tarjetas siguen en texto fijo.',
     'Experimento 3 (Condición de Cayley–Menger): Recorre las Etapas 1 a 4 para comparar la deducción plana DD+AR con la relación 3D det(B_5) = 0.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Marco arriostrado con diagonal',
     'analogy_sub': 'Un listón diagonal fija un marco suelto de cuatro barras en triángulos rígidos',
     'force_a_title': 'Propuesta auxiliar neuronal (X_aux)',
     'force_a_sub': 'Añade un punto o círculo para reanudar el encadenamiento DD+AR detenido',
     'force_b_title': 'Saturación solo con premisas',
     'force_b_sub': 'Las reglas limitadas a los puntos iniciales se estancan en un punto fijo incompleto',
     'threshold_title': 'Contraste de cierre simbólico (ilustrativo)',
     'threshold_pass': 'El cierre pasa de 14 a 47 invariantes tras X_aux (valores ilustrativos fijos)',
     'threshold_fail': 'El grafo inicial se satura antes de alcanzar la relación buscada',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL M.05-A · NATURE DOI 10.1038/s41586-023-06747-5',
     'body': 'El artículo de Nature reporta un entrenamiento con unos 100 millones de teoremas y pruebas sintéticas, sin demostraciones humanas, y que AlphaGeometry resolvió 25 de 30 problemas de prueba de nivel de olimpiada, frente a 10 del mejor método anterior.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL M.05-B · UNA ANALOGÍA SIMPLE',
     'body': 'Agregar un punto de apoyo puede fijar la forma de un marco inestable, que es la idea detrás de una construcción auxiliar. El folio dibuja esta imagen junto a estructuras de proteínas solo como una analogía y no hace ninguna afirmación sobre cómo funciona cualquier fármaco.',
 },
}
