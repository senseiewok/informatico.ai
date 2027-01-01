#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.11: 3D polyhedral graphic statics, 2D Airy stress surface,
and separate exterior 8-13 um sky-cooling arithmetic.

Checks:
1. Direct 3D convex force polyhedron (Gamma*) and perpendicular 4-rib vault crown node (Gamma)
   (Rankine 1864, DOI 10.1080/14786446408643629; Akbarzadeh, Van Mele & Block 2015,
   DOI 10.1016/j.cad.2015.01.006):
   - Four symmetric compression ribs descend from crown (0, 0, f) to cardinal springings
     (+-L/2, 0, 0) and (0, +-L/2, 0) for L = 10.0 m, f = (f/L) * L under crown point load
     P = (0, 0, -P_mag) with P_mag = zeta_dual * P_0 (P_0 = 100.0 kN).
   - Dual 5-face square pyramid in force space (area scale k_F = 1.0 kN/u^2): square base of
     side s = sqrt(P_mag / k_F) (outward area vector (0, 0, -P_mag)) and apex (0, 0, h*) with
     h* = sqrt(P_mag / k_F) / (4 * (f/L)).
   - Directly from 3D vertex coordinates and triangle/quad cross products:
     * Exact Minkowski closure ||sum_{i=0}^4 a_i*||_2 < 1e-12 kN.
     * Exact orthogonality Gamma perp Gamma*: each paired side face normal matches its rib's
       compressive push unit vector (||u_k x n_k|| < 1e-12, |u_k . edge| < 1e-12).
     * Exact form-projected nodal equilibrium ||sum_{k=1}^4 (k_F * A_k*) * u_k + P||_2 < 1e-12 kN.
     * At defaults (zeta_dual = 1.15, f/L = 0.16, P = 115.0 kN): horizontal thrust per rib
       H_rib = 89.8438 kN (89.8 kN) and axial compression per rib N_rib = A_rib* = 94.3317 kN (94.3 kN).
   - -O-safe --planted-defect falsification halves pyramid apex height (h* -> 0.5 * h*): the
     polyhedron stays closed (||sum a_i*||_2 < 1e-12), proving closure alone is insufficient,
     while orthogonality Gamma perp Gamma*, area proportionality, and form-projected equilibrium fail.
2. Independent 2D Airy stress surface (Maxwell 1870, DOI 10.1017/S0080456800026351; Block &
   Ochsendorf 2007, Thrust Network Analysis) on a parabolic funicular membrane
   z(x, y) = f * (1 - (x^2 + y^2)/(L/2)^2) over circular footprint r <= L/2 = 5.0 m under
   uniform downward load w = zeta_dual * w_0 (w_0 = 10.0 kN/m^2, separate from the 3D 4-rib cell):
   - Tension-positive convention N_xx = Phi_yy, N_yy = Phi_xx, N_xy = -Phi_xy with
     Phi(x, y) = -0.5 * H_proj * (x^2 + y^2), H_proj = w * L / (16 * (f/L)).
   - Finite-difference Hessian matches analytic Phi_xx = Phi_yy = -H_proj < 0, Phi_xy = 0,
     trace tr(H_Phi) = -2 * H_proj < 0, det(H_Phi) = H_proj^2 > 0, and satisfies Pucher vertical
     equilibrium Phi_yy * z_xx - 2 * Phi_xy * z_xy + Phi_xx * z_yy = w to < 1e-9 kN/m^2.
   - At defaults (zeta_dual = 1.15, f/L = 0.16): H_proj = 44.9219 kN/m (44.92 kN/m),
     det(H_Phi) = +2017.97 (kN/m)^2 (+2018.0 (kN/m)^2).
   - Negative controls: hyperbolic saddle Phi_saddle (det < 0, fails Pucher) and convex tension
     bowl Phi_tension (det > 0 yet tr > 0, pure tension).
