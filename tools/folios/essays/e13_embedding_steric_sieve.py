# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.13 · Polyhedral Self-Intersection, Winding Chambers & Steric Sieves.

Pure-Python stdlib computational-geometry and hindered-diffusion kernel, rational
fractions.Fraction triangle-triangle intersection (both vertex-disjoint and shared-simplex
improper overlaps) and skewed-ray winding verifier, Lean 4 Prelude audit harness, and
bilingual (EN / es-MX) monograph data for Informatico.ai's Cross-Scale Essay ES.13
(/essays/embedding-winding-steric-sieve/).
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
from fractions import Fraction
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

CODE = "ES.13"
SLUG = "embedding-winding-steric-sieve"
PLATE_SLUG = "essay13"

Vec3F = tuple[Fraction, Fraction, Fraction]

_SUB_SUP_DIGITS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻₀₁₂₃₄₅₆₇₈₉", "0123456789-0123456789")
_NUM_RE = re.compile(r"(?<![A-Za-z])[-−]?\d+(?:,\d{3})*(?:\.\d+)?(?:[eE][-−+]?\d+)?")

_LEAN_SECONDS = [0.0]


def extract_number_tokens(text: str) -> list[str]:
    """Extract normalized numeric tokens from prose or table cells for bilingual parity checks."""
    norm = text.translate(_SUB_SUP_DIGITS).replace("−", "-")
    tokens: list[str] = []
    for match in _NUM_RE.finditer(norm):
        raw = match.group(0).replace(",", "")
        try:
            tokens.append(format(Decimal(raw).normalize(), "f"))
        except InvalidOperation:
            tokens.append(raw)
    return sorted(tokens)


# ---------------------------------------------------------------------------
# 1. Rational 3D / 2D Predicates & Disjoint + Shared-Simplex Intersection
# ---------------------------------------------------------------------------

def _sub3(a: Vec3F, b: Vec3F) -> Vec3F:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross3(a: Vec3F, b: Vec3F) -> Vec3F:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _dot3(a: Vec3F, b: Vec3F) -> Fraction:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def orient2d_exact(
    a: tuple[Fraction, Fraction],
    b: tuple[Fraction, Fraction],
    c: tuple[Fraction, Fraction],
) -> Fraction:
    """Rational 2D signed area determinant (b - a) x (c - a) over Fraction."""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _proj2d(p: Vec3F, drop_axis: int) -> tuple[Fraction, Fraction]:
    if drop_axis == 0:
        return (p[1], p[2])
    if drop_axis == 1:
        return (p[0], p[2])
    return (p[0], p[1])


def _dominant_axis(n: Vec3F) -> int:
    ax, ay, az = abs(n[0]), abs(n[1]), abs(n[2])
    if ax >= ay and ax >= az:
        return 0
    if ay >= az:
        return 1
    return 2


def _point_in_tri2d(
    p: tuple[Fraction, Fraction],
    a: tuple[Fraction, Fraction],
    b: tuple[Fraction, Fraction],
    c: tuple[Fraction, Fraction],
) -> bool:
    s1 = orient2d_exact(a, b, p)
    s2 = orient2d_exact(b, c, p)
    s3 = orient2d_exact(c, a, p)
    has_neg = (s1 < 0) or (s2 < 0) or (s3 < 0)
    has_pos = (s1 > 0) or (s2 > 0) or (s3 > 0)
    return not (has_neg and has_pos)


def _on_seg2d(
    a: tuple[Fraction, Fraction],
    b: tuple[Fraction, Fraction],
    p: tuple[Fraction, Fraction],
) -> bool:
    return (
        min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def _seg_intersect_2d(
    p1: tuple[Fraction, Fraction],
    q1: tuple[Fraction, Fraction],
    p2: tuple[Fraction, Fraction],
    q2: tuple[Fraction, Fraction],
) -> bool:
    o1 = orient2d_exact(p1, q1, p2)
    o2 = orient2d_exact(p1, q1, q2)
    o3 = orient2d_exact(p2, q2, p1)
    o4 = orient2d_exact(p2, q2, q1)
    if ((o1 > 0 and o2 < 0) or (o1 < 0 and o2 > 0)) and ((o3 > 0 and o4 < 0) or (o3 < 0 and o4 > 0)):
        return True
    if o1 == 0 and _on_seg2d(p1, q1, p2):
        return True
    if o2 == 0 and _on_seg2d(p1, q1, q2):
        return True
    if o3 == 0 and _on_seg2d(p2, q2, p1):
        return True
    if o4 == 0 and _on_seg2d(p2, q2, q1):
        return True
    return False


def _tri_overlap_2d(
    t1: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction], tuple[Fraction, Fraction]],
    t2: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction], tuple[Fraction, Fraction]],
) -> bool:
    for p in t1:
        if _point_in_tri2d(p, t2[0], t2[1], t2[2]):
            return True
    for q in t2:
        if _point_in_tri2d(q, t1[0], t1[1], t1[2]):
            return True
    edges1 = ((t1[0], t1[1]), (t1[1], t1[2]), (t1[2], t1[0]))
    edges2 = ((t2[0], t2[1]), (t2[1], t2[2]), (t2[2], t2[0]))
    for e1 in edges1:
        for e2 in edges2:
            if _seg_intersect_2d(e1[0], e1[1], e2[0], e2[1]):
                return True
    return False


def _seg_hits_tri_3d(p: Vec3F, q: Vec3F, a: Vec3F, b: Vec3F, c: Vec3F, n: Vec3F) -> bool:
    dp = _dot3(n, _sub3(p, a))
    dq = _dot3(n, _sub3(q, a))
    if (dp > 0 and dq > 0) or (dp < 0 and dq < 0):
        return False
    axis = _dominant_axis(n)
    a2, b2, c2 = _proj2d(a, axis), _proj2d(b, axis), _proj2d(c, axis)
    if dp == 0 and dq == 0:
        p2, q2 = _proj2d(p, axis), _proj2d(q, axis)
        if _point_in_tri2d(p2, a2, b2, c2) or _point_in_tri2d(q2, a2, b2, c2):
            return True
        for e0, e1 in ((a2, b2), (b2, c2), (c2, a2)):
            if _seg_intersect_2d(p2, q2, e0, e1):
                return True
        return False
    t_hit = dp / (dp - dq)
    hit: Vec3F = (
        p[0] + t_hit * (q[0] - p[0]),
        p[1] + t_hit * (q[1] - p[1]),
        p[2] + t_hit * (q[2] - p[2]),
    )
    return _point_in_tri2d(_proj2d(hit, axis), a2, b2, c2)


def closed_triangles_intersect_exact(
    t1: tuple[Vec3F, Vec3F, Vec3F],
    t2: tuple[Vec3F, Vec3F, Vec3F],
) -> bool:
    """Rational Fraction test for non-empty intersection of two closed non-degenerate 3D triangles."""
    for k in range(3):
        if max(t1[0][k], t1[1][k], t1[2][k]) < min(t2[0][k], t2[1][k], t2[2][k]):
            return False
        if max(t2[0][k], t2[1][k], t2[2][k]) < min(t1[0][k], t1[1][k], t1[2][k]):
            return False
    n1 = _cross3(_sub3(t1[1], t1[0]), _sub3(t1[2], t1[0]))
    n2 = _cross3(_sub3(t2[1], t2[0]), _sub3(t2[2], t2[0]))
    if n1 == (0, 0, 0) or n2 == (0, 0, 0):
        return False
    d2 = tuple(_dot3(n1, _sub3(q, t1[0])) for q in t2)
    if all(x > 0 for x in d2) or all(x < 0 for x in d2):
        return False
    d1 = tuple(_dot3(n2, _sub3(p, t2[0])) for p in t1)
    if all(x > 0 for x in d1) or all(x < 0 for x in d1):
        return False
    if d2 == (0, 0, 0):
        axis = _dominant_axis(n1)
        p1 = (_proj2d(t1[0], axis), _proj2d(t1[1], axis), _proj2d(t1[2], axis))
        p2 = (_proj2d(t2[0], axis), _proj2d(t2[1], axis), _proj2d(t2[2], axis))
        return _tri_overlap_2d(p1, p2)
    for p, q in ((t1[0], t1[1]), (t1[1], t1[2]), (t1[2], t1[0])):
        if _seg_hits_tri_3d(p, q, t2[0], t2[1], t2[2], n2):
            return True
    for p, q in ((t2[0], t2[1]), (t2[1], t2[2]), (t2[2], t2[0])):
        if _seg_hits_tri_3d(p, q, t1[0], t1[1], t1[2], n1):
            return True
    return False


def adjacent_triangles_intersect_improperly_exact(
    verts: list[Vec3F],
    fa: tuple[int, int, int],
    fb: tuple[int, int, int],
) -> bool:
    """Test whether two vertex-sharing triangles intersect outside their shared vertex or edge.

    - 2 shared vertices (u, v): non-degenerate triangles overlap outside closed edge [u, v]
      iff they are coplanar and their opposite vertices lie on the same open half-plane of (u, v).
    - 1 shared vertex v0: rays from v0 through (ta \\ {v0}) ∩ (tb \\ {v0}) exit the shorter
      triangle along its opposite closed edge [a1, a2] or [b1, b2] inside the other triangle,
      so improper overlap holds iff [a1, a2] hits tb or [b1, b2] hits ta.
    """
    shared = tuple(v for v in fa if v in fb)
    ta = (verts[fa[0]], verts[fa[1]], verts[fa[2]])
    tb = (verts[fb[0]], verts[fb[1]], verts[fb[2]])
    na = _cross3(_sub3(ta[1], ta[0]), _sub3(ta[2], ta[0]))
    nb = _cross3(_sub3(tb[1], tb[0]), _sub3(tb[2], tb[0]))
    if na == (0, 0, 0) or nb == (0, 0, 0):
        return False
    if len(shared) == 3:
        return True
    if len(shared) == 2:
        u_idx, v_idx = shared[0], shared[1]
        a_opp = verts[next(x for x in fa if x not in shared)]
        b_opp = verts[next(x for x in fb if x not in shared)]
        if _dot3(na, _sub3(b_opp, verts[u_idx])) != 0:
            return False
        axis = _dominant_axis(na)
        u2, v2 = _proj2d(verts[u_idx], axis), _proj2d(verts[v_idx], axis)
        oa = orient2d_exact(u2, v2, _proj2d(a_opp, axis))
        ob = orient2d_exact(u2, v2, _proj2d(b_opp, axis))
        return (oa * ob) > 0
    if len(shared) == 1:
        v0 = shared[0]
        a_rem = [verts[x] for x in fa if x != v0]
        b_rem = [verts[x] for x in fb if x != v0]
        if _seg_hits_tri_3d(a_rem[0], a_rem[1], tb[0], tb[1], tb[2], nb):
            return True
        if _seg_hits_tri_3d(b_rem[0], b_rem[1], ta[0], ta[1], ta[2], na):
            return True
        return False
    return closed_triangles_intersect_exact(ta, tb)


# ---------------------------------------------------------------------------
# 2. 5-Cell Conforming U-Trough Polyhedron, Winding & Ray-Clearance Audit
# ---------------------------------------------------------------------------

