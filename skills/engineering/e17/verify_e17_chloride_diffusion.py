#!/usr/bin/env python3
"""Deterministic verifier for Folio E.17: Chloride Diffusion in Marine Concrete, Time-Transformed Fickian Ingress & Aging-Exponent Trap.

Model scope & safety boundary:
  - This script checks an illustrative 1D mathematical diffusion model with assumed constants.
  - It is an explanation of a simplified transport equation, not a structural or durability design
    method, and none of its numbers may be used on a real structure.
  - Governing semi-infinite PDE on x >= 0, t > t_0 (concrete age t = t_0 + dt):
        dC/dt = D(t) * d^2C/dx^2,   C(x, t_0) = C_0,   C(0, t) = C_s,   C(inf, t) = C_0
    with power-law aging diffusivity D(s) = D_0 * (t_0 / s)^m for 0 <= m < 1 (or clamped at
    concrete age t_plat when plateau_age_yr is set).
  - Method 1 (Closed-form Kirchhoff time transformation):
        tau_int(t) = int_{t_0}^t D(s) ds = (D_0 * t_0^m / (1 - m)) * (t^(1 - m) - t_0^(1 - m))
        C_int(x, dt) = C_0 + (C_s - C_0) * erfc(x / (2 * sqrt(tau_int(t))))
    compared against the naive instantaneous plug-in shortcut tau_plug(t) = D(t) * dt, which omits
    the 1 / (1 - m) integral factor and underpredicts cover concentration for m > 0.
  - Method 2 (Independent finite-difference PDE solver):
        4 Rannacher backward-Euler startup steps + log-spaced Crank-Nicolson tridiagonal solves
        on [0, L_max] with zero erfc and zero tau_int calls.

Planted-defect modes (`--planted-defect`):
  - `--planted-defect` (or `--planted-defect=naive-plugin`): substitutes instantaneous tau_plug = D(t) * dt
    in place of integrated tau_int, failing the independent finite-difference PDE parity gate and pinned values.
  - `--planted-defect=ignore-aging`: sets m = 0 inside tau_int, ignoring diffusivity decay.
  - `--planted-defect=bad-plateau`: applies D(t_plat) * (t - t_0) instead of piecewise tau_int(t_plat) + D(t_plat)*(t - t_plat).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Any

SECONDS_PER_YEAR = 365.25 * 86400.0  # 31,557,600 s (Julian year)
DEFAULT_T0_DAYS = 28.0
DEFAULT_T0_YR = DEFAULT_T0_DAYS / 365.25
DEFAULT_D0_M2_S = 10.0e-12
DEFAULT_D0_MM2_YR = DEFAULT_D0_M2_S * 1.0e6 * SECONDS_PER_YEAR  # 315.576 mm^2/yr
DEFAULT_COVER_MM = 50.0
DEFAULT_C0_PCT = 0.05
DEFAULT_CS_PCT = 0.80
DEFAULT_CREF_PCT = 0.40
DEFAULT_PLATEAU_AGE_YR = 25.0
VALID_DEFECT_MODES = ("none", "naive-plugin", "ignore-aging", "bad-plateau")


def _require_finite_number(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {val!r}")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be finite, got {val!r}")
    return fval


def _require_positive_int(val: Any, name: str, min_val: int = 1) -> int:
    if isinstance(val, bool) or not isinstance(val, int):
        raise ValueError(f"{name} must be an integer, got {val!r}")
    if val < min_val:
        raise ValueError(f"{name} must be >= {min_val}, got {val}")
    return val


def _require_valid_defect_mode(defect_mode: Any) -> str:
    if not isinstance(defect_mode, str) or defect_mode not in VALID_DEFECT_MODES:
        raise ValueError(f"defect_mode must be one of {VALID_DEFECT_MODES}, got {defect_mode!r}")
    return defect_mode


def inverse_erfc(target: float) -> float:
    """Invert erfc(eta) = target on target in (0, 1) by bisection to machine precision."""
    y = _require_finite_number(target, "target")
    if not (0.0 < y < 1.0):
        raise ValueError(f"erfc target ratio must lie strictly in (0, 1), got {y}")
    lo, hi = 0.0, 8.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if math.erfc(mid) > y:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def evaluate_chloride_ingress(
    aging_m: float = 0.30,
    exposure_yr: float = 50.0,
    *,
    cover_mm: float = DEFAULT_COVER_MM,
    d0_m2_s: float = DEFAULT_D0_M2_S,
    t0_days: float = DEFAULT_T0_DAYS,
    c0_pct: float = DEFAULT_C0_PCT,
    cs_pct: float = DEFAULT_CS_PCT,
    cref_pct: float = DEFAULT_CREF_PCT,
    plateau_age_yr: float = DEFAULT_PLATEAU_AGE_YR,
    defect_mode: str = "none",
) -> dict[str, Any]:
    """Evaluate integrated, naive plug-in, and plateau-clamped Fickian chloride concentrations."""
    mode = _require_valid_defect_mode(defect_mode)
    m = _require_finite_number(aging_m, "aging_m")
    dt_yr = _require_finite_number(exposure_yr, "exposure_yr")
    xc = _require_finite_number(cover_mm, "cover_mm")
    d0 = _require_finite_number(d0_m2_s, "d0_m2_s")
    t0_d = _require_finite_number(t0_days, "t0_days")
    c0 = _require_finite_number(c0_pct, "c0_pct")
    cs = _require_finite_number(cs_pct, "cs_pct")
    cref = _require_finite_number(cref_pct, "cref_pct")
    t_plat = _require_finite_number(plateau_age_yr, "plateau_age_yr")

    if not (0.0 <= m < 1.0):
        raise ValueError(f"Aging exponent m must lie in [0.0, 1.0), got {m}")
    if dt_yr <= 0.0:
        raise ValueError(f"Exposure duration exposure_yr must be positive, got {dt_yr}")
    if xc <= 0.0:
        raise ValueError(f"Cover depth cover_mm must be positive, got {xc}")
    if d0 <= 0.0:
        raise ValueError(f"Reference diffusivity d0_m2_s must be positive, got {d0}")
    if t0_d <= 0.0:
        raise ValueError(f"Initial exposure age t0_days must be positive, got {t0_d}")
    if c0 < 0.0 or cs <= c0:
        raise ValueError(f"Chloride boundary concentrations must satisfy 0 <= c0 < cs, got c0={c0}, cs={cs}")
    if not (c0 < cref < cs):
        raise ValueError(f"Reference marker cref_pct must lie strictly between c0 and cs, got {cref}")
    t0_yr = t0_d / 365.25
    if t_plat <= t0_yr:
        raise ValueError(f"Hydration plateau age plateau_age_yr must exceed t0_yr={t0_yr:.5f}, got {t_plat}")

    d0_mm2_yr = d0 * 1.0e6 * SECONDS_PER_YEAR
    t_age = t0_yr + dt_yr

    m_eff = 0.0 if mode == "ignore-aging" else m
    if abs(m_eff) < 1e-12:
        tau_true = d0_mm2_yr * dt_yr
    else:
        tau_true = (d0_mm2_yr * (t0_yr ** m_eff) / (1.0 - m_eff)) * (
            (t_age ** (1.0 - m_eff)) - (t0_yr ** (1.0 - m_eff))
        )

    tau_plug = d0_mm2_yr * ((t0_yr / t_age) ** m) * dt_yr
    tau_used = tau_plug if mode == "naive-plugin" else tau_true

    if abs(m) < 1e-12:
        tau_plat = d0_mm2_yr * dt_yr
    elif mode == "bad-plateau":
        t_cap = min(t_age, t_plat)
        tau_plat = d0_mm2_yr * ((t0_yr / t_cap) ** m) * dt_yr
    elif t_age <= t_plat:
        tau_plat = (d0_mm2_yr * (t0_yr ** m) / (1.0 - m)) * ((t_age ** (1.0 - m)) - (t0_yr ** (1.0 - m)))
    else:
        tau_at_plat = (d0_mm2_yr * (t0_yr ** m) / (1.0 - m)) * ((t_plat ** (1.0 - m)) - (t0_yr ** (1.0 - m)))
        d_plat = d0_mm2_yr * ((t0_yr / t_plat) ** m)
        tau_plat = tau_at_plat + d_plat * (t_age - t_plat)

    span = cs - c0
    c_int = c0 + span * math.erfc(xc / (2.0 * math.sqrt(tau_used)))
    c_plug = c0 + span * math.erfc(xc / (2.0 * math.sqrt(tau_plug)))
    c_plat = c0 + span * math.erfc(xc / (2.0 * math.sqrt(tau_plat)))

    eta_star = inverse_erfc((cref - c0) / span)
    tau_star = (xc / (2.0 * eta_star)) ** 2

    if abs(m_eff) < 1e-12:
        dt_int_star = tau_star / d0_mm2_yr
    else:
        t_int_star = (
            (t0_yr ** (1.0 - m_eff)) + ((1.0 - m_eff) * tau_star) / (d0_mm2_yr * (t0_yr ** m_eff))
        ) ** (1.0 / (1.0 - m_eff))
        dt_int_star = t_int_star - t0_yr

    if abs(m) < 1e-12:
        dt_plug_star = tau_star / d0_mm2_yr
    else:
        lo, hi = t0_yr, max(200.0, (t0_yr + dt_int_star) * 16.0)
        while d0_mm2_yr * ((t0_yr / hi) ** m) * (hi - t0_yr) < tau_star:
            hi *= 2.0
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if d0_mm2_yr * ((t0_yr / mid) ** m) * (mid - t0_yr) < tau_star:
                lo = mid
            else:
                hi = mid
        dt_plug_star = 0.5 * (lo + hi) - t0_yr

    if defect_mode == "naive-plugin":
        dt_used_star = dt_plug_star
    else:
        dt_used_star = dt_int_star

    time_ratio = dt_plug_star / dt_used_star
    tau_ratio = tau_plug / tau_used

    if c_int >= cref and c_plug < cref:
        regime = "INTEGRATED ABOVE 0.40% · PLUG-IN BELOW (model)"
    elif c_int >= cref and c_plug >= cref:
        regime = "BOTH ABOVE ASSUMED 0.40% MARKER (model)"
    else:
        regime = "BELOW ASSUMED 0.40% MARKER (model)"

    return {
        "folio": "E.17",
        "aging_m": round(m, 3),
        "exposure_yr": round(dt_yr, 2),
        "d0_mm2_yr": round(d0_mm2_yr, 3),
        "tau_int_mm2": round(tau_used, 2),
        "tau_plug_mm2": round(tau_plug, 2),
        "tau_plat_mm2": round(tau_plat, 2),
        "tau_plug_over_int": round(tau_ratio, 4),
        "c_int_pct": round(c_int, 4),
        "c_plug_pct": round(c_plug, 4),
        "c_plat_pct": round(c_plat, 4),
        "dt_int_star_yr": round(dt_used_star, 2),
        "dt_plug_star_yr": round(dt_plug_star, 2),
        "plug_over_int_time_ratio": round(time_ratio, 3),
        "regime": regime,
        "exact_tau_int_mm2": tau_used,
        "exact_tau_plug_mm2": tau_plug,
        "exact_tau_plat_mm2": tau_plat,
        "exact_c_int_pct": c_int,
        "exact_c_plug_pct": c_plug,
        "exact_c_plat_pct": c_plat,
        "exact_dt_int_star_yr": dt_used_star,
        "exact_dt_plug_star_yr": dt_plug_star,
        "exact_time_ratio": time_ratio,
    }


def _solve_tridiagonal(lower: float, diag: float, upper: float, rhs: list[float]) -> list[float]:
    """Solve constant-coefficient tridiagonal system via Thomas elimination."""
    n = len(rhs)
    c_prime = [0.0] * n
    d_prime = [0.0] * n
    c_prime[0] = upper / diag
    d_prime[0] = rhs[0] / diag
    for i in range(1, n):
        denom = diag - lower * c_prime[i - 1]
        c_prime[i] = (upper / denom) if i < n - 1 else 0.0
        d_prime[i] = (rhs[i] - lower * d_prime[i - 1]) / denom
    x = [0.0] * n
    x[n - 1] = d_prime[n - 1]
    for i in range(n - 2, -1, -1):
        x[i] = d_prime[i] - c_prime[i] * x[i + 1]
    return x


def solve_pde_rannacher_cn(
    aging_m: float,
    exposure_yr: float,
    *,
    cover_mm: float = DEFAULT_COVER_MM,
    d0_m2_s: float = DEFAULT_D0_M2_S,
    t0_days: float = DEFAULT_T0_DAYS,
    c0_pct: float = DEFAULT_C0_PCT,
    cs_pct: float = DEFAULT_CS_PCT,
    plateau_age_yr: float | None = None,
    dx_mm: float = 1.0,
    n_cn_steps: int = 500,
) -> dict[str, float]:
    """Independent 1D finite-difference PDE solver of dC/dt = D(t) d^2C/dx^2 (zero erfc/tau_int calls)."""
    m = _require_finite_number(aging_m, "aging_m")
    dt_yr = _require_finite_number(exposure_yr, "exposure_yr")
    xc = _require_finite_number(cover_mm, "cover_mm")
    d0 = _require_finite_number(d0_m2_s, "d0_m2_s")
    t0_d = _require_finite_number(t0_days, "t0_days")
    c0 = _require_finite_number(c0_pct, "c0_pct")
    cs = _require_finite_number(cs_pct, "cs_pct")
    dx = _require_finite_number(dx_mm, "dx_mm")
    n_steps = _require_positive_int(n_cn_steps, "n_cn_steps", min_val=10)

    if not (0.0 <= m < 1.0):
        raise ValueError(f"Aging exponent m must lie in [0.0, 1.0), got {m}")
    if dt_yr <= 0.0:
        raise ValueError(f"Exposure duration exposure_yr must be positive, got {dt_yr}")
    if xc <= 0.0:
        raise ValueError(f"Cover depth cover_mm must be positive, got {xc}")
    if d0 <= 0.0:
        raise ValueError(f"Reference diffusivity d0_m2_s must be positive, got {d0}")
    if t0_d <= 0.0:
        raise ValueError(f"Initial exposure age t0_days must be positive, got {t0_d}")
    if c0 < 0.0 or cs <= c0:
        raise ValueError(f"Chloride boundary concentrations must satisfy 0 <= c0 < cs, got c0={c0}, cs={cs}")
    if dx <= 0.0:
        raise ValueError(f"Spatial step dx_mm must be positive, got {dx}")

    t0_yr = t0_d / 365.25
    t_plat: float | None = None
    if plateau_age_yr is not None:
        t_plat = _require_finite_number(plateau_age_yr, "plateau_age_yr")
        if t_plat <= t0_yr:
            raise ValueError(f"Hydration plateau age plateau_age_yr must exceed t0_yr={t0_yr:.5f}, got {t_plat}")

    t_end = t0_yr + dt_yr
    d0_mm2_yr = d0 * 1.0e6 * SECONDS_PER_YEAR

    # Choose semi-infinite truncation length >= max(xc + 200 mm, 11 * sqrt(D_0 * dt)) so far-field error < 1e-12
    l_max_mm = max(
        600.0,
        math.ceil((xc + 200.0) / 50.0) * 50.0,
        math.ceil(11.0 * math.sqrt(d0_mm2_yr * dt_yr) / 50.0) * 50.0,
    )
    n_cells = int(round(l_max_mm / dx))
    if n_cells < 4 or abs(n_cells * dx - l_max_mm) > 1e-9:
        raise ValueError("Domain length l_max_mm must align with spatial step dx_mm")
    n_interior = n_cells - 1
    cover_idx = int(round(xc / dx))
    if abs(cover_idx * dx - xc) > 1e-9 or not (1 <= cover_idx <= n_interior):
        raise ValueError("cover_mm must align with spatial step dx_mm inside the interior grid")

    def inst_d(age_yr: float) -> float:
        eff_age = min(age_yr, t_plat) if t_plat is not None else age_yr
        return d0_mm2_yr * ((t0_yr / eff_age) ** m)

    # Build log-spaced time knots from t0_yr to t_end, with 4 Rannacher backward-Euler startup steps
    first_ratio = (t_end / t0_yr) ** (1.0 / n_steps)
    t_r_end = t0_yr * (first_ratio ** 2)
    rannacher_knots = [t0_yr + (k / 4.0) * (t_r_end - t0_yr) for k in range(5)]

    def log_knots(t_a: float, t_b: float, count: int) -> list[float]:
        ratio = t_b / t_a
        return [t_a * (ratio ** (k / count)) for k in range(1, count + 1)]

    if t_plat is not None and t_r_end < t_plat < t_end:
        n1 = max(80, n_steps // 2)
        n2 = max(80, n_steps - n1)
        cn_knots = log_knots(t_r_end, t_plat, n1) + log_knots(t_plat, t_end, n2)
    else:
        cn_knots = log_knots(t_r_end, t_end, n_steps)

    # Interior unknowns u[0..n_interior-1] correspond to nodes i = 1..n_cells-1
    u = [c0] * n_interior
    inv_dx2 = 1.0 / (dx * dx)

    t_prev = rannacher_knots[0]
    for idx, t_curr in enumerate(rannacher_knots[1:] + cn_knots):
        dt = t_curr - t_prev
        theta = 1.0 if idx < 4 else 0.5  # 4 Rannacher backward-Euler steps, then Crank-Nicolson
        d_mid = inst_d(math.sqrt(t_prev * t_curr))
        r = d_mid * dt * inv_dx2
        lower = -theta * r
        diag = 1.0 + 2.0 * theta * r
        upper = -theta * r
        one_m_theta_r = (1.0 - theta) * r

        rhs = [0.0] * n_interior
        for j in range(n_interior):
            u_left = cs if j == 0 else u[j - 1]
            u_right = c0 if j == n_interior - 1 else u[j + 1]
            rhs[j] = u[j] + one_m_theta_r * (u_left - 2.0 * u[j] + u_right)
        rhs[0] += theta * r * cs
        rhs[n_interior - 1] += theta * r * c0

        u = _solve_tridiagonal(lower, diag, upper, rhs)
        t_prev = t_curr

    c_cover_fd = u[cover_idx - 1]
    min_u = min(u)
    max_u = max(u)
    return {
        "c_cover_fd_pct": c_cover_fd,
        "min_u_pct": min_u,
        "max_u_pct": max_u,
        "l_max_mm": l_max_mm,
        "n_interior": float(n_interior),
    }


def run_checks(defect_mode: str = "none") -> dict[str, Any]:
    mode = _require_valid_defect_mode(defect_mode)
    ref_50yr = evaluate_chloride_ingress(0.30, 50.0, defect_mode=mode)
    unaged_50yr = evaluate_chloride_ingress(0.00, 50.0, defect_mode=mode)
    early_20yr = evaluate_chloride_ingress(0.30, 20.0, defect_mode=mode)
    century_100yr = evaluate_chloride_ingress(0.30, 100.0, defect_mode=mode)
    high_m_50yr = evaluate_chloride_ingress(0.50, 50.0, defect_mode=mode)
    mid_m_50yr = evaluate_chloride_ingress(0.35, 50.0, defect_mode=mode)

    # Independent finite-difference PDE cross-checks (no erfc, no tau_int)
    fd_unaged = solve_pde_rannacher_cn(0.00, 50.0)
    fd_ref = solve_pde_rannacher_cn(0.30, 50.0)
    fd_high_m = solve_pde_rannacher_cn(0.50, 50.0)
    fd_plat_50yr = solve_pde_rannacher_cn(0.30, 50.0, plateau_age_yr=DEFAULT_PLATEAU_AGE_YR)

    failures: list[str] = []

    # 1. Discrete maximum principle on independent PDE solver
    for label, fd_res in (
        ("FD m=0.00", fd_unaged),
        ("FD m=0.30", fd_ref),
        ("FD m=0.50", fd_high_m),
        ("FD plateau 25yr", fd_plat_50yr),
    ):
        if fd_res["min_u_pct"] < DEFAULT_C0_PCT - 1e-9 or fd_res["max_u_pct"] > DEFAULT_CS_PCT + 1e-9:
            failures.append(f"{label} violated maximum principle [{DEFAULT_C0_PCT}, {DEFAULT_CS_PCT}]")

    # 2. Independent PDE vs closed-form time-transformed solution
    for label, got_closed, got_fd in (
        ("m=0.00, 50 yr", unaged_50yr["exact_c_int_pct"], fd_unaged["c_cover_fd_pct"]),
        ("m=0.30, 50 yr", ref_50yr["exact_c_int_pct"], fd_ref["c_cover_fd_pct"]),
        ("m=0.50, 50 yr", high_m_50yr["exact_c_int_pct"], fd_high_m["c_cover_fd_pct"]),
        ("m=0.30 plateau 25 yr, 50 yr", ref_50yr["exact_c_plat_pct"], fd_plat_50yr["c_cover_fd_pct"]),
    ):
        if abs(got_closed - got_fd) > 6.0e-4:
            failures.append(
                f"Closed-form vs Crank-Nicolson PDE mismatch at {label}: closed={got_closed:.5f}%, fd={got_fd:.5f}%"
            )

    # 3. Physical ordering & aging-integral gap invariants
    if not (high_m_50yr["exact_c_int_pct"] < ref_50yr["exact_c_int_pct"] < unaged_50yr["exact_c_int_pct"]):
        failures.append("Cover chloride C_int(50 yr) must strictly decrease as aging exponent m increases")
    if not (early_20yr["exact_c_int_pct"] < ref_50yr["exact_c_int_pct"] < century_100yr["exact_c_int_pct"]):
        failures.append("Cover chloride C_int(m=0.30) must strictly increase from 20 yr to 50 yr to 100 yr")
    if not (ref_50yr["exact_c_plug_pct"] < DEFAULT_CREF_PCT < ref_50yr["exact_c_int_pct"]):
        failures.append("At reference (m=0.30, 50 yr), integrated C_int must exceed 0.40% while plug-in stays below")
    if abs(early_20yr["exact_c_plat_pct"] - early_20yr["exact_c_int_pct"]) > 1e-12:
        failures.append("Before plateau age 25 yr (at 20 yr exposure), plateau and unclamped concentrations must match")
    if ref_50yr["exact_c_plat_pct"] <= ref_50yr["exact_c_int_pct"]:
        failures.append("Past plateau age 25 yr (at 50 yr exposure), arresting aging must raise C_plat above C_int")

    # 4. Pinned values printed in Folio E.17 prose, readouts, and walkthrough
    for label, got, want, tol in (
        ("D_0 in mm^2/yr", ref_50yr["d0_mm2_yr"], 315.576, 1e-3),
        ("tau_int(0.30, 50 yr)", ref_50yr["exact_tau_int_mm2"], 3194.83, 5e-2),
        ("tau_plug(0.30, 50 yr)", ref_50yr["exact_tau_plug_mm2"], 2257.12, 5e-2),
        ("tau_plat(0.30, 50 yr)", ref_50yr["exact_tau_plat_mm2"], 3345.55, 5e-2),
        ("C_int(0.30, 50 yr)", ref_50yr["exact_c_int_pct"], 0.4487, 2e-4),
        ("C_plug(0.30, 50 yr)", ref_50yr["exact_c_plug_pct"], 0.3926, 2e-4),
        ("C_plat(0.30, 50 yr)", ref_50yr["exact_c_plat_pct"], 0.4558, 2e-4),
        ("dt_int*(0.30)", ref_50yr["exact_dt_int_star_yr"], 32.57, 2e-2),
        ("dt_plug*(0.30)", ref_50yr["exact_dt_plug_star_yr"], 53.26, 2e-2),
        ("time ratio(0.30)", ref_50yr["exact_time_ratio"], 1.635, 2e-3),
        ("C_int(0.00, 50 yr)", unaged_50yr["exact_c_int_pct"], 0.6338, 2e-4),
        ("dt_int*(0.00)", unaged_50yr["exact_dt_int_star_yr"], 7.48, 2e-2),
        ("C_int(0.30, 20 yr)", early_20yr["exact_c_int_pct"], 0.3401, 2e-4),
        ("C_int(0.30, 100 yr)", century_100yr["exact_c_int_pct"], 0.5182, 2e-4),
        ("C_plat(0.30, 100 yr)", century_100yr["exact_c_plat_pct"], 0.5386, 2e-4),
        ("C_int(0.35, 50 yr)", mid_m_50yr["exact_c_int_pct"], 0.4082, 2e-4),
        ("C_plug(0.35, 50 yr)", mid_m_50yr["exact_c_plug_pct"], 0.3361, 2e-4),
        ("dt_int*(0.35)", mid_m_50yr["exact_dt_int_star_yr"], 46.41, 2e-2),
        ("dt_plug*(0.35)", mid_m_50yr["exact_dt_plug_star_yr"], 88.08, 2e-2),
        ("C_int(0.50, 50 yr)", high_m_50yr["exact_c_int_pct"], 0.2788, 2e-4),
        ("C_plug(0.50, 50 yr)", high_m_50yr["exact_c_plug_pct"], 0.1661, 2e-4),
        ("dt_int*(0.50)", high_m_50yr["exact_dt_int_star_yr"], 189.72, 5e-2),
        ("dt_plug*(0.50)", high_m_50yr["exact_dt_plug_star_yr"], 729.07, 5e-2),
    ):
        if abs(got - want) > tol:
            failures.append(f"Pinned value mismatch on {label}: got {got:.5f}, expected {want}")

    # 5. Domain validation guards
    for bad_label, bad_kwargs in (
        ("negative aging m", {"aging_m": -0.05}),
        ("aging m >= 1", {"aging_m": 1.0}),
        ("zero exposure duration", {"exposure_yr": 0.0}),
        ("non-positive cover", {"cover_mm": 0.0}),
        ("cs <= c0", {"c0_pct": 0.50, "cs_pct": 0.40}),
        ("cref outside (c0, cs)", {"cref_pct": 0.85}),
        ("boolean m", {"aging_m": True}),
        ("NaN exposure", {"exposure_yr": float("nan")}),
        ("unknown defect_mode", {"defect_mode": "bad_plateau"}),
    ):
        try:
            evaluate_chloride_ingress(**bad_kwargs)
            failures.append(f"Domain guard failed to reject {bad_label}")
        except ValueError:
            pass

    for bad_fd_label, bad_fd_args, bad_fd_kwargs in (
        ("FD zero cover", (0.30, 50.0), {"cover_mm": 0.0}),
        ("FD negative cover", (0.30, 50.0), {"cover_mm": -5.0}),
        ("FD boolean m", (True, 50.0), {}),
        ("FD boolean steps", (0.30, 50.0), {"n_cn_steps": True}),
    ):
        try:
            solve_pde_rannacher_cn(*bad_fd_args, **bad_fd_kwargs)
            failures.append(f"FD domain guard failed to reject {bad_fd_label}")
        except ValueError:
            pass

    status = "FAIL" if failures else "PASS"
    return {
        "status": status,
        "folio": "E.17",
        "planted_defect": mode != "none",
        "defect_mode": mode,
        "reference_50yr": ref_50yr,
        "unaged_50yr": unaged_50yr,
        "early_20yr": early_20yr,
        "century_100yr": century_100yr,
        "high_aging_50yr": high_m_50yr,
        "fd_cross_check": {
            "unaged_50yr_fd_pct": round(fd_unaged["c_cover_fd_pct"], 5),
            "ref_50yr_fd_pct": round(fd_ref["c_cover_fd_pct"], 5),
            "high_m_50yr_fd_pct": round(fd_high_m["c_cover_fd_pct"], 5),
            "plat_50yr_fd_pct": round(fd_plat_50yr["c_cover_fd_pct"], 5),
        },
        "failures": failures,
    }


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes otherwise use a code page without these symbols
    parser = argparse.ArgumentParser(
        description="Verify Folio E.17 time-transformed Fickian chloride diffusion & independent FD-PDE parity."
    )
    parser.add_argument(
        "--planted-defect",
        nargs="?",
        const="naive-plugin",
        default="none",
        choices=("none", "naive-plugin", "ignore-aging", "bad-plateau"),
        help="Inject a planted defect into the diffusion calculation (must fail).",
    )
    args = parser.parse_args(argv)
    result = run_checks(defect_mode=args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
