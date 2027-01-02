#!/usr/bin/env python3
"""Independent offline verifier for Folio M.18 (Erdos Distinct Distances in the Plane).

Standard library only (fractions, json, math, re, sys, pathlib). Recomputes from first principles:
  1. Exact integer squared-distance sets, Pythagorean collision witnesses, ordered-pair
     multiplicities, Cauchy-Schwarz quadruple lower bounds, and elementary two-circle
     intersection floors on the m x m square grid S_m = {0..m-1}^2.
  2. Exact integer Eisenstein norms da^2 + da*db + db^2 on the 60-degree hexagonal patch
     H_R = {(a, b) in Z^2 : |a| <= R, |b| <= R, |a + b| <= R} (n_hex = 3*R*(R+1) + 1),
     contrasted against the unclipped m x m 60-degree rhombus whose obtuse diagonal
     inflates the maximum squared distance to 3*(m-1)^2.
  3. Self-contained crossing-number inequality pieces: Euler's planar floor e - 3v + 6
     and the dense-graph threshold e >= 4v required before applying e^3 / (64 * v^2).
  4. Exact rational verification (fractions.Fraction) of the Elekes-Sharir-Guth-Katz
     3D rigid-motion line-lifting bijection l_{p, p'}(z) and l_{q, q'}(z) across all
     5,184 ordered pair-quadruples of S_3 (9 points, 72 ordered pairs), recording zero
     false intersections on unequal lengths and decomposing pairs into finite-z proper
     rotations (including z = 0 half-turns) plus z = infinity pure translations.
  5. Exact parity with src/modules/solvers.mjs and the built English and Mexican Spanish
     M.18 pages once generated.

Usage:
  python skills/math/m18/verify_m18_distinct_distances.py
  python skills/math/m18/verify_m18_distinct_distances.py --planted-defect
  python skills/math/m18/verify_m18_distinct_distances.py --planted-defect=euclidean-on-axial
  python skills/math/m18/verify_m18_distinct_distances.py --planted-defect=crossing-below-4v
"""
from __future__ import annotations

import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no site pages to compare with
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PAGES = (
    ROOT / "src" / "math" / "m18" / "index.html",
    ROOT / "src" / "es-mx" / "math" / "m18" / "index.html",
)

_DEFECT_ARG = next((a for a in sys.argv[1:] if a.startswith("--planted-defect")), "")
DEFECT = (_DEFECT_ARG.split("=", 1)[1] if "=" in _DEFECT_ARG else "unclipped-rhombus") if _DEFECT_ARG else ""
VALID_DEFECTS = {"", "unclipped-rhombus", "euclidean-on-axial", "crossing-below-4v"}

REF_M = 6
REF_R = 3


def two_circle_floor(n: int) -> int:
    """Elementary lower bound ceil(sqrt((n - 2) / 2)) from two-circle intersections."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 2:
        raise ValueError("Point count n must be an integer >= 2")
    if n <= 4:
        return 1
    return math.isqrt((n - 3) // 2) + 1


def scaling_reference_curves(n: int) -> dict[str, float]:
    """Unit-prefactor (c = 1, natural log) scaling curves evaluated at point count n >= 4."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 4:
        raise ValueError("Scaling curves require an integer point count n >= 4")
    ln_n = math.log(n)
    sqrt_ln = math.sqrt(ln_n)
    return {
        "n": float(n),
        "ln_n": ln_n,
        "sqrt_ln_n": sqrt_ln,
        "szekely_n_4_5": math.pow(n, 0.8),
        "guth_katz_unit": n / ln_n,
        "erdos_grid_unit": n / sqrt_ln,
    }


