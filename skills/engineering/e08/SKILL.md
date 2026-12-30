---
name: epb-tbm-peck-settlement
description: Explanatory geotechnical reference (not a tunneling or structural design method) for Peck-Mair Gaussian surface settlement troughs, assumed EPB face support, and an untested GNN proposal; no number here may be used on a real tunnel or structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Earth-Pressure-Balance Tunnel Boring Machines (EPB-TBM), Peck–Mair Gaussian Settlement Troughs & GNN Subsurface Digital Twins (Folio E.08)

A plain-text companion to the essay at https://informatico.ai/engineering/e08/ (`E.08 · EPB-TBM & Peck–Mair Settlement · Teaching Model`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`S(y) = S_max exp(−y² / 2i²) · V_s = V_L (π D² / 4) · i = K (z_0 − z) · CSI 31 71 19`

## Rules the essay derives
1. Explanatory teaching model, not a geotechnical, tunneling, or structural design method (none of its numbers may be used on a real tunnel or structure): compute surface clay inflection half-width i = K * z_0 (K = 0.50 at z = 0; constant K below the surface is a simplification) and excavated area A_t = pi * D^2 / 4.
2. Evaluate undrained trough volume V_s = (V_L / 100) * A_t, centerline settlement S_max = V_s / (sqrt(2 * pi) * i), and peak inflection slope beta_max = exp(-1/2) * S_max / i ≈ 0.6065 * S_max / i at y = +/- i.
3. Treat P_face = 210.0 kPa as an uncoupled operating label (no soil-profile check is computed here) and beta_max <= 1/500 (V_L < 1.578%, or V_L <= 1.55% on the 0.05% slider grid at D = 9.8 m, i = 12.0 m) as an illustrative teaching threshold, not a code rule.

## How it works, in four stages
- Stage 1 (Assumed Chamber Pressure, Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X): Under stated assumptions at z_0 = 24.0 m, P_face = 210.0 kPa is an uncoupled point, not yet a soil-profile stability check.
- Stage 2 (Soil Conditioning, Merritt & Mair 2006, DOI 10.1680/geot.2006.56.9.605; Budach & Thewes 2015, DOI 10.1016/j.tust.2015.08.006): Foam may condition soil in the screw conveyor; a slump of about 120 to 180 mm is an illustrative caveat.
- Stage 3 (Peck–Mair Trough, DOI 10.1680/geot.1993.43.2.315): Under stated assumptions, V_L = 0.75% across D = 9.8 m estimates V_s = 0.566 m³/m, S_max = 18.8 mm at i = 12.0 m, and β_max = e^(−1/2) S_max / i ≈ 1 / 1,050.
- Stage 4 (Proposed GNN Twin): Torque and grout data might suggest updates under the simulated β_max ≤ 1/500 model limit (cf. Skempton & MacDonald 1956, DOI 10.1680/ipeds.1956.12202); untested proposal, not verified.

## Reference values stated in the essay
- **Surface Inflection Width (i = K z_0)**: `12.0 m (K = 0.50, z_0 = 24.0 m, surface clay)`
- **Centerline Max Settlement (Model, S_max)**: `18.8 mm (at V_L = 0.75%, illustrative)`
- **Peak Inflection Slope (Model, β_max)**: `1 / 1,050 (≤ 1/500 model limit)`
- **Model Slope Window (Not a Design Check)**: `WITHIN MODEL WINDOW (ASSUMED FACE BALANCE)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/engineering/e08/verify_e08_peck_mair_tbm.py
python skills/engineering/e08/verify_e08_peck_mair_tbm.py --planted-defect
```

## Primary source
- https://doi.org/10.1680/geot.1993.43.2.315 (Scite report: https://scite.ai/reports/10.1680/geot.1993.43.2.315)
- What the essay compares against: D = 9.8 m · z_0 = 24.0 m · V_L = 0.75% ⇒ S_max = 18.8 mm (1 / 1,050)

## Recent research context
- **Peck–Mair Surface Settlement Troughs and an Untested Graph-Network Telemetry Proposal**: Building on Peck (1969) and Mair, Taylor & Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315; Mair 2008, DOI 10.1680/geot.2008.58.9.695), this teaching model gives S_max = 18.8 mm and slope 1 / 1,050 at V_L = 0.75% (not a design method; no GNN was trained).
