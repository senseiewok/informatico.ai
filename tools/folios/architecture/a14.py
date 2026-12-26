#!/usr/bin/env python3
"""Folio A.14 (ARCHITECTURE): Félix Candela's Hypar Ruled Shells: Straight-Line Formwork, Pucher Membrane Shear & Umbrella Limits."""
from __future__ import annotations

SLUG = 'a14'

PILLAR = 'architecture'

FOLIO = {
    'folio_id': 'A.14',
    'slug': 'a14',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.01', 'A.13'],
    'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Thrust Surfaces & A.13 Heinz Isler Thin Shells',
    'title': "Félix Candela's Hypar Ruled Shells: Hyperbolic Paraboloid Membrane Shear & Straight-Line Formwork",
    'subtitle': (
        "Continuing Folio A.01's funicular thrust surfaces and A.13's inverted-hanging shells: an explanation of how "
        "hyperbolic paraboloid (hypar) geometry uses straight timber rulings to form doubly curved 40 mm concrete "
        "umbrellas (12.0 m quadrant semi-span, 4.0 m rise), pairing Pucher's flat-projection membrane shear model "
        "(N_xy = 31.35 kN/m, σ_2 = -0.784 MPa) with free-edge, valley-rib, and buckling limits; not a design method."
    ),
    'date_published': '2026-11-21',
    'date_redated': '2026-12-25',
    'current_edition': 'REV 1.1',
    'status_badge': 'CANDELA HYPAR SHELL · REV 1.1',
    'primary_kernel': 'skills/architecture/a14/verify_a14_candela_hypar.py',
    'governing_law': 'z = (h / (a b)) x y · N_xy = (q_0 a b) / (2 h) · σ_1 = +N_xy / t · σ_2 = -N_xy / t · M_x = M_y = 0',
    'governing_law_latex': r"z = \frac{h}{a b}\,x y, \quad N_{xy} = \frac{q_0 a b}{2 h}, \\ \sigma_1 = +\frac{N_{xy}}{t}, \quad \sigma_2 = -\frac{N_{xy}}{t}, \quad M_x = M_y = 0",
    'colophon': {
        'identifier': 'A.14 · Félix Candela Hypar Ruled Shells & Pucher Membrane Shear · REV 1.1',
        'kernels': 'Doubly-Ruled Hypar Saddle · Pucher Flat-Projection Shear · 45-Degree Principal Arch-Tie Field',
        'benchmarks': (
            'Model values (not measurements): a = b = 12.0 m · h = 4.0 m · t = 40.0 mm · q_0 = 1.741 kN/m² · '
            'N_xy = 31.35 kN/m · σ_2 = -0.784 MPa · λ_comp = 20.1 · 80.0% shell-field thickness saving vs 200 mm slab · '
            'Q_storm = 8.0 L/s (576 m²)'
        ),
        'bridge': 'Continues A.01/A.13 · Idealized Pucher membrane shear vs. cantilevered free-edge & rib behavior',
    },
    'sliders': [
        {
            'label': 'Hypar Quadrant Semi-Span (a = b)',
            'min': 6.0,
            'max': 18.0,
            'step': 1.0,
            'value': 12.0,
            'unit': ' m',
        },
        {
            'label': 'Hypar Corner Rise (h)',
            'min': 1.0,
            'max': 6.0,
            'step': 0.5,
            'value': 4.0,
            'unit': ' m',
        },
    ],
    'steps': [
        (
            'Stage 1 (Doubly-Ruled Hypar Geometry & Unbent Timber Formwork): A hyperbolic paraboloid quadrant z(x, y) = (h / (a b)) x y '
            'has negative Gaussian curvature everywhere (an anticlastic saddle) yet contains two families of straight generating lines '
            'along constant x and constant y. Because every section parallel to the axes is a straight line, builders could assemble '
            'formwork from unbent straight timber planks without curved falsework (Cassinello et al. 2010, DOI 10.3989/ic.10.040; '
            'Garlock & Billington 2011, DOI 10.2749/101686611x13049248220564).'
        ),
        (
            'Stage 2 (Pucher Projected Membrane Equilibrium): Under uniform plan-projected gravity load q_0 = 1.741 kN/m² '
            '(40.0 mm concrete at ρ = 2,400 kg/m³ giving 0.941 kN/m² plus 0.80 kN/m² superimposed load), Pucher\'s 1934 projected '
            'equilibrium equation cancels normal membrane terms because ∂²z/∂x² = 0 and ∂²z/∂y² = 0 identically. In this idealized '
            'interior membrane model with supported edges, N_x = N_y = M_x = M_y = 0 and uniform shear becomes N_xy = (q_0 a b) / (2 h) = 31.35 kN/m.'
        ),
        (
            'Stage 3 (Diagonal Principal Arch-Tie Field & Thickness Ratio): Rotating 45 degrees onto the bisecting diagonals resolves pure '
            'shear into equal principal tension σ_1 = +N_xy / t = +0.784 MPa and principal compression σ_2 = -N_xy / t = -0.784 MPa. '
            'Against an allowable compressive threshold of 0.45 f_ck = 15.75 MPa (f_ck = 35 MPa), the model compressive ratio is '
            'λ_comp = 20.1, while the 40 mm shell field uses 80.0% less concrete volume than a 200 mm solid flat slab (excluding stem and ribs).'
        ),
        (
            'Stage 4 (Central Stormwater Funnel & Tier T2 Model Boundary): Grouping four quadrants into a 24.0 m by 24.0 m (576 m²) '
            'umbrella slopes rainwater inward toward a central hollow stem, collecting 8.0 L/s (28.8 m³/h) under 50 mm/h design rain. '
            'Hypothesis (Tier T2 analytical model): straight-ruled anticlastic curvature carries symmetric gravity load primarily in '
            'in-plane shear rather than bending. This flat-projection model is falsified for physical cantilevered umbrellas where slope-angle '
            'self-weight growth, free-edge boundary bending, valley-rib concentration, concrete creep, or thin-shell buckling '
            '(Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M; Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156) govern failure.'
        ),
    ],
    'readouts': [
        {
            'label': 'Membrane Shear Force (N_xy)',
            'value': '31.35 kN/m (Uniform in Model Quadrant)',
        },
        {
            'label': 'Principal Compressive Stress (σ_2)',
            'value': '-0.784 MPa (Quadrant Field, Model Service Load)',
        },
        {
            'label': 'Model Compressive Margin (λ_comp)',
            'value': 'λ_comp = 20.1 (80.0% Savings vs 200 mm)',
        },
        {
            'label': 'Stormwater Harvest Rate (50 mm/h)',
            'value': '8.0 L/s (28.8 m³/h, 576 m² Model Roof)',
        },
    ],
    'spec_plate': {
        'division': 'EXPLANATORY MODEL · IDEALIZED PUCHER HYPAR MECHANICS (NOT A DESIGN SPEC)',
        'title': 'Doubly-Ruled Hyperbolic Paraboloid Umbrella Shell (40 mm Field Model)',
        'body': (
            'Explanatory mathematical model (not a design method; none of its numbers may be used on a real structure) of an '
            'idealized 4-quadrant hyperbolic paraboloid umbrella (24.0 m by 24.0 m plan, a = b = 12.0 m quadrant semi-span, '
            'h = 4.0 m rise, 40.0 mm field thickness) under Pucher flat-projection equilibrium. Omits slope-angle weight '
            'amplification, cantilevered free-edge bending, valley ribs, reinforcement, and creep buckling.'
        ),
        'meta': (
            'References: Candela 1960 (DOI 10.14359/8024, 10.14359/8026) · Billington & Garlock 2010 (DOI 10.1061/(asce)st.1943-541x.0000144) · '
            'Wang et al. 2020 (DOI 10.1016/j.engstruct.2020.111156) · Model values, not measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.14-A · OVER 800 THIN SHELLS IN MEXICO CITY & BEYOND',
        'body': (
            'Cassinello, Schlaich, and Torroja (2010, DOI 10.3989/ic.10.040) document how Spanish-born architect-engineer Félix '
            'Candela built more than 800 reinforced-concrete thin shells—chiefly in Mexico—pairing doubly curved strength with '
            'low-cost carpentry. Billington and Garlock (2010, DOI 10.1061/(asce)st.1943-541x.0000144) and Garlock and Billington '
            '(2011, DOI 10.2749/101686611x13049248220564) examine how Candela united economy, efficiency, and sculptural form.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.14-B · STRAIGHT RULINGS VS. CANTILEVER EDGE BENDING',
        'body': (
            'Because z = (h / (a b)) x y has zero second partial derivatives along the x and y axes, Pucher\'s 1934 projected '
            'membrane equation yields constant shear N_xy = q_0 a b / (2 h) when edges carry tangential shear. In physical cantilevered '
            'umbrellas (Candela 1960, DOI 10.14359/8026; Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156; Wang et al. 2022, '
            'DOI 10.1016/j.engstruct.2022.114577), free outer edges and central valley intersections alter shear flow and demand '
            'nonlinear ultimate-load analysis (Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M).'
        ),
    },
    'skill': {
        'filename': 'candela-hypar-membrane-shear-SKILL.md',
        'name': 'candela-hypar-membrane-shear',
        'description': (
            'AI-agnostic explanatory mechanics skill for Félix Candela\'s doubly-ruled hyperbolic paraboloid '
            '(hypar) concrete shells, Pucher flat-projection membrane shear, and cantilever/rib limits (not a design method).'
        ),
        'rules': [
            'This is an explanation of an idealized mathematical model, not a structural design method; none of its numbers may be used on a real structure. Define one hypar quadrant as z(x, y) = (h / (a * b)) * x * y with twist c = (a * b) / h.',
            'Compute Pucher flat-projection membrane shear resultant as N_xy = (q_0 * a * b) / (2 * h) under uniform projected gravity load q_0, noting omitted slope-angle weight amplification.',
            'Resolve 45-degree principal stresses as sigma_1 = +N_xy / t (tension) and sigma_2 = -N_xy / t (compression) in the idealized interior membrane model.',
            'Evaluate compressive margin lambda_comp = (0.45 * f_ck) / |sigma_2| alongside shell-field thickness savings relative to a 200 mm slab, and flag free-edge bending and buckling limits.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-12-25',
            'summary': (
                'REV 1.1 (Redated 2026-12-25): Grounding pass replacing design-study framing with explicit non-design '
                'boundaries, stating bibliographic-record scope (Pucher 1934 cited via Candela 1960), dropping uncited '
                'entries (Heyman 1995; Maxwell 1864) and unattributed praise, and unifying es-MX tú register.'
            ),
            'opus': (
                'Verification: all 10 cited DOIs re-checked on Crossref with zero retractions; equations and readouts '
                'recomputed offline by skills/architecture/a14/verify_a14_candela_hypar.py (with --planted-defect).'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-21',
            'summary': (
                'REV 1.0 (Published 2026-11-21): Volume VII Architecture monograph continuing Folios A.01 & A.13 via Félix '
                'Candela\'s doubly-ruled hyperbolic paraboloid shells (1960 ACI papers), Pucher projected membrane shear (1934), '
                'central umbrella stormwater drainage, and modern multi-sided umbrella evaluations (Wang et al. 2020, 2022).'
            ),
            'opus': (
                'Independent verification: all 7 new DOIs checked via Crossref API, anchor paper checked via Scite tallies API '
                '(16 citing publications, 0 retractions), and hypar equilibrium equations recomputed offline by '
                'skills/architecture/a14/verify_a14_candela_hypar.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '13 MIN READ',
    'word_count': '3,280 WORDS',
    'scite': {
        'doi': '10.14359/8024',
        'fetched_on': '2026-11-21',
        'citing_publications': 16,
        'supporting': 0,
        'mentioning': 0,
        'contrasting': 0,
        'retracted': False,
        'summary': (
            'Scite Smart Citation index entry for Candela, General Formulas for Membrane Stresses in Hyperbolic Paraboloidical '
            'Shells (ACI Journal Proceedings, Vol. 57, 1960, DOI 10.14359/8024), checked 2026-11-21: 16 citing publications '
            '(0 supporting, 0 mentioning, 0 contrasting) and no retraction notice. Counts describe that paper, not this folio\'s model.'
        ),
    },
}

LONGFORM_DATA = {
    'reading_time': '13 MIN READ',
    'word_count': '3,280 WORDS',
    'parent_folios': ['A.01', 'A.13'],
    'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Thrust Surfaces & A.13 Heinz Isler Thin Shells',
    'scite': FOLIO['scite'],
    'why_it_matters': (
        "In this page's idealized model, a 40 mm shell uses 80.0% less concrete across the quadrant than "
        'a 200 mm solid slab, before counting the central stem, valley ribs, and foundation. The sloped '
        'valleys also send heavy rain down the hollow stem instead of letting it pond.'
    ),
    'act1_title': 'Act I — Curved roofs from straight pine boards',
    'act1_dropcap': (
        'Carpenters in Mexico City nailed straight pine boards onto tilted frames, and a curved concrete '
        'roof came out. In the post-war years a curved roof usually meant an expensive curved wooden '
        'scaffold, and most of that timber was discarded once the concrete set. Félix Candela, a '
        'Madrid-born architect who arrived in Mexico in 1939 and co-founded Cubiertas Ala, used a '
        'property of one saddle-shaped surface, the hyperbolic paraboloid, or hypar: every point on it '
        'lies on two straight lines. So his crews could cast concrete 40 mm thick on ordinary boards and '
        'reuse the lumber on the next hall, factory, or church. That leaves the question this page works '
        'through: how does a shell that thin carry its own weight, and what happens to the forces inside '
        'it when the saddle gets wider or flatter?'
    ),
    'act1_plain_bridge': (
        'Picture twisting a square wooden frame by lifting two opposite corners and pulling the other two down, then laying '
        'straight pencils from edge to edge. Although the surface curves like a saddle, every pencil stays straight. '
        'That geometric trick let Candela\'s crews build dramatic curved concrete roofs using ordinary flat lumber instead of custom curved carpentry. '
        'When four twisted squares meet at a central post like an inverted umbrella, the sloped valleys channel rainwater down '
        'the hollow stem instead of ponding. The catch is direct: make the twist too shallow, or leave outer corners hanging '
        'free without ribs, and forces climb while bending returns. This page explains a simplified model, not a design '
        'method, and none of its numbers may be used on a real structure.'
    ),
    'act1_body': (
        'Between 1950 and 1968, Candela and Cubiertas Ala built more than 800 thin concrete shells, '
        'chiefly in Mexico. Later writers analyzed the shells as structural art and examined how Candela '
        'united economy, efficiency, and sculptural form. The hypar has a second property, and it does '
        'the structural work: the surface arches upward along one diagonal and sags along the other. In '
        'the model on this page, the arching diagonal is squeezed and the sagging one is pulled, and that '
        "balance is how a sheet of concrete 40 mm thick carries the roof's weight."
        '\n\n'
        'The count of more than 800 shells, in Mexico and abroad, is chronicled by Cassinello, Schlaich, '
        'and Torroja (2010, DOI 10.3989/ic.10.040); the structural-art analysis is by Billington and '
        'Garlock (2010, DOI 10.1061/(asce)st.1943-541x.0000144; Garlock & Billington 2011, DOI '
        '10.2749/101686611x13049248220564). In two 1960 ACI Journal papers—General Formulas for Membrane '
        'Stresses in Hyperbolic Paraboloidical Shells (DOI 10.14359/8024) and Hyperbolic Paraboloidal '
        'Umbrella Shells under Vertical Loads (DOI 10.14359/8026), Candela presented equilibrium formulas '
        "grounded in Adolf Pucher's 1934 projected stress method (cited here via Candela 1960). Unlike "
        "Heinz Isler's synclastic shells in Folio A.13, anticlastic hypars arch upward along one diagonal "
        "and sag along the other. Recent studies re-evaluate Candela's 8-sided and hexagonal umbrellas "
        '(Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156; 2022, DOI '
        '10.1016/j.engstruct.2022.114577) alongside nonlinear shell mechanics (Ramm & Mehlhorn 1991, DOI '
        '10.1016/0141-0296(91)90050-M). Because this run read bibliographic records and abstracts rather '
        'than full subscription texts, those papers are cited for their subjects; the idealized model and '
        "numbers below are this folio's own."
    ),
    'act1_stakes': (
        'Flat reinforced-concrete roof slabs carry gravity loads by bending, pulling bottom concrete into tension where '
        'cracking demands deep sections and dense steel. A 200 mm solid slab spends much of its cement supporting its own '
        'dead weight. Redirecting gravity into in-plane membrane shear lets a 40.0 mm shell field use 80.0% less concrete '
        'volume across the quadrant field than a 200 mm slab—before counting the central stem, valley ribs, and foundation—while '
        'shedding heavy seasonal rain without ponding. Knowing both the reach and the limits of Pucher\'s shear formula keeps '
        'material-frugal shell analysis honest.'
    ),
    'pullquote': (
        '"Twist a square frame along its corners and straight timber boards weave a doubly curved roof—sending gravity along 45-degree '
        'arches and rain down the central stem."'
    ),
    'chronology': [
        (
            '1934',
            'Austrian engineer Adolf Pucher publishes projected shell equilibrium equations in Beton und Eisen, mapping spatial shell forces onto a flat horizontal reference grid.'
        ),
        (
            '1950–1968',
            'Félix Candela and Cubiertas Ala construct more than 800 thin concrete shells across Mexico, showing straight-plank formwork practical for industrial umbrellas and civic landmarks (Cassinello et al. 2010, DOI 10.3989/ic.10.040).'
        ),
        (
            '1960',
            'Candela publishes General Formulas for Membrane Stresses in Hyperbolic Paraboloidical Shells (DOI 10.14359/8024) and Hyperbolic Paraboloidal Umbrella Shells under Vertical Loads (DOI 10.14359/8026) in ACI Journal Proceedings.'
        ),
        (
            '2010–2022',
            'Billington & Garlock (2010, DOI 10.1061/(asce)st.1943-541x.0000144) frame Candela\'s shells as structural art, while Wang et al. (2020, DOI 10.1016/j.engstruct.2020.111156; 2022, DOI 10.1016/j.engstruct.2022.114577) evaluate multi-sided umbrella shells.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: The Saddle Twist and 45-Degree Arch-Tie Paths',
    'act2_analogy': (
        'A hyperbolic paraboloid quadrant acts like a woven saddle stretched between diagonal arches and suspension cables: '
        'along one 45-degree diagonal it arches upward in compression like a stone vault, while along the perpendicular diagonal '
        'it sags downward in tension like a hanging rope, keeping the interior membrane balanced in pure shear.'
    ),
    'act2_plain_primer': (
        'Use the two interactive sliders below to test how geometry controls force inside this idealized 40.0 mm concrete hypar model. '
        'The first slider adjusts Hypar Quadrant Semi-Span (a = b) from 6.0 m to 18.0 m (tripling the full umbrella width from 12 m to '
        '36 m). Watch how membrane shear force climbs with the square of semi-span because both the twist distance and the roof area '
        'grow together. The second slider adjusts Hypar Corner Rise (h) from 1.0 m to 6.0 m. Making the shell flatter (smaller h) '
        'forces shear and principal stresses sharply upward, whereas raising the corners reduces membrane stress proportionally. All '
        'numbers displayed are idealized analytical model values, not field measurements or a structural code check.'
    ),
    'distill_diagram': {
        'analogy_title': 'The Twisted Saddle & 45-Degree Arch-Tie Network',
        'analogy_sub': 'Straight asymptotic rulings remove second-derivative curvature terms, leaving pure diagonal tension and compression',
        'force_a_title': 'Quadrant Semi-Span (a = b)',
        'force_a_sub': 'Scales umbrella roof area (4ab) and Pucher membrane shear quadratically under fixed rise',
        'force_b_title': 'Hypar Corner Rise (h)',
        'force_b_sub': 'Controls geometric twist c = ab/h; flattening the rise amplifies N_xy inversely',
        'threshold_title': 'Model Compressive Margin (λ_comp)',
        'threshold_pass': 'Model margin λ_comp >= 3.0 in idealized interior membrane (not a building code check)',
        'threshold_fail': 'Below target λ_comp < 3.0 in idealized model (excessive shallow-shell compression)',
    },
    'act2_intuition': (
        'Consider one quadrant of a symmetrical umbrella shell spanning x in [0, a] and y in [0, b] with a = b = 12.0 m and '
        'corner rise h = 4.0 m, giving an overall four-quadrant umbrella footprint of 24.0 m by 24.0 m (576 m²). The elevation '
        'surface z(x, y) = (h / (a b)) x y defines geometric twist parameter c = (a b) / h = 36.0 m. At shell field thickness '
        't = 40.0 mm and concrete density ρ = 2,400 kg/m³, dead weight is 0.941 kN/m²; adding 0.80 kN/m² superimposed live/roofing '
        'load produces total plan-projected service load q_0 = 1.741 kN/m². Notice the explicit modeling simplification: projecting '
        'self-weight uniformly onto the horizontal plan omits the slope factor √(1 + (h x / a b)² + (h y / a b)²) that slightly '
        'increases dead load near steep corners.'
    ),
    'act2_deepening': (
        'Differentiating z(x, y) = (h / (a b)) x y gives ∂²z/∂x² = 0, ∂²z/∂y² = 0, and mixed twist curvature ∂²z/∂x∂y = h / (a b) = 1 / c. '
        'In Adolf Pucher\'s 1934 projected membrane equilibrium equation for downward vertical load q_0—which equates '
        'N_x(∂²z/∂x²) + 2 N_xy(∂²z/∂x∂y) + N_y(∂²z/∂y²) = +q_0 when horizontal external loads vanish—both normal-curvature terms drop out. '
        'When boundary members absorb tangential edge shear, the interior membrane settles into N_x = N_y = 0, M_x = M_y = 0, and '
        'uniform shear N_xy = +(q_0 a b) / (2 h) = +31.35 kN/m. Along 45-degree bisectors, Mohr\'s circle converts pure shear '
        'into principal tension σ_1 = +N_xy / t = +0.784 MPa and principal compression σ_2 = -N_xy / t = -0.784 MPa. Against an '
        'illustrative allowable compressive bound of 0.45 f_ck = 15.75 MPa (for f_ck = 35 MPa), λ_comp = 20.1, while a 40 mm shell '
        'field saves 80.0% volume versus a 200 mm slab and funnels 50 mm/h rainfall at 8.0 L/s (28.8 m³/h) down the central column. '
        'Hypothesis (Tier T2 analytical model): straight-ruled saddle geometry keeps interior membrane compression far below crushing '
        'at 40 mm thickness; this model is falsified for a physical cantilevered umbrella where free-edge boundary conditions, '
        'valley-rib concentration, asymmetric wind/snow loads, concrete creep, or snap-through buckling '
        '(Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M; Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156) dominate.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Quadratic Span Growth): Drag Hypar Quadrant Semi-Span (a = b) from 6.0 m to 18.0 m at h = 4.0 m. '
            'Notice membrane shear N_xy quadruples when semi-span doubles from 6.0 m to 12.0 m (7.84 kN/m to 31.35 kN/m), while '
            'stormwater catchment rises fourfold from 2.0 L/s to 8.0 L/s.'
        ),
        (
            'Experiment 2 (Inverse Corner-Rise Amplification): Lower Hypar Corner Rise (h) from 4.0 m down to 2.0 m at a = b = 12.0 m. '
            'Shear doubles cleanly to 62.69 kN/m and compressive margin λ_comp halves from 20.1 to 10.0.'
        ),
        (
            'Experiment 3 (High-Span Shallow Regime): Push Semi-Span to 18.0 m and drop Corner Rise to 1.0 m. Watch N_xy climb '
            'to 282.11 kN/m and σ_2 deepen to -7.053 MPa (λ_comp = 2.2 < 3.0), triggering the model alert state and illustrating why '
            'very flat hypars need deeper rise, thicker edges, or nonlinear buckling analysis.'
        ),
    ],
    'act4_title': 'Act IV — From Straight Timber Boards to Multi-Sided Umbrella Shells & Nonlinear Limits',
    'act4_human_ai': (
        'Candela\'s straight-board formwork trick made custom concrete shells economical when skilled labor was affordable and timber '
        'planks could be stripped and reused across dozens of repetitive umbrella bays (Tang 2015, DOI 10.1260/0266-3511.30.1.1; '
        'Garlock & Billington 2011, DOI 10.2749/101686611x13049248220564). Today, designers can pair straight-ruled parametric '
        'geometry scripts—for example in open-source COMPAS (https://github.com/compas-dev/compas, named as an available open tool, '
        'not run for this folio)—with reusable gridshell or modular scaffolding systems.'
    ),
    'act4_deepening': (
        'Where Pucher\'s hand formula gave Candela rapid preliminary sizing, modern finite-element evaluations of his 8-sided and '
        'hexagonal umbrellas (Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156; Wang et al. 2022, DOI '
        '10.1016/j.engstruct.2022.114577) alongside nonlinear concrete shell analysis (Ramm & Mehlhorn 1991, DOI '
        '10.1016/0141-0296(91)90050-M) examine realistic support ribs, cracking, creep, and cantilevered edge behavior that '
        'flat-projection membrane equations leave out. Open architectural engineering questions include how automated timber/steel '
        'ruled-surface falsework and recycled low-clinker concrete mixes can revive thin umbrella roofs for urban stormwater capture '
        'and shaded civic courtyards without sacrificing buckling or creep safety.'
    ),
    'cf_bridge': '',
    'sources': [
        'Candela, F. (1960). General Formulas for Membrane Stresses in Hyperbolic Paraboloidical Shells. ACI Journal Proceedings, 57. DOI: 10.14359/8024.',
        'Candela, F. (1960). Hyperbolic Paraboloidal Umbrella Shells under Vertical Loads. ACI Journal Proceedings, 57. DOI: 10.14359/8026.',
        'Billington, D. P., & Moreyra Garlock, M. E. (2010). Structural Art and the Example of Félix Candela. Journal of Structural Engineering, 136(4), 339–342. DOI: 10.1061/(asce)st.1943-541x.0000144.',
        'Garlock, M. E. M., & Billington, D. P. (2011). Eminent Structural Engineer: Félix Candela—Structural Artist of Thin Shell Concrete Forms. Structural Engineering International, 21(4), 520–523. DOI: 10.2749/101686611x13049248220564.',
        'Wang, S., Levine, A., Garlock, M., Contreras-Jiménez, J. A., & Jorquera-Lucerga, J. J. (2020). Structural evaluation of Félix Candela’s 8-sided hyperbolic paraboloidal umbrellas. Engineering Structures, 222, 111156. DOI: 10.1016/j.engstruct.2020.111156.',
        'Wang, S., Contreras-Jimenez, J. A., Jorquera-Lucerga, J. J., & Garlock, M. (2022). Structural analysis of Félix Candela’s hexagonal hyperbolic paraboloidal umbrellas. Engineering Structures, 266, 114577. DOI: 10.1016/j.engstruct.2022.114577.',
        'Cassinello, P., Schlaich, M., & Torroja, J. A. (2010). Félix Candela. En memoria (1910-1997). Del cascarón de hormigón a las estructuras ligeras del s. XXI. Informes de la Construcción, 62(519), 5–26. DOI: 10.3989/ic.10.040.',
        'Tang, G. (2015). An Overview of Historical and Contemporary Concrete Shells, Their Construction and Factors in Their General Disappearance. International Journal of Space Structures, 30(1), 1–12. DOI: 10.1260/0266-3511.30.1.1.',
        'Ramm, E., & Mehlhorn, G. (1991). On shape finding methods and ultimate load analyses of reinforced concrete shells. Engineering Structures, 13(2), 178–198. DOI: 10.1016/0141-0296(91)90050-M.',
        'Pucher, A. (1934). Über den Spannungszustand in gekrümmten Flächen. Beton und Eisen, 33(19), 298–304 (cited via Candela 1960).',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Ruled Hyperbolic Paraboloid Umbrella Section and Principal Membrane Stress">\n'
        '            <line x1="35" y1="186" x2="645" y2="186" stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" fill="currentColor">4-Quadrant Hypar Umbrella (Straight Rulings &amp; Stem Drain)</text>\n'
        '            <polygon id="tp-a14-umbrella-l" points="87,85 198,130 198,144 87,97" fill="var(--tp-prussian)" fill-opacity="0.18" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '            <polygon id="tp-a14-umbrella-r" points="198,130 309,85 309,97 198,144" fill="var(--tp-verdigris)" fill-opacity="0.18" stroke="var(--tp-verdigris)" stroke-width="2"/>\n'
        '            <line id="tp-a14-rule-1" x1="109" y1="94" x2="198" y2="132" stroke="var(--tp-prussian)" stroke-width="1" stroke-dasharray="3,2"/>\n'
        '            <line id="tp-a14-rule-2" x1="287" y1="94" x2="198" y2="132" stroke="var(--tp-verdigris)" stroke-width="1" stroke-dasharray="3,2"/>\n'
        '            <rect x="191" y="138" width="14" height="48" fill="var(--tp-stone)" fill-opacity="0.5" stroke="currentColor" stroke-width="1.5"/>\n'
        '            <path id="tp-a14-rain" d="M 115 81 L 184 116" stroke="var(--tp-minium)" stroke-width="1.8" stroke-dasharray="4,3"/>\n'
        '            <text id="tp-a14-span-lbl" x="198" y="176" text-anchor="middle" font-size="9" fill="currentColor">2a = 24.0 m · h = 4.0 m · Q = 8.0 L/s</text>\n'
        '            <line x1="376" y1="24" x2="376" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="394" y="24" font-size="10.5" font-weight="600" fill="currentColor">Pucher Principal Stress &amp; Shear Response</text>\n'
        '            <rect id="tp-a14-sig1-bar" x="412" y="91" width="52" height="9" rx="2" fill="var(--tp-minium)" fill-opacity="0.35" stroke="var(--tp-minium)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a14-sig2-bar" x="494" y="100" width="52" height="9" rx="2" fill="var(--tp-prussian)" fill-opacity="0.32" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <line x1="398" y1="100" x2="562" y2="100" stroke="currentColor" stroke-opacity="0.45" stroke-dasharray="3,2"/>\n'
        '            <circle id="tp-a14-nxy-dot" cx="604" cy="145" r="6" fill="var(--tp-verdigris)" stroke="currentColor" stroke-width="1.2"/>\n'
        '            <text id="tp-a14-sig1-lbl" x="438" y="83" text-anchor="middle" font-size="9" fill="var(--tp-minium)">+0.784 MPa</text>\n'
        '            <text id="tp-a14-sig2-lbl" x="520" y="123" text-anchor="middle" font-size="9" fill="var(--tp-prussian)">-0.784 MPa</text>\n'
        '            <text id="tp-a14-nxy-lbl" x="604" y="131" text-anchor="middle" font-size="9" fill="var(--tp-verdigris)">31.35 kN/m</text>\n'
        '            <text x="438" y="180" text-anchor="middle" font-size="8.5" fill="currentColor">σ_1 (Tie)</text>\n'
        '            <text x="520" y="180" text-anchor="middle" font-size="8.5" fill="currentColor">σ_2 (Arch)</text>\n'
        '            <text x="604" y="180" text-anchor="middle" font-size="8.5" fill="currentColor">N_xy</text>\n'
        '            <text x="44" y="206" font-size="10" fill="var(--tp-verdigris)">Idealized Pucher Membrane Model · Not a Structural Code Check</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Studio architectural photograph on a honed warm limestone workbench showing a matte pale-gray cast-concrete 4-quadrant '
        'inverted hyperbolic paraboloid umbrella scale model over a carved stone catch-basin on the right, beside an uncast '
        'straight-slat basswood saddle formwork cradle and ungraduated solid brass dividers on the left '
        '(physical studio scale-model study, not a full-scale measured building)'
    ),
    'caption': (
        'Studio Model Plate A.14-V · Physical scale-model study showing how unbent straight basswood slats assemble a doubly curved '
        'hyperbolic paraboloid saddle cradle (left) alongside a thin 4-quadrant inverted concrete umbrella draining to a central '
        'stem (right). Artistic studio model study; the numerical readouts on this page represent an idealized Pucher membrane model.'
    ),
}

DISPATCH = {
    'kicker': 'MEMBRANE SHELL DISPATCH · CANDELA 1960 & MULTI-SIDED UMBRELLA STUDIES (WANG ET AL. 2020, 2022)',
    'headline': 'Straight-Board Rulings, Pucher Shear Flow, and the Edge Boundaries of Thin Hypar Umbrellas',
    'body': (
        'Pairing Félix Candela\'s 1960 ACI shell formulations (DOI 10.14359/8024, 10.14359/8026) with contemporary structural '
        'evaluations of 8-sided and hexagonal umbrellas (Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156; 2022, DOI '
        '10.1016/j.engstruct.2022.114577), this folio inspects a 40 mm hypar quadrant (a = b = 12.0 m, h = 4.0 m) where model shear '
        'is 31.35 kN/m (σ_2 = -0.784 MPa, λ_comp = 20.1). Model values only, not field measurements.'
    ),
}

META_3D = (
    'Candela Hyperbolic Paraboloid Saddle Surface & Pucher Membrane Shear',
    'X: Quadrant Semi-Span a = b · Z: Corner Rise h · Y: Principal Membrane Stress & N_xy',
)

ES_TRANSLATION = {
    'title_es': (
        'Cascarones Reglados de Félix Candela: Cortante de Membrana de Pucher y Cimbra de Duelas Rectas'
    ),
    'subtitle_es': (
        'Continuando las superficies funiculares de A.01 y las cáscaras de A.13: explicación de cómo el '
        'paraboloide hiperbólico permite colar paraguas de concreto de 40 mm (semiclaro 12.0 m, flecha 4.0 m) sobre tablas rectas, '
        'acoplando el modelo plano de Pucher (N_xy = 31.35 kN/m, σ_2 = -0.784 MPa) con sus límites de borde libre y pandeo; no es un método de diseño.'
    ),
    'act1_title_es': 'Acto I — Techos curvos con tablas rectas de pino',
    'why_es': (
        'En el modelo idealizado de esta página, un cascarón de 40 mm usa 80.0% menos concreto en el '
        'cuadrante que una losa maciza de 200 mm, antes de contar el fuste central, las nervaduras y la '
        'cimentación. Los valles inclinados además mandan la lluvia intensa por el fuste hueco en lugar '
        'de dejar que se encharque.'
    ),
    'bridge_es': (
        'Continúa A.01 y A.13: equilibrio idealizado de membrana de Pucher frente a flexión de borde libre y nervaduras reales.'
    ),
    'plain_es': (
        'Imagina torcer un marco cuadrado levantando dos esquinas opuestas y bajando las otras dos. Aunque la superficie se curva '
        'como silla de montar, si apoyas lápices rectos de un borde al opuesto, cada lápiz toca la superficie sin doblarse. '
        'Ese principio geométrico permitió que las cuadrillas de Félix Candela en México armaran cimbras con tablas comunes de pino '
        'rectas para colar cascarones de concreto de apenas 40 mm de espesor. Al reunir cuatro cuadrantes en un paraguas invertido '
        'sobre una columna hueca, la lluvia escurre al bajante central. Esta página explica un modelo simplificado, no un método de '
        'diseño, y ninguno de sus números debe usarse en una estructura real.'
    ),
    'deep_es': (
        'En el plano analítico, este folio evalúa un cuadrante de paraboloide hiperbólico z(x, y) = (h / (a b)) x y con a = b = 12.0 m, '
        'flecha de esquina h = 4.0 m (parámetro de alabeo c = 36.0 m) y espesor de campo t = 40.0 mm. Bajo carga proyectada uniforme '
        'q_0 = 1.741 kN/m² (peso propio de 0.941 kN/m² más 0.80 kN/m² de sobrecarga, omitiendo el factor de pendiente hacia las esquinas), '
        'las derivadas segundas ∂²z/∂x² y ∂²z/∂y² se anulan y la ecuación proyectada de Pucher (1934) arroja cortante uniforme '
        'N_xy = 31.35 kN/m con N_x = N_y = M_x = M_y = 0 en el interior idealizado. A 45 grados surgen esfuerzos principales '
        'σ_1 = +0.784 MPa (tracción) y σ_2 = -0.784 MPa (compresión), con razón de margen λ_comp = 20.1 respecto a 0.45 f_ck (f_ck = 35 MPa), '
        'un ahorro de 80.0% en el espesor del campo frente a una losa maciza de 200 mm y una captación pluvial de 8.0 L/s (28.8 m³/h) '
        'sobre 576 m² a 50 mm/h. Hipótesis (modelo de nivel T2): la curvatura reglada sostiene carga simétrica en régimen de cortante '
        'con compresión reducida; el modelo se refuta en paraguas reales en voladizo si la flexión de borde libre, las nervaduras en '
        'los valles, la fluencia lenta o el pandeo delgado (Ramm y Mehlhorn, 1991; Wang et al., 2020, 2022) dominan la respuesta.'
    ),
 'act1_dropcap_es': (
     'Los carpinteros clavaban tablas rectas de pino sobre marcos inclinados, y de ahí salía un techo '
     'curvo de concreto. En la Ciudad de México de la posguerra, un techo curvo solía exigir una '
     'cimbra curva y costosa, y casi toda esa madera se desechaba cuando el concreto fraguaba. Félix '
     'Candela, arquitecto nacido en Madrid que llegó a México en 1939 y cofundó Cubiertas Ala, '
     'aprovechó una propiedad de una superficie con forma de silla de montar, el paraboloide '
     'hiperbólico o hypar: por cada uno de sus puntos pasan dos rectas. Así sus cuadrillas podían '
     'colar concreto de 40 mm de espesor sobre tablas comunes y volver a usar la madera en la '
     'siguiente nave, fábrica o iglesia. De ahí la pregunta que recorre esta página: ¿cómo sostiene su '
     'propio peso un cascarón tan delgado, y qué pasa con las fuerzas en su interior cuando la silla '
     'se hace más ancha o más plana?'
 ),
 'act1_body_es': (
     'Entre 1950 y 1968, Candela y Cubiertas Ala construyeron más de 800 cascarones delgados de '
     'concreto, sobre todo en México. Quienes los estudiaron después los analizan como arte '
     'estructural y examinan cómo Candela unió economía, eficiencia y forma escultórica. El hypar '
     'tiene una segunda propiedad, y es la que hace el trabajo estructural: la superficie se arquea '
     'hacia arriba en una diagonal y cuelga en la otra. En el modelo de esta página, la diagonal que '
     'se arquea trabaja en compresión y la que cuelga en tensión, y con ese equilibrio una lámina de '
     'concreto de 40 mm de espesor carga el peso del techo.'
     '\n\n'
     'El conteo de más de 800 cascarones, en México y el extranjero, lo relatan Cassinello, Schlaich y '
     'Torroja (2010, DOI 10.3989/ic.10.040); el análisis como arte estructural es de Billington y '
     'Garlock (2010, DOI 10.1061/(asce)st.1943-541x.0000144; Garlock & Billington 2011, DOI '
     '10.2749/101686611x13049248220564). En dos artículos de 1960 en ACI Journal —General Formulas for '
     'Membrane Stresses in Hyperbolic Paraboloidical Shells (DOI 10.14359/8024) e Hyperbolic '
     'Paraboloidal Umbrella Shells under Vertical Loads (DOI 10.14359/8026)— Candela expuso fórmulas '
     'de equilibrio basadas en los esfuerzos proyectados de Adolf Pucher de 1934 (citado aquí vía '
     'Candela 1960). A diferencia de las cáscaras sinclásticas de Heinz Isler en A.13, los hypars '
     'anticlásticos se arquean hacia arriba en una diagonal y cuelgan en la otra. Estudios recientes '
     'reevalúan sus paraguas de 8 lados y hexagonales (Wang et al. 2020, DOI '
     '10.1016/j.engstruct.2020.111156; 2022, DOI 10.1016/j.engstruct.2022.114577) junto con mecánica '
     'no lineal (Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M). Como esta revisión leyó '
     'registros bibliográficos y resúmenes sin textos completos por suscripción, esas obras se citan '
     'por su tema; el modelo idealizado y las cifras siguientes son propios de este folio.'
 ),
 'act1_stakes_es': 'Las losas planas de concreto reforzado resisten la gravedad por flexión, poniendo la cara inferior en tensión y exigiendo peraltes altos y acero denso. Una losa maciza de 200 mm gasta gran parte de su cemento en sostener su propio peso. Redirigir la gravedad hacia cortante de membrana permite que un campo de 40.0 mm use 80.0% menos volumen de concreto en el cuadrante que una losa de 200 mm —antes de contar fuste, nervaduras y cimentación— mientras desaloja lluvias intensas sin encharcarse. Conocer el alcance y los límites de la fórmula de Pucher mantiene honesto el análisis de cascarones.',
 'pullquote_es': '"Tuerce un marco cuadrado por sus esquinas y las tablas de madera rectas tejen un techo doblemente curvo, enviando la gravedad a través de arcos de 45 grados y la lluvia por el tallo central".',
 'act2_analogy_es': 'Un cuadrante de paraboloide hiperbólico actúa como una silla de montar tejida y estirada entre arcos diagonales y cables de suspensión: a lo largo de una diagonal de 45 grados se arquea hacia arriba en compresión como una bóveda de piedra, mientras que a lo largo de la diagonal perpendicular se hunde hacia abajo en tensión como una cuerda colgante, manteniendo la membrana interior equilibrada en cortante puro.',
 'act2_plain_primer_es': 'Usa los dos deslizadores interactivos de abajo para probar cómo la geometría controla la fuerza dentro de este modelo idealizado de hypar de concreto de 40.0 mm. El primer deslizador ajusta la Semiluz del Cuadrante del Hypar (a = b) de 6.0 m a 18.0 m (triplicando el ancho total de la sombrilla de 12 m a 36 m). Fíjate cómo la fuerza de cortante de membrana aumenta con el cuadrado de la semiluz, ya que tanto la distancia de torsión como el área del techo crecen simultáneamente. El segundo deslizador ajusta la Elevación de la Esquina del Hypar (h) de 1.0 m a 6.0 m. Hacer que el cascarón sea más plano (h más pequeña) dispara los esfuerzos principales y el cortante hacia arriba, mientras que elevar las esquinas reduce el esfuerzo de membrana proporcionalmente. Todos los números mostrados son valores de modelo analítico idealizados, no mediciones de campo ni una verificación de código estructural.',
 'act2_intuition_es': 'Imagina un cuadrante de una sombrilla simétrica que abarca x en [0, a] y y en [0, b] con a = b = 12.0 m y una elevación de esquina h = 4.0 m, lo que da una huella total de la sombrilla de cuatro cuadrantes de 24.0 m por 24.0 m (576 m²). La superficie de elevación z(x, y) = (h / (a b)) x y define el parámetro de torsión geométrica c = (a b) / h = 36.0 m. Con un espesor del campo del cascarón t = 40.0 mm y una densidad del concreto ρ = 2,400 kg/m³, el peso propio es de 0.941 kN/m²; al sumar una carga viva o de cubierta superpuesta de 0.80 kN/m², se produce una carga de servicio total proyectada en planta q_0 = 1.741 kN/m². Fíjate en la simplificación explícita del modelo: proyectar el peso propio uniformemente sobre el plano horizontal omite el factor de pendiente √(1 + (h x / a b)² + (h y / a b)²) que incrementa ligeramente el peso propio cerca de las esquinas pronunciadas.',
 'act2_deepening_es': 'Al diferenciar z(x, y) = (h / (a b)) x y obtienes ∂²z/∂x² = 0, ∂²z/∂y² = 0 y una curvatura de torsión mixta ∂²z/∂x∂y = h / (a b) = 1 / c. En la ecuación de equilibrio de membrana proyectada de Adolf Pucher de 1934 para una carga vertical descendente q_0 —la cual establece que N_x(∂²z/∂x²) + 2 N_xy(∂²z/∂x∂y) + N_y(∂²z/∂y²) = +q_0 cuando las cargas externas horizontales desaparecen— ambos términos de curvatura normal se anulan. Cuando los elementos perimetrales absorben el cortante tangencial de los bordes, la membrana interior se estabiliza en N_x = N_y = 0, M_x = M_y = 0 y un cortante uniforme N_xy = +(q_0 a b) / (2 h) = +31.35 kN/m. A lo largo de las bisectrices de 45 grados, el círculo de Mohr convierte el cortante puro en tensión principal σ_1 = +N_xy / t = +0.784 MPa y compresión principal σ_2 = -N_xy / t = -0.784 MPa. Frente a un límite compresivo permisible ilustrativo de 0.45 f_ck = 15.75 MPa (para f_ck = 35 MPa), λ_comp = 20.1, mientras que un campo de cascarón de 40 mm ahorra un 80.0% de volumen frente a una losa de 200 mm y canaliza una lluvia de 50 mm/h a 8.0 L/s (28.8 m³/h) hacia la columna central. Hipótesis (modelo analítico de Nivel T2): la geometría de silla de montar de reglas rectas mantiene la compresión de la membrana interior muy por debajo del aplastamiento con un espesor de 40 mm; este modelo se refuta para una sombrilla física en voladizo donde predominan las condiciones de borde de borde libre, la concentración en las costillas del valle, las cargas asimétricas de viento o nieve, la fluencia del concreto o el pandeo por salto (snap-through buckling) (Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M; Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156).',
 'act4_human_ai_es': 'El truco del cimbrado de tablas rectas de Candela hizo que los cascarones de concreto personalizados fueran económicos cuando la mano de obra calificada era asequible y los tablones de madera podían retirarse y reutilizarse en docenas de crujías de sombrillas repetitivas (Tang 2015, DOI 10.1260/0266-3511.30.1.1; Garlock & Billington 2011, DOI 10.2749/101686611x13049248220564). Hoy en día, los diseñadores pueden combinar scripts de geometría paramétrica de reglas rectas —por ejemplo, en la herramienta de código abierto COMPAS (https://github.com/compas-dev/compas, mencionada como una herramienta disponible, no ejecutada para este folio)— con sistemas de gridshell reutilizables o andamiajes modulares.',
 'act4_deepening_es': 'Mientras que la fórmula manual de Pucher permitió a Candela realizar un dimensionamiento preliminar rápido, las evaluaciones modernas de elementos finitos de sus sombrillas hexagonales y de 8 lados (Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156; Wang et al. 2022, DOI 10.1016/j.engstruct.2022.114577), junto con el análisis no lineal de cascarones de concreto (Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M), examinan costillas de soporte realistas, agrietamiento, fluencia y el comportamiento del borde en voladizo que las ecuaciones de membrana de proyección plana omiten. Las preguntas abiertas de ingeniería arquitectónica incluyen cómo el cimbrado automatizado de superficies regladas de madera o acero y las mezclas de concreto reciclado con bajo contenido de clínker pueden revivir los techos de sombrilla delgados para la captación de agua pluvial urbana y patios cívicos sombreados sin sacrificar la seguridad ante el pandeo o la fluencia.',
 'disc_body_es': 'Al combinar las formulaciones de cascarones ACI de 1960 de Félix Candela (DOI 10.14359/8024, 10.14359/8026) con evaluaciones estructurales contemporáneas de sombrillas hexagonales y de 8 lados (Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156; 2022, DOI 10.1016/j.engstruct.2022.114577), este folio analiza un cuadrante hypar de 40 mm (a = b = 12.0 m, h = 4.0 m) donde el cortante del modelo es de 31.35 kN/m (σ_2 = -0.784 MPa, λ_comp = 20.1). Solo valores de modelo, no mediciones de campo.',
 'steps_es': [
     'Etapa 1 (Geometría Hypar Doblemente Reglada y Cimbrado de Madera sin Doblar): Un cuadrante de paraboloide hiperbólico z(x, y) = (h / (a b)) x y tiene curvatura gaussiana negativa en todas partes (una silla de montar anticlástica), pero contiene dos familias de líneas generatrices rectas a lo largo de x constante y y constante. Debido a que cada sección paralela a los ejes es una línea recta, los constructores podían armar el cimbrado con tablones de madera rectos sin necesidad de cimbras curvas (Cassinello et al. 2010, DOI 10.3989/ic.10.040; Garlock & Billington 2011, DOI 10.2749/101686611x13049248220564).',
     'Etapa 2 (Equilibrio de Membrana Proyectada de Pucher): Bajo una carga de gravedad uniforme proyectada en planta q_0 = 1.741 kN/m² (concreto de 40.0 mm a ρ = 2,400 kg/m³ que da 0.941 kN/m² más una carga superpuesta de 0.80 kN/m²), la ecuación de equilibrio proyectada de Pucher de 1934 anula los términos normales de la membrana porque ∂²z/∂x² = 0 y ∂²z/∂y² = 0 idénticamente. En este modelo idealizado de membrana interior con bordes soportados, N_x = N_y = M_x = M_y = 0 y el cortante uniforme se convierte en N_xy = (q_0 a b) / (2 h) = 31.35 kN/m.',
     'Etapa 3 (Campo de Arco-Tirante Principal Diagonal y Relación de Espesor): Al rotar 45 grados hacia las diagonales bisectrices, el cortante puro se descompone en tensión principal σ_1 = +N_xy / t = +0.784 MPa y compresión principal σ_2 = -N_xy / t = -0.784 MPa iguales. Frente a un umbral compresivo permisible de 0.45 f_ck = 15.75 MPa (f_ck = 35 MPa), la relación compresiva del modelo es λ_comp = 20.1, mientras que el campo del cascarón de 40 mm utiliza un 80.0% menos de volumen de concreto que una losa plana sólida de 200 mm (excluyendo el fuste y las costillas).',
     'Etapa 4 (Embudo Central de Agua Pluvial y Límite del Modelo de Nivel T2): Al agrupar cuatro cuadrantes en una sombrilla de 24.0 m por 24.0 m (576 m²), el agua de lluvia fluye hacia adentro, hacia un fuste central hueco, recolectando 8.0 L/s (28.8 m³/h) bajo una lluvia de diseño de 50 mm/h. Hipótesis (modelo analítico de Nivel T2): la curvatura anticlástica de reglas rectas soporta la carga de gravedad simétrica principalmente mediante cortante en el plano, en lugar de flexión. Este modelo de proyección plana se refuta para sombrillas físicas en voladizo donde gobiernan la falla el incremento del peso propio por el ángulo de pendiente, la flexión de borde libre, la concentración en las costillas del valle, la fluencia del concreto o el pandeo de cascarones delgados (Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M; Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156).',
 ],
 'rules_es': [
     'Esta es una explicación de un modelo matemático idealizado, no un método de diseño estructural; ninguno de sus números puede usarse en una estructura real. Define un cuadrante hypar como z(x, y) = (h / (a * b)) * x * y con torsión c = (a * b) / h.',
     'Calcula la resultante del cortante de membrana de proyección plana de Pucher como N_xy = (q_0 * a * b) / (2 * h) bajo una carga de gravedad proyectada uniforme q_0, señalando la omisión de la amplificación del peso por el ángulo de pendiente.',
     'Resuelve los esfuerzos principales a 45 grados como sigma_1 = +N_xy / t (tensión) y sigma_2 = -N_xy / t (compresión) en el modelo idealizado de membrana interior.',
     'Evalúa el margen compresivo lambda_comp = (0.45 * f_ck) / |sigma_2| junto con el ahorro de espesor del campo del cascarón en relación con una losa de 200 mm, y señala los límites de pandeo y flexión de borde libre.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Crecimiento Cuadrático del Claro): Arrastra el semivuelo del cuadrante hypar (a = b) de 6.0 m a 18.0 m con h = 4.0 m. Fíjate que el cortante de membrana N_xy se cuadruplica cuando el semivuelo se duplica de 6.0 m a 12.0 m (de 7.84 kN/m a 31.35 kN/m), mientras que la captación de agua pluvial aumenta cuatro veces, de 2.0 L/s a 8.0 L/s.',
     'Experimento 2 (Amplificación Inversa de la Elevación de Esquina): Baja la elevación de la esquina del hypar (h) de 4.0 m a 2.0 m con a = b = 12.0 m. El cortante se duplica exactamente a 62.69 kN/m y el margen compresivo λ_comp se reduce a la mitad, de 20.1 a 10.0.',
     'Experimento 3 (Régimen Superficial de Claro Alto): Lleva el semivuelo a 18.0 m y baja la elevación de la esquina a 1.0 m. Observa cómo N_xy sube a 282.11 kN/m y σ_2 se profundiza a -7.053 MPa (λ_comp = 2.2 < 3.0), activando el estado de alerta del modelo e ilustrando por qué los hypars muy planos necesitan una elevación mayor, bordes más gruesos o un análisis de pandeo no lineal.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'La silla de montar torcida y la red de arco-tirante a 45 grados',
     'analogy_sub': 'Las generatrices asintóticas rectas eliminan los términos de curvatura de segunda derivada, dejando tensión y compresión diagonales puras',
     'force_a_title': 'Semivuelo del cuadrante (a = b)',
     'force_a_sub': 'Escala el área del techo de la sombrilla (4ab) y el cortante de membrana de Pucher de forma cuadrática bajo una elevación fija',
     'force_b_title': 'Elevación de esquina del hypar (h)',
     'force_b_sub': 'Controla la torsión geométrica c = ab/h; reducir la elevación amplifica N_xy de forma inversa',
     'threshold_title': 'Margen compresivo del modelo (λ_comp)',
     'threshold_pass': 'Margen del modelo λ_comp >= 3.0 en la membrana interior idealizada (no es una verificación de código de construcción)',
     'threshold_fail': 'Por debajo del objetivo λ_comp < 3.0 en el modelo idealizado (compresión excesiva en cascarón delgado)',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA A.14-A · MÁS DE 800 CASCARONES DELGADOS EN LA CIUDAD DE MÉXICO Y MÁS ALLÁ',
     'body': 'Cassinello, Schlaich y Torroja (2010, DOI 10.3989/ic.10.040) documentan cómo el arquitecto e ingeniero nacido en España, Félix Candela, construyó más de 800 cascarones delgados de concreto reforzado —principalmente en México— combinando la resistencia de la doble curvatura con carpintería de bajo costo. Billington y Garlock (2010, DOI 10.1061/(asce)st.1943-541x.0000144) y Garlock y Billington (2011, DOI 10.2749/101686611x13049248220564) examinan cómo Candela unió economía, eficiencia y forma escultórica.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA A.14-B · GENERATRICES RECTAS VS. FLEXIÓN DE BORDE EN VOLADIZO',
     'body': 'Debido a que z = (h / (a b)) x y tiene derivadas parciales segundas iguales a cero a lo largo de los ejes x e y, la ecuación de membrana proyectada de Pucher de 1934 produce un cortante constante N_xy = q_0 a b / (2 h) cuando los bordes soportan el cortante tangencial. En sombrillas físicas en voladizo (Candela 1960, DOI 10.14359/8026; Wang et al. 2020, DOI 10.1016/j.engstruct.2020.111156; Wang et al. 2022, DOI 10.1016/j.engstruct.2022.114577), los bordes exteriores libres y las intersecciones del valle central alteran el flujo de cortante y exigen un análisis no lineal de carga última (Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M).',
 },
}
