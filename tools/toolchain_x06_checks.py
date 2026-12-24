#!/usr/bin/env python3
"""Cross-format byte-level GLB, STEP Part-21 POLY_LOOP, 3MF, simplicial Betti-number, and orientability checks for Toolbox X.06.

Independently verifies in pure Python 3 standard library:
  1. Strict single-shell 2-manifold closure (paired half-edges, dual face-edge connectivity, and
     single-umbrella vertex-link cycles, ruling out non-manifold pinched spheres such as S^2 v S^1 v S^1
     that share (V, E, F) = (16, 48, 32) and beta = (1, 2, 1)).
  2. Algebraic simplicial homology over F_2 via bitwise Gaussian elimination on boundary matrices
     d_1 (V x E) and d_2 (E x F): chain-complex identity d_1 o d_2 = 0 (mod 2), rank(d_1) = 15,
     rank(d_2) = 31, Betti numbers (beta_0, beta_1, beta_2) = (1, 2, 1), and two explicit
     homology-independent 1-cycles (meridional inner-tunnel loop and longitudinal outer-to-inner loop)
     spanning H_1(T^2; F_2).
  3. Integer fundamental 2-cycle orientability d_2^Z(sum_f +sigma_f) = 0 and dual-graph orientation
     2-coloring (ruling out a 16-vertex, 48-edge, 32-face triangulated Klein bottle with chi = 0 and
     beta_F2 = (1, 2, 1) whose Z/2Z torsion inflates F_2 Betti numbers while H_2(K; Z) = 0).
  4. Opposite-winding solid-void normal directions (8 outward outer walls, 8 inward channel walls,
     8 +Z top annular terrace facets, 8 -Z bottom annular terrace facets), analytical void-subtraction
     volume (L_o^2 - L_i^2) * H = 349,440.0 mm^3, open-area porosity phi = L_i^2 / L_o^2 = 0.0900,
     and full vertex/topology/volume parity across x06_artifact.glb, x06_artifact.step, and x06_artifact.3mf.
"""

from __future__ import annotations

from fractions import Fraction
import io
import math
import struct
import zipfile
from pathlib import Path
from typing import Any

from toolchain_x01_checks import (
    _assert_vertex_congruence,
    count_connected_components,
    parse_step_faceted_brep,
    verify_strict_single_shell_2_manifold,
)

Vec3 = tuple[float, float, float]
Tri = tuple[int, int, int]


def _gf2_rank(cols_as_bitmasks: list[int]) -> int:
    """Compute exact rank over F_2 (GF(2)) of column bitmasks via bitwise Gaussian elimination."""
    basis: dict[int, int] = {}
    for col in cols_as_bitmasks:
        v = int(col)
        while v:
            pivot = v.bit_length() - 1
            if pivot in basis:
                v ^= basis[pivot]
            else:
                basis[pivot] = v
                break
    return len(basis)


def _rational_rank(sparse_cols: list[dict[int, int]]) -> int:
    """Compute exact rank over Q of sparse integer columns {row_idx: coeff} via Fraction elimination."""
    pivots: dict[int, dict[int, Fraction]] = {}
    for col in sparse_cols:
        vec: dict[int, Fraction] = {r: Fraction(c) for r, c in col.items() if c != 0}
        while vec:
            p_row = max(vec)
            factor = vec[p_row]
            if p_row in pivots:
                p_vec = pivots[p_row]
                for r, pv in p_vec.items():
                    nv = vec.get(r, Fraction(0)) - factor * pv
                    if nv == 0:
                        vec.pop(r, None)
                    else:
                        vec[r] = nv
            else:
                inv = Fraction(1, 1) / factor
                pivots[p_row] = {r: val * inv for r, val in vec.items()}
                break
    return len(pivots)


