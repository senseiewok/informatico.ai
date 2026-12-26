#!/usr/bin/env python3
"""Folio A.10 (ARCHITECTURE): Kinetic Origami & Miura-Ori Deployable Biomimetic Facades: Isometric Crease Kinematics, Auxetic Poisson Ratio Inversion & Solar Mashrabiya Envelopes."""
from __future__ import annotations

SLUG = 'a10'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1073/pnas.1217998110',
    'fetched_on': '2026-12-01',
    'citing_publications': 1110,
    'supporting': 11,
    'mentioning': 772,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-01; '
        'Nicholson et al. 2021, DOI 10.1162/qss_a_00146] for Schenk & Guest, Geometry of '
        'Miura-folded metamaterials (DOI 10.1073/pnas.1217998110): 1,110 citing publications '
        '(distinct from statement tallies: 11 supporting, 772 mentioning, 0 contrasting) and no '
        'retraction notice. Those counts describe that paper, not this untested folio model.'
    ),
}

_DROPCAP = (
    'In 1985, Japanese aerospace engineer Koryo Miura published a herringbone fold of flat '
    'parallelograms so wide spacecraft solar membranes could pack flat for launch and open '
    'cleanly in orbit. Pulling two opposite corners opens the whole sheet in length and width '
    'at once. Each interior corner joins four rigid facets whose alternating angles sum to a '
    'straight line, leaving one coordinated motion across an ideal sheet. Decades later, facade '
    'researchers asked whether that single motion could open exterior sun screens inspired by '
    'traditional carved mashrabiya woodwork without dozens of separate motors. Real building '
    'panels have thickness, weight, and wind loads that thin paper might hide. This folio is an '
    'explanation, not a facade or structural design method, and none of its assumed model '
    'numbers may be used on a real building or structure.'
)

_PLAIN_BRIDGE = (
    'Pull an ordinary rubber band between your hands. Its middle grows narrower as its two ends '
    'move apart. A sheet folded in the Miura herringbone pattern behaves the opposite way when '
    'you pull two opposite corners. Because every crease in the ideal rigid pattern moves in '
    'lockstep, one edge displacement could unfold the whole array instead of driving separate '
    'blinds. Traditional carved wooden mashrabiya screens across the Middle East tempered harsh '
    'sun, heat, and street views long before motorized facades. Modern kinetic facades borrow '
    'that idea with moving panels, though thick metal frames might jam without offset hinges '
    'and weather seals. This untested teaching model estimates ideal fold angles and an '
    'illustrative solar-shading rule with assumed glass constants, without simulating cooling '
    'energy, daylight, or wind. Every figure here is not verified by hardware, and none may '
    'size a real building.'
)

