---
name: herschel-bulkley-yield-rheology
description: AI-agnostic civil and non-Newtonian fluid mechanics guide for Herschel-Bulkley and Bingham pipe rheology and plug-flow kinematics (r_p/R = tau_0/tau_w). Explanation, not a design method; none of its numbers may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Herschel–Bulkley Yield-Stress Rheology: High-Performance Concrete Pumping & Tremie Placement (Folio E.02)

A plain-text companion to the essay at https://informatico.ai/engineering/e02/ (`E.02 · Concrete Yield Rheology · CSI 03 30 00`, `REV 1.4`, redated `2026-11-14`).

## The governing relation
`τ = τ_0 + K γ̇^n · r_p / R = τ_0 / τ_w · ΔP/L = 2τ_w/R`

## Rules the essay derives
1. Explanation, not a design method: none of this folio's assumed numbers (R = 62.5 mm, K = 8.5 Pa*s^n, n = 0.65, tau_0 = 28.0 Pa, DeltaP/L = 2.40 kPa/m, Q = 6.6 m^3/hr, or 650 mm slump flow) may be used on a real structure.
2. Yield mobilization & plug core: flow in the homogeneous pipe model requires tau_w = (DeltaP * R)/(2L) > tau_0 (lockup at DeltaP/L <= 0.896 kPa/m for tau_0 = 28.0 Pa), with unsheared plug ratio r_p / R = tau_0 / tau_w.
3. Herschel-Bulkley vs. Buckingham-Reiner integral: integrate ((tau(r) - tau_0)/K)^(1/n) across r_p < r <= R (Chilton & Stainsby 1998, DOI 10.1061/(ASCE)0733-9429(1998)124:5(522)), which reduces at n = 1 to Q = (pi R^3 tau_w / (4 K)) [1 - (4/3)(r_p/R) + (1/3)(r_p/R)^4] and omits concrete's wall lubrication layer.

## How it works, in four stages
- Stage 1 (Solid Arrest, τ_w ≤ τ_0): When wall shear stress stays at or below yield stress τ_0, the homogeneous pipe model remains at zero discharge.
- Stage 2 (Unsheared Plug Core, r ≤ r_p): For τ_w > τ_0, a central core of radius r_p / R = τ_0 / τ_w (23.3 mm at defaults) translates without internal shear.
- Stage 3 (Sheared Annulus, r_p < r ≤ R): Shear concentrates in the outer ring under assumed illustrative constants R = 62.5 mm, K = 8.5 Pa·sⁿ, and n = 0.65.
- Stage 4 (Superplasticizer & Wall-Layer Note): Polycarboxylate admixtures lower yield stress, and real pumped concrete forms a paste wall film not modeled here.

## Reference values stated in the essay
- **Wall Shear Stress**: `75.0 Pa`
- **Plug Core Radius Ratio**: `37.3% (23.3 mm)`
- **Discharge Output**: `6.6 m³/hr (8.6 yd³/hr) · model, K = 8.5 Pa·sⁿ, n = 0.65`
- **Pumping State**: `MOBILIZED IN THE MODEL (τ_w > τ_0)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1016/j.cemconcomp.2015.11.002 (Scite report: https://scite.ai/reports/10.1016/j.cemconcomp.2015.11.002)
- What the essay compares against: Model values: 125 mm pipe · τ_w = 75.0 Pa and r_p/R = 37.3% at defaults

## Recent research context
- **The Paste Layer at the Pipe Wall Shapes Concrete Pumping Pressure**: Bingham (1922) and Herschel–Bulkley (1926, DOI 10.1007/BF01432034) model a uniform yield-stress fluid. In real concrete pipes, migrating cement paste forms a wall lubrication layer studied by Feys, Khayat & Khatib (2016, DOI 10.1016/j.cemconcomp.2015.11.002) and reviewed by De Schutter & Feys (2016, DOI 10.21809/rilemtechlett.2016.15).
