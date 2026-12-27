---
name: barragan-kubelka-munk-radiosity
description: Explanatory architectural-optics companion for Kubelka-Munk two-flux pigment reflectance and simplified diffuse enclosure radiosity. Explanation only, not a building specification or design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Luis Barragán's Chromatic Tectonics, Kubelka–Munk Pigment Radiosity & Emotional Spatial Wavefields (Folio A.07)

A plain-text companion to the essay at https://informatico.ai/architecture/a07/ (`A.07 · Barragán Chromatic Tectonics & Radiosity · Teaching Model`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`K/S = (1 − R_∞)² / (2 R_∞) · B(x,λ) = E(x,λ) + ρ(x,λ) ∫ B(y,λ) F(x,y) dA_y · CSI 09 24 00`

## Rules the essay derives
1. Scope boundary — explanation only, not an architectural, plaster, or daylighting design method; none of its assumed numbers (K/S = 0.48, F_12 = 0.61, 615/465/582 nm) may be used on a real building.
2. Kubelka-Munk reflectance — compute thick-layer diffuse reflectance R_inf = 1 / (1 + x + sqrt(x^2 + 2x)) for x = K/S > 0 (Kubelka 1948, DOI 10.1364/JOSA.38.000448), giving 0.389 at K/S = 0.48.
3. Collapsed radiosity & fixed text — 1 / (1 - R_inf * F_12) - 1 (+31.1% at F_12 = 0.61) idealizes matte surfaces (cf. Goral et al. 1984, DOI 10.1145/800031.808601); cot(theta_sun) tilts the beam while 615/465 nm and Readout 4 stay fixed text.

## How it works, in four stages
- Stage 1 (Corridor Spectral Filtering, λ ≈ 582 nm): In Casa Gilardi (1975–1977; Zanco 2001), daylight passing yellow glazing loses short-wave blue light; about 582 nm is an illustrative dominant wavelength.
- Stage 2 (Kubelka–Munk Reflectance, DOI 10.1364/JOSA.38.000448): At K/S = 0.48, thick matte reflectance R_∞ = 1 / (1 + K/S + √((K/S)² + 2 K/S)) = 0.3889 (0.389 rounded).
- Stage 3 (Collapsed Radiosity Series, cf. Goral et al. 1984, DOI 10.1145/800031.808601): With assumed return F_12 = 0.61, 1 / (1 − R_∞ F_12) − 1 gives +31.1% (illustrative model).
- Stage 4 (Direct Beam Tilt & Parallax): Collimated rays at θ_sun = 42.0° give vertical-to-horizontal irradiance ratio cot θ_sun = 1.11; Torres de Satélite rise to ~52 m (DOI 10.1111/j.1531-314X.2008.00234.x).

## Reference values stated in the essay
- **Kubelka–Munk Reflectance (R_∞, Model)**: `0.389 (at K/S = 0.48, model)`
- **Inter-Reflection Gain (Illustrative)**: `+31.1% (assumed F_12 = 0.61, model)`
- **Direct Wall / Pool Ratio (cot θ_sun, Model)**: `cot 42.0° = 1.11 (615 · 465 nm fixed)`
- **Surface & Scope Boundary (Fixed Text)**: `LAMBERTIAN MODEL · NOT A DESIGN SPEC (FIXED TEXT)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a07/verify_a07_kubelka_munk_radiosity.py
python skills/architecture/a07/verify_a07_kubelka_munk_radiosity.py --planted-defect
```

## Primary source
- https://doi.org/10.1364/JOSA.38.000448 (Scite report: https://scite.ai/reports/10.1364/JOSA.38.000448)
- What the essay compares against: Model values: R_∞ = 0.389 at K/S = 0.48 · +31.1% gain at F_12 = 0.61 · cot 42.0° = 1.11

## Recent research context
- **A Kubelka–Munk and Radiosity Reading of Luis Barragán's Architecture of Color**: Combining Paul Kubelka's two-flux scattering law (1948, DOI 10.1364/JOSA.38.000448), diffuse radiosity (Goral et al. 1984, DOI 10.1145/800031.808601), and Josef Albers's Interaction of Color (1963), this folio models how matte walls in rooms such as Casa Gilardi inter-reflect light: R_∞ = 0.389 at K/S = 0.48 and an illustrative +31.1% bounce gain at F_12 = 0.61. No building was measured.
