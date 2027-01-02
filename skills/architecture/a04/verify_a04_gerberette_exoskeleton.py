#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.04: Gerberette cantilever statics & 3D bay equilibrium matrix.

Checks:
1. Exact rational (fractions.Fraction) and IEEE-754 float static equilibrium of a pivoted
   cast-steel gerberette lever under assumed floor-truss reaction V_p = 4,800.0 kN, inner
   cantilever arm a, and exterior tie-rod back-span c:
     T_tie = V_p * (a / c),  C_col = V_p * (1 + a / c),
     pivot moment residual V_p * a - T_tie * c == 0,
     vertical force residual C_col - (V_p + T_tie) == 0.
   Verifies the folio reference (a = 1.60 m, c = 6.00 m -> T_tie = 1,280.0 kN,
   C_col = 6,080.0 kN, illustrative surrogate SF = 3.12), the slider envelope
   a in [0.80, 2.60] m, c in [3.50, 8.50] m (451.8 kN / SF 8.84 to 3,565.7 kN / SF 1.12),
   and the exact SF = 1.50 surrogate alert threshold T_tie = 2,662.4 kN (a / c = 208/375).
2. Exact rational rank over Q of the 3D pin-jointed force-density equilibrium matrix
   A_tilde = A * diag(L) in Q^(3j x b) (Pellegrino & Calladine 1986,
   DOI 10.1016/0020-7683(86)90014-4), avoiding irrational diagonal square roots because
   L_k > 0 and rank_Q(A_tilde) = rank_R(A):
   - Orthogonality A_tilde^T * d_rigid == 0 across all 6 rigid-body modes in 3D;
   - Tetrahedron (j = 4, b = 6 -> rank 6, s = 0, m = 0) and octahedron (j = 6, b = 12 -> rank 12, s = 0, m = 0);
   - Unbraced 6 x 6 x 12 m perimeter bay (j = 8, b = 12 -> rank 12, s = 0, m = 6);
   - All 2^6 = 64 single-diagonal-per-face 18-bar 8-joint bays (b - 3j + 6 = 0 -> rank 18, s = 0, m = 0);
   - All C(6, 3) = 20 misplaced 3-face X-braced 18-bar 8-joint bays (same scalar count
     b - 3j + 6 = 0, yet rank 15 -> s = 3 states of self-stress and m = 3 internal mechanisms);
   - Fully X-braced 24-bar 8-joint bay (rank 18, s = 6, m = 0).
   Note: m = 0 checks this illustrative 8-joint, 18-bar 3D bay model, not the entire Centre Pompidou;
   the ~48 m floor clear span and 15 yr / 100 yr shearing-layer lifetimes remain fixed reference text.
3. Bilingual (EN / ES-MX) browser Deep Lab slider parity (src/modules/solvers.mjs) and Layer 1
   gerberette rocker playground parity (src/modules/playgrounds-architecture.mjs), plus an -O-safe
   --planted-defect mode that drops outer back-span lever scaling 1/c and replaces matrix rank with
   naive scalar Maxwell counting.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import itertools
import json
import math
from typing import Any

VP_REF_KN = 4800.0
ARM_A_REF_M = 1.60
BACKSPAN_C_REF_M = 6.00
ARM_A_MIN_M = 0.80
ARM_A_MAX_M = 2.60
BACKSPAN_C_MIN_M = 3.50
BACKSPAN_C_MAX_M = 8.50
SF_REF = 3.12
TIE_REF_KN = 1280.0
SF_ALERT_MIN = 1.50

PLAYGROUND_SELF_PIN_KN = 950.0
PLAYGROUND_DEFAULT_DIST = 0.45
PLAYGROUND_DEFAULT_LOAD_KN = 1400.0

BAY_NODES_6X6X12: tuple[tuple[int, int, int], ...] = (
    (0, 0, 0),
    (6, 0, 0),
    (6, 6, 0),
    (0, 6, 0),
    (0, 0, 12),
    (6, 0, 12),
    (6, 6, 12),
    (0, 6, 12),
)

BAY_EDGES_12: tuple[tuple[int, int], ...] = (
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 0),
    (4, 5),
    (5, 6),
    (6, 7),
    (7, 4),
    (0, 4),
    (1, 5),
    (2, 6),
    (3, 7),
)