def square_grid_metrics(m: int) -> dict:
    """Exact distance and quadruple counts on the m x m integer square grid S_m."""
    if not isinstance(m, int) or isinstance(m, bool) or m < 2:
        raise ValueError("Square grid side m must be an integer >= 2")
    pts = [(x, y) for x in range(m) for y in range(m)]
    n = len(pts)
    mult: dict[int, int] = {}
    for i in range(n):
        x1, y1 = pts[i]
        for j in range(n):
            if i == j:
                continue
            dx = pts[j][0] - x1
            dy = pts[j][1] - y1
            d2 = dx * dx + dy * dy
            mult[d2] = mult.get(d2, 0) + 1

    offset_norms: dict[int, list[tuple[int, int]]] = {}
    for a in range(m):
        for b in range(a, m):
            if a == 0 and b == 0:
                continue
            d2 = a * a + b * b
            offset_norms.setdefault(d2, []).append((a, b))
    collisions = {d2: pairs for d2, pairs in sorted(offset_norms.items()) if len(pairs) > 1}

    distinct = len(mult)
    total_ordered_pairs = n * (n - 1)
    quadruples = sum(c * c for c in mult.values())
    cs_floor = (total_ordered_pairs * total_ordered_pairs + quadruples - 1) // quadruples
    erdos_ratio = distinct * math.sqrt(math.log(n)) / n
    return {
        "m": m,
        "points": n,
        "distinct_distances": distinct,
        "max_d2": 2 * (m - 1) * (m - 1),
        "ordered_pairs": total_ordered_pairs,
        "equal_length_quadruples": quadruples,
        "cauchy_schwarz_floor": cs_floor,
        "two_circle_floor": two_circle_floor(n),
        "erdos_norm_ratio": erdos_ratio,
        "collision_count": len(collisions),
        "collisions": collisions,
    }


def unclipped_rhombus_distances(m: int) -> int:
    """Distinct Eisenstein norms on the unclipped m x m 60-degree rhombus {0..m-1}^2."""
    if not isinstance(m, int) or isinstance(m, bool) or m < 2:
        raise ValueError("Rhombus side m must be an integer >= 2")
    pts = [(a, b) for a in range(m) for b in range(m)]
    norms: set[int] = set()
    for i, (a1, b1) in enumerate(pts):
        for j, (a2, b2) in enumerate(pts):
            if i == j:
                continue
            da = a2 - a1
            db = b2 - b1
            norms.add(da * da + da * db + db * db)
    return len(norms)


def eisenstein_hex_metrics(
    radius: int,
    *,
    unclipped_rhombus_side: int | None = None,
    axial_euclidean_bug: bool = False,
) -> dict:
    """Exact distance and quadruple counts on the 60-degree hexagonal patch H_R."""
    if not isinstance(radius, int) or isinstance(radius, bool) or radius < 1:
        raise ValueError("Hexagon radius R must be an integer >= 1")
    if unclipped_rhombus_side is not None:
        pts = [(a, b) for a in range(unclipped_rhombus_side) for b in range(unclipped_rhombus_side)]
    else:
        pts = [
            (a, b)
            for a in range(-radius, radius + 1)
            for b in range(-radius, radius + 1)
            if abs(a + b) <= radius
        ]
    n = len(pts)
    mult: dict[int, int] = {}
    for i, (a1, b1) in enumerate(pts):
        for j, (a2, b2) in enumerate(pts):
            if i == j:
                continue
            da = a2 - a1
            db = b2 - b1
            d2 = (da * da + db * db) if axial_euclidean_bug else (da * da + da * db + db * db)
            mult[d2] = mult.get(d2, 0) + 1

    diff_set_norms = {
        (da * da + db * db) if axial_euclidean_bug else (da * da + da * db + db * db)
        for da in range(-2 * radius, 2 * radius + 1)
        for db in range(-2 * radius, 2 * radius + 1)
        if (da != 0 or db != 0) and abs(da + db) <= 2 * radius
    }
    distinct = len(mult)
    total_ordered_pairs = n * (n - 1)
    quadruples = sum(c * c for c in mult.values())
    cs_floor = (total_ordered_pairs * total_ordered_pairs + quadruples - 1) // quadruples
    erdos_ratio = distinct * math.sqrt(math.log(n)) / n
    return {
        "radius": radius,
        "points": n,
        "expected_hex_points": 3 * radius * (radius + 1) + 1,
        "distinct_distances": distinct,
        "difference_disk_matches": (unclipped_rhombus_side is None and distinct == len(diff_set_norms)),
        "max_d2": max(mult) if mult else 0,
        "ordered_pairs": total_ordered_pairs,
        "equal_length_quadruples": quadruples,
        "cauchy_schwarz_floor": cs_floor,
        "two_circle_floor": two_circle_floor(n),
        "erdos_norm_ratio": erdos_ratio,
    }


