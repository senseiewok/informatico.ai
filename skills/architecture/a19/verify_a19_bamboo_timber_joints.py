#!/usr/bin/env python3
"""Verifier for Folio A.19: ductile woven/dowel bamboo-timber wind frames vs. brittle culm splitting.

An explanation of a simplified single-bay portal model with assumed constants, not a structural,
shelter, or wind-engineering design method; none of its numbers may be used on a real structure.
Standard library only. It checks that:

1. Method A (closed-form piecewise bilinear equilibrium of a 4-corner eave-and-sill braced portal bay
   plus closed-form kinematic-hardening hysteresis area) agrees with Method B (an independent 4,000-step
   return-mapping cyclic path integral over the stabilized closed loop +theta -> -theta -> +theta after
   initial quarter-cycle loading 0 -> +theta);
2. the two-sided capacity window at default storm gust v_g = 42 m/s separates under-tightened slack
   lashing (M_y = 0.50 kN*m: unsplit, but drift 50.62 mrad > 50.00 mrad), tuned woven/dowel fuse
   (M_y = 1.15 kN*m: unsplit, M_j = 1.309 kN*m <= 1.600 kN*m, drift 31.64 mrad <= 50.00 mrad,
   Jacobsen xi_eq = 24.85%), and over-stiff rigid unbanded bolt (M_y = 2.20 kN*m > M_split = 1.60 kN*m:
   longitudinal culm split before fastener yield, post-split drift 68.00 mrad);
3. bay-level Jacobsen damping xi_eq exhibits its non-monotonic interior peak as quadratic frame strain
   energy 2*K_f*theta^2 overtakes linear joint loop growth at high drift;
4. every pinned number printed in Folio A.19 holds within tolerance, invalid inputs raise ValueError,
   and every planted defect causes the run to FAIL.
"""
from __future__ import annotations

import argparse
import json
import math

# Assumed single-bay model parameters (explanatory constants, not measurements or code values)
EAVE_HEIGHT_M = 2.60
BAY_SPAN_M = 3.60
BAY_SPACING_M = 2.00
EAVE_TRIBUTARY_AREA_M2 = 0.5 * EAVE_HEIGHT_M * BAY_SPACING_M  # 2.60 m^2 (upper half of wall panel to eave)
AIR_DENSITY_KG_M3 = 1.225
NET_PRESSURE_CP = 1.15
CORNER_COUNT = 4

FRAME_CORNER_K_KNM_RAD = 25.0     # continuous elastic post/beam rotational stiffness per corner (kN*m/rad)
JOINT_INITIAL_K_KNM_RAD = 120.0   # knee-brace joint initial rotational stiffness per corner (kN*m/rad)
HARDENING_ALPHA = 0.06            # post-yield kinematic strain-hardening ratio
CULM_SPLIT_MOMENT_KNM = 1.60      # hollow-culm perpendicular-to-fiber splitting limit (kN*m)
RESIDUAL_FRICTION_RATIO = 0.25    # post-split residual clamping friction M_res / M_split
DRIFT_LIMIT_RAD = 0.050           # shelter sway drift ceiling (50.0 mrad = H/20 = 130.0 mm)
BASE_DAMPING_XI0 = 0.020          # bare elastic timber/bamboo frame damping ratio (2.0%)

DEFECTS = (
    "none",
    "bypass-split",
    "omit-hardening-factor",
    "unstabilized-loop",
    "omit-frame-strain-energy",
)


