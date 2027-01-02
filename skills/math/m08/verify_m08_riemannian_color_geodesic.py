#!/usr/bin/env python3
"""Offline stdlib verifier for Folio M.08: Planck-weighted Cohen-Kappauf metamer projection and Weber-Fechner (c_k = 0) color geodesics."""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any, Sequence

# CODATA 2022 second radiation constant c_2 = h * c / k_B in nm * K
C2_PLANCK_NM_K = 1.438776877e7
REF_WAVELENGTH_NM = 560.0
LAMBDA_MIN_NM = 380.0
LAMBDA_STEP_NM = 5.0
N_BANDS = 81
T_ILLUM_MIN_K = 2700.0
T_ILLUM_MAX_K = 9500.0
DEFAULT_T_ILLUM_K = 6500.0
DEFAULT_T_GEO = 0.50
DEFAULT_OMEGA = 0.017
DEFAULT_X0 = (0.19, 0.20, 0.64)
DEFAULT_X1 = (0.63, 0.09, 0.52)


def _reject_non_real(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {val!r}")
    f = float(val)
    if not math.isfinite(f):
        raise ValueError(f"{name} must be finite, got {val!r}")
    return f


def round_half_up(val: float, decimals: int) -> str:
    """Format using half-away-from-zero rounding matching JS Number.prototype.toFixed on decimal ties."""
    q = Decimal(10) ** (-decimals) if decimals > 0 else Decimal(1)
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = abs(d)
    return f"{d:.{decimals}f}"


def validate_cone_triple(x: Sequence[Any], name: str = "cone triple") -> tuple[float, float, float]:
    if isinstance(x, (str, bytes)) or len(x) != 3:
        raise ValueError(f"{name} must have length 3")
    c0 = _reject_non_real(x[0], f"{name}[0]")
    c1 = _reject_non_real(x[1], f"{name}[1]")
    c2 = _reject_non_real(x[2], f"{name}[2]")
    if c0 <= 0.0 or c1 <= 0.0 or c2 <= 0.0:
        raise ValueError(f"{name} must lie strictly in R^3_+ (all > 0), got {(c0, c1, c2)!r}")
    return (c0, c1, c2)


def validate_reflectance(rho: Sequence[Any], name: str = "reflectance") -> tuple[float, ...]:
    if isinstance(rho, (str, bytes)) or len(rho) != N_BANDS:
        raise ValueError(f"{name} must have {N_BANDS} spectral bands")
    out: list[float] = []
    for idx, raw in enumerate(rho):
        v = _reject_non_real(raw, f"{name}[{idx}]")
        if not (0.0 < v <= 1.0):
            raise ValueError(f"{name}[{idx}] must lie in (0, 1], got {v!r}")
        out.append(v)
    return tuple(out)


def planck_relative_radiance(wavelength_nm: float, temp_k: float) -> float:
    """Planck blackbody spectral radiance normalized to 1.0 at 560 nm using expm1."""
    lam = _reject_non_real(wavelength_nm, "wavelength_nm")
    t_k = _reject_non_real(temp_k, "temp_k")
    if lam <= 0.0:
        raise ValueError(f"wavelength_nm must be > 0, got {lam!r}")
    if not (T_ILLUM_MIN_K <= t_k <= T_ILLUM_MAX_K):
        raise ValueError(f"temp_k must lie in [{T_ILLUM_MIN_K:.0f}, {T_ILLUM_MAX_K:.0f}] K, got {t_k!r}")
    num = math.expm1(C2_PLANCK_NM_K / (REF_WAVELENGTH_NM * t_k))
    den = math.expm1(C2_PLANCK_NM_K / (lam * t_k))
    return ((REF_WAVELENGTH_NM / lam) ** 5) * (num / den)


def build_cone_basis() -> tuple[tuple[float, float, float], ...]:
    """Assumed 81-band (380..780 nm, 5 nm step) model L, M, S sensitivity basis c_bar_k(lambda)."""
    rows: list[tuple[float, float, float]] = []
    for n in range(N_BANDS):
        lam = LAMBDA_MIN_NM + LAMBDA_STEP_NM * n
        s_cone = math.exp(-0.5 * ((lam - 445.0) / 22.0) ** 2)
        m_cone = math.exp(-0.5 * ((lam - 540.0) / 32.0) ** 2)
        l_cone = math.exp(-0.5 * ((lam - 570.0) / 36.0) ** 2) + 0.18 * math.exp(
            -0.5 * ((lam - 445.0) / 20.0) ** 2
        )
        rows.append((l_cone, m_cone, s_cone))
    return tuple(rows)


def build_weighted_operator(
    temp_k: float,
    cone_basis: Sequence[Sequence[float]] | None = None,
) -> tuple[tuple[float, float, float], ...]:
    """Discrete illuminant-weighted operator (A_T)_{n,k} = S_norm(lambda_n, T) * c_bar_k(lambda_n) * Delta_lambda."""
    t_k = _reject_non_real(temp_k, "temp_k")
    if not (T_ILLUM_MIN_K <= t_k <= T_ILLUM_MAX_K):
        raise ValueError(f"temp_k must lie in [{T_ILLUM_MIN_K:.0f}, {T_ILLUM_MAX_K:.0f}] K, got {t_k!r}")
    basis = build_cone_basis() if cone_basis is None else cone_basis
    if len(basis) != N_BANDS:
        raise ValueError(f"cone_basis must have {N_BANDS} rows")
    rows: list[tuple[float, float, float]] = []
    for n in range(N_BANDS):
        lam = LAMBDA_MIN_NM + LAMBDA_STEP_NM * n
        w = planck_relative_radiance(lam, t_k) * LAMBDA_STEP_NM
        row = basis[n]
        if len(row) != 3:
            raise ValueError("each cone_basis row must have 3 columns")
        rows.append((
            w * _reject_non_real(row[0], "cone_basis"),
            w * _reject_non_real(row[1], "cone_basis"),
            w * _reject_non_real(row[2], "cone_basis"),
        ))
    return tuple(rows)


def invert_3x3(gram: Sequence[Sequence[float]]) -> tuple[tuple[tuple[float, float, float], ...], float]:
    """Closed-form 3x3 cofactor inverse with determinant singularity guard."""
    if len(gram) != 3 or any(len(r) != 3 for r in gram):
        raise ValueError("gram must be a 3x3 matrix")
    m = [[_reject_non_real(gram[i][j], f"gram[{i}][{j}]") for j in range(3)] for i in range(3)]
    det = (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )
    if abs(det) < 1.0e-12:
        raise ValueError(f"singular or nearly singular 3x3 Gram matrix (det={det:.3e})")
    inv_d = 1.0 / det
    inv = (
        (
            (m[1][1] * m[2][2] - m[1][2] * m[2][1]) * inv_d,
            (m[0][2] * m[2][1] - m[0][1] * m[2][2]) * inv_d,
            (m[0][1] * m[1][2] - m[0][2] * m[1][1]) * inv_d,
        ),
        (
            (m[1][2] * m[2][0] - m[1][0] * m[2][2]) * inv_d,
            (m[0][0] * m[2][2] - m[0][2] * m[2][0]) * inv_d,
            (m[0][2] * m[1][0] - m[0][0] * m[1][2]) * inv_d,
        ),
        (
            (m[1][0] * m[2][1] - m[1][1] * m[2][0]) * inv_d,
            (m[0][1] * m[2][0] - m[0][0] * m[2][1]) * inv_d,
            (m[0][0] * m[1][1] - m[0][1] * m[1][0]) * inv_d,
        ),
    )
    return inv, det


def cohen_kappauf_project(
    spectrum: Sequence[float],
    a_t: Sequence[Sequence[float]],
    *,
    planted_defect: bool = bool(0),
) -> dict[str, Any]:
    """Decompose discrete vector v into fundamental component P_{A_T} v and metameric black (I - P_{A_T}) v."""
    if len(spectrum) != N_BANDS or len(a_t) != N_BANDS:
        raise ValueError(f"spectrum and a_t must have {N_BANDS} bands")
    vec = [_reject_non_real(v, "spectrum") for v in spectrum]
    gram = [
        [sum(a_t[n][p] * a_t[n][q] for n in range(N_BANDS)) for q in range(3)]
        for p in range(3)
    ]
    gram_inv, det = invert_3x3(gram)
    if planted_defect:
        # Corrupt (A_T^T A_T)^(-1) by 0.70x so P_{A_T} fails trace/rank (2.10 != 3), idempotence, and 6500 K nullspace
        gram_inv = tuple(tuple(0.70 * v for v in row) for row in gram_inv)

    cone_x = tuple(sum(a_t[n][p] * vec[n] for n in range(N_BANDS)) for p in range(3))
    weights = tuple(sum(gram_inv[p][q] * cone_x[q] for q in range(3)) for p in range(3))
    fundamental = tuple(sum(a_t[n][p] * weights[p] for p in range(3)) for n in range(N_BANDS))
    metameric_black = tuple(vec[n] - fundamental[n] for n in range(N_BANDS))

    # Re-project fundamental to test idempotence P^2 v == P v
    cone_fund = tuple(sum(a_t[n][p] * fundamental[n] for n in range(N_BANDS)) for p in range(3))
    weights_fund = tuple(sum(gram_inv[p][q] * cone_fund[q] for q in range(3)) for p in range(3))
    fundamental_twice = tuple(sum(a_t[n][p] * weights_fund[p] for p in range(3)) for n in range(N_BANDS))
    idempotence_err = math.sqrt(sum((fundamental_twice[n] - fundamental[n]) ** 2 for n in range(N_BANDS)))

    # Nullspace check A_T^T b == 0 and trace(P_{A_T}) == 3
    black_cone = tuple(sum(a_t[n][p] * metameric_black[n] for n in range(N_BANDS)) for p in range(3))
    nullspace_err = math.sqrt(sum(c * c for c in black_cone))
    trace_p = sum(
        a_t[n][p] * gram_inv[p][q] * a_t[n][q]
        for n in range(N_BANDS)
        for p in range(3)
        for q in range(3)
    )

    # Full 81x81 projector symmetry check ||P^T - P||_F
    sym_sq = 0.0
    for i in range(N_BANDS):
        for j in range(i + 1, N_BANDS):
            p_ij = sum(a_t[i][p] * gram_inv[p][q] * a_t[j][q] for p in range(3) for q in range(3))
            p_ji = sum(a_t[j][p] * gram_inv[p][q] * a_t[i][q] for p in range(3) for q in range(3))
            diff = p_ij - p_ji
            sym_sq += 2.0 * diff * diff

    return {
        "cone_signals": cone_x,
        "fundamental": fundamental,
        "metameric_black": metameric_black,
        "gram_det": det,
        "trace_p": trace_p,
        "subspace_rank": round(trace_p),
        "nullspace_dim": N_BANDS - round(trace_p),
        "idempotence_err": idempotence_err,
        "symmetry_err": math.sqrt(sym_sq),
        "nullspace_err": nullspace_err,
    }


def build_reference_metamer_pair(*, planted_defect: bool = bool(0)) -> dict[str, Any]:
    """Construct positive reflectances rho_1, rho_2 in (0, 1] that match identically under a 6500 K blackbody."""
    rho_1 = tuple(0.50 + 0.12 * math.sin(2.0 * math.pi * n / 80.0) for n in range(N_BANDS))
    delta = tuple(
        0.14 * math.sin(2.0 * math.pi * n / 16.0) + 0.09 * math.cos(2.0 * math.pi * n / 9.0)
        for n in range(N_BANDS)
    )
    a_6500 = build_weighted_operator(DEFAULT_T_ILLUM_K)
    proj_delta = cohen_kappauf_project(delta, a_6500, planted_defect=planted_defect)
    b_6500 = proj_delta["metameric_black"]
    rho_2_raw = tuple(rho_1[n] + b_6500[n] for n in range(N_BANDS))
    rho_1_v = validate_reflectance(rho_1, "rho_1")
    rho_2_v = validate_reflectance(rho_2_raw, "rho_2")
    return {"rho_1": rho_1_v, "rho_2": rho_2_v, "b_6500": b_6500, "proj_delta": proj_delta}


def chromaticity_angle_deg(x: Sequence[Any]) -> float:
    """Angle in normalized chromaticity coordinates (c_1, c_2) = (x^1, x^2)/sum(x^j) around (1/3, 1/3)."""
    c = validate_cone_triple(x, "x")
    total = c[0] + c[1] + c[2]
    dx = (c[0] / total) - (1.0 / 3.0)
    dy = (c[1] / total) - (1.0 / 3.0)
    if math.hypot(dx, dy) < 1.0e-9:
        raise ValueError("chromaticity angle is undefined at the achromatic point (1/3, 1/3)")
    return math.degrees(math.atan2(dy, dx))


def wrap_signed_angle_deg(diff_deg: float) -> float:
    d = _reject_non_real(diff_deg, "diff_deg")
    return (((d + 180.0) % 360.0 + 360.0) % 360.0) - 180.0


def weber_fechner_distance(
    x_a: Sequence[Any],
    x_b: Sequence[Any],
    omega: float = DEFAULT_OMEGA,
) -> float:
    ca = validate_cone_triple(x_a, "x_a")
    cb = validate_cone_triple(x_b, "x_b")
    om = _reject_non_real(omega, "omega")
    if om <= 0.0:
        raise ValueError(f"omega must be > 0, got {om!r}")
    a_k = 1.0 / (om * om)
    return math.sqrt(sum(a_k * (math.log(cb[k] / ca[k]) ** 2) for k in range(3)))


def curve_arc_length_quadrature(
    x_start: Sequence[Any],
    x_end: Sequence[Any],
    t_geo: float,
    omega: float = DEFAULT_OMEGA,
    panels: int = 400,
    *,
    use_chord: bool = bool(0),
) -> float:
    """Numerical midpoint quadrature of ds = sqrt(sum a_k (dx^k/dtau / x^k)^2) via central finite differences on the curve."""
    x0 = validate_cone_triple(x_start, "x_start")
    x1 = validate_cone_triple(x_end, "x_end")
    t = _reject_non_real(t_geo, "t_geo")
    om = _reject_non_real(omega, "omega")
    if not (0.0 <= t <= 1.0) or om <= 0.0 or panels < 1:
        raise ValueError("invalid quadrature parameters")
    if t == 0.0:
        return 0.0
    a_k = 1.0 / (om * om)
    dt = t / panels
    h = min(1.0e-6, 0.25 * dt)

    def _pt(tau: float) -> tuple[float, float, float]:
        if use_chord:
            return tuple((1.0 - tau) * x0[k] + tau * x1[k] for k in range(3))
        return tuple((x0[k] ** (1.0 - tau)) * (x1[k] ** tau) for k in range(3))

    acc = 0.0
    for i in range(panels):
        tau = (i + 0.5) * dt
        p_mid = _pt(tau)
        p_lo = _pt(tau - h)
        p_hi = _pt(tau + h)
        dots = [(p_hi[k] - p_lo[k]) / (2.0 * h) for k in range(3)]
        speed = math.sqrt(sum(a_k * ((dots[k] / p_mid[k]) ** 2) for k in range(3)))
        acc += speed * dt
    return acc


def geodesic_quadrature_length(
    x_start: Sequence[Any],
    x_end: Sequence[Any],
    t_geo: float,
    omega: float = DEFAULT_OMEGA,
    panels: int = 400,
) -> float:
    return curve_arc_length_quadrature(x_start, x_end, t_geo, omega, panels, use_chord=bool(0))


def christoffel_ode_residual_fd(
    curve_fn: Any,
    t_eval: float = 0.50,
    h: float = 1.0e-3,
) -> float:
    """Evaluate sum_k |x_ddot^k(t) - (x_dot^k(t))^2 / x^k(t)| by 4th-order central finite differences on curve_fn."""
    t = _reject_non_real(t_eval, "t_eval")
    step = _reject_non_real(h, "h")
    if step <= 0.0 or t - 2.0 * step < 0.0 or t + 2.0 * step > 1.0:
        raise ValueError("t_eval +/- 2*h must lie in [0, 1] with h > 0")
    p_m2 = validate_cone_triple(curve_fn(t - 2.0 * step), "curve_m2")
    p_m1 = validate_cone_triple(curve_fn(t - step), "curve_m1")
    p_0 = validate_cone_triple(curve_fn(t), "curve_0")
    p_p1 = validate_cone_triple(curve_fn(t + step), "curve_p1")
    p_p2 = validate_cone_triple(curve_fn(t + 2.0 * step), "curve_p2")
    res = 0.0
    for k in range(3):
        x_dot = (p_m2[k] - 8.0 * p_m1[k] + 8.0 * p_p1[k] - p_p2[k]) / (12.0 * step)
        x_ddot = (-p_m2[k] + 16.0 * p_m1[k] - 30.0 * p_0[k] + 16.0 * p_p1[k] - p_p2[k]) / (
            12.0 * step * step
        )
        res += abs(x_ddot - (x_dot * x_dot) / p_0[k])
    return res


def evaluate_m08_state(
    temp_k: float = DEFAULT_T_ILLUM_K,
    t_geo: float = DEFAULT_T_GEO,
    *,
    x_start: Sequence[Any] = DEFAULT_X0,
    x_end: Sequence[Any] = DEFAULT_X1,
    omega: float = DEFAULT_OMEGA,
    planted_defect: bool = bool(0),
) -> dict[str, Any]:
    """Evaluate all Folio M.08 readouts and invariants at (T_illum, t_geo)."""
    t_k = _reject_non_real(temp_k, "temp_k")
    if not (T_ILLUM_MIN_K <= t_k <= T_ILLUM_MAX_K):
        raise ValueError(f"temp_k must lie in [{T_ILLUM_MIN_K:.0f}, {T_ILLUM_MAX_K:.0f}] K, got {t_k!r}")
    t = _reject_non_real(t_geo, "t_geo")
    if not (0.0 <= t <= 1.0):
        raise ValueError(f"t_geo must lie in [0, 1], got {t!r}")
    x0 = validate_cone_triple(x_start, "x_start")
    x1 = validate_cone_triple(x_end, "x_end")
    om = _reject_non_real(omega, "omega")
    if om <= 0.0:
        raise ValueError(f"omega must be > 0, got {om!r}")

    a_k = 1.0 / (om * om)
    log_ratios = [math.log(x1[k] / x0[k]) for k in range(3)]
    ds_full = math.sqrt(sum(a_k * (lr * lr) for lr in log_ratios))
    ds_at_t = t * ds_full

    def _active_curve(tau: float) -> tuple[float, float, float]:
        if planted_defect:
            return tuple((1.0 - tau) * x0[k] + tau * x1[k] for k in range(3))
        return tuple((x0[k] ** (1.0 - tau)) * (x1[k] ** tau) for k in range(3))

    x_chord = tuple((1.0 - t) * x0[k] + t * x1[k] for k in range(3))
    x_geo = _active_curve(t)

    # Christoffel geodesic ODE residual via 4th-order central finite differences on _active_curve
    fd_t = min(0.995, max(0.005, t))
    ode_residual = christoffel_ode_residual_fd(_active_curve, t_eval=fd_t, h=1.0e-3)

    ang_geo = chromaticity_angle_deg(x_geo)
    ang_chord = chromaticity_angle_deg(x_chord)
    hue_shift_deg = wrap_signed_angle_deg(ang_chord - ang_geo)

    # Illuminant-dependent metamer drift on the 6500 K blackbody metameric pair
    pair = build_reference_metamer_pair(planted_defect=planted_defect)
    a_t = build_weighted_operator(t_k)
    p1 = cohen_kappauf_project(pair["rho_1"], a_t, planted_defect=planted_defect)
    p2 = cohen_kappauf_project(pair["rho_2"], a_t, planted_defect=planted_defect)
    ds_met = weber_fechner_distance(p1["cone_signals"], p2["cone_signals"], om)

    hue_abs_str = round_half_up(abs(hue_shift_deg), 2)
    sign_prefix = "−" if (hue_shift_deg < 0.0 and hue_abs_str != "0.00") else "+"
    ds_t_str = round_half_up(ds_at_t, 2)
    ds_full_str = round_half_up(ds_full, 2)
    t_str = round_half_up(t, 2)
    ds_met_str = round_half_up(ds_met, 2)
    tk_str = f"{round(t_k):d}"
    match_note = "6500 K match" if abs(t_k - 6500.0) < 0.5 else "shifted lamp"

    readouts = (
        f"Δs_geo({t_str}) = {ds_t_str} (full = {ds_full_str}, model)",
        f"{sign_prefix}{hue_abs_str}° at t = {t_str} (flat chord vs. log-arc)",
        f"Δs_met({tk_str} K) = {ds_met_str} ({match_note}, model)",
        "c_k = 0 Weber–Fechner metric (flat log-cone model)",
    )
    return {
        "temp_k": t_k,
        "t_geo": t,
        "omega": om,
        "a_k": a_k,
        "ds_full": ds_full,
        "ds_geo": ds_at_t,
        "x_geo": x_geo,
        "x_chord": x_chord,
        "ang_geo_deg": ang_geo,
        "ang_chord_deg": ang_chord,
        "chord_hue_shift_deg": hue_shift_deg,
        "ode_residual": ode_residual,
        "ds_met": ds_met,
        "cone_rho1": p1["cone_signals"],
        "cone_rho2": p2["cone_signals"],
        "projector_check": p1,
        "metamer_6500_check": pair["proj_delta"],
        "readouts": readouts,
    }


def run_verification(*, planted_defect: bool = bool(0)) -> dict[str, Any]:
    errs: list[str] = []
    d_def = evaluate_m08_state(6500.0, 0.50, planted_defect=planted_defect)
    d_warm = evaluate_m08_state(3000.0, 0.50, planted_defect=planted_defect)
    d_2700 = evaluate_m08_state(2700.0, 0.50, planted_defect=planted_defect)
    d_9500 = evaluate_m08_state(9500.0, 1.00, planted_defect=planted_defect)
    d_zero = evaluate_m08_state(6500.0, 0.00, planted_defect=planted_defect)

    # 1. Projector trace, rank, idempotence, symmetry, and 6500 K metameric-black nullspace
    for tag, st in (("6500K", d_def), ("3000K", d_warm), ("9500K", d_9500)):
        pc = st["projector_check"]
        if abs(pc["trace_p"] - 3.0) > 1.0e-11 or pc["subspace_rank"] != 3 or pc["nullspace_dim"] != 78:
            errs.append(
                f"{tag}: expected trace 3.0 (rank 3 / nullspace 78), got {pc['trace_p']:.4f} ({pc['subspace_rank']}/{pc['nullspace_dim']})"
            )
        if pc["idempotence_err"] > 1.0e-11 or pc["symmetry_err"] > 1.0e-11 or pc["nullspace_err"] > 1.0e-11:
            errs.append(f"{tag}: projector residual exceeded 1e-11")

    # 2. Half-path & full-path geodesic length + finite-difference quadrature parity + ODE residual under stated assumptions
    q_half = curve_arc_length_quadrature(
        DEFAULT_X0, DEFAULT_X1, 0.50, DEFAULT_OMEGA, panels=400, use_chord=planted_defect
    )
    if abs(d_def["ds_geo"] - 42.7999304) > 5.0e-4 or abs(d_def["ds_full"] - 85.5998608) > 5.0e-4:
        errs.append(f"default ds_geo mismatch: {d_def['ds_geo']}")
    if abs(d_def["ds_geo"] - q_half) > 1.0e-7:
        errs.append("quadrature vs closed-form ds_geo mismatch")
    if d_def["ode_residual"] > 1.0e-7:
        errs.append(f"Christoffel ODE residual too large: {d_def['ode_residual']:.3e}")

    # 3. Chromaticity angle shift at t = 0.50 (+9.40 deg) and endpoints (0.00 deg)
    if abs(d_def["chord_hue_shift_deg"] - 9.399978) > 5.0e-4:
        errs.append(f"default chord hue shift mismatch: {d_def['chord_hue_shift_deg']}")
    if abs(d_zero["chord_hue_shift_deg"]) > 1.0e-12 or abs(d_9500["chord_hue_shift_deg"]) > 1.0e-12:
        errs.append("endpoint chord hue shift must vanish at t=0 and t=1")

    # 4. Metamer drift: 0.00 at 6500 K blackbody and half-ULP pins at 3000 K (0.83), 2700 K (1.06), 9500 K (0.12)
    if d_def["ds_met"] > 1.0e-11:
        errs.append(f"6500 K metamer drift must vanish, got {d_def['ds_met']:.3e}")
    if (
        abs(d_warm["ds_met"] - 0.828048) > 5.0e-4
        or abs(d_2700["ds_met"] - 1.057777) > 5.0e-4
        or abs(d_9500["ds_met"] - 0.118912) > 5.0e-4
    ):
        errs.append("off-6500K metamer drift benchmark pin mismatch")

    # 5. Built-in negative controls
    neg_cases: list[tuple[str, Any, tuple[Any, ...], str]] = [
        ("bool_temp", evaluate_m08_state, (bool(1), 0.50), "finite real"),
        ("low_temp", evaluate_m08_state, (2500.0, 0.50), "2700, 9500"),
        ("bad_t", evaluate_m08_state, (6500.0, 1.25), r"\[0, 1\]"),
        ("neg_cone", validate_cone_triple, ((-0.1, 0.2, 0.5),), r"R\^3_\+"),
        ("achromatic", chromaticity_angle_deg, ((0.4, 0.4, 0.4),), "achromatic"),
        ("bad_omega", weber_fechner_distance, (DEFAULT_X0, DEFAULT_X1, 0.0), "omega must be > 0"),
        ("singular_gram", invert_3x3, (((1.0, 2.0, 3.0), (2.0, 4.0, 6.0), (1.0, 0.0, 1.0)),), "singular"),
    ]
    import re
    for label, fn, fargs, pat in neg_cases:
        caught = bool(0)
        try:
            fn(*fargs)
        except ValueError as exc:
            caught = bool(re.search(pat, str(exc)))
        if not caught:
            errs.append(f"negative control {label} failed")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "M.08",
        "default_readouts": list(d_def["readouts"]),
        "benchmarks": {
            "ds_geo_t050": round(d_def["ds_geo"], 6),
            "ds_geo_t100": round(d_def["ds_full"], 6),
            "chord_hue_shift_t050_deg": round(d_def["chord_hue_shift_deg"], 6),
            "ds_met_6500k": round(d_def["ds_met"], 6),
            "ds_met_3000k": round(d_warm["ds_met"], 6),
            "ds_met_2700k": round(d_2700["ds_met"], 6),
            "ds_met_9500k": round(d_9500["ds_met"], 6),
        },
        "failures": errs,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Offline stdlib verifier for Mathematics Folio M.08.")
    ap.add_argument("--planted-defect", action="count", default=0)
    args = ap.parse_args(argv)
    rep = run_verification(planted_defect=bool(args.planted_defect))
    print(json.dumps(rep, ensure_ascii=bool(0)))
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