def crossing_lower_bound(vertices: int, edges: int, *, ignore_density_guard: bool = False) -> float:
    """Crossing-number lower bound: cubic bound e^3/(64*v^2) for e >= 4v, else Euler floor."""
    if (
        not isinstance(vertices, int)
        or isinstance(vertices, bool)
        or not isinstance(edges, int)
        or isinstance(edges, bool)
        or vertices < 3
        or edges < 0
    ):
        raise ValueError("Crossing bound requires integer vertices >= 3 and edges >= 0")
    euler_floor = float(max(0, edges - 3 * vertices + 6))
    if ignore_density_guard or edges >= 4 * vertices:
        return max(euler_floor, (edges ** 3) / (64.0 * vertices * vertices))
    return euler_floor


def lift_line_intersection_exact(
    p: tuple[int, int],
    p_prime: tuple[int, int],
    q: tuple[int, int],
    q_prime: tuple[int, int],
) -> tuple[str, tuple[Fraction, Fraction, Fraction] | None]:
    """Exact Fraction intersection of Elekes-Sharir 3D rigid-motion lines l_{p,p'} and l_{q,q'}.

    Line l_{a, b}(z) = ((a_x + b_x)/2 - ((b_y - a_y)/2)*z, (a_y + b_y)/2 + ((b_x - a_x)/2)*z, z)
    represents all proper planar rotations by angle theta = 2*arccot(z) mapping a -> b
    (including 180-degree half-turns at z = 0). Pure translations correspond to z = infinity.
    """
    if p == q or p_prime == q_prime:
        raise ValueError("Distinct endpoints p != q and p_prime != q_prime are required")
    ux = Fraction(p_prime[0] - p[0])
    uy = Fraction(p_prime[1] - p[1])
    vx = Fraction(q_prime[0] - q[0])
    vy = Fraction(q_prime[1] - q[1])

    mx_diff = Fraction((q[0] + q_prime[0]) - (p[0] + p_prime[0]), 2)
    my_diff = Fraction((q[1] + q_prime[1]) - (p[1] + p_prime[1]), 2)

    # Solve -(uy/2)*z + (vy/2)*z = mx_diff  and  (ux/2)*z - (vx/2)*z = my_diff
    coef_x = Fraction(vy - uy, 2)
    coef_y = Fraction(ux - vx, 2)

    if coef_x == 0 and coef_y == 0:
        # Parallel direction vectors in R^3: u == v, i.e. q' - p' == q - p (pure translation).
        if mx_diff == 0 and my_diff == 0:
            return ("identical_line", None)
        return ("translation_at_infinity", None)

    z = (mx_diff / coef_x) if coef_x != 0 else (my_diff / coef_y)
    if coef_x * z != mx_diff or coef_y * z != my_diff:
        return ("skew_no_intersection", None)

    cx = Fraction(p[0] + p_prime[0], 2) - Fraction(uy, 2) * z
    cy = Fraction(p[1] + p_prime[1], 2) + Fraction(ux, 2) * z
    return ("proper_rotation", (cx, cy, z))


def apply_rational_rotation(
    pt: tuple[int, int],
    center: tuple[Fraction, Fraction],
    z: Fraction,
) -> tuple[Fraction, Fraction]:
    """Apply exact rational rotation around center by theta with cot(theta/2) = z."""
    # cos(theta) = (z^2 - 1)/(z^2 + 1), sin(theta) = 2z/(z^2 + 1) when theta moves p -> p'
    # Check orientation sign from l_{p, p'}: p - c = (-dx/2 + (dy/2)*z, -dy/2 - (dx/2)*z)
    denom = z * z + 1
    cos_t = (z * z - 1) / denom
    sin_t = (2 * z) / denom
    rx = Fraction(pt[0]) - center[0]
    ry = Fraction(pt[1]) - center[1]
    return (
        center[0] + cos_t * rx - sin_t * ry,
        center[1] + sin_t * rx + cos_t * ry,
    )


