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
               'value': 'NIST security category 3 (k = 3)'},
              {'label': 'Polynomial Ring Modulus (FIPS 203)',
               'value': 'q = 3329 over R_q = ℤ_q[X]/(X²⁵⁶ + 1)'},
              {'label': 'Noise Widths (FIPS 203, Table 2)',
               'value': 'η₁ = 3, 2, 2 (k = 2, 3, 4); η₂ = 2'},
              {'label': 'ML-KEM-768 Decapsulation Failure',
               'value': '2^−164.8 (FIPS 203, Table 1)'}],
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
                'body': 'Oded Regev (2009, DOI 10.1145/1568318.1568324) proved a worst-case to '
                        'average-case quantum reduction for plain Learning With Errors (LWE). '
                        'Standardizing practical internet key exchange required compact keys and '
                        'fast number-theoretic transforms, so FIPS 203 uses Module-LWE over '
                        'degree-256 cyclotomic polynomials modulo 3329. The algebraic ring structure '
                        'cuts key size while preserving a structured lattice problem.'},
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
           'summary': 'Scite Smart Citation Index (fetched 2026-11-08): 0 retractions; 2,512 '
                      'citing publications (0 supporting, 708 mentioning, 0 contrasting) for '
                      'Regev, On lattices, learning with errors, random linear codes, and '
                      'cryptography (Journal of the ACM, 2009), the paper behind the LWE '
                      'problem used in ML-KEM.'}}

