#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.04: Ideal 1:1 Donnan & two-gel airway brush teaching model.

Checks:
1. Exact ideal 1:1-electrolyte Donnan electroneutrality (c_+ - c_- = c_f), Donnan product
   (c_+ * c_- = c_s^2), and excess van 't Hoff osmotic pressure
   Pi_Donnan(h) = R * T * (sqrt(4 * c_s^2 + c_f(h)^2) - 2 * c_s) in Pa (J/m^3)
   at T = 310 K, c_s = 150 mol/m^3, c_f0 = 8.40 mol/m^3, h_0 = 7.00 um.
2. Independent bisection root check verifying that closed-form equilibrium height h_eq solves
   Pi_Donnan(h_eq) = Pi_muc(w) across all compressed regimes.
3. Strict monotonicity across the full slider domain g_Cl in [0.0, 2.0], g_Na in [0.5, 3.0]
   (including hyper-secretory J_net > 0.50 with zero dead zone).
4. Exact reference readouts, negative-input validation, and --planted-defect failure
   (must fail even under python -O).

Teaching model only, not medical advice or a clinical predictor.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

# CODATA exact molar gas constant and stated illustrative teaching-model constants
R_GAS_J_MOL_K = 8.314462618
TEMP_K = 310.0
RT_J_MOL = R_GAS_J_MOL_K * TEMP_K
SALT_CONC_MM = 150.0          # c_s in mol/m^3 (= mM), 1:1 univalent electrolyte bath
H0_BRUSH_UM = 7.00            # Reference uncollapsed tethered brush height (um)
CF0_BRUSH_MM = 8.40           # Stated illustrative fixed negative brush charge density at h_0 (mol/m^3)

J_CL_REF = 2.00               # Stated illustrative baseline Cl- flux coefficient, uEq/(cm^2*h)
J_NA_REF = 1.50               # Stated illustrative baseline Na+ flux coefficient, uEq/(cm^2*h)
J_NET_REF = J_CL_REF - J_NA_REF  # +0.50 uEq/(cm^2*h) at default (1.0, 1.0)
W0_SOLIDS_PCT = 2.00          # Stated illustrative reference mucus solids (% w/w)
ALPHA_W_PER_FLUX = 0.30       # Exponential dehydration/dilution sensitivity (1 / (uEq/(cm^2*h)))
PI_MUC_REF_PA = 200.0         # Stated illustrative reference mucus osmotic pressure at w_0 (Pa)
DE_GENNES_EXP = 2.25          # 9/4 good-solvent neutral semi-dilute osmotic scaling exponent (nu = 3/5)

HEALTHY_MIN_H_UM = 6.50
COLLAPSE_MAX_H_UM = 3.50

DEFAULT_G_CL = 1.0
DEFAULT_G_NA = 1.0


def donnan_ion_concentrations(c_f_mm: float, c_s_mm: float = SALT_CONC_MM) -> tuple[float, float]:
    """Exact 1:1 electrolyte Donnan mobile ion concentrations (c_+, c_-) in mol/m^3."""
    if not math.isfinite(c_f_mm) or c_f_mm < 0.0:
        raise ValueError(f"c_f_mm must be finite and non-negative: {c_f_mm!r}")
    if not math.isfinite(c_s_mm) or c_s_mm <= 0.0:
        raise ValueError(f"c_s_mm must be finite and positive: {c_s_mm!r}")
    half_cf = 0.5 * c_f_mm
    root = math.hypot(c_s_mm, half_cf)
    return root + half_cf, root - half_cf


def donnan_osmotic_pressure_pa(
    h_um: float,
    *,
    c_f0_mm: float = CF0_BRUSH_MM,
    h0_um: float = H0_BRUSH_UM,
    c_s_mm: float = SALT_CONC_MM,
    planted_defect: bool = False,
) -> float:
    """Exact ideal 1:1 Donnan excess osmotic pressure Pi_Donnan(h) in Pa (J/m^3)."""
    if not math.isfinite(h_um) or h_um <= 0.0:
        raise ValueError(f"h_um must be finite and positive: {h_um!r}")
    c_f = c_f0_mm * (h0_um / h_um)
    if planted_defect:
        # Planted defect: drops the factor of 4 in 4*c_s^2 (incorrectly writes sqrt(c_s^2 + c_f^2) - c_s)
        return RT_J_MOL * (math.hypot(c_s_mm, c_f) - c_s_mm)
    return RT_J_MOL * (math.hypot(2.0 * c_s_mm, c_f) - 2.0 * c_s_mm)