def verify_elekes_sharir_lift(grid_side: int = 3) -> dict:
    """Exhaustively check the 3D rigid-motion line-lifting bijection on S_{grid_side}."""
    if not isinstance(grid_side, int) or isinstance(grid_side, bool) or grid_side < 2:
        raise ValueError("Lift grid side must be an integer >= 2")
    pts = [(x, y) for x in range(grid_side) for y in range(grid_side)]
    pairs = [(p, q) for p in pts for q in pts if p != q]

    equal_quads = 0
    proper_rotations = 0
    half_turns_z0 = 0
    translations = 0
    false_intersections = 0
    bijection_mismatches = 0

    for p, q in pairs:
        d2_pq = (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2
        for p_prime, q_prime in pairs:
            d2_ppqq = (q_prime[0] - p_prime[0]) ** 2 + (q_prime[1] - p_prime[1]) ** 2
            kind, witness = lift_line_intersection_exact(p, p_prime, q, q_prime)
            same_len = (d2_pq == d2_ppqq)
            if same_len:
                equal_quads += 1
                if kind == "proper_rotation" and witness is not None:
                    proper_rotations += 1
                    cx, cy, z = witness
                    if z == 0:
                        half_turns_z0 += 1
                    img_p = apply_rational_rotation(p, (cx, cy), z)
                    img_q = apply_rational_rotation(q, (cx, cy), z)
                    if img_p != (Fraction(p_prime[0]), Fraction(p_prime[1])) or img_q != (
                        Fraction(q_prime[0]),
                        Fraction(q_prime[1]),
                    ):
                        bijection_mismatches += 1
                elif kind == "translation_at_infinity":
                    translations += 1
                    if (q[0] - p[0], q[1] - p[1]) != (q_prime[0] - p_prime[0], q_prime[1] - p_prime[1]):
                        bijection_mismatches += 1
                else:
                    bijection_mismatches += 1
            else:
                if kind != "skew_no_intersection":
                    false_intersections += 1

    return {
        "grid_side": grid_side,
        "points": len(pts),
        "ordered_pairs": len(pairs),
        "pair_quadruples_checked": len(pairs) * len(pairs),
        "equal_length_quadruples": equal_quads,
        "proper_rotations_finite_z": proper_rotations,
        "half_turns_at_z0": half_turns_z0,
        "pure_translations_at_infinity": translations,
        "false_intersections": false_intersections,
        "bijection_mismatches": bijection_mismatches,
    }


def main() -> int:
    if DEFECT not in VALID_DEFECTS:
        print(json.dumps({"status": "FAIL", "folio_id": "M.18", "error": f"Unknown defect {DEFECT!r}"}))
        return 2

    failures: list[str] = []

    sq6 = square_grid_metrics(REF_M)
    sq3 = square_grid_metrics(3)
    sq10 = square_grid_metrics(10)
    rhombus6 = unclipped_rhombus_distances(REF_M)

    hex3 = eisenstein_hex_metrics(
        REF_R,
        unclipped_rhombus_side=(REF_M if DEFECT == "unclipped-rhombus" else None),
        axial_euclidean_bug=(DEFECT == "euclidean-on-axial"),
    )
    hex5 = eisenstein_hex_metrics(5)
    curves37 = scaling_reference_curves(37)
    lift3 = verify_elekes_sharir_lift(3)

    # 1. Square grid S_6 invariants
    if sq6["points"] != 36 or sq6["distinct_distances"] != 19:
        failures.append(f"Expected S_6 (36 pts) to have 19 distinct distances, got {sq6}")
    if sq6["collisions"].get(25) != [(0, 5), (3, 4)]:
        failures.append(f"Expected Pythagorean collision d^2=25: [(0,5),(3,4)], got {sq6['collisions']}")
    if abs(sq6["erdos_norm_ratio"] - 0.999093) > 1e-5:
        failures.append(f"Unexpected S_6 normalized ratio {sq6['erdos_norm_ratio']:.6f}")
    if sq6["two_circle_floor"] != 5 or sq6["cauchy_schwarz_floor"] != 14:
        failures.append(f"Invalid S_6 lower bounds: {sq6}")

    # 2. Hexagonal Eisenstein patch H_3 invariants vs S_6 and unclipped 6x6 rhombus
    if hex3["points"] != 37 or hex3["points"] != hex3["expected_hex_points"]:
        failures.append(f"Expected H_3 to contain 37 = 3*3*4 + 1 points, got {hex3['points']}")
    if hex3["distinct_distances"] != 15:
        failures.append(f"Expected H_3 (37 pts) to determine 15 distinct distances, got {hex3['distinct_distances']}")
    if not hex3["difference_disk_matches"]:
        failures.append("H_3 pairwise distances failed to match H_6 difference disk")
    if not (hex3["distinct_distances"] < sq6["distinct_distances"] < rhombus6):
        failures.append(
            f"Expected H_3 ({hex3['distinct_distances']}) < S_6 ({sq6['distinct_distances']}) < rhombus_6 ({rhombus6})"
        )
    if rhombus6 != 20:
        failures.append(f"Expected unclipped 6x6 60-degree rhombus to yield 20 distances, got {rhombus6}")
    if abs(hex3["erdos_norm_ratio"] - 0.770368) > 1e-5:
        failures.append(f"Unexpected H_3 normalized ratio {hex3['erdos_norm_ratio']:.6f}")

    # 3. Crossing-number density threshold check on planar K_4 (v=4, e=6, cr(K_4)=0) and dense K_20 (v=20, e=190)
    k4_lb = crossing_lower_bound(4, 6, ignore_density_guard=(DEFECT == "crossing-below-4v"))
    if k4_lb > 0.0:
        failures.append(f"Crossing bound violated planar K_4 (cr=0) with lower bound {k4_lb:.6f} when e < 4v")
    k7_lb = crossing_lower_bound(7, 21)
    if k7_lb != 6.0:
        failures.append(f"Expected Euler floor 6.0 on K_7, got {k7_lb}")
    k20_lb = crossing_lower_bound(20, 190)
    if abs(k20_lb - (190 ** 3) / (64.0 * 400.0)) > 1e-9:
        failures.append(f"Unexpected dense crossing bound on K_20 (v=20, e=190): {k20_lb}")

    # 4. Exact rational Elekes-Sharir 3D rigid-motion line-lifting bijection on S_3
    if (
        lift3["equal_length_quadruples"] != sq3["equal_length_quadruples"]
        or lift3["equal_length_quadruples"] != 1248
        or lift3["proper_rotations_finite_z"] != 968
        or lift3["half_turns_at_z0"] != 280
        or lift3["pure_translations_at_infinity"] != 280
        or lift3["false_intersections"] != 0
        or lift3["bijection_mismatches"] != 0
    ):
        failures.append(f"Elekes-Sharir 3D line-lifting bijection check failed: {lift3}")

    # 5. Built HTML & JS solver parity when pages are present on disk
    if IN_REPO:
        js = SOLVERS_JS.read_text(encoding="utf-8")
        if 'slug === "m18"' not in js:
            failures.append("src/modules/solvers.mjs missing m18 branch")
        for page in PAGES:
            txt = page.read_text(encoding="utf-8")
            for token in ("0.9991", "0.7704", "17.9706", "10.2467", "1.9002", "Fixed Text"):
                if token not in txt:
                    failures.append(f"{page.relative_to(ROOT)} missing expected token {token!r}")

    status = "FAIL" if failures else "PASS"
    report = {
        "status": status,
        "folio_id": "M.18",
        "planted_defect": DEFECT or None,
        "s6": {
            "points": sq6["points"],
            "distinct_distances": sq6["distinct_distances"],
            "erdos_norm_ratio": round(sq6["erdos_norm_ratio"], 6),
            "equal_length_quadruples": sq6["equal_length_quadruples"],
            "cauchy_schwarz_floor": sq6["cauchy_schwarz_floor"],
            "two_circle_floor": sq6["two_circle_floor"],
            "pythagorean_d2_25": sq6["collisions"].get(25),
        },
        "s10": {
            "points": sq10["points"],
            "distinct_distances": sq10["distinct_distances"],
            "erdos_norm_ratio": round(sq10["erdos_norm_ratio"], 6),
        },
        "h3": {
            "points": hex3["points"],
            "distinct_distances": hex3["distinct_distances"],
            "erdos_norm_ratio": round(hex3["erdos_norm_ratio"], 6),
            "equal_length_quadruples": hex3["equal_length_quadruples"],
            "cauchy_schwarz_floor": hex3["cauchy_schwarz_floor"],
            "unclipped_rhombus_6x6": rhombus6,
        },
        "h5": {
            "points": hex5["points"],
            "distinct_distances": hex5["distinct_distances"],
            "erdos_norm_ratio": round(hex5["erdos_norm_ratio"], 6),
        },
        "scaling_at_n37": {k: round(v, 6) for k, v in curves37.items()},
        "elekes_sharir_s3_lift": lift3,
        "failures": failures,
    }
    print(json.dumps(report, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
