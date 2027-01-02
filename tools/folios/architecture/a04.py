#!/usr/bin/env python3
"""Folio A.04 (ARCHITECTURE): From Archigram's Plug-In Megastructures to British High-Tech Exoskeletons: Gerberette Cantilevers, Maxwell Space Frames & Shearing-Layer Pods."""
from __future__ import annotations

SLUG = 'a04'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1016/0020-7683(86)90014-4',
    'fetched_on': '2026-12-29',
    'citing_publications': 874,
    'supporting': 1,
    'mentioning': 533,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-29] for '
        'Pellegrino & Calladine, Matrix analysis of statically and kinematically indeterminate '
        'frameworks (DOI 10.1016/0020-7683(86)90014-4): 874 citing publications (distinct from '
        '541 smart-citation statements: 1 supporting, 533 mentioning, 0 contrasting, 7 unclassified) '
        "and no retraction notice. That paper analyzes pin-jointed framework matrices; it says nothing about gerberettes or this folio's assumed loads."
    ),
}

FOLIO = {
    'folio_id': 'A.04',
    'reference_only_verifier': True,
    'slug': 'a04',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': (
        "From Archigram's Plug-In Megastructures to British High-Tech Exoskeletons: Gerberette "
        'Cantilevers, Maxwell Space Frames & Shearing-Layer Pods'
    ),
    'subtitle': (
        'An architectural and statics explanation, not a structural design method: from '
        "Archigram's 1960s plug-in drawings to the Centre Pompidou cast-steel gerberette lever "
        'and replaceable service modules; no number here may be used on a real structure.'
    ),
    'date_published': '2026-11-01',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.3',
    'status_badge': 'HIGH-TECH & ARCHIGRAM · REV 1.3',
    'primary_kernel': 'skills/architecture/a04/verify_a04_gerberette_exoskeleton.py',
    'kernel_verdict': 'Checked against stdlib gerberette & 3D bay script',
    'kernel_verdict_es': 'Comprobado con el script stdlib de gerberette y crujía 3D',
    'governing_law': 'T_tie = V_p · (a / c) · b − 3j + 6 = s − m · τ_pod ≪ τ_frame',
    'governing_law_latex': r"T_{\mathrm{tie}} = V_p \frac{a}{c}, \\ b - 3j + 6 = s - m, \quad \tau_{\mathrm{pod}} \ll \tau_{\mathrm{frame}}",
    'colophon': {
        'identifier': 'A.04 · Archigram to High-Tech Exoskeletons · Teaching Model',
        'kernels': 'Gerberette Lever T_tie = V_p(a/c) · 8-Joint 3D Bay Matrix · Shearing Layers',
        'benchmarks': (
            'Assumed & illustrative estimates: T_tie = 4,800 × 1.60 / 6.00 = 1,280.0 kN '
            '(V_p assumed) · SF = 3.12 illustrative · about 48 m fixed · 8-joint bay m = 0'
        ),
        'bridge': 'Durable Perimeter Frame + Replaceable Services (Untested Proposal)',
    },
    'sliders': [
        {
            'label': 'Gerberette Cantilever Arm (a)',
            'label_es': 'Brazo Interior de la Gerberette (a)',
            'min': 0.8,
            'max': 2.6,
            'step': 0.05,
            'value': 1.6,
            'unit': ' m',
        },
        {
            'label': 'Exterior Tie-Rod Back-Span (c)',
            'label_es': 'Contra-vano del Tirante Exterior (c)',
            'min': 3.5,
            'max': 8.5,
            'step': 0.1,
            'value': 6.0,
            'unit': ' m',
        },
    ],
    'steps': [
        (
            "Stage 1 (Archigram Plug-In Matrix, 1961–1964): Cook's Plug-In City and Herron's "
            'Walking City picture frames that could carry capsules (Beslioglu 2014, DOI '
            '10.4995/vlc.2014.1829; about 15 yr and 100 yr remain untested illustrative caveats).'
        ),
        (
            'Stage 2 (Pompidou Gerberette Lever, 1971–1977): Under stated assumptions '
            '(V_p = 4,800 kN, a = 1.60 m, c = 6.00 m), estimated T_tie = V_p·(a/c) = 1,280.0 kN '
            'and C_col = 6,080.0 kN (untested model estimates, not real loads).'
        ),
        (
            'Stage 3 (3D Bay Matrix & Perimeter Masts, 1978–1986): In an untested 8-joint, 18-bar '
            'bay, one diagonal per face gives rank 18 (s = 0, m = 0); X-bracing 3 faces gives '
            'rank 15 (s = 3, m = 3; DOI 10.1016/0020-7683(86)90014-4).'
        ),
        (
            "Stage 4 (Brand's Shearing Layers, 1994): Brand separates structure (about 30–300 yr) "
            'from faster-aging services (about 7–15 yr); outside risers could remain an untested '
            'proposal, not verified on buildings.'
        ),
    ],
    'readouts': [
        {
            'label': 'Exoskeleton Clear Span (Reported)',
            'label_es': 'Claro Libre del Exoesqueleto (Reportado)',
            'value': 'About 48 m (fixed reference text)',
            'value_es': 'Unos 48 m (texto fijo de referencia)',
        },
        {
            'label': 'Gerberette Tie-Rod Tension (Model)',
            'label_es': 'Tensión en Tirante Gerberette (Modelo)',
            'value': '1,280.0 kN (SF = 3.12, illustrative)',
            'value_es': '1,280.0 kN (SF = 3.12, ilustrativo)',
        },
        {
            'label': 'Shearing-Layer Ratio (Illustrative)',
            'label_es': 'Razón de Capas de Corte (Ilustrativa)',
            'value': 'τ_pod = 15 yr / τ_frame = 100 yr (fixed text)',
            'value_es': 'τ_pod = 15 años / τ_frame = 100 años (texto fijo)',
        },
        {
            'label': '3D Bay Matrix & Surrogate Tie Check',
            'label_es': 'Matriz de Crujía 3D y Tirante Sustituto',
            'value': 'm = 0 (8-joint bay model) · SF ≥ 1.50 (illustrative)',
            'value_es': 'm = 0 (modelo de crujía de 8 nudos) · SF ≥ 1.50 (ilustrativo)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE A.04-A · ARCHIGRAM, POMPIDOU & UNDOCUMENTED LINKS',
        'body': (
            "Archigram's 1960s issues explored plug-in frames (Cook et al. 1999; Beslioglu "
            '2014, DOI 10.4995/vlc.2014.1829). This folio documents no direct teaching link '
            "between Archigram and Team 4 (Foster and Rogers) or Jan Kaplický's Future Systems."
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.04-B · CONCEPT NOTE · CSI 05 12 13 (NOT A SPEC)',
        'body': (
            'Untested concept sketch, not a structural specification: cast-steel brackets '
            '(illustrative f_y = 355 MPa, Charpy 40 J at −20 °C), exterior tie rods, and '
            'detachable risers. No number here may be used on a real structure.'
        ),
    },
    'skill': {
        'filename': 'archigram-hightech-exoskeleton-SKILL.md',
        'name': 'archigram-hightech-exoskeleton',
        'description': (
            'Untested explanatory statics caveat (not a structural design method, not verified '
            'for construction) estimating gerberette lever balance under stated assumptions, 3D '
            'bay matrix rank, and about 7-15 yr shearing layers; no number may be used on a real structure.'
        ),
        'rules': [
            (
                'Explanatory, untested model only, not a structural design method (no number here '
                'may be used on a real structure): under stated assumptions (V_p = 4,800 kN), '
                'estimate T_tie = V_p * (a / c) and C_col = V_p * (1 + a / c), with surrogate '
                'SF = 3.12 * (1,280 / max(100, T_tie)) flagging SF < 1.50 above 2,662.4 kN.'
            ),
            (
                'Check 3D pin-jointed bay rigidity by equilibrium matrix rank, not b - 3j + 6 = s - m '
                'by itself (Pellegrino & Calladine 1986, DOI 10.1016/0020-7683(86)90014-4): in an '
                'untested 8-joint, 18-bar bay, one diagonal per face gives rank 18 (s = 0, m = 0) '
                'while 3-face X-bracing gives rank 15 (s = 3, m = 3); about 48 m clear span and '
                '15 yr / 100 yr lifetimes remain fixed reference text, not verified on the building.'
            ),
            (
                'Treat separating shorter-lived services (about 7-15 yr in Brand 1994) from '
                'long-lived structure (about 30-300 yr in Brand 1994; Habraken 2021, DOI '
                '10.4324/9781003014713) as an untested concept caveat that might not fit real codes.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.3',
            'date': '2026-11-14',
            'summary': (
                'REV 1.3 (Redated 2026-11-14): Grounding revision. Earlier PASS and COMPAS claims '
                'and unsourced mentorship claims are withdrawn; V_p = 4,800 kN and SF = 3.12 are '
                'labeled assumed and illustrative, fixed readouts and the 2,662.4 kN surrogate '
                'threshold are stated, and the non-design-method boundary is set across Act I, '
                'Spanish summary, and SKILL.md.'
            ),
            'opus': (
                'Review: references checked in Crossref and Scite; Hamzeian (2018, DOI '
                '10.1201/9780429506208-91) documents the Pompidou cast node, and lever estimates '
                'follow under the stated assumptions.'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-02',
            'summary': (
                'REV 1.2 (Redated 2026-11-02): Revised the cast-steel gerberette lever model and '
                'Stewart Brand shearing-layer discussion.'
            ),
            'opus': (
                "Cross-model check (Gemini 4 Argon + Qwen 3.8 27B); earlier 'verified' wording "
                'withdrawn in REV 1.3 because T_tie, SF = 3.12, and m = 0 were not verified.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-01',
            'summary': (
                'REV 1.1 (Redated 2026-11-01): Initial 5-Act monograph from Archigram to British '
                'High-Tech with a gerberette lever model.'
            ),
            'opus': (
                "Cross-model check (Gemini 4 Argon + Qwen 3.8 27B); earlier 'verified' wording "
                'withdrawn in REV 1.3.'
            ),
        },
    ],
    'volume': 2,
    'volume_code': 'VOL. 02',
    'reading_time': '9 MIN READ',
    'word_count': '2,300 WORDS',
    'scite': _SCITE_RECORD,
}

LONGFORM_DATA = {
    'reading_time': '9 MIN READ',
    'act1_title': 'Act I — From Plug-In City to the Centre Pompidou',
    'word_count': '2,300 WORDS',
    'scite': _SCITE_RECORD,
    'why_it_matters': (
        'Burying about 15-year pipes inside about 100-year bearing walls may turn repairs into '
        'demolition. Putting columns, cast-steel levers, and risers outside the glass could keep '
        'floors open while services stay reachable—an untested explanation, not a structural '
        'design method.'
    ),
    'pullquote': (
        'Archigram drew replaceable capsules in 1964 (Beslioglu 2014, DOI 10.4995/vlc.2014.1829); '
        'at the Centre Pompidou, Piano, Rogers, and Rice placed gerberettes and ducts outside so '
        'floors of about 48 m stayed open (Rice 1994; Hamzeian 2018, DOI 10.1201/9780429506208-91).'
    ),
    'pullquote_cite': 'Editorial Synthesis · Archigram (1964) to Centre Pompidou (1977) & Brand (1994)',
    'chronology': [
        (
            '1961–1964',
            'Archigram (Cook, Herron, Chalk, Crompton, Webb, Greene)',
            'Publish Archigram 1–4, Plug-In City, and Walking City, separating frame from '
            'capsules (Cook et al. 1999; Beslioglu 2014, DOI 10.4995/vlc.2014.1829).',
        ),
        (
            '1961–1972',
            'Cedric Price (Fun Palace) & N. J. Habraken (Supports)',
            'Propose reconfigurable matrices (Mathews 2006, DOI 10.1111/j.1531-314x.2006.00032.x) '
            'and shared supports with changeable infill (Habraken 2021, DOI 10.4324/9781003014713).',
        ),
        (
            '1971–1977',
            'Renzo Piano, Richard Rogers & Peter Rice (Centre Pompidou)',
            'Develop cast-steel gerberettes and exterior ducts around floors of about 48 m '
            '(Rice 1994; Hamzeian 2018, DOI 10.1201/9780429506208-91).',
        ),
        (
            '1978–1986',
            "Norman Foster (HSBC Hong Kong) & Richard Rogers (Lloyd's)",
            "Hang floors from masts (HSBC) and place service towers outside floor plates (Lloyd's).",
        ),
        (
            '1994',
            'Stewart Brand',
            "Publishes How Buildings Learn, adapting Duffy's shearing layers for structure "
            '(about 30–300 yr) and services (about 7–15 yr; Brand 1994).',
        ),
    ],
    'walkthrough': [
        (
            'Experiment 1 (Step Through Four Stages): Select buttons 1 through 4 in the stage '
            "stepper above to move from Cook's 1964 Plug-In City to the Pompidou gerberette lever, "
            "an 8-joint 3D braced bay check, and Brand's shearing layers."
        ),
        (
            'Experiment 2 (Sweep Lever Arms & Surrogate Alert): Drag Gerberette Cantilever Arm a '
            '(0.80–2.60 m) and Exterior Tie-Rod Back-Span c (3.50–8.50 m). Estimated T_tie spans '
            '451.8 kN (SF = 8.84) to 3,565.7 kN (SF = 1.12), crossing SF < 1.50 above 2,662.4 kN '
            '(at a = 1.95 m, c = 3.50 m, T_tie = 2,674.3 kN, SF = 1.49), while about 48 m and '
            '15 yr / 100 yr stay fixed text.'
        ),
        (
            'Experiment 3 (Run the Stdlib Checker): Download verify_a04_gerberette_exoskeleton.py '
            'and SKILL.md below; run --planted-defect to watch naive scalar bar counting fail.'
        ),
    ],
    'sources': [
        'Maxwell, J. C. (1864). L. On the calculation of the equilibrium and stiffness of frames. The London, '
        'Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 27(182), 294–299. DOI: '
        '10.1080/14786446408643668.',
        'Cook, P., Chalk, W., Crompton, D., Greene, D., Herron, R., & Webb, M. (1961–1974 / 1999). Archigram. '
        'Princeton Architectural Press.',
        'Beslioglu, B. (2014). The Critical Approach of "Plug" in Re-Conceptualisation of Architectural Program. '
        'VLC arquitectura. Research Journal, 1(1), 59–76. DOI: 10.4995/vlc.2014.1829.',
        'Mathews, S. (2006). The Fun Palace as Virtual Architecture: Cedric Price and the Practices of '
        'Indeterminacy. Journal of Architectural Education, 59(3), 39–48. DOI: '
        '10.1111/j.1531-314x.2006.00032.x.',
        'Habraken, N. J. (2021; orig. 1961 / 1972). Supports: An Alternative to Mass Housing. Routledge. DOI: '
        '10.4324/9781003014713.',
        'Rice, P. (1994). An Engineer Imagines. Artemis, London.',
        "Hamzeian, B. (2018). The evolution of the cast node of the Pompidou Centre: From the 'friction collar' "
        "to the 'gerberette'. Building Knowledge, Constructing Histories (6ICCH), Taylor & Francis. DOI: "
        '10.1201/9780429506208-91.',
        'Calladine, C. R. (1978). Buckminster Fuller\'s "Tensegrity" structures and Clerk Maxwell\'s rules for the '
        'construction of stiff frames. International Journal of Solids and Structures, 14(2), 161–172. DOI: '
        '10.1016/0020-7683(78)90052-5.',
        'Pellegrino, S., & Calladine, C. R. (1986). Matrix analysis of statically and kinematically indeterminate '
        'frameworks. International Journal of Solids and Structures, 22(4), 409–428. DOI: '
        '10.1016/0020-7683(86)90014-4.',
        "Brand, S. (1994). How Buildings Learn: What Happens After They're Built. Viking Press.",
        'Akbarzadeh, M., Van Mele, T., & Block, P. (2015). On the equilibrium of funicular polyhedral frames and '
        'convex polyhedral force diagrams. Computer-Aided Design, 63, 118–128. DOI: 10.1016/j.cad.2015.01.006. '
        '(Cited for graphic statics; compas-dev/compas, https://github.com/compas-dev/compas, is a separate '
        'open-source framework.)',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations '
        'and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
        '882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-labelledby="tp-a04-svg-title" '
        'aria-label="Archigram Plug-In Megastructure to British High-Tech Exoskeleton Gerberette &amp; Shearing Layers" '
        'data-aria-en="Archigram Plug-In Megastructure to British High-Tech Exoskeleton Gerberette &amp; Shearing Layers" '
        'data-aria-es="De la megaestructura Plug-In de Archigram al exoesqueleto High-Tech con gerberette y capas de corte">\n'
        '            <title id="tp-a04-svg-title" data-en="Perimeter gerberette rocker cantilever, ~48 m clear span, and exterior service pods" '
        'data-es="Ménsula balancín gerberette perimetral, claro libre de ~48 m y módulos exteriores de servicios">'
        'Perimeter gerberette rocker cantilever, ~48 m clear span, and exterior service pods</title>\n'
        '            <rect id="tp-a04-bay" x="175" y="34" width="330" height="145" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="2.5"/>\n'
        '            <path id="tp-a04-truss-1" data-custom-curve="1" class="tp-svg-flow-line" d="M 175 82 Q 340 86 505 82" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="2.5" stroke-dasharray="6,4"/>\n'
        '            <path id="tp-a04-truss-2" data-custom-curve="1" class="tp-svg-flow-line" d="M 175 130 Q 340 134 505 130" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="2.5" stroke-dasharray="6,4"/>\n'
        '            <line x1="145" y1="24" x2="145" y2="190" stroke="var(--tp-ink)" stroke-width="4.5"/>\n'
        '            <line x1="535" y1="24" x2="535" y2="190" stroke="var(--tp-ink)" stroke-width="4.5"/>\n'
        '            <line id="tp-a04-tie-l" class="tp-svg-flow-line" x1="95" y1="24" x2="95" y2="190" '
        'stroke="var(--tp-minium)" stroke-width="2.8" stroke-dasharray="5,3"/>\n'
        '            <line id="tp-a04-tie-r" class="tp-svg-flow-line" x1="585" y1="24" x2="585" y2="190" '
        'stroke="var(--tp-minium)" stroke-width="2.8" stroke-dasharray="5,3"/>\n'
        '            <polygon id="tp-a04-gerberette-1" points="95,82 145,73 175,82 145,91" fill="var(--tp-minium)"/>\n'
        '            <polygon id="tp-a04-gerberette-2" points="95,130 145,121 175,130 145,139" '
        'fill="var(--tp-minium)"/>\n'
        '            <rect id="tp-a04-pod-1" x="548" y="42" width="68" height="36" rx="3" fill="var(--tp-verdigris)" '
        'fill-opacity="0.26" stroke="var(--tp-verdigris)" stroke-width="2"/>\n'
        '            <rect id="tp-a04-pod-2" x="548" y="92" width="68" height="36" rx="3" fill="var(--tp-verdigris)" '
        'fill-opacity="0.26" stroke="var(--tp-verdigris)" stroke-width="2"/>\n'
        '            <rect id="tp-a04-pod-3" x="548" y="142" width="68" height="36" rx="3" fill="var(--tp-verdigris)" '
        'fill-opacity="0.26" stroke="var(--tp-verdigris)" stroke-width="2"/>\n'
        '            <text x="215" y="62" font-size="11" font-weight="700" fill="var(--tp-prussian)" '
        'data-en="Column-Free Clear Span (~48 m)" data-es="Claro Libre sin Columnas (~48 m)">Column-Free '
        'Clear Span (~48 m)</text>\n'
        '            <text x="205" y="110" font-size="10.5" fill="currentColor" '
        'data-en="Open Interior Space Plan (Brand τ = 3–30 yr)" data-es="Planta Interior Abierta (Brand τ = 3–30 años)">Open Interior Space Plan '
        '(Brand τ = 3–30 yr)</text>\n'
        '            <text x="205" y="158" font-size="10.5" fill="currentColor" '
        'data-en="Perimeter Exoskeleton Mast &amp; Truss (Illustrative τ = 100 yr)" data-es="Mástil y Armadura Perimetral (τ ilustrativo = 100 años)">Perimeter Exoskeleton Mast &amp; Truss '
        '(Illustrative τ = 100 yr)</text>\n'
        '            <text x="22" y="110" font-size="10" fill="var(--tp-minium)" '
        'data-en="Gerberette + Tie" data-es="Gerberette + Tirante">Gerberette + Tie</text>\n'
        '            <text x="546" y="34" font-size="10" font-weight="700" fill="var(--tp-verdigris)" '
        'data-en="Service Pods" data-es="Módulos">Service Pods</text>\n'
        '            <text id="tp-a04-svg-label" x="135" y="206" font-size="11" fill="currentColor" '
        'data-en="Exoskeleton model · T_tie = 1,280 kN (assumed V_p = 4,800 kN)" '
        'data-es="Modelo de exoesqueleto · T_tie = 1,280 kN (V_p supuesto = 4,800 kN)">Exoskeleton model '
        '· T_tie = 1,280 kN (assumed V_p = 4,800 kN)</text>\n'
        '          </svg>'
    ),
    'act1_dropcap': (
        'In London in 1961, Peter Cook, David Greene, and Michael Webb published the first '
        'broadsheet issue of Archigram. Warren Chalk, Dennis Crompton, and Ron Herron joined '
        'the group by 1963. Brick bearing walls stayed rigid while city life kept shifting. '
        'In 1964, Cook drew Plug-In City and Herron drew Walking City, picturing cranes lifting '
        'replaceable living capsules onto a durable steel frame. Seven years later in Paris, '
        'Renzo Piano, Richard Rogers, and engineer Peter Rice won the Centre Pompidou competition. '
        'Outside the recessed glass facade, cast-steel brackets pivoted on perimeter columns. '
        'Floor trusses rested on short inner arms while exterior tension rods anchored the outer '
        'tips. Stairs, water pipes, and air ducts moved onto the building perimeter, leaving each '
        'gallery floor wide open. This folio is an explanation, not a structural design method, '
        'and none of its numbers may be used on a real structure.'
    ),
    'act1_plain_bridge': (
        'Conventional buildings may resemble a sealed desktop computer whose wires and water pipes '
        'hide inside load-bearing walls. Aged ducts force repair crews to open interior '
        'partitions. Moving columns, braces, and service shafts outside the glass wall turns that '
        'layout inside out. Heavy steel frames could stand for many decades while pipes and room '
        'layouts change far sooner. At each floor edge, a pivoted steel bracket balances interior '
        'floor weight against an outer vertical tension rod. Wide interior halls then stay clear '
        'of intermediate columns. Galleries, offices, and workrooms might shift room partitions '
        'without cutting primary steel. Real retrofits still face local fire caveats, weather '
        'joints, and site limits. Housing studies likewise separate shared supports from '
        'changeable interior rooms. Every figure here is an untested estimate, not a '
        'structural design method, and none may be used on a real structure.'
    ),
    'act1_body': (
        "Archigram's 1961–1974 issues pictured durable frames carrying replaceable parts (Cook "
        'et al. 1999; Beslioglu 2014, DOI 10.4995/vlc.2014.1829). Direct teaching links to '
        'Foster, Rogers, or Kaplický are not yet documented here. At the Centre Pompidou, Rice and '
        'Arup evolved a friction collar into the cast-steel gerberette, leaving floors of about '
        '48 m column-free (Rice 1994; Hamzeian 2018, DOI 10.1201/9780429506208-91). Maxwell '
        '(1864, DOI 10.1080/14786446408643668) gave bar-count rules for stiff frames. Calladine '
        '(1978, DOI 10.1016/0020-7683(78)90052-5) and Pellegrino & Calladine (1986, DOI '
        '10.1016/0020-7683(86)90014-4) extended them to 3D equilibrium matrices; Scite tallies '
        'use Nicholson et al. (2021, DOI 10.1162/qss_a_00146). Readers could simulate frames in '
        'compas-dev/compas (https://github.com/compas-dev/compas; Akbarzadeh et al. 2015, DOI '
        '10.1016/j.cad.2015.01.006).'
    ),
    'act1_stakes': (
        "Embedding pipes and ducts in concrete may tie fast-aging services to long-lived frames. "
        "Brand adapted Duffy's shearing layers: structure may endure about 30–300 years, skin "
        'about 20, services about 7–15, and space plans about 3–30, consistent with Habraken '
        '(Brand 1994; Habraken 2021, DOI 10.4324/9781003014713). Without matrix rank checks '
        '(DOI 10.1016/0020-7683(86)90014-4), bays might hide sway mechanisms.'
    ),
    'act2_analogy': (
        'On a playground seesaw, an adult sitting close to the pivot balances a child sitting '
        'farther out. A gerberette bracket uses that lever: the floor truss bears on a short '
        'inner arm while an exterior tie rod holds down the outer tip. Where the comparison '
        'stops: a wooden seesaw is one plank on a pin, whereas a cast bracket resists shear and '
        'torsion and a 3D bay could sway without diagonal bracing.'
    ),
    'act2_plain_primer': (
        'Under stated assumptions, two sliders drive the untested estimate below. Gerberette '
        'Cantilever Arm sets inner distance from pivot to floor pin (about 0.80 to 2.60 meters); '
        'lengthening it raises tie pull. Exterior Tie-Rod Back-Span sets outer distance to the '
        'tie rod (about 3.50 to 8.50 meters); widening it lowers tie pull, while clear span and '
        'lifetimes stay fixed.'
    ),
    'distill_diagram': {
        'analogy_title': 'Playground Seesaw Lever Equilibrium',
        'analogy_sub': 'Short floor lever balanced by long exterior tension tie',
        'force_a_title': 'Gerberette Cantilever Arm (a)',
        'force_a_sub': 'Lengthens floor-reaction lever arm across the column pivot',
        'force_b_title': 'Exterior Tie-Rod Back-Span (c)',
        'force_b_sub': 'Widens outer tie leverage to reduce downward balancing pull',
        'threshold_title': 'Surrogate Tie Ratio (SF >= 1.50, Illustrative)',
        'threshold_pass': 'Model tie tension at or below 2,662.4 kN (illustrative SF >= 1.50)',
        'threshold_fail': 'Surrogate SF < 1.50 above 2,662.4 kN (untested alert, not a code check)',
    },
    'act2_intuition': (
        'Under stated assumptions, two static checks frame this untested model. First, the '
        'gerberette pivots on a column (Rice 1994; Hamzeian 2018, DOI 10.1201/9780429506208-91): '
        'assumed V_p = 4,800 kN estimates T_tie = V_p · (a / c) = 1,280.0 kN and C_col = 6,080.0 kN '
        'at a = 1.60 m, c = 6.00 m (SF = 3.12). Across [0.80, 2.60] m and [3.50, 8.50] m, '
        'estimated T_tie spans 451.8 to 3,565.7 kN, crossing SF < 1.50 above 2,662.4 kN. Second, '
        'in an untested 8-joint, 18-bar bay (DOI 10.1016/0020-7683(86)90014-4), one diagonal per '
        'face yields rank 18 (s = 0, m = 0), whereas 3-face X-bracing keeps b − 3j + 6 = 0 yet '
        'drops to rank 15 (s = 3, m = 3). Full Pompidou behavior is not verified or simulated '
        'here; about 48 m and 15 yr / 100 yr stay fixed.'
    ),
    'act2_deepening': (
        'Under stated assumptions, a / c sets tie pull and column compression for fixed V_p. '
        'Raising a increases T_tie linearly; widening c lowers tie pull and may open an exterior '
        'zone for risers (Brand 1994). Pinning trusses at rockers could limit column bending '
        '(Rice 1994), whereas tight sites restricting c might raise node shear (Hamzeian 2018, '
        'DOI 10.1201/9780429506208-91).'
    ),
    'act4_deepening': (
        'Untested proposal, not verified in practice: sensors and simulated crane paths could '
        'monitor forces during riser swaps. Pairing support-infill caveats (Habraken 2021, DOI '
        '10.4324/9781003014713), shearing layers (Brand 1994), and matrix rank checks '
        '(DOI 10.1016/0020-7683(86)90014-4) might ease retrofits under stated assumptions, '
        'though codes and fatigue are not simulated.'
    ),
    'act4_human_ai': (
        "Speculative caveat: Cook's Plug-In City and Herron's Walking City pictured swappable "
        'capsules (Beslioglu 2014, DOI 10.4995/vlc.2014.1829). Teams might one day pair sensors '
        'with logs; nothing here is simulated or approved, and full buildings are not verified.'
    ),
}

PLATE_CAPTION = {
    'alt': (
        "Conceptual visualization imagining what Archigram's Walking City and Plug-In City "
        'combined with British High-Tech cast-steel gerberette exoskeletons and modular service '
        'pods might look like (artistic impression, not a measured structure)'
    ),
    'caption': (
        'Conceptual Vision Plate A.04-V (Imagining What It Would Look Like) · Artistic '
        "architectural visualization imagining Ron Herron's Walking City and Peter Cook's Plug-In "
        'City with cast-steel gerberette cantilevers, exterior tension tie rods, and crane-lifted '
        'service capsules (untested artistic impression, not an engineered structure).'
    ),
}

DISPATCH = {
    'kicker': 'HIGH-TECH & OPEN-BUILDING DISPATCH · ARCHIGRAM PLUG-IN FRAMES TO GERBERETTE STATICS',
    'headline': "From Archigram's 1964 Plug-In Capsules to High-Tech Exoskeletons: A Lever Model of the Gerberette",
    'body': (
        "Connecting Cook & Herron's Plug-In drawings (Beslioglu 2014, DOI 10.4995/vlc.2014.1829) "
        'with Centre Pompidou gerberettes (Hamzeian 2018, DOI 10.1201/9780429506208-91) and '
        'Pellegrino–Calladine matrix rank (DOI 10.1016/0020-7683(86)90014-4), this untested '
        'model estimates T_tie = 1,280.0 kN under stated assumptions; no figure may be used on a real structure.'
    ),
}

META_3D = (
    'High-Tech Cast-Steel Gerberette Cantilever Truss',
    'X: Column-Free Span & Rocker Fulcrum · Z: Structural Bay · Y: Bending Moment & Tension Tie',
)

ES_TRANSLATION = {
    'title_es': (
        'De las Megaestructuras Plug-In de Archigram a los Exoesqueletos High-Tech: Gerberettes, '
        'Marcos de Maxwell y Módulos de Servicios'
    ),
    'subtitle_es': (
        'Explicación arquitectónica y estática, no un método de diseño estructural: de los dibujos '
        'de Archigram a la palanca gerberette del Centro Pompidou y módulos reemplazables; ninguna '
        'cifra aquí puede usarse en una estructura real.'
    ),
    'act1_title_es': 'Acto I — De Plug-In City al Centre Pompidou',
    'why_es': (
        'Empotrar tuberías y ductos de 15 años dentro de muros portantes de 100 años convierte el '
        'mantenimiento en demolición. Colocar columnas, palancas de acero fundido y montantes '
        'fuera del vidrio deja plantas libres con servicios accesibles: una explicación '
        'arquitectónica, no un método de diseño estructural.'
    ),
    'plain_es': (
        'Muchos edificios se parecen a una computadora sellada con tuberías dentro de muros '
        'portantes (Brand 1994). Al llevar columnas y ductos fuera de la fachada (Rice 1994), el '
        'esqueleto se separa del relleno cambiante (Habraken 2021, DOI 10.4324/9781003014713). '
        'Este folio es una explicación conceptual, no un método de diseño estructural, y ninguna '
        'cifra aquí debe usarse en una estructura real.'
    ),
    'deep_es': (
        'En el Centro Pompidou (claros de unos 48 m), el equipo de Rice desarrolló la gerberette '
        '(Hamzeian 2018, DOI 10.1201/9780429506208-91). Con V_p = 4,800 kN supuesto, a = 1.60 m y '
        'c = 6.00 m, T_tie = 1,280.0 kN y C_col = 6,080.0 kN (SF = 3.12); en [0.80, 2.60] m y '
        '[3.50, 8.50] m, T_tie va de 451.8 a 3,565.7 kN con alerta bajo SF = 1.50 sobre 2,662.4 kN. '
        'En una crujía 3D ilustrativa de 8 nudos y 18 barras (DOI 10.1016/0020-7683(86)90014-4), '
        'una diagonal por cara da rango 18 (m = 0), mientras ~48 m y 15/100 años son texto fijo.'
    ),
    'act1_dropcap_es': (
        'En Londres, en 1961, Peter Cook, David Greene y Michael Webb publicaron el primer número '
        'tabloide de Archigram. Warren Chalk, Dennis Crompton y Ron Herron se sumaron para 1963. '
        'Los muros de ladrillo seguían rígidos mientras la vida urbana cambiaba. En 1964, Cook '
        'dibujó Plug-In City y Herron dibujó Walking City, con grúas que montaban cápsulas '
        'reemplazables sobre un bastidor de acero. Siete años después, en París, Renzo Piano, '
        'Richard Rogers y Peter Rice ganaron el concurso del Centre Pompidou. Fuera del vidrio '
        'retranqueado, ménsulas de acero fundido pivotaban sobre columnas perimetrales. Las '
        'armaduras de piso apoyaban en brazos internos cortos y tirantes exteriores anclaban sus '
        'puntas. Escaleras, tuberías y ductos pasaron al perímetro. Este folio es una explicación, '
        'no un método de diseño estructural, y ninguna cifra puede usarse en una estructura real.'
    ),
    'act1_body_es': (
        'Los números de Archigram (1961–1974) imaginaron bastidores duraderos con piezas '
        'reemplazables (Cook et al. 1999; Beslioglu 2014, DOI 10.4995/vlc.2014.1829), sin vínculo '
        'docente directo documentado aquí con Foster, Rogers o Kaplický. En el Centre Pompidou, '
        'Rice y Arup pasaron del collarín de fricción a la gerberette fundida, dejando plantas de '
        'unos 48 m sin columnas (Rice 1994; Hamzeian 2018, DOI 10.1201/9780429506208-91). Maxwell '
        '(1864, DOI 10.1080/14786446408643668), Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) '
        'y Pellegrino & Calladine (1986, DOI 10.1016/0020-7683(86)90014-4) formularon el análisis '
        'matricial b − 3j + 6 = s − m; Scite usa Nicholson et al. (2021, DOI 10.1162/qss_a_00146) '
        'y compas-dev/compas ofrece geometría abierta (Akbarzadeh et al. 2015, DOI '
        '10.1016/j.cad.2015.01.006).'
    ),
    'act1_stakes_es': (
        'Empotrar ductos y tuberías en concreto ata instalaciones breves a estructuras longevas. '
        'Brand (1994) distingue estructura (30–300 años), piel (20), servicios (7–15) y espacio '
        '(3–30), en línea con Habraken (2021, DOI 10.4324/9781003014713). Sin revisar el rango '
        'matricial (DOI 10.1016/0020-7683(86)90014-4), una crujía puede ocultar mecanismos.'
    ),
    'pullquote_es': (
        'Archigram dibujó cápsulas reemplazables en 1964 (Beslioglu 2014, DOI '
        '10.4995/vlc.2014.1829); en el Centre Pompidou, Piano, Rogers y Rice sacaron gerberettes '
        'y ductos al perímetro para abrir pisos de unos 48 m (Rice 1994; Hamzeian 2018, DOI '
        '10.1201/9780429506208-91).'
    ),
    'act2_analogy_es': (
        'En un subibaja de parque, un adulto cerca del pivote equilibra a un niño sentado más '
        'lejos. La gerberette aplica esa palanca: la armadura de piso apoya en un brazo interno '
        'corto y un tirante exterior sujeta la punta externa. Dónde termina la comparación: un '
        'subibaja es una tabla sobre un pasador, mientras una pieza fundida resiste cortante y '
        'torsión y una crujía 3D requiere diagonales.'
    ),
    'act2_plain_primer_es': (
        'Dos deslizadores guían el modelo abajo. Brazo Interior de la Gerberette ajusta la '
        'distancia del pivote al apoyo del piso (0.80 a 2.60 metros); alargarlo sube la tensión '
        'del tirante. Contra-vano del Tirante Exterior ajusta la distancia exterior (3.50 a 8.50 '
        'metros); ampliarlo baja la tracción, mientras claro y vidas útiles quedan fijos.'
    ),
    'act2_intuition_es': (
        'Dos relaciones estáticas ordenan este modelo educativo. Primero, la gerberette pivota '
        'sobre la columna exterior (Rice 1994; Hamzeian 2018, DOI 10.1201/9780429506208-91): '
        'V_p = 4,800 kN supuesto da T_tie = V_p · (a / c) = 1,280.0 kN y C_col = 6,080.0 kN en '
        'a = 1.60 m, c = 6.00 m (SF = 3.12). En a de 0.80 a 2.60 m y c de 3.50 a 8.50 m, T_tie '
        'va de 451.8 kN a 3,565.7 kN y cruza SF < 1.50 arriba de 2,662.4 kN. Segundo, en una '
        'crujía 3D ilustrativa de 8 nudos y 18 barras (DOI 10.1016/0020-7683(86)90014-4), una '
        'diagonal por cara da rango 18 (s = 0, m = 0), pero concentrar cruces en 3 caras deja '
        'b − 3j + 6 = 0 con rango 15 (s = 3, m = 3). Esto no modela todo el Pompidou; ~48 m y '
        '15/100 años quedan fijos.'
    ),
    'act2_deepening_es': (
        'Con V_p fijo, la razón a / c gobierna la tracción del tirante y la compresión de columna. '
        'Subir a eleva T_tie linealmente; ampliar c reduce la fuerza del tirante y deja espacio '
        'exterior para montantes desmontables (Brand 1994). Articular la armadura en la gerberette '
        'acota la flexión en la columna (Rice 1994), mientras un predio estrecho eleva el cortante '
        'del nudo fundido (Hamzeian 2018, DOI 10.1201/9780429506208-91).'
    ),
    'act4_human_ai_es': (
        'Nota especulativa: Plug-In City de Cook y Walking City de Herron imaginaron cápsulas '
        'intercambiables (Beslioglu 2014, DOI 10.4995/vlc.2014.1829). Equipos futuros podrían '
        'unir sensores con bitácoras; nada aquí está probado ni aprobado para obras reales.'
    ),
    'act4_deepening_es': (
        'Propuesta no probada: sensores en nudos podrían vigilar cargas al cambiar montantes. '
        'Unir soporte y relleno (Habraken 2021, DOI 10.4324/9781003014713), capas de corte '
        '(Brand 1994) y rango matricial 3D (DOI 10.1016/0020-7683(86)90014-4) deja fuera fatiga '
        'y normas contra incendio.'
    ),
    'disc_body_es': (
        'Al conectar los dibujos Plug-In de Cook y Herron (Beslioglu 2014, DOI '
        '10.4995/vlc.2014.1829) con las gerberettes del Centro Pompidou (Hamzeian 2018, DOI '
        '10.1201/9780429506208-91) y el rango matricial de Pellegrino–Calladine (DOI '
        '10.1016/0020-7683(86)90014-4), este modelo estima T_tie = 1,280.0 kN y m = 0 en crujía '
        'de 8 nudos; ninguna cifra aplica a obras reales.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Matriz Plug-In de Archigram, 1961–1964): Plug-In City de Cook y Walking '
            'City de Herron muestran un bastidor con cápsulas reemplazables (Beslioglu 2014, DOI '
            '10.4995/vlc.2014.1829; 15 y 100 años son valores ilustrativos fijos).'
        ),
        (
            'Etapa 2 (Palanca Gerberette de Pompidou, 1971–1977): Con V_p = 4,800 kN supuesto, '
            'a = 1.60 m y c = 6.00 m, T_tie = V_p·(a/c) = 1,280.0 kN y C_col = 6,080.0 kN '
            '(valores ilustrativos, no cargas reales).'
        ),
        (
            'Etapa 3 (Matriz de Crujía 3D y Mástiles, 1978–1986): En una crujía 3D de 8 nudos y '
            '18 barras, una diagonal por cara da rango 18 (s = 0, m = 0), pero arriostrar solo '
            '3 caras en X baja a rango 15 (s = 3, m = 3; DOI 10.1016/0020-7683(86)90014-4).'
        ),
        (
            'Etapa 4 (Capas de Corte de Brand, 1994): Brand separa estructura longeva y servicios '
            'de recambio rápido; colgar montantes desmontables al exterior sigue siendo una '
            'propuesta no probada.'
        ),
    ],
    'rules_es': [
        (
            'Modelo explicativo no probado, no un método de diseño estructural (ninguna cifra '
            'puede usarse en una estructura real): con V_p = 4,800 kN supuesto, calcula '
            'T_tie = V_p * (a / c) y C_col = V_p * (1 + a / c), con SF sustituto = '
            '3.12 * (1,280 / max(100, T_tie)) que alerta SF < 1.50 arriba de 2,662.4 kN.'
        ),
        (
            'Comprueba la rigidez de una crujía articulada 3D por rango matricial y no solo con '
            'b - 3j + 6 = s - m (Pellegrino & Calladine 1986, DOI 10.1016/0020-7683(86)90014-4): '
            'en la crujía ilustrativa de 8 nudos y 18 barras, una diagonal por cara da rango 18 '
            '(s = 0, m = 0), mientras ~48 m y 15/100 años quedan como texto fijo.'
        ),
        (
            'Trata la separación entre servicios breves (7–15 años en Brand 1994) y estructura '
            'longeva (30–300 años; Habraken 2021, DOI 10.4324/9781003014713) como concepto '
            'arquitectónico no probado, no como norma constructiva.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Cuatro etapas): Pulsa los botones 1 a 4 arriba para ir de Plug-In '
            'City (1964) a la palanca gerberette, la crujía 3D de 8 nudos y las capas de Brand.'
        ),
        (
            'Experimento 2 (Brazos de palanca y alerta): Arrastra a (0.80–2.60 m) y c (3.50–8.50 m). '
            'T_tie va de 451.8 kN (SF = 8.84) a 3,565.7 kN (SF = 1.12) y cruza SF < 1.50 arriba de '
            '2,662.4 kN (en a = 1.95 m, c = 3.50 m da 2,674.3 kN, SF = 1.49), mientras ~48 m y '
            '15/100 años siguen fijos.'
        ),
        (
            'Experimento 3 (Ejecuta el script stdlib): Descarga verify_a04_gerberette_exoskeleton.py '
            'y SKILL.md abajo; corre --planted-defect para ver fallar el conteo escalar ingenuo.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Equilibrio de Palanca de un Subibaja de Parque',
        'analogy_sub': 'Palanca corta de piso equilibrada por un tirante de tensión exterior largo',
        'force_a_title': 'Brazo Interior de la Gerberette (a)',
        'force_a_sub': 'Alarga el brazo interior de carga respecto al pivote de columna',
        'force_b_title': 'Contra-vano del Tirante Exterior (c)',
        'force_b_sub': 'Amplía la palanca externa para reducir la tracción de equilibrio',
        'threshold_title': 'Relación de Tirante Sustituta (SF >= 1.50, Ilustrativo)',
        'threshold_pass': 'Tensión del tirante en o bajo 2,662.4 kN (SF ilustrativo >= 1.50)',
        'threshold_fail': 'SF sustituto < 1.50 sobre 2,662.4 kN (alerta ilustrativa, no de código)',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.04-A · ARCHIGRAM, POMPIDOU Y VÍNCULOS NO DOCUMENTADOS',
        'body': (
            'Las ediciones de Archigram en los años 60 exploraron marcos plug-in (Cook et al. '
            '1999; Beslioglu 2014, DOI 10.4995/vlc.2014.1829). Este folio no documenta vínculo '
            'docente directo entre Archigram y Team 4 (Foster y Rogers) o Future Systems.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.04-B · NOTA CONCEPTUAL · CSI 05 12 13 (NO ES ESPECIFICACIÓN)',
        'body': (
            'Boceto conceptual no probado, no especificación estructural: ménsulas fundidas '
            '(f_y ilustrativo = 355 MPa, Charpy 40 J a −20 °C), tirantes exteriores y montantes '
            'desmontables. Ninguna cifra aquí puede usarse en una estructura real.'
        ),
    },
}
