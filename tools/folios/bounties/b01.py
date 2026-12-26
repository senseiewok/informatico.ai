# -*- coding: utf-8 -*-
"""Open Bounties — Folio B.01: Erdős Sidon B₂ Sets, Golomb Rulers & Lean 4 Formalization."""

FOLIO = {'slug': 'b01',
 'folio_id': 'B.01',
 'bounty_id': 'BOUNTY-M1',
 'cat': 'math',
 'plate_slug': 'b01',
 'pillar_label_en': 'Mathematics & Lean 4 Formalization',
 'pillar_label_es': 'Matemáticas y Formalización en Lean 4',
 'badge_en': 'GRAND CHALLENGE B.01 (M-1) · ERDŐS #30 (OPEN) · AIMO ARCHIVED',
 'badge_es': 'GRAN RETO B.01 (M-1) · ERDŐS #30 (ABIERTO) · AIMO ARCHIVADO',
 'title': 'Erdős Sidon B₂ Sets, Golomb Rulers & Lean 4 Formalization',
 'title_es': 'Conjuntos de Sidon B₂ de Erdős, Reglas de Golomb y Formalización en Lean 4',
 'subtitle': 'How greedy Mian–Chowla constructions, the Erdős–Turán–Lindström √N + N^(1/4) + 1 '
             'upper bound, and Lean 4 blueprints frame pairwise-distinct sum sets, with an '
             'offline Python worked example.',
 'subtitle_es': 'Cómo la construcción voraz de Mian–Chowla, la cota √N + N^(1/4) + 1 de '
                'Erdős–Turán–Lindström y los planos en Lean 4 enmarcan los conjuntos con sumas '
                'por pares distintas, con un ejemplo resuelto en Python.',
 'why_en': 'The rule against repeated sums also rules out repeated distances. Radio astronomers use it to place receivers along a line so that every pair measures a different spacing.',
 'why_es': 'La regla que evita sumas repetidas también evita distancias repetidas. Los radioastrónomos la usan para colocar receptores a lo largo de una línea, de modo que cada par mida una separación distinta.',
 'why_it_matters': 'The rule against repeated sums also rules out repeated distances. Radio astronomers use it to place receivers along a line so that every pair measures a different spacing.',
 'governing_law': '∀ i ≤ j, k ≤ l: a_i + a_j = a_k + a_l ⇒ (i,j) = (k,l) · |A ∩ [1,N]| < √N + '
                  'N^(1/4) + 1',
 'governing_law_latex': r"\forall\, i \le j,\, k \le l:\; a_i + a_j = a_k + a_l \\ \Longrightarrow (i,j) = (k,l), \\ |A \cap [1, N]| < \sqrt{N} + N^{1/4} + 1",
 'pass_pill_en': 'PASS · |A_MC(500)| = 20 < 28.0894',
 'pass_pill_es': 'APROBADO · |A_MC(500)| = 20 < 28.0894',
 'verifier_script': 'bounties/bounty_m1_erdos_sidon_lean4.py',
 'skill_dir': 'skills/bounties/b01',
 'skill_name': 'bounty-b01-erdos-sidon-lean4',
 'primary_doi': '10.1112/jlms/s1-16.4.212',
 'scite_summary': 'Crossref & Scite index [observed: Scite ML citation classification]: Erdős & '
                  'Turán (1941, DOI 10.1112/jlms/s1-16.4.212, Crossref cache fetched 2026-11-10; '
                  'Sidon upper-bound anchor, not indexed in Scite cache); de Moura & Ullrich '
                  '(2021) 685 citing publications (statement tallies: 0 supporting, 370 '
                  'mentioning, 0 contrasting; cache fetched 2026-11-15); Bourgain & Demeter '
                  '(2015, harmonic-analysis background) 595 citing publications (statement '
                  'tallies: 13 supporting, 935 mentioning, 2 contrasting; cache fetched '
                  '2026-12-01); zero retraction notices.',
 'date_published': '2026-11-04',
 'date_redated': '2026-11-15',
 'current_edition': 'REV 1.3',
 'reading_time': '13 MIN READ',
 'companion_folios': [('math', 'm11', 'Folio M.11', '3D Kakeya & Guth–Maynard 30/13 Riemann Bound'),
                      ('math', 'm12', 'Folio M.12', 'Reading a Machine-Checked Proof'),
                      ('math',
                       'm01',
                       'Folio M.01',
                       'Modularity Lifting, Spectral Zero-Density & #3-SAT')],
 'external_links': [('Erdős Problems Registry (#30 — Open)', 'https://www.erdosproblems.com/30'),
                    ('XTX Markets Philanthropy Update (2026-09-16, AIMO Closed)',
                     'https://aimoprize.com/updates/2026-09-16-update-on-xtx-markets-ai-philanthropy'),
                    ('anthropics/formal-math (Lean 4)',
                     'https://github.com/anthropics/formal-math')],
 'act1_dropcap': 'Write down 1, 2, 4 and 7, then add them in pairs, counting each number added to itself. Two of the sums collide: 1 + 7 and 4 + 4 both make 8. Change the 7 to an 8 and all ten sums are different. In 1932 Simon Sidon put the general question to Paul Erdős: how many whole numbers can you choose between 1 and N before two pairs must give the same sum? More than 90 years later it is still not fully answered. The count is known to be close to the square root of N, and how close is an open problem with a $1,000 prize listed on it.',
 'act1_body': "Two results fence the answer in from above. Erdős and Paul Turán showed in 1941 that any such set, called a Sidon or B₂ set, satisfies |A ∩ [1, N]| ≤ √N + O(N^(1/4)), and Bernt Lindström refined this in 1969 to |A ∩ [1, N]| < √N + N^(1/4) + 1. The $1,000 prize listed for Erdős Problem #30 asks whether the error term is O(N^ε) for every ε > 0, or even O(1); Thomas Bloom's erdosproblems.com registry tracks the question as Problem #30. For N = 500 the numbers are concrete. The ceiling is 28.0894, so no set of 29 can exist. The greedy rule this page runs, which always adds the smallest number that causes no collision, stops at 20. Better sets are known: a 26-mark Golomb ruler of length 492 fits, and exhaustive computer searches show that 27 marks need a length of 553, so the true answer at N = 500 is 26. Between 2024 and 2026, open Lean 4 projects, such as Terence Tao and collaborators' Polynomial Freiman–Ruzsa blueprint (teorth/pfr) and Anthropic's Lean 4 repositories (anthropics/fermats-last-theorem, anthropics/formal-math), showed how combinatorial lemmas can be checked by a type kernel. This folio does not run Lean 4, build those repositories, or address Problem #30: its check is an offline Python script.",
 'pullquote': 'Between 1 and 500, the greedy rule finds 20 numbers with no repeated sum, and no set of 29 can exist.',
 'act1_title': 'Act I — A 1932 question about sums that never repeat',
 'chronology': [('1932', 'Simon Sidon poses the B₂ pairwise-distinct sum problem to Paul Erdős while studying lacunary trigonometric series.'),
  ('1938', 'James Singer constructs projective-plane difference sets over F_q for prime powers q, packing q + 1 marks into [1, q² + q + 1] with |A| ≥ √N − o(√N).'),
  ('1941', 'Paul Erdős and Paul Turán give the sliding-window Cauchy–Schwarz bound |A ∩ [1, N]| ≤ √N + O(N^(1/4)) (DOI 10.1112/jlms/s1-16.4.212); Bernt Lindström (1969) derives |A ∩ [1, N]| < √N + N^(1/4) + 1 for all N.'),
  ('1944', 'Abdul Majid Mian and Sarvadaman Chowla define the lexicographically first greedy B₂ sequence (1, 2, 4, 8, 13, 21, 31, 45, ...).'),
  ('2015', 'Jean Bourgain and Ciprian Demeter give l² decoupling (DOI 10.4007/annals.2015.182.1.9), reshaping exponential-sum estimates in additive number theory.'),
  ('2023', 'Thomas Bloom launches erdosproblems.com; Problem #30 is still listed as open.'),
  ('2026', 'XTX Markets closes the AIMO Prize on 2026-09-16 (~$1.62M awarded) and shifts funding to Lean FRO ($10M to 2030), Mathlib ($10M to 2030), and SAIR.')],
 'act2_intuition': 'Why can a Sidon subset of {1, ..., N} contain at most approximately √N elements? '
                   'Because k elements form k(k−1)/2 positive differences a_j − a_i inside {1, '
                   '..., N−1} without repetition. Averaging occupancy across sliding windows of '
                   'width m ≈ N^(3/4) trims the bound to √N + N^(1/4) + 1.',
 'sliders': [{'id': 'tp-bounty-s0',
              'label': 'Interval Horizon N',
              'min': 100,
              'max': 900,
              'step': 20,
              'value': 500,
              'unit': 'N = '},
             {'id': 'tp-bounty-s1',
              'label': 'Candidate Set Cardinality |A|',
              'min': 10,
              'max': 40,
              'step': 1,
              'value': 20,
              'unit': '|A| = '}],
 'readouts': [{'label': 'Mian–Chowla Greedy |A(N)|', 'value': '20 elements (at N = 500)'},
              {'label': 'Erdős–Turán–Lindström Bound', 'value': '28.0894 (√N + N^(1/4) + 1)'},
              {'label': 'Pairwise Sum Collisions', 'value': '0 collisions (210 unique sums)'},
              {'label': 'B₂ Invariant Check (Python, Worked Example)', 'value': 'PASS · ZERO COLLISIONS'}],
 'steps': ['Stage 1: Lexicographic Mian–Chowla Greedy Generation — Append the smallest integer '
           'c ∈ [1, N] whose sums {c + a : a ∈ A} ∪ {2c} avoid all prior pairwise sums.',
           'Stage 2: Quadratic Sum & Difference Packing — Check that k = |A| distinct marks in '
           '[1, N] yield k(k+1)/2 distinct pairwise sums in [2, 2N].',
           'Stage 3: Erdős–Turán–Lindström Upper Envelope — Apply sliding-window Cauchy–Schwarz '
           'variance over width m ≈ ⌊N^(3/4)⌋ so every Sidon subset satisfies |A ∩ [1, N]| < √N '
           '+ N^(1/4) + 1.',
           'Stage 4: Finite-Set B₂ Check — Test all unordered pairs in Python O(|A|²) (a check '
           'that Lean 4 projects can express on Finset, though Lean 4 is not run here).'],
 'rules': ['Pairwise Sum Uniqueness Invariant: For every Sidon B₂ subset A ⊂ [1, N], the sumset A + '
           'A over unordered pairs has size |A|(|A| + 1) / 2; one duplicate sum breaks B₂.',
           'Erdős–Turán–Lindström Upper Bound: Every Sidon subset of [1, N] satisfies |A| < √N + '
           'N^(1/4) + 1 (at N = 500, |A_MC| = 20 < 28.0894; at N = 900, |A_MC| = 25 < 36.4772).',
           'Forced Collision Threshold: Choosing |A| ≥ √N + N^(1/4) + 1 inside [1, N] forces at '
           'least one duplicate sum a_i + a_j = a_k + a_l among distinct unordered pairs.'],
 'sidenote_1': {'kicker': 'SIDENOTE B.01-A · THREE WORKBENCH REGIMES',
                'body': "At N = 500, |A| ≤ 20 is built as a Mian–Chowla prefix; for 21 ≤ |A| ≤ 28 this page builds no set and the bound 28.0894 excludes none; and |A| ≥ 29 breaches the upper bound, forcing a sum collision. Outside this page's model the answer is known: a 26-mark Golomb ruler of length 492 fits, and exhaustive computer searches show that 27 marks need a length of 553 (OEIS A003022), so the true maximum is 26."},
 'sidenote_2': {'kicker': 'SIDENOTE B.01-B · SINGER DIFFERENCE SETS VS. MIAN–CHOWLA',
                'body': 'Greedy Mian–Chowla reaches |A_MC(500)| = 20 without lookahead, whereas '
                        'Singer projective-plane sets for prime powers q pack q + 1 marks into '
                        '[1, q² + q + 1] (for q = 19, 20 marks fit in [1, 381]).'},
 'walkthrough': ['Set Interval Horizon N = 500 and Candidate Cardinality |A| = 20: check that the '
                 'Mian–Chowla greedy prefix yields 210 unique pairwise sums below 28.0894.',
                 'Move |A| into 21..28 at N = 500 to view the band above greedy that this bound does not exclude (sets of up to 26 are known; 27 and 28 are ruled out by exhaustive search), then push |A| to 29 or higher (or click [⚡ Counterfactual Axiom-Knockout] at |A| = 31) to cross 28.0894 and force a collision.',
                 'Scrub N up to 900: watch √N + N^(1/4) + 1 rise from 14.1623 (at N = 100) to '
                 '36.4772 while greedy Mian–Chowla reaches 25 collision-free elements.'],
 't0_t1_certified': ['Deterministic Mian–Chowla greedy B₂ generator, interval check, and O(|A|²) '
                     'pairwise-sum verifier in bounties/bounty_m1_erdos_sidon_lean4.py (with '
                     '--planted-defect negative controls).',
                     'Floating-point evaluation of the Erdős–Turán–Lindström bound √N + N^(1/4) '
                     '+ 1 across N ∈ [100, 900] using only the Python standard library.',
                     'Context links to public Lean 4 repositories (anthropics/formal-math, '
                     'anthropics/fermats-last-theorem, and teorth/pfr; not compiled here).'],
 't2_t3_open_horizon': ['Erdős Problem #30 ($1,000 open prize on erdosproblems.com/30): Determine '
                        'whether |A ∩ [1, N]| = √N + O(N^ε) for every ε > 0, lowering the 1/4 '
                        'exponent from Erdős and Turán (1941).',
                        'Historical context (AIMO closed 2026-09-16): XTX Markets concluded the '
                        'AIMO Prize in September 2026 and shifted support to Lean FRO, Mathlib, '
                        'and SAIR.'],
 'sources': ['Erdős, P., & Turán, P. (1941). On a problem of Sidon in additive number theory, and '
             'on some related problems. Journal of the London Mathematical Society, s1-16(4), '
             '212–215. DOI 10.1112/jlms/s1-16.4.212',
             'Mian, A. M., & Chowla, S. (1944). On the B₂ sequences of Sidon. Proceedings of the '
             'National Academy of Sciences, India, Section A, 14, 3–4.',
             'Lindström, B. (1969). An inequality for B₂-sequences. Journal of Combinatorial '
             'Theory, 6(2), 211–212.',
             'Bourgain, J., & Demeter, C. (2015). The proof of the l² decoupling conjecture. '
             'Annals of Mathematics, 182(1), 351–389. DOI 10.4007/annals.2015.182.1.9',
             'de Moura, L., & Ullrich, S. (2021). The Lean 4 theorem prover and programming '
             'language. CADE-28, Lecture Notes in Computer Science, 12699, 625–635. DOI '
             '10.1007/978-3-030-79876-5_37',
             'Anthropic Formal Math & Lean 4 Repositories (2026): '
             'https://github.com/anthropics/formal-math and '
             'https://github.com/anthropics/fermats-last-theorem'],
 'act1_plain_bridge': 'Imagine choosing a small list of whole numbers so that for every pair you '
                      'pick (including the same number twice), their sum comes out different. For '
                      '{1, 2, 4, 8}, the ten pairwise sums are 2, 3, 4, 5, 6, 8, 9, 10, 12, and '
                      '16—all distinct. As you pack more integers into a span like 1 to 500, '
                      'available totals run short and two pairs land on the same sum. Paul Erdős '
                      'spent decades asking: what is the absolute maximum number of integers you '
                      'can cram into a given interval without triggering a single sum collision? '
                      'The same spacing rule defines Golomb rulers used to lay out linear '
                      'radio-interferometer baselines without duplicate spatial frequencies.',
 'act1_stakes': 'In linear radio interferometry, placing receivers at integer marks along a '
                'baseline samples spatial frequencies given by pairwise position differences. '
                'Distinct pairwise differences define a Golomb ruler—or Sidon B₂ set—so k '
                'receivers sample all k(k−1)/2 distinct baselines without redundant pairs.\n'
                '\n'
                'Determining the asymptotic capacity of such sets has remained open since the '
                '1930s. Erdős and Turán (1941) showed |A ∩ [1, N]| ≤ √N + O(N^(1/4)), and '
                'Lindström (1969) derived |A ∩ [1, N]| < √N + N^(1/4) + 1 for every N. Later work '
                'trimmed the constant on N^(1/4) slightly below 1 for large N, yet lowering the '
                "1/4 exponent remains an unsolved $1,000 problem on Thomas Bloom's "
                'erdosproblems.com registry (Problem #30). During 2024–2026, teorth/pfr and '
                'anthropics/formal-math showed how additive-combinatorial arguments can be '
                'checked in Lean 4, though neither targets Sidon sets. Meanwhile, the AIMO Prize '
                'closed on 16 September 2026 (~$1.62M awarded) as XTX Markets redirected support '
                'to Lean FRO, Mathlib, and SAIR.',
 'act2_analogy': 'Picture a counter with pigeonholes numbered 2 to 2N and a '
                 'pouch of brass weights stamped with distinct integers in [1, N]. Each pair of '
                 'weights (or a weight paired with itself) drops a receipt into the pigeonhole '
                 'for its total. The Sidon B₂ rule—for i ≤ j and k ≤ l, a_i + a_j = a_k + a_l '
                 'implies (i, j) = (k, l)—allows at most one receipt per slot. Carrying k weights '
                 'creates k(k+1)/2 receipts. At N = 500, √500 + 500^(1/4) + 1 ≈ 28.0894 shows '
                 'that 29 or more weights in [1, 500] force two receipts into one slot.',
 'act2_plain_primer': 'The console exposes two sliders. Interval Horizon N runs from 100 to 900, raising √N + N^(1/4) + 1 from 14.1623 (at N = 100) to 36.4772 (at N = 900). Candidate Set Cardinality |A| runs from 10 to 40 across three regimes. At or below the greedy Mian–Chowla count |A_MC(N)| (20 at N = 500, giving 210 distinct sums), the greedy prefix builds an explicit collision-free set. Between |A_MC(N)| and the upper bound (21 to 28 at N = 500), the greedy rule builds no set of that size, and the upper bound alone does not rule one out. Other methods settle it at N = 500: sets of 26 are known, and exhaustive searches rule out 27. Setting |A| to 29 or higher at N = 500 (or clicking [⚡ Counterfactual Axiom-Knockout] at |A| = 31) crosses 28.0894 and forces a pairwise sum collision.',
 'distill_diagram_es': {
     'analogy_title': 'El muro de casilleros de pesas de latón',
     'analogy_sub': 'Cada par no ordenado de pesas ocupa su propia casilla de suma',
     'force_a_title': 'Horizonte del intervalo N',
     'force_a_sub': 'Amplía [1, N] y eleva el techo √N + N^(1/4) + 1',
     'force_b_title': 'Cardinalidad del conjunto candidato |A|',
     'force_b_sub': 'Genera |A|(|A|+1)/2 sumas por pares que compiten por casillas',
     'threshold_title': 'Barrera de Erdős–Turán–Lindström',
     'threshold_eq': '|A| < √N + N^(1/4) + 1',
     'threshold_sub': 'Cota superior: alcanzarla o superarla fuerza una colisión',
     'threshold_pass': 'Prefijo voraz Mian–Chowla (|A| ≤ 20 en N = 500): 0 colisiones',
     'threshold_fail': 'Cruce de cota (|A| ≥ 29 en N = 500): suma duplicada forzada',
 },
 'distill_diagram': {'analogy_title': 'The Brass Weight Pigeonhole Wall',
                     'analogy_sub': 'Each unordered pair of weights occupies its own sum slot',
                     'force_a_title': 'Interval Horizon N',
                     'force_a_sub': 'Widens [1, N] and raises the √N + N^(1/4) + 1 ceiling',
                     'force_b_title': 'Candidate Set Cardinality |A|',
                     'force_b_sub': 'Produces |A|(|A|+1)/2 pairwise sums competing for slots',
                     'threshold_title': 'Erdős–Turán–Lindström Barrier',
                     'threshold_eq': '|A| < √N + N^(1/4) + 1',
                     'threshold_sub': 'Upper bound: reaching or exceeding it forces a collision',
                     'threshold_pass': 'Greedy Mian–Chowla prefix (|A| ≤ 20 at N = 500): 0 '
                                       'collisions',
                     'threshold_fail': 'Bound breach (|A| ≥ 29 at N = 500): duplicate sum forced',
                     'caption': 'Visual Intuition Bridge Plate B.01-D: Interval horizon N versus '
                                'candidate size |A| separates constructed Mian–Chowla sets, the '
                                'search gap above greedy, and forced collisions above √N + '
                                'N^(1/4) + 1.'},
 'act2_deepening': 'For a Sidon B₂ set A = {a_1 < ... < a_k} ⊂ [1, N], the k(k−1)/2 positive differences a_j − a_i are distinct integers in [1, N−1], giving k(k−1)/2 ≤ N − 1 and k ≤ √(2N). Erdős and Turán (1941) reduced the leading constant to 1 by averaging occupancy across sliding windows of width m ≈ ⌊N^(3/4)⌋ via Cauchy–Schwarz, yielding |A ∩ [1, N]| ≤ √N + O(N^(1/4)). Lindström (1969) refined the telescoping sum to |A ∩ [1, N]| < √N + N^(1/4) + 1 for all N ≥ 1. At N = 500, 22.3607 + 4.7287 + 1 = 28.0894, capping any Sidon subset at 28 elements (the true maximum at N = 500 is 26, from Golomb-ruler searches). Greedy Mian–Chowla generation yields the 20-element set {1, 2, 4, 8, 13, 21, 31, 45, 66, 81, 97, 123, 148, 182, 204, 252, 290, 361, 401, 475} at N = 500 and 25 elements (ending at 822) at N = 900, while Singer (1938) packed q + 1 marks into [1, q² + q + 1] for prime powers q.',
 'act4_human_ai': 'Work on Sidon sets pairs finite backtrack search with analytic bounds. In '
                  'Lean 4 (leanprover-community/mathlib4), the B₂ property on a finite set may be '
                  'encoded as a decidable predicate on ordered pairs, separating search from '
                  'kernel checking. Collaborative blueprints such as Terence Tao and coauthors\' '
                  'Polynomial Freiman–Ruzsa project (teorth/pfr) break additive theorems into '
                  'lemma graphs, while repositories such as anthropics/formal-math explore '
                  'automated tactic search against Lean 4. Neither formalizes Erdős Problem #30, '
                  'and this folio runs only an offline Python script; closing the gap between '
                  'N^(1/4) and O(N^ε) still awaits a new mathematical argument.',
 'act4_deepening': 'To keep this worked example checkable offline, Folio B.01 ships with a '
                   'standard-library Python script (bounties/bounty_m1_erdos_sidon_lean4.py) and '
                   'a companion skill (skills/bounties/b01/SKILL.md). Language models often '
                   'propose integer lists that hide a duplicate difference or step outside [1, '
                   'N]. The script builds the Mian–Chowla sequence up to N, checks that candidate '
                   'elements are distinct integers in [1, N], hashes all |A|(|A|+1)/2 unordered '
                   'sums, and compares |A| against √N + N^(1/4) + 1. With --planted-defect, it '
                   'runs three negative controls at N = 500: a 20-element set with collision 1 + '
                   '7 = 4 + 4 = 8, a 31-element subset exceeding 28.0894, and a 22-element '
                   'collision-free set reaching 593 > 500, exiting non-zero when all three fail.',
 'plain_es': 'Un conjunto de Sidon es una lista de enteros dentro de un tramo—como del 1 al 500—donde ningún par repite la misma suma. Con {1, 2, 4, 8}, las diez sumas posibles (incluyendo dobles como 4 + 4 = 8) son distintas; con {1, 2, 4, 7} chocan 1 + 7 = 8 y 4 + 4 = 8. Al meter más números en el intervalo, las sumas disponibles se agotan. Paul Erdős ofreció premios a quien calculara cuántos números caben como máximo sin provocar un solo choque. Esa misma condición define las reglas de Golomb en interferometría de radio.',
 'deep_es': 'Un conjunto de Sidon B₂ con k elementos en [1, N] genera k(k+1)/2 sumas por pares en [2, 2N] y k(k−1)/2 diferencias positivas en [1, N−1], todas distintas. Erdős y Turán (1941) aplicaron Cauchy–Schwarz sobre ventanas de ancho m ≈ N^(3/4) para obtener |A ∩ [1, N]| ≤ √N + O(N^(1/4)), y Bernt Lindström derivó en 1969 |A ∩ [1, N]| < √N + N^(1/4) + 1 para todo N ≥ 1. En N = 500 esa cota vale 28.0894: Mian–Chowla construye 20 elementos con 210 sumas únicas revisadas en Python (este repositorio no ejecuta Lean 4), entre 21 y 28 la regla voraz no construye nada y la cota no descarta nada (por otros métodos se sabe que el máximo real es 26), y desde 29 elementos el techo fuerza colisión.',
 'easy_history_title_en': 'How Pioneers Framed This Question: From 1932 Fourier Series & Golomb '
                          'Rulers to Lean 4 Blueprints',
 'easy_history_title_es': 'Cómo se Forjó Esta Pregunta: De las Series de Fourier de 1932 a los '
                          'Planos en Lean 4',
 'easy_history_en': 'In 1932, Simon Sidon was studying lacunary trigonometric series in Budapest '
                    'when he asked Paul Erdős how many integers in [1, N] can avoid repeated '
                    'pairwise sums. Powers of two (1, 2, 4, 8) avoid collisions but leave only '
                    'O(log N) marks. In 1938, James Singer used finite projective planes over '
                    'prime-power fields F_q to place q + 1 marks in [1, q² + q + 1], while Erdős '
                    'and Turán (1941) and Lindström (1969) bounded every Sidon subset below √N + '
                    'N^(1/4) + 1.\n\n'
                    'Mid-century radio astronomers and Solomon Golomb linked these sets to '
                    'non-redundant interferometer baselines. Despite decades of search and '
                    "Erdős's $1,000 Problem #30 prize, lowering the 1/4 error exponent remains "
                    'open. Between 2024 and 2026, Lean 4 blueprints (such as teorth/pfr) and '
                    'formalization repositories (such as anthropics/formal-math) built workflows '
                    'for checking additive-combinatorial lemmas.',
 'easy_history_es': 'En 1932, Simon Sidon estudiaba series trigonométricas lacunarias en Budapest '
                    'cuando preguntó a Paul Erdős cuántos enteros entre 1 y N evitan sumas por '
                    'pares repetidas. Las potencias de dos (1, 2, 4, 8) evitan choques pero '
                    'crecen muy rápido. En 1938, James Singer usó planos proyectivos sobre F_q '
                    '(con q potencia prima) para colocar q + 1 marcas en [1, q² + q + 1], '
                    'mientras Erdős y Turán (1941) y Lindström (1969) acotaron todo conjunto de '
                    'Sidon bajo √N + N^(1/4) + 1.\n\n'
                    'A mediados del siglo XX, la radioastronomía y Solomon Golomb vincularon '
                    'estos conjuntos—reglas de Golomb—con arreglos lineales de antenas sin líneas '
                    'base duplicadas. Pese a décadas de cómputo y al premio de $1,000 del '
                    'Problema #30, bajar el exponente 1/4 sigue abierto. Entre 2024 y 2026, '
                    'planos en Lean 4 (como teorth/pfr) y repositorios como '
                    'anthropics/formal-math mostraron cómo revisar lemas combinatorios por '
                    'máquina.',
 'history_milestones': [{'year': '1932',
                         'who_en': 'Simon Sidon & Paul Erdős',
                         'who_es': 'Simon Sidon y Paul Erdős',
                         'title_en': 'The Collision-Free Sumset Question',
                         'title_es': 'La Pregunta de las Sumas sin Choques',
                         'summary_en': 'Sidon asks Erdős how many integers fit in [1, N] when all '
                                       'unordered pairwise sums are distinct.',
                         'summary_es': 'Sidon pregunta a Erdős cuántos enteros caben en [1, N] si '
                                       'todas las sumas por pares son distintas.',
                         'roadblock_en': 'Direct difference counting only yields k ≤ √(2N).',
                         'roadblock_es': 'El conteo directo de diferencias solo da k ≤ √(2N).'},
                        {'year': '1938',
                         'who_en': 'James Singer',
                         'who_es': 'James Singer',
                         'title_en': 'Projective-Plane Difference Sets',
                         'title_es': 'Conjuntos de Diferencias en Planos Proyectivos',
                         'summary_en': 'Constructs Sidon sets over F_q for prime powers q, '
                                       'placing q + 1 marks inside [1, q² + q + 1].',
                         'summary_es': 'Construye conjuntos de Sidon sobre F_q para potencias '
                                       'primas q, logrando q + 1 marcas en [1, q² + q + 1].',
                         'roadblock_en': 'Applies directly at prime-power spans rather than '
                                         'arbitrary N.',
                         'roadblock_es': 'Se aplica a longitudes de potencia prima y no a todo N.'},
                        {'year': '1941 / 1969',
                         'who_en': 'Paul Erdős, Paul Turán & Bernt Lindström',
                         'who_es': 'Paul Erdős, Paul Turán y Bernt Lindström',
                         'title_en': 'The √N + N^(1/4) + 1 Upper Envelope',
                         'title_es': 'La Cota Superior √N + N^(1/4) + 1',
                         'summary_en': 'Erdős–Turán (1941) show √N + O(N^(1/4)); Lindström '
                                       '(1969) derives |A ∩ [1, N]| < √N + N^(1/4) + 1.',
                         'summary_es': 'Erdős–Turán (1941) muestran √N + O(N^(1/4)); Lindström '
                                       '(1969) deriva |A ∩ [1, N]| < √N + N^(1/4) + 1.',
                         'roadblock_en': 'Leaves open whether the 1/4 exponent can drop to ε > 0.',
                         'roadblock_es': 'Deja abierto si el exponente 1/4 puede bajar a ε > 0.'},
                        {'year': '1944',
                         'who_en': 'Abdul Majid Mian & Sarvadaman Chowla',
                         'who_es': 'Abdul Majid Mian y Sarvadaman Chowla',
                         'title_en': 'The Lexicographic Greedy B₂ Sequence',
                         'title_es': 'La Sucesión Voraz Lexicográfica B₂',
                         'summary_en': 'Defines the greedy sequence (1, 2, 4, 8, 13, 21, 31, '
                                       '45...) adding the smallest valid integer each step.',
                         'summary_es': 'Define la sucesión voraz (1, 2, 4, 8, 13, 21, 31, 45...) '
                                       'añadiendo el menor entero sin choques.',
                         'roadblock_en': 'Greedy choices stall at 20 marks for N = 500, below '
                                         'algebraic constructions.',
                         'roadblock_es': 'La elección voraz queda en 20 marcas para N = 500, bajo '
                                         'las construcciones algebraicas.'},
                        {'year': '2024–2026',
                         'who_en': 'Terence Tao, Thomas Bloom & Lean 4 Projects',
                         'who_es': 'Terence Tao, Thomas Bloom y Proyectos en Lean 4',
                         'title_en': 'Open Registries & Machine-Checked Blueprints',
                         'title_es': 'Catálogos Abiertos y Planos en Lean 4',
                         'summary_en': 'erdosproblems.com tracks Problem #30 while teorth/pfr and '
                                       'anthropics/formal-math formalize combinatorics in Lean 4.',
                         'summary_es': 'erdosproblems.com registra el Problema #30 mientras '
                                       'teorth/pfr y anthropics/formal-math usan Lean 4.',
                         'roadblock_en': 'Problem #30 remains open awaiting a new analytic bound.',
                         'roadblock_es': 'El Problema #30 sigue abierto a la espera de un nuevo '
                                         'argumento analítico.'}],
 'toy_model_title_en': 'Try It in Your Head in 20 Seconds: A 4-Mark Ruler vs. a Sum Collision',
 'toy_model_title_es': 'Pruébalo en tu Cabeza en 20 Segundos: Una Regla de 4 Marcas frente a un '
                       'Choque de Sumas',
 'toy_model_en': 'Test four consecutive integers: {1, 2, 3, 4}. The outer pair (1 + 4 = 5) and '
                 'the inner pair (2 + 3 = 5) collide at 5, failing B₂. Now double each step: {1, '
                 '2, 4, 8}. The 10 unordered pairwise sums—2, 3, 4, 5, 6, 8, 9, 10, 12, and '
                 '16—are all distinct. Tightening 8 to 7 ({1, 2, 4, 7}) makes 4 + 4 = 8 and 1 + '
                 '7 = 8 collide, so greedy Mian–Chowla skips 7 and picks 8. Our Python script '
                 'applies this check up to N = 500.',
 'toy_model_es': 'Prueba cuatro enteros consecutivos: {1, 2, 3, 4}. El par exterior (1 + 4 = 5) '
                 'y el interior (2 + 3 = 5) chocan en 5 y fallan B₂. Duplicando cada paso ({1, '
                 '2, 4, 8}), las 10 sumas por pares—2, 3, 4, 5, 6, 8, 9, 10, 12 y 16—son '
                 'distintas. Si bajas 8 a 7 ({1, 2, 4, 7}), chocan 4 + 4 = 8 y 1 + 7 = 8; por '
                 'eso Mian–Chowla descarta 7 y elige 8. Nuestro script en Python aplica ese '
                 'chequeo hasta N = 500.',
 'act1_dropcap_es': 'Escribe 1, 2, 4 y 7 y súmalos por pares, contando también cada número sumado consigo mismo. Dos sumas chocan: 1 + 7 y 4 + 4 dan 8. Cambia el 7 por un 8 y las diez sumas son distintas. En 1932, Simon Sidon le planteó la pregunta general a Paul Erdős: ¿cuántos números enteros puedes elegir entre 1 y N antes de que dos pares tengan que dar la misma suma? Más de 90 años después, sigue sin respuesta completa. Se sabe que la cantidad queda cerca de la raíz cuadrada de N; qué tan cerca es un problema abierto, con un premio de 1,000 dólares anunciado.',
 'act1_body_es': 'Dos resultados acotan la respuesta por arriba. Erdős y Paul Turán mostraron en 1941 que todo conjunto de este tipo, llamado de Sidon o B₂, cumple |A ∩ [1, N]| ≤ √N + O(N^(1/4)), y Bernt Lindström lo afinó en 1969 a |A ∩ [1, N]| < √N + N^(1/4) + 1. El premio de $1,000 anunciado para el Problema #30 de Erdős pregunta si el término de error es O(N^ε) para todo ε > 0, o incluso O(1); el registro erdosproblems.com de Thomas Bloom lo sigue como Problema #30. Para N = 500 los números son concretos. El techo es 28.0894, así que no puede existir un conjunto de 29. La regla voraz que corre esta página, que siempre agrega el menor número que no provoca un choque, se detiene en 20. Se conocen conjuntos mejores: una regla de Golomb de 26 marcas y longitud 492 sí cabe, y búsquedas exhaustivas por computadora muestran que 27 marcas requieren una longitud de 553, así que la respuesta real en N = 500 es 26. Entre 2024 y 2026, proyectos abiertos en Lean 4, como Polynomial Freiman–Ruzsa de Terence Tao y coautores (teorth/pfr) y los repositorios de Anthropic (anthropics/fermats-last-theorem, anthropics/formal-math), mostraron cómo revisar lemas combinatorios con un núcleo de tipos. Este folio no ejecuta Lean 4, no compila esos repositorios ni aborda el Problema #30: su chequeo es un script local en Python.',
 'act1_stakes_es': 'En interferometría lineal de radio, ubicar receptores en marcas enteras '
                   'muestrea frecuencias espaciales dadas por diferencias entre pares. Si las '
                   'diferencias por pares son distintas, forman una regla de Golomb—o conjunto de '
                   'Sidon B₂—y k receptores miden k(k−1)/2 líneas base sin pares redundantes.\n'
                   '\n'
                   'Hallar la capacidad asintótica de estos conjuntos sigue abierto desde los '
                   'años treinta. Erdős y Turán (1941) obtuvieron |A ∩ [1, N]| ≤ √N + O(N^(1/4)) '
                   'y Lindström (1969) derivó |A ∩ [1, N]| < √N + N^(1/4) + 1 para todo N. '
                   'Trabajos posteriores redujeron ligeramente la constante frente a N^(1/4) para '
                   'N grande, pero rebajar el exponente 1/4 sigue siendo un reto abierto de '
                   '$1,000 en erdosproblems.com (Problema #30). Durante 2024–2026, '
                   'anthropics/formal-math y teorth/pfr mostraron cómo revisar argumentos '
                   'combinatorios en Lean 4, aunque ninguno trata conjuntos de Sidon. El premio '
                   'AIMO cerró el 16 de septiembre de 2026 (~$1.62M otorgados) al reorientar XTX '
                   'Markets fondos hacia Lean FRO, Mathlib y SAIR.',
 'pullquote_es': 'Entre 1 y 500, la regla voraz encuentra 20 números sin sumas repetidas, y no puede existir un conjunto de 29.',
 'act1_title_es': 'Acto I — Una pregunta de 1932 sobre sumas que no se repiten',
 'act2_intuition_es': '¿Por qué un subconjunto de Sidon en {1, ..., N} no supera cerca de √N '
                      'elementos? Porque k elementos producen k(k−1)/2 diferencias positivas '
                      'a_j − a_i dentro de {1, ..., N−1} sin repetición. Promediar en ventanas '
                      'de ancho m ≈ N^(3/4) ajusta el techo a √N + N^(1/4) + 1.',
 'act2_analogy_es': 'Imagina casilleros numerados del 2 al 2N y una bolsa de '
                    'pesas con enteros distintos entre 1 y N. Cada par de pesas (o una pesa '
                    'consigo misma) deja un recibo en el casillero de su suma. La regla B₂—para '
                    'i ≤ j y k ≤ l, a_i + a_j = a_k + a_l implica (i, j) = (k, l)—permite a lo '
                    'sumo un recibo por casillero. Con k pesas hay k(k+1)/2 recibos. En N = 500, '
                    '√500 + 500^(1/4) + 1 ≈ 28.0894 muestra que 29 o más pesas en [1, 500] '
                    'fuerzan recibos repetidos.',
 'act2_plain_primer_es': 'La consola ofrece dos controles. El Horizonte N va de 100 a 900 y eleva √N + N^(1/4) + 1 de 14.1623 (en N = 100) a 36.4772 (en N = 900). La Cardinalidad |A| va de 10 a 40 en tres regímenes. Hasta el conteo voraz |A_MC(N)| (20 en N = 500, con 210 sumas distintas), el prefijo de Mian–Chowla entrega un conjunto explícito sin choques. Entre 21 y 28 (en N = 500), la regla voraz no construye ese tamaño y la cota superior por sí sola tampoco lo descarta. Otros métodos lo resuelven en N = 500: se conocen conjuntos de 26 y las búsquedas exhaustivas descartan 27. Con |A| en 29 o más en N = 500 (o pulsando [⚡ Counterfactual Axiom-Knockout] con |A| = 31), se rebasa 28.0894 y una colisión resulta forzosa.',
 'act2_deepening_es': 'Si A = {a_1 < ... < a_k} ⊂ [1, N] es un conjunto de Sidon B₂, sus k(k−1)/2 diferencias positivas a_j − a_i son enteros distintos en [1, N−1], dando k(k−1)/2 ≤ N − 1 y k ≤ √(2N). Erdős y Turán (1941) bajaron la constante principal a 1 promediando en ventanas de ancho m ≈ ⌊N^(3/4)⌋ con Cauchy–Schwarz: |A ∩ [1, N]| ≤ √N + O(N^(1/4)). Lindström (1969) afinó la suma telescópica a |A ∩ [1, N]| < √N + N^(1/4) + 1 para todo N ≥ 1. En N = 500, 22.3607 + 4.7287 + 1 = 28.0894 limita todo conjunto de Sidon a 28 elementos (el máximo real en N = 500 es 26, según las búsquedas de reglas de Golomb). La sucesión voraz de Mian–Chowla da los 20 elementos {1, 2, 4, 8, 13, 21, 31, 45, 66, 81, 97, 123, 148, 182, 204, 252, 290, 361, 401, 475} en N = 500 y 25 elementos (hasta 822) en N = 900, mientras Singer (1938) colocó q + 1 marcas en [1, q² + q + 1] para potencias primas q.',
 'act4_human_ai_es': 'El estudio de conjuntos de Sidon combina búsqueda finita con cotas '
                     'analíticas. En Lean 4 (leanprover-community/mathlib4), la propiedad B₂ '
                     'finita puede escribirse como predicado decidible sobre pares ordenados, '
                     'separando búsqueda y núcleo. Planos colaborativos como teorth/pfr de '
                     'Terence Tao y coautores dividen teoremas aditivos en grafos de lemas, '
                     'mientras anthropics/formal-math explora tácticas automatizadas frente a '
                     'Lean 4. Ninguno formaliza el Problema #30 de Erdős, y este folio solo '
                     'ejecuta Python fuera de línea; bajar N^(1/4) a O(N^ε) requiere una idea '
                     'matemática nueva.',
 'act4_deepening_es': 'Para mantener este ejemplo revisable fuera de línea, el Folio B.01 '
                      'incluye un script en Python estándar '
                      '(bounties/bounty_m1_erdos_sidon_lean4.py) y una guía '
                      '(skills/bounties/b01/SKILL.md). Los modelos de lenguaje suelen sugerir '
                      'listas con diferencias repetidas o marcas fuera de [1, N]. El script '
                      'construye Mian–Chowla hasta N, valida enteros distintos en [1, N], '
                      'calcula las |A|(|A|+1)/2 sumas por pares y compara |A| con √N + N^(1/4) + '
                      '1. Con --planted-defect ejecuta tres controles negativos en N = 500: 20 '
                      'elementos con colisión 1 + 7 = 4 + 4 = 8, 31 elementos que rebasan '
                      '28.0894 y 22 elementos sin choques que llegan a 593 > 500, saliendo con '
                      'código distinto de cero al detectar los tres fallos.',
 'sidenote_1_es': {'kicker': 'NOTA AL MARGEN B.01-A · TRES REGÍMENES EN CONSOLA',
                   'body': 'En N = 500, |A| ≤ 20 se construye como prefijo de Mian–Chowla; para 21 ≤ |A| ≤ 28 esta página no construye ningún conjunto y la cota 28.0894 no descarta ninguno; y |A| ≥ 29 rebasa la cota superior y fuerza colisión. Fuera del modelo de esta página la respuesta se conoce: una regla de Golomb de 26 marcas y longitud 492 sí cabe, y búsquedas exhaustivas por computadora muestran que 27 marcas requieren una longitud de 553 (OEIS A003022), así que el máximo real es 26.'},
 'sidenote_2_es': {'kicker': 'NOTA AL MARGEN B.01-B · CONJUNTOS DE SINGER VS. MIAN–CHOWLA',
                   'body': 'Mian–Chowla alcanza |A_MC(500)| = 20 sin búsqueda anticipada, '
                           'mientras Singer para potencias primas q coloca q + 1 marcas en [1, '
                           'q² + q + 1] (con q = 19 caben 20 marcas en [1, 381]).'},
 'walkthrough_es': ['Configura Horizonte N = 500 y Cardinalidad |A| = 20: revisa que el prefijo '
                    'de Mian–Chowla logra 210 sumas por pares únicas bajo 28.0894.',
                    'Mueve |A| entre 21 y 28 en N = 500 para ver la franja sobre el piso voraz que esta cota no descarta (se conocen conjuntos de hasta 26; 27 y 28 quedan descartados por búsqueda exhaustiva), y sube |A| a 29 o más (o pulsa [⚡ Counterfactual Axiom-Knockout] en |A| = 31) para rebasar 28.0894 y forzar colisión.',
                    'Desliza N hasta 900: observa cómo √N + N^(1/4) + 1 sube de 14.1623 (en N = '
                    '100) a 36.4772 mientras Mian–Chowla alcanza 25 elementos sin colisiones.'],
 'steps_es': ['Etapa 1: Generación Voraz Lexicográfica de Mian–Chowla — Añade el menor entero '
              'c ∈ [1, N] cuyas sumas {c + a : a ∈ A} ∪ {2c} eviten las sumas previas.',
              'Etapa 2: Empaquetamiento Cuadrático de Sumas — Revisa que k = |A| enteros '
              'distintos en [1, N] generen k(k+1)/2 sumas distintas en [2, 2N].',
              'Etapa 3: Cota Superior de Erdős–Turán–Lindström — Aplica Cauchy–Schwarz en '
              'ventanas de ancho m ≈ ⌊N^(3/4)⌋ para acotar |A ∩ [1, N]| < √N + N^(1/4) + 1.',
              'Etapa 4: Revisión Finita B₂ — Evalúa los pares no ordenados en Python O(|A|²) '
              '(chequeo expresable sobre Finset en Lean 4, aunque aquí no se ejecuta Lean 4).'],
 'rules_es': ['Invariante de Unicidad de Sumas por Pares: Para todo subconjunto de Sidon B₂ A ⊂ [1, N], el conjunto suma '
              'A + A sobre pares no ordenados tiene tamaño |A|(|A| + 1) / 2; una suma repetida '
              'rompe B₂.',
              'Cota Superior de Erdős–Turán–Lindström: Todo conjunto de Sidon en [1, N] cumple '
              '|A| < √N + N^(1/4) + 1 (en N = 500, |A_MC| = 20 < 28.0894; en N = 900, |A_MC| = 25 '
              '< 36.4772).',
              'Umbral de Colisión Forzada: Elegir |A| ≥ √N + N^(1/4) + 1 en [1, N] fuerza al '
              'menos una suma repetida a_i + a_j = a_k + a_l entre pares distintos.'],
 't0_t1_certified_es': ['Generador determinista B₂ de Mian–Chowla, validación de intervalo y '
                        'verificador O(|A|²) en bounties/bounty_m1_erdos_sidon_lean4.py (con '
                        'controles negativos --planted-defect).',
                        'Evaluación numérica de la cota de Erdős–Turán–Lindström √N + N^(1/4) + 1 '
                        'en N ∈ [100, 900] con la biblioteca estándar de Python.',
                        'Enlaces de contexto a repositorios públicos en Lean 4 '
                        '(anthropics/formal-math, anthropics/fermats-last-theorem y teorth/pfr; '
                        'no compilados aquí).'],
 't2_t3_open_horizon_es': ['Problema de Erdős #30 (premio abierto de $1,000 en '
                           'erdosproblems.com/30): Determinar si |A ∩ [1, N]| = √N + O(N^ε) para '
                           'todo ε > 0, rebajando el exponente 1/4 de Erdős y Turán (1941).',
                           'Contexto histórico (AIMO cerró 2026-09-16): XTX Markets concluyó el '
                           'premio AIMO en septiembre de 2026 y reorientó apoyo hacia Lean FRO, '
                           'Mathlib y SAIR.']}
