#!/usr/bin/env python3
"""Independent offline verifier for Folio M.17 (The Chromatic Number of the Plane).

Standard library only. Recomputes from first principles:
  1. The 7-vertex, 11-edge Moser spindle: exact planar coordinates, all 11 edges at
     Euclidean length 1, exhaustive backtracking showing 0 valid 3-colorings and 384 valid
     4-colorings (chromatic number chi = 4), independence number alpha = 2 (fractional
     chromatic lower bound 7/2 = 3.5), and the negative control showing that dropping the
     11th tip-to-tip edge makes the 10-edge subgraph 3-colorable.
  2. The 10-vertex, 18-edge Golomb graph: exact planar unit-distance coordinates, all 18
     edges at length 1, exhaustive backtracking showing 0 valid 3-colorings and 2,280 valid
     4-colorings (chi = 4), and independence number alpha = 4 (ratio |V|/alpha = 2.5 < 3,
     contrasting with the Moser spindle).
  3. The 7-color regular hexagonal tiling of the plane (upper bound chi(R^2) <= 7):
     flat-top hexagons of diameter d = 2r on the dual triangular lattice colored by
     (i - 2j) mod 7. Exact vertex-to-segment polygon distance gives d_same(d) = (sqrt(7)/2) d,
     wider than the circumcircle lower bound ((sqrt(21) - 2)/2) d, yielding the valid open
     window d in (2/sqrt(7), 1) approx (0.755929, 1.000000) and balanced-margin diameter
     d_bal = 4 / (2 + sqrt(7)) approx 0.861002. Exhaustive search over all linear periodic
     lattice k-colorings for k in {4, 5, 6} shows d_same / d_in <= sqrt(3)/2 < 1.
  4. Exact slider constants in src/modules/solvers.mjs and printed readouts on the built
     English and Mexican Spanish M.17 pages once generated.

Usage:
  python skills/math/m17/verify_m17_plane_chromatic.py
  python skills/math/m17/verify_m17_plane_chromatic.py --planted-defect
  python skills/math/m17/verify_m17_plane_chromatic.py --planted-defect=wrong-tiling-rule
  python skills/math/m17/verify_m17_plane_chromatic.py --planted-defect=bad-diameter
"""
from __future__ import annotations

import itertools
import json
import math
import re
import sys
from pathlib import Path

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no site pages to compare with
PAGES = (
    ROOT / "src" / "math" / "m17" / "index.html",
    ROOT / "src" / "es-mx" / "math" / "m17" / "index.html",
)

_DEFECT_ARG = next((a for a in sys.argv[1:] if a.startswith("--planted-defect")), "")
DEFECT = (_DEFECT_ARG.split("=", 1)[1] if "=" in _DEFECT_ARG else "drop-tip-edge") if _DEFECT_ARG else ""
VALID_DEFECTS = {"", "drop-tip-edge", "wrong-tiling-rule", "bad-diameter"}

REF_DIAMETER = 0.88
REF_THETA_DEG = 33.56


