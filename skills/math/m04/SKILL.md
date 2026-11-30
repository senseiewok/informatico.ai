---
name: pfr-entropic-combinatorics
description: AI-agnostic additive combinatorics and algebra skill for Ruzsa entropic distance, Polynomial Freiman-Ruzsa coset bounds, and equational magma implication graphs.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Polynomial Freiman–Ruzsa (PFR) Entropy Calculus and the 22-Million Equational Magma Graph (Folio M.04)

A plain-text companion to the essay at https://informatico.ai/math/m04/ (`M.04 · Additive Combinatorics & Algebra`, `REV 1.2`, redated `2026-11-14`).

## The governing relation
`PFR entropy proof · teorth/pfr README · 22,028,942 magma pairs`

## Rules the essay derives
1. Compute d_R(X, Y) = H(X - Y') - 0.5*(H(X) + H(Y')) in bits for independent X, Y' under stated assumptions; in F_2^n, any subset A with K = |A + A|/|A| > 1 satisfies 0 < d_R(U_A, U_A) < log_2(K) strictly, with d_R(U_A, U_A) = 0 iff A = x_0 + H is an affine coset (K = 1).
2. Credit the characteristic-2 PFR settlement to Gowers, Green, Manners & Tao (2025) and the explicit <= 2 * K^12 bound (2 * K^11 via Liao) to the teorth/pfr README, with the caveat that external builds are not verified here; F_2^4 caps K at about 2.67 (8/3) while simplices B_k could reach (k^2 - k + 2)/(2k).
3. Count distinct ordered magma-law pairs as 4,694 * 4,693 = 22,028,942, and state when external Lean 4 repositories remain untested and not yet built locally.

## How it works, in four stages
- Stage 1 (Small Doubling): A subset A ⊂ F₂ⁿ satisfies |A + A| ≤ K|A|; Sanders (2012, DOI 10.2140/apde.2012.5.627) gave quasi-polynomial coset-progression bounds.
- Stage 2 (Ruzsa Entropy, Tao 2010): Define d_R(X, Y) = H(X − Y′) − ½(H(X) + H(Y′)) for independent copies X, Y′ (DOI 10.1017/S0963548309990642).
- Stage 3 (Strict F₂ⁿ Ceiling): For K = |A + A|/|A| > 1, 0 < d_R(U_A, U_A) < log₂ K holds strictly (65,228 of 65,535 nonempty subsets of F₂⁴; 307 cosets hit 0). Slider checks log₂ K only.
- Stage 4 (Cosets & Magma Pairs): Per teorth/pfr README, ≤ 2·K¹² cosets cover A (2·K¹¹ via Liao); teorth/equational_theories tracks 4,694 × 4,693 = 22,028,942 pairs.

## Reference values stated in the essay
- **Marton–PFR Coset Ceiling (⌊2·K¹²⌋)**: `≤ 73,040 cosets (⌊2·K¹²⌋ at K = 2.4 · Liao README ⌊2·K¹¹⌋ = 30,433)`
- **Uniform Self-Doubling Bound (log₂ K)**: `d_R = 0.85 < log₂(2.4) = 1.2630 bits (slack +0.4130 bits; strict in F₂ⁿ)`
- **Equational Theories Pairs (Fixed Text)**: `Fixed Text · 22,028,942 ordered pairs (4,694 × 4,693; Lean progress not checked)`
- **Finite F₂⁴ & Repo Scope (Fixed Text)**: `Fixed Text · Finite F₂⁴ has 65,535 nonempty sets (307 cosets); teorth/pfr not built here`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.4007/annals.2025.201.2.5 (Scite report: https://scite.ai/reports/10.4007/annals.2025.201.2.5)
- What the essay compares against: 65,535 nonempty subsets of F₂⁴ (307 cosets) and stated README ceiling

## Recent research context
- **Gowers, Green, Manners & Tao's Shannon-Entropy Settlement of PFR, and Two Public Lean 4 Projects**: Gowers, Green, Manners & Tao (2025, DOI 10.4007/annals.2025.201.2.5) cover A ⊂ F₂ⁿ with |A + A| ≤ K|A| by ≤ 2·K¹² cosets per the teorth/pfr README (2·K¹¹ in stage two). In F₂⁴, 307 cosets satisfy K = 1 and d_R = 0 while all 65,228 other nonempty subsets obey 0 < d_R(U_A, U_A) < log₂ K; teorth/equational_theories states 4,694 × 4,693 = 22,028,942 magma pairs, and neither Lean repo was built here.
