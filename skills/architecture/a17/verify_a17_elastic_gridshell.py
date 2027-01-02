#!/usr/bin/env python3
"""Independent offline verifier for Folio A.17 (Bending-Active Elastic Timber Gridshells).

Pure Python 3.10+ standard library only. Recomputes all four stages of the idealized R = 20.0 m
spherical timber gridshell model from first principles:

  1. Cancellation-free 3D Householder compass-net construction on the sphere (a = 0.50 m,
     n_half = 20 quadrant) cross-checked against a 2D predictor-corrector solver of the intrinsic
     Chebyshev sine-Gordon equation d^2(gamma)/(du dv) = -(1 / R^2) sin(gamma);
  2. Grid-wide uncoupled single-lath biaxial forming fiber stress (normal curvature 1/R plus 3D
     Darboux geodesic curvature peaking at the orthogonal perimeter mid-edge rather than the
     scissored corner) against an assumed short-term bending limit 0.65 f_mk = 20.80 MPa;
  3. Post-erection shear-block clamping across a symmetric [u_1, v_1, u_2, v_2] four-ply stack
     (normal half-arm a_sym = d), cross-checked against an independent 600-interval h^2-scaled
     tridiagonal finite-difference boundary-value solver for interlayer axial force;
  4. Idealized diagonally braced continuum shell critical pressure with knockdown gamma_kd = 0.25
     at service load q_serv = 1.60 kN/m^2, compared against unlocked K_ser = 0 sliding failure,
     plus HTML readout-strip and solvers.mjs constant parity checks.

Usage:
  python skills/architecture/a17/verify_a17_elastic_gridshell.py
  python skills/architecture/a17/verify_a17_elastic_gridshell.py --planted-defect
  python skills/architecture/a17/verify_a17_elastic_gridshell.py --planted-defect=rigid-steiner-lock
  python skills/architecture/a17/verify_a17_elastic_gridshell.py --planted-defect=unlocked-slip

This script verifies an explanatory mathematical model, not a structural design method; none of
its assumed parameters or model values may be used on a real structure.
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
    ROOT / "src" / "architecture" / "a17" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a17" / "index.html",
)
SOLVERS_MJS = ROOT / "src" / "modules" / "solvers.mjs"
A17_FOLIO_PY = ROOT / "tools" / "folios" / "architecture" / "a17.py"

VALID_DEFECTS = ("", "crown-only-forming", "rigid-steiner-lock", "unlocked-slip")

# Reference geometry and material constants (assumed model values, not measurements).
RADIUS_M = 20.0
LATH_SPACING_M = 0.50
N_HALF = 20
LATH_WIDTH_MM = 50.0
DEFAULT_DEPTH_MM = 40.0
DEFAULT_K_SER_KN_MM = 6.0
SHEAR_BLOCK_SPACING_M = 1.0
TIMBER_E0_GPA = 11.0
TIMBER_FMK_MPA = 32.0
FORMING_STRESS_RATIO = 0.65
KNOCKDOWN_GAMMA = 0.25
SERVICE_LOAD_KN_M2 = 1.60
MIN_SCISSOR_ANGLE_DEG = 45.0


def _require_finite_float(val: object, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(float(val)):
        raise ValueError(f"{name} must be a finite real number")
    return float(val)


def _require_int(val: object, name: str, minimum: int) -> int:
    if isinstance(val, bool) or not isinstance(val, int) or val < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return val


def fmt_fixed(val: float, decimals: int) -> str:
    """Deterministic non-negative half-up decimal formatter matching JS integer scaling."""
    if val < 0.0:
        return "-" + fmt_fixed(-val, decimals)
    scale = 10 ** decimals
    scaled = int(math.floor(val * scale + 0.5 + 1e-12))
    if decimals == 0:
        return str(scaled)
    return f"{scaled // scale}.{scaled % scale:0{decimals}d}"


def _solve_tridiagonal(diag: list[float], lower: list[float], upper: list[float], rhs: list[float]) -> list[float]:
    n = len(diag)
    c_p = [0.0] * n
    d_p = [0.0] * n
    b0 = diag[0]
    if abs(b0) < 1e-15:
        raise ValueError("Singular tridiagonal system in interlayer-slip BVP")
    c_p[0] = upper[0] / b0 if n > 1 else 0.0
    d_p[0] = rhs[0] / b0
    for i in range(1, n):
        denom = diag[i] - lower[i - 1] * c_p[i - 1]
        if abs(denom) < 1e-15:
            raise ValueError("Singular tridiagonal pivot in interlayer-slip BVP")
        c_p[i] = upper[i] / denom if i < n - 1 else 0.0
        d_p[i] = (rhs[i] - lower[i - 1] * d_p[i - 1]) / denom
    x = [0.0] * n
    x[-1] = d_p[-1]
    for i in range(n - 2, -1, -1):
        x[i] = d_p[i] - c_p[i] * x[i + 1]
    return x


def build_compass_sphere_grid(
    radius_m: float = RADIUS_M,
    lath_spacing_m: float = LATH_SPACING_M,
    n_half: int = N_HALF,
    min_scissor_angle_deg: float = MIN_SCISSOR_ANGLE_DEG,
) -> dict[str, float | bool]:
    """Construct crown-offset 3D equal-chord compass net on sphere of radius R."""
    r = _require_finite_float(radius_m, "radius_m")
    a = _require_finite_float(lath_spacing_m, "lath_spacing_m")
    m = _require_int(n_half, "n_half", 2)
    g_min = _require_finite_float(min_scissor_angle_deg, "min_scissor_angle_deg")
    if r <= 0.0 or a <= 0.0 or a >= 2.0 * r:
        raise ValueError("Chord spacing lath_spacing_m must satisfy 0 < a < 2 * radius_m")
    if g_min <= 0.0 or g_min >= 90.0:
        raise ValueError("min_scissor_angle_deg must lie strictly in (0, 90)")
    dtheta = 2.0 * math.asin(a / (2.0 * r))
    if (m + 1) * dtheta >= math.pi:
        raise ValueError("Compass quadrant exceeds sphere hemisphere: (n_half + 1) * dtheta >= pi")

    n_build = m + 1
    q_pts = [[(0.0, 0.0, 0.0) for _ in range(n_build + 1)] for _ in range(n_build + 1)]
    for k in range(1, n_build + 1):
        ang = k * dtheta
        dz = -2.0 * r * (math.sin(0.5 * ang) ** 2)
        sin_ang = r * math.sin(ang)
        q_pts[k][0] = (sin_ang, 0.0, dz)
        q_pts[0][k] = (0.0, sin_ang, dz)

    max_chord_err_m = 0.0
    for i in range(1, n_build + 1):
        for j in range(1, n_build + 1):
            q1 = q_pts[i - 1][j]
            q2 = q_pts[i][j - 1]
            q0 = q_pts[i - 1][j - 1]
            q1xq2 = (
                q1[1] * q2[2] - q1[2] * q2[1],
                q1[2] * q2[0] - q1[0] * q2[2],
                q1[0] * q2[1] - q1[1] * q2[0],
            )
            wt = (
                q1xq2[0] / r + (q1[1] - q2[1]),
                q1xq2[1] / r - (q1[0] - q2[0]),
                q1xq2[2] / r,
            )
            wt_sq = wt[0] * wt[0] + wt[1] * wt[1] + wt[2] * wt[2]
            if wt_sq <= 1e-28 * (a * a):
                raise ValueError("Compass-net folding locking: collinear parent points")
            u1 = (q1[0] - q0[0], q1[1] - q0[1], q1[2] - q0[2])
            u2 = (q2[0] - q0[0], q2[1] - q0[1], q2[2] - q0[2])
            u1xu2 = (
                u1[1] * u2[2] - u1[2] * u2[1],
                u1[2] * u2[0] - u1[0] * u2[2],
                u1[0] * u2[1] - u1[1] * u2[0],
            )
            delta_tilde = (q0[0] * u1xu2[0] + q0[1] * u1xu2[1] + q0[2] * u1xu2[2]) / r + u1xu2[2]
            if abs(delta_tilde) <= 1e-14 * a * math.sqrt(wt_sq):
                raise ValueError("Compass-net tangent coalescence on sphere")
            refl_scale = (2.0 * delta_tilde) / wt_sq
            chosen = (
                q0[0] - refl_scale * wt[0],
                q0[1] - refl_scale * wt[1],
                q0[2] - refl_scale * wt[2],
            )
            q_pts[i][j] = chosen
            if i <= m and j <= m:
                for ref in (q1, q2):
                    chord = math.sqrt(sum((chosen[c] - ref[c]) ** 2 for c in range(3)))
                    max_chord_err_m = max(max_chord_err_m, abs(chord - a))

    min_gamma_deg = float("inf")
    max_gamma_deg = float("-inf")
    orientation_valid = True
    chord_floor = 1e-14 * a
    for i in range(1, m + 1):
        for j in range(1, m + 1):
            qij = q_pts[i][j]
            n_hat = (qij[0] / r, qij[1] / r, 1.0 + qij[2] / r)
            tu = tuple(q_pts[i + 1][j][c] - q_pts[i - 1][j][c] for c in range(3))
            tv = tuple(q_pts[i][j + 1][c] - q_pts[i][j - 1][c] for c in range(3))
            len_u = math.sqrt(sum(c * c for c in tu))
            len_v = math.sqrt(sum(c * c for c in tv))
            if len_u <= chord_floor or len_v <= chord_floor:
                raise ValueError("Degenerate tangent chord in compass net")
            cross_uv = (
                tu[1] * tv[2] - tu[2] * tv[1],
                tu[2] * tv[0] - tu[0] * tv[2],
                tu[0] * tv[1] - tu[1] * tv[0],
            )
            jac_sign = cross_uv[0] * n_hat[0] + cross_uv[1] * n_hat[1] + cross_uv[2] * n_hat[2]
            if jac_sign <= 0.0:
                orientation_valid = False
            cos_g = sum(tu[c] * tv[c] for c in range(3)) / (len_u * len_v)
            gamma_ij = math.degrees(math.acos(max(-1.0, min(1.0, cos_g))))
            min_gamma_deg = min(min_gamma_deg, gamma_ij)
            max_gamma_deg = max(max_gamma_deg, gamma_ij)

    def _geodesic_curvature_u_at(i: int, j: int) -> float:
        qm = (-q_pts[1][j][0], q_pts[1][j][1], q_pts[1][j][2]) if i == 0 else q_pts[i - 1][j]
        qc = q_pts[i][j]
        qp = q_pts[i + 1][j]
        c1 = (qc[0] - qm[0], qc[1] - qm[1], qc[2] - qm[2])
        c2 = (qp[0] - qc[0], qp[1] - qc[1], qp[2] - qc[2])
        c_span = (c1[0] + c2[0], c1[1] + c2[1], c1[2] + c2[2])
        c1xc2 = (
            c1[1] * c2[2] - c1[2] * c2[1],
            c1[2] * c2[0] - c1[0] * c2[2],
            c1[0] * c2[1] - c1[1] * c2[0],
        )
        n_hat = (qc[0] / r, qc[1] / r, 1.0 + qc[2] / r)
        denom = (
            math.sqrt(sum(v * v for v in c1))
            * math.sqrt(sum(v * v for v in c2))
            * math.sqrt(sum(v * v for v in c_span))
        )
        if denom <= chord_floor ** 3:
            return 0.0
        geod_turn = abs(c1xc2[0] * n_hat[0] + c1xc2[1] * n_hat[1] + c1xc2[2] * n_hat[2])
        return (2.0 * geod_turn) / denom

    max_kappa_g = max(_geodesic_curvature_u_at(i, j) for i in range(m + 1) for j in range(m + 1))
    midedge_kappa_g = _geodesic_curvature_u_at(0, m)
    corner_kappa_g = _geodesic_curvature_u_at(m, m)

    tu_c = tuple(q_pts[m + 1][m][c] - q_pts[m - 1][m][c] for c in range(3))
    tv_c = tuple(q_pts[m][m + 1][c] - q_pts[m][m - 1][c] for c in range(3))
    cos_c = sum(tu_c[c] * tv_c[c] for c in range(3)) / (
        math.sqrt(sum(c * c for c in tu_c)) * math.sqrt(sum(c * c for c in tv_c))
    )
    gamma_corner_deg = math.degrees(math.acos(max(-1.0, min(1.0, cos_c))))
    scissor_ok = orientation_valid and (min_gamma_deg >= g_min) and (max_gamma_deg <= 180.0 - g_min)
    return {
        "orientation_valid": orientation_valid,
        "scissor_within_bounds": scissor_ok,
        "gamma_corner_deg": gamma_corner_deg,
        "shear_angle_deg": 90.0 - gamma_corner_deg,
        "min_gamma_deg": min_gamma_deg,
        "max_gamma_deg": max_gamma_deg,
        "max_chord_err_m": max_chord_err_m,
        "max_kappa_g_3d_m_inv": max_kappa_g,
        "midedge_kappa_g_3d_m_inv": midedge_kappa_g,
        "corner_kappa_g_3d_m_inv": corner_kappa_g,
        "meridian_span_m": 2.0 * q_pts[m][0][0],
        "crown_rise_m": -q_pts[m][0][2],
        "corner_drop_m": -q_pts[m][m][2],
        "geodesic_half_arc_m": m * r * dtheta,
    }


def solve_chebyshev_sine_gordon_pde(
    radius_m: float = RADIUS_M,
    arc_max_m: float = 10.00026043,
    steps: int = 200,
) -> dict[str, float]:
    """Solve d^2(gamma)/(du dv) = -(1 / R^2) sin(gamma) on [0, arc_max_m]^2."""
    r = _require_finite_float(radius_m, "radius_m")
    s_max = _require_finite_float(arc_max_m, "arc_max_m")
    n_st = _require_int(steps, "steps", 20)
    if r <= 0.0 or s_max <= 0.0:
        raise ValueError("radius_m and arc_max_m must be positive")
    h = s_max / n_st
    inv_r2 = 1.0 / (r * r)
    grid = [[math.pi / 2.0 for _ in range(n_st + 1)] for _ in range(n_st + 1)]
    for i in range(1, n_st + 1):
        for j in range(1, n_st + 1):
            g_pred = (
                grid[i][j - 1]
                + grid[i - 1][j]
                - grid[i - 1][j - 1]
                - (h * h) * inv_r2 * math.sin(grid[i - 1][j - 1])
            )
            for _ in range(3):
                rhs = -0.25 * inv_r2 * (
                    math.sin(grid[i - 1][j - 1])
                    + math.sin(grid[i][j - 1])
                    + math.sin(grid[i - 1][j])
                    + math.sin(g_pred)
                )
                g_pred = grid[i][j - 1] + grid[i - 1][j] - grid[i - 1][j - 1] + (h * h) * rhs
            grid[i][j] = g_pred
    gamma_pde_deg = math.degrees(grid[n_st][n_st])
    dgamma_corner = abs(1.5 * grid[n_st][n_st] - 2.0 * grid[n_st - 1][n_st] + 0.5 * grid[n_st - 2][n_st]) / h
    dgamma_midedge = abs(-1.5 * grid[0][n_st] + 2.0 * grid[1][n_st] - 0.5 * grid[2][n_st]) / h
    return {
        "gamma_corner_pde_deg": gamma_pde_deg,
        "midedge_kappa_g_pde_m_inv": dgamma_midedge,
        "corner_kappa_g_pde_m_inv": dgamma_corner,
    }


def solve_interlayer_slip_bvp_stiffness(
    e_pa: float,
    a1_m2: float,
    i1_m4: float,
    arm_sym_m: float,
    k_ser_n_m: float,
    s_b_m: float,
    l_eff_m: float,
    n_intervals: int = 600,
) -> float:
    """Solve 2nd-order interlayer axial-force BVP under half-sine moment via h^2-scaled finite differences."""
    n_int = _require_int(n_intervals, "n_intervals", 200)
    if (n_int % 2) != 0:
        raise ValueError("n_intervals must be an even integer >= 200")
    ei_0 = 2.0 * e_pa * i1_m4
    if k_ser_n_m <= 0.0:
        return ei_0
    d_c = 2.0 * arm_sym_m
    ea_half = 0.5 * e_pa * a1_m2
    k_smeared = k_ser_n_m / s_b_m
    alpha2 = k_smeared * (1.0 / ea_half + (d_c * d_c) / ei_0)
    h = l_eff_m / n_int
    h2 = h * h
    m_int = n_int - 1
    diag = [2.0 + alpha2 * h2] * m_int
    off = [-1.0] * (m_int - 1)
    rhs_scale = h2 * k_smeared * d_c / ei_0
    rhs = [rhs_scale * math.sin(math.pi * (idx + 1) / n_int) for idx in range(m_int)]
    n_axial = _solve_tridiagonal(diag, off, off, rhs)
    mid_idx = m_int // 2
    kappa_mid = (1.0 - d_c * n_axial[mid_idx]) / ei_0
    return 1.0 / kappa_mid


# Cached reference compass geometry on the fixed R = 20.0 m, a = 0.50 m, n_half = 20 grid.
_REF_COMPASS = build_compass_sphere_grid()
REF_MAX_KAPPA_G_M_INV = float(_REF_COMPASS["max_kappa_g_3d_m_inv"])
REF_CORNER_KAPPA_G_M_INV = float(_REF_COMPASS["corner_kappa_g_3d_m_inv"])


def evaluate_gridshell_state(
    k_ser_kn_mm: float = DEFAULT_K_SER_KN_MM,
    lath_depth_mm: float = DEFAULT_DEPTH_MM,
    *,
    radius_m: float = RADIUS_M,
    lath_spacing_m: float = LATH_SPACING_M,
    n_half: int = N_HALF,
    lath_width_mm: float = LATH_WIDTH_MM,
    shear_block_spacing_m: float = SHEAR_BLOCK_SPACING_M,
    timber_e0_gpa: float = TIMBER_E0_GPA,
    timber_fmk_mpa: float = TIMBER_FMK_MPA,
    forming_stress_ratio: float = FORMING_STRESS_RATIO,
    knockdown_gamma: float = KNOCKDOWN_GAMMA,
    service_load_kn_m2: float = SERVICE_LOAD_KN_M2,
    bvp_intervals: int = 600,
    planted_defect: str = "",
) -> dict[str, float | bool | str]:
    """Evaluate forming stress, slip-coupled rib stiffness, and braced-shell buckling ratio."""
    if isinstance(planted_defect, bool) or not isinstance(planted_defect, str) or planted_defect not in VALID_DEFECTS:
        raise ValueError(f"planted_defect must be one of {VALID_DEFECTS!r}")
    k_ser = _require_finite_float(k_ser_kn_mm, "k_ser_kn_mm")
    d_mm = _require_finite_float(lath_depth_mm, "lath_depth_mm")
    r = _require_finite_float(radius_m, "radius_m")
    a = _require_finite_float(lath_spacing_m, "lath_spacing_m")
    m = _require_int(n_half, "n_half", 2)
    b_mm = _require_finite_float(lath_width_mm, "lath_width_mm")
    s_b = _require_finite_float(shear_block_spacing_m, "shear_block_spacing_m")
    e0_gpa = _require_finite_float(timber_e0_gpa, "timber_e0_gpa")
    fmk_mpa = _require_finite_float(timber_fmk_mpa, "timber_fmk_mpa")
    f_ratio = _require_finite_float(forming_stress_ratio, "forming_stress_ratio")
    g_kd = _require_finite_float(knockdown_gamma, "knockdown_gamma")
    q_serv = _require_finite_float(service_load_kn_m2, "service_load_kn_m2")
    n_bvp = _require_int(bvp_intervals, "bvp_intervals", 200)
    if (n_bvp % 2) != 0:
        raise ValueError("bvp_intervals must be an even integer >= 200")
    if k_ser < 0.0:
        raise ValueError("Shear-block slip modulus k_ser_kn_mm must be >= 0")
    if d_mm <= 0.0 or b_mm <= 0.0:
        raise ValueError("Lath cross-section dimensions must be positive")
    if e0_gpa <= 0.0 or fmk_mpa <= 0.0 or q_serv <= 0.0:
        raise ValueError("Modulus, strength, and service load must be positive")
    if not (0.0 < f_ratio <= 1.0) or not (0.0 < g_kd <= 1.0):
        raise ValueError("Stress and knockdown ratios must lie in (0, 1]")
    l_eff_m = m * a
    if s_b <= 0.0 or s_b > 0.5 * l_eff_m:
        raise ValueError("shear_block_spacing_m must satisfy 0 < s_b <= 0.5 * chord_half_length")

    if r == RADIUS_M and a == LATH_SPACING_M and m == N_HALF:
        max_kappa_g = REF_MAX_KAPPA_G_M_INV
        corner_kappa_g = REF_CORNER_KAPPA_G_M_INV
        gamma_corner_deg = float(_REF_COMPASS["gamma_corner_deg"])
        shear_angle_deg = float(_REF_COMPASS["shear_angle_deg"])
    else:
        comp = build_compass_sphere_grid(r, a, m)
        max_kappa_g = float(comp["max_kappa_g_3d_m_inv"])
        corner_kappa_g = float(comp["corner_kappa_g_3d_m_inv"])
        gamma_corner_deg = float(comp["gamma_corner_deg"])
        shear_angle_deg = float(comp["shear_angle_deg"])

    b_m = b_mm / 1000.0
    d_m = d_mm / 1000.0
    e_mpa = e0_gpa * 1000.0
    e_pa = e0_gpa * 1e9

    sigma_crown_mpa = 0.5 * e_mpa * d_m / r
    if planted_defect == "crown-only-forming":
        sigma_max_geod_mpa = 0.0
        sigma_corner_geod_mpa = 0.0
    else:
        sigma_max_geod_mpa = 0.5 * e_mpa * b_m * max_kappa_g
        sigma_corner_geod_mpa = 0.5 * e_mpa * b_m * corner_kappa_g
    sigma_max_biax_mpa = sigma_crown_mpa + sigma_max_geod_mpa
    sigma_corner_biax_mpa = sigma_crown_mpa + sigma_corner_geod_mpa
    sigma_limit_mpa = f_ratio * fmk_mpa
    forming_util = sigma_max_biax_mpa / sigma_limit_mpa
    within_forming = sigma_max_biax_mpa <= sigma_limit_mpa

    a1_m2 = b_m * d_m
    i1_m4 = b_m * (d_m ** 3) / 12.0
    arm_sym_m = d_m
    k_eff_kn_mm = 0.0 if planted_defect == "unlocked-slip" else k_ser
    k_ser_n_m = k_eff_kn_mm * 1e6

    if planted_defect == "rigid-steiner-lock":
        gamma_1 = 1.0
    else:
        num_slip = k_ser_n_m * (l_eff_m ** 2)
        den_slip = num_slip + (math.pi ** 2) * e_pa * a1_m2 * s_b
        gamma_1 = num_slip / den_slip if den_slip > 0.0 else 0.0
    gamma_eff = (2.0 * gamma_1) / (1.0 + gamma_1)

    ei_0_n_m2 = 2.0 * e_pa * i1_m4
    ei_rigid_n_m2 = 2.0 * e_pa * (i1_m4 + a1_m2 * (arm_sym_m ** 2))
    ei_eff_n_m2 = 2.0 * e_pa * (i1_m4 + gamma_eff * a1_m2 * (arm_sym_m ** 2))
    ei_bvp_n_m2 = solve_interlayer_slip_bvp_stiffness(
        e_pa=e_pa,
        a1_m2=a1_m2,
        i1_m4=i1_m4,
        arm_sym_m=arm_sym_m,
        k_ser_n_m=k_ser_n_m,
        s_b_m=s_b,
        l_eff_m=l_eff_m,
        n_intervals=n_bvp,
    )
    bvp_rel_err = abs(ei_eff_n_m2 - ei_bvp_n_m2) / ei_eff_n_m2
    gain_ratio = ei_eff_n_m2 / ei_0_n_m2

    b_mem_n_m = (2.0 * e_pa * a1_m2) / a
    d_eff_n_m = ei_eff_n_m2 / a
    d_unc_n_m = ei_0_n_m2 / a
    p_cr_cl_kn_m2 = (4.0 / (r ** 2)) * math.sqrt(b_mem_n_m * d_eff_n_m) / 1000.0
    p_cr_act_kn_m2 = g_kd * p_cr_cl_kn_m2
    p_cr_unc_kn_m2 = g_kd * ((4.0 / (r ** 2)) * math.sqrt(b_mem_n_m * d_unc_n_m) / 1000.0)
    sf_buckling = p_cr_act_kn_m2 / q_serv
    sf_uncoupled = p_cr_unc_kn_m2 / q_serv
    within_buckling = sf_buckling >= 3.0

    return {
        "k_ser_kn_mm": k_eff_kn_mm,
        "lath_depth_mm": d_mm,
        "gamma_corner_deg": gamma_corner_deg,
        "shear_angle_deg": shear_angle_deg,
        "max_kappa_g_3d_m_inv": max_kappa_g,
        "corner_kappa_g_3d_m_inv": corner_kappa_g,
        "sigma_crown_mpa": sigma_crown_mpa,
        "sigma_max_geod_mpa": sigma_max_geod_mpa,
        "sigma_corner_geod_mpa": sigma_corner_geod_mpa,
        "sigma_max_biax_mpa": sigma_max_biax_mpa,
        "sigma_corner_biax_mpa": sigma_corner_biax_mpa,
        "sigma_limit_mpa": sigma_limit_mpa,
        "forming_util": forming_util,
        "within_forming": within_forming,
        "gamma_1": gamma_1,
        "gamma_eff": gamma_eff,
        "ei_0_kn_m2": ei_0_n_m2 / 1e3,
        "ei_eff_kn_m2": ei_eff_n_m2 / 1e3,
        "ei_bvp_kn_m2": ei_bvp_n_m2 / 1e3,
        "ei_rigid_kn_m2": ei_rigid_n_m2 / 1e3,
        "bvp_rel_err": bvp_rel_err,
        "stiffness_gain": gain_ratio,
        "b_mem_mn_m": b_mem_n_m / 1e6,
        "d_eff_kn_m": d_eff_n_m / 1e3,
        "p_cr_cl_kn_m2": p_cr_cl_kn_m2,
        "p_cr_act_kn_m2": p_cr_act_kn_m2,
        "p_cr_unc_kn_m2": p_cr_unc_kn_m2,
        "sf_buckling": sf_buckling,
        "sf_uncoupled": sf_uncoupled,
        "within_buckling": within_buckling,
        "alert": not (within_forming and within_buckling),
    }


def format_readouts(res: dict[str, float | bool | str]) -> tuple[str, str, str, str]:
    """Exact readout strings shared with tools/folios/architecture/a17.py and src/modules/solvers.mjs."""
    within_form = bool(res["within_forming"])
    within_buck = bool(res["within_buckling"])
    gamma_str = fmt_fixed(float(res["gamma_corner_deg"]), 2)
    shear_str = fmt_fixed(float(res["shear_angle_deg"]), 2)
    sig_2 = fmt_fixed(float(res["sigma_max_biax_mpa"]), 2)
    lim_str = fmt_fixed(float(res["sigma_limit_mpa"]), 2)
    sig_str = fmt_fixed(float(res["sigma_max_biax_mpa"]), 3) if ((not within_form) and sig_2 == lim_str) else sig_2
    util_str = fmt_fixed(float(res["forming_util"]), 3)
    ei_eff_str = fmt_fixed(float(res["ei_eff_kn_m2"]), 3)
    ei_0_str = fmt_fixed(float(res["ei_0_kn_m2"]), 3)
    gain_str = fmt_fixed(float(res["stiffness_gain"]), 2)
    geff_str = fmt_fixed(float(res["gamma_eff"]), 4)
    sf_2 = fmt_fixed(float(res["sf_buckling"]), 2)
    sf_str = fmt_fixed(float(res["sf_buckling"]), 3) if ((not within_buck) and sf_2 == "3.00") else sf_2

    r0 = f"{gamma_str}° ({shear_str}° Shear · Floor 45.0° · Fixed Grid)"
    r1 = f"{sig_str} MPa {'≤' if within_form else '>'} {lim_str} MPa (Util {util_str}, model)"
    r2 = f"{ei_eff_str} kN·m² ({gain_str}× vs. {ei_0_str} Sliding · γ_eff = {geff_str})"
    if within_form and within_buck:
        r3 = f"SF = {sf_str} ≥ 3.00 · Within Forming & Buckling Bounds"
    elif (not within_form) and within_buck:
        r3 = f"SF = {sf_str} ≥ 3.00 · FORMING OVERSTRESS (> {lim_str} MPa)"
    elif within_form and (not within_buck):
        r3 = f"SF = {sf_str} < 3.00 · UNLOCKED SLIP BUCKLING DEFICIT"
    else:
        r3 = f"SF = {sf_str} < 3.00 · FORMING & BUCKLING DEFICIT"
    return r0, r1, r2, r3


class _ReadoutStripParser(HTMLParser):
    """Extract text inside .tp-readout-strip .tp-readout-v without regex tag filters."""

    def __init__(self) -> None:
        super().__init__()
        self.strip_depth = 0
        self.val_depth = 0
        self.buf: list[str] = []
        self.values: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = set((dict(attrs).get("class") or "").split())
        if self.strip_depth > 0:
            self.strip_depth += 1
        elif "tp-readout-strip" in classes:
            self.strip_depth = 1
        if self.strip_depth > 0:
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


def check_html_and_solver_parity(ref: dict[str, float | bool | str]) -> list[str]:
    errs: list[str] = []
    expected = list(format_readouts(ref))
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
        m_kg = re.search(r"A17_MAX_KAPPA_G\s*=\s*([0-9.eE+-]+)", js_txt)
        if not m_kg or abs(float(m_kg.group(1)) - REF_MAX_KAPPA_G_M_INV) > 1e-14:
            errs.append(f"solvers.mjs A17_MAX_KAPPA_G missing or drifted from {REF_MAX_KAPPA_G_M_INV:.17f}")
    else:
        errs.append("Missing src/modules/solvers.mjs")
    return errs


def run_checks(planted_defect: str = "") -> dict[str, object]:
    if isinstance(planted_defect, bool) or not isinstance(planted_defect, str) or planted_defect not in VALID_DEFECTS:
        raise ValueError(f"planted_defect must be one of {VALID_DEFECTS!r}")

    failures: list[str] = []
    comp = build_compass_sphere_grid()
    pde = solve_chebyshev_sine_gordon_pde(RADIUS_M, float(comp["geodesic_half_arc_m"]), steps=200)
    ref = evaluate_gridshell_state(DEFAULT_K_SER_KN_MM, DEFAULT_DEPTH_MM, planted_defect=planted_defect)

    # 1. Stage 1 kinematics & Chebyshev sine-Gordon PDE cross-check.
    gamma_diff = abs(float(comp["gamma_corner_deg"]) - pde["gamma_corner_pde_deg"])
    if not bool(comp["scissor_within_bounds"]):
        failures.append("Compass-net scissor angle fell outside admissible [45, 135] deg bounds")
    if float(comp["max_chord_err_m"]) > 1e-11 * LATH_SPACING_M:
        failures.append(f"Compass chord error {comp['max_chord_err_m']:.3e} m exceeded tolerance")
    if abs(float(comp["gamma_corner_deg"]) - 75.72) > 0.01:
        failures.append(f"Expected corner scissor angle 75.72 deg, got {comp['gamma_corner_deg']:.4f}")
    if gamma_diff > 0.005:
        failures.append(f"Compass vs Chebyshev sine-Gordon PDE angle gap {gamma_diff:.5f} deg > 0.005 deg")
    if not (float(comp["midedge_kappa_g_3d_m_inv"]) > float(comp["corner_kappa_g_3d_m_inv"])):
        failures.append("Perimeter mid-edge geodesic curvature did not exceed scissored corner curvature")

    # 2. Stage 2 forming stress window & overstress cliff at d >= 52.5 mm.
    if abs(float(ref["sigma_max_biax_mpa"]) - 17.88) > 0.01:
        failures.append(f"Expected default mid-edge biaxial forming stress 17.88 MPa, got {ref['sigma_max_biax_mpa']:.4f}")
    if abs(float(ref["sigma_corner_biax_mpa"]) - 17.80) > 0.01:
        failures.append(f"Expected default corner biaxial forming stress 17.80 MPa, got {ref['sigma_corner_biax_mpa']:.4f}")
    if not bool(ref["within_forming"]):
        failures.append("Default 40.0 mm laths failed forming stress check")
    thick_50 = evaluate_gridshell_state(DEFAULT_K_SER_KN_MM, 50.0, planted_defect=planted_defect)
    thick_525 = evaluate_gridshell_state(DEFAULT_K_SER_KN_MM, 52.5, planted_defect=planted_defect)
    if not bool(thick_50["within_forming"]):
        failures.append("50.0 mm laths should remain within 20.80 MPa forming limit")
    if bool(thick_525["within_forming"]):
        failures.append("52.5 mm laths did not trigger forming overstress above 20.80 MPa")

    # 3. Stage 3 slip-coupled stiffness vs 600-interval tridiagonal BVP solve.
    if abs(float(ref["gamma_1"]) - 0.7343) > 0.0005:
        failures.append(f"Expected gamma_1 = 0.7343, got {ref['gamma_1']:.6f}")
    if abs(float(ref["gamma_eff"]) - 0.8468) > 0.0005:
        failures.append(f"Expected gamma_eff = 0.8468, got {ref['gamma_eff']:.6f}")
    if abs(float(ref["ei_eff_kn_m2"]) - 65.480) > 0.005:
        failures.append(f"Expected EI_eff = 65.480 kN*m^2, got {ref['ei_eff_kn_m2']:.4f}")
    if abs(float(ref["stiffness_gain"]) - 11.16) > 0.01:
        failures.append(f"Expected stiffness gain 11.16x, got {ref['stiffness_gain']:.4f}")
    if float(ref["bvp_rel_err"]) > 1e-5:
        failures.append(f"Closed-form EI_eff vs tridiagonal BVP relative gap {ref['bvp_rel_err']:.3e} > 1e-5")

    # 4. Stage 4 braced-shell buckling ratio & unlocked negative control.
    if abs(float(ref["sf_buckling"]) - 5.30) > 0.01 or not bool(ref["within_buckling"]):
        failures.append(f"Expected locked buckling ratio 5.30 >= 3.00, got {ref['sf_buckling']:.4f}")
    unlocked = evaluate_gridshell_state(0.0, DEFAULT_DEPTH_MM, planted_defect=planted_defect)
    if abs(float(unlocked["sf_buckling"]) - 1.59) > 0.01 or bool(unlocked["within_buckling"]):
        failures.append(f"Unlocked K_ser = 0 should fail buckling at SF = 1.59, got {unlocked['sf_buckling']:.4f}")

    # 5. HTML & JS parity when pages exist (skipped when planted_defect alters ref readouts).
    if IN_REPO and not planted_defect:
        failures.extend(check_html_and_solver_parity(ref))

    return {
        "status": "FAIL" if failures else "PASS",
        "folio_id": "A.17",
        "planted_defect": planted_defect or None,
        "reference": {
            "corner_scissor_angle_deg": round(float(comp["gamma_corner_deg"]), 4),
            "chebyshev_pde_angle_deg": round(pde["gamma_corner_pde_deg"], 4),
            "pde_diff_deg": round(gamma_diff, 6),
            "meridian_span_m": round(float(comp["meridian_span_m"]), 3),
            "crown_rise_m": round(float(comp["crown_rise_m"]), 4),
            "corner_drop_m": round(float(comp["corner_drop_m"]), 4),
            "max_biaxial_forming_stress_mpa": round(float(ref["sigma_max_biax_mpa"]), 4),
            "corner_biaxial_forming_stress_mpa": round(float(ref["sigma_corner_biax_mpa"]), 4),
            "forming_limit_mpa": round(float(ref["sigma_limit_mpa"]), 2),
            "gamma_1": round(float(ref["gamma_1"]), 6),
            "gamma_eff": round(float(ref["gamma_eff"]), 6),
            "ei_uncoupled_kn_m2": round(float(ref["ei_0_kn_m2"]), 4),
            "ei_effective_kn_m2": round(float(ref["ei_eff_kn_m2"]), 4),
            "ei_bvp_kn_m2": round(float(ref["ei_bvp_kn_m2"]), 4),
            "bvp_rel_err": float(ref["bvp_rel_err"]),
            "stiffness_gain_ratio": round(float(ref["stiffness_gain"]), 4),
            "p_cr_actual_kn_m2": round(float(ref["p_cr_act_kn_m2"]), 4),
            "sf_buckling_locked": round(float(ref["sf_buckling"]), 4),
            "sf_buckling_unlocked": round(float(unlocked["sf_buckling"]), 4),
        },
        "printed_readouts": list(format_readouts(ref)),
        "failures": failures,
    }


def _parse_cli_defect(args: list[str]) -> str:
    allowed_nonempty = VALID_DEFECTS[1:]
    if not args:
        return ""
    if len(args) == 1 and args[0] == "--planted-defect":
        return "crown-only-forming"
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
        print(json.dumps({"status": "FAIL", "folio_id": "A.17", "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
