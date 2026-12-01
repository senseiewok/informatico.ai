---
name: radiative-sky-cooling-stefan-pcm
description: Explanatory companion for daytime radiative sky cooling across the 8-13 um atmospheric window and illustrative Stefan phase-change storage; explanation only, not a roof or cooling design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# AI-Designed Daytime Radiative Sky-Cooling Photonic Roofs (8–13 μm Window) & Stefan Phase-Change Envelopes (Folio A.08)

A plain-text companion to the essay at https://informatico.ai/architecture/a08/ (`A.08 · Photonic Sky-Cooling & Stefan PCM · Teaching Model`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`P_net = P_rad(T) − P_atm(T_a) − (1 − R_sol)I_sol − h_c(T_a − T) · s(t) = 2λ_s√(α t) · CSI 07 54 00`

## Rules the essay derives
1. This folio is an explanation, not a roof, envelope, or cooling design method; none of its assumed model numbers (R_solar = 0.97, epsilon_LWIR = 0.95, +86.4 W/m^2, about -6.2 C, 420 Wh/m^2) may be used on a real building or structure.
2. Under stated assumptions (I_solar = 1,000 W/m^2, P_sky_0 = 116.4 W/m^2 at epsilon_LWIR = 0.95, h_comb = 13.9 W/(m^2*K)), estimate P_sun = (1 - R_solar) * 1,000, P_sky = 116.4 * (epsilon_LWIR / 0.95), P_net = P_sky - P_sun, and Delta_T_sub = -P_net / 13.9, flagging net heating when P_net <= 0; untested, not verified.
3. Keep the untested Stefan PCM estimate separate from roof sliders: Ste = 0.085 could give root lambda_s ≈ 0.203 in lambda_s * exp(lambda_s^2) * erf(lambda_s) = Ste / sqrt(pi) and about 7.2 kg/m^2 * 210 kJ/kg = 1,512 kJ/m^2 (420 Wh/m^2), with indoor coupling not simulated.

## How it works, in four stages
- Stage 1 (Solar Reflection, 0.3–2.5 μm): Assuming I_solar = 1,000 W/m², P_sun = (1 − R_solar) · 1,000 estimates 30.0 W/m² at R_solar = 0.97 (150.0 W/m² at 0.85; Raman et al. 2014, DOI 10.1038/nature13883, about 97%).
- Stage 2 (8–13 μm Sky Window): Across 8–13 μm (Catalanotti et al. 1975, DOI 10.1016/0038-092X(75)90062-6; Granqvist & Hjortsberg 1981, DOI 10.1063/1.329270), this untested model scales P_sky = 116.4 · (ε_LWIR / 0.95) W/m².
- Stage 3 (Linearized Noon Balance): P_net = P_sky − P_sun estimates +86.4 W/m² at 0.97, 0.95 (−3.6 W/m² at 0.88), and ΔT_sub = −P_net / 13.9 estimates about −6.2 °C (Raman et al. 2014 measured 4.9 °C below ambient, 40.1 W/m²).
- Stage 4 (Separate Stefan PCM Sketch): Separate from sliders, an untested 21 °C PCM sketch uses s(t) = 2λ_s√(α_th t) (Carslaw & Jaeger 1959; Kuznik et al. 2011, DOI 10.1016/j.rser.2010.08.019) at Ste = 0.085 (λ_s ≈ 0.203, 420 Wh/m²; not simulated).

## Reference values stated in the essay
- **Absorbed Solar Flux (P_sun)**: `30.0 W/m² (R_sol = 97.0%)`
- **Net Sky Cooling Power (P_net, Model)**: `+86.4 W/m² (Noon Sun, Model)`
- **Sub-Ambient Temp Drop (ΔT_sub, Model)**: `−6.2 °C Below Ambient (Model)`
- **Model Check**: `NET COOLING IN MODEL (P_net > 0)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1038/nature13883 (Scite report: https://scite.ai/reports/10.1038/nature13883)
- What the essay compares against: Model estimate: R_solar = 97.0% · ε_LWIR = 95.0% ⇒ +86.4 W/m² (about −6.2 °C; assumed I_sol = 1,000 W/m², h_comb = 13.9 W/(m²·K))

## Recent research context
- **Daytime Radiative Sky Cooling Across the 8–13 μm Window in an Explanatory Envelope Model**: Raman et al. (2014, DOI 10.1038/nature13883) measured about 4.9 °C below ambient air under direct sunlight, and Mandal et al. (2018, DOI 10.1126/science.aat9513) reported porous polymer coatings. Under the stated assumptions (about I_solar = 1,000 W/m², P_sky = 116.4 · (ε_LWIR / 0.95), and h_comb = 13.9 W/(m²·K)), this untested balance estimates +86.4 W/m² (about −6.2 °C) at about R_solar = 0.97, ε_LWIR = 0.95; model estimates only, not verified for real buildings.
