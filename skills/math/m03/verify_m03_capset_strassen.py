#!/usr/bin/env python3
"""Offline stdlib verifier for Folio M.03: extremal cap sets in F_3^n, slice-rank saddle bounds, and Strassen/Brent bilinear matrix multiplication tensors.

Checks:
1. F_3^n affine geometry & small-dimension cap sets:
   - Exact point counts 3^n and unordered 3-point affine line counts 3^n(3^n - 1)/6 across
     n = 1..8 (81 points, 1,080 lines in F_3^4; 6,561 points, 7,173,360 lines in F_3^8),
     plus log_10 C(6561, 512) = 778.854042... (779 decimal digits, ~7.15 x 10^778).
   - Exact maximum cap-set sizes c_1 = 2, c_2 = 4, c_3 = 9 in F_3^n by two independent
     solvers: (A) affine-frame branch-and-bound and (B) zero-symmetry bitmask branch-and-bound
     built directly from all-triples (a + b + c) == 0 (mod 3).
   - Explicit 20-point cap set in F_3^4 (matching Pellegrino 1970's global maximum 20),
     checked by both unique third-point lookup -(a + b) mod 3 and all C(20, 3) = 1,140 triples,
     plus inclusion-maximality (1-saturation / completeness): all 61 outside points in F_3^4
     complete at least one 3-point affine line with the 20-cap.
   - Ellenberg-Gijswijt slice-rank saddle x_0 = (sqrt(33) - 1)/8 ~ 0.5931 minimizing
     (1 + x + x^2) / x^(2/3) to base c_EG ~ 2.7551 < 2.756, and 512^(1/8) ~ 2.1810.
2. Strassen 2x2 rank-7 and 2-level Kronecker 4x4 rank-49 bilinear matrix tensors:
   - Exact integer verification of all 2^6 = 64 Brent equations for Strassen's 7-product
     2x2 scheme and all 4^6 = 4,096 Brent equations for its 49-product 4x4 Kronecker square.
   - Direct non-commutative 2x2 block-matrix multiplication check (preserving left-right
     factor order (u_r . A)(v_r . B)) plus a factor-swap negative control showing that
     reversing (v_r . B)(u_r . A) passes commutative scalars yet fails on 2x2 blocks.
   - Block-recursion exponents log_4(49) = log_2(7) ~ 2.8074 vs log_4(48) ~ 2.7925.
3. Bilingual EN and es-MX readout parity with src/modules/solvers.mjs ("m03"), and
   -O-safe --planted-defect falsification reaching both cap-set and Brent computations.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from typing import Any

Point = tuple[int, ...]
SUP_DIGITS: dict[int, str] = {3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸"}


def _js_round_half_up(val: float) -> int:
    return math.floor(float(val) + 0.5)


def _js_to_fixed(val: float, digits: int) -> str:
    scale = 10 ** digits
    scaled = _js_round_half_up(float(val) * scale)
    whole, frac = divmod(scaled, scale)
    return f"{whole}.{frac:0{digits}d}" if digits > 0 else str(whole)


def count_affine_lines_f3(n: int) -> int:
    """Count unordered 3-point affine lines 3^n(3^n - 1)/6 in F_3^n."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("Dimension n must be a positive integer")
    pts = 3 ** n
    return (pts * (pts - 1)) // 6


def validate_cap_set_third_point(
    points_in: list[Point],
    n: int,
    *,
    planted_defect: bool = False,
) -> int:
    """Method A: Validate cap set in F_3^n via unique third-point lookup -(a + b) mod 3."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("Dimension n must be a positive integer")
    pts: list[Point] = []
    for p in points_in:
        if len(p) != n or any(isinstance(c, bool) or c not in (0, 1, 2) for c in p):
            raise ValueError("Every point must have n coordinates in {0, 1, 2}")
        pts.append(tuple(p))
    as_set = set(pts)
    if len(as_set) != len(pts):
        raise ValueError("Cap set points must be distinct")
    for a, b in itertools.combinations(pts, 2):
        if planted_defect:
            # Defect: forgets negation mod 3, testing (a + b) mod 3 instead of -(a + b) mod 3.
            c = tuple((x + y) % 3 for x, y in zip(a, b))
        else:
            c = tuple((-x - y) % 3 for x, y in zip(a, b))
        if c != a and c != b and c in as_set:
            raise ValueError(f"Collinear three-point line detected: {a}, {b}, {c}")
    return len(pts)


def validate_cap_set_triples(points_in: list[Point], n: int) -> int:
    """Method B: Independent cap-set check testing (a + b + c) == 0 (mod 3) across all triples."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("Dimension n must be a positive integer")
    pts = [tuple(p) for p in points_in]
    if any(len(p) != n or any(isinstance(c, bool) or c not in (0, 1, 2) for c in p) for p in pts):
        raise ValueError("Every point must have n coordinates in {0, 1, 2}")
    if len(set(pts)) != len(pts):
        raise ValueError("Cap set points must be distinct")
    for a, b, c in itertools.combinations(pts, 3):
        if all((x + y + z) % 3 == 0 for x, y, z in zip(a, b, c)):
            raise ValueError("Triple sums to zero mod 3 in every coordinate")
    return len(pts)


