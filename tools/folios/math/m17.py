#!/usr/bin/env python3
"""Folio M.17 (MATH): The Chromatic Number of the Plane (Hadwiger-Nelson Problem)."""
from __future__ import annotations

SLUG = 'm17'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1007/s00454-019-00058-1',
    'fetched_on': '2026-11-29',
    'citing_publications': 49,
    'supporting': 0,
    'mentioning': 30,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Exoo & Ismailescu, "The Chromatic Number of the Plane is At Least 5: '
        'A New Proof" (Discrete & Computational Geometry, DOI 10.1007/s00454-019-00058-1), fetched 2026-11-29 '
        '[observed: Scite ML citation classification, accessed 2026-11-29]: 49 citing publications, with 0 supporting, '
        '30 mentioning, and 0 contrasting classified citation statements, and no retraction notice. Citing publications '
        'and classified citation statements are distinct counts, and describe that paper rather than this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.17',
    'slug': 'm17',
    'pillar': 'math',
    'category_code': 'M',
    'parent_folios': ['M.13', 'M.14', 'M.15', 'M.16'],
    'lineage_mode': 'CONTINUATION · Extends M.13 Graph Capacity, M.14 Sphere Packing & M.15 Ramsey Bounds',
    'title': 'The Chromatic Number of the Plane: Moser Spindles, Hexagonal Tilings & the Open {5, 6, 7} Window',
    'subtitle': (
        'How a seven-vertex unit-distance linkage rules out three colors on the flat plane, how a periodic '
        'seven-color hexagonal tiling opens a diameter window from 0.7559 to 1, and how finite '
        'five-chromatic graphs narrow the open Hadwiger–Nelson question to five, six, or seven colors.'
    ),
    'date_published': '2026-11-29',
    'date_redated': '2026-11-29',
    'current_edition': 'REV 1.0',
    'status_badge': 'DISCRETE GEOMETRY BOUNDS · REV 1.0',
    'primary_kernel': 'skills/math/m17/verify_m17_plane_chromatic.py',
    'governing_law': (
        '5 ≤ χ(ℝ²) ≤ 7 · d_in = d < 1 < d_same = (√7 / 2) d  ⇔  d ∈ (2 / √7, 1) · '
        'L_tip(θ) = 2 √3 sin(θ / 2) = 1 at θ* = 2 arcsin(1 / (2 √3))'
    ),
    'governing_law_latex': r"5 \le \chi(\mathbb{R}^2) \le 7, \\ d_{\mathrm{in}} = d < 1 < d_{\mathrm{same}} = \frac{\sqrt{7}}{2}\,d \iff d \in \left(\frac{2}{\sqrt{7}}, 1\right), \\ L_{\mathrm{tip}}(\theta) = 2\sqrt{3}\sin\frac{\theta}{2} = 1 \;\text{at}\; \theta^* = 2\arcsin\frac{1}{2\sqrt{3}}",
    'colophon': {
        'identifier': 'M.17 · Chromatic Number of the Plane & Hadwiger–Nelson Bounds · REV 1.0',
        'kernels': 'Moser Spindle (7v, 11e) · Golomb Graph (10v, 18e) · 7-Color Hexagonal Tiling Gap · Exhaustive Backtracking',
        'benchmarks': (
            'Computed offline: Moser (7v, 11e, 0 three-colorings, 384 four-colorings, α = 2, 7/α = 3.5) · '
            'Golomb (10v, 18e, 0 three-colorings, 2,280 four-colorings, α = 4) · '
            'Hex tiling d_min = 0.7559, d_bal = 0.8610, d_same(0.88) = 1.1641 · θ* = 33.5573°'
        ),
        'bridge': 'Extends M.13/M.14/M.15/M.16 · Finite unit-distance obstructions, lattice tilings and open combinatorial gaps',
    },
    'sliders': [
        {
            'label': 'Hexagon Tile Diameter (d)',
            'min': 0.50,
            'max': 1.10,
            'step': 0.01,
            'value': 0.88,
            'unit': 'd = ',
        },
        {
            'label': 'Spindle Rotation Angle (θ)',
            'min': 10.0,
            'max': 55.0,
            'step': 0.01,
            'value': 33.56,
            'unit': '°',
        },
    ],
    'steps': [
        (
            'Stage 1 (Compactness and the Four-Color Floor, 1951–1961): Coloring every point of the infinite '
            'Euclidean plane without a monochromatic pair at distance one reduces to finite subgraphs through '
            'the compactness theorem of de Bruijn and Erdős (1951, DOI 10.1016/S1385-7258(51)50053-7). In this '
            'folio\'s verifier, the seven-vertex, eleven-edge Moser spindle (Moser & Moser 1961, DOI '
            '10.1017/S0008439500025765) is built from two 60-degree unit rhombi rotated apart by '
            'θ* = 2 arcsin(1 / (2√3)) ≈ 33.5573°. Exhaustive backtracking finds 0 proper 3-colorings and 384 '
            'proper 4-colorings, whereas dropping the eleventh tip-to-tip edge immediately allows 12 proper '
            '3-colorings.'
        ),
        (
            'Stage 2 (Comparing Moser and Golomb Four-Chromatic Obstructions): The folio\'s verifier also builds '
            'the ten-vertex, eighteen-edge Golomb unit-distance graph from a center, a regular unit hexagon on '
            'the unit circle, and an inner unit equilateral triangle of circumradius 1/√3 rotated by '
            'ψ = arccos(1 / (2√3)) ≈ 73.2213°. Exhaustive search counts 0 proper 3-colorings and 2,280 proper '
            '4-colorings. Yet the two graphs differ sharply in packing ratio: the Moser spindle has independence '
            'number α = 2 (ratio |V|/α = 7/2 = 3.5), while the Golomb graph has α = 4 (ratio 10/4 = 2.5 < 3) '
            'and still forces four colors through structural coupling.'
        ),
        (
            'Stage 3 (The Seven-Color Hexagonal Ceiling and Its Open Diameter Window): Tiling the plane with '
            'half-open flat-top regular hexagons of diameter d = 2r on the dual triangular lattice and coloring '
            'cell (i, j) by (i − 2j) mod 7 puts the nearest matching centers at distance √21 r. Measuring the '
            'minimum polygon-to-polygon distance between matching hexagons gives d_same(d) = (√7 / 2) d ≈ '
            '1.3229 d, wider than the circumcircle lower bound ((√21 − 2) / 2) d ≈ 1.2913 d. Requiring '
            'd_in = d < 1 < d_same opens the interval d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), balanced at '
            'd_bal = 4 / (2 + √7) ≈ 0.8610. Exhaustive search over all periodic linear lattice k-colorings of '
            'regular hexagons shows d_same / d_in ≤ 0.5000 for k = 4 or 5 and √3 / 2 ≈ 0.8660 for k = 6.'
        ),
        (
            'Stage 4 (Five-Chromatic Finite Graphs and the Open {5, 6, 7} Window, 2018–2020): Aubrey de Grey '
            '(2018, arXiv:1804.02385) announced a family of finite unit-distance graphs in the plane that are '
            'not 4-colorable, with the smallest reported graph having 1,581 vertices, lifting the lower bound '
            'to five. Exoo and Ismailescu (2020, DOI 10.1007/s00454-019-00058-1; preprint arXiv:1805.00157) '
            'published an alternate construction showing any 4-coloring of the plane contains a monochromatic '
            'unit pair. Using clausal proof minimization, Heule (2018, arXiv:1805.12181) reported 553-vertex '
            '5-chromatic graphs, and Parts (2020, arXiv:2010.12665) reported a 509-vertex, 2,442-edge graph. '
            'Separately, de Oliveira Filho and Vallentin (2010, DOI 10.4171/JEMS/236) used Fourier analysis '
            'and linear programming to bound the upper density of measurable distance-avoiding sets in ℝ^n, '
            'a distinct measurable-coloring setting. Whether χ(ℝ²) equals 5, 6, or 7 remains open.'
        ),
    ],
    'readouts': [
        {
            'label': 'Same-Color Hexagon Gap (d_same)',
            'value': 'd_same = 1.1641 (d_in = 0.8800 · ratio √7/2 = 1.3229)',
        },
        {
            'label': '7-Color Tiling Margin & Regime',
            'value': 'Margin +0.1200 · Valid 7-Coloring (window 0.7559 < d < 1.0000)',
        },
        {
            'label': 'Spindle Tip-to-Tip Chord L_tip(θ)',
            'value': 'L_tip(33.56°) = 1.0001 (unit edge closed · θ* = 33.5573°)',
        },
        {
            'label': 'Finite Obstructions & Open Window (Fixed Text)',
            'value': 'Fixed Text · Moser (7v, 11e, 384 4-col.) · Golomb (10v, 18e, 2,280 4-col.) · Open χ(ℝ²) ∈ {5, 6, 7}',
        },
    ],
    'spec_plate': {
        'division': 'MODEL PLATE · HADWIGER–NELSON UNIT-DISTANCE BOUNDS',
        'title': 'Moser Spindle (7v, 11e), Golomb Graph (10v, 18e) & 7-Color Hexagonal Tiling',
        'body': (
            'Offline Python verification (skills/math/m17/verify_m17_plane_chromatic.py) recomputes planar '
            'coordinates, exhaustive 3- and 4-coloring counts, independence numbers, and vertex-to-segment '
            'polygon distances for the periodic 7-color hexagonal tiling (rule (i − 2j) mod 7). Published '
            '5-chromatic graph vertex counts (1,581; 553; 509) are attributed to their cited abstracts and are '
            'not reconstructed by the small-graph verifier on this page.'
        ),
        'meta': (
            'References: de Bruijn & Erdős 1951 (DOI 10.1016/S1385-7258(51)50053-7) · Moser & Moser 1961 '
            '(DOI 10.1017/S0008439500025765) · Soifer 2009 (DOI 10.1007/978-0-387-74642-5) · '
            'de Oliveira Filho & Vallentin 2010 (DOI 10.4171/JEMS/236) · Exoo & Ismailescu 2020 '
            '(DOI 10.1007/s00454-019-00058-1)'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE M.17-A · WHY HEXAGONS BEAT THEIR CIRCUMCIRCLES',
        'body': (
            'Replacing each hexagon by its circumscribed disk of diameter d gives a conservative gap of '
            '((√21 − 2) / 2) d ≈ 1.2913 d and a tighter lower bound d > 0.7744. Because a regular hexagon '
            'sits inside its circumcircle, measuring polygon-to-polygon vertex separation recovers '
            '(√7 / 2) d ≈ 1.3229 d and widens the valid diameter window down to d > 2/√7 ≈ 0.7559.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.17-B · NOT A PLANAR MAP-COLORING PROBLEM',
        'body': (
            'Four colors suffice for every planar map of countries sharing borders, yet five or more are '
            'needed here. The reason is simple: edges in the unit-distance graph connect every pair of '
            'points one unit apart and cross freely in the plane, so the graph is far from planar.'
        ),
    },
    'skill': {
        'filename': 'plane-chromatic-number-SKILL.md',
        'name': 'plane-chromatic-number',
        'description': (
            'AI-agnostic skill for Hadwiger–Nelson unit-distance bounds: Moser spindle and Golomb graph '
            'backtracking, 7-color hexagonal tiling boundary gaps, and separating ordinary χ(ℝ²) from '
            'measurable density bounds.'
        ),
        'rules': [
            'Keep the ordinary chromatic number χ(ℝ²) ∈ {5, 6, 7} separate from measurable chromatic bounds and density linear programs such as de Oliveira Filho & Vallentin (2010).',
            'When constructing the 7-color periodic hexagonal tiling on the 60-degree dual lattice e_1 = r(3/2, √3/2), e_2 = r(0, √3), use (i − 2j) mod 7 (not (i + 2j) mod 7, which collides at offset (2, −1)).',
            'Compute polygon-to-polygon distance d_same = (√7 / 2) d for regular hexagons of diameter d so the valid open window is d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), and note half-open boundary assignment.',
            'Verify every finite unit-distance graph by checking all edge lengths to machine precision and running exhaustive backtracking before claiming χ ≥ 4, and state plainly which larger 5-chromatic counts come from cited abstracts rather than local computation.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-29',
            'summary': (
                'REV 1.0 (Published 2026-11-29): Volume VII Mathematics folio on the Hadwiger–Nelson chromatic '
                'number of the plane, pairing Moser spindle and Golomb graph backtracking with the 7-color '
                'hexagonal tiling gap window and 2018–2020 five-chromatic abstracts.'
            ),
            'opus': (
                'Independent verification: all five cited DOIs resolved on Crossref and Scite on 2026-11-29 '
                'with zero retraction notices; arXiv abstracts (1804.02385, 1805.00157, 1805.12181, 2010.12665) '
                'were read and cited strictly for what those abstracts state. All geometric coordinates, '
                'coloring counts, independence numbers, and tiling gaps are recomputed offline by '
                'skills/math/m17/verify_m17_plane_chromatic.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '16 MIN READ',
    'word_count': '3,930 WORDS',
    'scite': _SCITE,
}

LONGFORM_DATA = {
    'reading_time': '16 MIN READ',
    'word_count': '3,930 WORDS',
    'parent_folios': ['M.13', 'M.14', 'M.15', 'M.16'],
    'lineage_mode': 'CONTINUATION · Extends M.13 Graph Capacity, M.14 Sphere Packing & M.15 Ramsey Bounds',
    'scite': _SCITE,
    'act1_title': (
        'Act I — Seven dots joined by eleven equal rods'
    ),
    'act1_dropcap': (
        'Leo and William Moser drew a small figure of seven dots joined by eleven equal rods in 1961, '
        'tucked inside a brief problem note for the Canadian Mathematical Bulletin. Each rod measures '
        'one unit long. Try painting the seven dots with three crayons so no rod touches two matching '
        'colors at its ends, and you hit a wall every time. That tiny frame lives inside a much larger '
        'puzzle about painting every single point of an endless flat plane with the fewest colors '
        'possible while keeping unit-spaced pairs apart. Seven repeating hexagonal patches are enough '
        'to paint the whole plane without a clash. For nearly six decades, mathematicians knew the '
        'answer sat somewhere among four, five, six, or seven colors. Recent computer-aided finite '
        'webs have ruled out four colors, yet the final number still resists resolution today.'
    ),
    'act1_plain_bridge': (
        'In plain words: imagine trying to assign a color to every point on an endless flat sheet of '
        'paper. One rule governs the whole sheet: any two points separated by one full step may not '
        'share a color. Points closer than one step can match, and points farther than one step can '
        'match too. Only that single forbidden distance creates a conflict. Seven hexagonal tiles '
        'narrower than one unit keep every matching pair farther apart, while finite unit-distance '
        'graphs push the floor to five colors. That leaves a narrow bracket of five, six, or seven '
        'colors. Because every point on the sheet can link across other links, this is not a flat '
        'map puzzle. Small rigid linkages built from equilateral triangles force extra colors, while '
        'carefully sized tiles cap how many colors you need.'
    ),
    'act1_body': (
        'The problem asks for the chromatic number of the Euclidean plane, written χ(ℝ²): the smallest '
        'number of colors needed to color every point of ℝ² so that no two points at Euclidean distance '
        '1 receive the same color. Alexander Soifer surveys the problem\'s history and variations in '
        'The Mathematical Coloring Book (2009, DOI 10.1007/978-0-387-74642-5). A foundational step is '
        'compactness: N. G. de Bruijn and Paul Erdős (1951, DOI 10.1016/S1385-7258(51)50053-7) studied '
        'the reduction from infinite graphs to finite subgraphs, which lets any finite planar '
        'unit-distance graph set a lower bound on χ(ℝ²). Ten years later, Leo and William Moser '
        '(1961, DOI 10.1017/S0008439500025765) published their seven-vertex, eleven-edge spindle, '
        'establishing χ(ℝ²) ≥ 4. Because this run read bibliographic records and preprint abstracts '
        'rather than full journal PDFs, each cited paper is referenced only for what its record or '
        'abstract states; every coordinate, coloring count, and polygon distance below is computed '
        'independently by this folio\'s verifier.'
    ),
    'act1_stakes': (
        'Two milestones frame why this elementary-looking question sits beside Sphere Packing (Folio M.14) '
        'and Ramsey bounds (Folio M.15). First, finite constructions jumped from 4 to 5 colors in 2018: '
        'Aubrey de Grey\'s abstract (2018, arXiv:1804.02385) reports a family of finite unit-distance '
        'graphs in the plane that are not 4-colorable, with a smallest discovered graph of 1,581 vertices, '
        'and Geoffrey Exoo and Dan Ismailescu (2020, published online 2019, DOI 10.1007/s00454-019-00058-1; arXiv:1805.00157) '
        'gave an alternate construction for any 4-coloring of the plane. Marijn Heule (2018, '
        'arXiv:1805.12181) used clausal proof minimization to compute 553-vertex 5-chromatic graphs, and '
        'Jaan Parts (2020, arXiv:2010.12665) obtained a 509-vertex, 2,442-edge graph. Second, even with '
        'modern search, nobody has built a 6-chromatic unit-distance graph or a 6-coloring of the plane.'
    ),
    'pullquote': (
        '"Drop one unit rod from the seven-vertex spindle and twelve three-colorings appear; close that '
        'single chord at 33.5573 degrees and all twelve vanish at once."'
    ),
    'chronology': [
        (
            '1951',
            'de Bruijn and Erdős publish "A Colour Problem for Infinite Graphs and a Problem in the Theory '
            'of Relations" in Indagationes Mathematicae 54 (DOI 10.1016/S1385-7258(51)50053-7), linking '
            'infinite graph colorings to finite subgraphs.'
        ),
        (
            '1961',
            'Leo and William Moser publish their Problem 10 note in Canadian Mathematical Bulletin 4(2) '
            '(DOI 10.1017/S0008439500025765), introducing the 7-vertex, 11-edge unit-distance spindle '
            'that rules out 3-colorings.'
        ),
        (
            '2009–2010',
            'Soifer publishes The Mathematical Coloring Book (DOI 10.1007/978-0-387-74642-5); de Oliveira '
            'Filho and Vallentin (DOI 10.4171/JEMS/236) apply Fourier analysis and linear programming to '
            'upper densities of measurable distance-avoiding sets in ℝ^n.'
        ),
        (
            '2018–2020',
            'de Grey (arXiv:1804.02385, 1,581 vertices) and Exoo & Ismailescu (DOI 10.1007/s00454-019-00058-1) '
            'lift the lower bound to 5; Heule (arXiv:1805.12181, 553 vertices) and Parts (arXiv:2010.12665, '
            '509 vertices, 2,442 edges) shrink finite 5-chromatic witnesses.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Ceramic Hexagons, a One-Meter Brass Rod, and Snapped Linkages',
    'act2_analogy': (
        'Picture tiling a courtyard with glazed hexagonal ceramic tiles and checking your work with a '
        'rigid one-meter brass rod. If each hexagon measures less than one meter across its widest '
        'corners, the brass rod cannot lie down with both ends inside the same tile. Now repeat '
        'seven glaze colors across the courtyard so every tile is surrounded by six different glazes '
        'before its own shade returns. As long as the gap across the courtyard between two tiles of the '
        'same glaze stays wider than one meter, the brass rod can rest on no matching pair anywhere. '
        'Where the picture stops: physical ceramic tiles have grout seams and finite courtyard walls, '
        'whereas the mathematical plane assigns a single color to every boundary point across infinite '
        'space.'
    ),
    'act2_plain_primer': (
        'Use the two sliders below to test both sides of the bracket. The first slider sets the hexagon '
        'tile diameter d from 0.50 to 1.10 unit lengths. Readout 1 reports the resulting polygon-to-polygon '
        'gap d_same = (√7 / 2) d between nearest same-color hexagons, and Readout 2 reports the smaller '
        'headroom margin min(1 − d, d_same − 1) along with whether the 7-coloring avoids unit-distance '
        'clashes. The second slider opens or closes the hinge angle θ between the two 60-degree unit '
        'rhombi of the Moser spindle from 10.0° to 55.0°, and Readout 3 reports the tip-to-tip chord '
        'L_tip(θ) = 2√3 sin(θ / 2) that closes to 1.0000 at θ* = 33.5573°. Readout 4 is fixed text '
        'summarizing the offline backtracking counts for the Moser spindle, the Golomb graph, and the '
        'open {5, 6, 7} window.'
    ),
    'distill_diagram': {
        'analogy_title': 'Hexagonal Tiles & One-Meter Rod',
        'analogy_sub': 'Tiles narrower than 1 unit with matching glazes spaced farther than 1 unit apart',
        'force_a_title': 'Finite Rigid Linkages',
        'force_a_sub': 'Moser (7v, 11e) rules out 3 colors; 2018–2020 graphs (down to 509v) rule out 4',
        'force_b_title': 'Periodic 7-Color Tiling',
        'force_b_sub': 'Rule (i − 2j) mod 7 opens d ∈ (2/√7, 1) ≈ (0.7559, 1.0000) with gap (√7/2) d',
        'threshold_title': 'Open Chromatic Window',
        'threshold_pass': '5 ≤ χ(ℝ²) ≤ 7: lower bound 5 from finite graphs, upper bound 7 from hexagons',
        'threshold_fail': 'Lattice k ≤ 6 hex tilings fail (max ratio √3/2 ≈ 0.8660 < 1)',
    },
    'act2_intuition': (
        'Start with the lower bound. Build a rhombus from two unit equilateral triangles glued along a '
        'shared edge: its short diagonal has length 1 and its long diagonal has length √3. In any proper '
        '3-coloring of this four-vertex rhombus, the two vertices of the shared unit edge take two '
        'distinct colors, forcing both opposite tips of the long diagonal to share the third color. '
        'Now hinge two copies of that rhombus at one common apex O and rotate them apart by angle θ. '
        'Because both long diagonals have length √3, the chord between the two outer tips has length '
        'L_tip(θ) = 2√3 sin(θ / 2). Setting L_tip(θ*) = 1 gives sin(θ* / 2) = 1 / (2√3), so '
        'θ* = 2 arcsin(1 / (2√3)) ≈ 33.5573°. Without that tip-to-tip rod, the 10-edge linkage admits '
        '3 × 2 × 2 = 12 proper 3-colorings, and every single one paints both outer tips the same color '
        'as the apex O. Closing the eleventh unit rod at θ* kills all 12 three-colorings at once, '
        'leaving 0 three-colorings and 384 proper four-colorings.'
    ),
    'act2_deepening': (
        'To see why graph density does not tell the whole story, our verifier builds a second 4-chromatic '
        'unit-distance graph alongside the Moser spindle: the 10-vertex, 18-edge Golomb graph. Place a '
        'center O at the origin, six outer vertices U_k = (cos 60° k, sin 60° k) on the unit circle, and '
        'an inner unit equilateral triangle W_m of circumradius 1/√3 rotated by ψ = arccos(1 / (2√3)) ≈ '
        '73.2213° so that W_0, W_1, and W_2 sit at unit distance from U_0, U_2, and U_4 respectively. '
        'Exhaustive backtracking finds 0 proper 3-colorings and 2,280 proper 4-colorings. Yet while the '
        'Moser spindle has independence number α = 2 (giving fractional floor |V|/α = 7/2 = 3.5 > 3), '
        'the Golomb graph has independence number α = 4 (witness {U_1, U_3, U_5, W_0}, ratio 10/4 = 2.5 < 3) '
        'and still refuses 3 colors. On the upper-bound side, place flat-top regular hexagons of radius '
        'r = d/2 on the 60-degree dual lattice e_1 = r(3/2, √3/2), e_2 = r(0, √3) and assign each tile '
        'half its boundary plus its interior so every point of ℝ² lands in one tile. Coloring cell (i, j) '
        'by (i − 2j) mod 7 puts the nearest matching centers at offsets ±(2, 1), ±(−1, 3), and ±(−3, 2), '
        'at center distance √21 r. Checking all 72 vertex-to-edge pairs in the verifier yields the minimum '
        'polygon-to-polygon gap d_same(d) = √7 r = (√7 / 2) d ≈ 1.3229 d, achieved vertex-to-vertex '
        'between r(1/2, √3/2) and r(5/2, 3√3/2). This beats the conservative circumcircle disk bound '
        '((√21 − 2) / 2) d ≈ 1.2913 d (which requires d > 0.7744) and widens the valid diameter window '
        'to d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), with balanced equal headroom 0.1390 at d_bal = 4 / (2 + √7) '
        '≈ 0.8610. Exhaustive search over all linear periodic lattice k-colorings (ai + bj) mod k of '
        'regular hexagons finds maximum ratio d_same / d_in = 0.5000 for k = 4 and k = 5 and √3 / 2 ≈ '
        '0.8660 for k = 6—every one below 1—showing why seven is the smallest periodic lattice coloring '
        'of regular hexagons that separates unit pairs.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Shrink the Tiles Below 2/√7): Drag tile diameter d from 0.88 down to 0.72. '
            'The same-color gap drops from 1.1641 to 0.9525, slipping below 1.0000 with margin −0.0475 '
            'so Readout 2 flags Same-Color Clash Across Tiles.'
        ),
        (
            'Experiment 2 (Widen the Tiles Past 1.00): Drag d up to 1.04. The cross-tile gap grows to '
            '1.3758, yet each tile\'s own diameter now exceeds 1.0000 (margin −0.0400), so Readout 2 '
            'flags Unit Pair Inside One Tile. Return near d = 0.86 to see the balanced sweet spot '
            '(d_bal = 0.8610, equal headroom 0.1390 on both sides).'
        ),
        (
            'Experiment 3 (Open the Spindle Jaws): Drag the spindle angle θ from 33.56° up to 50.00°. '
            'The tip-to-tip chord widens from 1.0001 to 1.4640, breaking the eleventh unit edge '
            'while keeping all 7 vertices distinct so the remaining 10-edge linkage admits 12 proper 3-colorings.'
        ),
    ],
    'act4_title': 'Act IV — From Seven Vertices to 509 Vertices, and What Remains Open',
    'act4_human_ai': (
        'Small unit-distance graphs can be checked completely by hand or by a short standard-library '
        'script: skills/math/m17/verify_m17_plane_chromatic.py verifies all 11 Moser edge lengths and '
        'all 18 Golomb edge lengths to better than 10⁻¹³, counts every proper 3- and 4-coloring by '
        'backtracking, computes vertex-to-segment distances across the hexagonal lattice, and '
        'checks three planted defects (dropping the eleventh Moser edge, flipping the lattice coloring '
        'sign to (i + 2j) mod 7, and choosing d = 0.72 below 2/√7). Scaling from χ = 4 to χ = 5 '
        'required a much larger search space: de Grey (2018, arXiv:1804.02385) built a 1,581-vertex '
        'graph from rotated copies of Moser spindles and dense distance-1 configurations, Exoo and '
        'Ismailescu (2020, DOI 10.1007/s00454-019-00058-1) gave an independent construction, and '
        'Heule (2018, arXiv:1805.12181) and Parts (2020, arXiv:2010.12665) applied satisfiability '
        'solvers and clausal minimization to shrink 5-chromatic witnesses to 553 and then 509 vertices '
        '(2,442 edges).'
    ),
    'act4_deepening': (
        'It helps to keep two neighboring questions distinct. First, the Fourier linear-programming '
        'framework of de Oliveira Filho and Vallentin (2010, DOI 10.4171/JEMS/236) bounds the upper '
        'density of Lebesgue-measurable sets in ℝ^n avoiding distance 1—connecting directly to the '
        'Cohn–Elkies Fourier linear programs of Folio M.14—and yields lower bounds on the measurable '
        'chromatic number χ_m(ℝ^n) (reported in their abstract for dimensions 3 through 24), which '
        'requires every color class to be measurable rather than arbitrary. Second, in the ordinary '
        'Hadwiger–Nelson problem on ℝ², the open window χ(ℝ²) ∈ {5, 6, 7} still stands: ruling out '
        '5-colorings would require a finite 6-chromatic planar unit-distance graph, while lowering the '
        'ceiling from 7 to 6 would require a non-lattice or non-hexagonal 6-coloring whose color classes '
        'avoid unit distance across every boundary point. Both directions remain open.'
    ),
    'cf_bridge': '',
    'sources': [
        'de Bruijn, N. G., & Erdős, P. (1951). A Colour Problem for Infinite Graphs and a Problem in the Theory of Relations. Indagationes Mathematicae (Proceedings), 54, 371–373. DOI: 10.1016/S1385-7258(51)50053-7.',
        'Moser, L., & Moser, W. (1961). Solutions (Problem 10). Canadian Mathematical Bulletin, 4(2), 187–189. DOI: 10.1017/S0008439500025765.',
        'Soifer, A. (2009). The Mathematical Coloring Book. Springer New York. DOI: 10.1007/978-0-387-74642-5.',
        'de Oliveira Filho, F. M., & Vallentin, F. (2010). Fourier analysis, linear programming, and densities of distance avoiding sets in ℝ^n. Journal of the European Mathematical Society, 12(6), 1417–1428. DOI: 10.4171/JEMS/236.',
        'de Grey, A. D. N. J. (2018). The chromatic number of the plane is at least 5. Preprint, arXiv:1804.02385.',
        'Heule, M. J. H. (2018). Computing Small Unit-Distance Graphs with Chromatic Number 5. Preprint, arXiv:1805.12181.',
        'Exoo, G., & Ismailescu, D. (2020). The Chromatic Number of the Plane is At Least 5: A New Proof. Discrete & Computational Geometry, 64(1), 216–226. DOI: 10.1007/s00454-019-00058-1.',
        'Parts, J. (2020). Graph minimization, focusing on the example of 5-chromatic unit-distance graphs in the plane. Preprint, arXiv:2010.12665.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Moser spindle seven-vertex unit-distance graph beside the 7-color hexagonal tiling window bars">\n'
        '            <text x="34" y="20" font-size="10.5" font-weight="600" fill="currentColor">Moser Spindle (7 Vertices, 11 Unit Edges)</text>\n'
        '            <g stroke="var(--tp-prussian)" stroke-width="1.8" fill="none">\n'
        '              <line data-spindle-edge="1" x1="48.0" y1="110.0" x2="124.7" y2="28.4"/>\n'
        '              <line data-spindle-edge="1" x1="48.0" y1="110.0" x2="157.0" y2="135.6"/>\n'
        '              <line data-spindle-edge="1" x1="124.7" y1="28.4" x2="157.0" y2="135.6"/>\n'
        '              <line data-spindle-edge="1" x1="124.7" y1="28.4" x2="233.7" y2="54.0"/>\n'
        '              <line data-spindle-edge="1" x1="157.0" y1="135.6" x2="233.7" y2="54.0"/>\n'
        '              <line data-spindle-edge="1" x1="48.0" y1="110.0" x2="157.0" y2="84.4"/>\n'
        '              <line data-spindle-edge="1" x1="48.0" y1="110.0" x2="124.7" y2="191.6"/>\n'
        '              <line data-spindle-edge="1" x1="157.0" y1="84.4" x2="124.7" y2="191.6"/>\n'
        '              <line data-spindle-edge="1" x1="157.0" y1="84.4" x2="233.7" y2="166.0"/>\n'
        '              <line data-spindle-edge="1" x1="124.7" y1="191.6" x2="233.7" y2="166.0"/>\n'
        '            </g>\n'
        '            <line data-spindle-edge="1" x1="233.7" y1="54.0" x2="233.7" y2="166.0" stroke="var(--tp-minium)" stroke-width="2.4" stroke-dasharray="5 3"/>\n'
        '            <circle cx="48.0" cy="110.0" r="4.8" fill="var(--tp-minium)"/>\n'
        '            <circle cx="124.7" cy="28.4" r="4.4" fill="var(--tp-prussian)"/>\n'
        '            <circle cx="157.0" cy="135.6" r="4.4" fill="var(--tp-verdigris)"/>\n'
        '            <circle cx="233.7" cy="54.0" r="4.8" fill="var(--tp-minium)"/>\n'
        '            <circle cx="157.0" cy="84.4" r="4.4" fill="var(--tp-prussian)"/>\n'
        '            <circle cx="124.7" cy="191.6" r="4.4" fill="var(--tp-verdigris)"/>\n'
        '            <circle cx="233.7" cy="166.0" r="4.8" fill="var(--tp-sienna)"/>\n'
        '            <text x="242" y="108" font-size="8.2" fill="var(--tp-minium)">11th edge</text>\n'
        '            <text x="242" y="120" font-size="8.2" fill="var(--tp-minium)">θ* = 33.56°</text>\n'
        '            <line x1="336" y1="22" x2="336" y2="190" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="354" y="22" font-size="10.5" font-weight="600" fill="currentColor">Unit Threshold (1.0) vs. Tiling &amp; Chord</text>\n'
        '            <line x1="354" y1="107" x2="652" y2="107" stroke="currentColor" stroke-dasharray="4 3" stroke-opacity="0.75"/>\n'
        '            <text x="648" y="101" text-anchor="end" font-size="8" fill="currentColor">Unit Distance = 1.0000</text>\n'
        '            <rect id="tp-m17-din-bar" x="376" y="115" width="54" height="61" rx="2" fill="var(--tp-prussian)" fill-opacity="0.32" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <rect id="tp-m17-dsame-bar" x="466" y="96" width="54" height="80" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.32" stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '            <rect id="tp-m17-chord-bar" x="556" y="107" width="54" height="69" rx="2" fill="var(--tp-minium)" fill-opacity="0.30" stroke="var(--tp-minium)" stroke-width="1.6"/>\n'
        '            <text id="tp-m17-din-lbl" x="403" y="109" text-anchor="middle" font-size="9" fill="var(--tp-prussian)">0.8800</text>\n'
        '            <text id="tp-m17-dsame-lbl" x="493" y="90" text-anchor="middle" font-size="9" fill="var(--tp-verdigris)">1.1641</text>\n'
        '            <text id="tp-m17-chord-lbl" x="583" y="101" text-anchor="middle" font-size="9" fill="var(--tp-minium)">1.0001</text>\n'
        '            <text x="403" y="190" text-anchor="middle" font-size="8.5" fill="currentColor">d_in (tile)</text>\n'
        '            <text x="493" y="190" text-anchor="middle" font-size="8.5" fill="currentColor">d_same (7-col)</text>\n'
        '            <text x="583" y="190" text-anchor="middle" font-size="8.5" fill="currentColor">L_tip (θ)</text>\n'
        '            <text id="tp-m17-status-lbl" x="34" y="208" font-size="9.5" fill="var(--tp-verdigris)">d = 0.88 · d_same = 1.1641 · Valid 7-Coloring · L_tip = 1.0001</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Diagram-only folio: no photographic plate. Left panel shows the seven-vertex, eleven-edge '
        'Moser spindle with its closing tip-to-tip chord; right panel compares hexagon diameter, '
        'seven-color same-color gap, and spindle chord against the unit-distance threshold.'
    ),
    'caption': (
        'Folio M.17 has no studio plate. Its figure plots the Moser spindle and the live distance '
        'bars computed from the verifier equations.'
    ),
}

DISPATCH = {
    'kicker': 'DISCRETE GEOMETRY DISPATCH · DE GREY 2018 · EXOO & ISMAILESCU 2020 · PARTS 2020',
    'headline': 'Finite Unit-Distance Webs Push the Plane Coloring Floor to Five While Seven Hexagons Hold the Ceiling',
    'body': (
        'Offline backtracking on the 7-vertex Moser spindle (384 four-colorings) and 10-vertex Golomb '
        'graph (2,280 four-colorings) establishes χ ≥ 4, while polygon-to-polygon distance on the '
        '(i − 2j) mod 7 hexagonal tiling opens d ∈ (0.7559, 1.0000) for χ ≤ 7. Cited 2018–2020 '
        'abstracts (down to 509 vertices and 2,442 edges) place the open window at χ(ℝ²) ∈ {5, 6, 7}.'
    ),
}

META_3D = (
    'Hadwiger–Nelson Tiling Gap & Spindle Chord Surface',
    'X: Hexagon Diameter d · Z: Spindle Angle θ · Y: Unit-Distance Separation Margin',
)

ES_TRANSLATION = {
    'title_es': (
        'El número cromático del plano: husos de Moser, mosaicos hexagonales y la ventana abierta {5, 6, 7}'
    ),
    'subtitle_es': (
        'Cómo un mecanismo de siete vértices y once varillas descarta tres colores en el plano, cómo un '
        'mosaico hexagonal periódico de siete colores abre el intervalo de diámetro (2/√7, 1) y cómo '
        'grafos finitos de cinco colores estrechan la pregunta de Hadwiger–Nelson a cinco, seis o siete.'
    ),
    'why_es': (
        'Imagina revestir un patio con losetas hexagonales de cerámica y revisar cada par con una '
        'varilla de latón de un metro. Si cada loseta mide menos de un metro entre sus esquinas más '
        'lejanas y las losetas del mismo color quedan separadas por más de un metro, la varilla no '
        'toca dos puntos iguales.'
    ),
    'bridge_es': (
        'Extiende M.13, M.14, M.15 y M.16: obstrucciones finitas de distancia unidad, mosaicos en red '
        'y cotas combinatorias abiertas.'
    ),
    'plain_es': (
        'En palabras sencillas: imagina asignar un color a cada punto de una hoja plana infinita con '
        'una sola regla. Dos puntos separados por una unidad completa no pueden compartir color. Los '
        'puntos más cercanos pueden coincidir y los más lejanos también; solo esa distancia unidad '
        'produce conflicto. Siete losetas hexagonales más estrechas que una unidad mantienen más lejos '
        'a cada par del mismo color, mientras grafos finitos de distancia unidad elevan el piso a cinco '
        'colores. Eso deja una ventana estrecha de cinco, seis o siete colores. Como las conexiones a '
        'distancia unidad se cruzan libremente por todo el plano, este problema no es un mapa plano '
        'común. Pequeñas estructuras rígidas de triángulos equiláteros exigen más colores, mientras los '
        'mosaicos bien medidos fijan el techo.'
    ),
    'deep_es': (
        'Por compacidad (de Bruijn y Erdős 1951, DOI 10.1016/S1385-7258(51)50053-7), cualquier grafo '
        'finito de distancia unidad en el plano acota por abajo el número cromático χ(ℝ²). El verificador '
        'de este folio reconstruye el huso de Moser de 7 vértices y 11 aristas (Moser y Moser 1961, DOI '
        '10.1017/S0008439500025765) con ángulo θ* = 2 arcsin(1 / (2√3)) ≈ 33.5573° y comprueba por '
        'búsqueda exhaustiva que tiene 0 coloraciones válidas con 3 colores y 384 con 4 colores (α = 2, '
        'razón 7/2 = 3.5); al quitar la undécima arista entre puntas aparecen 12 coloraciones con 3 '
        'colores. También reconstruye el grafo de Golomb de 10 vértices y 18 aristas (ψ = 73.2213°), con '
        '0 coloraciones en 3 colores, 2,280 en 4 colores y α = 4. Para el techo de 7 colores, el mosaico '
        'de hexágonos regulares semiabiertos de diámetro d = 2r coloreado con (i − 2j) mod 7 alcanza una '
        'brecha mínima polígono a polígono d_same = (√7 / 2) d ≈ 1.3229 d, mayor que la cota por discos '
        'circunscritos ((√21 − 2) / 2) d ≈ 1.2913 d, abriendo la ventana d ∈ (2/√7, 1) ≈ (0.7559, 1.0000) '
        'con punto equilibrado en d_bal = 4 / (2 + √7) ≈ 0.8610 (margen 0.1390) y d_same(0.88) = 1.1641. '
        'Ninguna coloración reticular lineal con 4, 5 o 6 colores supera la razón 1 (máximo √3/2 ≈ 0.8660 '
        'en k = 6). Los resúmenes citados de de Grey (2018, 1,581 vértices), Exoo e Ismailescu (2020), '
        'Heule (2018, 553 vértices) y Parts (2020, 509 vértices y 2,442 aristas) sitúan la ventana '
        'abierta en χ(ℝ²) ∈ {5, 6, 7}, separada del problema medible de de Oliveira Filho y Vallentin (2010).'
    ),
    'act1_title_es': (
        'Acto I — Siete puntos unidos por once varillas iguales'
    ),
 'act1_dropcap_es': 'Leo y William Moser dibujaron una pequeña figura de siete puntos unidos por once varillas iguales en 1961, incluida en una breve nota de problemas para el Canadian Mathematical Bulletin. Cada varilla mide una unidad de largo. Intenta pintar los siete puntos con tres crayones de modo que ninguna varilla toque dos colores iguales en sus extremos; verás que te topas con un muro cada vez. Ese pequeño marco forma parte de un rompecabezas mucho más grande sobre cómo pintar cada punto de un plano infinito con la menor cantidad de colores posible, manteniendo separados los pares con distancia unitaria. Siete parches hexagonales repetidos son suficientes para pintar todo el plano sin conflictos. Durante casi seis décadas, los matemáticos supieron que la respuesta estaba entre cuatro, cinco, seis o siete colores. Redes finitas asistidas por computadora han descartado los cuatro colores, pero el número final sigue sin resolverse hoy en día.',
 'act1_body_es': 'El problema pide el número cromático del plano euclidiano, escrito como χ(ℝ²): el menor número de colores necesarios para colorear cada punto de ℝ² de modo que no haya dos puntos a una distancia euclidiana 1 que tengan el mismo color. Alexander Soifer analiza la historia y las variaciones del problema en The Mathematical Coloring Book (2009, DOI 10.1007/978-0-387-74642-5). Un paso fundamental es la compacidad: N. G. de Bruijn y Paul Erdős (1951, DOI 10.1016/S1385-7258(51)50053-7) estudiaron la reducción de grafos infinitos a subgrafos finitos, lo que permite que cualquier grafo finito de distancia unitaria en el plano establezca un límite inferior para χ(ℝ²). Diez años después, Leo y William Moser (1961, DOI 10.1017/S0008439500025765) publicaron su huso (spindle) de siete vértices y once aristas, estableciendo que χ(ℝ²) ≥ 4. Debido a que este análisis leyó registros bibliográficos y resúmenes de preprints en lugar de los PDF completos de las revistas, cada artículo citado se referencia solo por lo que indica su registro o resumen; cada coordenada, conteo de colores y distancia de polígono a continuación fue computada independientemente por el verificador de este folio.',
 'act1_stakes_es': 'Dos hitos explican por qué esta pregunta, que parece elemental, se encuentra junto al Empaquetamiento de Esferas (Folio M.14) y los límites de Ramsey (Folio M.15). Primero, las construcciones finitas saltaron de 4 a 5 colores en 2018: el resumen de Aubrey de Grey (2018, arXiv:1804.02385) reporta una familia de grafos finitos de distancia unitaria en el plano que no son 4-coloreables, con el grafo más pequeño descubierto de 1,581 vértices; además, Geoffrey Exoo y Dan Ismailescu (2020, publicado en línea en 2019, DOI 10.1007/s00454-019-00058-1; arXiv:1805.00157) presentaron una construcción alternativa para cualquier 4-coloreo del plano. Marijn Heule (2018, arXiv:1805.12181) utilizó la minimización de pruebas clausal para computar grafos 5-cromáticos de 553 vértices, y Jaan Parts (2020, arXiv:2010.12665) obtuvo un grafo de 509 vértices y 2,442 aristas. Segundo, incluso con las búsquedas modernas, nadie ha construido un grafo de distancia unitaria 6-cromático ni un 6-coloreo del plano.',
 'pullquote_es': '"Quita una varilla unitaria del huso de siete vértices y aparecerán doce 3-coloreos; cierra esa única cuerda a 33.5573 grados y los doce desaparecen al mismo tiempo".',
 'act2_analogy_es': 'Imagina que recubres un patio con azulejos cerámicos hexagonales vidriados y revisas tu trabajo con una varilla de latón rígida de un metro. Si cada hexágono mide menos de un metro en sus esquinas más anchas, la varilla de latón no puede quedar apoyada con ambos extremos dentro del mismo azulejo. Ahora repite siete colores de vidriado en todo el patio, de modo que cada azulejo esté rodeado por seis vidriados diferentes antes de que vuelva a aparecer su propio tono. Mientras el espacio en el patio entre dos azulejos del mismo vidriado sea mayor a un metro, la varilla de latón no podrá descansar sobre ningún par idéntico en ninguna parte. Aquí es donde termina la analogía: los azulejos cerámicos físicos tienen juntas de cemento y muros finitos en el patio, mientras que el plano matemático asigna un solo color a cada punto límite a través de un espacio infinito.',
 'act2_plain_primer_es': 'Usa los dos deslizadores de abajo para probar ambos lados del corchete. El primer deslizador ajusta el diámetro d del azulejo hexagonal de 0.50 a 1.10 unidades de longitud. La Lectura 1 indica el espacio resultante entre polígonos d_same = (√7 / 2) d entre los hexágonos más cercanos del mismo color, y la Lectura 2 indica el margen de espacio libre más pequeño min(1 − d, d_same − 1), junto con si el 7-coloreo evita conflictos de distancia unitaria. El segundo deslizador abre o cierra el ángulo de la bisagra θ entre los dos rombos unitarios de 60 grados del huso de Moser, de 10.0° a 55.0°, y la Lectura 3 indica la cuerda de punta a punta L_tip(θ) = 2√3 sin(θ / 2) que se cierra a 1.0000 en θ* = 33.5573°. La Lectura 4 es un texto fijo que resume los conteos de backtracking fuera de línea para el huso de Moser, el grafo de Golomb y la ventana abierta {5, 6, 7}.',
 'act2_intuition_es': 'Empieza con el límite inferior. Construye un rombo a partir de dos triángulos equiláteros unitarios pegados por una arista compartida: su diagonal corta tiene longitud 1 y su diagonal larga tiene longitud √3. En cualquier 3-coloreo propio de este rombo de cuatro vértices, los dos vértices de la arista unitaria compartida toman dos colores distintos, lo que obliga a que ambos extremos opuestos de la diagonal larga compartan el tercer color. Ahora, articula dos copias de ese rombo en un vértice común O y rótalos para separarlos por un ángulo θ. Debido a que ambas diagonales largas tienen longitud √3, la cuerda entre los dos extremos exteriores tiene una longitud L_tip(θ) = 2√3 sin(θ / 2). Al establecer L_tip(θ*) = 1, se obtiene sin(θ* / 2) = 1 / (2√3), por lo que θ* = 2 arcsin(1 / (2√3)) ≈ 33.5573°. Sin esa varilla que une los extremos, el mecanismo de 10 aristas admite 3 × 2 × 2 = 12 3-coloreos propios, y cada uno de ellos pinta ambos extremos exteriores del mismo color que el vértice O. Al cerrar la undécima varilla unitaria en θ*, se eliminan los 12 tres-coloreos a la vez, dejando 0 tres-coloreos y 384 cuatro-coloreos propios.',
 'act2_deepening_es': 'Para que veas por qué la densidad de grafos no lo explica todo, nuestro verificador construye un segundo grafo de distancia unitaria 4-cromático junto al husillo de Moser: el grafo de Golomb de 10 vértices y 18 aristas. Coloca un centro O en el origen, seis vértices exteriores U_k = (cos 60° k, sin 60° k) en el círculo unitario, y un triángulo equilátero unitario interno W_m de circunradio 1/√3 rotado por ψ = arccos(1 / (2√3)) ≈ 73.2213°, de modo que W_0, W_1 y W_2 estén a distancia unitaria de U_0, U_2 y U_4 respectivamente. Un backtracking exhaustivo encuentra 0 3-coloreos propios y 2,280 4-coloreos propios. Sin embargo, mientras que el husillo de Moser tiene un número de independencia α = 2 (lo que da un piso fraccionario |V|/α = 7/2 = 3.5 > 3), el grafo de Golomb tiene un número de independencia α = 4 (testigo {U_1, U_3, U_5, W_0}, razón 10/4 = 2.5 < 3) y aun así rechaza los 3 colores. Para el límite superior, coloca hexágonos regulares de tope plano con radio r = d/2 en la red dual de 60 grados e_1 = r(3/2, √3/2), e_2 = r(0, √3) y asigna a cada celda la mitad de su frontera más su interior, para que cada punto de ℝ² caiga en una celda. Colorear la celda (i, j) mediante (i − 2j) mod 7 coloca los centros coincidentes más cercanos en desplazamientos ±(2, 1), ±(−1, 3) y ±(−3, 2), a una distancia entre centros de √21 r. Al revisar los 72 pares vértice-arista en el verificador, se obtiene la brecha mínima polígono a polígono d_same(d) = √7 r = (√7 / 2) d ≈ 1.3229 d, alcanzada vértice a vértice entre r(1/2, √3/2) y r(5/2, 3√3/2). Esto supera el límite conservador del disco del circuncírculo ((√21 − 2) / 2) d ≈ 1.2913 d (que requiere d > 0.7744) y amplía la ventana de diámetro válido a d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), con un margen equilibrado de 0.1390 en d_bal = 4 / (2 + √7) ≈ 0.8610. Una búsqueda exhaustiva sobre todos los coloreos de red lineal periódica k-coloreos (ai + bj) mod k de hexágonos regulares encuentra una razón máxima d_same / d_in = 0.5000 para k = 4 y k = 5, y √3 / 2 ≈ 0.8660 para k = 6 —todos por debajo de 1—, lo que muestra por qué el siete es el coloreo de red periódica más pequeño de hexágonos regulares que separa pares unitarios.',
 'act4_human_ai_es': 'Los grafos de distancia unitaria pequeños se pueden revisar completamente a mano o con un script corto de la librería estándar: skills/math/m17/verify_m17_plane_chromatic.py verifica las 11 longitudes de arista de Moser y las 18 longitudes de arista de Golomb con una precisión mejor que 10⁻¹³, cuenta cada 3- y 4-coloreo propio mediante backtracking, calcula las distancias vértice-segmento a través de la red hexagonal y revisa tres defectos implantados (eliminar la undécima arista de Moser, cambiar el signo del coloreo de la red a (i + 2j) mod 7 y elegir d = 0.72, que está por debajo de 2/√7). Pasar de χ = 4 a χ = 5 requirió un espacio de búsqueda mucho más grande: de Grey (2018, arXiv:1804.02385) construyó un grafo de 1,581 vértices a partir de copias rotadas de husillos de Moser y configuraciones densas de distancia 1; Exoo e Ismailescu (2020, DOI 10.1007/s00454-019-00058-1) presentaron una construcción independiente, y Heule (2018, arXiv:1805.12181) y Parts (2020, arXiv:2010.12665) aplicaron solucionadores de satisfacibilidad y minimización de cláusulas para reducir los testigos 5-cromáticos a 553 y luego a 509 vértices (2,442 aristas).',
 'act4_deepening_es': 'Ayuda mantener distintas estas dos preguntas vecinas. Primero, el marco de programación lineal de Fourier de de Oliveira Filho y Vallentin (2010, DOI 10.4171/JEMS/236) limita la densidad superior de conjuntos medibles de Lebesgue en ℝ^n que evitan la distancia 1 —conectando directamente con los programas lineales de Fourier de Cohn–Elkies del Folio M.14— y produce límites inferiores para el número cromático medible χ_m(ℝ^n) (reportados en su resumen para dimensiones de 3 a 24), lo cual requiere que cada clase de color sea medible en lugar de arbitraria. Segundo, en el problema ordinario de Hadwiger–Nelson en ℝ², la ventana abierta χ(ℝ²) ∈ {5, 6, 7} se mantiene: descartar los 5-coloreos requeriría un grafo de distancia unitaria planar 6-cromático finito, mientras que bajar el techo de 7 a 6 requeriría un 6-coloreo no reticular o no hexagonal cuyas clases de color eviten la distancia unitaria en cada punto de la frontera. Ambas direcciones siguen abiertas.',
 'disc_body_es': 'El backtracking offline en el husillo de Moser de 7 vértices (384 cuatro-coloreos) y el grafo de Golomb de 10 vértices (2,280 cuatro-coloreos) establece que χ ≥ 4, mientras que la distancia polígono a polígono en el mosaico hexagonal (i − 2j) mod 7 abre d ∈ (0.7559, 1.0000) para χ ≤ 7. Los resúmenes citados de 2018–2020 (hasta 509 vértices y 2,442 aristas) sitúan la ventana abierta en χ(ℝ²) ∈ {5, 6, 7}.',
 'steps_es': [
     'Etapa 1 (Compacidad y el piso de cuatro colores, 1951–1961): Colorear cada punto del plano euclidiano infinito sin un par monocromático a distancia uno se reduce a subgrafos finitos a través del teorema de compacidad de de Bruijn y Erdős (1951, DOI 10.1016/S1385-7258(51)50053-7). En el verificador de este folio, el husillo de Moser de siete vértices y once aristas (Moser & Moser 1961, DOI 10.1017/S0008439500025765) se construye a partir de dos rombos unitarios de 60 grados rotados entre sí por θ* = 2 arcsin(1 / (2√3)) ≈ 33.5573°. El backtracking exhaustivo encuentra 0 3-coloreos propios y 384 4-coloreos propios, mientras que eliminar la undécima arista entre extremos permite inmediatamente 12 3-coloreos propios.',
     'Etapa 2 (Comparación de las obstrucciones 4-cromáticas de Moser y Golomb): El verificador del folio también construye el grafo de distancia unitaria de Golomb de diez vértices y dieciocho aristas a partir de un centro, un hexágono unitario regular en el círculo unitario y un triángulo equilátero unitario interno de circunradio 1/√3 rotado por ψ = arccos(1 / (2√3)) ≈ 73.2213°. Una búsqueda exhaustiva cuenta 0 3-coloreos propios y 2,280 4-coloreos propios. Sin embargo, los dos grafos difieren drásticamente en su relación de empaquetamiento: el husillo de Moser tiene un número de independencia α = 2 (razón |V|/α = 7/2 = 3.5), mientras que el grafo de Golomb tiene α = 4 (razón 10/4 = 2.5 < 3) y aun así obliga a usar cuatro colores mediante acoplamiento estructural.',
     'Etapa 3 (El techo hexagonal de siete colores y su ventana de diámetro abierta): Al teselar el plano con hexágonos regulares de tope plano semiabiertos de diámetro d = 2r en la red triangular dual y colorear la celda (i, j) mediante (i − 2j) mod 7, los centros coincidentes más cercanos quedan a una distancia de √21 r. Medir la distancia mínima polígono a polígono entre hexágonos coincidentes da d_same(d) = (√7 / 2) d ≈ 1.3229 d, que es más amplia que el límite inferior del circuncírculo ((√21 − 2) / 2) d ≈ 1.2913 d. Requerir d_in = d < 1 < d_same abre el intervalo d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), equilibrado en d_bal = 4 / (2 + √7) ≈ 0.8610. La búsqueda exhaustiva sobre todos los coloreos de red lineal periódica k-coloreos de hexágonos regulares muestra que d_same / d_in ≤ 0.5000 para k = 4 o 5, y √3 / 2 ≈ 0.8660 para k = 6.',
     'Etapa 4 (Grafos finitos 5-cromáticos y la ventana abierta {5, 6, 7}, 2018–2020): Aubrey de Grey (2018, arXiv:1804.02385) anunció una familia de grafos de distancia unitaria finitos en el plano que no son 4-coloreables, siendo el grafo más pequeño reportado de 1,581 vértices, elevando el límite inferior a cinco. Exoo e Ismailescu (2020, DOI 10.1007/s00454-019-00058-1; preprint arXiv:1805.00157) publicaron una construcción alternativa que muestra que cualquier 4-coloreo del plano contiene un par unitario monocromático. Usando la minimización de pruebas clausal, Heule (2018, arXiv:1805.12181) reportó grafos 5-cromáticos de 553 vértices, y Parts (2020, arXiv:2010.12665) reportó un grafo de 509 vértices y 2,442 aristas. Por separado, de Oliveira Filho y Vallentin (2010, DOI 10.4171/JEMS/236) usaron análisis de Fourier y programación lineal para limitar la densidad superior de conjuntos medibles que evitan la distancia en ℝ^n, un entorno de coloreo medible distinto. Si χ(ℝ²) es igual a 5, 6 o 7 sigue siendo una pregunta abierta.',
 ],
 'rules_es': [
     'Mantén el número cromático ordinario χ(ℝ²) ∈ {5, 6, 7} separado de los límites cromáticos medibles y los programas lineales de densidad, como los de de Oliveira Filho & Vallentin (2010).',
     'Al construir el mosaico hexagonal periódico de 7 colores en la red dual de 60 grados e_1 = r(3/2, √3/2), e_2 = r(0, √3), usa (i − 2j) mod 7 (no (i + 2j) mod 7, que colisiona en el desplazamiento (2, −1)).',
     'Calcula la distancia polígono a polígono d_same = (√7 / 2) d para hexágonos regulares de diámetro d, de modo que la ventana abierta válida sea d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), y nota la asignación de frontera semiabierta.',
     'Verifica cada grafo de distancia unitaria finito revisando todas las longitudes de arista con precisión de máquina y ejecutando un backtracking exhaustivo antes de afirmar que χ ≥ 4, e indica claramente qué conteos de grafos 5-cromáticos más grandes provienen de resúmenes citados y no de computación local.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Reduce las celdas por debajo de 2/√7): Arrastra el diámetro de la celda d de 0.88 hasta 0.72. La brecha del mismo color cae de 1.1641 a 0.9525, bajando de 1.0000 con un margen de −0.0475, por lo que la Lectura 2 marca Conflicto de Mismo Color entre Celdas.',
     'Experimento 2 (Amplía las celdas más allá de 1.00): Arrastra d hasta 1.04. La brecha entre celdas crece a 1.3758, pero el diámetro de cada celda ahora excede 1.0000 (margen −0.0400), por lo que la Lectura 2 marca Par Unitario dentro de una Celda. Regresa a d = 0.86 para ver el punto óptimo equilibrado (d_bal = 0.8610, margen igual de 0.1390 en ambos lados).',
     'Experimento 3 (Abre las mandíbulas del husillo): Arrastra el ángulo del husillo θ de 33.56° hasta 50.00°. La cuerda entre extremos se ensancha de 1.0001 a 1.4640, rompiendo la undécima arista unitaria mientras mantiene los 7 vértices distintos, por lo que el mecanismo restante de 10 aristas admite 12 3-coloreos propios.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Celdas Hexagonales y Varilla de un Metro',
     'analogy_sub': 'Celdas más estrechas que 1 unidad con esmaltes coincidentes espaciados a más de 1 unidad',
     'force_a_title': 'Mecanismos Rígidos Finitos',
     'force_a_sub': 'Moser (7v, 11e) descarta 3 colores; los grafos de 2018–2020 (hasta 509v) descartan 4',
     'force_b_title': 'Mosaico Periódico de 7 Colores',
     'force_b_sub': 'La regla (i − 2j) mod 7 abre d ∈ (2/√7, 1) ≈ (0.7559, 1.0000) con una brecha (√7/2) d',
     'threshold_title': 'Ventana Cromática Abierta',
     'threshold_pass': '5 ≤ χ(ℝ²) ≤ 7: límite inferior 5 por grafos finitos, límite superior 7 por hexágonos',
     'threshold_fail': 'Los mosaicos hex. de red k ≤ 6 fallan (razón máx. √3/2 ≈ 0.8660 < 1)',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.17-A · POR QUÉ LOS HEXÁGONOS SUPERAN A SUS CIRCUNCÍRCULOS',
     'body': 'Sustituir cada hexágono por su disco circunscrito de diámetro d da una brecha conservadora de ((√21 − 2) / 2) d ≈ 1.2913 d y un límite inferior más ajustado de d > 0.7744. Debido a que un hexágono regular cabe dentro de su circuncírculo, medir la separación de vértices polígono a polígono recupera (√7 / 2) d ≈ 1.3229 d y amplía la ventana de diámetro válido hasta d > 2/√7 ≈ 0.7559.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.17-B · NO ES UN PROBLEMA DE COLOREO DE MAPAS PLANARES',
     'body': 'Cuatro colores bastan para cualquier mapa planar de países que comparten fronteras, pero aquí se necesitan cinco o más. La razón es simple: las aristas en el grafo de distancia unitaria conectan cada par de puntos que están a una unidad de distancia y se cruzan libremente en el plano, por lo que el grafo está lejos de ser planar.',
 },
}
