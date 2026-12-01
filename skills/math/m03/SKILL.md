---
name: extremal-capset-tensor-rank
description: AI-agnostic extremal combinatorics and algebraic complexity skill for F_3^n cap sets, slice-rank polynomial upper bounds, and bilinear matrix multiplication tensor decompositions.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Extremal Cap Sets in F_3^n, Polynomial Method Upper Bounds, and Rank-48 Matrix Tensors (Folio M.03)

A plain-text companion to the essay at https://informatico.ai/math/m03/ (`M.03 · Extremal Combinatorics & Tensors`, `REV 1.4`, redated `2026-11-14`).

## The governing relation
`FunSearch Cap Set (512 in F_3^8) · AlphaEvolve 48 products`

## Rules the essay derives
1. Check cap-set line avoidance across all 3^n(3^n - 1)/6 three-point lines: for distinct x, y, z in S subset F_3^n, require x + y + z != 0 (mod 3) coordinatewise.
2. Quote the Ellenberg-Gijswijt bound as |S| = o(2.756^n) (Corollary 5), where min_{0 < x < 1} (1 + x + x^2)/x^(2/3) at x_0 = (sqrt(33) - 1)/8 is about 2.7551, and report the FunSearch F_3^8 size of 512 as stated in the paper.
3. Distinguish bilinear tensor rank R (non-commutative block-recursive over a ring) from border rank or commutative schemes when checking sum_{r=1}^R (u_r . A)(v_r . B) w_r = A B across all n^6 Brent equations.

## How it works, in four stages
- Stage 1 (Affine Line-Free Constraint): A subset S ⊂ F₃ⁿ is a cap set when no three distinct vectors x, y, z ∈ S satisfy x + y + z = 0 (mod 3) across the 3ⁿ(3ⁿ − 1)/6 lines.
- Stage 2 (Croot–Lev–Pach & Ellenberg–Gijswijt Polynomial Method): Slice-rank polynomial bounds give |S| = o(2.756ⁿ) in F₃ⁿ (Ellenberg–Gijswijt, Corollary 5).
- Stage 3 (FunSearch Priority-Function Search): Romera-Paredes et al. (2023) report evolving Python priority functions to construct a 512-point cap set in F₃⁸.
- Stage 4 (AlphaEvolve 48-Product Tensor): Novikov et al. (arXiv:2506.13131) report 48 scalar multiplications for 4×4 complex matrices, vs 7² = 49 from Strassen (1969).

## Reference values stated in the essay
- **Ternary Grid & Affine Lines (F₃ⁿ)**: `6,561 points in F₃⁸ · 7,173,360 three-point lines`
- **Block-Recursion Exponent (log₄ R)**: `log₄(48) = 2.7925 vs log₂(7) = 2.8074 (if bilinear; complex R = 48 reported)`
- **Reported Cap-Set Bounds (Fixed Text)**: `Fixed Text · 512 in F₃⁸ (FunSearch 2023); 20 in F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)`
- **4×4 Tensor & Scope (Fixed Text)**: `Fixed Text · 48 < 49 complex products (AlphaEvolve arXiv:2506.13131; not reproduced here)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1038/s41586-023-06924-6 (Scite report: https://scite.ai/reports/10.1038/s41586-023-06924-6)
- What the essay compares against: Ellenberg–Gijswijt o(2.756ⁿ) · 512^(1/8) = 2.1810 (products)

## Recent research context
- **FunSearch Reports a 512-Point Cap Set in F_3^8; AlphaEvolve Reports 48 Products for 4x4 Complex Matrices**: Romera-Paredes et al. (Nature 2023, DOI 10.1038/s41586-023-06924-6) report a 512-point cap set in F₃⁸ found by evolving Python priority functions, beneath the Ellenberg–Gijswijt o(2.756ⁿ) bound (DOI 10.4007/annals.2017.185.1.8). Novikov et al. (arXiv:2506.13131) report 48 scalar products for 4×4 complex matrices; neither search was re-run here.
