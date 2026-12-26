#!/usr/bin/env python3
"""Folio M.02 (MATH): Riemann Zeta Zero-Density Estimates and Large Sieve Inequalities."""
from __future__ import annotations

SLUG = 'm02'

PILLAR = 'math'

FOLIO = {
    'folio_id': 'M.02',
    'slug': 'm02',
    'pillar': 'math',
    'category_code': 'M',
    'title': 'Riemann Zeta Zero-Density Estimates and Large Sieve Inequalities',
    'subtitle': (
        'Classical zero-density estimates for the Riemann zeta function, and what a public '
        'Lean 4 repository README states about a recent critical-line result. The comparison '
        "with Markov-chain relaxation is this folio's own analogy."
    ),
    'date_published': '2026-10-24',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.4',
    'status_badge': 'REDATED REV 1.4',
    'primary_kernel': 'tools/folios/math/m02.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'colophon': {
        'identifier': 'M.02 · Analytic Number Theory',
        'kernels': 'Zero-density estimates · Large Sieve · Zeta23 (README statement)',
        'benchmarks': 'Ingham-Huxley Zero-Density N(σ, T) ≪ T^(c(1-σ)+ε), total exponent 3/5 at σ = 3/4',
        'bridge': 'Spectral gap ↔ Markov-chain relaxation (analogy only)',
    },
    'sliders': [
        {
            'label': 'Real Part Threshold in Critical Strip',
            'min': 0.52,
            'max': 0.98,
            'step': 0.01,
            'value': 0.75,
            'unit': 'σ = ',
        },
        {
            'label': 'Dirichlet Window Scale (Logarithmic Height)',
            'min': 4.0,
            'max': 20.0,
            'step': 0.5,
            'value': 10.0,
            'unit': 'ln T = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Dirichlet Polynomial Mollification): A mollifier M(s) is a short Dirichlet '
            'polynomial chosen so that ζ(s)M(s) stays close to 1 away from zeros; it is a standard '
            'tool for studying zeros near the critical line Re(s) = 1/2.'
        ),
        (
            'Stage 2 (Montgomery-Halász Large Sieve): Bounds mean-value L² norms of Dirichlet '
            'polynomials over well-spaced frequencies t_r ∈ [0, T].'
        ),
        (
            'Stage 3 (Zero-Detectors & Huxley-Ingham Exponent): Combines zero-detecting polynomials '
            'with fourth-power moment bounds on Re(s) = 1/2.'
        ),
        (
            'Stage 4 (The Resulting Bound): Zero-density estimates of the form N(σ, T) ≪ '
            'T^(c(1-σ)+ε) limit how many zeros can lie off the critical line. Ingham gives '
            'c = 3/(2-σ) and Huxley gives c = 12/5; at σ = 3/4 both give c = 12/5 and the total '
            "exponent c(1-σ) = 3/5. Comparing this with a spectral gap is the folio's own "
            'analogy.'
        ),
    ],
    'readouts': [
        {
            'label': 'Total Zero-Density Exponent E_IH(σ)',
            'value': '0.6000 (σ = 0.75, Ingham = Huxley; GM 0.5769)',
        },
        {
            'label': 'Main-Term Log-Bound E_IH(σ)·ln T',
            'value': 'E_IH·ln T = 6.000 (GM 5.769 at ln T = 10.0, main term)',
        },
        {
            'label': 'Zeta23 Statement in formal-math (Fixed Text)',
            'value': 'Fixed Text · Stated by anthropics/formal-math README (not built here)',
        },
        {
            'label': 'Cheeger Inequality Bound (Fixed Text)',
            'value': 'Fixed Text · h_G² / 2 ≤ λ_2 ≤ 2 h_G (classical; analogy only)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE M.02-A · WHAT THE REPOSITORY STATES',
        'body': (
            'The README of anthropics/formal-math lists a Zeta23 project whose statement '
            'is that more than two thirds of the zeros of the Riemann zeta function are '
            'simple and on the critical line (Alpöge–Furman, arXiv:2608.13637). This '
            'site has not built it and does not check the mathematics. The same project '
            'contains zeta23/Challenge/XiPrime.lean, whose header describes it as a '
            'challenge about the zeros of ξ′ (the derivative of the completed zeta '
            'function); this folio does not use it, and its proof status was not checked here.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.02-B · A LOOSE ANALOGY WITH MARKOV CHAINS',
        'body': (
            'For a reversible continuous-time Markov chain, the relaxation time is the '
            'reciprocal of the spectral gap, τ = 1/λ_2. The folio places this picture '
            'beside zero-density bounds only as an analogy: no mathematics passes '
            'between the zeros of zeta and the gating of an ion channel.'
        ),
    },
    'skill': {
        'filename': 'zeta-spectral-zero-density-SKILL.md',
        'name': 'zeta-spectral-zero-density',
        'description': (
            'AI-agnostic analytic number theory and spectral gap skill for Riemann '
            'zeta zero-density bounds N(sigma, T), large sieve inequalities, and '
            'Cheeger-Fiedler mixing times.'
        ),
        'rules': [
            (
                'Quote zero-density exponents N(sigma, T) <= T^(c(1-sigma) + eps) with their sources: '
                'Ingham c = 3/(2-sigma) and Huxley c = 12/5 (both give total exponent 3/5 at '
                'sigma = 3/4), and Guth-Maynard c = 30/13.'
            ),
            (
                'State the Cheeger-Fiedler inequalities h_G^2 / 2 <= lambda_2 <= 2 h_G as '
                'classical results, and say when a Markov-chain picture is only an analogy.'
            ),
            (
                'When citing a Lean 4 repository, report what its README states and whether '
                'you built it; do not assert that it is free of sorry unless you checked.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.4',
            'date': '2026-11-14',
            'summary': (
                'REV 1.4 (Redated 2026-11-14): Grounding revision. Earlier editions '
                "said in the site's own voice that a Lean 4 file Challenge/XiPrime.lean "
                "had 'zero sorryAx', and attributed zero-density estimates to the Zeta23 "
                'project. That file (zeta23/Challenge/XiPrime.lean) concerns the zeros of ξ′, '
                'not zero-density estimates, and its sorry status was not checked here; the '
                'README describes Zeta23 as a statement about zeros that are simple '
                'and on the critical line (Alpöge–Furman, arXiv:2608.13637), which this '
                'site reports without checking. The Ingham reference now has its correct '
                'DOI and pages, the unrelated DOIs attached to the Montgomery-Odlyzko '
                'sentence and to the Cheeger-Fiedler comparison are removed, and the '
                'Cystic Fibrosis section is shortened to a labeled analogy. The opening '
                'scene and the encryption claims are replaced by a plain account of '
                'Riemann (1859).'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and the Scite index on 2026-11-14 '
                '(Huxley, Conrey, Guth-Maynard, mathlib); the Guth-Maynard 30/13 exponent, '
                "the Huxley exponent and Ingham's exponent were checked with Scite "
                'check_claim. Guth-Maynard (DOI 10.4007/annals.2026.203.2.6) and the '
                'correct Ingham DOI were added to the source list.'
            ),
        },
        {
            'edition': 'REV 1.3',
            'date': '2026-11-06',
            'summary': (
                'REV 1.3 (Redated 2026-11-06): Added the Guth-Maynard (30/13)(1-sigma) '
                'zero-density bound (total exponent 15/26 = 0.5769 at sigma = 3/4, below '
                "0.600) and a reference to OpenAI's openai/math repository. (REV 1.4: "
                "the '1.0400x Markovian spectral relaxation speedup' and the '722 -> 719 "
                "sign-parity' account have no source and are withdrawn.)"
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Gemma 4 31B + Ornith 1.5 '
                '35B): Verified Guth-Maynard 30/13 exponent at sigma = 3/4. (REV 1.4: the '
                "'quarantine of 3 sign-flip lemmas' wording is withdrawn; it has no "
                'source.)'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-02',
            'summary': (
                'REV 1.2 (Redated 2026-11-02): Re-verified Ingham-Huxley zero-density '
                'crossover (sigma = 3/4, c = 0.600), Conrey critical-line mollifier (> '
                '2/5 zeros on Re(s) = 1/2, DOI 10.1515/crll.1989.399.1), and '
                'Challenge/XiPrime.lean spectral bounds with 4-Seat Frontier Council '
                'review.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'Ingham-Huxley crossover at sigma = 3/4 (c = 0.600) and zero sorryAx '
                "contamination in Challenge/XiPrime.lean. (REV 1.4: the 'zero sorryAx' "
                'wording is withdrawn; the file exists as zeta23/Challenge/XiPrime.lean, '
                'but this site ran no such check.)'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-01',
            'summary': (
                'REV 1.1 (Redated 2026-11-01): Added Challenge/XiPrime.lean spectral '
                'barrier trace and Cheeger-Fiedler Markovian mixing bridge. (REV 1.4: '
                'withdrawn as a zero-density trace; XiPrime.lean concerns the zeros of ξ′.)'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'Ingham-Huxley crossover at σ = 3/4 where both exponents equal 6/5 · (1 - '
                'σ). (REV 1.4: the exponents at that point are 12/5 · (1 - σ) and '
                '3/(2-σ) · (1 - σ), both 3/5 at σ = 3/4; the 6/5 wording was wrong.)'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-24',
            'summary': (
                'REV 1.0 (Published 2026-10-24): Initial formal-math Zeta23 '
                'zero-density monograph.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'Montgomery-Halász large sieve orthogonality constants. (REV 1.4: this '
                "'verified' wording is withdrawn.)"
            ),
        },
    ],
    'governing_law': 'Zero-density estimates · Large Sieve · Zeta23 (README statement)',
    'governing_law_latex': (
        r"N(\sigma, T) \ll T^{c(1-\sigma)+\varepsilon}, \\ "
        r"c_{\mathrm{Huxley}} = \frac{12}{5}, \quad c_{\mathrm{GM}} = \frac{30}{13}"
    ),
    'volume': 1,
    'volume_code': 'VOL. 01',
    'reading_time': '11 MIN READ',
    'word_count': '2,750 WORDS',
    'scite': {
        'doi': '10.1515/crll.1989.399.1',
        'fetched_on': '2026-12-22',
        'citing_publications': 324,
        'total_smart_citations': 16,
        'supporting': 1,
        'mentioning': 15,
        'contrasting': 0,
        'unclassified': 0,
        'retracted': False,
        'summary': (
            'Scite index entry for Conrey 1989 (DOI 10.1515/crll.1989.399.1), checked '
            '2026-12-22 [observed: Scite ML citation classification, accessed 2026-12-22]: '
            '324 citing publications and 16 classified citation statements (1 supporting, '
            '15 mentioning, 0 contrasting) and no retraction notice. These counts describe '
            'that one paper, not this folio.'
        ),
    },
}

LONGFORM_DATA = {
    'reading_time': '11 MIN READ',
    'act1_title': (
        "Act I — Riemann's eight pages on the primes"
    ),
    'act1_dropcap': (
        'In 1859, upon his election to the Berlin Academy of Sciences, Bernhard Riemann '
        'submitted an eight-page memoir on how many primes fall below a given magnitude. '
        'It was his only published paper on number theory. In those brief pages, Riemann '
        'extended the zeta function across the complex plane and tied the distribution of '
        'the primes to the places where that function vanishes. Halfway through, he '
        'remarked that it is very likely all the non-trivial zeros lie along one central '
        'vertical line at real part one-half. He set the remark aside after a few '
        'attempts, since his immediate prime-counting formula did not depend on it. That '
        'statement is now called the Riemann Hypothesis, and it stood unproved for more '
        'than sixteen decades. In November 2026 a Lean proof was released, and the Lean '
        'FRO and the Mathlib Initiative stated that they have full confidence it is '
        'correct; our companion essay M.12 reports what was checked and by whom. Long '
        'before that, mathematicians had learned to bound how many stray zeros could lie '
        'off that central line.'
    ),
    'act1_plain_bridge': (
        'In plain words, Riemann asked how the primes are spread along the number line. '
        'Primes like two, three, five, and seven build every integer. At first glance '
        'they look scattered at random, yet counting them tracks the places where '
        "Riemann's extended zeta function drops to zero. Riemann conjectured that every "
        'non-trivial zero shares one line. For more than a century and a half that '
        'conjecture stood open. Even without settling it, zero-density estimates cap how '
        'many stray zeros might drift off that central line across long stretches of '
        'numbers. Recent machine-checked announcements, including the November 2026 Lean '
        'proof, are examined in our companion hub essay. Prime numbers also underpin '
        'modern public-key cryptography, though this folio makes no claim that any '
        'result here makes a code safe or unsafe. A zero-density bound is a '
        'tool for counting primes, not a verdict on digital security.'
    ),
    'act1_body': (
        'Long before any proof was announced, Albert Ingham, Hugh Montgomery, '
        'and Martin Huxley derived zero-density estimates of the form '
        'N(sigma, T) <= T^(c(1-sigma) + eps) bounding zeros off the critical line '
        '(Ingham 1940, DOI 10.1093/qmath/os-11.1.201; Huxley 1972, '
        'DOI 10.1007/BF01418933). Conrey showed that more than two-fifths of the zeros '
        'lie on the critical line Re(s) = 1/2 (DOI 10.1515/crll.1989.399.1). The '
        'Alpöge–Furman abstract (arXiv:2608.13637) names 5/12 as the previous record; '
        "intermediate steps between Conrey's bound and 5/12 are not covered or verified "
        'here. Guth and Maynard recently gave large-value bounds for Dirichlet '
        'polynomials with smaller exponent 30/13 in place of 12/5 (arXiv:2405.20552, '
        'DOI 10.4007/annals.2026.203.2.6; this folio does not state the range of sigma '
        'where it applies). The anthropics/formal-math README lists a Lean 4 project, '
        'zeta23, whose stated result is that more than two thirds of the zeros are simple '
        'and on the critical line (Alpöge and Furman, arXiv:2608.13637). Its arXiv '
        'comments say: "Proof discovered autonomously by Claude (Anthropic); verified and '
        'communicated by the listed authors." This site has not built that project and '
        'does not check the mathematics.'
    ),
    'act1_stakes': (
        'Long analytic arguments can span dozens of dense pages. A small slip in an '
        'exponent or remainder term is easy to miss. Proof assistants such as Lean 4 '
        'check each step against a small kernel, though this site reports repository '
        'READMEs without building them. Even when code compiles, people still have to '
        'read the theorem statement and judge its assumptions.'
    ),
    'pullquote': (
        'Even without proving that off-line zeros cannot exist, bounding how many there can '
        'be is enough for many results about the primes.'
    ),
    'pullquote_cite': (
        'Editorial Synthesis · Zero-Density Estimates from Ingham (1940) to '
        'Guth–Maynard (2024)'
    ),
    'chronology': [
        (
            '1859',
            'Bernhard Riemann',
            'Connects prime distribution pi(x) to the complex zeros of the analytic '
            'continuation of zeta(s).',
        ),
        (
            '1940',
            'Albert E. Ingham',
            'Establishes the zero-density bound N(sigma, T) <= T^(3(1-sigma)/(2-sigma) + eps) '
            '(DOI 10.1093/qmath/os-11.1.201).',
        ),
        (
            '1971–1972',
            'Martin Huxley',
            'Establishes N(sigma, T) <= T^(12(1-sigma)/5 + eps), the bound that is smaller than '
            "Ingham's for sigma > 3/4 (DOI 10.1007/BF01418933).",
        ),
        (
            '2024',
            'Guth & Maynard',
            'Derive new large value estimates for Dirichlet polynomials and, as a '
            'consequence, N(sigma, T) <= T^(30(1-sigma)/13 + o(1)) (arXiv:2405.20552).',
        ),
        (
            '2026',
            'anthropics/formal-math README',
            'Lists a Lean 4 project, zeta23, for the Alpöge–Furman critical-line result '
            '(arXiv:2608.13637); not built or checked by this site.',
        ),
    ],
    'act2_analogy': (
        'In a crowded concert hall where hundreds of singers hum independent pitches, '
        'unsynchronized voices cancel one another into a low murmur. Producing a sharp '
        'acoustic spike at one pitch requires many voices to align in phase at once, '
        'which drains energy that could reinforce other pitches across the room. Where '
        'the analogy stops: room sound adds linearly in air, whereas Dirichlet '
        'polynomials couple prime frequencies logarithmically across the complex strip.'
    ),
    'act2_plain_primer': (
        'Two sliders in Act III trace these published zero-density estimates. Real Part '
        'Threshold moves across the critical strip from near one-half toward one, '
        'comparing the classical Ingham and Huxley exponent envelope against the newer '
        'Guth–Maynard slope. Dirichlet Window Scale stretches the logarithmic height '
        'window and multiplies that exponent to show the main-term log-bound, omitting '
        'sub-polynomial remainder terms that might matter at small heights. The remaining '
        'two readout cards stay fixed text: one notes the unchecked repository README '
        'statement, and the other states the classical Cheeger inequality as a loose analogy.'
    ),
    'distill_diagram': {
        'analogy_title': 'Concert Hall Acoustic Choir',
        'analogy_sub': 'Destructive interference cancels random hums into quiet murmurs',
        'force_a_title': 'Critical Strip Coordinate (sigma)',
        'force_a_sub': 'Distance from critical line Re(s) = 1/2 toward the unit boundary',
        'force_b_title': 'Dirichlet Window Scale (ln T)',
        'force_b_sub': 'Logarithmic height window scaling the main-term exponent bound',
        'threshold_title': 'Huxley-Ingham Crossover Barrier (sigma = 3/4)',
        'threshold_pass': 'Zero-density bound N(sigma, T) <= T^(c(1-sigma) + eps) (Ingham, Huxley)',
        'threshold_fail': 'More zeros off the critical line than the bound allows',
    },
    'act2_intuition': (
        'View a Dirichlet polynomial sum a_n n^(-sigma - it) as rotating phasors in the '
        'complex plane, each spinning at angular frequency log(n). At most heights, these '
        'vectors cancel out and keep the sum modest. For zeta(s) to vanish far off the '
        'critical line (say at sigma = 0.80), many prime frequencies must align in phase '
        'together. The Montgomery–Halász large sieve treats well-spaced heights like '
        'nearly orthogonal Hilbert-space vectors: concentrating L^2 energy at height t_1 '
        "leaves less room elsewhere. At sigma = 3/4, Ingham's bound "
        "(DOI 10.1093/qmath/os-11.1.201) and Huxley's bound (DOI 10.1007/BF01418933) meet "
        "at 3(0.25)/1.25 = 12(0.25)/5 = 0.6000. Ingham's bound is smaller below 3/4, and "
        "Huxley's is smaller above it."
    ),
    'act2_deepening': (
        'Coupling the abscissa sigma to the logarithmic height window ln T turns zero '
        'counting into spectral mean-value control. Analytic number theorists choose '
        'short Dirichlet mollifiers M(s) so zeta(s) M(s) stays near one at most heights. '
        'Where zeta(s) vanishes, that product departs from one, turning root detection '
        "into an L^2 energy concentration problem. By Halász's lemma, summing over "
        'well-spaced heights t_r is bounded by an operator matrix whose off-diagonal '
        'entries decay like 1 / |t_r - t_s|. Near sigma = 1/2, bounds rely on fourth-power '
        'moments; past sigma = 3/4, the Huxley and Guth–Maynard slopes fall linearly. '
        'These estimates limit how many zeros can lie off the critical line without '
        'ruling them out.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Trace the 4-Stage Mollifier & Sieve Pipeline): Step through Stages '
            '1 -> 4 above to see how Dirichlet mollification M(s), Large Sieve L^2 '
            'orthogonality, and Huxley-Ingham zero-detectors lead to a zero-density bound.'
        ),
        (
            'Experiment 2 (Inspect the sigma = 3/4 Crossover): Observe in the SVG '
            "diagram below how Ingham's hyperbolic curve (1/2 < sigma <= 3/4) meets "
            "Huxley's steeper linear bound at sigma = 0.75 (E_IH = 0.6000), while the "
            'first readout card compares Guth–Maynard 0.5769.'
        ),
        (
            'Experiment 3 (Scale the Main-Term Log-Bound & Separate Fixed Text): Sweep ln T '
            'from 4.0 to 20.0 to watch E_IH(σ)·ln T and GM·ln T scale linearly in the second '
            'readout card, while cards three and four remain labeled Fixed Text.'
        ),
    ],
    'act4_human_ai': (
        "Analytic number theory involves a lot of 'epsilon-delta bookkeeping', where a "
        'slip in a constant can be hard to find. Lean 4 formalization is one response: a '
        'proof assistant checks each step. The README of anthropics/formal-math '
        '(https://github.com/anthropics/formal-math) lists a zeta23 project, and whether '
        'it builds is something this site has not checked. Mathlib '
        '(DOI 10.1145/3372885.3373824) is the community library that Lean projects like '
        'this build on. Nothing in this folio shows that AI systems speed up work on '
        'zero-density estimates.'
    ),
    'act4_deepening': (
        'Translating contour shifts and mollifier bounds into Lean 4 would require '
        'decomposing long analytic arguments into modular lemmas checked step by step. '
        'One plausible division of labor is that human researchers choose contour paths, '
        'mollifier weights, and energy partitions while automated tactics handle routine '
        'inequalities. That remains a possibility, not a description of any project '
        'verified on this page. Guth and Maynard lowered the classical exponent near '
        'sigma = 3/4 on paper; whether formalization or AI search will help with future '
        'zero-density estimates is not something this folio can say.'
    ),
    'cf_bridge': (
        'This bridge is an analogy the folio draws and nothing more. A Markov model of '
        'an ion channel moving between closed and open states has a relaxation time set by '
        'the spectral gap of its generator, and the folio places that picture beside '
        'zero-density bounds. Number theory says nothing about a real CFTR channel or about '
        'any drug, and nothing here is medical advice.'
    ),
    'sources': [
        (
            'Series · Reading a machine-checked proof: M.12 (../m12/#reading-proof-m12) is '
            'the hub of a linked series; it explains how such proofs are checked and who '
            'made them possible. The other pages: M.01 (../m01/) and M.06 (../m06/).'
        ),
        (
            'Riemann, B. (1859). Über die Anzahl der Primzahlen unter einer gegebenen Grösse. '
            'Monatsberichte der Berliner Akademie.'
        ),
        (
            'Ingham, A. E. (1940). On the estimation of N(σ, T). Quarterly Journal of '
            'Mathematics, os-11(1), 201–202. DOI: 10.1093/qmath/os-11.1.201.'
        ),
        (
            'Huxley, M. N. (1972). On the difference between consecutive primes. Inventiones '
            'Mathematicae, 15(2), 164–170. DOI: 10.1007/BF01418933.'
        ),
        (
            'Conrey, J. B. (1989). More than two fifths of the zeros of the Riemann zeta function '
            'are on the critical line. J. Reine Angew. Math., 399, 1–26. DOI: '
            '10.1515/crll.1989.399.1.'
        ),
        (
            'Guth, L., & Maynard, J. (2026). New large value estimates for Dirichlet polynomials. '
            'Annals of Mathematics, 203(2). DOI: 10.4007/annals.2026.203.2.6; arXiv:2405.20552.'
        ),
        (
            'Alpöge, L., & Furman, R. (2026). More than two thirds of the zeta zeros are simple '
            'and on the critical line. arXiv:2608.13637 (arXiv comments: "Proof discovered '
            'autonomously by Claude (Anthropic); verified and communicated by the listed '
            'authors."). Listed as the zeta23 project in '
            'anthropics/formal-math (https://github.com/anthropics/formal-math); README read '
            '2026-11-14. Not built or checked by this site. The project also contains '
            'zeta23/Challenge/XiPrime.lean (zeros of ξ′), which this folio does not rely on.'
        ),
        (
            'Repository: openai/math (https://github.com/openai/math), cited in an earlier edition '
            'for a zero-free region result. Its README, read 2026-11-29, mentions "the Re(s) > '
            '11/12 zero-free region for the Riemann zeta function". A fixed zero-free region of '
            'that kind would be an extraordinary claim; this site has not checked it.'
        ),
        (
            'The mathlib Community (2020), "The Lean mathematical library," CPP 2020, '
            'pp. 367–381, DOI: 10.1145/3372885.3373824.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
            'context of citations and classifies their intent using deep learning '
            '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
            '10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Ingham-Huxley '
        'zero-density exponent crossover at sigma = 3/4 (illustration, not to scale)">\n'
        '            <text x="70" y="18" font-size="10" fill="currentColor" '
        'fill-opacity="0.7">Illustration, not to scale</text>\n'
        '            <line x1="60" y1="185" x2="620" y2="185" stroke="currentColor" '
        'stroke-opacity="0.35"/>\n'
        '            <line x1="60" y1="25" x2="60" y2="185" stroke="currentColor" '
        'stroke-opacity="0.35"/>\n'
        '            <line x1="340" y1="25" x2="340" y2="185" stroke="var(--tp-minium)" '
        'stroke-dasharray="4,4" stroke-width="1.5"/>\n'
        '            <path d="M 60 35 Q 200 72 340 105 L 620 185" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <circle cx="60" cy="35" r="6" fill="var(--tp-prussian)"/>\n'
        '            <circle cx="340" cy="105" r="7" fill="var(--tp-minium)"/>\n'
        '            <circle cx="620" cy="185" r="6" fill="var(--tp-verdigris)"/>\n'
        '            <text x="50" y="205" font-size="11" fill="currentColor">σ = 0.50 (Critical '
        'Line)</text>\n'
        '            <text x="278" y="205" font-size="11" fill="var(--tp-minium)">σ = 0.75 '
        '(Crossover E_IH=0.60)</text>\n'
        '            <text x="668" text-anchor="end" y="205" font-size="11" fill="currentColor">σ = 1.00 (Prime '
        'Number Thm)</text>\n'
        '            <text x="110" y="62" font-size="11" fill="var(--tp-prussian)">Ingham: '
        '3(1-σ)/(2-σ)</text>\n'
        '            <text x="415" y="132" font-size="11" fill="var(--tp-verdigris)">Huxley: '
        '12(1-σ)/5</text>\n'
        '          </svg>'
    ),
    'scite': {
        'doi': '10.1515/crll.1989.399.1',
        'fetched_on': '2026-12-22',
        'citing_publications': 324,
        'total_smart_citations': 16,
        'supporting': 1,
        'mentioning': 15,
        'contrasting': 0,
        'unclassified': 0,
        'retracted': False,
        'summary': (
            'Scite index entry for Conrey 1989 (DOI 10.1515/crll.1989.399.1), checked '
            '2026-12-22 [observed: Scite ML citation classification, accessed 2026-12-22]: '
            '324 citing publications and 16 classified citation statements (1 supporting, '
            '15 mentioning, 0 contrasting) and no retraction notice. These counts describe '
            'that one paper, not this folio.'
        ),
    },
    'word_count': '2,750 WORDS',
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a 3D analytic landscape of harmonic poles and '
        'zero-free critical strip valleys over the complex plane would look like (artistic '
        'impression, not a formal plot)'
    ),
    'caption': (
        'Conceptual Vision Plate M.02-V (Imagining What It Would Look Like) · Artistic '
        'geometric landscape imagining harmonic pole peaks and zero-free critical strip '
        'valleys across the complex plane.'
    ),
}

DISPATCH = {
    'kicker': 'ZERO-DENSITY ESTIMATES · A LEAN 4 REPOSITORY STATEMENT, REPORTED NOT CHECKED HERE',
    'headline': (
        "Huxley's Zero-Density Bound, Conrey's Critical-Line Result and a Lean 4 Repository "
        'Statement'
    ),
    'body': (
        "Martin Huxley's zero-density estimate N(sigma, T) <= T^(12(1-sigma)/5 + eps) "
        "(Invent. Math. DOI 10.1007/BF01418933) and J. B. Conrey's result that more than 2/5 "
        'of the zeros of zeta lie on Re(s) = 1/2 (J. Reine Angew. Math. DOI '
        '10.1515/crll.1989.399.1) are classical. The README of anthropics/formal-math also '
        'lists a Lean 4 project, zeta23, for a more recent critical-line result. This site '
        'reports that statement and has not built the project or checked the mathematics.'
    ),
}

META_3D = (
    'Riemann Critical-Line Zero-Density Canyon (illustration, not data)',
    'X: Real Part σ - 1/2 · Z: Imaginary Height t · Y: Log-Modulus |ξ(s)| & Zero-Density Cliffs',
)

ES_TRANSLATION = {
    'title_es': (
        'Estimaciones de Densidad de Ceros de la Función Zeta de Riemann y Desigualdades de '
        'Gran Criba'
    ),
    'subtitle_es': (
        'Estimaciones clásicas de densidad de ceros de la función zeta de Riemann y lo que '
        'afirma el README de un repositorio público en Lean 4 sobre un resultado reciente '
        'en la recta crítica. La comparación con la relajación de cadenas de Markov es una '
        'analogía de este folio.'
    ),
    'why_es': (
        'La Gran Criba de Montgomery–Halász trata las frecuencias como vectores casi '
        'ortogonales: si una señal concentra demasiada energía en una frecuencia, no puede '
        'acumularla simultáneamente en todas las demás.'
    ),
    'bridge_es': (
        'Es solo una analogía de este folio: en un modelo de Markov de un canal iónico entre '
        'estados cerrado y abierto, el tiempo de relajación depende de la brecha espectral '
        'del generador. La teoría de números no dice nada sobre un canal CFTR real ni sobre '
        'ningún medicamento, y nada de esto es consejo médico.'
    ),
    'plain_es': (
        'En palabras sencillas, Bernhard Riemann se preguntó cómo están distribuidos los '
        'números primos a lo largo de la recta numérica. Los primos, como dos, tres, cinco '
        'y siete, construyen todos los números enteros mediante la multiplicación. A simple '
        'vista parecen esparcidos al azar, pero contarlos sigue de cerca dónde se anula la '
        'función zeta. La Hipótesis de Riemann conjetura que todos los ceros no triviales '
        'caen sobre una misma recta central, y estuvo abierta más de siglo y medio. Aun '
        'sin resolver esa conjetura, las estimaciones de densidad limitan cuántos ceros '
        'podrían alejarse de esa recta. Esos límites bastan para acotar la distancia entre '
        'primos consecutivos en tramos largos. Los anuncios recientes verificados por '
        'computadora, incluida la demostración en Lean de noviembre de 2026, se examinan '
        'con cautela en el ensayo central de esta serie. Los primos también sostienen la '
        'criptografía de clave pública, pero ningún resultado tratado aquí vuelve seguro o '
        'inseguro ningún cifrado.'
    ),
    'deep_es': (
        'Los dos deslizadores vinculan la abscisa real sigma con la ventana logarítmica ln T. '
        'En sigma igual a tres cuartos, las cotas de Ingham y de Huxley coinciden en el '
        'exponente 0.6000, frente a 0.5769 de Guth y Maynard, mientras el producto por ln T '
        'muestra la cota logarítmica principal sin descartar ceros fuera de la recta. El '
        'README de anthropics/formal-math lista un proyecto en Lean 4 no compilado aquí; '
        'según los comentarios en arXiv de Alpöge y Furman (arXiv:2608.13637), Claude '
        '(Anthropic) descubrió la prueba de forma autónoma y los autores la verificaron.'
    ),
    'act1_title_es': (
        'Acto I — Las ocho páginas de Riemann sobre los primos'
    ),
    'act1_dropcap_es': (
        'En 1859, al ingresar como miembro correspondiente de la Academia de Ciencias de '
        'Berlín, Bernhard Riemann presentó una memoria de ocho páginas sobre cuántos '
        'números primos hay por debajo de una magnitud dada. Fue su único artículo '
        'publicado sobre teoría de números. En esas breves páginas, Riemann extendió la '
        'función zeta al plano complejo y vinculó la distribución de los primos con los '
        'puntos donde dicha función se anula. A mitad del texto observó que es muy probable '
        'que todos los ceros no triviales caigan sobre una sola recta vertical central, con '
        'parte real igual a un medio. Dejó la observación de lado tras algunos intentos '
        'porque su cálculo inmediato no dependía de ella. Ese enunciado se conoce hoy como '
        'la Hipótesis de Riemann, y pasó más de dieciséis décadas sin demostración. En '
        'noviembre de 2026 se publicó una demostración en Lean, y el Lean FRO y la Mathlib '
        'Initiative declararon que tienen plena confianza en que es correcta; nuestro '
        'ensayo M.12 cuenta qué se revisó y quién lo hizo. Mucho antes, los matemáticos ya '
        'habían aprendido a limitar cuántos ceros podrían apartarse de esa recta.'
    ),
    'act1_body_es': (
        'Mucho antes de que se anunciara una demostración, Albert Ingham, Hugh Montgomery '
        'y Martin Huxley establecieron estimaciones de densidad de ceros de la forma '
        'N(sigma, T) <= T^(c(1-sigma) + eps) fuera de la recta crítica (Ingham 1940, '
        'DOI 10.1093/qmath/os-11.1.201; Huxley 1972, DOI 10.1007/BF01418933). Conrey '
        'mostró que más de dos quintas partes de los ceros caen en Re(s) = 1/2 '
        '(DOI 10.1515/crll.1989.399.1). El resumen de Alpöge–Furman (arXiv:2608.13637) '
        'menciona 5/12 como récord previo; los pasos intermedios no se cubren ni verifican '
        'aquí. Guth y Maynard obtuvieron estimaciones para polinomios de Dirichlet con el '
        'exponente menor 30/13 en lugar de 12/5 (arXiv:2405.20552, '
        'DOI 10.4007/annals.2026.203.2.6; el folio no indica el rango de sigma). El README '
        'de anthropics/formal-math lista un proyecto Lean 4, zeta23, para el resultado de '
        'más de dos tercios de ceros simples en la recta crítica (Alpöge y Furman, '
        'arXiv:2608.13637), cuyos comentarios dicen: "Proof discovered autonomously by '
        'Claude (Anthropic); verified and communicated by the listed authors". Este sitio '
        'no ha compilado ese proyecto ni revisado la matemática.'
    ),
    'act1_stakes_es': (
        'Un argumento analítico puede ocupar decenas de páginas densas. Un desliz en un '
        'exponente o en un término residual es difícil de advertir a simple vista. Lean 4 '
        'revisa cada paso frente a un núcleo pequeño, aunque este sitio solo reporta lo que '
        'dicen los README sin haberlos compilado. Aun cuando un código compila, las personas '
        'deben leer el enunciado formal y juzgar sus supuestos.'
    ),
    'pullquote_es': (
        'Incluso sin probar que los ceros fuera de la línea no pueden existir, limitar '
        'cuántos puede haber es suficiente para muchos resultados sobre los primos.'
    ),
    'act2_analogy_es': (
        'En una sala de conciertos donde cientos de coristas entonan alturas independientes, '
        'las voces desfasadas se cancelan entre sí en un murmullo bajo. Producir un pico '
        'sonoro agudo exige que muchas voces coincidan en fase al mismo tiempo, lo que '
        'consume energía que ya no puede reforzar otras alturas. Dónde termina la analogía: '
        'el sonido en aire se suma linealmente, mientras que los polinomios de Dirichlet '
        'acoplan frecuencias primas de forma logarítmica en el plano complejo.'
    ),
    'act2_plain_primer_es': (
        'Dos deslizadores en el Acto III recorren estas estimaciones publicadas de densidad '
        'de ceros. Umbral de Parte Real avanza por la franja crítica desde cerca de un medio '
        'hasta uno, comparando la envolvente clásica de Ingham y Huxley frente a la '
        'pendiente de Guth y Maynard. Escala de Ventana de Dirichlet amplía la ventana '
        'logarítmica de altura y multiplica ese exponente para mostrar la cota logarítmica '
        'principal, omitiendo restos subpolinomiales. Las otras dos tarjetas permanecen como '
        'texto fijo: una reporta el README no compilado aquí y la otra cita la desigualdad '
        'clásica de Cheeger solo como analogía.'
    ),
    'act2_intuition_es': (
        'Una suma de Dirichlet a_n n^(-sigma - it) actúa como fasores rotatorios en el plano '
        'complejo con frecuencia angular log(n). En la mayoría de las alturas estos vectores '
        'se cancelan y mantienen la suma acotada. Para que zeta(s) se anule lejos de la '
        'recta crítica (por ejemplo en sigma = 0.80), muchas frecuencias primas deben '
        'alinearse en fase a la vez. La gran criba de Montgomery–Halász trata alturas bien '
        'espaciadas como vectores casi ortogonales: concentrar energía L^2 en t_1 deja menos '
        'margen en otras alturas. En sigma = 3/4, las cotas de Ingham '
        '(DOI 10.1093/qmath/os-11.1.201) y de Huxley (DOI 10.1007/BF01418933) coinciden en '
        '3(0.25)/1.25 = 12(0.25)/5 = 0.6000; Ingham domina debajo de 3/4 y Huxley arriba.'
    ),
    'act2_deepening_es': (
        'Acoplar la abscisa sigma con la ventana logarítmica ln T convierte el conteo de '
        'ceros en un control espectral de valor medio. Se eligen molificadores cortos de '
        'Dirichlet M(s) para que zeta(s) M(s) permanezca cerca de uno en casi toda altura. '
        'Donde ocurre un cero, el producto se aparta de uno y transforma la detección en un '
        'problema de concentración de energía L^2. Por el lema de Halász, la suma sobre '
        'alturas bien espaciadas t_r queda acotada por una matriz cuyas entradas fuera de la '
        'diagonal decaen como 1 / |t_r - t_s|. Cerca de un medio se usan momentos de cuarto '
        'orden; pasado tres cuartos, las pendientes de Huxley y de Guth–Maynard caen '
        'linealmente sin descartar por completo ceros fuera de la recta.'
    ),
    'act4_human_ai_es': (
        "La teoría analítica de números implica mucha 'contabilidad de épsilon-delta', donde "
        'un error en una constante puede ser difícil de encontrar. La formalización en Lean 4 '
        'es una respuesta: un asistente verifica cada paso. El README de '
        'anthropics/formal-math (https://github.com/anthropics/formal-math) enumera un '
        'proyecto zeta23, y este sitio no ha verificado si compila. Mathlib '
        '(DOI 10.1145/3372885.3373824) es la biblioteca comunitaria sobre la cual se apoyan '
        'proyectos de este tipo. Nada en este folio muestra que los sistemas de IA aceleren '
        'el trabajo sobre estimaciones de densidad de ceros.'
    ),
    'act4_deepening_es': (
        'Llevar desplazamientos de contorno y cotas de molificadores a Lean 4 exigiría '
        'descomponer argumentos analíticos extensos en lemas modulares revisados paso a '
        'paso. Una división plausible del trabajo es que las personas elijan rutas de '
        'contorno, pesos del molificador y particiones de energía, mientras tácticas '
        'automatizadas resuelvan desigualdades rutinarias. Eso sigue siendo una posibilidad, '
        'no la descripción de un proyecto verificado aquí. Guth y Maynard bajaron el '
        'exponente clásico cerca de sigma = 3/4 en papel; si la formalización o la búsqueda '
        'automatizada ayudarán en los próximos pasos es algo que este folio no puede afirmar.'
    ),
    'disc_body_es': (
        'La estimación de densidad de ceros de Martin Huxley N(sigma, T) <= T^(12(1-sigma)/5 + eps) '
        '(Invent. Math. DOI 10.1007/BF01418933) y el resultado de J. B. Conrey de que más de '
        '2/5 de los ceros de zeta están en Re(s) = 1/2 (J. Reine Angew. Math. DOI '
        '10.1515/crll.1989.399.1) son clásicos. El README de anthropics/formal-math también '
        'enumera un proyecto de Lean 4, zeta23, para un resultado más reciente sobre la '
        'línea crítica. Este sitio reporta dicha declaración, pero no ha compilado el '
        'proyecto ni ha verificado las matemáticas.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Molificación de polinomios de Dirichlet): Un molificador M(s) es un '
            'polinomio de Dirichlet corto elegido para que ζ(s)M(s) se mantenga cerca de 1 '
            'lejos de los ceros; es una herramienta estándar para estudiar ceros cerca de la '
            'línea crítica Re(s) = 1/2.'
        ),
        (
            'Etapa 2 (Criba grande de Montgomery-Halász): Acota las normas L² del valor '
            'medio de los polinomios de Dirichlet sobre frecuencias bien espaciadas '
            't_r ∈ [0, T].'
        ),
        (
            'Etapa 3 (Detectores de ceros y exponente de Huxley-Ingham): Combina polinomios '
            'de detección de ceros con cotas de momento de cuarta potencia en Re(s) = 1/2.'
        ),
        (
            'Etapa 4 (La cota resultante): Las estimaciones de densidad de ceros de la forma '
            'N(σ, T) ≪ T^(c(1-σ)+ε) limitan cuántos ceros pueden estar fuera de la línea '
            'crítica. Ingham propone c = 3/(2-σ) y Huxley propone c = 12/5; en σ = 3/4 ambos '
            'dan c = 12/5 y el exponente total c(1-σ) = 3/5. Comparar esto con una brecha '
            'espectral es una analogía propia del folio.'
        ),
    ],
    'rules_es': [
        (
            'Cita los exponentes de densidad de ceros N(sigma, T) <= T^(c(1-sigma) + eps) '
            'con sus fuentes: Ingham c = 3/(2-sigma) y Huxley c = 12/5 (ambos dan un '
            'exponente total de 3/5 en sigma = 3/4), y Guth-Maynard c = 30/13.'
        ),
        (
            'Indica las desigualdades de Cheeger-Fiedler h_G^2 / 2 <= lambda_2 <= 2 h_G como '
            'resultados clásicos, y aclara cuándo una representación de cadena de Markov es '
            'solo una analogía.'
        ),
        (
            'Al citar un repositorio de Lean 4, reporta lo que dice su README y si lo '
            "compilaste; no afirmes que está libre de 'sorry' a menos que lo hayas verificado."
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Sigue el flujo del molificador y la criba de 4 etapas): Sigue '
            'las Etapas 1 -> 4 anteriores para ver cómo la molificación de Dirichlet M(s), '
            'la ortogonalidad L^2 de la criba grande y los detectores de Huxley-Ingham '
            'conducen a una cota de densidad de ceros.'
        ),
        (
            'Experimento 2 (Inspecciona el cruce en sigma = 3/4): Observa en el diagrama SVG '
            'cómo la curva hiperbólica de Ingham (1/2 < sigma <= 3/4) alcanza la cota '
            'lineal más pronunciada de Huxley en sigma = 0.75 (E_IH = 0.6000), mientras la '
            'primera tarjeta compara el valor 0.5769 de Guth y Maynard.'
        ),
        (
            'Experimento 3 (Escala la cota logarítmica principal y separa el texto fijo): '
            'Recorre ln T de 4.0 a 20.0 para ver cómo E_IH(σ)·ln T y GM·ln T escalan '
            'linealmente en la segunda tarjeta, mientras las tarjetas tercera y cuarta '
            'permanecen marcadas como Fixed Text.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Coro acústico de sala de conciertos',
        'analogy_sub': 'La interferencia destructiva cancela zumbidos aleatorios convirtiéndolos en murmullos tenues',
        'force_a_title': 'Coordenada de la franja crítica (sigma)',
        'force_a_sub': 'Distancia desde la línea crítica Re(s) = 1/2 hacia el límite unitario',
        'force_b_title': 'Escala de ventana de Dirichlet (ln T)',
        'force_b_sub': 'Ventana logarítmica de altura que escala la cota principal del exponente',
        'threshold_title': 'Barrera de cruce de Huxley-Ingham (sigma = 3/4)',
        'threshold_pass': 'Cota de densidad de ceros N(sigma, T) <= T^(c(1-sigma) + eps) (Ingham, Huxley)',
        'threshold_fail': 'Más ceros fuera de la línea crítica de los que permite la cota',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA M.02-A · LO QUE ESTABLECE EL REPOSITORIO',
        'body': (
            'El README de anthropics/formal-math enumera un proyecto Zeta23 cuya declaración '
            'es que más de dos tercios de los ceros de la función zeta de Riemann son simples '
            'y están en la línea crítica (Alpöge–Furman, arXiv:2608.13637). Este sitio no lo '
            'ha compilado y no verifica las matemáticas. El mismo proyecto contiene '
            'zeta23/Challenge/XiPrime.lean, cuyo encabezado lo describe como un desafío sobre '
            'los ceros de ξ′ (la derivada de la función zeta completada); este folio no lo '
            'utiliza y su estado de prueba no fue verificado aquí.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA M.02-B · UNA ANALOGÍA SIMPLE CON CADENAS DE MARKOV',
        'body': (
            'Para una cadena de Markov de tiempo continuo reversible, el tiempo de '
            'relajación es el recíproco de la brecha espectral, τ = 1/λ_2. El folio coloca '
            'esta imagen junto a las cotas de densidad de ceros solo como una analogía: no '
            'hay matemáticas que pasen entre los ceros de zeta y la apertura de un canal iónico.'
        ),
    },
}
