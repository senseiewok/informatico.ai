---
name: courtyard-street-canyon-radiosity
description: AI-agnostic urban microclimate and radiative architecture skill for 2D street canyons, combining 36-strip Hottel crossed-string view factors, multi-bounce specular curtain-wall downward reflection, nonlinear Stefan-Boltzmann surface energy balance, standing-cylinder pedestrian mean radiant temperature, and nocturnal sky-view cooling cross-checked by polar ray quadrature. An explanation of a simplified model, not an architectural or urban design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Shaded Courtyard Street Canyons vs. Specular Glass Avenues: Hottel Crossed-String Radiosity, Curtain-Wall Mirror Down-Bounce & Nocturnal Sky-View Purge (Folio A.18)

A plain-text companion to the essay at https://informatico.ai/architecture/a18/ (`A.18 · Shaded Courtyard Street Canyons vs. Specular Glass Avenues · REV 1.0`, `REV 1.0`, redated `2026-12-20`).

## The governing relation
`F_{i→j} = (|p_1−q_1| + |p_2−q_2| − |p_2−q_1| − |p_1−q_2|) / (2 L_i) · ψ_sky = √(1 + (H/W)²) − H/W · q_sw,i + ε(G_lw,i − σ T_i⁴) = h_c(T_i − T_air) + u_sub(T_i − T_core) · T_mrt = (S_rad / [ε_p σ])^(1/4)`

## Rules the essay derives
1. This is an explanation of an idealized 2D mathematical model, not an architectural, urban-design, or mechanical-cooling method; none of its assumed parameters or numbers may be used on a real building, street, or structure, or as clinical heat-safety advice.
2. Subdivide left wall, floor, and right wall into M >= 12 strips each in counterclockwise perimeter order; compute pairwise Hottel crossed-string view factors F_{i->j} = (|p_1-q_1| + |p_2-q_2| - |p_2-q_1| - |p_1-q_2|) / (2 L_i), checking reciprocity L_i F_{i->j} = L_j F_{j->i} and row closure sum_j F_{i->j} + F_{i->S} = 1 within 1e-12.
3. Enforce strict surface optical closure rho_spec + rho_diff + a_ext + tau_win = 1 on walls and floor; fold collimated wall specular reflections downward across width W by vertical drop Delta_z = W tan(beta_perp) until termination on the matte floor, solve isotropic diffuse radiosity with rho_hem = rho_diff + rho_spec, and check total shortwave power closure W (I_b sin(beta_perp) + I_d) = P_abs + P_trans + P_esc within 1e-9 W/m.
4. Solve nonlinear gray-body Stefan-Boltzmann surface balance q_sw,i + eps (G_lw,i - sigma T_i^4) = h_c (T_i - T_air) + u_sub (T_i - T_core) with J_sky = eps_sky sigma T_air^4, and evaluate pedestrian T_mrt = (S_rad / [eps_p sigma])^(1/4) using the disclosed mixed 3D capped-cylinder beam factor f_p(beta_perp) paired with 2D planar subtended-angle view weights w_i = Delta_theta_i / (2 pi) across 8 walkway points over [0.35 W, 0.65 W] at z_p = 1.10 m.
5. Evaluate both daytime shade T_mrt and nocturnal floor net radiative loss q_floor,night across the same canyon geometry so narrow-alley nocturnal sky-view trapping (low psi_sky) is tested alongside wide-avenue daytime solar overheat, stating omitted 3D wind, tree transpiration, transient mass, and humidity physics explicitly.

