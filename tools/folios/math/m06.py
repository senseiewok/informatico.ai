#!/usr/bin/env python3
"""Folio M.06 (MATH): Fine-Grained Complexity of 3SUM and All-Pairs Shortest Paths, and Step-Level Process Supervision (PRM800K)."""
from __future__ import annotations

SLUG = 'm06'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1137/15M1024524',
    'fetched_on': '2026-12-29',
    'citing_publications': 187,
    'total_smart_citations': 115,
    'supporting': 0,
    'mentioning': 115,
    'contrasting': 0,
    'unclassified': 0,
    'retracted': False,
    'summary': (
        'Scite index entry for Williams 2018 (DOI 10.1137/15M1024524), checked '
        '2026-12-29 [observed: Scite ML citation classification, accessed 2026-12-29]: '
        '187 citing publications and 115 classified citation statements (0 supporting, '
        '115 mentioning, 0 contrasting, 0 unclassified) with no retraction notice. '
        'These counts describe that one paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.06',
    'slug': 'm06',
    'pillar': 'math',
    'category_code': 'M',
    'title': 'Fine-Grained Complexity of 3SUM and All-Pairs Shortest Paths, and Step-Level Process Supervision (PRM800K)',
    'subtitle': (
        "Ryan Williams's circuit-complexity algorithm for All-Pairs Shortest Paths, a "
        "repository README's statement of a polynomial improvement for APSP and 3SUM, and "
        "OpenAI's step-level process-supervision paper. Comparisons with proof search or "
        "genomics are this folio's own analogies."
    ),
    'date_published': '2026-11-01',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.2',
    'status_badge': 'REDATED REV 1.2',
    'primary_kernel': 'tools/folios/math/m06.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'colophon': {
        'identifier': 'M.06 · Fine-Grained Complexity & PRM',
        'kernels': 'Williams APSP · Razborov F₂ Toy OR · Step-Level PRM',
        'benchmarks': 'SIAM 10.1137/15M1024524 · PRM800K (arXiv:2305.20050) · 5-city A→C→D→E = 8 min',
        'bridge': 'Search pruning ↔ screening many candidates (analogy only)',
    },
    'sliders': [
        {
            'label': 'Razborov F₂ Parity Trials (Toy B=10 OR Block)',
            'min': 1,
            'max': 10,
            'step': 1,
            'value': 5,
            'unit': 'r = ',
        },
        {
            'label': 'Independent Reasoning Chain Length (Steps)',
            'min': 5,
            'max': 40,
            'step': 1,
            'value': 20,
            'unit': 'L = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Min-Plus Semiring & Missing Inverse): Formulates All-Pairs Shortest Paths '
            'as (A ⋆ B)_{ij} = min_k (A_{ik} + B_{kj}). Because min has no additive inverse '
            '(min(a, x) = b has no solution when b > a), ring matrix-multiplication identities '
            'do not apply directly; on the 5-city map, direct A→E takes 15 min whereas 3-hop '
            'A→C→D→E takes 8 min.'
        ),
        (
            'Stage 2 (Razborov–Smolensky Polynomials over F₂): Williams (SIAM J. Comput. 2018, '
            'DOI 10.1137/15M1024524, abstract) uses Razborov–Smolensky polynomials over F₂ to '
            'reduce min-plus blocks to rectangular matrix products. In our B = 10 toy block, r = 5 '
            'random F₂ parity checks give degree ≤ 5 (637 of 1,023 non-constant F₂ terms) and '
            'nonzero miss 2⁻⁵ = 3.125% under the stated assumptions.'
        ),
        (
            'Stage 3 (Step-Level Process Scoring): A process reward model scores each step of a '
            'solution. Lightman et al. report that process supervision outperformed outcome '
            'supervision on problems from the MATH dataset (arXiv:2305.20050).'
        ),
        (
            "Stage 4 (Toy Chain Arithmetic): At n = 4,096, a naive cubic loop does 4,096³ = "
            "6.87 × 10^10 operations. In this folio's independent-step model with assumed per-step "
            'probabilities 0.99723 and 0.9566, an L = 20 chain holds at 0.99723²⁰ ≈ 94.6% versus '
            '0.9566²⁰ ≈ 41.2% (not measured values from Lightman et al.).'
        ),
    ],
    'readouts': [
        {
            'label': 'Razborov F₂ Toy OR Miss 2⁻ʳ (B=10 model)',
            'label_es': 'Fallo OR en F₂ de Razborov 2⁻ʳ (modelo B=10)',
            'value': '2⁻⁵ = 3.125% miss · 637 / 1,023 B=10 F₂ terms',
            'value_es': '2⁻⁵ = 3.125% fallo · 637 / 1,023 términos F₂ (B=10)',
        },
        {
            'label': 'L-Step Chain Survival (assumed model)',
            'label_es': 'Supervivencia de cadena L (modelo supuesto)',
            'value': '94.6% vs 41.2% (0.99723²⁰ vs 0.9566²⁰, assumed)',
            'value_es': '94.6% vs 41.2% (0.99723²⁰ vs 0.9566²⁰, supuesto)',
        },
        {
            'label': '5-City Min-Plus Closure D⁽⁴⁾ (Fixed Text)',
            'label_es': 'Cierre Min-Plus de 5 ciudades D⁽⁴⁾ (Texto fijo)',
            'value': 'Fixed Text · A→E direct 15 min → A→C→D→E 8 min (D⁽⁴⁾)',
            'value_es': 'Texto fijo · A→E directo 15 min → A→C→D→E 8 min (D⁽⁴⁾)',
        },
        {
            'label': '3SUM / APSP Preprint Status (Fixed Text)',
            'label_es': 'Estado del preprint 3SUM / APSP (Texto fijo)',
            'value': 'Fixed Text · arXiv:2610.06783 reported, not checked here',
            'value_es': 'Texto fijo · arXiv:2610.06783 reportado, no revisado aquí',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE M.06-A · SIAM DOI 10.1137/15M1024524',
        'body': (
            "Williams's abstract describes a randomized algorithm that computes the min-plus "
            'product, and so APSP, in time n^3/2^(Ω(log n)^(1/2)) on the real RAM, where earlier '
            'algorithms took O(n^3/log^c n) for c ≤ 2, using Razborov–Smolensky polynomials and '
            'rectangular matrix products over F_2; a deterministic version runs in '
            'n^3/2^(log^δ n) for some δ > 0.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.06-B · A LOOSE ANALOGY',
        'body': (
            'Comparing early search pruning with screening candidate sequences is an analogy '
            'only. Nothing here ran on a genome, and nothing here designs guide RNAs.'
        ),
    },
    'skill': {
        'filename': 'fine-grained-prm-SKILL.md',
        'name': 'fine-grained-prm',
        'description': (
            'AI-agnostic skill for tropical min-plus shortest-path semirings, Razborov-Smolensky '
            'F_2 OR-polynomial approximations, fine-grained complexity conjectures, and step-level '
            'chain-reliability models.'
        ),
        'rules': [
            (
                'Do not present the n^3/2^(Ω(√log n)) APSP bound as a practical speedup: it is an '
                'asymptotic result with an unspecified constant, and no speedup at a fixed n '
                'follows from it.'
            ),
            (
                'In the Razborov F_2 randomized OR model P_r(x) = 1 - prod_{t=1}^r (1 + <a_t, x>) '
                'mod 2, keep P_r(0) = 0, nonzero miss 2^(-r), and multilinear degree <= r '
                "separate from Williams's full circuit reduction."
            ),
            (
                'State fine-grained hypotheses (3SUM, APSP, SETH, ETH) as conjectures, label '
                'independent chain products p^L as model estimates under the stated assumptions, '
                'and report external claims not yet verified here as statements of their sources.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.2',
            'date': '2026-11-14',
            'summary': (
                'REV 1.2 (Redated 2026-11-14): Grounding revision. The speedup of 14.8x at '
                'n = 4,096, the validity figures 41.2% and 94.6%, and the bound 2^(0.385 n) were '
                'presented as results; none follows from the cited papers. The first two are now '
                'labeled as illustrative, with the per-step probabilities that produce the '
                'validity figures stated, and the third is removed. Williams (2018) is described '
                'as its abstract does, as a randomized algorithm that uses rectangular matrix '
                'products (the earlier text said it needs no fast matrix multiplication). The '
                'opening scene of two researchers in Berkeley and Stanford, the '
                "'QED verified' labels, the wrong DOI attached to an antisense oligonucleotide, "
                'and the claim that the method prunes genome-wide off-target edits in seconds '
                'are removed; the Cystic Fibrosis section is shortened to a labeled analogy. The '
                'Alman and Vassilevska Williams result is reported as a statement of the '
                'repository README and of the preprint, which this site has not checked.'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and the Scite index on 2026-11-14; the '
                'Williams abstract and the Lightman et al. arXiv abstract were read, and the '
                'Vassilevska Williams-Williams subcubic equivalences were checked with Scite '
                'check_claim. Vassilevska Williams & Williams (DOI 10.1145/3186893), Gajentaan & '
                'Overmars (DOI 10.1016/0925-7721(95)00022-2) and Lightman et al. '
                '(arXiv:2305.20050) were added to the source list.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-02',
            'summary': (
                'REV 1.1 (Redated 2026-11-02): Williams sub-cubic APSP circuit polynomials and '
                'step-level PRM800K process reward supervision with 4-Seat Frontier Council '
                'review. (REV 1.2: "certified" wording withdrawn.)'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified exp(c √log n) '
                'sub-cubic divisor and step-level survival probability prod_{k=1}^L p_k. '
                '(REV 1.2: "verified" wording withdrawn; the product formula is a model, and the '
                'divisor has no stated constant.)'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-01',
            'summary': (
                'REV 1.0 (Published 2026-11-01): Initial 5-Act monograph uniting Williams '
                'sub-cubic APSP circuit polynomials with step-level Process Reward verification.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified exp(c √log n) '
                'sub-cubic divisor and step-level survival probability prod_{k=1}^L p_k. '
                '(REV 1.2: "verified" wording withdrawn.)'
            ),
        },
    ],
    'governing_law': 'O(n³ / 2^(Ω(√log n))) APSP (randomized) · Step-Level PRM',
    'governing_law_latex': r"O\left(\frac{n^3}{2^{\Omega(\sqrt{\log n})}}\right)\;\text{APSP (randomized)}, \\ \text{Step-Level PRM}",
    'volume': 3,
    'volume_code': 'VOL. 03',
    'reading_time': '10 MIN READ',
    'word_count': '3,520 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '3,520 WORDS',
    'scite': dict(_SCITE),
    'why_it_matters': (
        'A direct 15-minute highway can lose to an 8-minute three-town detour, yet checking '
        'every intermediate stop across thousands of junctions grows with the cube of the '
        'network unless comparison blocks compress into finite-field algebra.'
    ),
    'act1_title': 'Act I — Twenty steps and one long chain',
    'act1_dropcap': (
        'Take a chain of twenty reasoning steps and suppose each step holds independently '
        'about ninety-five and two-thirds percent of the time. Multiply that step reliability '
        'twenty times in our simple model, and the whole chain may survive only about '
        'forty-one percent of the time. Lift each step to about ninety-nine and seven-tenths '
        'percent, and twenty steps could survive about ninety-five percent of the time under '
        'the stated assumptions. Those estimates come from assumed per-step numbers rather '
        'than laboratory measurements, yet they suggest why long chains fail fast without step '
        'checks. Beside that model sits a classic road-map question in computer science: '
        'finding the quickest route between every pair of towns when detours might beat a '
        'direct highway. The link between the two topics is only an analogy.'
    ),
    'act1_plain_bridge': (
        'This research is about the shortest route between every pair of towns in a large road '
        'network. Checking every possible intermediate stop one by one takes a number of steps '
        'that grows roughly with the cube of the number of towns. For big networks, that cubic '
        'growth becomes a stubborn wall. Standard fast matrix shortcuts fail here because taking '
        'the smaller of two travel times cannot be undone by subtraction. In 2018, Ryan Williams '
        'showed how random parity polynomials trim a slow-growing factor from that cubic time. A '
        'recent repository project note states a much larger polynomial saving, which this site '
        'reports without having checked its formal files. Alongside shortest paths, we show a '
        'simple step-by-step reliability model inspired by process supervision in artificial '
        'intelligence. Nothing on this page makes claims about navigation apps, logistics, or '
        'genetics.'
    ),
    'act1_body': (
        'In the early 1970s Stephen Cook and Richard Karp separated polynomial-time problems '
        'from NP-complete ones. Within polynomial time, fine-grained complexity asks whether '
        'specific exponents such as n^3 for All-Pairs Shortest Paths (APSP) or n^2 for 3SUM can '
        'be lowered. In 2010 Virginia Vassilevska Williams and Ryan Williams showed subcubic '
        'equivalences around APSP and triangle detection (DOI 10.1145/3186893).\n\n'
        "Ryan Williams's paper in the SIAM Journal on Computing (2018, DOI 10.1137/15M1024524) "
        'gives a randomized min-plus product algorithm running in time n^3/2^(Ω(√log n)) on the '
        'real RAM, improving on O(n^3/log^c n) for c ≤ 2 via Razborov–Smolensky polynomials and '
        'rectangular matrix products over F_2. The README of anthropics/formal-math lists a '
        '3sum-apsp project whose stated result, by Alman and Vassilevska Williams '
        '(arXiv:2610.06783), solves 3SUM in O(n^1.9992) and APSP in O(n^2.99942) steps on '
        'polynomially bounded integers, while the preprint abstract gives O(n^1.9992) and '
        'O(n^2.9995). A preprint by Chan, Itakura, Ma and Yu (arXiv:2610.42012) notes that '
        'these algorithms "were found by Anthropic, as reported by Alman and Vassilevska '
        'Williams (2026)". Both are reported statements not built or checked here. Separately, '
        'Lightman et al. (arXiv:2305.20050) compare step-level process supervision against '
        'final-answer outcome supervision on the MATH dataset.'
    ),
    'act1_stakes': (
        'Gajentaan and Overmars showed that many geometric problems are 3SUM-hard '
        '(DOI 10.1016/0925-7721(95)00022-2), while Vassilevska Williams and Williams tied many '
        'graph problems to APSP (DOI 10.1145/3186893). Any claim lowering those exponents needs '
        'independent expert scrutiny. Process supervision sits beside this here as an analogy '
        'about checking intermediate steps.'
    ),
    'pullquote': (
        "In this page's model, 20 independent steps at assumed validity 0.9566 hold about "
        '41.2% of the time, versus 94.6% at 0.99723.'
    ),
    'chronology': [
        (
            '1995',
            'Gajentaan & Overmars introduce 3SUM-hardness in computational geometry '
            '(DOI 10.1016/0925-7721(95)00022-2).',
        ),
        (
            '2010',
            'Virginia Vassilevska Williams & Ryan Williams show sub-cubic equivalences around '
            'APSP and triangle detection (journal version DOI 10.1145/3186893).',
        ),
        (
            '2018',
            'Ryan Williams gives a randomized O(n^3 / 2^{Omega(sqrt(log n))}) algorithm for '
            'APSP using Razborov–Smolensky polynomials (DOI 10.1137/15M1024524).',
        ),
        (
            '2023',
            'Lightman et al. report that process supervision outperforms outcome supervision on '
            'MATH problems (arXiv:2305.20050).',
        ),
        (
            '2026',
            'Alman & Vassilevska Williams (arXiv:2610.06783) give O(n^1.9992) for 3SUM and '
            'O(n^2.9995) for APSP in their abstract; the formal-math README states '
            'O(n^2.99942) for APSP. Chan, Itakura, Ma and Yu (arXiv:2610.42012) say the '
            'algorithms were "found by Anthropic". Not checked by this site.',
        ),
    ],
    'act2_title': 'Act II — Min-Plus Algebra, Razborov F₂ Parity Trials & Chain Survival',
    'act2_analogy': (
        'A regional rail timetable dispatcher comparing four thousand stations can bundle ten '
        'candidate transfer corridors onto punch cards and test even-or-odd parity across a '
        'stack in one pass instead of timing every pair separately. Where the analogy stops: a '
        'paper punch-card stack inspects one fixed schedule, whereas Razborov–Smolensky '
        'polynomials approximate a Boolean OR gate probabilistically over the two-element field '
        'so matrix algebra can batch blocks.'
    ),
    'act2_plain_primer': (
        'In the Deep Lab below, two sliders drive our finite teaching models. The first slider '
        'sets Razborov F₂ Parity Trials from 1 to 10 (default r = 5) on a 10-wire toy OR block, '
        'halving the nonzero miss rate 2⁻ʳ at each step (3.125% at r = 5, spanning 637 of 1,023 '
        'non-constant F₂ terms). The second slider sets Independent Reasoning Chain Length from '
        '5 to 40 steps (default L = 20), comparing assumed per-step probabilities 0.99723^L and '
        '0.9566^L (94.6% versus 41.2% at L = 20). Neither slider runs Williams\'s full APSP '
        'reduction; Readouts 3 and 4 stay fixed reference text.'
    ),
    'distill_diagram': {
        'analogy_title': 'Parity-Batched Corridor Cards',
        'analogy_sub': 'Random even-odd checks over F₂ restore cancellation that min-plus lacks',
        'force_a_title': 'Razborov F₂ Parity Trials (r)',
        'force_a_sub': 'Halves nonzero OR miss 2⁻ʳ per trial while bounding degree ≤ r on B=10 wires',
        'force_b_title': 'Chain Length (L steps)',
        'force_b_sub': 'Compounds per-step errors exponentially across L independent steps (p^L)',
        'threshold_title': 'Toy Block & Chain Benchmarks',
        'threshold_pass': 'Toy defaults r = 5 (3.125% miss, 637/1,023 terms) & L = 20 (94.6% vs 41.2%)',
        'threshold_fail': 'No min-plus inverse (min(3,x)=7 unsolvable); naive n=4,096³ is 6.87×10¹⁰ ops',
    },
    'act2_intuition': (
        'Why do fast ring matrix algorithms such as Strassen fail on shortest paths? In the '
        'tropical min-plus semiring (A ⋆ B)_{ij} = min_k (A_{ik} + B_{kj}), min has no additive '
        'inverse: min(3, x) = 7 has no solution. On our 5-city map, direct A→E costs 15 min and '
        'two-hop D⁽²⁾ keeps 15 min, while D⁽⁴⁾ finds the 3-hop detour A→C→D→E in 8 min. '
        'Williams (DOI 10.1137/15M1024524) reduces min-plus blocks to Boolean circuits and '
        'applies Razborov–Smolensky polynomials over F₂, where 1 + 1 = 0 restores subtraction. '
        'In our B = 10 toy OR block, r independent parity checks miss any nonzero input with '
        'probability 2⁻ʳ (3.125% at r = 5, spanning 637 of 1,023 non-constant F₂ terms). '
        'Separately, under the stated assumptions of independent steps, L = 20 gives '
        'approximately 94.6% (0.99723²⁰) versus about 41.2% (0.9566²⁰), both model estimates.'
    ),
    'act2_deepening': (
        'Fine-grained reductions link 3SUM, APSP, and the Strong Exponential Time Hypothesis. '
        "Williams's factor 2^(Ω(√log n)) is sub-polynomial, so it leaves the cubic APSP "
        'exponent 3 intact and suggests no concrete speedup at n = 4,096. Even at r = 10 where '
        'degree-≤10 polynomials span all 1,023 non-constant B = 10 terms, a random 10-trial draw '
        'still carries nonzero miss 2⁻¹⁰ (about 0.098%). By contrast, the 3sum-apsp project '
        'README states a polynomial exponent drop for APSP that is not verified and not yet '
        'checked by this site.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (5-City Detour & Missing Inverse): In the playground above, compare '
            'direct highway A→E (15 min) with the 3-hop shortest route A→C→D→E (8 min in D⁽⁴⁾).'
        ),
        (
            'Experiment 2 (Razborov F₂ Trials r): Open the Deep Lab and vary r from 1 to 10 '
            '(default 5: 3.125% nonzero miss, 637 of 1,023 non-constant B = 10 F₂ terms).'
        ),
        (
            'Experiment 3 (Chain Length L & Fixed Cards): Sweep L from 5 to 40 steps (default '
            '20: 94.6% vs 41.2% from assumed 0.99723^L and 0.9566^L); Readouts 3–4 stay fixed.'
        ),
    ],
    'act4_title': 'Act IV — Step Checking, Formal Libraries & Analogy Limits',
    'act4_human_ai': (
        'Language models proposing proof steps can be scored step by step while Lean 4 checks '
        'formal terms against its kernel. This folio ran neither a reward model nor the '
        '3sum-apsp Lean project; Lightman et al. report benchmark gains on MATH problems only. '
        'Mathlib (DOI 10.1145/3372885.3373824) provides shared Lean definitions.'
    ),
    'act4_deepening': (
        'Combining step-level scoring with a formal kernel might prune dead branches early in a '
        'search tree, though this untested possibility is not simulated here. Assessing the '
        'reported polynomial APSP exponent reduction in arXiv:2610.06783 awaits independent '
        'peer review, with caveats noted above.'
    ),
    'cf_bridge': (
        'This bridge is an analogy only. Bulcaen et al. (2024, Cell Reports Medicine, DOI '
        '10.1016/j.xcrm.2024.101544) study prime editing for CF-causing CFTR variants in human '
        'organoids and airway epithelial cells. The folio borrows only the loose picture of '
        'filtering many candidates early; it makes no claim about guide design or clinical '
        'care, and nothing here is medical advice.'
    ),
    'sources': [
        (
            'Series · Reading a machine-checked proof: M.12 (../m12/#reading-proof-m12) is the '
            'hub of a linked series; it explains how such proofs are checked and who made them '
            'possible. The other pages: M.01 (../m01/) and M.02 (../m02/).'
        ),
        (
            'Williams, R. (2018). Faster All-Pairs Shortest Paths via Circuit Complexity. SIAM '
            'Journal on Computing, 47(5), 1965–1985. DOI: 10.1137/15M1024524.'
        ),
        (
            'Williams, V. V., & Williams, R. R. (2018). Subcubic equivalences between path, '
            'matrix, and triangle problems. Journal of the ACM, 65(5). DOI: 10.1145/3186893.'
        ),
        (
            'Gajentaan, A., & Overmars, M. H. (1995). On a class of O(n²) problems in '
            'computational geometry. Computational Geometry, 5(3), 165–185. DOI: '
            '10.1016/0925-7721(95)00022-2.'
        ),
        (
            'Alman, J., & Vassilevska Williams, V. (2026). Truly subquadratic 3SUM and truly '
            'subcubic APSP via triangles in sparse lopsided graphs. arXiv:2610.06783. Listed as '
            'the 3sum-apsp project in anthropics/formal-math '
            '(https://github.com/anthropics/formal-math); README read 2026-11-14. Not built or '
            'checked by this site. The abstract gives O(n^1.9992) for 3SUM and O(n^2.9995) for '
            'APSP; the README states O(n^2.99942) for APSP.'
        ),
        (
            'Chan, T. M., Itakura, R., Ma, Z., & Yu, Y. (2026). 3SUM Made Simpler (Without '
            'Matrix Multiplication), k-SUM Hypothesis Refuted for Odd k, and Real 3SUM/APSP '
            'Derandomized. arXiv:2610.42012. Its abstract says the 3SUM and APSP algorithms '
            '"were found by Anthropic, as reported by Alman and Vassilevska Williams (2026)".'
        ),
        "Lightman, H., et al. (2023). Let's verify step by step (PRM800K). arXiv:2305.20050.",
        (
            'The mathlib Community (2020). The Lean mathematical library (CPP 2020), 367–381. '
            'DOI: 10.1145/3372885.3373824.'
        ),
        (
            'Bulcaen, M., et al. (2024). Prime editing functionally corrects cystic '
            'fibrosis-causing CFTR mutations in human organoids and airway epithelial cells. '
            'Cell Reports Medicine, 5(5), 101544. DOI: 10.1016/j.xcrm.2024.101544.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
            'context of citations and classifies their intent using deep learning '
            '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
            '10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg id="tp-m06-svg-stage" class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-label="Razborov F2 parity miss decay and independent step-chain survival curves '
        '(illustration, not data)" data-aria-en="Razborov F2 parity miss decay and independent '
        'step-chain survival curves (illustration, not data)" data-aria-es="Decaimiento de '
        'fallo por paridad F2 de Razborov y curvas de supervivencia de cadena independiente '
        '(ilustración, no datos)">\n'
        '            <text id="tp-m06-svg-note" x="70" y="18" font-size="10" fill="currentColor" '
        'fill-opacity="0.7" data-en="Illustration, not data" data-es="Ilustración, no datos">'
        'Illustration, not data</text>\n'
        '            <line x1="60" y1="185" x2="620" y2="185" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="25" x2="60" y2="185" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <path id="tp-svg-stage-1" d="M 115.0 46.9 L 181.4 48.8 L 247.9 50.7 '
        'L 314.3 52.6 L 380.7 54.4 L 447.1 56.2 L 513.6 58.0 L 580.0 59.7" fill="none" '
        'stroke="var(--tp-verdigris)" stroke-width="3"/>\n'
        '            <path id="tp-m06-low-curve" d="M 115.0 72.9 L 141.6 82.4 L 181.4 95.2 '
        'L 208.0 102.8 L 247.9 113.0 L 274.4 119.2 L 314.3 127.4 L 380.7 138.8 L 447.1 148.0 '
        'L 513.6 155.4 L 580.0 161.3" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="2.5" stroke-dasharray="5,4"/>\n'
        '            <circle id="tp-m06-high-dot" cx="314.3" cy="52.6" r="6" '
        'fill="var(--tp-verdigris)"/>\n'
        '            <circle id="tp-m06-low-dot" cx="314.3" cy="127.4" r="5.5" '
        'fill="var(--tp-minium)"/>\n'
        '            <text id="tp-m06-svg-high" x="235" y="40" font-size="11" '
        'fill="var(--tp-verdigris)" data-en="Assumed 0.99723^L: 94.6% at L = 20" '
        'data-es="Supuesto 0.99723^L: 94.6% en L = 20">Assumed 0.99723^L: 94.6% at L = 20</text>\n'
        '            <text id="tp-m06-svg-low" x="235" y="114" font-size="11" '
        'fill="var(--tp-minium)" data-en="Assumed 0.9566^L: 41.2% at L = 20" '
        'data-es="Supuesto 0.9566^L: 41.2% en L = 20">Assumed 0.9566^L: 41.2% at L = 20</text>\n'
        '            <text id="tp-m06-svg-foot" x="125" y="204" font-size="11" '
        'fill="currentColor" data-en="Razborov F₂ r = 5 (2⁻⁵ = 3.125% miss · 637 / 1,023 B=10 terms) · 5-city D⁽⁴⁾ = 8 min" '
        'data-es="Razborov F₂ r = 5 (2⁻⁵ = 3.125% fallo · 637 / 1,023 términos B=10) · 5 ciudades D⁽⁴⁾ = 8 min">'
        'Razborov F₂ r = 5 (2⁻⁵ = 3.125% miss · 637 / 1,023 B=10 terms) · '
        '5-city D⁽⁴⁾ = 8 min</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'Robot arm with a fine blade cutting a branch from a tree of teal glass on a white plinth.',
    'caption': (
        'Conceptual Vision Plate M.06-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a robot arm cutting one branch from a tree of glass branches: a loose '
        'picture of pruning unverified branches to leave a verified tree. It is not a result '
        'about any proof system.'
    ),
}

DISPATCH = {
    'kicker': (
        'FINE-GRAINED COMPLEXITY & PROCESS SUPERVISION · WILLIAMS APSP, A REPOSITORY STATEMENT, '
        'AND PRM800K · REPORTED, NOT CHECKED HERE'
    ),
    'headline': (
        "Williams's APSP Algorithm, a Repository's Statement on 3SUM and APSP, and Step-Level "
        'Process Supervision'
    ),
    'body': (
        "Ryan Williams's randomized All-Pairs Shortest Paths algorithm runs in time "
        'n^3 / 2^(Ω(√log n)) (SIAM J. Comput. DOI 10.1137/15M1024524). The README of '
        'anthropics/formal-math lists a 3sum-apsp project whose stated result, by Alman and '
        'Vassilevska Williams (arXiv:2610.06783), is a polynomial saving for 3SUM and APSP. '
        'Lightman et al. (PRM800K, arXiv:2305.20050) report that step-level process supervision '
        'outperformed outcome supervision on MATH problems. This site reports these results and '
        'has not checked the repository or the preprint.'
    ),
}

META_3D = (
    'Tropical (min,+) & F₂ Parity Relief (illustration, not data)',
    'X: Razborov F₂ Trials r (1–10) · Z: Chain Length L (5–40) · Y: Illustrative Relief (Not Data)',
)

ES_TRANSLATION = {
    'title_es': (
        'Complejidad de Grano Fino de 3SUM y de los Caminos Más Cortos entre Todos los Pares, y '
        'Supervisión de Procesos Paso a Paso (PRM800K)'
    ),
    'subtitle_es': (
        'El algoritmo de Ryan Williams, basado en complejidad de circuitos, para Caminos Más '
        'Cortos entre Todos los Pares (APSP), lo que afirma el README de un repositorio sobre '
        'una mejora polinomial para APSP y 3SUM, y el artículo de supervisión por pasos de '
        'OpenAI. Las comparaciones con la búsqueda de pruebas o la genómica son analogías de '
        'este folio.'
    ),
    'why_es': (
        'Una autopista directa de 15 minutos puede perder frente a un desvío de 8 minutos por '
        'tres pueblos, pero revisar cada parada intermedia en miles de cruces crece con el cubo '
        'de la red salvo que los bloques de comparación se compriman con álgebra sobre campos finitos.'
    ),
    'bridge_es': (
        'Es solo una analogía de este folio: Bulcaen et al. (2024, Cell Reports Medicine, DOI '
        '10.1016/j.xcrm.2024.101544) estudian edición prime para variantes de CFTR que causan '
        'fibrosis quística en organoides humanos y células de las vías respiratorias. El folio '
        'toma únicamente la imagen general de filtrar muchos candidatos temprano; no afirma nada '
        'sobre diseño de guías ni atención clínica, y nada aquí es consejo médico.'
    ),
    'plain_es': (
        'Esta investigación trata de la ruta más corta entre cada par de ciudades en una red '
        'grande de caminos. Revisar cada parada intermedia una por una toma un número de pasos '
        'que crece aproximadamente con el cubo del número de ciudades, lo que frena el cálculo '
        'en redes grandes. Los atajos matriciales habituales fallan aquí porque elegir el menor '
        'de dos tiempos de viaje no puede deshacerse con una resta. En 2018, Ryan Williams '
        'mostró cómo polinomios aleatorios de paridad recortan un factor lento a ese tiempo '
        'cúbico. Una nota reciente en un repositorio público afirma un ahorro polinomial mucho '
        'mayor, que este sitio reporta sin haber revisado sus archivos formales. Junto a las '
        'rutas mínimas, mostramos un modelo sencillo de confiabilidad paso a paso inspirado en '
        'la supervisión de procesos. Este folio no afirma nada sobre navegación, logística ni '
        'genética.'
    ),
    'deep_es': (
        'En el semianillo min-plus (A ⋆ B)_{ij} = min_k (A_{ik} + B_{kj}), min carece de '
        'inverso aditivo (min(3, x) = 7 no tiene solución); en nuestro mapa de 5 ciudades, A→E '
        'directo tarda 15 min y el desvío de tres tramos A→C→D→E baja a 8 min en D⁽⁴⁾. El '
        'algoritmo aleatorizado de Williams '
        '(DOI 10.1137/15M1024524) corre en n^3 / 2^(Ω(√log n)) con constante asintótica no '
        'especificada. En nuestro bloque de juguete B = 10 sobre F₂, r = 5 pruebas de paridad '
        'dan fallo 2⁻⁵ = 3.125% (637 de 1,023 términos F₂ no constantes), y en una cadena '
        'independiente de L = 20 pasos las probabilidades supuestas 0.99723 y 0.9566 dan 94.6% '
        'frente a 41.2%. El preprint de Alman y Vassilevska Williams da O(n^2.9995) para APSP, '
        'y Chan, Itakura, Ma y Yu (arXiv:2610.42012) citan ese hallazgo como atribuido a '
        'Anthropic; este sitio no lo ha revisado.'
    ),
    'act1_title_es': 'Acto I — Veinte pasos y una cadena larga',
    'act1_dropcap_es': (
        'Toma una cadena de veinte pasos de razonamiento y supón que cada paso acierta de forma '
        'independiente noventa y cinco punto sesenta y seis por ciento de las veces. Al '
        'multiplicar esa tasa veinte veces en nuestro modelo sencillo, la cadena completa '
        'sobrevive apenas cerca del cuarenta y uno por ciento de las veces. Si cada paso sube a '
        'noventa y nueve punto setecientos veintitrés por ciento, los veinte pasos sobreviven '
        'casi noventa y cinco por ciento de las veces. Son cifras calculadas con tasas '
        'supuestas, no mediciones experimentales, pero muestran por qué una cadena larga cae '
        'rápido sin revisión intermedia. Junto a esa cuenta aparece un problema clásico de '
        'cómputo: hallar la ruta más rápida entre todos los pares de pueblos cuando un desvío '
        'vence a la carretera directa. El puente entre ambos temas aquí es solo una analogía.'
    ),
    'act1_body_es': (
        'A inicios de los años 70, Stephen Cook y Richard Karp separaron los problemas de '
        'tiempo polinomial de los NP-completos. Dentro del tiempo polinomial, la complejidad de '
        'grano fino pregunta si exponentes como n^3 en Caminos Más Cortos entre Todos los Pares '
        '(APSP) o n^2 en 3SUM admiten rebajas. En 2010, Virginia Vassilevska Williams y Ryan '
        'Williams mostraron equivalencias subcúbicas alrededor de APSP y detección de triángulos '
        '(DOI 10.1145/3186893).\n\n'
        'El artículo de Ryan Williams en SIAM Journal on Computing (2018, DOI '
        '10.1137/15M1024524) presenta un algoritmo aleatorizado para el producto min-plus en '
        'tiempo n^3/2^(Ω(√log n)) sobre la RAM real, mejorando O(n^3/log^c n) para c ≤ 2 con '
        'polinomios de Razborov–Smolensky y productos matriciales rectangulares sobre F_2. El '
        'README de anthropics/formal-math lista un proyecto 3sum-apsp de Alman y Vassilevska '
        'Williams (arXiv:2610.06783) con cotas O(n^1.9992) para 3SUM y O(n^2.99942) para APSP '
        '(O(n^2.9995) en el resumen del preprint). Un preprint de Chan, Itakura, Ma y Yu '
        '(arXiv:2610.42012) señala que esos algoritmos fueron hallados por Anthropic según '
        'Alman y Vassilevska Williams (2026); este sitio no compiló ni revisó esas pruebas. Por '
        'separado, Lightman et al. (arXiv:2305.20050) comparan supervisión paso a paso frente a '
        'supervisión del resultado final en MATH.'
    ),
    'act1_stakes_es': (
        'Gajentaan y Overmars mostraron que muchos problemas geométricos son 3SUM-hard (DOI '
        '10.1016/0925-7721(95)00022-2), y Vassilevska Williams y Williams enlazaron problemas de '
        'grafos con APSP (DOI 10.1145/3186893). Rebajar esos exponentes exige revisión experta '
        'independiente. La supervisión de procesos aparece aquí como analogía sobre revisar '
        'pasos intermedios.'
    ),
    'pullquote_es': (
        'En el modelo de esta página, 20 pasos independientes con validez supuesta de 0.9566 '
        'se sostienen cerca del 41.2% de las veces, frente a 94.6% con 0.99723.'
    ),
    'act2_analogy_es': (
        'Un despachador ferroviario que compara cuatro mil estaciones puede agrupar diez '
        'corredores de transbordo en tarjetas perforadas y revisar la paridad par o impar del '
        'lote en una pasada en vez de cronometrar cada par por separado. Donde termina la '
        'analogía: un mazo de tarjetas revisa un horario fijo, mientras que los polinomios de '
        'Razborov–Smolensky aproximan una compuerta OR de forma probabilística sobre el campo '
        'de dos elementos para agrupar bloques matriciales.'
    ),
    'act2_plain_primer_es': (
        'En el Deep Lab de abajo, dos deslizadores controlan nuestros modelos finitos de '
        'enseñanza. El primero ajusta las Pruebas de Paridad F₂ de Razborov de 1 a 10 (por '
        'defecto r = 5) sobre un bloque OR de juguete de 10 entradas, reduciendo a la mitad el '
        'fallo no nulo 2⁻ʳ en cada paso (3.125% en r = 5, cubriendo 637 de 1,023 términos F₂ no '
        'constantes). El segundo ajusta la Longitud de Cadena Independiente de 5 a 40 pasos '
        '(por defecto L = 20), comparando las tasas supuestas 0.99723^L y 0.9566^L (94.6% frente '
        'a 41.2% en L = 20). Ningún deslizador ejecuta la reducción completa de Williams; las '
        'tarjetas 3 y 4 son texto fijo de referencia.'
    ),
    'act2_intuition_es': (
        '¿Por qué los algoritmos matriciales de anillos como el de Strassen no se aplican '
        'directo a rutas mínimas? En el semianillo tropical min-plus (A ⋆ B)_{ij} = min_k '
        '(A_{ik} + B_{kj}), min carece de inverso aditivo: min(3, x) = 7 no tiene solución. En '
        'nuestro mapa de 5 ciudades, A→E directo toma 15 min y D⁽²⁾ conserva 15 min, mientras '
        'que D⁽⁴⁾ halla el desvío de tres tramos A→C→D→E en 8 min. Williams (DOI '
        '10.1137/15M1024524) lleva bloques min-plus a circuitos booleanos y usa polinomios de '
        'Razborov–Smolensky sobre F₂, donde 1 + 1 = 0 devuelve la cancelación. En nuestro '
        'bloque OR de juguete B = 10, r pruebas independientes fallan con probabilidad 2⁻ʳ '
        '(3.125% en r = 5, con 637 de 1,023 términos F₂ no constantes). Por separado, con pasos '
        'independientes, L = 20 da 0.99723²⁰ ≈ 94.6% frente a 0.9566²⁰ ≈ 41.2%.'
    ),
    'act2_deepening_es': (
        'Las reducciones de grano fino enlazan 3SUM, APSP y la Hipótesis del Tiempo Exponencial '
        'Fuerte. El ahorro 2^(Ω(√log n)) de Williams es subpolinomial, deja intacto el exponente '
        'cúbico 3 y no fija una aceleración concreta en n = 4,096. Incluso en r = 10, donde los '
        'polinomios de grado ≤ 10 cubren los 1,023 términos no constantes de B = 10, un sorteo '
        'aleatorio de 10 pruebas aún deja un fallo no nulo 2⁻¹⁰ ≈ 0.098%. En cambio, el README '
        'de 3sum-apsp afirma una rebaja polinomial del exponente de APSP, no revisada aquí.'
    ),
    'act4_human_ai_es': (
        'Los modelos que proponen pasos de demostración pueden evaluarse paso a paso mientras '
        'Lean 4 revisa términos formales en su núcleo. Este folio no ejecutó un modelo de '
        'recompensa ni el proyecto 3sum-apsp en Lean; Lightman et al. reportan mejoras en el '
        'conjunto MATH. Mathlib (DOI 10.1145/3372885.3373824) aporta definiciones compartidas.'
    ),
    'act4_deepening_es': (
        'Unir calificación por pasos con un núcleo formal podría podar ramas fallidas temprano '
        'en una búsqueda, aunque este folio no evalúa tal sistema. Valorar la rebaja polinomial '
        'reportada en arXiv:2610.06783 requiere arbitraje experto independiente.'
    ),
    'disc_body_es': (
        'El algoritmo aleatorizado de caminos más cortos entre todos los pares de Ryan Williams '
        'corre en tiempo n^3 / 2^(Ω(√log n)) (SIAM J. Comput. DOI 10.1137/15M1024524). El '
        'README de anthropics/formal-math lista un proyecto 3sum-apsp de Alman y Vassilevska '
        'Williams (arXiv:2610.06783) con ahorro polinomial para 3SUM y APSP. Lightman et al. '
        '(PRM800K, arXiv:2305.20050) reportan que la supervisión paso a paso superó a la de '
        'resultado final en MATH. Este sitio reporta esos textos sin haber revisado el '
        'repositorio ni el preprint.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Semianillo Min-Plus y falta de inverso): Formula APSP como (A ⋆ B)_{ij} = '
            'min_k (A_{ik} + B_{kj}). Como min carece de inverso aditivo (min(a, x) = b no tiene '
            'solución si b > a), las identidades matriciales con resta no aplican directo; en las '
            '5 ciudades, A→E directo toma 15 min y el desvío de 3 tramos A→C→D→E baja a 8 min.'
        ),
        (
            'Etapa 2 (Polinomios de Razborov–Smolensky sobre F₂): Williams (SIAM J. Comput. '
            '2018, DOI 10.1137/15M1024524, resumen) usa polinomios sobre F₂ para reducir '
            'bloques min-plus a productos matriciales rectangulares. En nuestro bloque B = 10, '
            'r = 5 pruebas de paridad dan grado ≤ 5 (637 de 1,023 términos F₂ no constantes) y '
            'fallo no nulo 2⁻⁵ = 3.125%.'
        ),
        (
            'Etapa 3 (Calificación paso a paso): Un modelo de recompensa de proceso califica '
            'cada paso intermedio. Lightman et al. reportan que la supervisión de proceso superó '
            'a la de resultado final en problemas de MATH (arXiv:2305.20050).'
        ),
        (
            'Etapa 4 (Aritmética de cadena de juguete): En n = 4,096, un ciclo cúbico hace '
            '4,096³ = 6.87 × 10^10 operaciones. En nuestro modelo independiente con tasas '
            'supuestas 0.99723 y 0.9566, una cadena de L = 20 pasos da 0.99723²⁰ ≈ 94.6% frente '
            'a 0.9566²⁰ ≈ 41.2% (no son mediciones de Lightman et al.).'
        ),
    ],
    'rules_es': [
        (
            'No presentes la cota n^3/2^(Ω(√log n)) de APSP como aceleración práctica: es '
            'asintótica con constante no especificada y no fija ganancia en un n dado.'
        ),
        (
            'En el modelo OR aleatorio sobre F₂ P_r(x) = 1 - prod_{t=1}^r (1 + <a_t, x>) mod 2, '
            'mantén P_r(0) = 0, fallo no nulo 2^(-r) y grado multilineal <= r separados de la '
            'reducción completa de circuitos de Williams.'
        ),
        (
            'Presenta las hipótesis de grano fino (3SUM, APSP, SETH, ETH) como conjeturas, '
            'etiqueta p^L con sus probabilidades supuestas y reporta afirmaciones de '
            'repositorios externos como declaraciones de su fuente.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Desvío en 5 ciudades y falta de inverso): En el simulador de '
            'arriba, compara A→E directo (15 min) con el desvío de 3 tramos A→C→D→E (8 min en '
            'D⁽⁴⁾).'
        ),
        (
            'Experimento 2 (Pruebas de paridad F₂ r): Abre el Deep Lab y mueve r de 1 a 10 '
            '(por defecto 5: fallo no nulo 3.125%, 637 de 1,023 términos F₂ no constantes en '
            'B = 10).'
        ),
        (
            'Experimento 3 (Longitud de cadena L y tarjetas fijas): Recorre L de 5 a 40 pasos '
            '(por defecto 20: 94.6% vs 41.2% con 0.99723^L y 0.9566^L supuestos); las tarjetas '
            '3–4 quedan fijas.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Tarjetas de corredor por paridad',
        'analogy_sub': 'Las pruebas par-impar sobre F₂ recuperan la cancelación ausente en min-plus',
        'force_a_title': 'Pruebas de paridad F₂ de Razborov (r)',
        'force_a_sub': 'Reduce a la mitad el fallo OR no nulo 2⁻ʳ y acota el grado ≤ r en B=10 entradas',
        'force_b_title': 'Longitud de cadena (L pasos)',
        'force_b_sub': 'Acumula errores exponencialmente en L pasos independientes (p^L)',
        'threshold_title': 'Referencias del bloque y la cadena de juguete',
        'threshold_pass': 'Valores por defecto r = 5 (fallo 3.125%, 637/1,023 términos) y L = 20 (94.6% vs 41.2%)',
        'threshold_fail': 'Sin inverso en min-plus (min(3,x)=7 sin solución); n=4,096³ toma 6.87×10¹⁰ ops',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA M.06-A · SIAM DOI 10.1137/15M1024524',
        'body': (
            'El resumen de Williams describe un algoritmo aleatorizado que calcula el producto '
            'min-plus, y con ello APSP, en tiempo n^3/2^(Ω(log n)^(1/2)) sobre la RAM real, '
            'mejorando O(n^3/log^c n) para c ≤ 2 mediante polinomios de Razborov–Smolensky y '
            'productos matriciales rectangulares sobre F_2; una versión determinista corre en '
            'n^3/2^(log^δ n) para algún δ > 0.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA M.06-B · UNA ANALOGÍA APROXIMADA',
        'body': (
            'Comparar la poda temprana de búsqueda con filtrar secuencias candidatas es solo una '
            'analogía. Nada aquí se corrió en un genoma ni diseña ARN guía.'
        ),
    },
}