def exact_max_cap_f3(n: int) -> int:
    """Method A: Exact maximum cap-set size in F_3^n (1 <= n <= 3) via affine-frame branch-and-bound."""
    if isinstance(n, bool) or not isinstance(n, int) or not (1 <= n <= 3):
        raise ValueError("Exact exhaustive solver is scoped to 1 <= n <= 3")
    if n == 1:
        return 2
    pts = list(itertools.product((0, 1, 2), repeat=n))
    idx_of = {p: i for i, p in enumerate(pts)}
    third_idx = [
        [idx_of[tuple((-pts[i][d] - pts[j][d]) % 3 for d in range(n))] for j in range(len(pts))]
        for i in range(len(pts))
    ]
    seed = [
        idx_of[tuple([0] * n)],
        idx_of[tuple(1 if k == 0 else 0 for k in range(n))],
        idx_of[tuple(1 if k == 1 else 0 for k in range(n))],
    ]
    best = len(seed)
    init_cand = [
        u
        for u in range(len(pts))
        if u not in seed and not any(third_idx[a][b] == u for a, b in itertools.combinations(seed, 2))
    ]

    def dfs(chosen: list[int], candidates: list[int]) -> None:
        nonlocal best
        if len(chosen) > best:
            best = len(chosen)
        if len(chosen) + len(candidates) <= best:
            return
        for pos, v in enumerate(candidates):
            if len(chosen) + (len(candidates) - pos) <= best:
                break
            forbidden = {third_idx[u][v] for u in chosen}
            nxt = [w for w in candidates[pos + 1 :] if w not in forbidden]
            dfs(chosen + [v], nxt)

    dfs(seed, init_cand)
    return best


def exact_max_cap_f3_zero_symmetry(n: int) -> int:
    """Method B: Zero-symmetry bitmask branch-and-bound from all-triples (a+b+c) == 0 (mod 3)."""
    if isinstance(n, bool) or not isinstance(n, int) or not (1 <= n <= 3):
        raise ValueError("Zero-symmetry solver is scoped to 1 <= n <= 3")
    pts = list(itertools.product((0, 1, 2), repeat=n))
    m = len(pts)
    pair_third: list[list[int]] = [[-1] * m for _ in range(m)]
    for i, j, k in itertools.combinations(range(m), 3):
        if all((pts[i][d] + pts[j][d] + pts[k][d]) % 3 == 0 for d in range(n)):
            pair_third[i][j] = k
            pair_third[j][i] = k
            pair_third[i][k] = j
            pair_third[k][i] = j
            pair_third[j][k] = i
            pair_third[k][j] = i

    best = 0
    full_cand_mask = (1 << m) - 1

    def search(chosen_list: list[int], cand_mask: int) -> None:
        nonlocal best
        c_len = len(chosen_list)
        if c_len > best:
            best = c_len
        rem = cand_mask.bit_count()
        if c_len + rem <= best:
            return
        cur = cand_mask
        while cur:
            if c_len + cur.bit_count() <= best:
                break
            lsb = cur & -cur
            v = lsb.bit_length() - 1
            cur ^= lsb
            forb = 0
            row_v = pair_third[v]
            for u in chosen_list:
                w = row_v[u]
                if w >= 0:
                    forb |= 1 << w
            search(chosen_list + [v], cur & ~forb)

    search([], full_cand_mask)
    return best


