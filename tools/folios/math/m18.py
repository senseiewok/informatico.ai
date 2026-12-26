#!/usr/bin/env python3
"""Folio M.18 (MATH): Distinct Distances in the Plane, Lattice Norms & 3D Rigid-Motion Lifts."""
from __future__ import annotations

import math

SLUG = 'm18'

PILLAR = 'math'

_SCITE = {
    'doi': '10.4007/annals.2015.181.1.2',
    'fetched_on': '2026-12-01',
    'citing_publications': 546,
    'supporting': 10,
    'mentioning': 738,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Guth & Katz, "On the Erdős distinct distances problem in the plane" '
        '(Annals of Mathematics, DOI 10.4007/annals.2015.181.1.2), fetched 2026-12-01 '
        '[observed: Scite ML citation classification, accessed 2026-12-01]: 546 citing publications, with 10 supporting, '
        '738 mentioning, and 0 contrasting classified citation statements, and no retraction notice. Citing publications '
        'and classified citation statements are distinct counts, and describe that paper rather than this folio.'
    ),
}


def _build_h3_svg() -> str:
    """Deterministic SVG markup for the 37-point hexagonal patch H_3 and default M.18 comparison bars."""
    cx0, cy0, scale = 172.0, 108.0, 21.0
    s3_2 = math.sqrt(3.0) / 2.0
    corners = [(3, 0), (0, 3), (-3, 3), (-3, 0), (0, -3), (3, -3)]
    poly_pts = ' '.join(
        f'{cx0 + scale * (a + 0.5 * b):.1f},{cy0 - scale * s3_2 * b:.1f}' for a, b in corners
    )
    circles: list[str] = []
    for a in range(-3, 4):
        for b in range(-3, 4):
            if abs(a + b) > 3:
                continue
            px = cx0 + scale * (a + 0.5 * b)
            py = cy0 - scale * s3_2 * b
            rad_hex = max(abs(a), abs(b), abs(a + b))
            if rad_hex == 0:
                fill, r_px = 'var(--tp-minium)', '4.6'
            elif rad_hex == 3 and (a, b) in corners:
                fill, r_px = 'var(--tp-sienna)', '4.0'
            else:
                fill, r_px = 'var(--tp-prussian)', '3.3'
            circles.append(
                f'              <circle data-h3-node="1" cx="{px:.1f}" cy="{py:.1f}" r="{r_px}" fill="{fill}"/>'
            )
    circle_block = '\n'.join(circles)
    return (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Thirty-seven-point hexagonal Eisenstein lattice patch H_3 beside live distance-count bars comparing square, hexagonal, unclipped rhombus, and unit-prefactor scaling">\n'
        '            <text x="28" y="20" font-size="10.5" font-weight="600" fill="currentColor">Hexagonal Patch H_3 (37 Points, 15 Spans)</text>\n'
        f'            <polygon points="{poly_pts}" fill="var(--tp-verdigris)" fill-opacity="0.08" stroke="var(--tp-verdigris)" stroke-width="1.4" stroke-dasharray="4 3"/>\n'
        '            <g>\n'
        f'{circle_block}\n'
        '            </g>\n'
        '            <line x1="334" y1="22" x2="334" y2="190" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="350" y="20" font-size="10.5" font-weight="600" fill="currentColor">Distinct Spans vs. Unit-Prefactor Curve</text>\n'
        '            <line x1="350" y1="176" x2="656" y2="176" stroke="currentColor" stroke-opacity="0.45"/>\n'
        '            <rect id="tp-m18-sq-bar" x="364" y="124" width="52" height="52" rx="2" fill="var(--tp-prussian)" fill-opacity="0.32" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <rect id="tp-m18-hex-bar" x="438" y="135" width="52" height="41" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.34" stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '            <rect id="tp-m18-rhomb-bar" x="512" y="121" width="52" height="55" rx="2" fill="var(--tp-sienna)" fill-opacity="0.30" stroke="var(--tp-sienna)" stroke-width="1.6"/>\n'
        '            <rect id="tp-m18-gk-bar" x="586" y="148" width="52" height="28" rx="2" fill="var(--tp-minium)" fill-opacity="0.30" stroke="var(--tp-minium)" stroke-width="1.6"/>\n'
        '            <text id="tp-m18-sq-lbl" x="390" y="118" text-anchor="middle" font-size="9" fill="var(--tp-prussian)">19</text>\n'
        '            <text id="tp-m18-hex-lbl" x="464" y="129" text-anchor="middle" font-size="9" fill="var(--tp-verdigris)">15</text>\n'
        '            <text id="tp-m18-rhomb-lbl" x="538" y="115" text-anchor="middle" font-size="9" fill="var(--tp-sienna)">20</text>\n'
        '            <text id="tp-m18-gk-lbl" x="612" y="142" text-anchor="middle" font-size="9" fill="var(--tp-minium)">10.25</text>\n'
        '            <text x="390" y="190" text-anchor="middle" font-size="8.3" fill="currentColor">D_sq (S_m)</text>\n'
        '            <text x="464" y="190" text-anchor="middle" font-size="8.3" fill="currentColor">D_hex (H_R)</text>\n'
        '            <text x="538" y="190" text-anchor="middle" font-size="8.3" fill="currentColor">Rhombus m²</text>\n'
        '            <text x="612" y="190" text-anchor="middle" font-size="8.3" fill="currentColor">n_hex / ln n</text>\n'
        '            <text id="tp-m18-status-lbl" x="28" y="208" font-size="9.5" fill="var(--tp-verdigris)">S_6 (36 pts): 19 spans · H_3 (37 pts): 15 spans · 6×6 rhombus: 20 spans</text>\n'
        '          </svg>'
    )