3. Exact rational (fractions.Fraction) separate exterior roof 8-13 um sky-cooling arithmetic
   (Raman et al. 2014, DOI 10.1038/nature13883; Mandal et al. 2018, DOI 10.1126/science.aat9513):
   - R_solar = 96/100 under I_sun = 890 W/m^2 absorbs 178/5 = 35.6 W/m^2.
   - Lumped illustrative sky exchange 134 W/m^2 at T_a = 303.15 K and assumed h_comb = 139/10
     gives q_net(T_a) = 492/5 = 98.4 W/m^2 and Delta T_eq = -984/139 = -7.0791 C (-7.08 C).
   - Negative control: R_solar = 0.80 < R_crit = 378/445 = 0.8494 yields net solar heating (-44.0 W/m^2).
4. Python mirror of the Browser Deep Lab bilingual EN / ES-MX readouts (cross-checked against
   src/modules/solvers.mjs in tests/test_a11_solver_parity.py).
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import json
import math
from typing import Any

SPAN_L_M = 10.0
P0_CROWN_KN = 100.0
W0_MEMBRANE_KN_M2 = 10.0
FORCE_AREA_SCALE_KN_PER_U2 = 1.0

ZETA_REF = 1.15
ZETA_MIN = 0.50
ZETA_MAX = 2.00
ZETA_STEP = 0.05

RISE_RATIO_REF = 0.16
RISE_RATIO_MIN = 0.08
RISE_RATIO_MAX = 0.30
RISE_RATIO_STEP = 0.01

R_SOLAR_EXACT = Fraction(96, 100)       # Mandal et al. 2018 porous P(VdF-HFP) solar reflectance
I_SUN_W_M2_EXACT = Fraction(890, 1)     # Mandal et al. 2018 direct solar irradiance (W/m^2)
Q_SKY_LUMPED_EXACT = Fraction(134, 1)   # Lumped illustrative sky exchange at T_a = 303.15 K (W/m^2)
H_COMB_EXACT = Fraction(139, 10)        # Assumed combined heat-transfer coefficient (13.9 W/(m^2*K))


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


