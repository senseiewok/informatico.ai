#!/usr/bin/env python3
"""Folio M.15 (MATH): Diagonal Ramsey Numbers, Paley P(17), Erdos Random Floors & Book Bounds."""
from __future__ import annotations

SLUG = 'm15'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1112/plms/s2-30.1.264',
    'fetched_on': '2026-11-21',
    'citing_publications': 2255,
    'supporting': 4,
    'mentioning': 845,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Ramsey 1930, "On a Problem of Formal Logic" '
        '(Proceedings of the London Mathematical Society, DOI 10.1112/plms/s2-30.1.264), fetched 2026-11-21: '
        '2,255 citing publications (4 supporting, 845 mentioning, 0 contrasting) and no retraction notice. '
        'These counts describe that foundational paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.15',
    'slug': 'm15',
    'pillar': 'math',
    'category_code': 'M',
    'parent_folios': ['M.03', 'M.13'],
    'lineage_mode': 'CONTINUATION · Extends M.03 Extremal Combinatorics & M.13 Graph Packing Bounds',
    'title': 'Diagonal Ramsey Numbers: Paley Colorings, Erdős Random Floors, the Book Algorithm & Open Gaps',
    'subtitle': (
        'How Frank Ramsey uncovered unavoidable order inside colored graphs, how Paul Erdős gave a three-page '
        'probabilistic lower bound, why seventeen quadratic residues settle four-cliques while five-cliques sit '
        'between forty-three and forty-six, and how an asymmetric book algorithm broke the base-four ceiling.'
    ),
    'date_published': '2026-11-21',
    'date_redated': '2026-11-21',
    'current_edition': 'REV 1.0',
    'status_badge': 'RAMSEY EXTREMAL BOUNDS · REV 1.0',
    'primary_kernel': 'skills/math/m15/verify_m15_ramsey_bounds.py',
    'governing_law': (
        'E[X_k(n, p)] = C(n, k)[p^C(k,2) + (1 − p)^C(k,2)] · '
        '√2 ≤ lim inf R(k,k)^(1/k) ≤ lim sup R(k,k)^(1/k) ≤ 4 − ε'
    ),
    'governing_law_latex': r"\mathbb{E}[X_k(n,p)] = \binom{n}{k}\left(p^{\binom{k}{2}} + (1-p)^{\binom{k}{2}}\right), \\ \sqrt{2} \le \liminf R(k,k)^{1/k}, \\ \limsup R(k,k)^{1/k} \le 4 - \varepsilon",
    'colophon': {
        'identifier': 'M.15 · Diagonal Ramsey Numbers & Book Bounds · REV 1.0',
        'kernels': 'Goodman K_6 Multiplicity · Paley P(17) over F_17 · Rational First-Moment Union Bound',
        'benchmarks': (
            'R(3, 3) = 6 (1,760 extremal K_6 colorings at 2 triangles) · R(4, 4) = 18 via P(17) · '
            '43 ≤ R(5, 5) ≤ 46 (OPEN) · n_1(5, 0.50) = 11 vs C(8, 4) = 70'
        ),
        'bridge': 'Extends M.03/M.13 · Probabilistic existence, algebraic pseudorandomness and asymmetric density boosting',
    },
    'sliders': [
        {
            'label': 'Clique Target Size (k)',
            'min': 3,
            'max': 10,
            'step': 1,
            'value': 5,
            'unit': 'k = ',
        },
        {
            'label': 'Red Edge Density (p)',
            'min': 0.20,
            'max': 0.80,
            'step': 0.05,
            'value': 0.50,
            'unit': 'p = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Small Settled Thresholds and Goodman Multiplicity, 1930–1959): Frank Ramsey '
            '(1930, DOI 10.1112/plms/s2-30.1.264) showed that every two-coloring of a large enough complete graph '
            'contains a monochromatic k-clique. On five vertices, a red pentagon C_5 and its blue pentagram complement avoid '
            'monochromatic triangles, whereas on K_6 Goodman’s degree identity (1959, DOI 10.1080/00029890.1959.11989408) '
            'gives T_mono = 20 − (1/2)∑ d_r(v)(5 − d_r(v)) ≥ 2 across all 32,768 colorings (attained 1,760 times), '
            'pinning R(3, 3) = 6. On eight vertices, the circulant step set {1, 4, 7} avoids red K_3 and blue K_4, while '
            'forced 3-regularity on K_9 gives odd degree sum 9 × 3 = 27, pinning R(3, 4) = 9.'
        ),
        (
            'Stage 2 (Quadratic Residues on F_17 and the Open Five-Clique Window, 1955–2026): Greenwood and Gleason '
            '(1955, DOI 10.4153/CJM-1955-001-4) colored K_17 by connecting u and v in red whenever (v − u) mod 17 lies '
            'in the quadratic residue set {1, 2, 4, 8, 9, 13, 15, 16}. Multiplication by non-residue 3 mod 17 swaps red '
            'and blue edges, yielding strongly regular Paley graph P(17) = SRG(17, 8, 3, 4) with zero monochromatic K_4 '
            'across all 2,380 four-subsets; combining with R(4, 4) ≤ R(3, 4) + R(4, 3) = 18 settles R(4, 4) = 18. By '
            'contrast, R(5, 5) stays open between 43 (Exoo 1989, DOI 10.1002/jgt.3190130113) and 46 (Angeltveit & McKay '
            '2026, DOI 10.1002/jgt.70029).'
        ),
        (
            'Stage 3 (Erdős First-Moment Floor, Convexity at p = 1/2, and Spencer’s Local Lemma, 1947–1975): Paul Erdős '
            '(1947, DOI 10.1090/S0002-9904-1947-08785-1) counted colorings at p = 1/2; this folio extends the same count to a general red probability p, giving '
            'expected monochromatic k-cliques E[X_k(n, p)] = C(n, k)[p^C(k,2) + (1 − p)^C(k,2)]. Whenever E[X_k(n, p)] < 1, '
            'at least one coloring avoids monochromatic K_k, so R(k, k) ≥ n_1(k, p) + 1. Convexity of p^m + (1 − p)^m '
            'minimizes E[X_k] at p = 0.50, yielding asymptotic base √2 ≈ 1.414214; Joel Spencer (1975, '
            'DOI 10.1016/0097-3165(75)90071-0) doubled the prefactor to (1 + o(1)) (√2/e) k 2^(k/2) via the Lovász Local Lemma.'
        ),
        (
            'Stage 4 (Asymmetric Book Algorithm, Tier T0–T1 Hypothesis, and Falsification Conditions, 1988–2026): '
            'Thomason (1988, DOI 10.1002/jgt.3190120406), Conlon (2009, DOI 10.4007/annals.2009.170.941), and Sah (2023, '
            'DOI 10.1215/00127094-2022-0048) shaved sub-exponential factors off Erdős–Szekeres C(2k − 2, k − 1) < 4^k. '
            'Campos, Griffiths, Morris, and Sahasrabudhe (2026, DOI 10.4007/annals.2026.203.3.4) achieved an exponential '
            'reduction R(k, k) ≤ (4 − ε)^k for a constant ε > 0 via an asymmetric book algorithm. Skewing p off 0.50 '
            'drops n_1(k, p) for every k from 5 to 10 on the 0.05 grid (from 100 at p = 0.50 to 71 at p = 0.45 and 17 at '
            'p = 0.20 when k = 10); Hypothesis (Tier T0–T1): that drop off p = 0.50 extends to larger k, while finite '
            'algebraic colorings beat n_1 + 1 at k = 3, 4, 5 and both R(5, 5) ∈ [43, 46] and whether lim R(k, k)^(1/k) '
            'exists inside [√2, 4 − ε] remain open. Any 43-vertex (K_5, K_5)-free coloring refutes '
            'R(5, 5) = 43; any family exceeding base √2 narrows the asymptotic gap from below.'
        ),
    ],
    'readouts': [
        {'label': 'First-Moment Floor n_1(k, p) + 1', 'value': 'R(5, 5) ≥ 12 (n_1 = 11, E = 0.902344)'},
        {
            'label': 'Binomial Ceiling & LLL Scale',
            'value': 'C(8, 4) = 70 · Spencer LLL 14.72 (asymptotic leading term, not a bound at this k)',
        },
        {
            'label': 'Finite Bracket (Published k ≤ 5; Folio Elementary Bounds k ≥ 6)',
            'value': '43 ≤ R(5, 5) ≤ 46 (Exoo 1989; Angeltveit–McKay 2026)',
        },
        {'label': 'Threshold Status & Open Horizon', 'value': 'OPEN FINITE WINDOW [43, 46] · BASE [√2, 4 − ε]'},
    ],
    'spec_plate': {
        'division': 'EXTREMAL & PROBABILISTIC COMBINATORICS / RAMSEY MULTIPLICITY & DENSITY',
        'title': 'Exhaustive K_6 Goodman Check, Paley P(17) over F_17 & Rational First-Moment Thresholds',
        'body': (
            'Scope boundary: verify_m15_ramsey_bounds.py recomputes offline from scratch all 32,768 two-colorings of K_6 '
            '(minimum 2 monochromatic triangles across 1,760 colorings), the Z_8 circulant {1, 4, 7} witness for R(3, 4) > 8, all 2,380 four-subsets of Paley P(17) for R(4, 4) > 17 (the matching upper bounds are the classical degree arguments, restated and not machine-checked), five-subset checks on Paley P(37) and P(41), and rational Fraction union '
            'bounds across k ∈ [3..10] and p ∈ [0.20..0.80]. The computer-assisted bounds R(5, 5) ≥ 43 (Exoo 1989), '
            'R(5, 5) ≤ 46 (Angeltveit & McKay 2026), and R(k, k) ≤ (4 − ε)^k (Campos et al. 2026) are reported from '
            'those published papers and are not re-derived by this script.'
        ),
        'meta': (
            'Primary anchors: Ramsey 1930 (DOI 10.1112/plms/s2-30.1.264) · Erdős 1947 '
            '(DOI 10.1090/S0002-9904-1947-08785-1) · Greenwood & Gleason 1955 (DOI 10.4153/CJM-1955-001-4) · '
            'Campos, Griffiths, Morris & Sahasrabudhe 2026 (DOI 10.4007/annals.2026.203.3.4) · '
            'Angeltveit & McKay 2026 (DOI 10.1002/jgt.70029)'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE M.15-A · WHY INTEGER PLATEAUS APPEAR AT k = 3 AND k = 4',
        'body': (
            'Although the continuous expectation E[X_k(n, p)] = C(n, k)[p^m + (1 − p)^m] attains a strict minimum at '
            'p = 0.50 for every k ≥ 3 and n ≥ k, its integer cutoff n_1(k, p) = max{n : E[X_k(n, p)] < 1} rounds down '
            'to whole vertices. At k = 3, E[X_3(4, 0.50)] = 4 × (1/8 + 1/8) = 1, so strict inequality < 1 holds only up '
            'to n_1 = 3 across the entire slider interval [0.20, 0.80]; at k = 4, n_1 = 6 stays flat across [0.40, 0.60]. '
            'From k = 5 through k = 10, the 0.05 step grid resolves a single peak at p = 0.50.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.15-B · PALEY QUADRATIC RESIDUES STOP AT FOUR-CLIQUES',
        'body': (
            'Paley graphs P(q) on prime powers q ≡ 1 (mod 4) look statistically random in edge density and eigenvalue '
            'spread, and P(17) reaches the sharp threshold 17 = R(4, 4) − 1. Yet Paley constructions do not settle '
            'R(5, 5): as checked offline by verify_m15_ramsey_bounds.py, on prime q = 37, P(37) avoids monochromatic '
            '5-cliques across all 435,897 five-subsets yet falls below Exoo’s 42-vertex coloring (1989, '
            'DOI 10.1002/jgt.3190130113), while on prime q = 41, P(41) already contains monochromatic 5-cliques, '
            'illustrating how subtle local correlations separate explicit algebraic graphs from uniform random colorings.'
        ),
    },
    'skill': {
        'filename': 'diagonal-ramsey-paley-book-bounds-SKILL.md',
        'name': 'diagonal-ramsey-paley-book-bounds',
        'description': (
            'AI-agnostic extremal and probabilistic combinatorics skill for diagonal Ramsey numbers R(k, k), Goodman '
            'triangle multiplicity, Paley P(17), rational Erdos first-moment floors, and asymmetric book bounds.'
        ),
        'rules': [
            (
                'Require strict inequality E[X_k(n, p)] = C(n, k) * (p^C(k,2) + (1 - p)^C(k,2)) < 1 in rational '
                'arithmetic when computing the first-moment witness n_1(k, p), since E = 1 (as at k = 3, n = 4, p = 0.50) '
                'permits constant-1 random variables with zero clique-free colorings.'
            ),
            (
                'Distinguish continuous expectation minimization at p = 0.50 from integer quantization plateaus of '
                'n_1(k, p) at k = 3 (n_1 = 3 across [0.20, 0.80]) and k = 4 (n_1 = 6 across [0.40, 0.60]).'
            ),
            (
                'Verify R(3, 3) = 6, R(3, 4) = 9, and R(4, 4) = 18 via explicit witnesses (C_5, Z_8 circulant {1, 4, 7}, '
                'and self-complementary Paley P(17) over F_17) paired with Goodman multiplicity and degree-sum parity.'
            ),
            (
                'Keep R(5, 5) explicitly labeled OPEN inside [43, 46] (Exoo 1989; Angeltveit & McKay 2026) and state the '
                'asymptotic root bracket as lim inf >= sqrt(2) and lim sup <= 4 - epsilon (Campos et al. 2026) without '
                'assuming the limit exists or inventing a numerical value for epsilon.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-21',
            'summary': (
                'REV 1.0 (Published 2026-11-21): Volume VII Mathematics monograph continuing Folios M.03 & M.13 across '
                'Ramsey (1930), Erdős–Szekeres (1935), Erdős (1947), Greenwood–Gleason (1955), Goodman (1959), Spencer '
                '(1975), Thomason (1988), Exoo (1989), McKay–Radziszowski (1995), Conlon (2009), Sah (2023), '
                'Campos–Griffiths–Morris–Sahasrabudhe (2026), and Angeltveit–McKay (2026).'
            ),
            'opus': (
                'Verification note: twelve primary journal DOIs were checked against Crossref and Scite on 2026-11-21 '
                'with zero retraction notices; skills/math/m15/verify_m15_ramsey_bounds.py recomputes all 32,768 K_6 '
                'colorings for R(3, 3) = 6, the Z_8 circulant witness for R(3, 4) > 8, all 2,380 four-subsets of Paley '
                'P(17) for R(4, 4) > 17 (the matching upper bounds for R(3, 4) = 9 and R(4, 4) = 18 are the classical '
                'degree arguments, restated and not machine-checked), five-subset checks on Paley P(37) and P(41), and '
                'rational Fraction union bounds across k = 3..10 and p = 0.20..0.80.'
            ),
        }
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '23 MIN READ',
    'word_count': '4,900 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '23 MIN READ',
    'word_count': '4,900 WORDS',
    'parent_folios': ['M.03', 'M.13'],
    'lineage_mode': 'CONTINUATION · Extends M.03 Extremal Combinatorics & M.13 Graph Packing Bounds',
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Cool Fact & Human Story: Seventeen Brass Pins, Coin Flips, and an Eighty-Eight-Year Ceiling',
    'act1_dropcap': (
        'Seventeen brass pins stand in a circle on an ash pegboard, linked across every pair by taut crimson or indigo '
        'silk threads. Inspect all two thousand three hundred eighty quartets of pins and not one quartet shares a '
        'single thread color. Add an eighteenth pin, however, and every possible lacing contains at least one solid '
        'crimson quartet or one solid indigo quartet. Frank Plumpton Ramsey showed in nineteen thirty that such '
        'monochromatic order is unavoidable in general, and Robert Greenwood and Andrew Gleason settled this '
        'eighteen-pin quartet threshold in nineteen fifty-five. Yet finding the threshold for five pins has resisted '
        'search for decades: today mathematicians know only that the five-pin threshold sits at forty-three, '
        'forty-four, forty-five, or forty-six. For general clique size k, Paul Erdős showed in nineteen forty-seven '
        'that tossing a fair coin for each thread yields exponential lower base √2, showing that a clique-free '
        'coloring exists without exhibiting one.'
    ),
    'act1_plain_bridge': (
        'In plain words, gather six strangers in a room. Either three of them have all met before, or three of them '
        'are mutual strangers. Chaos has a size limit: paint every link between enough dots in red or blue, and a '
        'single-color cluster of your chosen size will appear. The puzzle is how big the room can grow before that '
        'cluster becomes unavoidable. For clusters of three dots, six is the tipping point. For clusters of four dots, '
        'seventeen dots can dodge every four-dot group, while eighteen dots force one. For clusters of five dots, all '
        'modern computers have narrowed the tipping point to four whole numbers between forty-three and forty-six. At '
        'large cluster sizes, nobody knows the growth rate, though a book method posted as a preprint in 2023—eighty-eight '
        'years after the 1935 upper bound—and published in 2026 pushed the upper ceiling downward by an exponential step.'
    ),
    'act1_body': (
        'Ramsey introduced his theorem in Proceedings of the London Mathematical Society while studying decision '
        'procedures in formal logic (1930, DOI 10.1112/plms/s2-30.1.264). Five years later, Paul Erdős and George '
        'Szekeres (1935) gave a finite graph version in a paper on a combinatorial problem in geometry. '
        'By picking one pivot vertex and splitting its neighbors into red neighbors and blue neighbors, '
        'they bounded each threshold by the sum of two smaller thresholds, yielding a central binomial ceiling that '
        'grows near powers of four. Twelve years after that, Erdős (1947, DOI 10.1090/S0002-9904-1947-08785-1) flipped '
        'the problem upside down: instead of building a clever coloring by hand, he colored every edge independently by '
        'a fair coin toss and summed the average count of monochromatic cliques. Whenever that average stays below one, '
        'a valid coloring exists even if nobody can point to it.'
    ),
    'act1_stakes': (
        'For small cliques, algebraic symmetry outran random coin tosses. Robert Greenwood and Andrew Gleason (1955, '
        'DOI 10.4153/CJM-1955-001-4) built a seventeen-vertex coloring from quadratic residues modulo seventeen that '
        'settled the four-clique number at eighteen, while Adolph Goodman (1959, DOI 10.1080/00029890.1959.11989408) '
        'counted monochromatic triangles directly from vertex degrees. Brendan McKay and Stanisław Radziszowski (1995, '
        'DOI 10.1002/jgt.3190190304) settled the mixed four-versus-five threshold at twenty-five. On symmetric '
        'five-cliques, Geoffrey Exoo (1989, DOI 10.1002/jgt.3190130113) found a forty-two-vertex coloring and Vigleik '
        'Angeltveit and Brendan McKay (2026, DOI 10.1002/jgt.70029) lowered the upper ceiling to forty-six via linear '
        'programming and independent computer checks. Asymptotically, Joel Spencer (1975, DOI 10.1016/0097-3165(75)90071-0) '
        'doubled Erdős’s random floor, while Andrew Thomason (1988, DOI 10.1002/jgt.3190120406), David Conlon (2009, '
        'DOI 10.4007/annals.2009.170.941), and Ashwin Sah (2023, DOI 10.1215/00127094-2022-0048) shaved sub-exponential '
        'factors off powers of four before Marcelo Campos, Simon Griffiths, Robert Morris, and Julian Sahasrabudhe '
        '(2026, DOI 10.4007/annals.2026.203.3.4) lowered the exponential base itself below four.'
    ),
    'pullquote': (
        '"Tossing a fair coin for every edge gives exponential lower base √2, showing that a clique-free coloring '
        'exists without exhibiting one—while seventeen brass pins modulo seventeen settle four-cliques by quadratic symmetry."'
    ),
    'chronology': [
        (
            '1930',
            'Frank P. Ramsey publishes his finite and infinite partition theorems in formal logic '
            '(Proceedings of the London Mathematical Society, DOI 10.1112/plms/s2-30.1.264).'
        ),
        (
            '1935 & 1947',
            'Paul Erdős and George Szekeres derive the neighborhood pigeonhole recursion in Compositio Mathematica; '
            'Erdős introduces the probabilistic first-moment floor (Bulletin of the AMS, DOI 10.1090/S0002-9904-1947-08785-1).'
        ),
        (
            '1955 & 1959',
            'Robert Greenwood and Andrew Gleason settle the four-clique threshold at eighteen using quadratic residues '
            'modulo seventeen (DOI 10.4153/CJM-1955-001-4); Adolph Goodman derives the degree formula for monochromatic '
            'triangles (DOI 10.1080/00029890.1959.11989408).'
        ),
        (
            '1975–1995',
            'Joel Spencer doubles the probabilistic floor via the Lovász Local Lemma (DOI 10.1016/0097-3165(75)90071-0); '
            'Andrew Thomason obtains a polynomial upper factor (DOI 10.1002/jgt.3190120406); Geoffrey Exoo lifts the '
            'five-clique floor to forty-three (DOI 10.1002/jgt.3190130113); Brendan McKay and Stanisław Radziszowski '
            'settle four-versus-five at twenty-five (DOI 10.1002/jgt.3190190304).'
        ),
        (
            '2009–2023',
            'David Conlon (Annals of Mathematics, DOI 10.4007/annals.2009.170.941) and Ashwin Sah (Duke Mathematical '
            'Journal, DOI 10.1215/00127094-2022-0048) push quasirandomness upper factors to quasi-polynomial decay '
            'while keeping exponential base four.'
        ),
        (
            '2026',
            'Marcelo Campos, Simon Griffiths, Robert Morris, and Julian Sahasrabudhe publish the exponential upper '
            'improvement below base four in Annals of Mathematics (DOI 10.4007/annals.2026.203.3.4, preprint '
            'arXiv:2303.09521), and Vigleik Angeltveit and Brendan McKay narrow the five-clique ceiling to forty-six '
            '(Journal of Graph Theory, DOI 10.1002/jgt.70029, preprint arXiv:2409.15709).'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Switchboard Patch Cords, Convex Coin Bias & Book Subgraphs',
    'act2_analogy': (
        'Everyday analogy: Consider an old telephone switchboard where every pair of jacks is linked by either a '
        'crimson patch cord or an indigo patch cord. An operator scanning for a tangled group of five mutually '
        'cross-patched jacks pulls one master jack and sorts its remaining cords into a crimson bundle and an indigo '
        'bundle; whichever bundle holds at least half the board becomes the next search pool. A newer strategy instead builds, one jack at a time, a small group of mutually crimson jacks (the spine) that all share one large crimson neighborhood (the pages): a combinatorial book. Where the '
        'analogy stops: physical patch cords sit on a small fixed panel, whereas graph neighborhoods lose half their '
        'vertices at each balanced step and shift edge density dynamically across dozens of recursive stages.'
    ),
    'act2_plain_primer': (
        'Our interactive Ramsey workbench has two controls and mirrors, in the browser, the arithmetic of our rational Python verifier. The first '
        'slider sets Clique Target Size from three up to ten vertices, stepping from the settled three-clique and '
        'four-clique numbers through the open five-clique window and into asymptotic territory where only exponential '
        'bounds are known. The second slider adjusts Red Edge Density between twenty percent and eighty percent in '
        'five-percent steps, showing how biasing a random coloring away from fifty-fifty balance accelerates majority '
        'cliques and shrinks the largest graph size whose expected monochromatic clique count stays below one.'
    ),
    'distill_diagram': {
        'analogy_title': 'Two-Color Switchboard Bundles & Spine Books',
        'analogy_sub': 'Pigeonhole halving splits balanced boards; book spines harvest skewed red-dense pools',
        'force_a_title': 'Erdős First-Moment Union Floor n_1(k, p) + 1',
        'force_a_sub': 'Convexity of p^m + (1 − p)^m minimizes expected cliques at balanced p = 0.50 (base √2)',
        'force_b_title': 'Pigeonhole & Asymmetric Book Ceiling',
        'force_b_sub': 'Erdős–Szekeres C(2k − 2, k − 1) compressed exponentially to (4 − ε)^k by Campos et al. (2026)',
        'threshold_title': 'Settled Small Values vs Open Ramsey Regimes',
        'threshold_pass': 'Settled k = 3, 4: R(3, 3) = 6 (Goodman K_6) and R(4, 4) = 18 (Paley P(17) over F_17)',
        'threshold_fail': 'Open k ≥ 5: 43 ≤ R(5, 5) ≤ 46 and asymptotic root interval [√2, 4 − ε]',
    },
    'act2_intuition': (
        'Let K_n denote the complete graph on n vertices with C(n, 2) edges, each colored red with probability p and '
        'blue with probability 1 − p independently. A fixed k-vertex subset spans m = C(k, 2) = k(k − 1)/2 edges, so '
        'it forms a red K_k with probability p^m and a blue K_k with probability (1 − p)^m. By linearity of expectation '
        '—which holds even though overlapping k-subsets share edges—the expected number of monochromatic k-cliques is '
        'E[X_k(n, p)] = C(n, k)[p^m + (1 − p)^m]. Because X_k takes non-negative integer values, strict inequality '
        'E[X_k(n, p)] < 1 forces Pr(X_k = 0) > 0, meaning at least one red-blue coloring of K_n has zero monochromatic '
        'K_k and hence R(k, k) ≥ n + 1. Note why strict inequality < 1 is essential: at k = 3, n = 4, and p = 0.50, '
        'E[X_3(4, 0.50)] = 4 × (1/8 + 1/8) = 1, which still permits a coloring of K_4 with zero monochromatic triangles '
        '(such as a red 4-cycle C_4 with blue diagonals), yet E ≤ 1 by itself cannot rule out a constant-one distribution '
        'without inspecting higher moments or exhibiting an explicit witness.'
    ),
    'act2_deepening': (
        'Differentiating φ_m(p) = p^m + (1 − p)^m twice gives φ_m″(p) = m(m − 1)[p^(m−2) + (1 − p)^(m−2)] > 0 for '
        'm = C(k, 2) ≥ 3, so φ_m is strictly convex on [0, 1] with unique minimum 2^(1−m) at p = 1/2. Using Stirling’s '
        'bound C(n, k) ≤ n^k / k! < (1 / √(2πk)) (en/k)^k, setting p = 1/2 gives E[X_k(n, 1/2)] < 2 / √(2πk) < 1 for '
        'all k ≥ 3 whenever n ≤ (1/(e√2)) k 2^(k/2), anchoring Erdős’s 1947 base √2 ≈ 1.414214; Spencer (1975) applied '
        'the symmetric Lovász Local Lemma to '
        'weakly dependent k-subsets sharing at least two vertices, doubling the lower prefactor to (√2/e) k 2^(k/2). '
        'On the upper side, Erdős–Szekeres steps one vertex at a time, halving the surviving pool at worst and '
        'producing C(2k − 2, k − 1) < 4^(k−1). Campos, Griffiths, Morris, and Sahasrabudhe (2026) introduced a book algorithm that, without using quasirandomness, builds a large monochromatic book (a clique joined in one color to a common set of vertices) one step at a time through red, big-blue, and density-boost steps, giving R(k, k) ≤ (4 − ε)^k for a positive constant ε > 0.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Settled Small Thresholds k = 3 and k = 4 vs. Random Floors): Slide Clique Target Size k '
            'down to 3 and 4 at balanced Red Edge Density p = 0.50. At k = 3, the strict union floor gives R(3, 3) ≥ 4 '
            '(n_1 = 3) while C_5 and Goodman’s K_6 identity pin R(3, 3) = 6; at k = 4, the union floor gives R(4, 4) ≥ 7 '
            '(n_1 = 6) while Paley P(17) over F_17 and R(3, 4) + R(4, 3) = 18 settle R(4, 4) = 18.'
        ),
        (
            'Experiment 2 (The Open Five-Clique Window and Density Skew at k = 5): Return Clique Target Size to k = 5 '
            'and sweep Red Edge Density p from 0.50 toward 0.20 or 0.80. Watch n_1(5, p) peak at 11 when p = 0.50 '
            '(E = 462/512 = 0.902344, floor ≥ 12) and drop symmetrically to 10 at p = 0.45/0.55 and 6 at p = 0.20/0.80, '
            'while the published bracket highlights the four-integer open window 43 ≤ R(5, 5) ≤ 46.'
        ),
        (
            'Experiment 3 (High-k Exponential Chasm and Sharp Density Sensitivity at k = 10): Raise Clique Target Size '
            'to k = 10. At balanced p = 0.50, the rational union floor yields existence of a 100-vertex clique-free '
            'coloring (R(10, 10) ≥ 101; Spencer LLL 166.48, an asymptotic leading term, not a bound at this k) against '
            'C(18, 9) = 48,620; nudging p by just 0.05 to 0.45 or 0.55 drops n_1 from 100 to 71, and p = 0.20 drops it to 17.'
        ),
    ],
    'act4_title': 'Act IV — Imagining Humanity’s Future: Quasirandomness, LP/Computer Bounds & Open Ramsey Horizons',
    'act4_human_ai': (
        'Two contrasting ideas run through these bounds: the probabilistic method (Erdős 1947; Folio M.03), which '
        'shows a clique-free coloring exists by averaging over random colorings, and explicit algebraic witnesses '
        'such as Paley quadratic-residue graphs (Greenwood & Gleason 1955). On finite Ramsey instances, linear '
        'programming and large computer case checks narrow the remaining small thresholds, as in Angeltveit and '
        'McKay’s 2026 upper bound R(5, 5) ≤ 46 (DOI 10.1002/jgt.70029).'
    ),
    'act4_deepening': (
        'Under the Tier T0–T1 evidence discipline of this monograph, three layers stay strictly separated. First, '
        'our pure-Python script skills/math/m15/verify_m15_ramsey_bounds.py recomputes R(3, 3) = 6 (all 32,768 K_6 colorings) and the lower-bound witnesses for R(3, 4) > 8 (Z_8 circulant {1, 4, 7}) and R(4, 4) > 17 (all 2,380 four-subsets of Paley P(17)); it restates, but does not machine-check, the matching upper-bound arguments (K_9 odd degree sum 27, and 9 + 9 = 18); and it computes rational Fraction union bounds n_1(k, p) across k ∈ [3..10] and '
        'p ∈ [0.20..0.80], failing deterministically under --planted-defect when C_5, Z_8, P(17), or strict < 1 are '
        'corrupted. Second, the bounds 43 ≤ R(5, 5) ≤ 46 (Exoo 1989; Angeltveit & McKay 2026) and R(k, k) ≤ (4 − ε)^k '
        '(Campos, Griffiths, Morris & Sahasrabudhe 2026) are cited from peer-reviewed publications with ε > 0 kept '
        'symbolic as in the Annals abstract. Third, both the integer value of R(5, 5) ∈ {43, 44, 45, 46} and whether '
        'lim_{k→∞} R(k, k)^(1/k) exists inside [√2, 4 − ε] remain OPEN: exhibiting a 43-vertex (K_5, K_5)-free '
        'coloring would refute R(5, 5) = 43, whereas an explicit graph family exceeding exponential base √2 would '
        'falsify tightness of Erdős’s random lower base.'
    ),
    'cf_bridge': 'Extends M.03/M.13 · Probabilistic existence, algebraic pseudorandomness and asymmetric density boosting',
    'sources': [
        (
            'Ramsey, F. P. (1930). On a Problem of Formal Logic. Proceedings of the London Mathematical Society, '
            's2-30(1), 264–286. DOI: 10.1112/plms/s2-30.1.264.'
        ),
        (
            'Erdős, P., & Szekeres, G. (1935). A combinatorial problem in geometry. Compositio Mathematica, 2, 463–470.'
        ),
        (
            'Erdős, P. (1947). Some remarks on the theory of graphs. Bulletin of the American Mathematical Society, '
            '53(4), 292–294. DOI: 10.1090/S0002-9904-1947-08785-1.'
        ),
        (
            'Greenwood, R. E., & Gleason, A. M. (1955). Combinatorial Relations and Chromatic Graphs. Canadian Journal '
            'of Mathematics, 7, 1–7. DOI: 10.4153/CJM-1955-001-4.'
        ),
        (
            'Goodman, A. W. (1959). On Sets of Acquaintances and Strangers at any Party. The American Mathematical '
            'Monthly, 66(9), 778–783. DOI: 10.1080/00029890.1959.11989408.'
        ),
        (
            'Spencer, J. (1975). Ramsey’s theorem—A new lower bound. Journal of Combinatorial Theory, Series A, 18(1), '
            '108–115. DOI: 10.1016/0097-3165(75)90071-0.'
        ),
        (
            'Thomason, A. (1988). An upper bound for some Ramsey numbers. Journal of Graph Theory, 12(4), 509–517. '
            'DOI: 10.1002/jgt.3190120406.'
        ),
        (
            'Exoo, G. (1989). A lower bound for R(5, 5). Journal of Graph Theory, 13(1), 97–98. '
            'DOI: 10.1002/jgt.3190130113.'
        ),
        (
            'McKay, B. D., & Radziszowski, S. P. (1995). R(4, 5) = 25. Journal of Graph Theory, 19(3), 309–322. '
            'DOI: 10.1002/jgt.3190190304.'
        ),
        (
            'Conlon, D. (2009). A new upper bound for diagonal Ramsey numbers. Annals of Mathematics, 170(2), '
            '941–960. DOI: 10.4007/annals.2009.170.941.'
        ),
        (
            'Sah, A. (2023). Diagonal Ramsey via effective quasirandomness. Duke Mathematical Journal, 172(3), '
            '545–567. DOI: 10.1215/00127094-2022-0048.'
        ),
        (
            'Campos, M., Griffiths, S., Morris, R., & Sahasrabudhe, J. (2026). An exponential improvement for diagonal '
            'Ramsey. Annals of Mathematics, 203(3), 869–932 (preprint arXiv:2303.09521). DOI: 10.4007/annals.2026.203.3.4.'
        ),
        (
            'Angeltveit, V., & McKay, B. D. (2026). R(5, 5) ≤ 46. Journal of Graph Theory, 112(3), 198–208 '
            '(preprint arXiv:2409.15709). DOI: 10.1002/jgt.70029.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and '
            'classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
            '882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Diagonal Ramsey log-scale bounds '
        'comparing Erdos random floor, settled Paley P(17) at k = 4, open R(5, 5) in [43, 46], and C(2k-2, k-1) ceiling">\n'
        '            <line x1="48" y1="184" x2="352" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="48" y1="28" x2="48" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <text x="54" y="20" font-size="10.2" font-weight="600" fill="currentColor">Log₁₀ Bounds: Erdős Floor vs. Binomial / Book Ceiling</text>\n'
        '            <path id="tp-m15-ceil-curve" data-custom-curve="1" d="M 60 159 L 98 142 L 136 124 L 174 106 L 212 88 L 250 69 L 288 51 L 326 32" fill="none" stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="5,3"/>\n'
        '            <path id="tp-m15-floor-curve" data-custom-curve="1" d="M 60 164 L 98 157 L 136 149 L 174 143 L 212 137 L 250 131 L 288 125 L 326 119" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.3"/>\n'
        '            <rect id="tp-m15-floor-bar" x="126" y="149" width="16" height="35" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.45"/>\n'
        '            <rect id="tp-m15-ceil-bar" x="145" y="124" width="16" height="60" rx="2" fill="var(--tp-minium)" fill-opacity="0.32"/>\n'
        '            <circle id="tp-m15-point" cx="136" cy="149" r="5.5" fill="var(--tp-prussian)"/>\n'
        '            <text x="56" y="42" font-size="8.8" fill="var(--tp-minium)">Ceiling C(2k−2, k−1) · Book (4−ε)^k</text>\n'
        '            <text x="156" y="176" font-size="8.8" fill="var(--tp-verdigris)">Floor n_1(k, p) + 1</text>\n'
        '            <line x1="366" y1="24" x2="366" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="378" y="20" font-size="10.2" font-weight="600" fill="currentColor">Small Witnesses &amp; Open R(5, 5)</text>\n'
        '            <rect x="378" y="36" width="194" height="62" rx="6" fill="var(--tp-stone)" fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <text id="tp-m15-status-lbl" x="388" y="58" font-size="8.6" font-weight="600" fill="var(--tp-prussian)">k = 5, p = 0.50: floor ≥ 12 · C(8,4) = 70</text>\n'
        '            <text x="388" y="78" font-size="8.6" fill="var(--tp-verdigris)">Paley P(17): SRG(17,8,3,4) → R(4,4) = 18</text>\n'
        '            <rect x="378" y="112" width="194" height="58" rx="6" fill="var(--tp-verdigris)" fill-opacity="0.12" stroke="var(--tp-verdigris)" stroke-width="1.4"/>\n'
        '            <text x="388" y="134" font-size="8.8" font-weight="600" fill="var(--tp-prussian)">Open R(5, 5) ∈ [43, 46] · K_6 min K_3 = 2</text>\n'
        '            <text x="388" y="154" font-size="8.6" fill="var(--tp-minium)">Root base: √2 ≤ lim inf ≤ lim sup ≤ 4 − ε</text>\n'
        '            <text x="48" y="206" font-size="10" fill="var(--tp-verdigris)">Rational Fraction &amp; 32,768 K_6 checks · Recomputed offline by verify_m15_ramsey_bounds.py</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a seventeen-pin circular ash-wood pegboard for two-color Ramsey '
        'graph theory would look like: seventeen turned solid-brass pins laced with taut crimson-terracotta and '
        'Prussian-indigo silk threads beside two wooden thread spools and antique brass dividers on cream archival '
        'vellum over dark slate (artistic impression, not a measured physical specimen; exact structure and '
        'specifications are kept strictly intact in the deterministic Plate below)'
    ),
    'caption': (
        'Conceptual Vision Plate M.15-V (Imagining What It Would Look Like) · Conceptual visualization imagining '
        'what a seventeen-pin circular pegboard laced with crimson and Prussian-indigo silk threads would look like '
        '(artistic impression, not a measured structure or specification; exact structure and specifications are kept '
        'strictly intact in the deterministic Plate M.15-A and verify_m15_ramsey_bounds.py below).'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER EXTREMAL COMBINATORICS DISPATCH · RAMSEY NUMBERS & BOOK ALGORITHMS',
    'headline': 'Breaking the Eighty-Eight-Year Base-Four Ceiling While R(5, 5) Narrows to [43, 46]',
    'body': (
        'For eighty-eight years after Erdős and Szekeres (1935), until the 2023 preprint of Campos, Griffiths, Morris, '
        'and Sahasrabudhe (arXiv:2303.09521; published in 2026 in Annals of Mathematics, DOI 10.4007/annals.2026.203.3.4), '
        'upper bounds on diagonal Ramsey numbers R(k, k) remained at base 4 − o(1). Their asymmetric book algorithm '
        'lowered the exponential base to 4 − ε, giving R(k, k) ≤ (4 − ε)^k, while Angeltveit and McKay (2026, '
        'DOI 10.1002/jgt.70029) compressed R(5, 5) into [43, 46].'
    ),
}

META_3D = (
    'Diagonal Ramsey First-Moment Convexity & Exponential Growth Envelope',
    'X: Clique Target Size k · Z: Red Edge Density p · Y: Log₁₀ Clique-Free Threshold vs Ceiling',
)

ES_TRANSLATION = {
    'title_es': (
        'Números de Ramsey Diagonales: Grafos de Paley, Cotas Aleatorias de Erdős, el Algoritmo del Libro y Brechas Abiertas'
    ),
    'subtitle_es': (
        'Cómo Frank Ramsey halló orden inevitable en grafos coloreados, cómo Paul Erdős dio una cota inferior '
        'probabilística en tres páginas, por qué diecisiete residuos cuadráticos cierran las camarillas de cuatro '
        'mientras las de cinco quedan entre cuarenta y tres y cuarenta y seis, y cómo el algoritmo del libro bajó '
        'la base exponencial debajo de cuatro.'
    ),
    'why_es': (
        'Reunir a seis personas en una sala obliga a que tres se conozcan entre sí o a que tres sean desconocidas; '
        'sin embargo, para grupos de cinco personas el umbral sigue abierto entre cuarenta y tres y cuarenta y seis.'
    ),
    'plain_es': (
        'En palabras sencillas, reúnan a seis desconocidos en una sala. O bien tres ya se habían tratado antes, o '
        'bien tres no se conocen entre sí. El desorden tiene un tamaño máximo: si pintan de rojo o azul cada enlace '
        'entre suficientes puntos, aparecerá un grupo de un solo color del tamaño elegido. La pregunta es cuánto '
        'puede crecer la red antes de que ese grupo sea inevitable. Para grupos de tres puntos, seis es el umbral. '
        'Para grupos de cuatro puntos, diecisiete puntos logran esquivar cada cuarteto monocromático, pero dieciocho '
        'puntos fuerzan uno. Para grupos de cinco puntos, las computadoras actuales han acotado el umbral a cuatro '
        'enteros entre cuarenta y tres y cuarenta y seis. En tamaños grandes nadie conoce la tasa de crecimiento, '
        'aunque el método del libro—difundido como preprint en 2023, ochenta y ocho años después de la cota de 1935, '
        'y publicado en 2026—redujo exponencialmente ese techo superior.'
    ),
    'deep_es': (
        'En el argumento probabilístico de Erdős (1947, DOI 10.1090/S0002-9904-1947-08785-1), que da una cota inferior para los números de Ramsey (1930, DOI 10.1112/plms/s2-30.1.264), colorear cada arista de K_n en rojo con probabilidad p produce un '
        'conteo esperado E[X_k(n, p)] = C(n, k)[p^C(k,2) + (1 − p)^C(k,2)]. Cuando E[X_k(n, p)] < 1 en aritmética '
        'racional, existe al menos una coloración sin K_k monocromático, dando R(k, k) ≥ n_1(k, p) + 1 y base '
        'asintótica √2 ≈ 1.414214 (Spencer 1975, DOI 10.1016/0097-3165(75)90071-0, duplicó la constante del prefactor, no la base). '
        'Nuestro script fuera de línea comprueba las 32,768 coloraciones de K_6 con mínimo de 2 triángulos en 1,760 '
        'casos para R(3, 3) = 6 (Goodman 1959, DOI 10.1080/00029890.1959.11989408), el testigo circulante en Z_8 para '
        'R(3, 4) > 8 y los 2,380 subconjuntos de cuatro vértices del grafo de Paley P(17) sobre F_17 para R(4, 4) > 17 '
        '(Greenwood & Gleason 1955, DOI 10.4153/CJM-1955-001-4; las cotas superiores correspondientes para R(3, 4) = 9 y '
        'R(4, 4) = 18 son los argumentos clásicos de grados, enunciados aquí y no comprobados por máquina). Para k = 5 permanece abierta la '
        'ventana 43 ≤ R(5, 5) ≤ 46 (Exoo 1989, DOI 10.1002/jgt.3190130113; Angeltveit & McKay 2026, '
        'DOI 10.1002/jgt.70029), mientras Campos, Griffiths, Morris y Sahasrabudhe (2026, '
        'DOI 10.4007/annals.2026.203.3.4) obtuvieron R(k, k) ≤ (4 − ε)^k con ε > 0 constante. Tanto el entero '
        'R(5, 5) como la existencia de lim R(k, k)^(1/k) en [√2, 4 − ε] siguen abiertos.'
    ),
    'bridge_es': (
        'Extiende M.03 y M.13 a números de Ramsey diagonales: comprueba R(3, 3) = 6 y los testigos de cota inferior '
        'R(3, 4) > 8 en Z_8 y R(4, 4) > 17 mediante P(17) (con las cotas superiores clásicas enunciadas, no comprobadas '
        'por máquina), evalúa pisos racionales de Erdős y expone las brechas abiertas en R(5, 5) y en [√2, 4 − ε].'
    ),
 'act1_dropcap_es': 'Diecisiete pines de latón están dispuestos en círculo sobre un tablero de madera de fresno, conectados entre cada par por hilos de seda tensos en colores carmesí o índigo. Si revisas los dos mil trescientos ochenta cuartetos de pines, notarás que ni un solo cuarteto comparte un mismo color de hilo. Sin embargo, al añadir un decimoctavo pin, cualquier forma de entrelazarlos contendrá al menos un cuarteto completamente carmesí o uno completamente índigo. Frank Plumpton Ramsey demostró en mil novecientos treinta que este tipo de orden monocromático es inevitable en general, y Robert Greenwood y Andrew Gleason definieron este umbral de dieciocho pines para los cuartetos en mil novecientos cincuenta y cinco. No obstante, encontrar el umbral para cinco pines ha resistido la búsqueda durante décadas: hoy los matemáticos solo saben que el umbral de cinco pines se encuentra entre cuarenta y tres, cuarenta y cuatro, cuarenta y cinco o cuarenta y seis. Para un tamaño de clique k general, Paul Erdős demostró en mil novecientos cuarenta y siete que lanzar una moneda justa para cada hilo produce una base inferior exponencial √2, probando que existe un coloreo libre de cliques sin necesidad de exhibir uno.',
 'act1_body_es': 'Ramsey presentó su teorema en Proceedings of the London Mathematical Society mientras estudiaba procedimientos de decisión en lógica formal (1930, DOI 10.1112/plms/s2-30.1.264). Cinco años después, Paul Erdős y George Szekeres (1935) propusieron una versión de grafo finito en un artículo sobre un problema combinatorio en geometría. Al elegir un vértice pivote y dividir sus vecinos en vecinos rojos y vecinos azules, limitaron cada umbral mediante la suma de dos umbrales más pequeños, resultando en un techo binomial central que crece cerca de potencias de cuatro. Doce años más tarde, Erdős (1947, DOI 10.1090/S0002-9904-1947-08785-1) le dio la vuelta al problema: en lugar de construir un coloreo ingenioso a mano, coloreó cada arista de forma independiente mediante el lanzamiento de una moneda justa y sumó el conteo promedio de cliques monocromáticos. Siempre que ese promedio se mantenga por debajo de uno, existe un coloreo válido, aunque nadie pueda señalarlo.',
 'act1_stakes_es': 'Para cliques pequeños, la simetría algebraica superó a los lanzamientos aleatorios de moneda. Robert Greenwood y Andrew Gleason (1955, DOI 10.4153/CJM-1955-001-4) construyeron un coloreo de diecisiete vértices a partir de residuos cuadráticos módulo diecisiete que fijó el número de clique de cuatro en dieciocho, mientras que Adolph Goodman (1959, DOI 10.1080/00029890.1959.11989408) contó los triángulos monocromáticos directamente desde los grados de los vértices. Brendan McKay y Stanisław Radziszowski (1995, DOI 10.1002/jgt.3190190304) definieron el umbral mixto de cuatro contra cinco en veinticinco. En cuanto a los cliques simétricos de cinco, Geoffrey Exoo (1989, DOI 10.1002/jgt.3190130113) encontró un coloreo de cuarenta y dos vértices, y Vigleik Angeltveit y Brendan McKay (2026, DOI 10.1002/jgt.70029) bajaron el techo superior a cuarenta y seis mediante programación lineal y verificaciones computacionales independientes. Asintóticamente, Joel Spencer (1975, DOI 10.1016/0097-3165(75)90071-0) duplicó el piso aleatorio de Erdős, mientras que Andrew Thomason (1988, DOI 10.1002/jgt.3190120406), David Conlon (2009, DOI 10.4007/annals.2009.170.941) y Ashwin Sah (2023, DOI 10.1215/00127094-2022-0048) eliminaron factores subexponenciales de las potencias de cuatro antes de que Marcelo Campos, Simon Griffiths, Robert Morris y Julian Sahasrabudhe (2026, DOI 10.4007/annals.2026.203.3.4) bajaran la base exponencial misma por debajo de cuatro.',
 'pullquote_es': '"Lanzar una moneda justa para cada arista da una base inferior exponencial √2, demostrando que existe un coloreo libre de cliques sin necesidad de exhibirlo, mientras que diecisiete pines de latón módulo diecisiete definen los cliques de cuatro mediante simetría cuadrática".',
 'act2_analogy_es': 'Imagina una antigua central telefónica donde cada par de conectores está unido por un cable de parcheo carmesí o uno índigo. Un operador que busca un grupo enredado de cinco conectores conectados mutuamente extrae un conector maestro y clasifica los cables restantes en un haz carmesí y un haz índigo; el haz que contenga al menos la mitad del tablero se convierte en el siguiente grupo de búsqueda. Una estrategia más reciente construye, conector por conector, un grupo pequeño de conectores mutuamente carmesíes (la columna vertebral) que comparten un vecindario carmesí amplio (las páginas): un libro combinatorio. Aquí termina la analogía: los cables de parcheo físicos están en un panel pequeño y fijo, mientras que los vecindarios de grafos pierden la mitad de sus vértices en cada paso equilibrado y cambian la densidad de aristas dinámicamente a través de docenas de etapas recursivas.',
 'act2_plain_primer_es': 'Nuestro banco de trabajo interactivo de Ramsey tiene dos controles y refleja, en el navegador, la aritmética de nuestro verificador racional de Python. El primer deslizador ajusta el Tamaño Objetivo del Clique desde tres hasta diez vértices, avanzando desde los números ya establecidos de cliques de tres y cuatro, pasando por la ventana abierta de cliques de cinco y entrando en el territorio asintótico donde solo se conocen límites exponenciales. El segundo deslizador ajusta la Densidad de Aristas Rojas entre el veinte por ciento y el ochenta por ciento en pasos del cinco por ciento, para que veas cómo sesgar un coloreo aleatorio para alejarlo del equilibrio cincuenta-cincuenta acelera los cliques mayoritarios y reduce el tamaño máximo del grafo cuyo conteo esperado de cliques monocromáticos se mantiene por debajo de uno.',
 'act2_intuition_es': 'Sea K_n el grafo completo de n vértices con C(n, 2) aristas, donde cada una se colorea de rojo con probabilidad p y de azul con probabilidad 1 − p de forma independiente. Un subconjunto fijo de k vértices abarca m = C(k, 2) = k(k − 1)/2 aristas, por lo que forma una K_k roja con probabilidad p^m y una K_k azul con probabilidad (1 − p)^m. Por la linealidad de la esperanza —que se mantiene aunque los subconjuntos de k vértices se solapen y compartan aristas—, el número esperado de cliques monocromáticas es E[X_k(n, p)] = C(n, k)[p^m + (1 − p)^m]. Debido a que X_k toma valores enteros no negativos, una desigualdad estricta E[X_k(n, p)] < 1 obliga a que Pr(X_k = 0) > 0, lo que significa que al menos una coloración rojo-azul de K_n tiene cero K_k monocromáticas y, por lo tanto, R(k, k) ≥ n + 1. Fíjate por qué la desigualdad estricta < 1 es esencial: para k = 3, n = 4 y p = 0.50, E[X_3(4, 0.50)] = 4 × (1/8 + 1/8) = 1, lo cual todavía permite una coloración de K_4 con cero triángulos monocromáticos (como un ciclo rojo C_4 con diagonales azules); sin embargo, E ≤ 1 por sí solo no puede descartar una distribución constante en uno sin inspeccionar momentos superiores o presentar un testigo explícito.',
 'act2_deepening_es': 'Al derivar φ_m(p) = p^m + (1 − p)^m dos veces, obtenemos φ_m″(p) = m(m − 1)[p^(m−2) + (1 − p)^(m−2)] > 0 para m = C(k, 2) ≥ 3, por lo que φ_m es estrictamente convexa en [0, 1] con un mínimo único 2^(1−m) en p = 1/2. Usando la cota de Stirling C(n, k) ≤ n^k / k! < (1 / √(2πk)) (en/k)^k, al fijar p = 1/2 obtenemos E[X_k(n, 1/2)] < 2 / √(2πk) < 1 para todo k ≥ 3 siempre que n ≤ (1/(e√2)) k 2^(k/2), anclando la base de Erdős de 1947 en √2 ≈ 1.414214; Spencer (1975) aplicó el Lema Local de Lovász simétrico a subconjuntos de k vértices débilmente dependientes que comparten al menos dos vértices, duplicando el prefactor inferior a (√2/e) k 2^(k/2). Por el lado superior, Erdős–Szekeres avanza un vértice a la vez, reduciendo a la mitad el conjunto remanente en el peor de los casos y produciendo C(2k − 2, k − 1) < 4^(k−1). Campos, Griffiths, Morris y Sahasrabudhe (2026) introdujeron un algoritmo de libro que, sin usar cuasialgebraicidad, construye un libro monocromático grande (una clique unida en un solo color a un conjunto común de vértices) paso a paso mediante etapas de rojo, azul-grande y aumento de densidad, resultando en R(k, k) ≤ (4 − ε)^k para una constante positiva ε > 0.',
 'act4_human_ai_es': 'Dos ideas contrastantes atraviesan estas cotas: el método probabilístico (Erdős 1947; Folio M.03), que demuestra que existe una coloración libre de cliques mediante el promedio de coloraciones aleatorias, y los testigos algebraicos explícitos, como los grafos de residuos cuadráticos de Paley (Greenwood & Gleason 1955). En instancias finitas de Ramsey, la programación lineal y las verificaciones computacionales de casos extensos reducen los umbrales pequeños restantes, como en la cota superior de Angeltveit y McKay de 2026, R(5, 5) ≤ 46 (DOI 10.1002/jgt.70029).',
 'act4_deepening_es': 'Bajo la disciplina de evidencia Tier T0–T1 de esta monografía, tres capas se mantienen estrictamente separadas. Primero, nuestro script de Python puro skills/math/m15/verify_m15_ramsey_bounds.py recalcula R(3, 3) = 6 (todas las 32,768 coloraciones de K_6) y los testigos de la cota inferior para R(3, 4) > 8 (circulante Z_8 {1, 4, 7}) y R(4, 4) > 17 (todos los 2,380 subconjuntos de cuatro vértices de Paley P(17)); el script reafirma, pero no verifica mediante computadora, los argumentos de la cota superior correspondiente (suma de grados impares de K_9 igual a 27, y 9 + 9 = 18); además, calcula cotas de unión de Fracción racional n_1(k, p) para k ∈ [3..10] y p ∈ [0.20..0.80], fallando determinísticamente bajo --planted-defect cuando C_5, Z_8, P(17) o la desigualdad estricta < 1 están corruptos. Segundo, las cotas 43 ≤ R(5, 5) ≤ 46 (Exoo 1989; Angeltveit & McKay 2026) y R(k, k) ≤ (4 − ε)^k (Campos, Griffiths, Morris & Sahasrabudhe 2026) se citan de publicaciones revisadas por pares, manteniendo ε > 0 como un símbolo, tal como aparece en el resumen de Annals. Tercero, tanto el valor entero de R(5, 5) ∈ {43, 44, 45, 46} como la existencia de lim_{k→∞} R(k, k)^(1/k) dentro de [√2, 4 − ε] permanecen ABIERTOS: presentar una coloración de 43 vértices libre de (K_5, K_5) refutaría R(5, 5) = 43, mientras que una familia de grafos explícita que supere la base exponencial √2 falsificaría la precisión de la base inferior aleatoria de Erdős.',
 'disc_body_es': 'Durante ochenta y ocho años después de Erdős y Szekeres (1935), hasta el preprint de 2023 de Campos, Griffiths, Morris y Sahasrabudhe (arXiv:2303.09521; publicado en 2026 en Annals of Mathematics, DOI 10.4007/annals.2026.203.3.4), las cotas superiores de los números de Ramsey diagonales R(k, k) se mantuvieron en la base 4 − o(1). Su algoritmo de libro asimétrico redujo la base exponencial a 4 − ε, resultando en R(k, k) ≤ (4 − ε)^k, mientras que Angeltveit y McKay (2026, DOI 10.1002/jgt.70029) comprimieron R(5, 5) en el intervalo [43, 46].',
 'steps_es': [
     'Etapa 1 (Umbrales pequeños establecidos y multiplicidad de Goodman, 1930–1959): Frank Ramsey (1930, DOI 10.1112/plms/s2-30.1.264) demostró que cualquier coloración de dos colores de un grafo completo lo suficientemente grande contiene una clique monocromática de tamaño k. En cinco vértices, un pentágono rojo C_5 y su complemento pentagrama azul evitan los triángulos monocromáticos, mientras que en K_6 la identidad de grados de Goodman (1959, DOI 10.1080/00029890.1959.11989408) indica que T_mono = 20 − (1/2)∑ d_r(v)(5 − d_r(v)) ≥ 2 en todas las 32,768 coloraciones (alcanzado 1,760 veces), fijando R(3, 3) = 6. En ocho vértices, el conjunto de pasos circulantes {1, 4, 7} evita K_3 rojos y K_4 azules, mientras que la regularidad forzada de grado 3 en K_9 produce una suma de grados impar de 9 × 3 = 27, fijando R(3, 4) = 9.',
     'Etapa 2 (Residuos cuadráticos en F_17 y la ventana abierta de la clique de cinco, 1955–2026): Greenwood y Gleason (1955, DOI 10.4153/CJM-1955-001-4) colorearon K_17 conectando u y v en rojo siempre que (v − u) mod 17 pertenezca al conjunto de residuos cuadráticos {1, 2, 4, 8, 9, 13, 15, 16}. La multiplicación por el no residuo 3 mod 17 intercambia las aristas rojas y azules, produciendo el grafo de Paley fuertemente regular P(17) = SRG(17, 8, 3, 4) con cero K_4 monocromáticas en todos los 2,380 subconjuntos de cuatro vértices; al combinar esto con R(4, 4) ≤ R(3, 4) + R(4, 3) = 18, se establece que R(4, 4) = 18. Por el contrario, R(5, 5) permanece abierto entre 43 (Exoo 1989, DOI 10.1002/jgt.3190130113) y 46 (Angeltveit & McKay 2026, DOI 10.1002/jgt.70029).',
     'Etapa 3 (Suelo del primer momento de Erdős, convexidad en p = 1/2 y el Lema Local de Spencer, 1947–1975): Paul Erdős (1947, DOI 10.1090/S0002-9904-1947-08785-1) contó las coloraciones en p = 1/2; este folio extiende ese mismo conteo a una probabilidad roja general p, dando el número esperado de cliques monocromáticas E[X_k(n, p)] = C(n, k)[p^C(k,2) + (1 − p)^C(k,2)]. Siempre que E[X_k(n, p)] < 1, al menos una coloración evita las K_k monocromáticas, por lo que R(k, k) ≥ n_1(k, p) + 1. La convexidad de p^m + (1 − p)^m minimiza E[X_k] en p = 0.50, produciendo la base asintótica √2 ≈ 1.414214; Joel Spencer (1975, DOI 10.1016/0097-3165(75)90071-0) duplicó el prefactor a (1 + o(1)) (√2/e) k 2^(k/2) mediante el Lema Local de Lovász.',
     'Etapa 4 (Algoritmo de libro asimétrico, hipótesis Tier T0–T1 y condiciones de falsación, 1988–2026): Thomason (1988, DOI 10.1002/jgt.3190120406), Conlon (2009, DOI 10.4007/annals.2009.170.941) y Sah (2023, DOI 10.1215/00127094-2022-0048) eliminaron factores subexponenciales de la cota de Erdős–Szekeres C(2k − 2, k − 1) < 4^k. Campos, Griffiths, Morris y Sahasrabudhe (2026, DOI 10.4007/annals.2026.203.3.4) lograron una reducción exponencial R(k, k) ≤ (4 − ε)^k para una constante ε > 0 mediante un algoritmo de libro asimétrico. Desviar p de 0.50 reduce n_1(k, p) para cada k de 5 a 10 en la cuadrícula de 0.05 (de 100 en p = 0.50 a 71 en p = 0.45 y 17 en p = 0.20 cuando k = 10); Hipótesis (Tier T0–T1): que esa caída al alejarse de p = 0.50 se extiende a valores de k más grandes, mientras que las coloraciones algebraicas finitas superan n_1 + 1 en k = 3, 4, 5, y tanto R(5, 5) ∈ [43, 46] como la existencia de lim R(k, k)^(1/k) dentro de [√2, 4 − ε] permanecen abiertos. Cualquier coloración de 43 vértices libre de (K_5, K_5) refuta R(5, 5) = 43; cualquier familia que supere la base √2 reduce la brecha asintótica desde abajo.',
 ],
 'rules_es': [
     'Requiere una desigualdad estricta E[X_k(n, p)] = C(n, k) * (p^C(k,2) + (1 - p)^C(k,2)) < 1 en aritmética racional al calcular el testigo del primer momento n_1(k, p), ya que E = 1 (como en k = 3, n = 4, p = 0.50) permite variables aleatorias constantes en 1 con cero coloraciones libres de cliques.',
     'Distingue la minimización de la esperanza continua en p = 0.50 de las mesetas de cuantización entera de n_1(k, p) en k = 3 (n_1 = 3 en el intervalo [0.20, 0.80]) y k = 4 (n_1 = 6 en el intervalo [0.40, 0.60]).',
     'Verifica R(3, 3) = 6, R(3, 4) = 9 y R(4, 4) = 18 mediante testigos explícitos (C_5, circulante Z_8 {1, 4, 7} y Paley P(17) autocomplementario sobre F_17) junto con la multiplicidad de Goodman y la paridad de la suma de grados.',
     'Mantén R(5, 5) explícitamente etiquetado como ABIERTO dentro de [43, 46] (Exoo 1989; Angeltveit & McKay 2026) e indica el corchete de la raíz asintótica como lim inf >= sqrt(2) y lim sup <= 4 - epsilon (Campos et al. 2026) sin asumir que el límite exista ni inventar un valor numérico para epsilon.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Umbrales pequeños establecidos k = 3 y k = 4 frente a suelos aleatorios): Desliza el Tamaño de Clique Objetivo k hacia 3 y 4 con una Densidad de Aristas Rojas equilibrada p = 0.50. En k = 3, el suelo de unión estricto da R(3, 3) ≥ 4 (n_1 = 3), mientras que C_5 y la identidad de K_6 de Goodman fijan R(3, 3) = 6; en k = 4, el suelo de unión da R(4, 4) ≥ 7 (n_1 = 6), mientras que Paley P(17) sobre F_17 y R(3, 4) + R(4, 3) = 18 establecen R(4, 4) = 18.',
     'Experimento 2 (La ventana abierta de la clique de cinco y el sesgo de densidad en k = 5): Regresa el Tamaño de Clique Objetivo a k = 5 y desplaza la Densidad de Aristas Rojas p desde 0.50 hacia 0.20 o 0.80. Observa que n_1(5, p) alcanza su punto máximo en 11 cuando p = 0.50 (E = 462/512 = 0.902344, suelo ≥ 12) y cae simétricamente a 10 en p = 0.45/0.55 y a 6 en p = 0.20/0.80, mientras que el corchete publicado resalta la ventana abierta de cuatro enteros 43 ≤ R(5, 5) ≤ 46.',
     'Experimento 3 (Abismo exponencial de k alto y sensibilidad aguda de la densidad en k = 10): Sube el Tamaño de Clique Objetivo a k = 10. Con p = 0.50 equilibrado, el suelo de unión racional indica la existencia de una coloración libre de cliques de 100 vértices (R(10, 10) ≥ 101; Spencer LLL 166.48, un término líder asintótico, no una cota para este k) frente a C(18, 9) = 48,620; ajustar p solo 0.05 hacia 0.45 o 0.55 reduce n_1 de 100 a 71, y p = 0.20 lo reduce a 17.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Paquetes de Conmutadores de Dos Colores y Libros de Lomo',
     'analogy_sub': 'La división por el principio del palomar separa tableros equilibrados; los lomos de los libros recolectan conjuntos sesgados con alta densidad de rojo',
     'force_a_title': 'Suelo de Unión del Primer Momento de Erdős n_1(k, p) + 1',
     'force_a_sub': 'La convexidad de p^m + (1 − p)^m minimiza las cliques esperadas en p = 0.50 equilibrado (base √2)',
     'force_b_title': 'Techo del Palomar y del Libro Asimétrico',
     'force_b_sub': 'La cota de Erdős–Szekeres C(2k − 2, k − 1) fue comprimida exponencialmente a (4 − ε)^k por Campos et al. (2026)',
     'threshold_title': 'Valores Pequeños Establecidos frente a Regímenes de Ramsey Abiertos',
     'threshold_pass': 'k = 3, 4 establecidos: R(3, 3) = 6 (Goodman K_6) y R(4, 4) = 18 (Paley P(17) sobre F_17)',
     'threshold_fail': 'k ≥ 5 abierto: 43 ≤ R(5, 5) ≤ 46 e intervalo de raíz asintótica [√2, 4 − ε]',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL M.15-A · POR QUÉ APARECEN MESETAS ENTERAS EN k = 3 Y k = 4',
     'body': 'Aunque la esperanza continua E[X_k(n, p)] = C(n, k)[p^m + (1 − p)^m] alcanza un mínimo estricto en p = 0.50 para cada k ≥ 3 y n ≥ k, su corte entero n_1(k, p) = max{n : E[X_k(n, p)] < 1} se redondea hacia abajo a vértices completos. En k = 3, E[X_3(4, 0.50)] = 4 × (1/8 + 1/8) = 1, por lo que la desigualdad estricta < 1 se mantiene solo hasta n_1 = 3 en todo el intervalo del deslizador [0.20, 0.80]; en k = 4, n_1 = 6 permanece plano en [0.40, 0.60]. De k = 5 a k = 10, la cuadrícula de pasos de 0.05 resuelve un único pico en p = 0.50.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL M.15-B · LOS RESIDUOS CUADRÁTICOS DE PALEY SE DETIENEN EN CLIQUES DE CUATRO',
     'body': 'Los grafos de Paley P(q) en potencias de primos q ≡ 1 (mod 4) parecen estadísticamente aleatorios en densidad de aristas y dispersión de autovalores, y P(17) alcanza el umbral exacto 17 = R(4, 4) − 1. Sin embargo, las construcciones de Paley no resuelven R(5, 5): como se verificó fuera de línea con verify_m15_ramsey_bounds.py, en el primo q = 37, P(37) evita las 5-cliques monocromáticas en todos los 435,897 subconjuntos de cinco vértices, pero queda por debajo de la coloración de 42 vértices de Exoo (1989, DOI 10.1002/jgt.3190130113), mientras que en el primo q = 41, P(41) ya contiene 5-cliques monocromáticas, ilustrando cómo las sutiles correlaciones locales separan los grafos algebraicos explícitos de las coloraciones aleatorias uniformes.',
 },
}