def compute_simplicial_betti_and_orientability(
    vertex_count: int,
    triangles: list[Tri],
    label: str = "X.06 mesh",
) -> dict[str, Any]:
    """Compute F_2 boundary-matrix ranks, Betti numbers, and Z-fundamental-cycle orientability."""
    if vertex_count < 4 or len(triangles) < 4:
        raise AssertionError(f"{label}: expected >= 4 vertices and >= 4 triangles, got V={vertex_count}, F={len(triangles)}")

    seen_simplices: set[frozenset[int]] = set()
    undirected_set: set[tuple[int, int]] = set()
    for f_idx, (i0, i1, i2) in enumerate(triangles):
        if not (0 <= i0 < vertex_count and 0 <= i1 < vertex_count and 0 <= i2 < vertex_count):
            raise AssertionError(f"{label}: triangle {f_idx} index out of bounds for V={vertex_count}")
        if i0 == i1 or i1 == i2 or i2 == i0:
            raise AssertionError(f"{label}: degenerate triangle {f_idx} ({i0}, {i1}, {i2})")
        simp = frozenset((i0, i1, i2))
        if simp in seen_simplices:
            raise AssertionError(f"{label}: duplicate 2-simplex on vertices {sorted(simp)} at triangle {f_idx}")
        seen_simplices.add(simp)
        for u, v in ((i0, i1), (i1, i2), (i2, i0)):
            undirected_set.add((u, v) if u < v else (v, u))

    edges = sorted(undirected_set)
    edge_idx = {e: idx for idx, e in enumerate(edges)}
    num_e = len(edges)
    num_f = len(triangles)

    # Boundary matrix d_1: V x E over F_2
    d1_cols: list[int] = [(1 << u) | (1 << v) for (u, v) in edges]

    # Boundary matrix d_2: E x F over F_2 and canonical d_2^Q over Q, plus Z fundamental 2-cycle sum d_2^Z(sum_f +sigma_f)
    d2_cols: list[int] = []
    d2_q_cols: list[dict[int, int]] = []
    z_edge_sum = [0] * num_e
    edge_inc: list[list[tuple[int, int]]] = [[] for _ in range(num_e)]
    for f_idx, (i0, i1, i2) in enumerate(triangles):
        mask = 0
        for a, b in ((i0, i1), (i1, i2), (i2, i0)):
            ek = (a, b) if a < b else (b, a)
            e_id = edge_idx[ek]
            sgn = 1 if a < b else -1
            mask ^= 1 << e_id
            z_edge_sum[e_id] += sgn
            edge_inc[e_id].append((f_idx, sgn))
        d2_cols.append(mask)
        v0, v1, v2 = sorted((i0, i1, i2))
        d2_q_cols.append(
            {
                edge_idx[(v1, v2)]: 1,
                edge_idx[(v0, v2)]: -1,
                edge_idx[(v0, v1)]: 1,
            }
        )

    # Verify chain-complex identity d_1 o d_2 = 0 (mod 2) by explicit F_2 matrix-vector product
    for f_idx, col_mask in enumerate(d2_cols):
        prod = 0
        m = col_mask
        while m:
            lsb = m & -m
            e_id = lsb.bit_length() - 1
            prod ^= d1_cols[e_id]
            m ^= lsb
        if prod != 0:
            raise AssertionError(f"{label}: boundary chain-complex identity d_1(d_2(sigma_{f_idx})) != 0 (mod 2)")

    rank_d1 = _gf2_rank(d1_cols)
    rank_d2 = _gf2_rank(d2_cols)
    rank_d2_q = _rational_rank(d2_q_cols)
    beta0_f2 = vertex_count - rank_d1
    beta1_f2 = (num_e - rank_d1) - rank_d2
    beta2_f2 = num_f - rank_d2
    beta0_q = vertex_count - rank_d1
    beta1_q = (num_e - rank_d1) - rank_d2_q
    beta2_q = num_f - rank_d2_q
    euler_chi = vertex_count - num_e + num_f
    if euler_chi != (beta0_f2 - beta1_f2 + beta2_f2) or euler_chi != (beta0_q - beta1_q + beta2_q):
        raise AssertionError(
            f"{label}: Euler-Poincare mismatch V-E+F={euler_chi} vs F_2={[beta0_f2, beta1_f2, beta2_f2]} / Q={[beta0_q, beta1_q, beta2_q]}"
        )

    all_degree_two = all(len(inc) == 2 for inc in edge_inc)
    coherent_fundamental_cycle = all_degree_two and all(s == 0 for s in z_edge_sum)

    # Intrinsic orientability via dual-graph 2-coloring across degree-2 edges
    intrinsically_orientable = all_degree_two
    face_signs = [0] * num_f
    if all_degree_two:
        face_adj: list[list[tuple[int, int]]] = [[] for _ in range(num_f)]
        for inc in edge_inc:
            (fa, sa), (fb, sb) = inc
            # Coherent orientation requires sa * s_fa + sb * s_fb == 0 => s_fb = -(sa * sb) * s_fa
            rel = -1 if sa == sb else 1
            face_adj[fa].append((fb, rel))
            face_adj[fb].append((fa, rel))
        for start_f in range(num_f):
            if face_signs[start_f] != 0:
                continue
            face_signs[start_f] = 1
            stack = [start_f]
            while stack and intrinsically_orientable:
                cur_f = stack.pop()
                for nbr_f, rel in face_adj[cur_f]:
                    req_sign = face_signs[cur_f] * rel
                    if face_signs[nbr_f] == 0:
                        face_signs[nbr_f] = req_sign
                        stack.append(nbr_f)
                    elif face_signs[nbr_f] != req_sign:
                        intrinsically_orientable = False
                        break

    try:
        verify_strict_single_shell_2_manifold(vertex_count, triangles, label)
        is_strict_single_shell = True
    except AssertionError:
        is_strict_single_shell = False

    orientable_closed = coherent_fundamental_cycle and intrinsically_orientable
    betti_q = [beta0_q, beta1_q, beta2_q]
    genus_g = (
        ((2 - euler_chi) // 2)
        if (
            is_strict_single_shell
            and orientable_closed
            and beta0_q == 1
            and beta2_q == 1
            and (2 - euler_chi) >= 0
            and (2 - euler_chi) % 2 == 0
        )
        else None
    )

    return {
        "vertices": vertex_count,
        "edges": num_e,
        "faces": num_f,
        "euler_characteristic": euler_chi,
        "rank_d1_f2": rank_d1,
        "rank_d2_f2": rank_d2,
        "rank_d2_q": rank_d2_q,
        "betti_f2": [beta0_f2, beta1_f2, beta2_f2],
        "betti_q": betti_q,
        "coherent_z_fundamental_2_cycle": coherent_fundamental_cycle,
        "intrinsically_orientable": intrinsically_orientable,
        "strict_single_shell_2_manifold": is_strict_single_shell,
        "topological_genus_g": genus_g,
        "_edge_idx": edge_idx,
        "_d1_cols": d1_cols,
        "_d2_cols": d2_cols,
    }


def assert_closed_orientable_genus(
    vertex_count: int,
    triangles: list[Tri],
    expected_genus_g: int = 1,
    label: str = "X.06 mesh",
) -> dict[str, Any]:
    """Assert that (vertex_count, triangles) is a strict single-shell closed orientable surface of genus g."""
    hom = compute_simplicial_betti_and_orientability(vertex_count, triangles, label=label)
    if not hom["intrinsically_orientable"]:
        raise AssertionError(
            f"{label}: non-orientable surface rejected (F_2 Betti={hom['betti_f2']}, Z-fundamental 2-cycle vanishes)"
        )
    if not hom["coherent_z_fundamental_2_cycle"]:
        raise AssertionError(f"{label}: incoherent triangle winding breaks d_2^Z fundamental 2-cycle closure")
    verify_strict_single_shell_2_manifold(vertex_count, triangles, label)
    comps = count_connected_components(vertex_count, triangles)
    if comps != 1 or hom["betti_f2"][0] != 1:
        raise AssertionError(f"{label}: expected connected surface beta_0=1, got components={comps}, betti={hom['betti_f2']}")

    exp_chi = 2 - 2 * expected_genus_g
    exp_betti = [1, 2 * expected_genus_g, 1]
    if (
        hom["euler_characteristic"] != exp_chi
        or hom["topological_genus_g"] != expected_genus_g
        or hom["betti_f2"] != exp_betti
        or hom["betti_q"] != exp_betti
    ):
        raise AssertionError(
            f"{label}: expected genus g={expected_genus_g} (chi={exp_chi}, Betti={exp_betti}), "
            f"got g={hom['topological_genus_g']}, chi={hom['euler_characteristic']}, Betti_Q={hom['betti_q']}"
        )
    return hom


def verify_x06_toroidal_1_cycles(hom: dict[str, Any], label: str = "X.06 GLB") -> dict[str, Any]:
    """Verify two explicit non-contractible 1-cycles (meridional and longitudinal) generate H_1(T^2; F_2)."""
    edge_idx: dict[tuple[int, int], int] = hom["_edge_idx"]
    d1_cols: list[int] = hom["_d1_cols"]
    d2_cols: list[int] = hom["_d2_cols"]
    rank_d2: int = hom["rank_d2_f2"]

    meridional_edges = [(8, 9), (9, 10), (10, 11), (8, 11)]
    longitudinal_edges = [(0, 4), (4, 12), (8, 12), (0, 8)]

    def _cycle_mask(edge_list: list[tuple[int, int]], cname: str) -> int:
        mask = 0
        boundary = 0
        for u, v in edge_list:
            ek = (u, v) if u < v else (v, u)
            if ek not in edge_idx:
                raise AssertionError(f"{label}: {cname} 1-cycle references missing mesh edge {ek}")
            e_id = edge_idx[ek]
            mask ^= 1 << e_id
            boundary ^= d1_cols[e_id]
        if boundary != 0:
            raise AssertionError(f"{label}: {cname} 1-chain is not closed (d_1 != 0)")
        return mask

    c_mer = _cycle_mask(meridional_edges, "meridional")
    c_lon = _cycle_mask(longitudinal_edges, "longitudinal")

    r_mer = _gf2_rank(d2_cols + [c_mer])
    r_lon = _gf2_rank(d2_cols + [c_lon])
    r_both = _gf2_rank(d2_cols + [c_mer, c_lon])
    if r_mer != rank_d2 + 1 or r_lon != rank_d2 + 1 or r_both != rank_d2 + 2:
        raise AssertionError(
            f"{label}: meridional/longitudinal 1-cycles fail to span H_1(T^2; F_2) "
            f"(rank_d2={rank_d2}, r_mer={r_mer}, r_lon={r_lon}, r_both={r_both})"
        )
    return {
        "meridional_cycle_edges": len(meridional_edges),
        "longitudinal_cycle_edges": len(longitudinal_edges),
        "augmented_rank_h1_basis": r_both - rank_d2,
    }


def audit_x06_wall_normals_and_void_geometry(
    vertices: list[Vec3],
    triangles: list[Tri],
    outer_cell_mm: list[float],
    inner_channel_mm: list[float],
    label: str = "X.06 mesh",
) -> dict[str, Any]:
    """Verify outward outer-wall normals, inward channel-wall normals, annular terraces, volume, and porosity."""
    if len(outer_cell_mm) != 3 or len(inner_channel_mm) != 3:
        raise AssertionError(f"{label}: outer_cell_mm and inner_channel_mm must be 3-vectors")
    lo_x, lo_y, h_out = (float(outer_cell_mm[0]), float(outer_cell_mm[1]), float(outer_cell_mm[2]))
    li_x, li_y, h_in = (float(inner_channel_mm[0]), float(inner_channel_mm[1]), float(inner_channel_mm[2]))
    if not all(math.isfinite(v) and v > 0.0 for v in (lo_x, lo_y, h_out, li_x, li_y, h_in)):
        raise AssertionError(f"{label}: cell and channel dimensions must be positive finite numbers")
    if abs(lo_x - lo_y) > 1e-6 or abs(li_x - li_y) > 1e-6 or abs(h_out - h_in) > 1e-6:
        raise AssertionError(f"{label}: expected square coaxial through-channel (outer={outer_cell_mm}, inner={inner_channel_mm})")
    if not (0.0 < li_x < lo_x):
        raise AssertionError(f"{label}: inner channel width {li_x} mm must satisfy 0 < L_i < L_o = {lo_x} mm")

    ho = 0.5 * lo_x
    hi = 0.5 * li_x
    hz = 0.5 * h_out

    for v_idx, pt in enumerate(vertices):
        if not (math.isfinite(pt[0]) and math.isfinite(pt[1]) and math.isfinite(pt[2])):
            raise AssertionError(f"{label}: non-finite coordinate at vertex {v_idx}: {pt}")

    outer_wall_faces = 0
    inner_channel_faces = 0
    top_terrace_faces = 0
    bottom_terrace_faces = 0

    for f_idx, (i0, i1, i2) in enumerate(triangles):
        p0, p1, p2 = vertices[i0], vertices[i1], vertices[i2]
        ux, uy, uz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
        vx, vy, vz = p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2]
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        n_mag = math.sqrt(nx * nx + ny * ny + nz * nz)
        if n_mag <= 1e-12:
            raise AssertionError(f"{label}: degenerate zero-area facet {f_idx}")
        nx_u, ny_u, nz_u = nx / n_mag, ny / n_mag, nz / n_mag
        cx = (p0[0] + p1[0] + p2[0]) / 3.0
        cy = (p0[1] + p1[1] + p2[1]) / 3.0
        cz = (p0[2] + p1[2] + p2[2]) / 3.0

        if abs(nz_u) > 0.9999:
            if nz_u > 0.0 and abs(cz - hz) <= 1e-3:
                top_terrace_faces += 1
            elif nz_u < 0.0 and abs(cz + hz) <= 1e-3:
                bottom_terrace_faces += 1
            else:
                raise AssertionError(f"{label}: horizontal facet {f_idx} at z={cz:.4f} has unexpected normal n_z={nz_u:.4f}")
        elif abs(nz_u) <= 1e-5:
            radial_dot = cx * nx_u + cy * ny_u
            max_xy = max(abs(p0[0]), abs(p0[1]), abs(p1[0]), abs(p1[1]), abs(p2[0]), abs(p2[1]))
            if abs(max_xy - ho) <= 1e-3:
                if radial_dot <= 0.0:
                    raise AssertionError(f"{label}: outer wall facet {f_idx} points inward (radial_dot={radial_dot:.4f})")
                outer_wall_faces += 1
            elif abs(max_xy - hi) <= 1e-3:
                if radial_dot >= 0.0:
                    raise AssertionError(f"{label}: inner channel facet {f_idx} points outward into solid (radial_dot={radial_dot:.4f})")
                inner_channel_faces += 1
            else:
                raise AssertionError(f"{label}: vertical facet {f_idx} sits at unexpected radius max_xy={max_xy:.4f}")
        else:
            raise AssertionError(f"{label}: oblique facet {f_idx} unexpected in orthogonal unit cell (n_z={nz_u:.4f})")

    if (outer_wall_faces, inner_channel_faces, top_terrace_faces, bottom_terrace_faces) != (8, 8, 8, 8):
        raise AssertionError(
            f"{label}: expected (8, 8, 8, 8) outer/inner/top/bottom facets, got "
            f"({outer_wall_faces}, {inner_channel_faces}, {top_terrace_faces}, {bottom_terrace_faces})"
        )

    analytical_vol = (lo_x * lo_x - li_x * li_x) * h_out
    porosity = (li_x * li_x) / (lo_x * lo_x)
    return {
        "outer_wall_outward_faces": outer_wall_faces,
        "inner_channel_inward_faces": inner_channel_faces,
        "top_annular_terrace_faces": top_terrace_faces,
        "bottom_annular_terrace_faces": bottom_terrace_faces,
        "analytical_void_subtracted_volume_mm3": round(analytical_vol, 3),
        "open_area_porosity_phi": round(porosity, 6),
    }