def _js_to_fixed(val: float, digits: int) -> str:
    """Match JavaScript Number.prototype.toFixed(digits) half-away-from-zero formatting."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _js_round(val: float) -> int:
    """Match JavaScript Math.round(x) (half toward +infinity)."""
    x = _require_finite_real(val, "val")
    if x >= 0.0:
        f = math.floor(x)
        return int(f + 1.0) if (x - f) >= 0.5 else int(f)
    c = math.ceil(x)
    return int(c) if (c - x) <= 0.5 else int(c - 1.0)


def _sub(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _dot(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _norm(a: tuple[float, float, float]) -> float:
    return math.sqrt(_dot(a, a))


def _polygon_area_vector(verts: list[tuple[float, float, float]]) -> tuple[float, float, float]:
    """Compute oriented area vector 0.5 * sum (v_i - v_0) x (v_{i+1} - v_0) for a planar convex face."""
    v0 = verts[0]
    ax, ay, az = 0.0, 0.0, 0.0
    for idx in range(1, len(verts) - 1):
        c = _cross(_sub(verts[idx], v0), _sub(verts[idx + 1], v0))
        ax += 0.5 * c[0]
        ay += 0.5 * c[1]
        az += 0.5 * c[2]
    return (ax, ay, az)


def solve_3d_crown_polyhedron(
    zeta_dual: float = ZETA_REF,
    rise_ratio: float = RISE_RATIO_REF,
    *,
    span_l_m: float = SPAN_L_M,
    p0_kn: float = P0_CROWN_KN,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Directly build the 3D 4-rib vault crown form node (Gamma) and convex 5-face force pyramid (Gamma*)."""
    zeta = _require_positive(zeta_dual, "zeta_dual")
    r = _require_positive(rise_ratio, "rise_ratio")
    span = _require_positive(span_l_m, "span_l_m")
    p0 = _require_positive(p0_kn, "p0_kn")

    half_span = 0.5 * span
    crown_rise_m = r * span
    p_load_kn = zeta * p0

    # Form Diagram Gamma: crown at (0, 0, f), 4 cardinal springing supports at z = 0.
    # A compressive rib k pushes the crown node upward and inward along u_k = (crown - springing_k) / L_rib.
    crown = (0.0, 0.0, crown_rise_m)
    springings = [
        (-half_span, 0.0, 0.0),  # Rib 1 (-x springing -> pushes crown in +x, +z)
        (0.0, -half_span, 0.0),  # Rib 2 (-y springing -> pushes crown in +y, +z)
        (+half_span, 0.0, 0.0),  # Rib 3 (+x springing -> pushes crown in -x, +z)
        (0.0, +half_span, 0.0),  # Rib 4 (+y springing -> pushes crown in -y, +z)
    ]
    rib_push_dirs: list[tuple[float, float, float]] = []
    rib_lengths_m: list[float] = []
    for sp in springings:
        dv = _sub(crown, sp)
        length = _norm(dv)
        rib_lengths_m.append(length)
        rib_push_dirs.append((dv[0] / length, dv[1] / length, dv[2] / length))

    # Reciprocal Force Cell Gamma*: 5-face convex square pyramid in force space (1 u^2 = 1 kN).
    side_u = math.sqrt(p_load_kn / FORCE_AREA_SCALE_KN_PER_U2)
    h_star_u = side_u / (4.0 * r)
    if planted_defect:
        # Planted defect: halve pyramid apex height. Polyhedron stays closed, but Gamma perp Gamma* fails.
        h_star_u *= 0.5

    half_s = 0.5 * side_u
    v1 = (+half_s, +half_s, 0.0)
    v2 = (-half_s, +half_s, 0.0)
    v3 = (-half_s, -half_s, 0.0)
    v4 = (+half_s, -half_s, 0.0)
    apex = (0.0, 0.0, h_star_u)

    # Faces ordered with outward normals matching (P_load, Rib 1 +x, Rib 2 +y, Rib 3 -x, Rib 4 -y)
    base_face = [v1, v4, v3, v2]  # outward normal (0, 0, -1)
    side_faces = [
        [v4, v1, apex],  # +x face -> paired with Rib 1 (springing at -x, push in +x, +z)
        [v1, v2, apex],  # +y face -> paired with Rib 2 (springing at -y, push in +y, +z)
        [v2, v3, apex],  # -x face -> paired with Rib 3 (springing at +x, push in -x, +z)
        [v3, v4, apex],  # -y face -> paired with Rib 4 (springing at +y, push in -y, +z)
    ]

    base_vec = _polygon_area_vector(base_face)
    side_vecs = [_polygon_area_vector(face) for face in side_faces]
    all_vecs = [base_vec] + side_vecs

    # 1. Minkowski polyhedral closure sum a_i*
    closure_vec = (
        sum(v[0] for v in all_vecs),
        sum(v[1] for v in all_vecs),
        sum(v[2] for v in all_vecs),
    )
    closure_residual_kn = FORCE_AREA_SCALE_KN_PER_U2 * _norm(closure_vec)

    # 2. Perpendicularity Gamma perp Gamma* and face-area-driven form equilibrium
    max_cross_err = 0.0
    max_edge_orthog_err = 0.0
    max_normal_diff = 0.0
    form_force_sum = [0.0, 0.0, -p_load_kn]
    face_areas_kn: list[float] = []
    for k, (face, avec, u_k) in enumerate(zip(side_faces, side_vecs, rib_push_dirs)):
        area_u2 = _norm(avec)
        force_kn = FORCE_AREA_SCALE_KN_PER_U2 * area_u2
        face_areas_kn.append(force_kn)
        n_k = (avec[0] / area_u2, avec[1] / area_u2, avec[2] / area_u2)
        max_cross_err = max(max_cross_err, _norm(_cross(u_k, n_k)))
        max_normal_diff = max(max_normal_diff, _norm(_sub(u_k, n_k)))
        for e_idx in range(len(face)):
            edge = _sub(face[(e_idx + 1) % len(face)], face[e_idx])
            e_len = _norm(edge)
            max_edge_orthog_err = max(max_edge_orthog_err, abs(_dot(u_k, edge)) / e_len)
        form_force_sum[0] += force_kn * u_k[0]
        form_force_sum[1] += force_kn * u_k[1]
        form_force_sum[2] += force_kn * u_k[2]

    form_equilibrium_residual_kn = _norm((form_force_sum[0], form_force_sum[1], form_force_sum[2]))

    # Closed-form statics for the 4-rib crown joint
    h_rib_kn = p_load_kn / (8.0 * r)
    v_rib_kn = 0.25 * p_load_kn
    n_rib_closed_form_kn = math.sqrt(h_rib_kn * h_rib_kn + v_rib_kn * v_rib_kn)

    return {
        "zeta_dual": zeta,
        "rise_ratio": r,
        "span_l_m": span,
        "crown_rise_m": crown_rise_m,
        "crown_load_p_kn": p_load_kn,
        "dual_base_side_u": side_u,
        "dual_apex_height_u": h_star_u,
        "dual_base_area_kn": FORCE_AREA_SCALE_KN_PER_U2 * _norm(base_vec),
        "dual_side_area_kn": face_areas_kn[0],
        "h_rib_kn": h_rib_kn,
        "v_rib_kn": v_rib_kn,
        "n_rib_closed_form_kn": n_rib_closed_form_kn,
        "rib_length_m": rib_lengths_m[0],
        "closure_residual_kn": closure_residual_kn,
        "max_cross_orthogonality_err": max_cross_err,
        "max_edge_orthogonality_err": max_edge_orthog_err,
        "max_normal_alignment_err": max_normal_diff,
        "form_equilibrium_residual_kn": form_equilibrium_residual_kn,
    }