## How it works, in four stages
- Stage 1 (Hottel Crossed-String Enclosure & Floor Sky-View Geometry): Subdividing left wall, street floor, and right wall of an idealized H = 12.0 m 2D street canyon into 12 strips each (36 strips total) gives exact pairwise view factors F_{i→j} = (|p_1−q_1| + |p_2−q_2| − |p_2−q_1| − |p_1−q_2|) / (2 L_i) satisfying reciprocity to 10⁻¹⁵ and row closure ∑_j F_{i→j} + F_{i→S} = 1 (topic lineage: Harman, Best, and Belcher 2004, DOI 10.1023/a:1026029822517; bibliographic record read). At default width W = 8.0 m (aspect ratio H/W = 1.50) and cross-canyon solar altitude β_⊥ = 60°, the floor-average sky-view factor equals ψ_sky = √(1 + [H/W]²) − H/W = 0.3028 while the left cornice casts shadow across x_sh = H cot 60° = 6.928 m, shading 86.6% of the street floor and 100% of the central walkway [0.35 W, 0.65 W].
- Stage 2 (Specular Curtain-Wall Down-Bounce vs. Diffuse Courtyard Scatter): Enforcing surface optical closure ρ_spec + ρ_diff + a_ext + τ_win = 1 on every strip closes incoming shortwave power W(I_b sin β_⊥ + I_d) against exterior absorption, window transmission, and sky escape within 10⁻¹⁰ W/m (topic lineage: Salvati, Kolokotroni, and Kotopouleas 2022, DOI 10.1016/j.buildenv.2021.108459; bibliographic record read). Matte lime-washed walls (ρ_diff = 0.50, a_ext = 0.50) scatter upper-wall sunlight isotropically so canyon effective albedo reaches α_eff = 0.169 at W = 8.0 m, β_⊥ = 60°. Replacing them with specular curtain walls (ρ_spec = 0.42, ρ_diff = 0.06, a_ext = 0.30, τ_win = 0.22) and dark asphalt (ρ_diff = 0.08, a_ext = 0.92) folds direct beam radiation downward into geometric shadow, cutting α_eff to 0.046 and raising walkway T_mrt by +3.30 °C at 60° and +6.81 °C at β_⊥ = 45° (48.73 vs. 41.91 °C under 100% floor shade).
- Stage 3 (Nonlinear Stefan–Boltzmann Balance & Wide-Avenue Overheat): Coupling absorbed shortwave q_sw,i with ε = 0.92 gray longwave enclosure radiosity, daytime convection (h_c = 10.5 W/[m²·K] at assumed T_air = 34.0 °C), and substrate conductance to an assumed 27.0 °C thermal-mass core yields daytime surface temperatures and 8-point walkway standing-cylinder Mean Radiant Temperature T_mrt (topic lineage: Ali-Toudert and Mayer 2006, DOI 10.1016/j.buildenv.2005.01.013; Zhou, Antonini, and Gaspari 2025, DOI 10.3390/en18205433; bibliographic records read). At W = 8.0 m, β_⊥ = 60°, courtyard pavers settle at 39.93 °C and walkway T_mrt stays at 47.51 °C ≤ 50.00 °C (model bound). Widening to a W = 20.0 m glass avenue (H/W = 0.60, 34.6% shade) heats dark asphalt to 60.26 °C and lifts walkway T_mrt to 64.82 °C (+17.31 °C above the 8.0 m courtyard), while unshaded bright stone at 20.0 m reaches 69.20 °C from upward shortwave scatter.
- Stage 4 (Nocturnal Sky-View Purge vs. Narrow-Alley Infrared Trap): After sunset (q_sw = 0, assumed T_air,night = 23.0 °C, stored thermal-mass core T_core,night = 29.5 °C, clear-sky emissivity ε_sky,night = 0.72), the street floor cools by radiating infrared energy through its sky-view wedge ψ_sky (topic lineage: Oke 1981, DOI 10.1002/joc.3370010304; Domínguez-Torres and Domínguez-Delgado 2024, DOI 10.1007/s12273-024-1153-2; bibliographic records read). At W = 8.0 m (ψ_sky = 0.3028), net nocturnal floor radiative loss is 34.78 W/m² ≥ 30.00 W/m² (cooling stone to 23.62 °C). Narrowing the canyon to W = 4.0 m (H/W = 3.00, ψ_sky = 0.1623) traps warm wall infrared so floor purge drops to 19.02 W/m² < 30.00 W/m² (floor 24.94 °C); omitting 3D wind advection, evapotranspiration, transient storage, and humidity restricts this model strictly to mathematical explanation.

## Reference values stated in the essay
- **Canyon Aspect, Shade & Floor SVF**: `H/W = 1.50 · 86.6% Floor Shade · ψ_sky = 0.3028`
- **Daytime Courtyard Walkway T_mrt**: `47.51 °C ≤ 50.00 °C (Floor 39.93 °C · α_eff = 0.169, model)`
- **Specular Glass & Asphalt Comparator**: `50.81 °C (+3.30 °C vs. Courtyard · Asphalt 51.47 °C, model)`
- **Nocturnal Purge & Two-Sided Window**: `34.78 W/m² ≥ 30.00 · Within Day Shade & Night Purge Bounds`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a18/verify_a18_courtyard_canyon.py
python skills/architecture/a18/verify_a18_courtyard_canyon.py --planted-defect
```

## Primary source
- https://doi.org/10.1002/joc.3370010304 (Scite report: https://scite.ai/reports/10.1002/joc.3370010304)
- What the essay compares against: Assumed model values (not field measurements): H = 12.0 m · W = 8.0 m (H/W = 1.50) · β_⊥ = 60° · 86.6% floor shade · ψ_sky = 0.3028 · Courtyard T_mrt = 47.51 °C ≤ 50.00 °C (floor 39.93 °C, α_eff = 0.169) · Same-width specular glass 50.81 °C (+3.30 °C; +6.81 °C at 45°; 20 m avenue 64.82 °C, asphalt 60.26 °C) · Night floor purge 34.78 W/m² ≥ 30.00 (19.02 at W = 4.0 m)

## Recent research context
- **Matte Courtyard Proportions Shade Afternoon Walkers Without Sealing Off the Cool Night Sky**: On Folio A.18's idealized H = 12.0 m 36-strip street canyon at W = 8.0 m (H/W = 1.50, ψ_sky = 0.3028) and β_⊥ = 60°, matte lime-washed walls keep walkway T_mrt at 47.51 °C (vs. 50.81 °C for same-width specular glass + asphalt and 64.82 °C on a 20.0 m glass avenue) while preserving 34.78 W/m² nocturnal floor purge (vs. 19.02 W/m² in a 4.0 m slot). An explanation of a simplified model, not a design method.