LONGFORM_DATA = {'reading_time': '22 MIN READ',
 'word_count': '4,800 WORDS',
 'parent_folios': ['M.03', 'M.14'],
 'lineage_mode': 'CONTINUATION · Extends M.03 Bilinear Algebra & M.14 High-Dimensional Lattice Geometry',
 'scite': {'doi': '10.1145/1568318.1568324',
           'fetched_on': '2026-11-08',
           'citing_publications': 2512,
           'supporting': 0,
           'mentioning': 708,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (fetched 2026-11-08): 0 retractions; 2,512 '
                      'citing publications (0 supporting, 708 mentioning, 0 contrasting) for '
                      'Regev, On lattices, learning with errors, random linear codes, and '
                      'cryptography (Journal of the ACM, 2009), the paper behind the LWE '
                      'problem used in ML-KEM.'},
 'act1_title': "Act I — Cool Fact & Human Story: Why Quantum Computers Threaten Today's Internet "
               'Locks, and Why Cryptographers Turned to 768-Dimensional Lattices',
 'act1_dropcap': 'In the autumn of 1994, mathematician Peter Shor circulated a paper showing that '
                 'a sufficiently large quantum computer could factor huge integers in polynomial '
                 'time. That single result shook the mathematical foundation of internet privacy, '
                 'because everyday bank logins, software updates, and private messages rely on '
                 'the difficulty of factoring or solving discrete logarithms. Even though no '
                 'quantum machine large enough to factor cryptographic keys has been built, '
                 'encrypted traffic captured today can be stored and decrypted years later if '
                 'such hardware arrives. Faced with that long shadow, researchers searched for a '
                 'mathematical lock with no hidden periodic pattern for a quantum Fourier '
                 'transform to exploit. After thirty years of international scrutiny, the National '
                 'Institute of Standards and Technology issued a lattice-based key encapsulation '
                 'standard in 2024 built around high-dimensional geometric grids and deliberate '
                 'small noise.',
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
              'the Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM). It belongs to the '
              "family of schemes built on Oded Regev's Learning With Errors problem (Journal of "
              'the ACM, DOI 10.1145/1568318.1568324), and open-source implementations exist, '
              'such as https://github.com/open-quantum-safe/liboqs. FIPS 203 fixes polynomial '
              'degree n = 256 and prime modulus q = 3329 and defines three parameter sets: '
              'ML-KEM-512, ML-KEM-768, and ML-KEM-1024, corresponding to NIST security categories '
              '1, 3, and 5. In ML-KEM-768, the public key vector b = A s + e (mod 3329) hides a '
              'short secret polynomial vector s inside a 768-dimensional lattice perturbed by small '
              'centered binomial noise e. Its security rests on the presumed hardness of module '
              'lattice problems; Regev showed that plain LWE is at least as hard, under a quantum '
              'reduction, as certain worst-case lattice problems, though no one has proved that '
              'these problems are unconditionally hard.',
 'act1_stakes': 'Encrypted archives recorded over public networks today remain readable if their '
                'key exchange is broken decades from now, a threat known as harvest-now, '
                'decrypt-later. Transitioning global protocols to ML-KEM requires balancing three '
                'real-world constraints simultaneously: keys must stay small enough to fit inside '
                'standard network packets, arithmetic must run in microseconds on everyday phones '
                'and servers, and decryption errors must remain vanishingly rare. Raising the '
                'noise width hides the secret better against lattice reduction, yet excessive noise '
                'would cause legitimate receivers to decode the wrong shared key.',
 'pullquote': '"Unlike factoring or elliptic curves, lattice problems strip away the cyclic '
              'periodicity that Shor’s quantum Fourier transform exploits—leaving attackers to '
              'search for tiny vectors across hundreds of noisy dimensions."',
 'chronology': [('1994',
                 'Peter Shor publishes polynomial-time quantum algorithms for factoring and '
                 'discrete logarithms, exposing RSA and elliptic-curve key exchange to future '
                 'fault-tolerant quantum computers.'),
                ('2005–2009',
                 'Oded Regev introduces the Learning With Errors (LWE) problem and proves a '
                 'worst-case to average-case quantum lattice reduction (Journal of the ACM, DOI '
                 '10.1145/1568318.1568324).'),
                ('2016–2022',
                 'NIST runs an open multi-round post-quantum cryptography standardization process, '
                 'selecting CRYSTALS-Kyber (a Module-LWE construction) for key encapsulation.'),
                ('2024',
                 'NIST publishes FIPS 203 (ML-KEM) with q = 3329 and n = 256; open-source libraries '
                 'such as open-quantum-safe/liboqs implement the three parameter sets.')],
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
                 'fog. Holding the secret key is like knowing the exact integer coordinates of '
                 'one chosen valley, whereas the public key adds a small deliberate nudge (+e) '
                 'into the fog and hands an outsider only the blurred position. With the secret '
                 'trapdoor, the legitimate receiver steps straight back to the nearest valley; '
                 'without it, an attacker faces exponentially many neighboring dimples. Where the '
                 'analogy stops: a physical egg carton lives in two dimensions where rolling '
                 'downhill finds a valley immediately, whereas high-dimensional modular lattices '
                 'wrap around modulo 3329 and defeat simple local descent.',
 'act2_plain_primer': 'To explore how this post-quantum lock trades off margin against failure '
                      'risk, consider the two controls on our cryptographic bench. The first '
                      'slider sets the Module-LWE lattice rank k between two (ML-KEM-512, NIST '
                      'category 1), three (ML-KEM-768, category 3), and four (ML-KEM-1024, '
                      'category 5), expanding the crystal dimension from 512 to 1,024. The second '
                      'slider selects the centered binomial noise width η between 2 and 3, '
                      'matching the narrow noise budget specified in FIPS 203 Table 2. Dialing '
                      'both parameters shows the core engineering tension: enough noise to mask '
                      'the secret coordinates, and small enough noise that accidental decryption '
                      'failures stay near 2^−164.8. The workbench labels quote FIPS 203 and serve '
                      'as a teaching reference, not a cryptanalytic estimator.',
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
 'walkthrough': ['Experiment 1 (Module-LWE Lattice Rank k): Switch Lattice Rank k across k = 2 '
                 '(ML-KEM-512, NIST category 1), k = 3 (ML-KEM-768, category 3), and k = 4 '
                 '(ML-KEM-1024, category 5). The slider updates the rank label while the ML-KEM-768 '
                 'readout quotes FIPS 203 Table 1.',
                 'Experiment 2 (Binomial Noise Width η): Toggle η between 2 and 3, the exact '
                 'parameter values used by FIPS 203 (η₁ = 3 for ML-KEM-512 and 2 for ML-KEM-768 '
                 'and -1024; η₂ = 2).',
                 'Experiment 3 (Cross-Checking Failure vs. Rank): Compare the 512-dimensional, '
                 '768-dimensional, and 1,024-dimensional operating regimes to see why FIPS 203 '
                 'recommends ML-KEM-768 as the balanced default.'],
 'act4_title': "Act IV — Imagining Humanity's Future: Post-Quantum Privacy & Open Implementations",
 'act4_human_ai': 'Open-source post-quantum libraries such as '
                  'https://github.com/open-quantum-safe/liboqs bring NIST FIPS 203 (ML-KEM) into '
                  'real TLS handshakes, SSH connections, and hardware security modules. Yet '
                  'standardizing the underlying lattice mathematics is only half the bridge: '
                  'constant-time implementations free of timing side channels and memory-safety '
                  'bugs require disciplined engineering audits and machine-checked verification. '
                  'For a hands-on guide to inspecting machine-checked proofs in Lean 4, see '
                  'companion Folio M.12 (../m12/#reading-proof-m12).',
 'act4_deepening': 'Looking ahead, one central open engineering challenge is connecting '
                   'high-level Module-LWE security reductions directly to verified machine code '
                   'in deployed libraries. Doing so pairs high-dimensional lattice geometry '
                   '(related to sphere packing in Folio M.14) with formal proof checkers so both '
                   'the mathematical specification and the constant-time C or Rust assembly carry '
                   'auditable guarantees against implementation flaws.',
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
             'for how formal proof assistants check mathematical arguments and where their '
             'guarantees stop.',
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
             'basado en retículos cristalinos en cientos de dimensiones. Imaginen un enorme cartón '
             'de huevos en 768 dimensiones cubierto por una densa niebla. Soltar una canica cerca '
             'de un punto privado de la malla es fácil, pero recuperar ese valle específico desde las '
             'coordenadas con niebla ha resistido los algoritmos cuánticos conocidos. En este '
             'estándar, el Instituto Nacional de Estándares y Tecnología (NIST) fija los parámetros '
             'de FIPS 203 para ML-KEM. Ningún estándar garantiza invulnerabilidad eterna, aunque los '
             'retículos ofrecen la ruta más estudiada hoy.',
 'deep_es': 'El tablero de este folio mueve dos parámetros del estándar post-cuántico NIST '
            'FIPS 203 (ML-KEM, basado en Learning With Errors de Oded Regev): el rango del retículo modular y el ancho del ruido binomial '
            'centrado. Al seleccionar un rango k entre dos y cuatro, la dimensión del espacio '
            'polinomial se expande de 512 a 1,024 dimensiones, lo que encarece mucho los '
            'ataques conocidos de reducción de base, como BKZ. Al mismo '
            'tiempo, el ancho del ruido inyecta una niebla controlada que oculta la clave privada '
            'manteniendo los fallos de desencapsulado muy raros (2^−164.8 para ML-KEM-768, según '
            'la Tabla 1 de FIPS 203). Ninguna de estas herramientas vuelve inquebrantable la '
            'privacidad: los retículos son una apuesta actual bien estudiada, no una garantía.',
 'bridge_es': 'Monografía de retículos post-cuánticos del Volumen VII (continúa M.03 y M.14): '
              'encapsulamiento Module-LWE y cotas de parámetros de FIPS 203.'}
