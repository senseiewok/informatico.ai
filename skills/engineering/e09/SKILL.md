---
name: self-healing-concrete-washburn-calcite
description: Explanatory civil-materials reference (not a structural or concrete design method) for Lucas-Washburn imbibition, an untested two-wall calcite ODE, and cubic flow; no number here may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Autogenous Bacterial & Crystalline Self-Healing Concrete: Lucas–Washburn Capillary Imbibition, Fickian–Michaelis–Menten Calcite Precipitation & Ultrasonic Coda-Wave Digital Twins (Folio E.09)

A plain-text companion to the essay at https://informatico.ai/engineering/e09/ (`E.09 · Self-Healing Concrete · Teaching Model`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`z(t) = √(γ r cos θ · t / 2μ) · ∂C/∂t = D_eff ∇²C − V_max C/(K_m + C) · CSI 03 30 00`

## Rules the essay derives
1. Explanatory teaching model, not a structural, concrete, or materials design method (no number may be used on a real structure): compute z_cyl(t) = sqrt(gamma * w_0 * cos(theta) * t / (4 * mu)) vs planar-slit 3 * mu (ratio 2 / sqrt(3) ≈ 1.1547).
2. Under stated assumptions with Lambda_ref = 0.25 * ln(50 / 3) mm, evaluate w_rem = w_0 * exp(-Lambda_ref * k_heal / w_0), eta_seal = 1 - w_rem / w_0, and cubic flow ratio (w_rem / w_0)^3 (Witherspoon et al. 1980).
3. Label w_0 <= 0.375 * k_heal mm (0.45 mm at 1.20x, eta_seal ≈ 84.7%) and S_model = 0.40 + 0.60 * eta_seal as uncalibrated estimates, not as code limits or CWI measurements.

## How it works, in four stages
- Stage 1 (Capillary Imbibition): Under stated assumptions at 20 °C, z_cyl(t) = √(γ w_0 cos θ · t / 4μ) for r_eff = w_0/2 wets 50 mm in 0.53 s (a planar slit uses 3μ, faster by 2/√3 ≈ 1.1547).
- Stage 2 (Two-Wall Closure ODE): With Λ_ref = 0.25 ln(50/3) ≈ 0.7034 mm over T = 28 d, dw/dt = −(Λ_ref k_heal / [T w_0]) w(t) gives w_rem = 0.018 mm (94.0%) at 0.30 mm, 1.20× (untested teaching estimate).
- Stage 3 (Cubic Flow, Q ∝ w³): Smooth plates give (0.018/0.30)³ = 2.16 × 10⁻⁴ (−99.98% flow; −99.64% and 84.7% closure at w_0 = 0.45 mm). Caveat: rough cracks differ.
- Stage 4 (Proposed CWI & Surrogate): Scattered coda waves might track Δv/v (Snieder 2006); 96.4% comes from S_model = 0.40 + 0.60 η_seal, an uncalibrated estimate not verified on concrete.

## Reference values stated in the essay
- **Calcite Crack Closure (Model, η_seal)**: `94.0% (w_rem = 0.018 mm, illustrative)`
- **Cubic Flow Change (w³ Smooth-Plate Model)**: `−99.98% (idealized smooth-plate w³)`
- **Stiffness Surrogate (Uncalibrated Model)**: `96.4% (uncalibrated linear surrogate)`
- **Model Healing Window (Not a Code Check)**: `WITHIN MODEL WINDOW (w_0 ≤ 0.45 mm, illustrative)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/engineering/e09/verify_e09_washburn_calcite.py
python skills/engineering/e09/verify_e09_washburn_calcite.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/j.ecoleng.2008.12.036 (Scite report: https://scite.ai/reports/10.1016/j.ecoleng.2008.12.036)
- What the essay compares against: w_0 = 0.30 mm → w_rem = 0.018 mm (94.0%) ⇒ −99.98% ideal w³ flow

## Recent research context
- **Capillary Imbibition & Dormant Bacillus Spores in a Crack-Closure Teaching Model**: Continuing Folios E.01 and E.07, this teaching model pairs bacterial calcite precipitation (Jonkers et al. 2010, DOI 10.1016/j.ecoleng.2008.12.036; Wiktor & Jonkers 2011, DOI 10.1016/j.cemconcomp.2011.03.012) with smooth-plate cubic flow: 94.0% closure at 0.30 mm and −99.98% ideal flow (not a design method).
