---
name: periciliary-osmotic
description: AI-agnostic skill for ideal 1:1 Donnan equilibrium and 9/4 semi-dilute brush compression.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Electrokinetics, Donnan Equilibrium, and Osmotic Compression of the Periciliary Brush (Folio P.04)

A plain-text companion to the essay at https://informatico.ai/physics/p04/ (`P.04 · Electrokinetics & Donnan Brush Osmosis`, `REV 1.2`, redated `2026-11-02`).

## The governing relation
`Π_Donnan(h) = R T (√(4 c_s² + c_f(h)²) − 2 c_s) · Π_muc(w) = Π_0 (w / w_0)^(9/4) · c_f(h) = c_f0 (h_0 / h)`

## Rules the essay derives
1. State plainly that this is a physics teaching model, not medical advice or a clinical predictor or assessment method; never apply its numbers to a person.
2. Compute ideal 1:1 Donnan pressure at T = 310 K, c_s = 150 mol/m^3, c_f0 = 8.40 mol/m^3, h_0 = 7.00 um (Pi_brush,0 = 303.1 Pa); disclose omitted elasticity.
3. Verify h_PCL against skills/physics/p04/verify_p04_donnan_brush.py (7.00 um at (1.0,1.0); 6.15 um at (0.5,1.0); 2.05 um at (0.0,2.5)).

## How it works, in four stages
- Stage 1 (Flux Balance): J_net = 2.00 g_Cl − 1.50 g_Na μEq/(cm²·h) (+0.50 at defaults; −3.75 at (0.0, 2.5)).
- Stage 2 (Mucus Scaling): w = 2.0 exp(0.30 (0.50 − J_net)) % drives Π_muc = 200.0 (w / 2.0)^(9/4) Pa (200.0 Pa default; 3,523.0 Pa at (0.0, 2.5)).
- Stage 3 (Ideal Donnan Pressure): At T = 310 K, c_s = 150 mol/m³, c_f0 = 8.40 mol/m³, Π_Donnan(7.00 μm) = 303.1 Pa.
- Stage 4 (Equilibrium Height): h_PCL stays at 7.00 μm for Π_muc ≤ 303.1 Pa, then compresses to 6.15 μm at (0.5, 1.0) and 2.05 μm at (0.0, 2.5).

## Reference values stated in the essay
- **PCL Brush Height (Model)**: `7.00 μm (Π_brush,0 = 303.1 Pa, model)`
- **Mucus Osmotic Pressure (Model)**: `200.0 Pa (w = 2.00%, model)`
- **Net Solute Flux (Model)**: `+0.50 μEq/(cm²·h) (model)`
- **Hydration Regime (Model)**: `HYDRATED BRUSH (h_PCL ≥ 6.5 μm, MODEL)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p04/verify_p04_donnan_brush.py
python skills/physics/p04/verify_p04_donnan_brush.py --planted-defect
```

## Primary source
- https://doi.org/10.1126/science.1223012 (Scite report: https://scite.ai/reports/10.1126/science.1223012)
- What the essay compares against: Defaults (1.0, 1.0): h_PCL = 7.00 μm · Π_muc = 200.0 Pa · Π_brush,0 = 303.1 Pa · J_net = +0.50 μEq/(cm²·h)

## Recent research context
- **From the Gel-on-Brush Hypothesis to Investigational Inhaled ENaC Blockers**: Button et al. (2012, Science, DOI 10.1126/science.1223012) proposed a gel-on-brush model in which relative osmotic moduli of mucus and a tethered periciliary brush govern clearance stability versus failure. Danahay et al. (2025, Journal of Cystic Fibrosis, DOI 10.1016/j.jcf.2024.06.002) note in their abstract that earlier inhaled ENaC blockers failed to show clinical benefit in people with cystic fibrosis, while investigational ETD001 showed a duration of action of at least 16 hours in a sheep mucociliary clearance model at a dose reported as well tolerated in Phase 1 studies. Phase 2 study NCT06478706 (57 participants, completed 2025-11-14) has no results posted on ClinicalTrials.gov as of 2026-12-26; ClinicalTrials.gov does not evaluate safety or efficacy; listing on the registry does not denote government endorsement.