def dist(a: tuple[float, float], b: tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _rot(pt: tuple[float, float], rad: float) -> tuple[float, float]:
    c, s = math.cos(rad), math.sin(rad)
    return (pt[0] * c - pt[1] * s, pt[0] * s + pt[1] * c)


def spindle_tip_chord(theta_deg: float) -> float:
    """Distance between the two outer tips of two 60-degree unit rhombi separated by angle theta."""
    if not (0.0 <= theta_deg <= 180.0):
        raise ValueError("Spindle angle must lie in [0, 180] degrees")
    return 2.0 * math.sqrt(3.0) * math.sin(math.radians(theta_deg) / 2.0)


def build_moser_spindle(drop_tip_edge: bool = False) -> dict:
    """Construct the 7-vertex, 11-edge Moser spindle in exact floating-point coordinates."""
    beta = math.asin(1.0 / (2.0 * math.sqrt(3.0)))
    theta_star_deg = math.degrees(2.0 * beta)
    base = [
        (math.sqrt(3.0) / 2.0, 0.5),
        (math.sqrt(3.0) / 2.0, -0.5),
        (math.sqrt(3.0), 0.0),
    ]
    pts = [(0.0, 0.0)] + [_rot(p, beta) for p in base] + [_rot(p, -beta) for p in base]
    edges: list[tuple[int, int]] = []
    max_err = 0.0
    for u in range(len(pts)):
        for v in range(u + 1, len(pts)):
            d = dist(pts[u], pts[v])
            if abs(d - 1.0) < 1e-12:
                edges.append((u, v))
                max_err = max(max_err, abs(d - 1.0))
    if drop_tip_edge:
        edges = [e for e in edges if e != (3, 6)]
    return {
        "points": pts,
        "edges": edges,
        "theta_star_deg": theta_star_deg,
        "tip_chord": dist(pts[3], pts[6]),
        "max_edge_error": max_err,
    }


def build_golomb_graph() -> dict:
    """Construct the 10-vertex, 18-edge Golomb unit-distance graph."""
    r_in = 1.0 / math.sqrt(3.0)
    psi = math.acos(1.0 / (2.0 * math.sqrt(3.0)))
    pts: list[tuple[float, float]] = [(0.0, 0.0)]
    for k in range(6):
        ang = math.radians(60.0 * k)
        pts.append((math.cos(ang), math.sin(ang)))
    for m in range(3):
        ang = math.radians(120.0 * m) + psi
        pts.append((r_in * math.cos(ang), r_in * math.sin(ang)))
    edges: list[tuple[int, int]] = []
    max_err = 0.0
    for u in range(len(pts)):
        for v in range(u + 1, len(pts)):
            d = dist(pts[u], pts[v])
            if abs(d - 1.0) < 1e-12:
                edges.append((u, v))
                max_err = max(max_err, abs(d - 1.0))
    return {
        "points": pts,
        "edges": edges,
        "psi_deg": math.degrees(psi),
        "max_edge_error": max_err,
    }


def count_proper_colorings(n: int, edges: list[tuple[int, int]], k: int) -> int:
    """Exact exhaustive backtracking count of proper k-colorings."""
    if k < 1:
        raise ValueError("Number of colors k must be at least 1")
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    colors = [-1] * n

    def backtrack(idx: int) -> int:
        if idx == n:
            return 1
        total = 0
        for c in range(k):
            if all(colors[nb] != c for nb in adj[idx]):
                colors[idx] = c
                total += backtrack(idx + 1)
                colors[idx] = -1
        return total

    return backtrack(0)


def independence_number(n: int, edges: list[tuple[int, int]]) -> tuple[int, tuple[int, ...]]:
    """Exact maximum independent set size and one witness by subset enumeration."""
    edge_set = {tuple(sorted(e)) for e in edges}
    for size in range(n, 0, -1):
        for comb in itertools.combinations(range(n), size):
            if all((comb[a], comb[b]) not in edge_set for a in range(size) for b in range(a + 1, size)):
                return size, comb
    return 0, ()


def _seg_point_dist(p: tuple[float, float], a: tuple[float, float], b: tuple[float, float]) -> float:
    vx, vy = b[0] - a[0], b[1] - a[1]
    wx, wy = p[0] - a[0], p[1] - a[1]
    c1 = vx * wx + vy * wy
    if c1 <= 0.0:
        return dist(p, a)
    c2 = vx * vx + vy * vy
    if c2 <= c1:
        return dist(p, b)
    t = c1 / c2
    return dist(p, (a[0] + t * vx, a[1] + t * vy))


def _poly_dist(verts1: list[tuple[float, float]], verts2: list[tuple[float, float]]) -> float:
    best = float("inf")
    n1, n2 = len(verts1), len(verts2)
    for i in range(n1):
        a1, b1 = verts1[i], verts1[(i + 1) % n1]
        for j in range(n2):
            best = min(best, _seg_point_dist(verts2[j], a1, b1))
    for j in range(n2):
        a2, b2 = verts2[j], verts2[(j + 1) % n2]
        for i in range(n1):
            best = min(best, _seg_point_dist(verts1[i], a2, b2))
    return best


def _hex_verts(cx: float, cy: float, r: float) -> list[tuple[float, float]]:
    return [
        (cx + r * math.cos(math.radians(60.0 * k)), cy + r * math.sin(math.radians(60.0 * k)))
        for k in range(6)
    ]


def hex_tiling_7color(diameter: float, rule_b: int = -2) -> dict:
    """Evaluate the periodic 7-coloring c(i, j) = (i + rule_b * j) mod 7 on flat-top hexagons."""
    if diameter <= 0.0:
        raise ValueError("Hexagon diameter must be positive")
    r = diameter / 2.0
    e1 = (1.5 * r, (math.sqrt(3.0) / 2.0) * r)
    e2 = (0.0, math.sqrt(3.0) * r)
    h0 = _hex_verts(0.0, 0.0, r)
    min_center = float("inf")
    min_gap = float("inf")
    min_offset = (0, 0)
    for i in range(-5, 6):
        for j in range(-5, 6):
            if i == 0 and j == 0:
                continue
            if (i + rule_b * j) % 7 != 0:
                continue
            cx = i * e1[0] + j * e2[0]
            cy = i * e1[1] + j * e2[1]
            cd = math.hypot(cx, cy)
            pd = _poly_dist(h0, _hex_verts(cx, cy, r))
            if pd < min_gap - 1e-12:
                min_gap = pd
                min_center = cd
                min_offset = (i, j)
    margin = min(1.0 - diameter, min_gap - 1.0)
    return {
        "diameter": diameter,
        "radius": r,
        "min_offset": min_offset,
        "center_dist": min_center,
        "same_color_gap": min_gap,
        "disk_lower_bound": min_center - 2.0 * r,
        "margin": margin,
        "valid_unit_avoiding": (diameter < 1.0) and (min_gap > 1.0),
    }


def best_lattice_hex_ratio(k: int) -> float:
    """Maximum d_same / d_in ratio over all linear lattice k-colorings (a*i + b*j) mod k."""
    if k < 2:
        raise ValueError("Lattice color count k must be at least 2")
    r = 1.0
    e1 = (1.5, math.sqrt(3.0) / 2.0)
    e2 = (0.0, math.sqrt(3.0))
    h0 = _hex_verts(0.0, 0.0, r)
    best = 0.0
    for a in range(1, k):
        for b in range(k):
            mpd = float("inf")
            for i in range(-k, k + 1):
                for j in range(-k, k + 1):
                    if i == 0 and j == 0:
                        continue
                    if (a * i + b * j) % k != 0:
                        continue
                    cx = i * e1[0] + j * e2[0]
                    cy = i * e1[1] + j * e2[1]
                    mpd = min(mpd, _poly_dist(h0, _hex_verts(cx, cy, r)))
            best = max(best, mpd / (2.0 * r))
    return best


def close(a: float, b: float, tol: float) -> bool:
    return abs(a - b) <= tol


def check_html_readouts(ref: dict) -> list[str]:
    failures: list[str] = []
    d_min = 2.0 / math.sqrt(7.0)
    d_bal = 4.0 / (2.0 + math.sqrt(7.0))
    expected_snippets = [
        f"{d_min:.4f}",
        f"{ref['tiling_ref']['same_color_gap']:.4f}",
        f"{d_bal:.4f}",
        f"{ref['moser']['theta_star_deg']:.4f}",
        "1.4640",
        "384",
        "2,280",
    ]
    edge_re = re.compile(
        r'<line\b[^>]*data-spindle-edge="1"[^>]*x1="([0-9.]+)"[^>]*y1="([0-9.]+)"[^>]*x2="([0-9.]+)"[^>]*y2="([0-9.]+)"'
    )
    for page in PAGES:
        if not page.is_file():
            failures.append(f"Missing built HTML page: {page.relative_to(ROOT).as_posix()}")
            continue
        txt = page.read_text(encoding="utf-8")
        for needle in expected_snippets:
            if needle not in txt:
                failures.append(f"{page.relative_to(ROOT).as_posix()}: missing printed value {needle!r}")
        drawn_edges = edge_re.findall(txt)
        if len(drawn_edges) != 11:
            failures.append(
                f"{page.relative_to(ROOT).as_posix()}: expected 11 drawn spindle edges, found {len(drawn_edges)}"
            )
        else:
            lengths = [math.hypot(float(x2) - float(x1), float(y2) - float(y1)) for x1, y1, x2, y2 in drawn_edges]
            if max(lengths) - min(lengths) > 0.5:
                failures.append(
                    f"{page.relative_to(ROOT).as_posix()}: drawn spindle edges are not equal unit length "
                    f"(min={min(lengths):.2f}, max={max(lengths):.2f})"
                )
    return failures


def main() -> int:
    if DEFECT not in VALID_DEFECTS:
        print(json.dumps({"status": "FAIL", "error": f"Unknown defect {DEFECT!r}"}))
        return 1

    failures: list[str] = []

    # 1. Moser spindle (7 vertices, 11 edges, chi = 4, alpha = 2)
    moser = build_moser_spindle(drop_tip_edge=(DEFECT == "drop-tip-edge"))
    m_3 = count_proper_colorings(7, moser["edges"], 3)
    m_4 = count_proper_colorings(7, moser["edges"], 4)
    m_alpha, m_indep = independence_number(7, moser["edges"])

    if len(moser["edges"]) != 11:
        failures.append(f"Moser spindle edge count is {len(moser['edges'])}, expected 11")
    if moser["max_edge_error"] > 1e-13:
        failures.append(f"Moser spindle max edge error {moser['max_edge_error']:.2e} > 1e-13")
    if m_3 != 0:
        failures.append(f"Moser spindle admits {m_3} valid 3-colorings (expected 0)")
    if m_4 != 384:
        failures.append(f"Moser spindle 4-coloring count is {m_4}, expected 384")
    if m_alpha != 2:
        failures.append(f"Moser spindle independence number is {m_alpha}, expected 2")

    # Negative control: 10-edge spindle without the tip-to-tip edge IS 3-colorable (3 * 2 * 2 = 12 colorings)
    moser_open = build_moser_spindle(drop_tip_edge=True)
    m_open_3 = count_proper_colorings(7, moser_open["edges"], 3)
    if m_open_3 != 12:
        failures.append(f"10-edge open spindle has {m_open_3} 3-colorings, expected 12")

    # 2. Golomb graph (10 vertices, 18 edges, chi = 4, alpha = 4)
    golomb = build_golomb_graph()
    g_3 = count_proper_colorings(10, golomb["edges"], 3)
    g_4 = count_proper_colorings(10, golomb["edges"], 4)
    g_alpha, g_indep = independence_number(10, golomb["edges"])

    if len(golomb["edges"]) != 18:
        failures.append(f"Golomb graph edge count is {len(golomb['edges'])}, expected 18")
    if golomb["max_edge_error"] > 1e-13:
        failures.append(f"Golomb graph max edge error {golomb['max_edge_error']:.2e} > 1e-13")
    if g_3 != 0:
        failures.append(f"Golomb graph admits {g_3} valid 3-colorings (expected 0)")
    if g_4 != 2280:
        failures.append(f"Golomb graph 4-coloring count is {g_4}, expected 2280")
    if g_alpha != 4:
        failures.append(f"Golomb graph independence number is {g_alpha}, expected 4")

    # 3. 7-color hexagonal tiling (exact gap = (sqrt(7)/2) * d)
    rule_b = 2 if DEFECT == "wrong-tiling-rule" else -2
    test_d = 0.72 if DEFECT == "bad-diameter" else REF_DIAMETER
    tiling_ref = hex_tiling_7color(test_d, rule_b=rule_b)
    want_gap = (math.sqrt(7.0) / 2.0) * test_d
    if not tiling_ref["valid_unit_avoiding"]:
        failures.append(
            f"7-color hexagonal tiling at d={test_d} fails unit-distance separation "
            f"(d_same={tiling_ref['same_color_gap']:.6f})"
        )
    if not close(tiling_ref["same_color_gap"], want_gap, 1e-12):
        failures.append(
            f"Same-color gap {tiling_ref['same_color_gap']:.9f} != (sqrt(7)/2)*d = {want_gap:.9f}"
        )

    d_min = 2.0 / math.sqrt(7.0)
    d_disk = 2.0 / (math.sqrt(21.0) - 2.0)
    d_bal = 4.0 / (2.0 + math.sqrt(7.0))
    bal_margin = 1.0 - d_bal
    if not close(d_min, 0.755929, 1e-6):
        failures.append(f"d_min = {d_min:.6f}, expected 0.755929")
    if not close(d_disk, 0.774421, 1e-6):
        failures.append(f"d_disk = {d_disk:.6f}, expected 0.774421")
    if not close(d_bal, 0.861001, 1e-6):
        failures.append(f"d_bal = {d_bal:.6f}, expected 0.861001")
    if not close(tiling_ref["same_color_gap"], 1.164131, 1e-6):
        failures.append(f"Reference d_same(0.88) = {tiling_ref['same_color_gap']:.6f}, expected 1.164131")

    # Lattice hexagonal negative controls k = 4, 5, 6 vs k = 7
    lattice_ratios = {k: best_lattice_hex_ratio(k) for k in (4, 5, 6, 7)}
    for k, want_r in ((4, 0.5), (5, 0.5), (6, math.sqrt(3.0) / 2.0), (7, math.sqrt(7.0) / 2.0)):
        if not close(lattice_ratios[k], want_r, 1e-12):
            failures.append(f"Lattice {k}-coloring ratio {lattice_ratios[k]:.9f} != {want_r:.9f}")

    # 4. Spindle slider closed form + Experiment 3 open-angle geometry at theta = 50.00 deg
    chord_at_star = spindle_tip_chord(moser["theta_star_deg"])
    chord_at_ref = spindle_tip_chord(REF_THETA_DEG)
    chord_at_50 = spindle_tip_chord(50.0)
    if not close(chord_at_star, 1.0, 1e-13):
        failures.append(f"Tip chord at theta* is {chord_at_star:.12f}, expected 1.0")
    if not close(moser["theta_star_deg"], 33.557310, 1e-6):
        failures.append(f"theta* = {moser['theta_star_deg']:.6f}, expected 33.557310")
    if not close(chord_at_50, 1.463993, 1e-6):
        failures.append(f"Tip chord at 50.0 deg is {chord_at_50:.6f}, expected 1.463993")
    beta50 = math.radians(25.0)
    base_rhomb = [(math.sqrt(3.0) / 2.0, 0.5), (math.sqrt(3.0) / 2.0, -0.5), (math.sqrt(3.0), 0.0)]
    pts50 = [(0.0, 0.0)] + [_rot(p, beta50) for p in base_rhomb] + [_rot(p, -beta50) for p in base_rhomb]
    min_sep50 = min(dist(pts50[u], pts50[v]) for u in range(7) for v in range(u + 1, 7))
    edges50 = [(u, v) for u in range(7) for v in range(u + 1, 7) if abs(dist(pts50[u], pts50[v]) - 1.0) < 1e-12]
    if min_sep50 < 0.1 or len(edges50) != 10 or count_proper_colorings(7, edges50, 3) != 12:
        failures.append(f"Open spindle at 50.0 deg failed distinct-vertex/10-edge/12-coloring check")

    # 5. Check solvers.mjs constants (fail-closed)
    if IN_REPO:
        js = ROOT / "src" / "modules" / "solvers.mjs"
        if not js.is_file():
            failures.append("Missing src/modules/solvers.mjs")
        else:
            jt = js.read_text(encoding="utf-8")
            if 'slug === "m17"' not in jt:
                failures.append('solvers.mjs is missing slug === "m17" branch')
            else:
                mg = re.search(r"M17_HEX_GAP_RATIO\s*=\s*([0-9.]+)", jt)
                md = re.search(r"M17_D_MIN\s*=\s*([0-9.]+)", jt)
                mt = re.search(r"M17_THETA_STAR_DEG\s*=\s*([0-9.]+)", jt)
                if not mg or not close(float(mg.group(1)), math.sqrt(7.0) / 2.0, 5e-6):
                    failures.append("solvers.mjs M17_HEX_GAP_RATIO missing or drifted")
                if not md or not close(float(md.group(1)), d_min, 5e-6):
                    failures.append("solvers.mjs M17_D_MIN missing or drifted")
                if not mt or not close(float(mt.group(1)), moser["theta_star_deg"], 5e-5):
                    failures.append("solvers.mjs M17_THETA_STAR_DEG missing or drifted")

    # 6. Negative tests with explicit expected error patterns
    for fn, arg, pattern in (
        (hex_tiling_7color, -0.5, r"Hexagon diameter must be positive"),
        (spindle_tip_chord, 200.0, r"Spindle angle must lie in \[0, 180\] degrees"),
        (best_lattice_hex_ratio, 1, r"Lattice color count k must be at least 2"),
    ):
        try:
            fn(arg)
            failures.append(f"Negative test {fn.__name__}({arg}) did not raise")
        except ValueError as exc:
            if not re.search(pattern, str(exc)):
                failures.append(f"Negative test {fn.__name__}({arg}) raised wrong error: {exc}")

    ref = {
        "moser": {
            "vertices": 7,
            "edges": len(moser["edges"]),
            "colorings_3": m_3,
            "colorings_4": m_4,
            "open_10_edge_colorings_3": m_open_3,
            "alpha": m_alpha,
            "independent_witness": list(m_indep),
            "fractional_floor": 7.0 / m_alpha,
            "theta_star_deg": round(moser["theta_star_deg"], 6),
            "chord_at_33_56_deg": round(chord_at_ref, 6),
            "max_edge_error": moser["max_edge_error"],
        },
        "golomb": {
            "vertices": 10,
            "edges": len(golomb["edges"]),
            "colorings_3": g_3,
            "colorings_4": g_4,
            "alpha": g_alpha,
            "independent_witness": list(g_indep),
            "ratio_v_over_alpha": 10.0 / g_alpha,
            "psi_deg": round(golomb["psi_deg"], 6),
            "max_edge_error": golomb["max_edge_error"],
        },
        "tiling_ref": {
            "diameter": test_d,
            "same_color_gap": round(tiling_ref["same_color_gap"], 6),
            "disk_lower_bound": round(tiling_ref["disk_lower_bound"], 6),
            "margin": round(tiling_ref["margin"], 6),
            "d_min": round(d_min, 6),
            "d_disk_min": round(d_disk, 6),
            "d_bal": round(d_bal, 6),
            "bal_margin": round(bal_margin, 6),
            "valid_unit_avoiding": tiling_ref["valid_unit_avoiding"],
            "lattice_ratios": {str(k): round(v, 6) for k, v in lattice_ratios.items()},
        },
    }

    if IN_REPO:
        failures.extend(check_html_readouts(ref))

    payload = {
        "status": "FAIL" if failures else "PASS",
        "folio_id": "M.17",
        "planted_defect": DEFECT or None,
        "reference": ref,
        "failures": failures,
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