def solve_2d_airy_membrane(
    zeta_dual: float = ZETA_REF,
    rise_ratio: float = RISE_RATIO_REF,
    *,
    span_l_m: float = SPAN_L_M,
    w0_kn_m2: float = W0_MEMBRANE_KN_M2,
    mode: str = "concave",
) -> dict[str, Any]:
    """Verify 2D Airy stress surface and Pucher equilibrium on circular parabolic shell r <= L/2."""
    zeta = _require_positive(zeta_dual, "zeta_dual")
    r = _require_positive(rise_ratio, "rise_ratio")
    span = _require_positive(span_l_m, "span_l_m")
    w0 = _require_positive(w0_kn_m2, "w0_kn_m2")
    if mode not in ("concave", "saddle", "tension"):
        raise ValueError(f"mode must be 'concave', 'saddle', or 'tension', got {mode!r}")

    w_kn_m2 = zeta * w0
    half_span = 0.5 * span
    crown_rise_m = r * span
    h_proj_kn_m = (w_kn_m2 * span) / (16.0 * r)

    def z_vault(x: float, y: float) -> float:
        return crown_rise_m * (1.0 - (x * x + y * y) / (half_span * half_span))

    def phi_airy(x: float, y: float) -> float:
        if mode == "concave":
            return -0.5 * h_proj_kn_m * (x * x + y * y)
        if mode == "saddle":
            return 0.5 * h_proj_kn_m * (x * x - y * y)
        return 0.5 * h_proj_kn_m * (x * x + y * y)

    # Central finite-difference Hessians at an interior off-center point (x0, y0) inside r < L/2
    x0, y0, dh = 1.25, -0.75, 0.05
    phi_xx = (phi_airy(x0 + dh, y0) - 2.0 * phi_airy(x0, y0) + phi_airy(x0 - dh, y0)) / (dh * dh)
    phi_yy = (phi_airy(x0, y0 + dh) - 2.0 * phi_airy(x0, y0) + phi_airy(x0, y0 - dh)) / (dh * dh)
    phi_xy = (
        phi_airy(x0 + dh, y0 + dh)
        - phi_airy(x0 + dh, y0 - dh)
        - phi_airy(x0 - dh, y0 + dh)
        + phi_airy(x0 - dh, y0 - dh)
    ) / (4.0 * dh * dh)

    z_xx = (z_vault(x0 + dh, y0) - 2.0 * z_vault(x0, y0) + z_vault(x0 - dh, y0)) / (dh * dh)
    z_yy = (z_vault(x0, y0 + dh) - 2.0 * z_vault(x0, y0) + z_vault(x0, y0 - dh)) / (dh * dh)
    z_xy = (
        z_vault(x0 + dh, y0 + dh)
        - z_vault(x0 + dh, y0 - dh)
        - z_vault(x0 - dh, y0 + dh)
        + z_vault(x0 - dh, y0 - dh)
    ) / (4.0 * dh * dh)

    # Tension-positive projected stress resultants (kN/m): N_xx = Phi_yy, N_yy = Phi_xx, N_xy = -Phi_xy
    n_xx = phi_yy
    n_yy = phi_xx
    n_xy = -phi_xy
    trace_hessian = phi_xx + phi_yy
    det_hessian = phi_xx * phi_yy - phi_xy * phi_xy
    pucher_lhs = n_xx * z_xx + 2.0 * n_xy * z_xy + n_yy * z_yy
    pucher_residual = abs(pucher_lhs - w_kn_m2)

    is_pure_compression = (phi_xx < 0.0) and (phi_yy < 0.0) and (trace_hessian < 0.0) and (det_hessian > 0.0)
    return {
        "mode": mode,
        "w_kn_m2": w_kn_m2,
        "h_proj_kn_m": h_proj_kn_m,
        "n_xx_kn_m": n_xx,
        "n_yy_kn_m": n_yy,
        "n_xy_kn_m": n_xy,
        "trace_h_phi_kn_m": trace_hessian,
        "det_h_phi_kn_m_sq": det_hessian,
        "z_xx_m_inv": z_xx,
        "z_yy_m_inv": z_yy,
        "pucher_lhs_kn_m2": pucher_lhs,
        "pucher_residual_kn_m2": pucher_residual,
        "is_pure_compression": is_pure_compression,
    }


