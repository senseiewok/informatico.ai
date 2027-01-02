#!/usr/bin/env python3
"""Folio A.02 (ARCHITECTURE): Reciprocal Timber Gridshells (Nexorades), Eccentric Lap Moments, and 1:5 Shear-Block Joinery."""
from __future__ import annotations

SLUG = 'a02'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1016/j.jobe.2019.100867',
    'fetched_on': '2026-11-30',
    'citing_publications': 19,
    'supporting': 0,
    'mentioning': 8,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-11-30] for '
        'Asefi & Bahremandi-Tolou, Design challenges of reciprocal frame structures in architecture '
        '(DOI 10.1016/j.jobe.2019.100867): 19 citing publications (distinct from statement tallies: '
        '0 supporting, 8 mentioning, 0 contrasting) and no retraction notice. '
        "That paper reviews reciprocal frame geometry and joints; it does not check this folio's assumed numbers."
    ),
}

FOLIO = {
    'folio_id': 'A.02',
    'slug': 'a02',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': 'Reciprocal Timber Gridshells (Nexorades), Eccentric Lap Moments, and 1:5 Shear-Block Joinery',
    'subtitle': (
        'An architectural and statics explanation, not a structural design method: how reciprocal '
        'timber frames rest each short beam on its neighbor with a vertical lap step, and why '
        'none of the teaching numbers here may be used on a real structure.'
    ),
    'date_published': '2026-10-25',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.3',
    'status_badge': 'REDATED REV 1.3',
    'primary_kernel': 'skills/architecture/a02/verify_a02_reciprocal_nexorade.py',
    'kernel_verdict': 'Checked against stdlib reciprocal-nexorade script',
    'kernel_verdict_es': 'Comprobado con el script stdlib de nexorade recíproca',
    'governing_law': 'M_lap = V_lap a (1 − λ) (a = λL, L = 1.493 m assumed) · τ_d ≤ k_v f_{v,d}',
    'governing_law_latex': r"M_{\mathrm{lap}} = V_{\mathrm{lap}}\,a(1 - \lambda), \\ (a = \lambda L,\; L = 1.493\;\mathrm{m}\;\text{assumed}), \\ \tau_d \le k_v f_{v,d}",
    'colophon': {
        'identifier': 'A.02 · Reciprocal Timber Gridshells · Teaching Model',
        'kernels': '1:50 Nexorade Bay + 1:5 Notched Lap Joint (Illustrative)',
        'benchmarks': (
            'Model & illustrative values: M_lap = 5.15 kN·m (L = 1.493 m assumed, λ = 0.25) · '
            'surrogates 0.640 and SF 3.74 illustrative'
        ),
        'bridge': 'Reciprocal Load Sharing (Teaching Explanation)',
    },
    'steps': [
        (
            'Stage 1 (4-Valence Reciprocal Fan): Four assumed GL28h larch bars interlock in a '
            'pinwheel loop so only two bars meet at any lap.'
        ),
        (
            'Stage 2 (Assumed Lap Step): Assumed vertical offset e_z = 85 mm at each lap tilts '
            'stacked bars to illustrate dome rise (fixed geometry, not slider-solved).'
        ),
        (
            'Stage 3 (Lap Bending Formula): Under assumed L = 1.493 m, V_lap = 18.4 kN, and '
            'λ = 0.25 (a = 0.373 m), M_lap = V_lap a (1 − λ) = 5.15 kN·m; the 0.640 surrogate '
            'scales with M_lap, not Eurocode 5 notch shear.'
        ),
        (
            'Stage 4 (1:5 Shear-Block Concept Sketch): Untested node sketch with beech dowels; '
            'no number here may size a real timber joint.'
        ),
    ],
    'readouts': [
        {
            'label': 'Joint Shear Force (V_lap)',
            'label_es': 'Cortante en la unión (V_lap)',
            'value': '18.4 kN',
        },
        {
            'label': 'Induced Bending Moment (Model)',
            'label_es': 'Momento flector inducido (Modelo)',
            'value': '5.15 kN·m',
        },
        {
            'label': 'Lap-Moment Surrogate (Illustrative)',
            'label_es': 'Sustituto de momento (Ilustrativo)',
            'value': '0.640 ≤ 1.000 (illustrative)',
            'value_es': '0.640 ≤ 1.000 (ilustrativo)',
        },
        {
            'label': 'Surrogate Buckling Ratio (Illustrative)',
            'label_es': 'Razón sustituta de pandeo (Ilustrativa)',
            'value': 'SF = 3.74 (illustrative)',
            'value_es': 'SF = 3.74 (ilustrativo)',
        },
    ],
    'spec_plate': {
        'division': 'CSI MASTERFORMAT 06 18 00 / 06 13 23 (CONCEPT NOTE, NOT A SPEC)',
        'title': 'Concept Sketch: Glulam Reciprocal Member & Shear-Key Node A-08',
        'body': (
            'Untested concept sketch for milled glulam larch bars with beech shear keys and '
            'full-thread screws (illustrative f_{m,k} = 28 MPa, f_{v,k} = 3.5 MPa; '
            'no number here may be used on a real structure).'
        ),
        'meta': 'Concept sketch only · not tested or certified · EN 14080 / EN 1995-1-1 cited for reference only',
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.02-A · SHORT MEMBERS, NOTCHED LAPS',
        'body': (
            'Reciprocal frames span openings wider than any single bar (Popovic Larsen 2007, '
            'DOI 10.4324/9780080556000). Every notch introduces bending and perpendicular-to-grain '
            'splitting stress (Jockwer, Steiger, and Frangi 2014, DOI '
            '10.1061/(ASCE)ST.1943-541X.0000838).'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.02-B · CONCEPT SKETCH & SAFETY BOUNDARY',
        'body': (
            'Untested concept sketch for glulam larch bars with beech shear keys and full-thread '
            'screws (illustrative f_{m,k} = 28 MPa, f_{v,k} = 3.5 MPa). Explanation only; '
            'none of its numbers may be used on a real structure.'
        ),
    },
    'skill': {
        'filename': 'reciprocal-timber-nexorade-SKILL.md',
        'name': 'reciprocal-timber-nexorade',
        'description': (
            'AI-agnostic teaching skill for reciprocal timber frame (nexorade) lap-moment statics '
            'and moment-scaled surrogate readouts. Explanation only, not a structural design method.'
        ),
        'rules': [
            (
                'Scope: this skill is an explanation of a teaching model, not a structural design '
                'method, and none of its numbers may be used on a real structure.'
            ),
            (
                'Pin-contact lap moment: under assumed beam length L = 1.493 m and engagement ratio '
                'lambda_lap = a / L in [0.15, 0.45], compute M_lap = V_lap * (L * lambda_lap) * '
                '(1 - lambda_lap) (5.15 kN·m at V_lap = 18.4 kN, lambda_lap = 0.25; 1.52 to '
                '11.82 kN·m across the slider grid), matching cyclic loop matrix [I - lambda S] v = p.'
            ),
            (
                'Moment-scaled browser surrogates (not EN 1995-1-1 checks): solvers.mjs computes '
                'util = 0.64 * (V_lap / 18.4) * (lambda_lap * (1 - lambda_lap) / 0.1875), compares '
                'Number(util.toFixed(3)) <= 1.0 (unrounded 1.0 at V_lap = 28.75 kN for '
                'lambda_lap = 0.25, so 28.8 kN reads 1.002 > 1.000 and (0.43, 22.0 kN) reads '
                '1.000 <= 1.000), and scales SF = 3.74 * (0.64 / max(0.1, util)).'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.3',
            'date': '2026-11-14',
            'summary': (
                'REV 1.3 (Redated 2026-11-14): Grounding pass. Withdrew earlier SAFE, COMPAS, '
                '4x-6x span, and 60% carbon claims; stated assumed L = 1.493 m, labeled 0.640 and '
                'SF = 3.74 as moment-scaled surrogates, and set the non-design boundary across '
                'Act I, Spanish summary, and SKILL.md.'
            ),
            'opus': (
                'References checked in Crossref and Scite; browser slider thresholds and '
                'verify_a02_reciprocal_nexorade.py checked.'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-02',
            'summary': (
                'REV 1.2 (Redated 2026-11-02): Added surrogate utilization 0.640, buckling ratio '
                'SF = 3.74, and the companion skill.'
            ),
            'opus': 'Earlier verified wording withdrawn in REV 1.3; nothing was built or code-checked.',
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-01',
            'summary': 'REV 1.1 (Redated 2026-11-01): Added CSI 06 18 00 concept note and screw note.',
            'opus': 'Earlier verified wording for k_v = 0.78 and 0.64 withdrawn in REV 1.3.',
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-25',
            'summary': 'REV 1.0 (Published 2026-10-25): Initial reciprocal nexorade teaching folio.',
            'opus': 'Earlier verified wording withdrawn in REV 1.3.',
        },
    ],
    'reading_time': '8 MIN READ',
    'word_count': '2,100 WORDS',
    'scite': dict(_SCITE_RECORD),
    'volume': 1,
    'volume_code': 'VOL. 01',
    'sliders': [
        {
            'label': 'Reciprocal Engagement Ratio (λ = a / L)',
            'label_es': 'Relación de enganche recíproco (λ = a / L)',
            'min': 0.15,
            'max': 0.45,
            'step': 0.01,
            'value': 0.25,
            'unit': 'λ = ',
        },
        {
            'label': 'Notched Lap Shear Force (V_lap)',
            'label_es': 'Cortante en solape entallado (V_lap)',
            'min': 8.0,
            'max': 32.0,
            'step': 0.4,
            'value': 18.4,
            'unit': ' kN',
        },
    ],
}

_DROPCAP = (
    'In Northern Song China, timber rainbow bridges arched across the Bian River at Kaifeng '
    'using woven short logs, as depicted in the twelfth-century handscroll Along the River During the Qingming Festival. '
    'No stone piers stood in the water below. Each log rested upon its neighbors along a closed timber '
    'loop so short pieces crossed the wide river channel together. Centuries later, Leonardo da Vinci '
    'sketched self-supporting grids of short wooden poles on sheets bound in the Codex Atlanticus. Modern builders call '
    'these woven rings reciprocal frames, while structural geometry researchers also call their spatial lattices '
    'nexorades. Resting one bar partway along another bends the supporting wood away from its end supports. '
    'This folio is an explanation, not a structural design method, and none of its numbers may be used on a real structure.'
)

_ACT1_BODY = (
    "Olga Popovic Larsen (2007, DOI 10.4324/9780080556000) surveys Villard de Honnecourt's "
    'medieval floor grillages alongside modern reciprocal frames. Douthe and Baverel (2009, DOI '
    '10.1016/j.compstruc.2009.06.011) solve nexorade geometry by dynamic relaxation, while Asefi '
    'and Bahremandi-Tolou (2019, DOI 10.1016/j.jobe.2019.100867) review joint and erection limits. '
    'Readers can explore equilibrium in compas-dev/compas (https://github.com/compas-dev/compas; '
    'Akbarzadeh, Van Mele, and Block 2015, DOI 10.1016/j.cad.2015.01.006); this folio ran no '
    'external software and makes no carbon-saving claim.'
)

_INTUITION_LEAD = (
    'Under gravity, a reciprocal loop couples bending, shear, and joint stiffness across every bar '
    '(Gelez, Aubry, and Vaudeville 2011, DOI 10.1260/0266-3511.26.4.331). Fixed step e_z = 85 mm '
    'sets background rise. For pin contacts on assumed member length L = 1.493 m, downward lap force '
    'V_lap at arm a = λL gives M_lap = V_lap a (1 − λ), matching a symmetric pinwheel under tip load '
    'P = V_lap (1 − λ) = 13.8 kN. At V_lap = 18.4 kN and λ = 0.25, a = 0.373 m and M_lap = 5.15 kN·m. '
    'Eurocode 5 (EN 1995-1-1) checks notched shear via τ_d ≤ k_v f_{v,d}; notches concentrate '
    'perpendicular splitting stress (Jockwer, Steiger, and Frangi 2014, DOI '
    '10.1061/(ASCE)ST.1943-541X.0000838), and Dietsch and Brandner (2015, DOI '
    '10.1016/j.conbuildmat.2015.04.028) review full-thread screw reinforcement.'
)

_HUMAN_AI = (
    'Tilting one bar in a nexorade shifts every neighbor around the closed loop (Douthe and Baverel '
    '2009, DOI 10.1016/j.compstruc.2009.06.011). Teams could pair compas-dev/compas '
    '(https://github.com/compas-dev/compas; DOI 10.1016/j.cad.2015.01.006) with finite-element '
    'meshes in FEniCS/dolfinx (Scroggs et al. 2022, DOI 10.1145/3524456); this folio ran neither.'
)

LONGFORM_DATA = {
    'reading_time': '8 MIN READ',
    'act1_title': 'Act I — Rainbow bridges woven from short logs',
    'history_lead': _DROPCAP,
    'history_body': _ACT1_BODY,
    'pullquote': (
        'A reciprocal timber frame replaces the multi-axis hub plate with a closed ring of '
        'short, lap-jointed bars—where every beam supports its neighbor and bends in return.'
    ),
    'pullquote_cite': 'Editorial Synthesis · Song Rainbow Bridges, Codex Atlanticus & Timber Nexorades',
    'chronology': [
        (
            '11th–12th c.',
            'Northern Song Builders',
            'Woven timber rainbow bridges cross the Bian River at Kaifeng without river piers (surveyed in Popovic Larsen 2007).',
        ),
        (
            'c. 1478–1519',
            'Leonardo da Vinci',
            'Sketches self-supporting grids of short poles on sheets bound in the Codex Atlanticus.',
        ),
        (
            '1974–1975',
            'Frei Otto & Jörg Hennicke',
            'Document timber gridshell form-finding and erection principles in IL 10: Gitterschalen.',
        ),
        (
            '2009–2011',
            'Douthe & Baverel; Gelez, Aubry & Vaudeville',
            'Model nexorade geometry by dynamic relaxation (DOI 10.1016/j.compstruc.2009.06.011) and propose analytical methods for the bending resistance and stiffness of a simple nexorade (DOI 10.1260/0266-3511.26.4.331).',
        ),
        (
            '2026',
            'Informatico.ai Folio A.02',
            'Teaching explanation of pin-contact lap moments (5.15 kN·m at reference inputs) and illustrative surrogates; not for structural design.',
        ),
    ],
    'intuition_lead': _INTUITION_LEAD,
    'intuition_body': (
        'In an idealized Euler column estimate, N_cr = π² E I_eff / (k L_trib)² depends on joint '
        'rotational stiffness K_φ. Here K_φ = 142 kN·m/rad, N_cr = 1,280 kN, and N_d = 342 kN '
        '(ratio 1,280 / 342 = 3.74) are assumed teaching numbers, not tested or code-checked values.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Sweep Engagement Ratio): Drag Slider 1 (λ = a / L) from 0.15 to 0.45 '
            'at V_lap = 18.4 kN; M_lap rises from 3.50 to 6.80 kN·m.'
        ),
        (
            'Experiment 2 (Cross the Surrogate Threshold): At λ = 0.25, step Slider 2 from 28.4 '
            'to 28.8 kN (above 28.75 kN) so the surrogate flips from 0.988 ≤ 1.000 to 1.002 > 1.000.'
        ),
        (
            'Experiment 3 (Run the Stdlib Checker): Download verify_a02_reciprocal_nexorade.py '
            'and SKILL.md below; run --planted-defect to test the cyclic pinwheel check.'
        ),
    ],
    'human_ai_shift': _HUMAN_AI,
    'sources': [
        'Leonardo da Vinci (c. 1478–1519). Codex Atlanticus. Biblioteca Ambrosiana, Milan.',
        'Otto, F., & Hennicke, J. (1974). IL 10: Gitterschalen / Grid Shells. Institute for Lightweight Structures, Stuttgart.',
        'Popovic Larsen, O. (2007). Reciprocal Frame Architecture (including historical survey of Villard de Honnecourt floor grillages and rainbow bridges). Architectural Press / Routledge. DOI: 10.4324/9780080556000.',
        'Douthe, C., & Baverel, O. (2009). Design of nexorades or reciprocal frame systems with the dynamic relaxation method. Computers & Structures, 87(21–22), 1296–1307. DOI: 10.1016/j.compstruc.2009.06.011.',
        'Gelez, S., Aubry, S., & Vaudeville, B. (2011). Behavior of a Simple Nexorade or Reciprocal Frame System. International Journal of Space Structures, 26(4), 331–342. DOI: 10.1260/0266-3511.26.4.331.',
        'Jockwer, R., Steiger, R., & Frangi, A. (2014). State-of-the-Art Review of Approaches for the Design of Timber Beams with Notches. Journal of Structural Engineering, 140(3). DOI: 10.1061/(ASCE)ST.1943-541X.0000838.',
        'Dietsch, P., & Brandner, R. (2015). Self-tapping screws and threaded rods as reinforcement for structural timber elements – A state-of-the-art report. Construction and Building Materials, 97, 78–89. DOI: 10.1016/j.conbuildmat.2015.04.028.',
        'Asefi, M., & Bahremandi-Tolou, M. (2019). Design challenges of reciprocal frame structures in architecture. Journal of Building Engineering, 26, 100867. DOI: 10.1016/j.jobe.2019.100867.',
        'CEN (2004). EN 1995-1-1, Eurocode 5: Design of timber structures — Part 1-1: General — Common rules and rules for buildings.',
        'CEN (2013). EN 14080, Timber structures — Glued laminated timber and glued solid timber — Requirements.',
        'Akbarzadeh, M., Van Mele, T., & Block, P. (2015). On the equilibrium of funicular polyhedral frames and convex polyhedral force diagrams. Computer-Aided Design, 63, 118–128. DOI: 10.1016/j.cad.2015.01.006. (Cited for graphic statics; compas-dev/compas, https://github.com/compas-dev/compas, is a separate open-source framework.)',
        'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). Construction of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal and Polyhedral Cell Meshes (FEniCS/dolfinx, https://github.com/FEniCS/dolfinx). ACM Transactions on Mathematical Software, 48(2), 18:1–18:23. DOI: 10.1145/3524456.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-labelledby="tp-a02-svg-title" '
        'data-aria-en="Schematic of 4-beam reciprocal pinwheel weave and lap-moment bar (not a design drawing)" '
        'data-aria-es="Esquema de molinete recíproco de 4 vigas y barra de momento de solape (no es plano de diseño)">\n'
        '            <title id="tp-a02-svg-title" '
        'data-en="Schematic of 4-beam reciprocal pinwheel weave and lap-moment bar (not a design drawing)" '
        'data-es="Esquema de molinete recíproco de 4 vigas y barra de momento de solape (no es plano de diseño)">'
        'Schematic of 4-beam reciprocal pinwheel weave and lap-moment bar (not a design drawing)</title>\n'
        '            <g transform="translate(70, 20)">\n'
        '              <line id="tp-a02-bar-top" x1="20" y1="50" x2="210" y2="50" stroke="var(--tp-prussian)" stroke-width="10"/>\n'
        '              <line id="tp-a02-bar-right" x1="170" y1="15" x2="170" y2="175" stroke="var(--tp-minium)" stroke-width="10"/>\n'
        '              <line id="tp-a02-bar-bottom" x1="230" y1="135" x2="40" y2="135" stroke="var(--tp-prussian)" stroke-width="10"/>\n'
        '              <line id="tp-a02-bar-left" x1="80" y1="175" x2="80" y2="15" stroke="var(--tp-verdigris)" stroke-width="10"/>\n'
        '              <circle id="tp-a02-lap-1" cx="170" cy="50" r="5" fill="var(--tp-vellum)"/>'
        '<circle id="tp-a02-lap-2" cx="170" cy="135" r="5" fill="var(--tp-vellum)"/>\n'
        '              <circle id="tp-a02-lap-3" cx="80" cy="135" r="5" fill="var(--tp-vellum)"/>'
        '<circle id="tp-a02-lap-4" cx="80" cy="50" r="5" fill="var(--tp-vellum)"/>\n'
        '            </g>\n'
        '            <text id="tp-a02-pinwheel-lbl" x="42" y="208" font-size="10.5" fill="currentColor" '
        'data-en="4-Beam Pinwheel (λ = 0.25 · V_lap = 18.4 kN)" '
        'data-es="Molinete de 4 vigas (λ = 0.25 · V_lap = 18.4 kN)">4-Beam Pinwheel (λ = 0.25 · V_lap = 18.4 kN)</text>\n'
        '            <rect x="372" y="38" width="276" height="142" fill="none" stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <rect id="tp-a02-moment-bar" x="404" y="122" width="66" height="45" fill="var(--tp-prussian)"/>\n'
        '            <rect x="526" y="122" width="66" height="45" fill="var(--tp-verdigris)" fill-opacity="0.38" stroke="var(--tp-verdigris)" stroke-dasharray="4,3"/>\n'
        '            <text id="tp-a02-moment-lbl" x="437" y="115" text-anchor="middle" font-size="10.5" fill="var(--tp-prussian)" '
        'data-en="M_lap: 5.15 kN·m" data-es="M_lap: 5.15 kN·m">M_lap: 5.15 kN·m</text>\n'
        '            <text x="559" y="115" text-anchor="middle" font-size="10.5" fill="var(--tp-verdigris)" '
        'data-en="Ref (λ = 0.25): 5.15 kN·m" data-es="Ref (λ = 0.25): 5.15 kN·m">Ref (λ = 0.25): 5.15 kN·m</text>\n'
        '          </svg>'
    ),
    'scite': dict(_SCITE_RECORD),
    'word_count': '2,100 WORDS',
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': (
        'Timber builders apply the same weave to roof halls with short boards instead of giant tree trunks. '
        'Heavy steel hub plates disappear too. Each short wooden beam rests partway along the next bar around a closed ring. '
        'Only two timber pieces cross at any single joint, keeping carpenter cuts straightforward. '
        'Because one beam sits slightly higher than its neighbor at every crossing, the ring rises gently. '
        'That geometry carries a real mechanical cost. '
        'Each crossing pushes sideways across the supporting bar rather than straight down along the wood grain. '
        'Cutting a seating notch also trims wood depth right where bending grows sharpest. '
        'Moving the lap inward widens the central opening, shortens total ring reach, and raises the bending lever arm. '
        'Every figure on this page illustrates that balance rather than sizing real timber.'
    ),
    'act1_body': _ACT1_BODY,
    'act1_stakes': (
        'Connection stiffness and notch geometry govern reciprocal gridshells (Gelez, Aubry, and '
        'Vaudeville 2011, DOI 10.1260/0266-3511.26.4.331). Deep notches sever wood fibers and '
        'concentrate splitting stress perpendicular to grain (Jockwer, Steiger, and Frangi 2014, '
        'DOI 10.1061/(ASCE)ST.1943-541X.0000838).'
    ),
    'act2_analogy': (
        'Slide four interlocked butter knives across a mug rim farther inward from their tips, '
        'and each blade flexes over a longer lever arm. Where the picture stops: smooth knives '
        'hold by friction, whereas notched wood has cut fibers that can split along the grain.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the teaching script below. Slider 1 sets engagement ratio from '
        '0.15 near the beam end to 0.45, raising moment from 3.50 to 6.80 kN·m at 18.4 kN. '
        'Slider 2 varies lap force from 8.0 to 32.0 kN (1.52 to 11.82 kN·m across the grid). '
        'Readout 3 scales an illustrative 0.640 surrogate with bending moment—crossing 1.000 '
        'above 28.75 kN at ratio 0.25—rather than computing Eurocode 5 notch shear.'
    ),
    'distill_diagram': {
        'analogy_title': 'Four Interlocked Knives Over Mug Rim',
        'analogy_sub': 'Mutual lap support spans wide openings with short pieces',
        'force_a_title': 'Engagement Ratio (λ = a/L)',
        'force_a_sub': 'Inward lap position lengthens lever arm and bending moment',
        'force_b_title': 'Lap Shear Force (V_lap)',
        'force_b_sub': 'Vertical contact force transferred across each lap joint',
        'threshold_title': 'Moment Surrogate vs Notch Splitting Caveat',
        'threshold_pass': 'Surrogate ≤ 1.000 in model; real wood still needs EN 1995-1-1 checks',
        'threshold_fail': 'Surrogate > 1.000 in model; re-entrant notches risk grain splitting',
    },
    'act2_intuition': _INTUITION_LEAD,
    'act2_deepening': (
        'For fixed V_lap, M_lap = V_lap L λ (1 − λ) peaks at λ = 0.50. Because wood is weak in '
        'perpendicular tension, re-entrant notches may govern detailing. In our assumed Euler '
        'estimate (K_φ = 142 kN·m/rad, N_cr = 1,280 kN, N_d = 342 kN, ratio 3.74), lower joint '
        'stiffness could reduce buckling capacity; that estimate is this page\'s own model rather '
        'than a figure from Gelez, Aubry, and Vaudeville (2011, DOI 10.1260/0266-3511.26.4.331), '
        'who analyze bending stiffness in a simple nexorade.'
    ),
    'act4_deepening': (
        'Untested proposal, not current practice: dynamic-relaxation geometry (Douthe and Baverel '
        '2009, DOI 10.1016/j.compstruc.2009.06.011) could pair with grain-scanning mills to place '
        'notches away from knots. Any real roof still requires full EN 1995-1-1 engineering.'
    ),
    'act4_human_ai': _HUMAN_AI,
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a 4-valence reciprocal timber gridshell (nexorade) '
        'with eccentric notched lap joints and beechwood shear keys would look like (artistic '
        'impression, not a measured structure)'
    ),
    'alt_es': (
        'Visualización conceptual que imagina cómo se vería una retícula recíproca de madera '
        '(nexorade) de valencia 4 con muescas de traslape y llaves de haya (impresión artística, '
        'no una estructura medida)'
    ),
    'caption': (
        'Conceptual Vision Plate A.02-V (Imagining What It Would Look Like) · Artistic cutaway '
        'imagining a 4-valence larch reciprocal gridshell with notched lap joints (untested '
        'artistic impression, not an engineered structure).'
    ),
    'caption_es': (
        'Lámina Conceptual A.02-V (Imaginando cómo se vería) · Corte artístico de una retícula '
        'recíproca de alerce de valencia 4 con uniones de traslape entalladas (impresión '
        'artística no probada, no una estructura de ingeniería).'
    ),
}

