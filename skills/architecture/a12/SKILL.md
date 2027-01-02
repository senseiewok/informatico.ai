---
name: tensegrity-nullspace-skycooling
description: Explanatory companion for Pellegrino-Calladine 3-strut tensegrity prism subspaces (s=1, m=1), tangent prestress stiffness K_G(t_0), and linear exterior 8-13 um sky-cooling arithmetic. Explanation only, not a design method; no folio number may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Tensegrity Cable-Strut Domes & Radiative Sky-Cooling Envelopes: Pellegrino Equilibrium Nullspaces, Prestress Stiffening & Zero-Energy Cooling (Folio A.12)

A plain-text companion to the essay at https://informatico.ai/architecture/a12/ (`A.12 · Tensegrity Frameworks & Exterior 8–13 μm Sky-Cooling Pairing`, `REV 1.2`, redated `2026-12-29`).

## The governing relation
`A t = f · K_T = K_E + K_G(t_0) ≻ 0 · q_net(T_a) = q_sky_net(T_a) − (1 − R_solar) I_sun`

## Rules the essay derives
1. Explanation only, not a structural or thermal design method: none of this folio's numbers (185 kN, +130.9 kN/m, +65.5 kN/m, -303.6 kN, +129.3 kN, 98.4 W/m^2, -5.2 C) may be used on a real structure.
2. Verify 3-strut prism equilibrium subspaces A t = 0 and geometric stiffness u^T K_G(t_0) u > 0 summing all 12 members (positive cable terms and negative strut terms; Pellegrino & Calladine 1986, DOI 10.1016/0020-7683(86)90014-4); state free-free vs pinned-base normalization and note that strut buckling, cable slackening, wind, and ponding are omitted.
3. Keep sky-cooling arithmetic separate from statics: q_net(T_a, eps) = 133.75*eps - 30.0 W/m^2 and Delta T = -q_net / 18.9 scale an assumed constant linearly at fixed R_solar = 0.97, I_sun = 1,000 W/m^2, and h_comb = 18.9 W/(m^2*K); they are not a Planck spectral integral.

## How it works, in four stages
- Stage 1 (3-Strut Prism): Three disjoint struts (1.089 m clearance) float inside nine cables at R = 3 m, H = 4 m, θ = 30° (Calladine 1978, DOI 10.1016/0020-7683(78)90052-5).
- Stage 2 (Subspaces): With j = 6, b = 12, b − 3j + 6 = 0; 18 × 12 matrix A (Pellegrino & Calladine 1986, DOI 10.1016/0020-7683(86)90014-4) has rank 11, s = 1, m = 1.
- Stage 3 (Geometric Stiffness): Summing all 12 members at t_0 = 185 kN gives uᵀK_Gu = +130.9 kN/m free-free (+65.5 pinned), strut −303.6 kN, ring +129.3 kN. Explanation only, not a design method.
- Stage 4 (Sky-Cooling Arithmetic): With R_solar = 0.97 (Raman et al. 2014, DOI 10.1038/nature13883), I_sun = 1,000 W/m² (30.0 W/m² absorbed), q_sky = 133.75 ε W/m², and fixed h_comb = 18.9 W/(m²·K), ε = 0.96 gives q_net = 98.4 W/m² and ΔT ≈ −5.2 °C.

## Reference values stated in the essay
- **Mechanism Stiffness uᵀ K_G(t_0) u**: `+130.9 kN/m (3-Strut Prism, Free-Free)`
- **Equilibrium Forces (A t_0 = 0)**: `Strut −303.6 kN · Ring +129.3 kN (s=1, m=1)`
- **Net Daytime Sky-Cooling Flux**: `98.4 W/m² at T_a · ΔT ≈ −5.2 °C (Model)`
- **A.12 Model Boundary**: `EXPLANATORY MODEL · NOT A DESIGN METHOD`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a12/verify_a12_tensegrity_skycooling.py
python skills/architecture/a12/verify_a12_tensegrity_skycooling.py --planted-defect
```

## Primary source
- https://doi.org/10.1126/science.aat9513 (Scite report: https://scite.ai/reports/10.1126/science.aat9513)
- What the essay compares against: 3-strut prism (R = 3 m, H = 4 m, t_0 = 185 kN): uᵀK_Gu = +130.9 kN/m free-free (+65.5 pinned), strut −303.6 kN, ring +129.3 kN · q_net(T_a, 0.96) = 98.4 W/m² ⇒ ΔT ≈ −5.2 °C

## Recent research context
- **Explanatory Model: Pellegrino–Calladine 3-Strut Prism & Exterior 8–13 μm Sky-Cooling Arithmetic**: Solves Pellegrino & Calladine's 3-strut Snelson prism (DOI 10.1016/0020-7683(86)90014-4; t_0 = 185 kN ⇒ +130.9 kN/m free-free, +65.5 pinned, strut −303.6 kN, ring +129.3 kN) beside separate linear sky-cooling arithmetic (Raman et al. 2014; Mandal et al. 2018; 98.4 W/m², −5.2 °C at ε = 0.96). Explanation only, not a design method.
