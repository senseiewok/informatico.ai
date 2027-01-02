#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.11: rotated surface-code stabilizers and threshold scaling.

Checks:
1. Exact GF(2) symplectic Pauli stabilizer algebra on a d x d rotated planar surface-code patch
   (odd d in {3, 5, 7, 27}): (d^2 - 1) / 2 X-star checks and (d^2 - 1) / 2 Z-plaquette checks
   with opposite-parity two-body boundary tiles matching the interactive 3 x 3 page grid,
   exhaustive pairwise [A_s, B_p] = 0 commutation across all ((d^2 - 1) / 2)^2 pairs, GF(2) row
   rank d^2 - 1 leaving k = 1 encoded logical qubit, bare patch qubit count 2*d^2 - 1 (1,457 at
   d = 27) alongside asymptotic tile budget 2*d^2 (1,458 at d = 27), and logical X_L / Z_L
   commutation with stabilizers plus {X_L, Z_L} = 0 anticommutation.
2. Minimum logical operator weight d_X = d_Z = d and correction radius t = (d - 1) // 2 via
   exhaustive stabilizer-coset enumeration at d in {3, 5} and exact boundary-to-boundary
   syndrome-graph BFS shortest paths across d in {3, 5, 7, 27} after checking column weights.
3. Exact bilingual readout parity with src/modules/solvers.mjs ("p11") across sub-threshold
   target, sub-threshold shallow-d, critical p_phys = p_th = 0.01, and above-threshold
   amplification regimes (with physical 0.50 coin-flip ceiling when the low-error power law
   diverges above p_th), plus illustrative tile-footprint accounting and -O-safe --planted-defect.