def build_klein_bottle_16_48_32() -> list[Tri]:
    """Construct a closed 16-vertex, 48-edge, 32-face triangulated Klein bottle (chi = 0, beta_F2 = [1, 2, 1])."""
    tris: list[Tri] = []
    for j in range(4):
        for i in range(4):
            i_next = (i + 1) % 4
            a = j * 4 + i
            b = j * 4 + i_next
            if j < 3:
                c = (j + 1) * 4 + i
                d = (j + 1) * 4 + i_next
            else:
                # Orientation-reversing twist along j = 3 -> 0 seam: i -> (4 - i) % 4
                c = (4 - i) % 4
                d = (4 - i_next) % 4
            tris.append((a, b, d))
            tris.append((a, d, c))
    return tris


def build_two_pinched_sphere_16_48_32() -> tuple[int, list[Tri]]:
    """Construct a 16-vertex, 48-edge, 32-face pinched sphere S^2 v S^1 v S^1.

    Starts from an octahedron (V=6, E=12, F=8), performs 12 stellar 1->3 triangle subdivisions
    to reach S^2 with (V=18, E=48, F=32, chi=2), then identifies two pairs of non-adjacent degree-3
    interior vertices at graph distance >= 3 so every directed half-edge remains uniquely paired
    and d_2^Z([M]) = 0 with beta_F2 = beta_Q = [1, 2, 1], yet two pinch vertices carry double umbrellas.
    """
    verts_n = 6
    faces: list[Tri] = [
        (0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4),
        (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5),
    ]
    # Subdivide each of the 8 base faces once -> V = 14, F = 24, E = 36 (centers 6..13 have pairwise dist >= 2, non-neighbors >= 3)
    stage1: list[Tri] = []
    for a, b, c in faces:
        center = verts_n
        verts_n += 1
        stage1.extend([(a, b, center), (b, c, center), (c, a, center)])
    # Subdivide 4 more sub-triangles -> V = 18, F = 32, E = 48
    stage2: list[Tri] = []
    for idx, (a, b, c) in enumerate(stage1):
        if idx in (0, 6, 12, 18):
            center = verts_n
            verts_n += 1
            stage2.extend([(a, b, center), (b, c, center), (c, a, center)])
        else:
            stage2.append((a, b, c))
    # Centers 7 (inside base face 1: (2,1,4)) and 13 (inside base face 7: (0,3,5)) share no vertices!
    # Centers 8 (inside base face 2: (1,3,4)) and 10 (inside base face 4: (2,0,5)) share no vertices!
    merge_map = {13: 7, 10: 8}
    remapped_raw = [
        (merge_map.get(a, a), merge_map.get(b, b), merge_map.get(c, c))
        for (a, b, c) in stage2
    ]
    used = sorted({v for tri in remapped_raw for v in tri})
    compact = {old: new for new, old in enumerate(used)}
    remapped = [(compact[a], compact[b], compact[c]) for (a, b, c) in remapped_raw]
    return len(used), remapped


