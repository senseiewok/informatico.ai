#!/usr/bin/env python3
"""Folio M.04 (MATH): Polynomial Freiman–Ruzsa (PFR) Entropy Calculus and the 22-Million Equational Magma Graph."""
from __future__ import annotations

SLUG = 'm04'

PILLAR = 'math'

_SCITE = {
    'doi': '10.4007/annals.2025.201.2.5',
    'fetched_on': '2026-11-29',
    'citing_publications': 64,
    'supporting': 0,
    'mentioning': 16,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index for Gowers, Green, Manners & Tao (2025, DOI '
        '10.4007/annals.2025.201.2.5), fetched 2026-11-29 [observed: Scite ML citation '
        'classification, accessed 2026-11-29]: 64 citing publications (0 supporting, 16 '
        'mentioning, 0 contrasting statements) and no retraction notice. Counts describe '
        'that paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.04',
    'slug': 'm04',
    'pillar': 'math',
    'category_code': 'M',
    'title': (
        'Polynomial Freiman–Ruzsa (PFR) Entropy Calculus and the 22-Million Equational Magma '
        'Graph'
    ),
    'subtitle': (
        'A reading of the entropy proof of the Polynomial Freiman–Ruzsa conjecture in '
        'characteristic 2 (Gowers, Green, Manners and Tao), the public Lean 4 project whose '
        "README says it formalizes that proof, and the Equational Theories project's "
        '4,694 magma laws and 22,028,942 ordered pairs. The comparison with genetics is an '
        'analogy.'
    ),
    'date_published': '2026-11-01',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.2',
    'status_badge': 'REDATED REV 1.2',
    'primary_kernel': 'tools/folios/math/m04.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': 'PFR entropy proof · teorth/pfr README · 22,028,942 magma pairs',
    'colophon': {
        'identifier': 'M.04 · Additive Combinatorics & Algebra',
        'kernels': 'Ruzsa Entropy · teorth/pfr (README) · 22,028,942 Magma Pairs',
        'benchmarks': '65,535 nonempty subsets of F₂⁴ (307 cosets) and stated README ceiling',
        'bridge': 'Ruzsa entropic distance ↔ variant profiles (analogy only)',
    },
    'sliders': [
        {
            'label': 'Additive Doubling Constant K (|A + A| / |A|)',
            'min': 1.2,
            'max': 8.0,
            'step': 0.2,
            'value': 2.4,
            'unit': 'K = ',
        },
        {
            'label': 'Ruzsa Entropic Distance d_R(X, Y)',
            'min': 0.10,
            'max': 3.00,
            'step': 0.05,
            'value': 0.85,
            'unit': 'd_R = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Small Doubling): A subset A ⊂ F₂ⁿ satisfies |A + A| ≤ K|A|; Sanders (2012, '
            'DOI 10.2140/apde.2012.5.627) gave quasi-polynomial coset-progression bounds.'
        ),
        (
            'Stage 2 (Ruzsa Entropy, Tao 2010): Define d_R(X, Y) = H(X − Y′) − ½(H(X) + H(Y′)) '
            'for independent copies X, Y′ (DOI 10.1017/S0963548309990642).'
        ),
        (
            'Stage 3 (Strict F₂ⁿ Ceiling): For K = |A + A|/|A| > 1, 0 < d_R(U_A, U_A) < log₂ K holds '
            'strictly (65,228 of 65,535 nonempty subsets of F₂⁴; 307 cosets hit 0). Slider checks log₂ K only.'
        ),
        (
            'Stage 4 (Cosets & Magma Pairs): Per teorth/pfr README, ≤ 2·K¹² cosets cover A '
            '(2·K¹¹ via Liao); teorth/equational_theories tracks 4,694 × 4,693 = 22,028,942 pairs.'
        ),
    ],
    'readouts': [
        {
            'label': 'Marton–PFR Coset Ceiling (⌊2·K¹²⌋)',
            'value': '≤ 73,040 cosets (⌊2·K¹²⌋ at K = 2.4 · Liao README ⌊2·K¹¹⌋ = 30,433)',
        },
        {
            'label': 'Uniform Self-Doubling Bound (log₂ K)',
            'value': 'd_R = 0.85 < log₂(2.4) = 1.2630 bits (slack +0.4130 bits; strict in F₂ⁿ)',
        },
        {
            'label': 'Equational Theories Pairs (Fixed Text)',
            'value': 'Fixed Text · 22,028,942 ordered pairs (4,694 × 4,693; Lean progress not checked)',
        },
        {
            'label': 'Finite F₂⁴ & Repo Scope (Fixed Text)',
            'value': 'Fixed Text · Finite F₂⁴ has 65,535 nonempty sets (307 cosets); teorth/pfr not built here',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE M.04-A · WHAT THE PROJECT README STATES',
        'body': (
            'The teorth/pfr README describes a Lean 4 formalization with a human blueprint, stating '
            'that its main goal and a second stage with Jyun-Jie Liao\'s 12-to-11 exponent step '
            'were completed. Duration is not stated there.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.04-B · A LOOSE ANALOGY',
        'body': (
            'Comparing entropic distance from a subspace with grouping variant profiles is an '
            'analogy only: it claims no use for CFTR data, and nothing here is medical advice.'
        ),
    },
    'skill': {
        'filename': 'pfr-entropic-combinatorics-SKILL.md',
        'name': 'pfr-entropic-combinatorics',
        'description': (
            'AI-agnostic additive combinatorics and algebra skill for '
            'Ruzsa entropic distance, Polynomial Freiman-Ruzsa coset bounds, and '
            'equational magma implication graphs.'
        ),
        'rules': [
            (
                "Compute d_R(X, Y) = H(X - Y') - 0.5*(H(X) + H(Y')) in bits for independent X, Y' under "
                "stated assumptions; in F_2^n, any subset A with K = |A + A|/|A| > 1 satisfies "
                "0 < d_R(U_A, U_A) < log_2(K) strictly, with d_R(U_A, U_A) = 0 iff A = x_0 + H is an "
                "affine coset (K = 1)."
            ),
            (
                'Credit the characteristic-2 PFR settlement to Gowers, Green, Manners & Tao (2025) and '
                'the explicit <= 2 * K^12 bound (2 * K^11 via Liao) to the teorth/pfr README, with the '
                'caveat that external builds are not verified here; F_2^4 caps K at about 2.67 (8/3) '
                'while simplices B_k could reach (k^2 - k + 2)/(2k).'
            ),
            (
                'Count distinct ordered magma-law pairs as 4,694 * 4,693 = 22,028,942, and state when '
                'external Lean 4 repositories remain untested and not yet built locally.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.2',
            'date': '2026-11-14',
            'summary': (
                'REV 1.2 (Redated 2026-11-14): Grounding revision. The opening scene of '
                'Marton in a Budapest office in 1998, the claim that the Lean '
                'formalization took 21 days, and the claim that all 22,028,942 magma '
                'law pairs are resolved in a machine-checked graph are removed: the '
                'project READMEs do not say these things. The page now reports what the '
                'two READMEs state and that this site did not check them. The number '
                '22,028,942 is stated correctly as 4,694 × 4,693 ordered pairs (not '
                '4,694²). The links to data compression and encryption, the reference to '
                'anthropics/formal-math as part of these projects, and the AAV and '
                'lipid-nanoparticle passage are removed; the Cystic Fibrosis comparison '
                'is a labeled analogy.'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and the Scite index on 2026-11-14; both '
                'repository READMEs read on that date (teorth/pfr states the 2K^12 '
                'covering and the completed formalization; teorth/equational_theories '
                'states the 4,694 laws, 22,028,942 pairs and the 25 September 2024 launch). '
                'The Annals abstract was checked with Scite and states the result in '
                'characteristic 2.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-02',
            'summary': (
                'REV 1.1 (Redated 2026-11-02): Re-verified Polynomial Freiman-Ruzsa '
                "(PFR) entropic doubling, Marton's conjecture bounds, and "
                '22,028,942-edge magma implication graph with 4-Seat Frontier Council '
                'review.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'Ruzsa entropic triangle inequality submodularity and polynomial coset '
                'covering bound <= 2 * K^12. (REV 1.2: this "verified" wording is '
                'withdrawn; the bound is as stated in the project README.)'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-01',
            'summary': (
                'REV 1.0 (Published 2026-11-01): Initial publication of the PFR '
                'Entropic Calculus and 22,028,942-edge Equational Magma Graph '
                'monograph.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'Ruzsa entropic triangle inequality and 4,694² = 22,033,636 total magma '
                'law pairs (22,028,942 off-diagonal implications). (REV 1.2: the '
                'arithmetic is right, since 4,694 × 4,693 = 22,028,942; the "verified" '
                'wording is withdrawn.)'
            ),
        },
    ],
    'volume': 2,
    'volume_code': 'VOL. 02',
    'reading_time': '9 MIN READ',
    'word_count': '2,270 WORDS',
    'scite': _SCITE,
}

LONGFORM_DATA = {
    'reading_time': '9 MIN READ',
    'word_count': '2,270 WORDS',
    'scite': _SCITE,
    'act1_title': (
        'Act I — When a table of sums barely grows'
    ),
    'act1_dropcap': (
        'Write down a list of strings of zeros and ones, and add every string to every other, digit by digit, '
        'without carrying. Usually that table of sums explodes into many fresh strings. When it grows by only a '
        'modest factor instead, how orderly must the original list have been? It cannot be truly scattered. Older '
        'methods could only trap such a list inside a huge collection of shifted subspaces, a count that grew '
        'faster than any fixed power of the growth factor. Katalin Marton is credited with asking whether a plain '
        'polynomial count of shifted subspaces already covers it. In November 2023 Timothy Gowers, Ben Green, '
        'Freddie Manners, and Terence Tao posted a short manuscript that answered yes for these binary strings. '
        'Their move was to stop counting points and to measure Shannon information instead.'
    ),
    'act1_plain_bridge': (
        'In plain words, this puzzle asks how closely a messy collection of points must resemble a '
        'tidy, organized grid. Picture tossing a handful of coins onto a checkered tablecloth. Now '
        'combine the coordinates of every pair of coins on the cloth. If almost no new squares '
        'light up, those coins share a hidden geometric alignment. Marton asked how many shifted '
        'copies of one clean grid are needed to cover every single coin. Earlier arguments needed '
        'a ballooning pile of shifted grids. The entropy argument shows that a modest polynomial '
        'count in the expansion factor already covers the set. Around that result, two open '
        'projects use the Lean four assistant to check deductions by computer. One formalizes the '
        'entropy argument, while a second maps implications among thousands of algebraic rules. '
        'This folio makes no claim about data compression, streaming, or encryption.'
    ),
    'act1_body': (
        'The proof did not stay on paper. A public project set out to check it by computer in the Lean 4 proof '
        'assistant, and its README reports that formalization complete. A second project maps which of several '
        'thousand algebraic rules imply which others. Neither project was built or run for this page.\n\nTerence '
        'Tao (2010, DOI 10.1017/S0963548309990642) recast sumset bounds into discrete Shannon entropy, and Tom '
        'Sanders (2012, DOI 10.2140/apde.2012.5.627) gave quasi-polynomial coset-progression bounds. Gowers, '
        'Green, Manners, and Tao (Annals of Mathematics 2025, DOI 10.4007/annals.2025.201.2.5; arXiv:2311.05762) '
        "settled Marton's conjecture in characteristic two, noting in their abstract an extension to odd "
        'characteristic. The repository https://github.com/teorth/pfr reports its Lean 4 formalization and second '
        'stage completed, while https://github.com/teorth/equational_theories (launched 25 September 2024 per its '
        'README) tracks 4,694 magma laws across 22,028,942 ordered pairs. Neither repo was built here.'
    ),
    'act1_stakes': (
        'A blueprint splits a proof into small lemmas on a dependency graph for parallel '
        'formalization. Lean\'s kernel rejects invalid steps, while human readers still judge '
        'whether formal definitions match mathematical intent.'
    ),
    'pullquote': (
        'Replacing sumset cardinality with Shannon entropy turns a combinatorial covering '
        'question into a chain of information inequalities.'
    ),
    'pullquote_cite': 'Editorial Synthesis · Tao (2010) & Gowers, Green, Manners & Tao (2025)',
    'chronology': [
        (
            '1999',
            'Imre Ruzsa formulates group analogs of Freiman\'s theorem in Astérisque 258 (Marton\'s '
            'conjecture date is not stated in the 2025 Annals abstract).',
        ),
        (
            '2010–2012',
            'Terence Tao (DOI 10.1017/S0963548309990642) develops entropic sumset bounds; Tom '
            'Sanders (DOI 10.2140/apde.2012.5.627) gives quasi-polynomial Bogolyubov–Ruzsa bounds.',
        ),
        (
            'Nov 2023–2025',
            'Gowers, Green, Manners, and Tao (arXiv:2311.05762; DOI 10.4007/annals.2025.201.2.5) '
            'settle PFR in characteristic two.',
        ),
        (
            '2023–2024',
            'teorth/pfr README reports Lean 4 completion and Jyun-Jie Liao\'s 12-to-11 exponent '
            'step; teorth/equational_theories launches 25 September 2024 on 22,028,942 pairs.',
        ),
    ],
    'act2_analogy': (
        'Everyday analogy: smoothing a wrinkled bedsheet. Tugging one fold shifts it elsewhere, '
        'whereas a warm iron relaxes the cloth at once. Where it stops: cloth obeys friction, '
        'whereas Shannon entropy sums finite probability weights.'
    ),
    'act2_plain_primer': (
        'The first slider sets doubling constant from 1.2 to 8.0, updating Readout 1\'s '
        'twelfth-power README coset ceiling and eleventh-power refinement. The second slider tests '
        'a trial self-distance (0.10 to 3.00 bits) against the base-two logarithm of doubling in '
        'Readout 2. Readouts 3 and 4 stay fixed text.'
    ),
    'distill_diagram': {
        'analogy_title': 'Wrinkled Bedsheet Steam Ironing',
        'analogy_sub': 'Measuring global disorder across the sheet rather than single folds',
        'force_a_title': 'Doubling Constant K (|A+A|/|A|)',
        'force_a_sub': 'Bounds XOR support growth and sets ceiling log₂ K',
        'force_b_title': 'Ruzsa Entropic Distance d_R',
        'force_b_sub': 'Satisfies 0 < d_R(U_A, U_A) < log₂ K for every K > 1 in F₂ⁿ',
        'threshold_title': 'Marton Coset Covering Horizon',
        'threshold_pass': 'Covered by ≤ 2 K^12 cosets in F₂ⁿ (per teorth/pfr README)',
        'threshold_fail': 'Trial d_R ≥ log₂ K is impossible for uniform U_A',
    },
    'act2_intuition': (
        'Following Tao (2010, DOI 10.1017/S0963548309990642), define d_R(X, Y) = H(X − Y′) − '
        '½(H(X) + H(Y′)) in bits for independent X, Y′. On A ⊂ F₂ⁿ with |A + A| = K|A|, uniform '
        'draws X, X′ satisfy d_R(U_A, U_A) ≤ log₂ K. Equality requires X + X′ to be uniform on '
        'A + A, yet every pair a + a = 0 lands at 0, so Pr(X + X′ = 0) = 1/|A| forces |A + A| = |A| '
        '(K = 1). Thus 0 < d_R(U_A, U_A) < log₂ K holds strictly whenever K > 1.'
    ),
    'act2_deepening': (
        'Among all 65,535 nonempty subsets of F₂⁴, 307 affine cosets hit K = 1 and d_R = 0 (67 '
        'subspaces plus 240 translated cosets), while all 65,228 non-coset subsets obey 0 < d_R < '
        'log₂ K up to K = 16/6 ≈ 2.6667. Across K ∈ [1.2, 8.0], simplices B_k ⊂ F₂^{k−1} satisfy '
        'K(k) = (k² − k + 2)/(2k) and d_R = ((k − 1)/k) log₂(k/2) bits (1.0575 < 1.1375 at k = 5). '
        'Passing from small d_R to ≤ 2·K¹² cosets is the Gowers–Green–Manners–Tao tau-minimizer '
        'argument (DOI 10.4007/annals.2025.201.2.5).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Default K = 2.4): Readout 1 shows ⌊2 · 2.4¹²⌋ = 73,040 cosets (Liao '
            '⌊2 · 2.4¹¹⌋ = 30,433), and Readout 2 shows 0.85 < log₂(2.4) = 1.2630 bits (+0.4130 slack).'
        ),
        (
            'Experiment 2 (Exceed log₂ K): At K = 2.4, drag d_R to 1.50 bits; Readout 2 flags '
            'd_R ≥ 1.2630 bits as impossible for uniform U_A.'
        ),
        (
            'Experiment 3 (Scale K to 4.0): Readout 1 jumps to 33,554,432 cosets while Readouts 3 '
            'and 4 remain fixed text (22,028,942 pairs and finite F₂⁴ scope).'
        ),
    ],
    'act4_human_ai': (
        'Both projects build on Mathlib (DOI 10.1145/3372885.3373824). Lean\'s kernel flags sorry '
        'or extra axioms via #print axioms, with the caveat that humans might still misstate '
        'definitions and must judge fidelity; external repo builds are not verified here, and '
        'anthropics/formal-math is unrelated.'
    ),
    'act4_deepening': (
        'A dependency DAG suggests how contributors may check isolated lemmas or magma pairs '
        'among 4,694 × 4,693 = 22,028,942 implications without trusting prose summaries. Progress '
        'on teorth/equational_theories is not yet audited here, and odd-characteristic extensions '
        'remain untested here.'
    ),
    'cf_bridge': (
        'Analogy only: comparing entropic distance from a subspace with grouping variant profiles '
        'describes no gene-delivery design, sequence, or CFTR result, and is not medical advice.'
    ),
    'sources': [
        (
            'Ruzsa, I. Z. (1999). An analog of Freiman\'s theorem in groups. Astérisque, 258, 323–326.'
        ),
        (
            'Tao, T. (2010). Sumset and Inverse Sumset Theory for Shannon Entropy. Combinatorics, '
            'Probability and Computing, 19(4), 603–639. DOI: 10.1017/S0963548309990642.'
        ),
        (
            'Sanders, T. (2012). On the Bogolyubov–Ruzsa lemma. Analysis & PDE, 5(3), 627–655. '
            'DOI: 10.2140/apde.2012.5.627.'
        ),
        (
            'The mathlib Community (2020). The Lean mathematical library. Proceedings of the 9th ACM '
            'SIGPLAN CPP Conference (CPP 2020), 367–381. DOI: 10.1145/3372885.3373824.'
        ),
        (
            'Gowers, W. T., Green, B., Manners, F., & Tao, T. (2025). On a conjecture of Marton. '
            'Annals of Mathematics, 201(2), 515–549. DOI: 10.4007/annals.2025.201.2.5; arXiv:2311.05762.'
        ),
        (
            'Repository: teorth/pfr, The Polynomial Freiman-Ruzsa Conjecture '
            '(https://github.com/teorth/pfr). README read 2026-11-14; states 2K^12, completed '
            'formalization, and Liao\'s 2K^11 refinement. Not built here.'
        ),
        (
            'Repository: teorth/equational_theories, Equational theories project '
            '(https://github.com/teorth/equational_theories). README read 2026-11-14; states 4,694 '
            'laws and 4,694 × 4,693 = 22,028,942 ordered pairs. Not checked here.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
            'context of citations and classifies their intent using deep learning (https://scite.ai). '
            'Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Ruzsa entropic '
        'descent and the 22,028,942 ordered pairs of distinct magma laws">\n'
        '            <path d="M 70 50 C 180 55, 240 155, 360 165" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <circle cx="70" cy="50" r="6" fill="var(--tp-minium)"/>\n'
        '            <circle cx="215" cy="108" r="6" fill="var(--tp-prussian)"/>\n'
        '            <circle cx="360" cy="165" r="7" fill="var(--tp-verdigris)"/>\n'
        '            <text x="60" y="38" font-size="11" fill="var(--tp-minium)">Initial Set A: '
        '|A+A| ≤ K|A| (d_R &lt; log₂ K)</text>\n'
        '            <text x="165" y="95" font-size="11" fill="var(--tp-prussian)">τ-Minimizer '
        'Descent d_R(X,Y)</text>\n'
        '            <text x="248" y="190" font-size="11" fill="var(--tp-verdigris)">Coset Cover '
        '≤ 2·K¹² (d_R=0 on x₀+H)</text>\n'
        '            <rect x="430" y="40" width="210" height="145" fill="none" '
        'stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <circle cx="480" cy="80" r="8" fill="var(--tp-prussian)"/><circle cx="580" '
        'cy="80" r="8" fill="var(--tp-prussian)"/>\n'
        '            <circle cx="530" cy="145" r="9" fill="var(--tp-verdigris)"/>\n'
        '            <line x1="486" y1="86" x2="524" y2="138" stroke="currentColor" '
        'stroke-width="1.8"/>\n'
        '            <line x1="574" y1="86" x2="536" y2="138" stroke="currentColor" '
        'stroke-width="1.8"/>\n'
        '            <text x="448" y="60" font-size="11" fill="currentColor">4,694 × 4,693 = 22,028,942 '
        'pairs</text>\n'
        '            <text x="455" y="172" font-size="11" fill="var(--tp-verdigris)">Progress: see '
        'project dashboard</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a Polynomial Freiman-Ruzsa entropic coset '
        'covering lattice and the 22,028,942 ordered pairs of distinct magma laws would look like '
        '(artistic impression, not a formal plot)'
    ),
    'caption': (
        'Conceptual Vision Plate M.04-V (Imagining What It Would Look Like) · Artistic '
        'mathematical visualization imagining Ruzsa entropic distance contracting an '
        'approximate set A into <= 2 K^12 cosets of one subgroup, alongside the 22,028,942 '
        'ordered pairs of distinct magma laws (each pair asks whether one law implies the other; '
        "this folio reports, not checks, the project's answers)."
    ),
}

DISPATCH = {
    'kicker': (
        'POLYNOMIAL FREIMAN–RUZSA (PFR) · FINITE F₂⁴ ENTROPY BOUNDS & TWO REPORTED LEAN 4 PROJECTS'
    ),
    'headline': (
        "Gowers, Green, Manners & Tao's Shannon-Entropy Settlement of PFR, and Two Public Lean 4 Projects"
    ),
    'body': (
        'Gowers, Green, Manners & Tao (2025, DOI 10.4007/annals.2025.201.2.5) cover A ⊂ F₂ⁿ with '
        '|A + A| ≤ K|A| by ≤ 2·K¹² cosets per the teorth/pfr README (2·K¹¹ in stage two). In F₂⁴, '
        '307 cosets satisfy K = 1 and d_R = 0 while all 65,228 other nonempty subsets obey '
        '0 < d_R(U_A, U_A) < log₂ K; teorth/equational_theories states 4,694 × 4,693 = 22,028,942 '
        'magma pairs, and neither Lean repo was built here.'
    ),
}

META_3D = (
    'Polynomial Freiman–Ruzsa Entropic Gaussian Dome',
    'X/Z: Doubling Set Coset Coordinates · Y: Ruzsa Entropic Convolution Density',
)

ES_TRANSLATION = {
    'title_es': (
        'Cálculo de Entropía Polinomial de Freiman–Ruzsa (PFR) y el Grafo Ecuacional de 22 '
        'Millones de Leyes de Magmas'
    ),
    'subtitle_es': (
        'Una lectura de la demostración entrópica de la conjetura polinomial de '
        'Freiman–Ruzsa en característica 2 (Gowers, Green, Manners y Tao), del proyecto '
        'público en Lean 4 que, según su README, la formaliza, y de las 4,694 leyes de '
        'magmas y 22,028,942 pares ordenados del proyecto de Teorías Ecuacionales. La '
        'comparación con la genética es una analogía.'
    ),
    'why_es': (
        'La distancia entrópica de Ruzsa mide cuánto se aleja un conjunto finito de una clase '
        'lateral limpia: si al sumarse consigo mismo apenas crece, queda cubierto por una '
        'cantidad polinomial de clases laterales.'
    ),
    'bridge_es': (
        'Solo analogía: comparar distancia entrópica a un subespacio con perfiles de variantes '
        'no describe entrega génica, secuencias ni resultados sobre CFTR, y no es asesoría médica.'
    ),
    'plain_es': (
        'En palabras sencillas, este acertijo pregunta qué tanto debe parecerse una colección '
        'desordenada de puntos a una cuadrícula ordenada. Imagina arrojar monedas sobre un '
        'mantel cuadriculado y combinar las coordenadas de cada par. Si casi no aparecen casillas '
        'nuevas, las monedas guardan una alineación oculta. Marton preguntó cuántas copias '
        'desplazadas de una cuadrícula limpia bastan para cubrirlas. El argumento con entropía '
        'muestra que basta una cantidad polinomial en el factor de expansión. Dos proyectos en '
        'Lean cuatro acompañan esta historia: uno formaliza esa demostración y otro estudia '
        'miles de reglas algebraicas. Este folio no afirma nada sobre compresión de datos, '
        'transmisión ni cifrado.'
    ),
    'deep_es': (
        'Con Tao (2010, DOI 10.1017/S0963548309990642) y Sanders (2012, DOI 10.2140/apde.2012.5.627), '
        'en F₂ⁿ la distancia d_R(X, Y) = H(X − Y′) − ½(H(X) + H(Y′)) cumple 0 < d_R(U_A, U_A) < '
        'log₂ K cuando K = |A + A|/|A| > 1. Entre los 65,535 subconjuntos no vacíos de F₂⁴, 307 '
        'clases afines dan K = 1 y d_R = 0 y los 65,228 restantes cumplen 0 < d_R < log₂ K (máximo '
        'K = 16/6; la familia B_k extiende K). Gowers, Green, Manners y Tao (2025, DOI '
        '10.4007/annals.2025.201.2.5) cubren A ⊂ F₂ⁿ con |A + A| ≤ K|A| mediante ≤ 2·K¹² clases '
        'laterales según el README de teorth/pfr (2·K¹¹ vía Liao en su segunda etapa; al evaluar '
        'en K = 2.4 dan ⌊2·K¹²⌋ = 73,040 y ⌊2·K¹¹⌋ = 30,433), y teorth/equational_theories reporta '
        '4,694 × 4,693 = 22,028,942 pares; ningún repositorio Lean se compiló aquí.'
    ),
    'act1_title_es': (
        'Acto I — Cuando una tabla de sumas apenas crece'
    ),
 'act1_dropcap_es': (
     'Escribe una lista de cadenas de ceros y unos, y suma cada cadena con cada una de las demás, dígito por '
     'dígito y sin acarreos. Lo normal es que esa tabla de sumas estalle en muchas cadenas nuevas. Cuando solo '
     'crece por un factor moderado, ¿qué tan ordenada tenía que estar la lista original? No puede estar de '
     'verdad dispersa. Los métodos anteriores solo lograban encerrarla en una colección enorme de subespacios '
     'desplazados, cuya cantidad crecía más rápido que cualquier potencia fija del factor de crecimiento. A '
     'Katalin Marton se le atribuye la pregunta de si basta una cantidad polinomial de subespacios desplazados para cubrir la lista. En noviembre de 2023, Timothy Gowers, Ben Green, Freddie Manners y Terence Tao difundieron '
     'un manuscrito corto que respondió que sí para estas cadenas binarias. Su jugada fue dejar de contar '
     'puntos y medir información de Shannon.'
 ),
 'act1_body_es': (
     'La demostración no se quedó en el papel. Un proyecto público se propuso revisarla por computadora en el '
     'asistente de pruebas Lean 4, y su README reporta esa formalización como terminada. Un segundo proyecto '
     'estudia cuáles de varios miles de reglas algebraicas implican a cuáles otras. Ninguno de los dos se '
     'compiló ni se ejecutó para esta página.\n\nTerence Tao (2010, DOI 10.1017/S0963548309990642) reformuló '
     'límites de conjuntos suma con entropía de Shannon, y Tom Sanders (2012, DOI 10.2140/apde.2012.5.627) dio '
     'límites cuasipolinomiales de cosets. Gowers, Green, Manners y Tao (Annals of Mathematics 2025, DOI '
     '10.4007/annals.2025.201.2.5; arXiv:2311.05762) resolvieron la conjetura de Marton en característica dos '
     'y sugieren extenderla a impar. https://github.com/teorth/pfr reporta lista su formalización Lean 4 y '
     'segunda etapa; https://github.com/teorth/equational_theories (25 de septiembre de 2024) rastrea 4,694 '
     'leyes de magma en 22,028,942 pares ordenados. Ningún repositorio se compiló aquí.'
 ),
 'act1_stakes_es': 'Un esquema divide la demostración en lemas pequeños dentro de un grafo de dependencias para formalizar en paralelo. El núcleo de Lean rechaza pasos inválidos, pero los humanos deben juzgar si las definiciones formales coinciden con la intención matemática.',
 'pullquote_es': 'Cambiar la cardinalidad del conjunto suma por la entropía de Shannon convierte una pregunta de recubrimiento combinatorio en una cadena de desigualdades de información.',
 'act2_analogy_es': 'Alisar una sábana arrugada. Jalar un pliegue solo lo mueve de lugar, pero una plancha caliente relaja la tela al instante. Límite de la analogía: la tela obedece a la fricción; la entropía de Shannon suma pesos de probabilidad finitos.',
 'act2_plain_primer_es': 'Usa el primer deslizador para ajustar la constante de duplicación (1.2 a 8.0), actualizando el techo de cosets del README a la potencia doce y el refinamiento a la potencia once de la Lectura 1. Con el segundo, prueba una autodistancia (0.10 a 3.00 bits) frente al logaritmo en base dos de la duplicación en la Lectura 2. Las Lecturas 3 y 4 son texto fijo.',
 'act2_intuition_es': 'Siguiendo a Tao (2010, DOI 10.1017/S0963548309990642), define d_R(X, Y) = H(X − Y′) − ½(H(X) + H(Y′)) en bits para X, Y′ independientes. En A ⊂ F₂ⁿ con |A + A| = K|A|, las extracciones uniformes X, X′ cumplen d_R(U_A, U_A) ≤ log₂ K. La igualdad exige que X + X′ sea uniforme en A + A, pero como cada par a + a = 0, Pr(X + X′ = 0) = 1/|A| obliga a que |A + A| = |A| (K = 1). Así, 0 < d_R(U_A, U_A) < log₂ K se cumple estrictamente si K > 1.',
 'act2_deepening_es': 'De los 65,535 subconjuntos no vacíos de F₂⁴, 307 cosets afines alcanzan K = 1 y d_R = 0 (67 subespacios y 240 cosets trasladados); los 65,228 restantes cumplen 0 < d_R < log₂ K hasta K = 16/6 ≈ 2.6667. Para K ∈ [1.2, 8.0], los simplices B_k ⊂ F₂^{k−1} cumplen K(k) = (k² − k + 2)/(2k) y d_R = ((k − 1)/k) log₂(k/2) bits (1.0575 < 1.1375 en k = 5). Pasar de un d_R pequeño a ≤ 2·K¹² cosets es el argumento del tau-minimizer de Gowers–Green–Manners–Tao (DOI 10.4007/annals.2025.201.2.5).',
 'act4_human_ai_es': "Ambos proyectos usan Mathlib (DOI 10.1145/3372885.3373824). El kernel de Lean marca 'sorry' o axiomas adicionales con #print axioms; recuerda que los humanos pueden plantear mal las definiciones y deben juzgar la fidelidad. No verificamos compilaciones de repositorios externos y anthropics/formal-math no está relacionado.",
 'act4_deepening_es': 'Un DAG de dependencias permite revisar lemas aislados o pares de magma entre 4,694 × 4,693 = 22,028,942 implicaciones sin depender de resúmenes en prosa. El progreso en teorth/equational_theories no se ha auditado aquí, y las extensiones de característica impar siguen sin probarse.',
 'disc_body_es': 'Gowers, Green, Manners & Tao (2025, DOI 10.4007/annals.2025.201.2.5) cubren A ⊂ F₂ⁿ con |A + A| ≤ K|A| usando ≤ 2·K¹² cosets según el README de teorth/pfr (2·K¹¹ en la segunda etapa). En F₂⁴, 307 cosets cumplen K = 1 y d_R = 0, mientras que los otros 65,228 subconjuntos no vacíos cumplen 0 < d_R(U_A, U_A) < log₂ K; teorth/equational_theories indica 4,694 × 4,693 = 22,028,942 pares de magma, y no se compilaron repositorios de Lean.',
 'steps_es': [
     'Etapa 1 (Duplicación pequeña): Un subconjunto A ⊂ F₂ⁿ cumple |A + A| ≤ K|A|; Sanders (2012, DOI 10.2140/apde.2012.5.627) dio límites cuasi-polinomiales para progresiones de cosets.',
     'Etapa 2 (Entropía de Ruzsa, Tao 2010): Define d_R(X, Y) = H(X − Y′) − ½(H(X) + H(Y′)) para copias independientes X, Y′ (DOI 10.1017/S0963548309990642).',
     'Etapa 3 (Techo estricto de F₂ⁿ): Para K = |A + A|/|A| > 1, se cumple 0 < d_R(U_A, U_A) < log₂ K (65,228 de 65,535 subconjuntos no vacíos de F₂⁴; 307 cosets alcanzan 0). El deslizador solo revisa log₂ K.',
     'Etapa 4 (Cosets y pares de magma): Según el README de teorth/pfr, ≤ 2·K¹² cosets cubren A (2·K¹¹ vía Liao); teorth/equational_theories rastrea 4,694 × 4,693 = 22,028,942 pares.',
 ],
 'rules_es': [
     "Calcula d_R(X, Y) = H(X - Y') - 0.5*(H(X) + H(Y')) en bits para X, Y' independientes; en F_2^n, cualquier subconjunto A con K = |A + A|/|A| > 1 cumple 0 < d_R(U_A, U_A) < log_2(K) estrictamente, y d_R(U_A, U_A) = 0 si y solo si A = x_0 + H es un coset afín (K = 1).",
     'Atribuye la resolución de la PFR de característica 2 a Gowers, Green, Manners & Tao (2025) y el límite ≤ 2 * K^12 (2 * K^11 vía Liao) al README de teorth/pfr; advierte que no se verifican compilaciones externas. F_2^4 limita K a ≈ 2.67 (8/3), mientras que los simplices B_k podrían alcanzar (k^2 - k + 2)/(2k).',
     'Cuenta los pares ordenados de leyes de magma como 4,694 * 4,693 = 22,028,942, e indica si los repositorios de Lean 4 no se han probado ni compilado localmente.',
 ],
 'walkthrough_es': [
     'Experimento 1 (K = 2.4): La lectura 1 muestra ⌊2 · 2.4¹²⌋ = 73,040 cosets (Liao ⌊2 · 2.4¹¹⌋ = 30,433), y la lectura 2 muestra 0.85 < log₂(2.4) = 1.2630 bits (+0.4130 de holgura).',
     'Experimento 2 (Exceder log₂ K): Con K = 2.4, arrastra d_R hasta 1.50 bits; la lectura 2 marca d_R ≥ 1.2630 bits como imposible para un U_A uniforme.',
     'Experimento 3 (K = 4.0): La lectura 1 sube a 33,554,432 cosets; las lecturas 3 y 4 son texto fijo (22,028,942 pares y alcance finito de F₂⁴).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Planchado a vapor de una sábana arrugada',
     'analogy_sub': 'Mide el desorden global de la sábana, no pliegues individuales',
     'force_a_title': 'Constante de duplicación K (|A+A|/|A|)',
     'force_a_sub': 'Limita el crecimiento del soporte XOR y fija el techo log₂ K',
     'force_b_title': 'Distancia entrópica de Ruzsa d_R',
     'force_b_sub': 'Cumple 0 < d_R(U_A, U_A) < log₂ K para cada K > 1 en F₂ⁿ',
     'threshold_title': 'Horizonte de cobertura de cosets de Marton',
     'threshold_pass': 'Cubierto por ≤ 2 K^12 cosets en F₂ⁿ (según README de teorth/pfr)',
     'threshold_fail': 'Un d_R ≥ log₂ K de prueba es imposible para U_A uniforme',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.04-A · LO QUE INDICA EL README DEL PROYECTO',
     'body': 'El README de teorth/pfr describe una formalización en Lean 4 con plano humano; indica que se completó el objetivo principal y la segunda etapa (exponente de 12 a 11 de Jyun-Jie Liao). No menciona la duración.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.04-B · UNA ANALOGÍA APROXIMADA',
     'body': 'Comparar la distancia entrópica de un subespacio con la agrupación de perfiles de variantes es solo una analogía: no es para datos de CFTR y no es asesoría médica.',
 },
}
