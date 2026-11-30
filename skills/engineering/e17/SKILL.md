---
name: marine-concrete-chloride-diffusion
description: AI-agnostic civil engineering skill for time-transformed Fickian chloride diffusion in marine concrete, comparing integrated power-law diffusivity decay against instantaneous plug-in shortcuts and an independent Rannacher Crank-Nicolson finite-difference solver. An explanation of a simplified model, not a design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Chloride Diffusion in Marine Concrete: Time-Transformed Fickian Ingress, the Aging-Exponent Trap & Open Threshold Dispersion (Folio E.17)

A plain-text companion to the essay at https://informatico.ai/engineering/e17/ (`E.17 · Marine Concrete Chloride Diffusion & Aging Integral · REV 1.0`, `REV 1.0`, redated `2026-11-30`).

## The governing relation
`∂C/∂t = D(t) ∂²C/∂x² · D(s) = D_0 (t_0 / s)^m · τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)) · C(x, Δt) = C_0 + (C_s − C_0) erfc(x / [2 √τ_int(t)])`

## Rules the essay derives
1. This is an explanation of a simplified 1D mathematical diffusion model, not a structural or durability design method; none of its numbers may be used on a real structure.
2. Distinguish concrete age t = t_0 + Δt from exposure duration Δt, enforce 0 <= m < 1 and positive t_0, D_0, x_c, and Δt, and convert D_0 from m^2/s to mm^2/yr explicitly using 31,557,600 s per 365.25-day Julian year.
3. Integrate time-dependent diffusivity D(s) = D_0 (t_0 / s)^m across [t_0, t_0 + Δt] as τ_int(t) = [D_0 t_0^m / (1 - m)] (t^(1-m) - t_0^(1-m)) for m > 0 rather than substituting instantaneous D(t) * Δt, and integrate any hydration-arrest plateau t_plat piecewise.
4. Check closed-form erfc evaluations against an independent finite-difference PDE solver with Rannacher backward-Euler startup steps and far-field domain length L_max >= 10 sqrt(D_0 Δt).
5. Treat any comparison concentration C_ref as an illustrative curve marker rather than a fixed depassivation threshold, noting test-method dispersion (Szweda et al. 2023), cracking and dry-wet cycles (Xu et al. 2024), and threshold variability (Angst et al. 2009).