FOLIO = {
    'folio_id': 'A.10',
    'slug': 'a10',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.04', 'A.03', 'M.05'],
    'lineage_mode': (
        'REFERENCE_COMPLETION · Completes A.04 High-Tech Exoskeletons, A.03 Daylighting & '
        'M.05 Distance Rigidity'
    ),
    'title': (
        'Kinetic Origami & Miura-Ori Deployable Biomimetic Facades: Isometric Crease Kinematics, '
        'Auxetic Poisson Ratio Inversion & Solar Mashrabiya Envelopes'
    ),
    'subtitle': (
        "An architectural explanation, not a facade or structural design method, of how Koryo "
        "Miura's 1985 fold and Schenk & Guest's (2013) metamaterials could drive "
        'mashrabiya-inspired solar shading.'
    ),
    'date_published': '2026-11-03',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'KINETIC ORIGAMI · REV 1.1',
    'primary_kernel': 'tools/folios/architecture/a10.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': (
        'tan(γ_2/2) = cos α · tan(γ_1/2) · ν_xy = −tan² φ < 0 · Kawasaki ∑ α_{2i} = π · '
        'CSI 10 71 13'
    ),
    'governing_law_latex': r"\tan\frac{\gamma_2}{2} = \cos\alpha \cdot \tan\frac{\gamma_1}{2}, \\ \nu_{xy} = -\tan^2\varphi < 0, \\ \sum \alpha_{2i} = \pi, \\ \mathrm{CSI\;10\;71\;13}",
    'colophon': {
        'identifier': 'A.10 · Kinetic Origami & Auxetic Mashrabiya Facades · Teaching Model',
        'kernels': 'Miura-Ori Spherical Vertex Law · Simplified Auxetic ν_xy = −tan² φ',
        'benchmarks': (
            'Model values: α = 64.0° · θ = 36.0° ⇒ ν_xy = −0.26 · γ_2 = 16.2° · '
            'SHGC = 0.19 (assumed SHGC_glass = 0.60, η_shade = 0.845)'
        ),
        'bridge': 'Completes A.04/A.03/M.05',
    },
    'sliders': [
        {
            'label': 'Origami Deployment Fold Angle (θ_fold)',
            'min': 10.0,
            'max': 80.0,
            'step': 2.0,
            'value': 36.0,
            'unit': '°',
        },
        {
            'label': 'Miura Parallelogram Sector Angle (α_sec)',
            'min': 52.0,
            'max': 78.0,
            'step': 1.0,
            'value': 64.0,
            'unit': '°',
        },
    ],
    'steps': [
        (
            'Stage 1 (Kawasaki & Maekawa Flat-Foldable Vertex, Continuing M.05): Four rigid '
            'zero-thickness facets meet at a degree-4 vertex obeying Kawasaki alternating-angle '
            'sums (π) and Maekawa parity (|M − V| = 2; Hull 2020, DOI 10.1017/9781108778633), '
            'leaving 1 DOF in the ideal sheet (Miura 1985).'
        ),
        (
            'Stage 2 (Spherical Vertex Dihedral Coupling): Under stated assumptions (γ_1 = θ), '
            'tan(γ_2/2) = cos α · tan(θ/2) estimates γ_2 about 16.2° at θ = 36.0°, α = 64.0° '
            '(4.4° at 10.0°, 40.4° at 80.0°); thick panels require offset hinges (Tachi 2011, '
            'DOI 10.1201/b10971-24).'
        ),
        (
            'Stage 3 (Simplified Auxetic Poisson Ratio, cf. Schenk & Guest 2013, '
            'DOI 10.1073/pnas.1217998110): Schenk & Guest use a different fold angle, the tilt of '
            'each facet, which is half the fold angle on this page\'s slider. This folio estimates '
            'cos φ = sin α · cos(γ_2/2) (φ about 27.2°) and ν_xy = −tan² φ, about −0.26 at default '
            'settings. That value is for stretching the sheet along one of its two in-plane '
            'directions; stretching it along the other gives the reciprocal, about −3.80.'
        ),
        (
            'Stage 4 (Illustrative Solar Shading Rule, Continuing A.03/A.04): Assuming '
            'SHGC_glass = 0.60 and η_shade = 0.845, SHGC = 0.60 · (1 − 0.845 cos θ) estimates '
            '0.19 (−68.4%) at 36.0° (0.10 at 10.0°, 0.51 at 80.0°); published simulations '
            '(Meloni et al. 2023, DOI 10.1016/j.scs.2023.104740; Kahramanoğlu & Çakıcı Alp 2023, '
            'DOI 10.1016/j.jobe.2023.106241) motivate this untested caveat, and cooling or '
            'daylight is not yet computed.'
        ),
    ],
    'readouts': [
        {'label': 'In-Plane Poisson Ratio (ν_xy)', 'value': '−0.26 (Model, −tan² φ)'},
        {'label': 'Effective Facade SHGC (Model)', 'value': '0.19 (Model, −68.4% vs Bare Glazing)'},
        {'label': 'Coupled Dihedral Angle (γ_2)', 'value': '16.2° (Model, γ_1 = θ)'},
        {
            'label': 'Kinematic Model Note (Fixed Text)',
            'value': '1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE A.10-A · CONTINUING A.04 MAXWELL–CALLADINE & M.05 RIGIDITY',
        'body': (
            'Folio A.04 frames have zero mechanisms (m = 0), whereas ideal zero-thickness '
            'Miura-ori uses one collective fold mode (m = 1; Miura 1985; Schenk & Guest 2013, '
            'DOI 10.1073/pnas.1217998110).'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.10-B · CSI 10 71 13 / 08 44 13 CONCEPT NOTE (NOT A SPEC)',
        'body': (
            'Mashrabiya screens temper glare and sun (El Semary et al. 2017, '
            'DOI 10.21625/archive.v1i1.113), motivating dynamic facades such as Al Bahar '
            '(Karanouh & Kerber 2015, DOI 10.3233/fde-150040; Attia 2017, '
            'DOI 10.5339/connect.2017.qgbc.6). This untested concept does not estimate cooling '
            'savings and is not verified by wind or load tests.'
        ),
    },
    'skill': {
        'filename': 'kinetic-origami-miura-facade-SKILL.md',
        'name': 'kinetic-origami-miura-facade',
        'description': (
            'Explanatory companion for Miura-ori rigid origami kinematics, Kawasaki '
            'flat-foldability, Schenk-Guest negative Poisson ratio (nu_xy = -tan^2(phi)), and '
            'illustrative solar shading; explanation only, not a facade or structural design method.'
        ),
        'rules': [
            (
                'This folio is an explanation, not a facade or structural design method; none '
                'of its assumed model numbers (about alpha = 64 deg, theta = 36 deg, '
                'nu_xy = -0.26, SHGC = 0.19) may be used on a real building or structure.'
            ),
            (
                "Check Kawasaki's flat-foldability condition sum(alpha_even) = sum(alpha_odd) = pi "
                "and Maekawa's mountain-valley parity |M - V| = 2 at each interior degree-4 vertex "
                'in an ideal zero-thickness sheet (Hull 2020, DOI 10.1017/9781108778633).'
            ),
            (
                "Under stated assumptions, evaluate tan(gamma_2 / 2) = cos(alpha) * tan(theta / 2), "
                'cos(phi) = sin(alpha) * cos(gamma_2 / 2), nu_xy = -tan^2(phi), and '
                'estimated SHGC = 0.60 * (1 - 0.845 * cos(theta)) (0.19 or -68.4% at 36 deg), '
                'noting Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) use a distinct '
                'parametrization and this untested caveat leaves daylight and cooling not verified.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                "REV 1.1 (Redated 2026-11-14): Grounding revision replacing an unsourced desk "
                "scene and JAXA/1980 attribution with Miura's 1985 ISAS report, recomputing "
                'about ν_xy = −0.37, γ_2 = 16.2°, and estimated SHGC = 0.19 under stated '
                'assumptions, and withdrawing untested cooling, wind, and zero-jam claims. '
                'Corrected 2026-12-25: that ν_xy used the slider fold θ inside cos φ where the '
                'smaller fold γ_2 belongs; with cos φ = sin α · cos(γ_2/2) the default is about '
                'ν_xy = −0.26.'
            ),
            'opus': (
                'Review: references checked by DOI in Crossref and Scite; arithmetic recomputed '
                'from the stated formulas.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-03',
            'summary': (
                'REV 1.0 (Published 2026-11-03): Volume V kinetic architecture monograph '
                'connecting Folios A.04, A.03 & M.05 with Miura-ori kinematics (DOI '
                '10.1073/pnas.1217998110) and mashrabiya-inspired solar screens.'
            ),
            'opus': (
                "Initial model review (2026-11-03); earlier 'verified' wording and ν_xy = −1.38 "
                'about an untested fold parameterization are withdrawn in REV 1.1.'
            ),
        },
    ],
    'volume': 5,
    'volume_code': 'VOL. 05',
    'reading_time': '10 MIN READ',
    'word_count': '2,600 WORDS',
    'scite': _SCITE_RECORD,
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '2,600 WORDS',
    'parent_folios': ['A.04', 'A.03', 'M.05'],
    'lineage_mode': (
        'REFERENCE_COMPLETION · Completes A.04 High-Tech Exoskeletons, A.03 Daylighting & '
        'M.05 Distance Rigidity'
    ),
    'scite': _SCITE_RECORD,
    'act1_title': "Act I — Miura's fold for spacecraft solar membranes",
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': _PLAIN_BRIDGE,
    'act1_body': (
        'Miura (1985) introduced biaxial folding of space membranes at the Institute of Space '
        'and Astronautical Science, and Hull (2020, DOI 10.1017/9781108778633) sets out '
        "Kawasaki's alternating-angle rule and Maekawa's mountain-valley count at flat-foldable "
        'four-crease vertices. Schenk and Guest (2013, DOI 10.1073/pnas.1217998110; indexed by '
        'Scite ML classification, Nicholson et al. 2021, DOI 10.1162/qss_a_00146) showed that a '
        'Miura-ori sheet exhibits a scale-independent negative in-plane Poisson ratio. In built '
        'architecture, the Al Bahar Towers in Abu Dhabi deploy automated polytetrafluoroethylene '
        'mesh screens inspired by origami and mashrabiya latticework (Karanouh & Kerber 2015, '
        'DOI 10.3233/fde-150040; Attia 2017, DOI 10.5339/connect.2017.qgbc.6). None of these '
        'model estimates may size a real facade.'
    ),
    'act1_stakes': (
        'Traditional mashrabiya screens temper glare, solar heat, airflow, and privacy (El Semary, '
        'Attalla & Gawad 2017, DOI 10.21625/archive.v1i1.113). Contemporary adaptive facades '
        'motorize exterior shades, requiring full-scale mockups, weather seals, and commissioning '
        '(Attia 2017, DOI 10.5339/connect.2017.qgbc.6). Rigid-origami coupling could move '
        'linked panels together, yet architectural plates have finite thickness that might bind '
        'without offset hinges (Tachi 2011, DOI 10.1201/b10971-24).'
    ),
    'pullquote': (
        '"In an ideal zero-thickness Miura-ori sheet, degree-4 vertex constraints link every '
        'facet into one collective motion (Miura 1985; Schenk & Guest 2013); thick architectural '
        'panels need hinge offsets and tolerances (Tachi 2011)."'
    ),
    'chronology': [
        (
            '1985',
            'Koryo Miura publishes biaxial packaging and deployment of space membranes via a '
            'herringbone parallelogram fold in ISAS Report No. 618 (Miura 1985).',
        ),
        (
            '2011',
            'Tomohiro Tachi formulates geometric hinge-offset methods for rigid-foldable thick '
            'origami panels (DOI 10.1201/b10971-24).',
        ),
        (
            '2013',
            'Mark Schenk and Simon D. Guest analyze Miura-ori folded metamaterials with a '
            'negative in-plane Poisson ratio (DOI 10.1073/pnas.1217998110).',
        ),
        (
            '2015–2023',
            'Karanouh & Kerber (DOI 10.3233/fde-150040) and Attia (DOI 10.5339/connect.2017.qgbc.6) '
            'evaluate the Al Bahar screens; Meloni et al. (DOI 10.1016/j.scs.2023.104740) and '
            'Kahramanoğlu & Çakıcı Alp (DOI 10.1016/j.jobe.2023.106241) simulate Miura-ori facades.',
        ),
    ],
    'act2_title': (
        'Act II — How the Teaching Model Works: Spherical Degree-4 Vertex Kinematics & '
        'Auxetic Poisson Inversion'
    ),
    'act2_analogy': (
        'Compare a crumpled paper receipt with a crisp highway road map folded along aligned '
        'herringbone creases. Pulling two opposite corners of the Miura road map opens every '
        'panel in one smooth motion instead of snagging at each corner. Where the analogy stops: '
        'a paper map carries hand forces only, while thick facade panels might bind without '
        'offset hinges and face wind, thermal expansion, and grit.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the kinematic script below. Origami Deployment Fold Angle sweeps '
        'the primary crease from 10.0 to 80.0 degrees, moving the estimated solar heat gain '
        'coefficient from about 0.10 when unfolded wide to 0.19 at 36.0 degrees and 0.51 when '
        'folded steeply. Next, Miura Parallelogram Sector Angle sweeps the corner angle from '
        '52.0 to 78.0 degrees, shifting the coupled secondary fold angle and negative in-plane '
        'Poisson ratio while Readout 4 stays fixed reference text.'
    ),
    'distill_diagram': {
        'analogy_title': 'The Synchronized Miura-Ori Lattice',
        'analogy_sub': 'Pulls open in length and width together in an ideal rigid sheet',
        'force_a_title': 'Deployment Fold Angle (θ_fold)',
        'force_a_sub': 'Sweeps 10° to 80°; modeled SHGC moves from 0.10 to 0.51',
        'force_b_title': 'Parallelogram Sector Angle (α_sec)',
        'force_b_sub': 'Sweeps 52° to 78°; shifts ν_xy and coupled dihedral γ_2',
        'threshold_title': 'Explanatory Kinematic State (Not for Design)',
        'threshold_pass': 'Model at 36°, 64°: ν_xy = −0.26, γ_2 = 16.2°, SHGC = 0.19',
        'threshold_fail': 'Thick panels bind without Tachi hinge offsets; wind untested',
    },
    'act2_intuition': (
        'Continuing Folio A.04 (m = 1 collective mode) and Folio M.05, four rigid parallelogram '
        'facets of acute angle α meet at a degree-4 vertex obeying ∑ α_even = ∑ α_odd = π and '
        '|M − V| = 2 (Hull 2020, DOI 10.1017/9781108778633). Under stated assumptions (γ_1 = θ), '
        'spherical geometry gives tan(γ_2/2) = cos α · tan(θ/2). Schenk & Guest (2013, '
        'DOI 10.1073/pnas.1217998110) derive negative in-plane Poisson ratios under their own '
        'fold-angle convention; this folio uses cos φ = sin α · cos(γ_2/2) with ν_xy = −tan² φ < 0. '
        'At α = 64.0° and θ = 36.0°, φ is about 27.2°, ν_xy is about −0.26, and γ_2 is about '
        '16.2°. Mixing assumed constants SHGC_glass = 0.60 and η_shade = 0.845 into '
        'SHGC = 0.60 · (1 − 0.845 · cos θ) estimates 0.19 (−68.4% vs 0.60 bare glazing). '
        'Separately, Meloni et al. (2023, DOI 10.1016/j.scs.2023.104740) simulated Miura-fold '
        'screens cutting pedestrian-level reflected irradiance by 61% on average and up to 90%, '
        'while Kahramanoğlu & Çakıcı Alp (2023, DOI 10.1016/j.jobe.2023.106241) simulated indoor '
        'visual comfort; neither daylight nor cooling energy is yet computed here.'
    ),
    'act2_deepening': (
        'At fixed θ = 36.0°, sweeping α from 52.0° to 78.0° changes estimated ν_xy from about '
        '−0.67 (γ_2 = 22.6°) to −0.05 (γ_2 = 7.7°). Sweeping θ from 10.0° to 80.0° at α = 64.0° '
        'shifts estimated SHGC from 0.10 (−83.2%) to 0.51 (−14.7%) and γ_2 from 4.4° to 40.4°, '
        'while Readout 4 displays fixed text (1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)). Real '
        'panels require offset hinges (Tachi 2011, DOI 10.1201/b10971-24) and mockup '
        'commissioning (Attia 2017, DOI 10.5339/connect.2017.qgbc.6); this untested page '
        'designs neither.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Deployment Fold Angle θ_fold): Sweep θ from 10.0° to 80.0° at '
            'α = 64.0° to compare estimated SHGC = 0.10 (−83.2%, γ_2 = 4.4°), 0.19 (−68.4%, '
            'γ_2 = 16.2° at 36.0°), and 0.51 (−14.7%, γ_2 = 40.4°).'
        ),
        (
            'Experiment 2 (Sector Angle α_sec): Hold θ = 36.0° and sweep α from 52.0° '
            '(ν_xy = −0.67, γ_2 = 22.6°) to 78.0° (ν_xy = −0.05, γ_2 = 7.7°).'
        ),
        (
            'Experiment 3 (Fixed Readout & Non-Design Caveat): Observe that Readout 4 stays '
            'fixed text across all 972 slider states; Plate B shows an uncalibrated '
            'illustrative 3D surface that is not verified by hardware, and no number here may '
            'size a real facade.'
        ),
    ],
    'act4_title': 'Act IV — Adaptive Facade Precedents, Archive Continuity & Open Questions',
    'act4_human_ai': (
        'Building on Folios A.03 and A.04 with Miura-ori kinematics (Schenk & Guest 2013, '
        'DOI 10.1073/pnas.1217998110), researchers could couple annual radiance and glare '
        'simulations (Meloni et al. 2023, DOI 10.1016/j.scs.2023.104740; Kahramanoğlu & Çakıcı '
        'Alp 2023, DOI 10.1016/j.jobe.2023.106241) before physical testing. This untested '
        'folio ran no radiance, energy, or wind simulation.'
    ),
    'act4_deepening': (
        'Real facades might still face thick-panel hinge offsets (Tachi 2011, '
        'DOI 10.1201/b10971-24), cyclic wind fatigue, dust fouling, and commissioning '
        'maintenance noted on Al Bahar (Attia 2017, DOI 10.5339/connect.2017.qgbc.6).'
    ),
    'cf_bridge': (
        'Standalone kinetic-architecture explanation (A.04 + A.03 + M.05 -> A.10; CSI 10 71 13 '
        'context only, not verified for structural or clinical use).'
    ),
    'sources': [
        'Schenk, M., & Guest, S. D. (2013). Geometry of Miura-folded metamaterials. Proceedings of '
        'the National Academy of Sciences (PNAS), 110(9), 3276–3281. DOI: 10.1073/pnas.1217998110.',
        'Miura, K. (1985). Method of packaging and deployment of large membranes in space. '
        'Institute of Space and Astronautical Science Report, 618, 1–9.',
        'Hull, T. C. (2020). Origametry: Mathematical Methods in Paper Folding. Cambridge '
        'University Press. DOI: 10.1017/9781108778633.',
        'Tachi, T. (2011). Rigid-Foldable Thick Origami. In Origami 5 (pp. 253–263). A K '
        'Peters/CRC Press. DOI: 10.1201/b10971-24.',
        'Karanouh, A., & Kerber, E. (2015). Innovations in dynamic architecture. Journal of '
        'Facade Design and Engineering, 3(2), 185–221. DOI: 10.3233/fde-150040.',
        'Attia, S. (2017). Evaluation of adaptive facades: The case study of Al Bahr Towers in '
        'the UAE. QScience Connect, 2017(2). DOI: 10.5339/connect.2017.qgbc.6.',
        'El Semary, Y. M., Attalla, H., & Gawad, I. (2017). Modern Mashrabiyas with High-tech '
        'Daylight Responsive Systems. The Academic Research Community Publication, 1(1), 11. '
        'DOI: 10.21625/archive.v1i1.113.',
        'Meloni, M., Zhang, Q., Cai, J., & Lee, D. S.-H. (2023). Origami-based adaptive facade '
        'for reducing reflected solar radiation in outdoor urban environments. Sustainable '
        'Cities and Society, 97, 104740. DOI: 10.1016/j.scs.2023.104740.',
        'Kahramanoğlu, B., & Çakıcı Alp, N. (2023). Enhancing visual comfort with Miura-ori-based '
        'responsive facade model. Journal of Building Engineering, 69, 106241. '
        'DOI: 10.1016/j.jobe.2023.106241.',
        'CSI MasterFormat 10 71 13 Exterior Sun Control Devices & 08 44 13 Glazed Aluminum '
        'Curtain Walls. Named for trade context only; sets none of the numbers here.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context '
        'of citations and classifies their intent using deep learning (https://scite.ai). '
        'Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-labelledby="tp-a10-svg-title">\n'
        '            <title id="tp-a10-svg-title">Miura-ori vertex and Poisson ratio model</title>\n'
        '            <line x1="40" y1="188" x2="640" y2="188" stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <g id="tp-a10-miura-cell" transform="translate(190, 108)">\n'
        '              <polygon points="-95,-48 -15,-22 -5,32 -85,6" fill="var(--tp-stone)" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '              <polygon points="-15,-22 75,-48 85,6 -5,32" fill="var(--tp-verdigris)" fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '              <polygon points="-85,6 -5,32 10,68 -70,42" fill="var(--tp-verdigris)" fill-opacity="0.22" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '              <polygon points="-5,32 85,6 100,42 10,68" fill="var(--tp-stone)" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '              <line x1="-15" y1="-22" x2="-5" y2="32" stroke="var(--tp-minium)" stroke-width="2.5"/>\n'
        '              <circle cx="-5" cy="32" r="5" fill="var(--tp-minium)"/>\n'
        '            </g>\n'
        '            <text x="52" y="26" font-size="10.5" font-weight="600" fill="currentColor">Miura-Ori Degree-4 Vertex &amp; Solar Screen Model</text>\n'
        '            <text id="tp-a10-svg-cell-text" x="52" y="206" font-size="10" fill="var(--tp-verdigris)">ν_xy = −tan² φ ≈ −0.26 (Model) · SHGC = 0.19 (Model)</text>\n'
        '            <line x1="355" y1="24" x2="355" y2="195" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="372" y="26" font-size="10" font-weight="600" fill="currentColor">Simplified ν_xy(θ, α) Curve (θ = 10°–80°)</text>\n'
        '            <path id="tp-a10-poisson-curve" data-custom-curve="1" d="M 380.0 77.4 L 415.0 77.8 L 450.0 78.4 L 485.0 79.4 L 520.0 80.7 L 555.0 82.4 L 590.0 84.8 L 625.0 88.1" fill="none" stroke="var(--tp-prussian)" stroke-width="2.6"/>\n'
        '            <circle id="tp-a10-op-dot" cx="471.0" cy="78.9" r="6" fill="var(--tp-minium)"/>\n'
        '            <text x="382" y="55" font-size="9.5" fill="var(--tp-prussian)">Spherical Law: tan(γ₂/2) = cos α · tan(γ₁/2)</text>\n'
        '            <text id="tp-a10-shgc-text" x="382" y="206" font-size="10" fill="var(--tp-verdigris)">Model Solar Heat Gain vs Bare Glazing: −68.4%</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Pavilion facade of folded white Miura-ori panels in a brushed steel frame over a dark '
        'floor lit by white lines.'
    ),
    'caption': (
        'Conceptual Vision Plate A.10-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of white folded Miura-ori panels in a brushed steel frame at blue hour: a '
        'loose, futuristic picture of deployable crease kinematics. It is not an engineering '
        'prototype.'
    ),
}

DISPATCH = {
    'kicker': (
        'KINETIC FACADE TEACHING DISPATCH · COMPLETING A.04, A.03 & M.05 · MIURA-ORI KINEMATICS'
    ),
    'headline': (
        'Miura-Ori Spherical Vertex Kinematics & Negative Poisson Ratios in an Explanatory '
        'Solar-Screen Model'
    ),
    'body': (
        'Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) showed that a Miura-folded sheet has '
        "a negative in-plane Poisson ratio. Continuing Folios A.04, A.03, and M.05, this untested "
        'parameterization estimates about ν_xy = −0.26, γ_2 = 16.2°, and assumed SHGC = 0.19 at '
        'θ = 36.0°, α = 64.0°; model values only, not verified for real structures.'
    ),
}

META_3D = (
    'Schematic 3D Surface: Folded Ridge Array (Illustrative)',
    'X / Z: Schematic Spatial Grid · Y: Uncalibrated Illustrative Heightfield (Not Solved from Miura-Ori Kinematics)',
)

ES_TRANSLATION = {
    'title_es': (
        'Origami Cinético y Fachadas Biomiméticas Desplegables Miura-Ori: Cinemática Isométrica '
        'de Pliegues, Inversión Auxética de Poisson y Envolventes Mashrabiya'
    ),
    'subtitle_es': (
        'Completando los Folios A.04, A.03 y M.05: explicación arquitectónica y cinemática, no '
        'un método de diseño estructural ni de fachadas, sobre cómo el pliegue de Koryo Miura '
        '(1985) y los metamateriales plegados de Schenk y Guest (2013) motivan celosías solares.'
    ),
    'act1_title_es': 'Acto I — El plegado de Miura para membranas solares espaciales',
    'why_es': (
        'Comparada con un recibo arrugado, una guía de carreteras doblada con pliegues Miura-ori '
        'abre todas sus caras en un solo movimiento al jalar dos esquinas opuestas. Donde termina '
        'la comparación: un mapa de papel casi no tiene espesor, mientras los paneles de fachada '
        'requieren bisagras desplazadas y enfrentan viento, dilatación térmica y polvo.'
    ),
    'plain_es': (
        'Si estiran una liga común entre los dedos, su parte central se adelgaza al alargarse. '
        'Una lámina doblada con el patrón Miura-ori responde al revés cuando se jalan sus '
        'esquinas. Este folio explora una pantalla solar plegable movida por un solo actuador en '
        'lugar de decenas de motores. Las celosías tradicionales mashrabiya regulan sol, calor y '
        'vistas hacia la calle. Las fachadas cinéticas actuales retoman esa idea con pantallas '
        'móviles, aunque en paneles reales hacen falta bisagras desplazadas y sellos contra '
        'intemperie. Este modelo didáctico calcula ángulos ideales y una regla ilustrativa de '
        'sombra solar con constantes supuestas, sin estimar enfriamiento ni luz natural. Este '
        'folio es una explicación, no un método de diseño estructural ni de fachadas, y ninguna '
        'de sus cifras puede usarse en una estructura real.'
    ),
    'deep_es': (
        'Cada vértice interior cumple las reglas de Kawasaki y Maekawa (Hull 2020, '
        'DOI 10.1017/9781108778633), dejando un grado de libertad en el modelo rígido ideal '
        '(Miura 1985). Schenk y Guest (2013, DOI 10.1073/pnas.1217998110) usan otra definición '
        'angular; este folio escribe tan(γ_2/2) = cos α · tan(θ/2) (γ_1 = θ), '
        'cos φ = sen α · cos(γ_2/2) y ν_xy = −tan² φ, dando ν_xy = −0.26 y γ_2 = 16.2° a θ = 36.0°, α = 64.0° '
        '(ν_xy pasa de −0.67 a −0.05 entre α = 52.0° y 78.0°). Con constantes supuestas '
        'SHGC_vidrio = 0.60 y η_sombra = 0.845, SHGC = 0.60 · (1 − 0.845 cos θ) da 0.10 a '
        '10.0°, 0.19 (−68.4%) a 36.0° y 0.51 a 80.0°, mientras la tarjeta 4 muestra texto fijo '
        '(1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)). Paneles reales requieren bisagras '
        'desplazadas (Tachi 2011, DOI 10.1201/b10971-24) y pruebas físicas (Attia 2017, '
        'DOI 10.5339/connect.2017.qgbc.6); ninguna cifra puede usarse en una obra real.'
    ),
 'act1_dropcap_es': 'En 1985, Koryo Miura diseñó un plegado en espina de pescado para desplegar membranas solares espaciales jalando dos esquinas opuestas. Cada vértice une cuatro facetas cuyos ángulos alternos suman π, coordinando el movimiento en hojas ideales. Luego se estudió para parasoles mashrabiya sin múltiples motores, aunque paneles reales tienen grosor, peso y viento. Este folio es educativo, no un método de diseño; no uses sus valores en obras reales.',
 'act1_body_es': 'Miura (1985) creó el plegado biaxial; Hull (2020, DOI 10.1017/9781108778633) detalla Kawasaki y Maekawa. Schenk y Guest (2013, DOI 10.1073/pnas.1217998110; Scite ML, Nicholson et al. 2021, DOI 10.1162/qss_a_00146) probaron su Poisson negativo. En Abu Dabi, Al Bahar Towers usan pantallas de PTFE tipo mashrabiya (Karanouh & Kerber 2015, DOI 10.3233/fde-150040; Attia 2017, DOI 10.5339/connect.2017.qgbc.6). No dimensiones fachadas con esto.',
 'act1_stakes_es': 'La mashrabiya modera sol, calor y privacidad (El Semary, Attalla & Gawad 2017, DOI 10.21625/archive.v1i1.113). Fachadas motorizadas exigen maquetas y sellos (Attia 2017, DOI 10.5339/connect.2017.qgbc.6); paneles gruesos se traban sin bisagras desplazadas (Tachi 2011, DOI 10.1201/b10971-24).',
 'pullquote_es': '"En una hoja Miura-ori ideal, los vértices grado 4 coordinan el plegado (Miura 1985; Schenk & Guest 2013); los paneles reales exigen bisagras desplazadas (Tachi 2011)."',
 'act2_analogy_es': 'Jala dos esquinas de un mapa Miura: se abre sin trabarse. Límite: los paneles reales son gruesos, necesitan bisagras desplazadas y enfrentan viento, polvo y dilatación.',
 'act2_plain_primer_es': 'El deslizador 1 varía θ (10.0° a 80.0°), cambiando el SHGC estimado de 0.10 a 0.19 (36.0°) y 0.51. El 2 varía α (52.0° a 78.0°), moviendo γ_2 y Poisson negativo. Readout 4 es texto fijo.',
 'act2_intuition_es': 'Como en A.04 (m = 1) y M.05, cuatro paralelogramos con ángulo α cumplen ∑ α_even = ∑ α_odd = π y |M − V| = 2 (Hull 2020, DOI 10.1017/9781108778633). Con γ_1 = θ, tan(γ_2/2) = cos α · tan(θ/2). Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) derivan Poisson negativo; aquí cos φ = sin α · cos(γ_2/2) y ν_xy = −tan² φ < 0. Para α = 64.0°, θ = 36.0°: φ ≈ 27.2°, ν_xy ≈ −0.26, γ_2 ≈ 16.2°. Con SHGC_glass = 0.60 y η_shade = 0.845, SHGC = 0.60·(1 − 0.845 cos θ) = 0.19 (−68.4%). Meloni et al. (2023, DOI 10.1016/j.scs.2023.104740) reportan −61% a −90% en irradiancia y Kahramanoğlu & Çakıcı Alp (2023, DOI 10.1016/j.jobe.2023.106241) simulan confort visual; aquí no se simuló luz ni energía.',
 'act2_deepening_es': 'Con θ = 36.0°, α de 52.0° a 78.0° cambia ν_xy de −0.67 (γ_2 = 22.6°) a −0.05 (7.7°). θ de 10.0° a 80.0° (α = 64.0°) mueve SHGC de 0.10 (−83.2%) a 0.51 (−14.7%) y γ_2 de 4.4° a 40.4°; Lectura 4 es fija (1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)). Paneles reales piden bisagras desplazadas (Tachi 2011, DOI 10.1201/b10971-24) y maquetas (Attia 2017, DOI 10.5339/connect.2017.qgbc.6).',
 'act4_human_ai_es': 'Con A.03, A.04 y Miura-ori (Schenk & Guest 2013, DOI 10.1073/pnas.1217998110), podrías acoplar radiancia y deslumbramiento (Meloni et al. 2023, DOI 10.1016/j.scs.2023.104740; Kahramanoğlu & Çakıcı Alp 2023, DOI 10.1016/j.jobe.2023.106241). Aquí no se ejecutaron simulaciones.',
 'act4_deepening_es': 'Fachadas reales enfrentan bisagras desplazadas (Tachi 2011, DOI 10.1201/b10971-24), viento, polvo y mantenimiento como en Al Bahar (Attia 2017, DOI 10.5339/connect.2017.qgbc.6).',
 'disc_body_es': 'Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) prueban Poisson negativo en Miura-ori. Siguiendo A.04, A.03 y M.05, este modelo estima ν_xy = −0.26, γ_2 = 16.2° y SHGC = 0.19 en θ = 36.0°, α = 64.0°; valores no verificados en obra.',
 'steps_es': [
     'Etapa 1 (Vértice plano de Kawasaki & Maekawa, continuando M.05): Cuatro facetas rígidas sin espesor convergen en un vértice de grado 4 que cumple las sumas de Kawasaki (π) y la paridad de Maekawa (|M − V| = 2; Hull 2020, DOI 10.1017/9781108778633), con 1 grado de libertad (DOF) en la lámina ideal (Miura 1985).',
     'Etapa 2 (Acoplamiento diedro de vértice esférico): Bajo los supuestos (γ_1 = θ), tan(γ_2/2) = cos α · tan(θ/2) estima γ_2 ≈ 16.2° con θ = 36.0°, α = 64.0° (4.4° a 10.0°, 40.4° a 80.0°); los paneles gruesos requieren bisagras con desplazamiento (Tachi 2011, DOI 10.1201/b10971-24).',
     'Etapa 3 (Coeficiente de Poisson auxético, cf. Schenk & Guest 2013, DOI 10.1073/pnas.1217998110): Schenk y Guest usan otro ángulo de pliegue, la inclinación de cada faceta, que es la mitad del ángulo de pliegue del deslizador de esta página. Este folio estima cos φ = sin α · cos(γ_2/2) (φ ≈ 27.2°) y ν_xy = −tan² φ, cerca de −0.26 en la configuración predeterminada. Ese valor corresponde a estirar la hoja en una de sus dos direcciones en el plano; si la estiras en la otra, obtienes el recíproco, cerca de −3.80.',
     'Etapa 4 (Regla ilustrativa de sombreado solar, continuando A.03/A.04): Asumiendo SHGC_glass = 0.60 y η_shade = 0.845, SHGC = 0.60 · (1 − 0.845 cos θ) estima 0.19 (−68.4%) a 36.0° (0.10 a 10.0°, 0.51 a 80.0°). Simulaciones de Meloni et al. 2023 (DOI 10.1016/j.scs.2023.104740) y Kahramanoğlu & Çakıcı Alp 2023 (DOI 10.1016/j.jobe.2023.106241) motivan esta advertencia; no se calculó la luz natural ni el enfriamiento.',
 ],
 'rules_es': [
     'Este folio es explicativo, no un método de diseño; no uses sus valores de modelo (α = 64°, θ = 36°, ν_xy = -0.26, SHGC = 0.19) en edificios o estructuras reales.',
     'Revisa la plegabilidad de Kawasaki sum(alpha_even) = sum(alpha_odd) = pi y la paridad de Maekawa |M - V| = 2 en cada vértice interior de grado 4 de una lámina ideal sin espesor (Hull 2020, DOI 10.1017/9781108778633).',
     'Evalúa tan(gamma_2 / 2) = cos(alpha) * tan(theta / 2), cos(phi) = sin(alpha) * cos(gamma_2 / 2), nu_xy = -tan^2(phi) y SHGC = 0.60 * (1 - 0.845 * cos(theta)) (0.19 o -68.4% a 36°). Considera que Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) usan otra parametrización y que la luz natural y el enfriamiento no están verificados.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Ángulo de plegado θ_fold): Varía θ de 10.0° a 80.0° con α = 64.0° para comparar el SHGC estimado: 0.10 (−83.2%, γ_2 = 4.4°), 0.19 (−68.4%, γ_2 = 16.2° a 36.0°) y 0.51 (−14.7%, γ_2 = 40.4°).',
     'Experimento 2 (Ángulo de sector α_sec): Mantén θ = 36.0° y varía α de 52.0° (ν_xy = −0.67, γ_2 = 22.6°) a 78.0° (ν_xy = −0.05, γ_2 = 7.7°).',
     'Experimento 3 (Lectura fija y advertencia): Fíjate que la Lectura 4 es texto fijo en los 972 estados del deslizador; la Placa B es una superficie 3D ilustrativa no calibrada ni verificada en hardware. No uses estos números para dimensionar fachadas reales.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Red sincronizada Miura-Ori',
     'analogy_sub': 'Se expande en longitud y anchura en una lámina rígida ideal',
     'force_a_title': 'Ángulo de plegado (θ_fold)',
     'force_a_sub': 'Varía de 10° a 80°; el SHGC modelado va de 0.10 a 0.51',
     'force_b_title': 'Ángulo de sector (α_sec)',
     'force_b_sub': 'Varía de 52° a 78°; desplaza ν_xy y el diedro γ_2',
     'threshold_title': 'Estado cinemático explicativo (No apto para diseño)',
     'threshold_pass': 'Modelo a 36°, 64°: ν_xy = −0.26, γ_2 = 16.2°, SHGC = 0.19',
     'threshold_fail': 'Paneles gruesos se traban sin los desplazamientos de Tachi; el viento no ha sido probado',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL A.10-A · CONTINUANDO A.04 MAXWELL–CALLADINE & M.05 RIGIDEZ',
     'body': 'Los marcos del Folio A.04 no tienen mecanismos (m = 0), mientras que el Miura-ori ideal sin espesor usa un modo de plegado colectivo (m = 1; Miura 1985; Schenk & Guest 2013, DOI 10.1073/pnas.1217998110).',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL A.10-B · NOTA CONCEPTUAL CSI 10 71 13 / 08 44 13 (NO ES UNA ESPECIFICACIÓN)',
     'body': 'Las pantallas Mashrabiya moderan el sol y el deslumbramiento (El Semary et al. 2017, DOI 10.21625/archive.v1i1.113), inspirando fachadas dinámicas como Al Bahar (Karanouh & Kerber 2015, DOI 10.3233/fde-150040; Attia 2017, DOI 10.5339/connect.2017.qgbc.6). Este concepto no probado no estima ahorros de enfriamiento ni ha sido verificado contra viento o carga.',
 },
}
