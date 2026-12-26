#!/usr/bin/env python3
"""Folio M.11 (MATH): The 3D Kakeya Preprint of Wang and Zahl and the Guth–Maynard Zero-Density Estimate."""
from __future__ import annotations

SLUG = 'm11'

PILLAR = 'math'

_SCITE = {
    'doi': '10.4007/annals.2015.182.1.9',
    'fetched_on': '2026-12-01',
    'citing_publications': 595,
    'supporting': 13,
    'mentioning': 935,
    'contrasting': 2,
    'retracted': False,
    'summary': (
        'Scite index entry for Bourgain & Demeter 2015 (DOI 10.4007/annals.2015.182.1.9), '
        'checked 2026-12-01 [observed: Scite ML citation classification, accessed 2026-12-01]: '
        '595 citing publications (13 supporting, 935 mentioning, 2 contrasting) and no retraction '
        'notice. It is a harmonic-analysis background paper, not the source of Guth–Maynard or Wang–Zahl.'
    ),
}


def _build_m11_svg() -> str:
    """Build deterministic Plate M.11-A SVG with descending zero-density curves on sigma in [0.50, 1.00]."""
    ingham_pts: list[str] = []
    for k in range(11):
        sigma = 0.50 + 0.05 * k
        e_ing = (3.0 * (1.0 - sigma)) / (2.0 - sigma)
        x_px = 366.0 + 560.0 * (sigma - 0.50)
        y_px = 166.0 - 100.0 * e_ing
        cmd = 'M' if k == 0 else 'L'
        ingham_pts.append(f'{cmd} {x_px:.1f} {y_px:.1f}')
    ingham_d = ' '.join(ingham_pts)
    return (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-labelledby="tp-m11-svg-title">\n'
        '            <title id="tp-m11-svg-title">3D Kakeya delta-tube bush illustration and descending '
        'Riemann zeta zero-density exponent estimates for Huxley, Guth-Maynard, and Ingham (illustration, not data)</title>\n'
        '            <text x="28" y="22" font-size="10.5" font-weight="600" fill="currentColor">3D Kakeya δ-Tube Bush (Illustration, Not Data)</text>\n'
        '            <g transform="translate(176, 106)">\n'
        '              <line id="tp-m11-tube-1" x1="-92" y1="-44" x2="92" y2="44" stroke="var(--tp-prussian)" stroke-width="1.66" stroke-opacity="0.82"/>\n'
        '              <line id="tp-m11-tube-2" x1="-92" y1="44" x2="92" y2="-44" stroke="var(--tp-verdigris)" stroke-width="1.66" stroke-opacity="0.82"/>\n'
        '              <line id="tp-m11-tube-3" x1="-34" y1="-56" x2="34" y2="56" stroke="var(--tp-minium)" stroke-width="1.66" stroke-opacity="0.82"/>\n'
        '              <line id="tp-m11-tube-4" x1="34" y1="-56" x2="-34" y2="56" stroke="var(--tp-sienna)" stroke-width="1.66" stroke-opacity="0.78"/>\n'
        '              <line id="tp-m11-tube-5" x1="-102" y1="0" x2="102" y2="0" stroke="var(--tp-prussian)" stroke-width="1.66" stroke-opacity="0.74"/>\n'
        '              <line id="tp-m11-tube-6" x1="0" y1="-58" x2="0" y2="58" stroke="var(--tp-verdigris)" stroke-width="1.66" stroke-opacity="0.74"/>\n'
        '              <circle id="tp-m11-tube-ring" cx="0" cy="0" r="10.4" fill="none" stroke="var(--tp-minium)" stroke-width="1.6" stroke-dasharray="3,2"/>\n'
        '            </g>\n'
        '            <text id="tp-m11-tube-text" x="28" y="182" font-size="10" fill="var(--tp-prussian)">δ = 0.020 · ⌊1/δ²⌋ = 2,500 dirs · dim_H = 3 (preprint)</text>\n'
        '            <line x1="340" y1="18" x2="340" y2="192" stroke="currentColor" stroke-opacity="0.22"/>\n'
        '            <text x="358" y="22" font-size="10.5" font-weight="600" fill="currentColor">Zero-Density Exponents c(σ)(1−σ) (o(1) Omitted)</text>\n'
        '            <line x1="366" y1="166" x2="646" y2="166" stroke="currentColor" stroke-opacity="0.38"/>\n'
        '            <line id="tp-m11-sigma-line" x1="506.0" y1="42" x2="506.0" y2="166" stroke="currentColor" stroke-opacity="0.32" stroke-dasharray="3,3"/>\n'
        '            <path id="tp-m11-huxley-curve" data-custom-curve="1" d="M 366.0 46.0 L 646.0 166.0" fill="none" stroke="var(--tp-minium)" stroke-width="2.0" stroke-dasharray="5,3"/>\n'
        f'            <path id="tp-m11-ingham-curve" data-custom-curve="1" d="{ingham_d}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.1" stroke-dasharray="2,2"/>\n'
        '            <path id="tp-m11-gm-curve" data-custom-curve="1" d="M 366.0 50.6 L 646.0 166.0" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.8"/>\n'
        '            <circle id="tp-m11-sigma-pt" cx="506.0" cy="108.3" r="5.0" fill="var(--tp-verdigris)"/>\n'
        '            <text x="488" y="46" font-size="10" fill="var(--tp-minium)">Huxley (12/5)(1−σ)</text>\n'
        '            <text x="488" y="61" font-size="10" fill="var(--tp-verdigris)">Guth–Maynard (30/13)(1−σ)</text>\n'
        '            <text x="488" y="76" font-size="10" fill="var(--tp-prussian)">Ingham 3(1−σ)/(2−σ)</text>\n'
        '            <text x="366" y="182" font-size="10" fill="currentColor">σ=0.50</text>\n'
        '            <text x="468" y="182" font-size="10" fill="currentColor">0.70</text>\n'
        '            <text x="502" y="182" font-size="10" fill="currentColor">0.75</text>\n'
        '            <text x="614" y="182" font-size="10" fill="currentColor">σ=1.00</text>\n'
        '            <text id="tp-m11-exp-text" x="28" y="206" font-size="10" fill="var(--tp-verdigris)">σ = 0.75 · Envelope min(Ingham, GM) = 0.5769 (GM &lt; Ingham) · Illustration, not data</text>\n'
        '          </svg>'
    )


