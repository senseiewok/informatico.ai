#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.05: 1D parabolic WKB transmission and Bell (1959) factor."""
from __future__ import annotations
import argparse, json, math
from typing import Any

HBAR_J_S = 1.054571817e-34
KB_J_K = 1.380649e-23
KCAL_PER_MOL_TO_J = 4184.0 / 6.02214076e23
AMU_TO_KG = 1.66053906892e-27
ANGSTROM_TO_M = 1.0e-10
C_CM_S = 2.99792458e10
M_H_U, M_D_U = 1.007825032, 2.014101778
M_H_KG, M_D_KG = M_H_U * AMU_TO_KG, M_D_U * AMU_TO_KG
DEFAULT_DX_ANG, DEFAULT_DV_KCAL_MOL, DEFAULT_TEMP_K = 0.95, 8.0, 310.0
_SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def format_sci_unicode(val: float) -> str:
    if not (math.isfinite(val) and val > 0.0):
        raise ValueError(f"val must be positive: {val!r}")
    m_s, e_s = f"{val:.2e}".split("e")
    return f"{m_s} × 10{str(int(e_s)).translate(_SUP)}"


def parabolic_wkb_exponent(dx_ang: float, dv_kcal_mol: float, mass_kg: float, *, planted_defect: bool = bool(0)) -> float:
    if not (math.isfinite(dx_ang) and dx_ang > 0.0):
        raise ValueError("dx_ang must be positive")
    if not (math.isfinite(dv_kcal_mol) and dv_kcal_mol > 0.0):
        raise ValueError("dv_kcal_mol must be positive")
    if not (math.isfinite(mass_kg) and mass_kg > 0.0):
        raise ValueError("mass_kg must be positive")
    shape = 1.0 if planted_defect else (math.pi / 4.0)
    return (2.0 * shape * dx_ang * ANGSTROM_TO_M * math.sqrt(2.0 * mass_kg * dv_kcal_mol * KCAL_PER_MOL_TO_J)) / HBAR_J_S


def parabolic_wkb_quadrature(dx_ang: float, dv_kcal_mol: float, mass_kg: float, panels: int = 800) -> float:
    dx_m, dv_j = dx_ang * ANGSTROM_TO_M, dv_kcal_mol * KCAL_PER_MOL_TO_J
    hw, h = 0.5 * dx_m, dx_m / panels
    acc = sum(math.sqrt(2.0 * mass_kg * dv_j * max(0.0, 1.0 - ((-hw + (i + 0.5) * h) / hw) ** 2)) * h for i in range(panels))
    return (2.0 / HBAR_J_S) * acc


def bell_tunneling_factor(u_b: float, *, planted_defect: bool = bool(0)) -> float:
    if not math.isfinite(u_b) or u_b < 0.0:
        raise ValueError("u_b must be >= 0")
    if u_b >= 2.0 * math.pi:
        raise ValueError(f"Bell parabola diverges for u_b >= 2*pi ({u_b:.4f})")
    if u_b < 1.0e-12:
        return 1.0
    hu = 0.5 * u_b
    return hu / (hu if planted_defect else math.sin(hu))


