#!/usr/bin/env python3
"""Folio M.12 (MATH): Reading a Machine-Checked Proof — Walkthrough of Fermat's Last Theorem in Lean 4 & Six Moves to Inspect Any Proof."""
from __future__ import annotations

SLUG = 'm12'

PILLAR = 'math'

_SCITE = {
    'doi': '10.2307/2118559',
    'fetched_on': '2026-11-30',
    'citing_publications': 2279,
    'supporting': 8,
    'mentioning': 1306,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry for Wiles 1995 (DOI 10.2307/2118559), checked '
        '2026-11-30 [observed: Scite ML citation classification, accessed 2026-11-30]: '
        '2,279 citing publications (8 supporting, 1,306 mentioning, 0 contrasting) '
        'and no retraction notice. These counts describe that one paper, not this folio.'
    ),
}

FOLIO = {'folio_id': 'M.12',
 'slug': 'm12',
 'pillar': 'math',
 'category_code': 'M',
 'parent_folios': ['M.01', 'M.02', 'M.06'],
 'lineage_mode': 'SYNTHESIS · Hub of the Linked Proof-Reading Series (M.01, M.02, M.06 → M.12)',
 'title': 'Reading a Machine-Checked Proof',
 'subtitle': 'How a reader can inspect a proof too long for any person to read: a walkthrough of what the 2026 Fermat formalization actually did, six concrete moves to test any Lean 4 claim, and the people who built the foundation.',
 'date_published': '2026-11-07',
 'date_redated': '2026-12-01',
 'current_edition': 'REV 1.2',
 'status_badge': 'LEAN 4 FORMAL VERIFICATION · REV 1.2',
 'primary_kernel': 'tools/folios/math/m12.py',
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'governing_law': 'Γ ⊢ t : P (kernel) · axioms(P) ⊆ {propext, Classical.choice, Quot.sound} · comparator(P_proved, P_sealed)',
 'governing_law_latex': r"\Gamma \vdash t : P, \\ \mathrm{axioms}(P) \subseteq \{\text{propext}, \text{Classical.choice}, \text{Quot.sound}\}, \\ \text{comparator}(P_{\text{proved}}, P_{\text{sealed}})",
 'colophon': {'identifier': 'M.12 · Reading a Machine-Checked Proof & Lean 4 Audit',
              'kernels': 'Lean 4 Type Kernel · #print axioms · comparator / nanoda · anthropics/fermats-last-theorem',
              'benchmarks': 'Challenge.lean 868 bytes · 60,475 modules · 29,511 theorems · 1,052,234 declarations '
                            '(repository README; not rebuilt by this site)',
              'bridge': 'Hub of M.01/M.02/M.06 · Sealed order slip & ingredient label (analogy) ↔ formal kernel inspection'},
 'sliders': [{'label': 'Proof-Check Layers Inspected (Reading Moves 1–6)',
              'min': 1,
              'max': 6,
              'step': 1,
              'value': 6,
              'unit': 'moves = '},
             {'label': 'Independent Kernels Checking the Artifact',
              'min': 1,
              'max': 4,
              'step': 1,
              'value': 2,
              'unit': 'kernels = '}],
 'steps': ['Stage 1 (Walkthrough of What the Fermat Proof Did): Starting from a hypothetical '
           'integer solution a^n + b^n = c^n (n ≥ 3), Gerhard Frey (1986) attached a special '
           'elliptic curve whose symmetries Jean-Pierre Serre (1987) and Kenneth Ribet (1990) '
           'linked conditionally to modular forms at level 2, where none exist. Andrew Wiles and '
           'Richard Taylor (1995, DOI 10.2307/2118559 & 10.2307/2118560) supplied modularity for '
           'semistable curves over the rationals, and Henri Darmon, Fred Diamond, and Richard '
           'Taylor wrote the exposition that the Lean 4 project largely follows on top of '
           'Mathlib, Imperial College London FLT, and flt-regular.',
           'Stage 2 (Dependency Knockouts & Axiom Ingredient Labels): Removing an upstream lemma '
           'stepA in a toy Lean chain triggers a compile error on stepB while leaving downstream '
           'stepC without an error on its own line—yet Lean quietly attaches the red gap axiom '
           'sorryAx to stepC. Reading #print axioms reveals whether a theorem rests solely on '
           'Lean’s standard axioms (propext, Classical.choice, Quot.sound), an author-declared '
           'assumption, native compiled code, or a silent sorryAx gap.',
           'Stage 3 (Statement Semantics & Natural-Number Traps): A zero-axiom label says nothing '
           'about whether the formal statement says what a human intended. On Lean’s natural '
           'numbers (0, 1, 2, …), subtraction stops at zero, so x − 5 = 0 holds for every x from '
           '0 through 5—letting Lean accept an existential witness x = 3 for a theorem that looks '
           'like x = 5 on paper unless a human reads the statement file.',
           'Stage 4 (Sealed Statement Comparison & Independent Kernels): To prevent a sprawling '
           '60,475-module proof tree from hiding a tweaked theorem or a checker bug, comparator '
           '(now lake comparator) matches the proved theorem binder for binder against an '
           '868-byte sealed Challenge.lean file, while independent kernels such as nanoda, '
           'lean4lean, con-leche, and con-ron replay every declaration through separate checker code.'],
 'readouts': [{'label': 'Challenge.lean Inspection Target',
               'value': '868 bytes (pinned commit 6e837e753555)'},
              {'label': 'Fermat Lean Tree (README)',
               'value': '60,475 modules · 29,511 theorems (not rebuilt here)'},
              {'label': 'Second Kernel nanoda (README)',
               'value': '1,052,234 declarations replayed'},
              {'label': 'Standard Lean Axioms',
               'value': 'propext, Classical.choice, Quot.sound'}],
 'spec_plate': {'division': 'FORMAL MATHEMATICS / LEAN 4 KERNEL AUDIT & PROOF READING',
                'title': 'Six Reading Moves Around a Machine-Checked Proof (Fermat Walkthrough)',
                'body': 'An interactive walkthrough of what the 2026 Lean 4 Fermat formalization '
                        'actually did (60,475 modules built atop Mathlib, Imperial FLT, and '
                        'flt-regular) paired with six concrete checks run live on toy Lean 4.36.0 '
                        'files and quoted from primary repository artifacts.',
                'meta': 'Toy Lean runs executed in Lean 4.36.0; external repository claims quoted '
                        'from pinned commits and primary blog posts, not rebuilt here'},
 'sidenote_1': {'kicker': 'SIDENOTE M.12-A · CROSS-FIELD ANALOGY · THE SEALED ORDER SLIP & INGREDIENT LABEL',
                'body': 'Reading a million-line formal proof is like inspecting an industrial '
                        'kitchen without tasting a million spoonfuls: you read the short sealed '
                        'order slip (Challenge.lean), check the ingredient label (#print axioms) '
                        'for forbidden shortcuts, and send the batch to a second independent lab '
                        '(nanoda). Where the analogy stops: a lab checks the batch against the '
                        'slip, yet only a human reader knows whether the slip asked for the right dish.'},
 'sidenote_2': {'kicker': 'SIDENOTE M.12-B · WHAT THE ANTHROPICS/FORMAL-MATH README LISTS',
                'body': 'The README of https://github.com/anthropics/formal-math, read on '
                        '2026-11-28, lists four projects: zeta23, 3sum-apsp, eth and vp-vnp. For '
                        'eth it states a deterministic algorithm that counts satisfying assignments '
                        'of every k-CNF (m ≥ 2 clauses, n ≥ 4 variables) in 2^O(min{k²n log log '
                        'n/√log n, km/√log m}) steps, which it says refutes the Exponential Time '
                        'Hypothesis; for vp-vnp it states "VP ≠ VNP". The README credits eth and '
                        'vp-vnp to "Claude". These are extraordinary claims; this site reports '
                        'them as the repository statements and has not checked them.'},
 'skill': {'filename': 'reading-machine-checked-proof-SKILL.md',
           'name': 'reading-machine-checked-proof',
           'description': 'AI-agnostic formal verification skill for inspecting Lean 4 proofs '
                          'using the six reading moves: lemma knockouts, #print axioms labels, '
                          'truncating-Nat statement checks, Challenge.lean reading, second kernels, '
                          'and comparator sealing.',
           'rules': ['Always distinguish what a machine checker accepts (the formal statement '
                     'typed into Challenge.lean under Lean’s axioms) from human mathematical '
                     'understanding or journal peer review.',
                     'Treat propext, Classical.choice, and Quot.sound as Lean’s three standard '
                     'axioms, flag sorryAx and <decl>._native.<tactic>.ax_* in red, and label '
                     'any other author-declared axiom in amber.',
                     'Quote repository metrics (60,475 modules, 29,511 theorems, 1,052,234 '
                     'declarations) strictly from the pinned commit and state plainly whether '
                     'the site rebuilt the repository or only inspected its files.']},
 'revisions': [{'edition': 'REV 1.2',
                'date': '2026-12-01',
                'summary': 'REV 1.2 (Redated 2026-12-01): Unified Folio M.12 completely around '
                           'Reading a Machine-Checked Proof—placing the human story and walkthrough '
                           'of what the Fermat solution actually did before the interactive 6-Move '
                           'guided tour, removing the split second-topic ML-KEM acts (moved cleanly '
                           'to dedicated Folio M.19), and adding a bespoke text-free editorial plate.',
                'opus': 'Coherence & walkthrough pass: verified zero ML-KEM spillover, preserved '
                        'exact SHA-256 checksum on src/data/m12_reading_proof.json, and updated '
                        'crosswords, audio, and MathML cache.'},
               {'edition': 'REV 1.1',
                'date': '2026-11-14',
                'summary': 'REV 1.1 (Redated 2026-11-14): Grounding revision. The files '
                           'EightSquare.lean, ThreeSUM_APSP.lean and ETHIsFalse.lean cited in '
                           'earlier editions do not appear in the anthropics/formal-math file tree '
                           'read on 2026-11-14; withdrawn claims removed and repository statements '
                           'attributed directly to READMEs and file trees.',
                'opus': 'Review: all DOIs checked in Crossref and the Scite index; the '
                        'formal-math file tree and READMEs read on 2026-11-14.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-07',
                'summary': 'REV 1.0 (Published 2026-11-07): Initial Volume VI Mathematics Folio.',
                'opus': 'Initial publication.'}],
 'volume': 6,
 'volume_code': 'VOL. 06',
 'reading_time': '28 MIN READ',
 'word_count': '7,400 WORDS',
 'scite': _SCITE}

