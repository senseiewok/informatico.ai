#!/usr/bin/env python3
"""Independent offline verifier (Method A) for Folio A.18:
Shaded Courtyard Street Canyons vs. Specular Glass Avenues.

Pure Python 3.10+ standard library only. Recomputes all four stages of the idealized H = 12.0 m
2D urban street-canyon radiative enclosure model from first principles:

  1. Stratified 36-strip (12 strips per wall and floor) Hottel crossed-string view-factor matrix
     with exact reciprocity L_i F_{i->j} = L_j F_{j->i} and enclosure row closure sum_j F_{i->j} + F_{i->S} = 1;
  2. Exact analytic primary beam shadow projection plus multi-bounce specular curtain-wall downward
     ray folding and 36x36 diffuse shortwave radiosity, verifying strict surface optical closure
     (rho_spec + rho_diff + a_ext + tau_win = 1) and incoming-vs-outgoing power conservation to < 1e-10 W/m;
  3. Nonlinear Stefan-Boltzmann (sigma T^4) daytime surface energy balance with thermal-mass substrate
     conductance and 8-point central-walkway standing-cylinder Mean Radiant Temperature T_mrt;
  4. Nocturnal radiative sky-cooling floor purge q_floor,night against Oke-style narrow-alley sky-view
     trapping, plus HTML readout-strip and solvers.mjs constant parity checks.

Usage:
  python skills/architecture/a18/verify_a18_courtyard_canyon.py
  python skills/architecture/a18/verify_a18_courtyard_canyon.py --planted-defect
  python skills/architecture/a18/verify_a18_courtyard_canyon.py --planted-defect=ignore-specular-downbounce
  python skills/architecture/a18/verify_a18_courtyard_canyon.py --planted-defect=ignore-nocturnal-sky-trap
  python skills/architecture/a18/verify_a18_courtyard_canyon.py --planted-defect=unbounded-shortwave-closure

This script verifies an explanatory mathematical model, not an urban, architectural, or HVAC design
method; none of its assumed parameters or model values may be used on a real building or street.
"""
from __future__ import annotations

from html.parser import HTMLParser
import json
import math
import re
import sys
from pathlib import Path

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no site pages to compare with
PAGES = (
    ROOT / "src" / "architecture" / "a18" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a18" / "index.html",
)
SOLVERS_MJS = ROOT / "src" / "modules" / "solvers.mjs"

VALID_DEFECTS = (
    "",
    "ignore-specular-downbounce",
    "ignore-nocturnal-sky-trap",
    "unbounded-shortwave-closure",
)

# Reference geometry and clear-sky hot-dry boundary constants (assumed model values, not weather measurements).
SIGMA_SB = 5.670374419e-8
WALL_HEIGHT_M = 12.0
DEFAULT_WIDTH_M = 8.0
DEFAULT_BETA_DEG = 60.0
DEFAULT_M_STRIPS = 12

I_BEAM_W_M2 = 880.0
I_DIFF_W_M2 = 110.0

T_AIR_DAY_C = 34.0
T_CORE_DAY_C = 27.0
EPS_SKY_DAY = 0.78
H_CONV_DAY = 10.5

T_AIR_NIGHT_C = 23.0
T_CORE_NIGHT_C = 29.5
EPS_SKY_NIGHT = 0.72
H_CONV_NIGHT = 5.5

EPS_SURF_LW = 0.92

# Standing vertical cylindrical pedestrian geometry (center z_p = 1.10 m, h_p = 1.70 m, r_p = 0.14 m).
R_PED_M = 0.14
H_PED_M = 1.70
Z_PED_M = 1.10
ALPHA_SW_PED = 0.62
EPS_LW_PED = 0.97

# Illustrative two-sided model window thresholds (not comfort standards or building-code limits).
DAY_TMRT_LIMIT_C = 50.00
NIGHT_PURGE_FLOOR_W_M2 = 30.00

PROFILES: dict[str, dict[str, float]] = {
    "courtyard": {
        "wall_rho_spec": 0.00,
        "wall_rho_diff": 0.50,
        "wall_a_ext": 0.50,
        "wall_tau_win": 0.00,
        "wall_u_sub": 5.5,
        "floor_rho_spec": 0.00,
        "floor_rho_diff": 0.28,
        "floor_a_ext": 0.72,
        "floor_tau_win": 0.00,
        "floor_u_sub": 6.5,
    },
    "glass_avenue": {
        "wall_rho_spec": 0.42,
        "wall_rho_diff": 0.06,
        "wall_a_ext": 0.30,
        "wall_tau_win": 0.22,
        "wall_u_sub": 1.8,
        "floor_rho_spec": 0.00,
        "floor_rho_diff": 0.08,
        "floor_a_ext": 0.92,
        "floor_tau_win": 0.00,
        "floor_u_sub": 3.8,
    },
}


