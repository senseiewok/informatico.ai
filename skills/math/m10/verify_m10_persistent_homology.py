#!/usr/bin/env python3
"""Offline stdlib verifier for Folio M.10: F_2 simplicial chain homology on the 7-vertex flag 2-skeleton, Edelsbrunner-Letscher-Zomorodian persistence pairing on 2D Vietoris-Rips filtrations, and bilingual Deep Lab slider telemetry.

Checks:
1. Abstract 7-vertex flag 2-skeleton from Plate M.10-A (|V| = 7, |E| = 10, |F| = 1):
   - Enumerates all 35 vertex triples and 35 quadruples of the (7, 10) graph to verify flag
     completeness: (0, 1, 2) is the unique 3-clique (|F| = 1), there are zero 4-cliques
     (|K^(3)| = 0, so beta_k = 0 for k >= 3), and (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 6, 0)
     are three chordless 4-cycles.
   - Verifies the 2D SVG coordinate non-Vietoris-Rips distance witness: non-edge ||v_0 - v_4||_2
     = sqrt(104^2 + 8^2) < edge ||v_5 - v_6||_2 = sqrt(106^2 + 32^2), confirming Plate M.10-A
     is an abstract combinatorial complex rather than a single-threshold 2D Euclidean VR drawing.
   - Builds F_2 boundary matrices d_1 (7 x 10) and d_2 (10 x 1), verifies chain nilpotency
     d_1 * d_2 = 0 (mod 2), computes exact F_2 ranks (rank d_1 = 6, rank d_2 = 1), cross-checks
     beta_0 via union-find connected components, and verifies beta_0 = 1, beta_1 = 3, beta_2 = 0
     and Euler-Poincare identity chi = 7 - 10 + 1 = -2 = beta_0 - beta_1 + beta_2.
2. Edelsbrunner-Letscher-Zomorodian (ELZ) F_2 column-reduction persistence pairing (low(j) pivots)
   on the 2D Vietoris-Rips flag filtrations of Folio M.10's Layer 1 Bubble-Grower Playground:
   - 10-point Ring (R = 115 px): verifies 9 finite H_0 bars [0, 35.5370) px, 1 essential H_0
     class, and 1 persistent H_1 bar [35.5370, 109.3715) px matching nearest-neighbor merge
     r_1 = 115 * sin(pi / 10) and 4-hop spanning-triangle death r_4 = 115 * sin(2 * pi / 5)
     (since 2-hop and 3-hop triangles deformation-retract onto an annulus with beta_1 = 1),
     plus rank-nullity Betti cross-checks at r in {20, 48, 80, 120} px.
   - 15-point Figure-8: verifies 2 persistent H_1 bars ([28.3248, 58.8536) and [28.3248, 63.8119) px)
     and beta_0 = 1, beta_1 = 2 at default r = 48 px.
3. Bilingual Deep Lab slider model (epsilon in [15.0, 140.0] nm, dimensionless display jitter
   sigma in [0.02, 0.35] never equated to nanometers), L_inf diagonal distance 39.0 nm for the
   [38, 116] nm illustrative H_1 bar, and -O-safe --planted-defect falsification.

Explanatory algebraic-topology teaching script; none of these illustrative numbers may be used
for structural, hydrological, or clinical design.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Any

FLAG_7V_COORDS: tuple[tuple[float, float], ...] = (
    (-28.0, -16.0),
    (28.0, -16.0),
    (0.0, 26.0),
    (0.0, -60.0),
    (76.0, -8.0),
    (38.0, 52.0),
    (-68.0, 20.0),
)

FLAG_7V_EDGES: tuple[tuple[int, int], ...] = (
    (0, 1),
    (1, 2),
    (0, 2),
    (0, 3),
    (3, 4),
    (1, 4),
    (4, 5),
    (2, 5),
    (5, 6),
    (0, 6),
)

CHORDLESS_4_CYCLES: tuple[tuple[int, int, int, int], ...] = (
    (0, 3, 4, 1),
    (1, 4, 5, 2),
    (2, 5, 6, 0),
)

SCHEMATIC_H1_BARS_NM: tuple[tuple[float, float], ...] = (
    (38.0, 116.0),
    (48.0, 96.0),
    (60.0, 72.0),
)

RADIUS_CLUSTER_TOL_PX = 1e-9


def _js_round_half_up(val: float) -> int:
    return math.floor(float(val) + 0.5)


def _js_to_fixed(val: float, digits: int) -> str:
    scale = 10 ** digits
    fval = float(val)
    neg = fval < 0.0
    scaled = _js_round_half_up(abs(fval) * scale)
    whole, frac = divmod(scaled, scale)
    sign = "-" if neg and scaled > 0 else ""
    return f"{sign}{whole}.{frac:0{digits}d}" if digits > 0 else f"{sign}{whole}"


def f2_matmul(mat_a: list[list[int]], mat_b: list[list[int]]) -> list[list[int]]:
    """Multiply two matrices over F_2, raising ValueError on dimension mismatch."""
    if not mat_a or not mat_b or not mat_a[0] or not mat_b[0]:
        raise ValueError("F_2 matrices must be non-empty")
    cols_a = len(mat_a[0])
    if any(len(row) != cols_a for row in mat_a) or len(mat_b) != cols_a:
        raise ValueError(f"F_2 matrix dimension mismatch: {len(mat_a)}x{cols_a} vs {len(mat_b)} rows")
    cols_b = len(mat_b[0])
    if any(len(row) != cols_b for row in mat_b):
        raise ValueError("Ragged right-hand F_2 matrix")
    out: list[list[int]] = []
    for i in range(len(mat_a)):
        row_out: list[int] = []
        for j in range(cols_b):
            acc = 0
            for k in range(cols_a):
                acc ^= (mat_a[i][k] & 1) & (mat_b[k][j] & 1)
            row_out.append(acc)
        out.append(row_out)
    return out


def f2_rank(mat: list[list[int]]) -> int:
    """Exact rank of an m x n matrix over F_2 via row reduction."""
    if not mat or not mat[0]:
        return 0
    m_rows = len(mat)
    n_cols = len(mat[0])
    rows = [sum((row[c] & 1) << c for c in range(n_cols)) for row in mat]
    rank = 0
    for c in range(n_cols):
        bit = 1 << c
        piv = -1
        for r in range(rank, m_rows):
            if rows[r] & bit:
                piv = r
                break
        if piv < 0:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        piv_row = rows[rank]
        for r in range(m_rows):
            if r != rank and (rows[r] & bit):
                rows[r] ^= piv_row
        rank += 1
    return rank


def verify_chain_nilpotency(d_prev: list[list[int]], d_curr: list[list[int]]) -> list[list[int]]:
    """Verify d_{k-1} o d_k = 0 (mod 2), raising ValueError when chain nilpotency fails."""
    prod = f2_matmul(d_prev, d_curr)
    for r_idx, row in enumerate(prod):
        for c_idx, val in enumerate(row):
            if val != 0:
                raise ValueError(
                    f"Chain nilpotency violated: (d_prev * d_curr)[{r_idx}][{c_idx}] = {val} != 0 (mod 2)"
                )
    return prod


def evaluate_flag_7v_skeleton(*, planted_defect: bool = False) -> dict[str, Any]:
    """Audit the 7-vertex flag 2-skeleton drawn in Plate M.10-A."""
    n_verts = len(FLAG_7V_COORDS)
    edges = [tuple(sorted(e)) for e in FLAG_7V_EDGES]
    edge_set = set(edges)

    # Enumerate all 3-cliques and 4-cliques to prove flag completeness and |K^(3)| = 0.
    triangles: list[tuple[int, int, int]] = []
    for i in range(n_verts):
        for j in range(i + 1, n_verts):
            if (i, j) not in edge_set:
                continue
            for k in range(j + 1, n_verts):
                if (i, k) in edge_set and (j, k) in edge_set:
                    triangles.append((i, j, k))

    tetrahedra_count = 0
    for i in range(n_verts):
        for j in range(i + 1, n_verts):
            for k in range(j + 1, n_verts):
                for m in range(k + 1, n_verts):
                    quad = (i, j, k, m)
                    all_pairs = True
                    for a_idx in range(4):
                        for b_idx in range(a_idx + 1, 4):
                            if (quad[a_idx], quad[b_idx]) not in edge_set:
                                all_pairs = False
                                break
                    if all_pairs:
                        tetrahedra_count += 1

    chordless_ok = True
    for cyc in CHORDLESS_4_CYCLES:
        c_edges = [
            tuple(sorted((cyc[0], cyc[1]))),
            tuple(sorted((cyc[1], cyc[2]))),
            tuple(sorted((cyc[2], cyc[3]))),
            tuple(sorted((cyc[3], cyc[0]))),
        ]
        diags = [
            tuple(sorted((cyc[0], cyc[2]))),
            tuple(sorted((cyc[1], cyc[3]))),
        ]
        if not all(e in edge_set for e in c_edges) or any(d in edge_set for d in diags):
            chordless_ok = False

    # Build F_2 boundary matrices d_1 (7 x 10) and d_2 (10 x 1).
    edge_index = {e: idx for idx, e in enumerate(edges)}
    d1 = [[0 for _ in range(len(edges))] for _ in range(n_verts)]
    for col, (u, v) in enumerate(edges):
        d1[u][col] = 1
        d1[v][col] = 1

    d2 = [[0 for _ in range(len(triangles))] for _ in range(len(edges))]
    for col, (u, v, w) in enumerate(triangles):
        d2[edge_index[(u, v)]][col] = 1
        d2[edge_index[(v, w)]][col] = 1
        if not planted_defect:
            d2[edge_index[(u, w)]][col] = 1

    prod = f2_matmul(d1, d2)
    nilpotent = all(val == 0 for row in prod for val in row)
    rank_d1 = f2_rank(d1)
    rank_d2 = f2_rank(d2)

    # Independent union-find check for connected components beta_0.
    parent = list(range(n_verts))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
    uf_components = len({find(i) for i in range(n_verts)})

    betti_0 = n_verts - rank_d1
    ker_d1 = len(edges) - rank_d1
    betti_1 = ker_d1 - rank_d2
    betti_2 = len(triangles) - rank_d2
    chi_simplex = n_verts - len(edges) + len(triangles)
    chi_betti = betti_0 - betti_1 + betti_2

    # Non-VR 2D Euclidean witness on Plate M.10-A's planar coordinates.
    dist_non_edge_04 = math.hypot(
        FLAG_7V_COORDS[0][0] - FLAG_7V_COORDS[4][0],
        FLAG_7V_COORDS[0][1] - FLAG_7V_COORDS[4][1],
    )
    dist_edge_56 = math.hypot(
        FLAG_7V_COORDS[5][0] - FLAG_7V_COORDS[6][0],
        FLAG_7V_COORDS[5][1] - FLAG_7V_COORDS[6][1],
    )

    return {
        "vertices": n_verts,
        "edges": len(edges),
        "triangles": len(triangles),
        "tetrahedra": tetrahedra_count,
        "unique_flag_triangle": list(triangles[0]) if len(triangles) == 1 else [],
        "three_chordless_4_cycles_verified": chordless_ok,
        "chain_nilpotent_d1_d2_zero": nilpotent,
        "rank_d1": rank_d1,
        "rank_d2": rank_d2,
        "union_find_components": uf_components,
        "betti_0": betti_0,
        "betti_1": betti_1,
        "betti_2": betti_2,
        "euler_chi": chi_simplex,
        "euler_betti_alternation": chi_betti,
        "non_vr_planar_witness": {
            "non_edge_0_4_px": round(dist_non_edge_04, 4),
            "edge_5_6_px": round(dist_edge_56, 4),
            "abstract_not_2d_vr": dist_non_edge_04 < dist_edge_56,
        },
    }


def build_ring_10pt() -> list[tuple[float, float]]:
    """Exact 10-point circle coordinates (R = 115 px) from playgrounds-math.mjs loadRing()."""
    pts: list[tuple[float, float]] = []
    for i in range(10):
        ang = (i / 10.0) * math.pi * 2.0
        pts.append((205.0 + 115.0 * math.cos(ang), 205.0 + 115.0 * math.sin(ang)))
    return pts


def build_fig8_15pt() -> list[tuple[float, float]]:
    """Exact 15-point figure-8 coordinates from playgrounds-math.mjs loadFig8()."""
    pts: list[tuple[float, float]] = []
    for i in range(8):
        ang = (i / 8.0) * math.pi * 2.0
        pts.append((145.0 + 68.0 * math.cos(ang), 205.0 + 75.0 * math.sin(ang)))
    for i in range(1, 8):
        ang = (i / 8.0) * math.pi * 2.0 + math.pi
        pts.append((270.0 + 68.0 * math.cos(ang), 205.0 + 75.0 * math.sin(ang)))
    return pts


def _cluster_radii(raw_radii: list[float], tol: float = RADIUS_CLUSTER_TOL_PX) -> list[float]:
    """Snap IEEE-754 near-equal filtration radii within tol to a single canonical cluster value."""
    if not raw_radii:
        return []
    unique_sorted = sorted(raw_radii)
    clusters: list[float] = [unique_sorted[0]]
    for val in unique_sorted[1:]:
        if abs(val - clusters[-1]) > tol:
            clusters.append(val)
    out: list[float] = []
    for val in raw_radii:
        best = clusters[0]
        best_diff = abs(val - best)
        for cand in clusters[1:]:
            diff = abs(val - cand)
            if diff < best_diff:
                best = cand
                best_diff = diff
        out.append(best)
    return out


def vr_betti_slice(pts: list[tuple[float, float]], radius: float) -> dict[str, int]:
    """Independent rank-nullity Betti slice (beta_0, beta_1) of VR 2-skeleton at ball radius r."""
    n = len(pts)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edge_idx: dict[tuple[int, int], int] = {}
    adj: list[set[int]] = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) <= 2.0 * radius + 1e-12:
                edge_idx[(i, j)] = len(edge_idx)
                adj[i].add(j)
                adj[j].add(i)
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[ri] = rj

    comps = len({find(i) for i in range(n)})
    basis: dict[int, int] = {}
    tris = 0
    for i in range(n):
        for j in range(i + 1, n):
            if j not in adj[i]:
                continue
            eij = edge_idx[(i, j)]
            for k in range(j + 1, n):
                if k in adj[i] and k in adj[j]:
                    tris += 1
                    eik = edge_idx[(i, k)]
                    ejk = edge_idx[(j, k)]
                    row = (1 << eij) | (1 << eik) | (1 << ejk)
                    while row:
                        piv = row.bit_length() - 1
                        if piv in basis:
                            row ^= basis[piv]
                        else:
                            basis[piv] = row
                            break
    edges_count = len(edge_idx)
    loops = max(0, edges_count - n + comps - len(basis))
    return {"beta_0": comps, "beta_1": loops, "edges": edges_count, "triangles": tris}


def elz_vr_persistence_2skeleton(
    pts: list[tuple[float, float]],
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Run Edelsbrunner-Letscher-Zomorodian F_2 boundary reduction on the 2D VR 2-skeleton."""
    n = len(pts)
    pair_r: dict[tuple[int, int], float] = {}
    raw_vals: list[float] = [0.0]
    for i in range(n):
        for j in range(i + 1, n):
            r_ij = 0.5 * math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1])
            pair_r[(i, j)] = r_ij
            raw_vals.append(r_ij)

    snapped = _cluster_radii(raw_vals)
    snap_map = {raw: cl for raw, cl in zip(raw_vals, snapped)}

    simplices: list[tuple[float, int, tuple[int, ...]]] = []
    for v in range(n):
        simplices.append((0.0, 0, (v,)))
    for (i, j), r_raw in pair_r.items():
        simplices.append((snap_map[r_raw], 1, (i, j)))
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                r_tri = max(snap_map[pair_r[(i, j)]], snap_map[pair_r[(i, k)]], snap_map[pair_r[(j, k)]])
                simplices.append((r_tri, 2, (i, j, k)))

    # Sort strictly by (filtration_radius, dimension, vertex_tuple) so faces precede cofaces.
    simplices.sort(key=lambda item: (item[0], item[1], item[2]))
    simp_to_idx = {item[2]: idx for idx, item in enumerate(simplices)}

    low_pivots: dict[int, int] = {}
    reduced_cols: dict[int, int] = {}
    paired_births: set[int] = set()
    h0_bars: list[tuple[float, float]] = []
    h1_bars: list[tuple[float, float]] = []

    for j_idx, (r_death, dim, verts) in enumerate(simplices):
        if dim == 0:
            continue
        col_mask = 0
        for drop in range(len(verts)):
            face = verts[:drop] + verts[drop + 1 :]
            col_mask |= 1 << simp_to_idx[face]

        guard_steps = 0
        while col_mask != 0:
            low_row = col_mask.bit_length() - 1
            if low_row not in low_pivots:
                low_pivots[low_row] = j_idx
                reduced_cols[j_idx] = col_mask
                paired_births.add(low_row)
                r_birth, b_dim, _ = simplices[low_row]
                if r_death - r_birth > RADIUS_CLUSTER_TOL_PX:
                    if b_dim == 0:
                        h0_bars.append((r_birth, r_death))
                    elif b_dim == 1:
                        h1_bars.append((r_birth, r_death))
                break
            prev_col = reduced_cols[low_pivots[low_row]]
            if planted_defect:
                # Planted defect: replaces F_2 mod-2 XOR cancellation with monotone Boolean OR.
                col_mask |= prev_col
                col_mask &= ~(1 << low_row)
            else:
                col_mask ^= prev_col
            guard_steps += 1
            if guard_steps > len(simplices) + 4:
                break

    essential_h0 = sum(
        1
        for idx, (_, dim, _) in enumerate(simplices)
        if dim == 0 and idx not in paired_births
    )
    h0_bars.sort()
    h1_bars.sort()
    return {
        "simplex_count_2skeleton": len(simplices),
        "essential_h0_count": essential_h0,
        "finite_h0_count": len(h0_bars),
        "h0_bars_px": [[round(b, 6), round(d, 6)] for b, d in h0_bars],
        "h1_bars_px": [[round(b, 6), round(d, 6)] for b, d in h1_bars],
    }


