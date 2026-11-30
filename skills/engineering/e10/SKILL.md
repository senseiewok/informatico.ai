---
name: 3dcp-roussel-thixotropy-buildability
description: AI-agnostic additive civil engineering skill for 3D Concrete Printing (3DCP) Roussel thixotropic structuration, plastic yield collapse, and Suiker elastic wall buckling. Explanation, not a design method; none of its numbers may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# 3D Concrete Printing (3DCP) Extrusion Rheology & Buildability: Roussel Thixotropic Structuration, Elastic Buckling vs. Plastic Collapse & Robotic Toolpath Control (Folio E.10)

A plain-text companion to the essay at https://informatico.ai/engineering/e10/ (`E.10 · 3D Concrete Printing Rheology & Buildability`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`τ_0(t) = τ_{0,0} + A_thix t · H_plast = √3 τ_0(t)/(ρg) (von Mises)`

## Rules the essay derives
1. Explanation, not a design method: none of this folio's assumed numbers (rho = 2,200 kg/m^3, g = 9.81 m/s^2, tau_00 = 420 Pa, A_thix = 0.85 Pa/s, v_build = 1.6 m/hr, H_plast = 0.04 m, t_open = 18 min, f_t = 1.8 MPa) may be used on a real structure.
2. Evaluate linear static yield stress tau_0(t) = tau_00 + A_thix * t against von Mises base gravity shear rate (rho * g * v) / sqrt(3) with v = v_build / 3600 in m/s; when A_thix < (rho * g * v) / sqrt(3), plastic collapse occurs at H_plast = v * tau_00 / ((rho * g * v) / sqrt(3) - A_thix).
3. Remember that self-weight elastic buckling (Suiker 2018) also limits wall height; this folio does not compute buckling, so its solver reports H_plast only.
4. Treat interlayer cycle time t_cycle = L_perim / v_nozzle < t_open as a qualitative cold-joint check; the page solver does not compute t_cycle.

## How it works, in four stages
- Stage 1 (Nozzle Shear Rejuvenation, Continuing E.02): High shear inside the printhead breaks flocculated particle links; this folio assumes an illustrative initial static yield stress τ_{0,0} = 420 Pa right after deposition.
- Stage 2 (Roussel Linear Thixotropic Structuration): At rest, static yield stress is modeled as τ_0(t) = τ_{0,0} + A_thix t (default A_thix = 0.85 Pa/s), a short-time linear idealization.
- Stage 3 (Plastic Yield vs. Uncomputed Buckling): Combining τ_0(t) with von Mises base shear τ_b = ρ g H / √3 at assumed ρ = 2,200 kg/m³ and g = 9.81 m/s² gives gravity shear rate 5.54 Pa/s (5.5 Pa/s displayed) at v_build = 1.6 m/hr, so the base yields after 89.6 s at H ≈ 0.04 m. Elastic buckling (Suiker 2018) is not computed here.
- Stage 4 (Corrugated Toolpath Concept, Continuing A.01): Curving or corrugating a wall increases its second moment of area against buckling; this folio computes neither buckling height nor material savings.

## Reference values stated in the essay
- **Plastic Collapse Height (model)**: `H ≈ 0.04 m (ρ = 2,200 kg/m³ assumed)`
- **Structuration vs. Gravity Shear Rate**: `A_thix 0.85 < ρgv/√3 ≈ 5.5 Pa/s`
- **Governing Failure Mode (fixed label)**: `PLASTIC YIELD (fixed text; buckling not computed)`
- **Model Buildability Status**: `NOT BUILDABLE AT THESE SETTINGS (model)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1016/j.cemconres.2018.04.005 (Scite report: https://scite.ai/reports/10.1016/j.cemconres.2018.04.005)
- What the essay compares against: Model (ρ = 2,200 kg/m³, g = 9.81 m/s², τ_{0,0} = 420 Pa assumed): A_thix = 0.85 Pa/s < ρ g v_build/√3 = 5.5 Pa/s at v_build = 1.6 m/hr ⇒ base yields at H ≈ 0.04 m

## Recent research context
- **Roussel Thixotropic Structuration vs. Self-Weight: An Explanatory Model of Formwork-Free 3D Concrete Printing**: Picking up from Folio E.02's Herschel–Bulkley slickline pumping and Folio A.01's funicular shells, this folio pairs Nicolas Roussel's linear structuration law (DOI 10.1016/j.cemconres.2018.04.005) with von Mises base shear alongside Suiker's buckling context (DOI 10.1016/j.ijmecsci.2018.01.010). Across its unaccelerated slider range, gravity shear outpaces A_thix and predicts early plastic collapse.
