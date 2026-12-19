#!/usr/bin/env python3
"""Folio M.19 (MATH): Post-Quantum Lattice Cryptography: NIST FIPS 203 (ML-KEM) and Module-LWE."""
from __future__ import annotations

SLUG = 'm19'

PILLAR = 'math'

FOLIO = {'folio_id': 'M.19',
 'slug': 'm19',
 'pillar': 'math',
 'category_code': 'M',
 'parent_folios': ['M.03', 'M.14'],
 'lineage_mode': 'CONTINUATION · Extends M.03 Bilinear Algebra & M.14 High-Dimensional Lattice Geometry',
 'title': 'Post-Quantum Lattice Cryptography: NIST FIPS 203 (ML-KEM) and Module-LWE',
 'subtitle': 'How Shor’s 1994 factoring algorithm threatens classical public-key locks, and how NIST FIPS 203 hides a secret vector inside 768-dimensional polynomial lattices obscured by centered binomial noise.',
 'date_published': '2026-12-01',
 'date_redated': '2026-12-01',
 'current_edition': 'REV 1.0',
 'status_badge': 'POST-QUANTUM LATTICES · REV 1.0',
 'primary_kernel': 'tools/folios/math/m19.py',
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'governing_law': 'b = A s + e (mod q) · q = 3329 · n = 256 · k ∈ {2, 3, 4} (NIST FIPS 203)',
 'governing_law_latex': r"b = A s + e \pmod{q}, \\ q = 3329, \quad n = 256, \\ k \in \{2,3,4\} \;(\text{NIST FIPS 203})",
 'colophon': {'identifier': 'M.19 · NIST FIPS 203 ML-KEM & Module-LWE Lattices',
              'kernels': 'Module-LWE b = A s + e (mod 3329) over R_q = ℤ_3329[X]/(X²⁵⁶ + 1)',
              'benchmarks': 'ML-KEM-768: k = 3 · q = 3329 · n = 256 · NIST security category 3 · '
                            'decapsulation failure 2^−164.8 (FIPS 203, Table 1)',
              'bridge': 'Extends M.03/M.14 · Egg carton in fog (analogy) ↔ post-quantum key exchange'},
 'sliders': [{'label': 'Module-LWE Lattice Rank (k_rank × 256)',
              'min': 2,
              'max': 4,
              'step': 1,
              'value': 3,
              'unit': 'k = '},
             {'label': 'Centered Binomial Noise Width (η_noise)',
              'min': 2,
              'max': 3,
              'step': 1,
              'value': 2,
              'unit': 'η = '}],
 'steps': ["Stage 1 (Shor's Quantum Period-Finding): Shor's 1994 algorithm would let a large "
           'fault-tolerant quantum computer (Folio P.11) find the period r of a^x mod N in time '
           'polynomial in log N, which would break RSA and elliptic-curve cryptography. No '
           'quantum computer able to do this for cryptographic key sizes has been reported.',
           'Stage 2 (Module Learning With Errors, NIST FIPS 203 ML-KEM): The public key b = A s '
           '+ e (mod q = 3329) over the ring R_q = ℤ_q[X]/(X²⁵⁶ + 1) hides the secret s behind '
           'small centered binomial noise e. Its security rests on the presumed hardness of '
           'module lattice problems; Regev (2009) showed that plain LWE is at least as hard, '
           'under a quantum reduction, as certain worst-case lattice problems.',
           'Stage 3 (Parameter Balance & Decapsulation Failure Bound): FIPS 203 sets n = 256 '
           'and prime modulus q = 3329 across three parameter sets (ML-KEM-512, -768, -1024) with '
           'module ranks k = 2, 3, 4 and noise widths η₁ = 3, 2, 2 and η₂ = 2. Larger rank expands '
           'the lattice dimension from 512 to 1,024, while bounded binomial noise keeps '
           'decapsulation failure probabilities at 2^−138.8, 2^−164.8, and 2^−174.8 (Table 1).',
           'Stage 4 (Implementation & Formal Verification Boundary): open-quantum-safe/liboqs is '
           'an open-source library of post-quantum algorithms. Hardness assumptions about lattices '
           'do not by themselves make an implementation bug-free; verifying cryptographic code is '
           'a separate engineering task (see Folio M.12 for reading machine-checked proofs).'],
 'readouts': [{'label': 'ML-KEM-768 Security (FIPS 203)',
               'value': 'NIST security category 3 (k = 3, fixed reference)'},
              {'label': 'Polynomial Ring Modulus (FIPS 203)',
               'value': 'q = 3329 over R_q = ℤ_q[X]/(X²⁵⁶ + 1) (fixed)'},
              {'label': 'Noise Widths (FIPS 203, Table 2)',
               'value': 'η₁ = 3, 2, 2 (k = 2, 3, 4); η₂ = 2 (fixed)'},
              {'label': 'ML-KEM-768 Decapsulation Failure',
               'value': '2^−164.8 (FIPS 203, Table 1, fixed)'}],
 'spec_plate': {'division': 'POST-QUANTUM CRYPTOGRAPHY / NIST FIPS 203 (ML-KEM)',
                'title': 'Module-LWE Lattice Key Encapsulation & FIPS 203 Parameter Sets',
                'body': 'NIST FIPS 203 (ML-KEM-512, -768, -1024; q = 3329, R_q = ℤ_q[X]/(X²⁵⁶ + 1)) '
                        'post-quantum lattice key encapsulation, of which open-quantum-safe/liboqs is '
                        'one open-source implementation.',
                'meta': 'Parameters checked against FIPS 203 (Tables 1–2); teaching model only, not a '
                        'security audit'},
 'sidenote_1': {'kicker': 'SIDENOTE M.19-A · CROSS-FIELD ANALOGY · A 768-DIMENSIONAL EGG CARTON IN THICK FOG',
                'body': 'Why is ML-KEM thought to resist quantum computers? Picture an egg carton '
                        'stretched across 768 dimensions: the secret is a grid point, the public '
                        'key drops you near it in fog (+e), and finding the nearest valley without '
                        'the secret is believed to be hard for classical and quantum computers '
                        'alike. That belief rests on decades of cryptanalysis, not on a proof.'},
 'sidenote_2': {'kicker': 'SIDENOTE M.19-B · FROM REGEV LWE TO MODULE-LWE IN FIPS 203',
                'body': 'Oded Regev (2009, DOI 10.1145/1568318.1568324) gave a worst-case to '
                        'average-case quantum reduction for plain Learning With Errors (LWE). '
                        'Practical internet key exchange needed smaller keys and fast '
                        'number-theoretic transforms, so FIPS 203 uses Module-LWE over '
                        'degree-256 cyclotomic polynomials modulo 3329. That ring structure '
                        'shrinks keys while keeping a structured lattice problem.'},
 'skill': {'filename': 'mlkem-module-lwe-lattices-SKILL.md',
           'name': 'mlkem-module-lwe-lattices',
           'description': 'AI-agnostic post-quantum cryptography skill for NIST FIPS 203 ML-KEM '
                          'Module-LWE parameters, ring arithmetic, and failure bounds.',
           'rules': ['Configure Module-LWE over polynomial ring R_q = Z_q[X]/(X^256 + 1) with '
                     'prime modulus q = 3329 and module rank k in {2, 3, 4} (ML-KEM-512/768/1024).',
                     'Take decapsulation failure rates from FIPS 203 Table 1 (2^-138.8, '
                     '2^-164.8 and 2^-174.8 for ML-KEM-512/768/1024) and noise widths from Table '
                     '2 (eta1 = 3, 2, 2; eta2 = 2) rather than deriving them from a rule of '
                     'thumb.',
                     'State plainly that lattice hardness rests on decades of cryptanalysis '
                     'rather than a mathematical impossibility proof, and distinguish formal '
                     'hardness reductions from bug-free code implementations.']},
 'revisions': [{'edition': 'REV 1.0',
                'date': '2026-12-01',
                'summary': 'REV 1.0 (Published 2026-12-01): Dedicated standalone Folio M.19 for '
                           'NIST FIPS 203 (ML-KEM) post-quantum lattice key encapsulation and '
                           'Module-LWE, separated from Folio M.12 (Reading a Machine-Checked Proof) '
                           'so both topics stand cleanly on their own.',
                'opus': 'All FIPS 203 parameters (Tables 1–2: q = 3329, n = 256, k in {2,3,4}, '
                        'failure rates) and Regev 2009 DOI 10.1145/1568318.1568324 preserved '
                        'from the prior M.12 ML-KEM chapters.'}],
 'volume': 7,
 'volume_code': 'VOL. 07',
 'reading_time': '22 MIN READ',
 'word_count': '4,800 WORDS',
 'scite': {'doi': '10.1145/1568318.1568324',
           'fetched_on': '2026-11-08',
           'citing_publications': 2512,
           'supporting': 0,
           'mentioning': 708,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Regev 2009 (DOI 10.1145/1568318.1568324), checked '
                      '2026-11-08 [observed: Scite ML citation classification, accessed '
                      '2026-11-08]: 2,512 citing publications (0 supporting, 708 mentioning, '
                      '0 contrasting) and 0 retractions. These counts describe that one paper, '
                      'not this folio.'}}

