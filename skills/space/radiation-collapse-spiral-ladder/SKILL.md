---
name: radiation-collapse-spiral-ladder
description: Check the analytic and numerical foundations of the Space & Cosmos monograph on the radiation collapse threshold and the sqrt(47) spiral ladder — static 2Gm/r = 3/7 compactness, (-3 +/- i sqrt(47))/4 eigenvalues, exp(4*pi/sqrt(47)) and exp(8*pi/sqrt(47)) multipliers, the k = 7/11 minimum zoom, and the N = 3 sonic-horizon tangent via Pfaff hypergeometric series and RK4.
license: MIT
compatibility: Plain Markdown and Python 3 standard library; no network or model dependency.
---

# Radiation Collapse Threshold & the √47 Spiral Ladder (`S.01`)

> **Epistemic Boundary (`EN`):** Classical self-similar radiation collapse results (Misner & Zapolsky 1964; Ori & Piran 1990 `10.1103/PhysRevD.42.1068`; Evans & Coleman 1994 `10.1103/PhysRevLett.72.1782`; Koike, Hara & Adachi 1995 `10.1103/PhysRevLett.74.5170`; Goliath, Nilsson & Uggla 1998 `10.1088/0264-9381/15/9/028`; Gundlach 2002 `10.1103/PhysRevD.65.084021`; Clark & Pimentel Dec 2026 preprint `arXiv:2612.11898`, *"A Guide to the Critical Collapse of a Perfect Fluid"*) are established literature or cited preprints. Extended-digit Rung 1 shooting values and higher-rung values (`Q_2`–`Q_4` and mode enclosures) listed in the companion table are **UNVERIFIED** machine calculations awaiting independent human specialist review — **NOT A PROOF**.
>
> **Frontera Epistémica (`ES-MX`):** Los resultados clásicos del colapso autosimilar de radiación son literatura establecida o preprints citados. Los valores de disparo de dígitos extendidos del Peldaño 1 y los cálculos asistidos por computadora para los peldaños superiores (`Q_2`–`Q_4` y modos) están **sin verificar** por un especialista humano y **no son una demostración publicada**.

## 1. What This Verifier Checks (and Does Not Check)

Script: `skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py` (Python 3 stdlib only, zero network calls).

- **Static radiation core (`k = p/ρ = 1/3`):** compactness `2Gm/r = 4k/(1 + 6k + k²) = 3/7`; linearized Tolman–Oppenheimer–Volkoff matrix `[[-1, 1], [-3, -1/2]]` eigenvalues `(-3 ± i√47)/4`, matching the `y → ∞` limit matrix `[[1/2, 4], [-9/8, -2]]` of the outer perturbation ODE.
- **Decimal spiral multipliers (70-digit `Decimal`):** `exp(4π/√47) ≈ 6.2525760249` (half-turn scale factor) and `exp(8π/√47) ≈ 39.0947069477` (square of the half-turn factor; central-density factor for `ρ_c ∝ r⁻²`).
- **Equation-of-state stiffness `p = kρ`:** `s(k) = √(7 + 42k - k²)`, zoom step `exp(4π(1+k)/s(k))`, density factor `exp(8π(1-k)/s(k))`, exact minimum zoom `35.2417421009` at `k = 7/11`, equal to `39.0947069477` at `k = 1/3`.
- **Two-method sonic-horizon tangent at `N = 3` (`y = 9`, `z = -2`):** Pfaff-transformed Gauss hypergeometric series `₂F₁((5+i√47)/4, (5-i√47)/4; 2; z)` agrees with direct 4th-order RK4 integration of the coupled `(U, q)` ODE in `s = ln(y - 3)` from `y = 3.001` (`7`-term regular Frobenius series `H_reg(z₀)`) to `y = 9` on `V/(w - 3/8) = -0.1149813875`.
- **What is NOT checked by this script:** this stdlib script does not integrate the full nonlinear Einstein shooting boundary-value problem for `Q_1`–`Q_4` or compute interval-arithmetic Krawczyk/Rouché enclosures of the growing eigenmodes. Those table entries remain unreviewed numerical estimates.

## 2. Run & Planted-Defect Check

```powershell
python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py
python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py --planted-defect
```

The clean run exits `0` with one JSON line containing `"status": "PASS"`. Passing `--planted-defect` shifts the tested `k_min` from `7/11` to `0.60` and mixes `δ = 0.05` of the second Frobenius logarithmic shock mode (`z H_irr(z) = 1 + 3 z ln|z| H_reg(z)`, `lim_{y→3+} U/q = -4` instead of `-2`) into the `s = ln(y - 3)` RK4 solver, flipping `V/(w - 3/8)` at `N = 3` from `-0.1149813875` to `+0.674358` and forcing a real residual failure (non-zero exit).