DISPATCH = {
    'kicker': 'TIMBER TECTONICS DISPATCH · RECIPROCAL NEXORADE LAP-MOMENT MODEL',
    'headline': 'Reciprocal Timber Gridshells: Short Members, Mutual Support, and the Bending at Every Notch',
    'body': (
        'Drawing on Popovic Larsen (2007, DOI 10.4324/9780080556000), Douthe & Baverel (2009, '
        'DOI 10.1016/j.compstruc.2009.06.011), and Asefi & Bahremandi-Tolou (2019, DOI '
        '10.1016/j.jobe.2019.100867), this teaching model evaluates M_lap = 5.15 kN·m under '
        'stated assumptions; no figure belongs on a real structure.'
    ),
}

META_3D = (
    'Nexorade Reciprocal 4-Beam Pinwheel Gridshell',
    'X/Z: Geodesic Timber Lattice Coordinates · Y: Reciprocal Lap-Joint Camber & Bending Moment',
)

ES_TRANSLATION = {
    'title_es': 'Retículas Recíprocas de Madera (Nexorades), Momentos de Traslape Excéntrico y Ensambles de Corte 1:5',
    'subtitle_es': (
        'Explicación arquitectónica y estática, no un método de diseño estructural: cómo cada '
        'viga corta apoya sobre su vecina y por qué ninguna cifra aquí puede usarse en una estructura real.'
    ),
    'act1_title_es': 'Acto I — Puentes de madera con troncos cortos entrelazados',
    'why_es': (
        'Si cuatro cuchillos entrelazados sobre una taza se apoyan más lejos de la punta, cada '
        'hoja se flexiona con mayor palanca. Donde termina la comparación: los cuchillos solo se '
        'sostienen por fricción, mientras la madera muescada tiene fibras cortadas que pueden '
        'abrirse a lo largo del grano.'
    ),
    'plain_es': (
        'En la arquitectura en madera se aplica el mismo tejido para cubrir salas amplias con tablas cortas en lugar de troncos enormes. '
        'También desaparecen las placas metálicas de nudo. Cada viga corta apoya en un punto intermedio de la siguiente en un anillo cerrado. '
        'Solo dos piezas se cruzan en cada apoyo, simplificando cortes. '
        'Como una viga queda un poco más alta que su vecina, el anillo sube. '
        'Esa geometría tiene un costo mecánico. '
        'Cada apoyo empuja de lado sobre la viga inferior en lugar de bajar por el grano. '
        'Tallar una muesca reduce el peralte justo donde crece la flexión. '
        'Mover el traslape hacia adentro amplía el hueco central, acorta el alcance del anillo y eleva el brazo de palanca. '
        'Este folio es una explicación, no un método de diseño estructural, y ninguna cifra dimensiona madera real.'
    ),
    'deep_es': (
        'Con L = 1.493 m supuesto, λ de 0.15 a 0.45 y V_lap de 8.0 a 32.0 kN dan M_lap = V_lap a (1 − λ) '
        'de 1.52 a 11.82 kN·m (5.15 kN·m en λ = 0.25, V_lap = 18.4 kN; 3.50 a 6.80 kN·m al barrer λ). '
        'El Eurocódigo 5 (EN 1995-1-1) revisa cortante en muescas y Dietsch y Brandner (2015, DOI '
        '10.1016/j.conbuildmat.2015.04.028) reseñan tornillos de rosca completa. '
        'El guion escala el sustituto 0.640 con M_lap (cruza 1.000 sobre 28.75 kN en λ = 0.25; '
        '28.8 kN muestra 1.002 > 1.000) y SF desde 3.74; ninguna cifra aplica a obras reales.'
    ),
    'act1_dropcap_es': (
        'En la dinastía Song del Norte, puentes arcoíris cruzaban el río Bian en Kaifeng con '
        'troncos cortos entrelazados (pergamino Qingming), sin pilas en el agua. Cada tronco '
        'apoyaba en sus vecinos en anillo cerrado. Siglos después, Leonardo da Vinci esbozó '
        'rejillas autoportantes en el Codex Atlanticus. Hoy se llaman marcos recíprocos o '
        'nexorades: apoyar una barra sobre otra flexiona la madera lejos de sus extremos. Este '
        'folio es una explicación, no un método de diseño estructural; no uses sus cifras en obras reales.'
    ),
    'act1_body_es': (
        'Popovic Larsen (2007, DOI 10.4324/9780080556000) reseña las rejillas de Villard de '
        'Honnecourt y marcos recíprocos modernos. Douthe y Baverel (2009, DOI '
        '10.1016/j.compstruc.2009.06.011) resuelven nexorades por relajación dinámica; Asefi y '
        'Bahremandi-Tolou (2019, DOI 10.1016/j.jobe.2019.100867) revisan uniones. Consulta '
        'compas-dev/compas (https://github.com/compas-dev/compas; Akbarzadeh, Van Mele y Block '
        '2015, DOI 10.1016/j.cad.2015.01.006); aquí no se ejecutó software externo ni se reclama ahorro de carbono.'
    ),
    'act1_stakes_es': (
        'La rigidez de unión y la muesca rigen estas mallas (Gelez, Aubry y Vaudeville 2011, '
        'DOI 10.1260/0266-3511.26.4.331). Las muescas cortan fibras y concentran hendimiento '
        'perpendicular (Jockwer, Steiger y Frangi 2014, DOI 10.1061/(ASCE)ST.1943-541X.0000838).'
    ),
    'pullquote_es': 'Un marco recíproco cambia el nodo multiaxial por un anillo de barras solapadas que se soportan y flexionan.',
    'act2_analogy_es': (
        'Entrelaza cuatro cuchillos sobre una taza y apóyalos más lejos de la punta: cada hoja '
        'se flexiona más. Límite: los cuchillos sostienen por fricción; la madera entallada '
        'tiene fibras cortadas que pueden hendirse.'
    ),
    'act2_plain_primer_es': (
        'El deslizador 1 varía λ (0.15 a 0.45), subiendo M de 3.50 a 6.80 kN·m (18.4 kN). El 2 '
        'varía V_lap de 8.0 a 32.0 kN (1.52 a 11.82 kN·m). La lectura 3 escala un sustituto '
        'ilustrativo de 0.640 (cruza 1.000 sobre 28.75 kN en λ = 0.25), no el cortante del Eurocódigo 5 (EN 1995-1-1).'
    ),
    'act2_intuition_es': (
        'Un bucle recíproco acopla flexión, cortante y rigidez nodal (Gelez, Aubry y Vaudeville '
        '2011, DOI 10.1260/0266-3511.26.4.331). Un paso fijo e_z = 85 mm da la flecha. Con '
        'L = 1.493 m, V_lap en a = λL da M_lap = V_lap a (1 − λ), equivalente al molinete con '
        'carga de punta P = V_lap (1 − λ) = 13.8 kN. En V_lap = 18.4 kN y λ = 0.25: a = 0.373 m '
        'y M_lap = 5.15 kN·m. El Eurocódigo 5 (EN 1995-1-1) revisa τ_d ≤ k_v f_{v,d}; las '
        'muescas concentran hendimiento (Jockwer, Steiger y Frangi 2014, DOI '
        '10.1061/(ASCE)ST.1943-541X.0000838) y Dietsch y Brandner (2015, DOI '
        '10.1016/j.conbuildmat.2015.04.028) revisan tornillos de rosca completa.'
    ),
    'act2_deepening_es': (
        'Con V_lap fijo, M_lap = V_lap L λ (1 − λ) alcanza su máximo en λ = 0.50. La baja '
        'tracción perpendicular hace que las muescas dominen. En la estimación asumida de esta '
        'página (K_φ = 142 kN·m/rad, N_cr = 1,280 kN, N_d = 342 kN, razón 3.74), menor rigidez '
        'nodal reduce el pandeo; esa cifra no proviene de Gelez, Aubry y Vaudeville (2011, DOI '
        '10.1260/0266-3511.26.4.331), quienes analizan la rigidez a flexión de una nexorade.'
    ),
    'act4_human_ai_es': (
        'Inclinar una barra desplaza a sus vecinas (Douthe y Baverel 2009, DOI '
        '10.1016/j.compstruc.2009.06.011). Podrías combinar compas-dev/compas '
        '(https://github.com/compas-dev/compas; DOI 10.1016/j.cad.2015.01.006) con FEniCS/dolfinx '
        '(Scroggs et al. 2022, DOI 10.1145/3524456); aquí no se ejecutó ninguno.'
    ),
    'act4_deepening_es': (
        'Propuesta no probada: acoplar relajación dinámica (Douthe y Baverel 2009, DOI '
        '10.1016/j.compstruc.2009.06.011) con escaneo de veta para alejar muescas de nudos. '
        'Todo techo real exige cálculo completo según EN 1995-1-1.'
    ),
    'disc_body_es': (
        'Con base en Popovic Larsen (2007, DOI 10.4324/9780080556000), Douthe y Baverel (2009, '
        'DOI 10.1016/j.compstruc.2009.06.011) y Asefi y Bahremandi-Tolou (2019, DOI '
        '10.1016/j.jobe.2019.100867), este modelo evalúa M_lap = 5.15 kN·m; no uses sus cifras en obras reales.'
    ),
    'steps_es': [
        'Etapa 1 (Abanico recíproco valencia 4): Cuatro barras supuestas de alerce GL28h se entrelazan; solo dos coinciden en cada solape.',
        'Etapa 2 (Escalón de solape): Un paso vertical fijo e_z = 85 mm inclina las barras para ilustrar la flecha (sin deslizadores).',
        'Etapa 3 (Flexión del solape): Con L = 1.493 m, V_lap = 18.4 kN y λ = 0.25 (a = 0.373 m), M_lap = V_lap a (1 − λ) = 5.15 kN·m; el sustituto 0.640 escala con M_lap, no con el Eurocódigo 5.',
        'Etapa 4 (Boceto de bloque de cortante 1:5): Nodo conceptual no probado con clavijas de haya; no dimensiona uniones reales.',
    ],
    'rules_es': [
        'Alcance: es un modelo educativo, no un método de diseño estructural; ninguna cifra puede usarse en obras reales.',
        'Momento de solape: con L = 1.493 m y lambda_lap = a / L en [0.15, 0.45], calcula M_lap = V_lap * (L * lambda_lap) * (1 - lambda_lap) (5.15 kN·m en V_lap = 18.4 kN, lambda_lap = 0.25; 1.52 a 11.82 kN·m en la malla), consistente con [I - lambda S] v = p.',
        'Sustitutos del navegador (no son verificaciones EN 1995-1-1): solvers.mjs calcula util = 0.64 * (V_lap / 18.4) * (lambda_lap * (1 - lambda_lap) / 0.1875), compara Number(util.toFixed(3)) <= 1.0 (1.0 sin redondeo en 28.75 kN y lambda_lap = 0.25; 28.8 kN da 1.002 > 1.000 y (0.43, 22.0 kN) da 1.000 <= 1.000) y escala SF = 3.74 * (0.64 / max(0.1, util)).',
    ],
    'walkthrough_es': [
        'Exp 1 (Barrer relación de acoplamiento): Arrastra el Deslizador 1 (λ = a / L) de 0.15 a 0.45 con V_lap = 18.4 kN; M_lap sube de 3.50 a 6.80 kN·m.',
        'Exp 2 (Cruzar umbral): Con λ = 0.25, pasa el Deslizador 2 de 28.4 a 28.8 kN (> 28.75 kN) para cambiar de 0.988 ≤ 1.000 a 1.002 > 1.000.',
        'Exp 3 (Ejecutar el verificador stdlib): Descarga verify_a02_reciprocal_nexorade.py y SKILL.md abajo; corre --planted-defect para probar el molinete cíclico.',
    ],
    'distill_diagram_es': {
        'analogy_title': 'Cuatro cuchillos entrelazados en una taza',
        'analogy_sub': 'El solape mutuo permite cubrir claros amplios con piezas cortas',
        'force_a_title': 'Relación de acoplamiento (λ = a/L)',
        'force_a_sub': 'El solape interno alarga el brazo de palanca y el momento flector',
        'force_b_title': 'Cortante del solape (V_lap)',
        'force_b_sub': 'Fuerza vertical transferida en cada unión de solape',
        'threshold_title': 'Sustituto de momento vs. riesgo de hendimiento',
        'threshold_pass': 'Sustituto ≤ 1.000 en el modelo; la madera real requiere verificaciones EN 1995-1-1',
        'threshold_fail': 'Sustituto > 1.000 en el modelo; las entalladuras pueden hendir la fibra',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.02-A · MIEMBROS CORTOS, SOLAPES ENTALLADOS',
        'body': (
            'Los marcos recíprocos cubren claros más anchos que cada barra (Popovic Larsen 2007, '
            'DOI 10.4324/9780080556000). Cada muesca introduce flexión y hendimiento perpendicular '
            '(Jockwer, Steiger y Frangi 2014, DOI 10.1061/(ASCE)ST.1943-541X.0000838).'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.02-B · BOCETO CONCEPTUAL Y FRONTERA DE SEGURIDAD',
        'body': (
            'Boceto conceptual no probado de barras de alerce laminado con llaves de haya y '
            'tornillos de rosca completa (f_{m,k} = 28 MPa, f_{v,k} = 3.5 MPa ilustrativos). '
            'Solo explicación; ninguna cifra puede usarse en una estructura real.'
        ),
    },
}
