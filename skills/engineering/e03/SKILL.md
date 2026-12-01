---
name: acoustic-helmholtz-metamaterial
description: Explanatory companion for sub-wavelength Helmholtz resonators, Stinson viscothermal boundary layers, and critical-coupling surrogates; explanation only, not an acoustic or structural design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Sub-Wavelength Acoustic Metamaterial Helmholtz Arrays and Viscothermal Boundary-Layer Damping (Folio E.03)

A plain-text companion to the essay at https://informatico.ai/engineering/e03/ (`E.03 · Acoustic Metamaterials & Viscothermal Damping · CSI 09 84 13`, `REV 1.3`, redated `2026-11-14`).

## The governing relation
`δ_v = √(2ν/ω) · Z_s = ρ_0 c_0 ⇒ α = 1.0 · CSI 09 84 13`

## Rules the essay derives
1. This untested folio is an explanation, not an acoustic, HVAC, or structural design method; none of its model estimates may be used on a real building or duct.
2. Under stated assumptions for dry air at about 20 °C (nu = 1.516e-5 m^2/s, f_0 = 160 Hz), compute delta_v = 1000 * sqrt(nu / (pi * f)) mm (0.174 mm at 160 Hz; Wo = 5.29 at r_neck = 0.65 mm), Re(Z_s/Z_0) = 1.04 / (r_neck / 0.65)^1.35, and Im(Z_s/Z_0) = 4.0 * (f / 160 - 160 / f).
3. Distinguish critical coupling Re(Z_s) = rho_0 * c_0, Im(Z_s) = 0 (Romero-García et al. 2016) and Stinson (1991) tube theory from effects omitted by this linear surrogate, including neck end corrections, inter-cavity near-field coupling, and high-SPL vortex shedding.

## How it works, in four stages
- Stage 1 (Viscous Boundary Layer): For dry air near 20 °C (ν = 1.516 × 10⁻⁵ m²/s), δ_v = √(2ν/ω) = √(ν/(πf)) gives 0.174 mm at f = 160 Hz.
- Stage 2 (Neck-to-Layer Ratio): At r_neck = 0.65 mm and 160 Hz, r_neck/δ_v ≈ 3.74 (Womersley Wo = √2 r_neck/δ_v ≈ 5.29), where wall shear damps oscillating air (Stinson 1991).
- Stage 3 (Critical Coupling & Surrogates): Critical coupling matches internal loss to air (Romero-García et al. 2016); here assumed Re(Z_s/Z_0) = 1.04/(r_neck/0.65)^1.35 and Im(Z_s/Z_0) = 4.0(f/160 − 160/f) give α = 0.9996 at 160 Hz.
- Stage 4 (Multi-Cavity Concept): Coiled arrays pair detuned cavities for wider bands (Yang & Sheng 2017); this untested concept (not yet simulated here) sketches 125–315 Hz in about a 110 mm depth.

## Reference values stated in the essay
- **Viscous Boundary Layer (δ_v)**: `0.174 mm (at 160 Hz, model)`
- **Normalized Surface Impedance**: `Z_s / Z_0 = 1.04 + 0.00 i (model, at f_0)`
- **Normal-Incidence Absorption (α)**: `α = 0.9996 (≥ 0.90 model band)`
- **Coupling Regime (Model)**: `NEAR CRITICAL MATCH (α ≥ 0.99, model)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1146/annurev-matsci-070616-124032 (Scite report: https://scite.ai/reports/10.1146/annurev-matsci-070616-124032)
- What the essay compares against: Model values: δ_v = 0.174 mm at 160 Hz · α = 0.9996 for Z_s/Z_0 = 1.04 at f_0 = 160 Hz

## Recent research context
- **Critically Coupled Resonators Damp Low-Frequency Sound in Thin Panels**: Building on Helmholtz (1863) and Stinson's viscothermal tube theory (1991, DOI 10.1121/1.400379), coiled-space absorbers damp low-frequency tones in thicknesses well below a quarter wavelength (Yang & Sheng 2017, DOI 10.1146/annurev-matsci-070616-124032). Romero-García et al. (2016, DOI 10.1038/srep19519) showed that balancing internal viscothermal loss against aperture leakage brings resonance absorption close to unity.
