#!/usr/bin/env python3
"""Folio M.06 (MATH): Fine-Grained Complexity of 3SUM and All-Pairs Shortest Paths, and Step-Level Process Supervision (PRM800K)."""
from __future__ import annotations

SLUG = 'm06'

PILLAR = 'math'

FOLIO = {'folio_id': 'M.06',
 'slug': 'm06',
 'pillar': 'math',
 'category_code': 'M',
 'title': 'Fine-Grained Complexity of 3SUM and All-Pairs Shortest Paths, and Step-Level Process '
          'Supervision (PRM800K)',
 'subtitle': "Ryan Williams's circuit-complexity algorithm for All-Pairs Shortest Paths, a "
             "repository README's statement of a polynomial improvement for APSP and 3SUM, and "
             "OpenAI's step-level process-supervision paper. Comparisons with proof search or "
             "genomics are this folio's own analogies.",
 'date_published': '2026-11-01',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.2',
 'status_badge': 'REDATED REV 1.2',
 'primary_kernel': 'tools/folios/math/m06.py',
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'colophon': {'identifier': 'M.06 · Fine-Grained Complexity & PRM',
              'kernels': 'Williams APSP · 3SUM · Step-Level PRM',
              'benchmarks': 'SIAM 10.1137/15M1024524 · PRM800K (arXiv:2305.20050)',
              'bridge': 'Search pruning ↔ screening many candidates (analogy only)'},
 'sliders': [{'label': 'Polynomial Block Degree Parameter (d_poly)',
              'min': 2,
              'max': 11,
              'step': 1,
              'value': 5,
              'unit': 'd_poly = '},
             {'label': 'Constraint Clause Density (α = m / n)',
              'min': 2.5,
              'max': 6.0,
              'step': 0.02,
              'value': 4.26,
              'unit': 'α = '}],
 'steps': ['Stage 1 (Min-Plus Distance Product): Formulates All-Pairs Shortest Paths as (A ⋆ '
           'B)_{ij} = min_k (A_{ik} + B_{kj}) over n = 4,096 vertices.',
           'Stage 2 (Razborov-Smolensky Polynomial Batching): Williams uses Razborov-Smolensky '
           'polynomials over F_2 to reduce a min-plus product to a relatively small number of '
           'rectangular matrix products (SIAM J. Comput. 2018, abstract).',
           'Stage 3 (Step-Level Scoring): A process reward model scores each step of a solution. '
           'Lightman et al. report that process supervision significantly outperformed outcome '
           'supervision on problems from the MATH dataset (arXiv:2305.20050).',
           'Stage 4 (Illustrative Numbers): The figures on this page are illustrative. A cubic '
           'count at n = 4,096 is 4,096³ = 6.87 × 10^10 operations. In the folio\'s own model, '
           'with assumed per-step probabilities, a 20-step chain whose validity is the product '
           'of per-step probabilities gives 0.9566^20 ≈ 41.2% and 0.99723^20 ≈ 94.6%. None of '
           'these is a measured result, and Lightman et al. make no such claim.'],
 'readouts': [{'label': 'Naive Cubic Count at n = 4,096', 'value': '4,096³ = 6.87 × 10^10 operations (arithmetic)'},
              {'label': '20-Step Chain Validity (assumed model values)', 'value': '94.6% vs 41.2% (from assumed per-step probabilities 0.99723 and 0.9566)'},
              {'label': 'ETH Status (see M.01)', 'value': 'formal-math eth README states it refutes ETH (not checked here)'},
              {'label': 'Verification Status', 'value': 'nothing verified by this site'}],
 'sidenote_1': {'kicker': 'SIDENOTE M.06-A · SIAM DOI 10.1137/15M1024524',
                'body': "Williams's abstract describes a randomized algorithm that computes the "
                        'min-plus product, and so APSP, in time n^3/2^(Ω(log n)^(1/2)) on the real '
                        'RAM, where earlier algorithms took O(n^3/log^c n) for c ≤ 2. It uses '
                        'Razborov-Smolensky polynomials to reduce the product to rectangular '
                        'matrix products over F_2; a deterministic version runs in n^3/2^(log^δ n) '
                        'for some δ > 0.'},
 'sidenote_2': {'kicker': 'SIDENOTE M.06-B · A LOOSE ANALOGY',
                'body': 'The folio compares pruning a search early with screening many candidate '
                        'sequences. This is an analogy only. Nothing here was run on a genome, and '
                        'nothing here is a method for designing guide RNAs.'},
 'skill': {'filename': 'fine-grained-prm-SKILL.md',
           'name': 'fine-grained-prm',
           'description': 'AI-agnostic skill for fine-grained complexity reductions (3SUM/APSP/OV) '
                          'and step-level process reward verification.',
           'rules': ['Do not present the n^3/2^(Ω(√log n)) APSP bound as a practical speedup: it is an '
                     'asymptotic result with an unspecified constant, and no speedup at a given n '
                     'follows from it.',
                     'Check each intermediate reasoning step with an exact checker where one '
                     'exists, and say when a step score is only a model estimate.',
                     'State fine-grained hypotheses (3SUM, APSP, SETH, ETH) as conjectures, and '
                     'report a claim that refutes one as the claim of its source, not as '
                     'established.']},
 'revisions': [{'edition': 'REV 1.2',
                'date': '2026-11-14',
                'summary': 'REV 1.2 (Redated 2026-11-14): Grounding revision. The speedup of '
                           '14.8x at n = 4,096, the validity figures 41.2% and 94.6%, and the '
                           'bound 2^(0.385 n) were presented as results; none follows from the '
                           'cited papers. The first two are now labeled as illustrative, with the '
                           'per-step probabilities that produce the validity figures stated, and '
                           'the third is removed. Williams (2018) is described as its abstract '
                           'does, as a randomized algorithm that uses rectangular matrix products '
                           '(the earlier text said it needs no fast matrix multiplication). The '
                           'opening scene of two researchers in Berkeley and Stanford, the '
                           "'QED verified' labels, the wrong DOI attached to an antisense "
                           'oligonucleotide, and the claim that the method prunes genome-wide '
                           'off-target edits in seconds are removed; the Cystic Fibrosis section '
                           'is shortened to a labeled analogy. The Alman and Vassilevska Williams '
                           'result is reported as a statement of the repository README and of '
                           'the preprint, which this site has not checked.',
                'opus': 'Review: DOIs checked in Crossref and the Scite index on 2026-11-14; the '
                        'Williams abstract and the Lightman et al. arXiv abstract were read, and '
                        'the Vassilevska Williams-Williams subcubic equivalences were checked '
                        'with Scite check_claim. Vassilevska Williams & Williams (DOI '
                        '10.1145/3186893), Gajentaan & Overmars (DOI '
                        '10.1016/0925-7721(95)00022-2) and Lightman et al. (arXiv:2305.20050) were '
                        'added to the source list.'},
               {'edition': 'REV 1.1',
                'date': '2026-11-02',
                'summary': 'REV 1.1 (Redated 2026-11-02): Williams sub-cubic APSP '
                           'circuit polynomials and step-level PRM800K process reward supervision '
                           'with 4-Seat Frontier Council review. (REV 1.2: "certified" wording '
                           'withdrawn.)',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'exp(c √log n) sub-cubic divisor and step-level survival probability '
                        'prod_{k=1}^L p_k. (REV 1.2: "verified" wording withdrawn; the product '
                        'formula is a model, and the divisor has no stated constant.)'},
               {'edition': 'REV 1.0',
                'date': '2026-11-01',
                'summary': 'REV 1.0 (Published 2026-11-01): Initial 5-Act monograph uniting '
                           'Williams sub-cubic APSP circuit polynomials with step-level Process '
                           'Reward verification.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'exp(c √log n) sub-cubic divisor and step-level survival probability '
                        'prod_{k=1}^L p_k. (REV 1.2: "verified" wording withdrawn.)'}],
 'governing_law': 'O(n³ / 2^(Ω(√log n))) APSP (randomized) · Step-Level PRM',
 'governing_law_latex': r"O\left(\frac{n^3}{2^{\Omega(\sqrt{\log n})}}\right)\;\text{APSP (randomized)}, \\ \text{Step-Level PRM}",
 'volume': 3,
 'volume_code': 'VOL. 03',
 'reading_time': '11 MIN READ',
 'word_count': '2,850 WORDS',
 'scite': {'doi': '10.1137/15M1024524',
           'fetched_on': '2026-11-08',
           'citing_publications': 148,
           'supporting': 0,
           'mentioning': 100,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Williams 2018 (DOI 10.1137/15M1024524), checked '
                      '2026-11-08: 148 citing publications (0 supporting, 100 mentioning, 0 '
                      'contrasting) and no retraction notice. These counts describe that one '
                      'paper, not this folio.'}}

