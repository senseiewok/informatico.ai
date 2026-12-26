---
name: unsaturated-suction-slope
description: Explanatory civil geotechnical companion (not a slope or structural design method; none of its numbers apply to real slopes or structures) for van Genuchten-Mualem water retention, Lu-Godt-Wu closed-form suction stress, and infinite-slope limit equilibrium.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Unsaturated Soil Suction Stress, van Genuchten–Mualem Water Retention & Rainfall-Induced Infinite-Slope Instability (Folio E.14)

A plain-text companion to the essay at https://informatico.ai/engineering/e14/ (`E.14 · Unsaturated Suction Stress & Slope Margin · REV 1.0`, `REV 1.0`, redated `2026-11-21`).

## The governing relation
`S_e = [1 + (α_vG ψ)^n]^(−m) · σ^s = −S_e ψ · FS = tan φ' / tan β + (c' − σ^s tan φ') / (γ z sin β cos β)`

## Rules the essay derives
1. Explanation, not a design method: none of these steady-suction, constant-gamma model numbers (silty-loam browser sliders or fixed clean-sand offline reference) may be used on a real structure or slope.
2. Enforce psi = u_a - u_w >= 0 kPa, alpha_vg > 0 kPa^-1, and n > 1.0 (m = 1 - 1/n in (0, 1)) for van Genuchten effective saturation S_e(psi) = [1 + (alpha_vg * psi)^n]^(-m) and Mualem relative hydraulic conductivity K_r(S_e).
3. Compute Lu-Godt-Wu closed-form suction stress as sigma_s(psi) = -S_e(psi) * psi <= 0 (sigma_s = 0 at psi = 0), keeping effective weighting chi = S_e rather than extrapolating Terzaghi chi = 1.0 into unsaturated soil.
4. Distinguish monotonic fine-grained retention (1 < n <= 2, silty loam) from non-monotonic coarse-grained retention (n > 2, clean sand peaking at psi_peak = [alpha_vg * (n - 2)^(1/n)]^(-1)), and note that 3D seepage, hysteresis, and root cohesion remain unmodeled.

## How it works, in four stages
- Stage 1 (van Genuchten–Mualem Water Retention, Continuing E.05): Above the water table (ψ = u_a − u_w ≥ 0 kPa), van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) sets S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) with m = 1 − 1/n (n > 1), and Mualem (1976, DOI 10.1029/WR012i003p00513) gives K_r(S_e) = S_e^(1/2) [1 − (1 − S_e^(1/m))^m]^2. In silty loam (α_vG = 0.02 kPa^−1, n = 1.60, m = 0.375) at ψ = 24.0 kPa, S_e = 0.904 and K_r = 0.1662.
- Stage 2 (Lu–Godt–Wu Suction Stress σ^s & Pore-Exponent Split): Lu, Godt & Wu (2010, DOI 10.1029/2009WR008646) write σ' = (σ − u_a) − σ^s with closed-form σ^s(ψ) = −S_e(ψ) ψ ≤ 0 (compression-positive). For silty loam (1 < n ≤ 2), |σ^s| grows monotonically (−21.69 kPa at ψ = 24.0 kPa; −65.34 kPa at ψ = 120.0 kPa). For clean sand (n = 2.68 > 2, α_vG = 0.145 kPa^−1), |σ^s| peaks at ψ_peak = 7.964 kPa (−4.52 kPa) and drops to −2.08 kPa at ψ = 40.0 kPa (fixed offline reference).
- Stage 3 (Infinite-Slope Wetting Collapse While Still Unsaturated): Under Lu & Godt (2008, DOI 10.1029/2008WR006976) with steady uniform suction at z = 2.0 m, γ = 19.0 kN/m^3, c' = 2.0 kPa, and φ' = 28.0°, a silty-loam slope at β = 34.0° (> φ') gives FS = 1.557 at ψ = 24.0 kPa, drops below 1.0 near ψ = 3.27 kPa, reaches FS = 0.962 at ψ = 2.0 kPa, and hits FS = 0.902 at ψ = 0 kPa (not for real slopes).
- Stage 4 (Open Hypothesis, Tier T1–T2, & Falsification Condition): Hypothesis (Tier T1–T2): in shallow unsaturated hillslopes with β > φ', storm slip below FS = 1.0 tracks the loss of S_e ψ during wetting before u_w turns positive, whereas setting Bishop χ = 1.0 on dry clean sand (ψ = 40.0 kPa, γ = 18.0 kN/m^3, c' = 0, φ' = 32°, β = 36°) inflates FS from 0.936 to 2.320. Falsified where 3D convergence, macropores, hysteresis, or root cohesion governs field failure; it also omits the transient rain infiltration treated by Iverson (2000, DOI 10.1029/2000WR900090).

## Reference values stated in the essay
- **Effective Saturation & Conductivity**: `S_e = 0.904 · K_r = 0.1662 (model)`
- **Lu–Godt–Wu Suction Stress (σ^s)**: `−21.69 kPa (σ'_n = 47.81 kPa, model)`
- **Infinite-Slope Factor of Safety (FS)**: `FS = 1.557 (τ = 17.62 kPa, model)`
- **Mohr–Coulomb Suction Regime**: `ABOVE LIMIT EQUILIBRIUM (FS >= 1.2, model)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/engineering/e14/verify_e14_unsaturated_suction.py
python skills/engineering/e14/verify_e14_unsaturated_suction.py --planted-defect
```

## Primary source
- https://doi.org/10.2136/sssaj1980.03615995004400050002x (Scite report: https://scite.ai/reports/10.2136/sssaj1980.03615995004400050002x)
- What the essay compares against: Model values (silty loam ψ = 24.0 kPa, β = 34.0°): S_e = 0.904 · K_r = 0.1662 · σ^s = −21.69 kPa · FS = 1.557 (collapses to 0.962 at ψ = 2.0 kPa)

## Recent research context
- **Lu–Godt–Wu Suction Stress, van Genuchten Exponent n & Unsaturated Slope Collapse**: Why do steep unsaturated hillslopes fail before pore water turns positive, while dry clean sands lose capillary cohesion? Coupling van Genuchten–Mualem retention (1976, 1980) with Lu, Godt & Wu suction stress (2010, DOI 10.1029/2009WR008646) separates monotonic silty loam (n = 1.60; FS drops from 1.557 at ψ = 24 kPa to 0.962 at ψ = 2 kPa) from non-monotonic clean sand (n = 2.68; FS = 0.936 at ψ = 40 kPa). Explanatory model, not for design.