def _require_finite_float(val: object, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(float(val)):
        raise ValueError(f"{name} must be a finite real number")
    return float(val)


def _require_int(val: object, name: str, minimum: int) -> int:
    if isinstance(val, bool) or not isinstance(val, int) or val < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return val


def fmt_fixed(val: float, decimals: int) -> str:
    """Deterministic half-up decimal formatter matching JS integer scaling."""
    if val < 0.0:
        return "-" + fmt_fixed(-val, decimals)
    scale = 10 ** decimals
    scaled = int(math.floor(val * scale + 0.5 + 1e-12))
    if decimals == 0:
        return str(scaled)
    return f"{scaled // scale}.{scaled % scale:0{decimals}d}"


def validate_optical_profile(prof: dict[str, float]) -> None:
    """Enforce non-negative optical fractions summing strictly to 1.0 on wall and floor surfaces."""
    for prefix in ("wall", "floor"):
        rs = _require_finite_float(prof[f"{prefix}_rho_spec"], f"{prefix}_rho_spec")
        rd = _require_finite_float(prof[f"{prefix}_rho_diff"], f"{prefix}_rho_diff")
        ae = _require_finite_float(prof[f"{prefix}_a_ext"], f"{prefix}_a_ext")
        tw = _require_finite_float(prof[f"{prefix}_tau_win"], f"{prefix}_tau_win")
        us = _require_finite_float(prof[f"{prefix}_u_sub"], f"{prefix}_u_sub")
        if min(rs, rd, ae, tw) < 0.0 or max(rs, rd, ae, tw) > 1.0:
            raise ValueError(f"{prefix} optical fractions must lie in [0, 1]")
        if abs((rs + rd + ae + tw) - 1.0) > 1e-9:
            raise ValueError(f"{prefix} optical fractions must sum to 1.0")
        if us <= 0.0:
            raise ValueError(f"{prefix}_u_sub must be positive")
    if prof["floor_rho_spec"] > 0.0:
        raise ValueError("floor_rho_spec must be 0.0 for matte street paving")


def ped_beam_projection_factor(beta_rad: float) -> float:
    """Standing vertical cylindrical pedestrian beam projection factor A_proj(beta) / A_total."""
    a_tot = 2.0 * math.pi * R_PED_M * H_PED_M + math.pi * (R_PED_M ** 2)
    a_proj = 2.0 * R_PED_M * H_PED_M * math.cos(beta_rad) + math.pi * (R_PED_M ** 2) * math.sin(beta_rad)
    return a_proj / a_tot


def build_canyon_strips(
    width_m: float,
    height_m: float = WALL_HEIGHT_M,
    m_strips: int = DEFAULT_M_STRIPS,
) -> list[dict[str, object]]:
    w = _require_finite_float(width_m, "width_m")
    h = _require_finite_float(height_m, "height_m")
    m = _require_int(m_strips, "m_strips", 4)
    if w <= 0.5 or w > 200.0:
        raise ValueError("width_m must satisfy 0.5 < width_m <= 200.0")
    if h <= 0.5 or h > 200.0:
        raise ValueError("height_m must satisfy 0.5 < height_m <= 200.0")
    if Z_PED_M >= h:
        raise ValueError("height_m must exceed pedestrian reference height Z_PED_M")

    strips: list[dict[str, object]] = []
    dz = h / m
    for k in range(m):
        z_hi = h - k * dz
        z_lo = h - (k + 1) * dz
        strips.append({
            "face": "L",
            "p1": (0.0, z_hi),
            "p2": (0.0, z_lo),
            "len": dz,
            "lo": z_lo,
            "hi": z_hi,
        })
    dx = w / m
    for k in range(m):
        x_lo = k * dx
        x_hi = (k + 1) * dx
        strips.append({
            "face": "F",
            "p1": (x_lo, 0.0),
            "p2": (x_hi, 0.0),
            "len": dx,
            "lo": x_lo,
            "hi": x_hi,
        })
    for k in range(m):
        z_lo = k * dz
        z_hi = (k + 1) * dz
        strips.append({
            "face": "R",
            "p1": (w, z_lo),
            "p2": (w, z_hi),
            "len": dz,
            "lo": z_lo,
            "hi": z_hi,
        })
    return strips


def hottel_enclosure_view_factors(
    strips: list[dict[str, object]],
    width_m: float,
    height_m: float = WALL_HEIGHT_M,
) -> tuple[list[list[float]], list[float], float, float]:
    """Compute 3M x 3M Hottel crossed-string view factors + sky view factors + closure diagnostics."""
    n = len(strips)
    vf = [[0.0] * n for _ in range(n)]
    for i in range(n):
        si = strips[i]
        li = float(si["len"])
        p1 = si["p1"]  # type: ignore[assignment]
        p2 = si["p2"]  # type: ignore[assignment]
        for j in range(n):
            sj = strips[j]
            if si["face"] == sj["face"]:
                continue
            q1 = sj["p1"]  # type: ignore[assignment]
            q2 = sj["p2"]  # type: ignore[assignment]
            crossed = math.hypot(p1[0] - q1[0], p1[1] - q1[1]) + math.hypot(p2[0] - q2[0], p2[1] - q2[1])
            uncrossed = math.hypot(p2[0] - q1[0], p2[1] - q1[1]) + math.hypot(p1[0] - q2[0], p1[1] - q2[1])
            vf[i][j] = max(0.0, (crossed - uncrossed) / (2.0 * li))

    vf_sky: list[float] = []
    q1_s = (width_m, height_m)
    q2_s = (0.0, height_m)
    max_row_err = 0.0
    max_recip_err = 0.0
    for i in range(n):
        si = strips[i]
        li = float(si["len"])
        p1 = si["p1"]  # type: ignore[assignment]
        p2 = si["p2"]  # type: ignore[assignment]
        crossed = math.hypot(p1[0] - q1_s[0], p1[1] - q1_s[1]) + math.hypot(p2[0] - q2_s[0], p2[1] - q2_s[1])
        uncrossed = math.hypot(p2[0] - q1_s[0], p2[1] - q1_s[1]) + math.hypot(p1[0] - q2_s[0], p1[1] - q2_s[1])
        fs = max(0.0, (crossed - uncrossed) / (2.0 * li))
        vf_sky.append(fs)
        max_row_err = max(max_row_err, abs(sum(vf[i]) + fs - 1.0))
        for j in range(i + 1, n):
            lj = float(strips[j]["len"])
            max_recip_err = max(max_recip_err, abs(li * vf[i][j] - lj * vf[j][i]))

    return vf, vf_sky, max_row_err, max_recip_err


def _solve_dense_linear(mat: list[list[float]], rhs: list[float]) -> list[float]:
    n = len(rhs)
    a = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[piv][col]) < 1e-14:
            raise ValueError("Singular shortwave radiosity matrix")
        a[col], a[piv] = a[piv], a[col]
        div = a[col][col]
        for c in range(col, n + 1):
            a[col][c] /= div
        for r in range(n):
            if r != col and a[r][col] != 0.0:
                fac = a[r][col]
                for c in range(col, n + 1):
                    a[r][c] -= fac * a[col][c]
    return [a[i][n] for i in range(n)]