def evaluate_wkb_bell(dx_ang: float = DEFAULT_DX_ANG, dv_kcal_mol: float = DEFAULT_DV_KCAL_MOL, temp_k: float = DEFAULT_TEMP_K, *, planted_defect: bool = bool(0)) -> dict[str, Any]:
    if not (math.isfinite(temp_k) and temp_k > 0.0):
        raise ValueError("temp_k must be positive")
    ah = parabolic_wkb_exponent(dx_ang, dv_kcal_mol, M_H_KG, planted_defect=planted_defect)
    ad = parabolic_wkb_exponent(dx_ang, dv_kcal_mol, M_D_KG, planted_defect=planted_defect)
    th, td = math.exp(-ah), math.exp(-ad)
    dx_m, dv_j = dx_ang * ANGSTROM_TO_M, dv_kcal_mol * KCAL_PER_MOL_TO_J
    wh, wd = 2.0 * math.sqrt(2.0 * dv_j / M_H_KG) / dx_m, 2.0 * math.sqrt(2.0 * dv_j / M_D_KG) / dx_m
    uh, ud = HBAR_J_S * wh / (KB_J_K * temp_k), HBAR_J_S * wd / (KB_J_K * temp_k)
    kh = bell_tunneling_factor(uh, planted_defect=planted_defect)
    kd = bell_tunneling_factor(ud, planted_defect=planted_defect)
    rat = kh / kd
    reg = "MODERATE TUNNELING CORRECTION (u_b ≥ 4.0 MODEL)" if uh >= 4.0 else "WEAK TUNNELING CORRECTION (u_b < 4.0 MODEL)"
    ro = (
        f"{format_sci_unicode(th)} (Δx = {dx_ang:.2f} Å, model)",
        f"{kh:.2f} (u_b = {uh:.2f} at {temp_k:.0f} K, model)",
        f"{rat:.2f} (κ_D = {kd:.2f}; ZPE excluded, model)",
        reg,
    )
    return {
        "action_2s_over_hbar_h": ah, "action_2s_over_hbar_d": ad,
        "t_wkb_h": th, "t_wkb_d": td, "nu_bar_h_cm1": wh / (2.0 * math.pi * C_CM_S),
        "u_b_h": uh, "u_b_d": ud, "kappa_tun_h": kh, "kappa_tun_d": kd,
        "bell_ratio_h_over_d": rat, "regime": reg, "readouts": ro,
    }


def run_verification(*, planted_defect: bool = bool(0)) -> dict[str, Any]:
    errs: list[str] = []
    d0 = evaluate_wkb_bell(0.95, 8.0, 310.0, planted_defect=planted_defect)
    dw = evaluate_wkb_bell(1.10, 8.0, 310.0, planted_defect=planted_defect)
    ds = evaluate_wkb_bell(0.85, 10.0, 310.0, planted_defect=planted_defect)
    df = evaluate_wkb_bell(1.40, 4.0, 310.0, planted_defect=planted_defect)
    qh = parabolic_wkb_quadrature(0.95, 8.0, M_H_KG, panels=1200)
    if abs(d0["action_2s_over_hbar_h"] - qh) / qh > 1e-4:
        errs.append("quadrature mismatch")
    if abs(d0["action_2s_over_hbar_d"] / d0["action_2s_over_hbar_h"] - math.sqrt(M_D_U / M_H_U)) > 1e-9:
        errs.append("mass ratio mismatch")
    if abs(d0["t_wkb_h"] - 4.1492686e-9) > 2e-11 or abs(d0["kappa_tun_h"] - 2.469019) > 5e-4 or abs(d0["bell_ratio_h_over_d"] - 1.646502) > 5e-4:
        errs.append("default readout mismatch")
    if abs(d0["t_wkb_h"] / dw["t_wkb_h"] - 21.06096) > 0.05:
        errs.append("compression ratio mismatch")
    for pt in (d0, dw, ds, df):
        if not (0.0 < pt["u_b_h"] < 2.0 * math.pi and pt["kappa_tun_h"] > pt["kappa_tun_d"] > 1.0):
            errs.append("corner bound failed")
    ok_err = 0
    try:
        evaluate_wkb_bell(0.45, 18.0, 310.0, planted_defect=planted_defect)
    except ValueError as exc:
        ok_err = int("2*pi" in str(exc))
    if not ok_err:
        errs.append("singularity check missed")
    return {"status": "PASS" if not errs else "FAIL", "folio_id": "P.05", "failures": errs,
            "default_h_310k": {k: d0[k] for k in ("t_wkb_h", "u_b_h", "kappa_tun_h", "kappa_tun_d", "bell_ratio_h_over_d")}}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--planted-defect", action="count", default=0)
    rep = run_verification(planted_defect=bool(ap.parse_args(argv).planted_defect))
    print(json.dumps(rep, ensure_ascii=bool(0)))
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
