---
name: bounty-b01-erdos-sidon-lean4
description: Governing law, 4-stage proof spine, and T0-T3 truth boundary for B.01 (BOUNTY-M1): Erdős Sidon B₂ Sets, Golomb Rulers & Lean 4 Formalization. The proof harness is bounties/bounty_m1_erdos_sidon_lean4.py.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Erdős Sidon B₂ Sets, Golomb Rulers & Lean 4 Formalization (B.01 · BOUNTY-M1)

## 1. Governing Law, Prize Registry & Canonical URL
- **Bounty Folio**: `B.01` (`BOUNTY-M1` · `REV 1.3`, Redated `2026-11-15`)
- **Canonical URL**: https://informatico.ai/bounties/b01/ (Spanish: https://informatico.ai/es-mx/bounties/b01/)
- **Prize / Challenge**: GRAND CHALLENGE B.01 (M-1) · ERDŐS #30 (OPEN) · AIMO ARCHIVED
- **Official Registry**: [Erdős Problems Registry (#30 / #155 — Open)](https://www.erdosproblems.com/30)
- **Governing Equation**: `∀ i ≤ j, k ≤ l: a_i + a_j = a_k + a_l ⇒ (i,j) = (k,l) · |A ∩ [1,N]| < √N + N^(1/4) + 1`
- **Proof harness (computes the reference results; supports --planted-defect)**: `python bounties/bounty_m1_erdos_sidon_lean4.py`
- **Primary Scite Anchor DOI**: https://doi.org/10.1112/jlms/s1-16.4.212 (Scite Report: https://scite.ai/reports/10.1112/jlms/s1-16.4.212)

## 2. Falsification Rules
1. Pairwise Sum Uniqueness Invariant: For every Sidon B₂ subset A ⊂ [1, N], the sumset A + A over unordered pairs has size |A|(|A| + 1) / 2; one duplicate sum breaks B₂.
2. Erdős–Turán–Lindström Upper Bound: Every Sidon subset of [1, N] satisfies |A| < √N + N^(1/4) + 1 (at N = 500, |A_MC| = 20 < 28.0894; at N = 900, |A_MC| = 25 < 36.4772).
3. Forced Collision Threshold: Choosing |A| ≥ √N + N^(1/4) + 1 inside [1, N] forces at least one duplicate sum a_i + a_j = a_k + a_l among distinct unordered pairs.

## 3. 4-Stage Formal Proof & Benchmark Mechanism
- Stage 1: Lexicographic Mian–Chowla Greedy Generation — Append the smallest integer c ∈ [1, N] whose sums {c + a : a ∈ A} ∪ {2c} avoid all prior pairwise sums.
- Stage 2: Quadratic Sum & Difference Packing — Check that k = |A| distinct marks in [1, N] yield k(k+1)/2 distinct pairwise sums in [2, 2N].
- Stage 3: Erdős–Turán–Lindström Upper Envelope — Apply sliding-window Cauchy–Schwarz variance over width m ≈ ⌊N^(3/4)⌋ so every Sidon subset satisfies |A ∩ [1, N]| < √N + N^(1/4) + 1.
- Stage 4: Finite-Set B₂ Check — Test all unordered pairs in Python O(|A|²) (a check that Lean 4 projects can express on Finset, though Lean 4 is not run here).

## 4. Reference Results Computed by the Harness (T0/T1)
- **Mian–Chowla Greedy |A(N)|**: `20 elements (at N = 500)`
- **Erdős–Turán–Lindström Bound**: `28.0894 (√N + N^(1/4) + 1)`
- **Pairwise Sum Collisions**: `0 collisions (210 unique sums)`
- **B₂ Invariant Check (Python, Worked Example)**: `PASS · ZERO COLLISIONS`

## 5. Exact T0–T3 Truth Boundary
### Verified in Repository Today (T0/T1)
- Deterministic Mian–Chowla greedy B₂ generator, interval check, and O(|A|²) pairwise-sum verifier in bounties/bounty_m1_erdos_sidon_lean4.py (with --planted-defect negative controls).
- Floating-point evaluation of the Erdős–Turán–Lindström bound √N + N^(1/4) + 1 across N ∈ [100, 900] using only the Python standard library.
- Context links to public Lean 4 repositories (anthropics/formal-math, anthropics/fermats-last-theorem, and teorth/pfr; not compiled here).

### Open Global Prize Horizon (T2/T3)
- Erdős Problem #30 ($1,000 open prize on erdosproblems.com/30): Determine whether |A ∩ [1, N]| = √N + O(N^ε) for every ε > 0, lowering the 1/4 exponent from Erdős and Turán (1941).
- Historical context (AIMO closed 2026-09-16): XTX Markets concluded the AIMO Prize in September 2026 and shifted support to Lean FRO, Mathlib, and SAIR.
