#!/usr/bin/env python3
"""Folio M.13 (MATH): Shannon Zero-Error Graph Capacity, Lovasz Theta Sandwich & the Open C7 Gap."""
from __future__ import annotations

SLUG = 'm13'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1109/TIT.1979.1055985',
    'fetched_on': '2026-11-21',
    'citing_publications': 1779,
    'supporting': 15,
    'mentioning': 1482,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Lovasz 1979, "On the Shannon capacity of a graph" '
        '(IEEE Transactions on Information Theory, DOI 10.1109/TIT.1979.1055985), fetched 2026-11-21: '
        '1,779 citing publications (15 supporting, 1,482 mentioning, 0 contrasting) and zero retraction notices. '
        'These counts describe that foundational paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.13',
    'slug': 'm13',
    'pillar': 'math',
    'category_code': 'M',
    'parent_folios': ['M.03', 'M.06'],
    'lineage_mode': 'CONTINUATION · Extends M.03 Combinatorial Packing & M.06 Graph Complexity Bounds',
    'title': 'Shannon Zero-Error Graph Capacity, Lovász Theta Sandwich & the Open Seven-Cycle Gap',
    'subtitle': (
        'How Claude Shannon turned error-free messaging into packing squares on cyclic graphs, how László Lovász '
        'settled the five-cycle with a three-dimensional umbrella, why Willem Haemers separated geometric cones '
        'from capacity on twenty-seven lines, and why the seven-cycle limit stays open.'
    ),
    'date_published': '2026-11-21',
    'date_redated': '2026-11-21',
    'current_edition': 'REV 1.0',
    'status_badge': 'GRAPH CAPACITY · REV 1.0',
    'primary_kernel': 'skills/math/m13/verify_m13_shannon_capacity.py',
    'governing_law': 'α(G) ≤ Θ(G) ≤ ϑ(G) ≤ α*(G) ≤ χ̄(G) · ϑ(C_n) = n cos(π/n) / [1 + cos(π/n)]',
    'governing_law_latex': r"\alpha(G) \le \Theta(G) \le \vartheta(G) \le \alpha^*(G) \le \bar{\chi}(G), \\ \vartheta(C_n) = \frac{n \cos(\pi/n)}{1 + \cos(\pi/n)}",
    'colophon': {
        'identifier': 'M.13 · Zero-Error Capacity & Lovász Theta Sandwich · REV 1.0',
        'kernels': 'Shannon Strong Product G^k · Lovász Umbrella ϑ(G) · Haemers Minrank(S_bar) = 7',
        'benchmarks': (
            'C_5 (k = 2): α = 2 · Θ(C_5) = ϑ(C_5) = √5 ≈ 2.236068 · '
            'C_7 (k = 5): 367^(1/5) ≈ 3.257866 ≤ Θ(C_7) ≤ ϑ(C_7) ≈ 3.317667 (OPEN)'
        ),
        'bridge': 'Extends M.03/M.06 · Information-theoretic packing and spectral duality',
    },
    'sliders': [
        {
            'label': 'Odd Cycle Length (n)',
            'min': 5,
            'max': 13,
            'step': 2,
            'value': 5,
            'unit': 'n = ',
        },
        {
            'label': 'Codeword Block Length (k)',
            'min': 1,
            'max': 5,
            'step': 1,
            'value': 2,
            'unit': 'k = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Confusability Graphs and Strong Products, Shannon 1956): Claude Shannon '
            '(DOI 10.1109/TIT.1956.1056798) modeled a noisy channel as a graph G whose edges link '
            'input letters that can blur into one output. Zero-error words of length k form an '
            'independent set in the k-fold strong product G^k, giving Θ(G) = sup_k α(G^k)^(1/k). '
            'On C_5, α(C_5) = 2, while the five pairs (i, 2i mod 5) in C_5^2 yield Θ(C_5) ≥ √5.'
        ),
        (
            'Stage 2 (Lovász Orthonormal Umbrellas and Sandwich Inequality, 1979): László Lovász '
            '(DOI 10.1109/TIT.1979.1055985) placed unit vectors u_i in Euclidean space with '
            'non-adjacent vertices orthogonal, minimizing max_i 1/(c · u_i)^2 over unit handles c. '
            'Because ϑ is multiplicative under strong products, α(G) ≤ Θ(G) ≤ ϑ(G) ≤ α*(G) ≤ χ̄(G). '
            'For odd cycles, ϑ(C_n) = n cos(π/n) / [1 + cos(π/n)], fixing Θ(C_5) = √5 ≈ 2.236068 via cos²φ = 1/√5.'
        ),
        (
            'Stage 3 (Haemers Minrank Separation on the Schläfli Complement, 1979): Willem Haemers '
            '(DOI 10.1109/TIT.1979.1056027) bounded Θ(G) above by the minimum rank of a matrix fitting G '
            'over a field. On the 27-line cubic-surface graph S_bar = SRG(27, 10, 1, 5), spectrum '
            '{10^1, 1^20, (-5)^6} gives ϑ(S_bar) = 9, while A(S_bar) − I fits S_bar with exact rational rank 7. '
            'Thus Θ(S_bar) ≤ 7 < 9, and the diagonal in S ⊠ S_bar yields Θ(S ⊠ S_bar) ≥ 27 > 3 × 7 ≥ Θ(S) Θ(S_bar).'
        ),
        (
            'Stage 4 (Open Hypothesis on C_7, Tier T0–T1 Bounds, and Falsification Condition): On C_7, '
            'Polak & Schrijver (2019, DOI 10.1016/j.ipl.2018.11.006) found 367 independent vertices in C_7^5, '
            'setting Tier T0/T1 bounds 367^(1/5) ≈ 3.257866 ≤ Θ(C_7) ≤ ϑ(C_7) ≈ 3.317667 (OPEN). '
            'Any strict algebraic upper bound below 3.317667 refutes Θ(C_7) = ϑ(C_7). '
            'Any block code with α(C_7^k)^(1/k) > 3.257866 raises the lower floor.'
        ),
    ],
    'readouts': [
        {'label': 'Lovász Theta Upper Bound ϑ(C_n)', 'value': '2.236068 (closed Θ(C_5) = √5)'},
        {'label': 'Best Block-k Rate α(C_n^k)^(1/k)', 'value': '2.236068 at n = 5, k = 2'},
        {'label': 'Sandwich: α · ϑ · α* · χ̄', 'value': '2 ≤ 2.2361 ≤ 2.500 ≤ 3'},
        {'label': 'Open Capacity Gap ϑ − Rate', 'value': '0.000000 (CLOSED ON C_5)'},
    ],
    'spec_plate': {
        'division': 'COMBINATORIAL INFORMATION THEORY / SEMIDEFINITE BOUNDS',
        'title': 'Odd-Cycle Zero-Error Packing Envelope, Lovász Orthonormal Umbrella & Haemers Rank Bound',
        'body': (
            'Exact discrete mathematics verification over odd cycles C_5 through C_13, strong products C_5^2 and C_7^2, '
            'and the 27-vertex Schläfli complement SRG(27, 10, 1, 5). Lower bounds for C_7^5 (367 codewords) are cited '
            'from Polak & Schrijver (2019); all C_5^2, C_7^2, Gram PSD eigenvalues, and exact rational Gaussian-elimination '
            'rank-7 checks are recomputed from scratch by verify_m13_shannon_capacity.py.'
        ),
        'meta': (
            'Primary anchors: Shannon 1956 (DOI 10.1109/TIT.1956.1056798) · Lovász 1979 '
            '(DOI 10.1109/TIT.1979.1055985) · Haemers 1979 (DOI 10.1109/TIT.1979.1056027) · '
            'Polak & Schrijver 2019 (DOI 10.1016/j.ipl.2018.11.006)'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE M.13-A · POLYNOMIAL-TIME SDP VS. NP-HARD ALPHA',
        'body': (
            'Grötschel, Lovász & Schrijver (1981, DOI 10.1007/BF02579273) showed via the ellipsoid method that '
            'ϑ(G) can be approximated to arbitrary rational precision in polynomial time, even though both α(G) and χ̄(G) '
            'are NP-hard. Whenever α(G) = χ̄(G) (perfect graphs), the sandwich collapses to equality and yields both '
            'quantities in polynomial time.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.13-B · NON-ADDITIVITY UNDER DISJOINT UNION (ALON 1998)',
        'body': (
            'Shannon asked in 1956 whether the capacity of a disjoint union equals the sum Θ(G ⊔ H) = Θ(G) + Θ(H). '
            'Noga Alon (1998, DOI 10.1007/PL00009824) constructed graphs G and H for which Θ(G) and Θ(H) are '
            'bounded while Θ(G ⊔ H) grows far larger, demonstrating that block-coding across two separate channels '
            'can mix codewords more efficiently than either channel separately.'
        ),
    },
    'skill': {
        'filename': 'shannon-capacity-lovasz-theta-SKILL.md',
        'name': 'shannon-capacity-lovasz-theta',
        'description': (
            'AI-agnostic combinatorial information theory skill for Shannon zero-error graph capacity, '
            'the Lovasz theta sandwich alpha(G) <= Theta(G) <= vartheta(G) <= chi_bar(G), and Haemers minrank separation.'
        ),
        'rules': [
            (
                'Model zero-error k-symbol block codes as independent sets in the k-fold strong product G^{⊠k}, '
                'never the Cartesian box product, so symbol confusability across simultaneous coordinates is captured.'
            ),
            (
                'Enforce the Lovasz sandwich alpha(G) <= Theta(G) <= vartheta(G) <= alpha*(G) <= chi_bar(G) and compute '
                'odd-cycle theta values via n * cos(pi/n) / (1 + cos(pi/n)).'
            ),
            (
                'Never treat vartheta(G) as equal to Theta(G) in general: check algebraic minrank bounds such as '
                'Haemers rank(A(S_bar) - I) = 7 < 9 = vartheta(S_bar) on the 27-vertex Schlafli complement.'
            ),
            (
                'Keep Theta(C_7) explicitly labeled OPEN between the verified lower floor 367^(1/5) (~3.257866) and '
                'the Lovasz upper bound vartheta(C_7) (~3.317667).'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-21',
            'summary': (
                'REV 1.0 (Published 2026-11-21): Volume VII Mathematics monograph continuing Folios M.03 & M.06 '
                'across Shannon (1956), Lovász (1979), Haemers (1979), Grötschel–Lovász–Schrijver (1981), Alon (1998), '
                'Bohman–Holzman (2003), and Polak–Schrijver (2019).'
            ),
            'opus': (
                'Verification note: all seven primary DOIs were checked against Crossref on 2026-11-21 with zero '
                'retraction notices; skills/math/m13/verify_m13_shannon_capacity.py recomputes odd-cycle bounds, '
                'the 3D C_5 umbrella, the 10-word C_7^2 packing, Gram PSD spectra, and exact rational rank 7 on the '
                '27-vertex Schläfli complement.'
            ),
        }
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '11 MIN READ',
    'word_count': '2,650 WORDS',
    'scite': {
        'doi': '10.1109/TIT.1979.1055985',
        'fetched_on': '2026-11-21',
        'citing_publications': 1779,
        'supporting': 15,
        'mentioning': 1482,
        'contrasting': 0,
        'retracted': False,
        'summary': (
            'Scite Smart Citation Index entry for Lovasz 1979, "On the Shannon capacity of a graph" '
            '(IEEE Transactions on Information Theory, DOI 10.1109/TIT.1979.1055985), fetched 2026-11-21: '
            '1,779 citing publications (15 supporting, 1,482 mentioning, 0 contrasting) and zero retraction notices. '
            'These counts describe that foundational paper, not this folio.'
        ),
    },
}

LONGFORM_DATA = {
    'reading_time': '11 MIN READ',
    'word_count': '2,650 WORDS',
    'parent_folios': ['M.03', 'M.06'],
    'lineage_mode': 'CONTINUATION · Extends M.03 Combinatorial Packing & M.06 Graph Complexity Bounds',
    'scite': {
        'doi': '10.1109/TIT.1979.1055985',
        'fetched_on': '2026-11-21',
        'citing_publications': 1779,
        'supporting': 15,
        'mentioning': 1482,
        'contrasting': 0,
        'retracted': False,
        'summary': (
            'Scite Smart Citation Index entry for Lovasz 1979, "On the Shannon capacity of a graph" '
            '(IEEE Transactions on Information Theory, DOI 10.1109/TIT.1979.1055985), fetched 2026-11-21: '
            '1,779 citing publications (15 supporting, 1,482 mentioning, 0 contrasting) and zero retraction notices. '
            'These counts describe that foundational paper, not this folio.'
        ),
    },
    'act1_title': (
        'Act I — Five letters that blur into their neighbors'
    ),
    'act1_dropcap': (
        'In September 1956, Claude Shannon posed a question about a channel allowed no mistakes. '
        'His cleanest example used just five letters arranged around a closed ring. '
        'During transmission, each letter can blur into either of its two nearest neighbors. '
        'Sent one letter at a time, at most two letters stay safe from confusion. '
        'Pairing two letters looks like it should double those safe choices from two to four. '
        'Yet Shannon found five two-letter pairs that never collide under neighbor blur. '
        'That extra fifth message lifted the zero-error rate above two per symbol. '
        'For twenty-three years, nobody knew whether longer blocks could beat the square root of five, '
        'or how to set an upper ceiling on the ring. '
        'Today that same open gap still blocks mathematicians on a seven-letter ring, where the true limit stays unsolved.'
    ),
    'act1_plain_bridge': (
        'In plain words, imagine a noisy line where each sent letter can drift slightly to the letter next door. '
        'When you want zero mistakes, you must skip neighbors and pick letters that do not overlap at the receiver. '
        'On a five-letter ring, picking single letters gives only two safe choices. '
        'Sending two-letter words turns the ring into a twenty-five-cell grid with diagonal corners. '
        'Five coded pairs fit cleanly on that grid instead of four. '
        'That extra fifth pair pushes the average safe rate per letter above two. '
        'In 1979, mathematician László Lovász built a geometric cone of vectors that placed a firm upper ceiling '
        'on error-free word packing. '
        'His cone matched Shannon\'s five-pair code and settled the five-letter ring. '
        'Yet on a seven-letter ring, a narrow gap still separates the best computer-found codebooks from that ceiling.'
    ),
    'act1_body': (
        'Shannon framed this problem in his 1956 zero-error capacity paper (DOI 10.1109/TIT.1956.1056798). '
        'Two input symbols share an edge in the confusability graph when a channel can map both to the same output. '
        'Zero-error blocks of length k are independent sets in the k-fold strong product graph. '
        'No two chosen words may differ only by confusable neighbors in every slot. '
        'On the five-cycle, two-letter blocks lift the safe count from two to five. '
        'László Lovász (1979, DOI 10.1109/TIT.1979.1055985) then built an orthonormal cone in Euclidean space. '
        'His cone matched the five-pair code and pinned the five-cycle capacity.'
    ),
    'act1_stakes': (
        'Lovász asked whether his theta ceiling might equal zero-error capacity on every graph, '
        'and whether capacity multiplies across separate graphs. '
        'Willem Haemers (1979, DOI 10.1109/TIT.1979.1056027) answered both negatively via a matrix rank bound '
        'on the twenty-seven lines of a cubic surface. '
        'Grötschel, Lovász, and Schrijver (1981, DOI 10.1007/BF02579273) showed that theta is computable '
        'in polynomial time by the ellipsoid method, while exact independence stays hard. '
        'Bohman and Holzman (2003, DOI 10.1109/TIT.2002.808128) raised lower bounds on odd-cycle complements. '
        'Vesel and Žerovnik (2002, DOI 10.1016/S0020-0190(01)00229-0) and Polak and Schrijver '
        '(2019, DOI 10.1016/j.ipl.2018.11.006) lifted the seven-cycle lower bound without closing the gap to theta.'
    ),
    'pullquote': (
        '"Pairing two blurred letters turns a five-point ring into five clear pairs—yet on a seven-point ring, '
        'sixty-plus years of combinatorics have not closed the gap between known codes and Lovász\'s cone."'
    ),
    'chronology': [('1956',
          'Claude Shannon defines zero-error channel capacity via strong graph products and exhibits the five-word '
          'two-letter code on the five-cycle (DOI 10.1109/TIT.1956.1056798).'),
         ('1971',
          'Leonard Baumert and colleagues establish thirty-three independent words in the third power of the '
          'seven-cycle, as the table in Polak and Schrijver credits them (DOI 10.1016/j.ipl.2018.11.006).'),
         ('1979',
          'László Lovász introduces the semidefinite theta function to establish the exact capacity of the '
          'five-cycle (DOI 10.1109/TIT.1979.1055985); Willem Haemers separates capacity from theta on the '
          'twenty-seven-vertex Schläfli complement using matrix rank (DOI 10.1109/TIT.1979.1056027).'),
         ('1981',
          'Martin Grötschel, László Lovász, and Alexander Schrijver show that Lovász theta is computable in '
          'polynomial time via the ellipsoid method (DOI 10.1007/BF02579273).'),
         ('1998',
          'Noga Alon shows that zero-error capacity is not additive under disjoint union of graphs (DOI '
          '10.1007/PL00009824).'),
         ('2002–2003',
          'Aleksander Vesel and Janez Žerovnik find one hundred eight independent words in the fourth power of the '
          'seven-cycle (DOI 10.1016/S0020-0190(01)00229-0); Tom Bohman and Ron Holzman establish nontrivial lower '
          'bounds for odd-cycle complements (DOI 10.1109/TIT.2002.808128).'),
         ('2019',
          'Sven Polak and Alexander Schrijver locate an independent set of three hundred sixty-seven codewords in '
          'the fifth strong power of the seven-cycle (DOI 10.1016/j.ipl.2018.11.006).')],
    'act2_title': 'Act II — Cross-Field Intuition: The Round Dinner Table, the Umbrella Cone & Matrix Rank',
    'act2_analogy': (
        'Picture five dinner guests at a round table where any speaker drowns out both neighbors. '
        'In one round, at most two non-adjacent guests can speak safely. '
        'Hold two rounds so each message is a pair of speakers. '
        'By staggering who speaks in rounds one and two, five pairs transmit with zero neighbor overlap in both rounds. '
        'Where the picture stops: table seating lives on finite integer grids that grow exponentially with block length. '
        'Lovász\'s umbrella places vectors in continuous Euclidean space, and Haemers\'s bound counts linear rank over a field.'
    ),
    'act2_plain_primer': (
        'This workbench exposes two discrete controls for Shannon\'s odd-cycle problem. '
        'The first slider sets Odd Cycle Length from five to thirteen vertices, moving from the solved five-cycle '
        'to the open seven-cycle and longer rings. '
        'It updates the single-letter floor, fractional packing ceiling, clique cover, and Lovász spectral bound together. '
        'The second slider sets Codeword Block Length from one to five symbols, tracking how longer blocks push '
        'the zero-error rate per symbol toward the geometric cone ceiling.'
    ),
    'distill_diagram': {
        'analogy_title': 'Five Guests on Two Simultaneous Rounds',
        'analogy_sub': 'Diagonalizing pairs escapes single-round neighbor collisions (2 per round vs 5 per pair)',
        'force_a_title': 'Strong-Product Packing α(G^k)^(1/k)',
        'force_a_sub': 'Combinatorial lower bound climbing via multi-letter block codes (367 on C_7^5)',
        'force_b_title': 'Lovász Umbrella & Haemers Rank',
        'force_b_sub': 'Continuous semidefinite cone ceiling vs discrete finite-field matrix rank ceiling',
        'threshold_title': 'Capacity Sandwich Closure vs Open Gap',
        'threshold_pass': 'C_5 closed: √5 lower code matches ϑ(C_5) cone at 2.236068',
        'threshold_fail': 'C_7 open: 3.257866 lower code stays strictly below 3.317667 cone ceiling',
    },
    'act2_intuition': (
        'To build Lovász\'s sandwich α(G) ≤ Θ(G) ≤ ϑ(G) ≤ α*(G) ≤ χ̄(G), assign each vertex i a unit vector '
        'u_i ∈ ℝ^d with u_i · u_j = 0 for every non-edge (i, j). '
        'Over unit handles c, set ϑ(G) = min_{c, {u_i}} max_i 1 / (c · u_i)². '
        'In any independent set S, pairwise orthogonality gives ∑_{i ∈ S} (c · u_i)² ≤ ‖c‖² = 1, forcing ϑ(G) ≥ α(G). '
        'Tensor products u_i ⊗ v_j preserve non-edge orthogonality in G ⊠ H, so ϑ(G ⊠ H) = ϑ(G) ϑ(H) and '
        'α(G^k)^(1/k) ≤ ϑ(G) for all k. '
        'On C_5, five vectors in ℝ³ at cos²φ = 1/√5 make non-neighbors orthogonal and lock ϑ(C_5) = √5 ≈ 2.236068.'
    ),
    'act2_deepening': (
        'For odd cycles C_n (n ≥ 5), Lovász (1979, Theorem 9) derived ϑ(C_n) from the adjacency eigenvalues '
        'λ_m = 2 cos(2πm/n). '
        'With λ_min = −2 cos(π/n) on a k = 2 regular cycle, ϑ(C_n) = −n λ_min / (2 − λ_min) = n cos(π/n) / [1 + cos(π/n)]. '
        'Equivalently, M = I + A(C_n) / [2 cos(π/n)] has unit diagonal, vanishes on non-edges, and has eigenvalues '
        '1 + cos(2πm/n) / cos(π/n) ≥ 0, giving an explicit Gram factorization. '
        'Haemers (1979) showed ϑ(G) is not tight everywhere. '
        'On the 27-line cubic-surface graph S_bar = SRG(27, 10, 1, 5), eigenvalues {10¹, 1²⁰, (−5)⁶} give ϑ(S_bar) = 9. '
        'Yet B = A(S_bar) − I fits S_bar with diagonal −1 and exact rational rank 27 − 20 = 7, '
        'forcing Θ(S_bar) ≤ 7 < 9 and Θ(S ⊠ S_bar) ≥ 27 > 3 × 7 ≥ Θ(S) Θ(S_bar).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Closure on C_5): Set n = 5 and move Block Length from k = 1 to k = 2. '
            'The rate jumps from α(C_5) = 2.000000 to √5 = 2.236068, closing the gap to ϑ(C_5) = 2.236068.'
        ),
        (
            'Experiment 2 (Open Gap on C_7): Set n = 7 and raise k from 1 (rate 3.000000) through k = 2 '
            '(√10 ≈ 3.162278) to k = 5 (367^(1/5) ≈ 3.257866, Polak & Schrijver 2019). '
            'A 0.059801 gap remains below ϑ(C_7) = 3.317667.'
        ),
        (
            'Experiment 3 (Higher Odd Cycles): Step n to 9, 11, and 13 to compare α = (n−1)/2, '
            'verified square-power packings (18 on C_9^2, 27 on C_11^2, 39 on C_13^2), ϑ(C_n), and α* = n/2. '
            'The offline script verify_m13_shannon_capacity.py also checks Haemers\'s rank-7 Schläfli separation.'
        ),
    ],
    'act4_title': 'Act IV — Imagining Humanity\'s Future: Error-Free Coding, Semidefinite Relaxations & Open Frontiers',
    'act4_human_ai': (
        'Zero-error capacity links information theory, semidefinite optimization, and extremal combinatorics. '
        'Lovász\'s cone turned an exponential packing limit into a polynomial-time convex problem, '
        'shaping modern semidefinite hierarchies in optimization and quantum nonlocality. '
        'Haemers\'s 27-vertex rank barrier and Alon\'s non-additivity result show that no single relaxation '
        'captures every algebraic obstruction in finite-block codes.'
    ),
    'act4_deepening': (
        'Under this folio\'s Tier T0–T1 framing, α(C_5) < ϑ(C_5) = Θ(C_5) = √5, '
        '367^(1/5) ≈ 3.257866 ≤ Θ(C_7) ≤ ϑ(C_7) ≈ 3.317667, and Θ(S_bar) ≤ 7 < 9 = ϑ(S_bar) '
        'rest on published theorems and deterministic rational/floating-point verification. '
        'The exact value of Θ(C_7) stays OPEN. '
        'An algebraic upper bound strictly below 3.317667 would refute Θ(C_7) = ϑ(C_7); '
        'an independent set in C_7^k exceeding rate 3.257866 would raise the lower bound. '
        'The offline verifier checks a planted-defect shift (i, i) in C_5^2 and an edge flip in S_bar so broken witnesses fail.'
    ),
    'cf_bridge': 'Extends M.03/M.06 · Information-theoretic packing and spectral duality',
    'sources': [
        (
            'Shannon, C. E. (1956). The zero error capacity of a noisy channel. '
            'IRE Transactions on Information Theory, 2(3), 8–19. DOI: 10.1109/TIT.1956.1056798.'
        ),
        (
            'Lovász, L. (1979). On the Shannon capacity of a graph. '
            'IEEE Transactions on Information Theory, 25(1), 1–7. DOI: 10.1109/TIT.1979.1055985.'
        ),
        (
            'Haemers, W. (1979). On some problems of Lovász concerning the Shannon capacity of a graph. '
            'IEEE Transactions on Information Theory, 25(2), 231–232. DOI: 10.1109/TIT.1979.1056027.'
        ),
        (
            'Grötschel, M., Lovász, L., & Schrijver, A. (1981). The ellipsoid method and its consequences in '
            'combinatorial optimization. Combinatorica, 1(2), 169–197. DOI: 10.1007/BF02579273.'
        ),
        (
            'Alon, N. (1998). The Shannon capacity of a union. '
            'Combinatorica, 18(3), 301–310. DOI: 10.1007/PL00009824.'
        ),
        (
            'Vesel, A., & Žerovnik, J. (2002). Improved lower bound on the Shannon capacity of C7. '
            'Information Processing Letters, 81(5), 277–282. DOI: 10.1016/S0020-0190(01)00229-0.'
        ),
        (
            'Bohman, T., & Holzman, R. (2003). A nontrivial lower bound on the Shannon capacities of the complements '
            'of odd cycles. IEEE Transactions on Information Theory, 49(3), 721–722. DOI: 10.1109/TIT.2002.808128.'
        ),
        (
            'Polak, S. C., & Schrijver, A. (2019). New lower bound on the Shannon capacity of C7 from circular graphs. '
            'Information Processing Letters, 143, 37–40. DOI: 10.1016/j.ipl.2018.11.006.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and '
            'classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
            '882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Shannon capacity sandwich comparing '
        'odd cycles C_5 through C_13, the closed C_5 root-5 intersection, and the open C_7 gap">\n'
        '            <line x1="48" y1="184" x2="352" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="48" y1="30" x2="48" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <text x="54" y="22" font-size="10.5" font-weight="600" fill="currentColor">Odd-Cycle Sandwich α(C_n) ≤ Θ ≤ ϑ(C_n)</text>\n'
        '            <path d="M 62 152 L 136 126 L 210 98 L 284 72 L 344 50" fill="none" stroke="var(--tp-prussian)" stroke-width="2.4"/>\n'
        '            <path d="M 62 152 L 136 128 L 210 105 L 284 82 L 344 62" fill="none" stroke="var(--tp-verdigris)" stroke-width="2" stroke-dasharray="5,3"/>\n'
        '            <circle id="tp-svg-math-point" cx="62" cy="152" r="6" fill="var(--tp-verdigris)"/>\n'
        '            <text x="72" y="168" font-size="9" fill="var(--tp-prussian)">C_5 closed at √5 ≈ 2.2361</text>\n'
        '            <text x="152" y="138" font-size="9" fill="var(--tp-minium)">C_7 open gap [3.2579, 3.3177]</text>\n'
        '            <line x1="372" y1="24" x2="372" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="388" y="22" font-size="10.5" font-weight="600" fill="currentColor">Verified Bounds &amp; Separations</text>\n'
        '            <rect x="388" y="42" width="256" height="58" rx="6" fill="var(--tp-stone)" fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <text x="400" y="64" font-size="9.5" font-weight="600" fill="var(--tp-prussian)">C_5^2 Packing: 5 words → Θ(C_5) = √5</text>\n'
        '            <text x="400" y="84" font-size="9" fill="var(--tp-verdigris)">C_7^5 Packing: 367 → ≥ 3.2579 (&lt; 3.3177)</text>\n'
        '            <rect x="388" y="114" width="256" height="56" rx="6" fill="var(--tp-verdigris)" fill-opacity="0.12" stroke="var(--tp-verdigris)" stroke-width="1.4"/>\n'
        '            <text x="400" y="136" font-size="9.5" font-weight="600" fill="var(--tp-prussian)">Schläfli S_bar: ϑ = 9, rank(A−I) = 7</text>\n'
        '            <text x="400" y="156" font-size="9" fill="var(--tp-minium)">Θ(S ⊠ S_bar) ≥ 27 &gt; 3 × 7 (Haemers 1979)</text>\n'
        '            <text x="48" y="206" font-size="10" fill="var(--tp-verdigris)">Recomputed offline by verify_m13_shannon_capacity.py</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'Wooden-peg ring on slate beside a brass hub with thin rods fanning out, on cream paper.',
    'caption': (
        'Conceptual Vision Plate M.13-V (Imagining What It Would Look Like) · Artistic tabletop view imagining '
        'Shannon\'s five-vertex confusability pentagon beside Lovász\'s geometric umbrella cone. Exact sandwich bounds '
        'and the 27-vertex Schläfli rank check are kept in Plate M.13-A and verify_m13_shannon_capacity.py below.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER COMBINATORIAL INFORMATION DISPATCH · SHANNON CAPACITY & SEMIDEFINITE BOUNDS',
    'headline': 'Lovász\'s Theta Sandwich, Haemers\'s Rank Barrier & the Open Seven-Cycle Capacity Gap',
    'body': (
        'Pairing two symbols lets five error-free codewords pack into a five-cycle, closing Θ(C_5) = √5 via Lovász\'s '
        '1979 orthonormal umbrella (DOI 10.1109/TIT.1979.1055985). Yet Haemers\'s rank-7 bound on the 27-vertex '
        'Schläfli complement (DOI 10.1109/TIT.1979.1056027) separates capacity from theta, and on C_7 the gap '
        '[3.257866, 3.317667] (Polak & Schrijver 2019, DOI 10.1016/j.ipl.2018.11.006) stays open.'
    ),
}

META_3D = (
    'Odd-Cycle Zero-Error Capacity & Lovász Theta Sandwich Manifold',
    'X: Odd Cycle Length n · Z: Block Length k · Y: Achievable Rate α(C_n^k)^(1/k) vs ϑ(C_n)',
)

ES_TRANSLATION = {
    'title_es': 'Capacidad de Error Cero de Shannon, Acotación Theta de Lovász y la Brecha Abierta en C_7',
    'subtitle_es': (
        'Cómo Claude Shannon convirtió la mensajería sin errores en empaquetamientos sobre grafos cíclicos, cómo '
        'László Lovász cerró el ciclo de cinco vértices con un paraguas tridimensional, por qué Willem Haemers '
        'separó el cono geométrico mediante rango matricial en veintisiete rectas y por qué el límite del ciclo de '
        'siete sigue abierto.'
    ),
    'why_es': (
        'Emparejar dos letras borrosas permite transmitir cinco palabras sin error sobre un anillo de cinco símbolos '
        'donde antes solo cabían dos; no obstante, en un anillo de siete símbolos la brecha exacta sigue abierta.'
    ),
    'plain_es': (
        'En palabras sencillas, imagina un canal ruidoso donde cada letra enviada puede confundirse con sus letras '
        'vecinas. Si desean transmitir sin un solo error, deben evitar vecinos contiguos. En un círculo de cinco '
        'letras, elegir letras sueltas permite apenas dos señales seguras. Al enviar pares de letras como palabras '
        'cortas, aparecen esquinas diagonales en una cuadrícula de veinticinco casillas. Cinco pares codificados '
        'quedan bien separados en lugar de cuatro. Ese quinto par eleva la tasa segura promedio por letra arriba de '
        'dos. En 1979, el matemático László Lovász construyó un cono geométrico de vectores que fijó un techo '
        'superior para empaquetar palabras sin error. Su cono igualó el código de cinco pares y cerró el anillo de '
        'cinco letras. No obstante, en un anillo de siete letras persiste una pequeña brecha entre los mejores '
        'códigos hallados por computadora y ese techo superior.'
    ),
    'deep_es': (
        'En el modelo de Shannon (1956, DOI 10.1109/TIT.1956.1056798), las palabras de longitud k sin error forman '
        'un conjunto independiente en el producto fuerte G^k, definiendo Θ(G) = sup_k α(G^k)^(1/k). Lovász (1979, '
        'DOI 10.1109/TIT.1979.1055985) estableció el sándwich α(G) ≤ Θ(G) ≤ ϑ(G) ≤ α*(G) ≤ χ̄(G) y obtuvo para '
        'ciclos impares ϑ(C_n) = n cos(π/n) / [1 + cos(π/n)], cerrando Θ(C_5) = √5 ≈ 2.236068 mediante el conjunto '
        'de cinco pares {(i, 2i mod 5)} en C_5^2. En C_7, nuestro verificador comprueba diez palabras en C_7^2 '
        '(√10 ≈ 3.162278), mientras que Polak y Schrijver (2019, DOI 10.1016/j.ipl.2018.11.006) hallaron 367 '
        'palabras en C_7^5, fijando las cotas de nivel T0–T1 3.257866 ≤ Θ(C_7) ≤ 3.317667 (estado ABIERTO). '
        'Además, Haemers (1979, DOI 10.1109/TIT.1979.1056027) construyó el complemento del grafo de Schläfli '
        'SRG(27, 10, 1, 5) con ϑ(S_bar) = 9 pero rango racional exacto rank(A(S_bar) − I) = 7, refutando que '
        'Θ iguale siempre a ϑ y mostrando Θ(S ⊠ S_bar) ≥ 27 > 21 ≥ Θ(S) Θ(S_bar). Cualquier cota algebraica '
        'estrictamente menor que 3.317667 refutaría la igualdad Θ(C_7) = ϑ(C_7).'
    ),
    'bridge_es': (
        'Extiende M.03 y M.06 al límite de error cero de Shannon: cierra C_5 en √5, separa Schläfli mediante rango 7 '
        'y deja explícita la brecha abierta en C_7.'
    ),
    'act1_title_es': (
        'Acto I — Cinco letras que se confunden con sus vecinas'
    ),
 'act1_dropcap_es': (
     'En septiembre de 1956, Claude Shannon planteó una pregunta sobre un canal sin margen de error. '
     'Su ejemplo más limpio usaba solo cinco letras en anillo. '
     'Cada letra puede confundirse con sus dos vecinas más cercanas al transmitirse. '
     'Si se envía una letra a la vez, a lo sumo dos quedan a salvo. '
     'Agrupar pares de letras parecería dar cuatro pares seguros. '
     'Sin embargo, Shannon halló cinco pares de dos letras que nunca chocan bajo la confusión vecinal. '
     'Ese mensaje extra elevó la tasa sin error por encima de dos por símbolo. '
     'Durante veintitrés años, nadie supo si bloques más largos superarían la raíz de cinco ni cómo fijar un techo superior. '
     'Hoy esa misma brecha sigue abierta en un anillo de siete letras, cuyo límite exacto permanece sin resolver.'
 ),
 'act1_body_es': 'Shannon planteó este problema en su artículo de 1956 sobre capacidad de error cero (DOI 10.1109/TIT.1956.1056798). Dos símbolos comparten una arista en el grafo de confusibilidad cuando el canal puede llevar ambos a la misma salida. Los bloques sin error de longitud k son conjuntos independientes en el producto fuerte de k veces. Ningún par de palabras elegidas puede diferir solo por vecinos confusibles en cada posición. En el ciclo de cinco, los bloques de dos letras suben el conjunto seguro de dos a cinco. László Lovász (1979, DOI 10.1109/TIT.1979.1055985) construyó un cono ortonormal en espacio euclidiano que coincidió con el código de cinco pares y fijó la capacidad del ciclo de cinco.',
 'act1_stakes_es': 'Lovász preguntó si su techo theta iguala la capacidad de error cero en todo grafo y si la capacidad se multiplica entre grafos separados. Willem Haemers (1979, DOI 10.1109/TIT.1979.1056027) respondió negativamente con una cota de rango matricial sobre las veintisiete rectas de una superficie cúbica. Grötschel, Lovász y Schrijver (1981, DOI 10.1007/BF02579273) mostraron que theta es calculable en tiempo polinomial con el método del elipsoide, mientras la independencia exacta sigue siendo intratable. Bohman y Holzman (2003, DOI 10.1109/TIT.2002.808128) subieron las cotas inferiores en complementos de ciclos impares. Vesel y Žerovnik (2002, DOI 10.1016/S0020-0190(01)00229-0) y Polak y Schrijver (2019, DOI 10.1016/j.ipl.2018.11.006) elevaron la cota inferior del ciclo de siete sin cerrar la brecha hasta theta.',
 'pullquote_es': '"Agrupar en pares dos letras confundibles convierte un anillo de cinco puntos en cinco pares claros; sin embargo, en un anillo de siete puntos, más de sesenta años de combinatoria no han cerrado la brecha entre los códigos conocidos y el cono de Lovász."',
 'act2_analogy_es': 'Imagina cinco invitados en una mesa redonda donde quien habla opaca a sus dos vecinos. En una ronda, a lo sumo dos invitados no contiguos hablan sin choque. Haz dos rondas simultáneas para que cada mensaje sea un par de hablantes. Al escalonar quién habla en la primera y segunda ronda, cinco pares transmiten sin traslape vecinal en ambas rondas. Aquí termina la analogía: los asientos viven en rejillas enteras finitas que crecen exponencialmente con la longitud del bloque. El paraguas de Lovász acomoda vectores en espacio euclidiano continuo y la cota de Haemers cuenta rango lineal sobre un cuerpo.',
 'act2_plain_primer_es': 'Esta mesa de trabajo expone dos controles discretos del problema de ciclos impares de Shannon. El primer deslizador fija la Longitud del Ciclo Impar de cinco a trece vértices, pasando del ciclo de cinco ya cerrado al ciclo abierto de siete y anillos más largos. Actualiza al instante el piso de una letra, el techo fraccionario, el cubrimiento por clicas y la cota espectral de Lovász. El segundo deslizador fija la Longitud del Bloque de uno a cinco símbolos, mostrando cómo los bloques largos acercan la tasa por símbolo al techo del cono geométrico.',
 'act2_intuition_es': 'Para construir el sándwich α(G) ≤ Θ(G) ≤ ϑ(G) ≤ α*(G) ≤ χ̄(G), asigna a cada vértice i un vector unitario u_i ∈ ℝ^d con u_i · u_j = 0 en cada no arista (i, j). Sobre soportes unitarios c, define ϑ(G) = min_{c, {u_i}} max_i 1 / (c · u_i)². En cualquier conjunto independiente S, la ortogonalidad da ∑_{i ∈ S} (c · u_i)² ≤ ‖c‖² = 1, obligando a ϑ(G) ≥ α(G). Los productos tensoriales u_i ⊗ v_j preservan la ortogonalidad en G ⊠ H, así que ϑ(G ⊠ H) = ϑ(G) ϑ(H) y α(G^k)^(1/k) ≤ ϑ(G) para todo k. En C_5, cinco vectores en ℝ³ con cos²φ = 1/√5 hacen ortogonales a los no vecinos y fijan ϑ(C_5) = √5 ≈ 2.236068.',
 'act2_deepening_es': 'Para ciclos impares C_n (n ≥ 5), Lovász (1979, Teorema 9) obtuvo ϑ(C_n) desde los autovalores λ_m = 2 cos(2πm/n) de A(C_n). Con λ_min = −2 cos(π/n) en un ciclo regular k = 2, resulta ϑ(C_n) = −n λ_min / (2 − λ_min) = n cos(π/n) / [1 + cos(π/n)]. De forma equivalente, M = I + A(C_n) / [2 cos(π/n)] tiene diagonal unitaria, se anula en no aristas y tiene autovalores 1 + cos(2πm/n) / cos(π/n) ≥ 0, dando una factorización de Gram explícita. Haemers (1979) mostró que ϑ(G) no es ajustada en todo grafo. En el grafo de 27 rectas S_bar = SRG(27, 10, 1, 5), los autovalores {10¹, 1²⁰, (−5)⁶} dan ϑ(S_bar) = 9. Sin embargo, B = A(S_bar) − I se ajusta a S_bar con diagonal −1 y rango racional exacto 27 − 20 = 7, obligando a Θ(S_bar) ≤ 7 < 9 y Θ(S ⊠ S_bar) ≥ 27 > 3 × 7 ≥ Θ(S) Θ(S_bar).',
 'act4_human_ai_es': 'La capacidad de error cero conecta la teoría de la información, la optimización semidefinida y la combinatoria extremal. El cono de Lovász convirtió un límite exponencial en un problema convexo resoluble en tiempo polinomial, guiando jerarquías semidefinidas en optimización y no localidad cuántica. La barrera de rango en 27 vértices de Haemers y la no aditividad de Alon muestran que ninguna relajación única captura toda obstrucción algebraica en códigos de bloques finitos.',
 'act4_deepening_es': 'Bajo el marco Tier T0–T1 de este folio, α(C_5) < ϑ(C_5) = Θ(C_5) = √5, 367^(1/5) ≈ 3.257866 ≤ Θ(C_7) ≤ ϑ(C_7) ≈ 3.317667 y Θ(S_bar) ≤ 7 < 9 = ϑ(S_bar) se apoyan en teoremas publicados y verificación determinista racional y numérica. El valor exacto de Θ(C_7) sigue ABIERTO. Una cota superior algebraica menor que 3.317667 refutaría Θ(C_7) = ϑ(C_7); un conjunto independiente en C_7^k por encima de 3.257866 subiría la cota inferior. El verificador offline aplica un defecto implantado (i, i) en C_5^2 y una arista invertida en S_bar para que los testigos rotos fallen.',
 'disc_body_es': 'Emparejar dos símbolos permite que cinco palabras código libres de error quepan en un ciclo de cinco, cerrando Θ(C_5) = √5 a través del paraguas ortonormal de Lovász de 1979 (DOI 10.1109/TIT.1979.1055985). Sin embargo, la cota de rango 7 de Haemers en el complemento de Schläfli de 27 vértices (DOI 10.1109/TIT.1979.1056027) separa la capacidad de theta, y en C_7 la brecha [3.257866, 3.317667] (Polak & Schrijver 2019, DOI 10.1016/j.ipl.2018.11.006) permanece abierta.',
 'steps_es': [
     'Etapa 1 (Grafos de confusibilidad y productos fuertes, Shannon 1956): Claude Shannon (DOI 10.1109/TIT.1956.1056798) modeló un canal ruidoso como un grafo G cuyas aristas enlazan letras que pueden confundirse en una salida. Las palabras sin error de longitud k forman un conjunto independiente en el producto fuerte G^k, dando Θ(G) = sup_k α(G^k)^(1/k). En C_5, α(C_5) = 2, mientras los cinco pares (i, 2i mod 5) en C_5^2 dan Θ(C_5) ≥ √5.',
     'Etapa 2 (Paraguas ortonormales de Lovász y sándwich, 1979): László Lovász (DOI 10.1109/TIT.1979.1055985) colocó vectores unitarios u_i ortogonales en no aristas y minimizó max_i 1/(c · u_i)^2 sobre soportes unitarios c. Como ϑ es multiplicativa bajo productos fuertes, α(G) ≤ Θ(G) ≤ ϑ(G) ≤ α*(G) ≤ χ̄(G). En ciclos impares, ϑ(C_n) = n cos(π/n) / [1 + cos(π/n)], fijando Θ(C_5) = √5 ≈ 2.236068 con cos²φ = 1/√5.',
     'Etapa 3 (Separación de minrank de Haemers en Schläfli, 1979): Willem Haemers (DOI 10.1109/TIT.1979.1056027) acotó Θ(G) con el rango mínimo de una matriz que se ajuste a G sobre un cuerpo. En S_bar = SRG(27, 10, 1, 5), el espectro {10^1, 1^20, (-5)^6} da ϑ(S_bar) = 9, mientras A(S_bar) − I tiene rango racional exacto 7. Así Θ(S_bar) ≤ 7 < 9 y la diagonal en S ⊠ S_bar da Θ(S ⊠ S_bar) ≥ 27 > 3 × 7 ≥ Θ(S) Θ(S_bar).',
     'Etapa 4 (Hipótesis abierta sobre C_7, cotas Tier T0–T1 y falsación): En C_7, Polak y Schrijver (2019, DOI 10.1016/j.ipl.2018.11.006) hallaron 367 vértices independientes en C_7^5, fijando 367^(1/5) ≈ 3.257866 ≤ Θ(C_7) ≤ ϑ(C_7) ≈ 3.317667 (ABIERTO). Cualquier cota superior algebraica menor que 3.317667 refuta Θ(C_7) = ϑ(C_7); cualquier código con α(C_7^k)^(1/k) > 3.257866 eleva el piso inferior.',
 ],
 'rules_es': [
     'Modela los códigos de bloque de k símbolos con error cero como conjuntos independientes en el producto fuerte de k veces G^{⊠k}, nunca en el producto de caja cartesiano, para capturar la confusibilidad en coordenadas simultáneas.',
     'Aplica el sándwich de Lovász alpha(G) <= Theta(G) <= vartheta(G) <= alpha*(G) <= chi_bar(G) y calcula los valores de theta para ciclos impares mediante n * cos(pi/n) / (1 + cos(pi/n)).',
     'No trates a vartheta(G) como igual a Theta(G) en general: revisa las cotas algebraicas de minrank, como el rango de Haemers rank(A(S_bar) - I) = 7 < 9 = vartheta(S_bar) en el complemento de Schläfli de 27 vértices.',
     'Mantén a Theta(C_7) explícitamente etiquetado como ABIERTO entre el piso inferior verificado 367^(1/5) (~3.257866) y la cota superior de Lovász vartheta(C_7) (~3.317667).',
 ],
 'walkthrough_es': [
     'Experimento 1 (Cierre en C_5): Fija n = 5 y mueve el bloque de k = 1 a k = 2. La tasa sube de α(C_5) = 2.000000 a √5 = 2.236068 y cierra la brecha frente a ϑ(C_5) = 2.236068.',
     'Experimento 2 (Brecha abierta en C_7): Fija n = 7 y sube k de 1 (tasa 3.000000) pasando por k = 2 (√10 ≈ 3.162278) hasta k = 5 (367^(1/5) ≈ 3.257866, Polak y Schrijver 2019). Queda una brecha de 0.059801 bajo ϑ(C_7) = 3.317667.',
     'Experimento 3 (Ciclos impares mayores): Pasa n a 9, 11 y 13 para comparar α = (n−1)/2, los empaques cuadrados verificados (18 en C_9^2, 27 en C_11^2, 39 en C_13^2), ϑ(C_n) y α* = n/2. El script verify_m13_shannon_capacity.py verifica además el rango 7 de Haemers en Schläfli.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Cinco invitados en dos rondas simultáneas',
     'analogy_sub': 'Diagonalizar pares evita colisiones de vecinos en una sola ronda (2 por ronda vs 5 por par)',
     'force_a_title': 'Empaque de producto fuerte α(G^k)^(1/k)',
     'force_a_sub': 'Cota inferior combinatoria que asciende mediante códigos de bloque de letras múltiples (367 en C_7^5)',
     'force_b_title': 'Paraguas de Lovász y rango de Haemers',
     'force_b_sub': 'Techo de cono semidefinido continuo vs techo de rango de matriz de campo finito discreto',
     'threshold_title': 'Cierra el sándwich de capacidad frente a la brecha abierta',
     'threshold_pass': 'C_5 cerrado: el código inferior √5 coincide con el cono ϑ(C_5) en 2.236068',
     'threshold_fail': 'C_7 abierto: el código inferior 3.257866 permanece estrictamente por debajo del techo del cono 3.317667',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.13-A · SDP EN TIEMPO POLINOMIAL VS. ALPHA NP-HARD',
     'body': 'Grötschel, Lovász & Schrijver (1981, DOI 10.1007/BF02579273) mostraron, mediante el método del elipsoide, que ϑ(G) puede aproximarse con cualquier precisión racional en tiempo polinomial, a pesar de que tanto α(G) como χ̄(G) son NP-hard. Siempre que α(G) = χ̄(G) (grafos perfectos), el sándwich colapsa en una igualdad y produce ambas cantidades en tiempo polinomial.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.13-B · NO ADITIVIDAD BAJO LA UNIÓN DISJUNTA (ALON 1998)',
     'body': 'Shannon preguntó en 1956 si la capacidad de una unión disjunta es igual a la suma Θ(G ⊔ H) = Θ(G) + Θ(H). Noga Alon (1998, DOI 10.1007/PL00009824) construyó grafos G y H para los cuales Θ(G) y Θ(H) están acotados mientras que Θ(G ⊔ H) crece mucho más, mostrando que la codificación de bloques a través de dos canales separados puede mezclar palabras código de manera más eficiente que cualquier canal por separado.',
 },
}
