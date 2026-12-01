---
name: bending-active-timber-gridshell
description: AI-agnostic architectural mechanics skill for bending-active elastic timber gridshells, combining Chebyshev compass-net scissor kinematics, grid-wide normal-plus-geodesic forming stress checks, and interlayer-slip double-layer stiffening cross-checked by finite differences. An explanation of a simplified model, not a structural design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Bending-Active Elastic Timber Gridshells: Chebyshev Compass-Net Scissor Kinematics, Biaxial Forming Stress & Slip-Coupled Double-Layer Stiffening (Folio A.17)

A plain-text companion to the essay at https://informatico.ai/architecture/a17/ (`A.17 · Bending-Active Elastic Timber Gridshells & Slip-Coupled Stiffening · REV 1.0`, `REV 1.0`, redated `2026-12-01`).

## The governing relation
`∂²γ/(∂u ∂v) = −(1/R²) sin γ · σ_biax,max = (E_0/2)(d/R + b |κ_g|_max) · (EI)_eff = 2 E_0 (I_1 + γ_eff A_1 a_sym²) · p_cr^act = γ_kd (4/R²) √(B_m D_eff)`

## Rules the essay derives
1. This is an explanation of an idealized mathematical model, not a structural design method; none of its assumed parameters or numbers may be used on a real structure.
2. Enforce 0 < a < 2 R, (n_half + 1) * 2 * asin(a / (2 R)) < pi, positive outward Jacobian (t_u x t_v) . n_hat > 0, and gamma_min <= gamma_{i,j} <= 180 - gamma_min across all nodes in crown-offset 3D coordinates, cross-checking corner gamma against d^2(gamma)/(du dv) = -(1 / R^2) sin(gamma) on geodesic arc length.
3. Evaluate uncoupled single-lath biaxial erection fiber stress across the entire grid—including the orthogonal perimeter mid-edge geodesic peak |kappa_g|_max as well as the scissored corner—via sigma_biax,max = 0.5 * E_0 * (d / R + b * |kappa_g|_max) <= forming_stress_ratio * f_mk.
4. Require s_b <= L_eff / 2 and even bvp_intervals >= 200; treating K_ser as the lumped lath-to-lath slip modulus of one shear-block assembly connecting u_1 and u_2, compute single-ply reference factor gamma_1 = K_ser * L_eff^2 / (K_ser * L_eff^2 + pi^2 * E_0 * A_1 * s_b) (safe at K_ser = 0) and symmetric two-layer Steiner efficiency gamma_eff = 2 * gamma_1 / (1 + gamma_1) with normal half-arm a_sym = d, cross-checked against an h^2-scaled tridiagonal interlayer-slip BVP solve.
5. Compare post-locked continuum critical pressure p_cr^act = gamma_kd * (4 / R^2) * sqrt(B_m * D_eff) against unlocked K_ser = 0 sliding failure, stating explicitly that post-locking diagonal shear bracing is assumed and wood creep, finger-joint fracture, bolt splitting, and snow drift are omitted.

