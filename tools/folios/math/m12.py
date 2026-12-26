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
 'governing_law': 'Γ ⊢ t : P (kernel) · axioms(P) ⊆ {propext, Classical.choice, Quot.sound} · comparator(P_sol, P_sealed)',
 'governing_law_latex': r"\Gamma \vdash t : P, \\ \begin{array}{l} \mathrm{axioms}(P) \subseteq \\ \{\text{propext},\,\text{Classical.choice}, \\ \text{Quot.sound}\}, \end{array} \\ \text{comparator}(P_{\text{sol}}, P_{\text{sealed}})",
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
           'Stage 4 (Sealed Statement Comparison & Independent Kernels): To keep a sprawling '
           '60,475-module tree from hiding a tweaked goal or a checker bug, comparator '
           '(now lake comparator) matches the solution theorem binder for binder against an '
           '868-byte sealed Challenge.lean file, while nanoda, lean4lean, con-leche, and '
           'con-ron replay declarations through separate checker code.'],
 'readouts': [{'label': 'Challenge.lean Inspection Target',
               'value': '868 bytes (pinned commit 6e837e753555, fixed)'},
              {'label': 'Fermat Lean Tree (README)',
               'value': '60,475 modules · 29,511 theorems (not rebuilt here, fixed)'},
              {'label': 'Second Kernel nanoda (README)',
               'value': '1,052,234 declarations replayed (fixed)'},
              {'label': 'Standard Lean Axioms',
               'value': 'propext, Classical.choice, Quot.sound (fixed)'}],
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
                          'across the six reading moves (lemma knockouts, print-axioms labels, '
                          'truncating-Nat statement checks, Challenge.lean reading, second kernels, '
                          'and comparator sealing).',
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
 'reading_time': '26 MIN READ',
 'word_count': '6,390 WORDS',
 'scite': _SCITE}