def build_uchannel_polyhedron(
    w_out: float | Fraction = 40,
    depth: float | Fraction = 30,
    height: float | Fraction = 36,
    w_in: float | Fraction = 24,
    t_floor: float | Fraction = 10,
) -> tuple[list[Vec3F], list[tuple[int, int, int]]]:
    """Construct the 24-vertex, 66-edge, 44-face conforming 5-cell U-trough mesh over Fraction."""
    fw_out = Fraction(str(w_out))
    f_depth = Fraction(str(depth))
    f_height = Fraction(str(height))
    fw_in = Fraction(str(w_in))
    ft_floor = Fraction(str(t_floor))
    if fw_out <= 0 or fw_in <= 0 or f_depth <= 0 or f_height <= 0 or ft_floor <= 0 or ft_floor >= f_height:
        raise ValueError("Outer block dimensions and inner slot width must be positive with 0 < t_floor < height")

    xs = (Fraction(0), (fw_out - fw_in) / 2, (fw_out + fw_in) / 2, fw_out)
    ys = (-f_depth / 2, f_depth / 2)
    zs = (Fraction(0), ft_floor, f_height)

    verts: list[Vec3F] = []
    for ix in range(4):
        for iy in range(2):
            for iz in range(3):
                verts.append((xs[ix], ys[iy], zs[iz]))

    def vid(ix: int, iy: int, iz: int) -> int:
        return ix * 6 + iy * 3 + iz

    cells = ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 0, 1), (2, 0, 1))
    quad_map: dict[tuple[int, int, int, int], tuple[int, int, int, int]] = {}
    for cx, cy, cz in cells:
        cell_quads = (
            (vid(cx, 0, cz), vid(cx, 0, cz + 1), vid(cx, 1, cz + 1), vid(cx, 1, cz)),
            (vid(cx + 1, 0, cz), vid(cx + 1, 1, cz), vid(cx + 1, 1, cz + 1), vid(cx + 1, 0, cz + 1)),
            (vid(cx, 0, cz), vid(cx + 1, 0, cz), vid(cx + 1, 0, cz + 1), vid(cx, 0, cz + 1)),
            (vid(cx, 1, cz), vid(cx, 1, cz + 1), vid(cx + 1, 1, cz + 1), vid(cx + 1, 1, cz)),
            (vid(cx, 0, cz), vid(cx, 1, cz), vid(cx + 1, 1, cz), vid(cx + 1, 0, cz)),
            (vid(cx, 0, cz + 1), vid(cx + 1, 0, cz + 1), vid(cx + 1, 1, cz + 1), vid(cx, 1, cz + 1)),
        )
        for q in cell_quads:
            key = tuple(sorted(q))
            if key in quad_map:
                del quad_map[key]
            else:
                quad_map[key] = q

    faces: list[tuple[int, int, int]] = []
    for key in sorted(quad_map):
        q0, q1, q2, q3 = quad_map[key]
        m = min(q0, q1, q2, q3)
        idx = (q0, q1, q2, q3).index(m)
        r = (q0, q1, q2, q3)[idx:] + (q0, q1, q2, q3)[:idx]
        faces.append((r[0], r[1], r[2]))
        faces.append((r[0], r[2], r[3]))
    return verts, faces


def winding_number_solid_angle(
    verts_f: list[tuple[float, float, float]],
    faces: list[tuple[int, int, int]],
    point: tuple[float, float, float],
) -> float:
    """Generalized winding number w(p) = Omega(p) / (4 pi) via Van Oosterom-Strackee atan2."""
    total = 0.0
    px, py, pz = point
    for i0, i1, i2 in faces:
        ax, ay, az = verts_f[i0][0] - px, verts_f[i0][1] - py, verts_f[i0][2] - pz
        bx, by, bz = verts_f[i1][0] - px, verts_f[i1][1] - py, verts_f[i1][2] - pz
        cx, cy, cz = verts_f[i2][0] - px, verts_f[i2][1] - py, verts_f[i2][2] - pz
        la = math.sqrt(ax * ax + ay * ay + az * az)
        lb = math.sqrt(bx * bx + by * by + bz * bz)
        lc = math.sqrt(cx * cx + cy * cy + cz * cz)
        if la < 1.0e-12 or lb < 1.0e-12 or lc < 1.0e-12:
            raise ValueError("Query point coincides with a mesh vertex; winding number undefined on boundary")
        det = ax * (by * cz - bz * cy) - ay * (bx * cz - bz * cx) + az * (bx * cy - by * cx)
        ab = ax * bx + ay * by + az * bz
        bc = bx * cx + by * cy + bz * cz
        ca = cx * ax + cy * ay + cz * az
        denom = la * lb * lc + ab * lc + bc * la + ca * lb
        if abs(det) < 1.0e-12 and denom <= 1.0e-12:
            raise ValueError("Query point lies on a mesh face or edge; winding number undefined on boundary")
        total += 2.0 * math.atan2(det, denom)
    return total / (4.0 * math.pi)


def winding_number_ray_exact(
    verts: list[Vec3F],
    faces: list[tuple[int, int, int]],
    point: Vec3F,
) -> int:
    """Exact integer generalized winding number via prime-skewed ray (13, 17, 19) over Fraction."""
    ray_d: Vec3F = (Fraction(13), Fraction(17), Fraction(19))
    w = 0
    for i0, i1, i2 in faces:
        a, b, c = verts[i0], verts[i1], verts[i2]
        n = _cross3(_sub3(b, a), _sub3(c, a))
        if n == (0, 0, 0):
            continue
        axis = _dominant_axis(n)
        a2, b2, c2 = _proj2d(a, axis), _proj2d(b, axis), _proj2d(c, axis)
        num = _dot3(n, _sub3(a, point))
        if num == 0 and _point_in_tri2d(_proj2d(point, axis), a2, b2, c2):
            raise ValueError("Query point lies on a mesh face or edge; winding number undefined on boundary")
        denom = _dot3(n, ray_d)
        if denom == 0:
            raise AssertionError("Skewed ray unexpectedly parallel to mesh face")
        t_ray = num / denom
        if t_ray <= 0:
            continue
        hit: Vec3F = (
            point[0] + t_ray * ray_d[0],
            point[1] + t_ray * ray_d[1],
            point[2] + t_ray * ray_d[2],
        )
        h2 = _proj2d(hit, axis)
        if not _point_in_tri2d(h2, a2, b2, c2):
            continue
        s1 = orient2d_exact(a2, b2, h2)
        s2 = orient2d_exact(b2, c2, h2)
        s3 = orient2d_exact(c2, a2, h2)
        if s1 == 0 or s2 == 0 or s3 == 0:
            raise AssertionError("Skewed ray hit triangle edge or vertex; choose non-degenerate direction")
        w += 1 if denom > 0 else -1
    return w