LONGFORM_DATA = {'reading_time': '28 MIN READ',
 'word_count': '7,400 WORDS',
 'parent_folios': ['M.01', 'M.02', 'M.06'],
 'lineage_mode': 'SYNTHESIS · Hub of the Linked Proof-Reading Series (M.01, M.02, M.06 → M.12)',
 'scite': _SCITE,
 'act1_title': 'Act I — The Human Story: A Margin Too Small, and a Proof Too Long to Read',
 'act1_dropcap': 'In 1670, five years after Pierre de Fermat died, his son published an edition of '
                 'Diophantus carrying a short Latin note beside the eighth problem. The note '
                 'claimed that no cube splits into two cubes, nor any higher power into two like '
                 'powers, and remarked that the narrow margin would not hold the proof. More than '
                 'three centuries passed before Andrew Wiles, working alongside Richard Taylor on '
                 'the crucial patching step, published a complete human proof in 1995. By late '
                 '2026, a new puzzle arrived for ordinary readers. Automated coding agents built a '
                 'machine-checked version of that argument spanning sixty thousand modules and '
                 'over a million declarations. Nobody reads a million lines of formal code from '
                 'end to end. This guide walks through what the Fermat solution actually did and '
                 'shows six compact checks around a proof.',
 'act1_plain_bridge': 'When a mathematical proof grows past twenty-nine thousand theorems, reading '
                      'every line by hand stops being realistic. How can you trust a proof too long '
                      'to read without taking anyone on faith? You do not read the whole maze at '
                      'once. Instead, you inspect six small windows around the outside of the '
                      'proof. First, you test what happens when a helper step vanishes, and you '
                      'read the ingredient label listing every rule the theorem leans on. Second, '
                      'you check whether the formal sentence matches what a human meant to say. '
                      'That matters because a computer follows literal rules even when subtraction '
                      'traps a number at zero. Third, you read the brief sealed statement file. '
                      'Finally, you run the whole artifact through a second checking program '
                      'written by someone else.',
 'act1_body': 'Before inspecting the machinery, it helps to trace what the Fermat solution actually '
              'did—both on paper in the 1990s and inside Lean 4 in 2026. Suppose someone hands you '
              'positive integers satisfying a^n + b^n = c^n with exponent n ≥ 3. After classical '
              'descent settles exponents 4 and 3 (and flt-regular handles regular primes 7, 11, '
              'and 13), Gerhard Frey (1986) turned any remaining counterexample into a smooth '
              'elliptic curve y² = x(x − a^p)(x + b^p). Jean-Pierre Serre (1987) formulated '
              'conjectures on mod-p Galois representations linking such curves to modular forms, '
              'and Kenneth Ribet (1990) proved conditionally that if Frey’s curve were modular, '
              'its symmetries would drop down to modular forms of weight 2 and level 2—a space '
              'whose dimension is zero, so no such form can exist. Andrew Wiles and Richard '
              'Taylor (1995, DOI 10.2307/2118559 & 10.2307/2118560) supplied the missing link by '
              'proving modularity for semistable elliptic curves over the rationals, and Henri '
              'Darmon, Fred Diamond, and Richard Taylor wrote the long exposition that the Lean 4 '
              'project largely follows. In September 2026, anthropics/fermats-last-theorem built '
              'that whole mathematical chain atop Mathlib (772 contributors), Kevin Buzzard’s '
              'Imperial College London FLT project, and flt-regular—yielding 60,475 modules, '
              '29,511 theorems, and 1,052,234 declarations checked by nanoda (per its README; '
              'this site did not rebuild the 5 h 32 min, 153 GB tree, and the repository marks '
              'Wiles, Taylor, and Darmon–Diamond–Taylor as not-contacted).',
 'act1_stakes': 'Why do those details around the proof matter so much? Because between August and '
                'November 2026, machine-checked results arrived across number theory and '
                'complexity theory in rapid succession—from zeta zeros (arXiv:2608.13637) and '
                'sub-cubic 3SUM–APSP reductions (arXiv:2610.06783) to claims in anthropics/'
                'formal-math about ETH and VP ≠ VNP and a Lean verification of the Riemann '
                'Hypothesis announced on 2026-11-21. At the very same time, Lean 4.33.1 patched '
                'soundness bugs that even a second kernel (nanoda) had shared, and Lean 4.35.0 '
                'shipped multiple verified kernels under lake check --paranoid. Knowing how to '
                'read the outer boundary of a formal proof protects you from both blind skepticism '
                'and uncritical hype: a machine check verifies the typed formal statement inside '
                'Lean’s logic, yet it cannot verify that the typed goal matches human intention '
                'or that mathematicians understand the underlying argument.',
 'pullquote': '"A reader does not audit sixty thousand modules by scrolling. You check the '
              '868-byte statement, read the axiom ingredient label, watch how missing lemmas '
              'leave gaps, and compare independent checkers."',
 'chronology': [('1670',
                 'Diophantus’s Arithmetica printed in Toulouse with Pierre de Fermat’s margin '
                 'note claiming no higher power splits into two like powers.'),
                ('1986–1995',
                 'Frey, Serre, and Ribet reduce Fermat’s equation conditionally to modularity; '
                 'Andrew Wiles and Richard Taylor prove semistable modularity (DOI '
                 '10.2307/2118559 & 10.2307/2118560), followed by Darmon–Diamond–Taylor’s '
                 'exposition.'),
                ('2013–2024',
                 'Leonardo de Moura creates Lean; the Mathlib community builds a shared formal '
                 'library; Imperial College London launches the FLT project and flt-regular '
                 'formalizes Kummer’s regular-prime case (arXiv:2410.01466).'),
                ('2026',
                 'Between August and November 2026, machine-checked formalizations of Fermat’s '
                 'Last Theorem and other problems appear alongside Lean 4.33.1 kernel fixes and '
                 'Lean 4.35.0 multi-kernel checking (lake check --paranoid).')],
 'act2_title': 'Act II — Everyday Intuition & What the Solution Did Step by Step',
 'act2_intuition': 'Notice what separates a real audit from blind trust: the formalization is huge '
                   'on the inside, yet every boundary surface a reader inspects is tiny. When '
                   'Lean’s kernel type-checks a proof term t against a proposition P in context Γ '
                   '(written Γ ⊢ t : P), it walks every rule of dependent type theory without '
                   'skipping steps. That gives you mechanical consistency—provided three outer '
                   'conditions hold: the theorem uses only Lean’s standard axioms (propext, '
                   'Classical.choice, Quot.sound) with zero sorryAx gaps, the statement P in '
                   'Challenge.lean matches what a mathematician actually means on paper, and an '
                   'independent checker replays the compiled declarations against the sealed '
                   'statement.',
 'act2_deepening': 'Following the Fermat solution from start to finish makes every reading move '
                   'concrete. On paper, Wiles and Taylor did not test trillions of integers one '
                   'by one; they transformed a Diophantine equation into a contradiction between '
                   'Galois representations and modular forms through four linked bridges (Frey’s '
                   'curve, Ribet’s level lowering, R = T Hecke-algebra patching, and empty cusp '
                   'space at level 2). In Lean 4, each mathematical bridge decomposes into '
                   'thousands of small lemmas imported from Mathlib and local modules—just like '
                   'our three-theorem toy chain stepA → stepB → stepC below. In the interactive '
                   'guided tour in Act III, you will test those exact mechanisms on real Lean '
                   '4.36.0 runs before examining the 2026 timeline, the logarithmic scale ruler, '
                   'the six-question trust card, and the full human-and-tool constellation behind '
                   'the Fermat formalization.',
 'act2_analogy': 'Picture inspecting a sealed shipment from a vast automated bakery without opening '
                 'sixty thousand mixing vats. First, you read the short 868-byte order slip to '
                 'make sure the customer actually asked for sourdough rather than cardboard. '
                 'Second, you scan the ingredient label for banned shortcuts—especially hidden '
                 'fillers that show up whenever an upstream supplier fails silently. Third, you '
                 'send a sample to a second, independent testing lab to make sure the bakery’s '
                 'own scale was not miscalibrated. Where the analogy stops: a testing lab checks '
                 'whether the loaf matches the order slip, yet no machine can judge whether the '
                 'order slip expresses a human mathematician’s intended theorem.',
 'act2_plain_primer': 'In our guided controls, two adjustments organize how deeply you audit a '
                      'formal artifact. The first slider, Proof-Check Layers Inspected, counts '
                      'through the six concrete reading moves taught in Act III—moving from lemma '
                      'knockouts and axiom labels to statement semantics, reading Challenge.lean, '
                      'running a second kernel, and sealing the statement with comparator. The '
                      'second slider, Independent Kernels Checking the Artifact, steps from a '
                      'single-kernel compile (Lean alone) up through multi-kernel verification '
                      '(Lean plus nanoda, lean4lean, con-leche, and con-ron). Together they show '
                      'why reading six small boundaries beats trying to read a million lines of code.',
 'distill_diagram': {'analogy_title': 'The Sealed Order Slip & Ingredient Label',
                     'analogy_sub': 'Auditing a 60,475-module proof through tiny boundary windows',
                     'force_a_title': 'Machine Proof Scale',
                     'force_a_sub': '60,475 modules and 1,052,234 declarations beyond human line-reading',
                     'force_b_title': 'Six Human Reading Moves',
                     'force_b_sub': '868-byte Challenge.lean, #print axioms, Nat checks, 2nd kernel',
                     'threshold_title': 'Trustworthy Boundary vs. Hidden Trap',
                     'threshold_pass': 'Sealed statement + standard axioms + independent kernel replay',
                     'threshold_fail': 'Silent axiom gap or misstated Nat goal (x − 5 = 0)'},
 'walkthrough': ['Move 1 & 2 (Knock Out a Lemma & Read #print axioms): Click Remove stepA in '
                 'Figure 3 below to see stepB break with a compile error while stepC compiles '
                 'cleanly yet quietly picks up the red sorryAx gap axiom.',
                 'Move 3 & 4 (Catch a Misstated Goal & Read Challenge.lean): Click Show what Lean '
                 'read in Figure 4 to watch natural-number truncation turn x − 5 = 0 true for '
                 '0..5, then inspect the full 868-byte Challenge.lean file in Figure 5.',
                 'Move 5 & 6 (Second Kernel, Sealed Statement, Scale & Trust Card): Inspect '
                 'leanchecker side-by-side lanes in Figure 7, compare sizes from 868 bytes to '
                 '15.5 million lines on the logarithmic ruler in Figure 8, and audit six 2026 '
                 'results across the Trust Card in Figure 9.'],
 'act4_title': 'Act IV — What Comes Next: Machine Checks Beside Human Understanding',
 'act4_human_ai': 'Machine-checked proof assistants and human mathematical exposition serve '
                  'different purposes. Repositories such as https://github.com/anthropics/'
                  'fermats-last-theorem and https://github.com/anthropics/formal-math (whose '
                  'README lists zeta23, 3sum-apsp, eth, and vp-vnp, and states "VP ≠ VNP"; '
                  'The README credits eth and vp-vnp to "Claude") sit alongside human-led open '
                  'collaborations such as https://github.com/teorth/pfr (the Polynomial '
                  'Freiman–Ruzsa formalization), https://github.com/teorth/equational_theories '
                  '(22,028,942 equational implications validated in Lean), and '
                  'https://github.com/leanprover-community/mathlib4. This folio series links '
                  'the mathematical stories in M.01 (Wiles, DOI 10.2307/2118559), M.02 (zeta '
                  'zeros), and M.06 (Williams, DOI 10.1137/15M1024524) directly back to this '
                  'reading guide. Readers looking for post-quantum lattice cryptography '
                  'will find it in dedicated Folio M.19 (../m19/).',
 'act4_deepening': 'An open challenge for the coming decade is bridging mechanical soundness and '
                   'human clarity. Independent kernels such as con-leche and its Rust '
                   'translation con-ron push checker confidence closer to the hardware, while '
                   'human-readable blueprints—like those built for the Imperial College London '
                   'FLT project—help mathematicians verify not only that a computer accepted '
                   'every step, but why the underlying ideas are true and what new mathematics '
                   'they illuminate.',
 'cf_bridge': 'Hub of the Reading a Machine-Checked Proof series (M.01 + M.02 + M.06 → M.12): '
              'closes Volume VI with a hands-on guide to inspecting Lean 4 formalizations.',
 'sources': ['Wiles, A. (1995). Modular Elliptic Curves and Fermat’s Last Theorem. Annals of '
             'Mathematics, 141(3), 443–551. DOI: 10.2307/2118559.',
             'Taylor, R., & Wiles, A. (1995). Ring-Theoretic Properties of Certain Hecke '
             'Algebras. Annals of Mathematics, 141(3), 553–572. DOI: 10.2307/2118560.',
             'anthropics/fermats-last-theorem (pinned commit 6e837e753555, read 2026-11-29): '
             'README, NOTICE, formalization.yaml, PROOF-PATH.md, Challenge.lean. GitHub: '
             'https://github.com/anthropics/fermats-last-theorem. Not built by this site.',
             'anthropics/formal-math README (read 2026-11-28 & 2026-11-29): lists zeta23, '
             '3sum-apsp, eth, and vp-vnp ("VP ≠ VNP"); credits eth and vp-vnp to "Claude". '
             'GitHub: https://github.com/anthropics/formal-math. Not built by this site.',
             'Lean FRO & Mathlib Initiative (2026-11-21). Lean verification of the Riemann '
             'Hypothesis (joint statement): https://leanprover-community.github.io/blog/posts/'
             'riemann-hypothesis/.',
             'de Moura, L. (2026-10-15). Lean Now Ships with Verified Kernels: '
             'https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels.',
             'Williams, R. R. (2018). Faster All-Pairs Shortest Paths via Circuit Complexity. SIAM '
             'Journal on Computing, 47(5), 1965–1985. DOI: 10.1137/15M1024524.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.',
             'Companion Folios in this series: M.01 (../m01/), M.02 (../m02/), M.06 (../m06/), '
             'and dedicated Post-Quantum ML-KEM Lattice Folio M.19 (../m19/).'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Toy Lean 4 '
        'dependency chain stepA to stepC beside the 868-byte Challenge.lean and independent '
        'kernel inspection funnel (illustration, not data)">\n'
        '            <line x1="35" y1="188" x2="645" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">Toy Dependency Chain &amp; Axiom Label</text>\n'
        '            <g transform="translate(56, 44)">\n'
        '              <rect x="0" y="0" width="235" height="32" rx="6" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '              <text x="12" y="20" font-size="9.5" font-weight="600" '
        'fill="var(--tp-prussian)">stepA (n + 0 = n) · no axioms</text>\n'
        '              <line x1="118" y1="32" x2="118" y2="50" stroke="var(--tp-prussian)" '
        'stroke-width="2"/>\n'
        '              <rect x="0" y="50" width="235" height="32" rx="6" fill="var(--tp-stone)" '
        'stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '              <text x="12" y="70" font-size="9.5" font-weight="600" '
        'fill="var(--tp-verdigris)">stepB (0 + n = n) · uses stepA</text>\n'
        '              <line x1="118" y1="82" x2="118" y2="100" stroke="var(--tp-verdigris)" '
        'stroke-width="2"/>\n'
        '              <rect x="0" y="100" width="235" height="32" rx="6" fill="var(--tp-stone)" '
        'stroke="var(--tp-minium)" stroke-width="1.6"/>\n'
        '              <text x="12" y="120" font-size="9.5" font-weight="600" '
        'fill="var(--tp-minium)">stepC · sorryAx arrives if stepA fails</text>\n'
        '            </g>\n'
        '            <line x1="335" y1="24" x2="335" y2="192" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="354" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">868-Byte Inspection Funnel (Moves 4–6)</text>\n'
        '            <g transform="translate(362, 46)">\n'
        '              <rect x="0" y="0" width="265" height="36" rx="6" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '              <text x="12" y="22" font-size="9.5" font-weight="600" '
        'fill="var(--tp-prussian)">1. Challenge.lean (868 bytes · human reads)</text>\n'
        '              <rect x="22" y="48" width="221" height="36" rx="6" fill="var(--tp-stone)" '
        'stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '              <text x="34" y="70" font-size="9.5" font-weight="600" '
        'fill="var(--tp-verdigris)">2. comparator (matches proved == sealed)</text>\n'
        '              <rect x="44" y="96" width="177" height="36" rx="6" fill="var(--tp-stone)" '
        'stroke="var(--tp-sienna)" stroke-width="1.6"/>\n'
        '              <text x="56" y="118" font-size="9.5" font-weight="600" '
        'fill="var(--tp-sienna)">3. Second kernel (nanoda / lake check)</text>\n'
        '            </g>\n'
        '            <text x="44" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">Volume VI Hub · Teaching Diagram (Illustration, Not '
        'Data), Not a Rebuild</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Open cream-paper folio beside a clear magnifying glass block over a blank index card and three brass and teal blocks.',
 'caption': 'Conceptual Vision Plate M.12-V (Imagining What It Would Look Like) · AI-generated '
            'editorial still life of an open thick book beside a magnifying glass block over one '
            'blank index card and three stepped blocks: an artistic picture of inspecting a small '
            'statement beside a long formal proof. It is not a Lean screenshot or a proof build.'}

DISPATCH = {'kicker': 'FORMAL MATHEMATICS & MULTI-KERNEL VERIFICATION DISPATCH · 2026',
 'headline': 'From One 868-Byte Statement to Four Independent Lean Kernels',
 'body': 'Between August and November 2026, Lean 4 formalizations across Fermat’s Last Theorem, '
         'zeta zeros (arXiv:2608.13637), 3SUM–APSP (arXiv:2610.06783), and the Riemann '
         'Hypothesis motivated Lean 4.35.0’s multi-kernel checker (lake check --paranoid) '
         'combining nanoda, lean4lean, con-leche, and con-ron alongside sealed Challenge.lean '
         'comparisons.'}

META_3D = ('Machine-Checked Proof Inspection Funnel (illustration, not data)',
 'X: Reading Moves Inspected (1–6) · Z: Independent Kernels (1–4) · Y: Illustrative Surface (Not Data)')

ES_TRANSLATION = {'title_es': 'Cómo leer una demostración verificada por máquina',
 'subtitle_es': 'Cómo puede una persona revisar una demostración demasiado larga para leerla: un '
                'recorrido por lo que realmente hizo la formalización de Fermat en 2026, seis pasos '
                'concretos para probar cualquier afirmación en Lean 4 y quienes construyeron la base.',
 'why_es': 'Una demostración de millones de líneas la puede verificar una máquina, pero ninguna '
           'persona la lee completa. La confianza descansa entonces en unas cuantas cosas que quien '
           'lee puede revisar: el enunciado, los axiomas que usa, un segundo verificador y una '
           'comprobación de que el enunciado demostrado es el que se quería.',
 'plain_es': 'Cuando una demostración matemática supera veintinueve mil teoremas, leer cada línea '
             'a mano deja de ser realista. ¿Cómo confiar en una demostración demasiado larga sin '
             'aceptarla por fe? No se lee todo el laberinto de golpe. En cambio, revisas seis '
             'ventanas pequeñas alrededor del borde de la demostración. Primero pruebas qué ocurre '
             'cuando desaparece un paso auxiliar y lees la etiqueta de ingredientes que enumera '
             'las reglas en las que descansa el teorema. Segundo, compruebas si la frase formal '
             'dice lo que una persona quiso decir, porque la computadora sigue reglas literales '
             'incluso cuando una resta se detiene en cero. Tercero, lees el breve archivo sellado '
             'del enunciado y pasas todo el artefacto por un segundo verificador escrito por '
             'alguien distinto. Cada ventana cabe en la lectura atenta de una persona.',
 'deep_es': 'Este folio recorre primero lo que hizo el argumento de Fermat en matemáticas (de la '
            'curva de Frey y la reducción de nivel de Ribet a la modularidad de Wiles y Taylor) y '
            'su traducción a 60,475 módulos de Lean 4 sobre Mathlib, el proyecto FLT de Imperial '
            'College London y flt-regular (según su README; este sitio no compiló el árbol). Luego '
            'abre un recorrido guiado con datos reales de Lean 4.36.0 sobre eliminación de lemas, '
            'etiquetas de axiomas (#print axioms), trampas de números naturales, Challenge.lean '
            '(868 bytes), leanchecker, la regla logarítmica, la tarjeta de confianza (incluido '
            'anthropics/formal-math con eth y vp-vnp) y las personas detrás de la demostración.',
 'bridge_es': 'Centro de la serie Cómo leer una demostración verificada por máquina (M.01 + M.02 + '
              'M.06 → M.12): cierra el Volumen VI con una guía práctica para revisar Lean 4.'}