FOLIO = {
    'folio_id': 'M.18',
    'slug': 'm18',
    'pillar': 'math',
    'category_code': 'M',
    'parent_folios': ['M.11', 'M.14', 'M.16', 'M.17'],
    'lineage_mode': 'CONTINUATION · Extends M.11 Polynomial Partitioning, M.14 Lattice Norms & M.17 Planar Distance Graphs',
    'title': 'Distinct Distances in the Plane: Square vs. Hexagonal Lattices, Rigid-Motion Lifts & the Open Log-Root Gap',
    'subtitle': (
        'How integer norms on square and hexagonal lattices compress pairwise spans, how three-dimensional '
        'rigid-motion lines lift planar distances into space, and why a logarithmic root gap stays open.'
    ),
    'date_published': '2026-12-01',
    'date_redated': '2026-12-01',
    'current_edition': 'REV 1.0',
    'status_badge': 'INCIDENCE GEOMETRY BOUNDS · REV 1.0',
    'primary_kernel': 'skills/math/m18/verify_m18_distinct_distances.py',
    'governing_law': (
        'Ω(n / log n) ≤ g(n) ≤ O(n / √log n) · d_sq² = Δx² + Δy² · '
        'd_hex² = Δa² + Δa Δb + Δb² · D(P) ≥ n²(n − 1)² / Q(P)'
    ),
    'governing_law_latex': r"\Omega\left(\frac{n}{\log n}\right) \le g(n) \le O\left(\frac{n}{\sqrt{\log n}}\right), \\ d_{\mathrm{sq}}^2 = \Delta x^2 + \Delta y^2, \\ d_{\mathrm{hex}}^2 = \Delta a^2 + \Delta a\,\Delta b + \Delta b^2, \\ D(P) \ge \frac{n^2(n - 1)^2}{Q(P)}",
    'colophon': {
        'identifier': 'M.18 · Planar Distinct Distances & 3D Rigid-Motion Line Lifts · REV 1.0',
        'kernels': 'Square Grid S_m · Eisenstein Hexagon H_R · Cauchy–Schwarz Quadruples · Rational 3D SE+(2) Line Lift',
        'benchmarks': (
            'Computed offline: S_6 (36 pts, D_sq = 19, Q = 115,120, CS floor = 14, D√(ln n)/n = 0.9991) · '
            'H_3 (37 pts, D_hex = 15, Q = 175,248, CS floor = 11, D√(ln n)/n = 0.7704, unclipped 6×6 rhombus = 20) · '
            'S_3 3D lift (5,184 quadruples: 968 finite-z rotations + 280 translations = 1,248, 0 false intersections)'
        ),
        'bridge': 'Extends M.11/M.14/M.16/M.17 · Quadratic integer norms, crossing-number incidences and 3D line partitioning',
    },
    'sliders': [
        {
            'label': 'Square Grid Side (m)',
            'min': 2,
            'max': 20,
            'step': 1,
            'value': 6,
            'unit': 'm = ',
        },
        {
            'label': 'Hexagon Lattice Radius (R)',
            'min': 1,
            'max': 10,
            'step': 1,
            'value': 3,
            'unit': 'R = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Two-Circle Intersections and Integer Lattice Ceilings): Pick any two distinct points p_1 and p_2 '
            'from an n-point planar set P with D = D(P) non-zero pairwise distances. Every remaining point lies on one '
            'of D concentric circles around p_1 and one of D concentric circles around p_2, and two distinct circles '
            'meet in at most 2 points, giving n − 2 ≤ 2 D² and the elementary floor D(P) ≥ ⌈√((n − 2)/2)⌉. On the upper '
            'side (Erdős 1946, DOI 10.2307/2305092), the m × m square grid S_m = {0..m − 1}² keeps squared distances '
            'inside integers Δx² + Δy² ≤ 2(m − 1)². At m = 6 (36 points), the 3–4–5 Pythagorean tie 0² + 5² = 3² + 4² = 25 '
            'drops 20 offset pairs to D_sq(6) = 19.'
        ),
        (
            'Stage 2 (Clipped Eisenstein Hexagons vs. Unclipped Rhombi): Replacing the square grid with the 60-degree '
            'triangular lattice (x, y) = (a + b/2, (√3/2) b) turns squared distances into Eisenstein integer norms '
            'Δa² + Δa Δb + Δb². Shape matters as much as lattice angle: an unclipped 6 × 6 sixty-degree rhombus '
            '{0..5}² stretches its obtuse diagonal to 3 × 5² = 75 and yields 20 distinct distances—one worse than S_6. '
            'Clipping to the symmetric hexagonal patch H_R = {|a|, |b|, |a + b| ≤ R} of n_hex = 3R(R + 1) + 1 points '
            'caps the norm at 4R²; at R = 3, H_3 holds 37 points yet determines 15 distinct distances (ratio '
            'D_hex √(ln 37) / 37 = 0.7704 vs. 0.9991 on S_6).'
        ),
        (
            'Stage 3 (Cauchy–Schwarz Quadruples and Crossing-Number Bounds): Writing m_r for the number of ordered '
            'point pairs at distance r > 0 gives ∑ m_r = n(n − 1) and equal-length quadruple count Q(P) = ∑ m_r². '
            'Cauchy–Schwarz yields D(P) ≥ n²(n − 1)² / Q(P), producing integer lower bounds of 14 on S_6 (Q = 115,120) '
            'and 11 on H_3 (Q = 175,248). To bound Q(P) or point-curve incidences on arbitrary point sets, Székely '
            '(1997, DOI 10.1017/S0963548397002976) combined Szemerédi–Trotter incidence geometry (1983, DOI '
            '10.1007/BF02579194) with graph crossing numbers: Euler\'s planar edge ceiling e ≤ 3v − 6 gives '
            'cr(G) ≥ e − 3v + 6, and vertex sampling at p = 4v / e when e ≥ 4v yields cr(G) ≥ e³ / (64 v²).'
        ),
        (
            'Stage 4 (Elekes–Sharir–Guth–Katz 3D Rigid-Motion Line Lifts and the Open Gap): Elekes and Sharir '
            '(2011, DOI 10.1017/S0963548311000137; arXiv:1005.0982) mapped equal-length pairs (p, q) and (p\', q\') to '
            'orientation-preserving planar rigid motions carrying p to p\' and q to q\'. Parameterizing proper rotations '
            'by center (c_x, c_y) and z = cot(θ/2) sends (p, p\') to an affine line ℓ_{p,p\'}(z) in ℝ³. Across all '
            '5,184 ordered pair-quadruples of S_3, this folio\'s rational verifier finds 0 false intersections and '
            'splits all 1,248 equal-length quadruples into 968 finite-z rotations (280 half-turns at z = 0) plus 280 '
            'parallel translations. Guth and Katz (2015, DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105) applied '
            'polynomial ham-sandwich partitioning and Salmon\'s flecnode polynomial on ruled surfaces to reach '
            'g(n) ≥ c n / log n, leaving the √(log n) gap to O(n / √log n) open.'
        ),
    ],
    'readouts': [
        {
            'label': 'Square Grid S_m Distances',
            'value': 'S_6 (36 pts): D_sq = 19 · D_sq √(ln n)/n = 0.9991 · floor ⌈√((n−2)/2)⌉ = 5',
        },
        {
            'label': 'Hexagonal Patch H_R Distances',
            'value': 'H_3 (37 pts): D_hex = 15 · D_hex √(ln n)/n = 0.7704 (unclipped 6×6 rhombus: 20)',
        },
        {
            'label': 'Unit-Prefactor Curves (c = 1 at n_hex)',
            'value': 'c = 1 curves (n = 37): n^(4/5) = 17.9706 · n/ln n = 10.2467 · √(ln n) = 1.9002',
        },
        {
            'label': '3D Lift & Open Window (Fixed Text)',
            'value': 'Fixed Text · S_3 lift: 968 rot. + 280 trans. = 1,248 quads · Ω(n/log n) vs. O(n/√log n)',
        },
    ],
    'spec_plate': {
        'division': 'MODEL PLATE · PLANAR DISTINCT DISTANCES & 3D LINE LIFTS',
        'title': 'Square Grid S_m, Hexagonal Eisenstein Patch H_R & Rational SE+(2) Line Intersections',
        'body': (
            'Offline Python verification (skills/math/m18/verify_m18_distinct_distances.py) recomputes integer '
            'squared-distance sets, Pythagorean collision witnesses, Cauchy–Schwarz quadruple floors, dense-graph '
            'crossing thresholds, and rational Fraction intersections of lifted rigid-motion lines across S_3. '
            'Asymptotic bounds Ω(n / log n) and O(n / √log n) carry unspecified positive constants; Readout 3 '
            'evaluates uncalibrated unit-prefactor (c = 1, natural-log) reference curves.'
        ),
        'meta': (
            'References: Erdős 1946 (DOI 10.2307/2305092) · Szemerédi & Trotter 1983 (DOI 10.1007/BF02579194) · '
            'Székely 1997 (DOI 10.1017/S0963548397002976) · Elekes & Sharir 2011 (DOI 10.1017/S0963548311000137) · '
            'Guth & Katz 2015 (DOI 10.4007/annals.2015.181.1.2)'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE M.18-A · WHY AN UNCLIPPED 60-DEGREE RHOMBUS LOSES TO A SQUARE',
        'body': (
            'Taking 0 ≤ a, b < 6 on the 60-degree basis produces 36 points, matching S_6 in size, yet stretches '
            'the obtuse corner-to-corner span to Δa² + Δa Δb + Δb² = 25 + 25 + 25 = 75 against 2 × 25 = 50 on '
            'the square. That extra reach adds high-norm values and lifts the count to 20 distances, whereas '
            'clipping to the symmetric hexagon |a|, |b|, |a + b| ≤ 3 caps norms at 36 and drops 37 points to 15.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.18-B · PURE TRANSLATIONS SIT AT INFINITE SLOPE IN THE 3D LIFT',
        'body': (
            'The line ℓ_{p,p\'}(z) uses z = cot(θ/2) to record every proper rotation by θ ∈ (0, 2π) carrying '
            'p to p\', including 180-degree half-turns at z = 0 around the midpoint (p + p\')/2. When q − p '
            'equals q\' − p\', the motion is a pure translation (θ → 0, z → ∞): the two lifted lines share the '
            'direction (−Δy/2, Δx/2, 1) and stay parallel in ℝ³ rather than meeting at finite z.'
        ),
    },
    'skill': {
        'filename': 'planar-distinct-distances-SKILL.md',
        'name': 'planar-distinct-distances',
        'description': (
            'AI-agnostic skill for Erdős distinct distances in the plane: integer norms on square grids and '
            'clipped Eisenstein hexagons, Cauchy–Schwarz quadruple bounds, crossing-number density guards, '
            'and rational 3D rigid-motion line lifts.'
        ),
        'rules': [
            'Deduplicate planar lattice distances via integer quadratic forms (Δx² + Δy² on Z² and Δa² + Δa Δb + Δb² on the 60-degree Eisenstein lattice) rather than floating-point square roots.',
            'Clip finite 60-degree lattice samples to the symmetric hexagon H_R = {|a|, |b|, |a + b| ≤ R} (3R(R + 1) + 1 points) rather than an unclipped m × m rhombus, and state plainly that H_R is an upper-bound construction rather than a global minimum.',
            'Enforce the edge-density guard e ≥ 4v before applying the cubic crossing-number bound cr(G) ≥ e³ / (64 v²), falling back to Euler\'s linear floor max(0, e − 3v + 6) on sparser graphs.',
            'Separate unit-prefactor scaling curves (n / ln n and n / √(ln n) with c = 1) from asymptotic Ω and O theorems whose constants are not calibrated on small grids.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-12-01',
            'summary': (
                'REV 1.0 (Published 2026-12-01): Volume VII Mathematics folio on Erdős distinct distances in '
                'the plane, pairing integer norms on square grids and clipped Eisenstein hexagons with '
                'Cauchy–Schwarz quadruple bounds and rational 3D rigid-motion line intersections.'
            ),
            'opus': (
                'Independent verification: all seven cited DOIs resolved on Crossref and Scite on 2026-12-01 '
                'with zero retraction notices; preprint abstracts (arXiv:1005.0982, arXiv:1011.4105, '
                'arXiv:1102.5391) were read and cited strictly for what those abstracts state. All lattice '
                'counts, Pythagorean collisions, crossing guards, and 3D Fraction line intersections are '
                'recomputed offline by skills/math/m18/verify_m18_distinct_distances.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '17 MIN READ',
    'word_count': '4,300 WORDS',
    'scite': _SCITE,
}

LONGFORM_DATA = {
    'reading_time': '17 MIN READ',
    'word_count': '4,300 WORDS',
    'parent_folios': ['M.11', 'M.14', 'M.16', 'M.17'],
    'lineage_mode': 'CONTINUATION · Extends M.11 Polynomial Partitioning, M.14 Lattice Norms & M.17 Planar Distance Graphs',
    'scite': _SCITE,
    'act1_title': (
        'Act I — Counting the distances between dots on a sheet'
    ),
    'act1_dropcap': (
        'Paul Erdős scattered dots across a blank sheet of paper in 1946 and asked how many different '
        'straight-line gap lengths must appear between pairs of dots. Place three dots at the corners of '
        'an equilateral triangle and every pair sits the same distance apart, giving one shared length. '
        'Add a fourth dot anywhere on the flat sheet and that tidy symmetry cracks, forcing at least two '
        'different lengths. Arrange thirty-six dots in a neat six-by-six square pegboard and repeated '
        'right triangles share lengths, leaving nineteen distinct spans. Rearrange thirty-seven dots into '
        'a compact honeycomb patch and even more pairs match, dropping the count to fifteen spans. Tight '
        'lattice order hides surprising ties. More than six decades passed before three-dimensional line '
        'geometry lifted the general floor near the lattice ceiling, leaving a narrow logarithmic gap '
        'open today.'
    ),
    'act1_plain_bridge': (
        'In plain words: mark any collection of dots on a flat tabletop and measure the straight gap between '
        'every pair with a ruler. You want to make the list of distinct ruler readings as short as possible. '
        'Lining the dots up evenly in a single row leaves almost all readings repeated, yet still produces '
        'one fewer length than the number of dots. Packing them into a flat grid does slightly better because '
        'tilted diagonals can match horizontal steps. Thirty-seven pegs in a compact honeycomb patch share '
        'even more lengths than thirty-six pegs on a square grid, leaving fifteen spans instead of nineteen. '
        'No flat arrangement can compress the list much further. Modern geometry converts repeated lengths '
        'into intersecting lines in three-dimensional space, sandwiching the minimum count tightly while '
        'leaving a small logarithmic factor unsettled.'
    ),
    'act1_body': (
        'The planar distinct-distances problem asks for the smallest number of distinct positive Euclidean '
        'lengths determined by any finite set of points in the plane. Paul Erdős introduced the question in '
        '"On Sets of Distances of n Points" (1946, The American Mathematical Monthly, DOI 10.2307/2305092). '
        'He paired an elementary square-root lower bound with the upper bound from an integer square grid, '
        'where squared spans land on sums of two squares and grow like the point count divided by the square '
        'root of its logarithm. Whereas Folio M.17 asked how a single unit length restricts planar colorings, '
        'this problem asks how few distinct lengths can cover every point pair at once. This run read '
        'bibliographic records for Erdős (1946), Szemerédi and Trotter (1983), Székely (1997), and Solymosi '
        'and Vu (2008), along with the preprint abstracts of Elekes and Sharir (arXiv:1005.0982), Guth and '
        'Katz (arXiv:1011.4105), and Kaplan, Matoušek, and Sharir (arXiv:1102.5391), rather than full journal '
        'articles. Each cited work is referenced strictly for its bibliographic topic or what its abstract '
        'states, while every lattice count, quadruple bound, crossing guard, and three-dimensional rational '
        'line intersection below is computed independently by this folio\'s verifier.'
    ),
    'act1_stakes': (
        'Closing the exponent gap between one-half and one took more than six decades of incidence geometry. '
        'Endre Szemerédi and William T. Trotter (1983, DOI 10.1007/BF02579194) bounded point-line incidences '
        'in extremal discrete geometry. László A. Székely (1997, DOI 10.1017/S0963548397002976) then showed '
        'how graph crossing numbers yield concise bounds for Erdős distance problems. György Elekes and Micha '
        'Sharir (2011, DOI 10.1017/S0963548311000137; arXiv:1005.0982) recast planar distinct distances inside '
        'the three-dimensional group of planar rigid motions. Their abstract noted that a quadratic decay bound '
        'on rich rotations would force the distinct-distance count past a constant multiple of the point count '
        'divided by its logarithm. Larry Guth and Nets Hawk Katz (2015, DOI 10.4007/annals.2015.181.1.2; '
        'arXiv:1011.4105) reached that sharp linear-over-logarithmic exponent by combining polynomial '
        'ham-sandwich cell decompositions with George Salmon\'s flecnode polynomial on ruled surfaces.'
    ),
    'pullquote': (
        '"Thirty-seven points clipped to a sixty-degree hexagon need fifteen distances, four fewer than '
        'thirty-six points on a square grid—yet stretching that hexagon into a skewed rhombus jumps to twenty."'
    ),
    'chronology': [
        (
            '1946',
            'Paul Erdős publishes "On Sets of Distances of n Points" in The American Mathematical Monthly '
            '(DOI 10.2307/2305092), posing the planar distinct-distances problem.'
        ),
        (
            '1983–1997',
            'Szemerédi and Trotter (DOI 10.1007/BF02579194) bound extremal planar incidences, and Székely '
            '(DOI 10.1017/S0963548397002976) connects graph crossing numbers to Erdős distance bounds.'
        ),
        (
            '2008–2011',
            'Solymosi and Vu (DOI 10.1007/s00493-008-2099-1) study higher-dimensional bounds, while Elekes '
            'and Sharir (DOI 10.1017/S0963548311000137; arXiv:1005.0982) lift planar distances into space.'
        ),
        (
            '2012–2015',
            'Kaplan, Matoušek, and Sharir (DOI 10.1007/s00454-012-9443-3; arXiv:1102.5391) simplify '
            'polynomial partitioning, and Guth and Katz (DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105) '
            'settle the sharp planar exponent in Annals of Mathematics.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Machinist\'s Dividers on Brass Drill Plates, and Lifted Lines',
    'act2_analogy': (
        'Picture setting machinist\'s steel dividers across brass pins pressed into two shop drill plates: a '
        'square grid plate and a sixty-degree honeycomb plate. Each new gap width earns one fresh notch on a '
        'brass witness strip. Whenever another pair of pins matches an old notch, you add nothing. On the '
        'square plate, a five-step horizontal span matches a tilted three-by-four right triangle on the same '
        'notch. On the honeycomb plate, six-way symmetry and compact hexagonal borders let far more pin pairs '
        'reuse existing notches once you trim off the long skewed corners. Where the picture stops: machined '
        'pins have finite drill tolerances that blur close spans, whereas planar geometry separates arbitrarily '
        'close lengths and leaves a logarithmic gap open as the pin count grows.'
    ),
    'act2_plain_primer': (
        'Use the two sliders below to compare finite lattice patches against uncalibrated reference curves. '
        'The first slider sets the Square Grid Side from two to twenty per edge, and Readout 1 reports the '
        'integer count of distinct square-grid spans, its log-root normalized ratio, and the elementary '
        'two-circle floor. The second slider sets the Hexagon Lattice Radius from one to ten rings around '
        'the center of the sixty-degree honeycomb patch, and Readout 2 reports its distinct span count, its '
        'normalized ratio, and the unclipped sixty-degree rhombus count at the current square side. Readout 3 '
        'evaluates three unit-prefactor natural-logarithm scaling curves at the current hexagonal point count. '
        'Readout 4 is fixed text summarizing the three-dimensional nine-point line-lift decomposition and the '
        'open asymptotic logarithmic gap.'
    ),
    'distill_diagram': {
        'analogy_title': 'Machinist\'s Dividers & Brass Drill Plates',
        'analogy_sub': 'Repeated Pythagorean and 60-degree norms reuse notches on a witness strip',
        'force_a_title': '3D Rigid-Motion Line Lifts',
        'force_a_sub': 'Equal-length segments map to intersecting lines in SE+(2), forcing g(n) ≥ c n / log n',
        'force_b_title': 'Quadratic Integer Lattice Norms',
        'force_b_sub': 'S_6 (36 pts) hits 19 spans; clipped hexagon H_3 (37 pts) drops to 15 via Δa² + ΔaΔb + Δb²',
        'threshold_title': 'Open Logarithmic Gap',
        'threshold_pass': 'Sharp exponent 1 reached: Ω(n / log n) ≤ g(n) ≤ O(n / √log n)',
        'threshold_fail': 'Unclipped 6×6 60° rhombus stretches max d² to 75 and rises to 20 spans',
    },
    'act2_intuition': (
        'Begin with a two-line floor that uses only circle intersections. Suppose an n-point planar set P '
        '(n ≥ 2) determines D = D(P) distinct positive distances, and write g(n) = min_{|P| = n} D(P) for '
        'the planar minimum across all n-point sets. Choose any two distinct points p_1 and p_2 '
        'in P. Every remaining point q in P \\ {p_1, p_2} sits at some distance r_1 from p_1 and r_2 from '
        'p_2, with both radii drawn from the D-element distance list. Because two distinct circles of given '
        'radii centered at p_1 ≠ p_2 intersect in at most 2 points, each of the D² ordered radius pairs '
        '(r_1, r_2) can host at most 2 points of P \\ {p_1, p_2}. Hence n − 2 ≤ 2 D², or '
        'D(P) ≥ ⌈√((n − 2)/2)⌉, giving 5 at n = 36. Now compare that floor with two explicit lattices in '
        'integer arithmetic (skills/math/m18/verify_m18_distinct_distances.py). On the square grid '
        'S_m = {0, …, m − 1}² of n = m² points, every non-zero displacement (Δx, Δy) has integer squared '
        'length d_sq² = Δx² + Δy² ≤ 2(m − 1)². At m = 6 (36 points), there are 20 unordered non-zero offset '
        'pairs (a, b) with 0 ≤ a ≤ b ≤ 5, and the Pythagorean identity 0² + 5² = 3² + 4² = 25 merges two '
        'distinct lattice directions onto distance 5, leaving D_sq(6) = 19 (and D_sq(10) = 50 at n = 100).'
    ),
    'act2_deepening': (
        'Switching from 90-degree squares to the 60-degree triangular basis e_1 = (1, 0), '
        'e_2 = (1/2, √3/2) places lattice points at (a + b/2, (√3/2) b) and turns squared Euclidean '
        'distance into the Eisenstein quadratic form d_hex² = (Δa + Δb/2)² + (3/4) Δb² = Δa² + Δa Δb + Δb². '
        'Here boundary geometry decides whether 60-degree symmetry helps or hurts. If one takes the '
        'unclipped 6 × 6 rhombus {0 ≤ a, b < 6} (36 points), the obtuse diagonal (Δa, Δb) = (5, 5) reaches '
        'd_hex² = 25 + 25 + 25 = 75—fifty percent above S_6\'s maximum 50—and produces 20 distinct '
        'distances, worse than the square grid. Clipping instead to the six-fold symmetric hexagonal patch '
        'H_R = {(a, b) ∈ ℤ² : |a| ≤ R, |b| ≤ R, |a + b| ≤ R} gives n_hex = 3R(R + 1) + 1 points whose '
        'pairwise differences fill H_{2R} with maximum squared norm 4R². At R = 3, H_3 packs 37 points '
        '(one more than S_6) inside maximum d_hex² = 36 and determines 15 distinct distances (at R = 5, '
        'H_5 packs 91 points into 34 distances). Note that H_R is an upper-bound witness, not a known '
        'global minimizer for finite n. To turn multiplicity back into a lower bound, let m_r count '
        'ordered pairs at distance r > 0, so ∑ m_r = n(n − 1) and Q(P) = ∑ m_r² counts ordered '
        'equal-length quadruples (p, q, p\', q\') with ‖p − q‖ = ‖p\' − q\'‖ > 0. By Cauchy–Schwarz, '
        '(∑ m_r)² ≤ D(P) ∑ m_r², giving D(P) ≥ n²(n − 1)² / Q(P): on S_6, Q = 115,120 yields floor 14; '
        'on H_3, higher distance reuse raises Q to 175,248 and lowers the Cauchy–Schwarz floor to 11.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Compare 36 Square Points Against 37 Hexagonal Points): At the default sliders '
            'm = 6 and R = 3, Readout 1 shows S_6 (36 points) with D_sq = 19 (ratio 0.9991), while Readout 2 '
            'shows H_3 (37 points) with D_hex = 15 (ratio 0.7704) beside 20 for the unclipped 6 × 6 rhombus.'
        ),
        (
            'Experiment 2 (Watch First Pythagorean Collisions Appear and Grow): Drag m down to 5 (25 points, '
            'D_sq = 14, no a² + b² ties in 0 ≤ a ≤ b ≤ 4) and then up to 10 (100 points, D_sq = 50, '
            'normalized ratio 1.0730) to see integer norm collisions accumulate.'
        ),
        (
            'Experiment 3 (Scale the Hexagonal Patch to R = 5 and R = 10): Drag R from 3 to 5 (91 points, '
            'D_hex = 34, ratio 0.7935) and R = 10 (331 points, D_hex = 109, ratio 0.7932), watching '
            'Readout 3\'s unit-prefactor curve √(ln n) creep slowly from 1.9002 to 2.4088.'
        ),
    ],
    'act4_title': 'Act IV — Crossing Numbers, Rational 3D Rigid-Motion Lines, and What Remains Open',
    'act4_human_ai': (
        'Before lifting the problem out of the plane, planar graph crossings already push the exponent '
        'well past 1/2. For any simple planar graph with v ≥ 3 vertices and e edges, Euler\'s formula '
        'gives e ≤ 3v − 6, so any drawing in ℝ² has at least e − 3v + 6 crossings. Sampling each vertex '
        'independently with probability p ∈ (0, 1] scales expected vertices by p v, edges by p² e, and '
        'four-vertex crossings by p⁴ cr(G), giving p⁴ cr(G) ≥ p² e − 3 p v. Whenever the edge-density '
        'guard e ≥ 4v holds, setting p = 4v / e ∈ (0, 1] yields cr(G) ≥ e³ / (64 v²)—for example, '
        '267.93 on K_20 (v = 20, e = 190) against Euler\'s linear floor of 136, whereas applying '
        'e³ / (64 v²) blindly below e = 4v fails on planar K_4 (v = 4, e = 6, cr = 0), one of the three '
        'planted defects tested by skills/math/m18/verify_m18_distinct_distances.py. To climb from '
        'crossing-number exponents to exponent 1, Elekes and Sharir (2011, DOI 10.1017/S0963548311000137; '
        'arXiv:1005.0982) observed that every equal-length ordered quadruple (p, q, p\', q\') with '
        '‖p − q‖ = ‖p\' − q\'‖ > 0 corresponds to a unique orientation-preserving rigid motion in SE⁺(2) '
        'carrying p to p\' and q to q\'. Parameterizing proper rotations around center (c_x, c_y) by '
        'z = cot(θ/2) sends all rotations mapping a to b onto the rational affine line '
        'ℓ_{a,b}(z) = ((a_x + b_x)/2 − ((b_y − a_y)/2) z, (a_y + b_y)/2 + ((b_x − a_x)/2) z, z) in ℝ³. '
        'Using Python\'s rational Fraction type across all 72 × 72 = 5,184 ordered pair-quadruples of '
        'S_3 (9 points), this folio\'s verifier finds 0 intersections among all 3,936 unequal-length '
        'quadruples and splits all Q(S_3) = 1,248 equal-length quadruples cleanly into 968 finite-z '
        'rotations (including 280 half-turns at z = 0) plus 280 parallel translations at z = ∞.'
    ),
    'act4_deepening': (
        'In Guth and Katz\'s abstract (2015, DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105), bounding '
        'those three-dimensional point-line incidences required two distinct algebraic tools that echoed '
        'across discrete geometry (see Kaplan, Matoušek, and Sharir 2012, DOI 10.1007/s00454-012-9443-3; '
        'arXiv:1102.5391, and Folio M.11): polynomial ham-sandwich cell decompositions to control points '
        'hit by k ≥ 3 lines, and George Salmon\'s flecnode polynomial to control points hit by two lines '
        'via the geometry of ruled surfaces. That argument settled the exponent in ℝ² at 1, sandwiching '
        'g(n) between c_1 n / log n and C_2 n / √log n. Yet two major questions remain open. In the plane, '
        'nobody knows whether g(n) grows like n / √log n (matching square and Eisenstein lattices), like '
        'n / log n, or at an intermediate logarithmic power—a multiplicative gap of order √(log n). And '
        'in higher dimensions ℝ^d (d ≥ 3), where József Solymosi and Van H. Vu (2008, DOI '
        '10.1007/s00493-008-2099-1) obtained near-optimal incidence bounds, even the exact polynomial '
        'exponent matching the d-dimensional integer lattice ceiling O(n^(2/d)) remains open.'
    ),
    'cf_bridge': '',
    'sources': [
        'Erdős, P. (1946). On Sets of Distances of n Points. The American Mathematical Monthly, 53(5), 248–250. DOI: 10.2307/2305092.',
        'Szemerédi, E., & Trotter, W. T. (1983). Extremal problems in discrete geometry. Combinatorica, 3(3–4), 381–392. DOI: 10.1007/BF02579194.',
        'Székely, L. A. (1997). Crossing Numbers and Hard Erdős Problems in Discrete Geometry. Combinatorics, Probability and Computing, 6(3), 353–358. DOI: 10.1017/S0963548397002976.',
        'Solymosi, J., & Vu, V. H. (2008). Near optimal bounds for the Erdős distinct distances problem in high dimensions. Combinatorica, 28(1), 113–125. DOI: 10.1007/s00493-008-2099-1.',
        'Elekes, G., & Sharir, M. (2011). Incidences in Three Dimensions and Distinct Distances in the Plane. Combinatorics, Probability and Computing, 20(4), 571–608. DOI: 10.1017/S0963548311000137. Preprint: arXiv:1005.0982.',
        'Kaplan, H., Matoušek, J., & Sharir, M. (2012). Simple Proofs of Classical Theorems in Discrete Geometry via the Guth–Katz Polynomial Partitioning Technique. Discrete & Computational Geometry, 48(3), 499–517. DOI: 10.1007/s00454-012-9443-3. Preprint: arXiv:1102.5391.',
        'Guth, L., & Katz, N. H. (2015). On the Erdős distinct distances problem in the plane. Annals of Mathematics, 181(1), 155–190. DOI: 10.4007/annals.2015.181.1.2. Preprint: arXiv:1011.4105.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': _build_h3_svg(),
}

PLATE_CAPTION = {
    'alt': (
        'Diagram-only folio: no photographic plate. Left panel plots the thirty-seven-point sixty-degree '
        'hexagonal Eisenstein lattice patch H_3; right panel compares square, hexagonal, unclipped '
        'rhombus, and unit-prefactor reference bars.'
    ),
    'caption': (
        'Folio M.18 has no studio plate. Its figure plots the thirty-seven-point Eisenstein hexagon H_3 '
        'beside live distance-count bars computed from the verifier equations.'
    ),
}

DISPATCH = {
    'kicker': 'INCIDENCE GEOMETRY DISPATCH · ERDŐS 1946 · ELEKES & SHARIR 2011 · GUTH & KATZ 2015',
    'headline': 'Hexagonal Norms Hold 37 Points to 15 Distances While 3D Rigid-Motion Lines Lift the General Floor',
    'body': (
        'Integer norm enumeration gives 19 distances on S_6 (36 points) and 15 on the clipped Eisenstein '
        'hexagon H_3 (37 points, vs. 20 on an unclipped 6×6 rhombus), while rational 3D line lifting on '
        'S_3 decomposes all 1,248 equal-length quadruples into 968 rotations plus 280 translations alongside '
        'the open gap between Ω(n / log n) and O(n / √log n).'
    ),
}

META_3D = (
    'Planar Lattice Distance Multiplicity & 3D Rigid-Motion Lift Surface',
    'X: Square Grid Side m · Z: Hexagonal Radius R · Y: Normalized Distance Ratio D √(ln n) / n',
)

ES_TRANSLATION = {
    'title_es': (
        'Distancias distintas en el plano: redes cuadradas y hexagonales, líneas en 3D y la brecha logarítmica'
    ),
    'subtitle_es': (
        'Cómo las normas enteras en redes cuadradas y hexagonales de sesenta grados comprimen las distancias '
        'entre pares, cómo las cuádruplas de Cauchy–Schwarz y los movimientos rígidos levantan el problema '
        'al espacio y por qué sigue abierta una raíz logarítmica.'
    ),
    'why_es': (
        'Imagina abrir un compás de puntas de acero sobre dos placas perforadas con clavijas de latón: una '
        'cuadrícula cuadrada y una placa en panal a sesenta grados. Al recortar las esquinas obtusas en un '
        'hexágono compacto, treinta y siete clavijas generan menos aberturas distintas que treinta y seis en cuadrado.'
    ),
    'bridge_es': (
        'Extiende M.11, M.14, M.16 y M.17: formas cuadráticas enteras, cruces de grafos y partición polinomial '
        'de líneas en tres dimensiones.'
    ),
    'plain_es': (
        'En palabras sencillas: marquen varios puntos sobre una mesa plana y midan con una regla el tramo '
        'recto entre cada par. Buscamos que la lista de medidas distintas sea lo más corta posible. Alinear '
        'los puntos en una sola fila repite muchas medidas, pero aún deja una distancia menos que el total '
        'de puntos. Acomodarlos en una rejilla plana reduce más la lista porque las diagonales inclinadas '
        'coinciden con pasos rectos. Treinta y siete clavijas en un parche de panal repiten más distancias '
        'que treinta y seis clavijas en una cuadrícula cuadrada, dejando quince tramos en vez de diecinueve. '
        'Ningún arreglo plano logra encoger mucho más ese conteo. La geometría moderna traduce las distancias '
        'repetidas en rectas que se cruzan en tres dimensiones, acotando el mínimo salvo un pequeño factor '
        'logarítmico aún abierto.'
    ),
    'deep_es': (
        'Dos círculos distintos se cortan a lo sumo en 2 puntos, lo que da el piso elemental '
        'D(P) ≥ ⌈√((n − 2)/2)⌉ para cualquier conjunto plano de n ≥ 2 puntos. En la cuadrícula cuadrada '
        'S_m = {0..m − 1}² (Erdős 1946, DOI 10.2307/2305092), las distancias al cuadrado son enteros '
        'Δx² + Δy²: en m = 6 (36 puntos), la identidad pitagórica 0² + 5² = 3² + 4² = 25 reduce 20 pares a '
        'D_sq(6) = 19 (razón D_sq √(ln 36) / 36 = 0.9991). En la red triangular de 60° con norma de '
        'Eisenstein Δa² + Δa Δb + Δb², un rombo sin recortar de 6 × 6 estira la diagonal obtusa hasta 75 y '
        'sube a 20 distancias, mientras que el hexágono simétrico H_3 = {|a|, |b|, |a + b| ≤ 3} aloja 37 '
        'puntos en solo 15 distancias (razón 0.7704). Por Cauchy–Schwarz, D(P) ≥ n²(n − 1)² / Q(P) arroja '
        'pisos enteros de 14 en S_6 (Q = 115,120) y 11 en H_3 (Q = 175,248). El verificador '
        'skills/math/m18/verify_m18_distinct_distances.py también comprueba la guarda de densidad e ≥ 4v en '
        'la cota de cruces cr(G) ≥ e³ / (64 v²) (Székely 1997, DOI 10.1017/S0963548397002976) y usa '
        'aritmética racional Fraction sobre las 5,184 cuádruplas de S_3 para descomponer las 1,248 cuádruplas '
        'de igual longitud en 968 rotaciones finitas (280 medias vueltas en z = 0) más 280 traslaciones '
        'paralelas (Elekes y Sharir 2011, arXiv:1005.0982), junto a la cota g(n) ≥ c n / log n de Guth y '
        'Katz (2015, DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105) y la brecha abierta √(log n).'
    ),
    'act1_title_es': (
        'Acto I — Contar las distancias entre puntos en una hoja'
    ),
 'act1_dropcap_es': 'Paul Erdős esparció puntos sobre una hoja de papel en blanco en 1946 y preguntó cuántas longitudes distintas de intervalos en línea recta debían aparecer entre pares de puntos. Si colocas tres puntos en las esquinas de un triángulo equilátero, cada par queda a la misma distancia, resultando en una sola longitud compartida. Agrega un cuarto punto en cualquier lugar de la hoja plana y esa simetría perfecta se rompe, obligando a que existan al menos dos longitudes distintas. Organiza treinta y seis puntos en un tablero cuadrado de clavijas de seis por seis y los triángulos rectángulos repetidos comparten longitudes, dejando diecinueve tramos distintos. Reorganiza treinta y siete puntos en un parche compacto de panal y aún más pares coinciden, bajando la cuenta a quince tramos. El orden cerrado de la red oculta coincidencias sorprendentes. Pasaron más de seis décadas antes de que la geometría de líneas tridimensionales elevara el piso general cerca del techo de la red, dejando hoy una estrecha brecha logarítmica abierta.',
 'act1_body_es': 'El problema de las distancias distintas en el plano busca el menor número de longitudes euclidianas positivas y distintas determinadas por cualquier conjunto finito de puntos en el plano. Paul Erdős introdujo la pregunta en "On Sets of Distances of n Points" (1946, The American Mathematical Monthly, DOI 10.2307/2305092). Él combinó un límite inferior elemental de raíz cuadrada con el límite superior de una rejilla cuadrada de enteros, donde los tramos al cuadrado resultan en sumas de dos cuadrados y crecen como la cantidad de puntos dividida por la raíz cuadrada de su logaritmo. Mientras que el Folio M.17 preguntaba cómo una sola longitud unitaria restringe las coloraciones planas, este problema pregunta cuántas longitudes distintas pueden cubrir todos los pares de puntos a la vez. Esta ejecución leyó registros bibliográficos de Erdős (1946), Szemerédi y Trotter (1983), Székely (1997), y Solymosi y Vu (2008), junto con los resúmenes de preprints de Elekes y Sharir (arXiv:1005.0982), Guth y Katz (arXiv:1011.4105), y Kaplan, Matoušek y Sharir (arXiv:1102.5391), en lugar de los artículos completos de las revistas. Cada trabajo citado se referencia estrictamente por su tema bibliográfico o lo que indica su resumen, mientras que cada conteo de red, límite cuádruple, guardia de cruce e intersección de líneas racionales tridimensionales a continuación es computado independientemente por el verificador de este folio.',
 'act1_stakes_es': 'Cerrar la brecha del exponente entre un medio y uno tomó más de seis décadas de geometría de incidencias. Endre Szemerédi y William T. Trotter (1983, DOI 10.1007/BF02579194) limitaron las incidencias punto-línea en la geometría discreta extremal. Después, László A. Székely (1997, DOI 10.1017/S0963548397002976) mostró cómo los números de cruce de grafos generan límites concisos para los problemas de distancia de Erdős. György Elekes y Micha Sharir (2011, DOI 10.1017/S0963548311000137; arXiv:1005.0982) reformularon las distancias distintas planas dentro del grupo tridimensional de movimientos rígidos planos. Su resumen señaló que un límite de decaimiento cuadrático en las rotaciones ricas obligaría a que el conteo de distancias distintas superara un múltiplo constante de la cantidad de puntos dividida por su logaritmo. Larry Guth y Nets Hawk Katz (2015, DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105) alcanzaron ese exponente lineal sobre logarítmico preciso combinando descomposiciones de celdas polinomiales de sándwich de jamón con el polinomio de flecnodo de George Salmon en superficies regladas.',
 'pullquote_es': '"Treinta y siete puntos recortados en un hexágono de sesenta grados requieren quince distancias, cuatro menos que treinta y seis puntos en una rejilla cuadrada; sin embargo, al estirar ese hexágono hasta convertirlo en un rombo oblicuo, la cifra sube a veinte."',
 'act2_analogy_es': 'Imagina que colocas un compás de acero de maquinista sobre pernos de latón insertados en dos placas de perforación de taller: una placa de rejilla cuadrada y una placa de panal de sesenta grados. Cada ancho de intervalo nuevo gana una muesca fresca en una tira de testigo de latón. Siempre que otro par de pernos coincida con una muesca antigua, no agregas nada. En la placa cuadrada, un tramo horizontal de cinco pasos coincide con un triángulo rectángulo inclinado de tres por cuatro en la misma muesca. En la placa de panal, la simetría de seis vías y los bordes hexagonales compactos permiten que muchos más pares de pernos reutilicen las muescas existentes una vez que recortas las esquinas largas y oblicuas. Aquí termina la analogía: los pernos maquinados tienen tolerancias de perforación finitas que desdibujan los tramos cercanos, mientras que la geometría plana separa longitudes arbitrariamente cercanas y deja una brecha logarítmica abierta a medida que crece la cantidad de pernos.',
 'act2_plain_primer_es': 'Usa los dos deslizadores de abajo para comparar parches de redes finitas frente a curvas de referencia no calibradas. El primer deslizador ajusta el Lado de la Rejilla Cuadrada de dos a veinte por borde, y la Lectura 1 reporta el conteo entero de tramos distintos de la rejilla cuadrada, su razón normalizada de raíz logarítmica y el piso elemental de dos círculos. El segundo deslizador ajusta el Radio de la Red Hexagonal de uno a diez anillos alrededor del centro del parche de panal de sesenta grados, y la Lectura 2 reporta su conteo de tramos distintos, su razón normalizada y el conteo del rombo de sesenta grados sin recortar para el lado cuadrado actual. La Lectura 3 evalúa tres curvas de escalamiento de logaritmo natural con prefactor unitario para la cantidad actual de puntos hexagonales. La Lectura 4 es un texto fijo que resume la descomposición de elevación de línea de nueve puntos tridimensional y la brecha logarítmica asintótica abierta.',
 'act2_intuition_es': 'Empieza con un piso de dos líneas que use solo intersecciones de círculos. Supón que un conjunto planar de n puntos P (n ≥ 2) determina D = D(P) distancias positivas distintas, y escribe g(n) = min_{|P| = n} D(P) para el mínimo planar entre todos los conjuntos de n puntos. Elige dos puntos distintos cualesquiera, p_1 y p_2, en P. Cada punto restante q en P \\ {p_1, p_2} se ubica a una distancia r_1 de p_1 y r_2 de p_2, donde ambos radios provienen de la lista de distancias de D elementos. Debido a que dos círculos distintos de radios dados centrados en p_1 ≠ p_2 se intersectan en máximo 2 puntos, cada uno de los pares de radios ordenados (r_1, r_2) de D² puede albergar máximo 2 puntos de P \\ {p_1, p_2}. Por lo tanto, n − 2 ≤ 2 D², o D(P) ≥ ⌈√((n − 2)/2)⌉, lo que da 5 cuando n = 36. Ahora compara ese límite inferior con dos redes explícitas en aritmética de enteros (skills/math/m18/verify_m18_distinct_distances.py). En la rejilla cuadrada S_m = {0, …, m − 1}² de n = m² puntos, cada desplazamiento distinto de cero (Δx, Δy) tiene una longitud cuadrada entera d_sq² = Δx² + Δy² ≤ 2(m − 1)². Para m = 6 (36 puntos), hay 20 pares de desplazamiento no ordenados y distintos de cero (a, b) con 0 ≤ a ≤ b ≤ 5, y la identidad pitagórica 0² + 5² = 3² + 4² = 25 fusiona dos direcciones de red distintas en la distancia 5, dejando D_sq(6) = 19 (y D_sq(10) = 50 para n = 100).',
 'act2_deepening_es': "Al cambiar de los cuadrados de 90 grados a la base triangular de 60 grados e_1 = (1, 0), e_2 = (1/2, √3/2), los puntos de la red se ubican en (a + b/2, (√3/2) b) y la distancia euclidiana cuadrada se convierte en la forma cuadrática de Eisenstein d_hex² = (Δa + Δb/2)² + (3/4) Δb² = Δa² + Δa Δb + Δb². Aquí, la geometría de la frontera decide si la simetría de 60 grados ayuda o perjudica. Si tomas el rombo de 6 × 6 sin recortar {0 ≤ a, b < 6} (36 puntos), la diagonal obtusa (Δa, Δb) = (5, 5) alcanza d_hex² = 25 + 25 + 25 = 75 —un cincuenta por ciento más que el máximo de 50 de S_6— y produce 20 distancias distintas, un resultado peor que el de la rejilla cuadrada. Si en su lugar recortas a la zona hexagonal simétrica de seis pliegues H_R = {(a, b) ∈ ℤ² : |a| ≤ R, |b| ≤ R, |a + b| ≤ R}, obtienes n_hex = 3R(R + 1) + 1 puntos cuyas diferencias por pares llenan H_{2R} con una norma cuadrada máxima de 4R². Para R = 3, H_3 agrupa 37 puntos (uno más que S_6) dentro de un d_hex² máximo = 36 y determina 15 distancias distintas (para R = 5, H_5 agrupa 91 puntos en 34 distancias). Nota que H_R es un testigo de límite superior, no un minimizador global conocido para n finito. Para convertir la multiplicidad nuevamente en un límite inferior, deja que m_r cuente los pares ordenados a distancia r > 0, de modo que ∑ m_r = n(n − 1) y Q(P) = ∑ m_r² cuente los cuádruplos ordenados de igual longitud (p, q, p', q') con ‖p − q‖ = ‖p' − q'‖ > 0. Por Cauchy–Schwarz, (∑ m_r)² ≤ D(P) ∑ m_r², lo que da D(P) ≥ n²(n − 1)² / Q(P): en S_6, Q = 115,120 produce un límite inferior de 14; en H_3, la mayor reutilización de distancias eleva Q a 175,248 y baja el límite de Cauchy–Schwarz a 11.",
 'act4_human_ai_es': "Antes de sacar el problema del plano, los cruces de grafos planares ya empujan el exponente mucho más allá de 1/2. Para cualquier grafo planar simple con v ≥ 3 vértices y e aristas, la fórmula de Euler indica que e ≤ 3v − 6, por lo que cualquier dibujo en ℝ² tiene al menos e − 3v + 6 cruces. El muestreo de cada vértice independientemente con probabilidad p ∈ (0, 1] escala los vértices esperados por p v, las aristas por p² e, y los cruces de cuatro vértices por p⁴ cr(G), resultando en p⁴ cr(G) ≥ p² e − 3 p v. Siempre que se cumpla el resguardo de densidad de aristas e ≥ 4v, establecer p = 4v / e ∈ (0, 1] produce cr(G) ≥ e³ / (64 v²) —por ejemplo, 267.93 en K_20 (v = 20, e = 190) frente al límite lineal de Euler de 136, mientras que aplicar e³ / (64 v²) a ciegas por debajo de e = 4v falla en el K_4 planar (v = 4, e = 6, cr = 0), uno de los tres defectos implantados probados por skills/math/m18/verify_m18_distinct_distances.py. Para subir de los exponentes del número de cruces al exponente 1, Elekes y Sharir (2011, DOI 10.1017/S0963548311000137; arXiv:1005.0982) observaron que cada cuádruplo ordenado de igual longitud (p, q, p', q') con ‖p − q‖ = ‖p' − q'‖ > 0 corresponde a un movimiento rígido único que preserva la orientación en SE⁺(2) que lleva p a p' y q a q'. La parametrización de las rotaciones propias alrededor del centro (c_x, c_y) mediante z = cot(θ/2) envía todas las rotaciones que mapean a en b hacia la recta afín racional ℓ_{a,b}(z) = ((a_x + b_x)/2 − ((b_y − a_y)/2) z, (a_y + b_y)/2 + ((b_x − a_x)/2) z, z) en ℝ³. Usando el tipo Fraction racional de Python en todos los 72 × 72 = 5,184 cuádruplos de pares ordenados de S_3 (9 puntos), el verificador de este folio encuentra 0 intersecciones entre todos los 3,936 cuádruplos de longitud desigual y divide todos los Q(S_3) = 1,248 cuádruplos de igual longitud limpiamente en 968 rotaciones de z finito (incluyendo 280 medias vueltas en z = 0) más 280 traslaciones paralelas en z = ∞.",
 'act4_deepening_es': 'En el resumen de Guth y Katz (2015, DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105), acotar esas incidencias punto-recta tridimensionales requirió dos herramientas algebraicas distintas que resonaron en la geometría discreta (ver Kaplan, Matoušek y Sharir 2012, DOI 10.1007/s00454-012-9443-3; arXiv:1102.5391, y Folio M.11): descomposiciones de celdas de sándwich de jamón polinómicas para controlar los puntos tocados por k ≥ 3 rectas, y el polinomio de flecnodo de George Salmon para controlar los puntos tocados por dos rectas mediante la geometría de superficies regladas. Ese argumento fijó el exponente en ℝ² en 1, situando g(n) entre c_1 n / log n y C_2 n / √log n. Sin embargo, quedan dos preguntas importantes abiertas. En el plano, nadie sabe si g(n) crece como n / √log n (coincidiendo con las redes cuadradas y de Eisenstein), como n / log n, o con una potencia logarítmica intermedia —una brecha multiplicativa del orden de √(log n)—. Y en dimensiones superiores ℝ^d (d ≥ 3), donde József Solymosi y Van H. Vu (2008, DOI 10.1007/s00493-008-2099-1) obtuvieron límites de incidencia casi óptimos, incluso el exponente polinómico exacto que coincide con el techo de la red entera d-dimensional O(n^(2/d)) sigue abierto.',
 'disc_body_es': 'La enumeración de normas enteras produce 19 distancias en S_6 (36 puntos) y 15 en el hexágono de Eisenstein recortado H_3 (37 puntos, frente a 20 en un rombo de 6×6 sin recortar), mientras que el levantamiento racional a rectas 3D en S_3 descompone todos los 1,248 cuádruplos de igual longitud en 968 rotaciones más 280 traslaciones, junto con la brecha abierta entre Ω(n / log n) y O(n / √log n).',
 'steps_es': [
     'Etapa 1 (Intersecciones de dos círculos y techos de redes enteras): Elige dos puntos distintos cualesquiera p_1 y p_2 de un conjunto planar de n puntos P con D = D(P) distancias por pares distintas de cero. Cada punto restante se encuentra en uno de los D círculos concéntricos alrededor de p_1 y en uno de los D círculos concéntricos alrededor de p_2, y dos círculos distintos se encuentran en máximo 2 puntos, lo que da n − 2 ≤ 2 D² y el límite inferior elemental D(P) ≥ ⌈√((n − 2)/2)⌉. En el lado superior (Erdős 1946, DOI 10.2307/2305092), la rejilla cuadrada m × m S_m = {0..m − 1}² mantiene las distancias cuadradas dentro de los enteros Δx² + Δy² ≤ 2(m − 1)². Para m = 6 (36 puntos), el empate pitagórico 3–4–5 0² + 5² = 3² + 4² = 25 reduce 20 pares de desplazamiento a D_sq(6) = 19.',
     'Etapa 2 (Hexágonos de Eisenstein recortados frente a rombos sin recortar): Sustituye la rejilla cuadrada por la red triangular de 60 grados (x, y) = (a + b/2, (√3/2) b), lo que convierte las distancias cuadradas en normas enteras de Eisenstein Δa² + Δa Δb + Δb². La forma importa tanto como el ángulo de la red: un rombo de sesenta grados de 6 × 6 sin recortar {0..5}² extiende su diagonal obtusa a 3 × 5² = 75 y produce 20 distancias distintas, una más que S_6. Recortar a la zona hexagonal simétrica H_R = {|a|, |b|, |a + b| ≤ R} de n_hex = 3R(R + 1) + 1 puntos limita la norma a 4R²; para R = 3, H_3 contiene 37 puntos pero determina 15 distancias distintas (relación D_hex √(ln 37) / 37 = 0.7704 frente a 0.9991 en S_6).',
     'Etapa 3 (Cuádruplos de Cauchy–Schwarz y límites del número de cruces): Define m_r como el número de pares de puntos ordenados a distancia r > 0, lo que da ∑ m_r = n(n − 1) y el conteo de cuádruplos de igual longitud Q(P) = ∑ m_r². Cauchy–Schwarz produce D(P) ≥ n²(n − 1)² / Q(P), generando límites inferiores enteros de 14 en S_6 (Q = 115,120) y 11 en H_3 (Q = 175,248). Para acotar Q(P) o las incidencias punto-curva en conjuntos de puntos arbitrarios, Székely (1997, DOI 10.1017/S0963548397002976) combinó la geometría de incidencias de Szemerédi–Trotter (1983, DOI 10.1007/BF02579194) con los números de cruce de grafos: el techo de aristas planares de Euler e ≤ 3v − 6 da cr(G) ≥ e − 3v + 6, y el muestreo de vértices en p = 4v / e cuando e ≥ 4v produce cr(G) ≥ e³ / (64 v²).',
     "Etapa 4 (Levantamientos de líneas de movimiento rígido 3D de Elekes–Sharir–Guth–Katz y la brecha abierta): Elekes y Sharir (2011, DOI 10.1017/S0963548311000137; arXiv:1005.0982) mapearon pares de igual longitud (p, q) y (p', q') a movimientos rígidos planares que preservan la orientación y llevan p a p' y q a q'. La parametrización de las rotaciones propias mediante el centro (c_x, c_y) y z = cot(θ/2) envía (p, p') a una recta afín ℓ_{p,p'}(z) en ℝ³. En todos los 5,184 cuádruplos de pares ordenados de S_3, el verificador racional de este folio encuentra 0 intersecciones falsas y divide todos los 1,248 cuádruplos de igual longitud en 968 rotaciones de z finito (280 medias vueltas en z = 0) más 280 traslaciones paralelas. Guth y Katz (2015, DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105) aplicaron la partición de sándwich de jamón polinómica y el polinomio de flecnodo de Salmon en superficies regladas para alcanzar g(n) ≥ c n / log n, dejando abierta la brecha de √(log n) hacia O(n / √log n).",
 ],
 'rules_es': [
     'Elimina duplicados de las distancias de la red planar mediante formas cuadráticas enteras (Δx² + Δy² en Z² y Δa² + Δa Δb + Δb² en la red de Eisenstein de 60 grados) en lugar de raíces cuadradas de punto flotante.',
     'Recorta las muestras finitas de la red de 60 grados a la zona hexagonal simétrica H_R = {|a|, |b|, |a + b| ≤ R} (3R(R + 1) + 1 puntos) en lugar de un rombo m × m sin recortar, y establece claramente que H_R es una construcción de límite superior y no un mínimo global.',
     'Aplica el resguardo de densidad de aristas e ≥ 4v antes de aplicar el límite cúbico del número de cruces cr(G) ≥ e³ / (64 v²), recurriendo al límite lineal de Euler max(0, e − 3v + 6) en grafos más dispersos.',
     'Separa las curvas de escalado con prefactor unitario (n / ln n y n / √(ln n) con c = 1) de los teoremas asintóticos Ω y O cuyos constantes no están calibrados para rejillas pequeñas.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Compara 36 puntos cuadrados frente a 37 puntos hexagonales): Con los deslizadores predeterminados m = 6 y R = 3, la Lectura 1 muestra S_6 (36 puntos) con D_sq = 19 (relación 0.9991), mientras que la Lectura 2 muestra H_3 (37 puntos) con D_hex = 15 (relación 0.7704) junto a 20 para el rombo de 6 × 6 sin recortar.',
     'Experimento 2 (Observa cómo aparecen y crecen las primeras colisiones pitagóricas): Arrastra m hacia abajo hasta 5 (25 puntos, D_sq = 14, sin empates de a² + b² en 0 ≤ a ≤ b ≤ 4) y luego hacia arriba hasta 10 (100 puntos, D_sq = 50, relación normalizada 1.0730) para ver cómo se acumulan las colisiones de normas enteras.',
     'Experimento 3 (Escala la zona hexagonal a R = 5 y R = 10): Arrastra R de 3 a 5 (91 puntos, D_hex = 34, relación 0.7935) y a R = 10 (331 puntos, D_hex = 109, relación 0.7932), observando cómo la curva de prefactor unitario √(ln n) de la Lectura 3 sube lentamente de 1.9002 a 2.4088.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Compás de machinist y placas de perforación de latón',
     'analogy_sub': 'Las normas pitagóricas y de 60 grados repetidas reutilizan muescas en una tira testigo',
     'force_a_title': 'Levantamientos de líneas de movimiento rígido 3D',
     'force_a_sub': 'Los segmentos de igual longitud se mapean a rectas que se intersectan en SE+(2), forzando g(n) ≥ c n / log n',
     'force_b_title': 'Normas de redes enteras cuadráticas',
     'force_b_sub': 'S_6 (36 pts) alcanza 19 tramos; el hexágono recortado H_3 (37 pts) baja a 15 mediante Δa² + ΔaΔb + Δb²',
     'threshold_title': 'Brecha logarítmica abierta',
     'threshold_pass': 'Exponente 1 exacto alcanzado: Ω(n / log n) ≤ g(n) ≤ O(n / √log n)',
     'threshold_fail': 'El rombo de 60° de 6×6 sin recortar extiende el d² máximo a 75 y sube a 20 tramos',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.18-A · POR QUÉ UN ROMBO DE 60 GRADOS SIN RECORTAR PIERDE FRENTE A UN CUADRADO',
     'body': 'Tomar 0 ≤ a, b < 6 en la base de 60 grados produce 36 puntos, igualando el tamaño de S_6, pero extiende el tramo de esquina a esquina obtuso a Δa² + Δa Δb + Δb² = 25 + 25 + 25 = 75 frente a 2 × 25 = 50 en el cuadrado. Ese alcance extra añade valores de norma alta y eleva el conteo a 20 distancias, mientras que recortar al hexágono simétrico |a|, |b|, |a + b| ≤ 3 limita las normas a 36 y reduce 37 puntos a 15.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.18-B · LAS TRASLACIONES PURAS SE UBICAN EN UNA PENDIENTE INFINITA EN EL LEVANTAMIENTO 3D',
     'body': "La recta ℓ_{p,p'}(z) usa z = cot(θ/2) para registrar cada rotación propia por θ ∈ (0, 2π) que lleva p a p', incluyendo las medias vueltas de 180 grados en z = 0 alrededor del punto medio (p + p')/2. Cuando q − p es igual a q' − p', el movimiento es una traslación pura (θ → 0, z → ∞): las dos rectas levantadas comparten la dirección (−Δy/2, Δx/2, 1) y permanecen paralelas en ℝ³ en lugar de encontrarse en un z finito.",
 },
}
