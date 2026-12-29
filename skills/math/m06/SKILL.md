---
name: fine-grained-prm
description: AI-agnostic skill for tropical min-plus shortest-path semirings, Razborov-Smolensky F_2 OR-polynomial approximations, fine-grained complexity conjectures, and step-level chain-reliability models.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Fine-Grained Complexity of 3SUM and All-Pairs Shortest Paths, and Step-Level Process Supervision (PRM800K) (Folio M.06)

A plain-text companion to the essay at https://informatico.ai/math/m06/ (`M.06 · Fine-Grained Complexity & PRM`, `REV 1.2`, redated `2026-11-14`).

## The governing relation
`O(n³ / 2^(Ω(√log n))) APSP (randomized) · Step-Level PRM`

## Rules the essay derives
1. Do not present the n^3/2^(Ω(√log n)) APSP bound as a practical speedup: it is an asymptotic result with an unspecified constant, and no speedup at a fixed n follows from it.
2. In the Razborov F_2 randomized OR model P_r(x) = 1 - prod_{t=1}^r (1 + <a_t, x>) mod 2, keep P_r(0) = 0, nonzero miss 2^(-r), and multilinear degree <= r separate from Williams's full circuit reduction.
3. State fine-grained hypotheses (3SUM, APSP, SETH, ETH) as conjectures, label independent chain products p^L as model estimates under the stated assumptions, and report external claims not yet verified here as statements of their sources.

## How it works, in four stages
- Stage 1 (Min-Plus Semiring & Missing Inverse): Formulates All-Pairs Shortest Paths as (A ⋆ B)_{ij} = min_k (A_{ik} + B_{kj}). Because min has no additive inverse (min(a, x) = b has no solution when b > a), ring matrix-multiplication identities do not apply directly; on the 5-city map, direct A→E takes 15 min whereas 3-hop A→C→D→E takes 8 min.
- Stage 2 (Razborov–Smolensky Polynomials over F₂): Williams (SIAM J. Comput. 2018, DOI 10.1137/15M1024524, abstract) uses Razborov–Smolensky polynomials over F₂ to reduce min-plus blocks to rectangular matrix products. In our B = 10 toy block, r = 5 random F₂ parity checks give degree ≤ 5 (637 of 1,023 non-constant F₂ terms) and nonzero miss 2⁻⁵ = 3.125% under the stated assumptions.
- Stage 3 (Step-Level Process Scoring): A process reward model scores each step of a solution. Lightman et al. report that process supervision outperformed outcome supervision on problems from the MATH dataset (arXiv:2305.20050).
- Stage 4 (Toy Chain Arithmetic): At n = 4,096, a naive cubic loop does 4,096³ = 6.87 × 10^10 operations. In this folio's independent-step model with assumed per-step probabilities 0.99723 and 0.9566, an L = 20 chain holds at 0.99723²⁰ ≈ 94.6% versus 0.9566²⁰ ≈ 41.2% (not measured values from Lightman et al.).

## Reference values stated in the essay
- **Razborov F₂ Toy OR Miss 2⁻ʳ (B=10 model)**: `2⁻⁵ = 3.125% miss · 637 / 1,023 B=10 F₂ terms`
- **L-Step Chain Survival (assumed model)**: `94.6% vs 41.2% (0.99723²⁰ vs 0.9566²⁰, assumed)`
- **5-City Min-Plus Closure D⁽⁴⁾ (Fixed Text)**: `Fixed Text · A→E direct 15 min → A→C→D→E 8 min (D⁽⁴⁾)`
- **3SUM / APSP Preprint Status (Fixed Text)**: `Fixed Text · arXiv:2610.06783 reported, not checked here`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/math/m06/verify_m06_minplus_razborov_prm.py
python skills/math/m06/verify_m06_minplus_razborov_prm.py --planted-defect
```

## Primary source
- https://doi.org/10.1137/15M1024524 (Scite report: https://scite.ai/reports/10.1137/15M1024524)
- What the essay compares against: SIAM 10.1137/15M1024524 · PRM800K (arXiv:2305.20050) · 5-city A→C→D→E = 8 min

## Recent research context
- **Williams's APSP Algorithm, a Repository's Statement on 3SUM and APSP, and Step-Level Process Supervision**: Ryan Williams's randomized All-Pairs Shortest Paths algorithm runs in time n^3 / 2^(Ω(√log n)) (SIAM J. Comput. DOI 10.1137/15M1024524). The README of anthropics/formal-math lists a 3sum-apsp project whose stated result, by Alman and Vassilevska Williams (arXiv:2610.06783), is a polynomial saving for 3SUM and APSP. Lightman et al. (PRM800K, arXiv:2305.20050) report that step-level process supervision outperformed outcome supervision on MATH problems. This site reports these results and has not checked the repository or the preprint.
