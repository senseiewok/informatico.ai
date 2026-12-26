#!/usr/bin/env python3
"""Folio M.14 (MATH): Sphere Packing, Cohn-Elkies Linear Programming Bounds & E8/Leech Lattices."""
from __future__ import annotations

SLUG = 'm14'

PILLAR = 'math'

_SCITE = {
    'doi': '10.4007/annals.2003.157.689',
    'fetched_on': '2026-11-21',
    'citing_publications': 377,
    'total_smart_citations': 549,
    'supporting': 3,
    'mentioning': 541,
    'contrasting': 0,
    'unclassified': 5,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Cohn & Elkies 2003, "New upper bounds on sphere packings I" '
        '(Annals of Mathematics, DOI 10.4007/annals.2003.157.689) '
        '[observed: Scite ML citation classification, accessed 2026-11-21]: 377 citing publications and '
        '549 classified citation statements (3 supporting, 541 mentioning, 0 contrasting, 5 unclassified), '
        'with no retraction notice. These counts describe that paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.14',
    'slug': 'm14',
    'pillar': 'math',
    'category_code': 'M',
    'parent_folios': ['M.03', 'M.09'],
    'lineage_mode': 'SYNTHESIS · Synthesizes M.03 Discrete Geometry & M.09 Energy Transport',
    'title': 'Sphere Packing in Dimensions 3, 4, 8 & 24: Cohn–Elkies Bounds, Modular Functions & Open Gaps',
    'subtitle': (
        'Building on Folios M.03 and M.09: how Cohn and Elkies turned sphere packing into Fourier linear programming, '
        'how Viazovska and collaborators settled dimensions 8 and 24, and why dimension 4 remains open.'
    ),
    'date_published': '2026-11-21',
    'date_redated': '2026-11-21',
    'current_edition': 'REV 1.0',
    'status_badge': 'SPHERE PACKING & LP BOUNDS · REV 1.0',
    'primary_kernel': 'skills/math/m14/verify_m14_sphere_packing.py',
    'governing_law': 'Δ_d ≤ Vol(B_d(r_cut/2)) · f(0)/f̂(0) · f(x) ≤ 0 (|x| ≥ r_cut) · f̂(t) ≥ 0 · Δ_8 = π⁴/384 · Δ_24 = π¹²/12!',
    'governing_law_latex': r"\Delta_d \le \mathrm{Vol}\left(B_d(r_{\mathrm{cut}}/2)\right) \frac{f(0)}{\hat{f}(0)}, \\ f(x) \le 0 \;(|x| \ge r_{\mathrm{cut}}), \quad \hat{f}(t) \ge 0, \\ \Delta_8 = \frac{\pi^4}{384}, \quad \Delta_{24} = \frac{\pi^{12}}{12!}",
    'colophon': {
        'identifier': 'M.14 · Sphere Packing, Cohn–Elkies LP & Open Gaps · REV 1.0',
        'kernels': 'Laguerre–Gaussian Fourier Eigenbasis · Coefficient Sign Check · Golay G_24 Leech Enumeration',
        'benchmarks': (
            'Offline model values: Δ_8(E_8) = 0.253670 (τ_8 = 240; deg-5 LP 0.303541) · '
            'Δ_24(Λ_24) = 0.001930 (τ_24 = 196,560; deg-5 LP 0.008955) · d=4 open gap (0.616850 vs 0.672477)'
        ),
        'bridge': 'Synthesizes M.03/M.09',
    },
    'sliders': [
        {
            'label': 'Euclidean Dimension (d)',
            'min': 2,
            'max': 24,
            'step': 1,
            'value': 8,
            'unit': 'd = ',
        },
        {
            'label': 'Laguerre Polynomial Degree (M)',
            'min': 3,
            'max': 5,
            'step': 2,
            'value': 5,
            'unit': 'M = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Lattice Geometry & Kissing Numbers, d = 2..24): Sphere packing asks what volume fraction '
            'non-overlapping equal balls can fill. In d = 2, A_2 fills π/√12 ≈ 0.906900 (6 neighbors); in d = 3, '
            'Hales et al. (2017, DOI 10.1017/fmp.2017.1) completed the Flyspeck check of Kepler at π/(3√2) ≈ 0.740480 '
            '(12 neighbors). In d = 4, D_4 reaches π²/16 ≈ 0.616850 and Musin (2008, DOI 10.4007/annals.2008.168.1) '
            'settled τ_4 = 24, yet packing optimality in d = 4 remains open.'
        ),
        (
            'Stage 2 (Cohn–Elkies Fourier Linear Programming Bound): Cohn and Elkies (2003, DOI 10.4007/annals.2003.157.689) '
            'showed that a radial Schwartz function f with f̂(0) > 0, f̂(t) ≥ 0 everywhere and f(x) ≤ 0 for |x| ≥ r_cut '
            'gives Δ_d ≤ Vol(B_d(r_cut/2)) · f(0)/f̂(0). Because ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²) has Fourier '
            'eigenvalue (−1)^k, our offline verifier builds f from rational polynomials and checks it algebraically.'
        ),
        (
            'Stage 3 (Dimensions 8 and 24): Viazovska (2017, DOI 10.4007/annals.2017.185.3.7) showed no unit-ball '
            'packing in ℝ^8 beats E_8 (τ_8 = 240, Δ_8 = π⁴/384 ≈ 0.253670). Cohn, Kumar, Miller, Radchenko and '
            'Viazovska (2017, DOI 10.4007/annals.2017.185.3.8) then showed Leech Λ_24 is densest in ℝ^24 '
            '(Δ_24 = π¹²/12! ≈ 0.001930, τ_24 = 196,560). In 2022 the same five authors showed E_8 and Λ_24 minimize '
            'energy for all completely monotonic potentials of squared distance (DOI 10.4007/annals.2022.196.3.3).'
        ),
        (
            'Stage 4 (Offline Bounds & Open Gaps): Our unoptimized degree-3 and degree-5 test functions yield valid '
            'bounds: 0.346486 and 0.303541 in d = 8, 0.087466 and 0.008955 in d = 24, and 0.700415 and 0.672477 in '
            'd = 4 (9.02% above D_4’s π²/16 ≈ 0.616850). No admissible bound can drop below π²/16, which D_4 attains; '
            'whether any ℝ^4 packing beats D_4 stays open.'
        ),
    ],
    'readouts': [
        {'label': 'Lattice Packing Density (Δ_d)', 'value': '0.253670 (E_8, π^4/384, τ = 240)'},
        {'label': 'Laguerre Cohn–Elkies Upper Bound', 'value': '0.303541 (M = 5, r_cut = 1.6683, model)'},
        {'label': 'Polynomial-to-Lattice Ratio', 'value': '1.1966x (E_8 density, shown optimal: 1.0000x)'},
        {'label': 'Dimension Optimality Status', 'value': 'E_8 MATCHED BY VIAZOVSKA LP LIMIT (d = 8)'},
    ],
    'spec_plate': {
        'division': 'COMBINATORIAL & HARMONIC GEOMETRY / COHN–ELKIES LINEAR PROGRAMMING',
        'title': 'Exact Rational Laguerre–Gaussian Bounds, E_8 & Golay G_24 Leech Lattice Enumeration',
        'body': (
            'Offline verification specification: under the Fourier transform f̂(t) = ∫ f(x) exp(−2πi x·t) dx, radial '
            'eigenfunctions L_k^(d/2−1)(2π|x|²) exp(−π|x|²) carry eigenvalue (−1)^k. Setting P̂(u) = (u + α)∏(u − s_j)² '
            'in exact rational arithmetic keeps f̂(t) ≥ 0, while checking that every coefficient of shifted '
            'P(u_cut + w) is ≤ 0 shows f(x) ≤ 0 for |x| ≥ r_cut. The degree-3 and degree-5 functions bound the density '
            'of every packing from above, but stay above the lattice densities.'
        ),
        'meta': (
            'Primary anchors: Rogers 1958 (DOI 10.1112/plms/s3-8.4.609) · Cohn & Elkies 2003 '
            '(DOI 10.4007/annals.2003.157.689) · Musin 2008 (DOI 10.4007/annals.2008.168.1) · '
            'Viazovska 2017 (DOI 10.4007/annals.2017.185.3.7) · CKMRV 2017 (DOI 10.4007/annals.2017.185.3.8)'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE M.14-A · FOURIER EIGENVALUE PARITY & WHY ODD POLYNOMIAL DEGREE MATTERS',
        'body': (
            'In the Laguerre–Gaussian radial basis ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²), even-index modes have '
            'Fourier eigenvalue +1 while odd-index modes have eigenvalue −1. The dual polynomial '
            'P̂(u) = (u + α)∏(u − s_j)² with α > 0 is ≥ 0 on [0, ∞) because every factor is. Its degree is odd, so the '
            'sign flip on odd modes gives the primal polynomial P(u) the leading term −u^(2m+1), so P is eventually '
            'negative; the coefficient check on P(u_cut + w) then shows f(x) ≤ 0 for all |x| ≥ r_cut.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.14-B · FROM THE 24-BIT GOLAY CODE G_24 TO 196,560 LEECH SPHERES',
        'body': (
            'The Leech lattice Λ_24 reaches density π¹²/12! ≈ 0.001930 with no vectors of squared norm 2. '
            'Its 196,560 minimal vectors of squared norm 4 (unscaled norm² = 32 in √8 Λ_24 ⊂ ℤ²⁴) split via the '
            '4,096 codewords of the extended binary Golay code G_24. Direct G_24 codeword enumeration in '
            'verify_m14_sphere_packing.py finds 759 weight-8 octads, yielding 1,104 Type A vectors ((±4)², 0²²), '
            '97,152 octad vectors (759 × 2⁷), and 98,304 parity vectors ((±1)²³, ∓3) (24 × 2¹²).'
        ),
    },
    'skill': {
        'filename': 'sphere-packing-cohn-elkies-SKILL.md',
        'name': 'sphere-packing-cohn-elkies',
        'description': (
            'AI-agnostic harmonic analysis and lattice geometry skill for Cohn-Elkies Fourier linear programming '
            'bounds, Laguerre-Gaussian radial eigenfunctions, E8 and Leech lattice kissing counts, and open packing gaps.'
        ),
        'rules': [
            (
                'Fix the Fourier normalization f_hat(t) = integral f(x) exp(-2*pi*i x.t) dx so the radial eigenfunctions '
                'L_k^(d/2 - 1)(2*pi*|x|^2) exp(-pi*|x|^2) carry eigenvalue (-1)^k.'
            ),
            (
                'Check primal non-positivity f(x) <= 0 for |x| >= r_cut algebraically in exact rational arithmetic by '
                'checking that every coefficient of the shifted polynomial P(u_cut + w) is <= 0.'
            ),
            (
                'Distinguish settled kissing numbers from open packing densities: Musin (2008) settled tau_4 = 24 in '
                'dimension 4, while optimal sphere packing density Delta_4 >= pi^2/16 remains open.'
            ),
            (
                'Report the asymptotic lower bounds separately from fixed-dimension finite checks: Klartag (2026, '
                'DOI 10.1007/s00222-026-01412-w) is peer-reviewed; Campos et al. (arXiv:2312.10026) is a preprint.'
            ),
            (
                'An admissible function bounds every packing, so its bound can never fall below the density of a known '
                'packing (pi^2/16 in d = 4); a computed bound below that means a bug, not a discovery.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-21',
            'summary': (
                'REV 1.0 (Published 2026-11-21): Volume VII Mathematics monograph covering Rogers (1958), Cohn–Elkies '
                'Fourier linear programming (2003), Musin 4D kissing number (2008), Viazovska E_8 (2017), CKMRV Leech '
                'lattice & universal optimality (2017, 2022), Hales et al. Flyspeck (2017), and open dimension-4 and '
                'asymptotic packing gaps.'
            ),
            'opus': (
                'Verification note: primary DOIs were checked in Crossref and Scite with zero retraction notices; '
                'rational Laguerre–Gaussian bounds, Golay G_24 weight counts, and root-lattice kissing numbers are '
                'recomputed offline by skills/math/m14/verify_m14_sphere_packing.py.'
            ),
        }
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '11 MIN READ',
    'word_count': '2,800 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '11 MIN READ',
    'word_count': '2,800 WORDS',
    'parent_folios': ['M.03', 'M.09'],
    'lineage_mode': 'SYNTHESIS · Synthesizes M.03 Discrete Geometry & M.09 Energy Transport',
    'scite': dict(_SCITE),
    'act1_title': (
        'Act I — From a crate of oranges to twenty-four dimensions'
    ),
    'act1_dropcap': (
        "Picture oranges in a grocer's wooden crate. The staggered rows nestle together so neatly that a child "
        'can stack them, and the fruit fills about seventy-four percent of the space. Can any other arrangement '
        'of identical spheres fill more? In three dimensions the answer is no. That is the Kepler conjecture, and '
        'a machine-checked proof of it appeared in 2017. Mathematicians ask the same question in spaces with more '
        'dimensions, where the known packings fill much less room: about twenty-five percent in eight dimensions, '
        'and about a fifth of one percent in twenty-four. Those two cases were settled in 2017 as well, the first '
        'by Maryna Viazovska and the second by a five-author team that included her. In four dimensions, where '
        'each sphere can touch twenty-four neighbors at once, mathematicians still do not know whether some other '
        'arrangement beats the neatest grid.'
    ),
    'act1_plain_bridge': (
        'In plain words, sphere packing asks how tightly you can cram identical marbles into a huge room without '
        'squashing any of them. On a flat tabletop, coins pack best in a honeycomb, leaving nine percent empty space. '
        'In our familiar three-dimensional room, stacked grocer pyramids fill seventy-four percent of the box. In '
        'four dimensions, where each marble can touch twenty-four neighbors at once, mathematicians still do not know '
        'whether any other arrangement might beat the neatest grid. Yet in eight and twenty-four dimensions, two '
        'exceptionally symmetric grids suddenly fit together so cleanly that a clever mathematical ruler rules out any '
        'denser arrangement. That ruler converts a geometric puzzle into a balance scale between real-space waves and '
        'their frequency spectra. Checking the ruler gives honest upper limits in any dimension, while leaving the '
        'four-dimensional race wide open.'
    ),
    'act1_body': (
        'Both record holders are crystal lattices of rare symmetry: the Gosset lattice in eight dimensions, where '
        'each sphere touches 240 neighbors, and the Leech lattice in twenty-four, where each touches 196,560. The '
        'tool behind both results is a bound that Henry Cohn and Noam Elkies introduced in 2003. It caps the '
        'density of every possible packing in a given dimension with one well-chosen function. In dimensions '
        'eight and twenty-four the right function makes that cap tight. Dimension four stays open, and this page '
        'computes how far its own simple test functions still sit above the neatest four-dimensional grid.\n\nIn '
        '2003, Henry Cohn and Noam Elkies introduced a Fourier linear programming bound in Annals of Mathematics '
        '(DOI 10.4007/annals.2003.157.689). A radial Schwartz function f with f̂(0) > 0, non-negative Fourier '
        'transform, and non-positive values past a cutoff radius bounds every packing from above. Oleg Musin '
        '(2008, DOI 10.4007/annals.2008.168.1) showed the four-dimensional kissing number is twenty-four. Thomas '
        'Hales and the Flyspeck team (2017, DOI 10.1017/fmp.2017.1) published a machine-checked proof of the '
        'Kepler conjecture in HOL Light and Isabelle.'
    ),
    'act1_stakes': (
        'In dimension 8, Viazovska (2017, Annals of Mathematics, DOI 10.4007/annals.2017.185.3.7) showed no unit-ball '
        'packing exceeds the Gosset eight-lattice density (around 0.253670), where each sphere touches 240 neighbors. '
        'Cohn, Kumar, Miller, Radchenko and Viazovska (2017, Annals of Mathematics, DOI 10.4007/annals.2017.185.3.8) '
        'then showed the same in dimension 24 for the Leech lattice (around 0.001930, with 196,560 touching neighbors). '
        'In 2022 the same five authors (Annals of Mathematics, DOI 10.4007/annals.2022.196.3.3) showed both lattices '
        'minimize energy for every completely monotonic potential of squared distance.'
    ),
    'pullquote': (
        '"Cohn and Elkies replaced an uncountable jungle of sphere configurations with one Fourier sign condition; '
        'the right function makes that bound tight in dimensions 8 and 24, while dimension 4 stays open."'
    ),
    'chronology': [
        (
            '1958',
            'C. A. Rogers publishes a simplex-based upper bound on equal-sphere packing density, the best known in '
            'dimensions 4 through 36 before 2003 (Proceedings of the London Mathematical Society, '
            'DOI 10.1112/plms/s3-8.4.609).'
        ),
        (
            '2003',
            'Henry Cohn and Noam Elkies introduce Fourier linear programming bounds for sphere packings, coming within '
            'factors of 1.000001 in dimension 8 and 1.0007071 in dimension 24 (Annals of Mathematics, '
            'DOI 10.4007/annals.2003.157.689).'
        ),
        (
            '2008',
            'Oleg R. Musin settles the four-dimensional kissing number at 24, the count reached by the checkerboard '
            'four-lattice, via an extension of Delsarte’s method (Annals of Mathematics, DOI 10.4007/annals.2008.168.1).'
        ),
        (
            '2017',
            'Thomas Hales and the Flyspeck collaboration publish a machine-checked proof of the three-dimensional '
            'Kepler conjecture in HOL Light and Isabelle (Forum of Mathematics, Pi, DOI 10.1017/fmp.2017.1).'
        ),
        (
            '2017',
            'Maryna Viazovska settles optimal sphere packing in dimension 8 (DOI 10.4007/annals.2017.185.3.7), and '
            'Cohn, Kumar, Miller, Radchenko and Viazovska settle dimension 24 for the Leech lattice '
            '(DOI 10.4007/annals.2017.185.3.8).'
        ),
        (
            '2022–2026',
            'The same five authors establish energy optimality in dimensions 8 and 24 for completely monotonic '
            'potentials (DOI 10.4007/annals.2022.196.3.3); high-dimensional lower-bound improvements follow '
            '(arXiv:2312.10026, a preprint; Klartag, DOI 10.1007/s00222-026-01412-w, published in 2026).'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Weighted Acoustic Chimes, Fourier Eigenvalues & The Dimension-4 Gap',
    'act2_analogy': (
        'Think of a bell heard two ways: as a physical vibration in space and as a spectrum of pitches. The '
        'Cohn–Elkies bound seeks one radial wave with a non-negative pitch spectrum that stays non-positive past a '
        'chosen radius. Tightening that radius lowers the packing ceiling. Where the analogy stops: real bells lose '
        'energy to air, whereas this test wave is a static radial function in any dimension. In dimensions eight and '
        'twenty-four it meets the best lattice, while our low-degree polynomials leave a gap.'
    ),
    'act2_plain_primer': (
        'Our workbench exposes two controls backed by our rational verifier across all twenty-three dimensions from '
        '2 through 24. The first slider picks the Euclidean dimension, comparing reference lattices—hexagonal in 2, '
        'face-centered cubic in 3, checkerboard in 4 and 9 through 23, root lattices in 5 through 8, and Leech in '
        '24—while marking open dimensions. The second slider switches the Laguerre polynomial degree from 3 to 5, '
        'adding a second squared spectral zero and tightening the upper bound from 0.346486 to 0.303541 in dimension '
        '8 and from 0.087466 to 0.008955 in dimension 24.'
    ),
    'distill_diagram': {
        'analogy_title': 'Primal Radial Cutoff vs. Dual Non-Negative Spectrum',
        'analogy_sub': 'Odd Laguerre modes flip sign under Fourier transform: ψ̂_k(t) = (−1)^k ψ_k(t)',
        'force_a_title': 'Euclidean Dimension (d = 2..24)',
        'force_a_sub': 'Exponential volume decay ~ 2^−d separates dense low-d lattices from open dimension 4 and asymptotic space',
        'force_b_title': 'Laguerre Polynomial Degree (M = 3, 5)',
        'force_b_sub': 'Adding squared dual zeros (u − s_j)² tightens the Cohn–Elkies ratio f(0)/f̂(0) toward the lattice limit',
        'threshold_title': 'Cohn–Elkies Admissibility Check',
        'threshold_pass': 'Dimension matched or admissible upper bound: f̂(t) ≥ 0 everywhere and P(u_cut + w) ≤ 0',
        'threshold_fail': 'Open density gap (d = 4 or non-magic d): polynomial LP roof sits strictly above lattice Δ_d',
    },
    'act2_intuition': (
        'Fix the Fourier transform convention f̂(t) = ∫ f(x) exp(−2πi x·t) dx on ℝ^d. With radial coordinate u = 2π|x|², '
        'the generalized Laguerre–Gaussian functions ψ_k(x) = L_k^(d/2−1)(u) exp(−u/2) are radial eigenfunctions '
        'of the d-dimensional Fourier transform with eigenvalue (−1)^k. A dual polynomial P̂(u) = (u + α)∏(u − s_j)² '
        'with α > 0 and real double roots s_j > 0 is ≥ 0 for u ≥ 0, because each factor is, so f̂(t) ≥ 0 everywhere. '
        'Expanding P̂(u) in the Laguerre basis and flipping the sign of every odd-index coefficient yields P(u). Since '
        'the degree M = 2m + 1 is odd, P(u) has leading term −u^(2m+1) and stays negative beyond a cutoff u_cut.'
    ),
    'act2_deepening': (
        'Because u_cut = 2π r_cut² is rational, every π cancels in the ball volume factor for even dimensions d: '
        'Vol(B_d(r_cut/2)) = (u_cut/8)^(d/2) / (d/2)!. Our offline verifier checks P(0) > 0, checks P̂(u) ≥ 0, and '
        'expands the shifted polynomial P(u_cut + w) in exact Fraction arithmetic to verify that every coefficient is ≤ 0 '
        '(with leading coefficient < 0). A polynomial in w ≥ 0 with no positive coefficient is never positive, so this '
        'shows f(x) ≤ 0 for all |x| ≥ r_cut without floating-point sampling gaps. In d = 4, going from degree 3 to '
        'degree 5 lowers the bound from 0.700415 to 0.672477, still 9.02% above D_4’s density π²/16 ≈ 0.616850.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Degree-3 vs. Degree-5 Tightening in Dimension 8): Start at d = 8 and toggle Laguerre Degree M '
            'between 3 and 5. Watch the Cohn–Elkies upper bound tighten from 0.346486 (1.3659× E_8) down to 0.303541 '
            '(1.1966× E_8). The E_8 density π⁴/384 = 0.253670 is the value Viazovska showed to be optimal.'
        ),
        (
            'Experiment 2 (Inspecting the Open Dimension-4 Gap): Slide Euclidean Dimension d down to 4. Musin '
            '(2008) settled the kissing number τ_4 = 24, yet our degree-5 polynomial bound 0.672477 sits 9.02% above '
            'the D_4 density π²/16 = 0.616850, and the status readout flags dimension 4 as open.'
        ),
        (
            'Experiment 3 (Golay G_24 & Dimension 24 Leech Jump): Slide Dimension d to 24 and compare M = 3 (0.087466, '
            '45.3× Leech) with M = 5 (0.008955, 4.64× Leech). Inspect how the cutoff radius r_cut, LP-to-lattice ratio, '
            'and 2D density bars update.'
        ),
    ],
    'act4_title': 'Act IV — Imagining Humanity’s Future: Error-Correcting Codes, Post-Quantum Lattices & Open High-Dimensional Frontiers',
    'act4_human_ai': (
        'A packing is also a code: the sphere centers are points kept at least one diameter apart. Sidenote M.14-B '
        'counts how the 196,560 shortest vectors of the Leech lattice come from the extended binary Golay code G_24. '
        'Writing the Cohn–Elkies bound in exact rational arithmetic lets students, mathematicians and automated '
        'verifiers re-run every number on this page and tell settled dimensions from open ones.'
    ),
    'act4_deepening': (
        'Better test functions could lower this page’s bounds, though not below a known packing’s density. In dimension 4 '
        'they cannot reach π²/16: Rupert Li (2025, DOI 10.1016/j.aim.2024.110043) showed that the Cohn–Elkies bound cannot '
        'settle dimensions 3, 4 or 5. High-dimensional lower bounds by Campos, Jenssen, Michelen and Sahasrabudhe '
        '(arXiv:2312.10026, preprint) and Bo’az Klartag (DOI 10.1007/s00222-026-01412-w) are reported here and not checked.'
    ),
    'cf_bridge': 'Synthesizes M.03/M.09',
    'sources': [
        (
            'Rogers, C. A. (1958). The Packing of Equal Spheres. Proceedings of the London Mathematical Society, s3-8(4), '
            '609–620. DOI: 10.1112/plms/s3-8.4.609.'
        ),
        (
            'Cohn, H., & Elkies, N. (2003). New upper bounds on sphere packings I. Annals of Mathematics, 157(2), '
            '689–714. DOI: 10.4007/annals.2003.157.689.'
        ),
        (
            'Musin, O. R. (2008). The kissing number in four dimensions. Annals of Mathematics, 168(1), 1–32. '
            'DOI: 10.4007/annals.2008.168.1.'
        ),
        (
            'Viazovska, M. S. (2017). The sphere packing problem in dimension 8. Annals of Mathematics, 185(3), '
            '991–1015. DOI: 10.4007/annals.2017.185.3.7.'
        ),
        (
            'Cohn, H., Kumar, A., Miller, S. D., Radchenko, D., & Viazovska, M. S. (2017). The sphere packing problem '
            'in dimension 24. Annals of Mathematics, 185(3), 1017–1033. DOI: 10.4007/annals.2017.185.3.8.'
        ),
        (
            'Hales, T., Adams, M., Bauer, G., Dang, T. D., Harrison, J., Le Truong, H., Kaliszyk, C., Magron, V., '
            'McLaughlin, S., Nguyen, T. T., Nguyen, Q. T., Nipkow, T., Obua, S., Pleso, J., Rute, J., Solovyev, A., '
            'Ta, T. H. A., Tran, N. T., Trieu, T. D., Urban, J., Vu, K., & Zumkeller, R. (2017). A Formal Proof of the '
            'Kepler Conjecture. Forum of Mathematics, Pi, 5, e2. DOI: 10.1017/fmp.2017.1.'
        ),
        (
            'Cohn, H., Kumar, A., Miller, S. D., Radchenko, D., & Viazovska, M. S. (2022). Universal optimality of the '
            'E_8 and Leech lattices and interpolation formulas. Annals of Mathematics, 196(3), 983–1082. '
            'DOI: 10.4007/annals.2022.196.3.3.'
        ),
        (
            'Campos, M., Jenssen, M., Michelen, M., & Sahasrabudhe, J. (2023). A new lower bound for sphere packing. '
            'Preprint arXiv:2312.10026.'
        ),
        (
            'Klartag, B. (2026). Lattice packing of spheres in high dimensions using a stochastically evolving ellipsoid. '
            'Inventiones Mathematicae, 244, 1251–1279. https://doi.org/10.1007/s00222-026-01412-w'
        ),
        (
            'Li, R. (2025). Dual linear programming bounds for sphere packing via discrete reductions. '
            'Advances in Mathematics, 460, 110043. https://doi.org/10.1016/j.aim.2024.110043'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and '
            'classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
            '882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Cohn-Elkies radial Laguerre-Gaussian '
        'bounds versus lattice packing densities across dimensions 2, 3, 4, 8, and 24">\n'
        '            <line x1="48" y1="184" x2="352" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="48" y1="28" x2="48" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <text x="54" y="21" font-size="10.5" font-weight="600" fill="currentColor">Packing Density Δ_d &amp; Cohn–Elkies Dual Bound</text>\n'
        '            <path d="M 56 42 Q 112 72 162 114 T 342 178" fill="none" stroke="var(--tp-prussian)" stroke-width="2.2"/>\n'
        '            <path d="M 56 36 Q 116 64 168 102 T 342 168" fill="none" stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="5,3"/>\n'
        '            <rect id="tp-m14-lat-bar" x="150" y="71" width="22" height="113" rx="3" fill="var(--tp-verdigris)" fill-opacity="0.45"/>\n'
        '            <rect id="tp-m14-ce-bar" x="176" y="68" width="22" height="116" rx="3" fill="var(--tp-minium)" fill-opacity="0.35"/>\n'
        '            <circle id="tp-m14-point" cx="134" cy="71" r="6" fill="var(--tp-verdigris)"/>\n'
        '            <text x="206" y="64" font-size="9" fill="var(--tp-minium)">Cohn–Elkies Degree-M LP Upper Bound</text>\n'
        '            <text x="206" y="80" font-size="9" fill="var(--tp-prussian)">Lattice Packing Density Δ_d</text>\n'
        '            <line x1="372" y1="24" x2="372" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="388" y="21" font-size="10.5" font-weight="600" fill="currentColor">Exact Offline Bounds (d = 4, 8, 24)</text>\n'
        '            <rect x="388" y="38" width="256" height="62" rx="6" fill="var(--tp-stone)" fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <text id="tp-m14-status-lbl" x="400" y="60" font-size="9" font-weight="600" fill="var(--tp-prussian)">d = 8 (E_8): Δ = 0.253670 · Deg-5 LP = 0.303541</text>\n'
        '            <text x="400" y="80" font-size="9" fill="var(--tp-verdigris)">d = 24 (Leech): Δ_24 = 0.001930 · Deg-5 LP = 0.008955</text>\n'
        '            <rect x="388" y="112" width="256" height="58" rx="6" fill="var(--tp-verdigris)" fill-opacity="0.12" stroke="var(--tp-verdigris)" stroke-width="1.4"/>\n'
        '            <text x="400" y="134" font-size="9.5" font-weight="600" fill="var(--tp-prussian)">d = 4 (D_4): τ_4 = 24 · Δ_4 = 0.616850 (OPEN GAP)</text>\n'
        '            <text x="400" y="154" font-size="9" fill="var(--tp-minium)">Deg-5 LP = 0.672477 · 196,560 Leech vectors via G_24</text>\n'
        '            <text x="48" y="206" font-size="10" fill="var(--tp-verdigris)">Exact rational Laguerre basis · Recomputed offline by verify_m14_sphere_packing.py</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'Black tray of gold and frosted spheres in hexagonal cells, beside a steel ring, on cream paper.',
    'caption': (
        'Conceptual Vision Plate M.14-V (Imagining What It Would Look Like) · Artistic studio view imagining dense '
        'sphere packing inside dark Voronoi facets beside a steel gauge ring. The Cohn–Elkies bounds and Golay G_24 '
        'Leech counts are computed in Plate M.14-A and the offline verifier below, not in this image.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER HARMONIC GEOMETRY DISPATCH · SPHERE PACKING & LP DUALITY',
    'headline': 'Cohn–Elkies Fourier Bounds, Viazovska Modular Forms & The Open Dimension-4 Gap',
    'body': (
        'E_8 and the Leech lattice have been shown to be the densest sphere packings in dimensions 8 and 24 '
        '(DOI 10.4007/annals.2017.185.3.7, DOI 10.4007/annals.2017.185.3.8), while dimension 4 remains open. This '
        'folio computes Cohn–Elkies bounds (DOI 10.4007/annals.2003.157.689) in exact arithmetic; in dimension 4 '
        'its degree-5 bound sits 9.02% above the D_4 lattice.'
    ),
}

META_3D = (
    'Sphere Packing Density & Cohn–Elkies Radial Dual Potential',
    'X: Spatial Radius r · Z: Dimension / Mode Index · Y: Radial Test Amplitude f(r)',
)

ES_TRANSLATION = {
    'title_es': 'Empaquetamiento de Esferas en Dimensiones 3, 4, 8 y 24: Cotas de Cohn–Elkies, Formas Modulares y Brechas Abiertas',
    'subtitle_es': (
        'A partir de los Folios M.03 y M.09: cómo Cohn y Elkies llevaron el empaque de esferas a la programación lineal '
        'de Fourier, cómo Viazovska y colaboradores cerraron las dimensiones 8 y 24, y por qué la dimensión 4 sigue abierta.'
    ),
    'why_es': (
        'Así como las naranjas se acomodan en pirámides dentro de una caja y las monedas en un panal sobre la mesa, '
        'en ocho y veinticuatro dimensiones aparecen redes cristalinas tan simétricas que una función dual cierra el '
        'techo, mientras la dimensión cuatro sigue abierta.'
    ),
    'plain_es': (
        'En palabras sencillas, el empaquetamiento de esferas pregunta qué fracción de una sala enorme puedes llenar '
        'con canicas idénticas sin aplastarlas. Sobre una mesa plana, el patrón hexagonal llena noventa y un por ciento '
        'con nueve por ciento de huecos. En tres dimensiones, las pirámides de frutería llenan setenta y cuatro por '
        'ciento de la caja. En cuatro dimensiones, aunque cada esfera toca a veinticuatro vecinas, aún no se sabe si '
        'algún otro arreglo podría superar a la red de tablero de cuatro dimensiones. En cambio, en ocho y '
        'veinticuatro dimensiones surgen cristales tan simétricos que una regla matemática descarta cualquier arreglo '
        'más denso, convirtiendo el problema en una balanza entre ondas espaciales y frecuencias. Revisar esa regla da '
        'techos honestos en cualquier dimensión y deja abierta la contienda en cuatro dimensiones.'
    ),
    'deep_es': (
        'Nuestro entorno interactivo recorre las veintitrés dimensiones de 2 a 24 con cotas racionales de Laguerre–Gauss '
        'calculadas fuera de línea. Al subir el grado polinomial de 3 a 5, la cota superior baja de 0.346486 a 0.303541 '
        'en dimensión 8 (frente a 0.253670 con 240 vecinas; Viazovska 2017, DOI 10.4007/annals.2017.185.3.7), de '
        '0.087466 a 0.008955 en dimensión 24 (frente a 0.001930 de Leech con 196,560 vecinas; Cohn, Kumar, Miller, '
        'Radchenko y Viazovska 2017, DOI 10.4007/annals.2017.185.3.8) y de 0.700415 a 0.672477 en dimensión 4, un '
        '9.02% arriba de 0.616850 (24 vecinas por Musin 2008, DOI 10.4007/annals.2008.168.1), donde la optimalidad '
        'sigue abierta.'
    ),
    'bridge_es': (
        'Las cotas polinomiales de Cohn–Elkies acotan la densidad desde arriba de d = 2 a d = 24, separando '
        'el cierre modular en d = 8 y d = 24 de la brecha abierta en d = 4.'
    ),
    'act1_title_es': (
        'Acto I — De un huacal de naranjas a veinticuatro dimensiones'
    ),
 'act1_dropcap_es': (
     'Imagina naranjas en el huacal de una frutería. Las filas alternadas encajan tan bien que un niño puede '
     'apilarlas, y la fruta llena cerca del setenta y cuatro por ciento del espacio. ¿Habrá otro acomodo de '
     'esferas idénticas que llene más? En tres dimensiones la respuesta es no. Esa es la conjetura de Kepler, '
     'y en 2017 apareció una prueba verificada por computadora. Los matemáticos hacen la misma pregunta en '
     'espacios con más dimensiones, donde los empaques conocidos llenan mucho menos: cerca del veinticinco por '
     'ciento en ocho dimensiones y cerca de una quinta parte del uno por ciento en veinticuatro. Esos dos '
     'casos también quedaron resueltos en 2017, el primero por Maryna Viazovska y el segundo por un equipo de '
     'cinco autores que la incluía. En cuatro dimensiones, donde cada esfera puede tocar a veinticuatro '
     'vecinas a la vez, todavía no se sabe si algún otro acomodo supera a la red más ordenada.'
 ),
 'act1_body_es': (
     'Las dos campeonas son redes cristalinas de simetría excepcional: la red de Gosset en ocho dimensiones, '
     'donde cada esfera toca a 240 vecinas, y la red de Leech en veinticuatro, donde cada una toca a 196,560. '
     'La herramienta detrás de ambos resultados es una cota que Henry Cohn y Noam Elkies introdujeron en 2003. '
     'Pone un techo a la densidad de cualquier empaque posible en una dimensión dada con una sola función bien '
     'elegida. En las dimensiones ocho y veinticuatro, la función adecuada vuelve exacto ese techo. La '
     'dimensión cuatro sigue abierta, y esta página calcula qué tan arriba de la red más ordenada de cuatro '
     'dimensiones quedan todavía sus propias funciones de prueba sencillas.\n\nEn 2003, Henry Cohn y Noam Elkies '
     'introdujeron una cota de programación lineal de Fourier en Annals of Mathematics (DOI '
     '10.4007/annals.2003.157.689). Una función radial de Schwartz f con f̂(0) > 0, transformada de Fourier no '
     'negativa y valores no positivos tras un radio de corte acota desde arriba cualquier empaque. Oleg Musin '
     '(2008, DOI 10.4007/annals.2008.168.1) mostró que el número de contacto (o de beso) en cuatro dimensiones '
     'es veinticuatro. Thomas Hales y el equipo Flyspeck (2017, DOI 10.1017/fmp.2017.1) publicaron una '
     'demostración verificada por máquina de la conjetura de Kepler en HOL Light e Isabelle.'
 ),
 'act1_stakes_es': 'En dimensión 8, Viazovska (2017, Annals of Mathematics, DOI 10.4007/annals.2017.185.3.7) mostró que ningún empaque de bolas unitarias supera la red de Gosset de ocho dimensiones (alrededor de 0.253670, con 240 vecinas en contacto). Cohn, Kumar, Miller, Radchenko y Viazovska (2017, Annals of Mathematics, DOI 10.4007/annals.2017.185.3.8) mostraron lo mismo en dimensión 24 para la red de Leech (alrededor de 0.001930, con 196,560 vecinas). En 2022 los mismos cinco autores (Annals of Mathematics, DOI 10.4007/annals.2022.196.3.3) mostraron que ambas redes minimizan la energía para todo potencial completamente monotónico de la distancia al cuadrado.',
 'pullquote_es': '"Cohn y Elkies reemplazaron una jungla incontable de configuraciones de esferas con una condición de signo de Fourier; la función adecuada cierra las dimensiones 8 y 24, mientras que la dimensión 4 sigue abierta".',
 'act2_analogy_es': 'Piensa en una campana escuchada de dos maneras: como vibración en el espacio y como espectro de tonos. La cota de Cohn–Elkies busca una onda radial cuyo espectro no sea negativo y cuya altura espacial no sea positiva más allá de cierto radio; acortar ese radio baja el techo de densidad. Dónde termina la analogía: una campana real disipa energía en el aire, mientras que esta onda radial es estática en cualquier dimensión, tocando la mejor red en ocho y veinticuatro dimensiones y dejando hueco con polinomios simples.',
 'act2_plain_primer_es': 'Nuestro banco interactivo presenta dos controles respaldados fuera de línea en las veintitrés dimensiones de 2 a 24. El primer deslizador elige la dimensión euclidiana, comparando redes de referencia y marcando dimensiones abiertas como la 4. El segundo deslizador cambia el grado del polinomio de Laguerre entre 3 y 5, agregando un segundo cero doble espectral y bajando la cota superior de 0.346486 a 0.303541 en dimensión 8 y de 0.087466 a 0.008955 en dimensión 24.',
 'act2_intuition_es': 'Fija la convención de la transformada de Fourier f̂(t) = ∫ f(x) exp(−2πi x·t) dx en ℝ^d. Con la coordenada radial u = 2π|x|², las funciones de Laguerre-Gaussian generalizadas ψ_k(x) = L_k^(d/2−1)(u) exp(−u/2) son autofunciones radiales de la transformada de Fourier d-dimensional con el autovalor (−1)^k. Un polinomio dual P̂(u) = (u + α)∏(u − s_j)² con α > 0 y raíces dobles reales s_j > 0 es ≥ 0 para u ≥ 0, ya que cada factor lo es, por lo que f̂(t) ≥ 0 en todas partes. Al expandir P̂(u) en la base de Laguerre y cambiar el signo de cada coeficiente de índice impar, obtienes P(u). Dado que el grado M = 2m + 1 es impar, P(u) tiene como término principal −u^(2m+1) y se mantiene negativo más allá de un punto de corte u_cut.',
 'act2_deepening_es': 'Debido a que u_cut = 2π r_cut² es racional, cada π se cancela en el factor de volumen de la bola para dimensiones pares d: Vol(B_d(r_cut/2)) = (u_cut/8)^(d/2) / (d/2)!. Nuestro verificador fuera de línea revisa P(0) > 0 y P̂(u) ≥ 0, y expande el polinomio desplazado P(u_cut + w) en fracciones racionales para comprobar que cada coeficiente sea ≤ 0 (con término principal < 0). Un polinomio en w ≥ 0 sin coeficientes positivos no toma valores positivos, lo que muestra que f(x) ≤ 0 para todo |x| ≥ r_cut sin huecos de punto flotante. En d = 4, pasar de grado 3 a grado 5 baja la cota de 0.700415 a 0.672477, un 9.02% arriba de D_4 (π²/16 ≈ 0.616850).',
 'act4_human_ai_es': 'Un empaquetamiento también es un código: los centros de las esferas son puntos mantenidos a una distancia de al menos un diámetro. La nota lateral M.14-B contabiliza cómo los 196,560 vectores más cortos de la red de Leech provienen del código de Golay binario extendido G_24. Escribir el límite de Cohn–Elkies en aritmética racional exacta permite que estudiantes, matemáticos y verificadores automatizados vuelvan a ejecutar cada número de esta página y distingan las dimensiones resueltas de las abiertas.',
 'act4_deepening_es': 'Mejores funciones de prueba podrían reducir las cotas de esta página, aunque no por debajo de la densidad de un empaque conocido. En dimensión 4 no alcanzan π²/16: Rupert Li (2025, DOI 10.1016/j.aim.2024.110043) mostró que la cota de Cohn–Elkies no resuelve las dimensiones 3, 4 ni 5. Las cotas inferiores en dimensión alta de Campos, Jenssen, Michelen y Sahasrabudhe (arXiv:2312.10026, preprint) y de Bo’az Klartag (DOI 10.1007/s00222-026-01412-w) se reportan aquí y no se verificaron.',
 'disc_body_es': 'Se ha mostrado que E_8 y la red de Leech son los empaques de esferas más densos en dimensiones 8 y 24 (DOI 10.4007/annals.2017.185.3.7, DOI 10.4007/annals.2017.185.3.8), mientras la dimensión 4 sigue abierta. Este folio calcula cotas de Cohn–Elkies (DOI 10.4007/annals.2003.157.689) con fracciones racionales; en dimensión 4 su cota de grado 5 queda un 9.02% sobre la red D_4.',
 'steps_es': [
     'Etapa 1 (Geometría de redes y números de contacto, d = 2..24): Empaquetar esferas iguales pregunta qué fracción del volumen llenan bolas disjuntas. En d = 2, A_2 llena π/√12 ≈ 0.906900 (6 vecinas); en d = 3, Hales et al. (2017, DOI 10.1017/fmp.2017.1) verificaron Kepler con Flyspeck en π/(3√2) ≈ 0.740480 (12 vecinas). En d = 4, D_4 alcanza π²/16 ≈ 0.616850 y Musin (2008, DOI 10.4007/annals.2008.168.1) fijó τ_4 = 24, pero la densidad óptima sigue abierta.',
     'Etapa 2 (Cota de programación lineal de Cohn–Elkies): Cohn y Elkies (2003, DOI 10.4007/annals.2003.157.689) mostraron que una función radial f con f̂(0) > 0, f̂(t) ≥ 0 y f(x) ≤ 0 para |x| ≥ r_cut da Δ_d ≤ Vol(B_d(r_cut/2)) · f(0)/f̂(0). Como ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²) tiene autovalor (−1)^k, nuestro verificador construye f con polinomios racionales.',
     'Etapa 3 (Dimensiones 8 y 24): Viazovska (2017, DOI 10.4007/annals.2017.185.3.7) mostró que ningún empaque en ℝ^8 supera a E_8 (τ_8 = 240, Δ_8 = π⁴/384 ≈ 0.253670). Cohn, Kumar, Miller, Radchenko y Viazovska (2017, DOI 10.4007/annals.2017.185.3.8) mostraron lo mismo para Leech Λ_24 en ℝ^24 (Δ_24 = π¹²/12! ≈ 0.001930, τ_24 = 196,560), y en 2022 mostraron su optimalidad energética (DOI 10.4007/annals.2022.196.3.3).',
     'Etapa 4 (Cotas calculadas y brechas abiertas): Nuestras funciones de grado 3 y 5 dan cotas válidas no optimizadas: 0.346486 y 0.303541 en d = 8, 0.087466 y 0.008955 en d = 24, y 0.700415 y 0.672477 en d = 4 (9.02% sobre π²/16 ≈ 0.616850 de D_4). Ninguna cota admisible baja de π²/16; sigue abierto si algún empaque en ℝ^4 supera a D_4.',
 ],
 'rules_es': [
     'Fija la normalización de Fourier f_hat(t) = integral f(x) exp(-2*pi*i x.t) dx para que las autofunciones radiales L_k^(d/2 - 1)(2*pi*|x|^2) exp(-pi*|x|^2) tengan el autovalor (-1)^k.',
     'Verifica la no positividad primal f(x) <= 0 para |x| >= r_cut algebraicamente en aritmética racional exacta, comprobando que cada coeficiente del polinomio desplazado P(u_cut + w) sea <= 0.',
     'Distingue los números de contacto resueltos de las densidades abiertas: Musin (2008) resolvió tau_4 = 24 en dimensión 4, mientras la densidad óptima Delta_4 >= pi^2/16 sigue abierta.',
     'Reporta los límites inferiores asintóticos por separado de las verificaciones finitas de dimensión fija: Klartag (2026, DOI 10.1007/s00222-026-01412-w) está revisado por pares; Campos et al. (arXiv:2312.10026) es un preprint.',
     'Una función admisible limita cualquier empaquetamiento, por lo que su límite nunca puede caer por debajo de la densidad de un empaquetamiento conocido (pi^2/16 en d = 4); un límite calculado por debajo de eso indica un error, no un descubrimiento.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Ajuste de grado 3 vs. grado 5 en la dimensión 8): Empieza en d = 8 y alterna el grado de Laguerre M entre 3 y 5. Observa cómo el límite superior de Cohn–Elkies se ajusta de 0.346486 (1.3659× E_8) a 0.303541 (1.1966× E_8). La densidad de E_8, π⁴/384 = 0.253670, es el valor que Viazovska mostró como óptimo.',
     'Experimento 2 (Inspección de la brecha abierta en la dimensión 4): Desplaza la dimensión euclidiana d hasta 4. Musin (2008) resolvió el número de contacto τ_4 = 24, pero nuestro límite de polinomio de grado 5, 0.672477, se sitúa un 9.02% por encima de la densidad de D_4, π²/16 = 0.616850, y la lectura de estado marca la dimensión 4 como abierta.',
     'Experimento 3 (Código de Golay G_24 y salto de Leech en dimensión 24): Desplaza la dimensión d hasta 24 y compara M = 3 (0.087466, 45.3× Leech) con M = 5 (0.008955, 4.64× Leech). Revisa cómo se actualizan el radio de corte r_cut, la razón LP-red y las barras de densidad 2D.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Punto de corte radial primal vs. espectro dual no negativo',
     'analogy_sub': 'Los modos de Laguerre impares cambian de signo bajo la transformada de Fourier: ψ̂_k(t) = (−1)^k ψ_k(t)',
     'force_a_title': 'Dimensión euclidiana (d = 2..24)',
     'force_a_sub': 'El decaimiento exponencial del volumen ~ 2^−d separa las redes densas de baja dimensión de la dimensión 4 abierta y el espacio asintótico',
     'force_b_title': 'Grado del polinomio de Laguerre (M = 3, 5)',
     'force_b_sub': 'Agregar ceros duales al cuadrado (u − s_j)² ajusta la relación de Cohn–Elkies f(0)/f̂(0) hacia el límite de la red',
     'threshold_title': 'Verificación de admisibilidad de Cohn–Elkies',
     'threshold_pass': 'Dimensión coincidente o límite superior admisible: f̂(t) ≥ 0 en todas partes y P(u_cut + w) ≤ 0',
     'threshold_fail': 'Brecha de densidad abierta (d = 4 o d no mágica): el techo de LP polinomial se sitúa estrictamente por encima de Δ_d de la red',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL M.14-A · PARIDAD DEL AUTOVALOR DE FOURIER Y POR QUÉ IMPORTA EL GRADO POLINOMIAL IMPAR',
     'body': 'En la base radial de Laguerre-Gaussian ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²), los modos de índice par tienen autovalor de Fourier +1 y los impares −1. El polinomio dual P̂(u) = (u + α)∏(u − s_j)² con α > 0 es ≥ 0 en [0, ∞) porque cada factor lo es. Como su grado es impar, el cambio de signo en modos impares da al polinomio primal P(u) el término principal −u^(2m+1), volviéndolo negativo a gran radio; la revisión de coeficientes en P(u_cut + w) muestra entonces que f(x) ≤ 0 para todo |x| ≥ r_cut.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL M.14-B · DEL CÓDIGO DE GOLAY DE 24 BITS G_24 A LAS 196,560 ESFERAS DE LEECH',
     'body': 'La red de Leech Λ_24 alcanza densidad π¹²/12! ≈ 0.001930 sin vectores de norma cuadrada 2. Sus 196,560 vectores mínimos de norma cuadrada 4 (norma² sin escalar = 32 en √8 Λ_24 ⊂ ℤ²⁴) se separan mediante las 4,096 palabras del código de Golay binario extendido G_24. La enumeración directa de palabras de G_24 en verify_m14_sphere_packing.py halla 759 octadas de peso 8, dando 1,104 vectores Tipo A ((±4)², 0²²), 97,152 vectores de octada (759 × 2⁷) y 98,304 vectores de paridad ((±1)²³, ∓3) (24 × 2¹²).',
 },
}