def evaluate_sky_cooling_exact(r_solar: Fraction = R_SOLAR_EXACT) -> dict[str, Fraction]:
    """Rational exterior roof-only 8-13 um sky-cooling arithmetic (lumped illustrative sky exchange)."""
    if not isinstance(r_solar, Fraction):
        raise ValueError(f"r_solar must be a Fraction, got {r_solar!r}")
    if r_solar < 0 or r_solar > 1:
        raise ValueError(f"r_solar must lie in [0, 1], got {r_solar}")
    q_solar_abs = (Fraction(1, 1) - r_solar) * I_SUN_W_M2_EXACT
    q_net = Q_SKY_LUMPED_EXACT - q_solar_abs
    delta_t_c = -q_net / H_COMB_EXACT
    r_crit = Fraction(1, 1) - Q_SKY_LUMPED_EXACT / I_SUN_W_M2_EXACT
    return {
        "q_solar_abs_w_m2": q_solar_abs,
        "q_sky_net_w_m2": Q_SKY_LUMPED_EXACT,
        "q_net_w_m2": q_net,
        "delta_t_eq_c": delta_t_c,
        "r_solar_crossover": r_crit,
    }


def evaluate_a11_browser_slider(
    zeta_dual: float = ZETA_REF,
    rise_ratio: float = RISE_RATIO_REF,
    *,
    strict: bool = False,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/solvers.mjs slug === 'a11' bilingual Deep Lab readouts."""
    raw_z = _require_finite_real(zeta_dual, "zeta_dual")
    raw_r = _require_finite_real(rise_ratio, "rise_ratio")
    if strict:
        if not (ZETA_MIN <= raw_z <= ZETA_MAX):
            raise ValueError(f"zeta_dual {raw_z} outside [{ZETA_MIN}, {ZETA_MAX}]")
        if not (RISE_RATIO_MIN <= raw_r <= RISE_RATIO_MAX):
            raise ValueError(f"rise_ratio {raw_r} outside [{RISE_RATIO_MIN}, {RISE_RATIO_MAX}]")

    z_val = min(ZETA_MAX, max(ZETA_MIN, _js_round(raw_z * 20.0) / 20.0))
    r_val = min(RISE_RATIO_MAX, max(RISE_RATIO_MIN, _js_round(raw_r * 100.0) / 100.0))

    poly = solve_3d_crown_polyhedron(zeta_dual=z_val, rise_ratio=r_val, planted_defect=planted_defect)
    airy = solve_2d_airy_membrane(zeta_dual=z_val, rise_ratio=r_val, mode="concave")
    cool = evaluate_sky_cooling_exact(R_SOLAR_EXACT)

    h_proj = airy["h_proj_kn_m"]
    det_h = airy["det_h_phi_kn_m_sq"]
    n_rib = poly["dual_side_area_kn"]
    h_rib = poly["h_rib_kn"]
    q_net = float(cool["q_net_w_m2"])
    dt_eq = float(cool["delta_t_eq_c"])

    h_proj_txt = _js_to_fixed(h_proj, 2)
    det_txt = _js_to_fixed(det_h, 1)
    n_rib_txt = _js_to_fixed(n_rib, 1)
    h_rib_txt = _js_to_fixed(h_rib, 1)
    q_net_txt = _js_to_fixed(q_net, 1)
    dt_abs_txt = _js_to_fixed(abs(dt_eq), 2)

    readouts_en = (
        f"\u2212{h_proj_txt} kN/m \u00b7 det(H_\u03a6) = +{det_txt} (kN/m)\u00b2",
        f"Rib N = {n_rib_txt} kN \u00b7 Thrust H = {h_rib_txt} kN (\u0393 \u22a5 \u0393*)",
        f"{q_net_txt} W/m\u00b2 at T_a \u00b7 \u0394T_eq \u2248 \u2212{dt_abs_txt} \u00b0C (Fixed Roof Calc)",
        "EXPLANATORY MODEL \u00b7 NOT A DESIGN METHOD",
    )
    readouts_es = (
        f"\u2212{h_proj_txt} kN/m \u00b7 det(H_\u03a6) = +{det_txt} (kN/m)\u00b2",
        f"Nervio N = {n_rib_txt} kN \u00b7 Empuje H = {h_rib_txt} kN (\u0393 \u22a5 \u0393*)",
        f"{q_net_txt} W/m\u00b2 a T_a \u00b7 \u0394T_eq \u2248 \u2212{dt_abs_txt} \u00b0C (C\u00e1lculo Fijo Azotea)",
        "MODELO EXPLICATIVO \u00b7 NO ES M\u00c9TODO DE DISE\u00d1O",
    )
    return {
        "zeta_dual": z_val,
        "rise_ratio": r_val,
        "h_proj_kn_m": h_proj,
        "det_h_phi_kn_m_sq": det_h,
        "n_rib_kn": n_rib,
        "h_rib_kn": h_rib,
        "q_net_w_m2": q_net,
        "delta_t_eq_c": dt_eq,
        "readouts": readouts_en,
        "readouts_es": readouts_es,
        "data_alert": "false",
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    # 1. Direct 3D convex force polyhedron (Gamma*) & 4-rib crown equilibrium (Gamma)
    poly_ref = solve_3d_crown_polyhedron(
        zeta_dual=ZETA_REF,
        rise_ratio=RISE_RATIO_REF,
        planted_defect=planted_defect,
    )
    if poly_ref["closure_residual_kn"] > 1e-12:
        errs.append(f"Minkowski polyhedral closure residual too large: {poly_ref['closure_residual_kn']:.3e} kN")
    if poly_ref["max_cross_orthogonality_err"] > 1e-12:
        errs.append(
            f"3D face-to-rib orthogonality ||u_k x n_k|| failed: {poly_ref['max_cross_orthogonality_err']:.6f}"
        )
    if poly_ref["max_edge_orthogonality_err"] > 1e-12:
        errs.append(
            f"3D face-edge perpendicularity |u_k . edge| failed: {poly_ref['max_edge_orthogonality_err']:.6f}"
        )
    if poly_ref["form_equilibrium_residual_kn"] > 1e-11:
        errs.append(
            f"3D form-projected nodal equilibrium ||sum A_k* u_k + P|| failed: "
            f"{poly_ref['form_equilibrium_residual_kn']:.6f} kN"
        )
    if abs(poly_ref["dual_side_area_kn"] - poly_ref["n_rib_closed_form_kn"]) > 1e-10:
        errs.append(
            f"dual face area ({poly_ref['dual_side_area_kn']:.4f} kN) diverged from closed-form rib force "
            f"({poly_ref['n_rib_closed_form_kn']:.4f} kN)"
        )
    if abs(poly_ref["h_rib_kn"] - 89.84375) > 1e-10:
        errs.append(f"default horizontal rib thrust mismatch: {poly_ref['h_rib_kn']:.6f}")
    if abs(poly_ref["dual_side_area_kn"] - 94.33165913) > 1e-6:
        errs.append(f"default rib compression mismatch: {poly_ref['dual_side_area_kn']:.6f}")

    # Monotonicity check: steeper rise (0.30) must reduce thrust vs shallow rise (0.08)
    poly_shallow = solve_3d_crown_polyhedron(zeta_dual=ZETA_REF, rise_ratio=RISE_RATIO_MIN)
    poly_steep = solve_3d_crown_polyhedron(zeta_dual=ZETA_REF, rise_ratio=RISE_RATIO_MAX)
    if not (poly_shallow["h_rib_kn"] > poly_ref["h_rib_kn"] > poly_steep["h_rib_kn"]):
        errs.append("horizontal thrust monotonicity with f/L failed")

    # 2. 2D Airy stress surface & Pucher equilibrium + negative controls (saddle and convex tension)
    airy_ref = solve_2d_airy_membrane(zeta_dual=ZETA_REF, rise_ratio=RISE_RATIO_REF, mode="concave")
    if not airy_ref["is_pure_compression"]:
        errs.append(f"concave Airy surface failed negative-definite compression check: {airy_ref}")
    if airy_ref["pucher_residual_kn_m2"] > 1e-9:
        errs.append(f"2D Pucher equilibrium residual too large: {airy_ref['pucher_residual_kn_m2']:.3e}")
    if abs(airy_ref["h_proj_kn_m"] - 44.921875) > 1e-10:
        errs.append(f"2D projected thrust mismatch: {airy_ref['h_proj_kn_m']:.6f}")
    if abs(airy_ref["det_h_phi_kn_m_sq"] - (44.921875 ** 2)) > 1e-6:
        errs.append(f"2D Airy Hessian determinant mismatch: {airy_ref['det_h_phi_kn_m_sq']:.6f}")

    airy_saddle = solve_2d_airy_membrane(zeta_dual=ZETA_REF, rise_ratio=RISE_RATIO_REF, mode="saddle")
    if airy_saddle["is_pure_compression"] or airy_saddle["det_h_phi_kn_m_sq"] >= 0.0:
        errs.append(f"saddle negative control failed: {airy_saddle}")
    if airy_saddle["pucher_residual_kn_m2"] < 1.0:
        errs.append(f"saddle negative control unexpectedly satisfied Pucher: {airy_saddle['pucher_residual_kn_m2']}")

    airy_tension = solve_2d_airy_membrane(zeta_dual=ZETA_REF, rise_ratio=RISE_RATIO_REF, mode="tension")
    if airy_tension["is_pure_compression"] or airy_tension["trace_h_phi_kn_m"] <= 0.0:
        errs.append(f"convex tension bowl negative control failed: {airy_tension}")

    # 3. Exact rational exterior roof-only 8-13 um sky-cooling arithmetic + heating crossover control
    cool_ref = evaluate_sky_cooling_exact(R_SOLAR_EXACT)
    if cool_ref["q_solar_abs_w_m2"] != Fraction(178, 5):
        errs.append(f"solar absorption mismatch: {cool_ref['q_solar_abs_w_m2']}")
    if cool_ref["q_net_w_m2"] != Fraction(492, 5):
        errs.append(f"net roof cooling flux mismatch: {cool_ref['q_net_w_m2']}")
    if cool_ref["delta_t_eq_c"] != Fraction(-984, 139):
        errs.append(f"roof equilibrium drop mismatch: {cool_ref['delta_t_eq_c']}")
    if cool_ref["r_solar_crossover"] != Fraction(378, 445):
        errs.append(f"solar reflectance crossover mismatch: {cool_ref['r_solar_crossover']}")
    cool_low = evaluate_sky_cooling_exact(Fraction(4, 5))
    if cool_low["q_net_w_m2"] != Fraction(-44, 1):
        errs.append(f"low-reflectance R=0.80 negative control mismatch: {cool_low['q_net_w_m2']}")

    # 4. Browser Deep Lab EN / ES-MX baseline readout parity
    b_def = evaluate_a11_browser_slider(ZETA_REF, RISE_RATIO_REF, strict=True, planted_defect=planted_defect)
    if b_def["readouts"] != (
        "\u221244.92 kN/m \u00b7 det(H_\u03a6) = +2018.0 (kN/m)\u00b2",
        "Rib N = 94.3 kN \u00b7 Thrust H = 89.8 kN (\u0393 \u22a5 \u0393*)",
        "98.4 W/m\u00b2 at T_a \u00b7 \u0394T_eq \u2248 \u22127.08 \u00b0C (Fixed Roof Calc)",
        "EXPLANATORY MODEL \u00b7 NOT A DESIGN METHOD",
    ):
        errs.append(f"browser Deep Lab EN baseline readout mismatch: {b_def['readouts']}")
    if b_def["readouts_es"] != (
        "\u221244.92 kN/m \u00b7 det(H_\u03a6) = +2018.0 (kN/m)\u00b2",
        "Nervio N = 94.3 kN \u00b7 Empuje H = 89.8 kN (\u0393 \u22a5 \u0393*)",
        "98.4 W/m\u00b2 a T_a \u00b7 \u0394T_eq \u2248 \u22127.08 \u00b0C (C\u00e1lculo Fijo Azotea)",
        "MODELO EXPLICATIVO \u00b7 NO ES M\u00c9TODO DE DISE\u00d1O",
    ):
        errs.append(f"browser Deep Lab ES-MX baseline readout mismatch: {b_def['readouts_es']}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.11",
        "model_scope": "explanatory_polyhedral_statics_airy_and_roof_cooling_not_for_design",
        "default_summary": {
            "zeta_dual": ZETA_REF,
            "rise_ratio": RISE_RATIO_REF,
            "span_l_m": SPAN_L_M,
            "crown_load_p_kn": round(poly_ref["crown_load_p_kn"], 4),
            "h_rib_kn": round(poly_ref["h_rib_kn"], 4),
            "n_rib_kn": round(poly_ref["dual_side_area_kn"], 4),
            "closure_residual_kn": poly_ref["closure_residual_kn"],
            "h_proj_kn_m": round(airy_ref["h_proj_kn_m"], 4),
            "det_h_phi_kn_m_sq": round(airy_ref["det_h_phi_kn_m_sq"], 2),
            "q_solar_abs_w_m2": float(cool_ref["q_solar_abs_w_m2"]),
            "q_net_w_m2": float(cool_ref["q_net_w_m2"]),
            "delta_t_eq_c": round(float(cool_ref["delta_t_eq_c"]), 4),
            "r_solar_crossover": round(float(cool_ref["r_solar_crossover"]), 4),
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
