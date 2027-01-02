---
name: taylor-cone-ehd-rayleigh-aerosol
description: AI-agnostic fluid and electrohydrodynamic physics skill for Sir Geoffrey Taylor's 49.3-degree cone (P_{1/2}(cos theta_0) = 0), Lord Rayleigh's droplet fission limit, and Ganan-Calvo monodisperse aerosol scaling.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Electrohydrodynamic Taylor Cones (49.3°), Rayleigh Fission Limits & Precision Monodisperse Aerosol Jet Physics (Folio P.09)

A plain-text companion to the essay at https://informatico.ai/physics/p09/ (`P.09 · Taylor Cone EHD & Rayleigh Aerosol Physics`, `REV 1.1`, redated `2026-11-03`).

## The governing relation
`P_{1/2}(cos θ_0) = 0 ⇒ θ_T = 49.3° · q_R = 8π √(ε_0 γ R³) · d_drop ~ (ρ ε_0 Q³ / γ K)^(1/6)`

## Rules the essay derives
1. This folio is an explanation, not a device design or medical advice; none of its numbers may be used to build, test or dose an inhaler. Verify the equilibrium half-angle alpha_T = 49.29 deg from P_{1/2}(cos(pi - alpha_T)) = 0.
2. Compute d ~ (rho * epsilon_0 * Q^3 / (gamma * K_cond))^(1/6) with stated fluid properties and prefactor. For water (rho = 1000 kg/m^3, gamma = 0.072 N/m) and prefactor 1, it gives 0.36 um at Q = 1.20 uL/min, K = 0.45 S/m, not the page's fixed 2.42 um reference.
3. Check Rayleigh stability q < q_R = 8 * pi * sqrt(epsilon_0 * gamma * R^3). The page keeps q / q_R at an assumed 0.68 without computing it.

## How it works, in four stages
- Stage 1 (Taylor Cone, DOI 10.1098/rspa.1964.0151): Maxwell stress ½ ε_0 E_n² balances Laplace pressure γ cot α / r at P_{1/2}(cos 130.7°) = 0, fixing θ_T = 49.3°.
- Stage 2 (Gañán-Calvo Cone-Jet Necking, DOI 10.1103/PhysRevLett.79.217): Charge relaxation τ_e = ε / K sets how fast free charge reaches the surface as a thin jet forms.
- Stage 3 (Droplet Size Window, 1.5–3.5 μm): At Q = 1.20 μL/min and K = 0.45 S/m, the page fixes a 2.42 μm reference and scales it as Q^(1/2) K^(-1/6). With water and an assumed prefactor of 1, the bare scaling law gives about 0.36 μm.
- Stage 4 (Rayleigh Fission Guard, Continuing P.06): The page keeps an assumed charge ratio q / q_R = 0.68 < 1.00 below fission. Cargo survival during spraying is not modeled.

## Reference values stated in the essay
- **Taylor Half-Angle (θ_T)**: `49.29° (P_{1/2} Zero)`
- **Monodisperse Droplet (d_drop)**: `2.42 μm (fixed reference, in 1.5–3.5 μm window)`
- **Rayleigh Charge Ratio (q/q_R)**: `0.68 (assumed, not computed)`
- **Droplet-Size Window Verdict**: `INSIDE MODEL WINDOW`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p09/verify_p09_taylor_cone.py
python skills/physics/p09/verify_p09_taylor_cone.py --planted-defect
```

## Primary source
- https://doi.org/10.1098/rspa.1964.0151 (Scite report: https://scite.ai/reports/10.1098/rspa.1964.0151)
- What the essay compares against: Q = 1.20 μL/min · K = 0.45 S/m ⇒ d_drop = 2.42 μm (fixed reference) · q/q_R = 0.68 (assumed)

## Recent research context
- **Sir Geoffrey Taylor's 49.3° Electrohydrodynamic Cone & the Rayleigh Charge Limit, Explained for Electrospray**: Sir Geoffrey Ingram Taylor's P_{1/2}(cos θ_0) = 0 equilibrium cone (Proc. R. Soc. A DOI 10.1098/rspa.1964.0151) and Gañán-Calvo's cone-jet scaling show how an electric field turns a liquid into a fine mist and how droplet size changes with flow and conductivity. The folio does not model whether mRNA cargo survives spraying.