def equilibrium_height_from_pressure_um(
    pi_muc_pa: float,
    *,
    planted_defect: bool = False,
) -> float:
    """Closed-form brush height h_PCL solving Pi_Donnan(h) = Pi_muc, capped at tether limit h_0."""
    if not math.isfinite(pi_muc_pa) or pi_muc_pa <= 0.0:
        raise ValueError(f"pi_muc_pa must be finite and positive: {pi_muc_pa!r}")
    pi_brush0 = donnan_osmotic_pressure_pa(H0_BRUSH_UM, planted_defect=planted_defect)
    if pi_muc_pa <= pi_brush0:
        return H0_BRUSH_UM
    u = pi_muc_pa / RT_J_MOL
    if planted_defect:
        c_f_eq = math.sqrt(u * u + 2.0 * SALT_CONC_MM * u)
    else:
        c_f_eq = math.sqrt(u * u + 4.0 * SALT_CONC_MM * u)
    if c_f_eq <= 0.0:
        return H0_BRUSH_UM
    return min(H0_BRUSH_UM, H0_BRUSH_UM * (CF0_BRUSH_MM / c_f_eq))


def bisect_equilibrium_height_um(pi_muc_pa: float) -> float:
    """Independent bisection solver for Pi_Donnan(h) - Pi_muc = 0 on (0, h_0]."""
    pi_brush0 = donnan_osmotic_pressure_pa(H0_BRUSH_UM)
    if pi_muc_pa <= pi_brush0:
        return H0_BRUSH_UM
    lo = 0.05
    hi = H0_BRUSH_UM
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if donnan_osmotic_pressure_pa(mid) > pi_muc_pa:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _js_fixed(val: float, digits: int) -> str:
    """Half-up fixed-decimal formatting matching JS Number.prototype.toFixed."""
    q = Decimal(10) ** (-digits)
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def _format_signed(val: float, digits: int = 2) -> str:
    sign = "+" if val >= 0.0 else "−"
    return f"{sign}{_js_fixed(abs(val), digits)}"


def map_svg_x(w_val: float) -> float:
    return 70.0 + ((max(0.5, min(9.5, w_val)) - 0.5) / 9.0) * 540.0


def map_svg_y(pi_val: float) -> float:
    lo_log = math.log10(20.0)
    hi_log = math.log10(10000.0)
    lv = math.log10(max(20.0, min(10000.0, pi_val)))
    return 180.0 - ((lv - lo_log) / (hi_log - lo_log)) * 148.0


def build_mucus_curve_path() -> str:
    pts: list[str] = []
    for i in range(37):
        w_val = 0.75 + 0.25 * i
        if w_val > 9.25:
            break
        pi_val = PI_MUC_REF_PA * ((w_val / W0_SOLIDS_PCT) ** DE_GENNES_EXP)
        cmd = "M" if i == 0 else "L"
        pts.append(f"{cmd} {_js_fixed(map_svg_x(w_val), 1)} {_js_fixed(map_svg_y(pi_val), 1)}")
    return " ".join(pts)