def audit_triangle_mesh(
    verts: list[Vec3F],
    faces: list[tuple[int, int, int]],
    probes: dict[str, Vec3F],
    t_req_mm: float = 4.0,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Audit combinatorial closure, signed volume, disjoint + adjacent intersections, winding, and ray clearance."""
    verts_f = [(float(v[0]), float(v[1]), float(v[2])) for v in verts]

    edges: set[tuple[int, int]] = set()
    half_edge_counts: dict[tuple[int, int], int] = {}
    edge_to_faces: dict[tuple[int, int], list[int]] = {}
    vert_links: list[list[tuple[int, int]]] = [[] for _ in range(len(verts))]
    degenerate_topology = False
    vol6 = Fraction(0)
    zero_area_faces = 0
    for f_idx, (i0, i1, i2) in enumerate(faces):
        if len({i0, i1, i2}) != 3 or min(i0, i1, i2) < 0 or max(i0, i1, i2) >= len(verts):
            degenerate_topology = True
            continue
        vert_links[i0].append((i1, i2))
        vert_links[i1].append((i2, i0))
        vert_links[i2].append((i0, i1))
        for u, v in ((i0, i1), (i1, i2), (i2, i0)):
            half_edge_counts[(u, v)] = half_edge_counts.get((u, v), 0) + 1
            undir = (min(u, v), max(u, v))
            edges.add(undir)
            edge_to_faces.setdefault(undir, []).append(f_idx)
        a, b, c = verts[i0], verts[i1], verts[i2]
        if _cross3(_sub3(b, a), _sub3(c, a)) == (0, 0, 0):
            zero_area_faces += 1
        vol6 += _dot3(a, _cross3(b, c))

    unpaired_half_edges = sum(
        count for (u, v), count in half_edge_counts.items() if half_edge_counts.get((v, u), 0) != count or count != 1
    )
    edge_valence_two = bool(edges) and all(
        half_edge_counts.get((u, v), 0) == 1 and half_edge_counts.get((v, u), 0) == 1 for (u, v) in edges
    )
    # Check face-dual connectedness (single connected surface component, non-empty)
    connected_faces = 0
    if faces and not degenerate_topology:
        visited_faces: set[int] = {0}
        queue: list[int] = [0]
        while queue:
            cur_f = queue.pop()
            cf0, cf1, cf2 = faces[cur_f]
            for u, v in ((cf0, cf1), (cf1, cf2), (cf2, cf0)):
                for nb_f in edge_to_faces.get((min(u, v), max(u, v)), ()):
                    if nb_f not in visited_faces:
                        visited_faces.add(nb_f)
                        queue.append(nb_f)
        connected_faces = len(visited_faces)
    connected_surface = bool(faces) and not degenerate_topology and (connected_faces == len(faces))

    # Check every vertex 0..len(verts)-1 has >= 3 incident faces forming one closed fan cycle (no isolated or pinch vertices)
    vertex_links_ok = bool(verts) and not degenerate_topology
    if vertex_links_ok:
        for links in vert_links:
            if len(links) < 3:
                vertex_links_ok = False
                break
            nxt_map: dict[int, int] = {}
            dup = False
            for lv, lw in links:
                if lv in nxt_map:
                    dup = True
                    break
                nxt_map[lv] = lw
            if dup or len(nxt_map) != len(links):
                vertex_links_ok = False
                break
            start_v = links[0][0]
            cur_v = start_v
            steps = 0
            while steps < len(links):
                if cur_v not in nxt_map:
                    break
                cur_v = nxt_map[cur_v]
                steps += 1
                if cur_v == start_v:
                    break
            if steps != len(links) or cur_v != start_v:
                vertex_links_ok = False
                break

    euler_chi = len(verts) - len(edges) + len(faces)
    signed_volume_exact = vol6 / 6
    signed_volume_mm3 = float(signed_volume_exact)

    disjoint_intersections = 0
    coplanar_intersections = 0
    transverse_intersections = 0
    adjacent_improper_intersections = 0
    for idx_a in range(len(faces)):
        fa = faces[idx_a]
        sa = set(fa)
        ta = (verts[fa[0]], verts[fa[1]], verts[fa[2]])
        na = _cross3(_sub3(ta[1], ta[0]), _sub3(ta[2], ta[0]))
        for idx_b in range(idx_a + 1, len(faces)):
            fb = faces[idx_b]
            if sa & set(fb):
                if adjacent_triangles_intersect_improperly_exact(verts, fa, fb):
                    adjacent_improper_intersections += 1
                continue
            tb = (verts[fb[0]], verts[fb[1]], verts[fb[2]])
            if closed_triangles_intersect_exact(ta, tb):
                disjoint_intersections += 1
                d2 = tuple(_dot3(na, _sub3(q, ta[0])) for q in tb)
                if d2 == (0, 0, 0):
                    coplanar_intersections += 1
                else:
                    transverse_intersections += 1

    # Complete inward normal ray-casting from every face centroid
    normals_f: list[tuple[float, float, float]] = []
    centroids_f: list[tuple[float, float, float]] = []
    for i0, i1, i2 in faces:
        a_f, b_f, c_f = verts_f[i0], verts_f[i1], verts_f[i2]
        cf = ((a_f[0] + b_f[0] + c_f[0]) / 3.0, (a_f[1] + b_f[1] + c_f[1]) / 3.0, (a_f[2] + b_f[2] + c_f[2]) / 3.0)
        e1 = (b_f[0] - a_f[0], b_f[1] - a_f[1], b_f[2] - a_f[2])
        e2 = (c_f[0] - a_f[0], c_f[1] - a_f[1], c_f[2] - a_f[2])
        nx = e1[1] * e2[2] - e1[2] * e2[1]
        ny = e1[2] * e2[0] - e1[0] * e2[2]
        nz = e1[0] * e2[1] - e1[1] * e2[0]
        ln = math.sqrt(nx * nx + ny * ny + nz * nz)
        normals_f.append((nx / ln, ny / ln, nz / ln) if ln > 1.0e-12 else (0.0, 0.0, 0.0))
        centroids_f.append(cf)

    matched_dists: list[float] = []
    any_pos_dists: list[float] = []
    unmatched_inward_rays = 0
    for fi in range(len(faces)):
        nf = normals_f[fi]
        if nf == (0.0, 0.0, 0.0):
            unmatched_inward_rays += 1
            continue
        rd = (-nf[0], -nf[1], -nf[2])
        orig = centroids_f[fi]
        best_t: float | None = None
        best_fj: int | None = None
        for fj in range(len(faces)):
            if fi == fj or normals_f[fj] == (0.0, 0.0, 0.0):
                continue
            j0, j1, j2 = faces[fj]
            a_f, b_f, c_f = verts_f[j0], verts_f[j1], verts_f[j2]
            e1 = (b_f[0] - a_f[0], b_f[1] - a_f[1], b_f[2] - a_f[2])
            e2 = (c_f[0] - a_f[0], c_f[1] - a_f[1], c_f[2] - a_f[2])
            hvec = (rd[1] * e2[2] - rd[2] * e2[1], rd[2] * e2[0] - rd[0] * e2[2], rd[0] * e2[1] - rd[1] * e2[0])
            det = e1[0] * hvec[0] + e1[1] * hvec[1] + e1[2] * hvec[2]
            if abs(det) < 1.0e-12:
                continue
            inv_det = 1.0 / det
            svec = (orig[0] - a_f[0], orig[1] - a_f[1], orig[2] - a_f[2])
            u_bary = inv_det * (svec[0] * hvec[0] + svec[1] * hvec[1] + svec[2] * hvec[2])
            if u_bary < -1.0e-9 or u_bary > 1.0 + 1.0e-9:
                continue
            qvec = (svec[1] * e1[2] - svec[2] * e1[1], svec[2] * e1[0] - svec[0] * e1[2], svec[0] * e1[1] - svec[1] * e1[0])
            v_bary = inv_det * (rd[0] * qvec[0] + rd[1] * qvec[1] + rd[2] * qvec[2])
            if v_bary < -1.0e-9 or u_bary + v_bary > 1.0 + 1.0e-9:
                continue
            t_val = inv_det * (e2[0] * qvec[0] + e2[1] * qvec[1] + e2[2] * qvec[2])
            if t_val > 1.0e-7 and (best_t is None or t_val < best_t):
                best_t = t_val
                best_fj = fj
        if best_t is not None and best_fj is not None:
            any_pos_dists.append(best_t)
            nj = normals_f[best_fj]
            if nf[0] * nj[0] + nf[1] * nj[1] + nf[2] * nj[2] < -1.0e-6:
                matched_dists.append(best_t)
            else:
                unmatched_inward_rays += 1
        else:
            unmatched_inward_rays += 1

    naive_hit_min_mm = min(any_pos_dists) if any_pos_dists else 0.0
    complete_ray_min_mm = min(matched_dists) if (unmatched_inward_rays == 0 and matched_dists) else None

    windings_solid: dict[str, float] = {}
    windings_ray: dict[str, int] = {}
    max_winding_diff = 0.0
    for pname, pf in probes.items():
        pfloat = (float(pf[0]), float(pf[1]), float(pf[2]))
        ws = winding_number_solid_angle(verts_f, faces, pfloat)
        wr = winding_number_ray_exact(verts, faces, pf)
        windings_solid[pname] = ws
        windings_ray[pname] = wr
        max_winding_diff = max(max_winding_diff, abs(ws - wr))

    manifold_closed = (
        edge_valence_two
        and connected_surface
        and vertex_links_ok
        and (unpaired_half_edges == 0)
        and (len(faces) * 3 == len(edges) * 2)
        and (euler_chi == 2)
    )
    signed_volume_pos = manifold_closed and (signed_volume_mm3 > 0.0)
    if planted_defect:
        embedded_ok = signed_volume_pos
        clearance_ok = signed_volume_pos and (naive_hit_min_mm >= t_req_mm)
    else:
        embedded_ok = (
            manifold_closed
            and signed_volume_pos
            and zero_area_faces == 0
            and disjoint_intersections == 0
            and adjacent_improper_intersections == 0
            and all(w in (0, 1) for w in windings_ray.values())
        )
        clearance_ok = (
            embedded_ok
            and unmatched_inward_rays == 0
            and complete_ray_min_mm is not None
            and complete_ray_min_mm >= t_req_mm - 1.0e-9
        )

    return {
        "vertices": len(verts),
        "edges": len(edges),
        "faces": len(faces),
        "unpaired_half_edges": unpaired_half_edges,
        "euler_chi": euler_chi,
        "zero_area_faces": zero_area_faces,
        "signed_volume_exact": signed_volume_exact,
        "signed_volume_mm3": signed_volume_mm3,
        "disjoint_intersections": disjoint_intersections,
        "coplanar_intersections": coplanar_intersections,
        "transverse_intersections": transverse_intersections,
        "adjacent_improper_intersections": adjacent_improper_intersections,
        "unmatched_inward_rays": unmatched_inward_rays,
        "naive_hit_min_mm": naive_hit_min_mm,
        "complete_ray_min_mm": complete_ray_min_mm,
        "windings_ray": windings_ray,
        "windings_solid": windings_solid,
        "max_winding_diff": max_winding_diff,
        "manifold_closed": manifold_closed,
        "signed_volume_pos": signed_volume_pos,
        "embedded_ok": embedded_ok,
        "clearance_ok": clearance_ok,
    }


def audit_uchannel_embedding(
    w_in: float | Fraction = 24,
    t_floor: float | Fraction = 10,
    t_req_mm: float = 4.0,
    w_out: float | Fraction = 40,
    depth: float | Fraction = 30,
    height: float | Fraction = 36,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Audit combinatorial closure, signed volume, intersections, winding, and ray clearance on the U-trough."""
    verts, faces = build_uchannel_polyhedron(w_out=w_out, depth=depth, height=height, w_in=w_in, t_floor=t_floor)
    fw_out, f_depth, f_height = Fraction(str(w_out)), Fraction(str(depth)), Fraction(str(height))
    fw_in, ft_floor = Fraction(str(w_in)), Fraction(str(t_floor))

    # Parametric midpoint inside the left side-wall slab (or -1 outside the pinched wall when w_in == w_out)
    x_lobe = (fw_out - fw_in) / 4 if fw_in != fw_out else Fraction(-1)
    z_floor_mid = ft_floor / 2
    z_upper_mid = (ft_floor + f_height) / 2
    probes = {
        "floor_core": (fw_out / 2, Fraction(0), z_floor_mid),
        "left_overlap": (x_lobe, Fraction(0), z_floor_mid),
        "left_upper": (x_lobe, Fraction(0), z_upper_mid),
        "channel_void": (fw_out / 2, Fraction(0), z_upper_mid),
    }

    res = audit_triangle_mesh(verts, faces, probes=probes, t_req_mm=t_req_mm, planted_defect=planted_defect)
    formula_vol = f_depth * (fw_out * f_height - fw_in * (f_height - ft_floor))
    if res["signed_volume_exact"] != formula_vol:
        raise AssertionError(f"Divergence volume {res['signed_volume_exact']} != closed form {formula_vol}")

    t_wall_mm = float((fw_out - fw_in) / 2)
    res["w_in_mm"] = float(fw_in)
    res["t_floor_mm"] = float(ft_floor)
    res["t_wall_mm"] = t_wall_mm
    res["slab_min_mm"] = min(t_wall_mm, float(ft_floor))
    del res["signed_volume_exact"]
    return res


# ---------------------------------------------------------------------------
# 3. Cross-Scale Steric Hydrogel Sieve & Lean 4 Prelude Companion Harness
# ---------------------------------------------------------------------------

STERIC_SIEVE_PARAMETERS: dict[str, dict[str, object]] = {
    "d_p_nm": {
        "value": 65.0,
        "unit": "nm",
        "provenance_tier": "assumed",
        "source_location": (
            "ES.13 illustrative spherical probe diameter (chosen model geometry; "
            "not read from Amsden 1999 or Button et al. 2012)"
        ),
        "reason": "Illustrative rigid-sphere diameter chosen to contrast smooth obstruction with a hard throat cutoff.",
    },
    "xi_nm": {
        "value": 200.0,
        "unit": "nm",
        "provenance_tier": "assumed",
        "source_location": (
            "ES.13 illustrative nominal mesh spacing (Button et al. 2012 DOI 10.1126/science.1223012 "
            "cited for periciliary brush context only; no measured mesh value copied under catalog terms)"
        ),
        "reason": "Assumed nominal hydrogel mesh spacing evaluated at 200, 120, and 55 nm plus +/-25% sensitivity bounds.",
    },
    "r_f_nm": {
        "value": 3.5,
        "unit": "nm",
        "provenance_tier": "assumed",
        "source_location": (
            "ES.13 illustrative polymer fiber radius (chosen model geometry matching Essay ES.01; "
            "not read from Amsden 1999 or Button et al. 2012)"
        ),
        "reason": "Illustrative polymer strand radius kept consistent with the Essay ES.01 obstruction-scaling example.",
    },
}


def evaluate_steric_hydrogel_sieve(
    d_p_nm: float = 65.0,
    xi_nm: float = 200.0,
    r_f_nm: float = 3.5,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate assumed geometric pore slack and Amsden obstruction-scaling steric hindrance.

    Two distinct modeling components are tracked separately:
    1. Obstruction-scaling exponential D_eff / D_0 (Amsden 1999, DOI 10.1021/ma980922a).
    2. Rigid-throat cutoff c_pore_nm = xi_nm - d_p_nm > 0 (separate ES.13 modeling choice, not in Amsden 1999).
    All three geometric inputs carry explicit `provenance_tier` and `source_location` metadata (`assumed`).
    """
    if d_p_nm <= 0.0 or xi_nm <= 0.0 or r_f_nm < 0.0:
        raise ValueError("Particle diameter and mesh spacing must be positive")
    r_p_nm = 0.5 * d_p_nm
    c_pore_nm = xi_nm - d_p_nm
    ratio = (r_p_nm + r_f_nm) / (xi_nm + 2.0 * r_f_nm)
    d_over_d0 = math.exp(-math.pi * (ratio * ratio))
    rigid_pore_pass = (d_over_d0 > 0.05) if planted_defect else (c_pore_nm > 0.0)
    params = {
        "d_p_nm": {**STERIC_SIEVE_PARAMETERS["d_p_nm"], "value": float(d_p_nm)},
        "xi_nm": {**STERIC_SIEVE_PARAMETERS["xi_nm"], "value": float(xi_nm)},
        "r_f_nm": {**STERIC_SIEVE_PARAMETERS["r_f_nm"], "value": float(r_f_nm)},
    }
    return {
        "d_p_nm": d_p_nm,
        "r_p_nm": r_p_nm,
        "xi_nm": xi_nm,
        "r_f_nm": r_f_nm,
        "c_pore_nm": c_pore_nm,
        "d_over_d0": d_over_d0,
        "rigid_pore_pass": rigid_pore_pass,
        "parameters": params,
        "model_components": {
            "obstruction_exponential": {
                "formula": "exp(-pi * ((r_p_nm + r_f_nm) / (xi_nm + 2 * r_f_nm))^2)",
                "citation": "Amsden 1999 (DOI 10.1021/ma980922a)",
                "role": "smooth hydrodynamic/steric hindrance factor D_eff / D_0",
            },
            "rigid_throat_cutoff": {
                "formula": "c_pore_nm = xi_nm - d_p_nm > 0",
                "citation": "ES.13 separate modeling choice (not from Amsden 1999 or Button et al. 2012)",
                "role": "hard rigid-sphere throat admissibility gate",
                "active": not planted_defect,
            },
            "periciliary_brush_context": {
                "citation": "Button et al. 2012 (DOI 10.1126/science.1223012)",
                "role": "physical motivation for periciliary polymer brush; xi_nm remains assumed",
            },
        },
    }


def evaluate_steric_sensitivity_sweep(
    d_p_nm: float = 65.0,
    xi_nm: float = 55.0,
    r_f_nm: float = 3.5,
    delta_frac: float = 0.25,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Compute a live +/-delta_frac sensitivity sweep over xi_nm and r_f_nm."""
    if not (0.0 < delta_frac < 1.0):
        raise ValueError("delta_frac must lie strictly between 0 and 1")
    factors = (1.0 - delta_frac, 1.0, 1.0 + delta_frac)
    xi_vals = tuple(xi_nm * f for f in factors)
    rf_vals = tuple(r_f_nm * f for f in factors)

    xi_sweep = [
        evaluate_steric_hydrogel_sieve(
            d_p_nm=d_p_nm,
            xi_nm=xv,
            r_f_nm=r_f_nm,
            planted_defect=planted_defect,
        )
        for xv in xi_vals
    ]
    rf_sweep = [
        evaluate_steric_hydrogel_sieve(
            d_p_nm=d_p_nm,
            xi_nm=xi_nm,
            r_f_nm=rv,
            planted_defect=planted_defect,
        )
        for rv in rf_vals
    ]
    grid = [
        evaluate_steric_hydrogel_sieve(
            d_p_nm=d_p_nm,
            xi_nm=xv,
            r_f_nm=rv,
            planted_defect=planted_defect,
        )
        for xv in xi_vals
        for rv in rf_vals
    ]
    xi_verdicts = [bool(r["rigid_pore_pass"]) for r in xi_sweep]
    rf_verdicts = [bool(r["rigid_pore_pass"]) for r in rf_sweep]
    grid_verdicts = [bool(r["rigid_pore_pass"]) for r in grid]
    return {
        "d_p_nm": d_p_nm,
        "xi_baseline_nm": xi_nm,
        "r_f_baseline_nm": r_f_nm,
        "delta_frac": delta_frac,
        "planted_defect": planted_defect,
        "xi_values_nm": list(xi_vals),
        "r_f_values_nm": list(rf_vals),
        "xi_sweep": xi_sweep,
        "r_f_sweep": rf_sweep,
        "grid": grid,
        "xi_verdicts": xi_verdicts,
        "r_f_verdicts": rf_verdicts,
        "verdict_flips_on_xi": len(set(xi_verdicts)) > 1,
        "verdict_flips_on_r_f": len(set(rf_verdicts)) > 1,
        "verdict_flips_any": len(set(grid_verdicts)) > 1,
        "xi_flip_baseline_range_nm": (d_p_nm / (1.0 + delta_frac), d_p_nm / (1.0 - delta_frac)),
        "parameters": evaluate_steric_hydrogel_sieve(
            d_p_nm=d_p_nm, xi_nm=xi_nm, r_f_nm=r_f_nm, planted_defect=planted_defect
        )["parameters"],
    }


def _lean_path() -> Path:
    return Path(__file__).resolve().parents[3] / "skills" / "essays" / SLUG / "EmbeddingWindingSieve.lean"


def _strip_lean_comments(src: str) -> str:
    return re.sub(r"--[^\n]*|/-.*?-/", "", src, flags=re.S)


def verify_lean4_companion(planted_defect: bool = False) -> dict[str, object]:
    lean_file = _lean_path()
    src = lean_file.read_text(encoding="utf-8")
    code = _strip_lean_comments(src)

    chamber_identity_ok = True
    for w_out, d_val, h_val, w_in, t_fl in (
        (Fraction(40), Fraction(30), Fraction(36), Fraction(46), Fraction(10)),
        (Fraction(45, 2), Fraction(17, 3), Fraction(29, 2), Fraction(53, 2), Fraction(9, 2)),
    ):
        v_pos = d_val * w_out * t_fl
        v_zero = d_val * (w_in - w_out) * t_fl
        v_neg = d_val * (w_in - w_out) * (h_val - t_fl)
        v_div = d_val * (w_out * h_val - w_in * (h_val - t_fl))
        if (v_pos < 0 or v_zero < 0 or v_neg < 0) or ((1 * v_pos + 0 * v_zero - 1 * v_neg) != v_div):
            chamber_identity_ok = False

    if planted_defect:
        code = code + "\ntheorem planted_bad : (1 : Int) = 1 := by sorry\n"

    forbidden = re.findall(r"\b(sorry|sorryAx|admit|axiom)\b", code)
    imports = re.findall(r"^\s*import\b", code, flags=re.M)
    theorems = re.findall(r"\btheorem\s+(\w+)", code)

    lean_exe = shutil.which("lean")
    if not lean_exe:
        cand = Path.home() / ".elan" / "bin" / ("lean.exe" if Path.home().drive else "lean")
        if cand.is_file():
            lean_exe = str(cand)

    compiled = False
    lean_elapsed = 0.0
    if lean_exe:
        t0 = time.perf_counter()
        with tempfile.TemporaryDirectory() as td:
            tmp_lean = Path(td) / "EmbeddingWindingSieve.lean"
            tmp_lean.write_text(src if not planted_defect else code, encoding="utf-8")
            res = subprocess.run(
                [lean_exe, "-DwarningAsError=true", str(tmp_lean)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            compiled = res.returncode == 0
        lean_elapsed = time.perf_counter() - t0
        _LEAN_SECONDS[0] += lean_elapsed

    return {
        "lean_file": str(lean_file.name),
        "imports": len(imports),
        "forbidden_tokens": forbidden,
        "theorem_names": theorems,
        "theorem_count": len(theorems),
        "chamber_fraction_identity": chamber_identity_ok,
        "lean_available": bool(lean_exe),
        "compiled": compiled,
        "lean_seconds": lean_elapsed,
    }


def evaluate_embedding_steric_sieve(planted_defect: bool = False) -> dict[str, object]:
    """Run the full ES.13 deterministic synthesis across all five U-trough regimes and three hydrogel spacings."""
    verts_24, faces_24 = build_uchannel_polyhedron(w_out=40, depth=30, height=36, w_in=24, t_floor=10)
    probes_24 = {
        "floor_core": (Fraction(20), Fraction(0), Fraction(5)),
        "left_overlap": (Fraction(4), Fraction(0), Fraction(5)),
        "left_upper": (Fraction(4), Fraction(0), Fraction(23)),
        "channel_void": (Fraction(20), Fraction(0), Fraction(23)),
    }
    open_shell = audit_triangle_mesh(verts_24, faces_24[:-2], probes={}, t_req_mm=4.0, planted_defect=planted_defect)
    inv_faces = [(i0, i2, i1) for (i0, i1, i2) in faces_24]
    inverted_normals = audit_triangle_mesh(verts_24, inv_faces, probes=probes_24, t_req_mm=4.0, planted_defect=planted_defect)

    base = audit_uchannel_embedding(w_in=24, t_floor=10, t_req_mm=4.0, planted_defect=planted_defect)
    thin = audit_uchannel_embedding(w_in=34, t_floor=10, t_req_mm=4.0, planted_defect=planted_defect)
    pinch = audit_uchannel_embedding(w_in=40, t_floor=10, t_req_mm=4.0, planted_defect=planted_defect)
    self_int = audit_uchannel_embedding(w_in=46, t_floor=10, t_req_mm=4.0, planted_defect=planted_defect)

    gel_hydrated = evaluate_steric_hydrogel_sieve(d_p_nm=65.0, xi_nm=200.0, r_f_nm=3.5, planted_defect=planted_defect)
    gel_mid = evaluate_steric_hydrogel_sieve(d_p_nm=65.0, xi_nm=120.0, r_f_nm=3.5, planted_defect=planted_defect)
    gel_dehydrated = evaluate_steric_hydrogel_sieve(d_p_nm=65.0, xi_nm=55.0, r_f_nm=3.5, planted_defect=planted_defect)

    lean_info = verify_lean4_companion(planted_defect=planted_defect)

    return {
        "uchannel_open_shell": open_shell,
        "uchannel_inverted": inverted_normals,
        "uchannel_admissible": base,
        "uchannel_thin": thin,
        "uchannel_pinch": pinch,
        "uchannel_self_intersect": self_int,
        "gel_hydrated": gel_hydrated,
        "gel_mid": gel_mid,
        "gel_dehydrated": gel_dehydrated,
        "lean": lean_info,
    }


# ---------------------------------------------------------------------------
# 4. Bilingual ES.13 Monograph Data (EN / es-MX)
# ---------------------------------------------------------------------------

ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_embedding_steric.py",
    "plate_slug": PLATE_SLUG,
    "plate": PLATE_SLUG,
    "date": "2026-11-30",
    "published": "2026-11-30",
    "seo": (
        "Polyhedral Winding and Steric Clearance Sieves",
        "Rational mesh predicates and generalized winding chambers show why positive signed volume hides self-intersection and thin-neck clearance failures.",
        "Devanado Poliedral y Cribas de Holgura Estérica",
        "Predicados racionales y cámaras de devanado muestran por qué un volumen con signo positivo oculta autointersecciones y fallas de holgura estérica.",
    ),
    "kicker_en": "Cross-Scale Essay · ES.13 · Movement V · Embedding, Winding & Steric Sieves",
    "kicker_es": "Ensayo entre Escalas · ES.13 · Movimiento V · Inmersión, Devanado y Cribas Estéricas",
    "reading_time_en": "15 min read",
    "reading_time_es": "15 min de lectura",
    "title_en": "Watertight Is Not Embedded: Generalized Winding Chambers, Thin Necks, and Steric Clearance Sieves",
    "title_es": "Hermético No Es Inmerso: Cámaras de Devanado Generalizado, Cuellos Delgados y Cribas de Holgura Estérica",
    "standfirst_en": (
        "When a triangle mesh closes every edge cleanly, obeys Euler's polyhedral count V − E + F = 2, and reports a "
        "positive divergence volume, can its walls still pass through one another in 3-space? An open-top 24-vertex U-trough "
        "shows how positive signed volume (+7,320.0 mm³) coexists with 52 disjoint triangle intersections and an inverted "
        "w = −1 chamber, why partial ray-casting misses inverted walls, and how the gap between smooth averages and local "
        "throat slack recurs in nanometer hydrogel models."
    ),
    "standfirst_es": (
        "Cuando una malla triangular cierra cada arista limpiamente, cumple la cuenta poliedral de Euler V − E + F = 2 y arroja un "
        "volumen por divergencia positivo, ¿pueden sus paredes atravesarse entre sí en el espacio 3D? Un canal en U abierto de "
        "24 vértices muestra cómo un volumen positivo (+7,320.0 mm³) coexiste con 52 cruces triangulares disjuntos y una cámara "
        "invertida w = −1, por qué fallan los rayos parciales y cómo reaparece esa brecha en modelos de hidrogel nanométricos."
    ),
    "card_dek_en": (
        "Positive-volume self-intersection (+7,320.0 mm³ with w = −1), 52 rational triangle hits, inward-ray completeness, and 10 Lean 4 theorems."
    ),
    "card_dek_es": (
        "Autointersección con volumen positivo (+7,320.0 mm³ con w = −1), 52 cruces racionales, rayos completos y 10 teoremas en Lean 4."
    ),
    "instrument_kind": "embedding_sieve",
    "instrument": {"kind": "embedding_sieve"},
    "predict": {
        "question_en": (
            "Take a 40 × 30 × 36 mm open-top U-trough mesh (24 vertices, 66 edges, 44 faces, floor thickness 10 mm) and widen "
            "the inner slot past the outer walls to w_in = 46 mm with fixed vertex connectivity. What happens to Euler closure "
            "and signed divergence volume?"
        ),
        "question_es": (
            "Toma una malla de canal en U abierto de 40 × 30 × 36 mm (24 vértices, 66 aristas, 44 caras, piso de 10 mm) y "
            "ensancha la ranura interior más allá de las paredes externas hasta w_in = 46 mm con conectividad fija. ¿Qué pasa "
            "con la cuenta de Euler y el volumen con signo?"
        ),
        "choices": [
            {
                "id": "a",
                "en": "Half-edge pairing breaks as the side walls cross, moving V − E + F away from 2.",
                "es": "El emparejamiento de semiaristas se rompe al cruzarse las paredes, alejando V − E + F de 2.",
            },
            {
                "id": "b",
                "en": "Combinatorial closure holds, but total signed divergence volume turns negative as soon as self-intersection starts.",
                "es": "El cierre combinatorio se mantiene, pero el volumen total con signo se vuelve negativo al iniciar la autointersección.",
            },
            {
                "id": "c",
                "en": "Both combinatorial closure (V − E + F = 2) and signed volume (+7,320.0 mm³ > 0) stay positive because the +1 floor (+12,000.0 mm³) outweighs the −1 inverted walls (−4,680.0 mm³); rational triangle-pair and winding checks are needed.",
                "es": "Tanto el cierre combinatorio (V − E + F = 2) como el volumen con signo (+7,320.0 mm³ > 0) siguen positivos porque el piso +1 (+12,000.0 mm³) supera las paredes −1 (−4,680.0 mm³); hacen falta pruebas racionales de cruce y devanado.",
            },
        ],
        "answer": "c",
        "explain_en": (
            "Half-edge pairing inspects vertex indices rather than coordinates, keeping V = 24, E = 66, F = 44, and χ = 2 fixed. "
            "Signed volume sums w(p) over space: (+1)(12,000.0) + 0(1,800.0) + (−1)(4,680.0) = +7,320.0 mm³ > 0, hiding 52 "
            "vertex-disjoint triangle intersections unless spatial predicates and complete inward rays are evaluated."
        ),
        "explain_es": (
            "El emparejamiento de semiaristas lee índices de vértices y no coordenadas, dejando fijos V = 24, E = 66, F = 44 y "
            "χ = 2. El volumen con signo integra w(p): (+1)(12,000.0) + 0(1,800.0) + (−1)(4,680.0) = +7,320.0 mm³ > 0, ocultando "
            "52 intersecciones triangulares salvo que se evalúen predicados espaciales y rayos interiores completos."
        ),
    },
    "sections": [
        {
            "id": "positive-volume-self-intersection",
            "h2_en": "I · The Watertight Ghost: Why Positive Volume Hides Self-Intersection",
            "h2_es": "I · El Fantasma Hermético: Por Qué un Volumen Positivo Oculta la Autointersección",
            "short_en": "I · Watertight Ghost",
            "short_es": "I · Fantasma Hermético",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Picture a parametric bracket exported at midnight from a script that widens a central cable slot by six "
                        "millimeters too much. A purely combinatorial mesh filter runs three checks: each directed triangle edge "
                        "has an opposite twin, three times the face count equals twice the edge count (3 × 44 = 2 × 66 = 132), "
                        "Euler's count reads 24 − 66 + 44 = 2, and the divergence integral over the 44 triangles returns "
                        "+7,320.0 mm³. All three pass, yet the solid does not exist in 3-space: both vertical walls have crossed "
                        "through the outer skin. This essay is a mathematical and geometric explanation, not a structural or "
                        "manufacturing design method and not clinical guidance; none of its numbers may be used on a real part or structure."
                    ),
                    "es": (
                        "Imagina un soporte paramétrico exportado a medianoche desde un guion que ensancha una ranura central seis "
                        "milímetros de más. Un filtro puramente combinatorio ejecuta tres pruebas: cada arista dirigida tiene su "
                        "gemela opuesta, el triple de caras iguala el doble de aristas (3 × 44 = 2 × 66 = 132), la cuenta de Euler "
                        "da 24 − 66 + 44 = 2 y la integral de divergencia sobre las 44 caras arroja +7,320.0 mm³. Las tres pasan, "
                        "pero el sólido no existe en 3D: ambas paredes laterales atravesaron la piel exterior. Este ensayo es una "
                        "explicación matemática y geométrica, no un método de diseño estructural o de manufactura ni asesoría "
                        "médica; ninguno de sus números debe usarse en una pieza o estructura real."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In Plain Words · Graph Closure vs. Spatial Embedding",
                    "kicker_es": "En Palabras Claras · Cierre de Grafo frente a Inmersión Espacial",
                    "title_en": "An incidence table knows who is stitched to whom, not where the cloth sits in space",
                    "title_es": "Una tabla de incidencia sabe qué aristas se cosen entre sí, no dónde cae la tela en el espacio",
                    "paras": [
                        (
                            "Combinatorial watertightness checks the integer index table of vertices, edges, and triangles. "
                            "Move the 3D coordinates until two opposite walls pass through each other and no index changes. "
                            "Even the signed volume integral reports the net sum of positive and negative chambers, so a wide "
                            "uninverted base masks smaller inverted lobes.",
                            "La hermeticidad combinatoria revisa la tabla entera de índices de vértices, aristas y caras. "
                            "Si mueves las coordenadas 3D hasta que dos paredes opuestas se atraviesen, ningún índice cambia. "
                            "Incluso la integral de volumen con signo entrega la suma neta de cámaras positivas y negativas, de "
                            "modo que una base amplia sin invertir oculta lóbulos invertidos menores.",
                        ),
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "We can write that failure down without approximation on a 5-cell conforming open-top U-trough inside an "
                        "outer envelope of width W_out = 40.0 mm, depth D = 30.0 mm, and height H = 36.0 mm with floor thickness "
                        "t_floor = 10.0 mm. Unlike a closed hollow pipe (genus 1, χ = 0), an open-top trough glued from 5 solid "
                        "hexahedral cells along 4 internal faces is topologically a contractible 3-ball whose boundary is a genus-0 "
                        "sphere. Four vertical planes sit at x ∈ {0, (40 − w_in)/2, (40 + w_in)/2, 40}, two end caps at "
                        "y ∈ {−15, +15}, and three levels at z ∈ {0, 10, 36}, yielding V = 24 vertices, E = 66 edges, and F = 44 "
                        "triangles (χ = 24 − 66 + 44 = 2)."
                    ),
                    "es": (
                        "Podemos escribir esa falla sin aproximaciones en un canal en U abierto conforme de 5 celdas dentro de "
                        "una envolvente de ancho W_out = 40.0 mm, profundidad D = 30.0 mm y altura H = 36.0 mm con espesor de piso "
                        "t_floor = 10.0 mm. A diferencia de un tubo hueco cerrado (género 1, χ = 0), una canaleta abierta formada "
                        "por 5 celdas hexaédricas unidas en 4 caras internas es topológicamente una bola 3D contráctil con frontera "
                        "de género 0. Cuatro planos caen en x ∈ {0, (40 − w_in)/2, (40 + w_in)/2, 40}, dos tapas en y ∈ {−15, +15} "
                        "y tres niveles en z ∈ {0, 10, 36}, dando V = 24 vértices, E = 66 aristas y F = 44 caras (χ = 24 − 66 + 44 = 2)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "At the baseline slot width w_in = 24.0 mm, the inner walls sit at x = 8.0 mm and x = 32.0 mm, giving "
                        "side-wall thickness t_wall = 8.0 mm and signed divergence volume V_signed = 30 × (40 × 36 − 24 × 26) = "
                        "+24,480.0 mm³. Push w_in past 40.0 mm to w_in = 46.0 mm: the inner wall planes jump to x = −3.0 mm and "
                        "x = 43.0 mm, flipping t_wall = −3.0 mm negative while V_signed = 30 × (1,440 − 1,196) = +7,320.0 mm³ stays "
                        "positive with 0 zero-area triangles."
                    ),
                    "es": (
                        "En el ancho base w_in = 24.0 mm, las paredes internas caen en x = 8.0 mm y x = 32.0 mm, dando un espesor "
                        "lateral t_wall = 8.0 mm y un volumen con signo V_signed = 30 × (40 × 36 − 24 × 26) = +24,480.0 mm³. Si "
                        "aumentamos w_in más allá de 40.0 mm hasta w_in = 46.0 mm, los planos internos saltan a x = −3.0 mm y "
                        "x = 43.0 mm, invirtiendo t_wall = −3.0 mm mientras V_signed = 30 × (1,440 − 1,196) = +7,320.0 mm³ sigue "
                        "positivo con 0 triángulos de área nula."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Opening Movement V on spatial geometry and transport sieves, this essay connects primary literature on "
                        "triangle–triangle intersection testing (Möller, 1997, DOI 10.1080/10867651.1997.10487472), inside-outside "
                        "segmentation with generalized winding numbers (Jacobson, Kavan, and Sorkine-Hornung, 2013, "
                        "DOI 10.1145/2461912.2461916), and mesh arrangements for solid geometry (Zhou, Grinspun, Zorin, and "
                        "Jacobson, 2016, DOI 10.1145/2897824.2925901) with Voronoi surface reconstruction (Amenta, Bern, and "
                        "Kamvysselis, 1998, DOI 10.1145/280814.280947), structural strength of 3D printable objects (Stava et al., "
                        "2012, DOI 10.1145/2185520.2185544), obstruction-scaling hydrogel diffusion (Amsden, 1999, "
                        "DOI 10.1021/ma980922a), and airway periciliary brush separation (Button et al., 2012, DOI 10.1126/science.1223012)."
                    ),
                    "es": (
                        "Al abrir el Movimiento V sobre geometría espacial y cribas de transporte, este ensayo vincula la literatura "
                        "sobre pruebas de intersección entre triángulos (Möller, 1997, DOI 10.1080/10867651.1997.10487472), "
                        "segmentación interior-exterior con números de devanado generalizados (Jacobson, Kavan y Sorkine-Hornung, "
                        "2013, DOI 10.1145/2461912.2461916) y arreglos de mallas para geometría sólida (Zhou, Grinspun, Zorin y "
                        "Jacobson, 2016, DOI 10.1145/2897824.2925901) con reconstrucción superficial de Voronoi (Amenta, Bern y "
                        "Kamvysselis, 1998, DOI 10.1145/280814.280947), resistencia de objetos imprimibles en 3D (Stava et al., "
                        "2012, DOI 10.1145/2185520.2185544), difusión en hidrogeles (Amsden, 1999, DOI 10.1021/ma980922a) y el "
                        "cepillo periciliar respiratorio (Button et al., 2012, DOI 10.1126/science.1223012)."
                    ),
                },
            ],
        },
        {
            "id": "winding-chambers-and-rational-predicates",
            "h2_en": "II · Generalized Winding Chambers & Rational Triangle Arrangements",
            "h2_es": "II · Cámaras de Devanado Generalizado y Arreglos Triangulares Racionales",
            "short_en": "II · Winding Chambers",
            "short_es": "II · Cámaras de Devanado",
            "blocks": [
                {
                    "type": "analogy",
                    "kicker_en": "Tactile Analogy · Folding a Paper Tray Past Its Rim",
                    "kicker_es": "Analogía Táctil · Doblar una Bandeja más Allá de su Borde",
                    "title_en": "Crossing two ledger sheets cancels where they overlap and subtracts where they flip",
                    "title_es": "Cruzar dos paredes cancela donde se traslapan y resta donde quedan invertidas",
                    "paras": [
                        (
                            "Slide two cardboard side flaps outward until they cross past the outer rim of a flat tray base. "
                            "Inside the central tray floor, oriented surfaces wrap once positively (+1). Where an inverted flap "
                            "overlaps the tray base, +1 and −1 cancel to 0; above the base, the inverted flap wraps −1. "
                            "The analogy stops at rigid paper: real sheet metal buckles on contact rather than passing ghost-like "
                            "through itself.",
                            "Desliza dos pestañas laterales hacia afuera hasta cruzar el borde exterior de la base de una bandeja. "
                            "Dentro del piso central, las caras orientadas envuelven una vez en positivo (+1). Donde la pestaña "
                            "invertida se superpone con la base, +1 y −1 se cancelan a 0; arriba de la base, la pestaña marca −1. "
                            "La analogía termina en el papel: una lámina física pandea al contacto en vez de atravesarse.",
                        ),
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Building on the problem of robust inside-outside segmentation using generalized winding numbers "
                        "(Jacobson, Kavan, and Sorkine-Hornung, 2013, DOI 10.1145/2461912.2461916), our companion kernel evaluates "
                        "w(p) = Ω(p) / (4π) on every off-surface probe by two independent methods: floating-point solid angles via "
                        "two-argument arctangents and prime-skewed rational rays along d = (13, 17, 19) in Python's "
                        "fractions.Fraction (failing closed if a query point lands on a boundary face). Across all four chambers of "
                        "the w_in = 46.0 mm trough, the two methods agree within 1.5 × 10⁻¹⁵."
                    ),
                    "es": (
                        "A partir del problema de segmentación interior-exterior robusta mediante números de devanado generalizados "
                        "(Jacobson, Kavan y Sorkine-Hornung, 2013, DOI 10.1145/2461912.2461916), nuestro núcleo evalúa "
                        "w(p) = Ω(p) / (4π) fuera de la frontera por dos vías independientes: ángulos sólidos en punto flotante "
                        "con atan2 y rayos racionales sesgados sobre d = (13, 17, 19) con fractions.Fraction (fallando en cerrado "
                        "si el punto toca una cara). En las cuatro cámaras de w_in = 46.0 mm, ambas vías coinciden dentro de 1.5 × 10⁻¹⁵."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Winding-Chamber Signed Volume Decomposition",
                    "label_es": "Descomposición del Volumen con Signo por Cámaras de Devanado",
                    "formula": "w(p) = (1 / 4 pi) sum_f Omega_f(p),   V_signed = sum_k k * Vol({p : w(p) = k}) = (+1)(12,000) + 0(1,800) + (-1)(4,680) = +7,320 mm^3",
                    "note_en": (
                        "At (W_out = 40, D = 30, H = 36, w_in = 46, t_floor = 10) mm, probe (20, 0, 5) has w = +1, overlapped "
                        "corner (−1.5, 0, 5) has w = 0, inverted upper wall (−1.5, 0, 23) has w = −1, and slot void (20, 0, 23) has w = 0."
                    ),
                    "note_es": (
                        "En (W_out = 40, D = 30, H = 36, w_in = 46, t_floor = 10) mm, la sonda (20, 0, 5) tiene w = +1, la esquina "
                        "traslapada (−1.5, 0, 5) tiene w = 0, la pared superior (−1.5, 0, 23) tiene w = −1 y el canal (20, 0, 23) tiene w = 0."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Detecting that self-intersection directly on the surface requires care at shared seams and coplanar faces, "
                        "the domain of triangle–triangle intersection testing (Möller, 1997, DOI 10.1080/10867651.1997.10487472) and "
                        "mesh arrangements for solid geometry (Zhou, Grinspun, Zorin, and Jacobson, 2016, "
                        "DOI 10.1145/2897824.2925901). In our rational Fraction kernel, at w_in = 46.0 mm crossing faces meet along "
                        "z = 10.0 mm and coplanarly on y = ±15.0 mm and z = 0.0 mm, producing 52 vertex-disjoint closed triangle "
                        "intersections (44 transverse and 8 coplanar), plus 58 disjoint hits and 24 zero-area faces at w_in = 40.0 mm, "
                        "versus 0 at 24.0 mm. To close shared-simplex loopholes such as a 5-vertex pinched bipyramid (where 0 "
                        "vertex-disjoint pairs exist), the kernel also tests every shared-vertex and shared-edge triangle pair for "
                        "improper overlap outside its shared simplex."
                    ),
                    "es": (
                        "Detectar esa autointersección sobre la malla exige cuidado en costuras compartidas y caras coplanares, el "
                        "campo de la intersección triángulo–triángulo (Möller, 1997, DOI 10.1080/10867651.1997.10487472) y de los "
                        "arreglos de mallas para geometría sólida (Zhou, Grinspun, Zorin y Jacobson, 2016, "
                        "DOI 10.1145/2897824.2925901). En nuestro núcleo racional con Fraction, en w_in = 46.0 mm las caras se "
                        "cruzan sobre z = 10.0 mm y de forma coplanar en y = ±15.0 mm y z = 0.0 mm, arrojando 52 intersecciones "
                        "cerradas disjuntas (44 transversales y 8 coplanares), más 58 cruces y 24 caras de área nula en w_in = 40.0 mm, "
                        "frente a 0 en 24.0 mm. Para cerrar huecos como una bipirámide de 5 vértices (con 0 pares disjuntos), el "
                        "núcleo prueba además cada par adyacente fuera de su vértice o arista común."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Why not nudge each vertex by small random floating-point jitter so coplanar contacts vanish? In mechanical "
                        "CAD, architectural joinery, and voxelized microstructures, coplanar faces and colinear seams are deliberate "
                        "geometric alignments rather than accidental noise. Jittering coordinates tilts flat mating faces out of "
                        "plane, turns step corners into tiny wedges, and can flip the sign of near-zero determinants across hardware. "
                        "Evaluating orientation determinants over arbitrary-precision rationals keeps shared coordinate planes flat "
                        "while separating benign index-sharing adjacency from spatial collision."
                    ),
                    "es": (
                        "¿Por qué no desplazar cada vértice con un pequeño ruido aleatorio en punto flotante para deshacer los "
                        "contactos coplanares? En diseño mecánico CAD, ensambles arquitectónicos y microestructuras voxelizadas, "
                        "las caras coplanares y las costuras colineales son alineaciones deliberadas y no ruido accidental. Perturbar "
                        "las coordenadas inclina planos de apoyo, vuelve cuñas las esquinas rectas y puede invertir determinantes "
                        "cercanos a cero según el equipo. Evaluar determinantes sobre racionales preserva los planos compartidos y "
                        "separa la adyacencia legítima del choque espacial."
                    ),
                },
            ],
        },
        {
            "id": "thin-necks-and-ray-completeness",
            "h2_en": "III · Embedded Thin Necks & Why Incomplete Ray-Casting Lies",
            "h2_es": "III · Cuellos Delgados Inmersos y Por Qué Engañan los Rayos Incompletos",
            "short_en": "III · Thin Necks & Rays",
            "short_es": "III · Cuellos y Rayos",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Eliminating self-intersections makes a closed polyhedron embedded in 3-space, yet embedding alone says "
                        "little about narrow sheets or fragile necks—questions that motivate Voronoi-based surface reconstruction "
                        "(Amenta, Bern, and Kamvysselis, 1998, DOI 10.1145/280814.280947), improving the structural strength of 3D "
                        "printable objects (Stava et al., 2012, DOI 10.1145/2185520.2185544), and balancing shapes for 3D "
                        "fabrication (Prévost, Whiting, Lefebvre, and Sorkine-Hornung, 2013, DOI 10.1145/2461912.2461957). Even a "
                        "cleanly embedded boundary can pinch down to a paper-thin wall."
                    ),
                    "es": (
                        "Eliminar las autointersecciones vuelve inmerso un poliedro cerrado en el espacio 3D, pero la sola inmersión "
                        "dice poco sobre láminas estrechas o cuellos frágiles, problemas que motivan la reconstrucción superficial de "
                        "Voronoi (Amenta, Bern y Kamvysselis, 1998, DOI 10.1145/280814.280947), la mejora de resistencia estructural "
                        "de objetos imprimibles en 3D (Stava et al., 2012, DOI 10.1145/2185520.2185544) y el equilibrio estático de "
                        "piezas para fabricación 3D (Prévost, Whiting, Lefebvre y Sorkine-Hornung, 2013, DOI 10.1145/2461912.2461957). "
                        "Incluso una frontera inmersa puede adelgazarse en exceso."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Against an assumed illustrative wall-thickness floor t_req = 4.0 mm (a geometric model threshold, not an "
                        "engineering code value), widen the U-trough slot from 24.0 mm to w_in = 34.0 mm. Every topological and "
                        "embedding gate passes: V = 24, E = 66, F = 44, V_signed = +16,680.0 mm³, 0 disjoint or improper adjacent "
                        "triangle intersections, and w(p) ∈ {0, +1}. Yet side-wall thickness drops to t_wall = (40.0 − 34.0) / 2 = "
                        "3.0 mm < 4.0 mm, caught identically by rational slab geometry and inward centroid normal rays (t_min = 3.0 mm)."
                    ),
                    "es": (
                        "Frente a un umbral geométrico ilustrativo supuesto de espesor mínimo t_req = 4.0 mm (un valor pedagógico "
                        "de modelo, no una norma de ingeniería), ensancha la ranura de 24.0 mm a w_in = 34.0 mm. Todas las pruebas "
                        "topológicas y de inmersión pasan: V = 24, E = 66, F = 44, V_signed = +16,680.0 mm³, 0 cruces triangulares "
                        "disjuntos o impropios y w(p) ∈ {0, +1}. Sin embargo, la pared lateral cae a t_wall = (40.0 − 34.0) / 2 = "
                        "3.0 mm < 4.0 mm, detectado tanto por geometría racional como por rayos normales interiores (t_min = 3.0 mm)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Ray-casting harbors a completeness trap of its own. Suppose a thickness script shoots an inward ray −n_f "
                        "from each of the 44 triangle centroids and takes the minimum positive hit distance over whichever rays "
                        "strike another face. At w_in = 46.0 mm, the inverted side walls point −n_f outward into empty space or "
                        "non-opposing sheets, leaving 28 of 44 rays without an opposing hit while the central floor rays strike "
                        "the z = 10.0 mm step at 10.0 mm ≥ 4.0 mm. A positive-hit-only filter false-passes (10.0 mm ≥ 4.0 mm); "
                        "requiring ray completeness (0 unmatched inward rays hitting opposing normals n_f · n_hit < 0) rejects it."
                    ),
                    "es": (
                        "El trazado de rayos encierra además una trampa de completitud. Supón que un programa lanza un rayo "
                        "interior −n_f desde cada uno de los 44 centroides triangulares y toma la distancia mínima positiva entre "
                        "los rayos que impactan otra cara. En w_in = 46.0 mm, las paredes laterales invertidas apuntan −n_f hacia el "
                        "vacío exterior o láminas no opuestas, dejando 28 de 44 rayos sin impacto opuesto mientras el piso central "
                        "golpea z = 10.0 mm a 10.0 mm ≥ 4.0 mm. Un filtro parcial daría un falso pase (10.0 mm ≥ 4.0 mm); exigir "
                        "completitud (0 rayos sin impacto opuesto n_f · n_hit < 0) lo rechaza."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Wall clearance is a metric property of the Euclidean embedding rather than a property of how finely the "
                        "surface is triangulated. If a mesh exporter subdivides each triangle of the w_in = 34.0 mm trough into 4 "
                        "smaller sub-triangles, face density quadruples and each triangle aspect ratio looks regular, yet the "
                        "Euclidean gap between inner and outer side skins stays at 3.0 mm. Neither refining the surface triangulation "
                        "nor smoothing vertex normals adds material where opposing walls pinch close together; an explicit distance "
                        "query across opposing sheets—paired with a prior non-intersection check—is required."
                    ),
                    "es": (
                        "La holgura de pared es una propiedad métrica de la inmersión euclidiana y no de cuán fina sea la "
                        "triangulación superficial. Si un exportador subdivide cada cara del canal con w_in = 34.0 mm en 4 "
                        "subtriángulos menores, la densidad superficial se cuadruplica y cada triángulo luce regular, pero la "
                        "separación euclidiana entre pieles opuestas sigue en 3.0 mm. Ni refinar la malla ni suavizar normales "
                        "agrega material donde las paredes opuestas se acercan; hace falta medir la distancia entre láminas "
                        "opuestas tras verificar que no se hayan cruzado."
                    ),
                },
            ],
        },
        {
            "id": "cross-scale-steric-hydrogel-sieve",
            "h2_en": "IV · Across Scales: Millimeter CAD Channels & Nanometer Hydrogel Sieves",
            "h2_es": "IV · Entre Escalas: Canales CAD Milimétricos y Cribas de Hidrogel Nanométricas",
            "short_en": "IV · Steric Sieves",
            "short_es": "IV · Cribas Estéricas",
            "blocks": [
                {
                    "type": "table",
                    "caption_en": "Five U-Trough Regimes Computed in Python (W_out = 40 mm, D = 30 mm, H = 36 mm, t_floor = 10 mm, Assumed t_req = 4.0 mm)",
                    "caption_es": "Cinco Regímenes del Canal en U Calculados en Python (W_out = 40 mm, D = 30 mm, H = 36 mm, t_floor = 10 mm, t_req Supuesto = 4.0 mm)",
                    "headers_en": ["Regime", "Manifold χ = 2", "Signed Vol. (mm³)", "Disjoint Hits", "Complete Ray Min"],
                    "headers_es": ["Régimen", "Variedad χ = 2", "Vol. con Signo (mm³)", "Cruces Disjuntos", "Mín. Rayo Completo"],
                    "rows": [
                        [("Open shell (missing 1 quad)", "Malla abierta (falta 1 cara)"), ("Fail (4 unpaired)", "Falla (4 abiertas)"), ("Undefined (open)", "No definido (abierta)"), "0", ("Rejected (open)", "Rechazado (abierta)")],
                        [("Inverted normals (w_in = 24 mm)", "Normales invertidas (w_in = 24 mm)"), "Pass (24−66+44=2)", "−24,480.0", "0", ("Rejected (w = −1)", "Rechazado (w = −1)")],
                        [("Self-intersecting (w_in = 46 mm)", "Autointersección (w_in = 46 mm)"), "Pass (24−66+44=2)", "+7,320.0", "52", ("Rejected (28 unmatched)", "Rechazado (28 sin par)")],
                        [("Embedded thin neck (w_in = 34 mm)", "Cuello delgado inmerso (w_in = 34 mm)"), "Pass (24−66+44=2)", "+16,680.0", "0", ("3.0 mm < 4.0 mm (Fail)", "3.0 mm < 4.0 mm (Falla)")],
                        [("Admissible baseline (w_in = 24 mm)", "Base admisible (w_in = 24 mm)"), "Pass (24−66+44=2)", "+24,480.0", "0", ("8.0 mm ≥ 4.0 mm (Pass)", "8.0 mm ≥ 4.0 mm (Pasa)")],
                    ],
                },
                {
                    "type": "bridge",
                    "kicker_en": "Physical Unification · Smooth Integrals vs. Hard Throat Gates Across 6 Orders of Magnitude",
                    "kicker_es": "Unificación Física · Integrales Suaves frente a Gargantas Duras en 6 Órdenes de Magnitud",
                    "title_en": "Both a divergence integral and a smooth obstruction exponential stay positive past rigid pinch-off",
                    "title_es": "Tanto una integral de divergencia como una exponencial suave siguen positivas tras el cierre rígido",
                    "paras": [
                        (
                            "In a millimeter mesh, V_signed = +7,320.0 mm³ stays positive past w_in = 40.0 mm because global "
                            "integration averages across chambers. In a nanometer polymer mesh, the smooth obstruction factor "
                            "exp(−π[(R + r_f)/(ξ + 2r_f)]²) likewise stays positive (0.3467) even when assumed mesh spacing "
                            "ξ = 55.0 nm drops below an assumed rigid sphere diameter d_p = 65.0 nm (c_pore = −10.0 nm < 0).",
                            "En una malla milimétrica, V_signed = +7,320.0 mm³ permanece positivo más allá de w_in = 40.0 mm porque "
                            "la integral global promedia entre cámaras. En una red polimérica nanométrica, el factor suave "
                            "exp(−π[(R + r_f)/(ξ + 2r_f)]²) también sigue positivo (0.3467) cuando la malla supuesta ξ = 55.0 nm "
                            "cae bajo el diámetro rígido supuesto d_p = 65.0 nm (c_pore = −10.0 nm < 0).",
                        ),
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "At the nanometer scale, Amsden (1999, DOI 10.1021/ma980922a) supplies the smooth obstruction-scaling "
                        "exponential D_eff / D_0 for diffusion in homogeneous hydrogels, while Button et al. (2012, "
                        "DOI 10.1126/science.1223012) motivates the periciliary brush separation context in cystic fibrosis "
                        "research. The rigid-throat cutoff c_pore = ξ − d_p > 0 is a separate modeling choice introduced here, "
                        "not an Amsden equation, and all three inputs—d_p = 65.0 nm (radius R = 32.5 nm, versus ES.01's 100.0 nm "
                        "example), r_f = 3.5 nm, and nominal spacing ξ—are assumed geometry rather than measurements read from "
                        "Button et al. Sweeping assumed ξ from 200.0 nm (c_pore = +135.0 nm, D_eff / D_0 = 0.9094) through "
                        "120.0 nm (c_pore = +55.0 nm, D_eff / D_0 = 0.7769) to 55.0 nm flips rigid pore slack to −10.0 nm."
                    ),
                    "es": (
                        "A escala nanométrica, Amsden (1999, DOI 10.1021/ma980922a) aporta la exponencial suave de obstrucción "
                        "D_eff / D_0 para difusión en hidrogeles homogéneos, mientras Button et al. (2012, "
                        "DOI 10.1126/science.1223012) da el contexto físico del cepillo periciliar en la investigación de fibrosis "
                        "quística. El corte de garganta rígida c_pore = ξ − d_p > 0 es una elección de modelo aparte, no una "
                        "ecuación de Amsden, y las tres entradas —d_p = 65.0 nm (radio R = 32.5 nm, frente al ejemplo de 100.0 nm "
                        "en ES.01), r_f = 3.5 nm y el espaciado nominal ξ— son geometría supuesta, no mediciones leídas de Button "
                        "et al. Bajar ξ supuesto de 200.0 nm (c_pore = +135.0 nm, D_eff / D_0 = 0.9094) y 120.0 nm "
                        "(c_pore = +55.0 nm, D_eff / D_0 = 0.7769) a 55.0 nm invierte c_pore a −10.0 nm."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Because the geometry is assumed, a ±25% sensitivity sweep over ξ and r_f exposes where the rigid-throat "
                        "verdict actually flips instead of quoting a single pass or fail. At d_p = 65.0 nm, perturbing ξ by ±25% "
                        "flips the verdict for every baseline ξ between 52.0 nm and 86.7 nm: around ξ = 55.0 nm, the 41.25–68.75 nm "
                        "band crosses c_pore = 0 at 65.0 nm, whereas ξ = 200.0 nm (150.0–250.0 nm) stays pass and a ±25% shift in "
                        "r_f (2.625–4.375 nm) moves D_eff / D_0 (0.3467 at baseline) without shifting the 65.0 nm cutoff. Across "
                        "six orders of magnitude—from a 40.0 mm CAD trough to a 65.0 nm model sphere—admissibility pairs global "
                        "integrals with local non-intersection and minimum-throat inequalities."
                    ),
                    "es": (
                        "Como la geometría es supuesta, un barrido de sensibilidad de ±25% en ξ y r_f muestra dónde cambia "
                        "realmente el veredicto rígido en vez de reportar un solo pase o falla. Con d_p = 65.0 nm, perturbar ξ "
                        "en ±25% invierte el veredicto para cualquier base ξ entre 52.0 nm y 86.7 nm: alrededor de ξ = 55.0 nm, "
                        "la banda 41.25–68.75 nm cruza c_pore = 0 en 65.0 nm, mientras ξ = 200.0 nm (150.0–250.0 nm) permanece "
                        "aprobado y variar r_f en ±25% (2.625–4.375 nm) mueve D_eff / D_0 (0.3467 en base) sin mover el corte en "
                        "65.0 nm. En seis órdenes de magnitud —de un canal CAD de 40.0 mm a una esfera modelo de 65.0 nm—, la "
                        "admisibilidad acopla integrales globales con desigualdades locales de no intersección y garganta mínima."
                    ),
                },
            ],
        },
        {
            "id": "lean4-verification-and-hypothesis",
            "h2_en": "V · Machine-Checked Lean 4 Algebra & Falsifiable Boundary",
            "h2_es": "V · Álgebra Verificada en Lean 4 y Frontera de Falsación",
            "short_en": "V · Lean 4 & Boundary",
            "short_es": "V · Lean 4 y Frontera",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "To check the discrete integer identities without floating-point rounding, EmbeddingWindingSieve.lean "
                        "compiles 10 core theorems (plus 1 diagonal orientation helper lemma) in pure Lean 4 Prelude with 0 external "
                        "imports, 0 axioms, and 0 sorry placeholders: (1) SI dimensional homogeneity across length L, area L², "
                        "volume L³, dimensionless winding w(p), and steric ratio d_p / ξ; (2) Euler closure V − E + F = 2 and "
                        "3F = 2E for V = 24, E = 66, F = 44; (3) the (40, 30, 36, 46, 10) witness where V_signed = +7,320 > 0 "
                        "coexists with 2 t_wall = −6 < 0; (4) the w_in ≥ W_out chamber identity (+1)V_+1 + 0 V_0 − V_−1 = "
                        "D(W_out H − w_in(H − t_floor)); and (5) equivalence 2 t_wall ≤ 0 ↔ W_out ≤ w_in."
                    ),
                    "es": (
                        "Para revisar las identidades enteras discretas sin redondeo flotante, EmbeddingWindingSieve.lean compila "
                        "10 teoremas centrales (más 1 lema auxiliar diagonal) en Lean 4 Prelude puro con 0 imports externos, 0 "
                        "axiomas y 0 marcadores sorry: (1) homogeneidad dimensional SI en longitud L, área L², volumen L³, devanado "
                        "adimensional w(p) y razón d_p / ξ; (2) cierre de Euler V − E + F = 2 y 3F = 2E para V = 24, E = 66, F = 44; "
                        "(3) el testigo (40, 30, 36, 46, 10) donde V_signed = +7,320 > 0 coexiste con 2 t_wall = −6 < 0; (4) la "
                        "identidad de cámaras para w_in ≥ W_out (+1)V_+1 + 0 V_0 − V_−1 = D(W_out H − w_in(H − t_floor)); y (5) "
                        "la equivalencia 2 t_wall ≤ 0 ↔ W_out ≤ w_in."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "The remaining five Lean 4 theorems check the thin-neck witness at w_in = 34 (2 t_wall = 6 > 0 yet 6 < 8 "
                        "with V_signed = +16,680 versus +24,480 at w_in = 24), the partial-ray blindness witness (28 unmatched rays "
                        "rejected despite floor hits at 10 ≥ 4), integer skew-symmetry orient2d(a, b, c) = −orient2d(b, a, c) on "
                        "coplanar boundary planes, monotonicity of steric slack ξ − d_p (+135 vs −10 at d_p = 65), and separation "
                        "of all five table regimes. What Lean does not cover—floating-point atan2 solid angles, the 44-face rational "
                        "triangle loop, and browser DOM parity—is checked by verify_essay_embedding_steric.py, which exits non-zero "
                        "under --planted-defect."
                    ),
                    "es": (
                        "Los cinco teoremas restantes en Lean 4 revisan el testigo de cuello delgado en w_in = 34 (2 t_wall = 6 > 0 "
                        "pero 6 < 8 con V_signed = +16,680 frente a +24,480 en w_in = 24), el punto ciego de rayos parciales (28 "
                        "rayos sin par rechazados pese al piso en 10 ≥ 4), la antisimetría entera orient2d(a, b, c) = −orient2d(b, "
                        "a, c) en planos coplanares, la monotonía de ξ − d_p (+135 frente a −10 en d_p = 65) y la separación de los "
                        "cinco regímenes. Lo que Lean no cubre —ángulos sólidos atan2, el ciclo racional sobre 44 caras y el DOM— "
                        "lo verifica verify_essay_embedding_steric.py, que falla en cerrado bajo --planted-defect."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Hypothesis and falsification boundary (Tier T0/T1 mathematical and illustrative physical model; an "
                        "explanation, not a design rule, engineering specification, or clinical guidance): Combinatorial half-edge "
                        "closure together with V_signed > 0 does not separate an embedded solid from a self-intersecting polyhedron "
                        "when positive winding chambers outweigh negative chambers; finite verification of mesh embedding and "
                        "minimum wall slack requires testing both vertex-disjoint closed triangle pairs and shared-simplex pairs "
                        "outside their shared vertex or edge, paired with complete inward-ray clearance. Exhibiting a connected, "
                        "closed, non-degenerate triangle mesh with V_signed > 0 and w(p) = −1 on an open chamber of non-zero volume "
                        "yet 0 disjoint and 0 improper adjacent triangle intersections, or refuting a theorem in "
                        "EmbeddingWindingSieve.lean, would falsify this hypothesis."
                    ),
                    "es": (
                        "Hipótesis y frontera de falsación (modelo matemático y físico ilustrativo Nivel T0/T1; una explicación, no "
                        "una regla de diseño, especificación de ingeniería ni orientación clínica): El cierre combinatorio de "
                        "semiaristas con V_signed > 0 no separa un sólido inmerso de un poliedro autointersectado cuando las cámaras "
                        "de devanado positivo superan a las negativas; verificar inmersión y holgura mínima requiere evaluar tanto "
                        "pares triangulares disjuntos cerrados como pares adyacentes fuera de su vértice o arista común, junto con "
                        "rayos interiores completos. Exhibir una malla triangular conexa, cerrada y no degenerada con V_signed > 0 y "
                        "una cámara abierta w(p) = −1 de volumen no nulo pero 0 cruces disjuntos y 0 cruces adyacentes impropios, o "
                        "refutar EmbeddingWindingSieve.lean, la falsaría."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Seam, Coplanar & Shared-Simplex Pairs",
            "label_es": "Nota al Margen 1 · Pares Coplanares y de Símplice Común",
            "en": (
                "At w_in = 46.0 mm, 8 of the 52 vertex-disjoint triangle hits are coplanar overlaps on z = 0.0 mm and "
                "y = ±15.0 mm; testing adjacent pairs outside shared vertices and edges also blocks 5-vertex bipyramid folds."
            ),
            "es": (
                "En w_in = 46.0 mm, 8 de los 52 cruces entre triángulos disjuntos son traslapes coplanares en z = 0.0 mm e "
                "y = ±15.0 mm; evaluar pares adyacentes fuera de vértices y aristas comunes bloquea bipirámides de 5 vértices."
            ),
        },
        {
            "label_en": "Sidenote 2 · Dual Generalized Winding Check",
            "label_es": "Nota al Margen 2 · Doble Verificación de Devanado",
            "en": (
                "Solid-angle atan2 summation and prime-skewed Fraction ray crossings along (13, 17, 19) agree within "
                "1.5 × 10⁻¹⁵ across (+1, 0, −1, 0) at w_in = 46.0 mm."
            ),
            "es": (
                "La suma de ángulos sólidos con atan2 y el cruce racional sesgado sobre (13, 17, 19) coinciden dentro de "
                "1.5 × 10⁻¹⁵ en (+1, 0, −1, 0) para w_in = 46.0 mm."
            ),
        },
        {
            "label_en": "Sidenote 3 · Degenerate Pinch at w_in = 40.0 mm",
            "label_es": "Nota al Margen 3 · Estrangulamiento en w_in = 40.0 mm",
            "en": (
                "When w_in = W_out = 40.0 mm, side-wall thickness hits 0.0 mm, producing 24 zero-area triangles, 58 "
                "disjoint closed intersections, and 30 unmatched rays while V_signed still reports +12,000.0 mm³."
            ),
            "es": (
                "Cuando w_in = W_out = 40.0 mm, el espesor lateral cae a 0.0 mm, generando 24 triángulos de área nula, 58 "
                "intersecciones cerradas y 30 rayos sin par mientras V_signed aún marca +12,000.0 mm³."
            ),
        },
        {
            "label_en": "Sidenote 4 · Assumed Model Inputs vs. Measurements",
            "label_es": "Nota al Margen 4 · Entradas Supuestas frente a Mediciones",
            "en": (
                "Clearance floor t_req = 4.0 mm and polymer-mesh inputs (d_p = 65.0 nm, r_f = 3.5 nm, ξ = 200.0, 120.0, "
                "and 55.0 nm) are assumed illustrative inputs (DERIVED, NOT MEASURED), not design or clinical specifications."
            ),
            "es": (
                "El piso t_req = 4.0 mm y las entradas poliméricas (d_p = 65.0 nm, r_f = 3.5 nm, ξ = 200.0, 120.0 y 55.0 nm) "
                "son valores ilustrativos supuestos (DERIVADO, NO MEDIDO), no especificaciones clínicas ni de diseño."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES13-MOLLER1997",
            "citation": "Möller, T. — A Fast Triangle-Triangle Intersection Test, Journal of Graphics Tools 2(2), 25–30",
            "doi": "10.1080/10867651.1997.10487472",
            "year": 1997,
            "role_en": "Reference for triangle–triangle intersection testing between 3D surface facets.",
            "role_es": "Referencia para pruebas de intersección triángulo–triángulo entre caras superficiales 3D.",
        },
        {
            "id": "ES13-AMENTA1998",
            "citation": "Amenta, N., Bern, M., & Kamvysselis, M. — A New Voronoi-Based Surface Reconstruction Algorithm, Proceedings of SIGGRAPH '98, 415–421",
            "doi": "10.1145/280814.280947",
            "year": 1998,
            "role_en": "Reference for 3D Voronoi-based surface reconstruction.",
            "role_es": "Referencia para reconstrucción de superficies 3D basada en diagramas de Voronoi.",
        },
        {
            "id": "ES13-AMSDEN1999",
            "citation": "Amsden, B. — An Obstruction-Scaling Model for Diffusion in Homogeneous Hydrogels, Macromolecules 32(3), 874–879",
            "doi": "10.1021/ma980922a",
            "year": 1999,
            "role_en": "Reference for obstruction-scaling models of solute diffusion in homogeneous hydrogels.",
            "role_es": "Referencia para modelos de escala por obstrucción de difusión en hidrogeles homogéneos.",
        },
        {
            "id": "ES13-BUTTON2012",
            "citation": "Button, B., Cai, L.-H., Ehre, C., Kesimer, M., Hill, D. B., Sheehan, J. K., Boucher, R. C., & Rubinstein, M. — A Periciliary Brush Promotes the Lung Health by Separating the Mucus Layer from Airway Epithelia, Science 337(6097), 937–941",
            "doi": "10.1126/science.1223012",
            "year": 2012,
            "role_en": "Reference on how the airway periciliary brush separates the mucus layer from airway epithelia.",
            "role_es": "Referencia sobre cómo el cepillo periciliar separa la capa de moco del epitelio respiratorio.",
        },
        {
            "id": "ES13-STAVA2012",
            "citation": "Stava, O., Vanek, J., Beneš, B., Carr, N., & Měch, R. — Stress Relief: Improving Structural Strength of 3D Printable Objects, ACM Transactions on Graphics 31(4), Article 48",
            "doi": "10.1145/2185520.2185544",
            "year": 2012,
            "role_en": "Reference on detecting structural weakness and improving strength in 3D printable objects.",
            "role_es": "Referencia sobre detección de fragilidad y mejora de resistencia en objetos imprimibles en 3D.",
        },
        {
            "id": "ES13-JACOBSON2013",
            "citation": "Jacobson, A., Kavan, L., & Sorkine-Hornung, O. — Robust Inside-Outside Segmentation using Generalized Winding Numbers, ACM Transactions on Graphics 32(4), Article 33",
            "doi": "10.1145/2461912.2461916",
            "year": 2013,
            "role_en": "Reference for inside-outside segmentation using generalized winding numbers.",
            "role_es": "Referencia para segmentación interior-exterior mediante números de devanado generalizados.",
        },
        {
            "id": "ES13-PREVOST2013",
            "citation": "Prévost, R., Whiting, E., Lefebvre, S., & Sorkine-Hornung, O. — Make It Stand: Balancing Shapes for 3D Fabrication, ACM Transactions on Graphics 32(4), Article 81",
            "doi": "10.1145/2461912.2461957",
            "year": 2013,
            "role_en": "Reference on shape modification for static balance in 3D fabrication.",
            "role_es": "Referencia sobre modificación geométrica para equilibrio estático en fabricación 3D.",
        },
        {
            "id": "ES13-ZHOU2016",
            "citation": "Zhou, Q., Grinspun, E., Zorin, D., & Jacobson, A. — Mesh Arrangements for Solid Geometry, ACM Transactions on Graphics 35(4), Article 39",
            "doi": "10.1145/2897824.2925901",
            "year": 2016,
            "role_en": "Reference for mesh arrangements in solid geometry.",
            "role_es": "Referencia sobre arreglos de mallas triangulares para geometría sólida.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_embedding_steric.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational U-trough "
        "intersection and winding kernels, 10-theorem core Lean 4 Prelude companion, and Python verifier were drafted "
        "with AI assistance and checked against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los núcleos racionales "
        "de intersección y devanado, los 10 teoremas en Lean 4 Prelude y el verificador en Python se redactaron con apoyo "
        "de IA y DOIs en caché."
    ),
}
