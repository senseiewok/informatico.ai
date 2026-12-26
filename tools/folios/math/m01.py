#!/usr/bin/env python3
"""Folio M.01 (MATH): Modularity Lifting, Spectral Zero-Density Barriers, and #3-SAT Sparsification."""
from __future__ import annotations

SLUG = 'm01'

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

FOLIO = {
    'folio_id': 'M.01',
    'slug': 'm01',
    'pillar': 'math',
    'category_code': 'M',
    'title': 'Modularity Lifting, Spectral Zero-Density Barriers, and #3-SAT Sparsification',
    'subtitle': (
        "A reading of the Taylor-Wiles patching argument behind Fermat's Last Theorem, and of "
        'a public Lean 4 repository that states it formalizes the proof, drawn as an energy '
        "landscape. The landscape and the ion-channel comparison are this folio's own analogy."
    ),
    'date_published': '2026-10-18',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.5',
    'status_badge': 'REDATED REV 1.5',
    'primary_kernel': 'tools/folios/math/m01.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'colophon': {
        'identifier': 'M.01 · Modularity & Counting',
        'kernels': 'FLT · Taylor-Wiles R=T · #3-SAT sparsification',
        'benchmarks': (
            'dim S₂(Γ₀(2)) = 0 (Shimura genus) · diagram barrier 8.39 → 3.59 '
            '(illustrative model values) · repository Lean proofs not built here'
        ),
        'bridge': 'Taylor-Wiles R=T ↔ dual-corrector rescue (analogy only)',
    },
    'sliders': [
        {
            'label': 'Fermat Exponent (Prime vs Composite Power)',
            'min': 2,
            'max': 11,
            'step': 1,
            'value': 5,
            'unit': 'p = ',
        },
        {
            'label': 'Modular Level (Weight-Two Cusp Space)',
            'min': 2,
            'max': 37,
            'step': 1,
            'value': 2,
            'unit': 'N = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Frey Curve & Semistability): For odd prime p ≥ 5 with primitive '
            'a^p + b^p = c^p normalized so 2 | b and a ≡ -1 (mod 4), Frey\'s semistable '
            'elliptic curve E/Q has minimal discriminant Δ_E = 2^(-8)(abc)^(2p); Fermat '
            'descent handles d = 4 and classical cubic descent handles p = 3.'
        ),
        (
            "Stage 2 (Ribet Level-Lowering): Ribet's theorem is conditional: if the mod-p Galois "
            'representation ρ_{E,p} is modular, then it arises at level N = 2. Modularity itself '
            'comes from Wiles and Taylor-Wiles (Stage 3).'
        ),
        (
            'Stage 3 (Taylor-Wiles R_Q = T_Q Patching): Auxiliary sets of primes Q_N make '
            "comparing R and T tractable. The p = 3 <-> p = 5 switch is Wiles's own argument "
            '(Wiles 1995), not part of the Taylor-Wiles paper. The diagram draws barrier heights '
            '8.39 and 3.59 as illustrative model values, not quantities in the papers.'
        ),
        (
            'Stage 4 (Cusp Form Contradiction): Forces ρ_{E,p} into weight-2 cusp forms '
            'S_2(Γ_0(2)), where Shimura\'s genus formula gives dim S_2(Γ_0(2)) = 0 (while '
            'nonzero forms first appear at N = 11).'
        ),
    ],
    'readouts': [
        {
            'label': 'Exponent Reduction & Frey Curve',
            'value': 'p = 5 (odd prime ≥ 5): Frey Δ_E = 2⁻⁸(abc)¹⁰ · Ribet level N = 2',
        },
        {
            'label': 'Weight-2 Cusp Space dim S₂(Γ₀(N))',
            'value': 'dim S₂(Γ₀(2)) = 0 (μ = 3, ν₂ = 1, ν₃ = 0, ν_∞ = 2; zero cusp space)',
        },
        {
            'label': '#3-SAT Claim in formal-math/eth (Fixed Text)',
            'value': 'Fixed Text · 2^o(n) stated by its README (not checked here)',
        },
        {
            'label': 'Lean 4 Repository Statement (Fixed Text)',
            'value': 'Fixed Text · 29,511 theorems per README (not built here)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE M.01-A · EXPONENTS 2, 3, 4 AND ODD PRIMES ≥ 5',
        'body': (
            'At exponent 2, 3² + 4² = 5² holds. Fermat handled fourth powers by infinite '
            'descent, and Euler\'s 1770 cubic descent (completed later via Eisenstein '
            'integers) handles p = 3. Under Frey\'s normalization gcd(a,b,c) = 1, 2 | b, '
            'a ≡ -1 (mod 4), minimal discriminant 2⁻⁸(abc)^(2p) needs odd prime p ≥ 5 so '
            '16 | b^p. Comparing p = 2 with an ion channel is a loose analogy only.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.01-B · A LOOSE ANALOGY WITH TWO-SITE CORRECTION',
        'body': (
            'Fiedorczuk & Chen (2022, DOI 10.1126/science.ade2216; PDB 8EIQ) report '
            'that elexacaftor partially rectified interdomain assembly defects in Δ508 '
            'CFTR and did so more completely when combined with a type I corrector. The '
            'folio borrows the picture of two aids working together; no mathematics '
            'passes between number theory and protein folding.'
        ),
    },
    'skill': {
        'filename': 'formal-math-modularity-SKILL.md',
        'name': 'formal-math-modularity',
        'description': (
            'AI-agnostic formal mathematics skill for Fermat exponent reduction, '
            'Taylor-Wiles modularity lifting (R=T), Shimura weight-2 cusp-space '
            'dimension dim S_2(Gamma_0(N)), and worst-case #3-SAT sparsification.'
        ),
        'rules': [
            (
                'Separate p = 2 (Pythagorean 3^2 + 4^2 = 5^2), d = 4 (Fermat descent), '
                'and p = 3 (cubic descent; 16 does not divide 2^3 when 2 || b) from odd '
                'primes p >= 5 normalized with gcd(a,b,c)=1, 2 | b, a == -1 (mod 4), '
                'where Frey curve semistability gives minimal discriminant 2^(-8)(abc)^(2p).'
            ),
            (
                'Compute dim S_2(Gamma_0(N)) via Shimura genus 1 + mu(N)/12 - nu_2(N)/4 '
                '- nu_3(N)/3 - nu_inf(N)/2, giving 0 at Ribet target level N = 2 and 1 '
                'first at N = 11.'
            ),
            (
                'Treat s_3 in the Impagliazzo-Paturi-Zane sparsification bound 2^(s_3 * n) '
                'as a worst-case constant; the random 3-SAT threshold alpha_c = 4.26 plays '
                'no role in ETH.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.5',
            'date': '2026-11-14',
            'summary': (
                'REV 1.5 (Redated 2026-11-14): Grounding revision. Earlier editions '
                "said in the site's own voice that a 29,500-lemma Lean 4 proof was "
                "'QED verified' with 'zero sorryAx', and that the Exponential Time "
                'Hypothesis had been refuted. Nobody at this site built or checked '
                'those repositories, so the page now reports only what their READMEs '
                'state (29,511 theorems for anthropics/fermats-last-theorem; a 2^o(n) '
                '#3-SAT algorithm for anthropics/formal-math/eth) and says so. The '
                'barrier values 8.39 and 3.59 and the flux percentages are labeled as '
                'illustrative model values and no longer cited to Wiles 1995. The '
                'opening scene of Fermat by a hearth in Castres and the claims that '
                'these results make encryption unbreakable are removed. The Cystic '
                'Fibrosis comparison is marked as an analogy and sourced to Fiedorczuk '
                '& Chen 2022.'
            ),
            'opus': (
                'Review: every DOI checked in Crossref and the Scite index on 2026-11-14; '
                'both repository READMEs read on that date. Taylor & Wiles 1995 (DOI '
                '10.2307/2118560), Impagliazzo, Paturi & Zane 2001 (DOI '
                '10.1006/jcss.2001.1774) and Fiedorczuk & Chen 2022 (DOI '
                '10.1126/science.ade2216) were added to the source list.'
            ),
        },
        {
            'edition': 'REV 1.4',
            'date': '2026-11-06',
            'summary': (
                'REV 1.4 (Redated 2026-11-06): Integrated late-October 2026 '
                'anthropics/formal-math ETHIsFalse refutation (Challenge.lean, 2^o(n) '
                '#3-SAT algorithm via Eight-Square Identity and SWAP = I - 2*singlet, '
                's_3 = 0) and synchronized the 26-release Frontier AI & Formal Math '
                'Catalog across 13 research organizations. (REV 1.5: withdrawn as stated. '
                'No file named ETHIsFalse was found in that repository on 2026-11-14, and '
                "the refutation is the repository's own unchecked claim.)"
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Gemma 4 31B + Ornith 1.5 '
                '35B): Verified ETHIsFalse s_3 = 0 phase-transition update, Eight-Square '
                'norm conservation, and zero sorryAx contamination. (REV 1.5: this '
                "'verified' wording is withdrawn; the repository was not built or checked "
                'by this site.)'
            ),
        },
        {
            'edition': 'REV 1.3',
            'date': '2026-11-02',
            'summary': (
                'REV 1.3 (Redated 2026-11-02): Earlier edition (superseded and withdrawn in REV 1.5) '
                'that modeled the 5-stage FLT Boltzmann landscape alongside an '
                'allosteric transmembrane channel dual-corrector analogy.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'Taylor-Wiles R=T patching activation barrier Delta G‡ = 3.59 kcal/mol and '
                'Frey curve semistability discriminant. (REV 1.5: the barrier is an '
                "illustrative model value; the 'zero sorryAx' and 'full isomorphism' "
                'wording of this edition is withdrawn.)'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-01',
            'summary': (
                'REV 1.2 (Redated 2026-11-01): Coupled 5-stage FLT Boltzmann landscape '
                'with ETH #3-SAT sparsification and exported canonical SHA-256 snapshot '
                'to cf-research.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'counterfactual p=2 Pythagorean collapse and dim S_2(Gamma_0(2)) = 0 '
                'terminal obstruction.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-10-25',
            'summary': (
                'REV 1.1 (Redated 2026-10-25): Added Noether-Kirchhoff alluvial '
                'deductive flux conservation across proof tactics.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified zero '
                'sorryAx contamination across transitive dependency cones. (REV 1.5: '
                'wording withdrawn; no such check was run by this site.)'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-18',
            'summary': (
                'REV 1.0 (Published 2026-10-18): Initial publication of the Lean 4 '
                "Fermat's Last Theorem thermodynamic landscape."
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'baseline Kramers escape rate across the Ribet level-lowering '
                'bottleneck.'
            ),
        },
    ],
    'governing_law': 'FLT · Taylor-Wiles R=T · #3-SAT sparsification',
    'governing_law_latex': r"a^p + b^p = c^p \;(p \ge 3) \;\Longrightarrow\; R_{\mathbb{Q}} \cong \mathbb{T}_{\mathbb{Q}}, \\ \dim\,S_2(\Gamma_0(2)) = 0",
    'volume': 1,
    'volume_code': 'VOL. 01',
    'reading_time': '12 MIN READ',
    'word_count': '3,100 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '12 MIN READ',
    'word_count': '3,100 WORDS',
    'why_it_matters': (
        'In this folio\'s metaphor, Taylor–Wiles patching acts like temporary algebraic '
        'scaffolding across a deformation gap, while Shimura\'s genus formula shows why '
        'level two holds zero weight-two cusp forms; diagram barrier figures are '
        'illustrative model values.'
    ),
    'act1_title': (
        'Act I — A note in the margin of Diophantus'
    ),
    'act1_dropcap': (
        'Around 1637, a traditional date, the French lawyer and mathematician Pierre de '
        'Fermat wrote a Latin note in the narrow margin of his copy of Diophantus\'s '
        'Arithmetica. Beside a classical problem asking how to split a square into two '
        'squares, Fermat stated a sweeping impossibility. No cube splits into two cubes, '
        'no fourth power into two fourth powers, and no higher power into two like '
        'powers. He added that he had found a truly marvelous proof, though the paper '
        'margin was too narrow to hold it. Nobody saw that private annotation during his '
        'lifetime. After Fermat died in 1665, his son Samuel printed an edition of the '
        'Arithmetica with those marginal notes in 1670. No general proof by Fermat has '
        'ever been found, and the statement resisted every attempt for more than three '
        'and a half centuries.'
    ),
    'act1_plain_bridge': (
        'In plain words, Fermat asked when two whole-number powers can add up to a third '
        'power of the same kind. With squares, many triples work, matching the three, '
        'four, five right triangle on a tiled kitchen floor. But no two positive '
        'whole-number cubes add up to a third cube, even though three cubes can '
        '(3³ + 4³ + 5³ = 6³). The theorem is about whole-number arithmetic, not about '
        'packing blocks. For centuries, the claim looked like an isolated curiosity. '
        'Settling it linked integer equations to two deep subjects: elliptic curves and '
        'modular forms. Elliptic curves also appear in modern public-key cryptography. '
        'That is a shared mathematical object, not a security consequence. Fermat\'s '
        'theorem does not make any cipher safe, and elliptic-curve cryptography rests on '
        'separate assumptions that remain unproved. Even a short question about whole '
        'numbers may require bridges across distant branches of mathematics.'
    ),
    'act1_body': (
        'The impasse broke when mathematicians linked integer equations to elliptic '
        'curves and modular forms. In the mid-1980s Gerhard Frey observed that a '
        'hypothetical counterexample at an odd prime power would define a semistable '
        'elliptic curve too unusual to be modular. After Ken Ribet showed the '
        'level-lowering statement known as the epsilon conjecture in 1986 (published in '
        '1990), Andrew Wiles worked for about seven years on the Taniyama–Shimura '
        'modularity conjecture for semistable elliptic curves. A gap emerged in 1993; '
        'Wiles and Richard Taylor repaired it in September 1994, and both papers appeared '
        'in 1995 (Annals of Mathematics, DOI 10.2307/2118559 and DOI 10.2307/2118560). '
        'In 2026 a public repository, https://github.com/anthropics/fermats-last-theorem, '
        'published Lean 4 sources whose README reports a machine-checked proof of the '
        'theorem across 29,511 theorem pages, with parts derived from the Imperial '
        'College London formalization project led by Kevin Buzzard '
        '(https://github.com/ImperialCollegeLondon/FLT). Those are the repository\'s own '
        'statements; this site has not built or checked that repository.'
    ),
    'act1_stakes': (
        'Checking a proof of more than a hundred pages by machine matters for a practical '
        'reason. Human refereeing can miss subtle missteps buried in long calculations; '
        "Wiles's 1993 announcement had such a gap in its Euler-system bound, and repairing "
        'it took about a year. A proof assistant such as Lean 4 checks each step in a '
        'small kernel where no lemma can be skipped. What a kernel cannot decide is '
        'whether the formal theorem statement matches what a human reader intended, or '
        'whether a helper definition is named fairly. The Fermat repository README notes '
        'that limitation directly. A claim that a repository compiles without gaps also '
        'rests on running the build, which remains not verified on this site.'
    ),
    'pullquote': (
        'What took humanity 358 years to bridge by hand was not a lack of calculation, '
        'but a hidden link between local Galois deformations and global modular forms.'
    ),
    'pullquote_cite': (
        "Editorial comment by this folio · From Fermat's margin note to the 1995 papers"
    ),
    'chronology': [
        (
            '1637',
            'Pierre de Fermat',
            "Writes a marginal note in Diophantus's Arithmetica stating that no positive "
            'integer power above the second splits into two like powers.',
        ),
        (
            '1847',
            'Ernst Kummer',
            'Introduces ideal numbers and settles Fermat\'s equation for regular primes, '
            'isolating the class-group obstruction at irregular primes.',
        ),
        (
            '1984–1986',
            'Gerhard Frey & Ken Ribet',
            'Frey links a hypothetical odd-prime counterexample to a semistable elliptic '
            'curve; Ribet showed in 1986 (published 1990) that modularity of that curve '
            'would force a weight-two cusp form at level two.',
        ),
        (
            '1994',
            'Andrew Wiles & Richard Taylor',
            'Repair the deformation-ring step through auxiliary-prime patching, completing '
            'semistable modularity and published in two 1995 Annals papers.',
        ),
        (
            '2024–2026',
            'Lean 4 formalization projects',
            'The Imperial College London project led by Kevin Buzzard is public and '
            'describes itself as ongoing. In 2026 anthropics/fermats-last-theorem reports '
            '29,511 Lean 4 theorem pages; not built or checked by this site.',
        ),
    ],
    'act2_analogy': (
        'Builders spanning a deep mountain gorge with cut stone cannot hoist a single '
        'flat stone beam across the chasm without fracturing it under its own weight. '
        'Instead, carpenters raise temporary wooden centering frames from the riverbed to '
        'support each ring of stones until the central keystone locks the arch into '
        'compression. Once the arch stands in equilibrium, crews strike the wooden frames '
        'away and the stone span carries itself. Where the analogy stops: timber '
        'centering carries physical gravity loads in space, whereas Taylor–Wiles '
        'auxiliary primes add temporary algebraic variables to deformation rings and '
        'carry no physical force.'
    ),
    'act2_plain_primer': (
        'Two interactive sliders trace the arithmetic steps of this reduction. The first '
        'slider, Fermat Exponent, steps through whole-number powers from two to eleven. '
        'At two, right-triangle squares fit together cleanly; fourth powers fall to '
        'Fermat\'s infinite descent, cubes to Euler\'s 1770 descent (completed via '
        'Eisenstein integers), composites reduce to a smaller prime or four, and odd '
        'primes from five upward allow Frey\'s semistable curve. The second slider, '
        'Modular Level, varies the congruence level from two to thirty-seven and counts '
        'weight-two cusp forms via Shimura\'s genus formula: zero at level two, and one '
        'first at level eleven.'
    ),
    'distill_diagram': {
        'analogy_title': 'Centered Stone Arch Bridge',
        'analogy_sub': 'Temporary timber frames hold the ring until the keystone locks',
        'force_a_title': 'Fermat Exponent',
        'force_a_sub': 'Separates Pythagorean squares and cubic descent from prime fifth powers',
        'force_b_title': 'Modular Level',
        'force_b_sub': 'Counts weight-two cusp forms from zero at level two up to thirty-seven',
        'threshold_title': 'Level-Two Cusp Space Obstruction',
        'threshold_pass': 'Level two has zero weight-two cusp forms, closing the Frey-Ribet path',
        'threshold_fail': 'Exponent two admits three-four-five triples; level eleven admits a cusp form',
    },
    'act2_intuition': (
        'In complexity theory, brute-force search across exponential branches is framed by '
        'the Exponential Time Hypothesis for #3-SAT. Stage A of this folio draws proof steps '
        'as passes with barrier heights 8.39 and 3.59: an illustrative metaphor with '
        'arbitrary units that appears in neither Wiles (1995, DOI 10.2307/2118559) nor '
        'Taylor & Wiles (1995, DOI 10.2307/2118560). In the algebra, under Frey\'s '
        'normalization gcd(a,b,c) = 1, 2 | b, and a ≡ -1 (mod 4) for odd prime p ≥ 5, '
        'Taylor–Wiles patching (R_Q = T_Q) introduces auxiliary primes Q_N so deformation '
        'rings and Hecke algebras become free modules of equal rank, forcing the Frey '
        'representation into S_2(Gamma_0(2)), a space of dimension zero.'
    ),
    'act2_deepening': (
        'At the algebraic core, R = T links Galois deformations to modular forms. The '
        'deformation ring R classifies lifts of a residual mod-p Galois representation '
        'over complete local rings, while the Hecke algebra T is generated by the Hecke '
        'operators acting on a space of modular forms. Auxiliary primes Q_N with '
        'prescribed Frobenius congruences balance generators and relations across R_Q and '
        'T_Q in the projective limit. '
        "The p = 3 <-> p = 5 switch is Wiles's own argument (Wiles 1995), handling cases "
        'where the mod-3 representation is reducible. On the modular side, Shimura\'s genus '
        'formula computes dim S_2(Gamma_0(N)) from index mu(N), elliptic counts nu_2(N) '
        'and nu_3(N), and cusp count nu_inf(N): the space vanishes for N = 2 through 10, '
        'reaches 1 at N = 11, and returns to 0 at N = 12, 13, 16, 18, and 25.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Compare Exponents p = 2, 3, 4, and 5): Set Fermat Exponent to '
            'p = 2 for Pythagorean triples (3² + 4² = 5²), p = 3 and p = 4 for classical '
            'descent cases, and p = 5, 7, or 11 for Frey\'s semistable discriminant 2⁻⁸(abc)^(2p).'
        ),
        (
            'Experiment 2 (Composite Power Reductions): Step through p = 6, 8, 9, and 10 '
            'to see each composite exponent reduce via (a^(p/d))^d to d = 4 or an odd prime.'
        ),
        (
            'Experiment 3 (Sweep Modular Level N from 2 to 37): Move Modular Level from '
            'N = 2 (dim S₂ = 0) to N = 11 (first nonzero cusp form, dim S₂ = 1) and N = 12 '
            'or 25 (where non-squarefree cusp counts return dim S₂ to 0).'
        ),
    ],
    'act4_human_ai': (
        'Before machine-checked proof assistants, a hundred-page argument could only be '
        'checked by a small group of specialists over months of refereeing. With Lean 4, a '
        'mathematician can lay out a dependency blueprint while people or AI tools fill in '
        'individual lemmas against the kernel. The README of anthropics/fermats-last-theorem '
        'states that its Lean files were written by AI agents building on human open-source '
        'Lean, checking that the target theorem uses only the three standard Lean axioms and '
        'no sorry. The companion anthropics/formal-math repository includes an eth folder '
        'whose README states a deterministic 2^o(n) algorithm for #3-SAT, which would refute '
        'the Exponential Time Hypothesis, and credits that work to "Claude". The hypothesis '
        'is usually credited to Impagliazzo and Paturi (2001); the sparsification lemma of '
        'Impagliazzo, Paturi & Zane (2001, DOI 10.1006/jcss.2001.1774) is a companion '
        'reduction. This site has not built either repository and does not vouch for '
        'unreviewed claims.'
    ),
    'act4_deepening': (
        'Formalization projects divide work between human blueprint design and automated '
        'tactic search. Human mathematicians choose the definitions, intermediate lemmas, '
        'and reductions that give a development mathematical meaning, while tactic engines '
        'and language models search routine algebraic steps. Within that workflow, the '
        'theorem prover acts as a strict mechanical checker: candidate steps are rejected '
        'unless their terms type-check in the kernel. Because the checker is software too, '
        'the Fermat repository README notes the 2026 kernel soundness fixes and forbids '
        'native_decide. Similar human-and-prover blueprints may help organize parts of the '
        'Langlands program, provided independent readers audit every top-level definition.'
    ),
    'cf_bridge': (
        'This bridge is an analogy and nothing more. In Cystic Fibrosis, deleting '
        'phenylalanine 508 in the CFTR protein impairs domain folding and assembly. '
        'Fiedorczuk & Chen (2022, DOI 10.1126/science.ade2216; PDB 8EIQ) solved cryo-EM '
        'structures of Δ508 CFTR and report that elexacaftor partially rectified '
        'interdomain assembly defects and, combined with a type I corrector, did so '
        'more fully. That resembles a proof step aided by two coordinated supports, but '
        'number theory says nothing about protein folding, and nothing here is medical '
        'advice. Likewise, nonsense variants such as G542X and W1282X halt full-length '
        'CFTR synthesis, where small-molecule folding correctors are not expected to act '
        'without a full-length protein.'
    ),
    'sources': [
        (
            'Series · Reading a machine-checked proof: M.12 (../m12/#reading-proof-m12) is '
            'the hub of a linked series; it explains how such proofs are checked and who '
            'made them possible. The other pages: M.02 (../m02/) and M.06 (../m06/).'
        ),
        (
            "Wiles, A. (1995). Modular elliptic curves and Fermat's Last Theorem. Annals of "
            'Mathematics, 141(3), 443–551. DOI: 10.2307/2118559.'
        ),
        (
            'Taylor, R., & Wiles, A. (1995). Ring-theoretic properties of certain Hecke '
            'algebras. Annals of Mathematics, 141(3), 553–572. DOI: 10.2307/2118560.'
        ),
        (
            'Impagliazzo, R., Paturi, R., & Zane, F. (2001). Which problems have strongly '
            'exponential complexity? Journal of Computer and System Sciences, 63(4), '
            '512–530. DOI: 10.1006/jcss.2001.1774.'
        ),
        (
            "Repository: anthropics/fermats-last-theorem, Fermat's Last Theorem in Lean 4 "
            '(https://github.com/anthropics/fermats-last-theorem). README read 2026-11-14: '
            'states a machine-checked proof across 29,511 theorem pages, partly derived '
            'from ImperialCollegeLondon/FLT (https://github.com/ImperialCollegeLondon/FLT), '
            'flt-regular, and Mathlib; not built or checked by this site.'
        ),
        (
            'Repository: anthropics/formal-math (https://github.com/anthropics/formal-math), '
            'projects zeta23, 3sum-apsp, eth and vp-vnp. README read 2026-11-14 and '
            '2026-11-29: eth states a 2^o(n) #3-SAT algorithm, vp-vnp states VP ≠ VNP, and '
            'the README credits both eth and vp-vnp to "Claude"; not built or checked here. '
            'An earlier unverified RISC-V repository reference was withdrawn on 2026-11-13.'
        ),
        (
            'The mathlib Community (2020), "The Lean mathematical library," CPP 2020, '
            'pp. 367–381, DOI: 10.1145/3372885.3373824.'
        ),
        (
            'Fiedorczuk, K., & Chen, J. (2022). Molecular structures reveal synergistic '
            'rescue of Δ508 CFTR by Trikafta modulators. Science, 378(6617), 284–290. '
            'DOI: 10.1126/science.ade2216.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays '
            'the context of citations and classifies their intent using deep learning '
            '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
            '10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 230" role="img" aria-label="Five-stage '
        'Fermat modularity barrier diagram (illustration, not data)">\n'
        '            <line x1="50" y1="190" x2="640" y2="190" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <polyline points="70,155 190,120 320,95 460,42 590,170" fill="none" '
        'stroke="currentColor" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="5,4"/>\n'
        '            <polyline points="70,155 190,120 320,108 460,115 590,175" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <circle cx="70" cy="155" r="7" fill="var(--tp-prussian)"/><circle cx="190" '
        'cy="120" r="7" fill="var(--tp-prussian)"/>\n'
        '            <circle cx="320" cy="108" r="7" fill="var(--tp-verdigris)"/><circle cx="460" '
        'cy="115" r="8" fill="var(--tp-minium)"/>\n'
        '            <circle cx="590" cy="175" r="7" fill="var(--tp-verdigris)"/>\n'
        '            <text x="410" y="32" font-size="11" fill="var(--tp-minium)">Unbridged '
        'peak: 8.39 (model value)</text>\n'
        '            <text x="395" y="142" font-size="11" fill="var(--tp-prussian)">Bridged '
        'peak: 3.59 (model value)</text>\n'
        '          </svg>'
    ),
    'scite': dict(_SCITE),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a modular elliptic curve torus bridging '
        'to a Galois representation lattice across a potential saddle would look like '
        '(artistic impression, not a formal diagram)'
    ),
    'caption': (
        'Conceptual Vision Plate M.01-V (Imagining What It Would Look Like) · Artistic '
        'geometric metaphor imagining the Taylor-Wiles R = T modularity bridge '
        'connecting an elliptic curve torus to a Galois lattice.'
    ),
}

DISPATCH = {
    'kicker': "FORMAL PROOF DISPATCH · LEAN 4 AND FERMAT'S LAST THEOREM · REPORTED, NOT CHECKED HERE",
    'headline': "A Public Lean 4 Repository States a Complete Formal Proof of Fermat's Last Theorem",
    'body': (
        "Andrew Wiles's paper appeared in the Annals of Mathematics in 1995 (DOI "
        '10.2307/2118559), alongside Taylor and Wiles (DOI 10.2307/2118560). '
        'The repository https://github.com/anthropics/fermats-last-theorem states that it '
        'holds a machine-checked Lean 4 development following Frey, Serre, Ribet, Wiles, '
        'and Taylor-Wiles across 29,511 theorem pages, built partly on the Imperial '
        'College London project led by Kevin Buzzard. This site reports that README '
        'statement; the build remains not verified here.'
    ),
}

META_3D = (
    'Lean 4 Fermat / Taylor–Wiles Modularity Bridge (illustration, not data)',
    'X: 5-Stage Proof Chain (Frey → Level-2 Obstruction) · Z: Modular Level Axis · Y: Illustrative Diagram Height',
)

ES_TRANSLATION = {
    'title_es': (
        'Levantamiento de Modularidad, Barreras de Densidad de Ceros Espectrales y '
        'Esparsificación de #3-SAT'
    ),
    'subtitle_es': (
        'Una lectura del argumento de parchado de Taylor–Wiles detrás del Último Teorema '
        'de Fermat, y de un repositorio público en Lean 4 que afirma formalizar la '
        'demostración, dibujada como paisaje de energía. El paisaje y la comparación '
        'con canales iónicos son una analogía de este folio.'
    ),
    'why_es': (
        'En la metáfora de este folio, el parchado de Taylor–Wiles actúa como un andamio '
        'algebraico temporal sobre una brecha de deformación, mientras la fórmula de '
        'género de Shimura muestra por qué el nivel dos no admite formas cuspidales de '
        'peso dos; las cifras de barrera del diagrama son valores ilustrativos.'
    ),
    'bridge_es': (
        'Es solo una analogía: Fiedorczuk y Chen (2022, DOI 10.1126/science.ade2216; PDB '
        '8EIQ) reportan que elexacaftor corrige parcialmente los defectos de ensamblaje '
        'entre dominios de la CFTR Δ508 y que, combinado con un corrector de tipo I, lo '
        'hace de forma más completa; variantes sin sentido como G542X y W1282X detienen '
        'la proteína completa. La teoría de números no describe el plegamiento proteico '
        'y nada de esto es consejo médico.'
    ),
    'plain_es': (
        'En palabras sencillas, Pierre de Fermat preguntó cuándo dos potencias enteras '
        'positivas pueden sumarse para dar una tercera potencia del mismo grado. Con '
        'cuadrados funciona muchas veces, igual que en el triángulo rectángulo de lados '
        'tres, cuatro y cinco sobre el piso de una cocina. No obstante, la suma de dos '
        'cubos de números enteros positivos nunca da otro cubo, aunque con tres cubos sí '
        'se puede (3³ + 4³ + 5³ = 6³). El teorema trata de aritmética con números '
        'enteros, no de acomodar piezas físicas. Durante más de tres siglos, aquella nota '
        'al margen pareció una curiosidad aislada. Resolverla obligó a tender puentes '
        'entre dos áreas que parecían lejanas: las curvas elípticas y las formas '
        'modulares. Las curvas elípticas también se usan hoy en sistemas extendidos de '
        'criptografía de clave pública. Ese vínculo es solo un objeto matemático '
        'compartido, no una consecuencia práctica. El teorema de Fermat no vuelve seguro '
        'ningún cifrado, pues la criptografía de curvas elípticas depende de supuestos '
        'computacionales distintos que siguen sin demostrarse.'
    ),
    'deep_es': (
        'Los dos deslizadores recorren las reducciones aritméticas reales del problema. '
        'El primero avanza por exponentes enteros de dos a once: en dos aparecen ternas '
        'pitagóricas, la cuarta potencia cae por el descenso infinito de Fermat, el cubo '
        'por el descenso de Euler de 1770 completado con enteros de Eisenstein, los '
        'compuestos seis, ocho, nueve y diez se reducen a cuatro o a un primo menor, y '
        'los primos impares desde cinco permiten la curva semiestable de Frey. El segundo '
        'deslizador varía el nivel modular de dos a treinta y siete con la fórmula de '
        'género de Shimura: la dimensión cuspidal vale cero en el nivel dos y sube a uno '
        'en el nivel once. Las barreras 8.39 y 3.59 son valores ilustrativos ajenos a los '
        'artículos. El repositorio anthropics/fermats-last-theorem reporta 29,511 páginas '
        'en Lean 4, y anthropics/formal-math atribuye a "Claude" un algoritmo 2^o(n) para '
        '#3-SAT en eth junto a vp-vnp; este sitio no ha compilado ninguno.'
    ),
    'act1_title_es': (
        'Acto I — Una nota al margen de Diofanto'
    ),
 'act1_dropcap_es': 'Hacia 1637, Pierre de Fermat anotó en latín al margen de la Arithmetica de Diofanto que ningún cubo ni potencia superior se divide en dos potencias iguales. Afirmó tener una demostración maravillosa que no cabía en el margen. Su hijo Samuel publicó la edición en 1670, y el enunciado resistió más de tres siglos y medio sin demostración general.',
 'act1_body_es': 'El avance llegó al vincular ecuaciones enteras con curvas elípticas y formas modulares. En los 80, Gerhard Frey notó que un contraejemplo en una potencia prima impar definiría una curva elíptica semiestable demasiado inusual para ser modular. Tras la prueba de Ken Ribet de la conjetura épsilon (1986, publicada en 1990), Andrew Wiles trabajó siete años en la modularidad de Taniyama-Shimura para curvas semiestables. Un vacío en 1993 fue corregido por Wiles y Richard Taylor en 1994; ambos artículos salieron en 1995 (Annals of Mathematics, DOI 10.2307/2118559 y DOI 10.2307/2118560). En 2026, https://github.com/anthropics/fermats-last-theorem publicó fuentes Lean 4 (29,511 páginas), usando partes del proyecto del Imperial College London de Kevin Buzzard (https://github.com/ImperialCollegeLondon/FLT). Son declaraciones del repositorio; este sitio no ha compilado ni verificado el código.',
 'act1_stakes_es': 'Verificar por máquina una prueba de más de cien páginas importa porque la revisión humana puede omitir errores sutiles. El anuncio de Wiles en 1993 tuvo un vacío en su límite del sistema de Euler que tomó un año corregir. Lean 4 valida cada paso en un núcleo pequeño sin omitir lemas, pero no decide si el enunciado formal refleja la intención del autor (como advierte el README de Fermat). Comprobar que compila sin vacíos exige correr la compilación, algo no verificado aquí.',
 'pullquote_es': 'Resolver a mano lo que tomó 358 años no fue cuestión de cálculo, sino de hallar el vínculo oculto entre las deformaciones locales de Galois y las formas modulares globales.',
 'act2_analogy_es': 'Para cruzar un desfiladero con piedra tallada, no puedes izar una viga plana sin que se fracture por su peso. En su lugar, usas cimbras de madera temporales que sostienen cada anillo de piedras hasta que la clave central bloquea el arco en compresión. Una vez en equilibrio, retiras las cimbras y el arco se sostiene solo. Aquí termina la analogía: la cimbra soporta gravedad física, mientras que los primos auxiliares de Taylor-Wiles añaden variables algebraicas temporales a los anillos de deformación sin ejercer fuerza física.',
 'act2_plain_primer_es': 'Dos deslizadores interactivos trazan los pasos de esta reducción. El primero, Exponente de Fermat, avanza por potencias enteras del dos al once. En el dos, los cuadrados de triángulos rectángulos encajan; las cuartas potencias caen en el descenso infinito de Fermat, los cubos en el de Euler de 1770 (con enteros de Eisenstein), los compuestos se reducen a un primo menor o a cuatro, y los primos impares desde el cinco permiten la curva semiestable de Frey. El segundo, Nivel Modular, varía la congruencia del dos al treinta y siete y cuenta formas cuspidales de peso dos mediante la fórmula de Shimura: cero en el nivel dos y uno en el nivel once.',
 'act2_intuition_es': 'En teoría de la complejidad, la búsqueda por fuerza bruta en ramas exponenciales se enmarca en la Hipótesis del Tiempo Exponencial para #3-SAT. La Etapa A de este folio presenta los pasos de la prueba como pases con barreras de 8.39 y 3.59: una metáfora ilustrativa con unidades arbitrarias que no aparece en Wiles (1995, DOI 10.2307/2118559) ni en Taylor & Wiles (1995, DOI 10.2307/2118560). En álgebra, bajo la normalización de Frey gcd(a,b,c) = 1, 2 | b, y a ≡ -1 (mod 4) para un primo impar p ≥ 5, el parcheo de Taylor–Wiles (R_Q = T_Q) introduce primos auxiliares Q_N para que los anillos de deformación y las álgebras de Hecke sean módulos libres de rango igual, forzando la representación de Frey hacia S_2(Gamma_0(2)), un espacio de dimensión cero.',
 'act2_deepening_es': 'En el núcleo algebraico, R = T vincula deformaciones de Galois con formas modulares. El anillo de deformación R clasifica elevaciones de una representación de Galois residual mod-p sobre anillos locales completos, mientras que el álgebra de Hecke T se genera con operadores de Hecke sobre formas modulares. Los primos auxiliares Q_N con congruencias de Frobenius prescritas equilibran generadores y relaciones vía R_Q y T_Q en el límite proyectivo. El cambio p = 3 <-> p = 5 es un argumento de Wiles (1995) para casos donde la representación mod-3 es reducible. En el lado modular, la fórmula de Shimura calcula dim S_2(Gamma_0(N)) usando el índice mu(N), conteos elípticos nu_2(N), nu_3(N) y de cúspides nu_inf(N): el espacio es nulo de N = 2 a 10, es 1 en N = 11 y vuelve a 0 en N = 12, 13, 16, 18 y 25.',
 'act4_human_ai_es': 'Antes de los asistentes verificados por computadora, un argumento de cien páginas requería meses de arbitraje por pocos especialistas. Con Lean 4, puedes trazar un plano de dependencias mientras personas o IA completan lemas contra el núcleo (kernel). El README de anthropics/fermats-last-theorem indica que sus archivos fueron escritos por agentes de IA basados en Lean de código abierto, verificando que el teorema use solo los tres axiomas estándar de Lean y ningún sorry. El repositorio anthropics/formal-math incluye una carpeta eth cuyo README menciona un algoritmo determinista 2^o(n) para #3-SAT que refutaría la Hipótesis del Tiempo Exponencial, atribuyendo el trabajo a "Claude". La hipótesis es de Impagliazzo y Paturi (2001); el lema de dispersión de Impagliazzo, Paturi & Zane (2001, DOI 10.1006/jcss.2001.1774) es una reducción complementaria. No hemos construido los repositorios ni respaldamos estas afirmaciones.',
 'act4_deepening_es': 'Los proyectos de formalización dividen el trabajo entre el diseño humano y la búsqueda automatizada de tácticas. Los matemáticos eligen definiciones, lemas y reducciones, mientras que los motores de tácticas y modelos de lenguaje buscan pasos algebraicos rutinarios. El probador de teoremas actúa como verificador mecánico: rechaza pasos a menos que pasen la verificación de tipos (type-check) en el núcleo. Como el verificador es software, el README de Fermat señala correcciones de solidez del núcleo de 2026 y prohíbe usar native_decide. Planos similares entre humanos y probadores podrían organizar partes del programa de Langlands, siempre que auditores independientes revisen cada definición de nivel superior.',
 'disc_body_es': 'Andrew Wiles publicó en Annals of Mathematics en 1995 (DOI 10.2307/2118559), junto con Taylor y Wiles (DOI 10.2307/2118560). El repositorio https://github.com/anthropics/fermats-last-theorem indica tener un desarrollo en Lean 4 verificado por computadora basado en Frey, Serre, Ribet, Wiles y Taylor-Wiles (29,511 páginas de teoremas), apoyado en el proyecto de Kevin Buzzard del Imperial College London. El sitio cita el README; no hemos verificado la compilación.',
 'steps_es': [
     'Etapa 1 (Curva de Frey y Semiestabilidad): Para un primo impar p ≥ 5 con a^p + b^p = c^p primitiva normalizada (2 | b y a ≡ -1 (mod 4)), la curva elíptica semiestable de Frey E/Q tiene un discriminante mínimo Δ_E = 2^(-8)(abc)^(2p). El descenso de Fermat cubre d = 4 y el cúbico clásico p = 3.',
     'Etapa 2 (Reducción de Nivel de Ribet): El teorema de Ribet es condicional: si la representación de Galois mod-p ρ_{E,p} es modular, surge en el nivel N = 2. La modularidad proviene de Wiles y Taylor-Wiles (Etapa 3).',
     'Etapa 3 (Parcheo R_Q = T_Q de Taylor-Wiles): Primos auxiliares Q_N facilitan la comparación entre R y T. El cambio p = 3 <-> p = 5 es un argumento de Wiles (Wiles 1995), no de Taylor-Wiles. Las alturas de barrera 8.39 y 3.59 son valores de modelo ilustrativos, no datos de los artículos.',
     'Etapa 4 (Contradicción de la Forma de Cúspide): Obliga a ρ_{E,p} a entrar en formas de cúspide de peso 2 S_2(Γ_0(2)). La fórmula del género de Shimura indica que dim S_2(Γ_0(2)) = 0 (las formas no nulas inician en N = 11).',
 ],
 'rules_es': [
     'Separa p = 2 (pitagóricos 3^2 + 4^2 = 5^2), d = 4 (descenso de Fermat) y p = 3 (descenso cúbico; 16 no divide a 2^3 si 2 || b) de los primos impares p >= 5 normalizados (gcd(a,b,c)=1, 2 | b, a == -1 (mod 4)), donde la semiestabilidad de la curva de Frey da un discriminante mínimo 2^(-8)(abc)^(2p).',
     'Calcula dim S_2(Gamma_0(N)) con el género de Shimura 1 + mu(N)/12 - nu_2(N)/4 - nu_3(N)/3 - nu_inf(N)/2; da 0 en el nivel de Ribet N = 2 y 1 en N = 11.',
     'Trata s_3 en el límite de dispersión de Impagliazzo-Paturi-Zane 2^(s_3 * n) como constante del peor caso; el umbral aleatorio de 3-SAT alpha_c = 4.26 no influye en la ETH.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Compara exponentes p = 2, 3, 4 y 5): Pon el Exponente de Fermat en p = 2 para ternas pitagóricas (3² + 4² = 5²), p = 3 y 4 para descenso clásico, y p = 5, 7 u 11 para el discriminante semiestable de Frey 2⁻⁸(abc)^(2p).',
     'Experimento 2 (Reducciones de potencia compuesta): Recorre p = 6, 8, 9 y 10 para ver cómo cada exponente compuesto se reduce vía (a^(p/d))^d a d = 4 o a un primo impar.',
     'Experimento 3 (Barre el Nivel Modular N de 2 a 37): Mueve el Nivel Modular de N = 2 (dim S₂ = 0) a N = 11 (primera forma de cúspide no nula, dim S₂ = 1) y a N = 12 o 25 (donde el conteo de cúspides no libres de cuadrados devuelve dim S₂ a 0).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Puente de arco de piedra',
     'analogy_sub': 'Armazones de madera sostienen el anillo hasta que la clave cierra el arco',
     'force_a_title': 'Exponente de Fermat',
     'force_a_sub': 'Separa cuadrados pitagóricos y descenso cúbico de potencias primas ≥ 5',
     'force_b_title': 'Nivel Modular',
     'force_b_sub': 'Cuenta formas de cúspide de peso 2 desde el nivel 2 hasta el 37',
     'threshold_title': 'Obstrucción de cúspides nivel 2',
     'threshold_pass': 'El nivel 2 tiene cero formas de cúspide de peso 2, cerrando la ruta Frey-Ribet',
     'threshold_fail': 'El exponente 2 admite ternas 3-4-5; el nivel 11 admite una forma de cúspide',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.01-A · EXPONENTES 2, 3, 4 Y PRIMOS IMPARES ≥ 5',
     'body': 'Para el exponente 2, 3² + 4² = 5². Fermat usó el descenso infinito para cuartas potencias, y el descenso cúbico de Euler de 1770 (completado con enteros de Eisenstein) cubre p = 3. Con la normalización de Frey gcd(a,b,c) = 1, 2 | b, a ≡ -1 (mod 4), el discriminante mínimo 2⁻⁸(abc)^(2p) requiere p ≥ 5 para que 16 | b^p. Comparar p = 2 con un canal iónico es una analogía imprecisa.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.01-B · ANALOGÍA IMPRECISA Y CORRECCIÓN DE DOS SITIOS',
     'body': 'Fiedorczuk & Chen (2022, DOI 10.1126/science.ade2216; PDB 8EIQ) reportan que el elexacaftor rectificó parcialmente defectos de ensamblaje interdominio en Δ508 CFTR, siendo más efectivo con un corrector tipo I. El folio usa la imagen de dos ayudas trabajando juntas; no hay vínculo matemático entre la teoría de números y el plegamiento de proteínas.',
 },
}