def _overlap(a0: float, a1: float, b0: float, b1: float) -> float:
    return max(0.0, min(a1, b1) - max(a0, b0))


def evaluate_profile_state(
    width_m: float,
    beta_deg: float,
    profile_key: str = "courtyard",
    *,
    height_m: float = WALL_HEIGHT_M,
    m_strips: int = DEFAULT_M_STRIPS,
    planted_defect: str = "",
) -> dict[str, float | bool | str]:
    """Evaluate daytime and nocturnal radiative balance for one architectural canyon profile."""
    if isinstance(planted_defect, bool) or not isinstance(planted_defect, str) or planted_defect not in VALID_DEFECTS:
        raise ValueError(f"planted_defect must be one of {VALID_DEFECTS!r}")
    if profile_key not in PROFILES:
        raise ValueError(f"Unknown profile_key {profile_key!r}")

    w = _require_finite_float(width_m, "width_m")
    b_deg = _require_finite_float(beta_deg, "beta_deg")
    if b_deg <= 5.0 or b_deg >= 89.5:
        raise ValueError("beta_deg must lie strictly in (5.0, 89.5) degrees")

    prof = dict(PROFILES[profile_key])
    validate_optical_profile(prof)

    strips = build_canyon_strips(w, height_m, m_strips)
    n = len(strips)
    m = m_strips
    vf, vf_sky, max_row_err, max_recip_err = hottel_enclosure_view_factors(strips, w, height_m)

    beta = math.radians(b_deg)
    sin_b = math.sin(beta)
    cos_b = math.cos(beta)
    tan_b = math.tan(beta)
    cot_b = 1.0 / tan_b

    x_sh = height_m * cot_b
    z_sh = max(0.0, height_m - w * tan_b)

    e_col = [0.0] * n
    for i, s in enumerate(strips):
        lo = float(s["lo"])
        hi = float(s["hi"])
        li = float(s["len"])
        if s["face"] == "F":
            e_col[i] += I_BEAM_W_M2 * sin_b * (_overlap(lo, hi, x_sh, w) / li)
        elif s["face"] == "R":
            e_col[i] += I_BEAM_W_M2 * cos_b * (_overlap(lo, hi, z_sh, height_m) / li)

    rho_spec_wall = prof["wall_rho_spec"]
    if planted_defect == "ignore-specular-downbounce":
        # Defect 1: treats specular glass facade reflection as escaping upward rather than folding downward
        rho_spec_wall = 0.0

    spec_ribbons: list[tuple[str, float, float, float]] = []
    if rho_spec_wall > 0.0 and height_m > z_sh:
        cur_face = "R"
        cur_lo = z_sh
        cur_hi = height_m
        cur_i = I_BEAM_W_M2 * rho_spec_wall
        dz_drop = w * tan_b
        while cur_i > 1e-12 and cur_hi > cur_lo + 1e-12:
            spec_ribbons.append((cur_face, cur_lo, cur_hi, cur_i))
            f_hi = min(cur_hi, dz_drop)
            if f_hi > cur_lo:
                x_hit_lo = (w - f_hi * cot_b) if cur_face == "R" else (cur_lo * cot_b)
                x_hit_hi = (w - cur_lo * cot_b) if cur_face == "R" else (f_hi * cot_b)
                for i in range(m, 2 * m):
                    ov = _overlap(float(strips[i]["lo"]), float(strips[i]["hi"]), x_hit_lo, x_hit_hi)
                    if ov > 0.0:
                        e_col[i] += cur_i * sin_b * (ov / float(strips[i]["len"]))
            w_lo_src = max(cur_lo, dz_drop)
            if cur_hi > w_lo_src:
                opp_face = "L" if cur_face == "R" else "R"
                opp_lo = w_lo_src - dz_drop
                opp_hi = cur_hi - dz_drop
                for i, s in enumerate(strips):
                    if s["face"] == opp_face:
                        ov = _overlap(float(s["lo"]), float(s["hi"]), opp_lo, opp_hi)
                        if ov > 0.0:
                            e_col[i] += cur_i * cos_b * (ov / float(s["len"]))
                cur_face = opp_face
                cur_lo = opp_lo
                cur_hi = opp_hi
                cur_i *= rho_spec_wall
            else:
                break

    mat_sw = [[0.0] * n for _ in range(n)]
    rhs_sw = [0.0] * n
    for i, s in enumerate(strips):
        is_w = s["face"] != "F"
        rho_d = prof["wall_rho_diff"] if is_w else prof["floor_rho_diff"]
        rho_h = rho_d + (rho_spec_wall if is_w else 0.0)
        if planted_defect == "unbounded-shortwave-closure":
            # Defect 3: double-counts diffuse reflection without subtracting absorbed fraction
            rho_h = min(0.96, rho_h + 0.35)
        rhs_sw[i] = rho_d * e_col[i] + rho_h * I_DIFF_W_M2 * vf_sky[i]
        for j in range(n):
            mat_sw[i][j] = (1.0 if i == j else 0.0) - rho_h * vf[i][j]
    j_sw = _solve_dense_linear(mat_sw, rhs_sw)

    q_sw_abs = [0.0] * n
    q_sw_trans = [0.0] * n
    for i, s in enumerate(strips):
        is_w = s["face"] != "F"
        a_ext = prof["wall_a_ext"] if is_w else prof["floor_a_ext"]
        tau_w = prof["wall_tau_win"] if is_w else prof["floor_tau_win"]
        g_diff = I_DIFF_W_M2 * vf_sky[i] + sum(vf[i][j] * j_sw[j] for j in range(n))
        q_sw_abs[i] = a_ext * (e_col[i] + g_diff)
        q_sw_trans[i] = tau_w * (e_col[i] + g_diff)

    p_sw_in = w * (I_BEAM_W_M2 * sin_b + I_DIFF_W_M2)
    p_sw_abs = sum(float(strips[i]["len"]) * q_sw_abs[i] for i in range(n))
    p_sw_trans = sum(float(strips[i]["len"]) * q_sw_trans[i] for i in range(n))
    p_sw_esc = sum(float(strips[i]["len"]) * vf_sky[i] * j_sw[i] for i in range(n))
    sw_closure_err = abs(p_sw_in - (p_sw_abs + p_sw_trans + p_sw_esc))
    albedo_eff = p_sw_esc / p_sw_in

    # Daytime nonlinear Stefan-Boltzmann surface energy balance
    t_air_k = T_AIR_DAY_C + 273.15
    t_core_k = T_CORE_DAY_C + 273.15
    j_sky_day = EPS_SKY_DAY * SIGMA_SB * (t_air_k ** 4)
    t_k = [t_air_k + 4.0] * n
    j_lw = [SIGMA_SB * (t_air_k ** 4)] * n
    for _it in range(45):
        max_chg = 0.0
        j_next = [0.0] * n
        for i, s in enumerate(strips):
            u_sub = prof["wall_u_sub"] if s["face"] != "F" else prof["floor_u_sub"]
            g_lw = vf_sky[i] * j_sky_day + sum(vf[i][j] * j_lw[j] for j in range(n))
            ti = t_k[i]
            f_val = (
                q_sw_abs[i]
                + EPS_SURF_LW * (g_lw - SIGMA_SB * (ti ** 4))
                - H_CONV_DAY * (ti - t_air_k)
                - u_sub * (ti - t_core_k)
            )
            df_val = -4.0 * EPS_SURF_LW * SIGMA_SB * (ti ** 3) - H_CONV_DAY - u_sub
            dt = -f_val / df_val
            tn = ti + dt
            t_k[i] = tn
            ji = EPS_SURF_LW * SIGMA_SB * (tn ** 4) + (1.0 - EPS_SURF_LW) * g_lw
            j_next[i] = ji
            max_chg = max(max_chg, abs(dt), abs(ji - j_lw[i]))
        j_lw = j_next
        if max_chg < 1e-12:
            break

    # 8-point central walkway [0.35 W, 0.65 W] standing-cylinder Mean Radiant Temperature at z_p = 1.10 m
    fp_beam = ped_beam_projection_factor(beta)
    tmrt_acc = 0.0
    max_ped_vf_err = 0.0
    for q in range(8):
        xp = (0.35 + 0.30 * ((q + 0.5) / 8.0)) * w
        zp = Z_PED_M

        def _subtended(ax: float, az: float, bx: float, bz: float) -> float:
            da = (math.atan2(bz - zp, bx - xp) - math.atan2(az - zp, ax - xp)) % (2.0 * math.pi)
            if da > math.pi:
                da = 2.0 * math.pi - da
            return da / (2.0 * math.pi)

        w_sky = _subtended(w, height_m, 0.0, height_m)
        w_sum = w_sky
        sw_diff_p = w_sky * I_DIFF_W_M2
        lw_p = w_sky * j_sky_day
        for i, s in enumerate(strips):
            p1 = s["p1"]  # type: ignore[assignment]
            p2 = s["p2"]  # type: ignore[assignment]
            ws = _subtended(p1[0], p1[1], p2[0], p2[1])
            w_sum += ws
            sw_diff_p += ws * j_sw[i]
            lw_p += ws * j_lw[i]
        max_ped_vf_err = max(max_ped_vf_err, abs(w_sum - 1.0))

        sw_col_p = fp_beam * I_BEAM_W_M2 if (zp + xp * tan_b > height_m) else 0.0
        for r_face, r_lo, r_hi, beam_i in spec_ribbons:
            z_hit = (zp + (w - xp) * tan_b) if r_face == "R" else (zp + xp * tan_b)
            if r_lo <= z_hit <= r_hi:
                sw_col_p += fp_beam * beam_i

        s_rad = ALPHA_SW_PED * (sw_col_p + sw_diff_p) + EPS_LW_PED * lw_p
        tmrt_acc += ((s_rad / (EPS_LW_PED * SIGMA_SB)) ** 0.25) - 273.15
    tmrt_c = tmrt_acc / 8.0

    # Nocturnal radiative sky-cooling floor purge
    t_air_nk = T_AIR_NIGHT_C + 273.15
    t_core_nk = T_CORE_NIGHT_C + 273.15
    j_sky_night = EPS_SKY_NIGHT * SIGMA_SB * (t_air_nk ** 4)
    tn_k = [0.5 * (t_air_nk + t_core_nk)] * n
    j_n = [SIGMA_SB * (tn_k[0] ** 4)] * n
    for _it in range(45):
        max_chg = 0.0
        jn_next = [0.0] * n
        for i, s in enumerate(strips):
            u_sub = prof["wall_u_sub"] if s["face"] != "F" else prof["floor_u_sub"]
            if planted_defect == "ignore-nocturnal-sky-trap":
                # Defect 2: assumes unobstructed flat-roof sky view vf_sky = 1.0 regardless of canyon H/W
                g_n = j_sky_night
            else:
                g_n = vf_sky[i] * j_sky_night + sum(vf[i][j] * j_n[j] for j in range(n))
            ti = tn_k[i]
            f_val = (
                EPS_SURF_LW * (g_n - SIGMA_SB * (ti ** 4))
                - H_CONV_NIGHT * (ti - t_air_nk)
                - u_sub * (ti - t_core_nk)
            )
            df_val = -4.0 * EPS_SURF_LW * SIGMA_SB * (ti ** 3) - H_CONV_NIGHT - u_sub
            dt = -f_val / df_val
            tn = ti + dt
            tn_k[i] = tn
            ji = EPS_SURF_LW * SIGMA_SB * (tn ** 4) + (1.0 - EPS_SURF_LW) * g_n
            jn_next[i] = ji
            max_chg = max(max_chg, abs(dt), abs(ji - j_n[i]))
        j_n = jn_next
        if max_chg < 1e-12:
            break

    floor_range = range(m, 2 * m)
    t_floor_day_c = sum(t_k[i] - 273.15 for i in floor_range) / m
    t_floor_night_c = sum(tn_k[i] - 273.15 for i in floor_range) / m
    q_night_sum = 0.0
    for i in floor_range:
        if planted_defect == "ignore-nocturnal-sky-trap":
            g_n = j_sky_night
        else:
            g_n = vf_sky[i] * j_sky_night + sum(vf[i][j] * j_n[j] for j in range(n))
        q_night_sum += float(strips[i]["len"]) * EPS_SURF_LW * (SIGMA_SB * (tn_k[i] ** 4) - g_n)
    q_floor_night_w_m2 = q_night_sum / w

    svf_floor = math.sqrt(1.0 + (height_m / w) ** 2) - (height_m / w)
    shade_pct = min(100.0, (x_sh / w) * 100.0)

    return {
        "profile_key": profile_key,
        "width_m": w,
        "height_m": height_m,
        "aspect_hw": height_m / w,
        "beta_deg": b_deg,
        "floor_shade_pct": shade_pct,
        "svf_floor": svf_floor,
        "albedo_eff": albedo_eff,
        "tmrt_c": tmrt_c,
        "t_floor_day_c": t_floor_day_c,
        "t_floor_night_c": t_floor_night_c,
        "q_floor_night_w_m2": q_floor_night_w_m2,
        "sw_closure_err_w_m": sw_closure_err,
        "max_vf_row_err": max_row_err,
        "max_vf_recip_err": max_recip_err,
        "max_ped_vf_err": max_ped_vf_err,
    }