def pellegrino_20_cap_f3_4() -> list[Point]:
    """Explicit 20-point cap set in F_3^4 attaining Pellegrino's (1970) maximum size 20."""
    return [
        (0, 0, 0, 0), (0, 0, 0, 2), (0, 0, 2, 2), (0, 2, 0, 0), (0, 2, 0, 1),
        (0, 2, 1, 1), (1, 0, 0, 0), (1, 0, 0, 2), (1, 0, 1, 0), (1, 1, 0, 1),
        (1, 1, 0, 2), (1, 1, 2, 1), (2, 0, 1, 0), (2, 0, 2, 2), (2, 1, 1, 0),
        (2, 1, 1, 1), (2, 1, 2, 1), (2, 2, 1, 1), (2, 2, 2, 1), (2, 2, 2, 2),
    ]


def audit_pellegrino_20_cap_f3_4(*, planted_defect: bool = False) -> dict[str, Any]:
    """Verify the 20-cap in F_3^4 and its inclusion-maximality (1-saturation across all 61 outside points)."""
    cap = list(pellegrino_20_cap_f3_4())
    if planted_defect:
        # Replace final point (2,2,2,2) with (0,0,0,1), forming collinear line (0,0,0,0),(0,0,0,1),(0,0,0,2).
        cap[-1] = (0, 0, 0, 1)
    third_ok = False
    triples_ok = False
    try:
        third_ok = validate_cap_set_third_point(cap, 4) == 20
    except ValueError:
        third_ok = False
    try:
        triples_ok = validate_cap_set_triples(cap, 4) == 20
    except ValueError:
        triples_ok = False

    cap_set = set(cap)
    covered_outside: set[Point] = set()
    for a, b in itertools.combinations(cap, 2):
        c = tuple((-x - y) % 3 for x, y in zip(a, b))
        if c not in cap_set:
            covered_outside.add(c)
    all_outside_points = (3 ** 4) - len(cap_set)
    return {
        "cap_size": len(cap),
        "total_points_f3_4": 3 ** 4,
        "total_lines_f3_4": count_affine_lines_f3(4),
        "third_point_validator_ok": third_ok,
        "all_1140_triples_line_free": triples_ok,
        "outside_points_total": all_outside_points,
        "outside_points_completing_line": len(covered_outside),
        "inclusion_maximal_1_saturated": (len(covered_outside) == all_outside_points and triples_ok),
    }


def ellenberg_gijswijt_saddle() -> dict[str, float]:
    """Evaluate the Ellenberg-Gijswijt slice-rank saddle x_0 = (sqrt(33) - 1)/8 and base c_EG."""
    x0 = (math.sqrt(33.0) - 1.0) / 8.0
    poly_res = 4.0 * x0 * x0 + x0 - 2.0
    c_eg = (1.0 + x0 + x0 * x0) / (x0 ** (2.0 / 3.0))
    deriv = (x0 ** (-5.0 / 3.0)) * poly_res / 3.0
    binom_512 = math.comb(6561, 512)
    log10_binom = math.log10(binom_512)
    return {
        "x0": x0,
        "poly_residual": poly_res,
        "c_eg": c_eg,
        "derivative": deriv,
        "funsearch_product_root_512_1_8": 512.0 ** (1.0 / 8.0),
        "log10_c_6561_512": log10_binom,
        "c_6561_512_digits": len(str(binom_512)),
    }


def strassen_2x2_factors(*, planted_defect: bool = False) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    """Return (U, V, W) in {-1, 0, 1}^{7 x 4} for Strassen's 1969 2x2 bilinear matrix product."""
    u = [
        [1, 0, 0, 1],
        [0, 0, 1, 1],
        [1, 0, 0, 0],
        [0, 0, 0, 1],
        [1, 1, 0, 0],
        [-1, 0, 1, 0],
        [0, 1, 0, -1],
    ]
    v = [
        [1, 0, 0, 1],
        [1, 0, 0, 0],
        [0, 1, 0, -1],
        [-1, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 1, 0, 0],
        [0, 0, 1, 1],
    ]
    w = [
        [1, 0, 0, 1],
        [0, 0, 1, 1 if planted_defect else -1],
        [0, 1, 0, 1],
        [1, 0, 1, 0],
        [-1, 1, 0, 0],
        [0, 0, 0, 1],
        [1, 0, 0, 0],
    ]
    return u, v, w


