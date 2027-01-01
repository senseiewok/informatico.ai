#!/usr/bin/env python3
"""Offline stdlib verifier for Folio E.06: ASCE 7-22 Ch. 17 equivalent-linear seismic
base-isolation and bilinear lead-rubber bearing (LRB) teaching model.

Checks:
1. Piecewise-linear damping factor B_M(beta_eff) table interpolation across
   [(0.02, 0.8), (0.05, 1.0), (0.10, 1.2), (0.20, 1.5), (0.30, 1.7), (0.40, 1.9), (0.50, 2.0)]:
   B_M(0.22) = 1.54 (35.06% displacement drop vs B_M = 1.0), B_M(0.08) = 1.12, B_M(0.28) = 1.66,
   and strict domain validation for out-of-range / non-finite / bool inputs.
2. Default equivalent-linear benchmark (S_DS = 1.00 g, S_D1 = 0.60 * S_DS = 0.60 g,
   T_fixed = 0.65 s, T_M = 2.85 s, beta_eff = 22%, B_M = 1.54, g = 9810.0 mm/s^2):
   fixed-base S_a = 0.9231 g (0.92 g), undamped isolated S_a = 0.2105 g (0.21 g, 77.2% drop),
   isolator displacement D_M = g * S_D1 * T_M / (4 * pi^2 * B_M) = 275.92 mm (276 mm, inside
   assumed 400 mm moat), and base-shear ratio C_s = S_D1 / (T_M * B_M) = 0.1367 (0.137,
   -86% vs S_DS and -85% vs fixed-base 0.92 g).
3. Assumed 400 mm moat crossover S_DS_crit = 400 * 4 * pi^2 * 1.54 / (9810 * 0.60 * 2.85)
   = 1.449691 g: slider step 1.40 g stays inside (386.29 mm), 1.45 g exceeds (400.09 mm -> 400.1 mm),
   and strict monotonicity in S_DS and beta_eff across the slider grid.
4. Bilinear LRB hysteresis loop mechanics cross-check for the illustrative bearing in Sidenote E.06-B
   (Q_d = 185 kN, k_d = 1.45 kN/mm, k_1 = 10 * k_d): closed-form loop area E_loop = 4 * Q_d * (D_M - D_y)
   matches independent Green's theorem / shoelace polygon integration oint F du to < 1e-9, and
   computes secant stiffness k_eff = Q_d / D_M + k_d and equivalent damping beta_bearing to confirm
   that the page's slider beta_eff is decoupled from the illustrative bearing dimensions.
5. Layer 1 playground preset parity (0.25 g, 0.65 g, 1.00 g at beta_eff = 22%). The helper
   evaluate_e06_state() also computes bilingual EN/ES-MX browser readouts and SVG hysteresis loop
   geometry checked against src/modules/solvers.mjs by tests/test_e06_solver_parity.py, and the
   CLI fails closed under --planted-defect without assert statements (-O-safe).

Explanatory teaching model only, not a seismic or structural design method;
none of its numbers may be used on a real structure.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
from typing import Any

G_MM_S2 = 9810.0
SD1_RATIO = 0.60
T_FIXED_S = 0.65
T_ISOLATED_S = 2.85
ASSUMED_MOAT_MM = 400.0

SDS_MIN_G = 0.40
SDS_MAX_G = 1.80
DEFAULT_SDS_G = 1.00

BETA_MIN = 0.06
BETA_MAX = 0.32
DEFAULT_BETA_EFF = 0.22

B_TABLE: tuple[tuple[float, float], ...] = (
    (0.02, 0.8),
    (0.05, 1.0),
    (0.10, 1.2),
    (0.20, 1.5),
    (0.30, 1.7),
    (0.40, 1.9),
    (0.50, 2.0),
)

# Illustrative bearing parameters stated in Sidenote E.06-B (not computed by the sliders)
ILLUSTRATIVE_QD_KN = 185.0
ILLUSTRATIVE_KD_KN_PER_MM = 1.45
ILLUSTRATIVE_ELASTIC_RATIO = 10.0  # k_1 / k_d reference ratio for bilinear loop cross-check

PLAYGROUND_PRESETS_G: tuple[float, ...] = (0.25, 0.65, 1.00)


def _require_finite_real(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
        raise ValueError(f"{name} must be a finite real number: {value!r}")
    return float(value)


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero formatting."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    d = Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def _js_round_int(val: float) -> int:
    return int(Decimal.from_float(float(val)).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def damping_factor_bm(beta_eff: float) -> float:
    """Piecewise-linear damping factor B_M(beta_eff) on [0.02, 0.50]."""
    beta = _require_finite_real(beta_eff, "beta_eff")
    lo, hi = B_TABLE[0][0], B_TABLE[-1][0]
    if beta < lo or beta > hi:
        raise ValueError(f"beta_eff out of table range [{lo}, {hi}]: {beta_eff!r}")
    for (x0, y0), (x1, y1) in zip(B_TABLE, B_TABLE[1:]):
        if beta <= x1:
            return y0 + ((beta - x0) / (x1 - x0)) * (y1 - y0)
    return B_TABLE[-1][1]


def clamped_damping_factor_bm(beta_eff: float) -> float:
    """Browser-clamped B_M matching Math.max(0.02, Math.min(0.50, betaEff))."""
    beta = _require_finite_real(beta_eff, "beta_eff")
    clamped = max(B_TABLE[0][0], min(B_TABLE[-1][0], beta))
    return damping_factor_bm(clamped)


def fixed_base_sa_g(sds_g: float, t_fixed_s: float = T_FIXED_S) -> float:
    """Fixed-base 1/T branch spectral acceleration S_a = (0.60 * S_DS) / T_fixed (g)."""
    sds = _require_finite_real(sds_g, "sds_g")
    tf = _require_finite_real(t_fixed_s, "t_fixed_s")
    if sds <= 0.0 or tf <= 0.0:
        raise ValueError("sds_g and t_fixed_s must be strictly positive")
    return (SD1_RATIO * sds) / tf


def undamped_isolated_sa_g(sds_g: float, t_m_s: float = T_ISOLATED_S) -> float:
    """Undamped isolated 1/T branch spectral acceleration S_a = (0.60 * S_DS) / T_M (g)."""
    sds = _require_finite_real(sds_g, "sds_g")
    tm = _require_finite_real(t_m_s, "t_m_s")
    if sds <= 0.0 or tm <= 0.0:
        raise ValueError("sds_g and t_m_s must be strictly positive")
    return (SD1_RATIO * sds) / tm


def isolator_displacement_mm(
    sds_g: float,
    beta_eff: float,
    t_m_s: float = T_ISOLATED_S,
    *,
    planted_defect: bool = False,
) -> float:
    """Equivalent-linear displacement D_M = g * S_D1 * T_M / (4 * pi^2 * B_M) (mm)."""
    sds = _require_finite_real(sds_g, "sds_g")
    tm = _require_finite_real(t_m_s, "t_m_s")
    if sds <= 0.0 or tm <= 0.0:
        raise ValueError("sds_g and t_m_s must be strictly positive")
    bm = clamped_damping_factor_bm(beta_eff)
    sd1 = SD1_RATIO * sds
    denom = 4.0 * math.pi * math.pi * (1.0 if planted_defect else bm)
    return (G_MM_S2 * sd1 * tm) / denom


def base_shear_ratio_cs(
    sds_g: float,
    beta_eff: float,
    t_m_s: float = T_ISOLATED_S,
    *,
    planted_defect: bool = False,
) -> float:
    """Simplified isolated base-shear ratio C_s = S_D1 / (T_M * B_M)."""
    sds = _require_finite_real(sds_g, "sds_g")
    tm = _require_finite_real(t_m_s, "t_m_s")
    if sds <= 0.0 or tm <= 0.0:
        raise ValueError("sds_g and t_m_s must be strictly positive")
    bm = clamped_damping_factor_bm(beta_eff)
    sd1 = SD1_RATIO * sds
    return sd1 / (tm * (1.0 if planted_defect else bm))


def critical_moat_sds_g(
    beta_eff: float = DEFAULT_BETA_EFF,
    moat_mm: float = ASSUMED_MOAT_MM,
    t_m_s: float = T_ISOLATED_S,
    *,
    planted_defect: bool = False,
) -> float:
    """Exact S_DS (g) at which D_M equals assumed moat_mm."""
    moat = _require_finite_real(moat_mm, "moat_mm")
    tm = _require_finite_real(t_m_s, "t_m_s")
    if moat <= 0.0 or tm <= 0.0:
        raise ValueError("moat_mm and t_m_s must be strictly positive")
    bm = clamped_damping_factor_bm(beta_eff)
    effective_bm = 1.0 if planted_defect else bm
    return (moat * 4.0 * math.pi * math.pi * effective_bm) / (G_MM_S2 * SD1_RATIO * tm)


def bilinear_hysteresis_mechanics(
    d_m_mm: float,
    q_d_kn: float = ILLUSTRATIVE_QD_KN,
    k_d_kn_per_mm: float = ILLUSTRATIVE_KD_KN_PER_MM,
    elastic_ratio: float = ILLUSTRATIVE_ELASTIC_RATIO,
) -> dict[str, float]:
    """Compute bilinear LRB loop mechanics and verify E_loop via Green's theorem shoelace."""
    dm = _require_finite_real(d_m_mm, "d_m_mm")
    qd = _require_finite_real(q_d_kn, "q_d_kn")
    kd = _require_finite_real(k_d_kn_per_mm, "k_d_kn_per_mm")
    er = _require_finite_real(elastic_ratio, "elastic_ratio")
    if dm <= 0.0 or qd <= 0.0 or kd <= 0.0 or er <= 1.0:
        raise ValueError("d_m_mm, q_d_kn, k_d_kn_per_mm must be > 0 and elastic_ratio > 1")

    k1 = er * kd
    dy = qd / (k1 - kd)
    if dm <= dy:
        raise ValueError(f"d_m_mm ({dm}) must exceed yield displacement d_y ({dy:.4f})")

    k_eff = qd / dm + kd
    e_loop_closed_kn_mm = 4.0 * qd * (dm - dy)
    beta_bearing = e_loop_closed_kn_mm / (2.0 * math.pi * k_eff * dm * dm)

    # Four corners of the bilinear hysteresis parallelogram in (u [mm], F [kN]) order (clockwise -> |area|)
    vertices = (
        (-dm, -qd - kd * dm),
        (-dm + 2.0 * dy, qd + kd * (-dm + 2.0 * dy)),
        (dm, qd + kd * dm),
        (dm - 2.0 * dy, -qd + kd * (dm - 2.0 * dy)),
    )
    shoelace = 0.0
    n_v = len(vertices)
    for idx in range(n_v):
        x0, y0 = vertices[idx]
        x1, y1 = vertices[(idx + 1) % n_v]
        shoelace += x0 * y1 - x1 * y0
    e_loop_green_kn_mm = 0.5 * abs(shoelace)

    return {
        "d_m_mm": dm,
        "d_y_mm": dy,
        "k_eff_kn_per_mm": k_eff,
        "e_loop_closed_kn_mm": e_loop_closed_kn_mm,
        "e_loop_green_kn_mm": e_loop_green_kn_mm,
        "e_loop_kj": e_loop_closed_kn_mm / 1000.0,
        "green_rel_err": abs(e_loop_green_kn_mm - e_loop_closed_kn_mm) / e_loop_closed_kn_mm,
        "beta_bearing": beta_bearing,
    }