def evaluate_canyon_pair(
    width_m: float = DEFAULT_WIDTH_M,
    beta_deg: float = DEFAULT_BETA_DEG,
    *,
    m_strips: int = DEFAULT_M_STRIPS,
    planted_defect: str = "",
) -> dict[str, object]:
    """Evaluate paired Lime-Washed Courtyard and Specular Glass + Asphalt states at (width_m, beta_deg)."""
    court = evaluate_profile_state(
        width_m, beta_deg, "courtyard", m_strips=m_strips, planted_defect=planted_defect
    )
    glass = evaluate_profile_state(
        width_m, beta_deg, "glass_avenue", m_strips=m_strips, planted_defect=planted_defect
    )
    tmrt_court = float(court["tmrt_c"])
    tmrt_glass = float(glass["tmrt_c"])
    q_night = float(court["q_floor_night_w_m2"])
    within_day = tmrt_court <= DAY_TMRT_LIMIT_C
    within_night = q_night >= NIGHT_PURGE_FLOOR_W_M2
    return {
        "courtyard": court,
        "glass_avenue": glass,
        "delta_tmrt_glass_vs_court_c": tmrt_glass - tmrt_court,
        "within_day_shade": within_day,
        "within_night_purge": within_night,
        "alert": not (within_day and within_night),
    }


