#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.12: 3-strut Snelson tensegrity prism & 8-13 um sky-cooling arithmetic.

Checks:
1. Direct 3D equilibrium-matrix assembly A in R^{18 x 12} for the canonical 3-strut Snelson
   tensegrity prism (j = 6 pin joints, b = 12 members = 6 horizontal ring cables + 3 vertical
   saddle cables + 3 disjoint compression struts, radius R = 3.0 m, height H = 4.0 m,
   equilibrium twist theta = 30 deg = pi/6):
   - Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) count b - 3j + 6 = 0 = s - m.
   - Pellegrino & Calladine (1986, DOI 10.1016/0020-7683(86)90014-4) subspace dimensions:
     rank(A) = 11 (pivot tol 1e-10), s = dim ker(A) = 1, m = dim ker(A^T) - 6 = 1.
   - Force-density ratios q_s / q_v = -1 and q_h / q_v = +1/sqrt(3) with ||A t_0||_2 < 1e-12 kN;
     at saddle tension t_0 = 185 kN: strut compression t_s = -303.61 kN (-303.6 kN),
     ring cable tension t_h = +129.34 kN (+129.3 kN), and minimum strut-to-strut clearance > 1.0 m (1.089 m).
2. Independent 18 x 18 tangent geometric stiffness matrix K_G(t_0) summing all 12 members
   (positive cable tension terms and negative compression strut terms) evaluated on the
   free-free unit-norm internal mechanism u in ker(A^T) orthogonal to the 6 rigid-body modes:
   - Matches closed-form k_mech(t_0) = (8*sqrt(3)*H^2 / (4*H^2 + R^2)) * (t_0 / L_v) = +130.9406 kN/m
     (+130.9 kN/m) to < 1e-11 kN/m, and pinned-base (bottom ring fixed in R^9) halves it to +65.4703 kN/m.
   - Negative controls: t_0 <= 0 loses positive prestress stiffness (u^T K_G u <= 0); off-equilibrium
     twist theta = 25 deg removes the self-stress state (rank(A) = 12, s = 0, m = 0).
3. Rational (fractions.Fraction) exterior 8-13 um sky-cooling arithmetic (separate from statics):
   - Solar reflectance R_solar = 97/100 (Raman et al. 2014, DOI 10.1038/nature13883) under
     assumed I_sun = 1000 W/m^2 absorbs 30 W/m^2.
   - Linear scaling of assumed reference sky exchange q_sky_ref(T_a) = 535/4 = 133.75 W/m^2 at
     fixed h_comb = 189/10 = 18.9 W/(m^2*K): at default eps = 24/25 = 0.96, q_sky_net = 642/5 =
     128.4 W/m^2, q_net(T_a) = 492/5 = 98.4 W/m^2, Delta T_eq = -328/63 = -5.2063 C (-5.2 C).
   - Heating crossover eps_crit = 24/107 = 0.2243 (eps = 0.20 gives q_net = -3.25 W/m^2 < 0).
4. Python mirror of the Browser Deep Lab bilingual EN / ES-MX readouts (cross-checked against
   src/modules/solvers.mjs in tests/test_a12_solver_parity.py) and -O-safe --planted-defect
   falsification that drops the 6 horizontal ring cables from K_G(t_0) assembly.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import json
import math
from typing import Any

R_PRISM_M = 3.0
H_PRISM_M = 4.0
TWIST_EQUIL_DEG = 30.0
T0_REF_KN = 185.0
T0_MIN_KN = 40.0
T0_MAX_KN = 320.0
T0_STEP_KN = 5.0

EPS_REF = 0.96
EPS_MIN = 0.70
EPS_MAX = 0.99
EPS_STEP = 0.01