BAY_FACE_DIAGONAL_PAIRS: tuple[tuple[tuple[int, int], tuple[int, int]], ...] = (
    ((0, 2), (1, 3)),  # z = 0 floor plane
    ((5, 7), (4, 6)),  # z = 12 ceiling plane
    ((0, 5), (1, 4)),  # y = 0 exterior facade plane
    ((2, 7), (3, 6)),  # y = 6 interior bay line
    ((0, 7), (3, 4)),  # x = 0 transverse frame
    ((2, 5), (1, 6)),  # x = 6 transverse frame
)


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


def _require_int_at_least(value: Any, name: str, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer, got {value!r}")
    if value < minimum:
        raise ValueError(f"{name} must be >= {minimum}, got {value}")
    return value


def _to_exact_fraction(value: float | int | str | Fraction, name: str) -> Fraction:
    if isinstance(value, Fraction):
        return value
    if isinstance(value, bool):
        raise ValueError(f"{name} must be numeric, got {value!r}")
    if isinstance(value, int):
        return Fraction(value, 1)
    if isinstance(value, str):
        return Fraction(value)
    fval = _require_finite_real(value, name)
    return Fraction(str(fval))


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero formatting."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _js_round_half_up(val: float) -> int:
    """Match Math.round(x) for non-negative finite reals."""
    return int(math.floor(val + 0.5))


def _format_en_us_one_decimal(val: float) -> str:
    """Match toLocaleString('en-US', { minimumFractionDigits: 1, maximumFractionDigits: 1 })."""
    fixed = Decimal.from_float(float(val)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{fixed:,.1f}"


def evaluate_gerberette_lever(
    arm_a_m: float = ARM_A_REF_M,
    backspan_c_m: float = BACKSPAN_C_REF_M,
    floor_reaction_vp_kn: float = VP_REF_KN,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Compute exact Fraction and float static equilibrium of the pivoted gerberette lever."""
    a_m = _require_positive(arm_a_m, "arm_a_m")
    c_m = _require_positive(backspan_c_m, "backspan_c_m")
    vp_kn = _require_positive(floor_reaction_vp_kn, "floor_reaction_vp_kn")

    a_q = _to_exact_fraction(arm_a_m, "arm_a_m")
    c_q = _to_exact_fraction(backspan_c_m, "backspan_c_m")
    vp_q = _to_exact_fraction(floor_reaction_vp_kn, "floor_reaction_vp_kn")

    # Planted defect: omitting the exterior back-span divisor c_q in the moment balance.
    ratio_q = a_q if planted_defect else (a_q / c_q)
    t_tie_q = vp_q * ratio_q
    c_col_q = vp_q + t_tie_q
    moment_res_q = vp_q * a_q - t_tie_q * c_q
    vertical_res_q = c_col_q - (vp_q + t_tie_q)

    t_tie_kn = float(t_tie_q)
    c_col_kn = float(c_col_q)
    sf_q_num = Fraction(312, 100) * Fraction(1280, 1)
    denom_q = t_tie_q if t_tie_q > Fraction(100, 1) else Fraction(100, 1)
    sf_q = sf_q_num / denom_q
    sf_surrogate = float(sf_q)

    return {
        "ratio_exact": f"{ratio_q.numerator}/{ratio_q.denominator}",
        "ratio_a_over_c": float(ratio_q),
        "t_tie_exact_kn": f"{t_tie_q.numerator}/{t_tie_q.denominator}",
        "t_tie_unrounded_kn": t_tie_kn,
        "t_tie_kn": float(_js_to_fixed(t_tie_kn, 1)),
        "c_col_unrounded_kn": c_col_kn,
        "c_col_kn": float(_js_to_fixed(c_col_kn, 1)),
        "moment_pivot_residual_exact": f"{moment_res_q.numerator}/{moment_res_q.denominator}",
        "moment_pivot_residual_kn_m": float(moment_res_q),
        "vertical_residual_kn": float(vertical_res_q),
        "sf_surrogate_unrounded": sf_surrogate,
        "sf_surrogate": float(_js_to_fixed(sf_surrogate, 2)),
    }


def evaluate_maxwell_calladine_3d(
    bars_b: int,
    joints_j: int,
    self_stress_s: int = 0,
) -> dict[str, int]:
    """Evaluate the 3D scalar Maxwell-Calladine index relation b - 3j + 6 = s - m."""
    b = _require_int_at_least(bars_b, "bars_b", 1)
    j = _require_int_at_least(joints_j, "joints_j", 3)
    s = _require_int_at_least(self_stress_s, "self_stress_s", 0)
    lhs = b - 3 * j + 6
    mechanisms_m = s - lhs
    if mechanisms_m < 0:
        raise ValueError(
            f"self_stress_s={s} incompatible with b - 3j + 6 = {lhs} (would imply m = {mechanisms_m} < 0)"
        )
    return {
        "b_minus_3j_plus_6": lhs,
        "self_stress_s": s,
        "mechanisms_m": mechanisms_m,
    }


def _exact_q_rank(matrix: list[list[Fraction]]) -> int:
    """Compute exact rank over Q via Gaussian elimination without floating-point rounding."""
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    cols = len(matrix[0])
    mat = [list(row) for row in matrix]
    r = 0
    for c in range(cols):
        piv = -1
        for i in range(r, rows):
            if mat[i][c] != 0:
                piv = i
                break
        if piv < 0:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        pv = mat[r][c]
        for k in range(c, cols):
            mat[r][k] /= pv
        for i in range(rows):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                for k in range(c, cols):
                    mat[i][k] -= fac * mat[r][k]
        r += 1
    return r


def evaluate_3d_pin_frame_matrix(
    nodes_xyz: tuple[tuple[int | float | Fraction, int | float | Fraction, int | float | Fraction], ...],
    bars_uv: tuple[tuple[int, int], ...],
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Assemble rational force-density equilibrium matrix A_tilde in Q^(3j x b) and compute (rank, s, m)."""
    if len(nodes_xyz) < 3:
        raise ValueError(f"nodes_xyz must contain at least 3 joints in 3D, got {len(nodes_xyz)}")
    if not bars_uv:
        raise ValueError("bars_uv must contain at least 1 bar")

    q_nodes: list[tuple[Fraction, Fraction, Fraction]] = []
    for idx, pt in enumerate(nodes_xyz):
        if len(pt) != 3:
            raise ValueError(f"node {idx} must be a 3-tuple (x, y, z), got {pt!r}")
        q_nodes.append(
            (
                _to_exact_fraction(pt[0], f"node[{idx}].x"),
                _to_exact_fraction(pt[1], f"node[{idx}].y"),
                _to_exact_fraction(pt[2], f"node[{idx}].z"),
            )
        )

    j = len(q_nodes)
    b = len(bars_uv)
    seen_edges: set[tuple[int, int]] = set()
    a_tilde = [[Fraction(0, 1) for _ in range(b)] for _ in range(3 * j)]

    for col, edge in enumerate(bars_uv):
        if len(edge) != 2:
            raise ValueError(f"bar {col} must be a 2-tuple (u, v), got {edge!r}")
        u = _require_int_at_least(edge[0], f"bar[{col}].u", 0)
        v = _require_int_at_least(edge[1], f"bar[{col}].v", 0)
        if u >= j or v >= j or u == v:
            raise ValueError(f"bar {col} has invalid joint indices ({u}, {v}) for j={j}")
        canon = (u, v) if u < v else (v, u)
        if canon in seen_edges:
            raise ValueError(f"duplicate bar between joints {canon[0]} and {canon[1]}")
        seen_edges.add(canon)

        ux, uy, uz = q_nodes[u]
        vx, vy, vz = q_nodes[v]
        dx, dy, dz = vx - ux, vy - uy, vz - uz
        if dx == 0 and dy == 0 and dz == 0:
            raise ValueError(f"zero-length bar {col} between coincident joints ({u}, {v})")
        a_tilde[3 * u + 0][col] = -dx
        a_tilde[3 * u + 1][col] = -dy
        a_tilde[3 * u + 2][col] = -dz
        a_tilde[3 * v + 0][col] = dx
        a_tilde[3 * v + 1][col] = dy
        a_tilde[3 * v + 2][col] = dz

    # Construct the 6 infinitesimal 3D rigid-body displacement vectors (3 translations + 3 rotations)
    rigid_modes: list[list[Fraction]] = [[Fraction(0, 1) for _ in range(3 * j)] for _ in range(6)]
    for idx, (x, y, z) in enumerate(q_nodes):
        rigid_modes[0][3 * idx + 0] = Fraction(1, 1)
        rigid_modes[1][3 * idx + 1] = Fraction(1, 1)
        rigid_modes[2][3 * idx + 2] = Fraction(1, 1)
        # omega_x = (1,0,0) x (x,y,z) = (0, -z, y)
        rigid_modes[3][3 * idx + 1] = -z
        rigid_modes[3][3 * idx + 2] = y
        # omega_y = (0,1,0) x (x,y,z) = (z, 0, -x)
        rigid_modes[4][3 * idx + 0] = z
        rigid_modes[4][3 * idx + 2] = -x
        # omega_z = (0,0,1) x (x,y,z) = (-y, x, 0)
        rigid_modes[5][3 * idx + 0] = -y
        rigid_modes[5][3 * idx + 1] = x

    rigid_rank = _exact_q_rank(rigid_modes)
    rigid_work_zero = True
    for mode in rigid_modes:
        for col in range(b):
            dot_val = Fraction(0, 1)
            for row_idx in range(3 * j):
                if mode[row_idx] != 0 and a_tilde[row_idx][col] != 0:
                    dot_val += mode[row_idx] * a_tilde[row_idx][col]
            if dot_val != 0:
                rigid_work_zero = False
                break

    rank_a = _exact_q_rank(a_tilde)
    scalar_index = b - (3 * j - rigid_rank)
    if planted_defect:
        # Planted defect: trusting scalar Maxwell bar count alone without checking rank(A),
        # which misses equal self-stress and mechanism pairs (s = m > 0 when b - 3j + 6 = 0).
        self_stress_s = max(0, scalar_index)
        mechanisms_m = max(0, -scalar_index)
    else:
        self_stress_s = b - rank_a
        mechanisms_m = (3 * j - rigid_rank) - rank_a

    return {
        "joints_j": j,
        "bars_b": b,
        "rigid_body_modes": rigid_rank,
        "rigid_modes_orthogonal": rigid_work_zero,
        "rank_a": rank_a,
        "b_minus_3j_plus_6": scalar_index,
        "self_stress_s": self_stress_s,
        "mechanisms_m": mechanisms_m,
        "index_identity_holds": (self_stress_s - mechanisms_m) == scalar_index,
    }


def evaluate_a04_browser_slider(
    arm_a_m: float = ARM_A_REF_M,
    backspan_c_m: float = BACKSPAN_C_REF_M,
    lang: str = "en",
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/solvers.mjs a04 branch in EN and ES-MX."""
    a_raw = _require_nonnegative(arm_a_m, "arm_a_m")
    c_raw = _require_nonnegative(backspan_c_m, "backspan_c_m")
    is_es = str(lang or "en").strip().lower().startswith("es")

    a_m = a_raw if a_raw != 0.0 else 4.5
    c_m = c_raw if c_raw != 0.0 else 0.032
    lever = evaluate_gerberette_lever(a_m, c_m, VP_REF_KN, planted_defect=planted_defect)
    tie_tension = lever["t_tie_unrounded_kn"]
    sf = lever["sf_surrogate_unrounded"]
    camber_y1 = _js_round_half_up(86.0 - (a_m - 1.6) * 8.0)
    camber_y2 = _js_round_half_up(134.0 - (a_m - 1.6) * 8.0)
    tie_int = _js_round_half_up(tie_tension)
    a_str = _js_to_fixed(a_m, 2)
    c_str = _js_to_fixed(c_m, 2)
    tie_str = _format_en_us_one_decimal(tie_tension)
    sf_str = _js_to_fixed(sf, 2)
    within_sf = sf >= SF_ALERT_MIN

    if is_es:
        r0 = "Unos 48 m (texto fijo de referencia)"
        r1 = f"{tie_str} kN (SF = {sf_str}, ilustrativo)"
        r2 = "τ_pod = 15 años / τ_frame = 100 años (texto fijo)"
        r3 = (
            "m = 0 (modelo de crujía de 8 nudos) · SF ≥ 1.50 (ilustrativo)"
            if within_sf
            else "SF < 1.50 (sustituto ilustrativo; m = 0 en crujía de 8 nudos)"
        )
        svg_label = f"Modelo de exoesqueleto · T_tie = {tie_int:,} kN (V_p supuesto = 4,800 kN)"
        aria_valuetext = f"Brazo interior de la gerberette a = {a_str} m"
    else:
        r0 = "About 48 m (fixed reference text)"
        r1 = f"{tie_str} kN (SF = {sf_str}, illustrative)"
        r2 = "τ_pod = 15 yr / τ_frame = 100 yr (fixed text)"
        r3 = (
            "m = 0 (8-joint bay model) · SF ≥ 1.50 (illustrative)"
            if within_sf
            else "SF < 1.50 (illustrative tie surrogate; m = 0 in 8-joint bay)"
        )
        svg_label = f"Exoskeleton model · T_tie = {tie_int:,} kN (assumed V_p = 4,800 kN)"
        aria_valuetext = f"Gerberette cantilever arm a = {a_str} m"

    return {
        "a_label": f"{a_str} m",
        "c_label": f"{c_str} m",
        "inline_a": f"a = {a_str} m",
        "aria_valuenow": a_str,
        "aria_valuetext": aria_valuetext,
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "telemetry": r1,
        "alert": "false" if within_sf else "true",
        "truss1_d": f"M 175 82 Q 340 {camber_y1} 505 82",
        "truss2_d": f"M 175 130 Q 340 {camber_y2} 505 130",
        "svg_label": svg_label,
    }


def evaluate_a04_playground(
    load_dist: float = PLAYGROUND_DEFAULT_DIST,
    load_kn: float = PLAYGROUND_DEFAULT_LOAD_KN,
    *,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Mirror src/modules/playgrounds-architecture.mjs a04 calcForces() at reference a/c = 1.60/6.00."""
    dist = _require_finite_real(load_dist, "load_dist")
    if dist < 0.0 or dist > 1.0:
        raise ValueError(f"load_dist must lie in [0, 1], got {dist}")
    w_kn = _require_positive(load_kn, "load_kn")
    vp = PLAYGROUND_SELF_PIN_KN + w_kn * (1.0 - 0.55 * dist)
    lever = evaluate_gerberette_lever(ARM_A_REF_M, BACKSPAN_C_REF_M, vp, planted_defect=planted_defect)
    tie_t = lever["t_tie_unrounded_kn"]
    col_c = lever["c_col_unrounded_kn"]
    return {
        "vp": vp,
        "tieT": tie_t,
        "colC": col_c,
        "vp_round": float(_js_round_half_up(vp)),
        "tieT_round": float(_js_round_half_up(tie_t)),
        "colC_round": float(_js_round_half_up(col_c)),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    # 1. Exact rational & float gerberette lever statics across reference, envelope, and alert threshold
    ref = evaluate_gerberette_lever(ARM_A_REF_M, BACKSPAN_C_REF_M, VP_REF_KN, planted_defect=planted_defect)
    if (
        ref["t_tie_kn"] != 1280.0
        or ref["c_col_kn"] != 6080.0
        or ref["sf_surrogate"] != 3.12
        or ref["moment_pivot_residual_exact"] != "0/1"
        or abs(ref["vertical_residual_kn"]) > 1e-12
    ):
        errs.append(f"reference gerberette lever equilibrium failed: {ref}")

    env_min = evaluate_gerberette_lever(ARM_A_MIN_M, BACKSPAN_C_MAX_M, VP_REF_KN, planted_defect=planted_defect)
    env_max = evaluate_gerberette_lever(ARM_A_MAX_M, BACKSPAN_C_MIN_M, VP_REF_KN, planted_defect=planted_defect)
    just_safe = evaluate_gerberette_lever(1.90, BACKSPAN_C_MIN_M, VP_REF_KN, planted_defect=planted_defect)
    just_alert = evaluate_gerberette_lever(1.95, BACKSPAN_C_MIN_M, VP_REF_KN, planted_defect=planted_defect)

    if env_min["t_tie_kn"] != 451.8 or env_min["sf_surrogate"] != 8.84:
        errs.append(f"minimum slider envelope mismatch: {env_min}")
    if env_max["t_tie_kn"] != 3565.7 or env_max["sf_surrogate"] != 1.12:
        errs.append(f"maximum slider envelope mismatch: {env_max}")

    crit_tie_q = (Fraction(312, 100) * Fraction(1280, 1)) / Fraction(150, 100)
    crit_ratio_q = crit_tie_q / Fraction(4800, 1)
    crit_tie_kn = float(crit_tie_q)
    if crit_tie_q != Fraction(13312, 5) or crit_ratio_q != Fraction(208, 375):
        errs.append(f"unexpected alert crossover rationals: tie={crit_tie_q}, ratio={crit_ratio_q}")
    if not (just_safe["sf_surrogate_unrounded"] >= SF_ALERT_MIN and just_alert["sf_surrogate_unrounded"] < SF_ALERT_MIN):
        errs.append(f"alert crossover step mismatch: safe={just_safe}, alert={just_alert}")
    if just_alert["t_tie_kn"] != 2674.3 or just_alert["sf_surrogate"] != 1.49:
        errs.append(f"post-threshold slider step (1.95, 3.50) mismatch: {just_alert}")

    # 2. Exact Q-rank 3D pin-jointed framework equilibrium matrix checks (Pellegrino & Calladine 1986)
    tetra_nodes = ((0, 0, 0), (6, 0, 0), (0, 6, 0), (0, 0, 6))
    tetra_bars = ((0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3))
    tetra = evaluate_3d_pin_frame_matrix(tetra_nodes, tetra_bars, planted_defect=planted_defect)
    if tetra["rank_a"] != 6 or tetra["self_stress_s"] != 0 or tetra["mechanisms_m"] != 0 or not tetra["rigid_modes_orthogonal"]:
        errs.append(f"tetrahedron 3D matrix check failed: {tetra}")

    octa_nodes = ((6, 0, 0), (-6, 0, 0), (0, 6, 0), (0, -6, 0), (0, 0, 6), (0, 0, -6))
    octa_bars = (
        (0, 2), (2, 1), (1, 3), (3, 0),
        (4, 0), (4, 2), (4, 1), (4, 3),
        (5, 0), (5, 2), (5, 1), (5, 3),
    )
    octa = evaluate_3d_pin_frame_matrix(octa_nodes, octa_bars, planted_defect=planted_defect)
    if octa["rank_a"] != 12 or octa["self_stress_s"] != 0 or octa["mechanisms_m"] != 0 or not octa["rigid_modes_orthogonal"]:
        errs.append(f"octahedron 3D matrix check failed: {octa}")

    unbraced_bay = evaluate_3d_pin_frame_matrix(BAY_NODES_6X6X12, BAY_EDGES_12, planted_defect=planted_defect)
    if unbraced_bay["rank_a"] != 12 or unbraced_bay["self_stress_s"] != 0 or unbraced_bay["mechanisms_m"] != 6:
        errs.append(f"unbraced 12-edge 3D bay check failed: {unbraced_bay}")

    # Exhaustively verify all 2^6 = 64 single-diagonal-per-face 18-bar 8-joint bays
    canonical_braced: dict[str, Any] = {}
    all_64_rigid = True
    for choice_idx, bits in enumerate(itertools.product((0, 1), repeat=6)):
        diags = tuple(BAY_FACE_DIAGONAL_PAIRS[f_idx][bit] for f_idx, bit in enumerate(bits))
        res_bay = evaluate_3d_pin_frame_matrix(
            BAY_NODES_6X6X12,
            BAY_EDGES_12 + diags,
            planted_defect=planted_defect,
        )
        if choice_idx == 0:
            canonical_braced = res_bay
        if (
            res_bay["rank_a"] != 18
            or res_bay["self_stress_s"] != 0
            or res_bay["mechanisms_m"] != 0
            or not res_bay["rigid_modes_orthogonal"]
        ):
            all_64_rigid = False
            break
    if not all_64_rigid:
        errs.append("at least one 6-face single-diagonal 18-bar bay failed rank 18 (s = 0, m = 0)")

    # Exhaustively verify all C(6, 3) = 20 misplaced 3-face X-braced 18-bar bays (b - 3j + 6 = 0, yet s = 3, m = 3)
    sample_misplaced: dict[str, Any] = {}
    all_20_detected = True
    for combo_idx, face_triple in enumerate(itertools.combinations(range(6), 3)):
        x_diags: list[tuple[int, int]] = []
        for f_idx in face_triple:
            x_diags.append(BAY_FACE_DIAGONAL_PAIRS[f_idx][0])
            x_diags.append(BAY_FACE_DIAGONAL_PAIRS[f_idx][1])
        res_mis = evaluate_3d_pin_frame_matrix(
            BAY_NODES_6X6X12,
            BAY_EDGES_12 + tuple(x_diags),
            planted_defect=planted_defect,
        )
        if combo_idx == 0:
            sample_misplaced = res_mis
        if (
            res_mis["b_minus_3j_plus_6"] != 0
            or res_mis["self_stress_s"] != 3
            or res_mis["mechanisms_m"] != 3
            or not res_mis["index_identity_holds"]
        ):
            all_20_detected = False
            break
    if not all_20_detected:
        errs.append(
            f"misplaced 3-face X-braced 18-bar bay failed s=3, m=3 detection (got {sample_misplaced})"
        )

    all_x_diags: list[tuple[int, int]] = []
    for d0, d1 in BAY_FACE_DIAGONAL_PAIRS:
        all_x_diags.append(d0)
        all_x_diags.append(d1)
    full_x_bay = evaluate_3d_pin_frame_matrix(
        BAY_NODES_6X6X12,
        BAY_EDGES_12 + tuple(all_x_diags),
        planted_defect=planted_defect,
    )
    if full_x_bay["rank_a"] != 18 or full_x_bay["self_stress_s"] != 6 or full_x_bay["mechanisms_m"] != 0:
        errs.append(f"fully X-braced 24-bar bay check failed: {full_x_bay}")

    # 3. Bilingual browser Deep Lab & Layer 1 playground checks
    b_en = evaluate_a04_browser_slider(ARM_A_REF_M, BACKSPAN_C_REF_M, "en", planted_defect=planted_defect)
    b_es = evaluate_a04_browser_slider(ARM_A_REF_M, BACKSPAN_C_REF_M, "es-MX", planted_defect=planted_defect)
    if (
        b_en["r1"] != "1,280.0 kN (SF = 3.12, illustrative)"
        or b_es["r1"] != "1,280.0 kN (SF = 3.12, ilustrativo)"
        or b_en["alert"] != "false"
        or b_es["alert"] != "false"
    ):
        errs.append(f"browser Deep Lab reference readout mismatch: en={b_en}, es={b_es}")

    pg_def = evaluate_a04_playground(PLAYGROUND_DEFAULT_DIST, PLAYGROUND_DEFAULT_LOAD_KN, planted_defect=planted_defect)
    if abs(pg_def["tieT"] / pg_def["vp"] - (ARM_A_REF_M / BACKSPAN_C_REF_M)) > 1e-12:
        errs.append(f"playground lever ratio diverged from 1.60/6.00: {pg_def}")
    if abs(pg_def["colC"] - (pg_def["vp"] + pg_def["tieT"])) > 1e-12:
        errs.append(f"playground vertical equilibrium failed: {pg_def}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.04",
        "model_scope": "explanatory_gerberette_lever_and_8_joint_3d_bay_matrix_not_for_design",
        "default_summary": {
            "floor_reaction_vp_kn": VP_REF_KN,
            "arm_a_m": ARM_A_REF_M,
            "backspan_c_m": BACKSPAN_C_REF_M,
            "t_tie_kn": ref["t_tie_kn"],
            "c_col_kn": ref["c_col_kn"],
            "sf_surrogate": ref["sf_surrogate"],
            "t_tie_min_kn": env_min["t_tie_kn"],
            "t_tie_max_kn": env_max["t_tie_kn"],
            "t_tie_alert_threshold_kn": round(crit_tie_kn, 1),
            "braced_bay_joints_j": canonical_braced.get("joints_j", 8),
            "braced_bay_bars_b": canonical_braced.get("bars_b", 18),
            "braced_bay_rank_a": canonical_braced.get("rank_a", 0),
            "braced_bay_self_stress_s": canonical_braced.get("self_stress_s", -1),
            "braced_bay_mechanisms_m": canonical_braced.get("mechanisms_m", -1),
            "misplaced_18bar_rank_a": sample_misplaced.get("rank_a", 0),
            "misplaced_18bar_self_stress_s": sample_misplaced.get("self_stress_s", -1),
            "misplaced_18bar_mechanisms_m": sample_misplaced.get("mechanisms_m", -1),
            "playground_default_tie_kn": round(pg_def["tieT"], 2),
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