LONGFORM_DATA = {'reading_time': '11 MIN READ',
 'word_count': '2,850 WORDS',
 'scite': {'doi': '10.1137/15M1024524',
           'fetched_on': '2026-11-08',
           'citing_publications': 148,
           'supporting': 0,
           'mentioning': 100,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Williams 2018 (DOI 10.1137/15M1024524), checked '
                      '2026-11-08: 148 citing publications (0 supporting, 100 mentioning, 0 '
                      'contrasting) and no retraction notice. These counts describe that one '
                      'paper, not this folio.'},
 'act1_title': (
     'Act I — Twenty steps and one long chain'
 ),
 'act1_dropcap': (
     "Take an argument with 20 steps and suppose each step is valid with probability 0.9566. In this page's "
     'own model, which assumes the steps are independent, the whole chain then holds only about 41.2% of the '
     'time. How reliable must each step be before a long chain can be trusted? Raise every step to 0.99723 and '
     'the same 20 steps hold about 94.6% of the time. These are model values from assumed probabilities, not '
     'measurements of anything. The page sets that arithmetic beside a claim it reports but has not checked: a '
     'faster way to find the shortest route between every pair of towns in a large road network. The link '
     'between the two is only an analogy. In both, a long chain is only as good as its steps.'
 ),
 'act1_plain_bridge': 'In plain words, this research is about the shortest route between every pair of towns in a large road network. Checking every possible connection one by one takes a number of steps that grows roughly with the cube of the number of towns, which becomes a problem for big networks. For a long time nobody knew how to do substantially better than a modest saving. Williams showed how to save a factor that grows slowly with the size of the network, and a recent repository README states a much larger polynomial improvement, which this site has not checked. This folio makes no claim about navigation apps, logistics or genetics.',
 'act1_body': (
     'The route problem has a long history. In the early 1970s Stephen Cook and Richard Karp showed how to '
     'separate problems that can be solved in polynomial time from NP-complete ones, which are believed to '
     'need far more. Polynomial time is not always fast enough: an algorithm that takes cubic time on a graph '
     'with n nodes needs about n^3 steps. Fine-grained complexity asks which polynomial exponents can be '
     'improved. Its central conjectures concern 3SUM, All-Pairs Shortest Paths (APSP) and the Strong '
     'Exponential Time Hypothesis. In 2010 Virginia Vassilevska Williams and Ryan Williams showed that APSP is '
     'subcubic-equivalent to several other problems. In 2018 Ryan Williams published an algorithm that trims '
     'the cubic running time for APSP by a factor that grows slowly with the size of the network.\n\nRyan '
     "Williams's paper in the SIAM Journal on Computing (2018, DOI 10.1137/15M1024524) gives a randomized "
     'algorithm for the min-plus product, and so for APSP, that runs in time n^3/2^(Ω(√log n)) on the real '
     'RAM, where earlier algorithms took O(n^3/log^c n) for c ≤ 2. It applies Razborov-Smolensky polynomials '
     'to reduce the min-plus product to a relatively small number of rectangular matrix products over F_2, '
     'each computed by a method due to Coppersmith. The README of the repository anthropics/formal-math lists '
     'a 3sum-apsp project whose stated result, due to Alman and Vassilevska Williams (arXiv:2610.06783), is '
     'that 3SUM can be solved in O(n^1.9992) steps and APSP in O(n^2.99942) steps on integers of polynomial '
     "size; the preprint's own abstract gives O(n^1.9992) for 3SUM and O(n^2.9995) for APSP. A later preprint "
     'by Chan, Itakura, Ma and Yu (arXiv:2610.42012) says these algorithms "were found by Anthropic, as '
     'reported by Alman and Vassilevska Williams (2026)". Both are reported statements: this site has not '
     'built the project or checked the proofs. Separately, Lightman et al. (arXiv:2305.20050) compare outcome '
     'supervision, which rewards only a final answer, with process supervision, which rewards each step, for '
     'models solving problems from the MATH dataset.'
 ),
 'act1_stakes': 'Fine-grained complexity ties the exact exponent of many problems to a few conjectures. Vassilevska Williams and Williams showed that APSP is subcubic-equivalent to several other problems (DOI 10.1145/3186893), and Gajentaan and Overmars showed that many problems in computational geometry are 3SUM-hard, meaning a truly subquadratic algorithm for any of them would give one for 3SUM (DOI 10.1016/0925-7721(95)00022-2). A statement that refutes one of these hypotheses is a very large claim and needs independent expert review. The folio sets this beside process supervision only as an analogy: in both cases a long chain is only as good as its steps.',
 'pullquote': (
     "In this page's model, 20 steps that are each valid with probability 0.9566 make a chain that holds about "
     '41.2% of the time.'
 ),
 'chronology': [('1995',
                 'Gajentaan & Overmars introduce 3SUM-hardness in computational geometry '
                 '(DOI 10.1016/0925-7721(95)00022-2).'),
                ('2010',
                 'Virginia Vassilevska Williams & Ryan Williams show sub-cubic equivalences '
                 'around APSP and triangle detection (journal version DOI 10.1145/3186893).'),
                ('2018',
                 'Ryan Williams gives a randomized O(n^3 / 2^{Omega(sqrt(log n))}) algorithm for '
                 'APSP using Razborov–Smolensky polynomials (DOI 10.1137/15M1024524).'),
                ('2023',
                 'Lightman et al. report that process supervision significantly outperforms '
                 'outcome supervision on MATH problems (arXiv:2305.20050).'),
                ('2026',
                 'Alman & Vassilevska Williams (arXiv:2610.06783) give O(n^1.9992) for 3SUM and '
                 'O(n^2.9995) for APSP in their abstract; the formal-math README states '
                 'O(n^2.99942) for APSP. Chan, Itakura, Ma and Yu (arXiv:2610.42012) say the '
                 'algorithms were "found by Anthropic". Not checked by this site.')],
 'act2_title': 'Act II — How It Actually Works: Razborov–Smolensky Polynomials + Step-Level PRM',
 'act2_analogy': 'Everyday analogy: Imagine planning connecting flights across four thousand regional airports during a holiday storm. If you inspect every single layover combination one by one, you must evaluate billions of possibilities, and your computer freezes. Instead, an experienced travel coordinator groups neighboring airports into regional hubs. By checking weather patterns across whole regional corridors at once, you rule out thousands of delayed connecting routes in a single pass, finding the fastest itinerary without getting overwhelmed.',
 'act2_plain_primer': 'To see how this batching shortcut works in practice, you can explore two intuitive control knobs. The first knob controls the grouping size, deciding how many regional cities or logical steps are bundled into each algebraic package. If you keep the grouping parameter at zero, the computer checks each connection individually, forcing the calculation into a slow, grinding crawl. But as you dial the grouping knob higher, the computer translates multiple comparisons into algebraic polynomials, evaluating hundreds of routes in parallel. The second knob measures constraint density, tracking how many overlapping rules or scheduling limits crowd into the network. When constraints are sparse, paths remain open and flexible. However, as constraint crowding approaches the critical boundary, conflict points multiply rapidly. The two knobs drive an illustration with assumed numbers; they are not measurements of any algorithm.',
 'distill_diagram': {'analogy_title': 'Regional Airport Hub Routing', 'analogy_sub': 'Batching regional hubs eliminates dominated layovers in one pass', 'force_a_title': 'Polynomial Block Degree (d_poly)', 'force_a_sub': 'Compresses comparison blocks into low-degree polynomial systems', 'force_b_title': 'Constraint Clause Density (alpha)', 'force_b_sub': 'Clause crowding ratio driving fine-grained hardness transitions', 'threshold_title': 'Sub-Cubic Circuit Complexity Barrier', 'threshold_pass': 'Illustrative: modeled 20-step validity 94.6% from an assumed per-step probability', 'threshold_fail': 'Naive cubic search needs 4,096^3 = 6.87e10 operations'},
 'act2_intuition': 'The classical Floyd–Warshall algorithm evaluates the min-plus distance product (A * B)_{ij} = min_k (A_{ik} + B_{kj}) across n vertices, using about n^3 comparisons. Ryan Williams applied Razborov–Smolensky polynomials to reduce the min-plus product to a relatively small number of rectangular matrix products over F_2 (SIAM Journal on Computing, DOI 10.1137/15M1024524), which gives a running time of n^3/2^(Ω(√log n)). That is an asymptotic statement with an unspecified constant, so it does not say what the speedup is at n = 4,096. Separately, multi-step reasoning has an analogous issue: if each of 20 steps is valid independently with probability p, the whole chain is valid with probability p^20. With p = 0.9566 that is about 41.2%, and with p = 0.99723 about 94.6%. These are the two numbers the page shows; they come from the assumed per-step probabilities and are not measurements of any outcome-supervised or process-supervised model.',
 'act2_deepening': 'Fine-grained reductions tie together three conjectures: the 3SUM hypothesis, the All-Pairs Shortest Paths conjecture and the Strong Exponential Time Hypothesis. Under those conjectures, computing the min-plus matrix product was believed to need about n^3 operations up to sub-polynomial factors. Williams does not contradict that belief, since his saving is a factor of 2^(Ω(√log n)), which is smaller than any polynomial in n. The README of the 3sum-apsp project states a polynomial saving for APSP, which would contradict the APSP conjecture; this site has not checked that claim. The page\'s sliders are illustrative controls: they are not parameters of Williams\'s algorithm and they do not model the satisfiability threshold.',
 'walkthrough': ['Experiment 1 (Chain Validity): With assumed per-step probabilities 0.9566 and '
                 '0.99723, a 20-step chain is valid with probability about 41.2% and 94.6% '
                 'respectively. These are model values, not measurements.',
                 'Experiment 2 (Sliders): Drag the complexity slider alpha to see the '
                 'illustration change; it is not a measurement of any algorithm.'],
 'act4_title': 'Act IV — Human + AI Co-Design & the Structural & Civil Engineering Specification '
               'Bridge',
 'act4_human_ai': 'Models that propose proof steps can be scored step by step, and a proof assistant such as Lean 4 checks the steps it is given. The folio did not run either, and it does not claim that step-level scoring prevents errors in practice; Lightman et al. report an improvement on a math benchmark, nothing more. Mathlib (DOI 10.1145/3372885.3373824) is the community library Lean projects build on, and the anthropics/formal-math README lists a 3sum-apsp project whose statement this site has not checked.',
 'act4_deepening': 'In systems that combine a language model with a proof assistant, one could score the model\'s intermediate deductions before expanding the search. That is a possibility, not a description of a system the folio has tested. If experts verified the README statement of a polynomial saving for APSP, it would be a major result; that is not something this site can assess.',
 'cf_bridge': 'This bridge is an analogy the folio draws and nothing more. A study of prime '
              'editing for CF-causing CFTR variants in human organoids and airway cells exists '
              '(Cell Reports Medicine, DOI 10.1016/j.xcrm.2024.101544). The folio only borrows '
              'the general picture of screening many candidates and pruning early. It makes no '
              'claim about how guides are designed or about any speed, and nothing here is '
              'medical advice.',
 'sources': ['Series · Reading a machine-checked proof: M.12 (../m12/#reading-proof-m12) is the hub of a linked series; it explains how such proofs are checked and who made them possible. The other pages: M.01 (../m01/) and M.02 (../m02/).',
             'Williams, R. (2018). Faster All-Pairs Shortest Paths via Circuit Complexity. SIAM '
             'Journal on Computing, 47(5), 1965–1985. DOI: 10.1137/15M1024524.',
             'Williams, V. V., & Williams, R. R. (2018). Subcubic equivalences between '
             'path, matrix, and triangle problems. Journal of the ACM, 65(5). DOI: '
             '10.1145/3186893.',
             'Gajentaan, A., & Overmars, M. H. (1995). On a class of O(n²) problems in '
             'computational geometry. Computational Geometry, 5(3), 165–185. DOI: '
             '10.1016/0925-7721(95)00022-2.',
             'Alman, J., & Vassilevska Williams, V. (2026). Truly subquadratic 3SUM and truly '
             'subcubic APSP via triangles in sparse lopsided graphs. arXiv:2610.06783. Listed as '
             'the 3sum-apsp project in anthropics/formal-math '
             '(https://github.com/anthropics/formal-math); README read 2026-11-14. Not built or '
             'checked by this site. The abstract gives O(n^1.9992) for 3SUM and O(n^2.9995) for '
             'APSP; the README states O(n^2.99942) for APSP.',
             'Chan, T. M., Itakura, R., Ma, Z., & Yu, Y. (2026). 3SUM Made Simpler (Without '
             'Matrix Multiplication), k-SUM Hypothesis Refuted for Odd k, and Real 3SUM/APSP '
             'Derandomized. arXiv:2610.42012. Its abstract says the 3SUM and APSP algorithms '
             '"were found by Anthropic, as reported by Alman and Vassilevska Williams (2026)".',
             "Lightman, H., et al. (2023). Let's verify step by step (PRM800K). arXiv:2305.20050.",
             'The mathlib Community (2020). The Lean mathematical library (CPP 2020), '
             '367–381. DOI: 10.1145/3372885.3373824.',
             'Bulcaen, M., et al. (2024). Prime editing functionally corrects cystic '
             'fibrosis-causing CFTR mutations in human organoids and airway epithelial cells. '
             'Cell Reports Medicine, 5(5), 101544. DOI: 10.1016/j.xcrm.2024.101544.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Sub-cubic APSP '
        'circuit reduction and step-level PRM tree pruning (illustration, not data)">\n'
        '            <text x="70" y="18" font-size="10" fill="currentColor" '
        'fill-opacity="0.7">Illustration, not data</text>\n'
        '            <line x1="60" y1="185" x2="620" y2="185" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="25" x2="60" y2="185" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <path d="M 60 185 Q 240 165 440 28" fill="none" stroke="var(--tp-minium)" '
        'stroke-width="2.5" stroke-dasharray="5,4"/>\n'
        '            <path d="M 60 185 Q 280 172 580 92" fill="none" stroke="var(--tp-verdigris)" '
        'stroke-width="3"/>\n'
        '            <circle cx="480" cy="116" r="6" fill="var(--tp-verdigris)"/>\n'
        '            <text x="275" y="42" font-size="11" fill="var(--tp-minium)">Naive '
        'Floyd-Warshall O(n^3) + Outcome-Only Search</text>\n'
        '            <text x="315" y="84" font-size="11" fill="var(--tp-verdigris)">Williams '
        'Sub-Cubic APSP + Step-Level PRM (illustrative)</text>\n'
        '            <text x="210" y="204" font-size="11" fill="currentColor">Graph / Proof '
        'Horizon n (up to 4,096 Nodes · 94.6% modeled)</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a pruned polynomial circuit tree revealing an '
        'illuminated shortest-path trajectory would look like (artistic impression, not a formal '
        'circuit diagram)',
 'caption': 'Conceptual Vision Plate M.06-V (Imagining What It Would Look Like) · Artistic '
            'geometric visualization imagining a hierarchical circuit tree where unverified '
            'branches are pruned away to leave a verified shortest path.'}

DISPATCH = {'kicker': 'FINE-GRAINED COMPLEXITY & PROCESS SUPERVISION · WILLIAMS APSP, A REPOSITORY STATEMENT, '
           'AND PRM800K · REPORTED, NOT CHECKED HERE',
 'headline': "Williams's APSP Algorithm, a Repository's Statement on 3SUM and APSP, and Step-Level "
             'Process Supervision',
 'body': "Ryan Williams's randomized All-Pairs Shortest Paths algorithm runs in time "
         "n^3 / 2^(Ω(√log n)) (SIAM J. Comput. DOI 10.1137/15M1024524). The README of "
         'anthropics/formal-math lists a 3sum-apsp project whose stated result, by Alman and '
         'Vassilevska Williams (arXiv:2610.06783), is a polynomial saving for 3SUM and APSP. '
         "Lightman et al. (PRM800K, arXiv:2305.20050) report that step-level process supervision "
         'outperformed outcome supervision on MATH problems. This site reports these results and '
         'has not checked the repository or the preprint.'}

META_3D = ('Williams (min,+) Tropical Matrix Shortcut Trough (illustration, not data)',
 'X: Source Vertex Index i · Z: Target Vertex Index j · Y: Sub-Cubic Shortest-Path Potential')

ES_TRANSLATION = {'title_es': 'Complejidad de Grano Fino de 3SUM y de los Caminos Más Cortos entre Todos los Pares, y '
             'Supervisión de Procesos Paso a Paso (PRM800K)',
 'subtitle_es': 'El algoritmo de Ryan Williams, basado en complejidad de circuitos, para Caminos '
                'Más Cortos entre Todos los Pares (APSP), lo que afirma el README de un '
                'repositorio sobre una mejora polinomial para APSP y 3SUM, y el artículo de '
                'supervisión por pasos de OpenAI. Las comparaciones con la búsqueda de pruebas o '
                'la genómica son analogías de este folio.',
 'why_es': 'En vez de verificar uno por uno todos los vuelos de conexión entre 4,000 aeropuertos '
           '(O(n³)), agrupas los centros regionales en paquetes algebraicos y descartas rutas '
           'dominadas en bloque.',
 'bridge_es': 'Es solo una analogía de este folio: existe un estudio de edición prime para '
              'variantes de CFTR que causan fibrosis quística en organoides humanos y células de '
              'las vías respiratorias (Cell Reports Medicine, DOI 10.1016/j.xcrm.2024.101544). '
              'El folio toma prestada únicamente la imagen general de examinar muchos candidatos '
              'y podar pronto. No afirma nada sobre cómo se diseñan las guías ni sobre ninguna '
              'velocidad, y nada de esto es consejo médico.',
 'plain_es': 'En palabras sencillas, esta investigación trata de la ruta más corta entre cada par de ciudades en una red grande de caminos. Revisar cada conexión posible una por una toma un número de pasos que crece aproximadamente con el cubo del número de ciudades, y eso se vuelve un problema en redes grandes. Durante mucho tiempo nadie supo cómo hacerlo sustancialmente mejor que con un ahorro modesto. Williams mostró cómo ahorrar un factor que crece lentamente con el tamaño de la red, y el README de un repositorio reciente afirma una mejora polinomial mucho mayor, que este sitio no ha revisado. Este folio no afirma nada sobre aplicaciones de navegación, logística ni genética.',
 'deep_es': 'La idea se comprende con dos ejemplos ilustrativos. El algoritmo aleatorizado de Ryan Williams para APSP corre en tiempo n^3 / 2^(Ω(√log n)); es un enunciado asintótico con una constante no especificada, así que no dice cuál es la aceleración con n = 4,096. Por otro lado, si cada uno de 20 pasos es válido con probabilidad p, la cadena completa es válida con probabilidad p^20: con p = 0.9566 resulta cerca de 41.2 %, y con p = 0.99723, cerca de 94.6 %. Son valores del modelo, no mediciones. El README del proyecto 3sum-apsp afirma un ahorro polinomial para APSP, lo que contradiría la conjetura de APSP; este sitio no ha revisado esa afirmación. El resumen del preprint de Alman y Vassilevska Williams da una cota de O(n^2.9995) para APSP, y un preprint posterior de Chan, Itakura, Ma y Yu (arXiv:2610.42012) dice que esos algoritmos fueron encontrados por Anthropic, según lo reportado por Alman y Vassilevska Williams. Los deslizadores son controles ilustrativos y no parámetros del algoritmo de Williams.',
 'act1_title_es': (
     'Acto I — Veinte pasos y una cadena larga'
 ),
 'act1_dropcap_es': (
     'Toma un argumento de 20 pasos y supón que cada paso es válido con probabilidad 0.9566. En el modelo de '
     'esta página, que supone pasos independientes, la cadena completa se sostiene apenas cerca del 41.2% de '
     'las veces. ¿Qué tan confiable tiene que ser cada paso para que puedas fiarte de una cadena larga? Sube '
     'cada paso a 0.99723 y los mismos 20 pasos se sostienen cerca del 94.6% de las veces. Son valores del '
     'modelo, con probabilidades supuestas, no mediciones de nada. La página pone esa cuenta junto a una '
     'afirmación que reporta pero no ha revisado: una forma más rápida de hallar la ruta más corta entre cada '
     'par de ciudades en una red grande de caminos. El vínculo entre las dos es solo una analogía. En ambas, '
     'una cadena larga vale lo que valen sus pasos.'
 ),
 'act1_body_es': (
     'El problema de las rutas tiene una historia larga. A principios de los años 70, Stephen Cook y Richard '
     'Karp mostraron cómo distinguir los problemas que se resuelven en tiempo polinomial de los NP-completos, '
     'que según se cree requieren mucho más. El tiempo polinomial no siempre alcanza: un algoritmo de tiempo '
     'cúbico en un grafo con n nodos necesita cerca de n^3 pasos. La complejidad de grano fino pregunta qué '
     'exponentes polinomiales se pueden mejorar. Sus conjeturas centrales tratan de 3SUM, de los Caminos más '
     'Cortos entre Todos los Pares (APSP) y de la Hipótesis del Tiempo Exponencial Fuerte. En 2010, Virginia '
     'Vassilevska Williams y Ryan Williams mostraron que APSP es equivalente subcúbico a varios otros '
     'problemas. En 2018, Ryan Williams publicó un algoritmo que le recorta al tiempo cúbico de APSP un factor '
     'que crece lentamente con el tamaño de la red.\n\nEl artículo de Ryan Williams en el SIAM Journal on '
     'Computing (2018, DOI 10.1137/15M1024524) presenta un algoritmo aleatorizado para el producto min-plus, y '
     'por lo tanto para APSP, que se ejecuta en un tiempo n^3/2^(Ω(√log n)) en la RAM real, mientras que los '
     'algoritmos anteriores requerían O(n^3/log^c n) para c ≤ 2. Este aplica polinomios de Razborov-Smolensky '
     'para reducir el producto min-plus a un número relativamente pequeño de productos de matrices '
     'rectangulares sobre F_2, cada uno computado mediante un método de Coppersmith. El README del repositorio '
     'anthropics/formal-math enumera un proyecto 3sum-apsp cuyo resultado declarado, debido a Alman y '
     'Vassilevska Williams (arXiv:2610.06783), es que 3SUM puede resolverse en O(n^1.9992) pasos y APSP en '
     'O(n^2.99942) pasos en enteros de tamaño polinomial; el resumen del propio preprint indica O(n^1.9992) '
     'para 3SUM y O(n^2.9995) para APSP. Un preprint posterior de Chan, Itakura, Ma y Yu (arXiv:2610.42012) '
     'afirma que estos algoritmos "fueron encontrados por Anthropic, según lo reportado por Alman y '
     'Vassilevska Williams (2026)". Ambas son declaraciones reportadas: este sitio no ha construido el '
     'proyecto ni ha verificado las pruebas. Por separado, Lightman et al. (arXiv:2305.20050) comparan la '
     'supervisión de resultados, que recompensa solo la respuesta final, con la supervisión de procesos, que '
     'recompensa cada paso, para modelos que resuelven problemas del conjunto de datos MATH.'
 ),
 'act1_stakes_es': 'La complejidad de grano fino vincula el exponente exacto de muchos problemas con unas pocas conjeturas. Vassilevska Williams y Williams demostraron que APSP es equivalente subcúbico a varios otros problemas (DOI 10.1145/3186893), y Gajentaan y Overmars demostraron que muchos problemas en geometría computacional son 3SUM-hard, lo que significa que un algoritmo verdaderamente subcuadrático para cualquiera de ellos daría lugar a uno para 3SUM (DOI 10.1016/0925-7721(95)00022-2). Una afirmación que refute una de estas hipótesis es un planteamiento muy ambicioso y requiere una revisión experta independiente. El folio presenta esto junto a la supervisión de procesos solo como una analogía: en ambos casos, una cadena larga es tan buena como sus pasos.',
 'pullquote_es': (
     'En el modelo de esta página, 20 pasos que son válidos cada uno con probabilidad 0.9566 forman una cadena '
     'que se sostiene cerca del 41.2% de las veces.'
 ),
 'act2_analogy_es': 'Imagina que planeas vuelos de conexión entre cuatro mil aeropuertos regionales durante una tormenta en temporada vacacional. Si inspeccionas cada combinación de escalas una por una, tendrías que evaluar miles de millones de posibilidades y tu computadora se trabaría. En su lugar, un coordinador de viajes experimentado agrupa los aeropuertos vecinos en hubs regionales. Al revisar los patrones climáticos de corredores regionales completos a la vez, descartas miles de rutas de conexión retrasadas en una sola pasada, encontrando el itinerario más rápido sin saturarte.',
 'act2_plain_primer_es': 'Para ver cómo funciona este atajo de procesamiento por lotes en la práctica, puedes explorar dos perillas de control intuitivas. La primera perilla controla el tamaño de agrupación, decidiendo cuántas ciudades regionales o pasos lógicos se agrupan en cada paquete algebraico. Si mantienes el parámetro de agrupación en cero, la computadora revisa cada conexión individualmente, forzando el cálculo a un avance lento y tedioso. Pero a medida que subes la perilla de agrupación, la computadora traduce múltiples comparaciones en polinomios algebraicos, evaluando cientos de rutas en paralelo. La segunda perilla mide la densidad de restricciones, rastreando cuántas reglas superpuestas o límites de programación se amontonan en la red. Cuando las restricciones son dispersas, las rutas permanecen abiertas y flexibles. Sin embargo, a medida que el hacinamiento de restricciones se acerca al límite crítico, los puntos de conflicto se multiplican rápidamente. Las dos perillas impulsan una ilustración con números asumidos; no son mediciones de ningún algoritmo.',
 'act2_intuition_es': 'El algoritmo clásico de Floyd–Warshall evalúa el producto de distancia min-plus (A * B)_{ij} = min_k (A_{ik} + B_{kj}) a través de n vértices, utilizando aproximadamente n^3 comparaciones. Ryan Williams aplicó polinomios de Razborov–Smolensky para reducir el producto min-plus a un número relativamente pequeño de productos de matrices rectangulares sobre F_2 (SIAM Journal on Computing, DOI 10.1137/15M1024524), lo que resulta en un tiempo de ejecución de n^3/2^(Ω(√log n)). Esta es una afirmación asintótica con una constante no especificada, por lo que no indica cuál es la aceleración cuando n = 4,096. Por otro lado, el razonamiento de múltiples pasos tiene un problema análogo: si cada uno de los 20 pasos es válido independientemente con una probabilidad p, toda la cadena es válida con una probabilidad p^20. Con p = 0.9566, esto es aproximadamente 41.2%, y con p = 0.99723 es aproximadamente 94.6%. Estos son los dos números que muestra la página; provienen de las probabilidades asumidas por paso y no son mediciones de ningún modelo supervisado por resultado o supervisado por proceso.',
 'act2_deepening_es': 'Las reducciones de grano fino vinculan tres conjeturas: la hipótesis 3SUM, la conjetura de caminos más cortos entre todos los pares (APSP) y la Hipótesis del Tiempo Exponencial Fuerte (SETH). Bajo esas conjeturas, se creía que computar el producto de matrices min-plus requería aproximadamente n^3 operaciones, salvo factores sub-polinomiales. Williams no contradice esa creencia, ya que su ahorro es un factor de 2^(Ω(√log n)), que es menor que cualquier polinomio en n. El README del proyecto 3sum-apsp menciona un ahorro polinomial para APSP, lo que contradiría la conjetura APSP; este sitio no ha verificado esa afirmación. Los deslizadores de la página son controles ilustrativos: no son parámetros del algoritmo de Williams y no modelan el umbral de satisfacibilidad.',
 'act4_human_ai_es': 'Los modelos que proponen pasos de prueba pueden calificarse paso a paso, y un asistente de pruebas como Lean 4 verifica los pasos que recibe. El folio tampoco se ejecutó y no afirma que la calificación a nivel de paso evite errores en la práctica; Lightman et al. reportan una mejora en un benchmark de matemáticas, nada más. Mathlib (DOI 10.1145/3372885.3373824) es la biblioteca comunitaria en la que se basan los proyectos de Lean, y el README de anthropics/formal-math enumera un proyecto 3sum-apsp cuya afirmación este sitio no ha verificado.',
 'act4_deepening_es': 'En sistemas que combinan un modelo de lenguaje con un asistente de pruebas, se podrían calificar las deducciones intermedias del modelo antes de expandir la búsqueda. Esa es una posibilidad, no la descripción de un sistema que el folio haya probado. Si expertos verificaran la afirmación del README sobre un ahorro polinomial para APSP, sería un resultado importante; eso no es algo que este sitio pueda evaluar.',
 'disc_body_es': 'El algoritmo aleatorizado de caminos más cortos entre todos los pares de Ryan Williams se ejecuta en un tiempo n^3 / 2^(Ω(√log n)) (SIAM J. Comput. DOI 10.1137/15M1024524). El README de anthropics/formal-math enumera un proyecto 3sum-apsp cuyo resultado declarado, por Alman y Vassilevska Williams (arXiv:2610.06783), es un ahorro polinomial para 3SUM y APSP. Lightman et al. (PRM800K, arXiv:2305.20050) reportan que la supervisión de proceso a nivel de paso superó a la supervisión de resultado en problemas de MATH. Este sitio reporta estos resultados y no ha verificado el repositorio ni el preprint.',
 'steps_es': [
     'Etapa 1 (Producto de distancia Min-Plus): Formula los caminos más cortos entre todos los pares como (A ⋆ B)_{ij} = min_k (A_{ik} + B_{kj}) sobre n = 4,096 vértices.',
     'Etapa 2 (Agrupación de polinomios de Razborov-Smolensky): Williams usa polinomios de Razborov-Smolensky sobre F_2 para reducir un producto min-plus a un número relativamente pequeño de productos de matrices rectangulares (SIAM J. Comput. 2018, abstract).',
     'Etapa 3 (Calificación a nivel de paso): Un modelo de recompensa de proceso califica cada paso de una solución. Lightman et al. reportan que la supervisión de proceso superó significativamente a la supervisión de resultado en problemas del conjunto de datos MATH (arXiv:2305.20050).',
     'Etapa 4 (Cifras ilustrativas): Las cifras de esta página son ilustrativas. Un conteo cúbico en n = 4,096 es 4,096³ = 6.87 × 10^10 operaciones. En el modelo propio del folio, con probabilidades asumidas por paso, una cadena de 20 pasos cuya validez es el producto de las probabilidades por paso da 0.9566^20 ≈ 41.2% y 0.99723^20 ≈ 94.6%. Ninguno de estos es un resultado medido, y Lightman et al. no hacen tal afirmación.',
 ],
 'rules_es': [
     'No presentes el límite de APSP n^3/2^(Ω(√log n)) como una aceleración práctica: es un resultado asintótico con una constante no especificada, y no se deriva de él ninguna aceleración para un n determinado.',
     'Revisa cada paso de razonamiento intermedio con un verificador exacto donde exista, y aclara cuando la calificación de un paso sea solo una estimación del modelo.',
     'Plantea las hipótesis de grano fino (3SUM, APSP, SETH, ETH) como conjeturas, y reporta cualquier afirmación que refute una de ellas como la afirmación de su fuente, no como algo establecido.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Validez de la cadena): Con probabilidades asumidas por paso de 0.9566 y 0.99723, una cadena de 20 pasos es válida con una probabilidad de aproximadamente 41.2% y 94.6% respectivamente. Estos son valores del modelo, no mediciones.',
     'Experimento 2 (Deslizadores): Arrastra el deslizador de complejidad alpha para ver cómo cambia la ilustración; no es una medición de ningún algoritmo.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Enrutamiento de centros de aeropuertos regionales',
     'analogy_sub': 'El procesamiento por lotes de centros regionales elimina las escalas dominadas en una sola pasada',
     'force_a_title': 'Grado de bloque polinomial (d_poly)',
     'force_a_sub': 'Comprime bloques de comparación en sistemas polinomiales de grado bajo',
     'force_b_title': 'Densidad de cláusulas de restricción (alpha)',
     'force_b_sub': 'Relación de hacinamiento de cláusulas que impulsa las transiciones de dureza de grano fino',
     'threshold_title': 'Barrera de complejidad de circuitos sub-cúbica',
     'threshold_pass': 'Ilustrativo: validez de 20 pasos modelada al 94.6% a partir de una probabilidad asumida por paso',
     'threshold_fail': 'La búsqueda cúbica ingenua requiere 4,096^3 = 6.87e10 operaciones',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.06-A · SIAM DOI 10.1137/15M1024524',
     'body': 'El abstract de Williams describe un algoritmo aleatorizado que computa el producto min-plus, y por lo tanto APSP, en un tiempo n^3/2^(Ω(log n)^(1/2)) en la RAM real, donde algoritmos anteriores tomaban O(n^3/log^c n) para c ≤ 2. Utiliza polinomios de Razborov-Smolensky para reducir el producto a productos de matrices rectangulares sobre F_2; una versión determinista se ejecuta en n^3/2^(log^δ n) para algún δ > 0.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.06-B · UNA ANALOGÍA APROXIMADA',
     'body': 'El folio compara la poda temprana de una búsqueda con el filtrado de muchas secuencias candidatas. Esto es solo una analogía. Nada de lo aquí presentado se ejecutó en un genoma, y nada de esto es un método para diseñar ARN guía.',
 },
}
