---
name: mlkem-module-lwe-lattices
description: AI-agnostic post-quantum cryptography skill for NIST FIPS 203 ML-KEM Module-LWE parameters, ring arithmetic, and failure bounds.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Post-Quantum Lattice Cryptography: NIST FIPS 203 (ML-KEM) and Module-LWE (Folio M.19)

A plain-text companion to the essay at https://informatico.ai/math/m19/ (`M.19 · NIST FIPS 203 ML-KEM & Module-LWE Lattices`, `REV 1.0`, redated `2026-12-01`).

## The governing relation
`b = A s + e (mod q) · q = 3329 · n = 256 · k ∈ {2, 3, 4} (NIST FIPS 203)`

## Rules the essay derives
1. Configure Module-LWE over polynomial ring R_q = Z_q[X]/(X^256 + 1) with prime modulus q = 3329 and module rank k in {2, 3, 4} (ML-KEM-512/768/1024).
2. Take decapsulation failure rates from FIPS 203 Table 1 (2^-138.8, 2^-164.8 and 2^-174.8 for ML-KEM-512/768/1024) and noise widths from Table 2 (eta1 = 3, 2, 2; eta2 = 2) rather than deriving them from a rule of thumb.
3. State plainly that lattice hardness rests on decades of cryptanalysis rather than a mathematical impossibility proof, and distinguish formal hardness reductions from bug-free code implementations.

## How it works, in four stages
- Stage 1 (Shor's Quantum Period-Finding): Shor's 1994 algorithm would let a large fault-tolerant quantum computer (Folio P.11) find the period r of a^x mod N in time polynomial in log N, which would break RSA and elliptic-curve cryptography. No quantum computer able to do this for cryptographic key sizes has been reported.
- Stage 2 (Module Learning With Errors, NIST FIPS 203 ML-KEM): The public key b = A s + e (mod q = 3329) over the ring R_q = ℤ_q[X]/(X²⁵⁶ + 1) hides the secret s behind small centered binomial noise e. Its security rests on the presumed hardness of module lattice problems; Regev (2009) showed that plain LWE is at least as hard, under a quantum reduction, as certain worst-case lattice problems.
- Stage 3 (Parameter Balance & Decapsulation Failure Bound): FIPS 203 sets n = 256 and prime modulus q = 3329 across three parameter sets (ML-KEM-512, -768, -1024) with module ranks k = 2, 3, 4 and noise widths η₁ = 3, 2, 2 and η₂ = 2. Larger rank expands the lattice dimension from 512 to 1,024, while bounded binomial noise keeps decapsulation failure probabilities at 2^−138.8, 2^−164.8, and 2^−174.8 (Table 1).
- Stage 4 (Implementation & Formal Verification Boundary): open-quantum-safe/liboqs is an open-source library of post-quantum algorithms. Hardness assumptions about lattices do not by themselves make an implementation bug-free; verifying cryptographic code is a separate engineering task (see Folio M.12 for reading machine-checked proofs).

## Reference values stated in the essay
- **ML-KEM-768 Security (FIPS 203)**: `NIST security category 3 (k = 3, fixed reference)`
- **Polynomial Ring Modulus (FIPS 203)**: `q = 3329 over R_q = ℤ_q[X]/(X²⁵⁶ + 1) (fixed)`
- **Noise Widths (FIPS 203, Table 2)**: `η₁ = 3, 2, 2 (k = 2, 3, 4); η₂ = 2 (fixed)`
- **ML-KEM-768 Decapsulation Failure**: `2^−164.8 (FIPS 203, Table 1, fixed)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1145/1568318.1568324 (Scite report: https://scite.ai/reports/10.1145/1568318.1568324)
- What the essay compares against: ML-KEM-768: k = 3 · q = 3329 · n = 256 · NIST security category 3 · decapsulation failure 2^−164.8 (FIPS 203, Table 1)

## Recent research context
- **Module-LWE Key Encapsulation & Open Post-Quantum Cryptography**: NIST FIPS 203 standardizes Module-LWE over R_q = ℤ_3329[X]/(X²⁵⁶ + 1) across ranks k ∈ {2, 3, 4}, grounded in Oded Regev’s quantum lattice reduction (DOI 10.1145/1568318.1568324) and implemented in open-source libraries such as https://github.com/open-quantum-safe/liboqs.
