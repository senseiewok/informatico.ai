#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.03: Double-skin facade buoyancy stack draft.

Checks:
1. Ideal-gas Boussinesq hydrostatic stack pressure dp = rho_0 * g * H * (dT / T_ext)
   and Bernoulli damper discharge balance v = sqrt(2 * dp / (zeta_tot * rho_0)) at the
   folio baseline (rho_0 = 1.2 kg/m^3, g = 9.81 m/s^2, H = 9.0 m, dT = 11.2 K,
   T_ext = 303.0 K, zeta_tot = 9.3, A = 0.047 m^2/m -> dp = 3.916230 Pa [3.92 Pa],
   v = 0.837755 m/s [0.84 m/s], Q_m = 141.75 m^3/h*m [142 m^3/h*m]), plus exact
   mass-flux identity rho_0 * A * v == A * sqrt(2 * rho_0 * dp / zeta_tot) to < 1e-12
   and zero-buoyancy boundary (dT = 0 -> dp = 0, v = 0, Q_m = 0).
2. Independent discrete vertical hydrostatic column integration over N = 1,000 height
   slices comparing the Boussinesq linearisation (rho_0 * dT / T_ext) against exact
   ideal-gas density difference rho_0 - rho_0 * T_ext / (T_ext + dT) = rho_0 * dT /
   (T_ext + dT), confirming Boussinesq matches closed-form dp to < 1e-12 and bounds the
   exact ideal-gas stack pressure from above by factor (T_ext + dT) / T_ext (+3.696% at
   dT = 11.2 K, T_ext = 303 K; exact ideal-gas pressure is 3.565% lower at 3.7766 Pa).
3. Separate 4.5 m / 8 K / T_0 = 293.15 K / C_d = 0.65 / A = 0.36 m^2 thermosiphon
   worked example (v_ideal = 1.55 m/s, Q = 0.363 m^3/s, 24.21 ACH in 54 m^3 and
   6.41 ACH in 204 m^3).
4. Browser Deep Lab slider parity (solvers.mjs) and Layer 1 solar-chimney playground
   parity (playgrounds-architecture.mjs), plus -O-safe --planted-defect failure
   traveling through the core stack-draft and velocity equations.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
from typing import Any

RHO_0_KG_M3 = 1.2
G_M_S2 = 9.81
H_REF_M = 9.0
DT_REF_K = 11.2
T_EXT_K = 303.0
ZETA_TOT = 9.3
FREE_AREA_M2_PER_M = 0.047

WORKED_H_M = 4.5
WORKED_DT_K = 8.0
WORKED_T0_K = 293.15
WORKED_CD = 0.65
WORKED_AREA_M2 = 0.36
WORKED_VOL_SMALL_M3 = 54.0
WORKED_VOL_LARGE_M3 = 204.0
ACH_WORKED_REF = 24.21

H_MIN_M = 3.5
H_MAX_M = 18.0
DT_MIN_K = 2.0
DT_MAX_K = 20.0
SUN_REF_W_M2 = 650.0
PLAYGROUND_MIN_SUN_W_M2 = 50.0
PLAYGROUND_MAX_SUN_W_M2 = 1000.0
PLAYGROUND_STEP_SUN_W_M2 = 50.0
PLAYGROUND_DEFAULT_SUN_W_M2 = SUN_REF_W_M2
CLOSED_VENT_WARM_FACTOR = 1.65


