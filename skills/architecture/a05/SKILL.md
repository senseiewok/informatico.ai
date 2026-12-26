---
name: tectonic-acoustics-sabine-eyring
description: Explanatory architectural-acoustics companion for Sabine and Eyring decay, Schroeder QRD diffusers, and linear clarity surrogates. Explanation only, not a design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Acoustic Sabine–Eyring Reverberation, Diffusive Coffered Vaults, and Speech Intelligibility (STI ≥ 0.68) (Folio A.05)

A plain-text companion to the essay at https://informatico.ai/architecture/a05/ (`A.05 · Architectural Acoustics · Teaching Model`, `REV 1.2`, redated `2026-11-14`).

## The governing relation
`T_60 = 0.161V / [−S ln(1−α)] · STI = 0.74`

## Rules the essay derives
1. Scope caveat (untested, not verified) — explanation only, not an architectural or room-acoustics design method; none of its numbers may be used on a real room or structure.
2. Eyring decay and linear surrogates — under stated assumptions (V = 2,400 m^3, S = 1,075 m^2, alpha_bar = 0.44), Eyring T_60 = 0.161 V / (-S ln(1 - alpha_bar)) (DOI 10.1121/1.1915175) estimates 0.62 s (Sabine 0.82 s); STI (0.67 at 0.32 vs 0.69 at 0.34) and C_50 are linear T_60 caveats, not IEC 60268-16 or ISO 3382-1 values.
3. Schroeder wells and fixed readout — prime-p depths d_n = (n^2 mod p) * c / (2 p f_0) follow DOI 10.1121/1.382601; Slider 2 (odd 5..23, composite 9, 15, 21) updates its p label and schematic 3D wave/lens amplitude without changing T_60, while Readout 4 is fixed text.

## How it works, in four stages
- Stage 1 (Early Window, cf. Bradley 1986, DOI 10.1121/1.393908): Reflections within about 50 ms aid speech; C_50 = +4.8 dB is an illustrative linear T_60 estimate.
- Stage 2 (Schroeder Diffusion, DOI 10.1121/1.382601): For prime p and λ_0 = c/f_0, well depths d_n = (n² mod p)·λ_0/(2p) scatter reflections.
- Stage 3 (Perforated Veneer, cf. Maa 1998, DOI 10.1121/1.423870): Maa models micro-perforated panels; this untested sketch assumes α_bar = 0.44.
- Stage 4 (Eyring Decay, DOI 10.1121/1.1915175): Assuming V = 2,400 m³ and S = 1,075 m², Eyring estimates 0.62 s (Sabine 0.82 s); STI = 0.74 is a linear estimate, not MTF (DOI 10.1121/1.384464).

## Reference values stated in the essay
- **Eyring Reverberation T_60 (Model)**: `0.62 s (vs 1.85 s illustrative untreated)`
- **Speech Transmission Index (Linear Surrogate)**: `0.74 (folio target ≥ 0.68)`
- **Early Clarity Index C_50 (Linear Surrogate)**: `+4.8 dB`
- **Folio Targets Note (Fixed Text)**: `FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1121/1.1915175 (Scite report: https://scite.ai/reports/10.1121/1.1915175)
- What the essay compares against: Assumed V = 2,400 m³, S = 1,075 m², α_bar = 0.44 → Eyring 0.62 s, Sabine 0.82 s

## Recent research context
- **Eyring Decay & Schroeder Diffuser Geometry: An Explanatory Room Model**: Pairing Eyring's formula (DOI 10.1121/1.1915175) with Schroeder diffuser geometry (DOI 10.1121/1.382601), this folio models an assumed 2,400 m³ room (T_60 = 0.62 s, clamped linear STI estimate 0.74) beside metasurface diffusers (Zhu et al. 2017, DOI 10.1103/PhysRevX.7.021034). Explanation only, not a design method; no room was measured.