def format_readouts(pair: dict[str, object]) -> tuple[str, str, str, str]:
    """Format the 4 Layer-2 Deep Lab readouts with near-threshold precision widening."""
    court = pair["courtyard"]  # type: ignore[assignment]
    glass = pair["glass_avenue"]  # type: ignore[assignment]
    within_day = bool(pair["within_day_shade"])
    within_night = bool(pair["within_night_purge"])

    hw_str = fmt_fixed(float(court["aspect_hw"]), 2)
    shade_str = fmt_fixed(float(court["floor_shade_pct"]), 1)
    svf_str = fmt_fixed(float(court["svf_floor"]), 4)
    r0 = f"H/W = {hw_str} · {shade_str}% Floor Shade · ψ_sky = {svf_str}"

    tmrt_c = float(court["tmrt_c"])
    lim_day_str = fmt_fixed(DAY_TMRT_LIMIT_C, 2)
    tmrt_2 = fmt_fixed(tmrt_c, 2)
    tmrt_str = fmt_fixed(tmrt_c, 3) if (not within_day and tmrt_2 == lim_day_str) else tmrt_2
    tf_c_str = fmt_fixed(float(court["t_floor_day_c"]), 2)
    alb_str = fmt_fixed(float(court["albedo_eff"]), 3)
    r1 = f"{tmrt_str} °C {'≤' if within_day else '>'} {lim_day_str} °C (Floor {tf_c_str} °C · α_eff = {alb_str}, model)"

    tmrt_g = float(glass["tmrt_c"])
    diff_g = tmrt_g - tmrt_c
    tg_str = fmt_fixed(tmrt_g, 2)
    tf_g_str = fmt_fixed(float(glass["t_floor_day_c"]), 2)
    abs_diff_str = fmt_fixed(abs(diff_g), 2)
    if diff_g >= -1e-9:
        r2 = f"{tg_str} °C (+{abs_diff_str} °C vs. Courtyard · Asphalt {tf_g_str} °C, model)"
    else:
        r2 = f"{tg_str} °C (−{abs_diff_str} °C Unshaded Albedo · Asphalt {tf_g_str} °C, model)"

    qn = float(court["q_floor_night_w_m2"])
    lim_night_str = fmt_fixed(NIGHT_PURGE_FLOOR_W_M2, 2)
    qn_2 = fmt_fixed(qn, 2)
    qn_str = fmt_fixed(qn, 3) if (not within_night and qn_2 == lim_night_str) else qn_2
    if within_day and within_night:
        r3 = f"{qn_str} W/m² ≥ {lim_night_str} · Within Day Shade & Night Purge Bounds"
    elif (not within_day) and within_night:
        r3 = f"{qn_str} W/m² ≥ {lim_night_str} · DAYTIME RADIANT OVERHEAT (> {lim_day_str} °C)"
    elif within_day and (not within_night):
        r3 = f"{qn_str} W/m² < {lim_night_str} · NOCTURNAL SKY-TRAP DEFICIT"
    else:
        r3 = f"{qn_str} W/m² < {lim_night_str} · DAY OVERHEAT & NIGHT SKY-TRAP"

    return (r0, r1, r2, r3)