## How it works, in four stages
- Stage 1 (Chebyshev Compass-Net Scissor Kinematics): Continuous spliced timber laths pinned through circular center-bolt crossings at fixed spacing a = 0.50 m scissor in plane without axial stretching, while longitudinally slotted outer-ply holes let stacked parallel laths slide along their axes during erection (topic lineage: Liddell 2015, DOI 10.1016/j.csse.2015.08.001; Bouhaya, Baverel, and Caron 2014, DOI 10.1007/s00158-014-1088-9; bibliographic records read). On an idealized R = 20.0 m spherical cap across a 20 × 20 quadrant (10.000 m lath chord sum, 10.0003 m spherical arc, 19.18 m meridian span, 2.448 m crown rise, 5.169 m corner drop), cancellation-free 3D Householder sphere-reflection compass geometry narrows the crossing angle from 90.0° at the crown to 75.72° at the corner (14.28° shear, above the assumed 45.0° collision floor), agreeing within 0.0012° with the intrinsic Chebyshev sine-Gordon equation ∂²γ/(∂u ∂v) = −(1/R²) sin γ.
- Stage 2 (Grid-Wide Normal & Geodesic Biaxial Forming Stress Window): During erection, two stacked lath layers slide uncoupled through their longitudinal slots so normal bending stress scales with single-lath thickness d = 40.0 mm rather than full stack depth (topic lineage: Lienhard et al. 2013, DOI 10.1260/0266-3511.28.3-4.187; bibliographic record read). At assumed E_0 = 11.0 GPa and b = 50.0 mm, laths bend normal to the sphere at κ_n = 1/R = 0.05000 m⁻¹ (σ_crown = E_0 d / (2 R) = 11.00 MPa) and tangentially at geodesic curvature |κ_g| = |∂γ/∂u|. Because scissoring reduces sin γ < 1 toward the corner, |κ_g| peaks at the orthogonal perimeter mid-edge (u = 0, v = s_max) at |κ_g|_max = 0.02500 m⁻¹ (+6.88 MPa lateral stress, peak biaxial fiber stress 17.88 MPa, utilization 0.859 ≤ 1.00 against the assumed short-term limit 0.65 f_mk = 20.80 MPa at f_mk = 32.0 MPa), slightly above the scissored corner (|κ_g|_corner = 0.02474 m⁻¹, +6.80 MPa lateral, 17.80 MPa biaxial).
- Stage 3 (Post-Forming Shear-Block Slip Stiffening): In a four-ply [u_1, v_1, u_2, v_2] stack, the intervening 40.0 mm cross-lath holds the two parallel u-laths at center-to-center distance d_c = 80.0 mm (symmetric normal half-arm a_sym = d = 40.0 mm, invariant under in-plane scissoring; topic lineage on partial-slip composite beams: Girhammar 2009, DOI 10.1016/j.ijmecsci.2009.05.003, bibliographic record read). Clamping timber shear-block assemblies with assumed net lath-to-lath slip modulus K_ser = 6.0 kN/mm at spacing s_b = 1.0 m over half-arch wavelength L_eff = 10.0 m yields single-ply reference slip factor γ_1 = 0.7343 and symmetric double-layer Steiner efficiency γ_eff = 2 γ_1 / (1 + γ_1) = 0.8468 in this folio's stacked-ply derivation, lifting rib stiffness 11.16× from (EI)_0 = 5.867 kN·m² to (EI)_eff = 65.480 kN·m² (76.267 kN·m² rigid ceiling) and matching a 600-interval h²-scaled tridiagonal interlayer-slip boundary-value solve to 3.2 × 10⁻⁷ relative difference.
- Stage 4 (Equivalent Braced-Shell Buckling & Open Real-World Boundaries): Coupling crown-spacing membrane stiffness B_m = 2 E_0 A_1 / a = 88.00 MN/m with post-locked flexural rigidity D_eff = (EI)_eff / a = 130.96 kN·m in the continuum shell relation p_cr^cl = (4 / R²) √(B_m D_eff) = 33.95 kN/m² (combining 1D beam slip with an idealized diagonally braced cap expression that reduces to Zoelly's ν = 0 formula when homogeneous) and applying assumed knockdown γ_kd = 0.25 gives p_cr^act = 8.49 kN/m² and modeled buckling ratio SF = 5.30 ≥ 3.00 at assumed service load q_serv = 1.60 kN/m². Leaving shear blocks unlocked (K_ser = 0) drops p_cr^act to 2.54 kN/m² and SF to 1.59 < 3.00; omitting diagonal cable shear compliance, hygromorphic wood creep, finger-joint splitting, and asymmetric snow drift restricts this model strictly to mathematical explanation.

## Reference values stated in the essay
- **Corner Scissor Angle (Fixed Grid)**: `75.72° (14.28° Shear · Floor 45.0° · Fixed Grid)`
- **Peak Mid-Edge Forming Stress**: `17.88 MPa ≤ 20.80 MPa (Util 0.859, model)`
- **Slip-Coupled Rib Stiffness**: `65.480 kN·m² (11.16× vs. 5.867 Sliding · γ_eff = 0.8468)`
- **Modeled Buckling & Forming Window**: `SF = 5.30 ≥ 3.00 · Within Forming & Buckling Bounds`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a17/verify_a17_elastic_gridshell.py
python skills/architecture/a17/verify_a17_elastic_gridshell.py --planted-defect
```

## Primary source
- https://doi.org/10.1260/0266-3511.28.3-4.187 (Scite report: https://scite.ai/reports/10.1260/0266-3511.28.3-4.187)
- What the essay compares against: Assumed model values (not measurements): R = 20.0 m · a = 0.50 m · 20 × 20 half-grid (19.18 m meridian span, 2.448 m crown rise) · 50 × 40 mm laths · γ_corner = 75.72° · σ_biax,max = 17.88 MPa ≤ 20.80 MPa (0.859 util; 17.80 MPa corner) · γ_eff = 0.8468 · (EI)_eff = 65.480 kN·m² (11.16× vs. 5.867 sliding) · SF = 5.30 vs. 1.59 unlocked

## Recent research context
- **Sliding Slots Let Slender Timber Laths Bend onto a Dome Before Clamped Shear Blocks Build Rib Depth**: On Folio A.17's idealized R = 20.0 m spherical compass net (a = 0.50 m, 20 × 20 quadrant, γ_corner = 75.72°), uncoupled 50 × 40 mm laths keep peak perimeter mid-edge forming stress at 17.88 MPa ≤ 20.80 MPa before K_ser = 6.0 kN/mm shear blocks raise rib stiffness 11.16× (5.867 to 65.480 kN·m², BVP 65.4801 kN·m²) and lift modeled buckling SF from 1.59 to 5.30. An explanation of a simplified model, not a design method.