def evaluate_m10_slider(eps_nm: float, sigma_dimless: float) -> dict[str, Any]:
    """Deterministic twin of Folio M.10's bilingual Deep Lab solver in src/modules/solvers.mjs."""
    if isinstance(eps_nm, bool) or not isinstance(eps_nm, (int, float)) or not math.isfinite(eps_nm):
        raise ValueError("Filtration scale eps_nm must be finite")
    if isinstance(sigma_dimless, bool) or not isinstance(sigma_dimless, (int, float)) or not math.isfinite(sigma_dimless):
        raise ValueError("Jitter index sigma_dimless must be finite")
    if eps_nm < 15.0 - 1e-9 or eps_nm > 140.0 + 1e-9:
        raise ValueError("Filtration scale eps_nm must lie in [15.0, 140.0] nm")
    if sigma_dimless < 0.02 - 1e-9 or sigma_dimless > 0.35 + 1e-9:
        raise ValueError("Jitter index sigma_dimless must lie in [0.02, 0.35]")

    eps_step = _js_round_half_up((float(eps_nm) - 15.0) / 5.0)
    eps_clamped = max(15.0, min(140.0, 15.0 + 5.0 * eps_step))
    sig_cent = max(2, min(35, _js_round_half_up(float(sigma_dimless) * 100.0)))
    sig_clamped = sig_cent / 100.0

    eps_str = _js_to_fixed(eps_clamped, 1)
    diam_str = _js_to_fixed(2.0 * eps_clamped, 1)
    sig_str = _js_to_fixed(sig_clamped, 2)

    active_flags = [bool(b <= eps_clamped < d) for b, d in SCHEMATIC_H1_BARS_NM]
    active_count = sum(1 for flag in active_flags if flag)
    scan_x = _js_to_fixed(380.0 + 1.96 * (eps_clamped - 15.0), 1)
    longest_diag_nm = 0.5 * (SCHEMATIC_H1_BARS_NM[0][1] - SCHEMATIC_H1_BARS_NM[0][0])

    r0_en = "Fixed Text · β₀ = 1 · β₁ = 3 · β₂ = 0 · χ = 7 − 10 + 1 = −2"
    r0_es = "Texto fijo · β₀ = 1 · β₁ = 3 · β₂ = 0 · χ = 7 − 10 + 1 = −2"
    r1_en = f"ε = {eps_str} nm (t = {diam_str} nm) · {active_count}/3 schematic H₁ bars active ([38, 116] nm)"
    r1_es = f"ε = {eps_str} nm (t = {diam_str} nm) · {active_count}/3 barras H₁ esquemáticas activas ([38, 116] nm)"
    r2_en = f"σ = {sig_str} (dimensionless display index; d_B ≤ ||f − g||_∞ needs matching units)"
    r2_es = f"σ = {sig_str} (índice adimensional; d_B ≤ ||f − g||_∞ exige unidades iguales)"
    r3_en = "Fixed Text · EXPLANATORY MODEL · NOT A DESIGN METHOD"
    r3_es = "Texto fijo · MODELO EXPLICATIVO · NO ES MÉTODO DE DISEÑO"

    return {
        "eps_nm": eps_clamped,
        "vr_diameter_nm": 2.0 * eps_clamped,
        "sigma_dimless": sig_clamped,
        "active_schematic_h1_bars": active_count,
        "bar_opacities": ["1" if f else "0.38" for f in active_flags],
        "scan_x_px": scan_x,
        "longest_h1_diag_dist_nm": longest_diag_nm,
        "pCap_en": "Simplicial Filtration Scale",
        "pCap_es": "Escala de Filtración Simplicial",
        "cCap_en": "Point-Cloud Perturbation Noise",
        "cCap_es": "Ruido de Perturbación",
        "pLabel": f"{eps_str} nm",
        "cLabel": f"σ = {sig_str}",
        "inlineP_en": f"Simplicial Filtration Scale = {eps_str} nm",
        "inlineP_es": f"Escala de filtración simplicial = {eps_str} nm",
        "ariaValueNow": eps_str,
        "ariaValueText_en": f"Simplicial filtration scale epsilon = {eps_str} nanometers",
        "ariaValueText_es": f"Escala de filtración simplicial épsilon = {eps_str} nanómetros",
        "readouts": [r0_en, r1_en, r2_en, r3_en],
        "readouts_es": [r0_es, r1_es, r2_es, r3_es],
        "svg_left_head_en": "7-Vertex Flag 2-Skeleton (|V|=7, |E|=10, |F|=1)",
        "svg_left_head_es": "2-Esqueleto Bandera, 7 Vértices (|V|=7, |E|=10, |F|=1)",
        "svg_right_head_en": "Schematic Barcode ([15, 140] nm Teaching Axis)",
        "svg_right_head_es": "Código de Barras Esquemático (Eje [15, 140] nm)",
        "svg_bar_note_en": "H₁ bar: [38, 116] nm (illustrative)",
        "svg_bar_note_es": "Barra H₁: [38, 116] nm (ilustrativa)",
        "svg_betti_en": "Fixed Invariants: β₀ = 1 · β₁ = 3 Loops · χ = −2",
        "svg_betti_es": "Invariantes fijos: β₀ = 1 · β₁ = 3 ciclos · χ = −2",
        "svg_stab_en": f"ε={eps_str} nm ({active_count}/3) · d_B ≤ ||f−g||_∞ (illustration, not data)",
        "svg_stab_es": f"ε={eps_str} nm ({active_count}/3) · d_B ≤ ||f−g||_∞ (ilustración, no datos)",
        "badge_en": f"[LIVE M10] {r1_en} · σ = {sig_str}",
        "badge_es": f"[LIVE M10] {r1_es} · σ = {sig_str}",
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Run all Folio M.10 algebraic-topology and persistence checks."""
    flag7 = evaluate_flag_7v_skeleton(planted_defect=planted_defect)
    ring_pts = build_ring_10pt()
    fig8_pts = build_fig8_15pt()

    ring_elz = elz_vr_persistence_2skeleton(ring_pts, planted_defect=planted_defect)
    fig8_elz = elz_vr_persistence_2skeleton(fig8_pts, planted_defect=planted_defect)

    r1_exact = 115.0 * math.sin(math.pi / 10.0)
    r4_exact = 115.0 * math.sin(2.0 * math.pi / 5.0)
    ring_h1 = ring_elz["h1_bars_px"]
    ring_h1_birth = ring_h1[0][0] if len(ring_h1) == 1 else -1.0
    ring_h1_death = ring_h1[0][1] if len(ring_h1) == 1 else -1.0

    ring_slices = {str(r): vr_betti_slice(ring_pts, float(r)) for r in (20, 48, 80, 120)}
    fig8_r48 = vr_betti_slice(fig8_pts, 48.0)

    # Cross-check ELZ barcode counts against independent rank-nullity Betti slices across all 4 radii.
    elz_matches_slices = True
    for r_test in (20.0, 48.0, 80.0, 120.0):
        b0_bar = ring_elz["essential_h0_count"] + sum(
            1 for b, d in ring_elz["h0_bars_px"] if b <= r_test < d
        )
        b1_bar = sum(1 for b, d in ring_elz["h1_bars_px"] if b <= r_test < d)
        sl = ring_slices[str(int(r_test))]
        if b0_bar != sl["beta_0"] or b1_bar != sl["beta_1"]:
            elz_matches_slices = False

    default_slider = evaluate_m10_slider(65.0, 0.08)

    checks = {
        "flag_7v_unique_triangle_and_zero_4cliques": (
            flag7["vertices"] == 7
            and flag7["edges"] == 10
            and flag7["triangles"] == 1
            and flag7["tetrahedra"] == 0
            and flag7["three_chordless_4_cycles_verified"]
        ),
        "flag_7v_chain_nilpotency_d1_d2_zero": flag7["chain_nilpotent_d1_d2_zero"],
        "flag_7v_betti_and_euler_poincare": (
            flag7["betti_0"] == 1
            and flag7["betti_1"] == 3
            and flag7["betti_2"] == 0
            and flag7["union_find_components"] == 1
            and flag7["euler_chi"] == -2
            and flag7["euler_betti_alternation"] == -2
            and flag7["non_vr_planar_witness"]["abstract_not_2d_vr"]
        ),
        "ring_10pt_elz_h1_birth_r1_and_4hop_death_r4": (
            ring_elz["essential_h0_count"] == 1
            and ring_elz["finite_h0_count"] == 9
            and len(ring_h1) == 1
            and abs(ring_h1_birth - r1_exact) < 1e-5
            and abs(ring_h1_death - r4_exact) < 1e-5
        ),
        "ring_10pt_elz_matches_rank_nullity_slices": (
            elz_matches_slices
            and ring_slices["48"]["beta_0"] == 1
            and ring_slices["48"]["beta_1"] == 1
            and ring_slices["80"]["beta_1"] == 1
            and ring_slices["120"]["beta_1"] == 0
        ),
        "fig8_15pt_two_persistent_loops_at_r48": (
            fig8_elz["essential_h0_count"] == 1
            and len(fig8_elz["h1_bars_px"]) == 2
            and fig8_r48["beta_0"] == 1
            and fig8_r48["beta_1"] == 2
        ),
        "default_slider_telemetry_and_diag_distance": (
            default_slider["active_schematic_h1_bars"] == 3
            and default_slider["scan_x_px"] == "478.0"
            and abs(default_slider["longest_h1_diag_dist_nm"] - 39.0) < 1e-9
        ),
    }
    all_ok = all(checks.values())
    failures = [name for name, ok in checks.items() if not ok]
    return {
        "folio": "M.10",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "checks": checks,
        "failures": failures,
        "flag_skeleton_7v": flag7,
        "ring_10pt_vr": {
            "h1_birth_radius_px": ring_h1_birth,
            "h1_death_radius_px": ring_h1_death,
            "analytic_r1_px": round(r1_exact, 6),
            "analytic_r4_px": round(r4_exact, 6),
            "essential_h0_count": ring_elz["essential_h0_count"],
            "finite_h0_count": ring_elz["finite_h0_count"],
            "h1_bars_px": ring_h1,
            "slices": ring_slices,
        },
        "fig8_15pt_vr": {
            "h1_bars_px": fig8_elz["h1_bars_px"],
            "r48_slice": fig8_r48,
        },
        "default_slider": default_slider,
        "scope_boundary": (
            "Explanatory algebraic-topology teaching model only; [38, 116] nm is fixed illustrative text "
            "and none of these numbers may be used for structural, hydrological, or clinical design."
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio M.10 F_2 homology and VR persistence")
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Plant F_2 boundary incidence and non-XOR column-reduction defects that must fail",
    )
    args = parser.parse_args(argv)
    result = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
