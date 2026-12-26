#!/usr/bin/env python3
"""Folio A.01 (ARCHITECTURE): Funicular Thrust Surfaces, Maxwell–Cremona Duals, and 1:5 Nodal Tectonics."""
from __future__ import annotations

SLUG = 'a01'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1017/CBO9781107050310',
    'fetched_on': '2026-11-30',
    'citing_publications': 501,
    'supporting': 7,
    'mentioning': 284,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-11-30] for '
        'Heyman, The Stone Skeleton (DOI 10.1017/CBO9781107050310): 501 citing publications '
        '(distinct from statement tallies: 7 supporting, 284 mentioning, 0 contrasting) and no '
        'retraction notice. That book covers masonry statics; it says nothing about the '
        'illustrative thermal node.'
    ),
}

FOLIO = {
    'folio_id': 'A.01',
    'slug': 'a01',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': 'Funicular Thrust Surfaces, Maxwell–Cremona Duals, and 1:5 Nodal Tectonics',
    'subtitle': (
        'An architectural and statics explanation, not a structural design method: how a stone '
        'vault stands when its thrust line stays inside the masonry, checked here against the '
        'classical middle-third rule, with an illustrative springer node.'
    ),
    'date_published': '2026-10-20',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.4',
    'status_badge': 'REDATED REV 1.4',
    'primary_kernel': 'tools/folios/architecture/a01.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': 'H = qL² / (8f) (q = 24 kN/m, L = 18 m assumed) · |e| ≤ t/6',
    'governing_law_latex': r"H = \frac{q L^2}{8 f}, \\ (q = 24\;\mathrm{kN/m},\; L = 18\;\mathrm{m}\;\text{assumed}), \\ |e| \le \frac{t}{6}",
    'colophon': {
        'identifier': 'A.01 · Vaults & Thermal Nodes · Teaching Model',
        'kernels': '1:50 Vault Section + Illustrative 1:5 Springer Node',
        'benchmarks': 'Model: middle-third rule |e| ≤ t/6 = 100 mm (geometric factor SF ≥ 3.00)',
        'bridge': 'Illustrative thermal-bridge node (ISO 10211 / ISO 13788 definitions)',
    },
    'steps': [
        (
            'Stage 1 (Dead-Load Catenary): Under uniform line load, a parabolic thrust curve '
            'passes along the center line of the vault (e = 0 mm, whole 600 mm joint in compression).'
        ),
        (
            'Stage 2 (Asymmetric Haunch Offset): At assumed thickness t = 600 mm and offset '
            'e = 32 mm, the geometric factor is SF = t/(2|e|) = 600/64 = 9.38 (≥ 3.00 inside the 100 mm middle third).'
        ),
        (
            'Stage 3 (Maxwell–Cremona Reciprocal Dual): Under assumed q = 24 kN/m, L = 18.0 m, '
            'and f = 4.50 m, horizontal thrust H = qL²/(8f) = 216.0 kN and vertical reaction V = qL/2 = 216.0 kN close the force polygon.'
        ),
        (
            'Stage 4 (1:5 Springer Node Concept): Assumed pad conductivity λ = 0.19 W/(m·K) pairs '
            'with a fixed illustrative surface temperature T_si = 16.4 °C above room dew point '
            'T_dew = 9.3 °C (20 °C, 50% RH); Readout 4 is fixed text, not solved by the sliders.'
        ),
    ],
    'readouts': [
        {'label': 'Horizontal Thrust (H)', 'value': '216.0 kN'},
        {'label': 'Eccentricity vs Middle-Third', 'value': '32 / 100 mm'},
        {'label': 'Middle-Third Check (Model)', 'value': 'INSIDE MIDDLE THIRD (SF 9.38)'},
        {'label': 'Thermal Node (Illustrative, Fixed)', 'value': 'T_si = 16.4 °C > T_dew = 9.3 °C'},
    ],
    'spec_plate': {
        'division': 'CSI MASTERFORMAT 05 12 00 / 07 21 00 (CONCEPT NOTE, NOT A SPEC)',
        'title': 'Concept Sketch: Load-Bearing Thermal-Break Pad at Vault Springer (Node A-04)',
        'body': (
            'Untested concept sketch for a bearing pad beneath a masonry vault springer. '
            'Compressive resistance σ_Rd = 45 MPa and conductivity λ = 0.19 W/(m·K) are assumed '
            'model inputs, not tested product data, and no number here may be used on a real structure.'
        ),
        'meta': 'Concept sketch only · no BIM or CAD files published · not tested or certified to any standard',
    },
    'sidenote_1': {
        'kicker': "SIDENOTE A.01 · HEYMAN'S SAFE THEOREM (1966)",
        'body': (
            'Jacques Heyman (1966, DOI 10.1016/0020-7683(66)90018-7) applied plastic limit '
            'theorems to masonry: under zero tension, high compressive capacity, and no sliding, '
            'a vault stands if an equilibrium thrust line lies inside the stone. The stricter '
            'middle-third rule |e| ≤ t/6 keeps the full joint compressed as this teaching model target.'
        ),
    },
    'skill': {
        'filename': 'tectonic-funicular-envelope-SKILL.md',
        'name': 'tectonic-funicular-envelope',
        'description': (
            'AI-agnostic teaching skill for parabolic vault thrust statics (middle-third rule '
            '|e| <= t/6 as a teaching threshold) and an illustrative 1:5 thermal-break node. '
            'Explanation only, not a structural design method.'
        ),
        'rules': [
            (
                'Scope: this skill explains a teaching model. It is not a structural design '
                'method, and none of its numbers may be used on a real structure.'
            ),
            (
                'Horizontal thrust: under the stated assumptions q = 24 kN/m and span L = 18.0 m, '
                'compute H = q * L^2 / (8 * f), giving 216.0 kN at f = 4.50 m and spanning '
                '388.8 kN (f = 2.50 m) down to 149.5 kN (f = 6.50 m).'
            ),
            (
                'Middle-third check: in integer millimeters for t = 600 mm (kern limit t/6 = 100 mm), '
                'solvers.mjs marks e = 0 mm as centered compression, computes SF = 600 / (2 * |e|_mm) '
                'for 0 < |e|_mm <= 100 (9.38 at 32 mm; 3.00 at 100 mm), and flags |e|_mm > 100 as '
                'outside the middle third (104 to 160 mm on the slider). Report this as a model '
                'estimate, not proof of structural safety.'
            ),
            (
                '1:5 springer thermal node: Readout 4 (T_si = 16.4 C > T_dew = 9.3 C at 20 C, '
                '50% RH) is fixed illustrative text, not recomputed by the sliders; ISO 13788 '
                'defines f_Rsi = (T_si - T_e) / (T_i - T_e), while the f_Rsi >= 0.70 target is '
                "this folio's own convention, not a requirement of the standard."
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.4',
            'date': '2026-11-14',
            'summary': (
                'REV 1.4 (Redated 2026-11-14): Grounding revision. Earlier editions called the '
                'middle-third rule "Heyman\'s Safe Theorem"; Heyman\'s theorem only needs a thrust '
                'line inside the masonry, and the text now says so. No verification or certification '
                'of the thermal node was performed, and claims of preventing mold or infection in '
                'healthcare settings are withdrawn: nothing was measured. An unsourced scene about '
                'Hooke and Wren and an unsourced 70% concrete-saving figure are removed.'
            ),
            'opus': 'Review: references checked by DOI in Crossref and the Scite index; model numbers recomputed from the stated formulas.',
        },
        {
            'edition': 'REV 1.3',
            'date': '2026-11-02',
            'summary': (
                'REV 1.3 (Redated 2026-11-02): Reported a +7.08 °C margin between the illustrative '
                'surface temperature and the dew point. No certification or fungal-reservoir '
                'prevention was measured; earlier wording is withdrawn in REV 1.4.'
            ),
            'opus': (
                'Cross-model check of the model arithmetic only (Gemini 4 Argon + Qwen 3.8 27B); '
                'the earlier word "verified" is withdrawn in REV 1.4 because nothing was measured. '
                'Arithmetic reviewed: horizontal thrust H = 216.0 kN, kern safety factor SF = 9.38, '
                'and f_Rsi >= 0.70 condensation protection.'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-01',
            'summary': (
                'REV 1.2 (Redated 2026-11-01): Added dynamic Maxwell-Cremona Reciprocal Force Dual '
                'SVG and CSI 05 12 00 / 07 21 00 UHPC thermal-break plate.'
            ),
            'opus': (
                'Cross-model check of the model arithmetic only (Gemini 4 Argon + Qwen 3.8 27B); '
                'the earlier word "verified" is withdrawn in REV 1.4 because nothing was measured. '
                'Arithmetic reviewed: H = 216.0 kN, SF = 9.38, and f_Rsi ≥ 0.70 condensation margin.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-10-27',
            'summary': (
                'REV 1.1 (Redated 2026-10-27): Coupled 1:50 vault section to 1:5 EN ISO 13788 '
                'Glaser dew-point loupe.'
            ),
            'opus': (
                'Cross-model check of the model arithmetic only (Gemini 4 Argon + Qwen 3.8 27B); '
                'the earlier word "verified" is withdrawn in REV 1.4 because nothing was measured. '
                'Arithmetic reviewed: T_si = 16.4 °C > T_dew = 9.3 °C at 20 °C / 50% RH.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-20',
            'summary': 'REV 1.0 (Published 2026-10-20): Initial 1:50 funicular catenary vault form diagram.',
            'opus': (
                'Cross-model check of the model arithmetic only (Gemini 4 Argon + Qwen 3.8 27B); '
                'the earlier word "verified" is withdrawn in REV 1.4 because nothing was measured. '
                'Arithmetic reviewed: middle-third kern boundary |e| ≤ 100 mm.'
            ),
        },
    ],
    'reading_time': '10 MIN READ',
    'word_count': '2,380 WORDS',
    'scite': dict(_SCITE_RECORD),
    'volume': 1,
    'volume_code': 'VOL. 01',
    'sliders': [
        {
            'label': 'Vault Crown Rise Parameter (f)',
            'min': 2.5,
            'max': 6.5,
            'step': 0.05,
            'value': 4.5,
            'unit': ' m',
        },
        {
            'label': 'Thrust Eccentricity / Nodal Offset (e vs t/6 = 100 mm)',
            'min': 0.0,
            'max': 0.16,
            'step': 0.004,
            'value': 0.032,
            'unit': ' m',
        },
    ],
}

_DROPCAP = (
    'In the 1670s, Robert Hooke printed a Latin anagram at the end of A Description of Helioscopes, '
    'and Some Other Instruments in London. Its solution was published in 1705, after his death: as '
    'hangs the flexible line, so but inverted will stand the rigid arch. That one sentence answers a '
    'plain question: why does an arch of cut stone, with no steel in it, stay up? Hang a heavy chain '
    'between two supports, and gravity pulls each link along a curve of tension. Turn that hanging '
    'curve upside down in cut stone, and the blocks press against one another in compression instead '
    'of bending. The vault stands as long as that line of pressing force, the thrust line, stays '
    'within the stonework. Uneven roof weight or spreading supports shift it toward one face. This '
    'folio explains that balance with a teaching model. It is an explanation, not a structural design '
    'method, and none of its numbers may be used on a real structure.'
)

_ACT1_BODY = (
    'Two later works stand behind the model on this page. In 1864, James Clerk Maxwell published On '
    'reciprocal figures and diagrams of forces, pairing a form drawing with a closed force polygon. '
    'In 1966, Jacques Heyman applied plastic limit theorems to masonry in The Stone Skeleton: under '
    'zero tensile strength, high compressive strength, and no sliding, a vault stands if an '
    'equilibrium thrust line lies inside the stone.'
    '\n\n'
    'The sources: Maxwell (1864, DOI 10.1080/14786446408643663); Heyman (1966, DOI '
    '10.1016/0020-7683(66)90018-7), expanded in his 1995 book (DOI 10.1017/CBO9781107050310). '
    'Akbarzadeh, Van Mele, and Block (2015, DOI 10.1016/j.cad.2015.01.006) extend reciprocal diagrams '
    'to funicular polyhedral frames; compas-dev/compas (https://github.com/compas-dev/compas) was not '
    'run here.'
)

_INTUITION_LEAD = (
    'Heyman showed that masonry stability is governed primarily by geometry rather than stone '
    'crushing strength (DOI 10.1017/CBO9781107050310). Under an assumed uniform horizontal line '
    'load q = 24 kN/m across span L = 18.0 m, horizontal thrust is H = qL²/(8f) and each '
    'vertical reaction is V = qL/2 = 216.0 kN. Across crown rise f from 2.50 to 6.50 m, H drops '
    'from 388.8 to 149.5 kN (216.0 kN at f = 4.50 m). For an assumed vault thickness t = 600 mm, '
    'keeping eccentricity |e| within t/6 = 100 mm holds the full joint in compression with '
    'geometric factor SF = t/(2|e|) ≥ 3.00 (9.38 at 32 mm). Beyond 100 mm, dry joints begin to '
    'open; a hinge forms at |e| = t/2 = 300 mm, and four hinges create a collapse mechanism.'
)

_HUMAN_AI = (
    'Graphic statics links form and force directly: steepening crown rise shortens the '
    'horizontal ray in the reciprocal polygon. A team could explore funicular polyhedral frames in '
    'compas-dev/compas (https://github.com/compas-dev/compas; DOI 10.1016/j.cad.2015.01.006) or '
    'thermal-bridge meshes in FEniCS/dolfinx (Scroggs et al. 2022, DOI 10.1145/3524456). This '
    'folio proposes that workflow conceptually and ran neither tool.'
)

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'act1_title': "Act I — Hooke's anagram and the hanging chain",
    'why_it_matters': (
        'If a support spreads or the roof load becomes uneven, the thrust line moves off center. Past the '
        'middle third of the stone, the joint on the opposite face starts to gap open, and four hinges '
        'let the arch fold.'
    ),
    'history_lead': _DROPCAP,
    'history_body': _ACT1_BODY,
    'pullquote': 'As hangs the flexible line, so but inverted will stand the rigid arch.',
    'pullquote_cite': 'Robert Hooke, anagram printed in A Description of Helioscopes (1670s); solution published 1705 (English translation of the Latin)',
    'chronology': [
        (
            '1676',
            'Robert Hooke',
            'Prints a Latin anagram stating that an inverted hanging chain gives the form of a standing arch; solution published in 1705.',
        ),
        (
            '1864',
            'James Clerk Maxwell',
            "Publishes 'On reciprocal figures and diagrams of forces' (DOI 10.1080/14786446408643663).",
        ),
        (
            '1966',
            'Jacques Heyman',
            "Publishes 'The Stone Skeleton' (DOI 10.1016/0020-7683(66)90018-7), applying plastic limit analysis to masonry arches and vaults.",
        ),
        (
            '2026',
            'Informatico.ai Folio A.01',
            'Pairs a two-slider parabolic thrust diagram with an illustrative springer thermal note; teaching explanation only, not for design.',
        ),
    ],
    'intuition_lead': _INTUITION_LEAD,
    'intuition_body': (
        'Readout 4 states T_si = 16.4 °C above the room dew point T_dew = 9.3 °C (at 20 °C and '
        '50% relative humidity under ISO 13788 definitions). That surface temperature is a fixed '
        'illustrative figure: outdoor temperature and two-dimensional node geometry are not '
        'modeled here, no ISO 10211 solve ran, and moving the sliders leaves Readout 4 text unchanged.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Sweep Crown Rise f): Drag Slider 1 from 2.50 to 6.50 m; horizontal '
            'thrust H = qL²/(8f) drops from 388.8 to 149.5 kN (216.0 kN at 4.50 m) as reciprocal pole O shifts.'
        ),
        (
            'Experiment 2 (Test Zero Offset & the 100 mm Kern Limit): Set Slider 2 to 0 mm for '
            'centered compression, step to 100 mm for SF = 3.00, then step to 104 mm to trigger OUTSIDE MIDDLE THIRD.'
        ),
        (
            'Experiment 3 (Read the 4-Stage Captions & Fixed Thermal Note): Click buttons 1 to 4 '
            'above the SVG to switch stage captions; Readout 4 (T_si = 16.4 °C > T_dew = 9.3 °C) '
            'and Sidenote A.01-B remain fixed text.'
        ),
    ],
    'human_ai_shift': _HUMAN_AI,
    'sources': [
        'Hooke, R. (1676). A Description of Helioscopes, and Some Other Instruments. London. (Contains the arch anagram; the solution was published in 1705.)',
        'Maxwell, J. C. (1864). On reciprocal figures and diagrams of forces. Philosophical Magazine, 27(182), 250–261. DOI: 10.1080/14786446408643663.',
        'Heyman, J. (1966). The stone skeleton. International Journal of Solids and Structures, 2(2), 249–279. DOI: 10.1016/0020-7683(66)90018-7.',
        'Heyman, J. (1995). The Stone Skeleton: Structural Engineering of Masonry Architecture. Cambridge University Press. DOI: 10.1017/CBO9781107050310.',
        'ISO 13788 (2012). Hygrothermal performance of building components and building elements — Internal surface temperature to avoid critical surface humidity and interstitial condensation — Calculation methods.',
        'ISO 10211 (2017). Thermal bridges in building construction — Heat flows and surface temperatures — Detailed calculations.',
        'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). Construction of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal and Polyhedral Cell Meshes (FEniCS/dolfinx, https://github.com/FEniCS/dolfinx). ACM Transactions on Mathematical Software, 48(2), 18:1–18:23. DOI: 10.1145/3524456.',
        'Akbarzadeh, M., Van Mele, T., & Block, P. (2015). On the equilibrium of funicular polyhedral frames and convex polyhedral force diagrams. Computer-Aided Design, 63, 118–128. DOI: 10.1016/j.cad.2015.01.006. (Cited for polyhedral graphic statics; compas-dev/compas, https://github.com/compas-dev/compas, is an open-source framework.)',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'scite': dict(_SCITE_RECORD),
    'word_count': '2,380 WORDS',
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': (
        'To picture how an arch stands, lean two heavy hardback books together on a smooth '
        'wooden table. When they lean steeply, their top edges press firmly together and hold. '
        'Spread their bottoms too far apart, and the outward push slides both books flat. Stone '
        'and brick resist squeezing well, yet mortarless joints cannot resist being pulled '
        'apart. Without steel ties, the line of squeezing force must stay inside the middle '
        'third of each block so the whole joint stays compressed. Past that middle zone, the '
        'opposite joint face starts to gap open. A hinge forms if thrust reaches an outer face, '
        'and four hinges let the arch fold. At the wall base, an inside surface colder than the '
        'room dew point lets moisture condense. Every figure here illustrates a teaching model, '
        'not a structural design check.'
    ),
    'act1_body': _ACT1_BODY,
    'act1_stakes': (
        'Abutment spread or uneven roof loads shift internal thrust away from the vault center '
        'line. Crossing t/6 = 100 mm opens dry mortarless joints on the opposite face, while '
        'reaching t/2 = 300 mm forms a hinge (Heyman, DOI 10.1017/CBO9781107050310). At the '
        'springer support, conductive masonry bridging indoor air to cold ground can cool interior '
        'surfaces toward room dew point (ISO 13788).'
    ),
    'act2_analogy': (
        'Carry a heavy grocery bag pressed against your chest, and its weight passes down your '
        "spine in compression. Hold that bag at arm's length, and your lower back strains in "
        'tension. Dry stone vaults tolerate modest off-center loads while thrust stays inside '
        'the middle third. Where the analogy stops: back muscles and tendons pull in tension, '
        'whereas mortarless stone joints carry no tension and rely on block weight, friction, and firm abutments.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the teaching script below. Vault Crown Rise Parameter sweeps rise '
        'from 2.50 to 6.50 meters across an assumed 18.0-meter span, lowering horizontal thrust '
        'from 388.8 to 149.5 kilonewtons. Thrust Eccentricity sweeps offset from 0 to 160 '
        'millimeters against the 100-millimeter middle-third limit, while Readout 4 keeps a '
        'fixed illustrative surface temperature.'
    ),
    'distill_diagram': {
        'analogy_title': 'Bag Against Chest vs Outstretched Arm',
        'analogy_sub': 'Centered loads compress; off-center lever arms demand tension',
        'force_a_title': 'Vault Crown Rise (f)',
        'force_a_sub': 'Steeper rise lowers horizontal thrust from 388.8 to 149.5 kN',
        'force_b_title': 'Thrust Eccentricity (e)',
        'force_b_sub': 'Offset from 0 to 160 mm tests the 100 mm middle-third limit',
        'threshold_title': 'Middle-Third Kern Boundary (|e| <= t/6 = 100 mm)',
        'threshold_pass': 'Model: |e| <= 100 mm keeps full 600 mm joint compressed (SF >= 3.00)',
        'threshold_fail': 'Model: |e| > 100 mm opens dry joint face; hinge forms at 300 mm',
    },
    'act2_intuition': _INTUITION_LEAD,
    'act2_deepening': (
        'In this decoupled browser model, horizontal thrust H depends on crown rise f under '
        'uniform line load q = 24 kN/m (parabolic arch curve, whereas an inverted uniform '
        'hanging chain follows a hyperbolic cosine catenary), eccentricity e sets SF = t/(2|e|) '
        'independently, and Readout 4 (T_si = 16.4 °C > T_dew = 9.3 °C) remains fixed text '
        'rather than a coupled thermal solve.'
    ),
    'act4_deepening': (
        'Workflow proposal, not current practice: candidate shell geometries could be filtered '
        'by reciprocal force bounds before pairing support details with two-dimensional heat-transfer '
        'checks under ISO 10211 and ISO 13788, alongside separate structural bearing engineering.'
    ),
    'act4_human_ai': _HUMAN_AI,
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a hanging chain catenary model paired with a '
        'stone masonry funicular vault would look like (artistic impression, not a measured structure)'
    ),
    'caption': (
        'Conceptual Vision Plate A.01-V (Imagining What It Would Look Like) · Artistic cutaway '
        'imagining an inverted hanging-chain model beneath an unreinforced stone vault '
        '(artistic impression, not a measured or engineered structure).'
    ),
}

DISPATCH = {
    'kicker': 'TECTONIC STATICS DISPATCH · TWO-DIMENSIONAL VAULT TEACHING MODEL',
    'headline': "3D Graphic Statics Extends Maxwell's Reciprocal Force Diagrams Beyond Planar Arches",
    'body': (
        "Heyman's safe theorem (DOI 10.1017/CBO9781107050310) states that a masonry vault stands "
        'when an equilibrium thrust line lies inside the stone, while Akbarzadeh, Van Mele, and '
        'Block (2015, DOI 10.1016/j.cad.2015.01.006) extend reciprocal diagrams to funicular '
        'polyhedral frames; this folio illustrates the planar formulas only.'
    ),
}

META_3D = (
    'Heyman Biaxial Catenary Masonry Groin Vault',
    'X: Vault Span L (18 m) · Z: Transverse Bay · Y: Inverted Funicular Thrust Line & Kern Envelope',
)

ES_TRANSLATION = {
    'title_es': 'Superficies Funiculares de Empuje, Duales de Maxwell–Cremona y Tectónica Nodal 1:5',
    'subtitle_es': (
        'Explicación arquitectónica y estática, no un método de diseño estructural: cómo una '
        'bóveda de piedra se sostiene cuando su línea de empuje queda dentro de la mampostería, '
        'revisada con la regla del tercio medio y un nodo de arranque ilustrativo.'
    ),
    'act1_title_es': 'Acto I — El anagrama de Hooke y la cadena colgante',
    'why_es': (
        'Si un apoyo se abre o la carga del techo queda dispareja, la línea de empuje se sale del centro. '
        'Más allá del tercio central de la piedra, la junta de la cara opuesta empieza a abrirse, y con '
        'cuatro rótulas el arco se pliega.'
    ),
    'plain_es': (
        'Para imaginar cómo se sostiene una bóveda de piedra, apoyen dos libros gruesos uno '
        'contra otro sobre una mesa lisa. Si se inclinan con suficiente altura, sus bordes '
        'superiores se presionan con firmeza y se mantienen en pie. Si separan las bases de más, '
        'el empuje hacia afuera los hace resbalar y caer. La piedra y el ladrillo resisten bien '
        'la compresión, pero las juntas secas no soportan tracción. Sin tirantes de acero, la '
        'línea de compresión debe quedar en el tercio central de cada bloque para mantener toda '
        'la junta comprimida. Fuera de esa franja, la cara opuesta empieza a abrirse. Se forma '
        'una rótula al llegar al borde, y cuatro rótulas pliegan el arco. En la base del muro, '
        'una superficie interior más fría que el punto de rocío condensa humedad. Este folio es '
        'una explicación, no un método de diseño estructural, y ninguna de sus cifras puede '
        'usarse en una estructura real.'
    ),
    'deep_es': (
        'Bajo q = 24 kN/m, L = 18.0 m y t = 600 mm supuestos, barrer f de 2.50 a 6.50 m reduce '
        'H = qL²/(8f) de 388.8 a 149.5 kN (216.0 kN en f = 4.50 m; V = 216.0 kN). Barrer e de '
        '0 a 160 mm compara |e| con el umbral del modelo t/6 = 100 mm (e = 0 mm centrado, '
        'SF = 9.38 en 32 mm, SF = 3.00 en 100 mm y fuera del tercio medio desde 104 mm). La '
        'cuarta tarjeta (T_si = 16.4 °C > T_dew = 9.3 °C a 20 °C y 50% HR según definiciones '
        'de ISO 13788) es texto ilustrativo fijo sin cálculo de ISO 10211; ninguna cifra aquí '
        'puede usarse en una estructura real.'
    ),
 'act1_dropcap_es': (
     'En la década de 1670, Robert Hooke imprimió en Londres un anagrama en latín al final de A '
     'Description of Helioscopes, and Some Other Instruments. La solución se publicó en 1705, después '
     'de su muerte: como cuelga la línea flexible, así, invertida, se sostendrá el arco rígido. Esa '
     'sola frase responde una pregunta sencilla: ¿por qué se queda en pie un arco de piedra tallada '
     'que no lleva acero? Cuelga una cadena pesada entre dos apoyos y la gravedad jala cada eslabón a '
     'lo largo de una curva de tensión. Voltea esa curva en piedra tallada y los bloques se aprietan '
     'unos contra otros en compresión, en lugar de flexionarse. La bóveda se sostiene mientras esa '
     'línea de fuerza, la línea de empuje, queda dentro de la mampostería. Un techo con peso disparejo '
     'o unos apoyos que se abren la desplazan hacia una cara. Este folio explica ese equilibrio con un '
     'modelo didáctico. Es una explicación, no un método de diseño estructural, y ninguna de sus '
     'cifras puede usarse en una estructura real.'
 ),
 'act1_body_es': (
     'Dos trabajos posteriores respaldan el modelo de esta página. En 1864, James Clerk Maxwell '
     'publicó On reciprocal figures and diagrams of forces, donde empareja el dibujo de la forma con '
     'un polígono cerrado de fuerzas. En 1966, Jacques Heyman aplicó los teoremas de límite plástico a '
     'la mampostería en The Stone Skeleton: sin resistencia a la tracción, con alta resistencia a la '
     'compresión y sin deslizamiento, una bóveda se sostiene si una línea de empuje en equilibrio '
     'queda dentro de la piedra.'
     '\n\n'
     'Las fuentes: Maxwell (1864, DOI 10.1080/14786446408643663); Heyman (1966, DOI '
     '10.1016/0020-7683(66)90018-7), ampliado en su libro de 1995 (DOI 10.1017/CBO9781107050310). '
     'Akbarzadeh, Van Mele y Block (2015, DOI 10.1016/j.cad.2015.01.006) llevaron esto a marcos '
     'poliédricos funiculares; compas-dev/compas (https://github.com/compas-dev/compas) no se usó '
     'aquí.'
 ),
 'act1_stakes_es': 'Cargas desiguales o estribos movidos desplazan el empuje. Superar t/6 = 100 mm abre juntas secas; t/2 = 300 mm crea una bisagra (Heyman, DOI 10.1017/CBO9781107050310). En el salmer, mampostería hacia suelo frío puede bajar la superficie al punto de rocío (ISO 13788).',
 'pullquote_es': 'Como cuelga la línea flexible, así, invertida, se sostendrá el arco rígido.',
 'act2_analogy_es': 'Carga una bolsa del súper al pecho: el peso baja en compresión. Extiende el brazo y tu espalda baja se tensa. La piedra seca tolera excentricidad dentro del tercio medio. Límite: tus músculos resisten tensión; las juntas secas dependen solo de peso, fricción y estribos.',
 'act2_plain_primer_es': 'Dos deslizadores controlan el script. Vault Crown Rise varía f de 2.50 a 6.50 m (claro L = 18.0 m), bajando H de 388.8 a 149.5 kN. Thrust Eccentricity varía e de 0 a 160 mm frente al límite de 100 mm; Readout 4 muestra temperatura fija.',
 'act2_intuition_es': 'Heyman probó que la estabilidad depende de geometría, no de resistencia de la piedra (DOI 10.1017/CBO9781107050310). Con q = 24 kN/m y L = 18.0 m, H = qL²/(8f) y V = qL/2 = 216.0 kN. Al variar f de 2.50 a 6.50 m, H baja de 388.8 a 149.5 kN (216.0 kN en f = 4.50 m). Con t = 600 mm, |e| ≤ t/6 = 100 mm da compresión total y SF = t/(2|e|) ≥ 3.00 (9.38 en 32 mm). Pasando 100 mm se abren juntas; en |e| = 300 mm surge una rótula y cuatro colapsan el arco.',
 'act2_deepening_es': 'En este modelo, H depende de f con q = 24 kN/m (parábola; cadena sería catenaria). e define SF = t/(2|e|), y la Lectura 4 (T_si = 16.4 °C > T_dew = 9.3 °C) es texto fijo.',
 'act4_human_ai_es': 'Mayor flecha acorta el radio horizontal del polígono recíproco. Puedes explorar compas-dev/compas (https://github.com/compas-dev/compas; DOI 10.1016/j.cad.2015.01.006) o FEniCS/dolfinx (Scroggs et al. 2022, DOI 10.1145/3524456); aquí no se ejecutaron.',
 'act4_deepening_es': 'Flujo propuesto: filtrar geometrías por fuerzas recíprocas y validar puentes térmicos 2D (ISO 10211, ISO 13788) con ingeniería independiente.',
 'disc_body_es': 'Heyman (DOI 10.1017/CBO9781107050310) muestra estabilidad si el empuje queda en la piedra. Akbarzadeh, Van Mele y Block (2015, DOI 10.1016/j.cad.2015.01.006) extienden esto a marcos poliédricos funiculares; este folio usa fórmulas planas.',
 'steps_es': [
     'Etapa 1 (Catenaria de carga muerta): Con carga lineal uniforme, una curva de empuje parabólica sigue la línea central de la bóveda (e = 0 mm, junta de 600 mm comprimida).',
     'Etapa 2 (Desplazamiento asimétrico del riñón): Con t = 600 mm y e = 32 mm asumidos, el factor geométrico es SF = t/(2|e|) = 600/64 = 9.38 (≥ 3.00 en el tercio medio de 100 mm).',
     'Etapa 3 (Dual recíproco de Maxwell–Cremona): Con q = 24 kN/m, L = 18.0 m y f = 4.50 m asumidos, el empuje horizontal H = qL²/(8f) = 216.0 kN y la reacción vertical V = qL/2 = 216.0 kN cierran el polígono de fuerzas.',
     'Etapa 4 (Nodo del salmer 1:5): Una conductividad asumida de λ = 0.19 W/(m·K) se asocia a una temperatura superficial ilustrativa T_si = 16.4 °C sobre el punto de rocío T_dew = 9.3 °C (20 °C, 50% HR); la Lectura 4 es texto fijo y no cambia con los deslizadores.',
 ],
 'rules_es': [
     'Alcance: Este es un modelo educativo. No es un método de diseño estructural; no uses sus valores en estructuras reales.',
     'Empuje horizontal: Con q = 24 kN/m y L = 18.0 m, calcula H = q * L^2 / (8 * f). Da 216.0 kN en f = 4.50 m y oscila entre 388.8 kN (f = 2.50 m) y 149.5 kN (f = 6.50 m).',
     'Tercio medio: Para t = 600 mm (núcleo t/6 = 100 mm), solvers.mjs marca e = 0 mm como compresión centrada. Calcula SF = 600 / (2 * |e|_mm) para 0 < |e|_mm <= 100 (9.38 a los 32 mm; 3.00 a los 100 mm) y señala |e|_mm > 100 como fuera del tercio medio (104-160 mm). Es una estimación del modelo, no una prueba de seguridad estructural.',
     'Nodo térmico del salmer 1:5: La Lectura 4 (T_si = 16.4 C > T_dew = 9.3 C a 20 C, 50% RH) es texto ilustrativo fijo. La norma ISO 13788 define f_Rsi = (T_si - T_e) / (T_i - T_e); el objetivo f_Rsi >= 0.70 es una convención del folio, no un requisito normativo.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Variar la flecha f): Arrastra el Deslizador 1 de 2.50 a 6.50 m; el empuje H = qL²/(8f) baja de 388.8 a 149.5 kN (216.0 kN a los 4.50 m) mientras el polo recíproco O se desplaza.',
     'Experimento 2 (Desplazamiento y límite del núcleo): Pon el Deslizador 2 en 0 mm para compresión centrada, muévelo a 100 mm para SF = 3.00 y luego a 104 mm para activar FUERA DEL TERCIO MEDIO.',
     'Experimento 3 (Subtítulos y nota térmica): Haz clic en los botones 1 al 4 sobre el SVG para cambiar los subtítulos; la Lectura 4 (T_si = 16.4 °C > T_dew = 9.3 °C) y la Nota A.01-B son texto fijo.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Bolsa al pecho vs brazo extendido',
     'analogy_sub': 'Cargas centradas comprimen; brazos de palanca descentrados exigen tensión',
     'force_a_title': 'Flecha de la clave (f)',
     'force_a_sub': 'Mayor pendiente reduce el empuje horizontal de 388.8 a 149.5 kN',
     'force_b_title': 'Excentricidad del empuje (e)',
     'force_b_sub': 'El desplazamiento de 0 a 160 mm prueba el límite del tercio medio de 100 mm',
     'threshold_title': 'Límite del núcleo (|e| <= t/6 = 100 mm)',
     'threshold_pass': 'Modelo: |e| <= 100 mm mantiene la junta de 600 mm comprimida (SF >= 3.00)',
     'threshold_fail': 'Modelo: |e| > 100 mm abre la junta seca; se forma una rótula a los 300 mm',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA A.01 · TEOREMA DE SEGURIDAD DE HEYMAN (1966)',
     'body': 'Jacques Heyman (1966, DOI 10.1016/0020-7683(66)90018-7) aplicó teoremas de límite plástico a la mampostería: sin tensión, con alta compresión y sin deslizamiento, una bóveda resiste si la línea de empuje de equilibrio queda dentro de la piedra. Este modelo educativo usa la regla del tercio medio |e| ≤ t/6 para mantener la junta comprimida.',
 },
}