def _require_finite_real(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return out


def _require_positive(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _require_nonnegative(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if out < 0.0:
        raise ValueError(f"{name} must be non-negative (>= 0), got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero rounding."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _js_round(val: float) -> int:
    """Match Math.round(x) for non-negative finite reals."""
    return int(math.floor(val + 0.5))


def reference_velocity_m_s() -> float:
    """Unrounded baseline cavity speed at H = 9.0 m, dT = 11.2 K, T_ext = 303 K, zeta_tot = 9.3."""
    return math.sqrt((2.0 * G_M_S2 * H_REF_M * DT_REF_K) / (ZETA_TOT * T_EXT_K))


def evaluate_stack_draft_physical(
    stack_height_m: float = H_REF_M,
    delta_t_k: float = DT_REF_K,
    t_ext_k: float = T_EXT_K,
    rho_0_kg_m3: float = RHO_0_KG_M3,
    zeta_tot: float = ZETA_TOT,
    free_area_m2_per_m: float = FREE_AREA_M2_PER_M,
    g_m_s2: float = G_M_S2,
    *,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Compute Boussinesq hydrostatic stack draft, Bernoulli cavity velocity, and mass flux."""
    h_m = _require_nonnegative(stack_height_m, "stack_height_m")
    dt_k = _require_nonnegative(delta_t_k, "delta_t_k")
    te_k = _require_positive(t_ext_k, "t_ext_k")
    rho = _require_positive(rho_0_kg_m3, "rho_0_kg_m3")
    zeta = _require_positive(zeta_tot, "zeta_tot")
    area_m = _require_positive(free_area_m2_per_m, "free_area_m2_per_m")
    grav = _require_positive(g_m_s2, "g_m_s2")

    dp_pa = rho * grav * h_m * (dt_k / te_k)
    # Planted defect: dropping damper loss coefficient zeta_tot from the Bernoulli discharge denominator.
    denom = rho if planted_defect else (zeta * rho)
    vel_m_s = math.sqrt((2.0 * dp_pa) / denom) if dp_pa > 0.0 else 0.0
    m_dot_kg_s_m = rho * area_m * vel_m_s
    m_dot_radical_kg_s_m = area_m * math.sqrt((2.0 * rho * dp_pa) / zeta) if dp_pa > 0.0 else 0.0
    flow_m3_h_per_m = area_m * vel_m_s * 3600.0
    return {
        "dp_unrounded_pa": dp_pa,
        "dp_pa": float(_js_to_fixed(dp_pa, 2)),
        "velocity_unrounded_m_s": vel_m_s,
        "velocity_m_s": float(_js_to_fixed(vel_m_s, 2)),
        "m_dot_kg_s_m": m_dot_kg_s_m,
        "m_dot_radical_kg_s_m": m_dot_radical_kg_s_m,
        "flow_unrounded_m3_h_m": flow_m3_h_per_m,
        "flow_m3_h_m": round(flow_m3_h_per_m, 1),
        "flow_rounded_int_m3_h_m": float(_js_round(flow_m3_h_per_m)),
    }


def integrate_hydrostatic_column(
    stack_height_m: float = H_REF_M,
    delta_t_k: float = DT_REF_K,
    t_ext_k: float = T_EXT_K,
    rho_0_kg_m3: float = RHO_0_KG_M3,
    g_m_s2: float = G_M_S2,
    slices: int = 1000,
) -> dict[str, float]:
    """Independent discrete vertical column integration: Boussinesq vs exact ideal-gas density."""
    h_m = _require_positive(stack_height_m, "stack_height_m")
    dt_k = _require_nonnegative(delta_t_k, "delta_t_k")
    te_k = _require_positive(t_ext_k, "t_ext_k")
    rho = _require_positive(rho_0_kg_m3, "rho_0_kg_m3")
    grav = _require_positive(g_m_s2, "g_m_s2")
    if isinstance(slices, bool) or not isinstance(slices, int) or slices < 10:
        raise ValueError(f"slices must be an integer >= 10, got {slices!r}")

    dz = h_m / float(slices)
    dp_boussinesq = 0.0
    dp_ideal_gas = 0.0
    rho_cav_ideal = rho * (te_k / (te_k + dt_k))
    drho_boussinesq = rho * (dt_k / te_k)
    drho_ideal = rho - rho_cav_ideal
    for _ in range(slices):
        dp_boussinesq += drho_boussinesq * grav * dz
        dp_ideal_gas += drho_ideal * grav * dz

    rel_gap = (dp_boussinesq - dp_ideal_gas) / dp_boussinesq if dp_boussinesq > 0.0 else 0.0
    return {
        "slices": float(slices),
        "dp_boussinesq_pa": dp_boussinesq,
        "dp_ideal_gas_pa": dp_ideal_gas,
        "boussinesq_over_ideal_ratio": (dp_boussinesq / dp_ideal_gas) if dp_ideal_gas > 0.0 else 1.0,
        "relative_overestimate": rel_gap,
    }


def evaluate_thermosiphon_worked_example(
    chimney_height_m: float = WORKED_H_M,
    delta_t_k: float = WORKED_DT_K,
    t_0_k: float = WORKED_T0_K,
    cd: float = WORKED_CD,
    opening_area_m2: float = WORKED_AREA_M2,
    room_volume_m3: float = WORKED_VOL_SMALL_M3,
    g_m_s2: float = G_M_S2,
) -> dict[str, float]:
    """Separate 4.5 m / 8 K / 293.15 K worked example referenced in Act II and Plate A.03-A."""
    h_m = _require_positive(chimney_height_m, "chimney_height_m")
    dt_k = _require_nonnegative(delta_t_k, "delta_t_k")
    t0_k = _require_positive(t_0_k, "t_0_k")
    c_d = _require_positive(cd, "cd")
    if c_d > 1.0:
        raise ValueError(f"cd must lie in (0, 1], got {c_d}")
    area = _require_positive(opening_area_m2, "opening_area_m2")
    vol = _require_positive(room_volume_m3, "room_volume_m3")
    grav = _require_positive(g_m_s2, "g_m_s2")

    v_ideal = math.sqrt(2.0 * grav * h_m * (dt_k / t0_k))
    q_m3_s = (c_d * area) * v_ideal
    ach_hr = (q_m3_s * 3600.0) / vol
    return {
        "v_ideal_m_s": float(_js_to_fixed(v_ideal, 2)),
        "q_unrounded_m3_s": q_m3_s,
        "q_m3_s": float(_js_to_fixed(q_m3_s, 3)),
        "ach_unrounded_hr": ach_hr,
        "ach_hr": float(_js_to_fixed(ach_hr, 2)),
    }


def evaluate_a03_browser_slider(
    stack_height_m: float = H_REF_M,
    delta_t_k: float = DT_REF_K,
    *,
    lang: str = "en",
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/solvers.mjs a03 Deep Lab physical stack-draft calculation."""
    h_m = _require_nonnegative(stack_height_m, "stack_height_m")
    dt_k = _require_nonnegative(delta_t_k, "delta_t_k")
    is_es = str(lang).lower().startswith("es")
    phys = evaluate_stack_draft_physical(
        stack_height_m=h_m,
        delta_t_k=dt_k,
        planted_defect=planted_defect,
    )
    v_ref = reference_velocity_m_s()
    dp = phys["dp_unrounded_pa"]
    vel = phys["velocity_unrounded_m_s"]
    flow = int(phys["flow_rounded_int_m3_h_m"])
    ach = ACH_WORKED_REF * (vel / v_ref) if v_ref > 0.0 else 0.0
    h_fixed = _js_to_fixed(h_m, 1)
    ach_fixed = _js_to_fixed(ach, 2)
    return {
        "h_label": f"{h_fixed} m",
        "dt_label": f"{_js_to_fixed(dt_k, 1)} K",
        "inline_h": f"H = {h_fixed} m",
        "aria_h": (
            f"Altura de cavidad de doble piel H = {h_fixed} m"
            if is_es
            else f"Double-Skin Cavity Stack Height H = {h_fixed} m"
        ),
        "dp_pa": dp,
        "vel_m_s": vel,
        "flow_m3_h_m": flow,
        "ach_hr": ach,
        "r0": f"{_js_to_fixed(dp, 2)} Pa",
        "r1": f"{_js_to_fixed(vel, 2)} m/s ({flow} m³/h·m)",
        "r2": (
            "0.11 (supuesto; método EN ISO 52022-3)"
            if is_es
            else "0.11 (assumed; EN ISO 52022-3 method)"
        ),
        "r3": (
            f"{ach_fixed} ACH · 285 EML (ilustrativo)"
            if is_es
            else f"{ach_fixed} ACH · 285 EML (illustrative)"
        ),
    }


def evaluate_a03_playground(
    sun_w_m2: float = PLAYGROUND_DEFAULT_SUN_W_M2,
    bottom_open: bool = True,
    top_open: bool = True,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/playgrounds-architecture.mjs a03 computeFlow()."""
    sun = _require_nonnegative(sun_w_m2, "sun_w_m2")
    if not isinstance(bottom_open, bool):
        raise ValueError(f"bottom_open must be a bool, got {bottom_open!r}")
    if not isinstance(top_open, bool):
        raise ValueError(f"top_open must be a bool, got {top_open!r}")
    both_open = bool(bottom_open and top_open)
    # Planted defect also poisons the open-vent irradiance proportionality back to the unlinked 14.2 K/kW slope.
    base_dt = (sun / 1000.0) * 14.2 if planted_defect else (DT_REF_K * (sun / SUN_REF_W_M2))
    dt_k = base_dt if both_open else base_dt * CLOSED_VENT_WARM_FACTOR
    if not both_open:
        return {
            "both_open": False,
            "dT": dt_k,
            "dp": 0.0,
            "vel": 0.0,
            "ach": 0.0,
        }
    phys = evaluate_stack_draft_physical(
        stack_height_m=H_REF_M,
        delta_t_k=dt_k,
        planted_defect=planted_defect,
    )
    v_ref = reference_velocity_m_s()
    vel = phys["velocity_unrounded_m_s"]
    ach = ACH_WORKED_REF * (vel / v_ref) if v_ref > 0.0 else 0.0
    return {
        "both_open": True,
        "dT": dt_k,
        "dp": phys["dp_unrounded_pa"],
        "vel": vel,
        "ach": ach,
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    # 1. Baseline physical stack draft, Bernoulli balance, and mass-flux identity
    phys = evaluate_stack_draft_physical(planted_defect=planted_defect)
    expected_dp = RHO_0_KG_M3 * G_M_S2 * H_REF_M * (DT_REF_K / T_EXT_K)
    expected_vel = reference_velocity_m_s()
    if phys["dp_pa"] != 3.92 or abs(phys["dp_unrounded_pa"] - expected_dp) > 1e-12:
        errs.append(f"baseline stack draft mismatch: {phys['dp_unrounded_pa']:.6f} Pa")
    if phys["velocity_m_s"] != 0.84 or abs(phys["velocity_unrounded_m_s"] - expected_vel) > 1e-12:
        errs.append(f"baseline cavity velocity mismatch: {phys['velocity_unrounded_m_s']:.6f} m/s")
    if abs(phys["m_dot_kg_s_m"] - phys["m_dot_radical_kg_s_m"]) > 1e-12:
        errs.append(
            f"mass flux identity failed: rho*A*v={phys['m_dot_kg_s_m']:.8f} vs "
            f"A*sqrt(2*rho*dp/zeta)={phys['m_dot_radical_kg_s_m']:.8f}"
        )
    if int(phys["flow_rounded_int_m3_h_m"]) != 142:
        errs.append(f"baseline hourly flow mismatch: got {phys['flow_rounded_int_m3_h_m']} m^3/h*m")

    # Scaling laws: dp linear in H, v proportional to sqrt(H * dT)
    p_h6 = evaluate_stack_draft_physical(stack_height_m=6.0, planted_defect=planted_defect)
    p_h12 = evaluate_stack_draft_physical(stack_height_m=12.0, planted_defect=planted_defect)
    p_4x = evaluate_stack_draft_physical(stack_height_m=18.0, delta_t_k=22.4, planted_defect=planted_defect)
    if abs(p_h12["dp_unrounded_pa"] / p_h6["dp_unrounded_pa"] - 2.0) > 1e-12:
        errs.append("stack draft failed linearity in height H")
    if abs(p_4x["velocity_unrounded_m_s"] / phys["velocity_unrounded_m_s"] - 2.0) > 1e-12:
        errs.append("cavity speed failed sqrt(H * dT) scaling")

    # Zero-buoyancy boundary (no artificial velocity floor at dT = 0 or H = 0)
    z_dt = evaluate_a03_browser_slider(H_REF_M, 0.0, planted_defect=planted_defect)
    z_h = evaluate_a03_browser_slider(0.0, DT_REF_K, planted_defect=planted_defect)
    for label, row in (("dT=0", z_dt), ("H=0", z_h)):
        if row["r0"] != "0.00 Pa" or row["r1"] != "0.00 m/s (0 m³/h·m)" or row["r3"] != "0.00 ACH · 285 EML (illustrative)":
            errs.append(f"zero-buoyancy boundary failed at {label}: {row}")

    # 2. Independent discrete vertical hydrostatic column integration (Boussinesq vs ideal gas)
    col = integrate_hydrostatic_column(H_REF_M, DT_REF_K, T_EXT_K, RHO_0_KG_M3, G_M_S2, slices=1000)
    if abs(col["dp_boussinesq_pa"] - phys["dp_unrounded_pa"]) > 1e-12:
        errs.append(f"column integral Boussinesq mismatch: {col['dp_boussinesq_pa']:.8f} vs {phys['dp_unrounded_pa']:.8f}")
    expected_ideal = RHO_0_KG_M3 * G_M_S2 * H_REF_M * (DT_REF_K / (T_EXT_K + DT_REF_K))
    if abs(col["dp_ideal_gas_pa"] - expected_ideal) > 1e-12:
        errs.append(f"column integral ideal-gas mismatch: {col['dp_ideal_gas_pa']:.8f} vs {expected_ideal:.8f}")
    if not (col["dp_ideal_gas_pa"] < col["dp_boussinesq_pa"]):
        errs.append("Boussinesq approximation failed to bound exact ideal-gas stack pressure from above")

    # 3. Separate 4.5 m / 8 K / 293.15 K worked example (54 m^3 and 204 m^3)
    w54 = evaluate_thermosiphon_worked_example(room_volume_m3=WORKED_VOL_SMALL_M3)
    w204 = evaluate_thermosiphon_worked_example(room_volume_m3=WORKED_VOL_LARGE_M3)
    if w54["v_ideal_m_s"] != 1.55 or w54["q_m3_s"] != 0.363 or w54["ach_hr"] != 24.21:
        errs.append(f"4.5 m / 54 m^3 worked example mismatch: {w54}")
    if abs(w204["ach_hr"] - 6.41) > 1e-9:
        errs.append(f"4.5 m / 204 m^3 worked example mismatch: {w204}")

    # 4. Browser Deep Lab baseline readouts (EN + es-MX) & Layer 1 playground state checks
    b0 = evaluate_a03_browser_slider(H_REF_M, DT_REF_K, lang="en", planted_defect=planted_defect)
    b0_es = evaluate_a03_browser_slider(H_REF_M, DT_REF_K, lang="es-MX", planted_defect=planted_defect)
    if (
        b0["r0"] != "3.92 Pa"
        or b0["r1"] != "0.84 m/s (142 m³/h·m)"
        or b0["r2"] != "0.11 (assumed; EN ISO 52022-3 method)"
        or b0["r3"] != "24.21 ACH · 285 EML (illustrative)"
        or b0_es["r2"] != "0.11 (supuesto; método EN ISO 52022-3)"
        or b0_es["r3"] != "24.21 ACH · 285 EML (ilustrativo)"
    ):
        errs.append(f"browser Deep Lab baseline readout mismatch: en={b0}, es={b0_es}")

    if not (PLAYGROUND_MIN_SUN_W_M2 <= PLAYGROUND_DEFAULT_SUN_W_M2 <= PLAYGROUND_MAX_SUN_W_M2):
        errs.append(
            f"playground default sun {PLAYGROUND_DEFAULT_SUN_W_M2} outside "
            f"[{PLAYGROUND_MIN_SUN_W_M2}, {PLAYGROUND_MAX_SUN_W_M2}]"
        )
    if (PLAYGROUND_MAX_SUN_W_M2 - PLAYGROUND_MIN_SUN_W_M2) % PLAYGROUND_STEP_SUN_W_M2 != 0.0:
        errs.append(
            f"playground max sun {PLAYGROUND_MAX_SUN_W_M2} W/m^2 is off step {PLAYGROUND_STEP_SUN_W_M2}"
        )
    if (PLAYGROUND_DEFAULT_SUN_W_M2 - PLAYGROUND_MIN_SUN_W_M2) % PLAYGROUND_STEP_SUN_W_M2 != 0.0:
        errs.append(
            f"playground default sun {PLAYGROUND_DEFAULT_SUN_W_M2} W/m^2 is off step {PLAYGROUND_STEP_SUN_W_M2}"
        )
    pg_open = evaluate_a03_playground(PLAYGROUND_DEFAULT_SUN_W_M2, True, True, planted_defect=planted_defect)
    pg_half = evaluate_a03_playground(0.5 * SUN_REF_W_M2, True, True, planted_defect=planted_defect)
    pg_max = evaluate_a03_playground(PLAYGROUND_MAX_SUN_W_M2, True, True, planted_defect=planted_defect)
    pg_shut_bot = evaluate_a03_playground(PLAYGROUND_DEFAULT_SUN_W_M2, False, True, planted_defect=planted_defect)
    pg_shut_top = evaluate_a03_playground(PLAYGROUND_DEFAULT_SUN_W_M2, True, False, planted_defect=planted_defect)
    pg_dark = evaluate_a03_playground(0.0, True, True, planted_defect=planted_defect)
    if abs(pg_open["dT"] - DT_REF_K) > 1e-12:
        errs.append(f"playground 650 W/m^2 cavity rise mismatch: got {pg_open['dT']:.6f} K, expected {DT_REF_K} K")
    if float(_js_to_fixed(pg_open["dp"], 2)) != 3.92 or float(_js_to_fixed(pg_open["vel"], 2)) != 0.84:
        errs.append(f"playground 650 W/m^2 stack baseline mismatch: dp={pg_open['dp']}, vel={pg_open['vel']}")
    if abs(pg_open["ach"] - ACH_WORKED_REF) > 1e-12:
        errs.append(f"playground 650 W/m^2 ACH baseline mismatch: got {pg_open['ach']:.6f}")
    if abs(pg_half["dT"] - 0.5 * DT_REF_K) > 1e-12:
        errs.append(f"playground irradiance linearity failed at 325 W/m^2: got {pg_half['dT']:.6f} K")
    if abs(pg_max["dT"] - DT_REF_K * (PLAYGROUND_MAX_SUN_W_M2 / SUN_REF_W_M2)) > 1e-12:
        errs.append(f"playground max-sun proportionality failed at {PLAYGROUND_MAX_SUN_W_M2} W/m^2: got {pg_max['dT']:.6f} K")
    if abs(pg_open["vel"] - math.sqrt((2.0 * pg_open["dp"]) / (ZETA_TOT * RHO_0_KG_M3))) > 1e-12:
        errs.append("playground open-vent velocity diverged from physical Bernoulli formula")
    for shut_lbl, pg_shut in (("bottom-shut", pg_shut_bot), ("top-shut", pg_shut_top)):
        if (
            pg_shut["dp"] != 0.0
            or pg_shut["vel"] != 0.0
            or pg_shut["ach"] != 0.0
            or abs(pg_shut["dT"] - CLOSED_VENT_WARM_FACTOR * pg_open["dT"]) > 1e-12
        ):
            errs.append(f"playground closed-vent stagnation failed ({shut_lbl}): {pg_shut}")
    if pg_dark["dp"] != 0.0 or pg_dark["vel"] != 0.0 or pg_dark["ach"] != 0.0:
        errs.append(f"playground zero-sun boundary failed: {pg_dark}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.03",
        "model_scope": "explanatory_double_skin_stack_draft_model_not_for_design",
        "default_summary": {
            "stack_height_m": H_REF_M,
            "delta_t_k": DT_REF_K,
            "t_ext_k": T_EXT_K,
            "rho_0_kg_m3": RHO_0_KG_M3,
            "zeta_tot": ZETA_TOT,
            "free_area_m2_per_m": FREE_AREA_M2_PER_M,
            "dp_boussinesq_pa": round(phys["dp_unrounded_pa"], 6),
            "dp_ideal_gas_pa": round(col["dp_ideal_gas_pa"], 6),
            "boussinesq_relative_overestimate": round(col["relative_overestimate"], 6),
            "velocity_m_s": round(phys["velocity_unrounded_m_s"], 6),
            "flow_m3_h_per_m": int(phys["flow_rounded_int_m3_h_m"]),
            "worked_example_54m3_ach": w54["ach_hr"],
            "worked_example_204m3_ach": w204["ach_hr"],
            "playground_default_sun_w_m2": PLAYGROUND_DEFAULT_SUN_W_M2,
            "playground_default_dt_k": round(pg_open["dT"], 4),
            "playground_default_ach": round(pg_open["ach"], 3),
        },
        "failures": errs,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--planted-defect", action="count", default=0)
    rep = run_verification(planted_defect=bool(ap.parse_args(argv).planted_defect))
    print(json.dumps(rep, ensure_ascii=False))
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
