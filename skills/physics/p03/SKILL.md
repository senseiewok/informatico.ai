---
name: mucus-soft-matter
description: AI-agnostic soft-matter physics skill for Carreau shear-thinning, de Gennes flexible-chain mesh scaling, Ogston static void fraction, and nanoparticle subdiffusion (not medical advice).
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Soft Matter Rheology and Anomalous Subdiffusion in Entangled Mucin Hydrogels (Folio P.03)

A plain-text companion to the essay at https://informatico.ai/physics/p03/ (`P.03 · Soft Matter & Subdiffusion`, `REV 1.2`, redated `2026-11-02`).

## The governing relation
`η(γ̇) = η_∞ + (η_0 − η_∞)[1 + (λ γ̇)²]^((n−1)/2) · ξ_mesh ~ w^(−0.75)`

## Rules the essay derives
1. Scale assumed flexible-chain mesh pore diameter as xi = 140 * (2.0 / w)^0.75 nm for w in [1, 10]%.
2. Evaluate 4-parameter Carreau viscosity (a = 2, n = 0.30). Verify d(eta)/d(gamma_dot) < 0 and d(tau)/d(gamma_dot) > 0.
3. Distinguish Ogston static void fraction K = exp(-pi*(r_p/xi)^2) from Ogston-Johnson diffusivity D/D_0 ~ exp(-sqrt(pi)*r_p/xi).
4. Qualify plug thresholds (w >= 7.0%) with d_p >= xi. Treat outputs as an educational model, not medical advice.

## How it works, in four stages
- Stage 1 (Healthy 2% Reference Mesh): Assumed ξ_0 = 140.0 nm at w = 2.0% keeps a 65 nm bead mobile. Model α = 0.814 and Ogston void K = 0.844.
- Stage 2 (Carreau Shear-Thinning): Under the 4-parameter Carreau law (a = 2, n = 0.30), 10 s⁻¹ shear cuts viscosity ~38% at 2% solids (0.055 → 0.034 Pa·s). At 8% solids, 10 s⁻¹ drops it ~8.5× (8.98 → 1.06 Pa·s) and 100 s⁻¹ drops it ~42×.
- Stage 3 (Dehydration & Mesh Shrinkage): Raising solids to 8.0% shrinks model ξ to 49.5 nm via w^(−0.75). That crosses below d_p = 65 nm inside the w ≥ 7% plug zone.
- Stage 4 (Steric Caging Cutoff): Once d_p ≥ ξ, the piecewise closure drops α to 0.152 for 65 nm beads at 8% solids. A 20 nm bead stays mobile (α = 0.809 at 10% solids).

## Reference values stated in the essay
- **Mesh Pore Size (ξ_mesh)**: `140.0 nm (w = 2.0%, ξ_0 = 140 nm model)`
- **Subdiffusion Exponent (α)**: `0.814 (d_p/ξ = 0.464, K = 0.844, model)`
- **Zero-Shear Viscosity (η_0)**: `0.055 Pa·s (η(10 s⁻¹) = 0.034 Pa·s, model)`
- **Transport Regime**: `MOBILE PENETRATION (d_p < ξ, MODEL)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p03/verify_p03_mucus_rheology.py
python skills/physics/p03/verify_p03_mucus_rheology.py --planted-defect
```

## Primary source
- https://doi.org/10.1103/PhysRevLett.74.1250 (Scite report: https://scite.ai/reports/10.1103/PhysRevLett.74.1250)
- What the essay compares against: Carreau 1972 · de Gennes 1979 · Mason & Weitz 1995 · Lai et al. 2007/2009

## Recent research context
- **Single-Particle Tracking Connects Polymer Mesh Scaling and Surface Shielding in Human Mucus**: Pairing de Gennes polymer correlation scaling with Mason–Weitz generalized Stokes–Einstein microrheology (Phys. Rev. Lett. DOI 10.1103/PhysRevLett.74.1250), multiple-particle tracking (Lai et al. PNAS 2007, DOI 10.1073/pnas.0608611104) showed that densely PEGylated polymeric nanoparticles diffused rapidly through fresh undiluted human cervicovaginal mucus.