R_SOLAR_EXACT = Fraction(97, 100)       # Raman et al. 2014 solar reflectance (0.97)
I_SUN_W_M2_EXACT = Fraction(1000, 1)    # Assumed direct solar irradiance (1000 W/m^2)
Q_SKY_REF_EXACT = Fraction(535, 4)      # Assumed reference sky exchange at eps=1 (133.75 W/m^2)
H_COMB_EXACT = Fraction(189, 10)        # Assumed combined heat-transfer coefficient (18.9 W/(m^2*K))
EPS_REF_EXACT = Fraction(24, 25)        # Default 8-13 um emissivity (0.96)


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


def _dot(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _norm(a: list[float]) -> float:
    return math.sqrt(_dot(a, a))


def _matvec(mat: list[list[float]], vec: list[float]) -> list[float]:
    return [sum(row[j] * vec[j] for j in range(len(vec))) for row in mat]


def _transpose(mat: list[list[float]]) -> list[list[float]]:
    return [list(col) for col in zip(*mat)]


def _rref(mat: list[list[float]], tol: float = 1e-10) -> tuple[int, list[list[float]], list[int]]:
    rows = [row[:] for row in mat]
    m_rows = len(rows)
    n_cols = len(rows[0])
    rank = 0
    pivots: list[int] = []
    for col in range(n_cols):
        pivot = max(range(rank, m_rows), key=lambda i: abs(rows[i][col]))
        if abs(rows[pivot][col]) <= tol:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pv = rows[rank][col]
        rows[rank] = [v / pv for v in rows[rank]]
        for i in range(m_rows):
            if i != rank and abs(rows[i][col]) > tol:
                fac = rows[i][col]
                rows[i] = [rows[i][j] - fac * rows[rank][j] for j in range(n_cols)]
        pivots.append(col)
        rank += 1
        if rank == m_rows:
            break
    return rank, rows, pivots


def _nullspace(mat: list[list[float]], tol: float = 1e-10) -> tuple[int, list[list[float]]]:
    rank, rref_mat, pivots = _rref(mat, tol=tol)
    n_cols = len(rref_mat[0])
    pivot_set = set(pivots)
    free_cols = [c for c in range(n_cols) if c not in pivot_set]
    basis: list[list[float]] = []
    for fc in free_cols:
        vec = [0.0] * n_cols
        vec[fc] = 1.0
        for row_idx, pc in enumerate(pivots):
            vec[pc] = -rref_mat[row_idx][fc]
        basis.append(vec)
    return rank, basis


def _gram_schmidt(vecs: list[list[float]], tol: float = 1e-9) -> list[list[float]]:
    ortho: list[list[float]] = []
    for vec in vecs:
        w = vec[:]
        for q in ortho:
            c = _dot(w, q)
            w = [wi - c * qi for wi, qi in zip(w, q)]
        nw = _norm(w)
        if nw > tol:
            ortho.append([wi / nw for wi in w])
    return ortho


def build_3strut_prism(
    radius_m: float = R_PRISM_M,
    height_m: float = H_PRISM_M,
    twist_deg: float = TWIST_EQUIL_DEG,
) -> tuple[list[tuple[float, float, float]], list[tuple[int, int, str]]]:
    """Build the 6-node, 12-member 3-strut Snelson tensegrity prism."""
    r = _require_positive(radius_m, "radius_m")
    h = _require_positive(height_m, "height_m")
    theta = math.radians(_require_finite_real(twist_deg, "twist_deg"))
    nodes: list[tuple[float, float, float]] = []
    for k in range(3):
        a = 2.0 * math.pi * k / 3.0
        nodes.append((r * math.cos(a), r * math.sin(a), 0.0))
    for k in range(3):
        a = 2.0 * math.pi * k / 3.0 + theta
        nodes.append((r * math.cos(a), r * math.sin(a), h))

    edges: list[tuple[int, int, str]] = []
    for k in range(3):
        edges.append((k, (k + 1) % 3, "bottom_ring_cable"))
    for k in range(3):
        edges.append((3 + k, 3 + ((k + 1) % 3), "top_ring_cable"))
    for k in range(3):
        edges.append((k, 3 + k, "saddle_cable"))
    for k in range(3):
        edges.append((k, 3 + ((k + 1) % 3), "strut"))
    return nodes, edges


def min_strut_clearance_m(
    nodes: list[tuple[float, float, float]],
    edges: list[tuple[int, int, str]],
) -> float:
    """Compute minimum Euclidean distance between all pairs of disjoint compression struts."""
    struts = [(nodes[i], nodes[k]) for i, k, kind in edges if kind == "strut"]
    best = float("inf")
    for idx_a in range(len(struts)):
        p1, p2 = struts[idx_a]
        d1 = (p2[0] - p1[0], p2[1] - p1[1], p2[2] - p1[2])
        for idx_b in range(idx_a + 1, len(struts)):
            q1, q2 = struts[idx_b]
            d2 = (q2[0] - q1[0], q2[1] - q1[1], q2[2] - q1[2])
            r0 = (p1[0] - q1[0], p1[1] - q1[1], p1[2] - q1[2])
            a = d1[0] ** 2 + d1[1] ** 2 + d1[2] ** 2
            e = d2[0] ** 2 + d2[1] ** 2 + d2[2] ** 2
            b = d1[0] * d2[0] + d1[1] * d2[1] + d1[2] * d2[2]
            c = d1[0] * r0[0] + d1[1] * r0[1] + d1[2] * r0[2]
            f = d2[0] * r0[0] + d2[1] * r0[1] + d2[2] * r0[2]
            denom = a * e - b * b
            if a <= 1e-12 and e <= 1e-12:
                s, t = 0.0, 0.0
            elif a <= 1e-12:
                s = 0.0
                t = max(0.0, min(1.0, f / e))
            elif e <= 1e-12:
                t = 0.0
                s = max(0.0, min(1.0, -c / a))
            else:
                s = max(0.0, min(1.0, (b * f - c * e) / denom)) if denom > 1e-12 else 0.0
                t = max(0.0, min(1.0, (b * s + f) / e))
                s = max(0.0, min(1.0, (b * t - c) / a))
            diff = (
                (p1[0] + s * d1[0]) - (q1[0] + t * d2[0]),
                (p1[1] + s * d1[1]) - (q1[1] + t * d2[1]),
                (p1[2] + s * d1[2]) - (q1[2] + t * d2[2]),
            )
            best = min(best, math.sqrt(diff[0] ** 2 + diff[1] ** 2 + diff[2] ** 2))
    return best


def assemble_equilibrium_matrix(
    nodes: list[tuple[float, float, float]],
    edges: list[tuple[int, int, str]],
) -> tuple[list[list[float]], list[float]]:
    """Assemble 3j x b equilibrium matrix A mapping member axial forces t to nodal loads f."""
    j = len(nodes)
    b = len(edges)
    a_mat = [[0.0] * b for _ in range(3 * j)]
    lengths: list[float] = []
    for m_idx, (i, k, _kind) in enumerate(edges):
        dx = nodes[i][0] - nodes[k][0]
        dy = nodes[i][1] - nodes[k][1]
        dz = nodes[i][2] - nodes[k][2]
        length = math.sqrt(dx * dx + dy * dy + dz * dz)
        lengths.append(length)
        ux, uy, uz = dx / length, dy / length, dz / length
        a_mat[3 * i + 0][m_idx] = ux
        a_mat[3 * i + 1][m_idx] = uy
        a_mat[3 * i + 2][m_idx] = uz
        a_mat[3 * k + 0][m_idx] = -ux
        a_mat[3 * k + 1][m_idx] = -uy
        a_mat[3 * k + 2][m_idx] = -uz
    return a_mat, lengths


def assemble_geometric_stiffness(
    nodes: list[tuple[float, float, float]],
    edges: list[tuple[int, int, str]],
    t_vec: list[float],
    lengths: list[float],
    *,
    planted_defect: bool = False,
) -> list[list[float]]:
    """Assemble 3j x 3j tangent geometric stiffness K_G(t_0) over all pin-jointed members."""
    j = len(nodes)
    k_g = [[0.0] * (3 * j) for _ in range(3 * j)]
    for m_idx, (i, k, kind) in enumerate(edges):
        # Planted defect: drop horizontal ring cables from K_G(t_0), breaking prestress stiffening.
        if planted_defect and kind in ("bottom_ring_cable", "top_ring_cable"):
            continue
        length = lengths[m_idx]
        q = t_vec[m_idx] / length
        n = (
            (nodes[i][0] - nodes[k][0]) / length,
            (nodes[i][1] - nodes[k][1]) / length,
            (nodes[i][2] - nodes[k][2]) / length,
        )
        for a in range(3):
            for b in range(3):
                val = q * ((1.0 if a == b else 0.0) - n[a] * n[b])
                k_g[3 * i + a][3 * i + b] += val
                k_g[3 * k + a][3 * k + b] += val
                k_g[3 * i + a][3 * k + b] -= val
                k_g[3 * k + a][3 * i + b] -= val
    return k_g


def rigid_body_modes(nodes: list[tuple[float, float, float]]) -> list[list[float]]:
    """Return 6 orthonormal rigid-body displacement modes in R^(3j)."""
    j = len(nodes)
    raw: list[list[float]] = []
    for axis in range(3):
        v = [0.0] * (3 * j)
        for i in range(j):
            v[3 * i + axis] = 1.0
        raw.append(v)
    for omega in ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)):
        v = [0.0] * (3 * j)
        for i, (x, y, z) in enumerate(nodes):
            v[3 * i + 0] = omega[1] * z - omega[2] * y
            v[3 * i + 1] = omega[2] * x - omega[0] * z
            v[3 * i + 2] = omega[0] * y - omega[1] * x
        raw.append(v)
    return _gram_schmidt(raw)