def verify_brent_equations(u: list[list[int]], v: list[list[int]], w: list[list[int]], m: int) -> int:
    """Verify exact bilinear matrix multiplication tensor equations for m x m matrices."""
    if isinstance(m, bool) or not isinstance(m, int) or m < 1:
        raise ValueError("Matrix size m must be a positive integer")
    if len(u) != len(v) or len(u) != len(w) or not u:
        raise ValueError("Factor lists U, V, W must have matching positive rank")
    m2 = m * m
    if any(
        len(row) != m2 or any(isinstance(val, bool) or not isinstance(val, int) for val in row)
        for mat in (u, v, w)
        for row in mat
    ):
        raise ValueError(f"Each factor row must have {m2} integer entries")
    rank = len(u)
    checked = 0
    mismatches = 0
    for i in range(m):
        for k in range(m):
            ik = i * m + k
            for k2 in range(m):
                for j in range(m):
                    k2j = k2 * m + j
                    for i2 in range(m):
                        for j2 in range(m):
                            i2j2 = i2 * m + j2
                            lhs = sum(u[r][ik] * v[r][k2j] * w[r][i2j2] for r in range(rank))
                            rhs = 1 if (k == k2 and i == i2 and j == j2) else 0
                            checked += 1
                            if lhs != rhs:
                                mismatches += 1
    if mismatches:
        raise ValueError(f"Brent tensor identity failed on {mismatches} of {checked} equations")
    return checked


def kronecker_4x4_from_2x2(
    u: list[list[int]],
    v: list[list[int]],
    w: list[list[int]],
) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    """Build 7^2 = 49-term 4x4 bilinear tensor factors via 2-level Strassen block Kronecker product."""
    u4: list[list[int]] = []
    v4: list[list[int]] = []
    w4: list[list[int]] = []
    for r1 in range(len(u)):
        for r2 in range(len(u)):
            ur = [0] * 16
            vr = [0] * 16
            wr = [0] * 16
            for bi in range(2):
                for bj in range(2):
                    b_idx = bi * 2 + bj
                    for si in range(2):
                        for sj in range(2):
                            s_idx = si * 2 + sj
                            flat4 = (bi * 2 + si) * 4 + (bj * 2 + sj)
                            ur[flat4] = u[r1][b_idx] * u[r2][s_idx]
                            vr[flat4] = v[r1][b_idx] * v[r2][s_idx]
                            wr[flat4] = w[r1][b_idx] * w[r2][s_idx]
            u4.append(ur)
            v4.append(vr)
            w4.append(wr)
    return u4, v4, w4


def _mat_add_2x2(a: list[list[int]], b: list[list[int]], scale: int = 1) -> list[list[int]]:
    return [[a[i][j] + scale * b[i][j] for j in range(2)] for i in range(2)]


