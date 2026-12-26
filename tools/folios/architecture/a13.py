#!/usr/bin/env python3
"""Folio A.13 (ARCHITECTURE): Heinz Isler's Funicular Thin-Shell Domes: Inverted-Hanging Form-Finding, Zoelly Buckling & Imperfection Knockdowns."""
from __future__ import annotations

SLUG = 'a13'

PILLAR = 'architecture'

FOLIO = {
    'folio_id': 'A.13',
    'slug': 'a13',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.01', 'A.11'],
    'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Thrust Surfaces & A.11 3D Polyhedral Graphic Statics',
    'title': "Heinz Isler's Funicular Thin-Shell Domes: Inverted-Hanging Form-Finding, Zoelly Buckling & Imperfection Knockdowns",
    'subtitle': (
        "Continuing Folio A.01's 2D catenary thrust lines and A.11's 3D polyhedral force diagrams: an explanatory model of "
        "Heinz Isler's physical form-finding—inverted hanging cloth, pneumatic membranes, and molded hills—paired with an idealized "
        "spherical cap (31.6 m span, 4.2 m rise, 90.0 mm thickness) comparing Zoelly classical buckling against an illustrative "
        "imperfection-sensitivity knockdown curve; not a structural design method."
    ),
    'date_published': '2026-11-20',
    'date_redated': '2026-11-20',
    'current_edition': 'REV 1.0',
    'status_badge': 'ISLER SHELL BUCKLING · REV 1.0',
    'primary_kernel': 'skills/architecture/a13/verify_a13_isler_buckling.py',
    'governing_law': 'R = (L² + 4f²)/(8f) · σ_mem = q R / (2t) · p_cr^cl = 2E / √(3(1−ν²)) · (t/R)² · p_cr^act = γ_kd · p_cr^cl',
    'governing_law_latex': r"R = \frac{L^2 + 4 f^2}{8 f}, \quad \sigma_{\mathrm{mem}} = \frac{q R}{2 t}, \\ p_{\mathrm{cr}}^{\mathrm{cl}} = \frac{2 E}{\sqrt{3(1 - \nu^2)}}\left(\frac{t}{R}\right)^2, \quad p_{\mathrm{cr}}^{\mathrm{act}} = \gamma_{\mathrm{kd}}\,p_{\mathrm{cr}}^{\mathrm{cl}}",
    'colophon': {
        'identifier': 'A.13 · Heinz Isler Funicular Thin-Shell Domes & Imperfection Knockdowns · REV 1.0',
        'kernels': 'Inverted-Hanging Membrane Analogy · Zoelly Classical Shell Buckling · Imperfection Knockdown Curve',
        'benchmarks': 'Idealized spherical-cap model: L = 31.6 m · f = 4.2 m · R = 31.82 m · t = 90.0 mm · σ_mem = 0.587 MPa · p_cr^cl = 282.9 kN/m² · γ_kd = 0.189 · p_cr^act = 53.4 kN/m² · λ_b = 16.1',
        'bridge': 'Continues A.01/A.11 · Explanatory spherical-cap stability model, not a design method',
    },
    'sliders': [
        {
            'label': 'Shell Crown Thickness (t)',
            'min': 40.0,
            'max': 140.0,
            'step': 5.0,
            'value': 90.0,
            'unit': ' mm',
        },
        {
            'label': 'Concrete Elastic Modulus (E_c)',
            'min': 15.0,
            'max': 45.0,
            'step': 1.0,
            'value': 30.0,
            'unit': ' GPa',
        },
    ],
    'steps': [
        (
            'Stage 1 (Inverted-Hanging Cloth & Pneumatic Form-Finding): In his 1959 Madrid lecture to the International '
            'Association for Shell Structures (published 1961; described in Chilton & Chuang 2017, DOI 10.1007/s00004-017-0357-5), Swiss '
            'engineer Heinz Isler grouped physical shell form-finding into molded earth hills, inflated membranes, and hanging '
            'cloth stiffened and inverted so gravity tension paths become compression paths.'
        ),
        (
            'Stage 2 (Idealized Spherical-Cap Geometry & Uniform-Projection Membrane Stress): As an analytical explanation—distinct '
            'from Deitingen Süd\'s three-point free-edge wing shells—the model assumes a spherical cap of span L = 31.6 m and '
            'assumed rise f = 4.2 m (R = 31.82 m, rim half-angle φ_0 = 29.8°). At t = 90.0 mm, assumed density ρ = 2,400 kg/m³, '
            'standard gravity g = 9.80665 m/s², and assumed superimposed load 1.20 kN/m², uniform plan-projected load is '
            'q = 3.318 kN/m² (omitting rim slope sec φ_0 = 1.152 and edge bending), giving Laplace–Young crown compression '
            'σ_mem = q R / (2 t) = 0.587 MPa.'
        ),
        (
            'Stage 3 (Zoelly Classical Elastic Buckling & Mixed-Model Disclosure): Because σ_mem = 0.587 MPa is under 2% of an '
            'assumed 35 MPa reference concrete strength, crushing does not govern this idealized model. Pairing plan-projected '
            'cap stress with R. Zoelly\'s 1915 closed-sphere linear-elastic radial-pressure formula at E_c = 30.0 GPa and assumed '
            'ν = 0.20 gives p_cr^cl = 282.9 kN/m²—an upper bound omitting creep, cracking (Ramm & Mehlhorn 1991, DOI '
            '10.1016/0141-0296(91)90050-M), asymmetric snow, and edge bending.'
        ),
        (
            'Stage 4 (Illustrative Knockdown Curve & Tier T2 Hypothesis): Hutchinson (1967, DOI 10.1115/1.3607667), Gerasimidis et al. '
            '(2018, DOI 10.1115/1.4040455), and Abbasi, Derveni, and Reis (2023, DOI 10.1115/1.4056801) study why inward dimples '
            'reduce spherical shell buckling loads below Zoelly\'s classical value. Evaluating this folio\'s own assumed empirical-style '
            'function γ_kd = 0.14 + 0.32 exp(−0.1 √(R/t)) (not a code rule) at R/t = 353.5 gives γ_kd = 0.189, p_cr^act = 53.4 kN/m², '
            'and ratio λ_b = 16.1 against an assumed illustrative floor λ_b = 3.0. Hypothesis (Tier T2 model): inward-dimple elastic '
            'snap-through governs model reserve rather than crushing; falsified on a physical shell if creep, cracking, uneven snow, '
            'or deeper dimples push collapse below λ_b = 3.0. None of these numbers may be used on a real structure.'
        ),
    ],
    'readouts': [
        {
            'label': 'Membrane Compressive Stress',
            'value': '0.587 MPa (Crown, Model Service Load)',
        },
        {
            'label': 'Zoelly Classical Buckling Pressure',
            'value': '282.9 kN/m² (Idealized Linear Elastic)',
        },
        {
            'label': 'Illustrative Knockdown Pressure',
            'value': 'γ_kd = 0.189 ⇒ p_cr = 53.4 kN/m² (Model)',
        },
        {
            'label': 'Model Buckling Ratio (λ_b)',
            'value': '16.1 (Model Value · Not a Structural Check)',
        },
    ],
    'spec_plate': {
        'division': 'MODEL PLATE · IDEALIZED SPHERICAL-CAP BUCKLING EXPLANATION (NOT A DESIGN SPEC)',
        'title': 'Idealized Funicular Spherical-Cap Shell Model (90 mm Crown Reference)',
        'body': (
            'Explanatory model of an idealized spherical cap (L = 31.6 m, assumed f = 4.2 m, R = 31.82 m, t = 90.0 mm) '
            'comparing Zoelly classical elastic buckling against an assumed imperfection knockdown curve. Inspired by '
            'Heinz Isler\'s Deitingen Süd shells (90 mm thick at the free edge), whose three-point free-edge wing geometry is not a spherical cap. '
            'This is an explanation, not a design method, and none of its numbers may be used on a real structure.'
        ),
        'meta': (
            'References: Ramm & Mehlhorn 1991 (DOI 10.1016/0141-0296(91)90050-M) · Hutchinson 1967 (DOI 10.1115/1.3607667) · '
            'Abbasi et al. 2023 (DOI 10.1115/1.4056801) · Tang 2015 (DOI 10.1260/0266-3511.30.1.1) · Model values, not measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.13-A · DEITINGEN SÜD (1968) VS. SPHERICAL-CAP IDEALIZATION',
        'body': (
            'Heinz Isler\'s Deitingen Süd motorway canopies in Switzerland (1968) span 31.6 m across triangular three-point '
            'concrete wings (Chilton & Chuang 2017, DOI 10.1007/s00004-017-0357-5). This folio borrows only the 31.6 m span scale and '
            '90.0 mm reference thickness for an idealized closed-form spherical cap; free-edge wing shells carry edge forces '
            'that a uniform spherical-cap formula does not model.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.13-B · INWARD DIMPLES VS. OUTWARD BUMPS (ABBASI ET AL. 2023)',
        'body': (
            'Doubly curved compression shells lose load capacity abruptly when localized geometric defects seed an inward '
            'buckle. Hutchinson (1967, DOI 10.1115/1.3607667) analyzed spherical-shell imperfection sensitivity, Gerasimidis '
            'et al. (2018, DOI 10.1115/1.4040455) studied buckling knockdowns for imperfection-sensitive shells, and Abbasi, '
            'Derveni, and Reis (2023, DOI 10.1115/1.4056801) compared spherical shells with dimpled versus bumpy defects.'
        ),
    },
    'skill': {
        'filename': 'isler-thin-shell-buckling-SKILL.md',
        'name': 'isler-thin-shell-buckling',
        'description': (
            'Explanatory companion for idealized thin spherical-cap membrane stress, Zoelly (1915) classical elastic buckling, '
            'and an illustrative imperfection knockdown curve. An explanation, not a design method; no number here may be used '
            'on a real structure.'
        ),
        'rules': [
            'This is an explanation of thin-shell buckling mechanics, not a design method; none of its numbers may be used on a real structure.',
            'Compute spherical-cap radius R = (L^2 + 4 * f^2) / (8 * f) and uniform-projection crown stress sigma_mem = (q * R) / (2 * t) with g = 9.80665 m/s^2, noting omitted rim slope sec(phi_0).',
            'Pair plan-projected stress with Zoelly (1915) closed-sphere classical pressure p_cr^cl = (2 * E / sqrt(3 * (1 - nu^2))) * (t / R)^2 and verify quadratic (t/R)^2 scaling when thickness doubles.',
            'Evaluate the assumed illustrative knockdown curve gamma_kd(R/t) = 0.14 + 0.32 * exp(-0.1 * sqrt(R / t)) (not a code rule) and check that a 15 mm negative-control cap drops below assumed lambda_b = 3.0.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-20',
            'summary': (
                'REV 1.0 (Published 2026-11-20): Volume VII Architecture monograph continuing Folios A.01 & A.11 via '
                'Heinz Isler\'s physical form-finding, Zoelly (1915) classical spherical shell buckling, Hutchinson (1967) '
                'imperfection sensitivity, Ramm & Mehlhorn (1991) nonlinear concrete shell analysis, and Abbasi et al. (2023) '
                'dimpled-versus-bumpy spherical defect mechanics.'
            ),
            'opus': (
                'Independent verification: cited DOIs matched against Crossref metadata and Scite tallies '
                '(51 citing publications and 12 classified citation statements for Ramm & Mehlhorn 1991, 0 retractions), '
                'and spherical-cap equations recomputed offline by '
                'skills/architecture/a13/verify_a13_isler_buckling.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '12 MIN READ',
    'word_count': '2,980 WORDS',
    'scite': {
        'doi': '10.1016/0141-0296(91)90050-M',
        'fetched_on': '2026-11-20',
        'citing_publications': 51,
        'total_smart_citations': 12,
        'supporting': 0,
        'mentioning': 12,
        'contrasting': 0,
        'unclassified': 0,
        'retracted': False,
        'summary': (
            'Scite index entry [observed: Scite ML citation classification, accessed 2026-11-20] for Ramm & Mehlhorn, '
            'On shape finding methods and ultimate load analyses of reinforced concrete shells (Engineering Structures, 1991, '
            'DOI 10.1016/0141-0296(91)90050-M): 51 citing publications; 12 classified citation statements in the index '
            '(0 supporting, 12 mentioning, 0 contrasting) and no retraction notice. Counts describe that paper, not this folio\'s model.'
        ),
    },
}

LONGFORM_DATA = {
    'reading_time': '12 MIN READ',
    'word_count': '2,980 WORDS',
    'parent_folios': ['A.01', 'A.11'],
    'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Thrust Surfaces & A.11 3D Polyhedral Graphic Statics',
    'scite': FOLIO['scite'],
    'why_it_matters': (
        "A curved shell can be far thinner than a flat slab: this page's 90.0 mm model cap is one fifth "
        'the thickness of an illustrative 450 mm flat slab, before counting edge beams, supports, or '
        'foundations. The price is that a small inward dent can make a thin shell buckle at stresses well '
        'below crushing.'
    ),
    'act1_title': 'Act I — A roof shape found by hanging cloth',
    'act1_dropcap': (
        'In September 1959, Swiss engineer Heinz Isler presented a paper called New Shapes for Shells at '
        'a shell congress in Madrid. He hung wet fabric from corner pins until gravity pulled every '
        'thread taut, stiffened it with plaster or winter frost, and turned it upside down to get the '
        'shape of a roof. A roof shaped that way can be made very thin, so what makes a thin concrete '
        'dome give way? Flip the cloth, and the paths that hung in pure tension arch upward in '
        'compression. Yet thin curved concrete roofs rarely fail by crushing. Small inward dents can '
        'trigger sudden elastic buckling long before the concrete reaches its compressive limit. In '
        'Madrid, Isler set hanging cloth beside two other physical ways of finding a shape: inflated '
        "membranes and molded earth hills. This folio pairs Isler's hanging-cloth lineage with an "
        'idealized spherical-cap buckling model. It is an explanation, not a design method, and none of '
        'its numbers may be used on a real structure.'
    ),
    'act1_plain_bridge': (
        'In plain words, hold a wet bedsheet by four corners and watch gravity pull every thread tight. '
        'Freeze that hanging curve solid and flip it upside down so it arches like a roof. '
        'Every line that pulled in tension now pushes cleanly toward the supports in compression, with minimal bending. '
        'That inversion gave Heinz Isler thin concrete canopies spanning wide spaces. '
        'Making a thirty-meter roof thin, though, introduces a second physical limit. '
        'A thin concrete dome rarely crushes under its own weight. '
        'Like an aluminum soda can pressed from above, a small inward dent can make a thin dome snap inward early. '
        'Analysts therefore compare the smooth ideal shell against a reduced buckling capacity that accounts for small surface dents. '
        'This page explains that mechanism on an idealized model; none of its numbers apply to real buildings.'
    ),
    'act1_body': (
        "In 1968, Isler's Deitingen Süd motorway canopies were built in Switzerland: triangular concrete "
        'wings on three supports, spanning 31.6 m with a free edge 90 mm thick (Chilton & Chuang 2017, DOI '
        '10.1007/s00004-017-0357-5). This page borrows only that '
        'span and that thickness. It puts them on a simpler shape, a cap cut from a sphere, and asks how '
        'much pressure such a thin cap could take before it buckles. The real wings have free edges that '
        'carry forces a uniform spherical-cap formula does not model.'
        '\n\n'
        'Gabriel Tang (2015, DOI 10.1260/0266-3511.30.1.1) surveys historical and contemporary concrete '
        'shells, their construction, and factors in their disappearance. John Chilton and Chu-Chun '
        "Chuang (2017, DOI 10.1007/s00004-017-0357-5) describe Heinz Isler's 1959 Madrid paper "
        '(published 1961) and the twin 1968 Deitingen Süd motorway canopies in Switzerland (31.6 m '
        'span, 90 mm free edge). Ekkehard Ramm and Gerhard Mehlhorn (1991, DOI '
        '10.1016/0141-0296(91)90050-M) examine shape-finding methods and ultimate-load analyses of '
        'reinforced concrete shells, while Gabriel Tang and Remo Pedreschi (2020, DOI '
        '10.1061/(ASCE)AE.1943-5568.0000430) study timber gridshells used as formwork for thin concrete '
        'shells. Because only bibliographic records and abstracts were read for these cited works, apart '
        'from excerpts of Chilton and Chuang 2017 (with '
        'Zoelly 1915 and Isler 1961 referenced through that secondary literature), this folio cites them '
        'strictly for their stated subjects; all model parameters, combined equations, and computed '
        "values below are this folio's own and are recomputed offline by its verifier."
    ),
    'act1_stakes': (
        'Flat concrete slabs carry vertical loads in bending, placing half the depth in tension. Doubling a flat beam\'s '
        'span multiplies uniform-load bending moment by four, so wide flat slabs spend much of their depth supporting '
        'self-weight. Curved funicular shells carry uniform gravity load mainly as in-plane compression, illustrating an '
        '80.0% thickness reduction between a 90.0 mm model cap and an illustrative 450 mm flat reference thickness (one '
        'fifth the thickness, before counting edge beams, supports, or foundations). Examining why thin shells buckle '
        'elastically at stresses well below crushing clarifies both their efficiency and their vulnerability—as an '
        'educational explanation only, not for sizing real roofs.'
    ),
    'pullquote': (
        '"A hanging cloth traces compression paths by gravity, yet a thin dome lives or fails by whether a small inward '
        'dimple triggers elastic snap-through long before crushing."'
    ),
    'chronology': [
        (
            '1915',
            'R. Zoelly (ETH Zürich doctoral thesis) derives the classical linear-elastic radial buckling pressure p_cr^cl of a uniform complete sphere.'
        ),
        (
            '1959–1968',
            'Heinz Isler presents "New Shapes for Shells" in Madrid (1959, published 1961) and, in 1968, builds the twin Deitingen Süd canopies, which span 31.6 m and have a free edge 90 mm thick (Chilton & Chuang 2017, DOI 10.1007/s00004-017-0357-5).'
        ),
        (
            '1967',
            'John W. Hutchinson publishes Imperfection Sensitivity of Externally Pressurized Spherical Shells in Journal of Applied Mechanics (DOI 10.1115/1.3607667).'
        ),
        (
            '1991–2023',
            'Ramm & Mehlhorn (1991, DOI 10.1016/0141-0296(91)90050-M) examine concrete shell shape-finding and ultimate load; Gerasimidis et al. (2018, DOI 10.1115/1.4040455) and Abbasi, Derveni & Reis (2023, DOI 10.1115/1.4056801) analyze spherical buckling knockdowns and dimpled versus bumpy defects.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: The Empty Aluminum Soda Can',
    'act2_analogy': (
        'Press straight down on an empty aluminum soda can and its thin wall holds compression, until one inward dent makes '
        'it snap. Where this picture stops: a soda can is an axial metal cylinder, whereas a concrete roof shell creeps, '
        'cracks, and carries uneven snow on discrete supports.'
    ),
    'act2_plain_primer': (
        'Use the two sliders below to test this idealized spherical-cap model. The first slider sets Shell Crown Thickness '
        'from 40.0 mm to 140.0 mm. Thickening the cap raises self-weight linearly, whereas Zoelly classical buckling '
        'pressure rises with the square of thickness. The second slider sets Concrete Elastic Modulus from 15.0 GPa to '
        '45.0 GPa, scaling elastic buckling pressure linearly while leaving membrane stress unchanged. All four readouts '
        'update live from the closed-form equations; they are idealized model outputs, not measurements or code checks.'
    ),
    'distill_diagram': {
        'analogy_title': 'The Aluminum Soda-Can Dent',
        'analogy_sub': 'Curvature keeps membrane compression small, leaving dent-sensitive elastic snap-through as the model limit',
        'force_a_title': 'Shell Crown Thickness (t)',
        'force_a_sub': 'Drives quadratic Zoelly buckling scaling (t/R)^2 and slenderness R/t',
        'force_b_title': 'Concrete Elastic Modulus (E_c)',
        'force_b_sub': 'Scales classical and knocked-down elastic buckling pressures linearly',
        'threshold_title': 'Model Buckling Reserve Ratio (λ_b)',
        'threshold_pass': 'Model ratio λ_b >= 3.0 in idealized cap (assumed threshold, not a code check)',
        'threshold_fail': 'Below assumed model floor λ_b < 3.0 (thin-cap snap-through regime)',
    },
    'act2_intuition': (
        'Take an idealized spherical cap of span L = 31.6 m and assumed crown rise f = 4.2 m (distinct from Deitingen Süd\'s '
        'three-point free-edge wings). Chord geometry gives curvature radius R = (L^2 + 4 f^2)/(8 f) = 3,341 / 105 ≈ 31.82 m '
        'and rim half-angle φ_0 = 29.8° (sec φ_0 = 1.152). Assuming density ρ = 2,400 kg/m³, standard gravity g = 9.80665 m/s², '
        'and t = 90.0 mm gives uniform plan-projected self-weight q_sw = ρ g t = 2.118 kN/m² (omitting the 15.2% steeper rim '
        'slope and edge thickening); adding an assumed 1.20 kN/m² superimposed load gives q = 3.318 kN/m² and Laplace–Young '
        'crown stress σ_mem = q R / (2 t) = 0.587 MPa, well below an assumed 35 MPa reference concrete strength.'
    ),
    'act2_deepening': (
        'To estimate elastic buckling, this folio pairs that plan-projected cap load with R. Zoelly\'s 1915 linear-elastic '
        'radial-pressure formula for a complete uniform sphere: p_cr^cl = (2 E_c / √(3(1 − ν^2))) (t/R)^2 = 282.9 kN/m² at '
        'E_c = 30.0 GPa and assumed ν = 0.20 (evaluated with unrounded R = 31.819 m). Because imperfect shells buckle well '
        'below Zoelly\'s line—studied for spherical shells by Hutchinson (1967, DOI 10.1115/1.3607667), Gerasimidis et al. '
        '(2018, DOI 10.1115/1.4040455), and Abbasi, Derveni, and Reis (2023, DOI 10.1115/1.4056801), the model multiplies '
        'p_cr^cl by an assumed empirical-style knockdown curve γ_kd = 0.14 + 0.32 exp(−0.1 √(R/t)) (an illustrative trend '
        'with assumed constants 0.14, 0.32, and 0.1, not a published code formula). At t = 90.0 mm (R/t = 353.5), this gives '
        'γ_kd = 0.189, p_cr^act = 53.4 kN/m², and λ_b = p_cr^act / q = 16.1. Hypothesis (Tier T2 model): inward-dimple elastic '
        'snap-through governs model reserve rather than crushing; falsified for a physical concrete shell if creep, cracking '
        '(Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M), uneven snow, or deeper dimples reduce collapse below the '
        'assumed λ_b = 3.0 floor or induce edge bending.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Quadratic Thickness Scaling): Drag Shell Crown Thickness (t) from 90.0 mm up to 140.0 mm at '
            'E_c = 30.0 GPa. Zoelly pressure rises from 282.9 to 684.4 kN/m², knockdown pressure reaches 144.3 kN/m² '
            '(γ_kd = 0.211, λ_b = 32.1), and crown stress drops from 0.587 to 0.511 MPa.'
        ),
        (
            'Experiment 2 (Modulus Scaling): Keep t = 90.0 mm and lower Concrete Elastic Modulus (E_c) from 30.0 GPa to '
            '15.0 GPa. Both Zoelly pressure (141.4 kN/m²) and knockdown pressure (26.7 kN/m²) halve while γ_kd stays 0.189, '
            'cutting λ_b from 16.1 to 8.0.'
        ),
        (
            'Experiment 3 (Thin-Cap Reserve Crossing): Slide thickness down to 40.0 mm and modulus to 15.0 GPa (R/t = 795.5). '
            'Zoelly pressure drops to 27.9 kN/m², γ_kd falls to 0.159, knockdown pressure reaches 4.4 kN/m², and λ_b = 2.1 '
            'crosses below the assumed 3.0 model threshold.'
        ),
    ],
    'act4_title': 'Act IV — From Hanging Cloth to Gridshell Formwork & Imperfection Research',
    'act4_human_ai': (
        'Tang (2015, DOI 10.1260/0266-3511.30.1.1) examines construction factors behind the decline of thin concrete shells, '
        'including bespoke falsework labor. Open-source geometry packages such as COMPAS (https://github.com/compas-dev/compas, '
        'named as background context; not run for this folio) and experimental studies on curved gridshells acting as '
        'formwork for thin concrete shells (Tang & Pedreschi 2020, DOI 10.1061/(ASCE)AE.1943-5568.0000430) explore how '
        'form-finding and construction tooling connect.'
    ),
    'act4_deepening': (
        'Connecting shape-finding and nonlinear concrete ultimate-load analysis (Ramm & Mehlhorn 1991, DOI '
        '10.1016/0141-0296(91)90050-M) with spherical defect studies (Gerasimidis et al. 2018, DOI 10.1115/1.4040455; '
        'Abbasi et al. 2023, DOI 10.1115/1.4056801) highlights what this simple closed-form cap model leaves open: concrete '
        'creep, tensile cracking, free-edge stiffening, support settlement, asymmetric wind and snow, and measured '
        'imperfection maps on real formwork. Engineering any physical shell requires nonlinear analysis, material testing, '
        'and governing building codes well beyond this explanatory page.'
    ),
    'cf_bridge': '',
    'sources': [
        'Ramm, E., & Mehlhorn, G. (1991). On shape finding methods and ultimate load analyses of reinforced concrete shells. Engineering Structures, 13(2), 178–198. DOI: 10.1016/0141-0296(91)90050-M.',
        'Hutchinson, J. W. (1967). Imperfection Sensitivity of Externally Pressurized Spherical Shells. Journal of Applied Mechanics, 34(1), 49–55. DOI: 10.1115/1.3607667.',
        'Gerasimidis, S., Virot, E., Hutchinson, J. W., & Rubinstein, S. M. (2018). On Establishing Buckling Knockdowns for Imperfection-Sensitive Shell Structures. Journal of Applied Mechanics, 85(9), 091010. DOI: 10.1115/1.4040455.',
        'Abbasi, A., Derveni, F., & Reis, P. M. (2023). Comparing the Buckling Strength of Spherical Shells With Dimpled Versus Bumpy Defects. Journal of Applied Mechanics, 90(6), 061008. DOI: 10.1115/1.4056801.',
        'Tang, G. (2015). An Overview of Historical and Contemporary Concrete Shells, Their Construction and Factors in Their General Disappearance. International Journal of Space Structures, 30(1), 1–12. DOI: 10.1260/0266-3511.30.1.1.',
        'Tang, G., & Pedreschi, R. (2020). Gridshell as Formwork: Proof of Concept for a New Technique for Constructing Thin Concrete Shells Supported by Gridshell as Formwork. Journal of Architectural Engineering, 26(4), 04020036. DOI: 10.1061/(ASCE)AE.1943-5568.0000430.',
        'Isler, H. (1961). New Shapes for Shells (presented at 1st IASS Congress, Madrid, Sept 1959). Bulletin of the International Association for Shell Structures, 8 (cited via Chilton & Chuang 2017).',
        'Chilton, J., & Chuang, C.-C. (2017). Rooted in Nature: Aesthetics, Geometry and Structure in the Shells of Heinz Isler. Nexus Network Journal, 19(3), 763–785. DOI: 10.1007/s00004-017-0357-5.',
        'Zoelly, R. (1915). Ueber ein Knickungsproblem an der Kugelschale. Doctoral Thesis, ETH Zürich (classical spherical buckling reference).',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Inverted-hanging cloth form-finding and spherical-cap buckling pressures on a square-root scale">\n'
        '            <line x1="35" y1="186" x2="645" y2="186" stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" fill="currentColor">Inverted-Hanging Funicular Cap (L = 31.6 m, f = 4.2 m)</text>\n'
        '            <path data-custom-curve="1" d="M 54 152 Q 198 228 342 152" fill="none" stroke="var(--tp-stone)" stroke-width="2" stroke-dasharray="5,4"/>\n'
        '            <path id="tp-a13-shell-curve" data-custom-curve="1" d="M 54 152 Q 198 62 342 152" fill="none" stroke="var(--tp-prussian)" stroke-width="4.50"/>\n'
        '            <path data-custom-curve="1" d="M 164 98 Q 198 112 232 98" fill="none" stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="3,2"/>\n'
        '            <circle cx="54" cy="152" r="4" fill="var(--tp-prussian)"/>\n'
        '            <circle cx="342" cy="152" r="4" fill="var(--tp-prussian)"/>\n'
        '            <text x="58" y="176" font-size="9" fill="currentColor">Dashed below: hanging tension · Solid above: inverted compression</text>\n'
        '            <line x1="376" y1="24" x2="376" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="394" y="24" font-size="10.5" font-weight="600" fill="currentColor">Zoelly vs. Knockdown Pressure</text>\n'
        '            <text x="394" y="37" font-size="8" fill="currentColor">Square-root bar scale √(p / 1,050 kPa)</text>\n'
        '            <rect id="tp-a13-pcl-bar" x="408" y="107.79" width="54" height="60.21" rx="3" fill="var(--tp-prussian)" fill-opacity="0.22" stroke="var(--tp-prussian)" stroke-width="1.5"/>\n'
        '            <rect id="tp-a13-act-bar" x="492" y="141.84" width="54" height="26.16" rx="3" fill="var(--tp-verdigris)" fill-opacity="0.35" stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '            <rect id="tp-a13-q-bar" x="576" y="161.48" width="54" height="6.52" rx="2" fill="var(--tp-minium)" fill-opacity="0.45" stroke="var(--tp-minium)" stroke-width="1.5"/>\n'
        '            <text id="tp-a13-pcl-lbl" x="435" y="101.79" text-anchor="middle" font-size="9" fill="var(--tp-prussian)">282.9 kPa</text>\n'
        '            <text id="tp-a13-pact-lbl" x="519" y="135.84" text-anchor="middle" font-size="9" fill="var(--tp-verdigris)">53.4 kPa</text>\n'
        '            <text id="tp-a13-q-lbl" x="603" y="155.48" text-anchor="middle" font-size="9" fill="var(--tp-minium)">3.32 kPa</text>\n'
        '            <text x="435" y="180" text-anchor="middle" font-size="8.5" fill="currentColor">Zoelly</text>\n'
        '            <text x="519" y="180" text-anchor="middle" font-size="8.5" fill="currentColor">γ_kd Model</text>\n'
        '            <text x="603" y="180" text-anchor="middle" font-size="8.5" fill="currentColor">Load q</text>\n'
        '            <text x="44" y="206" font-size="10" fill="var(--tp-verdigris)">Explanatory Spherical-Cap Model · Not a Design Method</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'Dark cloth hanging in a steel frame beside a smooth white inverted shell model on a polished black stone bench.',
    'caption': (
        'Conceptual Vision Plate A.13-V (Imagining What It Would Look Like) · AI-generated illustration of a hanging dark '
        'membrane in a steel frame beside a white shell cast: a loose, futuristic picture of inverted-hanging form-finding. '
        'It is not a structural shell test or a design method.'
    ),
}

DISPATCH = {
    'kicker': 'SHELL STABILITY DISPATCH · ZOELLY 1915, HUTCHINSON 1967 & ABBASI ET AL. 2023',
    'headline': 'Inward Dimples, Imperfection Knockdowns, and Elastic Buckling in Thin Spherical Caps',
    'body': (
        'Referencing Ramm and Mehlhorn (1991, DOI 10.1016/0141-0296(91)90050-M), Hutchinson (1967, DOI 10.1115/1.3607667), '
        'and Abbasi, Derveni, and Reis (2023, DOI 10.1115/1.4056801), this folio evaluates an idealized 90.0 mm spherical cap '
        '(R = 31.82 m) where crown stress is 0.587 MPa and an assumed knockdown curve gives λ_b = 16.1. Explanatory model '
        'values only, not a design method.'
    ),
}

META_3D = (
    'Isler Spherical-Cap Membrane Stress & Imperfection Knockdown Surface',
    'X: Crown Thickness t · Z: Concrete Modulus E_c · Y: Zoelly vs. Knockdown Buckling Pressure',
)

ES_TRANSLATION = {
    'title_es': (
        'Domos Funiculares de Cáscara Delgada de Heinz Isler: Telas Colgantes, Pandeo de Zoelly y Factores de Reducción'
    ),
    'subtitle_es': (
        'Continuando las líneas de empuje de A.01 y los poliedros recíprocos de A.11: un modelo explicativo sobre las telas '
        'colgantes de Heinz Isler y un casquete esférico idealizado (claro de 31.6 m, flecha asumida de 4.2 m, espesor de '
        '90.0 mm) que compara el pandeo clásico de Zoelly frente a una curva ilustrativa de reducción por imperfecciones; '
        'no es un método de diseño estructural.'
    ),
    'act1_title_es': 'Acto I — La forma de un techo hallada con tela colgante',
    'why_es': (
        'Un cascarón curvo puede ser mucho más delgado que una losa plana: el casquete modelo de 90.0 mm '
        'de esta página tiene una quinta parte del espesor de una losa plana ilustrativa de 450 mm, sin '
        'contar vigas de borde, apoyos ni cimentación. El costo es que una pequeña abolladura hacia '
        'adentro puede hacer que un cascarón delgado se pandee con esfuerzos muy por debajo del '
        'aplastamiento.'
    ),
    'bridge_es': (
        'Continúa A.01 y A.11: modelo explicativo de estabilidad en casquete esférico idealizado, no un método de diseño.'
    ),
    'plain_es': (
        'En palabras sencillas, sostén una sábana húmeda por cuatro esquinas y mira cómo la gravedad tensa cada hilo. '
        'Endurece esa curva colgante y voltéala boca arriba para que forme un arco. '
        'Cada trayectoria que jalaba en tracción pasa a empujar hacia los apoyos en compresión limpia, casi sin flexión. '
        'Esa inversión inspiró las cubiertas delgadas de concreto de Heinz Isler. '
        'Hacer tan esbelto un techo de treinta metros introduce un segundo límite físico. '
        'Un domo delgado de concreto rara vez se aplasta bajo su propio peso. '
        'Como una lata de aluminio presionada desde arriba, una pequeña abolladura puede hacer que un techo esbelto se pandee de golpe. '
        'Por eso el análisis compara el cascarón liso ideal frente a una capacidad reducida por pequeñas imperfecciones. '
        'Este folio es una explicación en un modelo idealizado; ninguno de sus números debe usarse en una estructura real.'
    ),
    'deep_es': (
        'Usa los dos deslizadores de abajo para probar este modelo idealizado de casquete esférico. El primero ajusta el '
        'Espesor de la Corona del Cascarón entre 40.0 mm y 140.0 mm: engrosar la lámina sube el peso propio de forma '
        'lineal, mientras la presión clásica de Zoelly sube con el cuadrado del espesor. El segundo ajusta el Módulo Elástico '
        'del Concreto entre 15.0 GPa y 45.0 GPa, escalando linealmente la presión elástica de pandeo sin cambiar el esfuerzo '
        'de membrana. Las cuatro lecturas salen del modelo cerrado y no son mediciones; este folio es una explicación, no un '
        'método de diseño, y ninguno de sus números puede usarse en una estructura real.'
    ),
    'act1_dropcap_es': (
        'En septiembre de 1959, el ingeniero suizo Heinz Isler presentó en un congreso de cascarones en '
        'Madrid una ponencia titulada New Shapes for Shells. Colgaba tela húmeda de sus esquinas hasta '
        'que la gravedad tensaba cada hilo, la endurecía con yeso o con la helada del invierno y la '
        'volteaba para obtener la forma de un techo. Un techo así puede hacerse muy delgado, y de ahí la '
        'pregunta: ¿qué hace ceder a un domo delgado de concreto? Al voltear la tela, las líneas que '
        'colgaban en tracción pura pasan a empujar hacia arriba en compresión. Sin embargo, un techo '
        'curvo y delgado de concreto rara vez falla por aplastamiento. Pequeñas abolladuras hacia adentro '
        'pueden disparar un pandeo elástico repentino mucho antes de que el concreto llegue a su límite '
        'de compresión. En Madrid, Isler puso la tela colgante junto a otras dos maneras físicas de '
        'encontrar una forma: las membranas infladas y las colinas de tierra moldeada. Este folio reúne '
        'ese linaje de telas colgantes con un modelo idealizado de pandeo en un casquete esférico. Es una '
        'explicación, no un método de diseño, y ninguno de sus números puede usarse en una estructura '
        'real.'
    ),
    'act1_body_es': (
        'En 1968 se construyeron en Suiza las marquesinas de autopista de Deitingen Süd, de Isler: alas '
        'triangulares de concreto sobre tres apoyos, con un claro de 31.6 m y un borde libre de 90 mm de '
        'espesor (Chilton y Chuang 2017, DOI 10.1007/s00004-017-0357-5). Esta página toma solo ese claro y ese espesor. Los lleva a una forma más simple, un '
        'casquete cortado de una esfera, y pregunta cuánta presión aguantaría un casquete tan delgado '
        'antes de pandearse. Las alas reales tienen bordes libres con esfuerzos que la fórmula de un '
        'casquete esférico uniforme no modela.'
        '\n\n'
        'Gabriel Tang (2015, DOI 10.1260/0266-3511.30.1.1) revisa cascarones históricos y contemporáneos '
        'de concreto, su construcción y las causas de su declive comercial. John Chilton y Chu-Chun '
        'Chuang (2017, DOI 10.1007/s00004-017-0357-5) describen la ponencia de '
        'Heinz Isler de 1959 en Madrid (publicada en 1961) y las dos marquesinas de Deitingen Süd de 1968 en Suiza '
        '(claro de 31.6 m, borde libre de 90 mm). Ekkehard Ramm y Gerhard Mehlhorn (1991, DOI '
        '10.1016/0141-0296(91)90050-M) estudian búsqueda de forma y análisis de carga última en '
        'cascarones de concreto reforzado, mientras Gabriel Tang y Remo Pedreschi (2020, DOI '
        '10.1061/(ASCE)AE.1943-5568.0000430) exploran retículas de madera como cimbra para cascarones '
        'delgados. Como en esta revisión solo se leyeron registros bibliográficos y resúmenes, además de '
        'extractos de Chilton y Chuang 2017 (con Zoelly '
        '1915 e Isler 1961 citados vía literatura secundaria), estos trabajos se citan únicamente por su '
        'tema; las ecuaciones combinadas, constantes asumidas y cifras son propias del folio y las '
        'recalcula su verificador.'
    ),
    'act1_stakes_es': (
        'Las losas planas de concreto resisten cargas verticales por flexión, poniendo la mitad del peralte en tracción. '
        'Duplicar el claro de una viga plana multiplica por cuatro el momento bajo carga uniforme, por lo que gran parte del '
        'peralte carga su propio peso. Un cascarón funicular trabaja principalmente en compresión de membrana, ilustrando una '
        'reducción de espesor del 80.0% entre un casquete modelo de 90.0 mm y un espesor plano ilustrativo de 450 mm (una '
        'quinta parte del espesor, sin contar vigas de borde ni apoyos). Estudiar por qué un cascarón delgado se pandea mucho '
        'antes de aplastarse aclara su eficiencia y su fragilidad como explicación educativa, sin dimensionar obras reales.'
    ),
    'pullquote_es': (
        '"Una tela colgante traza rutas de compresión por gravedad, pero un domo delgado depende de si una pequeña abolladura '
        'hacia adentro dispara el pandeo elástico antes del aplastamiento."'
    ),
    'act2_analogy_es': (
        'Presiona hacia abajo una lata vacía de aluminio y su pared delgada resiste en compresión, hasta que una hendidura '
        'hacia adentro la hace colapsar de golpe. Dónde se detiene esta imagen: una lata es un cilindro metálico cargado en '
        'su eje, mientras que un cascarón de concreto sufre fluencia lenta, fisuración, nieve asimétrica y movimientos en sus '
        'apoyos.'
    ),
    'act2_plain_primer_es': (
        'Usa los dos deslizadores de abajo para probar este modelo idealizado de casquete esférico. El primero ajusta el '
        'Espesor de la Corona del Cascarón entre 40.0 mm y 140.0 mm: engrosar la lámina sube el peso propio de forma '
        'lineal, mientras la presión clásica de Zoelly sube con el cuadrado del espesor. El segundo ajusta el Módulo Elástico '
        'del Concreto entre 15.0 GPa y 45.0 GPa, escalando linealmente la presión elástica de pandeo sin cambiar el esfuerzo '
        'de membrana. Las cuatro lecturas salen del modelo cerrado y no son mediciones; este folio es una explicación, no un '
        'método de diseño, y ninguno de sus números puede usarse en una estructura real.'
    ),
    'act2_intuition_es': (
        'Toma un casquete esférico idealizado de claro L = 31.6 m y flecha asumida f = 4.2 m (distinto de las alas de borde '
        'libre en tres apoyos de Deitingen Süd). La geometría de cuerda da radio R = (L^2 + 4 f^2)/(8 f) = 3,341 / 105 ≈ '
        '31.82 m y semiángulo φ_0 = 29.8° (sec φ_0 = 1.152). Con densidad asumida ρ = 2,400 kg/m³, gravedad estándar '
        'g = 9.80665 m/s² y t = 90.0 mm, el peso propio proyectado en planta es q_sw = ρ g t = 2.118 kN/m² (omitiendo el '
        '15.2% de mayor pendiente en el borde); al sumar 1.20 kN/m² asumidos se obtiene q = 3.318 kN/m² y esfuerzo de '
        'Laplace–Young en corona σ_mem = q R / (2 t) = 0.587 MPa, muy por debajo de 35 MPa asumidos como referencia.'
    ),
    'act2_deepening_es': (
        'Para estimar el pandeo elástico, este folio combina esa carga proyectada con la fórmula lineal de R. Zoelly (1915) '
        'para una esfera uniforme completa bajo presión radial: p_cr^cl = (2 E_c / √(3(1 − ν^2))) (t/R)^2 = 282.9 kN/m² con '
        'E_c = 30.0 GPa y ν = 0.20 asumido (evaluada con R = 31.819 m sin truncar). Como los cascarones imperfectos se pandean '
        'por debajo del valor de Zoelly, tema estudiado en esferas por Hutchinson (1967, DOI 10.1115/1.3607667), Gerasimidis '
        'et al. (2018, DOI 10.1115/1.4040455) y Abbasi, Derveni y Reis (2023, DOI 10.1115/1.4056801), el modelo multiplica '
        'p_cr^cl por una curva ilustrativa asumida γ_kd = 0.14 + 0.32 exp(−0.1 √(R/t)) (constantes asumidas 0.14, 0.32 y 0.1; '
        'no es fórmula normativa). Con t = 90.0 mm (R/t = 353.5) resultan γ_kd = 0.189, p_cr^act = 53.4 kN/m² y λ_b = 16.1. '
        'Hipótesis (modelo Tier T2): el salto elástico bajo abolladuras internas gobierna la reserva del modelo; queda '
        'refutada en una obra real si la fluencia, la fisuración (Ramm y Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M), '
        'la nieve asimétrica o abolladuras mayores bajan el colapso bajo el umbral ilustrativo asumido λ_b = 3.0.'
    ),
    'act4_human_ai_es': (
        'Tang (2015, DOI 10.1260/0266-3511.30.1.1) analiza los factores constructivos detrás del menor uso comercial de '
        'cascarones delgados de concreto, incluida la mano de obra en cimbras curvas. Paquetes geométricos abiertos como '
        'COMPAS (https://github.com/compas-dev/compas, citado como contexto que tú puedes inspeccionar; no se ejecutó aquí) '
        'y estudios de prueba de concepto sobre retículas curvas usadas como cimbra (Tang y Pedreschi 2020, DOI '
        '10.1061/(ASCE)AE.1943-5568.0000430) exploran cómo vincular geometría y construcción.'
    ),
    'act4_deepening_es': (
        'Cruzar búsqueda de forma y análisis no lineal de carga última en concreto (Ramm y Mehlhorn 1991, DOI '
        '10.1016/0141-0296(91)90050-M) con estudios de defectos esféricos (Gerasimidis et al. 2018, DOI 10.1115/1.4040455; '
        'Abbasi et al. 2023, DOI 10.1115/1.4056801) muestra todo lo que este modelo cerrado deja fuera: fluencia lenta, '
        'fisuración por tracción, bordes libres, asentamientos, viento, nieve asimétrica e imperfecciones medidas en obra. '
        'Cualquier cubierta real exige análisis no lineal, ensayos de materiales y reglamentos estructurales vigentes.'
    ),
    'disc_body_es': (
        'Tomando como contexto a Ramm y Mehlhorn (1991, DOI 10.1016/0141-0296(91)90050-M), Hutchinson (1967, DOI '
        '10.1115/1.3607667) y Abbasi, Derveni y Reis (2023, DOI 10.1115/1.4056801), este folio evalúa un casquete esférico '
        'idealizado de 90.0 mm (R = 31.82 m) con compresión de 0.587 MPa y λ_b = 16.1 bajo una curva ilustrativa asumida. '
        'Valores explicativos de modelo, no un método de diseño.'
    ),
    'steps_es': [
        'Etapa 1 (Telas colgantes e inversión física): En su conferencia de Madrid de 1959 ante la International Association for Shell Structures (publicada en 1961; descrita en Chilton y Chuang 2017, DOI 10.1007/s00004-017-0357-5), el ingeniero suizo Heinz Isler agrupó la búsqueda física de formas en colinas moldeadas, membranas infladas y telas colgantes endurecidas e invertidas.',
        'Etapa 2 (Geometría de casquete esférico idealizado y esfuerzo proyectado): Como explicación analítica —distinta de las alas de tres apoyos de Deitingen Süd— el modelo asume claro L = 31.6 m y flecha f = 4.2 m (R = 31.82 m, φ_0 = 29.8°). Con t = 90.0 mm, ρ = 2,400 kg/m³ asumida, g = 9.80665 m/s² y 1.20 kN/m² asumidos, la carga proyectada q = 3.318 kN/m² (omitiendo sec φ_0 = 1.152) da σ_mem = 0.587 MPa.',
        'Etapa 3 (Pandeo elástico clásico de Zoelly y mezcla de modelos): Como σ_mem = 0.587 MPa es menor al 2% de 35 MPa asumidos como referencia, el aplastamiento no gobierna el modelo. Combinar esa carga proyectada con la fórmula de esfera completa de R. Zoelly (1915) con E_c = 30.0 GPa y ν = 0.20 asumido da p_cr^cl = 282.9 kN/m², omitiendo fluencia y fisuración (Ramm y Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M).',
        'Etapa 4 (Curva ilustrativa de reducción e hipótesis Tier T2): Hutchinson (1967, DOI 10.1115/1.3607667), Gerasimidis et al. (2018, DOI 10.1115/1.4040455) y Abbasi, Derveni y Reis (2023, DOI 10.1115/1.4056801) analizan la sensibilidad esférica a abolladuras internas. Evaluar la curva asumida γ_kd = 0.14 + 0.32 exp(−0.1 √(R/t)) en R/t = 353.5 da γ_kd = 0.189, p_cr^act = 53.4 kN/m² y λ_b = 16.1 frente al piso ilustrativo λ_b = 3.0. Ningún número de este folio puede usarse en una estructura real.',
    ],
    'rules_es': [
        'Esta es una explicación sobre pandeo en cáscaras delgadas, no un método de diseño; ninguno de sus números puede usarse en una estructura real.',
        'Calcula el radio del casquete esférico R = (L^2 + 4 * f^2) / (8 * f) y el esfuerzo proyectado en corona sigma_mem = (q * R) / (2 * t) con g = 9.80665 m/s^2, registrando el factor sec(phi_0) omitido.',
        'Combina el esfuerzo proyectado con la presión clásica de esfera completa de Zoelly (1915) p_cr^cl = (2 * E / sqrt(3 * (1 - nu^2))) * (t / R)^2 y verifica el escalamiento cuadrático (t/R)^2 al duplicar el espesor.',
        'Evalúa la curva ilustrativa asumida gamma_kd(R/t) = 0.14 + 0.32 * exp(-0.1 * sqrt(R / t)) (no normativa) y comprueba que el control negativo de 15 mm cae por debajo del umbral asumido lambda_b = 3.0.',
    ],
    'walkthrough_es': [
        'Experimento 1 (Escalamiento cuadrático del espesor): Arrastra el Espesor de la Corona del Cascarón (t) de 90.0 mm a 140.0 mm con E_c = 30.0 GPa. La presión clásica de Zoelly sube de 282.9 a 684.4 kN/m², la presión reducida llega a 144.3 kN/m² (γ_kd = 0.211, λ_b = 32.1) y el esfuerzo baja de 0.587 a 0.511 MPa.',
        'Experimento 2 (Escalamiento con el módulo elástico): Mantén t = 90.0 mm y baja el Módulo Elástico del Concreto (E_c) de 30.0 GPa a 15.0 GPa. Tanto la presión de Zoelly (141.4 kN/m²) como la reducida (26.7 kN/m²) caen a la mitad con γ_kd = 0.189 fijo, bajando λ_b de 16.1 a 8.0.',
        'Experimento 3 (Cruce del piso ilustrativo en lámina muy delgada): Desliza el espesor a 40.0 mm y el módulo a 15.0 GPa (R/t = 795.5). La presión de Zoelly baja a 27.9 kN/m², γ_kd cae a 0.159, la presión reducida llega a 4.4 kN/m² y λ_b = 2.1 queda bajo el umbral asumido de 3.0.',
    ],
    'distill_diagram_es': {
        'analogy_title': 'La abolladura en la lata de aluminio',
        'analogy_sub': 'La curvatura mantiene baja la compresión de membrana y deja el salto elástico por abolladuras como límite del modelo',
        'force_a_title': 'Espesor de la corona del cascarón (t)',
        'force_a_sub': 'Rige el escalamiento cuadrático de Zoelly (t/R)^2 y la esbeltez R/t',
        'force_b_title': 'Módulo elástico del concreto (E_c)',
        'force_b_sub': 'Escala linealmente las presiones elásticas clásica y reducida',
        'threshold_title': 'Razón de reserva de pandeo del modelo (λ_b)',
        'threshold_pass': 'Razón del modelo λ_b >= 3.0 en casquete idealizado (umbral asumido, no revisión normativa)',
        'threshold_fail': 'Por debajo del piso asumido λ_b < 3.0 (régimen de salto elástico en casquete delgado)',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.13-A · DEITINGEN SÜD (1968) FRENTE AL CASQUETE ESFÉRICO IDEALIZADO',
        'body': 'Las marquesinas de Deitingen Süd de Heinz Isler en Suiza (1968) salvan 31.6 m con alas triangulares sobre tres apoyos (Chilton y Chuang 2017, DOI 10.1007/s00004-017-0357-5). Este folio toma solo la escala de 31.6 m y el espesor de referencia de 90.0 mm para un casquete esférico cerrado; las alas de borde libre desarrollan esfuerzos de borde que esta fórmula no modela.',
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.13-B · ABOLLADURAS INTERNAS FRENTE A PROTUBERANCIAS (ABBASI ET AL. 2023)',
        'body': 'Los cascarones doblemente curvos en compresión pierden capacidad bruscamente cuando un defecto geométrico inicia una abolladura hacia adentro. Hutchinson (1967, DOI 10.1115/1.3607667) estudió la sensibilidad a imperfecciones en esferas, Gerasimidis et al. (2018, DOI 10.1115/1.4040455) analizaron factores de reducción y Abbasi, Derveni y Reis (2023, DOI 10.1115/1.4056801) compararon defectos hundidos frente a salientes.',
    },
}
