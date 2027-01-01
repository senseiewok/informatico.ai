#!/usr/bin/env python3
"""Folio M.03 (MATH): Extremal Cap Sets in F_3^n, Polynomial Method Upper Bounds, and Rank-48 Matrix Tensors."""
from __future__ import annotations

SLUG = 'm03'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1038/s41586-023-06924-6',
    'fetched_on': '2027-01-01',
    'citing_publications': 2752,
    'total_smart_citations': 763,
    'supporting': 0,
    'mentioning': 763,
    'contrasting': 0,
    'unclassified': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index for Romera-Paredes et al. (2023, DOI '
        '10.1038/s41586-023-06924-6), fetched 2027-01-01 [observed: Scite ML citation '
        'classification, accessed 2027-01-01]: 2,752 citing publications and 763 classified '
        'citation statements (0 supporting, 763 mentioning, 0 contrasting, 0 unclassified) '
        'with no retraction notice. Counts describe that paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.03',
    'slug': 'm03',
    'pillar': 'math',
    'category_code': 'M',
    'title': 'Extremal Cap Sets in F_3^n, Polynomial Method Upper Bounds, and Rank-48 Matrix Tensors',
    'subtitle': (
        'What two published Google DeepMind systems report about large cap sets in eight '
        'ternary dimensions (FunSearch: 512 points) and four-by-four complex matrix '
        'multiplication in 48 scalar products (AlphaEvolve). Any link to biology is an analogy.'
    ),
    'date_published': '2026-10-29',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.4',
    'status_badge': 'REDATED REV 1.4',
    'primary_kernel': 'tools/folios/math/m03.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'colophon': {
        'identifier': 'M.03 · Extremal Combinatorics & Tensors',
        'kernels': 'FunSearch Cap Set (512 in F₃⁸) · AlphaEvolve 48 complex products',
        'benchmarks': 'Ellenberg–Gijswijt o(2.756ⁿ) · 512^(1/8) = 2.1810 (products)',
        'bridge': 'Line-free sets ↔ constrained sequence design (analogy only)',
    },
    'sliders': [
        {
            'label': 'Affine Dimension n in F₃ⁿ (3 ≤ n ≤ 8)',
            'min': 3,
            'max': 8,
            'step': 1,
            'value': 8,
            'unit': 'n = ',
        },
        {
            'label': 'Scalar Multiplications R (4×4 Matrix Product)',
            'min': 46,
            'max': 49,
            'step': 1,
            'value': 48,
            'unit': 'R = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Affine Line-Free Constraint): A subset S ⊂ F₃ⁿ is a cap set when no three '
            'distinct vectors x, y, z ∈ S satisfy x + y + z = 0 (mod 3) across the 3ⁿ(3ⁿ − 1)/6 lines.'
        ),
        (
            'Stage 2 (Croot–Lev–Pach & Ellenberg–Gijswijt Polynomial Method): Polynomial '
            'bounds (reformulated via slice rank) give |S| = o(2.756ⁿ) in F₃ⁿ (Ellenberg–Gijswijt, Corollary 5).'
        ),
        (
            'Stage 3 (FunSearch Priority-Function Search): Romera-Paredes et al. (2023) report '
            'evolving Python priority functions to construct a 512-point cap set in F₃⁸.'
        ),
        (
            "Stage 4 (AlphaEvolve 48-Product Tensor): Novikov et al. (arXiv:2506.13131) report "
            "48 scalar multiplications for 4×4 complex matrices, vs 7² = 49 from Strassen (1969)."
        ),
    ],
    'readouts': [
        {
            'label': 'Ternary Grid & Affine Lines (F₃ⁿ)',
            'label_es': 'Cuadrícula Ternaria y Rectas Afines (F₃ⁿ)',
            'value': '6,561 points in F₃⁸ · 7,173,360 three-point lines',
            'value_es': '6,561 puntos en F₃⁸ · 7,173,360 rectas de tres puntos',
        },
        {
            'label': 'Block-Recursion Exponent (log₄ R)',
            'label_es': 'Exponente de Recursión por Bloques (log₄ R)',
            'value': 'log₄(48) = 2.7925 vs log₂(7) = 2.8074 (if bilinear; complex R = 48 reported)',
            'value_es': 'log₄(48) = 2.7925 vs log₂(7) = 2.8074 (si es bilineal; R = 48 complejo reportado)',
        },
        {
            'label': 'Reported Cap-Set Bounds (Fixed Text)',
            'label_es': 'Cotas de Conjuntos Cap Reportadas (Texto fijo)',
            'value': 'Fixed Text · 512 in F₃⁸ (FunSearch 2023); 20 in F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)',
            'value_es': 'Texto fijo · 512 en F₃⁸ (FunSearch 2023); 20 en F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)',
        },
        {
            'label': '4×4 Tensor & Scope (Fixed Text)',
            'label_es': 'Tensor 4×4 y Alcance (Texto fijo)',
            'value': 'Fixed Text · 48 < 49 complex products (AlphaEvolve arXiv:2506.13131; not reproduced here)',
            'value_es': 'Texto fijo · 48 < 49 productos complejos (AlphaEvolve arXiv:2506.13131; no reproducido aquí)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE M.03-A · NATURE DOI 10.1038/s41586-023-06924-6',
        'body': (
            'Romera-Paredes et al. (2023) report that FunSearch searches for programs describing '
            'how to build a candidate rather than for raw coordinates, and Figure 4b gives the '
            'priority function producing 512 points in dimension 8.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.03-B · A LOOSE ANALOGY',
        'body': (
            'Comparing sequence constraints with line-free cap sets is an analogy only: it names '
            'no real design method, remains untested on biology, and is not medical advice.'
        ),
    },
    'skill': {
        'filename': 'extremal-capset-tensor-rank-SKILL.md',
        'name': 'extremal-capset-tensor-rank',
        'description': (
            'AI-agnostic extremal combinatorics and algebraic complexity skill for '
            'F_3^n cap sets, slice-rank polynomial upper bounds, and bilinear matrix '
            'multiplication tensor decompositions.'
        ),
        'rules': [
            (
                'Check cap-set line avoidance across all 3^n(3^n - 1)/6 three-point lines: for '
                'distinct x, y, z in S subset F_3^n, require x + y + z != 0 (mod 3) coordinatewise.'
            ),
            (
                'Quote the Ellenberg-Gijswijt bound as |S| = o(2.756^n) (Corollary 5), where '
                'min_{0 < x < 1} (1 + x + x^2)/x^(2/3) at x_0 = (sqrt(33) - 1)/8 is about 2.7551, '
                'and report the FunSearch F_3^8 size of 512 as stated in the paper.'
            ),
            (
                'Distinguish bilinear tensor rank R (non-commutative block-recursive over a ring) '
                'from border rank or commutative schemes when checking sum_{r=1}^R (u_r . A)(v_r . B) w_r = A B '
                'across all n^6 Brent equations.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.4',
            'date': '2026-11-14',
            'summary': (
                'REV 1.4 (Redated 2026-11-14): Grounding revision. The bound on cap '
                "sets is now quoted as the paper states it, o(2.756^n) (Ellenberg and "
                "Gijswijt, Corollary 5), instead of '3 · (2.755104)^n', and the "
                'formula for the constant is corrected. The opening scene about the '
                'invention of the card game Set is replaced by the fact that the 81 '
                'cards are the points of F_3^4, with Pellegrino 1970 for the maximum of '
                '20. The 2.1810^n figure is labeled as what products of the 512-point '
                'set give, not as a proved floor, and the configuration count is '
                'corrected to about 10^779. The AlphaEvolve result is cited to its '
                'white paper (arXiv:2506.13131) and reported as a reported result. The '
                'claim that these methods inform CFTR mRNA design, and the reference to '
                'Lean files in anthropics/formal-math, are removed; the Cystic Fibrosis '
                'link is now a labeled analogy.'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and the Scite index on 2026-11-14; the '
                'Ellenberg-Gijswijt statement and the 512-point FunSearch result were read '
                'in the papers through Scite full-text excerpts, and the AlphaEvolve '
                'abstract was read on arXiv. Pellegrino (1970) and Croot, Lev & Pach (2017) '
                'were added to the source list.'
            ),
        },
        {
            'edition': 'REV 1.3',
            'date': '2026-11-06',
            'summary': (
                'REV 1.3 (Redated 2026-11-06): Expanded extremal combinatorics '
                "benchmark with a pure O-sequence h-vector log-concavity check (h_k^2 >= h_{k-1}*h_{k+1} up to degree d = 7; earlier editions credited a DeepMind 'AlphaProof Nexus' Science paper for which no resolvable source was found), Gemini Deep Think IMO 2025 Gold (35/42), and FirstProof "
                '(10/10 research problems). (REV 1.4: the log-concavity check and the '
                'IMO 2025 and FirstProof figures have no source in this folio and are '
                'withdrawn.)'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Gemma 4 31B + Ornith 1.5 '
                '35B): Verified small-case pure O-sequence log-concavity circuit breaker '
                '(d <= 7), FunSearch 512-cap invariant, and AlphaEvolve Rank-48 tensor '
                'exponent. (REV 1.4: this "verified" wording is withdrawn.)'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-02',
            'summary': (
                'REV 1.2 (Redated 2026-11-02): Re-verified Ellenberg-Gijswijt '
                'slice-rank cap set upper bound (2.7551^n, DOI '
                '10.4007/annals.2017.185.1.8), FunSearch F_3^8 lower bound (>= 512, DOI '
                '10.1038/s41586-023-06924-6), and AlphaEvolve Rank-48 4x4 matrix tensor '
                'decomposition with 4-Seat Frontier Council review.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'slice-rank base 2.755104, F_3^8 512-cap line-free invariant, and '
                'log_4(48) = 2.7925 tensor exponent. (REV 1.4: "verified" wording '
                'withdrawn; the base 2.7551 is a number the folio computed, and the paper '
                'states o(2.756^n).)'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-01',
            'summary': (
                'REV 1.1 (Redated 2026-11-01): Added AlphaEvolve rank-48 4×4 matrix '
                'tensor verification alongside FunSearch F_3^8 cap set bounds.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'log_4(48) = 2.79248 < log_2(7) = 2.80735 asymptotic exponent '
                'improvement. (REV 1.4: arithmetic rechecked; "verified" wording '
                'withdrawn.)'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-29',
            'summary': (
                'REV 1.0 (Published 2026-10-29): Initial publication of F_3^8 Cap Set '
                'and Ellenberg-Gijswijt slice-rank monograph.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'exact known cap set sizes for n=3 (9), n=4 (20), n=5 (45), n=6 (112). '
                '(REV 1.4: "verified" wording withdrawn; only n = 4 (20) is cited in this '
                'edition.)'
            ),
        },
    ],
    'governing_law': 'FunSearch Cap Set (512 in F_3^8) · AlphaEvolve 48 products',
    'volume': 2,
    'volume_code': 'VOL. 02',
    'reading_time': '9 MIN READ',
    'word_count': '2,320 WORDS',
    'scite': _SCITE,
}

LONGFORM_DATA = {
    'reading_time': '9 MIN READ',
    'word_count': '2,320 WORDS',
    'scite': _SCITE,
    'act1_title': (
        'Act I — Twenty cards and no matching trio'
    ),
    'act1_dropcap': (
        'Twenty cards from the game Set can lie face up on a table with no matching trio among them. Deal a '
        'twenty-first, any card at all, and a trio appears somewhere. How many cards can lie together before a '
        'pattern like that is forced? Each card shows four traits with three choices apiece, and three cards form '
        'a trio whenever each trait is either shared by all three or different on all three. The Italian '
        'mathematician Giuseppe Pellegrino found the limit of twenty in 1970. He was studying points in a '
        'finite geometry rather than a deck, and the card game, designed a few years later, turned out to live in '
        'the same kind of space. Give the cards more traits and the puzzle becomes the cap set problem, a central question '
        'of additive combinatorics. The candidate sets then multiply faster than brute-force computer search '
        'could inspect, so the growth rate stayed open for decades.'
    ),
    'act1_plain_bridge': (
        'In plain words, the cap set problem asks how many items you can put together before an '
        'unwanted pattern becomes unavoidable. Picture dealing patterned cards from the tabletop '
        'game Set onto a kitchen table while avoiding any matching trio. Early deals feel '
        'effortless at first. Soon each new card blocks fresh triples, and safe spots grow '
        'scarce across the crowded felt. Mathematicians ask how fast that crowding ceiling rises '
        'as the number of features grows from four toward eight. A companion question in '
        'computer algebra asks how few multiplications might combine two four-by-four tables of '
        'numbers. Language models paired with automatic arithmetic checkers recently suggested '
        'compact recipes for both puzzles. An invalid recipe fails the checker right away, '
        'whatever the language model suggests. Questions like these touch coding theory, though '
        'this folio claims no gain for any communication system.'
    ),
    'act1_body': (
        "In 2023, Google DeepMind's FunSearch reported a 512-point cap set in eight "
        'ternary dimensions. Rather than picking points directly, it evolved short Python '
        'priority programs scored by an arithmetic line-avoidance checker. Two years later, '
        'AlphaEvolve reported multiplying two four-by-four complex matrices using 48 scalar '
        "multiplications instead of Strassen's two-level total of 49. Neither search ran "
        'here, so external figures remain not verified by this script.\n\nErnie Croot, Vsevolod Lev, and Péter Pál '
        'Pach (2017, DOI 10.4007/annals.2017.185.1.7) introduced a polynomial method '
        'for progression-free sets modulo four. Jordan Ellenberg and Dion Gijswijt (2017, DOI '
        '10.4007/annals.2017.185.1.8) adapted that argument to prime-power fields, bounding '
        'ternary cap-set growth below base 2.756 per dimension. Romera-Paredes et al. (Nature '
        '2023, DOI 10.1038/s41586-023-06924-6) reported the 512-point construction in eight '
        'dimensions, and Novikov et al. (arXiv:2506.13131) reported 48 complex products against '
        '49 from Strassen (1969, DOI 10.1007/BF02165411).'
    ),
    'act1_stakes': (
        'Pairing a language model with an arithmetic checker tests every candidate against '
        'line avoidance before keeping it. Romera-Paredes et al. suggest discovered priority '
        'programs may be easier to inspect than raw coordinate lists, with the caveat that '
        'transfer to other domains remains untested here.'
    ),
    'pullquote': (
        'FunSearch searches for the program that builds a cap set rather than for the set '
        'itself, and its authors report that such programs tend to be easier to interpret '
        'than raw solutions.'
    ),
    'pullquote_cite': 'Editorial Synthesis · Romera-Paredes et al., Nature (2023) & AlphaEvolve (2025)',
    'chronology': [
        (
            '1969',
            'Volker Strassen',
            'Multiplies two-by-two matrices in 7 scalar products, giving 49 for four-by-four '
            'blocks by two-level recursion (DOI 10.1007/BF02165411).',
        ),
        (
            '1970',
            'Giuseppe Pellegrino',
            'Shows the maximum cap in four-dimensional ternary space (the game Set) has 20 points.',
        ),
        (
            '2016–2017',
            'Croot–Lev–Pach & Ellenberg–Gijswijt',
            'Polynomial method bounds ternary cap-set growth below base 2.756 per '
            'dimension (Ellenberg–Gijswijt, Corollary 5).',
        ),
        (
            '2023',
            'Google DeepMind FunSearch',
            'Romera-Paredes et al. (DOI 10.1038/s41586-023-06924-6) report a 512-point cap set '
            'in eight ternary dimensions via evolved Python priority functions.',
        ),
        (
            '2025',
            'Google DeepMind AlphaEvolve',
            'Novikov et al. (arXiv:2506.13131) report 48 scalar products for four-by-four '
            'complex matrix multiplication, one below 49.',
        ),
    ],
    'act2_analogy': (
        'Planting apple saplings in an orchard so no three trunks share a sightline illustrates '
        'why placement rules help. Haphazard digging quickly blocks open ground, whereas a simple '
        'scoring rule keeps sightlines open. Where the analogy stops: orchard rows sit in flat '
        'Euclidean space, whereas ternary coordinates wrap modulo three.'
    ),
    'act2_plain_primer': (
        'The first slider sets affine dimension from 3 to 8, updating Readout 1 with the ternary '
        'grid size and the count of three-point affine lines. The second slider sets scalar '
        'multiplications from 46 to 49 for four-by-four matrices, updating Readout 2 with the '
        'base-four block-recursion exponent. The two sliders are independent, and Readouts 3 and '
        '4 stay fixed text.'
    ),
    'distill_diagram': {
        'analogy_title': 'Orchard Non-Collinear Saplings',
        'analogy_sub': 'Planting saplings so no three share a straight sightline',
        'force_a_title': 'Affine Dimension in F₃ⁿ (n)',
        'force_a_sub': 'Scales grid from 27 points (117 lines) to 6,561 points (7,173,360 lines)',
        'force_b_title': 'Scalar Multiplications (R)',
        'force_b_sub': 'Compares 4×4 bilinear rank R against Strassen recursive 7² = 49',
        'threshold_title': 'Slice-Rank Ceiling vs Program Search',
        'threshold_pass': 'FunSearch 512-cap in F₃⁸ and AlphaEvolve 48 complex products, as reported',
        'threshold_fail': 'Brute-force subset search faces about 10^779 subsets of size 512',
    },
    'act2_intuition': (
        'In F₃ⁿ there are 3ⁿ points and 3ⁿ(3ⁿ − 1)/6 unordered three-point lines (6,561 points '
        'and 7,173,360 lines at n = 8; 81 points and 1,080 lines at n = 4). Choosing 512 points '
        'directly from 6,561 faces C(6561, 512) ≈ 7.15 × 10^778 (about 10^779) subsets. FunSearch (DOI '
        '10.1038/s41586-023-06924-6) instead evolves short Python priority functions scored by a '
        'greedy line-free builder. Ellenberg and Gijswijt (DOI 10.4007/annals.2017.185.1.8, '
        'Corollary 5) bound |S| = o(2.756ⁿ) by minimizing (1 + x + x²)x^(−2/3) at '
        'x₀ = (√33 − 1)/8 ≈ 0.5931, giving base ≈ 2.7551. Tensor products of the 512-point set '
        'yield at least 512^(1/8) ≈ 2.1810 per dimension (folio arithmetic, not a paper figure).'
    ),
    'act2_deepening': (
        "Textbook 4×4 matrix multiplication uses 64 products, and two-level Strassen (1969, DOI "
        '10.1007/BF02165411) uses 7² = 49 bilinear products over any ring (log₄ 49 = log₂ 7 ≈ '
        '2.8074). AlphaEvolve (arXiv:2506.13131) reports a rank-48 bilinear tensor decomposition '
        'over ℂ into factor triples (U, V, W) satisfying the 4⁶ = 4,096 Brent equations; under '
        'the stated assumptions of non-commutative block recursion, log₄(48) ≈ 2.7925 (distinct '
        'from border rank or commutative-entry schemes that cannot recurse on matrix blocks). '
        'Values R < 48 on the slider illustrate hypothetical complex bilinear targets not '
        'yet reported over ℂ.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Grid & Line Scaling): Vary n from 3 to 8; Readout 1 updates from 27 '
            'points (117 lines) in F₃³ and 81 points (1,080 lines) in F₃⁴ to 6,561 points '
            '(7,173,360 lines) in F₃⁸.'
        ),
        (
            'Experiment 2 (Block-Recursion Exponent): Compare R = 49 (Strassen log₂ 7 = 2.8074) '
            'with R = 48 (log₄ 48 = 2.7925 if bilinear over ℂ) and hypothetical R = 46, 47.'
        ),
        (
            'Experiment 3 (Fixed Reported Benchmarks): Note that Readouts 3 and 4 remain fixed '
            'text summarizing the reported 512-cap, o(2.756ⁿ) ceiling, and 48 complex products.'
        ),
    ],
    'act4_human_ai': (
        'Romera-Paredes et al. suggest that compact scoring programs may let domain specialists '
        'read and refine search heuristics more readily than raw tables of 512 vectors. This '
        'folio did not run FunSearch, AlphaEvolve, PySR (DOI 10.48550/arXiv.2305.01582), or '
        'Mathlib (DOI 10.1145/3372885.3373824); external results remain not verified here.'
    ),
    'act4_deepening': (
        'In a program-search loop, a model proposes candidate functions while a deterministic '
        'evaluator rejects invalid outputs. Whether that loop helps on another problem could '
        'depend on problem structure and remains an empirical caveat; the asymptotic growth rate '
        'of cap sets is not yet known.'
    ),
    'cf_bridge': (
        'Analogy only: avoiding forbidden codon triples in a sequence may be compared loosely in '
        'spirit with avoiding three-point lines in a cap set, but this names no biological or '
        'CFTR design method and is not medical advice.'
    ),
    'sources': [
        (
            'Ellenberg, J. S., & Gijswijt, D. (2017). On large subsets of F_q^n with no '
            'three-term arithmetic progression. Annals of Mathematics, 185(1), 339–343. DOI: '
            '10.4007/annals.2017.185.1.8.'
        ),
        (
            'Croot, E., Lev, V. F., & Pach, P. P. (2017). Progression-free sets in Z_4^n are '
            'exponentially small. Annals of Mathematics, 185(1), 331–337. DOI: '
            '10.4007/annals.2017.185.1.7.'
        ),
        (
            'Romera-Paredes, B., et al. (2023). Mathematical discoveries from program search with '
            'large language models (FunSearch). Nature, 625, 468–475. DOI: '
            '10.1038/s41586-023-06924-6.'
        ),
        (
            'Strassen, V. (1969). Gaussian elimination is not optimal. Numerische Mathematik, '
            '13(4), 354–356. DOI: 10.1007/BF02165411.'
        ),
        (
            'Pellegrino, G. (1970). Sul massimo ordine delle calotte in S_{4,3}. Le Matematiche '
            '(Catania), 25. No DOI; cited as [Pel70] for the maximum cap of 20 points in AG(4,3) '
            'in Kable & Mills, arXiv:2604.26989, found through Scite on 2026-11-14.'
        ),
        (
            'Novikov, A., et al. (2025). AlphaEvolve: A coding agent for scientific and '
            'algorithmic discovery. arXiv:2506.13131. Earlier editions also cited an AlphaProof '
            'item and Lean files (CrystalSystem, CayleyDickson, Bki, PrimeOrder) in '
            'anthropics/formal-math; none were found in the repository README and the '
            'reference is withdrawn.'
        ),
        (
            'Cranmer, M. (2023). Interpretable machine learning for science with PySR and '
            'SymbolicRegression.jl (MilesCranmer/PySR, https://github.com/MilesCranmer/PySR). '
            'DOI: 10.48550/arXiv.2305.01582.'
        ),
        (
            'The mathlib Community (2020). The Lean mathematical library. CPP 2020, '
            '367–381. DOI: 10.1145/3372885.3373824.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
            'context of citations and classifies their intent using deep learning '
            '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
            '10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg id="tp-m03-svg-stage" class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-label="Cap set growth corridor and 4x4 matrix multiplication product counts '
        '(illustration, not to scale)">\n'
        '            <rect x="52" y="34" width="268" height="154" fill="none" '
        'stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <line x1="80" y1="148" x2="290" y2="62" stroke="var(--tp-minium)" '
        'stroke-width="2.5" stroke-dasharray="5,4"/>\n'
        '            <line x1="80" y1="148" x2="290" y2="106" stroke="var(--tp-verdigris)" '
        'stroke-width="3"/>\n'
        '            <circle id="tp-m03-upper-dot" cx="290.0" cy="62.0" r="5" fill="var(--tp-minium)"/>\n'
        '            <circle id="tp-m03-lower-dot" cx="290.0" cy="106.0" r="5" fill="var(--tp-verdigris)"/>\n'
        '            <text id="tp-m03-svg-upper" x="66" y="54" font-size="12" fill="var(--tp-minium)">Ellenberg-Gijswijt '
        'Upper: o(2.756^n)</text>\n'
        '            <text id="tp-m03-svg-lower" x="66" y="164" font-size="12" fill="var(--tp-verdigris)">FunSearch '
        'n = 8: 512 (products: 2.1810^n)</text>\n'
        '            <text id="tp-m03-svg-note" x="66" y="181" font-size="12" fill="currentColor" fill-opacity="0.75">Illustration, not to scale</text>\n'
        '            <rect x="352" y="34" width="290" height="154" fill="none" '
        'stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <rect x="382" y="65" width="48" height="100" fill="currentColor" '
        'fill-opacity="0.2"/>\n'
        '            <rect x="472" y="88" width="48" height="77" fill="var(--tp-prussian)" '
        'fill-opacity="0.65"/>\n'
        '            <rect id="tp-m03-alpha-bar" x="562" y="90" width="48" height="75" fill="var(--tp-verdigris)"/>\n'
        '            <text id="tp-m03-svg-naive" x="406" y="57" text-anchor="middle" font-size="12" fill="currentColor">Naive: 64</text>\n'
        '            <text id="tp-m03-svg-strassen" x="496" y="80" text-anchor="middle" font-size="12" fill="var(--tp-prussian)">Strassen: '
        '49</text>\n'
        '            <text id="tp-m03-svg-alpha" x="586" y="82" text-anchor="middle" font-size="12" fill="var(--tp-verdigris)">R = 48</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Sculpture of strung red and blue threads, a slotted brass plate and a gold-and-silver '
        'lattice, on a stone block.'
    ),
    'caption': (
        'Conceptual Vision Plate M.03-V (Imagining What It Would Look Like) · Artistic '
        'geometric visualization imagining a non-collinear cap set lattice in F₃ⁿ beside a '
        '4×4 bilinear matrix tensor decomposition cube (artistic impression, not data).'
    ),
}

DISPATCH = {
    'kicker': (
        'REPORTED RESULTS · DEEPMIND FUNSEARCH CAP SETS & ALPHAEVOLVE 48-PRODUCT MATRIX '
        'MULTIPLICATION'
    ),
    'headline': (
        'FunSearch Reports a 512-Point Cap Set in F_3^8; AlphaEvolve Reports 48 Products for '
        '4x4 Complex Matrices'
    ),
    'body': (
        'Romera-Paredes et al. (Nature 2023, DOI 10.1038/s41586-023-06924-6) report a 512-point '
        'cap set in F₃⁸ found by evolving Python priority functions, beneath the Ellenberg–Gijswijt '
        'o(2.756ⁿ) bound (DOI 10.4007/annals.2017.185.1.8). Novikov et al. (arXiv:2506.13131) '
        'report 48 scalar products for 4×4 complex matrices; neither search was re-run here.'
    ),
}

META_3D = (
    'FunSearch Cap-Set F₃ⁿ Combinatorial Plateaus (illustration, not data)',
    'X/Z: Affine Finite-Field Hyperplane Grid · Y: Illustrative Cap-Set & Tensor Surface',
)

ES_TRANSLATION = {
    'title_es': (
        'Conjuntos Cap Extremales en F_3^n, Cotas del Método Polinomial y Tensores '
        'Matriciales de Rango 48'
    ),
    'subtitle_es': (
        'Lo que reportan dos sistemas publicados de Google DeepMind sobre conjuntos cap '
        'grandes en ocho dimensiones ternarias (FunSearch: 512 puntos) y la multiplicación '
        'de matrices complejas de cuatro por cuatro con 48 productos escalares (AlphaEvolve). '
        'Cualquier vínculo con la biología es una analogía.'
    ),
    'why_es': (
        'En vez de buscar a ciegas entre subconjuntos sueltos, FunSearch evoluciona pequeños '
        'programas en Python que puntúan qué vectores elegir mientras un verificador aritmético '
        'descarta cualquier terna colineal.'
    ),
    'bridge_es': (
        'Solo analogía: comparar secuencias que evitan tripletes de codón prohibidos con un '
        'conjunto cap sin rectas de tres puntos no describe ningún método para CFTR ni es '
        'asesoría médica.'
    ),
    'plain_es': (
        'En palabras sencillas, el problema del conjunto cap plantea una pregunta directa: '
        '¿cuántos objetos podemos reunir sin que un patrón no deseado se vuelva inevitable? '
        'Imagina repartir cartas del juego de mesa Set sobre la mesa evitando cualquier trío '
        'coincidente. Al principio sobran lugares libres. Pronto cada carta nueva bloquea '
        'combinaciones y vuelve escasos los sitios seguros. Los matemáticos preguntan qué tan '
        'rápido sube ese tope cuando las dimensiones crecen de cuatro a ocho. Una pregunta '
        'vecina en álgebra computacional busca multiplicar tablas de cuatro por cuatro con '
        'menos productos escalares. Modelos de lenguaje acoplados a verificadores aritméticos '
        'propusieron recetas compactas para ambos problemas. Estas preguntas rozan la teoría '
        'de códigos, pero este folio no afirma mejoras en ningún sistema de comunicación real.'
    ),
    'deep_es': (
        'Los dos deslizadores son independientes: el primero fija la dimensión n entre 3 y 8 en '
        'la red F₃ⁿ (con 3ⁿ puntos y 3ⁿ(3ⁿ − 1)/6 rectas de tres puntos: 6,561 puntos y '
        '7,173,360 rectas en n = 8) y el segundo fija los productos escalares R entre 46 y 49 '
        'para calcular el exponente recursivo log₄(R). En n = 8 existen C(6561, 512) ≈ '
        '7.15 × 10^778 (cerca de 10^779) subconjuntos candidatos; FunSearch (DOI 10.1038/s41586-023-06924-6) '
        'reporta un conjunto cap de 512 puntos bajo la cota o(2.756ⁿ) de Ellenberg y Gijswijt '
        '(DOI 10.4007/annals.2017.185.1.8). Para matrices 4×4, Strassen (1969, DOI '
        '10.1007/BF02165411) usa 7² = 49 productos sobre cualquier anillo y AlphaEvolve '
        '(arXiv:2506.13131) reporta un tensor bilineal de rango 48 sobre ℂ; ningún sistema se '
        'reprodujo aquí.'
    ),
    'act1_title_es': (
        'Acto I — Veinte cartas y ningún trío coincidente'
    ),
 'act1_dropcap_es': (
     'Veinte cartas del juego Set pueden quedar boca arriba sobre la mesa sin que haya entre ellas un solo '
     'trío coincidente. Reparte la carta veintiuna, la que sea, y en algún lugar aparece un trío. ¿Cuántas '
     'cartas puedes juntar antes de que un patrón así sea inevitable? Cada carta muestra cuatro rasgos con '
     'tres opciones cada uno, y tres cartas forman un trío cuando cada rasgo es igual en las tres o distinto '
     'en las tres. El matemático italiano Giuseppe Pellegrino encontró ese límite de veinte en 1970. Él '
     'estudiaba puntos de una geometría finita, no una baraja; el juego de cartas, diseñado pocos años '
     'después, resultó vivir en el mismo tipo de espacio. Dale más rasgos a las cartas y el acertijo se convierte en '
     'el problema del conjunto cap, una pregunta central de la combinatoria aditiva. Ahí los conjuntos '
     'candidatos se multiplican más rápido de lo que una búsqueda por fuerza bruta puede revisar, y la tasa de '
     'crecimiento siguió abierta durante décadas.'
 ),
 'act1_body_es': (
     'En 2023, un sistema de Google DeepMind llamado FunSearch reportó un conjunto cap de 512 '
     'puntos en ocho dimensiones ternarias. En vez de buscar puntos sueltos, evolucionó programas '
     'cortos en Python evaluados por un verificador aritmético libre de rectas. Un segundo sistema, '
     'AlphaEvolve, reportó multiplicar dos matrices complejas de cuatro por cuatro con 48 productos '
     'escalares en lugar de 49. Esta página reporta ambos resultados externos desde sus fuentes sin '
     'reproducirlos.\n\nErnie Croot, Vsevolod Lev y Péter Pál Pach (2017, DOI '
     '10.4007/annals.2017.185.1.7) propusieron un método polinomial para conjuntos sin progresiones '
     'módulo cuatro. Jordan Ellenberg y Dion Gijswijt (2017, DOI 10.4007/annals.2017.185.1.8) lo '
     'adaptaron a cuerpos finitos, acotando el crecimiento ternario bajo la base 2.756 por dimensión. '
     'Romera-Paredes et al. (Nature 2023, DOI 10.1038/s41586-023-06924-6) reportaron la construcción '
     'de 512 puntos en ocho dimensiones, y Novikov et al. (arXiv:2506.13131) reportaron 48 productos '
     'complejos frente a 49 de Strassen (1969, DOI 10.1007/BF02165411).'
 ),
 'act1_stakes_es': 'Vincular un modelo de lenguaje con un verificador aritmético comprueba cada candidato antes de conservarlo. Romera-Paredes et al. sugieren que los programas de prioridad son más fáciles de inspeccionar que las listas de coordenadas brutas, aunque su transferencia a otros dominios sigue sin probarse.',
 'pullquote_es': 'FunSearch busca el programa que construye el conjunto cap, no el conjunto mismo; sus autores indican que estos programas son más fáciles de interpretar que las soluciones brutas.',
 'act2_analogy_es': 'Plantar manzanos en un huerto sin que tres troncos compartan línea de visión muestra por qué ayuda una regla de colocación. Cavar al azar bloquea pronto el terreno, mientras que una regla simple mantiene despejada la visibilidad. Donde termina la analogía: las filas del huerto están en un espacio euclidiano plano, mientras que las coordenadas ternarias se envuelven módulo tres.',
 'act2_plain_primer_es': 'Usa el primer deslizador para ajustar la dimensión afín de 3 a 8; esto actualiza la Lectura 1 con el tamaño de la cuadrícula y el recuento de líneas afines. El segundo ajusta las multiplicaciones escalares (46 a 49) para matrices de 4×4, actualizando la Lectura 2 con el exponente de recursión de bloques en base cuatro. Ambos son independientes; las Lecturas 3 y 4 son texto fijo.',
 'act2_intuition_es': 'En F₃ⁿ hay 3ⁿ puntos y 3ⁿ(3ⁿ − 1)/6 rectas de tres puntos (6,561 puntos y 7,173,360 rectas para n = 8; 81 puntos y 1,080 rectas para n = 4). Elegir 512 puntos de 6,561 implica C(6561, 512) ≈ 7.15 × 10^778 (≈ 10^779) subconjuntos. FunSearch (DOI 10.1038/s41586-023-06924-6) evoluciona funciones de prioridad en Python, evaluadas por un constructor voraz libre de rectas. Ellenberg y Gijswijt (DOI 10.4007/annals.2017.185.1.8, Corolario 5) limitan |S| = o(2.756ⁿ) al minimizar (1 + x + x²)x^(−2/3) en x₀ = (√33 − 1)/8 ≈ 0.5931, resultando en una base ≈ 2.7551. Los productos tensoriales del conjunto de 512 puntos rinden al menos 512^(1/8) ≈ 2.1810 por dimensión (cálculo de este folio, no del artículo).',
 'act2_deepening_es': 'La multiplicación de matrices 4×4 estándar usa 64 productos; el método de Strassen (1969, DOI 10.1007/BF02165411) usa 7² = 49 productos bilineales (log₄ 49 = log₂ 7 ≈ 2.8074). AlphaEvolve (arXiv:2506.13131) reporta una descomposición de tensor bilineal de rango 48 sobre ℂ con factores (U, V, W) que cumplen las 4⁶ = 4,096 ecuaciones de Brent; bajo supuestos de recursión de bloques no conmutativa, log₄(48) ≈ 2.7925 (distinto del rango de borde o esquemas conmutativos). Valores R < 48 en el deslizador ilustran objetivos bilineales complejos hipotéticos no reportados sobre ℂ.',
 'act4_human_ai_es': 'Romera-Paredes et al. sugieren que los programas de puntuación compactos facilitan que los especialistas lean y perfeccionen heurísticas de búsqueda más que las tablas de 512 vectores. Este folio no ejecutó FunSearch, AlphaEvolve, PySR (DOI 10.48550/arXiv.2305.01582) ni Mathlib (DOI 10.1145/3372885.3373824); los resultados externos no se verificaron aquí.',
 'act4_deepening_es': 'En un ciclo de búsqueda, un modelo propone funciones candidatas y un evaluador determinista rechaza las inválidas. Que este ciclo funcione en otros problemas depende de la estructura de cada uno, siendo una advertencia empírica; la tasa de crecimiento asintótico de los cap sets sigue siendo un problema abierto.',
 'disc_body_es': 'Romera-Paredes et al. (Nature 2023, DOI 10.1038/s41586-023-06924-6) reportan un cap set de 512 puntos en F₃⁸ vía evolución de funciones de prioridad en Python, bajo el límite o(2.756ⁿ) de Ellenberg–Gijswijt (DOI 10.4007/annals.2017.185.1.8). Novikov et al. (arXiv:2506.13131) reportan 48 productos escalares para matrices complejas de 4×4; ninguna búsqueda se repitió aquí.',
 'steps_es': [
     'Etapa 1 (Restricción afín libre de rectas): Un subconjunto S ⊂ F₃ⁿ es un cap set si ningún grupo de tres vectores distintos x, y, z ∈ S satisface x + y + z = 0 (mod 3) en las 3ⁿ(3ⁿ − 1)/6 rectas.',
     'Etapa 2 (Método polinomial de Croot–Lev–Pach y Ellenberg–Gijswijt): Los límites de slice-rank dan |S| = o(2.756ⁿ) en F₃ⁿ (Ellenberg–Gijswijt, Corolario 5).',
     'Etapa 3 (Búsqueda de funciones de prioridad de FunSearch): Romera-Paredes et al. (2023) reportan la evolución de funciones de prioridad en Python para crear un cap set de 512 puntos en F₃⁸.',
     'Etapa 4 (Tensor de 48 productos de AlphaEvolve): Novikov et al. (arXiv:2506.13131) reportan 48 multiplicaciones escalares para matrices complejas de 4×4, frente a los 7² = 49 de Strassen (1969).',
 ],
 'rules_es': [
     'Revisa que el cap set evite las 3^n(3^n - 1)/6 rectas de tres puntos: para x, y, z distintos en S de F_3^n, requiere que x + y + z != 0 (mod 3) coordenada por coordenada.',
     'Cita el límite de Ellenberg-Gijswijt |S| = o(2.756^n) (Corolario 5), donde min_{0 < x < 1} (1 + x + x^2)/x^(2/3) en x_0 = (sqrt(33) - 1)/8 es aprox. 2.7551, y reporta el tamaño de 512 de FunSearch en F_3^8.',
     'Distingue el rango de tensor bilineal R (recursivo de bloques no conmutativo sobre un anillo) del rango de borde o esquemas conmutativos al verificar sum_{r=1}^R (u_r . A)(v_r . B) w_r = A B en las n^6 ecuaciones de Brent.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Escalado de cuadrícula y rectas): Varía n de 3 a 8; la Lectura 1 pasa de 27 puntos (117 rectas) en F₃³ y 81 puntos (1,080 rectas) en F₃⁴ a 6,561 puntos (7,173,360 rectas) en F₃⁸.',
     'Experimento 2 (Exponente de recursión de bloques): Compara R = 49 (Strassen log₂ 7 = 2.8074) con R = 48 (log₄ 48 = 2.7925 si es bilineal sobre ℂ) y los valores hipotéticos R = 46, 47.',
     'Experimento 3 (Benchmarks reportados fijos): Fíjate que las Lecturas 3 y 4 son texto fijo que resume el cap set de 512, el techo de o(2.756ⁿ) y los 48 productos complejos.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Plantones no colineales en el huerto',
     'analogy_sub': 'Planta plantones para que ningún grupo de tres comparta una línea de visión recta',
     'force_a_title': 'Dimensión afín en F₃ⁿ (n)',
     'force_a_sub': 'Escala la cuadrícula de 27 puntos (117 rectas) a 6,561 puntos (7,173,360 rectas)',
     'force_b_title': 'Multiplicaciones escalares (R)',
     'force_b_sub': 'Compara el rango bilineal R de 4×4 frente al recursivo de Strassen 7² = 49',
     'threshold_title': 'Techo de slice-rank vs búsqueda de programas',
     'threshold_pass': 'Cap set de 512 de FunSearch en F₃⁸ y 48 productos complejos de AlphaEvolve, según lo reportado',
     'threshold_fail': 'La búsqueda por fuerza bruta enfrentaría unos 10^779 subconjuntos de tamaño 512',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL M.03-A · NATURE DOI 10.1038/s41586-023-06924-6',
     'body': 'Romera-Paredes et al. (2023) reportan que FunSearch busca programas para construir candidatos en vez de coordenadas brutas; la Figura 4b muestra la función de prioridad que genera 512 puntos en dimensión 8.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL M.03-B · UNA ANALOGÍA FLEXIBLE',
     'body': 'Comparar restricciones de secuencia con cap sets libres de rectas es solo una analogía: no implica métodos de diseño reales, no se ha probado en biología y no es asesoría médica.',
 },
}
