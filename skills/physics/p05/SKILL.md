---
name: wkb-quantum-tunneling-catalysis
description: AI-agnostic physics skill for 1D parabolic WKB penetration, Bell parabolic tunneling factors, and H/D isotope ratio decomposition.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Quantum WKB Barrier Penetration, Bell Parabolic Tunneling Corrections, and Hydrogen Isotope Effects (Folio P.05)

A plain-text companion to the essay at https://informatico.ai/physics/p05/ (`P.05 · Quantum & Chemical Physics`, `REV 1.1`, redated `2026-11-02`).

## The governing relation
`T_WKB ~ exp(−2/ℏ ∫√(2m(V−E))dx) · κ_tun = (u_b/2)/sin(u_b/2)`

## Rules the essay derives
1. For 1D parabola V(x)-E = Delta V*(1-(2x/Delta x)^2), compute 2*S_E/hbar = pi*Delta x*sqrt(2*m*Delta V)/(2*hbar) and T_WKB = exp(-2*S_E/hbar) in CODATA-2022 SI units.
2. Evaluate Bell (1959) kappa_tun = (u_b/2)/sin(u_b/2) with u_b = hbar*omega_b/(k_B*T) and omega_b = 2*sqrt(2*Delta V/m)/Delta x for 0 <= u_b < 2*pi, rejecting u_b >= 2*pi.
3. Separate T_WKB(H)/T_WKB(D), Bell kappa_H/kappa_D, and full H/D ratios, as C-H zero-point energy loss by itself gives roughly 6.5-7 at 300-310 K.

## How it works, in four stages
- Stage 1 (Marcus λ): Solvent fluctuations align donor and acceptor levels (DOI 10.1063/1.1742723).
- Stage 2 (Width Δx): Narrowing Δx from 1.10 to 0.95 Å at 8.0 kcal/mol raises T_WKB(H) 21.1× to 4.15 × 10⁻⁹.
- Stage 3 (Bell κ_tun): At ν̃_b = 910.9 cm⁻¹ and 310 K, u_b(H) = 4.23 gives κ_tun(H) = 2.47 (DOI 10.1039/TF9595500001).
- Stage 4 (Isotope Mass): Deuterium gives u_b(D) = 2.99 and κ_tun(D) = 1.50, so κ_H / κ_D = 1.65.

## Reference values stated in the essay
- **WKB Parabolic Transmission T_WKB(H)**: `4.15 × 10⁻⁹ (Δx = 0.95 Å, model)`
- **Bell Tunneling Factor κ_tun(H)**: `2.47 (u_b = 4.23 at 310 K, model)`
- **Bell H/D Tunneling Ratio κ_H / κ_D**: `1.65 (κ_D = 1.50; ZPE excluded, model)`
- **Bell Parabolic Regime**: `MODERATE TUNNELING CORRECTION (u_b ≥ 4.0 MODEL)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p05/verify_p05_wkb_bell_tunneling.py
python skills/physics/p05/verify_p05_wkb_bell_tunneling.py --planted-defect
```

## Primary source
- https://doi.org/10.1103/RevModPhys.35.724 (Scite report: https://scite.ai/reports/10.1103/RevModPhys.35.724)
- What the essay compares against: Gamow 1928 · Bell 1959 · DOI 10.1103/RevModPhys.35.724

## Recent research context
- **Semiclassical Parabolic Barrier Penetration and Bell Isotope Multipliers**: Pairing Gamow's WKB integral (DOI 10.1007/BF01343196) with Bell's parabolic factor (DOI 10.1039/TF9595500001) and Löwdin's hydrogen-bond paper (DOI 10.1103/RevModPhys.35.724), this folio computes 1D parabolic transmission while keeping gene editing (Bulcaen et al. 2024, DOI 10.1016/j.xcrm.2024.101544) separate as unmodeled context.