def _verify_x06_3mf_identity_build_transform(root: Any, ns: dict[str, str]) -> None:
    objs = root.findall("m:resources/m:object", ns)
    items = root.findall("m:build/m:item", ns)
    if len(objs) != 1 or len(items) != 1:
        raise AssertionError(f"X.06 3MF expected 1 object and 1 build item, got {len(objs)} and {len(items)}")
    obj_id = (objs[0].attrib.get("id") or "").strip()
    item_obj_id = (items[0].attrib.get("objectid") or "").strip()
    if not obj_id or item_obj_id != obj_id:
        raise AssertionError("X.06 3MF build item objectid is missing or does not match object id")
    tf_raw = items[0].attrib.get("transform")
    if tf_raw is not None:
        try:
            parts = [float(x) for x in tf_raw.split()]
        except ValueError as exc:
            raise AssertionError(f"X.06 3MF build item carries non-numeric transform: {tf_raw!r}") from exc
        ident = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0]
        if len(parts) != 12 or any(not math.isfinite(x) for x in parts) or any(
            abs(a - b) > 1e-6 for a, b in zip(parts, ident)
        ):
            raise AssertionError(f"X.06 3MF build item carries non-identity transform: {tf_raw!r}")


def run_x06_topology_checks(files_dir: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    """Verify X.06 F_2/Z Betti numbers, orientability, opposite-winding channel normals, and GLB/STEP/3MF parity."""
    from toolchain_uga import (  # local import avoids circular dependency
        NS_3MF_CORE,
        build_x01_geometry,
        check_manifold_topology,
        parse_3mf_model,
        parse_glb,
        signed_mesh_volume,
    )

    params = manifest.get("parameters", {})
    exp = manifest["expected_geometry"]
    outer_mm = list(params.get("outer_cell_mm", [80.0, 80.0, 60.0]))
    inner_mm = list(params.get("neck_channel_mm", [24.0, 24.0, 60.0]))
    exp_genus = int(params.get("topological_genus_g", 1))
    exp_betti = list(params.get("betti_numbers", [1, 2, 1]))
    exp_phi = float(params.get("pore_volume_fraction", 0.09))
    exp_vol = float(exp["analytical_volume"])

    # 1. Parse GLB and verify chunk bounds, genus-1 homology, orientability, H_1 basis cycles, and wall normals
    glb_raw = (files_dir / "x06_artifact.glb").read_bytes()
    parsed_glb = parse_glb(glb_raw)
    c0_len, _ = struct.unpack_from("<2I", glb_raw, 12)
    c1_len, _ = struct.unpack_from("<2I", glb_raw, 20 + c0_len)
    if 20 + c0_len + 8 + c1_len != len(glb_raw):
        raise AssertionError("X.06 GLB chunk lengths do not sum to total byte length")

    glb_verts = parsed_glb["vertices"]
    glb_tris = parsed_glb["triangles"]
    glb_hom = assert_closed_orientable_genus(len(glb_verts), glb_tris, expected_genus_g=exp_genus, label="X.06 GLB")
    if glb_hom["betti_q"] != exp_betti:
        raise AssertionError(f"X.06 GLB Betti numbers {glb_hom['betti_q']} != manifest {exp_betti}")
    cycles_info = verify_x06_toroidal_1_cycles(glb_hom, label="X.06 GLB")
    wall_audit = audit_x06_wall_normals_and_void_geometry(glb_verts, glb_tris, outer_mm, inner_mm, label="X.06 GLB")
    glb_vol = signed_mesh_volume(glb_verts, glb_tris)
    if (
        abs(wall_audit["analytical_void_subtracted_volume_mm3"] - exp_vol) > 1e-2
        or abs(glb_vol - exp_vol) > 1e-2
        or abs(wall_audit["open_area_porosity_phi"] - exp_phi) > 1e-6
    ):
        raise AssertionError(
            f"X.06 GLB void-subtraction mismatch: vol={glb_vol:.3f}, analytic={wall_audit['analytical_void_subtracted_volume_mm3']}, phi={wall_audit['open_area_porosity_phi']}"
        )

    # 2. Parse STEP Part-21 POLY_LOOP B-rep and verify genus-1 topology, vertex congruence, normals, and volume
    step_txt = (files_dir / "x06_artifact.step").read_text(encoding="utf-8")
    step_verts, step_tris, step_cp_count = parse_step_faceted_brep(step_txt)
    assert_closed_orientable_genus(len(step_verts), step_tris, expected_genus_g=exp_genus, label="X.06 STEP")
    _assert_vertex_congruence(glb_verts, step_verts, "X.06 STEP")
    step_topo = check_manifold_topology(step_verts, step_tris)
    step_vol = signed_mesh_volume(step_verts, step_tris)
    if (
        not step_topo["is_watertight"]
        or step_topo["vertices"] != exp["vertices"]
        or step_topo["edges"] != exp["edges"]
        or step_topo["faces"] != exp["faces"]
        or step_topo["euler_characteristic"] != exp["euler_characteristic"]
        or abs(step_vol - exp_vol) > 1e-2
    ):
        raise AssertionError(f"X.06 STEP topology/volume mismatch: topo={step_topo}, vol={step_vol:.4f}")
    audit_x06_wall_normals_and_void_geometry(step_verts, step_tris, outer_mm, inner_mm, label="X.06 STEP")

    # 3. Parse 3MF Core 1.2.3 archive and verify OPC entries, millimeter unit, identity transform, genus-1 topology, and volume
    tmf_raw = (files_dir / "x06_artifact.3mf").read_bytes()
    with zipfile.ZipFile(io.BytesIO(tmf_raw), "r") as zf:
        names = set(zf.namelist())
        for req_entry in ("[Content_Types].xml", "_rels/.rels", "3D/3dmodel.model"):
            if req_entry not in names:
                raise AssertionError(f"X.06 3MF archive missing required OPC entry {req_entry}")
        root = parse_3mf_model(zf.read("3D/3dmodel.model"), "x06_artifact.3mf")
    if root.attrib.get("unit") != "millimeter":
        raise AssertionError(f"X.06 3MF unit must be 'millimeter', got {root.attrib.get('unit')!r}")
    ns = {"m": NS_3MF_CORE}
    _verify_x06_3mf_identity_build_transform(root, ns)

    tmf_verts: list[Vec3] = []
    for v_el in root.findall("m:resources/m:object/m:mesh/m:vertices/m:vertex", ns):
        try:
            vx = float(v_el.attrib["x"])
            vy = float(v_el.attrib["y"])
            vz = float(v_el.attrib["z"])
        except (KeyError, ValueError) as exc:
            raise AssertionError(f"Invalid X.06 3MF vertex attribute: {exc}") from exc
        if not (math.isfinite(vx) and math.isfinite(vy) and math.isfinite(vz)):
            raise AssertionError("Non-finite X.06 3MF vertex coordinate")
        tmf_verts.append((vx, vy, vz))

    nv_tmf = len(tmf_verts)
    tmf_tris: list[Tri] = []
    for t_el in root.findall("m:resources/m:object/m:mesh/m:triangles/m:triangle", ns):
        try:
            i0 = int(t_el.attrib["v1"])
            i1 = int(t_el.attrib["v2"])
            i2 = int(t_el.attrib["v3"])
        except (KeyError, ValueError) as exc:
            raise AssertionError(f"Invalid X.06 3MF triangle index attribute: {exc}") from exc
        if not (0 <= i0 < nv_tmf and 0 <= i1 < nv_tmf and 0 <= i2 < nv_tmf):
            raise AssertionError(f"X.06 3MF triangle index ({i0}, {i1}, {i2}) out of bounds for {nv_tmf} vertices")
        tmf_tris.append((i0, i1, i2))

    assert_closed_orientable_genus(len(tmf_verts), tmf_tris, expected_genus_g=exp_genus, label="X.06 3MF")
    _assert_vertex_congruence(glb_verts, tmf_verts, "X.06 3MF")
    tmf_topo = check_manifold_topology(tmf_verts, tmf_tris)
    tmf_vol = signed_mesh_volume(tmf_verts, tmf_tris)
    if (
        not tmf_topo["is_watertight"]
        or tmf_topo["vertices"] != exp["vertices"]
        or tmf_topo["edges"] != exp["edges"]
        or tmf_topo["faces"] != exp["faces"]
        or tmf_topo["euler_characteristic"] != exp["euler_characteristic"]
        or abs(tmf_vol - exp_vol) > 1e-2
    ):
        raise AssertionError(f"X.06 3MF topology/volume mismatch: topo={tmf_topo}, vol={tmf_vol:.4f}")
    audit_x06_wall_normals_and_void_geometry(tmf_verts, tmf_tris, outer_mm, inner_mm, label="X.06 3MF")

    # 4. Deterministic negative controls:
    # (a) Non-orientable 16-vertex, 48-edge, 32-face Klein bottle (chi = 0, beta_F2 = [1, 2, 1], H_2(Z) = 0)
    klein_tris = build_klein_bottle_16_48_32()
    klein_hom = compute_simplicial_betti_and_orientability(16, klein_tris, label="Klein-bottle-control")
    if klein_hom["euler_characteristic"] != 0 or klein_hom["betti_f2"] != [1, 2, 1] or klein_hom["intrinsically_orientable"]:
        raise AssertionError(f"Klein bottle control unexpected invariants: {klein_hom}")
    try:
        assert_closed_orientable_genus(16, klein_tris, expected_genus_g=1, label="Klein-bottle-control")
    except AssertionError as exc:
        if "non-orientable" not in str(exc):
            raise AssertionError(f"Klein bottle control failed for unexpected reason: {exc}") from exc
    else:
        raise AssertionError("Non-orientable (16, 48, 32) Klein bottle was NOT rejected!")

    # (b) Pinched sphere S^2 v S^1 v S^1 with exact (16, 48, 32), paired half-edges, d_2^Z = 0, and beta = [1, 2, 1]
    pinch_v, pinch_tris = build_two_pinched_sphere_16_48_32()
    pinch_hom = compute_simplicial_betti_and_orientability(pinch_v, pinch_tris, label="Pinched-sphere-control")
    if (
        (pinch_v, pinch_hom["edges"], pinch_hom["faces"]) != (16, 48, 32)
        or pinch_hom["betti_f2"] != [1, 2, 1]
        or not pinch_hom["coherent_z_fundamental_2_cycle"]
    ):
        raise AssertionError(f"Pinched sphere S^2 v S^1 v S^1 control unexpected homology: {pinch_hom}")
    try:
        assert_closed_orientable_genus(pinch_v, pinch_tris, expected_genus_g=1, label="Pinched-sphere-control")
    except AssertionError as exc:
        if "multi-umbrella pinch" not in str(exc):
            raise AssertionError(f"Pinched sphere control failed for unexpected reason: {exc}") from exc
    else:
        raise AssertionError("Pinched non-manifold sphere S^2 v S^1 v S^1 (16, 48, 32) was NOT rejected!")

    # (c) Unpierced genus-0 box (chi = 2, g = 0, Betti = [1, 0, 1]) rejected against g = 1
    g0 = build_x01_geometry()
    try:
        assert_closed_orientable_genus(len(g0["vertices"]), g0["triangles"], expected_genus_g=1, label="Genus-0-box-control")
    except AssertionError as exc:
        if "expected genus g=1" not in str(exc):
            raise AssertionError(f"Genus-0 box control failed for unexpected reason: {exc}") from exc
    else:
        raise AssertionError("Genus-0 solid box (chi = 2) was NOT rejected by genus-1 verifier!")

    return {
        "glb_bytes": len(glb_raw),
        "glb_json_chunk_bytes": c0_len,
        "glb_bin_chunk_bytes": c1_len,
        "connected_components_beta0": 1,
        "rank_d1_f2": glb_hom["rank_d1_f2"],
        "rank_d2_f2": glb_hom["rank_d2_f2"],
        "betti_f2": glb_hom["betti_f2"],
        "betti_q": glb_hom["betti_q"],
        "coherent_z_fundamental_2_cycle": glb_hom["coherent_z_fundamental_2_cycle"],
        "topological_genus_g": glb_hom["topological_genus_g"],
        "h1_generator_cycles": cycles_info,
        "wall_normal_audit": wall_audit,
        "step_cartesian_points": step_cp_count,
        "step_vertex_points": step_topo["vertices"],
        "step_advanced_faces": step_topo["faces"],
        "step_signed_volume_mm3": round(step_vol, 3),
        "threemf_vertices": tmf_topo["vertices"],
        "threemf_faces": tmf_topo["faces"],
        "threemf_signed_volume_mm3": round(tmf_vol, 3),
        "klein_bottle_knockout": "REJECTED_AS_EXPECTED",
        "pinched_sphere_knockout": "REJECTED_AS_EXPECTED",
        "genus0_box_knockout": "REJECTED_AS_EXPECTED",
    }