def solve_3strut_prism_matrix(
    t0_kn: float = T0_REF_KN,
    radius_m: float = R_PRISM_M,
    height_m: float = H_PRISM_M,
    twist_deg: float = TWIST_EQUIL_DEG,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Directly assemble A and K_G(t_0) and extract equilibrium subspaces and stiffness."""
    t0 = _require_finite_real(t0_kn, "t0_kn")
    nodes, edges = build_3strut_prism(radius_m=radius_m, height_m=height_m, twist_deg=twist_deg)
    a_mat, lengths = assemble_equilibrium_matrix(nodes, edges)
    rank_a, ns_a = _nullspace(a_mat)
    rank_at, ns_at = _nullspace(_transpose(a_mat))
    j = len(nodes)
    b = len(edges)
    s_count = len(ns_a)
    m_internal_count = len(ns_at) - 6

    result: dict[str, Any] = {
        "j": j,
        "b": b,
        "calladine_lhs": b - 3 * j + 6,
        "rank_a": rank_a,
        "rank_at": rank_at,
        "s": s_count,
        "m": m_internal_count,
        "min_strut_clearance_m": min_strut_clearance_m(nodes, edges),
    }
    if s_count != 1 or m_internal_count != 1:
        return result

    t_basis = ns_a[0]
    scale = t0 / t_basis[6]  # saddle cable index 6 carries t_0
    t_vec = [v * scale for v in t_basis]
    eq_residual_kn = _norm(_matvec(a_mat, t_vec))

    rb = rigid_body_modes(nodes)
    internal_raw: list[list[float]] = []
    for vec in ns_at:
        w = vec[:]
        for q in rb:
            c = _dot(w, q)
            w = [wi - c * qi for wi, qi in zip(w, q)]
        nw = _norm(w)
        if nw > 1e-8:
            internal_raw.append([wi / nw for wi in w])
    internal_basis = _gram_schmidt(internal_raw)
    u_free = internal_basis[0]
    mech_residual = _norm(_matvec(_transpose(a_mat), u_free))

    k_g = assemble_geometric_stiffness(nodes, edges, t_vec, lengths, planted_defect=planted_defect)
    k_mech_free = _dot(u_free, _matvec(k_g, u_free))

    # Pinned-base (bottom ring B0, B1, B2 fixed, DOFs 9..17 active in R^9)
    a_pinned = a_mat[9:]
    _rank_pin, ns_pin = _nullspace(_transpose(a_pinned))
    u_pin_9 = ns_pin[0]
    u_pin_norm = _norm(u_pin_9)
    u_pin_full = [0.0] * 9 + [v / u_pin_norm for v in u_pin_9]
    k_mech_pinned = _dot(u_pin_full, _matvec(k_g, u_pin_full))

    q_v = t_vec[6] / lengths[6]
    q_h = t_vec[0] / lengths[0]
    q_s = t_vec[9] / lengths[9]

    result.update(
        {
            "l_ring_m": lengths[0],
            "l_saddle_m": lengths[6],
            "l_strut_m": lengths[9],
            "t_saddle_kn": t_vec[6],
            "t_ring_kn": t_vec[0],
            "t_strut_kn": t_vec[9],
            "q_h_over_q_v": q_h / q_v if q_v != 0.0 else None,
            "q_s_over_q_v": q_s / q_v if q_v != 0.0 else None,
            "equilibrium_residual_kn": eq_residual_kn,
            "mechanism_residual": mech_residual,
            "k_mech_free_kn_m": k_mech_free,
            "k_mech_pinned_kn_m": k_mech_pinned,
        }
    )
    return result


def evaluate_3strut_prism_closed_form(
    t0_kn: float = T0_REF_KN,
    radius_m: float = R_PRISM_M,
    height_m: float = H_PRISM_M,
) -> dict[str, float]:
    """Closed-form member forces and free-free / pinned mechanism stiffness for the 3-strut prism."""
    t0 = _require_finite_real(t0_kn, "t0_kn")
    r = _require_positive(radius_m, "radius_m")
    h = _require_positive(height_m, "height_m")
    sqrt3 = math.sqrt(3.0)
    l_ring = sqrt3 * r
    l_saddle = math.sqrt(h * h + (2.0 - sqrt3) * r * r)
    l_strut = math.sqrt(h * h + (2.0 + sqrt3) * r * r)
    q_v = t0 / l_saddle
    t_ring = q_v * r
    t_strut = -q_v * l_strut
    k_mech_free = (8.0 * sqrt3 * h * h / (4.0 * h * h + r * r)) * q_v
    k_mech_pinned = 0.5 * k_mech_free
    return {
        "l_ring_m": l_ring,
        "l_saddle_m": l_saddle,
        "l_strut_m": l_strut,
        "t_ring_kn": t_ring,
        "t_strut_kn": t_strut,
        "k_mech_free_kn_m": k_mech_free,
        "k_mech_pinned_kn_m": k_mech_pinned,
    }


def evaluate_sky_cooling_exact(eps: Fraction = EPS_REF_EXACT) -> dict[str, Fraction]:
    """Rational exterior 8-13 um sky-cooling arithmetic (linear scaling of assumed constant)."""
    if not isinstance(eps, Fraction):
        raise ValueError(f"eps must be a Fraction, got {eps!r}")
    if eps <= 0 or eps > 1:
        raise ValueError(f"eps must lie in (0, 1], got {eps}")
    q_solar_abs = (Fraction(1, 1) - R_SOLAR_EXACT) * I_SUN_W_M2_EXACT
    q_sky_net = eps * Q_SKY_REF_EXACT
    q_net = q_sky_net - q_solar_abs
    delta_t_c = -q_net / H_COMB_EXACT
    eps_crit = q_solar_abs / Q_SKY_REF_EXACT
    return {
        "q_solar_abs_w_m2": q_solar_abs,
        "q_sky_net_w_m2": q_sky_net,
        "q_net_w_m2": q_net,
        "delta_t_eq_c": delta_t_c,
        "eps_crossover": eps_crit,
    }


def evaluate_a12_browser_slider(
    t0_kn: float = T0_REF_KN,
    eps_lwir: float = EPS_REF,
    *,
    strict: bool = False,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/solvers.mjs slug === 'a12' bilingual Deep Lab readouts."""
    raw_t0 = _require_finite_real(t0_kn, "t0_kn")
    raw_eps = _require_finite_real(eps_lwir, "eps_lwir")
    if strict:
        if not (T0_MIN_KN <= raw_t0 <= T0_MAX_KN):
            raise ValueError(f"t0_kn {raw_t0} outside [{T0_MIN_KN}, {T0_MAX_KN}]")
        if not (EPS_MIN <= raw_eps <= EPS_MAX):
            raise ValueError(f"eps_lwir {raw_eps} outside [{EPS_MIN}, {EPS_MAX}]")
    t0 = min(T0_MAX_KN, max(T0_MIN_KN, _js_round(raw_t0 / T0_STEP_KN) * T0_STEP_KN))
    eps = min(EPS_MAX, max(EPS_MIN, _js_round(raw_eps * 100.0) / 100.0))

    cf = evaluate_3strut_prism_closed_form(t0_kn=t0)
    if planted_defect:
        mat = solve_3strut_prism_matrix(t0_kn=t0, planted_defect=True)
        k_mech = float(mat["k_mech_free_kn_m"])
    else:
        k_mech = cf["k_mech_free_kn_m"]

    q_sky = eps * float(Q_SKY_REF_EXACT)
    q_net = q_sky - 30.0
    delta_t = -q_net / float(H_COMB_EXACT)
    dt_sign = "\u2212" if delta_t < 0 else "+"
    dt_abs_txt = _js_to_fixed(abs(delta_t), 1)
    stiff_txt = _js_to_fixed(k_mech, 1)
    strut_abs_txt = _js_to_fixed(abs(cf["t_strut_kn"]), 1)
    ring_txt = _js_to_fixed(cf["t_ring_kn"], 1)
    qnet_txt = _js_to_fixed(q_net, 1)

    readouts_en = (
        f"+{stiff_txt} kN/m (3-Strut Prism, Free-Free)",
        f"Strut \u2212{strut_abs_txt} kN \u00b7 Ring +{ring_txt} kN (s=1, m=1)",
        f"{qnet_txt} W/m\u00b2 at T_a \u00b7 \u0394T \u2248 {dt_sign}{dt_abs_txt} \u00b0C (Model)",
        "EXPLANATORY MODEL \u00b7 NOT A DESIGN METHOD",
    )
    readouts_es = (
        f"+{stiff_txt} kN/m (Prisma 3 Puntales, Libre)",
        f"Puntal \u2212{strut_abs_txt} kN \u00b7 Aro +{ring_txt} kN (s=1, m=1)",
        f"{qnet_txt} W/m\u00b2 a T_a \u00b7 \u0394T \u2248 {dt_sign}{dt_abs_txt} \u00b0C (Modelo)",
        "MODELO EXPLICATIVO \u00b7 NO ES M\u00c9TODO DE DISE\u00d1O",
    )
    return {
        "t0_kn": t0,
        "eps_lwir": eps,
        "k_mech_free_kn_m": k_mech,
        "t_strut_kn": cf["t_strut_kn"],
        "t_ring_kn": cf["t_ring_kn"],
        "q_net_w_m2": q_net,
        "delta_t_eq_c": delta_t,
        "readouts": readouts_en,
        "readouts_es": readouts_es,
        "data_alert": "false",
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    # 1. Direct matrix assembly vs closed-form 3-strut Snelson prism at default t0 = 185 kN
    mat_ref = solve_3strut_prism_matrix(t0_kn=T0_REF_KN, planted_defect=planted_defect)
    cf_ref = evaluate_3strut_prism_closed_form(t0_kn=T0_REF_KN)

    if mat_ref["calladine_lhs"] != 0 or mat_ref["rank_a"] != 11 or mat_ref["s"] != 1 or mat_ref["m"] != 1:
        errs.append(f"equilibrium subspace count mismatch: {mat_ref}")
    else:
        if mat_ref["min_strut_clearance_m"] <= 1.0:
            errs.append(f"compression struts not disjoint: clearance={mat_ref['min_strut_clearance_m']:.4f} m")
        if mat_ref["equilibrium_residual_kn"] > 1e-11:
            errs.append(f"equilibrium residual ||A t0||_2 too large: {mat_ref['equilibrium_residual_kn']:.3e}")
        if mat_ref["mechanism_residual"] > 1e-12:
            errs.append(f"mechanism residual ||A^T u||_2 too large: {mat_ref['mechanism_residual']:.3e}")

        if abs(mat_ref["q_s_over_q_v"] - (-1.0)) > 1e-12:
            errs.append(f"strut force-density ratio q_s/q_v != -1: {mat_ref['q_s_over_q_v']}")
        if abs(mat_ref["q_h_over_q_v"] - (1.0 / math.sqrt(3.0))) > 1e-12:
            errs.append(f"ring force-density ratio q_h/q_v != 1/sqrt(3): {mat_ref['q_h_over_q_v']}")

        if abs(mat_ref["t_strut_kn"] - cf_ref["t_strut_kn"]) > 1e-10:
            errs.append("strut force matrix vs closed-form mismatch")
        if abs(mat_ref["t_ring_kn"] - cf_ref["t_ring_kn"]) > 1e-10:
            errs.append("ring force matrix vs closed-form mismatch")

        if abs(mat_ref["k_mech_free_kn_m"] - cf_ref["k_mech_free_kn_m"]) > 1e-10:
            errs.append(
                f"free-free mechanism stiffness matrix ({mat_ref['k_mech_free_kn_m']:.6f}) "
                f"diverged from closed-form ({cf_ref['k_mech_free_kn_m']:.6f})"
            )
        if abs(mat_ref["k_mech_pinned_kn_m"] - 0.5 * cf_ref["k_mech_free_kn_m"]) > 1e-10:
            errs.append(
                f"pinned-base mechanism stiffness ({mat_ref['k_mech_pinned_kn_m']:.6f}) "
                f"failed exact 1/2 free-free ratio ({0.5 * cf_ref['k_mech_free_kn_m']:.6f})"
            )

    # 2. Negative controls: zero/negative prestress & off-equilibrium twist angle
    mat_zero = solve_3strut_prism_matrix(t0_kn=0.0, planted_defect=planted_defect)
    mat_neg = solve_3strut_prism_matrix(t0_kn=-50.0, planted_defect=planted_defect)
    if abs(mat_zero["k_mech_free_kn_m"]) > 1e-12:
        errs.append(f"zero prestress must yield zero geometric stiffness, got {mat_zero['k_mech_free_kn_m']}")
    if mat_neg["k_mech_free_kn_m"] >= 0.0:
        errs.append(f"negative prestress must yield negative geometric stiffness, got {mat_neg['k_mech_free_kn_m']}")

    mat_25 = solve_3strut_prism_matrix(t0_kn=T0_REF_KN, twist_deg=25.0)
    if mat_25["rank_a"] != 12 or mat_25["s"] != 0 or mat_25["m"] != 0:
        errs.append(f"off-equilibrium 25 deg twist should have rank=12, s=0, m=0; got {mat_25}")

    # 3. Exact rational exterior 8-13 um sky-cooling arithmetic
    cool_ref = evaluate_sky_cooling_exact(EPS_REF_EXACT)
    if cool_ref["q_solar_abs_w_m2"] != Fraction(30, 1):
        errs.append(f"solar absorption mismatch: {cool_ref['q_solar_abs_w_m2']}")
    if cool_ref["q_sky_net_w_m2"] != Fraction(642, 5):
        errs.append(f"sky exchange mismatch at eps=0.96: {cool_ref['q_sky_net_w_m2']}")
    if cool_ref["q_net_w_m2"] != Fraction(492, 5):
        errs.append(f"net sky-cooling flux mismatch: {cool_ref['q_net_w_m2']}")
    if cool_ref["delta_t_eq_c"] != Fraction(-328, 63):
        errs.append(f"equilibrium temperature drop mismatch: {cool_ref['delta_t_eq_c']}")
    if cool_ref["eps_crossover"] != Fraction(24, 107):
        errs.append(f"emissivity crossover mismatch: {cool_ref['eps_crossover']}")
    cool_low = evaluate_sky_cooling_exact(Fraction(1, 5))
    if cool_low["q_net_w_m2"] >= 0:
        errs.append(f"eps=0.20 below crossover should yield net solar heating (<0), got {cool_low['q_net_w_m2']}")

    # 4. Browser Deep Lab EN / ES-MX baseline readout parity
    b_def = evaluate_a12_browser_slider(T0_REF_KN, EPS_REF, strict=True, planted_defect=planted_defect)
    if b_def["readouts"] != (
        "+130.9 kN/m (3-Strut Prism, Free-Free)",
        "Strut \u2212303.6 kN \u00b7 Ring +129.3 kN (s=1, m=1)",
        "98.4 W/m\u00b2 at T_a \u00b7 \u0394T \u2248 \u22125.2 \u00b0C (Model)",
        "EXPLANATORY MODEL \u00b7 NOT A DESIGN METHOD",
    ):
        errs.append(f"browser Deep Lab EN baseline readout mismatch: {b_def['readouts']}")
    if b_def["readouts_es"] != (
        "+130.9 kN/m (Prisma 3 Puntales, Libre)",
        "Puntal \u2212303.6 kN \u00b7 Aro +129.3 kN (s=1, m=1)",
        "98.4 W/m\u00b2 a T_a \u00b7 \u0394T \u2248 \u22125.2 \u00b0C (Modelo)",
        "MODELO EXPLICATIVO \u00b7 NO ES M\u00c9TODO DE DISE\u00d1O",
    ):
        errs.append(f"browser Deep Lab ES-MX baseline readout mismatch: {b_def['readouts_es']}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.12",
        "model_scope": "explanatory_tensegrity_prism_and_sky_cooling_model_not_for_design",
        "default_summary": {
            "radius_m": R_PRISM_M,
            "height_m": H_PRISM_M,
            "twist_deg": TWIST_EQUIL_DEG,
            "t0_kn": T0_REF_KN,
            "eps_lwir": EPS_REF,
            "rank_a": mat_ref["rank_a"],
            "self_stress_s": mat_ref["s"],
            "internal_mechanisms_m": mat_ref["m"],
            "l_saddle_m": round(mat_ref["l_saddle_m"], 4) if "l_saddle_m" in mat_ref else None,
            "l_strut_m": round(mat_ref["l_strut_m"], 4) if "l_strut_m" in mat_ref else None,
            "l_ring_m": round(mat_ref["l_ring_m"], 4) if "l_ring_m" in mat_ref else None,
            "min_strut_clearance_m": round(mat_ref["min_strut_clearance_m"], 4),
            "k_mech_free_kn_m": round(mat_ref["k_mech_free_kn_m"], 4) if "k_mech_free_kn_m" in mat_ref else None,
            "k_mech_pinned_kn_m": round(mat_ref["k_mech_pinned_kn_m"], 4) if "k_mech_pinned_kn_m" in mat_ref else None,
            "t_strut_kn": round(mat_ref["t_strut_kn"], 4) if "t_strut_kn" in mat_ref else None,
            "t_ring_kn": round(mat_ref["t_ring_kn"], 4) if "t_ring_kn" in mat_ref else None,
            "q_solar_abs_w_m2": float(cool_ref["q_solar_abs_w_m2"]),
            "q_sky_net_w_m2": float(cool_ref["q_sky_net_w_m2"]),
            "q_net_w_m2": float(cool_ref["q_net_w_m2"]),
            "delta_t_eq_c": round(float(cool_ref["delta_t_eq_c"]), 4),
            "eps_crossover": round(float(cool_ref["eps_crossover"]), 4),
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