class _ReadoutStripParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.strip_depth = 0
        self.val_depth = 0
        self.buf: list[str] = []
        self.values: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        classes = set((attr_map.get("class") or "").split())
        if self.strip_depth == 0:
            if "tp-readout-strip" in classes:
                self.strip_depth = 1
        else:
            self.strip_depth += 1
            if self.val_depth > 0:
                self.val_depth += 1
            elif "tp-readout-v" in classes:
                self.val_depth = 1
                self.buf = []

    def handle_endtag(self, tag: str) -> None:
        if self.val_depth > 0:
            self.val_depth -= 1
            if self.val_depth == 0:
                self.values.append(" ".join("".join(self.buf).split()))
        if self.strip_depth > 0:
            self.strip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.val_depth > 0:
            self.buf.append(data)


def check_html_and_solver_parity(ref_pair: dict[str, object]) -> list[str]:
    errs: list[str] = []
    expected = list(format_readouts(ref_pair))
    for page in PAGES:
        if not page.is_file():
            errs.append(f"Missing built HTML page: {page.relative_to(ROOT).as_posix()}")
            continue
        parser = _ReadoutStripParser()
        parser.feed(page.read_text(encoding="utf-8"))
        if parser.values != expected:
            errs.append(
                f"{page.relative_to(ROOT).as_posix()} readout mismatch: got {parser.values!r}, expected {expected!r}"
            )
    if SOLVERS_MJS.is_file():
        js_txt = SOLVERS_MJS.read_text(encoding="utf-8")
        m_ib = re.search(r"A18_I_BEAM_W_M2\s*=\s*([0-9.eE+-]+)", js_txt)
        if not m_ib or abs(float(m_ib.group(1)) - I_BEAM_W_M2) > 1e-12:
            errs.append(f"solvers.mjs A18_I_BEAM_W_M2 missing or drifted from {I_BEAM_W_M2}")
    else:
        errs.append("Missing src/modules/solvers.mjs")
    return errs