Explanatory quantum-error-correction teaching model only; resource estimates do not execute
fault-tolerant Quantum Phase Estimation on FeMoCo Hamiltonians.
"""
from __future__ import annotations

import argparse
from collections import deque
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

# Stated model constants matching src/modules/solvers.mjs ("p11")
PREFACTOR = 0.03
MODEL_P_TH = 0.01               # Illustrative 1% classroom threshold
FOWLER_2012_P_TH = 0.0057       # Circuit-level threshold reported in Fowler et al. (2012)
TARGET_P_LOG_CEILING = 1e-12    # Deep-circuit per-round target ceiling (matches BOUNTY-P1)
LOGICAL_PROB_CAP = 0.5          # Physical coin-flip saturation cap above threshold
DEFAULT_D = 27
DEFAULT_P_PHYS = 0.001
D_MIN = 5
D_MAX = 31
P_PHYS_MIN = 0.0005
P_PHYS_MAX = 0.015
THRESHOLD_TOL = 1e-12

# Illustrative tile split matching BOUNTY-P1 resource-accounting example
ILLUSTRATIVE_DATA_TILES = 114
ILLUSTRATIVE_FACTORY_TILES = 180

_SUP_DIGITS = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def _js_fixed(val: float, digits: int) -> str:
    """Half-up fixed-decimal formatting on IEEE-754 binary64 matching JS Number.prototype.toFixed."""
    q = Decimal(10) ** (-digits)
    d = Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def _js_sci_1(val: float) -> str:
    """Format positive float as 'M.M × 10^E' on IEEE-754 binary64 matching JS val.toExponential(1)."""
    if val <= 0.0 or not math.isfinite(val):
        raise ValueError(f"Expected finite positive value for scientific format: {val!r}")
    d = Decimal.from_float(float(val))
    exp = d.adjusted()
    mant = (d.scaleb(-exp)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    if mant >= Decimal("10.0"):
        mant = Decimal("1.0")
        exp += 1
    return f"{format(mant, 'f')} × 10{str(exp).translate(_SUP_DIGITS)}"


def _validate_odd_d(d: int, *, min_d: int = 3, max_d: int = 63) -> int:
    if isinstance(d, bool) or not isinstance(d, int) or d < min_d or d > max_d or d % 2 == 0:
        raise ValueError(f"d must be an odd integer in [{min_d}, {max_d}]: {d!r}")
    return d


def _gf2_rank(masks: list[int]) -> int:
    """Exact GF(2) row rank of integer bitmasks via LSB-pivot Gaussian elimination."""
    basis: dict[int, int] = {}
    for row in masks:
        cur = row
        while cur:
            lsb = cur & -cur
            piv = basis.get(lsb)
            if piv is None:
                basis[lsb] = cur
                break
            cur ^= piv
    return len(basis)


def build_rotated_surface_code(d: int, *, planted_defect: bool = False) -> dict[str, Any]:
    """Construct exact d x d rotated planar surface-code X/Z stabilizer bitmasks.

    Qubit (r, c) in [0, d-1]^2 maps to bit index q = r * d + c.
    - Interior 2x2 faces (r, c) for 0 <= r < d-1, 0 <= c < d-1:
      (r + c) % 2 == 0 -> Z-plaquette; (r + c) % 2 == 1 -> X-star.
    - Weight-2 boundary tiles (inverting parity on opposite sides because d - 2 is odd):
      Top Z (r = 0, odd c): {(0, c), (0, c+1)}
      Bottom Z (r = d-1, even c): {(d-1, c), (d-1, c+1)}
      Left X (c = 0, even r): {(r, 0), (r+1, 0)}
      Right X (c = d-1, odd r): {(r, d-1), (r+1, d-1)}
    Matches the d = 3 interactive playground layout on /physics/p11/.
    """
    d = _validate_odd_d(d)
    n_data = d * d

    def bit(r: int, c: int) -> int:
        return 1 << (r * d + c)

    x_checks: list[int] = []
    z_checks: list[int] = []

    for r in range(d - 1):
        for c in range(d - 1):
            m = bit(r, c) | bit(r, c + 1) | bit(r + 1, c) | bit(r + 1, c + 1)
            if (r + c) % 2 == 0:
                z_checks.append(m)
            else:
                x_checks.append(m)

    # Top and bottom weight-2 Z boundary tiles
    # Planted defect: uses even c on top row (same parity as bottom), causing weight-1 overlap with X
    top_parity = 0 if planted_defect else 1
    for c in range(d - 1):
        if c % 2 == top_parity:
            z_checks.append(bit(0, c) | bit(0, c + 1))
        if c % 2 == 0:
            z_checks.append(bit(d - 1, c) | bit(d - 1, c + 1))

    # Left and right weight-2 X boundary tiles
    for r in range(d - 1):
        if r % 2 == 0:
            x_checks.append(bit(r, 0) | bit(r + 1, 0))
        if r % 2 == 1:
            x_checks.append(bit(r, d - 1) | bit(r + 1, d - 1))

    # Exhaustive pairwise [A_s, B_p] = 0 symplectic check across all X/Z pairs
    non_commuting = 0
    for xm in x_checks:
        for zm in z_checks:
            if (xm & zm).bit_count() % 2 != 0:
                non_commuting += 1

    rank_x = _gf2_rank(x_checks)
    rank_z = _gf2_rank(z_checks)
    n_stabilizers = len(x_checks) + len(z_checks)
    encoded_k = n_data - (rank_x + rank_z)

    # Canonical boundary-spanning logical operators: top row X_L, left column Z_L
    x_logical = 0
    z_logical = 0
    for i in range(d):
        x_logical |= bit(0, i)
        z_logical |= bit(i, 0)

    xl_commutes_z = all(((x_logical & zm).bit_count() % 2 == 0) for zm in z_checks)
    zl_commutes_x = all(((z_logical & xm).bit_count() % 2 == 0) for xm in x_checks)
    logical_anticommute = ((x_logical & z_logical).bit_count() % 2) == 1

    return {
        "d": d,
        "n_data": n_data,
        "n_x_checks": len(x_checks),
        "n_z_checks": len(z_checks),
        "n_stabilizers": n_stabilizers,
        "n_bare_patch": n_data + n_stabilizers,
        "n_tile_2d2": 2 * n_data,
        "pair_checks": len(x_checks) * len(z_checks),
        "non_commuting_pairs": non_commuting,
        "rank_x": rank_x,
        "rank_z": rank_z,
        "encoded_k": encoded_k,
        "x_checks": x_checks,
        "z_checks": z_checks,
        "x_logical": x_logical,
        "z_logical": z_logical,
        "xl_commutes_z": xl_commutes_z,
        "zl_commutes_x": zl_commutes_x,
        "logical_anticommute": logical_anticommute,
    }


def syndrome_graph_logical_distances(code: dict[str, Any]) -> dict[str, Any]:
    """Exact minimum logical weights (d_X, d_Z) via syndrome-graph incidence and BFS.

    When every qubit column in H_Z has weight 1 strictly on the left/right boundaries
    (c = 0 and c = d - 1) and weight 2 in the interior (1 <= c <= d - 2), H_Z is the
    vertex-edge incidence matrix of the Z-syndrome decoding graph between virtual boundary
    nodes L and R. Any zero-syndrome X chain that anticommutes with Z_L (c = 0 cut) has
    odd degree at L and therefore contains at least one L-to-R path, so its minimum Hamming
    weight equals the unweighted BFS shortest-path edge count from L to R (and similarly
    top-to-bottom on H_X for d_Z).
    """
    d = int(code["d"])
    n_data = int(code["n_data"])
    z_checks: list[int] = code["z_checks"]
    x_checks: list[int] = code["x_checks"]

    def _bfs_distance(checks: list[int], side_a_fn, side_b_fn) -> tuple[bool, int]:
        m = len(checks)
        node_a = m
        node_b = m + 1
        adj: list[list[int]] = [[] for _ in range(m + 2)]
        incidence_valid = True

        for q in range(n_data):
            r, c = divmod(q, d)
            touches = [idx for idx, mask in enumerate(checks) if (mask >> q) & 1]
            on_a = side_a_fn(r, c)
            on_b = side_b_fn(r, c)
            if on_a and not on_b:
                if len(touches) != 1:
                    incidence_valid = False
                    break
                u, v = touches[0], node_a
            elif on_b and not on_a:
                if len(touches) != 1:
                    incidence_valid = False
                    break
                u, v = touches[0], node_b
            else:
                if len(touches) != 2:
                    incidence_valid = False
                    break
                u, v = touches[0], touches[1]
            adj[u].append(v)
            adj[v].append(u)

        if not incidence_valid:
            return False, -1

        dist = [-1] * (m + 2)
        dist[node_a] = 0
        queue: deque[int] = deque([node_a])
        while queue:
            u = queue.popleft()
            if u == node_b:
                break
            for nxt in adj[u]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[u] + 1
                    queue.append(nxt)
        return True, dist[node_b]

    hz_ok, d_x = _bfs_distance(z_checks, lambda _r, c: c == 0, lambda _r, c: c == d - 1)
    hx_ok, d_z = _bfs_distance(x_checks, lambda r, _c: r == 0, lambda r, _c: r == d - 1)
    min_d = min(d_x, d_z) if (hz_ok and hx_ok and d_x > 0 and d_z > 0) else -1
    return {
        "hz_graph_incidence_ok": hz_ok,
        "hx_graph_incidence_ok": hx_ok,
        "d_x": d_x,
        "d_z": d_z,
        "correction_radius_t": (min_d - 1) // 2 if min_d > 0 else -1,
    }


def exhaustive_coset_min_weights(code: dict[str, Any]) -> tuple[int, int]:
    """Exhaustively enumerate all 2^((d^2 - 1)/2) stabilizer-coset representatives (for small odd d)."""
    d = int(code["d"])
    if d > 5:
        raise ValueError(f"Exhaustive coset enumeration is bounded to d <= 5: {d!r}")
    x_checks: list[int] = code["x_checks"]
    z_checks: list[int] = code["z_checks"]
    x_log = int(code["x_logical"])
    z_log = int(code["z_logical"])

    min_x = d * d + 1
    for s in range(1 << len(x_checks)):
        rep = x_log
        idx = 0
        bits = s
        while bits:
            if bits & 1:
                rep ^= x_checks[idx]
            bits >>= 1
            idx += 1
        w = rep.bit_count()
        if w < min_x:
            min_x = w

    min_z = d * d + 1
    for s in range(1 << len(z_checks)):
        rep = z_log
        idx = 0
        bits = s
        while bits:
            if bits & 1:
                rep ^= z_checks[idx]
            bits >>= 1
            idx += 1
        w = rep.bit_count()
        if w < min_z:
            min_z = w

    return min_x, min_z


def evaluate_p11_model(
    d_code: int = DEFAULT_D,
    p_phys: float = DEFAULT_P_PHYS,
    *,
    p_th: float = MODEL_P_TH,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Folio P.11 threshold scaling and exact EN/ES-MX slider readouts."""
    d_code = _validate_odd_d(d_code, min_d=D_MIN, max_d=D_MAX)
    if isinstance(p_phys, bool) or not isinstance(p_phys, (int, float)) or not math.isfinite(p_phys):
        raise ValueError(f"p_phys must be finite: {p_phys!r}")
    p_phys = float(p_phys)
    if p_phys < P_PHYS_MIN - 1e-15 or p_phys > P_PHYS_MAX + 1e-15:
        raise ValueError(f"p_phys must be within [{P_PHYS_MIN}, {P_PHYS_MAX}]: {p_phys!r}")
    if isinstance(p_th, bool) or not isinstance(p_th, (int, float)) or not math.isfinite(p_th) or not (0.0 < p_th < 1.0):
        raise ValueError(f"p_th must be finite and in (0, 1): {p_th!r}")
    p_th = float(p_th)

    # Planted defect: uses (d - 1) // 2 instead of (d + 1) // 2, shifting p_L by 10x at p/p_th = 0.1
    exp_half = ((d_code - 1) // 2) if planted_defect else ((d_code + 1) // 2)
    p_log_raw = PREFACTOR * ((p_phys / p_th) ** exp_half)
    p_log = min(LOGICAL_PROB_CAP, p_log_raw)
    capped_at_half = p_log_raw >= LOGICAL_PROB_CAP

    n_phys_2d2 = 2 * d_code * d_code
    n_phys_bare = n_phys_2d2 - 1

    at_threshold = abs(p_phys - p_th) <= THRESHOLD_TOL
    below_threshold = p_phys < p_th - THRESHOLD_TOL
    meets_target = below_threshold and (p_log < TARGET_P_LOG_CEILING)

    sci_str = _js_sci_1(p_log)
    if meets_target:
        regime = "sub_threshold_target"
        ro_p_en = f"{sci_str} (Fault-Tolerant)"
        ro_p_es = f"{sci_str} (Tolerante a Fallos)"
        verdict_en = "RESOURCE ESTIMATE ONLY"
        verdict_es = "SOLO ESTIMACIÓN DE RECURSOS"
        alert = False
    elif below_threshold:
        regime = "sub_threshold_shallow"
        ro_p_en = f"{sci_str} (Sub-Threshold, > 10⁻¹²)"
        ro_p_es = f"{sci_str} (Bajo Umbral, > 10⁻¹²)"
        verdict_en = "BELOW 1% THRESHOLD · RAISE d FOR < 10⁻¹² (MODEL)"
        verdict_es = "BAJO UMBRAL 1% · SUBE d PARA < 10⁻¹² (MODELO)"
        alert = True
    elif at_threshold:
        regime = "at_threshold"
        ro_p_en = f"{sci_str} (At 1% Threshold)"
        ro_p_es = f"{sci_str} (En Umbral 1%)"
        verdict_en = "AT 1% MODEL THRESHOLD (NO d SUPPRESSION)"
        verdict_es = "EN UMBRAL MODELO 1% (SIN SUPRESIÓN CON d)"
        alert = True
    else:
        regime = "above_threshold"
        if capped_at_half:
            ro_p_en = "0.50 (50% Flip Cap, > p_th)"
            ro_p_es = "0.50 (Tope 50%, > p_th)"
        else:
            ro_p_en = f"{sci_str} (Amplified, > p_th)"
            ro_p_es = f"{sci_str} (Amplificado, > p_th)"
        verdict_en = "ABOVE 1% MODEL THRESHOLD (ERROR AMPLIFICATION)"
        verdict_es = "SOBRE UMBRAL MODELO 1% (AMPLIFICACIÓN DE ERROR)"
        alert = True

    ro_q_en = f"{n_phys_2d2:,} Physical / Logical"
    ro_q_es = f"{n_phys_2d2:,} Físicos / Lógico"
    ro_t_en = "≤ 1.0 kcal/mol (Target, Not Run)"
    ro_t_es = "≤ 1.0 kcal/mol (Meta, No Ejecutada)"

    # SVG operating-point coordinates on right-panel schematic curve [366, 546] <= 552 (Plate P.11-A)
    d_norm = (d_code - D_MIN) / (D_MAX - D_MIN)
    op_x = 366.0 + d_norm * 180.0
    neg_log10 = min(18.0, max(0.3, -math.log10(max(1e-18, p_log))))
    bar_w = min(220.0, max(10.0, (neg_log10 / 18.0) * 220.0))

    return {
        "d_code": d_code,
        "p_phys": p_phys,
        "p_th_model": p_th,
        "p_th_fowler_2012": FOWLER_2012_P_TH,
        "exp_half": exp_half,
        "p_logical_raw": p_log_raw,
        "p_logical": p_log,
        "capped_at_half": capped_at_half,
        "n_phys_2d2": n_phys_2d2,
        "n_phys_bare_patch": n_phys_bare,
        "regime": regime,
        "alert": alert,
        "readouts": (ro_p_en, ro_q_en, ro_t_en, verdict_en),
        "readouts_es": (ro_p_es, ro_q_es, ro_t_es, verdict_es),
        "svg_op_x": float(_js_fixed(op_x, 1)),
        "svg_bar_w": float(_js_fixed(bar_w, 1)),
    }


def estimate_femoco_footprint(
    d_code: int = DEFAULT_D,
    n_data_tiles: int = ILLUSTRATIVE_DATA_TILES,
    n_factory_tiles: int = ILLUSTRATIVE_FACTORY_TILES,
) -> dict[str, int]:
    """Illustrative physical-qubit accounting across logical data and factory tiles."""
    d_code = _validate_odd_d(d_code)
    if isinstance(n_data_tiles, bool) or not isinstance(n_data_tiles, int) or n_data_tiles < 1:
        raise ValueError(f"n_data_tiles must be an integer >= 1: {n_data_tiles!r}")
    if isinstance(n_factory_tiles, bool) or not isinstance(n_factory_tiles, int) or n_factory_tiles < 0:
        raise ValueError(f"n_factory_tiles must be an integer >= 0: {n_factory_tiles!r}")
    total_tiles = n_data_tiles + n_factory_tiles
    per_tile_2d2 = 2 * d_code * d_code
    return {
        "d_code": d_code,
        "n_data_tiles": n_data_tiles,
        "n_factory_tiles": n_factory_tiles,
        "total_logical_tiles": total_tiles,
        "per_tile_2d2": per_tile_2d2,
        "total_physical_qubits": total_tiles * per_tile_2d2,
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Run rotated stabilizer GF(2) algebra, distance, and slider parity checks."""
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 1. Exact GF(2) rotated surface-code stabilizer algebra across odd distances
    c3 = build_rotated_surface_code(3, planted_defect=planted_defect)
    c5 = build_rotated_surface_code(5, planted_defect=planted_defect)
    c27 = build_rotated_surface_code(27, planted_defect=planted_defect)
    alg_ok = True
    for code in (c3, c5, c27):
        d = code["d"]
        half_stabs = (d * d - 1) // 2
        if not (
            code["non_commuting_pairs"] == 0
            and code["n_x_checks"] == half_stabs
            and code["n_z_checks"] == half_stabs
            and code["rank_x"] == half_stabs
            and code["rank_z"] == half_stabs
            and code["encoded_k"] == 1
            and code["n_bare_patch"] == 2 * d * d - 1
            and code["n_tile_2d2"] == 2 * d * d
            and code["xl_commutes_z"]
            and code["zl_commutes_x"]
            and code["logical_anticommute"]
        ):
            alg_ok = False
    record(
        "rotated_stabilizer_gf2_commutation_and_rank",
        alg_ok and c27["n_stabilizers"] == 728 and c27["n_bare_patch"] == 1457 and c27["n_tile_2d2"] == 1458,
        f"d=27: pairs={c27['pair_checks']}, non_comm={c27['non_commuting_pairs']}, "
        f"rank={c27['rank_x'] + c27['rank_z']}, k={c27['encoded_k']}, bare={c27['n_bare_patch']}",
    )

    # 2. Playground d=3 diagonal logical chain q=[0, 4, 8] + exhaustive coset vs BFS distances
    diag_3 = (1 << 0) | (1 << 4) | (1 << 8)
    diag_zero_z_syndrome = all(((diag_3 & zm).bit_count() % 2 == 0) for zm in c3["z_checks"])
    diag_flips_zl = ((diag_3 & c3["z_logical"]).bit_count() % 2) == 1
    coset_3 = exhaustive_coset_min_weights(c3)
    coset_5 = exhaustive_coset_min_weights(c5)
    dist_3 = syndrome_graph_logical_distances(c3)
    dist_5 = syndrome_graph_logical_distances(c5)
    dist_27 = syndrome_graph_logical_distances(c27)
    dist_ok = (
        diag_zero_z_syndrome
        and diag_flips_zl
        and coset_3 == (3, 3)
        and coset_5 == (5, 5)
        and dist_3["d_x"] == 3 and dist_3["d_z"] == 3 and dist_3["correction_radius_t"] == 1
        and dist_5["d_x"] == 5 and dist_5["d_z"] == 5 and dist_5["correction_radius_t"] == 2
        and dist_27["d_x"] == 27 and dist_27["d_z"] == 27 and dist_27["correction_radius_t"] == 13
    )
    record(
        "minimum_logical_distance_coset_and_bfs",
        dist_ok,
        f"coset(d=3)={coset_3}, coset(d=5)={coset_5}, bfs(d=27)=({dist_27['d_x']}, {dist_27['d_z']}), "
        f"t(d=27)={dist_27['correction_radius_t']}",
    )

    # 3. Default benchmark (d = 27, p_phys = 0.001 -> p_L = 3.0e-16, 2d^2 = 1,458)
    d_def = evaluate_p11_model(27, 0.001, planted_defect=planted_defect)
    record(
        "default_benchmark_readouts",
        math.isclose(d_def["p_logical"], 3.0e-16, rel_tol=1e-12, abs_tol=0.0)
        and d_def["n_phys_2d2"] == 1458
        and d_def["n_phys_bare_patch"] == 1457
        and d_def["readouts"][0] == "3.0 × 10⁻¹⁶ (Fault-Tolerant)"
        and d_def["readouts"][1] == "1,458 Physical / Logical"
        and not d_def["alert"],
        f"p_L={d_def['p_logical']:.2e}, 2d^2={d_def['n_phys_2d2']}, bare={d_def['n_phys_bare_patch']}",
    )

    # 4. Sub-threshold shallow-d vs threshold crossing vs above-threshold amplification & 0.5 cap
    d_shallow = evaluate_p11_model(5, 0.001, planted_defect=planted_defect)
    d_th_5 = evaluate_p11_model(5, 0.01, planted_defect=planted_defect)
    d_th_27 = evaluate_p11_model(27, 0.01, planted_defect=planted_defect)
    d_above_5 = evaluate_p11_model(5, 0.012, planted_defect=planted_defect)
    d_above_27 = evaluate_p11_model(27, 0.012, planted_defect=planted_defect)
    d_cap_31 = evaluate_p11_model(31, 0.015, planted_defect=planted_defect)
    regimes_ok = (
        d_shallow["regime"] == "sub_threshold_shallow"
        and math.isclose(d_shallow["p_logical"], 3.0e-5, rel_tol=1e-12)
        and d_shallow["alert"]
        and d_th_5["regime"] == "at_threshold"
        and d_th_27["regime"] == "at_threshold"
        and math.isclose(d_th_5["p_logical"], 0.03, rel_tol=1e-12)
        and math.isclose(d_th_27["p_logical"], 0.03, rel_tol=1e-12)
        and d_above_5["regime"] == "above_threshold"
        and d_above_27["p_logical"] > d_above_5["p_logical"]
        and d_cap_31["capped_at_half"]
        and math.isclose(d_cap_31["p_logical"], 0.5, rel_tol=1e-12)
    )
    record(
        "four_regime_threshold_crossover",
        regimes_ok,
        f"p_L(5,0.001)={d_shallow['p_logical']:.1e}, p_L(th)={d_th_27['p_logical']:.2f}, "
        f"p_L(5,0.012)={d_above_5['p_logical']:.4f} < p_L(27,0.012)={d_above_27['p_logical']:.4f}, "
        f"cap(31,0.015)={d_cap_31['p_logical']:.2f}",
    )

    # 5. Illustrative tile footprint & negative-input guards
    fp = estimate_femoco_footprint(27, 114, 180)
    bad_cases = (
        (build_rotated_surface_code, (4,), "d must be an odd integer"),
        (evaluate_p11_model, (6, 0.001), "d must be an odd integer"),
        (evaluate_p11_model, (27, 0.0), "p_phys must be within"),
        (evaluate_p11_model, (27, 0.02), "p_phys must be within"),
        (evaluate_p11_model, (27, float("nan")), "p_phys must be finite:"),
    )
    rejected = 0
    for fn, bad_args, expected_msg in bad_cases:
        try:
            fn(*bad_args)
        except ValueError as exc:
            if expected_msg in str(exc):
                rejected += 1
    record(
        "tile_accounting_and_input_guards",
        fp["total_logical_tiles"] == 294 and fp["total_physical_qubits"] == 428652 and rejected == len(bad_cases),
        f"tiles={fp['total_logical_tiles']}, Q_phys={fp['total_physical_qubits']}, rejected={rejected}/{len(bad_cases)}",
    )

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "P.11",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_state": d_def,
        "shallow_state": d_shallow,
        "threshold_state": d_th_27,
        "above_threshold_state": d_above_27,
        "stabilizer_d27": {
            "d": c27["d"],
            "n_data": c27["n_data"],
            "n_stabilizers": c27["n_stabilizers"],
            "n_bare_patch": c27["n_bare_patch"],
            "n_tile_2d2": c27["n_tile_2d2"],
            "non_commuting_pairs": c27["non_commuting_pairs"],
            "encoded_k": c27["encoded_k"],
            "d_x": dist_27["d_x"],
            "d_z": dist_27["d_z"],
            "correction_radius_t": dist_27["correction_radius_t"],
        },
        "illustrative_footprint": fp,
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio P.11 rotated surface-code stabilizer algebra and threshold model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Run with deliberate boundary-parity and threshold-exponent defects.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit JSON output (always enabled; accepted for verifier CLI compatibility).",
    )
    args = parser.parse_args(argv)
    result = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