def _real(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite real number")
    return float(value)


def _domain(gust_mps: float, yield_knm: float) -> tuple[float, float]:
    vg = _real("gust_mps", gust_mps)
    my = _real("yield_knm", yield_knm)
    if not (5.0 <= vg <= 85.0):
        raise ValueError("gust_mps must lie within [5.0, 85.0] m/s")
    if not (0.20 <= my <= 4.00):
        raise ValueError("yield_knm must lie within [0.20, 4.00] kN*m")
    return vg, my


def evaluate(gust_mps: float = 42.0, yield_knm: float = 1.15, *, defect: str = "none") -> dict:
    """Method A: closed-form 4-corner portal bay equilibrium and symmetric-cycle Jacobsen damping."""
    if defect not in DEFECTS:
        raise ValueError(f"defect must be one of {DEFECTS}")
    vg, my = _domain(gust_mps, yield_knm)

    q_pa = 0.5 * AIR_DENSITY_KG_M3 * vg * vg
    f_eave_kn = (NET_PRESSURE_CP * q_pa * EAVE_TRIBUTARY_AREA_M2) / 1000.0
    m_tot_knm = f_eave_kn * EAVE_HEIGHT_M
    m_corner_knm = m_tot_knm / CORNER_COUNT

    kf = FRAME_CORNER_K_KNM_RAD
    kj = JOINT_INITIAL_K_KNM_RAD
    alpha = HARDENING_ALPHA
    m_split = CULM_SPLIT_MOMENT_KNM
    m_res = RESIDUAL_FRICTION_RATIO * m_split

    theta_y = my / kj
    theta_el = m_corner_knm / (kf + kj)
    mj_el = kj * theta_el

    split = False
    split_mode = "none"
    yielded = False

    if defect != "bypass-split" and my >= m_split and mj_el >= m_split:
        # Fastener is stiffer/stronger than the hollow culm wall: brittle split before any fastener yield
        split = True
        split_mode = "pre_yield_brittle_split"
    elif mj_el <= my:
        theta = theta_el
        mj = mj_el
    else:
        yielded = True
        k_post = kf + alpha * kj
        theta_duct = (m_corner_knm - my * (1.0 - alpha)) / k_post
        mj_duct = my + alpha * kj * (theta_duct - theta_y)
        if defect != "bypass-split" and mj_duct >= m_split:
            split = True
            split_mode = "post_yield_hardening_split"
        else:
            theta = theta_duct
            mj = mj_duct

    if split:
        mj = m_res
        theta = max(0.0, (m_corner_knm - m_res) / kf)
        yielded = False
        ed_bay_j = 0.0
        es_bay_j = 0.5 * m_tot_knm * theta * 1000.0
        xi_eq = BASE_DAMPING_XI0
    else:
        hard_factor = 1.0 if defect == "omit-hardening-factor" else (1.0 - alpha)
        plastic_rot = max(0.0, theta - theta_y)
        ed_joint_knm = 4.0 * my * hard_factor * plastic_rot
        ed_bay_j = CORNER_COUNT * ed_joint_knm * 1000.0
        if defect == "omit-frame-strain-energy":
            es_bay_j = CORNER_COUNT * (0.5 * mj * theta) * 1000.0
        else:
            es_bay_j = 0.5 * m_tot_knm * theta * 1000.0
        xi_eq = BASE_DAMPING_XI0 + (ed_bay_j / (4.0 * math.pi * es_bay_j) if es_bay_j > 0.0 else 0.0)

    mf_knm = kf * theta
    eq_residual_knm = abs(CORNER_COUNT * (mf_knm + mj) - m_tot_knm)
    within_split = not split
    within_drift = theta <= DRIFT_LIMIT_RAD
    sway_mm = theta * EAVE_HEIGHT_M * 1000.0
    theta_mrad = theta * 1000.0

    # Critical wind speed where an elastic unyielding bolt hits M_split
    m_corner_at_split = m_split * (kf + kj) / kj
    f_at_split_n = (CORNER_COUNT * m_corner_at_split / EAVE_HEIGHT_M) * 1000.0
    v_split_rigid_mps = math.sqrt(
        (2.0 * f_at_split_n) / (AIR_DENSITY_KG_M3 * NET_PRESSURE_CP * EAVE_TRIBUTARY_AREA_M2)
    )

    if split:
        regime = "brittle_culm_split"
    elif not within_drift:
        regime = "excessive_sway"
    elif yielded:
        regime = "ductile_fuse_active"
    else:
        regime = "elastic_unyielded"

    return {
        "gust_mps": vg,
        "yield_knm": my,
        "q_pa": q_pa,
        "f_eave_kn": f_eave_kn,
        "m_tot_knm": m_tot_knm,
        "m_corner_knm": m_corner_knm,
        "theta_rad": theta,
        "theta_mrad": theta_mrad,
        "theta_y_mrad": theta_y * 1000.0,
        "ductility_mu": (theta / theta_y) if (not split and theta_y > 0) else 0.0,
        "sway_mm": sway_mm,
        "mj_knm": mj,
        "mf_knm": mf_knm,
        "split": split,
        "split_mode": split_mode,
        "yielded": yielded,
        "within_split": within_split,
        "within_drift": within_drift,
        "within_window": within_split and within_drift,
        "ed_bay_j": ed_bay_j,
        "es_bay_j": es_bay_j,
        "xi_eq": xi_eq,
        "xi_eq_pct": xi_eq * 100.0,
        "eq_residual_knm": eq_residual_knm,
        "v_split_rigid_mps": v_split_rigid_mps,
        "regime": regime,
    }


def return_mapping_loop_energy_j(
    theta_amp: float,
    yield_knm: float,
    *,
    steps_per_half: int = 2000,
    defect: str = "none",
) -> dict[str, float]:
    """Method B: independent kinematic-hardening return-mapping path integral (no parallelogram formula).

    Models each corner joint as a linear spring K_1 = (1 - alpha) * K_j in series with a rigid-plastic
    Coulomb slider of threshold M_slider = (1 - alpha) * M_y, in parallel with a linear hardening spring
    K_2 = alpha * K_j and the frame post spring K_f. Integrates M_bay * d(theta) by the trapezoidal rule.
    """
    th_max = _real("theta_amp", theta_amp)
    my = _real("yield_knm", yield_knm)
    if th_max < 0.0:
        raise ValueError("theta_amp must be non-negative")
    kf = FRAME_CORNER_K_KNM_RAD
    kj = JOINT_INITIAL_K_KNM_RAD
    alpha = HARDENING_ALPHA
    k1 = (1.0 - alpha) * kj
    k2 = alpha * kj
    m_slide = (1.0 - alpha) * my

    theta_p = 0.0

    def step_to(th_next: float) -> float:
        nonlocal theta_p
        trial = k1 * (th_next - theta_p)
        if abs(trial) <= m_slide:
            m1 = trial
        else:
            m1 = math.copysign(m_slide, trial)
            theta_p = th_next - m1 / k1
        mj_now = m1 + k2 * th_next
        return CORNER_COUNT * (kf * th_next + mj_now)

    # Quarter-cycle loading 0 -> +th_max to establish plastic slip state
    n_q = max(100, steps_per_half // 2)
    virgin_work_knm = 0.0
    th_prev = 0.0
    m_prev = step_to(0.0)
    for i in range(1, n_q + 1):
        th_cur = th_max * (i / n_q)
        m_cur = step_to(th_cur)
        virgin_work_knm += 0.5 * (m_prev + m_cur) * (th_cur - th_prev)
        th_prev, m_prev = th_cur, m_cur
    peak_m_tot_knm = m_prev

    # Stabilized closed cycle: +th_max -> -th_max -> +th_max
    loop_work_knm = virgin_work_knm if defect == "unstabilized-loop" else 0.0
    for target_start, target_end in ((th_max, -th_max), (-th_max, th_max)):
        for i in range(1, steps_per_half + 1):
            frac = i / steps_per_half
            th_cur = target_start + (target_end - target_start) * frac
            m_cur = step_to(th_cur)
            loop_work_knm += 0.5 * (m_prev + m_cur) * (th_cur - th_prev)
            th_prev, m_prev = th_cur, m_cur

    return {
        "peak_m_tot_knm": peak_m_tot_knm,
        "ed_bay_j": loop_work_knm * 1000.0,
    }


def fuse_window_at_gust(gust_mps: float = 42.0) -> dict[str, float | bool]:
    """Half-open [M_{y,min}, M_{y,max}) window within [0.20, 4.00] kN*m at a given wind gust speed."""
    r_probe = evaluate(gust_mps, 1.15)
    m_c = r_probe["m_corner_knm"]
    kf = FRAME_CORNER_K_KNM_RAD
    kj = JOINT_INITIAL_K_KNM_RAD
    alpha = HARDENING_ALPHA
    mj_el = kj * m_c / (kf + kj)

    # Sway floor: (m_c - M_y*(1 - alpha)) / (kf + alpha*kj) <= DRIFT_LIMIT_RAD
    raw_my_min = (m_c - DRIFT_LIMIT_RAD * (kf + alpha * kj)) / (1.0 - alpha)
    my_min = max(0.20, raw_my_min + 1e-12)

    if mj_el < CULM_SPLIT_MOMENT_KNM:
        upper_open = False
        my_max_sup = 4.00
        my_max = 4.00
    else:
        upper_open = True
        my_max_hard = ((CULM_SPLIT_MOMENT_KNM * (kf + alpha * kj)) - alpha * kj * m_c) / (kf * (1.0 - alpha))
        my_max_sup = min(CULM_SPLIT_MOMENT_KNM, my_max_hard)
        my_max = my_max_sup - 1e-6

    elastic_drift_ok = (m_c / (kf + kj)) <= DRIFT_LIMIT_RAD
    nonempty = elastic_drift_ok and (my_min <= my_max)
    return {
        "my_min_knm": my_min,
        "my_max_knm": my_max,
        "my_max_sup_knm": my_max_sup,
        "upper_open": upper_open,
        "nonempty": nonempty,
    }


PINS = (
    ("default q_pa (42 m/s)", lambda: evaluate(42.0, 1.15)["q_pa"], 1080.45, 1e-2),
    ("default f_eave_kn (42 m/s)", lambda: evaluate(42.0, 1.15)["f_eave_kn"], 3.2305, 1e-3),
    ("default m_tot_knm (42 m/s)", lambda: evaluate(42.0, 1.15)["m_tot_knm"], 8.3994, 1e-3),
    ("default m_corner_knm (42 m/s)", lambda: evaluate(42.0, 1.15)["m_corner_knm"], 2.0999, 1e-3),
    ("default theta_mrad (42, 1.15)", lambda: evaluate(42.0, 1.15)["theta_mrad"], 31.64, 2e-2),
    ("default sway_mm (42, 1.15)", lambda: evaluate(42.0, 1.15)["sway_mm"], 82.27, 5e-2),
    ("default mj_knm (42, 1.15)", lambda: evaluate(42.0, 1.15)["mj_knm"], 1.309, 2e-3),
    ("default ed_bay_j (42, 1.15)", lambda: evaluate(42.0, 1.15)["ed_bay_j"], 381.52, 5e-2),
    ("default xi_eq_pct (42, 1.15)", lambda: evaluate(42.0, 1.15)["xi_eq_pct"], 24.85, 2e-2),
    ("rigid bolt split drift_mrad (42, 2.20)", lambda: evaluate(42.0, 2.20)["theta_mrad"], 68.00, 2e-2),
    ("rigid bolt v_split_mps", lambda: evaluate(42.0, 2.20)["v_split_rigid_mps"], 40.30, 3e-2),
    ("slack lashing drift_mrad (42, 0.50)", lambda: evaluate(42.0, 0.50)["theta_mrad"], 50.62, 2e-2),
    ("moderate breeze elastic drift_mrad (25, 1.15)", lambda: evaluate(25.0, 1.15)["theta_mrad"], 5.13, 2e-2),
    ("fuse window my_min at 42 m/s", lambda: fuse_window_at_gust(42.0)["my_min_knm"], 0.521, 3e-3),
)


def run_checks(defect: str = "none") -> dict:
    if defect not in DEFECTS:
        raise ValueError(f"defect must be one of {DEFECTS}")
    failures: list[str] = []

    # 1. Cross-check Method A vs Method B across grid of unsplit states
    for vg in (22.0, 30.0, 36.0, 42.0, 48.0):
        for my in (0.60, 0.90, 1.15, 1.45):
            r = evaluate(vg, my, defect=defect)
            if r["eq_residual_knm"] > 1e-9:
                failures.append(f"equilibrium residual {r['eq_residual_knm']:.3e} at vg={vg}, my={my}")
            if not r["split"]:
                mb = return_mapping_loop_energy_j(r["theta_rad"], my, defect=defect)
                if abs(mb["peak_m_tot_knm"] - r["m_tot_knm"]) > 1e-6:
                    failures.append(f"Method B peak moment mismatch at vg={vg}, my={my}")
                if abs(mb["ed_bay_j"] - r["ed_bay_j"]) > 0.25:
                    failures.append(
                        f"Method A/B hysteresis energy mismatch at vg={vg}, my={my}: "
                        f"A={r['ed_bay_j']:.2f} J vs B={mb['ed_bay_j']:.2f} J"
                    )
                # Independent strain-energy check E_S = 0.5 * M_tot * theta
                es_true = 0.5 * r["m_tot_knm"] * r["theta_rad"] * 1000.0
                if abs(r["es_bay_j"] - es_true) > 1e-6:
                    failures.append(f"bay strain energy omits parallel frame posts at vg={vg}, my={my}")

    # 2. Check two-sided capacity hierarchy at default gust 42.0 m/s
    ref = evaluate(42.0, 1.15, defect=defect)
    rigid = evaluate(42.0, 2.20, defect=defect)
    slack = evaluate(42.0, 0.50, defect=defect)
    if not ref["within_window"]:
        failures.append("reference woven/dowel fuse (42 m/s, 1.15 kN*m) failed two-sided window")
    if not rigid["split"]:
        failures.append("over-stiff rigid bolt (42 m/s, 2.20 kN*m) failed to trigger brittle culm split")
    if slack["split"] or slack["within_drift"]:
        failures.append("slack lashing (42 m/s, 0.50 kN*m) should stay unsplit but exceed 50 mrad drift bound")

    # 3. Non-monotonic Jacobsen damping peak check for M_y = 1.15 kN*m across unsplit yielded wind speeds
    r36 = evaluate(36.0, 1.15, defect=defect)
    r41 = evaluate(41.0, 1.15, defect=defect)
    r52 = evaluate(52.0, 1.15, defect=defect)
    if r36["split"] or r41["split"] or r52["split"]:
        failures.append("expected 36, 41, and 52 m/s states at M_y = 1.15 kN*m to remain unsplit")
    if not (r41["xi_eq"] > r36["xi_eq"] and r41["xi_eq"] > r52["xi_eq"]):
        failures.append(
            f"expected interior Jacobsen xi_eq peak: 36->{r36['xi_eq']:.4f}, "
            f"41->{r41['xi_eq']:.4f}, 52->{r52['xi_eq']:.4f}"
        )

    # 4. Pinned printed values (when running without model-altering defects, still run so planted defects fail too)
    for label, fn, want, tol in PINS:
        got = fn() if defect == "none" else (
            evaluate(42.0, 1.15, defect=defect)["ed_bay_j"]
            if label == "default ed_bay_j (42, 1.15)"
            else evaluate(42.0, 1.15, defect=defect)["xi_eq_pct"]
            if label == "default xi_eq_pct (42, 1.15)"
            else evaluate(42.0, 2.20, defect=defect)["theta_mrad"]
            if label == "rigid bolt split drift_mrad (42, 2.20)"
            else fn()
        )
        if abs(got - want) > tol:
            failures.append(f"pinned value moved: {label} = {got:.4f}, expected {want} +/- {tol}")

    # 5. Domain validation negative controls
    for bad_label, bad_args in (
        ("gust too low", (2.0, 1.15)),
        ("gust too high", (100.0, 1.15)),
        ("yield too low", (42.0, 0.05)),
        ("yield too high", (42.0, 5.00)),
        ("boolean input", (True, 1.15)),
        ("NaN input", (float("nan"), 1.15)),
    ):
        try:
            evaluate(*bad_args)
            failures.append(f"accepted invalid input: {bad_label}")
        except ValueError:
            pass

    return {
        "status": "FAIL" if failures else "PASS",
        "folio": "A.19",
        "planted_defect": defect != "none",
        "defect": defect,
        "reference": ref,
        "rigid_bolt_comparator": rigid,
        "slack_lashing_comparator": slack,
        "fuse_window_42mps": fuse_window_at_gust(42.0),
        "failure_count": len(failures),
        "failures": failures[:10],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio A.19: ductile bamboo-timber wind frame fuse window and hysteresis integral."
    )
    parser.add_argument(
        "--planted-defect",
        nargs="?",
        const="bypass-split",
        default="none",
        choices=DEFECTS,
        help="Plant a known mechanical or integration defect; the verifier must then FAIL.",
    )
    args = parser.parse_args(argv)
    result = run_checks(args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
