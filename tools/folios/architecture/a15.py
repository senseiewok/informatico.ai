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
        'Continuing the hanging-shape folios A.01 and A.13: how fixing the ratio of force to length in every cable '
        'turns the search for a tension net\'s shape into one set of linear equations, worked on a 30 m square model net '
        '(10 × 10 bays, q = 10 kN/m, w = 0.30 kN/m²) whose centre sags 1.974 m with every bar in tension.'
    ),
    'date_published': '2026-11-28',
    'date_redated': '2026-11-28',
    'current_edition': 'REV 1.0',
    'status_badge': 'FORCE DENSITY NET · REV 1.0',
    'primary_kernel': 'skills/architecture/a15/verify_a15_force_density_net.py',
    'governing_law': 'q_j = s_j / l_j · D x = p − D_f x_f · D = Cᵀ Q C · s_j = q_j l_j · ∇²z = −w / q (z = sag measured downward, continuous limit)',
    'colophon': {
        'identifier': 'A.15 · Cable Nets & the Force Density Method · REV 1.0',
        'kernels': 'Branch–Node Matrix C · Force Density Matrix D = CᵀQC · Discrete Poisson Sag · Fourier Membrane Limit',
        'benchmarks': (
            'Model values (not measurements): L = 30.0 m · 10 × 10 bays (a = 3.0 m) · q = 10 kN/m · w = 0.30 kN/m² · '
            'centre sag 1.974 m (1/15.2 of span) · largest bar force 30.99 kN · continuous membrane sag 1.989 m · ratio 0.992'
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
            'Stage 1 (Shape Finding Is a Different Question from Analysis): A cable carries only tension, so a cable net has '
            'no shape of its own until its forces are chosen. Linkwitz and Schek (1971, DOI 10.1007/BF00532146) wrote on calculating '
            'prestressed cable-net structures; Schek\'s 1974 paper is titled The force density method for form finding and computation '
            'of general networks (DOI 10.1016/0045-7825(74)90045-0); Veenendaal and Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) '
            'give an overview and comparison of structural form-finding methods for general networks.'
        ),
        (
            'Stage 2 (The Force Density Trick): Write each bar\'s force s_j as q_j times its length l_j. The ratio q_j is the '
            'force density. Node equilibrium Σ s_j (x_k − x_i) / l_j + p_i = 0 then becomes Σ q_j (x_k − x_i) + p_i = 0, in which '
            'the unknown lengths have cancelled. With every q_j fixed, the free-node coordinates solve the linear system '
            'D x = p − D_f x_f, with D = Cᵀ Q C built from the branch–node matrix C.'
        ),
        (
            'Stage 3 (A Worked Net): A 30.0 m square net of 10 × 10 bays (a = 3.0 m) with its 40 edge nodes fixed, '
            'q = 10 kN/m in all 220 bars and w = 0.30 kN/m² (2.7 kN on each of the 81 free nodes) solves to a centre sag '
            'of 1.974 m (1/15.2 of the span). The plan grid stays square (the verifier measures zero movement), every bar is in tension (30.00 kN to 30.99 kN), '
            'and the equilibrium residual computed by the verifier is zero to machine precision.'
        ),
        (
            'Stage 4 (The Membrane Limit and the Model\'s Edge): With one q everywhere, the sag equation is a discrete Poisson '
            'equation whose continuous limit ∇²z = −w / q gives z_c = 0.07367 w L² / q = 1.989 m. The 10-bay net reaches 0.992 of '
            'that value, and each halving of the bar spacing shrinks the gap about fourfold (0.99222, 0.99804, 0.99951 at 10, '
            '20 and 40 bays). The model gives a shape in equilibrium for chosen forces; it does not include cable stretch, '
            'wind, snow drift, ponding, connections or the supporting masts and edge cables.'
        ),
    ],
    'readouts': [
        {
            'label': 'Centre Sag (z_max)',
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
            'An explanation of the force density method on an idealized 30.0 m square net: one force density q = 10 kN/m in '
            'every bar, a uniform vertical load w = 0.30 kN/m² lumped at the nodes, edge nodes held at height zero. It gives a '
            'shape in equilibrium for those chosen forces. It is not a design method, and none of its numbers may be used on a '
            'real structure.'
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
            '(DOI 10.1007/BF00532146). Schek\'s 1974 paper in Computer Methods in Applied Mechanics and Engineering is titled '
            'The force density method for form finding and computation of general networks (DOI 10.1016/0045-7825(74)90045-0). '
            'This folio cites both papers for their subject only; the derivation on this page is the folio\'s own.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.15-B · FLATTER MEANS TIGHTER',
        'body': (
            'Doubling q in the model net halves the sag (1.974 m to 0.987 m), because the sag equations are linear in w / q. '
            'The bar forces do not halve: they nearly double, from 30.99 kN to 60.50 kN, because each force is q times a bar length '
            'that barely changes. A flatter net is a tighter net, and the supports must carry that pull.'
        ),
    },
    'skill': {
        'filename': 'force-density-cable-net-SKILL.md',
        'name': 'force-density-cable-net',
        'description': (
            'AI-agnostic skill for the force density method: fixing force-to-length ratios in a tension-only cable net so its '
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
    # Counted from the built page on 2026-11-28: 5,703 words in 68 <p> paragraphs; 25 minutes at about 230 words a minute.
    'reading_time': '25 MIN READ',
    'word_count': '5,700 WORDS',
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
    'reading_time': '25 MIN READ',
    'word_count': '5,700 WORDS',
    'parent_folios': ['A.01', 'A.12', 'A.13'],
    'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Thrust Surfaces, A.12 Tensegrity Domes & A.13 Isler Shells',
    'scite': FOLIO['scite'],
    'act1_title': 'Act I — A Net Has No Shape Until You Choose Its Forces',
    'act1_dropcap': (
        'Hang a fishing net by its edges and it sags into a soft bowl. Pull the edges harder and the bowl flattens. The net '
        'has no shape of its own: its shape is whatever puts every knot in balance under the forces you give it. That makes '
        'designing a cable-net roof a different puzzle from checking a beam. Before you can ask whether a net is strong '
        'enough, you have to find where it hangs. This folio explains one published way to answer that question, the force '
        'density method, and works it through on a small model net. It is an explanation of a method, not a design method, '
        'and none of its numbers may be used on a real structure.'
    ),
    'act1_plain_bridge': (
        'Picture a square tennis-racket frame strung with a loose grid of rubber bands, and a marble resting on every '
        'crossing. Each crossing sinks until the pulls of its four bands cancel the marble\'s weight. Now suppose you could '
        'set, band by band, how hard it pulls for each centimetre of its length. Once those settings are fixed, the depth of '
        'every crossing follows from simple bookkeeping: each crossing sits a little below the average of its neighbours, '
        'by an amount set by the marble\'s weight. The whole bowl comes out of one set of straight-line equations, with no '
        'trial and error.'
    ),
    'act1_body': (
        'Linkwitz and Schek wrote on calculating prestressed cable-net structures in a 1971 Ingenieur-Archiv paper '
        '(DOI 10.1007/BF00532146). Schek\'s 1974 paper is titled The force density method for form finding and '
        'computation of general networks (DOI 10.1016/0045-7825(74)90045-0). Veenendaal and Block (2012, DOI '
        '10.1016/j.ijsolstr.2012.08.008) give an overview and comparison of structural form-finding methods for general '
        'networks. This run could read those papers\' index records (title, authors, journal, year) but not their '
        'text, so the folio cites them only for their subject. The derivation below is written out from first principles '
        'and every number is recomputed by the folio\'s verifier. Folio A.01 followed the thrust line inside a masonry '
        'vault, Folio A.12 balanced cables against struts, and Folio A.13 hung cloth to find a shell; this folio keeps the '
        'hanging idea and makes it linear.'
    ),
    'act1_stakes': (
        'A shape-finding step that is linear can be solved quickly and checked directly, and the same equations work for any '
        'arrangement of bars and nodes. The model on this page shows what that buys and what it leaves out. It finds a '
        'shape in balance for forces you choose; it says nothing about whether real cables, clamps, masts or foundations '
        'could carry those forces, how the cables would stretch, or how wind, snow or ponding water would move the net. '
        'Those questions belong to engineers working with codes and tested materials, not to this page.'
    ),
    'pullquote': (
        '"Fix how hard each cable pulls per metre of its length, and the hanging shape of the whole net falls out of one '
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
    'act2_title': 'Act II — Cross-Field Intuition: Every Knot Sits Below the Average of Its Neighbours',
    'act2_analogy': (
        'A uniform force density net behaves like a heat map: with no load, every knot sits at the average height of its '
        'four neighbours, the way a steady temperature settles at the average of its surroundings. A load at each knot '
        'pushes it a fixed step below that average, the way a small heat source warms a spot above it.'
    ),
    'act2_plain_primer': (
        'Use the two sliders to change the model net. The first sets the force density q, the pull per metre of cable, '
        'from 5 to 30 kN/m. The second sets the uniform roof load w from 0.10 to 0.60 kN/m². Watch two things. The sag '
        'is proportional to w / q: double the load and the sag doubles, double q and it halves. The largest bar force does not '
        'halve when q doubles; it nearly doubles, because each force is q times a length that hardly changes. The fourth '
        'readout, the ratio of the net\'s sag to the continuous membrane\'s, is fixed text: it depends only on how many bays '
        'the net has, not on q or w. All values are model values, not measurements.'
    ),
    'distill_diagram': {
        'analogy_title': 'Each Knot Below the Average of Its Neighbours',
        'analogy_sub': 'Fixing force per unit length turns knot equilibrium into linear averaging plus a load step',
        'force_a_title': 'Force Density (q)',
        'force_a_sub': 'Pull per metre of cable; raising q flattens the net and raises bar forces',
        'force_b_title': 'Uniform Roof Load (w)',
        'force_b_sub': 'Load per square metre lumped at the knots; sag grows in proportion to w',
        'threshold_title': 'Equilibrium Residual',
        'threshold_pass': 'Residual at every free knot below 1e-9 kN in the verifier (a model check, not a code check)',
        'threshold_fail': 'Any residual above 1e-9 kN means the solve or the matrix is wrong',
    },
    'act2_intuition': (
        'Take one free node i joined by bars j to neighbours k. In equilibrium the bar pulls and the load p_i cancel: '
        'Σ s_j (x_k − x_i) / l_j + p_i = 0, written once for each of the three coordinates. The bar lengths l_j depend on '
        'the unknown coordinates, so this system is nonlinear. Now name the ratio q_j = s_j / l_j, the force density of bar j. '
        'The equation becomes Σ q_j (x_k − x_i) + p_i = 0. If every q_j is chosen in advance, the lengths have dropped out '
        'and the equations are linear in the coordinates. Stack them for all free nodes with the branch–node matrix C (one '
        'row per bar, +1 and −1 at its two ends) and the diagonal matrix Q of force densities: D = Cᵀ Q C, and the free '
        'coordinates solve D x = p − D_f x_f, where D_f couples free nodes to the fixed ones. When every q_j is positive, '
        'every bar force s_j = q_j l_j is positive too, so the result is an all-tension net.'
    ),
    'act2_deepening': (
        'The model net is a 30.0 m square divided into 10 × 10 bays (a = 3.0 m): 121 nodes, 220 bars, 40 fixed edge nodes at '
        'height zero and 81 free nodes. Every bar gets q = 10 kN/m. The roof load w = 0.30 kN/m² is lumped as p = w a² = 2.7 kN '
        'downward at each free node. Because the load is vertical and q is uniform, the x and y equations carry no load and '
        'their solution is the original square grid; the verifier computes a plan movement of zero. Measuring z downward as sag, the z equations read '
        'q (4 z_i − Σ z_k) = w a² at each node, a discrete Poisson equation. The verifier solves them and finds a centre sag of '
        '1.974 m, 1/15.2 of the span. Bar forces run from 30.00 kN in the bars along the fixed edge (about 30.01 kN at the flat '
        'centre) to 30.99 kN in the steepest bars next to the edge. '
        'Dividing by a² shows the continuous limit: ∇²z = −w / q, the equation of a membrane with tension q per unit width. '
        'On a square of side L with zero edge height its centre value is z_c = k w L² / q, where k = 0.07367 is the centre '
        'value of the Poisson problem ∇²u = −1 on the unit square, which the verifier sums as a double Fourier series. For the '
        'model net z_c = 1.989 m, and the net reaches 0.992 of it. Refining the net to 20 and 40 bays raises the ratio to 0.99804 '
        'and 0.99951; the gap shrinks by a factor of about four (3.961, then 3.990) each time the spacing halves.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Sag Follows w / q): Leave q at 10 kN/m and raise w from 0.30 to 0.60 kN/m². The centre sag doubles '
            'from 1.974 m to 3.947 m and the largest bar force rises from 30.99 kN to 33.80 kN. Halving q to 5 kN/m at the original '
            'load gives the same 3.947 m sag; in the model, only the ratio w / q sets the shape.'
        ),
        (
            'Experiment 2 (Flatter Means Tighter): Return to w = 0.30 kN/m² and raise q from 10 to 20 kN/m. The sag halves to '
            '0.987 m, but the largest bar force climbs from 30.99 kN to 60.50 kN. Raise q to 30 kN/m and lower w to 0.10 kN/m²: '
            'the sag drops to 0.219 m (1/136.8 of the span) while bar forces reach 90.04 kN. A nearly flat net needs very large pulls.'
        ),
        (
            'Experiment 3 (The Fixed Ratio): Move either slider anywhere. The fourth readout stays at 0.992, because both the '
            'net\'s sag and the membrane\'s sag scale with the same w L² / q. Only refining the mesh changes it, which the '
            'verifier does offline at 20 and 40 bays.'
        ),
    ],
    'act4_title': 'Act IV — From a Linear Shape to the Questions It Leaves Open',
    'act4_human_ai': (
        'A linear shape-finding step is easy to hand to software and easy to check. The verifier for this folio uses only the '
        'Python standard library: it assembles the force density equations, solves them twice by two different methods (a '
        'dense elimination and a matrix-free conjugate gradient), checks equilibrium at every node, and checks that the page '
        'prints the numbers it computes. Its planted-defect mode drops the tributary area or flips the load sign and must fail, '
        'so a passing run means the checks can catch those two errors.'
    ),
    'act4_deepening': (
        'Choosing force densities is where the design judgment hides. A uniform q gives the soft bowl on this page; varying '
        'q bar by bar steers the shape, and choosing q so that bar forces or lengths hit target values turns the problem '
        'nonlinear again. The model also leaves out cable stretch, so the shape it finds is the loaded equilibrium shape for '
        'the chosen forces, not the unstressed cutting lengths a fabricator would need. Wind, uneven snow, ponding water, '
        'edge cables, masts and connections are all outside it. Those are the open questions this folio points to, and they '
        'need engineering analysis well beyond a page like this one.'
    ),
    'cf_bridge': '',
    'sources': [
        'Linkwitz, K., & Schek, H.-J. (1971). Einige Bemerkungen zur Berechnung von vorgespannten Seilnetzkonstruktionen. Ingenieur-Archiv, 40, 145–158. DOI: 10.1007/BF00532146.',
        'Schek, H.-J. (1974). The force density method for form finding and computation of general networks. Computer Methods in Applied Mechanics and Engineering, 3, 115–134. DOI: 10.1016/0045-7825(74)90045-0.',
        'Veenendaal, D., & Block, P. (2012). An overview and comparison of structural form finding methods for general networks. International Journal of Solids and Structures, 49, 3741–3753. DOI: 10.1016/j.ijsolstr.2012.08.008.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Section through the centre of the model cable net and its centre sag and largest bar force">\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" fill="currentColor">Centre-Line Section of the 10 × 10 Bay Model Net</text>\n'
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
        '            <text x="446" y="182" text-anchor="middle" font-size="8.5" fill="currentColor">Centre sag</text>\n'
        '            <text x="546" y="182" text-anchor="middle" font-size="8.5" fill="currentColor">s_max</text>\n'
        '            <text x="44" y="40" font-size="8.5" fill="currentColor">Vertical scale ×3 (drawing capped at twice the reference sag)</text>\n'
        '            <text x="44" y="206" font-size="10" fill="var(--tp-verdigris)">Linear Force Density Model · An Explanation, Not a Design Method</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Diagram-only folio: no photographic plate. The section drawing on this page shows the centre line of the model '
        'cable net under its uniform load.'
    ),
    'caption': (
        'Folio A.15 has no studio plate. Its figure is the computed centre-line section of the model net, redrawn from the '
        'verifier\'s solve.'
    ),
}

DISPATCH = {
    'kicker': 'FORM-FINDING DISPATCH · LINKWITZ & SCHEK 1971 · SCHEK 1974 · VEENENDAAL & BLOCK 2012',
    'headline': 'Fix the Force per Metre, and the Hanging Shape Becomes Linear',
    'body': (
        'A 30 m square model net with one force density (q = 10 kN/m) and a uniform roof load (w = 0.30 kN/m²) solves to a '
        'centre sag of 1.974 m with every bar in tension, 0.992 of the continuous membrane value 1.989 m. Model values only, '
        'not measurements, and not a design method.'
    ),
}

META_3D = (
    'Force Density Cable Net & Continuous Membrane Limit',
    'X: Force Density q · Z: Roof Load w · Y: Centre Sag & Largest Bar Force',
)

ES_TRANSLATION = {
    'title_es': (
        'Redes de cables y el método de densidad de fuerzas: cómo una forma colgante se vuelve un sistema lineal'
    ),
    'subtitle_es': (
        'Continuación de A.01 y A.13: al fijar la razón entre fuerza y longitud en cada cable, la búsqueda de la forma de '
        'una red tensada se vuelve un solo sistema de ecuaciones lineales, resuelto en una red modelo cuadrada de 30 m '
        '(10 × 10 celdas, q = 10 kN/m, w = 0.30 kN/m²) cuyo centro baja 1.974 m con todas las barras a tensión.'
    ),
    'why_es': (
        'Una red con una sola densidad de fuerza se comporta como un mapa de calor: sin carga, cada nudo queda a la altura '
        'promedio de sus cuatro vecinos, como una temperatura estable se asienta en el promedio de su entorno. Una carga en '
        'cada nudo lo baja un paso fijo por debajo de ese promedio, como una pequeña fuente de calor calienta un punto.'
    ),
    'bridge_es': (
        'Continúa A.01, A.12 y A.13: un modelo lineal para encontrar la forma, no un método de diseño.'
    ),
    'plain_es': (
        'Imaginen el marco de una raqueta con una cuadrícula floja de ligas y una canica en cada cruce. Cada cruce baja hasta '
        'que el jalón de sus cuatro ligas equilibra el peso de la canica. Si pudiéramos fijar, liga por liga, cuánto jala '
        'por cada centímetro de su longitud, la profundidad de cada cruce saldría de cuentas sencillas: cada cruce queda un '
        'poco por debajo del promedio de sus vecinos, en una cantidad que fija el peso de la canica. Toda la forma sale de un '
        'solo sistema de ecuaciones lineales, sin tanteos. Este folio es una explicación de un método, no un método de diseño, y '
        'ninguno de sus números puede usarse en una estructura real.'
    ),
    'deep_es': (
        'El método de densidad de fuerzas es el tema de Linkwitz y Schek (1971) y de Schek (1974), citados aquí solo por su '
        'tema; la derivación es propia de este folio. Con la densidad de fuerza q_j = s_j / l_j fija en cada barra, el '
        'equilibrio de cada nodo Σ q_j (x_k − x_i) + p_i = 0 es lineal en las coordenadas, y los nodos libres resuelven '
        'D x = p − D_f x_f con D = Cᵀ Q C. La red modelo de 30.0 m con 10 × 10 celdas (a = 3.0 m), 81 nodos libres, '
        'q = 10 kN/m y w = 0.30 kN/m² (2.7 kN por nodo) baja 1.974 m al centro (1/15.2 del claro); todas las barras quedan a '
        'tensión, de 30.00 kN a 30.99 kN. Midiendo z hacia abajo como flecha, su límite continuo ∇²z = −w / q da '
        'z_c = 0.07367 w L² / q = 1.989 m, y la red alcanza 0.992 de ese valor; con 20 y 40 celdas por lado sube a 0.99804 y 0.99951. Duplicar q reduce la flecha a la mitad, pero casi '
        'duplica las fuerzas (60.50 kN). El modelo no incluye el estiramiento de los cables, viento, nieve, encharcamiento, '
        'conexiones ni mástiles: es una explicación, no un método de diseño, y sus números no deben usarse en una estructura real.'
    ),
}