FOLIO = {
    'folio_id': 'M.11',
    'slug': 'm11',
    'pillar': 'math',
    'category_code': 'M',
    'parent_folios': ['M.02', 'P.08'],
    'lineage_mode': 'CONTINUATION · Continues M.02 Riemann Zeta Zero-Density in Lean 4 & P.08 Wave Interference',
    'title': 'The 3D Kakeya Preprint of Wang and Zahl and the Guth–Maynard Zero-Density Estimate',
    'subtitle': (
        "Continuing Folios M.02 and P.08: Hong Wang and Joshua Zahl's 2025 preprint "
        '(arXiv:2502.17655) states an argument that every Kakeya set in three-dimensional '
        'space has Hausdorff dimension three. Separately, Larry Guth and James Maynard (Annals '
        "of Mathematics, 2026) lower the zeta zero-density estimate to 30/13 past Ingham's "
        '1940 bound at three-quarters; links drawn here are analogies.'
    ),
    'date_published': '2026-11-07',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': '3D KAKEYA & 30/13 · REV 1.1',
    'primary_kernel': 'tools/folios/math/m11.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': (
        'dim_H(K) = dim_M(K) = 3 for Kakeya K ⊂ ℝ³ (Wang–Zahl preprint) · '
        'N(σ, T) ≤ T^(30(1−σ)/13+o(1)) (Guth–Maynard)'
    ),
    'governing_law_latex': (
        r'\dim_H(K) = \dim_M(K) = 3 \\ \text{for Kakeya } K \subset \mathbb{R}^3 \\ '
        r'\text{(as stated in the Wang–Zahl preprint)}, \\ '
        r'N(\sigma, T) \le T^{\frac{30(1-\sigma)}{13} + o(1)} \;(\text{Guth–Maynard})'
    ),
    'colophon': {
        'identifier': 'M.11 · 3D Kakeya (arXiv:2502.17655) & Guth–Maynard 30/13 (arXiv:2405.20552)',
        'kernels': 'Wang–Zahl volume estimates for tube unions · Guth–Maynard Dirichlet-polynomial estimates',
        'benchmarks': (
            'dim_H(K) = 3 (preprint; refereed proof 2026; not verified here) · zero-density estimate 30/13 ≈ 2.3077 < 12/5 = 2.400 '
            '· short intervals x^(17/30+o(1))'
        ),
        'bridge': 'Continues M.02/P.08 · 3D needle tubes ↔ wave packets (analogy)',
    },
    'sliders': [
        {
            'label': 'Kakeya Tube Diameter (δ_tube)',
            'min': 0.005,
            'max': 0.1,
            'step': 0.005,
            'value': 0.02,
            'unit': 'δ = ',
        },
        {
            'label': 'Critical Strip Abscissa (σ_zeta)',
            'min': 0.52,
            'max': 0.98,
            'step': 0.01,
            'value': 0.75,
            'unit': 'σ = ',
        },
    ],
    'steps': [
        (
            "Stage 1 (Besicovitch's Needle Set & 3D Kakeya Question): A unit segment may turn "
            'inside a planar set of arbitrarily small area, and a set holding every direction '
            'can have measure zero, yet the 3D Kakeya conjecture asks whether Hausdorff '
            'dimension in ℝ³ must remain 3.'
        ),
        (
            'Stage 2 (Wang–Zahl 2025, arXiv:2502.17655): In a preprint (not yet verified here), '
            'Hong Wang and Joshua Zahl give volume estimates for δ-tubes in ℝ³ that avoid convex '
            'clustering, deducing Minkowski and Hausdorff dimension 3.'
        ),
        (
            'Stage 3 (Guth–Maynard 2026, arXiv:2405.20552): Large-value estimates for Dirichlet '
            'polynomials give the zero-density estimate N(σ, T) ≤ T^(30(1−σ)/13+o(1)), below '
            "Huxley's 12/5 = 2.40 and Ingham's 1940 estimate 3(1−σ)/(2−σ) for σ > 7/10."
        ),
        (
            'Stage 4 (Short-Interval Primes & Repository Caveat): Guth and Maynard deduce '
            'prime estimates in short intervals of length x^(17/30+o(1)). Neither work appears '
            'in the anthropics/formal-math README read on 2026-11-14.'
        ),
    ],
    'readouts': [
        {
            'label': '3D Kakeya Tube Scaling & Preprint Statement',
            'value': 'δ = 0.020: ⌊1/δ²⌋ = 2,500 dirs · 2D slab πδ = 0.0628 · dim_H = 3 (preprint)',
        },
        {
            'label': 'Zero-Density Exponents c(σ)(1−σ) (o(1) omitted)',
            'value': 'σ = 0.75: GM 0.5769 · Ingham 0.6000 · Huxley 0.6000 (GM < Ingham)',
        },
        {
            'label': 'Short-Interval Prime Asymptotics (Fixed Text)',
            'value': 'Fixed Text · length x^(17/30+o(1)), 17/30 ≈ 0.5667 (Guth–Maynard abstract)',
        },
        {
            'label': 'Lean 4 Repository Status (Fixed Text)',
            'value': 'Fixed Text · Not listed in anthropics/formal-math README (read 2026-11-14)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE M.11-A · TURNING A NEEDLE IN 3D & CAVEATS',
        'body': (
            'A needle may point in every direction inside zero volume, yet the Wang–Zahl '
            'preprint estimates tube unions to argue dimension 3. Wave packets concentrate '
            'about thin tubes in Fourier analysis; MRI claims have no source and are not made here.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.11-B · WHAT THE FORMAL-MATH README LISTS',
        'body': (
            'Read on 2026-11-14, the https://github.com/anthropics/formal-math README describes '
            'zeta23 as a Lean 4 formalization of Alpöge–Furman on simple critical-line zeros '
            '(arXiv:2608.13637), with Challenge/XiPrime.lean on ξ′; it lists neither '
            'Guth–Maynard nor Wang–Zahl, and https://github.com/openai/math was not yet reviewed here.'
        ),
    },
    'skill': {
        'filename': 'kakeya-3d-guth-maynard-zero-density-SKILL.md',
        'name': 'kakeya-3d-guth-maynard-zero-density',
        'description': (
            'AI-agnostic harmonic analysis and analytic number theory skill for the Wang-Zahl '
            '3D Kakeya preprint (dim_H(K) = 3 as stated there), the Guth-Maynard 30/13 Riemann '
            'zero-density estimate vs Ingham (1940) and Huxley (1972), and reading Lean 4 '
            'repository READMEs.'
        ),
        'rules': [
            (
                'Distinguish Kakeya delta-tube volume estimates in R^3 (arXiv:2502.17655, which '
                'states dim_H(K) = dim_M(K) = 3) from cylinder scaling |T| = (pi/4) delta^2 '
                'under the stated assumptions.'
            ),
            (
                'Evaluate zero-density estimates E(sigma) (omitting o(1)): Guth-Maynard '
                '(30/13)(1 - sigma) with 30/13 ≈ 2.3077, Huxley (12/5)(1 - sigma) with 12/5 = '
                '2.400, and Ingham 3(1 - sigma)/(2 - sigma), crossing at sigma = 7/10.'
            ),
            (
                'Before citing a Lean repository, read its README with caveats and date read '
                '(anthropics/formal-math read 2026-11-14 lists zeta23 as Alpöge–Furman and '
                'not yet Guth–Maynard or Wang–Zahl).'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (Redated 2026-11-14): Grounding revision. Earlier editions said '
                'anthropics/formal-math formalized these results; its README, read on 2026-11-14, '
                'instead describes zeta23 as Alpöge–Furman, so those claims are withdrawn along '
                'with prime-gap p^(17/30), sixth-order decoupling, MRI scan claims, and an '
                'invented 1917 Petrograd scene. Attributes Kakeya to the Wang–Zahl preprint and '
                'cites Guth & Maynard 2026 (DOI 10.4007/annals.2026.203.2.6).'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and Scite, arXiv abstracts and zeta23 README '
                'read on 2026-11-14; cites Guth & Maynard 2026 and Ingham 1940.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-07',
            'summary': (
                'REV 1.0 (Published 2026-11-07): Volume VI Mathematics folio continuing M.02 '
                'via Wang–Zahl (arXiv:2502.17655) and Guth–Maynard 30/13 (arXiv:2405.20552).'
            ),
            'opus': (
                'Initial edition. (REV 1.1 caveat: 17/30 is a short-interval prime estimate, '
                'not a prime-gap bound, and neither paper was verified here.)'
            ),
        },
    ],
    'volume': 6,
    'volume_code': 'VOL. 06',
    'reading_time': '10 MIN READ',
    'word_count': '2,470 WORDS',
    'scite': _SCITE,
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '2,470 WORDS',
    'parent_folios': ['M.02', 'P.08'],
    'lineage_mode': 'CONTINUATION · Continues M.02 Riemann Zeta Zero-Density in Lean 4 & P.08 Wave Interference',
    'scite': _SCITE,
    'why_it_matters': (
        'Pointing a thin rod in every spatial direction takes almost no volume, yet a 2025 preprint, followed in '
        '2026 by a shorter peer-reviewed proof, says the set still keeps dimension three. Alongside it, a '
        'separate zero-density estimate sharpens classical bounds on prime-linked zeros.'
    ),
    'act1_title': (
        'Act I — Turning a needle in almost no area'
    ),
    'act1_dropcap': (
        'In 1917, Sōichi Kakeya asked how small a flat patch of ground could be while still '
        'letting a unit needle turn completely around. At first glance, a round coin might seem '
        'hard to beat. Yet Abram Besicovitch showed around that time and in the 1920s that '
        'back-and-forth slides let the needle sweep every angle inside arbitrarily tiny area. '
        'In the limit, a planar set holding every direction may even have zero area. '
        'Lift that question into a room and a deeper puzzle appears about thin lines pointing '
        'toward every spot on a surrounding sphere. Even when a three-dimensional needle cluster '
        'occupies zero volume, could its fine geometry flatten toward a sheet, or must its '
        'dimension stay three? Two independent estimates in 2024 and 2025 studied how directional '
        'tubes fill space and how prime-counting sums avoid piling up at once.'
    ),
    'act1_plain_bridge': (
        'In plain words, picture turning a long wooden broomstick end for end inside a narrow '
        'hallway by making tiny three-point turns. Clever shunting could shrink the swept floor '
        'space almost to nothing. In three dimensions, this question asks how tightly you can pack '
        'lines pointing in every conceivable direction. You might ask why harmonic analysts care '
        'about thin needles. A high-frequency wave packet aimed one way behaves approximately '
        'like a thin straight tube in space, so tube overlap estimates suggest how strongly waves '
        'from many directions may reinforce. Beside that geometric preprint sits an independent '
        'number-theory estimate on prime-linked sums away from their central balance line. That '
        'pairing is an analogy with clear caveats, and this folio claims no effect on medical '
        'scanners or prime gaps. Each result stands on its own stated assumptions, yet both '
        'illustrate how analysts bound crowding.'
    ),
    'act1_body': (
        'Two separate papers appeared between May 2024 and February 2025. Larry Guth and James Maynard posted new '
        'large-value estimates for Dirichlet polynomials (arXiv:2405.20552; Annals of Mathematics, 2026, DOI '
        '10.4007/annals.2026.203.2.6). Their zero-density estimate lowers the uniform 12/5 slope of Martin Huxley '
        "(1972, DOI 10.1007/BF01418933) to 30/13, improves past Albert Ingham's 1940 estimate (DOI "
        '10.1093/qmath/os-11.1.201) above abscissa seven-tenths — including the long-standing pinch at '
        'three-quarters — and yields prime estimates in short intervals with exponent 17/30. Separately, in '
        'February 2025 Hong Wang and Joshua Zahl posted a preprint (arXiv:2502.17655, not verified here) giving '
        'volume estimates that deduce Hausdorff dimension three for Kakeya sets in three-space; a shorter, '
        'peer-reviewed proof by Larry Guth, Wang and Zahl followed in 2026 (DOI 10.1112/mtk.70138), also not '
        'checked here. Neither the Guth–Maynard paper nor the Wang–Zahl preprint appears in the '
        'https://github.com/anthropics/formal-math README read on 2026-11-14, which describes zeta23 on '
        'critical-line zeros after Brian Conrey (1989, DOI 10.1515/crll.1989.399.1).'
    ),
    'act1_stakes': (
        'Both papers place estimates on concentration by different tools. Bounding zeta zeros '
        'off the critical line asks how often Dirichlet polynomials may grow large; Kakeya '
        'geometry asks how much thin tubes might overlap without losing dimension. Lean 4 could '
        'check such arguments in principle, though neither paper was listed in the '
        'anthropics/formal-math README read on 2026-11-14.'
    ),
    'pullquote': (
        '"Packing needles across every direction in space (Wang–Zahl) and bounding large values '
        'of Dirichlet polynomials (Guth–Maynard) are independent estimates linked by one theme: '
        'limits on concentration."'
    ),
    'chronology': [('1917–1940',
          'Kakeya poses the needle problem; Besicovitch constructs measure-zero planar sets; Albert Ingham '
          'publishes his 1940 zero-density estimate holding at three-quarters.'),
         ('1972–1989',
          'Martin Huxley derives the uniform 12/5 zero-density slope; Brian Conrey proves that more than '
          'two-fifths of zeta zeros lie on the critical line.'),
         ('2024–2026',
          'Larry Guth and James Maynard (arXiv:2405.20552; Annals of Mathematics, 2026) obtain the 30/13 '
          'zero-density estimate and 17/30 short-interval prime exponent.'),
         ('2025',
          'Hong Wang and Joshua Zahl post a preprint (arXiv:2502.17655) with volume estimates for '
          'three-dimensional Kakeya sets.'),
         ('2026',
          'Larry Guth, Hong Wang and Joshua Zahl publish a shorter, peer-reviewed proof of the three-dimensional '
          'Kakeya conjecture in Mathematika (DOI 10.1112/mtk.70138).')],
    'act2_title': 'Act II — Cross-Field Intuition: Tube Multiplicity and Zero-Density Slopes',
    'act2_analogy': (
        'Push hundreds of slender clear glass rods through a soft clay ball on a workbench so '
        'each rod points a different way. Near the core, neighboring rods cross and share space. '
        'If you try pressing that bristling bundle onto a thin glass pane without losing '
        'directions, the outer tips fan back into three dimensions. Where the analogy stops: '
        'glass rods have fixed thickness and jam, whereas mathematical Kakeya sets may have zero '
        'volume under the stated assumptions.'
    ),
    'act2_plain_primer': (
        'Two independent sliders drive the simulated console below, reflecting two separate '
        'estimates rather than a coupled system. Kakeya Tube Diameter sweeps unit-cylinder width '
        'from five-thousandths to one-tenth, updating the approximate directional count scale '
        'and a flat-slab comparison while keeping dimension three as fixed preprint text. '
        'Critical Strip Abscissa sweeps position from fifty-two hundredths to ninety-eight '
        'hundredths, comparing the Guth–Maynard, Ingham, and Huxley zero-density estimates with '
        'sub-polynomial terms omitted and clear caveats on Readouts three and four.'
    ),
    'distill_diagram': {
        'analogy_title': 'Glass Rods Through a Clay Core (Analogy)',
        'analogy_sub': 'Rods aimed every way resist flattening into a thin sheet',
        'force_a_title': 'Kakeya Tube Diameter (δ_tube)',
        'force_a_sub': 'Unit cylinder |T| = (π/4)δ² and ⌊1/δ²⌋ directional cap scale',
        'force_b_title': 'Critical Strip Abscissa (σ_zeta)',
        'force_b_sub': 'Compares (30/13)(1−σ), 3(1−σ)/(2−σ), and (12/5)(1−σ) off Re(s)=1/2',
        'threshold_title': 'Preprint Dimension & σ = 0.70 Crossover',
        'threshold_pass': 'dim_H(K) = 3 (Wang–Zahl preprint) · GM < Ingham for σ > 0.70 (0.5769 < 0.6000 at 0.75)',
        'threshold_fail': 'Ingham tighter for σ < 0.70 · the two estimates are independent',
    },
    'act2_intuition': (
        'Under the stated assumptions of a unit-length circular cylinder of diameter δ (radius '
        'δ/2) in ℝ³, single-tube volume is |T| = (π/4)δ² with approximately ⌊1/δ²⌋ δ-separated '
        'directions on the sphere, so nominal volume sums stay about π/4 ≈ 0.7854 while a flat '
        'unit-radius slab of thickness δ shrinks as πδ (0.0628 at δ = 0.020). In arXiv:2502.17655, '
        'Wang and Zahl give volume estimates for δ-tubes in ℝ³ avoiding convex clustering, '
        'suggesting |⋃ T_i| ≳ δ^ε ∑ |T_i| and dim_H(K) = dim_M(K) = 3 (not verified in this '
        'browser). Separately, Guth and Maynard (DOI 10.4007/annals.2026.203.2.6) estimate how '
        'often ∑_{n≤N} a_n n^(−it) reaches about N^(3/4) for zeta zeros and primes.'
    ),
    'act2_deepening': (
        'Omitting o(1) caveats to compare main zero-density estimates E(σ) on σ ∈ [1/2, 1], '
        "Huxley's uniform line E_Hux(σ) = (12/5)(1−σ) and Guth–Maynard's uniform line "
        'E_GM(σ) = (30/13)(1−σ) both descend linearly to 0 at σ = 1, with 30/13 ≈ 2.3077 below '
        "12/5 = 2.400 throughout [1/2, 1). Against Ingham's concave estimate "
        'E_Ing(σ) = 3(1−σ)/(2−σ) (DOI 10.1093/qmath/os-11.1.201), Ingham stays lower on '
        '[1/2, 7/10), meets E_GM at σ = 7/10 = 0.70 at 9/13 ≈ 0.6923 (below Huxley 18/25 = '
        '0.7200), and crosses Huxley at σ = 3/4 = 0.75 at 3/5 = 0.6000 while Guth–Maynard drops '
        'to 15/26 ≈ 0.5769. Pairing Ingham below 0.70 with Guth–Maynard above 0.70 keeps the '
        'global slope at 30/13, consistent with short-interval prime length x^(17/30+o(1)) '
        '(1 − 13/30 = 17/30 ≈ 0.5667; this is not a prime-gap bound).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Kakeya Tube Diameter δ_tube): Sweep δ from 0.100 (⌊1/δ²⌋ = 100 dirs, '
            'slab πδ = 0.3142) past 0.020 (2,500 dirs, πδ = 0.0628) to 0.005 (40,000 dirs, '
            'πδ = 0.0157); dim_H = 3 remains fixed preprint text.'
        ),
        (
            'Experiment 2 (Crossover at σ = 0.70 & Pinch at σ = 0.75): Sweep σ from 0.52 (Ingham '
            '0.9730 < GM 1.1077) past σ = 0.70 (Ingham = GM = 9/13 ≈ 0.6923) to σ = 0.75 (GM '
            '15/26 ≈ 0.5769 < Ingham = Huxley = 0.6000).'
        ),
        (
            'Experiment 3 (Approach to σ = 1 & Fixed Readouts): Drag σ to 0.98 so all three '
            'estimates approach 0 (GM 0.0462, Huxley 0.0480, Ingham 0.0588), while Readouts 3 '
            'and 4 stay fixed text.'
        ),
    ],
    'act4_title': 'Act IV — Formal Blueprints and Open Mathematical Questions',
    'act4_human_ai': (
        'Neither Wang–Zahl (arXiv:2502.17655) nor Guth–Maynard (arXiv:2405.20552) is yet listed '
        'in the https://github.com/anthropics/formal-math README read on 2026-11-14. Read that '
        'day, the README describes zeta23 as a Lean 4 formalization of Alpöge–Furman, '
        'https://github.com/teorth/pfr describes a Lean 4 formalization of polynomial '
        'Freiman–Ruzsa, and https://github.com/deepseek-ai/DeepSeek-Prover-V2 suggests how '
        'automated tools might assist Lean 4 lemma search.'
    ),
    'act4_deepening': (
        'Turning multi-scale harmonic-analysis estimates into Lean 4 code could require large '
        'dependency blueprints. Any signal-processing use would depend on separate algorithms '
        'tested with their own caveats; this folio makes no claim about medical scanners. In 2026 '
        'Larry Guth, Hong Wang and Joshua Zahl published a shorter, peer-reviewed proof of the '
        'three-dimensional Kakeya conjecture (DOI 10.1112/mtk.70138), not checked here. Open '
        'questions remain on whether Kakeya estimates might extend to ℝ⁴ and how far the '
        'zero-density slope may fall from 30/13 ≈ 2.3077 toward 2.'
    ),
    'cf_bridge': (
        'Standalone harmonic-analysis and number-theory exposition (M.02 + P.08 → M.11); '
        'makes no clinical, scanner, or structural claims.'
    ),
    'sources': [
        'Bourgain, J., & Demeter, C. (2015). The proof of the l^2 Decoupling Conjecture. '
        'Annals of Mathematics, 182(1), 351–389. DOI: 10.4007/annals.2015.182.1.9.',
        'Wang, H., & Zahl, J. (2025). Volume estimates for unions of convex sets, and the '
        'Kakeya set conjecture in three dimensions. arXiv:2502.17655.',
        'Guth, L., Wang, H., & Zahl, J. (2026). A streamlined proof of the Kakeya set conjecture '
        'in R³. Mathematika, 73, e70138. DOI: 10.1112/mtk.70138.',
        'Guth, L., & Maynard, J. (2026). New large value estimates for Dirichlet polynomials. '
        'Annals of Mathematics, 203(2), 623–675. DOI: 10.4007/annals.2026.203.2.6. '
        '(Preprint arXiv:2405.20552, 2024.)',
        'Ingham, A. E. (1940). On the estimation of N(σ, T). The Quarterly Journal of '
        'Mathematics, os-11(1). DOI: 10.1093/qmath/os-11.1.201.',
        'Huxley, M. N. (1972). On the difference between consecutive primes. Inventiones '
        'Mathematicae, 15(2), 164–170. DOI: 10.1007/BF01418933.',
        'Conrey, J. B. (1989). More than two fifths of the zeros of the Riemann zeta function '
        'are on the critical line. Journal für die reine und angewandte Mathematik, 399, '
        '1–26. DOI: 10.1515/crll.1989.399.1.',
        'anthropics/formal-math, zeta23 project README (read 2026-11-14): Lean 4 formalization '
        'of Alpöge & Furman, "More than two thirds of the zeta zeros are simple and on the '
        'critical line" (arXiv:2608.13637), with Challenge/XiPrime.lean on zeros of ξ′. '
        'https://github.com/anthropics/formal-math. Repository statements; not verified here.',
        'The mathlib Community (2020). The Lean mathematical library '
        '(leanprover-community/mathlib4). CPP 2020, 367–381. DOI: 10.1145/3372885.3373824.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
        'context of citations and classifies their intent using deep learning '
        '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
        '10.1162/qss_a_00146.',
    ],
    'svg': _build_m11_svg(),
}

PLATE_CAPTION = {
    'alt': 'Dense cluster of randomly angled clear glass rods around an amber core on a round white plinth against black.',
    'caption': (
        'Conceptual Vision Plate M.11-V (Imagining What It Would Look Like) · AI-generated '
        'illustration (continuing Folios M.02 & P.08) imagining angled glass rods around an '
        'amber core; zero-density curves live in Plate M.11-A below.'
    ),
}

DISPATCH = {
    'kicker': 'HARMONIC ANALYSIS & NUMBER THEORY DISPATCH · 3D KAKEYA (ARXIV:2502.17655) & GUTH–MAYNARD 30/13',
    'headline': 'Wang–Zahl on the 3D Kakeya Conjecture & Guth–Maynard on Zero Density',
    'body': (
        'A preprint by Hong Wang and Joshua Zahl (arXiv:2502.17655) gives volume estimates '
        'for Kakeya sets in ℝ³, and Larry Guth and James Maynard (Annals of Mathematics, DOI '
        '10.4007/annals.2026.203.2.6) lower the uniform zero-density exponent from Huxley\'s '
        '12/5 (DOI 10.1007/BF01418933) to 30/13, which falls below Ingham\'s 1940 bound (DOI '
        '10.1093/qmath/os-11.1.201) only for σ above 7/10.'
    ),
}

META_3D = (
    'Schematic 3D Surface: Kakeya Tube Scale & Zero-Density Slope (illustration, not data)',
    'X: Tube Diameter δ · Z: Critical Strip σ · Y: Uncalibrated Illustrative Heightfield (Two Independent Estimates)',
)

ES_TRANSLATION = {
    'title_es': (
        'El preprint de Wang y Zahl sobre Kakeya en 3D y la estimación de densidad de ceros de '
        'Guth y Maynard'
    ),
    'subtitle_es': (
        'Continuando los Folios M.02 y P.08: el preprint de Hong Wang y Joshua Zahl '
        '(arXiv:2502.17655) expone estimaciones de dimensión de Hausdorff tres en tres '
        'dimensiones, y Larry Guth y James Maynard (Annals of Mathematics, 2026) bajan la estimación de densidad de ceros a 30/13, por debajo de la cota de Ingham (1940) en tres cuartos. Son resultados '
        'independientes unidos aquí por analogía.'
    ),
    'why_es': (
        'Apuntar una aguja en todas las direcciones requiere un volumen casi nulo, pero el preprint de Wang y '
        'Zahl de 2025, seguido en 2026 por una demostración más corta y arbitrada con Larry Guth, plantea '
        'dimensión tres; este folio no afirma efectos sobre resonancias magnéticas.'
    ),
    'plain_es': (
        'Imagina girar un palo de escoba dentro de un pasillo estrecho con pequeñas maniobras de '
        'tres puntos. Con giros hábiles, el área barrida en el piso puede reducirse casi a nada. '
        'Desde Besicovitch, los matemáticos se preguntaron si en tres dimensiones este conjunto '
        'de agujas apuntando en todas direcciones podía encogerse en una superficie plana, o si '
        'debía conservar dimensión tres (preprint de Wang y Zahl, arXiv:2502.17655). En análisis '
        'armónico, paquetes de ondas se comportan como tubos delgados; este folio no afirma '
        'efectos sobre escáneres médicos ni brechas entre primos.'
    ),
    'deep_es': (
        'Este folio presenta por separado dos resultados independientes: el preprint de Wang y '
        'Zahl sobre uniones de δ-tubos en ℝ³ (arXiv:2502.17655) y las estimaciones de polinomios '
        'de Dirichlet de Guth y Maynard (DOI 10.4007/annals.2026.203.2.6), con '
        'N(σ, T) ≤ T^(30(1−σ)/13+o(1)). Sin términos o(1), (30/13)(1−σ) cruza a Ingham '
        '3(1−σ)/(2−σ) en σ = 0.70 (9/13 ≈ 0.6923) y baja a 15/26 ≈ 0.5769 en σ = 0.75 frente a '
        '3/5 = 0.6000 de Ingham y Huxley, con primos en intervalos cortos x^(17/30+o(1)). '
        'Ninguno aparece en el README de anthropics/formal-math consultado el 2026-11-14.'
    ),
    'bridge_es': (
        'La pendiente 30/13 mejora 12/5 y supera a Ingham para σ > 0.70; ninguno aparece en el '
        'README de anthropics/formal-math consultado el 2026-11-14.'
    ),
    'act1_title_es': (
        'Acto I — Girar una aguja en casi nada de área'
    ),
 'act1_dropcap_es': 'En 1917, Sōichi Kakeya se preguntó qué tan pequeño podía ser un parche plano de terreno y aun así permitir que una aguja unitaria girara completamente. A primera vista, una moneda redonda parecería difícil de superar. Sin embargo, Abram Besicovitch demostró en esa época y en los años 20 que los deslizamientos de ida y vuelta permiten que la aguja recorra cada ángulo dentro de un área arbitrariamente pequeña. En el límite, un conjunto planar que contenga cada dirección puede incluso tener un área cero. Si llevas esa pregunta a una habitación, surge un acertijo más profundo sobre líneas delgadas que apuntan hacia cada punto de una esfera circundante. Incluso cuando un conjunto de agujas tridimensional ocupa un volumen cero, ¿podría su geometría fina aplanarse hacia una hoja, o debe su dimensión seguir siendo tres? Dos estimaciones independientes en 2024 y 2025 estudiaron cómo los tubos direccionales llenan el espacio y cómo las sumas de conteo de primos evitan acumularse al mismo tiempo.',
 'act1_body_es': (
     'Dos artículos independientes aparecieron entre mayo de 2024 y febrero de 2025. Larry Guth y James '
     'Maynard publicaron nuevas estimaciones de valores grandes para polinomios de Dirichlet '
     '(arXiv:2405.20552; Annals of Mathematics, 2026, DOI 10.4007/annals.2026.203.2.6). Su estimación de '
     'densidad cero reduce la pendiente uniforme de 12/5 de Martin Huxley (1972, DOI 10.1007/BF01418933) a '
     '30/13, mejora la estimación de 1940 de Albert Ingham (DOI 10.1093/qmath/os-11.1.201) por encima de la '
     'abscisa de siete décimas —incluyendo el prolongado estrangulamiento en tres cuartos— y produce '
     'estimaciones de primos en intervalos cortos con un exponente de 17/30. Por otro lado, en febrero de '
     '2025, Hong Wang y Joshua Zahl publicaron un preprint (arXiv:2502.17655, no verificado aquí) que ofrece '
     'estimaciones de volumen que deducen una dimensión de Hausdorff de tres para los conjuntos de Kakeya en '
     'el espacio tridimensional; en 2026 siguió una demostración más corta y arbitrada de Larry Guth, Wang y '
     'Zahl (DOI 10.1112/mtk.70138), tampoco verificada aquí. Ni el artículo de Guth y Maynard ni el preprint '
     'de Wang y Zahl aparecen en el README de https://github.com/anthropics/formal-math consultado el '
     '2026-11-14, el cual describe zeta23 sobre los ceros de la línea crítica siguiendo a Brian Conrey (1989, '
     'DOI 10.1515/crll.1989.399.1).'
 ),
 'act1_stakes_es': 'Ambos artículos establecen estimaciones sobre la concentración mediante herramientas distintas. Acotar los ceros de zeta fuera de la línea crítica implica preguntar qué tan seguido los polinomios de Dirichlet pueden crecer considerablemente; la geometría de Kakeya pregunta cuánto pueden solaparse los tubos delgados sin perder la dimensión. Lean 4 podría verificar tales argumentos en principio, aunque ninguno de los artículos estaba listado en el README de anthropics/formal-math consultado el 2026-11-14.',
 'pullquote_es': '"Empacar agujas en cada dirección del espacio (Wang–Zahl) y acotar los valores grandes de los polinomios de Dirichlet (Guth–Maynard) son estimaciones independientes vinculadas por un mismo tema: los límites de la concentración".',
 'act2_analogy_es': 'Empuja cientos de varillas delgadas de vidrio transparente a través de una bola de arcilla blanda sobre una mesa de trabajo, de modo que cada varilla apunte en una dirección diferente. Cerca del núcleo, las varillas vecinas se cruzan y comparten espacio. Si intentas presionar ese manojo erizado contra un panel de vidrio delgado sin perder las direcciones, las puntas exteriores se abren nuevamente en tres dimensiones. Donde termina la analogía: las varillas de vidrio tienen un grosor fijo y se traban, mientras que los conjuntos matemáticos de Kakeya pueden tener un volumen cero bajo los supuestos establecidos.',
 'act2_plain_primer_es': 'Dos deslizadores independientes controlan la consola simulada de abajo, reflejando dos estimaciones separadas en lugar de un sistema acoplado. El Diámetro del Tubo de Kakeya ajusta el ancho del cilindro unitario desde cinco milésimas hasta un décimo, actualizando la escala aproximada del conteo direccional y una comparación de losa plana, mientras mantiene la dimensión tres como texto fijo del preprint. La Abscisa de la Franja Crítica ajusta la posición desde cincuenta y dos centésimas hasta noventa y ocho centésimas, comparando las estimaciones de densidad cero de Guth–Maynard, Ingham y Huxley, con los términos subpolinomiales omitidos y advertencias claras en las Lecturas tres y cuatro.',
 'act2_intuition_es': 'Bajo los supuestos establecidos de un cilindro circular de longitud unitaria y diámetro δ (radio δ/2) en ℝ³, el volumen de un solo tubo es |T| = (π/4)δ² con aproximadamente ⌊1/δ²⌋ direcciones separadas por δ en la esfera, por lo que las sumas de volumen nominal se mantienen cerca de π/4 ≈ 0.7854, mientras que una placa plana de radio unitario y espesor δ se reduce como πδ (0.0628 cuando δ = 0.020). En arXiv:2502.17655, Wang y Zahl presentan estimaciones de volumen para tubos-δ en ℝ³ evitando la agrupación convexa, sugiriendo que |⋃ T_i| ≳ δ^ε ∑ |T_i| y dim_H(K) = dim_M(K) = 3 (no verificado en este navegador). Por separado, Guth y Maynard (DOI 10.4007/annals.2026.203.2.6) estiman con qué frecuencia ∑_{n≤N} a_n n^(−it) alcanza aproximadamente N^(3/4) para los ceros de zeta y los primos.',
 'act2_deepening_es': 'Omitiendo las advertencias de o(1) para comparar las estimaciones principales de densidad de ceros E(σ) en σ ∈ [1/2, 1], la línea uniforme de Huxley E_Hux(σ) = (12/5)(1−σ) y la línea uniforme de Guth–Maynard E_GM(σ) = (30/13)(1−σ) descienden linealmente hasta 0 en σ = 1, con 30/13 ≈ 2.3077 por debajo de 12/5 = 2.400 en todo el intervalo [1/2, 1). Frente a la estimación cóncava de Ingham E_Ing(σ) = 3(1−σ)/(2−σ) (DOI 10.1093/qmath/os-11.1.201), Ingham se mantiene más baja en [1/2, 7/10), coincide con E_GM en σ = 7/10 = 0.70 en 9/13 ≈ 0.6923 (por debajo de Huxley 18/25 = 0.7200), y cruza a Huxley en σ = 3/4 = 0.75 en 3/5 = 0.6000 mientras que Guth–Maynard cae a 15/26 ≈ 0.5769. Al combinar a Ingham por debajo de 0.70 con Guth–Maynard por encima de 0.70, la pendiente global se mantiene en 30/13, lo cual es consistente con la longitud de primos en intervalos cortos x^(17/30+o(1)) (1 − 13/30 = 17/30 ≈ 0.5667; esto no es una cota para la distancia entre primos).',
 'act4_human_ai_es': 'Ni Wang–Zahl (arXiv:2502.17655) ni Guth–Maynard (arXiv:2405.20552) aparecen todavía en el README de https://github.com/anthropics/formal-math consultado el 2026-11-14. En esa fecha, el README describe a zeta23 como una formalización en Lean 4 de Alpöge–Furman, https://github.com/teorth/pfr describe una formalización en Lean 4 de Freiman–Ruzsa polinomial, y https://github.com/deepseek-ai/DeepSeek-Prover-V2 sugiere cómo las herramientas automatizadas podrían ayudar en la búsqueda de lemas en Lean 4.',
 'act4_deepening_es': 'Convertir las estimaciones de análisis armónico multiescala en código de Lean 4 podría requerir planos de dependencias extensos. Cualquier uso en procesamiento de señales dependería de algoritmos independientes probados con sus propias advertencias; este folio no hace ninguna afirmación sobre escáneres médicos. En 2026 Larry Guth, Hong Wang y Joshua Zahl publicaron una demostración más corta y revisada por pares de la conjetura de Kakeya en tres dimensiones (DOI 10.1112/mtk.70138), no verificada aquí. Quedan preguntas abiertas sobre si las estimaciones de Kakeya podrían extenderse a ℝ⁴ y hasta qué punto la pendiente de densidad de ceros podría bajar de 30/13 ≈ 2.3077 hacia 2.',
 'disc_body_es': 'Un preprint de Hong Wang y Joshua Zahl (arXiv:2502.17655) presenta estimaciones de volumen para conjuntos de Kakeya en ℝ³, y Larry Guth y James Maynard (Annals of Mathematics, DOI 10.4007/annals.2026.203.2.6) bajan el exponente uniforme de densidad de ceros de los 12/5 de Huxley (DOI 10.1007/BF01418933) a 30/13, que queda por debajo de la cota de 1940 de Ingham (DOI 10.1093/qmath/os-11.1.201) solo cuando σ es mayor que 7/10.',
 'steps_es': [
     'Etapa 1 (El conjunto de aguja de Besicovitch y la pregunta de Kakeya en 3D): Un segmento unitario puede girar dentro de un conjunto planar de área arbitrariamente pequeña, y un conjunto que contenga todas las direcciones puede tener medida cero; sin embargo, la conjetura de Kakeya en 3D cuestiona si la dimensión de Hausdorff en ℝ³ debe permanecer en 3.',
     'Etapa 2 (Wang–Zahl 2025, arXiv:2502.17655): En un preprint (aún no verificado aquí), Hong Wang y Joshua Zahl presentan estimaciones de volumen para tubos-δ en ℝ³ que evitan la agrupación convexa, deduciendo que la dimensión de Minkowski y la de Hausdorff son 3.',
     'Etapa 3 (Guth–Maynard 2026, arXiv:2405.20552): Las estimaciones de valores grandes para polinomios de Dirichlet dan la estimación de densidad de ceros N(σ, T) ≤ T^(30(1−σ)/13+o(1)), por debajo de los 12/5 = 2.40 de Huxley y la estimación de 1940 de Ingham 3(1−σ)/(2−σ) para σ > 7/10.',
     'Etapa 4 (Primos en intervalos cortos y advertencia del repositorio): Guth y Maynard deducen estimaciones de primos en intervalos cortos de longitud x^(17/30+o(1)). Ninguno de los dos trabajos aparece en el README de anthropics/formal-math consultado el 2026-11-14.',
 ],
 'rules_es': [
     'Distingue las estimaciones de volumen de tubos-delta de Kakeya en R^3 (arXiv:2502.17655, que establece dim_H(K) = dim_M(K) = 3) del escalado de cilindros |T| = (pi/4) delta^2 bajo los supuestos establecidos.',
     'Evalúa las estimaciones de densidad de ceros E(sigma) (omitiendo o(1)): Guth-Maynard (30/13)(1 - sigma) con 30/13 ≈ 2.3077, Huxley (12/5)(1 - sigma) con 12/5 = 2.400, e Ingham 3(1 - sigma)/(2 - sigma), cruzándose en sigma = 7/10.',
     'Antes de citar un repositorio de Lean, lee su README con las advertencias y la fecha de consulta (anthropics/formal-math consultado el 2026-11-14 enumera a zeta23 como Alpöge–Furman y aún no incluye a Guth–Maynard o Wang–Zahl).',
 ],
 'walkthrough_es': [
     'Experimento 1 (Diámetro del tubo de Kakeya δ_tube): Desplaza δ desde 0.100 (⌊1/δ²⌋ = 100 dirs, placa πδ = 0.3142), pasando por 0.020 (2,500 dirs, πδ = 0.0628) hasta 0.005 (40,000 dirs, πδ = 0.0157); dim_H = 3 permanece como texto fijo del preprint.',
     'Experimento 2 (Cruce en σ = 0.70 y convergencia en σ = 0.75): Desplaza σ desde 0.52 (Ingham 0.9730 < GM 1.1077), pasando por σ = 0.70 (Ingham = GM = 9/13 ≈ 0.6923) hasta σ = 0.75 (GM 15/26 ≈ 0.5769 < Ingham = Huxley = 0.6000).',
     'Experimento 3 (Aproximación a σ = 1 y lecturas fijas): Arrastra σ hasta 0.98 para que las tres estimaciones se aproximen a 0 (GM 0.0462, Huxley 0.0480, Ingham 0.0588), mientras que las Lecturas 3 y 4 permanecen como texto fijo.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Varillas de vidrio a través de un núcleo de arcilla (Analogía)',
     'analogy_sub': 'Las varillas orientadas en todas direcciones se resisten a aplanarse en una hoja delgada',
     'force_a_title': 'Diámetro del tubo de Kakeya (δ_tube)',
     'force_a_sub': 'Cilindro unitario |T| = (π/4)δ² y escala de la tapa direccional ⌊1/δ²⌋',
     'force_b_title': 'Abscisa de la franja crítica (σ_zeta)',
     'force_b_sub': 'Compara (30/13)(1−σ), 3(1−σ)/(2−σ) y (12/5)(1−σ) fuera de Re(s)=1/2',
     'threshold_title': 'Dimensión del preprint y cruce en σ = 0.70',
     'threshold_pass': 'dim_H(K) = 3 (preprint de Wang–Zahl) · GM < Ingham para σ > 0.70 (0.5769 < 0.6000 en 0.75)',
     'threshold_fail': 'Ingham es más ajustado para σ < 0.70 · las dos estimaciones son independientes',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.11-A · GIRAR UNA AGUJA EN 3D Y ADVERTENCIAS',
     'body': 'Una aguja puede apuntar en todas las direcciones dentro de un volumen cero, pero el preprint de Wang–Zahl estima las uniones de tubos para argumentar la dimensión 3. Los paquetes de ondas se concentran alrededor de tubos delgados en el análisis de Fourier; las afirmaciones sobre resonancias magnéticas no tienen fuente y no se hacen aquí.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.11-B · QUÉ ENUMERA EL README DE FORMAL-MATH',
     'body': 'Consultado el 2026-11-14, el README de https://github.com/anthropics/formal-math describe a zeta23 como una formalización en Lean 4 de Alpöge–Furman sobre ceros simples de la línea crítica (arXiv:2608.13637), con Challenge/XiPrime.lean sobre ξ′; no enumera ni a Guth–Maynard ni a Wang–Zahl, y https://github.com/openai/math aún no se ha revisado aquí.',
 },
}