def run_checks(planted_defect: str = "") -> dict[str, object]:
    if isinstance(planted_defect, bool) or not isinstance(planted_defect, str) or planted_defect not in VALID_DEFECTS:
        raise ValueError(f"planted_defect must be one of {VALID_DEFECTS!r}")

    failures: list[str] = []
    ref = evaluate_canyon_pair(DEFAULT_WIDTH_M, DEFAULT_BETA_DEG, planted_defect=planted_defect)
    court = ref["courtyard"]  # type: ignore[assignment]
    glass = ref["glass_avenue"]  # type: ignore[assignment]

    # 1. Hottel view-factor closure, reciprocity, pedestrian 2*pi closure, and shortwave power conservation.
    if float(court["max_vf_row_err"]) > 1e-13:
        failures.append(f"Hottel view-factor row closure error {court['max_vf_row_err']:.3e} > 1e-13")
    if float(court["max_vf_recip_err"]) > 1e-12:
        failures.append(f"Hottel reciprocity error {court['max_vf_recip_err']:.3e} > 1e-12")
    if float(court["max_ped_vf_err"]) > 1e-13:
        failures.append(f"Pedestrian angular view-factor sum error {court['max_ped_vf_err']:.3e} > 1e-13")
    for label, st in (("courtyard", court), ("glass_avenue", glass)):
        if float(st["sw_closure_err_w_m"]) > 1e-9:
            failures.append(f"{label} shortwave energy closure error {st['sw_closure_err_w_m']:.3e} W/m > 1e-9")

    # 2. Default reference courtyard values & fine-grid (M = 96 -> 288 strips) mesh convergence.
    fine_court = evaluate_profile_state(
        DEFAULT_WIDTH_M, DEFAULT_BETA_DEG, "courtyard", m_strips=96, planted_defect=planted_defect
    )
    grid_tmrt_gap = abs(float(court["tmrt_c"]) - float(fine_court["tmrt_c"]))
    if grid_tmrt_gap > 0.05:
        failures.append(f"36-strip vs 288-strip T_mrt mesh discretization gap {grid_tmrt_gap:.4f} C > 0.05 C")
    if abs(float(court["svf_floor"]) - 0.3028) > 0.0005:
        failures.append(f"Expected floor SVF 0.3028 at H/W = 1.50, got {court['svf_floor']:.5f}")
    if abs(float(court["floor_shade_pct"]) - 86.6025) > 0.02:
        failures.append(f"Expected floor shade 86.60%, got {court['floor_shade_pct']:.3f}%")
    if abs(float(court["tmrt_c"]) - 47.51) > 0.03 or not bool(ref["within_day_shade"]):
        failures.append(f"Expected default courtyard T_mrt = 47.51 C <= 50.00 C, got {court['tmrt_c']:.3f} C")
    if abs(float(court["t_floor_day_c"]) - 39.93) > 0.03:
        failures.append(f"Expected default courtyard daytime floor 39.93 C, got {court['t_floor_day_c']:.3f} C")
    if abs(float(court["albedo_eff"]) - 0.169) > 0.002:
        failures.append(f"Expected default courtyard effective albedo 0.169, got {court['albedo_eff']:.4f}")

    # 3. Specular curtain-wall mirror down-bounce penalty inside shaded canyons & 20 m wide glass avenue overheat.
    pair_45 = evaluate_canyon_pair(DEFAULT_WIDTH_M, 45.0, planted_defect=planted_defect)
    court_45 = pair_45["courtyard"]  # type: ignore[assignment]
    glass_45 = pair_45["glass_avenue"]  # type: ignore[assignment]
    delta_default = float(ref["delta_tmrt_glass_vs_court_c"])
    delta_45 = float(pair_45["delta_tmrt_glass_vs_court_c"])
    if abs(delta_default - 3.30) > 0.04 or abs(float(glass["tmrt_c"]) - 50.81) > 0.04:
        failures.append(
            f"Expected specular glass + asphalt T_mrt = 50.81 C (+3.30 C vs courtyard), got {glass['tmrt_c']:.3f} C ({delta_default:+.3f} C)"
        )
    if abs(float(glass["t_floor_day_c"]) - 51.47) > 0.04 or abs(float(glass["albedo_eff"]) - 0.046) > 0.002:
        failures.append(
            f"Expected 8.0 m glass-canyon asphalt 51.47 C and albedo_eff 0.046, got {glass['t_floor_day_c']:.3f} C / {glass['albedo_eff']:.4f}"
        )
    if (
        abs(delta_45 - 6.815) > 0.04
        or abs(float(court_45["tmrt_c"]) - 41.91) > 0.04
        or abs(float(glass_45["tmrt_c"]) - 48.73) > 0.04
    ):
        failures.append(
            f"Expected beta = 45 deg shaded T_mrt 41.91 vs 48.73 C (+6.81 C), got {court_45['tmrt_c']:.3f} vs {glass_45['tmrt_c']:.3f} C ({delta_45:+.3f} C)"
        )
    wide_ave = evaluate_canyon_pair(20.0, DEFAULT_BETA_DEG, planted_defect=planted_defect)
    wide_court = wide_ave["courtyard"]  # type: ignore[assignment]
    wide_glass = wide_ave["glass_avenue"]  # type: ignore[assignment]
    if (
        abs(float(wide_glass["tmrt_c"]) - 64.82) > 0.05
        or abs(float(wide_glass["t_floor_day_c"]) - 60.26) > 0.05
        or abs(float(wide_court["tmrt_c"]) - 69.20) > 0.05
        or bool(wide_ave["within_day_shade"])
    ):
        failures.append(
            f"Expected 20.0 m avenue glass T_mrt 64.82 C (asphalt 60.26 C) and unshaded stone 69.20 C, got {wide_glass['tmrt_c']:.3f} / {wide_glass['t_floor_day_c']:.3f} / {wide_court['tmrt_c']:.3f} C"
        )

    # 4. Nocturnal radiative sky-cooling floor purge window & narrow-alley sky-trap deficit at W = 4.0 m.
    if (
        abs(float(court["q_floor_night_w_m2"]) - 34.78) > 0.04
        or abs(float(court["t_floor_night_c"]) - 23.62) > 0.04
        or not bool(ref["within_night_purge"])
    ):
        failures.append(
            f"Expected default nocturnal floor purge 34.78 W/m^2 (floor 23.62 C), got {court['q_floor_night_w_m2']:.3f} W/m^2 ({court['t_floor_night_c']:.3f} C)"
        )
    narrow = evaluate_canyon_pair(4.0, DEFAULT_BETA_DEG, planted_defect=planted_defect)
    narrow_court = narrow["courtyard"]  # type: ignore[assignment]
    if (
        abs(float(narrow_court["q_floor_night_w_m2"]) - 19.02) > 0.05
        or abs(float(narrow_court["t_floor_night_c"]) - 24.94) > 0.05
        or bool(narrow["within_night_purge"])
    ):
        failures.append(
            f"Expected narrow W = 4.0 m nocturnal purge 19.02 W/m^2 (floor 24.94 C), got {narrow_court['q_floor_night_w_m2']:.3f} W/m^2 ({narrow_court['t_floor_night_c']:.3f} C)"
        )

    # 5. HTML & solvers.mjs parity check.
    if IN_REPO:
        failures.extend(check_html_and_solver_parity(ref))

    return {
        "status": "FAIL" if failures else "PASS",
        "folio_id": "A.18",
        "planted_defect": planted_defect or None,
        "reference": {
            "wall_height_m": WALL_HEIGHT_M,
            "width_m": DEFAULT_WIDTH_M,
            "aspect_hw": round(float(court["aspect_hw"]), 4),
            "beta_deg": DEFAULT_BETA_DEG,
            "floor_shade_pct": round(float(court["floor_shade_pct"]), 4),
            "svf_floor": round(float(court["svf_floor"]), 6),
            "courtyard_albedo_eff": round(float(court["albedo_eff"]), 6),
            "courtyard_tmrt_c": round(float(court["tmrt_c"]), 4),
            "courtyard_floor_day_c": round(float(court["t_floor_day_c"]), 4),
            "courtyard_floor_night_c": round(float(court["t_floor_night_c"]), 4),
            "courtyard_night_purge_w_m2": round(float(court["q_floor_night_w_m2"]), 4),
            "glass_same_width_tmrt_c": round(float(glass["tmrt_c"]), 4),
            "glass_same_width_floor_day_c": round(float(glass["t_floor_day_c"]), 4),
            "glass_beta45_delta_tmrt_c": round(delta_45, 4),
            "wide_20m_glass_tmrt_c": round(float(wide_glass["tmrt_c"]), 4),
            "wide_20m_asphalt_day_c": round(float(wide_glass["t_floor_day_c"]), 4),
            "narrow_4m_night_purge_w_m2": round(float(narrow_court["q_floor_night_w_m2"]), 4),
            "mesh_36_vs_288_tmrt_gap_c": round(grid_tmrt_gap, 6),
            "sw_closure_err_w_m": float(court["sw_closure_err_w_m"]),
        },
        "printed_readouts": list(format_readouts(ref)),
        "failures": failures,
    }


def _parse_cli_defect(args: list[str]) -> str:
    allowed_nonempty = VALID_DEFECTS[1:]
    if not args:
        return ""
    if len(args) == 1 and args[0] == "--planted-defect":
        return "ignore-specular-downbounce"
    if len(args) == 2 and args[0] == "--planted-defect":
        mode = args[1]
        if mode not in allowed_nonempty:
            raise ValueError(f"--planted-defect mode must be one of {allowed_nonempty!r}, got {mode!r}")
        return mode
    if len(args) == 1 and args[0].startswith("--planted-defect="):
        mode = args[0].split("=", 1)[1]
        if mode not in allowed_nonempty:
            raise ValueError(f"--planted-defect mode must be one of {allowed_nonempty!r}, got {mode!r}")
        return mode
    raise ValueError(f"Unrecognized CLI arguments: {args!r}")


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes otherwise use a code page without these symbols
    args = sys.argv[1:] if argv is None else argv
    try:
        defect = _parse_cli_defect(args)
        payload = run_checks(defect)
    except ValueError as exc:
        print(json.dumps({"status": "FAIL", "folio_id": "A.18", "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
