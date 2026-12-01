---
name: formal-math-modularity
description: AI-agnostic formal mathematics skill for Fermat exponent reduction, Taylor-Wiles modularity lifting (R=T), Shimura weight-2 cusp-space dimension dim S_2(Gamma_0(N)), and worst-case #3-SAT sparsification.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Modularity Lifting, Spectral Zero-Density Barriers, and #3-SAT Sparsification (Folio M.01)

A plain-text companion to the essay at https://informatico.ai/math/m01/ (`M.01 · Modularity & Counting`, `REV 1.5`, redated `2026-11-14`).

## The governing relation
`FLT · Taylor-Wiles R=T · #3-SAT sparsification`

## Rules the essay derives
1. Separate p = 2 (Pythagorean 3^2 + 4^2 = 5^2), d = 4 (Fermat descent), and p = 3 (cubic descent; 16 does not divide 2^3 when 2 || b) from odd primes p >= 5 normalized with gcd(a,b,c)=1, 2 | b, a == -1 (mod 4), where Frey curve semistability gives minimal discriminant 2^(-8)(abc)^(2p).
2. Compute dim S_2(Gamma_0(N)) via Shimura genus 1 + mu(N)/12 - nu_2(N)/4 - nu_3(N)/3 - nu_inf(N)/2, giving 0 at Ribet target level N = 2 and 1 first at N = 11.
3. Treat s_3 in the Impagliazzo-Paturi-Zane sparsification bound 2^(s_3 * n) as a worst-case constant; the random 3-SAT threshold alpha_c = 4.26 plays no role in ETH.

## How it works, in four stages
- Stage 1 (Frey Curve & Semistability): For odd prime p ≥ 5 with primitive a^p + b^p = c^p normalized so 2 | b and a ≡ -1 (mod 4), Frey's semistable elliptic curve E/Q has minimal discriminant Δ_E = 2^(-8)(abc)^(2p); Fermat descent handles d = 4 and classical cubic descent handles p = 3.
- Stage 2 (Ribet Level-Lowering): Ribet's theorem is conditional: if the mod-p Galois representation ρ_{E,p} is modular, then it arises at level N = 2. Modularity itself comes from Wiles and Taylor-Wiles (Stage 3).
- Stage 3 (Taylor-Wiles R_Q = T_Q Patching): Auxiliary sets of primes Q_N make comparing R and T tractable. The p = 3 <-> p = 5 switch is Wiles's own argument (Wiles 1995), not part of the Taylor-Wiles paper. The diagram draws barrier heights 8.39 and 3.59 as illustrative model values, not quantities in the papers.
- Stage 4 (Cusp Form Contradiction): Forces ρ_{E,p} into weight-2 cusp forms S_2(Γ_0(2)), where Shimura's genus formula gives dim S_2(Γ_0(2)) = 0 (while nonzero forms first appear at N = 11).

## Reference values stated in the essay
- **Exponent Reduction & Frey Curve**: `p = 5 (odd prime ≥ 5): Frey Δ_E = 2⁻⁸(abc)¹⁰ · Ribet level N = 2`
- **Weight-2 Cusp Space dim S₂(Γ₀(N))**: `dim S₂(Γ₀(2)) = 0 (μ = 3, ν₂ = 1, ν₃ = 0, ν_∞ = 2; zero cusp space)`
- **#3-SAT Claim in formal-math/eth (Fixed Text)**: `Fixed Text · 2^o(n) stated by its README (not checked here)`
- **Lean 4 Repository Statement (Fixed Text)**: `Fixed Text · 29,511 theorems per README (not built here)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.2307/2118559 (Scite report: https://scite.ai/reports/10.2307/2118559)
- What the essay compares against: dim S₂(Γ₀(2)) = 0 (Shimura genus) · diagram barrier 8.39 → 3.59 (illustrative model values) · repository Lean proofs not built here

## Recent research context
- **A Public Lean 4 Repository States a Complete Formal Proof of Fermat's Last Theorem**: Andrew Wiles's paper appeared in the Annals of Mathematics in 1995 (DOI 10.2307/2118559), alongside Taylor and Wiles (DOI 10.2307/2118560). The repository https://github.com/anthropics/fermats-last-theorem states that it holds a machine-checked Lean 4 development following Frey, Serre, Ribet, Wiles, and Taylor-Wiles across 29,511 theorem pages, built partly on the Imperial College London project led by Kevin Buzzard. This site reports that README statement; the build remains not verified here.