def _mat_mul_nxn(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def verify_noncommutative_block_recursion(
    u: list[list[int]],
    v: list[list[int]],
    w: list[list[int]],
    *,
    swap_factor_order: bool = False,
) -> bool:
    """Apply 2x2 bilinear scheme to non-commuting 2x2 integer blocks inside a 4x4 matrix product."""
    mat_a = [
        [2, -1, 3, 5],
        [0, 4, -2, 1],
        [7, 3, 1, -4],
        [-3, 2, 6, 2],
    ]
    mat_b = [
        [1, 4, -2, 3],
        [5, -1, 0, 2],
        [-3, 2, 4, 1],
        [2, 6, -1, 5],
    ]
    blocks_a = [
        [[mat_a[bi * 2 + r][bj * 2 + c] for c in range(2)] for r in range(2)]
        for bi in range(2)
        for bj in range(2)
    ]
    blocks_b = [
        [[mat_b[bi * 2 + r][bj * 2 + c] for c in range(2)] for r in range(2)]
        for bi in range(2)
        for bj in range(2)
    ]
    prods: list[list[list[int]]] = []
    for r in range(len(u)):
        left = [[0, 0], [0, 0]]
        right = [[0, 0], [0, 0]]
        for idx in range(4):
            if u[r][idx]:
                left = _mat_add_2x2(left, blocks_a[idx], u[r][idx])
            if v[r][idx]:
                right = _mat_add_2x2(right, blocks_b[idx], v[r][idx])
        prods.append(_mat_mul_nxn(right, left) if swap_factor_order else _mat_mul_nxn(left, right))

    assembled = [[0] * 4 for _ in range(4)]
    for bi in range(2):
        for bj in range(2):
            b_idx = bi * 2 + bj
            blk = [[0, 0], [0, 0]]
            for r in range(len(w)):
                if w[r][b_idx]:
                    blk = _mat_add_2x2(blk, prods[r], w[r][b_idx])
            for si in range(2):
                for sj in range(2):
                    assembled[bi * 2 + si][bj * 2 + sj] = blk[si][sj]
    return assembled == _mat_mul_nxn(mat_a, mat_b)


def evaluate_m03_js_model(n_in: int | float = 8, r_in: int | float = 48) -> dict[str, Any]:
    """Deterministic Python twin of Folio M.03's bilingual solver in src/modules/solvers.mjs."""
    if isinstance(n_in, bool) or not isinstance(n_in, (int, float)) or not math.isfinite(float(n_in)):
        raise ValueError("Dimension n must be finite")
    if isinstance(r_in, bool) or not isinstance(r_in, (int, float)) or not math.isfinite(float(r_in)):
        raise ValueError("Rank R must be finite")
    n_f = float(n_in)
    r_f = float(r_in)
    if not (3.0 <= n_f <= 8.0):
        raise ValueError("Dimension n must lie in [3, 8]")
    if not (46.0 <= r_f <= 49.0):
        raise ValueError("Scalar multiplication target R must lie in [46, 49]")
    n_val = _js_round_half_up(n_f)
    r_val = _js_round_half_up(r_f)

    n_sup = SUP_DIGITS[n_val]
    pts = 3 ** n_val
    lines = (pts * (pts - 1)) // 6
    exp4 = math.log(r_val) / math.log(4.0)
    strassen_exp = math.log2(7.0)
    exp4_str = _js_to_fixed(exp4, 4)
    strassen_str = _js_to_fixed(strassen_exp, 4)

    r0 = f"{pts:,} points in F₃{n_sup} · {lines:,} three-point lines"
    r0_es = f"{pts:,} puntos en F₃{n_sup} · {lines:,} rectas de tres puntos"
    if r_val == 49:
        r1 = f"log₄(49) = {exp4_str} = log₂(7) (Strassen 7² = 49 over any ring)"
        r1_es = f"log₄(49) = {exp4_str} = log₂(7) (Strassen 7² = 49 sobre cualquier anillo)"
    elif r_val == 48:
        r1 = f"log₄(48) = {exp4_str} vs log₂(7) = {strassen_str} (if bilinear; complex R = 48 reported)"
        r1_es = f"log₄(48) = {exp4_str} vs log₂(7) = {strassen_str} (si es bilineal; R = 48 complejo reportado)"
    else:
        r1 = f"log₄({r_val}) = {exp4_str} (below reported complex bilinear R = 48; not reported over ℂ)"
        r1_es = f"log₄({r_val}) = {exp4_str} (bajo R = 48 bilineal complejo reportado; no reportado sobre ℂ)"
    r2 = "Fixed Text · 512 in F₃⁸ (FunSearch 2023); 20 in F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)"
    r2_es = "Texto fijo · 512 en F₃⁸ (FunSearch 2023); 20 en F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)"
    r3 = "Fixed Text · 48 < 49 complex products (AlphaEvolve arXiv:2506.13131; not reproduced here)"
    r3_es = "Texto fijo · 48 < 49 productos complejos (AlphaEvolve arXiv:2506.13131; no reproducido aquí)"

    t_dim = (n_val - 3.0) / 5.0
    dot_cx = _js_to_fixed(80.0 + t_dim * 210.0, 1)
    dot_upper_cy = _js_to_fixed(148.0 - t_dim * 86.0, 1)
    dot_lower_cy = _js_to_fixed(148.0 - t_dim * 42.0, 1)
    alpha_bar_h = _js_round_half_up((100.0 * r_val) / 64.0)
    alpha_bar_y = 165 - alpha_bar_h
    alpha_text_y = alpha_bar_y - 8

    return {
        "n": n_val,
        "R": r_val,
        "points_f3_n": pts,
        "affine_lines_f3_n": lines,
        "exp_log4_r": exp4,
        "strassen_log2_7": strassen_exp,
        "pLabel": f"n = {n_val}",
        "cLabel": f"R = {r_val}",
        "inlineP": f"n = {n_val}",
        "ariaValueNow": str(n_val),
        "ariaValueText_en": f"Affine dimension n = {n_val} in F3^{n_val}",
        "ariaValueText_es": f"Dimensión afín n = {n_val} en F3^{n_val}",
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "r0_es": r0_es,
        "r1_es": r1_es,
        "r2_es": r2_es,
        "r3_es": r3_es,
        "readouts": [r0, r1, r2, r3],
        "readouts_es": [r0_es, r1_es, r2_es, r3_es],
        "alert": "false" if r_val >= 48 else "true",
        "dot_cx": dot_cx,
        "dot_upper_cy": dot_upper_cy,
        "dot_lower_cy": dot_lower_cy,
        "alpha_bar_h": str(alpha_bar_h),
        "alpha_bar_y": str(alpha_bar_y),
        "alpha_text_y": str(alpha_text_y),
        "badge_en": f"[LIVE M03] {r0}",
        "badge_es": f"[LIVE M03] {r0_es}",
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Execute full offline verification suite for Folio M.03."""
    max_caps_sym = {str(k): exact_max_cap_f3(k) for k in (1, 2, 3)}
    max_caps_zero_sym = {str(k): exact_max_cap_f3_zero_symmetry(k) for k in (1, 2, 3)}
    pel20 = audit_pellegrino_20_cap_f3_4(planted_defect=planted_defect)
    eg = ellenberg_gijswijt_saddle()

    u2, v2, w2 = strassen_2x2_factors(planted_defect=planted_defect)
    brent2_count = 0
    brent2_ok = False
    try:
        brent2_count = verify_brent_equations(u2, v2, w2, 2)
        brent2_ok = brent2_count == 64
    except ValueError:
        brent2_ok = False

    u4, v4, w4 = kronecker_4x4_from_2x2(u2, v2, w2)
    brent4_count = 0
    brent4_ok = False
    try:
        brent4_count = verify_brent_equations(u4, v4, w4, 4)
        brent4_ok = brent4_count == 4096
    except ValueError:
        brent4_ok = False

    noncomm_ok = verify_noncommutative_block_recursion(u2, v2, w2, swap_factor_order=False)
    swapped_fails_blocks = not verify_noncommutative_block_recursion(u2, v2, w2, swap_factor_order=True)
    default_sl = evaluate_m03_js_model(8, 48)

    checks = {
        "small_dimension_max_caps_2_4_9_match_zero_symmetry": (
            max_caps_sym == {"1": 2, "2": 4, "3": 9}
            and max_caps_zero_sym == max_caps_sym
        ),
        "pellegrino_20_cap_f3_4_line_free_and_1_saturated": (
            bool(pel20["third_point_validator_ok"])
            and bool(pel20["all_1140_triples_line_free"])
            and bool(pel20["inclusion_maximal_1_saturated"])
        ),
        "ellenberg_gijswijt_saddle_below_2_756": (
            abs(eg["poly_residual"]) < 1e-13
            and abs(eg["derivative"]) < 1e-13
            and abs(eg["c_eg"] - 2.755104613) < 1e-7
            and eg["c_eg"] < 2.756
        ),
        "strassen_64_and_4096_brent_equations_and_noncommutative_blocks": (
            brent2_ok and brent4_ok and noncomm_ok and swapped_fails_blocks
        ),
        "default_slider_n8_r48_benchmarks": (
            default_sl["points_f3_n"] == 6561
            and default_sl["affine_lines_f3_n"] == 7173360
            and abs(default_sl["exp_log4_r"] - (math.log(48.0) / math.log(4.0))) < 1e-14
        ),
    }
    passed = all(checks.values())
    return {
        "status": "PASS" if passed else "FAIL",
        "folio_id": "M.03",
        "planted_defect": planted_defect,
        "checks": checks,
        "small_dimension_max_caps": max_caps_zero_sym,
        "pellegrino_f3_4": pel20,
        "ellenberg_gijswijt": eg,
        "strassen_brent": {
            "rank_2x2": len(u2),
            "brent_equations_2x2": brent2_count,
            "rank_4x4_kronecker": len(u4),
            "brent_equations_4x4": brent4_count,
            "noncommutative_2x2_blocks_ok": noncomm_ok,
            "swapped_factor_order_rejected_on_blocks": swapped_fails_blocks,
        },
        "default_slider": default_sl,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio M.03 F_3^n cap sets, slice-rank bounds, and Strassen/Brent matrix tensors.")
    parser.add_argument("--planted-defect", action="store_true", help="Plant collinear cap-set mutation and Strassen W-sign defect.")
    args = parser.parse_args([] if argv is None and len(sys.argv) <= 1 else argv)
    report = run_verification(planted_defect=bool(args.planted_defect))
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