## How it works, in four stages
- Stage 1 (Semi-Infinite Fickian Diffusion & Time-Scale Reduction): Collepardi, Marcialis, and Turriziani (1972, DOI 10.1111/j.1151-2916.1972.tb13424.x) framed chloride penetration into cement pastes and concretes, followed by long-term concentration modeling in Mangat and Molloy (1994, DOI 10.1007/BF02473426) and fly-ash and slag diffusion modeling in Thomas and Bamforth (1999, DOI 10.1016/S0008-8846(98)00192-6). In our folio's 1D semi-infinite formulation ∂C/∂t = D(t) ∂²C/∂x² on x ≥ 0 for concrete exposed at age t_0 = 28.0 d (0.07666 yr, 1 yr = 365.25 d) with assumed D_0 = 10.0 × 10⁻¹² m²/s = 315.576 mm²/yr, defining cumulative diffusion age τ_int(t) = ∫_{t_0}^t D(s) ds reduces the equation to ∂C/∂τ = ∂²C/∂x² with closed-form profile C_int(x, Δt) = C_0 + (C_s − C_0) erfc(x / [2 √τ_int(t)]).
- Stage 2 (Integrated Aging Law vs. the Instantaneous Plug-In Shortcut): Tang Luping and Gulikers (2007, DOI 10.1016/j.cemconres.2007.01.006) examined the mathematics of time-dependent apparent chloride diffusion coefficients in concrete. Integrating D(s) = D_0 (t_0 / s)^m from t_0 to t = t_0 + Δt gives τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)) for 0 < m < 1, whereas substituting instantaneous D(t) into D(t) Δt gives τ_plug(t) = D_0 (t_0 / t)^m Δt, omitting 1 / (1 − m) so τ_plug / τ_int approaches 1 − m at large t / t_0. At assumed cover x_c = 50.0 mm, C_0 = 0.05%, C_s = 0.80%, m = 0.30, and Δt = 50.0 yr (t = 50.0767 yr), τ_int = 3,194.83 mm² yields C_int = 0.4487% (crossing assumed comparison marker C_ref = 0.40% at Δt_int* = 32.57 yr), while τ_plug = 2,257.12 mm² yields C_plug = 0.3926% (delaying the modeled 0.40% crossing to Δt_plug* = 53.26 yr, 1.635× longer).
- Stage 3 (Independent Rannacher–Crank–Nicolson PDE Verification & Hydration Plateau): Without calling erfc or τ_int, skills/engineering/e17/verify_e17_chloride_diffusion.py integrates ∂C/∂t = D(t) ∂²C/∂x² directly on a 1.0 mm spatial grid out to L_max ≥ 11 √(D_0 Δt) using four backward-Euler Rannacher startup steps and 500 log-spaced Crank–Nicolson tridiagonal solves, matching C_int(50.0 mm, 50.0 yr) to 0.44873% vs. 0.44873% (and 0.63377% at m = 0.00, 0.27879% at m = 0.50). Arresting hydration decay at concrete age t_plat = 25.0 yr via piecewise τ_plat(t) = τ_int(t_plat) + D(t_plat)(t − t_plat) raises modeled 50-year cover chloride to 0.4558% (FD 0.45577%) and 100-year chloride from 0.5182% to 0.5386%.
- Stage 4 (Open Durability Questions, Tier T1–T2 Hypothesis, and Falsification Conditions): Hypothesis (Tier T1–T2): in uncracked, isothermal, permanently saturated concrete governed by power-law diffusivity decay D(s) = D_0 (t_0 / s)^m, cumulative diffusive transport follows τ_int(t) rather than D(t) Δt, and omitting the 1 / (1 − m) integral factor overpredicts time to reach any fixed concentration marker by a factor exceeding (1 / (1 − m))^(1/(1−m)) − ε at long exposures. Three documented physical realities falsify using this 1D curve as a service-life predictor: (1) Szweda et al. (2023, DOI 10.3390/ma16020637, open-access abstract) report 2.8-fold (ASTM C1202-97), 3.8-fold (NT BUILD 492), and 3.5-fold (NT BUILD 443) test dispersion across twenty concrete mixes relative to a thermodynamic migration model; (2) Xu et al. (2024, DOI 10.3390/ma17133296, open-access abstract) summarize how crack width, dry-wet cycles, temperature, humidity, water-binder ratio, and additives alter chloride diffusion; and (3) critical chloride content in reinforced concrete (reviewed by Angst et al. 2009, DOI 10.1016/j.cemconres.2009.08.006) resists any single fixed threshold.

## Reference values stated in the essay
- **Cover Chloride at x_c = 50 mm**: `C_int = 0.449% · Plug-In 0.393% (Plat. 0.456%, model)`
- **Time to Assumed 0.40% Marker**: `Δt_int* = 32.6 yr vs. Plug-In 53.3 yr (1.64×, model)`
- **Cumulative Diffusion τ Ratio**: `τ_int = 3,195 mm² · τ_plug / τ_int = 0.706 (model)`
- **Assumed 0.40% Marker Status**: `INTEGRATED ABOVE 0.40% · PLUG-IN BELOW (model)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/engineering/e17/verify_e17_chloride_diffusion.py
python skills/engineering/e17/verify_e17_chloride_diffusion.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/j.cemconres.2007.01.006 (Scite report: https://scite.ai/reports/10.1016/j.cemconres.2007.01.006)
- What the essay compares against: Model values (assumed x_c = 50.0 mm, t_0 = 28.0 d, D_0 = 10.0 × 10⁻¹² m²/s = 315.576 mm²/yr, C_0 = 0.05%, C_s = 0.80%, assumed marker C_ref = 0.40%, m = 0.30, Δt = 50.0 yr): C_int = 0.4487% (FD 0.4487%) vs. plug-in C_plug = 0.3926% · Δt_int* = 32.57 yr vs. plug-in 53.26 yr (1.635×) · 25-yr plateau C_plat = 0.4558%

## Recent research context
- **Integrating Decaying Diffusivity Restores Early Chloride Ingress Missed by Instantaneous Shortcuts**: At assumed 50 mm cover, m = 0.30, and Δt = 50 yr, integrating D(s) gives C_int = 0.4487% (matching a Rannacher–Crank–Nicolson PDE solve of 0.44873% and crossing an assumed 0.40% marker at 32.57 yr), whereas plug-in D(t) Δt gives 0.3926% and 53.26 yr. An explanation of a simplified model, not a design method.
