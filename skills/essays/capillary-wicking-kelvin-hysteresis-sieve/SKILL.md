---
name: capillary-wicking-kelvin-hysteresis-sieve
description: "Verify Young-Laplace capillary suction, the Lucas-Washburn early-imbibition speed paradox, gravity-restrained wide-vs-narrow pore crossover, and open-cylinder Cohan capillary-condensation hysteresis (ES.24)."
license: CC0-1.0
compatibility: "Pure Python 3.10+ standard library; optional Lean 4.37+ for CapillaryKelvinSieve.lean (zero external imports)."
---

# Capillary Pressure, Washburn Crossover & Kelvin Hysteresis Sieve (`ES.24`)

Companion skill for Informatico.ai Cross-Scale Essay **ES.24** (`/essays/capillary-wicking-kelvin-hysteresis-sieve/`).

## Scope and Safety Boundaries

- **Educational model only — not structural, waterproofing, geotechnical, or clinical design.** Never use any equation or numerical output from this skill to specify masonry damp-proofing, concrete durability, porous filtration hardware, or respiratory/clinical interventions.
- **Explicit physical assumptions:** Rigid, smooth, circular cylinders with small Bond number ($\mathrm{Bo} = \rho g r^2 / \gamma \ll 1$), constant surface tension $\gamma$, and static contact angle $\theta$. Real porous solids and biological surfaces add tortuosity, pore-size distributions, contact-angle hysteresis ($\theta_a > \theta_r$), ink-bottle necks, pre-adsorbed multilayer films $t(\mathrm{RH})$, inertial startup transients (Bosanquet $t_{\mathrm{visc}} = \rho r^2 / (8\eta)$), surfactants, and deformable walls.

## Three Verification Gates

1. **Gate 1 — Young–Laplace Pressure & Jurin Height:** $\Delta P / \Delta P_0 = \cos\theta / \rho_r$, $h_{\mathrm{eq}} / h_0 = \cos\theta / \rho_r$ for $\cos\theta \in [-1, 1]$ (hydrophobic barrier when $\cos\theta < 0$); two-surface soap bubble $\Delta P = 4\gamma/r$ drains small bubbles into large ones.
2. **Gate 2 — Lucas–Washburn Paradox & Gravity Crossover:** Strictly for wetting pores ($\cos\theta > 0$): $L^2 / L_0^2 = \cos\theta \cdot \rho_r \cdot (t / t_0)$. Cutting radius by $4\times$ quadruples static pull yet halves early advance. With gravity, $\tau(u) = -u - \ln(1 - u)$ (inverted via $z = -\ln(1 - u)$ so $\tau = z + \mathrm{expm1}(-z)$ with zero underflow); unit vs. quarter-radius tubes cross at bracketed transcendental root $\tilde{t}^* \approx 2.188620$, $h^*/h_0 \approx 0.95696$.
3. **Gate 3 — Kelvin Condensation & Cohan Hysteresis:** Smooth open-ended cylinder ($\theta = 0$, $t = 0$) condenses via a cylindrical sleeve ($\kappa_{\mathrm{sum}} = 1/r$) and empties via a hemispherical meniscus ($\kappa_{\mathrm{sum}} = 2/r$), giving $\mathrm{RH}_{\mathrm{evap}} = \mathrm{RH}_{\mathrm{cond}}^2$ and geometric maximum gap $\Delta\mathrm{RH}_{\max} = 1/4$ at $\mathrm{RH}_{\mathrm{cond}} = 1/2$. Water continuum $r_K = 2\gamma V_m / (R T) \approx 1.0782\text{ nm}$ at $293.15\text{ K}$.

## Run Offline Verification

```bash
python skills/essays/capillary-wicking-kelvin-hysteresis-sieve/verify_essay_capillary_kelvin.py --require-lean
python -O skills/essays/capillary-wicking-kelvin-hysteresis-sieve/verify_essay_capillary_kelvin.py --planted-defect --defect-gate gate1
python -O skills/essays/capillary-wicking-kelvin-hysteresis-sieve/verify_essay_capillary_kelvin.py --planted-defect --defect-gate gate2
python -O skills/essays/capillary-wicking-kelvin-hysteresis-sieve/verify_essay_capillary_kelvin.py --planted-defect --defect-gate gate3
```