LONGFORM_DATA = {'reading_time': '22 MIN READ',
 'word_count': '4,800 WORDS',
 'parent_folios': ['M.03', 'M.14'],
 'lineage_mode': 'CONTINUATION · Extends M.03 Bilinear Algebra & M.14 High-Dimensional Lattice Geometry',
 'why_it_matters': 'A 768-dimensional grid wrapped in small noise hides a private key; as far as '
                   'is publicly known, neither classical nor quantum computers find the nearest '
                   'grid point efficiently. That belief rests on decades of cryptanalysis, not on '
                   'a proof.',
 'scite': {'doi': '10.1145/1568318.1568324',
           'fetched_on': '2026-11-08',
           'citing_publications': 2512,
           'supporting': 0,
           'mentioning': 708,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Regev 2009 (DOI 10.1145/1568318.1568324), checked '
                      '2026-11-08 [observed: Scite ML citation classification, accessed '
                      '2026-11-08]: 2,512 citing publications (0 supporting, 708 mentioning, '
                      '0 contrasting) and 0 retractions. These counts describe that one paper, '
                      'not this folio.'},
 'act1_title': "Act I — Cool Fact & Human Story: Why Quantum Computers Threaten Today's Internet "
               'Locks, and Why Cryptographers Turned to 768-Dimensional Lattices',
 'act1_dropcap': 'Mathematician Peter Shor circulated a paper in 1994 showing that a large enough '
                 'quantum computer could factor huge integers in polynomial time. That result '
                 'shook the foundation of internet privacy. Everyday bank logins, software '
                 'updates, and private messages all lean on the difficulty of factoring or '
                 'discrete logarithms. No quantum machine able to break cryptographic keys exists '
                 'today, yet encrypted traffic recorded now could be stored and opened years '
                 'later if one arrives. Faced with that long shadow, cryptographers looked for a '
                 'lock without any hidden periodic cycle for a quantum Fourier transform to '
                 'exploit. After thirty years of public cryptanalysis, the National Institute of '
                 'Standards and Technology issued a 2024 standard built from high-dimensional '
                 'grids and deliberate small noise. Geometry and controlled randomness took over '
                 'the job that prime multiplication once held.',
 'act1_plain_bridge': 'Every time you log into your bank or send a private message, your privacy '
                      'depends on a mathematical padlock. Classical locks work like a one-way '
                      'street where multiplying prime numbers is effortless, yet reversing the '
                      'product takes ordinary computers too long. A large future quantum computer '
                      'could exploit repeating number patterns to pick those older locks quickly. '
                      'To prepare ahead of time, cryptographers built a post-quantum lock around '
                      'crystal lattices across hundreds of dimensions. Picture a giant egg carton '
                      'floating in 768 dimensions and hidden behind thick fog. Dropping a marble '
                      'near a private grid point is fast, while recovering that specific valley from '
                      'the foggy coordinates alone has resisted known quantum algorithms. In 2024, '
                      'the National Institute of Standards and Technology issued Federal Information '
                      'Processing Standard 203 for module-lattice key encapsulation. No cryptographic '
                      'standard promises eternal safety, yet lattices offer a well-studied path today.',
 'act1_body': 'In August 2024 the National Institute of Standards and Technology published FIPS 203, '
              'the Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM). It draws on '
              "Oded Regev's Learning With Errors problem (Journal of the ACM, DOI "
              '10.1145/1568318.1568324), with open-source code in '
              'https://github.com/open-quantum-safe/liboqs. FIPS 203 fixes polynomial '
              'degree 256 and prime modulus 3329 across three parameter sets: '
              'ML-KEM-512, ML-KEM-768, and ML-KEM-1024, for security categories '
              '1, 3, and 5. In ML-KEM-768, the public key hides a short secret polynomial '
              'vector inside a 768-dimensional grid perturbed by small centered binomial noise. '
              'Its security rests on the presumed hardness of module lattice problems. Regev '
              'showed that plain LWE is at least as hard, under a quantum reduction, as certain '
              'worst-case lattice problems, though no one has proved unconditional hardness.',
 'act1_stakes': 'Encrypted traffic recorded on public networks today could be read decades later '
                'if its key exchange falls, a risk called harvest-now, decrypt-later. Moving '
                'protocols to ML-KEM balances three constraints: keys must fit standard network '
                'packets, arithmetic must take microseconds on phones and servers, and decryption '
                'failures must stay rare. Wider noise hides the secret better against lattice '
                'reduction, yet too much noise makes legitimate receivers decode the wrong key.',
 'pullquote': '"Unlike factoring or elliptic curves, lattice problems strip away the cyclic '
              'periodicity that Shor’s quantum Fourier transform exploits—leaving attackers to '
              'search for tiny vectors across hundreds of noisy dimensions."',
 'chronology': [('1994',
                 'Peter Shor publishes polynomial-time quantum algorithms for factoring and '
                 'discrete logarithms, exposing RSA and elliptic-curve key exchange to future '
                 'fault-tolerant quantum computers.'),
                ('2005–2009',
                 'Oded Regev introduces the Learning With Errors (LWE) problem and gives a '
                 'worst-case to average-case quantum lattice reduction (Journal of the ACM, DOI '
                 '10.1145/1568318.1568324).'),
                ('2016–2022',
                 'NIST runs an open multi-round post-quantum cryptography standardization process, '
                 'selecting CRYSTALS-Kyber (a Module-LWE construction) for key encapsulation.'),
                ('2024',
                 'NIST publishes FIPS 203 (ML-KEM) at modulus 3329 and degree 256; open-source '
                 'libraries such as open-quantum-safe/liboqs implement the three parameter sets.')],
 'act2_title': 'Act II — Cross-Field Intuition: A 768-Dimensional Egg Carton in Thick Fog',
 'act2_intuition': 'Why can a quantum computer factor integers efficiently while lattice '
                   'problems resist it? RSA and elliptic-curve cryptography rest on abelian groups '
                   'whose hidden periodicity a^(x+r) = a^x mod N can be extracted by Shor’s '
                   'quantum Fourier transform. Module-LWE works over the polynomial quotient ring '
                   'R_q = ℤ_q[X]/(X²⁵⁶ + 1) with q = 3329 and module rank k = 3 in ML-KEM-768. '
                   'The public key b = A s + e (mod q) hides the secret vector s behind small '
                   'centered binomial noise e. Recovering s from (A, b) can be phrased as a '
                   'closest-vector or shortest-vector problem on a lattice of dimension 768, and '
                   'known classical and quantum attacks use lattice basis reduction and sieving '
                   'with no exponential quantum speedup known. That is strong empirical evidence, '
                   'not an unconditional hardness proof.',
 'act2_deepening': 'Regev (2009) showed that solving average-case LWE would let one solve '
                   'certain worst-case lattice problems with a quantum algorithm; analogous '
                   'module and ring reductions motivate practical schemes such as ML-KEM. In this '
                   "folio's controls, raising the module rank k from 2 to 4 expands the "
                   'dimension of the underlying lattice from 512 to 1,024, which steeply raises '
                   'the cost of block Korkine–Zolotarev (BKZ) lattice reduction. FIPS 203 fixes '
                   'the noise widths (η₁ = 3 for ML-KEM-512 and 2 for ML-KEM-768 and -1024; '
                   'η₂ = 2) and records decapsulation failure probabilities of 2^−138.8, '
                   '2^−164.8, and 2^−174.8 across the three parameter sets.',
 'act2_analogy': 'Picture an egg carton stretching across 768 dimensions, blanketed in thick '
                 'fog. Holding the secret key means knowing the integer coordinates of one '
                 'chosen valley. The public key adds a small nudge into that fog and hands an '
                 'outsider only the blurred position. With the private key, the receiver snaps '
                 'back to the right valley; without it, an attacker faces exponentially many '
                 'neighboring dimples. Where the analogy stops: rolling downhill finds a valley '
                 'in a flat two-dimensional carton, whereas high-dimensional lattices wrap modulo '
                 '3329 and defeat local descent.',
 'act2_plain_primer': 'To explore how this post-quantum lock balances margin against decoding '
                      'risk, use the two controls in the Deep Lab below. The first slider sets '
                      'the module lattice rank between two (ML-KEM-512, security category 1), '
                      'three (ML-KEM-768, category 3), and four (ML-KEM-1024, category 5), '
                      'expanding the grid dimension from 512 to 1,024. The second slider steps '
                      'the centered binomial noise width between 2 and 3, matching the narrow '
                      'noise budget in FIPS 203 Table 2. Moving both controls highlights the '
                      'design tension: enough noise to mask secret coordinates, yet small enough '
                      'noise to keep decryption failures rare. The readout cards quote fixed '
                      'FIPS 203 reference figures and serve as a teaching aid, not a '
                      'cryptanalytic estimator.',
 'distill_diagram': {'analogy_title': 'The 768-Dimensional Egg Carton',
                     'analogy_sub': 'Retrieving a marble dropped into foggy high-dimensional '
                                    'valleys',
                     'force_a_title': 'Lattice Module Rank k',
                     'force_a_sub': 'Scales crystal dimension from 512D to 1024D against known '
                                    'SVP attacks',
                     'force_b_title': 'Binomial Noise Width η',
                     'force_b_sub': 'Injects cryptographic fog while bounding decryption failure '
                                    'risk',
                     'threshold_title': 'Quantum Resistance vs. Decryption Flaw',
                     'threshold_pass': 'ML-KEM-768: NIST category 3, decapsulation failure '
                                       '2^−164.8 (FIPS 203)',
                     'threshold_fail': 'Insufficient lattice dimension or unbounded noise causes '
                                       'failure'},
 'walkthrough': ['Experiment 1 (2D Lattice Basis Puzzle): In the playground below, click a grid '
                 'point, raise the noise slider, and toggle Private Good Basis against Attacker '
                 'Skewed Basis to watch skewed rounding jump to a neighboring point.',
                 'Experiment 2 (Module-LWE Rank Label k): Open the Deep Lab and step Lattice Rank '
                 'k across 2 (ML-KEM-512, category 1), 3 (ML-KEM-768, category 3), and 4 '
                 '(ML-KEM-1024, category 5); the slider updates the k = label and illustrative surface.',
                 'Experiment 3 (Noise Width Label η & Fixed Reference Cards): Step η between 2 and '
                 '3 (the FIPS 203 Table 2 values: η₁ = 3, 2, 2; η₂ = 2); the four readout cards '
                 'remain fixed reference text from FIPS 203 Tables 1–2.'],
 'act4_title': "Act IV — Imagining Humanity's Future: Post-Quantum Privacy & Open Implementations",
 'act4_human_ai': 'Open-source post-quantum libraries such as '
                  'https://github.com/open-quantum-safe/liboqs bring NIST FIPS 203 (ML-KEM) into '
                  'real TLS handshakes, SSH connections, and hardware security modules. Yet '
                  'standardizing the underlying lattice mathematics is only half the bridge: '
                  'constant-time implementations free of timing side channels and memory-safety '
                  'bugs require disciplined engineering audits and machine-checked verification. '
                  'For a hands-on guide to inspecting machine-checked proofs in Lean 4, see '
                  'companion Folio M.12 (../m12/#reading-proof-m12).',
 'act4_deepening': 'An open engineering problem is linking Module-LWE reductions to '
                   'machine-checked code in deployed libraries. Pairing lattice geometry (see '
                   'Folio M.14) with formal verification tools lets engineers check mathematical '
                   'specifications and constant-time C or Rust code against explicit models, '
                   'while unmodeled physical side channels still need hardware testing.',
 'cf_bridge': 'Volume VII Post-Quantum Lattice Monograph (extends M.03 & M.14): Module-LWE key '
              'encapsulation and FIPS 203 parameter bounds.',
 'sources': ['Regev, O. (2009). On lattices, learning with errors, random linear codes, and '
             'cryptography. Journal of the ACM, 56(6), 1–40. DOI: 10.1145/1568318.1568324.',
             'National Institute of Standards and Technology (2024). Module-Lattice-Based '
             'Key-Encapsulation Mechanism Standard. FIPS 203. '
             'https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf.',
             'Open Quantum Safe Project. liboqs: C library for prototyping and experimenting '
             'with quantum-resistant cryptography. GitHub: https://github.com/open-quantum-safe/liboqs.',
             'Companion Folio M.12 (../m12/#reading-proof-m12): Reading a Machine-Checked Proof '
             'for how formal proof assistants check mathematical arguments and where those '
             'checks stop.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Shor periodic '
        'factoring contrast panel and NIST FIPS 203 ML-KEM Module-LWE Crystal Lattice '
        '(illustration, not data)">\n'
        '            <line x1="35" y1="188" x2="645" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">Classical Abelian Period vs. Lattice Geometry</text>\n'
        '            <g transform="translate(56, 46)">\n'
        '              <rect x="0" y="0" width="235" height="46" rx="6" fill="var(--tp-stone)" '
        'fill-opacity="0.3" stroke="var(--tp-minium)" stroke-width="1.8"/>\n'
        '              <text x="12" y="20" font-size="9.5" font-weight="600" '
        'fill="var(--tp-minium)">Shor Period-Finding (a^x mod N)</text>\n'
        '              <text x="12" y="36" font-size="9" '
        'fill="var(--tp-graphite)">Hidden cycle vulnerable to QFT</text>\n'
        '              <path d="M 16 92 Q 44 62, 72 92 T 128 92 T 184 92 T 224 92" '
        'fill="none" stroke="var(--tp-minium)" stroke-width="2.2"/>\n'
        '              <circle cx="44" cy="77" r="4" fill="var(--tp-minium)"/>\n'
        '              <circle cx="100" cy="77" r="4" fill="var(--tp-minium)"/>\n'
        '              <circle cx="156" cy="77" r="4" fill="var(--tp-minium)"/>\n'
        '            </g>\n'
        '            <text x="44" y="176" font-size="9.5" fill="var(--tp-minium)">RSA &amp; ECC: '
        'Abelian Periodicity</text>\n'
        '            <line x1="335" y1="24" x2="335" y2="192" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="354" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">NIST FIPS 203 (ML-KEM): b = A s + e (mod 3329)</text>\n'
        '            <g transform="translate(385, 52)">\n'
        '              <circle cx="0" cy="0" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="48" cy="0" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="96" cy="0" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="144" cy="0" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="24" cy="42" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="72" cy="42" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="120" cy="42" r="5.5" fill="var(--tp-prussian)"/>\n'
        '              <circle cx="168" cy="42" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="48" cy="84" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="96" cy="84" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <circle cx="144" cy="84" r="3.5" fill="currentColor" fill-opacity="0.45"/>\n'
        '              <line x1="0" y1="84" x2="120" y2="42" stroke="var(--tp-verdigris)" '
        'stroke-width="2.5"/>\n'
        '              <line x1="120" y1="42" x2="136" y2="26" stroke="var(--tp-minium)" '
        'stroke-width="2.2" stroke-dasharray="3,2"/>\n'
        '              <circle cx="136" cy="26" r="4.5" fill="var(--tp-minium)"/>\n'
        '              <text x="128" y="56" font-size="9" fill="var(--tp-prussian)">A·s</text>\n'
        '              <text x="144" y="28" font-size="9" fill="var(--tp-minium)">b = As + '
        'e</text>\n'
        '            </g>\n'
        '            <text x="354" y="176" font-size="9.5" fill="var(--tp-prussian)">R_q = '
        'ℤ_3329[X]/(X²⁵⁶+1) · k = 3 (NIST Category 3)</text>\n'
        '            <text x="44" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">NIST FIPS 203 · Teaching Diagram (Illustration, Not '
        'Data), Not a Security Audit</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Clear glass block holding a three-dimensional lattice of fine points with one glowing teal '
        'node and one amber node.',
 'caption': 'Conceptual Vision Plate M.19-V (Imagining What It Would Look Like) · AI-generated '
            'illustration of a three-dimensional point lattice inside a glass block with teal '
            'and amber lit nodes: a loose, futuristic picture of lattice geometry. It is not a '
            'cryptographic key or a security proof.'}

DISPATCH = {'kicker': 'POST-QUANTUM CRYPTOGRAPHY DISPATCH · NIST FIPS 203 (ML-KEM)',
 'headline': 'Module-LWE Key Encapsulation & Open Post-Quantum Cryptography',
 'body': 'NIST FIPS 203 standardizes Module-LWE over R_q = ℤ_3329[X]/(X²⁵⁶ + 1) across ranks '
         'k ∈ {2, 3, 4}, grounded in Oded Regev’s quantum lattice reduction (DOI '
         '10.1145/1568318.1568324) and implemented in open-source libraries such as '
         'https://github.com/open-quantum-safe/liboqs.'}

META_3D = ('Module-LWE Crystal Lattice Teaching Surface (illustration, not data)',
 'X: Lattice Module Rank k · Z: Noise Width η · Y: Illustrative Surface (Not Data, Not a Security Estimate)')

ES_TRANSLATION = {'title_es': 'Criptografía post-cuántica en retículos: NIST FIPS 203 (ML-KEM) y Module-LWE',
 'subtitle_es': 'Cómo el algoritmo de factorización de Shor de 1994 amenaza los candados clásicos de '
                'clave pública y cómo NIST FIPS 203 oculta un vector secreto dentro de retículos '
                'polinomiales de 768 dimensiones cubiertos por ruido binomial centrado.',
 'why_es': 'Un cartón de huevos en 768 dimensiones envuelto en niebla esconde la llave privada; '
           'hasta donde se sabe, ni una computadora cuántica encuentra el valle más cercano con '
           'eficiencia. Es una creencia bien estudiada, no una prueba.',
 'plain_es': 'Cada vez que entras a tu banco o envías un mensaje privado, tu privacidad depende '
             'de un candado matemático. Los candados clásicos funcionan como una calle de un solo '
             'sentido donde multiplicar números primos es rápido, pero deshacer el producto toma '
             'demasiado tiempo a las computadoras ordinarias. Una gran computadora cuántica del '
             'futuro podría aprovechar patrones numéricos repetitivos para abrir esos candados. '
             'Para prepararse a tiempo, la comunidad científica diseñó un candado post-cuántico '
             'basado en retículos cristalinos en cientos de dimensiones. Imagina un enorme cartón '
             'de huevos en 768 dimensiones cubierto por una densa niebla. Soltar una canica cerca '
             'de un punto privado de la malla es fácil, pero recuperar ese valle específico desde las '
             'coordenadas con niebla ha resistido los algoritmos cuánticos conocidos. En este '
             'estándar, el Instituto Nacional de Estándares y Tecnología (NIST) fija los parámetros '
             'de FIPS 203 para ML-KEM. Ningún estándar garantiza invulnerabilidad eterna, aunque los '
             'retículos ofrecen la ruta más estudiada hoy.',
 'deep_es': 'El laboratorio de este folio muestra dos parámetros del estándar NIST FIPS 203 '
            '(ML-KEM, basado en Learning With Errors de Oded Regev): el rango modular k (de 2 a '
            '4, que lleva el retículo de 512 a 1,024 dimensiones frente a reducción de base BKZ) '
            'y el ancho del ruido binomial η (entre 2 y 3), mientras las cuatro tarjetas citan '
            'cifras fijas de las Tablas 1 y 2 de FIPS 203 (fallo de desencapsulado 2^−164.8 en '
            'ML-KEM-768). Los retículos son una ruta bien estudiada frente a cómputo cuántico, '
            'no una garantía.',
 'bridge_es': 'Monografía de retículos post-cuánticos del Volumen VII (continúa M.03 y M.14): '
              'encapsulamiento Module-LWE y cotas de parámetros de FIPS 203.',
 'act1_dropcap_es': 'El matemático Peter Shor distribuyó un artículo en 1994 que demostraba que una computadora cuántica lo suficientemente grande podría factorizar números enteros enormes en tiempo polinomial. Ese resultado sacudió los cimientos de la privacidad en internet. Los inicios de sesión bancarios cotidianos, las actualizaciones de software y los mensajes privados dependen de la dificultad de la factorización o de los logaritmos discretos. Hoy no existe ninguna máquina cuántica capaz de romper claves criptográficas; sin embargo, el tráfico cifrado que se graba ahora podría almacenarse y abrirse años después si llegara a existir una. Ante esa amenaza latente, los criptógrafos buscaron un cerrojo que no tuviera ningún ciclo periódico oculto que una transformada cuántica de Fourier pudiera aprovechar. Después de treinta años de criptanálisis público, el National Institute of Standards and Technology publicó un estándar en 2024 basado en rejillas de alta dimensión y un ruido pequeño y deliberado. La geometría y la aleatoriedad controlada asumieron la tarea que antes correspondía a la multiplicación de números primos.',
 'act1_body_es': 'En agosto de 2024, el National Institute of Standards and Technology publicó el FIPS 203, el Mecanismo de Encapsulamiento de Claves Basado en Retículos de Módulos (ML-KEM). Se basa en el problema de Aprendizaje con Errores (Learning With Errors) de Oded Regev (Journal of the ACM, DOI 10.1145/1568318.1568324), con código de fuente abierta en https://github.com/open-quantum-safe/liboqs. El FIPS 203 fija el grado polinomial en 256 y el módulo primo en 3329 en tres conjuntos de parámetros: ML-KEM-512, ML-KEM-768 y ML-KEM-1024, para las categorías de seguridad 1, 3 y 5. En el ML-KEM-768, la clave pública oculta un vector polinomial secreto corto dentro de una rejilla de 768 dimensiones perturbada por un ruido binomial centrado y pequeño. Su seguridad reside en la presunta dificultad de los problemas de retículos de módulos. Regev demostró que el LWE simple es, al menos, tan difícil, bajo una reducción cuántica, como ciertos problemas de retículos en el peor de los casos, aunque nadie ha probado una dificultad incondicional.',
 'act1_stakes_es': "El tráfico cifrado que se graba hoy en redes públicas podría leerse décadas después si su intercambio de claves falla, un riesgo conocido como 'cosechar ahora, descifrar después' (harvest-now, decrypt-later). Migrar los protocolos a ML-KEM implica equilibrar tres restricciones: las claves deben caber en los paquetes de red estándar, la aritmética debe tardar microsegundos en celulares y servidores, y los fallos de descifrado deben seguir siendo poco comunes. Un ruido más amplio oculta mejor el secreto frente a la reducción de retículos, pero demasiado ruido hace que los receptores legítimos descifren la clave incorrecta.",
 'pullquote_es': '"A diferencia de la factorización o las curvas elípticas, los problemas de retículos eliminan la periodicidad cíclica que aprovecha la transformada cuántica de Fourier de Shor, obligando a los atacantes a buscar vectores diminutos a través de cientos de dimensiones ruidosas."',
 'act2_analogy_es': 'Imagina un cartón de huevos que se extiende a través de 768 dimensiones, cubierto por una niebla espesa. Tener la clave secreta significa conocer las coordenadas enteras de un valle elegido. La clave pública añade un pequeño empujón en esa niebla y le entrega a un tercero únicamente la posición borrosa. Con la clave privada, el receptor regresa rápidamente al valle correcto; sin ella, un atacante se enfrenta a una cantidad exponencial de hoyos vecinos. Aquí termina la analogía: rodar cuesta abajo permite encontrar un valle en un cartón plano de dos dimensiones, mientras que los retículos de alta dimensión se envuelven módulo 3329 y anulan el descenso local.',
 'act2_plain_primer_es': 'Para explorar cómo este cerrojo poscuántico equilibra el margen frente al riesgo de decodificación, usa los dos controles en el Deep Lab de abajo. El primer deslizador ajusta el rango del retículo de módulo entre dos (ML-KEM-512, categoría de seguridad 1), tres (ML-KEM-768, categoría 3) y cuatro (ML-KEM-1024, categoría 5), expandiendo la dimensión de la rejilla de 512 a 1,024. El segundo deslizador ajusta el ancho del ruido binomial centrado entre 2 y 3, coincidiendo con el presupuesto de ruido restringido de la Tabla 2 del FIPS 203. Al mover ambos controles, notarás la tensión del diseño: suficiente ruido para enmascarar las coordenadas secretas, pero ruido lo suficientemente pequeño para que los fallos de descifrado sigan siendo poco comunes. Las tarjetas de lectura citan cifras de referencia fijas del FIPS 203 y sirven como apoyo educativo, no como un estimador criptanalítico.',
 'act2_intuition_es': '¿Por qué una computadora cuántica puede factorizar enteros de manera eficiente mientras que los problemas de redes se resisten a ello? La criptografía RSA y la de curva elíptica se basan en grupos abelianos cuya periodicidad oculta a^(x+r) = a^x mod N puede extraerse mediante la transformada cuántica de Fourier de Shor. Module-LWE funciona sobre el anillo cociente de polinomios R_q = ℤ_q[X]/(X²⁵⁶ + 1) con q = 3329 y un rango de módulo k = 3 en ML-KEM-768. La clave pública b = A s + e (mod q) oculta el vector secreto s detrás de un ruido binomial centrado y pequeño e. Recuperar s a partir de (A, b) puede plantearse como un problema del vector más cercano o del vector más corto en una red de dimensión 768, y los ataques clásicos y cuánticos conocidos utilizan la reducción de la base de la red y el cribado (sieving), sin que se conozca ninguna aceleración cuántica exponencial. Esto es evidencia empírica sólida, no una prueba de dureza incondicional.',
 'act2_deepening_es': 'Regev (2009) demostró que resolver LWE en el caso promedio permitiría resolver ciertos problemas de redes en el peor de los casos mediante un algoritmo cuántico; reducciones análogas de módulo y anillo motivan esquemas prácticos como ML-KEM. En los controles de este folio, aumentar el rango del módulo k de 2 a 4 expande la dimensión de la red subyacente de 512 a 1,024, lo que eleva considerablemente el costo de la reducción de redes BKZ (block Korkine–Zolotarev). El estándar FIPS 203 fija los anchos de ruido (η₁ = 3 para ML-KEM-512 y 2 para ML-KEM-768 y -1024; η₂ = 2) y registra probabilidades de falla en la decapsulación de 2^−138.8, 2^−164.8 y 2^−174.8 en los tres conjuntos de parámetros.',
 'act4_human_ai_es': 'Las librerías de código abierto postcuánticas, como https://github.com/open-quantum-safe/liboqs, integran el estándar NIST FIPS 203 (ML-KEM) en saludos (handshakes) de TLS reales, conexiones SSH y módulos de seguridad de hardware. Sin embargo, estandarizar las matemáticas de redes subyacentes es solo la mitad del camino: las implementaciones de tiempo constante, libres de canales laterales de temporización y errores de seguridad de memoria, requieren auditorías de ingeniería disciplinadas y verificación comprobada por máquina. Para una guía práctica sobre cómo inspeccionar pruebas comprobadas por máquina en Lean 4, consulta el Folio complementario M.12 (../m12/#reading-proof-m12).',
 'act4_deepening_es': 'Un problema de ingeniería abierto es vincular las reducciones de Module-LWE con código comprobado por máquina en las librerías implementadas. Combinar la geometría de redes (ver Folio M.14) con herramientas de verificación formal permite a los ingenieros verificar las especificaciones matemáticas y el código de C o Rust de tiempo constante frente a modelos explícitos, mientras que los canales laterales físicos no modelados aún requieren pruebas de hardware.',
 'disc_body_es': 'El estándar NIST FIPS 203 estandariza Module-LWE sobre R_q = ℤ_3329[X]/(X²⁵⁶ + 1) para rangos k ∈ {2, 3, 4}, basándose en la reducción cuántica de redes de Oded Regev (DOI 10.1145/1568318.1568324) e implementándose en librerías de código abierto como https://github.com/open-quantum-safe/liboqs.',
 'steps_es': [
     'Etapa 1 (Búsqueda de periodo cuántico de Shor): El algoritmo de Shor de 1994 permitiría que una computadora cuántica grande y tolerante a fallas (Folio P.11) encuentre el periodo r de a^x mod N en un tiempo polinomial respecto a log N, lo que rompería RSA y la criptografía de curva elíptica. No se ha reportado ninguna computadora cuántica capaz de hacer esto para tamaños de claves criptográficas.',
     'Etapa 2 (Aprendizaje con errores de módulo, NIST FIPS 203 ML-KEM): La clave pública b = A s + e (mod q = 3329) sobre el anillo R_q = ℤ_q[X]/(X²⁵⁶ + 1) oculta el secreto s detrás de un ruido binomial centrado y pequeño e. Su seguridad reside en la supuesta dureza de los problemas de redes de módulo; Regev (2009) demostró que LWE simple es al menos tan difícil, bajo una reducción cuántica, como ciertos problemas de redes en el peor de los casos.',
     'Etapa 3 (Equilibrio de parámetros y límite de falla en la decapsulación): FIPS 203 establece n = 256 y un módulo primo q = 3329 en tres conjuntos de parámetros (ML-KEM-512, -768, -1024) con rangos de módulo k = 2, 3, 4 y anchos de ruido η₁ = 3, 2, 2 y η₂ = 2. Un rango mayor expande la dimensión de la red de 512 a 1,024, mientras que el ruido binomial acotado mantiene las probabilidades de falla en la decapsulación en 2^−138.8, 2^−164.8 y 2^−174.8 (Tabla 1).',
     'Etapa 4 (Límite de implementación y verificación formal): open-quantum-safe/liboqs es una librería de código abierto de algoritmos postcuánticos. Las suposiciones de dureza sobre las redes no hacen que una implementación esté libre de errores por sí solas; verificar el código criptográfico es una tarea de ingeniería independiente (consulta el Folio M.12 para leer pruebas comprobadas por máquina).',
 ],
 'rules_es': [
     'Configura Module-LWE sobre el anillo polinomial R_q = Z_q[X]/(X^256 + 1) con módulo primo q = 3329 y rango de módulo k en {2, 3, 4} (ML-KEM-512/768/1024).',
     'Toma las tasas de falla en la decapsulación de la Tabla 1 de FIPS 203 (2^-138.8, 2^-164.8 y 2^-174.8 para ML-KEM-512/768/1024) y los anchos de ruido de la Tabla 2 (eta1 = 3, 2, 2; eta2 = 2) en lugar de derivarlos de una regla empírica.',
     'Indica claramente que la dureza de las redes se basa en décadas de criptoanálisis y no en una prueba de imposibilidad matemática, y distingue las reducciones de dureza formal de las implementaciones de código libres de errores.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Acertijo de base de red 2D): En el espacio de pruebas de abajo, haz clic en un punto de la cuadrícula, sube el deslizador de ruido y alterna entre Base Buena Privada y Base Sesgada del Atacante para observar cómo el redondeo sesgado salta a un punto vecino.',
     'Experimento 2 (Etiqueta de rango de módulo k): Abre el Deep Lab y ajusta el rango de la red k entre 2 (ML-KEM-512, categoría 1), 3 (ML-KEM-768, categoría 3) y 4 (ML-KEM-1024, categoría 5); el deslizador actualiza la etiqueta k = y la superficie ilustrativa.',
     'Experimento 3 (Etiqueta de ancho de ruido η y tarjetas de referencia fijas): Ajusta η entre 2 y 3 (los valores de la Tabla 2 de FIPS 203: η₁ = 3, 2, 2; η₂ = 2); las cuatro tarjetas de lectura permanecen como texto de referencia fijo de las Tablas 1–2 de FIPS 203.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'El cartón de huevos de 768 dimensiones',
     'analogy_sub': 'Recuperar una canica que cayó en valles brumosos de alta dimensión',
     'force_a_title': 'Rango de módulo de red k',
     'force_a_sub': 'Escala la dimensión del cristal de 512D a 1024D frente a ataques SVP conocidos',
     'force_b_title': 'Ancho de ruido binomial η',
     'force_b_sub': 'Inyecta niebla criptográfica mientras acota el riesgo de falla en la decodificación',
     'threshold_title': 'Resistencia cuántica frente a falla de decodificación',
     'threshold_pass': 'ML-KEM-768: categoría 3 de NIST, falla en la decapsulación 2^−164.8 (FIPS 203)',
     'threshold_fail': 'Una dimensión de red insuficiente o un ruido no acotado provocan la falla',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.19-A · ANALOGÍA INTERDISCIPLINARIA · UN CARTÓN DE HUEVOS DE 768 DIMENSIONES EN NIEBLA ESPESA',
     'body': '¿Por qué se cree que ML-KEM resiste a las computadoras cuánticas? Imagina un cartón de huevos extendido a través de 768 dimensiones: el secreto es un punto de la cuadrícula, la clave pública te deja cerca de él en medio de la niebla (+e), y se cree que encontrar el valle más cercano sin el secreto es difícil tanto para computadoras clásicas como cuánticas. Esa creencia se basa en décadas de criptoanálisis, no en una prueba.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.19-B · DE REGEV LWE A MODULE-LWE EN FIPS 203',
     'body': 'Oded Regev (2009, DOI 10.1145/1568318.1568324) presentó una reducción cuántica del peor de los casos al caso promedio para Learning With Errors (LWE) simple. El intercambio de claves práctico en internet requería claves más pequeñas y transformadas rápidas de teoría de números, por lo que FIPS 203 utiliza Module-LWE sobre polinomios ciclotómicos de grado 256 módulo 3329. Esa estructura de anillo reduce el tamaño de las claves mientras mantiene un problema de redes estructurado.',
 },
}