LONGFORM_DATA = {'reading_time': '26 MIN READ',
 'word_count': '6,390 WORDS',
 'parent_folios': ['M.01', 'M.02', 'M.06'],
 'lineage_mode': 'SYNTHESIS · Hub of the Linked Proof-Reading Series (M.01, M.02, M.06 → M.12)',
 'scite': _SCITE,
 'act1_title': (
     'Act I — A margin too small, a proof too long'
 ),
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
 'act1_body': 'Before inspecting the machinery, trace what the Fermat argument did on paper in '
              'the 1990s and in Lean 4 in 2026. Suppose positive integers satisfy a^n + b^n = c^n '
              'for n ≥ 3. After classical descent handles exponents 4 and 3 (and flt-regular '
              'covers regular primes 7, 11, and 13), Gerhard Frey (1986) attached a smooth '
              'elliptic curve y² = x(x − a^p)(x + b^p) to any remaining counterexample. '
              'Jean-Pierre Serre (1987) conjectured a link from mod-p Galois representations '
              'of such curves to modular forms, and Kenneth Ribet (1990) showed conditionally '
              'that modularity would force Frey’s curve down to weight 2 and level 2, where '
              'the space has dimension zero. Andrew Wiles and Richard Taylor (1995, DOI '
              '10.2307/2118559 & 10.2307/2118560) closed that gap by giving modularity for '
              'semistable elliptic curves over the rationals, and Henri Darmon, Fred Diamond, '
              'and Richard Taylor wrote the exposition the Lean 4 route largely follows. In '
              'September 2026, '
              'anthropics/fermats-last-theorem built that chain atop Mathlib (772 contributors), '
              'Kevin Buzzard’s Imperial College London FLT project, and flt-regular: 60,475 '
              'modules, 29,511 theorems, and 1,052,234 declarations replayed by nanoda (per its '
              'README; this site did not rebuild the 5 h 32 min, 153 GB tree, and the repository '
              'marks Wiles, Taylor, and Darmon–Diamond–Taylor as not-contacted).',
 'act1_stakes': 'Why do those boundary checks matter? Between August and November 2026, '
                'machine-checked claims arrived rapidly across number theory and complexity: '
                'zeta zeros (arXiv:2608.13637), truly subquadratic 3SUM and truly subcubic APSP '
                'algorithms (arXiv:2610.06783), claims in anthropics/formal-math about ETH and VP ≠ VNP, '
                'and a Lean verification of the Riemann Hypothesis announced on 2026-11-21. Over '
                'the same months, Lean 4.33.1 patched soundness bugs that a second kernel '
                '(nanoda) had shared, and Lean 4.35.0 added multi-kernel checking under lake '
                'check --paranoid. Reading the outer boundary guards against both blind '
                'skepticism and hype: a kernel check verifies the typed formal statement under '
                'Lean’s rules, yet it cannot verify that the typed goal matches human intention '
                'or that mathematicians understand the argument.',
 'pullquote': '"A reader does not audit sixty thousand modules by scrolling. You check the '
              '868-byte statement, read the axiom ingredient label, watch how missing lemmas '
              'leave gaps, and compare independent checkers."',
 'chronology': [('1670',
                 'Diophantus’s Arithmetica printed in Toulouse with Pierre de Fermat’s margin '
                 'note claiming no higher power splits into two like powers.'),
                ('1986–1995',
                 'Frey, Serre, and Ribet reduce Fermat’s equation conditionally to modularity; '
                 'Andrew Wiles and Richard Taylor derive semistable modularity (DOI '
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
 'act2_intuition': 'The formalization is huge inside, yet every boundary a reader inspects is '
                   'small. When Lean’s kernel type-checks term t against proposition P in '
                   'context Γ (written Γ ⊢ t : P), it checks each dependent-type rule without '
                   'skipping steps. Mechanical consistency rests on three outer checks: the '
                   'theorem uses Lean’s three standard axioms (propext, Classical.choice, '
                   'Quot.sound) with zero sorryAx gaps, the statement P in Challenge.lean says '
                   'what a mathematician means on paper, and a separate checker replays the '
                   'compiled declarations against that sealed file.',
 'act2_deepening': 'On paper, Wiles and Taylor turned a Diophantine equation into a '
                   'contradiction between Galois representations and modular forms across four '
                   'steps (Frey’s curve, Ribet’s level lowering, R = T Hecke-algebra patching, '
                   'and zero cusp forms at level 2). In Lean 4, each bridge splits into '
                   'thousands of small lemmas from Mathlib and local modules, mirroring our '
                   'three-theorem toy chain stepA → stepB → stepC below. In Act III’s guided '
                   'tour, you can test those mechanisms on recorded Lean 4.36.0 runs, then '
                   'inspect the 2026 timeline, logarithmic scale ruler, six-question trust card, '
                   'and contributors behind the formalization.',
 'act2_analogy': 'Picture inspecting a sealed shipment from a vast automated bakery without opening '
                 'sixty thousand mixing vats. First, you read the short 868-byte order slip to '
                 'make sure the customer actually asked for sourdough rather than cardboard. '
                 'Second, you scan the ingredient label for banned shortcuts—especially hidden '
                 'fillers that show up whenever an upstream supplier fails silently. Third, you '
                 'send a sample to a second, independent testing lab to make sure the bakery’s '
                 'own scale was not miscalibrated. Where the analogy stops: a testing lab checks '
                 'whether the loaf matches the order slip, yet no machine can judge whether the '
                 'order slip expresses a human mathematician’s intended theorem.',
 'act2_plain_primer': 'In the Deep Lab drawer, two sliders step through the audit dimensions. '
                      'Proof-Check Layers Inspected counts across the six reading moves (1 to 6), '
                      'and Independent Kernels Checking the Artifact steps from 1 to 4 checkers. '
                      'Dragging either slider updates its unit label and the illustrative 3D '
                      'surface, while the four readout cards remain fixed reference text from '
                      'Challenge.lean and the pinned README. Below that drawer, Act III’s '
                      'interactive figures draw directly from SHA-256-checked Lean 4.36.0 runs.',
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
                 'leanchecker lanes in Figure 7, compare sizes from 868 bytes to 17,374,215 '
                 'lines on Figure 8’s ruler, and audit six 2026 entries in Figure 9 '
                 '(Deep-Lab readout cards remain fixed reference text).'],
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
 'act4_deepening': 'An open problem for the coming decade is pairing mechanical soundness with '
                   'human comprehension. Separate kernels such as con-leche and its Rust '
                   'translation con-ron narrow the trusted computing base, while human-written '
                   'blueprints—such as the Imperial College London FLT blueprint—help '
                   'mathematicians see not just that a checker accepted every step, but why the '
                   'argument holds and what further mathematics it suggests.',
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
        'fill="var(--tp-verdigris)">2. comparator (matches solution == sealed)</text>\n'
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
 'body': 'Between August and November 2026, Lean 4 formalizations of Fermat’s Last Theorem, '
         'zeta zeros (arXiv:2608.13637), 3SUM and APSP (arXiv:2610.06783), and the Riemann '
         'Hypothesis appeared; in the same months Lean 4.35.0 added a multi-kernel checker '
         '(lake check --paranoid) combining nanoda, lean4lean, con-leche, and con-ron alongside '
         'sealed Challenge.lean comparisons.'}

META_3D = ('Machine-Checked Proof Inspection Funnel (illustration, not data)',
 'X: Reading Moves Inspected (1–6) · Z: Independent Kernels (1–4) · Y: Illustrative Surface (Not Data)')

ES_TRANSLATION = {'title_es': 'Cómo leer una demostración verificada por máquina',
 'subtitle_es': 'Cómo puede una persona revisar una demostración demasiado larga para leerla: un '
                'recorrido por lo que realmente hizo la formalización de Fermat en 2026, seis pasos '
                'concretos para probar cualquier afirmación en Lean 4 y quienes construyeron la base.',
 'why_es': 'Una demostración de millones de líneas la puede revisar una máquina, pero ninguna '
           'persona la lee completa. La confianza descansa en unas cuantas cosas que quien lee '
           'puede inspeccionar: el enunciado, los axiomas que usa, un segundo verificador y '
           'comprobar que el enunciado revisado coincide con lo que se quería decir.',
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
 'deep_es': 'Este folio recorre lo que hizo el argumento de Fermat (de la curva de Frey y la '
            'reducción de Ribet a la modularidad de Wiles y Taylor) y su versión en 60,475 '
            'módulos de Lean 4 sobre Mathlib, el proyecto FLT de Imperial College London y '
            'flt-regular (según su README; este sitio no compiló el árbol, y las cuatro tarjetas '
            'del laboratorio muestran valores fijos de referencia). Luego abre un recorrido '
            'guiado con corridas reales de Lean 4.36.0 sobre lemas, axiomas (#print axioms), '
            'resta en naturales, Challenge.lean (868 bytes), leanchecker, la regla logarítmica, '
            'la tarjeta de confianza (incluido anthropics/formal-math con eth y vp-vnp) y '
            'quienes construyeron la base.',
 'bridge_es': 'Centro de la serie Cómo leer una demostración verificada por máquina (M.01 + M.02 + '
              'M.06 → M.12): cierra el Volumen VI con una guía práctica para revisar Lean 4.',
 'act1_title_es': (
     'Acto I — Un margen muy angosto, una prueba muy larga'
 ),
 'act1_dropcap_es': 'En 1670, cinco años después de la muerte de Pierre de Fermat, su hijo publicó una edición de Diofanto que incluía una breve nota en latín junto al octavo problema. La nota afirmaba que ningún cubo se divide en dos cubos, ni ninguna potencia superior en dos potencias iguales, y comentaba que el margen era demasiado estrecho para contener la demostración. Pasaron más de tres siglos antes de que Andrew Wiles, trabajando junto a Richard Taylor en el paso crucial del parcheo, publicara una demostración humana completa en 1995. Para finales de 2026, llegó un nuevo acertijo para los lectores comunes. Agentes de programación automatizados construyeron una versión de ese argumento verificada por máquina que abarca sesenta mil módulos y más de un millón de declaraciones. Nadie lee un millón de líneas de código formal de principio a fin. Esta guía te explica qué hizo realmente la solución de Fermat y te muestra seis verificaciones compactas sobre una demostración.',
 'act1_body_es': 'Antes de inspeccionar la maquinaria, rastrea qué hizo el argumento de Fermat en papel en los años 90 y en Lean 4 en 2026. Supón que los enteros positivos cumplen a^n + b^n = c^n para n ≥ 3. Después de que el descenso clásico se encarga de los exponentes 4 y 3 (y flt-regular cubre los primos regulares 7, 11 y 13), Gerhard Frey (1986) vinculó una curva elíptica suave y² = x(x − a^p)(x + b^p) a cualquier contraejemplo restante. Jean-Pierre Serre (1987) conjeturó un vínculo entre las representaciones de Galois mod-p de tales curvas y las formas modulares, y Kenneth Ribet (1990) demostró condicionalmente que la modularidad obligaría a la curva de Frey a bajar al peso 2 y nivel 2, donde el espacio tiene dimensión cero. Andrew Wiles y Richard Taylor (1995, DOI 10.2307/2118559 & 10.2307/2118560) cerraron esa brecha al proporcionar la modularidad para curvas elípticas semiestables sobre los racionales, y Henri Darmon, Fred Diamond y Richard Taylor escribieron la exposición que la ruta de Lean 4 sigue en gran medida. En septiembre de 2026, anthropics/fermats-last-theorem construyó esa cadena sobre Mathlib (772 colaboradores), el proyecto FLT del Imperial College London de Kevin Buzzard y flt-regular: 60,475 módulos, 29,511 teoremas y 1,052,234 declaraciones reproducidas por nanoda (según su README; este sitio no volvió a construir el árbol de 5 h 32 min y 153 GB, y el repositorio marca a Wiles, Taylor y Darmon–Diamond–Taylor como no contactados).',
 'act1_stakes_es': '¿Por qué importan esas verificaciones de límite? Entre agosto y noviembre de 2026, llegaron rápidamente afirmaciones verificadas por máquina en teoría de números y complejidad: ceros de zeta (arXiv:2608.13637), algoritmos verdaderamente subcuadráticos para 3SUM y verdaderamente subcúbicos para APSP (arXiv:2610.06783), afirmaciones en anthropics/formal-math sobre ETH y VP ≠ VNP, y una verificación en Lean de la Hipótesis de Riemann anunciada el 2026-11-21. Durante esos mismos meses, Lean 4.33.1 corrigió errores de solidez que un segundo kernel (nanoda) había compartido, y Lean 4.35.0 añadió la verificación multikernel bajo lake check --paranoid. Leer los límites externos te protege tanto del escepticismo ciego como del hype: una verificación de kernel valida el enunciado formal tipado bajo las reglas de Lean, pero no puede verificar que el objetivo tipado coincida con la intención humana o que los matemáticos comprendan el argumento.',
 'pullquote_es': '"Un lector no audita sesenta mil módulos haciendo scroll. Revisas el enunciado de 868 bytes, lees la etiqueta de ingredientes de los axiomas, observas cómo los lemas faltantes dejan huecos y comparas verificadores independientes."',
 'act2_analogy_es': 'Imagina que inspeccionas un envío sellado de una enorme panadería automatizada sin abrir sesenta mil tinas de mezclado. Primero, lees la breve nota de pedido de 868 bytes para asegurarte de que el cliente realmente pidió masa madre y no cartón. Segundo, escaneas la etiqueta de ingredientes en busca de atajos prohibidos, especialmente rellenos ocultos que aparecen cada vez que un proveedor previo falla silenciosamente. Tercero, envías una muestra a un segundo laboratorio de pruebas independiente para asegurarte de que la báscula de la panadería no estuviera descalibrada. Donde termina la analogía: un laboratorio de pruebas verifica si el pan coincide con la nota de pedido, pero ninguna máquina puede juzgar si la nota de pedido expresa el teorema previsto por un matemático humano.',
 'act2_plain_primer_es': 'En el cajón del Deep Lab, dos deslizadores avanzan por las dimensiones de la auditoría. Proof-Check Layers Inspected cuenta los seis movimientos de lectura (de 1 a 6), e Independent Kernels Checking the Artifact avanza de 1 a 4 verificadores. Si arrastras cualquier deslizador, se actualiza su etiqueta de unidad y la superficie 3D ilustrativa, mientras que las cuatro tarjetas de lectura permanecen como texto de referencia fijo de Challenge.lean y del README fijado. Debajo de ese cajón, las figuras interactivas del Acto III se generan directamente de ejecuciones de Lean 4.36.0 verificadas mediante SHA-256.',
 'act2_intuition_es': 'La formalización es enorme por dentro, pero cada límite que revisas es pequeño. Cuando el núcleo de Lean verifica el tipo del término t frente a la proposición P en el contexto Γ (escrito como Γ ⊢ t : P), comprueba cada regla de tipos dependientes sin saltarse ningún paso. La consistencia mecánica se basa en tres verificaciones externas: que el teorema use los tres axiomas estándar de Lean (propext, Classical.choice, Quot.sound) sin huecos de sorryAx, que el enunciado P en Challenge.lean diga lo que un matemático entiende en el papel, y que un verificador independiente reproduzca las declaraciones compiladas frente a ese archivo sellado.',
 'act2_deepening_es': 'En el papel, Wiles y Taylor convirtieron una ecuación diofántica en una contradicción entre representaciones de Galois y formas modulares a través de cuatro pasos (la curva de Frey, la reducción de nivel de Ribet, el parcheo del álgebra de Hecke R = T y la ausencia de formas cuspidales de nivel 2). En Lean 4, cada puente se divide en miles de lemas pequeños de Mathlib y módulos locales, reflejando nuestra cadena simplificada de tres teoremas stepA → stepB → stepC que verás más abajo. En el recorrido guiado del Acto III, puedes probar esos mecanismos en ejecuciones grabadas de Lean 4.36.0 y luego revisar la línea de tiempo de 2026, la regla de escala logarítmica, la tarjeta de confianza de seis preguntas y a los colaboradores detrás de la formalización.',
 'act4_human_ai_es': 'Los asistentes de prueba verificados por máquina y la exposición matemática humana sirven para propósitos diferentes. Repositorios como https://github.com/anthropics/fermats-last-theorem y https://github.com/anthropics/formal-math (cuyo README enumera zeta23, 3sum-apsp, eth y vp-vnp, y afirma que "VP ≠ VNP"; el README atribuye eth y vp-vnp a "Claude") coexisten con colaboraciones abiertas lideradas por humanos, como https://github.com/teorth/pfr (la formalización de Freiman–Ruzsa polinomial), https://github.com/teorth/equational_theories (22,028,942 implicaciones ecuacionales validadas en Lean) y https://github.com/leanprover-community/mathlib4. Esta serie de folios vincula las historias matemáticas en M.01 (Wiles, DOI 10.2307/2118559), M.02 (ceros de zeta) y M.06 (Williams, DOI 10.1137/15M1024524) directamente con esta guía de lectura. Si buscas criptografía de redes post-cuántica, la encontrarás en el Folio dedicado M.19 (../m19/).',
 'act4_deepening_es': 'Un problema abierto para la próxima década es vincular la solidez mecánica con la comprensión humana. Núcleos independientes como con-leche y su traducción a Rust, con-ron, reducen la base de computación confiable, mientras que los planos escritos por humanos —como el plano del FLT del Imperial College London— ayudan a los matemáticos a ver no solo que un verificador aceptó cada paso, sino por qué el argumento es válido y qué matemáticas adicionales sugiere.',
 'disc_body_es': 'Entre agosto y noviembre de 2026 aparecieron formalizaciones en Lean 4 del Último Teorema de Fermat, de los ceros de zeta (arXiv:2608.13637), de 3SUM y APSP (arXiv:2610.06783) y de la Hipótesis de Riemann; en esos mismos meses, Lean 4.35.0 agregó un verificador multikernel (lake check --paranoid) que combina nanoda, lean4lean, con-leche y con-ron, junto con comparaciones con el archivo sellado Challenge.lean.',
 'steps_es': [
     'Etapa 1 (Recorrido sobre lo que hizo la prueba de Fermat): Partiendo de una solución entera hipotética a^n + b^n = c^n (n ≥ 3), Gerhard Frey (1986) asoció una curva elíptica especial cuyas simetrías Jean-Pierre Serre (1987) y Kenneth Ribet (1990) vincularon condicionalmente a formas modulares de nivel 2, donde no existen. Andrew Wiles y Richard Taylor (1995, DOI 10.2307/2118559 y 10.2307/2118560) proporcionaron la modularidad para curvas semiestables sobre los racionales, y Henri Darmon, Fred Diamond y Richard Taylor escribieron la exposición que el proyecto Lean 4 sigue en gran medida sobre Mathlib, Imperial College London FLT y flt-regular.',
     'Etapa 2 (Eliminación de dependencias y etiquetas de axiomas): Si eliminas un lema previo stepA en una cadena simplificada de Lean, se provoca un error de compilación en stepB, mientras que stepC no muestra error en su propia línea; sin embargo, Lean asigna silenciosamente el axioma de hueco rojo sorryAx a stepC. Al leer #print axioms, verás si un teorema se basa únicamente en los axiomas estándar de Lean (propext, Classical.choice, Quot.sound), en una suposición declarada por el autor, en código compilado nativo o en un hueco silencioso de sorryAx.',
     'Etapa 3 (Semántica de enunciados y trampas de números naturales): Una etiqueta de cero axiomas no dice nada sobre si el enunciado formal expresa lo que el humano pretendía. En los números naturales de Lean (0, 1, 2, …), la resta se detiene en cero, por lo que x − 5 = 0 es válido para cada x del 0 al 5; esto permite que Lean acepte un testigo existencial x = 3 para un teorema que en el papel parece ser x = 5, a menos que tú leas el archivo del enunciado.',
     'Etapa 4 (Comparación de enunciados sellados y núcleos independientes): Para evitar que un árbol extenso de 60,475 módulos oculte un objetivo modificado o un error del verificador, el comparador (ahora lake comparator) coteja el vínculo del teorema de la solución vínculo por vínculo frente a un archivo sellado Challenge.lean de 868 bytes, mientras que nanoda, lean4lean, con-leche y con-ron reproducen las declaraciones a través de código de verificación independiente.',
 ],
 'rules_es': [
     'Distingue siempre lo que acepta un verificador mecánico (el enunciado formal escrito en Challenge.lean bajo los axiomas de Lean) de la comprensión matemática humana o la revisión por pares de una revista.',
     'Trata a propext, Classical.choice y Quot.sound como los tres axiomas estándar de Lean, marca sorryAx y <decl>._native.<tactic>.ax_* en rojo y etiqueta cualquier otro axioma declarado por el autor en ámbar.',
     'Cita las métricas del repositorio (60,475 módulos, 29,511 teoremas, 1,052,234 declaraciones) estrictamente a partir del commit fijado e indica claramente si el sitio reconstruyó el repositorio o solo inspeccionó sus archivos.',
 ],
 'walkthrough_es': [
     'Movimiento 1 y 2 (Eliminar un lema y leer #print axioms): Haz clic en Remove stepA en la Figura 3 para ver cómo stepB falla con un error de compilación, mientras que stepC compila correctamente pero adopta silenciosamente el axioma de hueco rojo sorryAx.',
     'Movimiento 3 y 4 (Detectar un objetivo mal planteado y leer Challenge.lean): Haz clic en Show what Lean read en la Figura 4 para observar cómo el truncamiento de números naturales hace que x − 5 = 0 sea verdadero para 0..5, y luego revisa el archivo completo Challenge.lean de 868 bytes en la Figura 5.',
     'Movimiento 5 y 6 (Segundo núcleo, enunciado sellado, escala y tarjeta de confianza): Revisa los carriles de leanchecker en la Figura 7, compara los tamaños desde 868 bytes hasta 17,374,215 líneas en la regla de la Figura 8 y audita seis entradas de 2026 en la Figura 9 (las tarjetas de lectura de Deep-Lab permanecen como texto de referencia fijo).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'La nota de pedido sellada y la etiqueta de ingredientes',
     'analogy_sub': 'Auditar una prueba de 60,475 módulos a través de pequeñas ventanas límite',
     'force_a_title': 'Escala de la prueba mecánica',
     'force_a_sub': '60,475 módulos y 1,052,234 declaraciones que superan la lectura humana línea por línea',
     'force_b_title': 'Seis movimientos de lectura humana',
     'force_b_sub': 'Challenge.lean de 868 bytes, #print axioms, verificaciones de Nat, segundo núcleo',
     'threshold_title': 'Límite confiable frente a trampa oculta',
     'threshold_pass': 'Enunciado sellado + axiomas estándar + reproducción con núcleo independiente',
     'threshold_fail': 'Hueco de axioma silencioso o objetivo de Nat mal planteado (x − 5 = 0)',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.12-A · ANALOGÍA ENTRE CAMPOS · LA NOTA DE PEDIDO SELLADA Y LA ETIQUETA DE INGREDIENTES',
     'body': 'Leer una prueba formal de un millón de líneas es como inspeccionar una cocina industrial sin probar un millón de cucharadas: lees la nota de pedido sellada y corta (Challenge.lean), revisas la etiqueta de ingredientes (#print axioms) en busca de atajos prohibidos y envías el lote a un segundo laboratorio independiente (nanoda). Aquí termina la analogía: un laboratorio verifica que el lote coincida con la nota, pero solo un lector humano sabe si la nota pedía el plato correcto.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.12-B · LO QUE ENUMERA EL README DE ANTHROPICS/FORMAL-MATH',
     'body': 'El README de https://github.com/anthropics/formal-math, leído el 28-11-2026, enumera cuatro proyectos: zeta23, 3sum-apsp, eth y vp-vnp. Para eth, indica un algoritmo determinista que cuenta las asignaciones satisfactorias de cada k-CNF (m ≥ 2 cláusulas, n ≥ 4 variables) en 2^O(min{k²n log log n/√log n, km/√log m}) pasos, lo cual afirma que refuta la Hipótesis del Tiempo Exponencial; para vp-vnp, indica que "VP ≠ VNP". El README atribuye eth y vp-vnp a "Claude". Estas son afirmaciones extraordinarias; este sitio las reporta como enunciados del repositorio y no las ha verificado.',
 },
}
