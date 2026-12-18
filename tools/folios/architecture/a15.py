#!/usr/bin/env python3
"""Folio A.15 (ARCHITECTURE): Cable-Net Form Finding with the Force Density Method."""
from __future__ import annotations

SLUG = 'a15'

PILLAR = 'architecture'

FOLIO = {
    'folio_id': 'A.15',
    'slug': 'a15',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.01', 'A.12', 'A.13'],
    'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Thrust Surfaces, A.12 Tensegrity Domes & A.13 Isler Shells',
    'title': 'Cable Nets and the Force Density Method: Turning a Hanging Shape into a Linear System',
    'subtitle': (
        'Continuing Folios A.01 and A.13: how fixing the ratio of force to length in every cable '
        'turns a tension net\'s hanging shape into one linear system, worked on a 30 m square model net '
        '(10 × 10 bays at 10 kN/m force density and 0.30 kN/m² roof load) whose center sags 1.974 m with every bar in tension.'
    ),
    'date_published': '2026-11-28',
    'date_redated': '2026-11-28',
    'current_edition': 'REV 1.0',
    'status_badge': 'FORCE DENSITY NET · REV 1.0',
    'primary_kernel': 'skills/architecture/a15/verify_a15_force_density_net.py',
    'governing_law': 'q_j = s_j / l_j · D x = p − D_f x_f · D = Cᵀ Q C · s_j = q_j l_j · ∇²z = −w / q (z = sag measured downward, continuous limit)',
    'governing_law_latex': r"q_j = \frac{s_j}{l_j}, \quad D x = p - D_f x_f, \quad D = C^{\mathsf{T}} Q C, \\ s_j = q_j l_j, \quad \nabla^2 z = -\frac{w}{q}",
    'colophon': {
        'identifier': 'A.15 · Cable Nets & the Force Density Method · REV 1.0',
        'kernels': 'Branch–Node Matrix C · Force Density Matrix D = CᵀQC · Discrete Poisson Sag · Fourier Membrane Limit',
        'benchmarks': (
            'Model values (not measurements): L = 30.0 m · 10 × 10 bays (a = 3.0 m) · q = 10 kN/m · w = 0.30 kN/m² · '
            'center sag 1.974 m (1/15.2 of span) · largest bar force 30.99 kN · continuous membrane sag 1.989 m · ratio 0.992'
        ),
        'bridge': 'Continues A.01/A.12/A.13 · A linear shape-finding model, not a design method',
    },
    'sliders': [
        {
            'label': 'Force Density in Every Bar (q)',
            'min': 5.0,
            'max': 30.0,
            'step': 1.0,
            'value': 10.0,
            'unit': ' kN/m',
        },
        {
            'label': 'Uniform Roof Load (w)',
            'min': 0.10,
            'max': 0.60,
            'step': 0.05,
            'value': 0.30,
            'unit': ' kN/m²',
        },
    ],
    'steps': [
        (
            'Stage 1 (Shape Finding vs. Analysis): Cables carry only tension, so a net has no shape until its forces '
            'are chosen. Linkwitz and Schek (1971, DOI 10.1007/BF00532146) examined prestressed cable-net calculation; '
            'Schek (1974, DOI 10.1016/0045-7825(74)90045-0) published The force density method for form finding and computation '
            'of general networks; Veenendaal and Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) compared network form-finding methods.'
        ),
        (
            'Stage 2 (The Force Density Ratio): Write each bar force s_j as q_j times its length l_j. '
            'Node equilibrium Σ s_j (x_k − x_i) / l_j + p_i = 0 becomes Σ q_j (x_k − x_i) + p_i = 0, where '
            'the unknown lengths have canceled. With every q_j fixed, free-node coordinates solve the linear system '
            'D x = p − D_f x_f, with D = Cᵀ Q C built from the branch–node matrix C.'
        ),
        (
            'Stage 3 (A Worked Net): A 30.0 m square net of 10 × 10 bays (a = 3.0 m) with 40 fixed edge nodes, '
            'q = 10 kN/m across 220 bars and w = 0.30 kN/m² (2.7 kN on each of 81 free nodes) solves to a center sag '
            'of 1.974 m (1/15.2 of span). Plan drift is zero, every bar stays in tension (30.00 kN to 30.99 kN), '
            'and the verifier\'s equilibrium residual vanishes to machine precision.'
        ),
        (
            'Stage 4 (Membrane Limit & Model Bounds): Under uniform q, the discrete Poisson sag approaches '
            '∇²z = −w / q with center sag z_c = 0.07367 w L² / q = 1.989 m. The 10-bay net reaches 0.992 of z_c, '
            'and halving spacing cuts the gap about fourfold (0.99222, 0.99804, 0.99951 at 10, 20 and 40 bays). '
            'The model omits cable stretch, wind, snow drift, ponding, connections, masts and edge cables.'
        ),
    ],
    'readouts': [
        {
            'label': 'Center Sag (z_max)',
            'value': '1.974 m (Sag / Span 1/15.2)',
        },
        {
            'label': 'Largest Bar Force (s_max)',
            'value': '30.99 kN (Edge Bar · All Bars in Tension)',
        },
        {
            'label': 'Continuous Membrane Sag (z_c)',
            'value': '1.989 m (z_c = 0.07367 w L² / q)',
        },
        {
            'label': 'Net / Membrane Ratio (Fixed Text)',
            'value': '0.992 (10 × 10 Bays · Same for Every q and w)',
        },
    ],
    'spec_plate': {
        'division': 'MODEL PLATE · LINEAR FORCE DENSITY SHAPE FINDING',
        'title': 'Square Cable Net, 10 × 10 Bays, Edge Nodes Fixed (Model Net)',
        'body': (
            'Explanatory force-density solve on an idealized 30.0 m square net: uniform q = 10 kN/m in every bar, '
            'vertical load w = 0.30 kN/m² lumped at free nodes, edge nodes fixed at height zero. '
            'It is not a design method, and none of its numbers may be used on a real structure.'
        ),
        'meta': (
            'References: Linkwitz & Schek 1971 (DOI 10.1007/BF00532146) · Schek 1974 (DOI 10.1016/0045-7825(74)90045-0) · '
            'Veenendaal & Block 2012 (DOI 10.1016/j.ijsolstr.2012.08.008) · Model values, not measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.15-A · WHERE THE METHOD IS PUBLISHED',
        'body': (
            'Linkwitz and Schek published remarks on calculating prestressed cable-net structures in Ingenieur-Archiv in 1971 '
            '(DOI 10.1007/BF00532146), and Schek published The force density method for form finding and computation of general networks '
            'in Computer Methods in Applied Mechanics and Engineering in 1974 (DOI 10.1016/0045-7825(74)90045-0). '
            'Both are cited for their subject only; the derivation here is the folio\'s own.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.15-B · FLATTER MEANS TIGHTER',
        'body': (
            'Doubling q halves the model sag (1.974 m to 0.987 m) because sag scales linearly with w / q. '
            'Bar forces nearly double instead (30.99 kN to 60.50 kN), since each force equals q times a bar length '
            'that barely shortens. A flatter net pulls much harder on its supports.'
        ),
    },
    'skill': {
        'filename': 'force-density-cable-net-SKILL.md',
        'name': 'force-density-cable-net',
        'description': (
            'AI-agnostic skill for the force density method, fixing force-to-length ratios in a tension-only cable net so its '
            'equilibrium shape solves as a linear system, with a worked square net and its continuous membrane limit. An '
            'explanation, not a design method.'
        ),
        'rules': [
            'This is an explanation of a shape-finding method, not a design method; none of its numbers may be used on a real structure.',
            'Set a force density q_j = s_j / l_j for every bar; node equilibrium Σ q_j (x_k − x_i) + p_i = 0 is then linear in the coordinates.',
            'Assemble D = Cᵀ Q C from the branch–node matrix C and solve D x = p − D_f x_f separately for x, y and z; recover bar forces as s_j = q_j l_j.',
            'Check equilibrium residuals at every free node, check that all q_j > 0 gives an all-tension net, and compare a uniform-q net with the continuous limit ∇²z = −w / q.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-28',
            'summary': (
                'REV 1.0 (Published 2026-11-28): Volume VII Architecture folio continuing A.01, A.12 and A.13 with the force '
                'density method for cable nets, a worked 10 × 10 bay square net, and its continuous membrane limit.'
            ),
            'opus': (
                'Independent verification: the three cited DOIs were matched to their titles, authors and years through the '
                'Scite index on 2026-11-28 (no retraction notices; full text not available to this run, so each is cited for its '
                'subject only), and every number on the page is recomputed offline by '
                'skills/architecture/a15/verify_a15_force_density_net.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    # Counted from #tp-folio-mount <p> paragraphs on the built page (2026-12-18): ~5,275 words across 69 <p> paragraphs; 23 minutes at ~230 wpm.
    'reading_time': '23 MIN READ',
    'word_count': '5,300 WORDS',
    'scite': {
        'doi': '10.1016/0045-7825(74)90045-0',
        'fetched_on': '2026-11-28',
        'citing_publications': 949,
        'supporting': 0,
        'mentioning': 410,
        'contrasting': 0,
        'retracted': False,
        'summary': (
            'Scite index entry for Schek, The force density method for form finding and computation of general networks '
            '(Computer Methods in Applied Mechanics and Engineering 3, 115–134, 1974, DOI 10.1016/0045-7825(74)90045-0), checked '
            '2026-11-28: 949 citing publications; 410 citation statements classified as mentioning, 0 supporting, 0 contrasting; '
            'no retraction notice. Counts describe that paper, not this folio\'s model.'
        ),
    },
}

LONGFORM_DATA = {
    'reading_time': '23 MIN READ',
    'word_count': '5,300 WORDS',
    'parent_folios': ['A.01', 'A.12', 'A.13'],
    'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Thrust Surfaces, A.12 Tensegrity Domes & A.13 Isler Shells',
    'scite': FOLIO['scite'],
    'why_it_matters': (
        'Cable roofs and courtyard canopies carry only pull, so an engineer could not draw their shape first and check forces later. '
        'Under stated assumptions, fixing each cable\'s pull per meter turns that coupled puzzle into one direct linear solve.'
    ),
    'act1_title': 'Act I — A Net Has No Shape Until You Choose Its Forces',
    'act1_dropcap': (
        'Hang a fishing net by its edges and gravity pulls it into a soft bowl; pull those edges harder and the bowl flattens. '
        'A tension net has no fixed shape of its own. '
        'Its geometry is whatever puts every knot in balance under the pulls you assign, making cable-net form finding '
        'a different puzzle from checking an ordinary beam. '
        'Before anyone can ask whether a net is strong enough, someone must calculate where its knots hang in space. '
        'Changing one cable\'s pull shifts every knot and alters every bar length at once. '
        'Linkwitz and Schek wrote on calculating prestressed cable-net structures in Ingenieur-Archiv in 1971, '
        'and Schek titled his 1974 paper around the force density method for general networks. '
        'This folio works that linear method out from first principles on a small square model net. '
        'It is an explanation of a method, not a design method, and none of its numbers may be used on a real structure.'
    ),
    'act1_plain_bridge': (
        'Picture a square tennis-racket frame strung with a loose grid of rubber bands, with one glass marble resting on '
        'every crossing. Each crossing sinks until the upward pulls of its four bands balance the marble\'s weight. '
        'Finding where every crossing settles looks tangled at first, because sinking stretches the bands and changes their slopes together. '
        'Now suppose you could fix, band by band, one simple ratio: how hard each band pulls for every centimeter of its final stretched length. '
        'That single choice clears the algebraic knot. '
        'Each crossing now sits a set step below the average height of its four immediate neighbors, scaled by the marble\'s weight. '
        'The whole bowl comes out of one set of straight-line equations, with no trial and error. '
        'Making the bowl flatter requires tighter pulls per centimeter under the same load.'
    ),
    'act1_body': (
        'Linkwitz and Schek examined prestressed cable-net structures in 1971 (Ingenieur-Archiv, DOI 10.1007/BF00532146), '
        'Schek followed in 1974 with The force density method for form finding and computation of general networks '
        '(DOI 10.1016/0045-7825(74)90045-0), and Veenendaal and Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) '
        'compared network form-finding methods. This run could read only index records (title, authors, journal, year), so '
        'each paper is cited solely for its subject; the derivation below is written from first principles and checked '
        'by the verifier. Folios A.01, A.12 and A.13 traced masonry thrust lines, cable-strut balance and hanging cloth; '
        'this folio makes the hanging solve linear.'
    ),
    'act1_stakes': (
        'A linear shape-finding step solves directly for any bar-and-node graph. '
        'It finds equilibrium geometry for chosen forces, without saying whether real cables, clamps or masts could carry them '
        'or how stretch, wind, snow or ponding might move the net—caveats that require project-specific engineering and testing.'
    ),
    'pullquote': (
        '"Fix how hard each cable pulls per meter of its length, and the hanging shape of the whole net falls out of one '
        'set of linear equations."'
    ),
    'chronology': [
        (
            '1971',
            'Linkwitz and Schek publish remarks on calculating prestressed cable-net structures in Ingenieur-Archiv 40 (DOI 10.1007/BF00532146).'
        ),
        (
            '1974',
            'Schek publishes The force density method for form finding and computation of general networks in Computer Methods in Applied Mechanics and Engineering 3 (DOI 10.1016/0045-7825(74)90045-0).'
        ),
        (
            '2012',
            'Veenendaal and Block publish an overview and comparison of structural form-finding methods for general networks in the International Journal of Solids and Structures 49 (DOI 10.1016/j.ijsolstr.2012.08.008).'
        ),
        (
            '2026',
            'This folio solves a 10 × 10 bay model net with the method and checks it against the continuous membrane limit (skills/architecture/a15/verify_a15_force_density_net.py).'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Every Knot Sits Below the Average of Its Neighbors',
    'act2_analogy': (
        'A uniform force density net behaves like a steady heat map: without load, every knot sits at the average height '
        'of its four neighbors, just as steady temperature settles to the average of surrounding points, while a load at '
        'each knot pushes it a fixed step lower. Where the analogy stops: temperatures live on a rigid flat plate, whereas '
        'real cables stretch elastically and go slack if pushed into compression.'
    ),
    'act2_plain_primer': (
        'Use Force Density in Every Bar (from 5 to 30 kilonewtons per meter) and Uniform Roof Load (from 0.10 to 0.60 '
        'kilonewtons per square meter) to test the model net. Sag scales directly with roof load divided by force density: '
        'doubling roof load doubles sag, while doubling force density halves sag yet nearly doubles peak bar pull because '
        'bar lengths barely change. The fourth readout, the net-to-membrane sag ratio at 0.992, is fixed text set only by '
        'the ten-bay mesh count. All figures are model values, not measurements.'
    ),
    'distill_diagram': {
        'analogy_title': 'Each Knot Below the Average of Its Neighbors',
        'analogy_sub': 'Fixing force per unit length turns knot equilibrium into linear averaging plus a load step',
        'force_a_title': 'Force Density (q)',
        'force_a_sub': 'Pull per meter of cable; raising q flattens the net and raises bar forces',
        'force_b_title': 'Uniform Roof Load (w)',
        'force_b_sub': 'Load per square meter lumped at the knots; sag grows in proportion to w',
        'threshold_title': 'Equilibrium Residual',
        'threshold_pass': 'Residual at every free knot below 1e-9 kN in the verifier (a model check, not a code check)',
        'threshold_fail': 'Any residual above 1e-9 kN means the solve or the matrix is wrong',
    },
    'act2_intuition': (
        'At free node i joined by bars j to neighbors k, bar pulls and load p_i balance along each axis: '
        'Σ s_j (x_k − x_i) / l_j + p_i = 0. Because bar lengths l_j depend on the unknown coordinates, that balance is nonlinear. '
        'Defining force density q_j = s_j / l_j turns it into Σ q_j (x_k − x_i) + p_i = 0: once every q_j is chosen, '
        'lengths cancel out and the system becomes linear. Using the branch–node incidence matrix C (+1 and −1 at bar ends) '
        'and diagonal matrix Q, D = Cᵀ Q C gives D x = p − D_f x_f, where D_f couples free to fixed nodes. '
        'Positive q_j ensures s_j = q_j l_j > 0 in every bar.'
    ),
    'act2_deepening': (
        'The worked model is a 30.0 m square split into 10 × 10 bays (a = 3.0 m): 121 nodes, 220 bars, 40 fixed edge nodes at '
        'height zero and 81 free nodes. With q = 10 kN/m everywhere and w = 0.30 kN/m² lumped as p = w a² = 2.7 kN downward per free node, '
        'the unloaded x and y equations hold the square plan (zero plan drift), while downward sag z obeys '
        'q (4 z_i − Σ z_k) = w a². Solving gives center sag 1.974 m (1/15.2 of span) and bar tensions from 30.00 kN along fixed edges '
        '(about 30.01 kN near the center) to 30.99 kN in the steepest edge-adjacent bars. '
        'Dividing by a² gives the continuous membrane limit ∇²z = −w / q with center sag z_c = k w L² / q = 1.989 m '
        '(double-Fourier Poisson constant k = 0.07367). The 10-bay net reaches 0.992 of z_c; 20 and 40 bays reach 0.99804 '
        'and 0.99951, shrinking the gap by about four per halving (3.961, then 3.990).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Sag Follows w / q): Hold q at 10 kN/m and raise w from 0.30 to 0.60 kN/m². Center sag doubles '
            'from 1.974 m to 3.947 m while peak bar force rises from 30.99 kN to 33.80 kN; halving q to 5 kN/m at w = 0.30 kN/m² '
            'yields the same 3.947 m sag.'
        ),
        (
            'Experiment 2 (Flatter Means Tighter): At w = 0.30 kN/m², raise q from 10 to 20 kN/m: sag halves to 0.987 m '
            'while peak bar force jumps from 30.99 kN to 60.50 kN. At q = 30 kN/m and w = 0.10 kN/m², sag drops to 0.219 m '
            '(1/136.8 of span) and bar force reaches 90.04 kN.'
        ),
        (
            'Experiment 3 (Fixed Mesh Ratio): Sweep either slider across its range. The fourth readout stays fixed at 0.992 '
            'because discrete and continuous sags share the factor w L² / q; only mesh refinement (20 or 40 bays offline) shifts it.'
        ),
    ],
    'act4_title': 'Act IV — From a Linear Shape to the Questions It Leaves Open',
    'act4_human_ai': (
        'The standard-library verifier assembles the force-density system, cross-checks a direct linear solve against matrix-free '
        'conjugate gradient, checks nodal residuals and printed readouts, and verifies that planted defects (dropped tributary '
        'area or flipped load sign) fail as expected.'
    ),
    'act4_deepening': (
        'Choosing force densities carries the structural trade-off: uniform q yields this bowl, varying q may sculpt ridges, and '
        'targeting prescribed bar forces or lengths restores nonlinearity. Because cable stretch, unstressed cutting lengths, '
        'wind, uneven snow, ponding, masts and anchors are not yet modeled here, real roofs require full nonlinear engineering.'
    ),
    'cf_bridge': '',
    'sources': [
        'Linkwitz, K., & Schek, H.-J. (1971). Einige Bemerkungen zur Berechnung von vorgespannten Seilnetzkonstruktionen. Ingenieur-Archiv, 40, 145–158. DOI: 10.1007/BF00532146.',
        'Schek, H.-J. (1974). The force density method for form finding and computation of general networks. Computer Methods in Applied Mechanics and Engineering, 3, 115–134. DOI: 10.1016/0045-7825(74)90045-0.',
        'Veenendaal, D., & Block, P. (2012). An overview and comparison of structural form finding methods for general networks. International Journal of Solids and Structures, 49, 3741–3753. DOI: 10.1016/j.ijsolstr.2012.08.008.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Section through the center of the model cable net and its center sag and largest bar force">\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" fill="currentColor">Center-Line Section of the 10 × 10 Bay Model Net</text>\n'
        '            <line x1="40" y1="60" x2="340" y2="60" stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <g id="tp-a15-net" data-base-y="60">\n'
        '              <polyline id="tp-a15-profile" points="40,60 70,83.3 100,99.9 130,110.9 160,117.2 190,119.2 220,117.2 250,110.9 280,99.9 310,83.3 340,60" fill="none" stroke="var(--tp-prussian)" stroke-width="2" vector-effect="non-scaling-stroke"/>\n'
        '            </g>\n'
        '            <circle cx="40" cy="60" r="4" fill="currentColor"/>\n'
        '            <circle cx="340" cy="60" r="4" fill="currentColor"/>\n'
        '            <text id="tp-a15-span-lbl" x="190" y="186" text-anchor="middle" font-size="9" fill="currentColor">L = 30.0 m · q = 10 kN/m · w = 0.30 kN/m² · sag 1.974 m</text>\n'
        '            <line x1="376" y1="24" x2="376" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="394" y="24" font-size="10.5" font-weight="600" fill="currentColor">Sag and Largest Bar Force</text>\n'
        '            <rect id="tp-a15-sag-bar" x="420" y="120" width="52" height="48" rx="2" fill="var(--tp-prussian)" fill-opacity="0.3" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a15-force-bar" x="520" y="137" width="52" height="31" rx="2" fill="var(--tp-minium)" fill-opacity="0.3" stroke="var(--tp-minium)" stroke-width="1.6"/>\n'
        '            <text id="tp-a15-sag-lbl" x="446" y="112" text-anchor="middle" font-size="9" fill="var(--tp-prussian)">1.974 m</text>\n'
        '            <text id="tp-a15-force-lbl" x="546" y="129" text-anchor="middle" font-size="9" fill="var(--tp-minium)">30.99 kN</text>\n'
        '            <text x="446" y="182" text-anchor="middle" font-size="8.5" fill="currentColor">Center sag</text>\n'
        '            <text x="546" y="182" text-anchor="middle" font-size="8.5" fill="currentColor">s_max</text>\n'
        '            <text x="44" y="40" font-size="8.5" fill="currentColor">Vertical scale ×3 (drawing capped at twice the reference sag)</text>\n'
        '            <text x="44" y="206" font-size="10" fill="var(--tp-verdigris)">Linear Force Density Model · An Explanation, Not a Design Method</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Brushed-titanium saddle cable net between two crossed white arches on a dark table, grazed by a fine amber beam at dusk.'
    ),
    'caption': (
        'Conceptual Vision Plate A.15-V (Imagining What It Would Look Like) · AI-generated illustration of a titanium cable '
        'saddle net stretched between two crossed white arches: a loose, futuristic picture of force-density equilibrium '
        'form-finding. It is not a structural prototype or a load measurement.'
    ),
}

DISPATCH = {
    'kicker': 'FORM-FINDING DISPATCH · LINKWITZ & SCHEK 1971 · SCHEK 1974 · VEENENDAAL & BLOCK 2012',
    'headline': 'Fix the Force per Meter, and the Hanging Shape Becomes Linear',
    'body': (
        'A 30 m square model net with one force density (q = 10 kN/m) and a uniform roof load (w = 0.30 kN/m²) solves to a '
        'center sag of 1.974 m with every bar in tension, 0.992 of the continuous membrane value 1.989 m. Model values only, '
        'not measurements, and not a design method.'
    ),
}

META_3D = (
    'Force Density Cable Net & Continuous Membrane Limit',
    'X: Force Density q · Z: Roof Load w · Y: Center Sag & Largest Bar Force',
)

ES_TRANSLATION = {
    'title_es': (
        'Redes de cables y el método de densidad de fuerzas: cómo una forma colgante se vuelve un sistema lineal'
    ),
    'subtitle_es': (
        'Continuación de A.01 y A.13: cómo fijar la razón entre fuerza y longitud en cada cable convierte la forma de '
        'una red tensada en un sistema lineal, resuelto en una red modelo cuadrada de 30 m '
        '(10 × 10 celdas con 10 kN/m de densidad de fuerza y 0.30 kN/m² de carga) cuyo centro baja 1.974 m con todas las barras a tensión.'
    ),
    'why_es': (
        'Las cubiertas de cables solo trabajan a tensión, así que no se puede dibujar primero su forma y revisar las fuerzas después. '
        'Fijar el jalón por metro de cada cable convierte ese problema geométrico acoplado en un solo sistema lineal directo.'
    ),
    'bridge_es': (
        'Continúa A.01, A.12 y A.13: un modelo lineal para encontrar la forma, no un método de diseño.'
    ),
    'plain_es': (
        'Imaginen el marco cuadrado de una raqueta con una cuadrícula floja de ligas y una canica en cada cruce. Cada cruce baja '
        'hasta que el jalón hacia arriba de sus cuatro ligas equilibra el peso de la canica. Encontrar dónde se asienta cada cruce '
        'parece enredado, porque al bajar se estiran las ligas y cambian sus pendientes al mismo tiempo. Supongan ahora que fijan, '
        'liga por liga, una sola regla: cuánto jala cada una por centímetro de su longitud final. Esa decisión deshace el nudo '
        'algebraico. Cada cruce queda un paso fijo por debajo de la altura promedio de sus cuatro vecinos, según el peso de la '
        'canica. Toda la forma sale de un solo sistema de ecuaciones lineales, sin tanteos. Este folio es una explicación de un '
        'método, no un método de diseño, y ninguno de sus números puede usarse en una estructura real.'
    ),
    'deep_es': (
        'Linkwitz y Schek (1971) y Schek (1974) se citan aquí solo por su tema; la derivación es propia de este folio. '
        'Con q_j = s_j / l_j fija en cada barra, el equilibrio nodal Σ q_j (x_k − x_i) + p_i = 0 es lineal y resuelve '
        'D x = p − D_f x_f (D = Cᵀ Q C). En la red modelo de 30.0 m y 10 × 10 celdas (a = 3.0 m, 81 nodos libres, '
        'q = 10 kN/m, w = 0.30 kN/m², 2.7 kN por nodo), el centro baja 1.974 m (1/15.2 del claro) con barras a tensión '
        'de 30.00 kN a 30.99 kN; el límite continuo ∇²z = −w / q da z_c = 0.07367 w L² / q = 1.989 m (razón 0.992, y '
        '0.99804 y 0.99951 con 20 y 40 celdas). Duplicar q reduce la flecha a 0.987 m pero sube la fuerza a 60.50 kN. '
        'Omite estiramiento elástico, viento, nieve, encharcamiento, conexiones y mástiles: es una explicación, no un '
        'método de diseño, y sus números no deben usarse en una estructura real.'
    ),
}
