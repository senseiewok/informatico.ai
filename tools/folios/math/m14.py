#!/usr/bin/env python3
"""Folio M.14 (MATH): Sphere Packing, Cohn-Elkies Linear Programming Bounds & E8/Leech Lattices."""
from __future__ import annotations

SLUG = 'm14'

PILLAR = 'math'

_SCITE = {
    'doi': '10.4007/annals.2003.157.689',
    'fetched_on': '2026-11-21',
    'citing_publications': 377,
    'supporting': 3,
    'mentioning': 541,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Cohn & Elkies 2003, "New upper bounds on sphere packings I" '
        '(Annals of Mathematics, DOI 10.4007/annals.2003.157.689), fetched 2026-11-21: 377 citing publications '
        '(3 supporting, 541 mentioning, 0 contrasting) and no retraction notice. '
        'These counts describe that foundational paper, not this folio.'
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
        'Synthesizing Folio M.03 discrete geometry and Folio M.09 energy transport: how Henry Cohn and Noam Elkies '
        'turned sphere packing into Fourier linear programming, how Maryna Viazovska and collaborators closed '
        'dimensions 8 and 24 via modular forms, and why dimension 4 and asymptotic space remain open.'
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
            'Stage 1 (Lattice Geometry & Kissing Numbers from d = 2 to d = 24): Packing equal spheres in Euclidean space '
            'asks what fraction of volume non-overlapping balls can fill. In dimension 2 the hexagonal lattice A_2 fills '
            'π/√12 ≈ 0.906900 with 6 neighbors; in dimension 3, Hales et al. (2017, DOI 10.1017/fmp.2017.1) completed '
            'the formal Flyspeck check of the Kepler conjecture at π/(3√2) ≈ 0.740480 with 12 neighbors. In dimension 4, '
            'the checkerboard lattice D_4 has density π²/16 ≈ 0.616850 and Musin (2008, DOI 10.4007/annals.2008.168.1) '
            'settled the kissing number at τ_4 = 24, yet packing optimality in dimension 4 remains open.'
        ),
        (
            'Stage 2 (Cohn–Elkies Fourier Linear Programming Bound): Cohn and Elkies (2003, DOI 10.4007/annals.2003.157.689) '
            'developed a linear programming bound for sphere packing. In the form used here: a radial Schwartz function f '
            'with f̂(0) > 0, f̂(t) ≥ 0 everywhere and f(x) ≤ 0 for |x| ≥ r_cut gives Δ_d ≤ Vol(B_d(r_cut/2)) · f(0)/f̂(0). '
            'The functions ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²) are Fourier eigenfunctions with eigenvalue (−1)^k, '
            'which lets our offline verifier build such an f from rational polynomials and check it exactly.'
        ),
        (
            'Stage 3 (Dimensions 8 and 24): Viazovska (2017, DOI 10.4007/annals.2017.185.3.7) showed that no packing of '
            'unit balls in ℝ^8 is denser than the E_8 lattice packing (τ_8 = 240, Δ_8 = π⁴/384 ≈ 0.253670). Building on '
            'that result, Cohn, Kumar, Miller, Radchenko and Viazovska (2017, DOI 10.4007/annals.2017.185.3.8) showed that '
            'the Leech lattice Λ_24 is the densest packing of congruent spheres in ℝ^24 (Δ_24 = π¹²/12! ≈ 0.001930, '
            'τ_24 = 196,560), using an auxiliary function for the linear programming bound. In 2022 the same five authors '
            'showed that E_8 and Λ_24 are universally optimal: they minimize energy for every potential that is a '
            'completely monotonic function of squared distance (DOI 10.4007/annals.2022.196.3.3).'
        ),
        (
            'Stage 4 (What this page computes, and what stays open): Our hand-picked degree-3 and degree-5 test functions '
            'give valid, unoptimized bounds: 0.346486 and 0.303541 in d = 8, 0.087466 and 0.008955 in d = 24, 0.700415 '
            'and 0.672477 in d = 4, where the degree-5 bound sits 9.02% above D_4’s π²/16 ≈ 0.616850. No admissible '
            'function can go below π²/16, since D_4 attains it. Whether any packing of ℝ^4 beats D_4 is open.'
        ),
    ],
    'readouts': [
        {'label': 'Lattice Packing Density (Δ_d)', 'value': '0.253670 (E_8, π^4/384, τ = 240)'},
        {'label': 'Laguerre Cohn–Elkies Bound (M = 5)', 'value': '0.303541 (r_cut = 1.6683, model)'},
        {'label': 'Polynomial-to-Lattice Ratio', 'value': '1.1966x (E_8 density, shown optimal: 1.0000x)'},
        {'label': 'Dimension Optimality Status', 'value': 'E_8 MATCHED BY VIAZOVSKA LP LIMIT (d = 8)'},
    ],
    'spec_plate': {
        'division': 'COMBINATORIAL & HARMONIC GEOMETRY / COHN–ELKIES LINEAR PROGRAMMING',
        'title': 'Exact Rational Laguerre–Gaussian Bounds, E_8 & Golay G_24 Leech Lattice Enumeration',
        'body': (
            'Offline verification specification: under the Fourier transform f̂(t) = ∫ f(x) exp(−2πi x·t) dx, radial '
            'eigenfunctions L_k^(d/2−1)(2π|x|²) exp(−π|x|²) carry eigenvalue (−1)^k. Setting P̂(u) = (u + α)∏(u − s_j)² '
            'in exact rational arithmetic guarantees f̂(t) ≥ 0, while checking that every coefficient of shifted '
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
            'The Leech lattice Λ_24 achieves density π¹²/12! ≈ 0.001930 without a single root vector of squared norm 2. '
            'Its 196,560 minimal vectors of squared norm 4 (unscaled norm² = 32 in (1/√8) ℤ²⁴ coordinates) decompose '
            'cleanly via the 4,096 codewords of the extended binary Golay code G_24: 1,104 Type A vectors of shape '
            '((±4)², 0²²), 97,152 octad vectors from 759 weight-8 codewords (759 × 2⁷), and 98,304 parity vectors of '
            'shape ((±1)²³, ∓3) (24 × 2¹²), verified by direct codeword enumeration in verify_m14_sphere_packing.py.'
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
                'Report asymptotic lower-bound preprints (Campos et al. arXiv:2312.10026; Klartag arXiv:2504.05042) as '
                'preprints (no journal reference on their arXiv pages when checked), separate from fixed-dimension finite checks.'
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
                'Verification note: all seven primary DOIs were checked against Crossref and Scite on 2026-11-21 with '
                'zero retraction notices; exact rational Laguerre–Gaussian bounds, Golay G_24 weight enumerator '
                'counts, and root-lattice kissing numbers are recomputed offline by '
                'skills/math/m14/verify_m14_sphere_packing.py.'
            ),
        }
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '22 MIN READ',
    'word_count': '4,600 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '22 MIN READ',
    'word_count': '4,600 WORDS',
    'parent_folios': ['M.03', 'M.09'],
    'lineage_mode': 'SYNTHESIS · Synthesizes M.03 Discrete Geometry & M.09 Energy Transport',
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Cool Fact & Human Story: Why Cannonballs Stack Cleanly in Three Dimensions Yet Hide Secret Crystals in Eight and Twenty-Four',
    'act1_dropcap': (
        'Walk into any corner grocery store and watch how oranges sit in a wooden crate: staggered rows nestle into '
        'each other so neatly that a child can stack them without a ruler. The Kepler conjecture says no arrangement of '
        'identical spheres in three dimensions beats that stacking, which fills about seventy-four percent of space; '
        'a machine-checked proof was published in twenty seventeen. As you add dimensions, the best known packings fill '
        'less and less: about twenty-five percent in eight dimensions, about a fifth of one percent in twenty-four. '
        'Yet those two dimensions hold lattices of unusual symmetry, E_8 and the Leech lattice, and both are now '
        'shown to be the densest packings there: eight dimensions by Maryna Viazovska, twenty-four by a five-author '
        'team that included her, in two papers in the same twenty seventeen issue of Annals of Mathematics.'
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
        'The modern analytical turn began in 2003, when Henry Cohn and Noam Elkies published a Fourier linear programming '
        'bound in Annals of Mathematics (DOI 10.4007/annals.2003.157.689). Instead of tracking individual sphere positions, '
        'they asked for a single smooth radial function f whose Fourier transform f̂ stays non-negative everywhere while f '
        'turns non-positive beyond a cutoff radius r_cut; that one function bounds the density of every packing from '
        'above. Thomas Hales and the Flyspeck collaboration (2017, Forum of Mathematics, Pi, '
        'DOI 10.1017/fmp.2017.1) describe a formal proof of the Kepler conjecture in the HOL Light and Isabelle proof '
        'assistants. Oleg Musin (2008, Annals of Mathematics, DOI 10.4007/annals.2008.168.1) showed that the '
        '4-dimensional kissing number is twenty-four.'
    ),
    'act1_stakes': (
        'In dimension 8, Viazovska (2017, Annals of Mathematics, DOI 10.4007/annals.2017.185.3.7) showed that no packing '
        'of unit balls is denser than the E_8 lattice packing, density π⁴/384 (around 0.253670), in which each sphere '
        'touches 240 others. Building on her result, Cohn, Kumar, Miller, Radchenko and Viazovska (2017, Annals of '
        'Mathematics, DOI 10.4007/annals.2017.185.3.8) showed the same for the 24-dimensional Leech lattice Λ_24, '
        'density π¹²/12! (around 0.001930), with 196,560 touching neighbors, using an auxiliary function for the '
        'linear programming bound analogous to Viazovska’s. In 2022 the same five authors (Annals of Mathematics, '
        'DOI 10.4007/annals.2022.196.3.3) showed that E_8 and Λ_24 minimize energy for every potential that is a '
        'completely monotonic function of squared distance.'
    ),
    'pullquote': (
        '"Cohn and Elkies replaced an uncountable jungle of sphere configurations with one Fourier sign condition; '
        'the right function makes that bound exact for E_8 and Leech, while dimension 4 stays open."'
    ),
    'chronology': [
        (
            '1958',
            'C. A. Rogers publishes an upper bound on the density of packings of equal spheres, which Cohn and Elkies '
            'describe as the best known in dimensions 4 through 36 before their work (Proceedings of the London '
            'Mathematical Society, DOI 10.1112/plms/s3-8.4.609).'
        ),
        (
            '2003',
            'Henry Cohn and Noam Elkies develop a linear programming bound for sphere packings; their numerical bounds '
            'are too high by factors of 1.000001 in dimension 8 and 1.0007071 in dimension 24 (Annals of Mathematics, '
            'DOI 10.4007/annals.2003.157.689).'
        ),
        (
            '2008',
            'Oleg R. Musin shows the 4-dimensional kissing number is τ_4 = 24, the value D_4 attains, using a '
            'modification of Delsarte’s method (Annals of Mathematics, DOI 10.4007/annals.2008.168.1).'
        ),
        (
            '2017',
            'Thomas Hales and the Flyspeck team publish a formal proof of the Kepler conjecture in HOL Light and '
            'Isabelle (Forum of Mathematics, Pi, DOI 10.1017/fmp.2017.1).'
        ),
        (
            '2017',
            'Maryna Viazovska shows E_8 is the densest packing in dimension 8 (Δ_8 = π⁴/384, DOI 10.4007/annals.2017.185.3.7), '
            'and Cohn, Kumar, Miller, Radchenko and Viazovska show the Leech lattice is the densest in dimension 24 '
            '(Δ_24 = π¹²/12!, DOI 10.4007/annals.2017.185.3.8).'
        ),
        (
            '2022–2025',
            'The same five authors show E_8 and Λ_24 universally optimal (DOI 10.4007/annals.2022.196.3.3). Preprints '
            'report a high-dimensional lower bound of (1 − o(1)) d log d / 2^(d+1) (arXiv:2312.10026) and a lattice '
            'packing density of at least c · d² · 2^−d (arXiv:2504.05042).'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Weighted Acoustic Chimes, Fourier Eigenvalues & The Dimension-4 Gap',
    'act2_analogy': (
        'Everyday analogy, and a loose one: a bell heard two ways, as a shape in space and as a set of pitches. The '
        'Cohn–Elkies bound asks for one shape that is never negative in its pitches and never positive beyond some '
        'distance from its center. Other things equal, the smaller that distance, the lower the ceiling on how densely '
        'spheres can pack. In eight and twenty-four dimensions a perfect shape exists and the ceiling meets the best lattice; '
        'the simple polynomial shapes on this page leave a gap in every dimension they try.'
    ),
    'act2_plain_primer': (
        'Our interactive harmonic-geometry workbench exposes two parameters computed offline by our rational verifier. '
        'The first slider selects Euclidean Dimension d (from 2 to 24), comparing known lattices (A_2, D_3, D_4, '
        'E_8, and Leech Λ_24) and flagging dimension 4, where optimality is open. '
        'The second slider selects Laguerre Polynomial Degree M (degree 3 versus degree 5) in the Fourier eigenbasis '
        'L_k^(d/2−1)(2π|x|²) exp(−π|x|²). Raising M from 3 to 5 adds a second double zero to the spectrum f̂(t), pulling the '
        'upper bound down from 0.346486 to 0.303541 in d = 8 and from 0.087466 to 0.008955 in d = 24.'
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
            'Experiment 3 (Golay G_24 & Dimension 24 Leech Jump): Slide Dimension d up to 24 and compare M = 3 (0.087466, '
            '45.3× Leech) against M = 5 with roots near the first two Leech shells (0.008955, 4.64× Leech), alongside '
            'the 4-Lens Observatory tabs (3D Surface, Phase Portraits, Kirchhoff Ribbon, Polar Radar).'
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
        'Better test functions could lower this page’s bounds, but never below a known packing’s density. Whether the '
        'Cohn–Elkies bound can reach π²/16 in dimension 4 is not addressed here. The high-dimensional lower bounds of '
        'Campos, Jenssen, Michelen and Sahasrabudhe (arXiv:2312.10026) and of Bo’az Klartag (arXiv:2504.05042) are '
        'preprints, reported here and not checked.'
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
            'Klartag, B. (2025). Lattice packing of spheres in high dimensions using a stochastically evolving ellipsoid. '
            'Preprint arXiv:2504.05042.'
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
    'alt': (
        'Conceptual visualization imagining what a tactile mathematical tabletop apparatus for sphere packing and '
        'Voronoi cell geometry would look like: brushed brass and frosted quartz spheres nested inside a dark '
        'anodized-slate Voronoi cell tray beside a smooth matte-steel circular ring gauge on limestone vellum paper '
        '(artistic impression, not a measured physical specimen)'
    ),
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
        'Síntesis de los Folios M.03 y M.09: cómo Henry Cohn y Noam Elkies convirtieron el empaquetamiento de esferas '
        'en programación lineal de Fourier, cómo Maryna Viazovska y colaboradores cerraron las dimensiones 8 y 24, y '
        'por qué la dimensión 4 y el régimen asintótico siguen abiertos.'
    ),
    'why_es': (
        'Así como las naranjas se acomodan en pirámides dentro de una caja y las monedas en un panal sobre la mesa, '
        'en ocho y veinticuatro dimensiones aparecen redes cristalinas tan simétricas que una función dual cierra el '
        'techo, mientras la dimensión cuatro sigue abierta.'
    ),
    'plain_es': (
        'En palabras sencillas, el empaquetamiento de esferas pregunta qué fracción de una sala enorme puedes llenar '
        'con canicas idénticas sin aplastarlas. Sobre una mesa plana, el patrón hexagonal llena noventa y un por ciento '
        'con nueve por ciento de huecos; en tres dimensiones, las pirámides de frutería llenan setenta y cuatro por '
        'ciento de la caja. En cuatro dimensiones, aunque cada esfera toca a veinticuatro vecinas, todavía no se sabe '
        'si alguna otra configuración podría superar a la red D_4. En cambio, en ocho y veinticuatro dimensiones '
        'surgen cristales tan simétricos que una regla matemática descarta cualquier arreglo más denso. Esa regla '
        'convierte un problema geométrico en una balanza entre ondas espaciales y sus espectros de frecuencia, dando '
        'techos rigurosos en cada dimensión mientras deja abierta la carrera en cuatro dimensiones.'
    ),
    'deep_es': (
        'Con la convención de Fourier f̂(t) = ∫ f(x) exp(−2πi x·t) dx, las funciones radiales de Laguerre–Gauss '
        'ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²) tienen valor propio (−1)^k. Al elegir P̂(u) = '
        '(u + α)∏(u − s_j)² de grado impar en aritmética racional exacta y comprobar que cada coeficiente de P(u_cut + w) '
        'es ≤ 0, nuestro verificador fuera de línea acota Δ_d desde arriba. Al pasar de grado 3 a grado 5, la cota baja '
        'de 0.346486 a 0.303541 en d = 8 (E_8, Δ_8 = π⁴/384 = 0.253670, τ_8 = 240; Viazovska 2017, '
        'DOI 10.4007/annals.2017.185.3.7), de 0.087466 a 0.008955 en d = 24 (Leech Λ_24, Δ_24 = π¹²/12! = 0.001930, '
        'τ_24 = 196,560; Cohn, Kumar, Miller, Radchenko y Viazovska 2017, DOI 10.4007/annals.2017.185.3.8) y de '
        '0.700415 a 0.672477 en d = 4, donde queda 9.02% arriba de D_4 (Δ_4 = π²/16 = 0.616850; τ_4 = 24 por Musin 2008, '
        'DOI 10.4007/annals.2008.168.1). Ninguna función admisible baja de π²/16, porque D_4 alcanza esa densidad. '
        'Sigue abierto si algún empaquetamiento en d = 4 supera a D_4.'
    ),
    'bridge_es': (
        'Las cotas polinomiales de Cohn–Elkies acotan la densidad desde arriba en cualquier dimensión par, separando '
        'el cierre modular en d = 8 y d = 24 de la brecha abierta en d = 4.'
    ),
 'act1_dropcap_es': 'Entra a cualquier tiendita de la esquina y fíjate cómo se acomodan las naranjas en un huacal: las filas alternadas encajan tan bien que hasta un niño puede apilarlas sin usar una regla. La conjetura de Kepler dice que ningún arreglo de esferas idénticas en tres dimensiones supera ese apilamiento, que llena cerca del setenta y cuatro por ciento del espacio; en dos mil diecisiete se publicó una demostración verificada por computadora. Conforme agregas dimensiones, los empaques mejor conocidos llenan cada vez menos: cerca del veinticinco por ciento en ocho dimensiones y aproximadamente una veintava parte del uno por ciento en veinticuatro. Sin embargo, esas dos dimensiones contienen redes de una simetría inusual, E_8 y la red de Leech, y ya se demostró que ambas son los empaques más densos en sus respectivas dimensiones: ocho dimensiones por Maryna Viazovska y veinticuatro por un equipo de cinco autores que la incluyó a ella, en dos artículos del mismo número de dos mil diecisiete de Annals of Mathematics.',
 'act1_body_es': 'El giro analítico moderno comenzó en 2003, cuando Henry Cohn y Noam Elkies publicaron un límite de programación lineal de Fourier en Annals of Mathematics (DOI 10.4007/annals.2003.157.689). En lugar de rastrear las posiciones individuales de las esferas, buscaron una sola función radial suave f cuya transformada de Fourier f̂ se mantenga no negativa en todas partes, mientras que f se vuelva no positiva más allá de un radio de corte r_cut; esa única función limita la densidad de cualquier empaque desde arriba. Thomas Hales y la colaboración Flyspeck (2017, Forum of Mathematics, Pi, DOI 10.1017/fmp.2017.1) describen una demostración formal de la conjetura de Kepler en los asistentes de demostración HOL Light e Isabelle. Oleg Musin (2008, Annals of Mathematics, DOI 10.4007/annals.2008.168.1) demostró que el número de contacto en cuatro dimensiones es veinticuatro.',
 'act1_stakes_es': 'En la dimensión 8, Viazovska (2017, Annals of Mathematics, DOI 10.4007/annals.2017.185.3.7) demostró que ningún empaque de bolas unitarias es más denso que el empaque de la red E_8, con una densidad de π⁴/384 (alrededor de 0.253670), en el cual cada esfera toca a otras 240. Basándose en este resultado, Cohn, Kumar, Miller, Radchenko y Viazovska (2017, Annals of Mathematics, DOI 10.4007/annals.2017.185.3.8) demostraron lo mismo para la red de Leech Λ_24 de 24 dimensiones, con una densidad de π¹²/12! (alrededor de 0.001930) y 196,560 vecinos en contacto, utilizando una función auxiliar para el límite de programación lineal análoga a la de Viazovska. En 2022, los mismos cinco autores (Annals of Mathematics, DOI 10.4007/annals.2022.196.3.3) demostraron que E_8 y Λ_24 minimizan la energía para cualquier potencial que sea una función completamente monotónica de la distancia al cuadrado.',
 'pullquote_es': '"Cohn y Elkies reemplazaron una jungla incontable de configuraciones de esferas con una sola condición de signo de Fourier; la función adecuada hace que ese límite sea exacto para E_8 y Leech, mientras que la dimensión 4 sigue abierta".',
 'act2_analogy_es': 'Una analogía cotidiana, y un poco aproximada: una campana escuchada de dos formas, como una figura en el espacio y como un conjunto de tonos. El límite de Cohn–Elkies busca una figura que nunca sea negativa en sus tonos y nunca sea positiva más allá de cierta distancia desde su centro. En igualdad de condiciones, mientras menor sea esa distancia, más bajo será el techo sobre qué tan densamente se pueden empaquetar las esferas. En ocho y veinticuatro dimensiones existe una figura perfecta y el techo coincide con la mejor red; las figuras polinómicas simples de esta página dejan un hueco en cada dimensión que intentan.',
 'act2_plain_primer_es': 'Nuestro entorno interactivo de geometría armónica presenta dos parámetros calculados fuera de línea por nuestro verificador racional. El primer deslizador selecciona la Dimensión Euclidiana d (de 2 a 24), comparando redes conocidas (A_2, D_3, D_4, E_8 y Leech Λ_24) y señalando la dimensión 4, donde la optimalidad sigue abierta. El segundo deslizador selecciona el Grado del Polinomio de Laguerre M (grado 3 frente a grado 5) en la base propia de Fourier L_k^(d/2−1)(2π|x|²) exp(−π|x|²). Al aumentar M de 3 a 5, se agrega un segundo cero doble al espectro f̂(t), reduciendo el límite superior de 0.346486 a 0.303541 en d = 8 y de 0.087466 a 0.008955 en d = 24.',
 'act2_intuition_es': 'Fija la convención de la transformada de Fourier f̂(t) = ∫ f(x) exp(−2πi x·t) dx en ℝ^d. Con la coordenada radial u = 2π|x|², las funciones de Laguerre-Gaussian generalizadas ψ_k(x) = L_k^(d/2−1)(u) exp(−u/2) son autofunciones radiales de la transformada de Fourier d-dimensional con el autovalor (−1)^k. Un polinomio dual P̂(u) = (u + α)∏(u − s_j)² con α > 0 y raíces dobles reales s_j > 0 es ≥ 0 para u ≥ 0, ya que cada factor lo es, por lo que f̂(t) ≥ 0 en todas partes. Al expandir P̂(u) en la base de Laguerre y cambiar el signo de cada coeficiente de índice impar, obtienes P(u). Dado que el grado M = 2m + 1 es impar, P(u) tiene como término principal −u^(2m+1) y se mantiene negativo más allá de un punto de corte u_cut.',
 'act2_deepening_es': 'Debido a que u_cut = 2π r_cut² es racional, cada π se cancela en el factor de volumen de la bola para dimensiones pares d: Vol(B_d(r_cut/2)) = (u_cut/8)^(d/2) / (d/2)!. Nuestro verificador offline revisa que P(0) > 0, verifica que P̂(u) ≥ 0 y expande el polinomio desplazado P(u_cut + w) en aritmética exacta de fracciones para verificar que cada coeficiente sea ≤ 0 (con el coeficiente principal < 0). Un polinomio en w ≥ 0 sin coeficientes positivos nunca es positivo, por lo que esto demuestra que f(x) ≤ 0 para todo |x| ≥ r_cut sin huecos de muestreo de punto flotante. En d = 4, pasar de grado 3 a grado 5 reduce el límite de 0.700415 a 0.672477, que sigue estando un 9.02% por encima de la densidad de D_4, π²/16 ≈ 0.616850.',
 'act4_human_ai_es': 'Un empaquetamiento también es un código: los centros de las esferas son puntos mantenidos a una distancia de al menos un diámetro. La nota lateral M.14-B contabiliza cómo los 196,560 vectores más cortos de la red de Leech provienen del código de Golay binario extendido G_24. Escribir el límite de Cohn–Elkies en aritmética racional exacta permite que estudiantes, matemáticos y verificadores automatizados vuelvan a ejecutar cada número de esta página y distingan las dimensiones resueltas de las abiertas.',
 'act4_deepening_es': 'Mejores funciones de prueba podrían reducir los límites de esta página, pero nunca por debajo de la densidad de un empaquetamiento conocido. Aquí no se aborda si el límite de Cohn–Elkies puede alcanzar π²/16 en la dimensión 4. Los límites inferiores de alta dimensión de Campos, Jenssen, Michelen y Sahasrabudhe (arXiv:2312.10026) y de Bo’az Klartag (arXiv:2504.05042) son preprints, reportados aquí y no verificados.',
 'disc_body_es': 'Se ha demostrado que E_8 y la red de Leech son los empaquetamientos de esferas más densos en las dimensiones 8 y 24 (DOI 10.4007/annals.2017.185.3.7, DOI 10.4007/annals.2017.185.3.8), mientras que la dimensión 4 sigue abierta. Este folio calcula los límites de Cohn–Elkies (DOI 10.4007/annals.2003.157.689) en aritmética exacta; en la dimensión 4, su límite de grado 5 se sitúa un 9.02% por encima de la red D_4.',
 'steps_es': [
     'Etapa 1 (Geometría de redes y números de beso de d = 2 a d = 24): Empaquetar esferas iguales en el espacio euclidiano consiste en preguntar qué fracción del volumen pueden llenar bolas que no se solapen. En la dimensión 2, la red hexagonal A_2 llena π/√12 ≈ 0.906900 con 6 vecinos; en la dimensión 3, Hales et al. (2017, DOI 10.1017/fmp.2017.1) completaron la verificación formal Flyspeck de la conjetura de Kepler en π/(3√2) ≈ 0.740480 con 12 vecinos. En la dimensión 4, la red de tablero de ajedrez D_4 tiene una densidad de π²/16 ≈ 0.616850 y Musin (2008, DOI 10.4007/annals.2008.168.1) resolvió el número de beso en τ_4 = 24, aunque la optimalidad del empaquetamiento en la dimensión 4 sigue abierta.',
     'Etapa 2 (Límite de programación lineal de Fourier de Cohn–Elkies): Cohn y Elkies (2003, DOI 10.4007/annals.2003.157.689) desarrollaron un límite de programación lineal para el empaquetamiento de esferas. En la forma utilizada aquí: una función de Schwartz radial f con f̂(0) > 0, f̂(t) ≥ 0 en todas partes y f(x) ≤ 0 para |x| ≥ r_cut da Δ_d ≤ Vol(B_d(r_cut/2)) · f(0)/f̂(0). Las funciones ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²) son autofunciones de Fourier con el autovalor (−1)^k, lo que permite que nuestro verificador offline construya tal f a partir de polinomios racionales y la verifique exactamente.',
     'Etapa 3 (Dimensiones 8 y 24): Viazovska (2017, DOI 10.4007/annals.2017.185.3.7) demostró que ningún empaquetamiento de bolas unitarias en ℝ^8 es más denso que el empaquetamiento de la red E_8 (τ_8 = 240, Δ_8 = π⁴/384 ≈ 0.253670). Basándose en ese resultado, Cohn, Kumar, Miller, Radchenko y Viazovska (2017, DOI 10.4007/annals.2017.185.3.8) demostraron que la red de Leech Λ_24 es el empaquetamiento más denso de esferas congruentes en ℝ^24 (Δ_24 = π¹²/12! ≈ 0.001930, τ_24 = 196,560), utilizando una función auxiliar para el límite de programación lineal. En 2022, los mismos cinco autores demostraron que E_8 y Λ_24 son universalmente óptimas: minimizan la energía para cada potencial que es una función completamente monotónica de la distancia al cuadrado (DOI 10.4007/annals.2022.196.3.3).',
     'Etapa 4 (Lo que calcula esta página y lo que sigue abierto): Nuestras funciones de prueba de grado 3 y grado 5, seleccionadas a mano, dan límites válidos pero no optimizados: 0.346486 y 0.303541 en d = 8, 0.087466 y 0.008955 en d = 24, 0.700415 y 0.672477 en d = 4, donde el límite de grado 5 se sitúa un 9.02% por encima de π²/16 ≈ 0.616850 de D_4. Ninguna función admisible puede bajar de π²/16, ya que D_4 lo alcanza. Sigue abierto si algún empaquetamiento de ℝ^4 supera a D_4.',
 ],
 'rules_es': [
     'Fija la normalización de Fourier f_hat(t) = integral f(x) exp(-2*pi*i x.t) dx para que las autofunciones radiales L_k^(d/2 - 1)(2*pi*|x|^2) exp(-pi*|x|^2) tengan el autovalor (-1)^k.',
     'Verifica la no positividad primal f(x) <= 0 para |x| >= r_cut algebraicamente en aritmética racional exacta, comprobando que cada coeficiente del polinomio desplazado P(u_cut + w) sea <= 0.',
     'Distingue los números de beso resueltos de las densidades de empaquetamiento abiertas: Musin (2008) resolvió tau_4 = 24 en la dimensión 4, mientras que la densidad de empaquetamiento de esferas óptima Delta_4 >= pi^2/16 sigue abierta.',
     'Reporta los preprints de límites inferiores asintóticos (Campos et al. arXiv:2312.10026; Klartag arXiv:2504.05042) como preprints (sin referencia de revista en sus páginas de arXiv al momento de la revisión), separados de las verificaciones finitas de dimensión fija.',
     'Una función admisible limita cualquier empaquetamiento, por lo que su límite nunca puede caer por debajo de la densidad de un empaquetamiento conocido (pi^2/16 en d = 4); un límite calculado por debajo de eso indica un error, no un descubrimiento.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Ajuste de grado 3 vs. grado 5 en la dimensión 8): Empieza en d = 8 y alterna el grado de Laguerre M entre 3 y 5. Observa cómo el límite superior de Cohn–Elkies se ajusta de 0.346486 (1.3659× E_8) a 0.303541 (1.1966× E_8). La densidad de E_8, π⁴/384 = 0.253670, es el valor que Viazovska demostró como óptimo.',
     'Experimento 2 (Inspección de la brecha abierta en la dimensión 4): Desplaza la dimensión euclidiana d hasta 4. Musin (2008) resolvió el número de beso τ_4 = 24, pero nuestro límite de polinomio de grado 5, 0.672477, se sitúa un 9.02% por encima de la densidad de D_4, π²/16 = 0.616850, y la lectura de estado marca la dimensión 4 como abierta.',
     'Experimento 3 (Código de Golay G_24 y salto de Leech en la dimensión 24): Desplaza la dimensión d hasta 24 y compara M = 3 (0.087466, 45.3× Leech) frente a M = 5 con raíces cerca de las dos primeras capas de Leech (0.008955, 4.64× Leech), junto con las pestañas del Observatorio de 4 Lentes (Superficie 3D, Retratos de Fase, Cinta de Kirchhoff, Radar Polar).',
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
     'body': 'En la base radial de Laguerre-Gaussian ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²), los modos de índice par tienen un autovalor de Fourier +1, mientras que los modos de índice impar tienen un autovalor −1. El polinomio dual P̂(u) = (u + α)∏(u − s_j)² con α > 0 es ≥ 0 en [0, ∞) porque cada factor lo es. Su grado es impar, por lo que el cambio de signo en los modos impares le da al polinomio primal P(u) el término principal −u^(2m+1), haciendo que P sea eventualmente negativo; la verificación de coeficientes en P(u_cut + w) demuestra entonces que f(x) ≤ 0 para todo |x| ≥ r_cut.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL M.14-B · DEL CÓDIGO DE GOLAY DE 24 BITS G_24 A LAS 196,560 ESFERAS DE LEECH',
     'body': 'La red de Leech Λ_24 alcanza una densidad de π¹²/12! ≈ 0.001930 sin un solo vector raíz de norma al cuadrado 2. Sus 196,560 vectores mínimos de norma al cuadrado 4 (norma² no escalada = 32 en coordenadas (1/√8) ℤ²⁴) se descomponen limpiamente a través de las 4,096 palabras del código de Golay binario extendido G_24: 1,104 vectores Tipo A de forma ((±4)², 0²²), 97,152 vectores de octava provenientes de 759 palabras de peso 8 (759 × 2⁷), y 98,304 vectores de paridad de forma ((±1)²³, ∓3) (24 × 2¹²), verificado mediante la enumeración directa de palabras en verify_m14_sphere_packing.py.',
 },
}
