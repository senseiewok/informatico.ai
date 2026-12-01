---
name: verified-riscv-cbf-grid-sync
description: Explanatory companion for Virtual Synchronous Machine (VSM) inverters, Control Barrier Function (CBF-QP) filters, and Coq (Rocq) RISC-V precedents; explanation only, not a grid or relay design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Silicon-to-Grid Safety: Control Barrier Functions, Firefly-Synchronized Renewable Grids & the Case for a Verified Relay Processor (Folio E.12)

A plain-text companion to the essay at https://informatico.ai/engineering/e12/ (`E.12 · RISC-V & Grid Control Barrier Functions`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`sup_u [L_f h(x) + L_g h(x) u] ≥ −α(h(x)) · M dΔω/dt + D Δω = P_m − P_e`

## Rules the essay derives
1. This folio is an explanation, not a power-grid, inverter, or protection-relay design method; none of its assumed model numbers may be used on a real power system or structure.
2. Assuming f_0 = 60 Hz, Delta_P = 1.2 GW, S_base = 125/7 ≈ 17.86 GW (K = f_0 * Delta_P / (2 * S_base) = 2.016 Hz, RoCoF_0 = K / H_virt), ramp T_d = 6/7 s, 240 Euler steps, and f_trip = 59.1 Hz, integrate df/dt = max(-RoCoF_0 * (1 - t/T_d), -alpha_CBF * (f - 59.1)); RoCoF_0 < 0.50 Hz/s requires H_virt > 4.032 s (4.2 s step).
3. Treat relay silicon verification as an unbuilt assumption; cite Kami (DOI 10.1145/3110268) and Erbsen et al. 2021 (DOI 10.1145/3453483.3454065) strictly for base-integer RV32I Coq (Rocq) proofs, never as a verified grid relay.

## How it works, in four stages
- Stage 1 (Oscillator Coupling, Continuing P.02): Inverters couple phase angles via M d²θ_i/dt² + D dθ_i/dt = P_i − ∑ K_ij sin(θ_i − θ_j), studied in lossless/overdamped network models by Dörfler et al. (2013, DOI 10.1073/pnas.1212134110); fireflies are an analogy, not the same equation.
- Stage 2 (Synthetic Inertia): With f_0 = 60 Hz and ΔP = 1.2 GW on S_base = 125/7 ≈ 17.86 GW (Zhong & Weiss 2011, DOI 10.1109/TIE.2010.2048839), RoCoF_0 = 2.016 / H_virt is 0.42 Hz/s at 4.8 s and stays below 0.50 Hz/s only for H_virt > 4.032 s (4.2 s step).
- Stage 3 (CBF-QP Filter, Continuing M.07): Enforcing L_f h(x) + L_g h(x) u ≥ −α(h(x)) keeps the modeled state in h(x) ≥ 0 while the QP stays feasible with headroom (Ames et al. 2017, DOI 10.1109/TAC.2016.2638961).
- Stage 4 (Assumed Silicon Layer): Kami (DOI 10.1145/3110268) and Erbsen et al. (DOI 10.1145/3453483.3454065) verify base-integer RV32I systems in Coq (Rocq); a verified protection-relay processor here is assumed, not shown.

## Reference values stated in the essay
- **Grid Frequency Nadir (f_min)**: `59.82 Hz (model value)`
- **Initial RoCoF Before Filter**: `0.42 Hz/s (< 0.50 model limit)`
- **CBF Barrier Margin h(x)**: `+0.72 Hz above 59.1 Hz trip (model)`
- **CBF Filter State**: `IDLE · constraint slack (model)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1109/TAC.2016.2638961 (Scite report: https://scite.ai/reports/10.1109/TAC.2016.2638961)
- What the essay compares against: Model (240 Euler steps): RoCoF 0.42 Hz/s · nadir 59.82 Hz (+0.72 Hz; relay proof assumed)

## Recent research context
- **Control Barrier Functions and Virtual Inertia in a Reduced Grid Model, with RV32I Proof Precedents**: Low-inertia grids face faster frequency swings (Milano et al. 2018, DOI 10.23919/PSCC.2018.8450880). Pairing Control Barrier Function QP filters (Ames et al. 2017, DOI 10.1109/TAC.2016.2638961) with an assumed single-bus virtual-inertia model illustrates safety filtering, while Kami (DOI 10.1145/3110268) and Erbsen et al. (DOI 10.1145/3453483.3454065) verify small base-integer RISC-V designs rather than commercial grid relays.
