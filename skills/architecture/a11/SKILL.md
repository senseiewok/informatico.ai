---
name: 3d-polyhedral-graphic-statics
description: Explanatory companion for 3D polyhedral graphic statics, 2D Airy concavity, and lumped roof 8–13 μm sky-cooling arithmetic. Explanation only, not a structural design method; no folio number may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# 3D Polyhedral Graphic Statics & Airy Stress Surfaces: Maxwell–Rankine Reciprocal Polyhedra, Guastavino Tile Vaulting & Zero-Rebar Floors (Folio A.11)

A plain-text companion to the essay at https://informatico.ai/architecture/a11/ (`A.11 · 3D Polyhedral Graphic Statics & Sky-Cooling Vaults · REV 1.7`, `REV 1.7`, redated `2026-12-29`).

## The governing relation
`σ_xx = Φ_yy · σ_yy = Φ_xx · Φ_xx, Φ_yy < 0, det(H_Φ) > 0 (2D Airy) · N_i ∝ A_i^* (3D) · q_net(T_a)`

## Rules the essay derives
1. Explanation only, not a structural design method: no thrust, force, or cooling number from this folio may be used on a real structure.
2. In 3D reciprocal force diagrams Gamma^*, verify both polyhedral closure (||sum a_i*|| < 1e-12 kN) and face-to-rib orthogonality (Gamma perp Gamma*, N_i = k_F * A_i*); closure alone does not ensure equilibrium.
3. In a 2D Airy model (tension-positive N_xx = Phi_yy, N_yy = Phi_xx), check Phi_xx < 0, Phi_yy < 0, tr(H_Phi) < 0, and det(H_Phi) > 0 for one load case; det > 0 alone also allows pure tension, and this does not check buckling or support movement.
4. For an exposed roof only, treat q_net(T_a) = q_sky_net(T_a) - q_solar*(1 - R_solar) and Delta T_eq = -q_net(T_a) / h_comb as a lumped arithmetic check that omits atmospheric-window spectral transmissivity.

## How it works, in four stages
- Stage 1 (2D Airy Surface): Under tension-positive resultants (N_xx = Φ_yy, N_yy = Φ_xx), Maxwell (1864, DOI 10.1080/14786446408643663; 1870, DOI 10.1017/S0080456800026351) linked frames to stress functions. On a 10 m parabolic dome (w = 11.5 kN/m², f/L = 0.16), Pucher balance gives H_proj = 44.92 kN/m (Block & Ochsendorf 2007).
- Stage 2 (3D Dual Polyhedra): Akbarzadeh, Van Mele & Block (2015, DOI 10.1016/j.cad.2015.01.006) pair each bar perpendicular to a closed face (N_i ∝ A_i^*). For four crown ribs under P = 115.0 kN at f/L = 0.16, a 5-face pyramid closes to < 1e-12 kN with H = 89.8 kN and N = 94.3 kN.
- Stage 3 (Concavity & Boundary): 2D compression needs Φ_xx < 0, Φ_yy < 0, and det(H_Φ) = +2018.0 (kN/m)² > 0; det > 0 alone also allows tension. Explanation only, not a structural design method; none of its numbers may be used on a real structure.
- Stage 4 (Lumped Roof Cooling): On an exposed roof only (Mandal et al. 2018, DOI 10.1126/science.aat9513), R_solar = 0.96 under 890 W/m² absorbs 35.6 W/m². With lumped sky exchange 134.0 W/m² and h_comb = 13.9 W/(m²·K), q_net(T_a) = 98.4 W/m² and ΔT_eq ≈ −7.08 °C. Toolbox X.03 (/toolchain/x03/) holds a separate arch kit.

## Reference values stated in the essay
- **2D Airy Concavity & Projected Thrust**: `−44.92 kN/m · det(H_Φ) = +2018.0 (kN/m)²`
- **3D Dual Polyhedron Cell (4-Rib Crown)**: `Rib N = 94.3 kN · Thrust H = 89.8 kN (Γ ⊥ Γ*)`
- **Separate 8–13 μm Roof Sky-Cooling**: `98.4 W/m² at T_a · ΔT_eq ≈ −7.08 °C (Fixed Roof Calc)`
- **A.11 Model Boundary**: `EXPLANATORY MODEL · NOT A DESIGN METHOD`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a11/verify_a11_polyhedral_statics.py
python skills/architecture/a11/verify_a11_polyhedral_statics.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/j.cad.2015.01.006 (Scite report: https://scite.ai/reports/10.1016/j.cad.2015.01.006)
- What the essay compares against: ζ = 1.15, f/L = 0.16: N = 94.3 kN, H = 89.8 kN · H_proj = 44.92 kN/m, det(H_Φ) = +2018.0 (kN/m)² · q_net = 98.4 W/m², ΔT_eq ≈ −7.08 °C

## Recent research context
- **3D Polyhedral Graphic Statics, 2D Airy Concavity & Lumped Roof Sky-Cooling**: This folio verifies a 4-rib 3D reciprocal pyramid (Akbarzadeh et al. 2015, DOI 10.1016/j.cad.2015.01.006) and a 2D Airy shell beside a fixed roof cooling check (Raman et al. 2014, DOI 10.1038/nature13883; Mandal et al. 2018, DOI 10.1126/science.aat9513). At ζ = 1.15 and f/L = 0.16, N = 94.3 kN, H = 89.8 kN, H_proj = 44.92 kN/m, and q_net = 98.4 W/m² (−7.08 °C). Küpfer et al. (2025) report one unreinforced funicular floor using about one-third the material of a flat slab. Explanatory model only, not a design method.