def evaluate_donnan_brush(
    g_cl: float = DEFAULT_G_CL,
    g_na: float = DEFAULT_G_NA,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate the stated reduced steady-state Donnan + two-gel teaching model for Folio P.04."""
    if not math.isfinite(g_cl) or g_cl < 0.0 or g_cl > 2.0:
        raise ValueError(f"g_cl must be finite and within [0.0, 2.0]: {g_cl!r}")
    if not math.isfinite(g_na) or g_na < 0.5 or g_na > 3.0:
        raise ValueError(f"g_na must be finite and within [0.5, 3.0]: {g_na!r}")

    j_net = J_CL_REF * g_cl - J_NA_REF * g_na
    w_pct = W0_SOLIDS_PCT * math.exp(ALPHA_W_PER_FLUX * (J_NET_REF - j_net))
    if planted_defect:
        # Planted defect: linear scaling instead of de Gennes 9/4 semi-dilute exponent
        pi_muc = PI_MUC_REF_PA * (w_pct / W0_SOLIDS_PCT)
    else:
        pi_muc = PI_MUC_REF_PA * ((w_pct / W0_SOLIDS_PCT) ** DE_GENNES_EXP)

    pi_brush0 = donnan_osmotic_pressure_pa(H0_BRUSH_UM, planted_defect=planted_defect)
    h_pcl = equilibrium_height_from_pressure_um(pi_muc, planted_defect=planted_defect)
    c_f_eq = CF0_BRUSH_MM * (H0_BRUSH_UM / h_pcl)
    c_plus, c_minus = donnan_ion_concentrations(c_f_eq)
    pi_brush_eq = donnan_osmotic_pressure_pa(h_pcl, planted_defect=planted_defect)

    if h_pcl >= HEALTHY_MIN_H_UM:
        regime_en = "HYDRATED BRUSH (h_PCL ≥ 6.5 μm, MODEL)"
        regime_es = "CEPILLO HIDRATADO (h_PCL ≥ 6.5 μm, MODELO)"
        alert = False
    elif h_pcl >= COLLAPSE_MAX_H_UM:
        regime_en = "PARTIAL COMPRESSION (3.5 ≤ h_PCL < 6.5 μm, MODEL)"
        regime_es = "COMPRESIÓN PARCIAL (3.5 ≤ h_PCL < 6.5 μm, MODELO)"
        alert = False
    else:
        regime_en = "OSMOTIC COLLAPSE (h_PCL < 3.5 μm, MODEL)"
        regime_es = "COLAPSO OSMÓTICO (h_PCL < 3.5 μm, MODELO)"
        alert = True

    ro_h_en = f"{_js_fixed(h_pcl, 2)} μm (Π_brush,0 = {_js_fixed(pi_brush0, 1)} Pa, model)"
    ro_h_es = f"{_js_fixed(h_pcl, 2)} μm (Π_cepillo,0 = {_js_fixed(pi_brush0, 1)} Pa, modelo)"
    ro_pi_en = f"{_js_fixed(pi_muc, 1)} Pa (w = {_js_fixed(w_pct, 2)}%, model)"
    ro_pi_es = f"{_js_fixed(pi_muc, 1)} Pa (w = {_js_fixed(w_pct, 2)}%, modelo)"
    ro_j_en = f"{_format_signed(j_net, 2)} μEq/(cm²·h) (model)"
    ro_j_es = f"{_format_signed(j_net, 2)} μEq/(cm²·h) (modelo)"

    op_x = map_svg_x(w_pct)
    op_y = map_svg_y(pi_muc)
    thresh_y = map_svg_y(pi_brush0)

    return {
        "g_cl": g_cl,
        "g_na": g_na,
        "j_net_ueq_cm2_h": j_net,
        "mucus_solids_pct": w_pct,
        "pi_muc_pa": pi_muc,
        "pi_brush0_pa": pi_brush0,
        "pi_brush_eq_pa": pi_brush_eq,
        "h_pcl_um": h_pcl,
        "c_f_eq_mm": c_f_eq,
        "c_plus_mm": c_plus,
        "c_minus_mm": c_minus,
        "regime": regime_en,
        "regime_es": regime_es,
        "alert": alert,
        "readouts": (ro_h_en, ro_pi_en, ro_j_en, regime_en),
        "readouts_es": (ro_h_es, ro_pi_es, ro_j_es, regime_es),
        "svg_op_x": float(_js_fixed(op_x, 1)),
        "svg_op_y": float(_js_fixed(op_y, 1)),
        "svg_thresh_y": float(_js_fixed(thresh_y, 1)),
        "svg_curve_d": build_mucus_curve_path(),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Run all deterministic physics, electroneutrality, bisection, and monotonicity checks."""
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 1. Exact Donnan electroneutrality, Donnan product, and pressure at h_0 = 7.0 um
    d_def = evaluate_donnan_brush(1.0, 1.0, planted_defect=planted_defect)
    c_plus, c_minus = donnan_ion_concentrations(CF0_BRUSH_MM)
    electroneut_err = abs((c_plus - c_minus) - CF0_BRUSH_MM)
    product_err = abs((c_plus * c_minus) - (SALT_CONC_MM ** 2))
    pi_from_ions = RT_J_MOL * (c_plus + c_minus - 2.0 * SALT_CONC_MM)
    pi_err = abs(d_def["pi_brush0_pa"] - pi_from_ions)
    record(
        "donnan_exact_identities",
        electroneut_err < 1e-12
        and product_err < 1e-10
        and pi_err < 1e-9
        and abs(c_plus - 154.2588) < 0.0005
        and abs(c_minus - 145.8588) < 0.0005
        and abs(d_def["pi_brush0_pa"] - 303.0527) < 0.01,
        f"Pi_brush0={d_def['pi_brush0_pa']:.4f} Pa, ion_err={pi_err:.2e}, en_err={electroneut_err:.2e}",
    )

    # 2. Default hydrated state (1.0, 1.0)
    record(
        "default_hydrated_state",
        abs(d_def["j_net_ueq_cm2_h"] - 0.50) < 1e-12
        and abs(d_def["mucus_solids_pct"] - 2.00) < 1e-12
        and abs(d_def["pi_muc_pa"] - 200.0) < 1e-9
        and abs(d_def["h_pcl_um"] - 7.00) < 1e-12
        and not d_def["alert"],
        f"h={d_def['h_pcl_um']:.2f} um, Pi_muc={d_def['pi_muc_pa']:.1f} Pa, J={d_def['j_net_ueq_cm2_h']:+.2f}",
    )

    # 3. Hyper-secretory sensitivity (2.0, 0.5) — verifies zero dead zone above J_net = 0.50
    d_hyp = evaluate_donnan_brush(2.0, 0.5, planted_defect=planted_defect)
    record(
        "hyper_secretory_no_dead_zone",
        abs(d_hyp["mucus_solids_pct"] - 0.8765) < 0.0005
        and abs(d_hyp["pi_muc_pa"] - 31.2515) < 0.005
        and abs(d_hyp["h_pcl_um"] - 7.00) < 1e-12,
        f"w={d_hyp['mucus_solids_pct']:.4f}%, Pi_muc={d_hyp['pi_muc_pa']:.4f} Pa",
    )

    # 4. Partial compression (0.5, 1.0) and independent bisection check
    d_part = evaluate_donnan_brush(0.5, 1.0, planted_defect=planted_defect)
    h_bisect_part = bisect_equilibrium_height_um(d_part["pi_muc_pa"])
    record(
        "partial_compression_and_bisection",
        abs(d_part["mucus_solids_pct"] - 2.6997) < 0.0005
        and abs(d_part["pi_muc_pa"] - 392.8066) < 0.005
        and abs(d_part["h_pcl_um"] - 6.1483) < 0.0005
        and abs(d_part["h_pcl_um"] - h_bisect_part) < 1e-9
        and "PARTIAL" in d_part["regime"],
        f"h={d_part['h_pcl_um']:.4f} um (bisect={h_bisect_part:.4f}), Pi_muc={d_part['pi_muc_pa']:.4f} Pa",
    )

    # 5. Severe CF-like dehydration (0.0, 2.5) and extreme (0.0, 3.0) with bisection check
    d_cf = evaluate_donnan_brush(0.0, 2.5, planted_defect=planted_defect)
    h_bisect_cf = bisect_equilibrium_height_um(d_cf["pi_muc_pa"])
    d_ext = evaluate_donnan_brush(0.0, 3.0, planted_defect=planted_defect)
    h_bisect_ext = bisect_equilibrium_height_um(d_ext["pi_muc_pa"])
    record(
        "collapse_regimes_and_bisection",
        abs(d_cf["mucus_solids_pct"] - 7.1574) < 0.0005
        and abs(d_cf["c_f_eq_mm"] - 28.6700) < 0.0005
        and abs(d_cf["c_plus_mm"] - 165.0184) < 0.0005
        and abs(d_cf["c_minus_mm"] - 136.3484) < 0.0005
        and abs(d_cf["pi_muc_pa"] - 3522.9971) < 0.01
        and abs(d_cf["h_pcl_um"] - 2.0509) < 0.0005
        and abs(d_cf["h_pcl_um"] - h_bisect_cf) < 1e-9
        and d_cf["alert"]
        and abs(d_ext["pi_muc_pa"] - 5844.8568) < 0.01
        and abs(d_ext["h_pcl_um"] - 1.5911) < 0.0005
        and abs(d_ext["h_pcl_um"] - h_bisect_ext) < 1e-9,
        f"CF(0,2.5): h={d_cf['h_pcl_um']:.4f} um (bisect={h_bisect_cf:.4f}), Pi={d_cf['pi_muc_pa']:.2f} Pa; "
        f"Ext(0,3.0): h={d_ext['h_pcl_um']:.4f} um",
    )

    # 6. Strict monotonicity across g_Cl and g_Na
    g_cl_grid = [0.0, 0.5, 1.0, 1.5, 2.0]
    pi_vs_gcl = [evaluate_donnan_brush(g, 1.0, planted_defect=planted_defect)["pi_muc_pa"] for g in g_cl_grid]
    g_na_grid = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
    pi_vs_gna = [evaluate_donnan_brush(0.5, g, planted_defect=planted_defect)["pi_muc_pa"] for g in g_na_grid]
    mono_ok = all(a > b for a, b in zip(pi_vs_gcl, pi_vs_gcl[1:])) and all(
        a < b for a, b in zip(pi_vs_gna, pi_vs_gna[1:])
    )
    record("monotonicity_full_domain", mono_ok, f"Pi(g_Cl)={round(pi_vs_gcl[0],1)}->{round(pi_vs_gcl[-1],1)}")

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "P.04",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_state": d_def,
        "partial_state": d_part,
        "cf_state": d_cf,
        "extreme_state": d_ext,
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio P.04 Donnan & two-gel airway brush teaching model.")
    parser.add_argument("--planted-defect", action="store_true", help="Run with deliberate Donnan/scaling defect.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output (default).")
    args = parser.parse_args(argv)
    result = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