def evaluate_e06_state(
    sds_g: float = DEFAULT_SDS_G,
    beta_eff: float = DEFAULT_BETA_EFF,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Compute exact physics and bilingual EN/ES-MX browser readouts matching solvers.mjs."""
    sds = _require_finite_real(sds_g, "sds_g")
    beta = _require_finite_real(beta_eff, "beta_eff")
    if sds <= 0.0:
        raise ValueError(f"sds_g must be strictly positive: {sds_g!r}")

    bm = clamped_damping_factor_bm(beta)
    sd1 = SD1_RATIO * sds
    sa_fixed = fixed_base_sa_g(sds)
    sa_iso_undamped = undamped_isolated_sa_g(sds)
    dm_mm = isolator_displacement_mm(sds, beta, planted_defect=planted_defect)
    cs_iso = base_shear_ratio_cs(sds, beta, planted_defect=planted_defect)
    reduction_vs_sds_pct = max(10.0, (1.0 - cs_iso / sds) * 100.0)
    reduction_vs_fixed_pct = (1.0 - cs_iso / sa_fixed) * 100.0
    period_drop_pct = (1.0 - sa_iso_undamped / sa_fixed) * 100.0
    moat_exceeded = dm_mm > ASSUMED_MOAT_MM

    # SVG Plate A geometry matching solvers.mjs updateE06
    half_w = min(125, max(45, _js_round_int(dm_mm * 0.38)))
    half_h = min(68, max(22, _js_round_int(beta * 185.0)))
    x1 = 505 - half_w
    x2 = 505 - _js_round_int(half_w * 0.55)
    x3 = 505 + half_w
    x4 = 505 + _js_round_int(half_w * 0.55)
    y1 = 110 + half_h
    y2 = 110 - _js_round_int(half_h * 0.55)
    y3 = 110 - half_h
    y4 = 110 + _js_round_int(half_h * 0.55)
    loop_points = f"{x1},{y1} {x2},{y2} {x3},{y3} {x4},{y4}"
    drift_cy = max(95, min(178, _js_round_int(185.0 - cs_iso * 160.0)))

    dm_str = _js_to_fixed(dm_mm, 0)
    cs_str = _js_to_fixed(cs_iso, 3)
    red_str = _js_to_fixed(reduction_vs_sds_pct, 0)
    bm_str = _js_to_fixed(bm, 2)
    beta_pct_str = _js_to_fixed(beta * 100.0, 1)

    readouts_en = (
        f"T_M = {_js_to_fixed(T_ISOLATED_S, 2)} s (B_M = {bm_str})",
        f"{dm_str} mm (assumed moat 400 mm)",
        f"V_b / W = {cs_str} (−{red_str}% vs S_DS)",
        "EXCEEDS ASSUMED MOAT · NOT A CODE CHECK"
        if moat_exceeded
        else "WITHIN ASSUMED MOAT · NOT A CODE CHECK",
    )
    readouts_es = (
        f"T_M = {_js_to_fixed(T_ISOLATED_S, 2)} s (B_M = {bm_str})",
        f"{dm_str} mm (fosa asumida 400 mm)",
        f"V_b / W = {cs_str} (−{red_str}% frente a S_DS)",
        "SUPERA LA FOSA ASUMIDA · NO ES VERIFICACIÓN NORMATIVA"
        if moat_exceeded
        else "DENTRO DE LA FOSA ASUMIDA · NO ES VERIFICACIÓN NORMATIVA",
    )

    return {
        "sds_g": sds,
        "sd1_g": sd1,
        "beta_eff": beta,
        "b_m": bm,
        "t_fixed_s": T_FIXED_S,
        "t_m_s": T_ISOLATED_S,
        "sa_fixed_g": sa_fixed,
        "sa_iso_undamped_g": sa_iso_undamped,
        "d_m_mm": dm_mm,
        "c_s": cs_iso,
        "reduction_vs_sds_pct": reduction_vs_sds_pct,
        "reduction_vs_fixed_pct": reduction_vs_fixed_pct,
        "period_drop_pct": period_drop_pct,
        "moat_exceeded": moat_exceeded,
        "readouts_en": readouts_en,
        "readouts_es": readouts_es,
        "svg_loop_points": loop_points,
        "svg_drift_cy": drift_cy,
        "svg_label_en": f"Bilinear LRB Loop · D_M = {dm_str} mm · β_eff = {beta_pct_str}%",
        "svg_label_es": f"Lazo bilineal LRB · D_M = {dm_str} mm · β_eff = {beta_pct_str}%",
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 1. Piecewise-linear damping factor B_M table & domain validation
    bm_22 = damping_factor_bm(0.22)
    bm_08 = damping_factor_bm(0.08)
    bm_28 = damping_factor_bm(0.28)
    bm_drop_pct = (1.0 - 1.0 / bm_22) * 100.0
    knots_ok = all(abs(damping_factor_bm(x) - y) < 1e-12 for x, y in B_TABLE)
    rejected_invalid = True
    for bad in (0.01, 0.60, float("nan"), float("inf"), True):
        try:
            damping_factor_bm(bad)  # type: ignore[arg-type]
            rejected_invalid = False
        except ValueError:
            pass
    record(
        "damping_factor_bm_table_and_validation",
        knots_ok
        and abs(bm_22 - 1.54) < 1e-12
        and abs(bm_08 - 1.12) < 1e-12
        and abs(bm_28 - 1.66) < 1e-12
        and 35.0 < bm_drop_pct < 35.1
        and rejected_invalid,
        f"B_M(22%)={bm_22:.4f} (drop={bm_drop_pct:.2f}%), B_M(8%)={bm_08:.4f}, B_M(28%)={bm_28:.4f}",
    )

    # 2. Default benchmark parity (S_DS = 1.00 g, beta_eff = 22%)
    d0 = evaluate_e06_state(DEFAULT_SDS_G, DEFAULT_BETA_EFF, planted_defect=planted_defect)
    exact_dm_mm = (G_MM_S2 * 0.60 * 2.85) / (4.0 * math.pi * math.pi * 1.54)
    exact_cs = 0.60 / (2.85 * 1.54)
    record(
        "default_benchmark_displacement_and_base_shear",
        abs(d0["d_m_mm"] - exact_dm_mm) < 1e-9
        and _js_to_fixed(d0["d_m_mm"], 0) == "276"
        and abs(d0["c_s"] - exact_cs) < 1e-12
        and _js_to_fixed(d0["c_s"], 3) == "0.137"
        and abs(d0["sa_fixed_g"] - 0.60 / 0.65) < 1e-12
        and _js_to_fixed(d0["sa_fixed_g"], 2) == "0.92"
        and abs(d0["sa_iso_undamped_g"] - 0.60 / 2.85) < 1e-12
        and _js_to_fixed(d0["sa_iso_undamped_g"], 2) == "0.21"
        and _js_to_fixed(d0["period_drop_pct"], 0) == "77"
        and _js_to_fixed(d0["reduction_vs_fixed_pct"], 0) == "85"
        and _js_to_fixed(d0["reduction_vs_sds_pct"], 0) == "86"
        and d0["moat_exceeded"] is False,
        f"D_M={d0['d_m_mm']:.2f} mm, C_s={d0['c_s']:.6f}, S_a_fixed={d0['sa_fixed_g']:.4f} g, "
        f"S_a_iso={d0['sa_iso_undamped_g']:.4f} g",
    )

    # 3. Assumed 400 mm moat crossover (1.40 g inside, 1.45 g exceeds at 400.1 mm) & monotonicity
    sds_crit = critical_moat_sds_g(DEFAULT_BETA_EFF, ASSUMED_MOAT_MM, planted_defect=planted_defect)
    exact_sds_crit = (ASSUMED_MOAT_MM * 4.0 * math.pi * math.pi * 1.54) / (
        G_MM_S2 * SD1_RATIO * T_ISOLATED_S
    )
    d_140 = evaluate_e06_state(1.40, DEFAULT_BETA_EFF, planted_defect=planted_defect)
    d_145 = evaluate_e06_state(1.45, DEFAULT_BETA_EFF, planted_defect=planted_defect)
    sds_sweep = [
        evaluate_e06_state(s, DEFAULT_BETA_EFF, planted_defect=planted_defect)
        for s in (0.40, 0.60, 1.00, 1.40, 1.45, 1.60, 1.80)
    ]
    beta_sweep = [
        evaluate_e06_state(DEFAULT_SDS_G, b, planted_defect=planted_defect)
        for b in (0.06, 0.08, 0.14, 0.22, 0.28, 0.32)
    ]
    record(
        "moat_crossover_and_slider_monotonicity",
        abs(sds_crit - exact_sds_crit) < 1e-12
        and 1.449 < sds_crit < 1.450
        and d_140["moat_exceeded"] is False
        and d_145["moat_exceeded"] is True
        and _js_to_fixed(d_145["d_m_mm"], 1) == "400.1"
        and all(a["d_m_mm"] < b["d_m_mm"] for a, b in zip(sds_sweep, sds_sweep[1:]))
        and all(a["c_s"] < b["c_s"] for a, b in zip(sds_sweep, sds_sweep[1:]))
        and all(a["d_m_mm"] > b["d_m_mm"] for a, b in zip(beta_sweep, beta_sweep[1:]))
        and all(a["c_s"] > b["c_s"] for a, b in zip(beta_sweep, beta_sweep[1:])),
        f"S_DS_crit={sds_crit:.6f} g, D_M(1.40)={d_140['d_m_mm']:.2f} mm, "
        f"D_M(1.45)={d_145['d_m_mm']:.2f} mm",
    )

    # 4. Bilinear LRB hysteresis Green's theorem cross-check on illustrative Sidenote E.06-B bearing
    lrb = bilinear_hysteresis_mechanics(d0["d_m_mm"])
    record(
        "bilinear_hysteresis_greens_theorem_area",
        lrb["green_rel_err"] < 1e-12
        and lrb["k_eff_kn_per_mm"] > ILLUSTRATIVE_KD_KN_PER_MM
        and 0.10 < lrb["beta_bearing"] < 0.35
        and abs(lrb["beta_bearing"] - DEFAULT_BETA_EFF) > 0.01,
        f"E_loop={lrb['e_loop_kj']:.2f} kJ (rel_err={lrb['green_rel_err']:.2e}), "
        f"k_eff={lrb['k_eff_kn_per_mm']:.4f} kN/mm, beta_bearing={lrb['beta_bearing']*100:.2f}% "
        f"(decoupled from slider 22.0%)",
    )

    # 5. Layer 1 playground preset parity (0.25 g, 0.65 g, 1.00 g at beta_eff = 22%)
    pg_rows = [
        evaluate_e06_state(g_val, DEFAULT_BETA_EFF, planted_defect=planted_defect)
        for g_val in PLAYGROUND_PRESETS_G
    ]
    record(
        "playground_preset_model_parity",
        _js_to_fixed(pg_rows[0]["d_m_mm"], 0) == "69"
        and _js_to_fixed(pg_rows[0]["c_s"], 3) == "0.034"
        and _js_to_fixed(pg_rows[1]["d_m_mm"], 0) == "179"
        and _js_to_fixed(pg_rows[1]["c_s"], 3) == "0.089"
        and _js_to_fixed(pg_rows[2]["d_m_mm"], 0) == "276"
        and _js_to_fixed(pg_rows[2]["c_s"], 3) == "0.137"
        and all(not r["moat_exceeded"] for r in pg_rows),
        "presets: "
        + ", ".join(
            f"{r['sds_g']:.2f}g->D_M={r['d_m_mm']:.1f}mm/C_s={r['c_s']:.3f}" for r in pg_rows
        ),
    )

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "E.06",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_summary": {
            "sds_g": DEFAULT_SDS_G,
            "sd1_g": d0["sd1_g"],
            "t_fixed_s": T_FIXED_S,
            "t_m_s": T_ISOLATED_S,
            "beta_eff": DEFAULT_BETA_EFF,
            "b_m": round(bm_22, 6),
            "b_m_at_08pct": round(bm_08, 6),
            "b_m_at_28pct": round(bm_28, 6),
            "sa_fixed_g": round(d0["sa_fixed_g"], 6),
            "sa_iso_undamped_g": round(d0["sa_iso_undamped_g"], 6),
            "d_m_mm": round(d0["d_m_mm"], 4),
            "c_s": round(d0["c_s"], 6),
            "sds_crit_moat_g": round(sds_crit, 6),
            "d_m_at_145g_mm": round(d_145["d_m_mm"], 4),
            "lrb_e_loop_kj": round(lrb["e_loop_kj"], 4),
            "lrb_beta_bearing": round(lrb["beta_bearing"], 6),
        },
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio E.06 ASCE 7-22 equivalent-linear seismic isolation teaching model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Omit damping factor B_M from D_M and C_s and verify fail-closed non-zero exit.",
    )
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
