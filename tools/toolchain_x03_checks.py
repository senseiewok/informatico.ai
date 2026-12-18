#!/usr/bin/env python3
"""Cross-format byte-level GLB, STEP Part-21 POLY_LOOP, 3MF, DXF R2000 shoelace,
Heyman middle-third kern, and two-band radiative sky-cooling checks for Toolbox X.03.

Pure Python 3 standard-library runtime (zero third-party dependencies, zero network calls).
"""

from __future__ import annotations

import io
import math
import struct
import zipfile
from pathlib import Path
from typing import Any

from toolchain_x01_checks import (
    _assert_vertex_congruence,
    parse_step_faceted_brep,
    verify_strict_single_shell_2_manifold,
)

Vec3 = tuple[float, float, float]
Tri = tuple[int, int, int]
Pt2 = tuple[float, float]


def _require_finite_float(val: Any, name: str) -> float:
    """Reject booleans and non-finite numbers before numeric comparisons."""
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise AssertionError(f"X.03 parameter {name} must be a finite number, got {val!r}")
    fval = float(val)
    if not math.isfinite(fval):
        raise AssertionError(f"X.03 parameter {name} must be finite, got {val!r}")
    return fval


def _require_positive_int(val: Any, name: str) -> int:
    if isinstance(val, bool) or not isinstance(val, int) or val <= 0:
        raise AssertionError(f"X.03 parameter {name} must be a positive integer, got {val!r}")
    return val


def build_parametric_x03_arch(
    span_mm: float = 6000.0,
    rise_mm: float = 2000.0,
    thickness_mm: float = 400.0,
    width_mm: float = 600.0,
    n_voussoirs: int = 7,
) -> dict[str, Any]:
    """Recompute the N_v-voussoir parabolic hexahedral arch, shoelace volume, and extrados area."""
    span = _require_finite_float(span_mm, "span_mm")
    rise = _require_finite_float(rise_mm, "rise_mm")
    thickness = _require_finite_float(thickness_mm, "thickness_mm")
    width = _require_finite_float(width_mm, "width_mm")
    nv = _require_positive_int(n_voussoirs, "n_voussoirs")
    if not (span > 0.0 and rise > 0.0 and thickness > 0.0 and width > 0.0):
        raise AssertionError(
            f"X.03 arch dimensions must be strictly positive: L={span}, f={rise}, t={thickness}, b={width}"
        )

    half_b = 0.5 * width
    half_t = 0.5 * thickness

    def arch_z(x: float) -> float:
        u = 2.0 * x / span
        return rise * (1.0 - u * u)

    def arch_normal(x: float) -> Pt2:
        dz_dx = -8.0 * rise * x / (span * span)
        mag = math.hypot(dz_dx, 1.0)
        return (-dz_dx / mag, 1.0 / mag)

    stations = [-0.5 * span + i * (span / nv) for i in range(nv + 1)]
    vertices: list[Vec3] = []
    triangles: list[Tri] = []
    quad_areas_mm2: list[float] = []
    extrados_chords_mm: list[float] = []

    local_tris = (
        (0, 3, 2), (0, 2, 1),
        (4, 5, 6), (4, 6, 7),
        (0, 1, 5), (0, 5, 4),
        (1, 2, 6), (1, 6, 5),
        (2, 3, 7), (2, 7, 6),
        (3, 0, 4), (3, 4, 7),
    )

    for i in range(nv):
        x0, x1 = stations[i], stations[i + 1]
        z0, z1 = arch_z(x0), arch_z(x1)
        nx0, nz0 = arch_normal(x0)
        nx1, nz1 = arch_normal(x1)

        ix0, iz0 = x0 - half_t * nx0, z0 - half_t * nz0
        ox0, oz0 = x0 + half_t * nx0, z0 + half_t * nz0
        ix1, iz1 = x1 - half_t * nx1, z1 - half_t * nz1
        ox1, oz1 = x1 + half_t * nx1, z1 + half_t * nz1

        q_area = 0.5 * abs(
            (ix0 * iz1 - iz0 * ix1)
            + (ix1 * oz1 - iz1 * ox1)
            + (ox1 * oz0 - oz1 * ox0)
            + (ox0 * iz0 - oz0 * ix0)
        )
        quad_areas_mm2.append(q_area)
        extrados_chords_mm.append(math.hypot(ox1 - ox0, oz1 - oz0))

        base = len(vertices)
        vertices.extend(
            [
                (ix0, -half_b, iz0),
                (ox0, -half_b, oz0),
                (ox1, -half_b, oz1),
                (ix1, -half_b, iz1),
                (ix0, half_b, iz0),
                (ox0, half_b, oz0),
                (ox1, half_b, oz1),
                (ix1, half_b, iz1),
            ]
        )
        for a, b_i, c in local_tris:
            triangles.append((base + a, base + b_i, base + c))

    total_area_mm2 = sum(quad_areas_mm2)
    return {
        "vertices": vertices,
        "triangles": triangles,
        "stations_x_mm": stations,
        "stations_z_mm": [arch_z(x) for x in stations],
        "quad_areas_mm2": quad_areas_mm2,
        "total_elevation_area_mm2": total_area_mm2,
        "analytical_volume_mm3": total_area_mm2 * width,
        "extrados_area_m2": sum(extrados_chords_mm) * width * 1e-6,
    }


def verify_multi_voussoir_hexahedra(
    vertices: list[Vec3],
    triangles: list[Tri],
    expected_blocks: int,
    label: str,
) -> dict[str, Any]:
    """Partition mesh into connected components and verify each block is a closed (8, 18, 12, chi=2) 2-manifold."""
    from toolchain_uga import check_manifold_topology, signed_mesh_volume

    nv_expected = _require_positive_int(expected_blocks, "expected_blocks")
    if not vertices or not triangles:
        raise AssertionError(f"{label}: empty vertex or triangle list")
    v_total = len(vertices)
    for idx, pt in enumerate(vertices):
        if not (math.isfinite(pt[0]) and math.isfinite(pt[1]) and math.isfinite(pt[2])):
            raise AssertionError(f"{label}: vertex {idx} has non-finite coordinate {pt}")

    adj: list[set[int]] = [set() for _ in range(v_total)]
    vert_tris: list[list[int]] = [[] for _ in range(v_total)]
    for t_idx, (i0, i1, i2) in enumerate(triangles):
        if not (0 <= i0 < v_total and 0 <= i1 < v_total and 0 <= i2 < v_total):
            raise AssertionError(f"{label}: triangle {t_idx} index out of bounds for {v_total} vertices")
        if i0 == i1 or i1 == i2 or i2 == i0:
            raise AssertionError(f"{label}: degenerate triangle {t_idx}")
        adj[i0].update((i1, i2))
        adj[i1].update((i0, i2))
        adj[i2].update((i0, i1))
        vert_tris[i0].append(t_idx)
        vert_tris[i1].append(t_idx)
        vert_tris[i2].append(t_idx)

    for v_i in range(v_total):
        if not vert_tris[v_i]:
            raise AssertionError(f"{label}: isolated unreferenced vertex {v_i}")

    visited: set[int] = set()
    block_volumes: list[float] = []
    seen_tri_total = 0

    for start in range(v_total):
        if start in visited:
            continue
        comp_verts_idx: list[int] = []
        stack = [start]
        visited.add(start)
        while stack:
            cur = stack.pop()
            comp_verts_idx.append(cur)
            for nxt in adj[cur]:
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)
        comp_verts_idx.sort()
        remap = {old_i: new_i for new_i, old_i in enumerate(comp_verts_idx)}
        comp_tri_ids = sorted({t_i for old_i in comp_verts_idx for t_i in vert_tris[old_i]})
        local_verts = [vertices[old_i] for old_i in comp_verts_idx]
        local_tris = [
            (remap[triangles[t_i][0]], remap[triangles[t_i][1]], remap[triangles[t_i][2]])
            for t_i in comp_tri_ids
        ]
        block_id = len(block_volumes)
        verify_strict_single_shell_2_manifold(len(local_verts), local_tris, f"{label} block {block_id}")
        b_topo = check_manifold_topology(local_verts, local_tris)
        if (
            not b_topo["is_watertight"]
            or b_topo["vertices"] != 8
            or b_topo["edges"] != 18
            or b_topo["faces"] != 12
            or b_topo["euler_characteristic"] != 2
        ):
            raise AssertionError(
                f"{label} block {block_id}: expected closed hexahedron (V=8, E=18, F=12, chi=2), got {b_topo}"
            )
        b_vol = signed_mesh_volume(local_verts, local_tris)
        if not (math.isfinite(b_vol) and b_vol > 0.0):
            raise AssertionError(f"{label} block {block_id}: non-positive signed volume {b_vol}")
        block_volumes.append(b_vol)
        seen_tri_total += len(local_tris)

    if len(block_volumes) != nv_expected:
        raise AssertionError(
            f"{label}: expected {nv_expected} disconnected voussoir components, found {len(block_volumes)}"
        )
    if seen_tri_total != len(triangles):
        raise AssertionError(f"{label}: component triangle partition mismatch ({seen_tri_total} != {len(triangles)})")

    global_topo = check_manifold_topology(vertices, triangles)
    total_vol = sum(block_volumes)
    return {
        "component_count_beta0": len(block_volumes),
        "vertices": global_topo["vertices"],
        "edges": global_topo["edges"],
        "faces": global_topo["faces"],
        "euler_characteristic": global_topo["euler_characteristic"],
        "block_volumes_mm3": [round(v, 4) for v in block_volumes],
        "total_signed_volume_mm3": total_vol,
    }


def _verify_x03_3mf_identity_build_transform(root: Any, ns: dict[str, str]) -> None:
    objs = root.findall("m:resources/m:object", ns)
    items = root.findall("m:build/m:item", ns)
    if len(objs) != 1 or len(items) != 1:
        raise AssertionError(f"X.03 3MF expected 1 object and 1 build item, got {len(objs)} and {len(items)}")
    obj_id = objs[0].attrib.get("id")
    if items[0].attrib.get("objectid") != obj_id:
        raise AssertionError("X.03 3MF build item objectid does not match object id")
    tf_raw = items[0].attrib.get("transform")
    if tf_raw is not None:
        try:
            parts = [float(x) for x in tf_raw.split()]
        except ValueError as exc:
            raise AssertionError(f"X.03 3MF build item carries non-numeric transform: {tf_raw!r}") from exc
        ident = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0]
        if len(parts) != 12 or any(not math.isfinite(x) for x in parts) or any(
            abs(a - b) > 1e-6 for a, b in zip(parts, ident)
        ):
            raise AssertionError(f"X.03 3MF build item carries non-identity transform: {tf_raw!r}")


def _polygon_shoelace_area(loop: list[Pt2]) -> float:
    acc = 0.0
    n = len(loop)
    for i in range(n):
        x0, z0 = loop[i]
        x1, z1 = loop[(i + 1) % n]
        acc += x0 * z1 - z0 * x1
    return 0.5 * abs(acc)


def parse_and_audit_x03_dxf(
    dxf_text: str,
    span_mm: float = 6000.0,
    rise_mm: float = 2000.0,
    thickness_mm: float = 400.0,
    width_mm: float = 600.0,
    n_voussoirs: int = 7,
    expected_volume_mm3: float | None = None,
    tol_mm: float = 1e-3,
) -> dict[str, Any]:
    """Parse ASCII DXF group-code pairs, verify millimeter header, reconstruct 7 closed CUT quads,
    verify vertex congruence with parabolic voussoir stations, check shoelace area * width == 3D mesh volume,
    and verify 7 MOUNTAIN parabolic thrust chords.
    """
    span = _require_finite_float(span_mm, "span_mm")
    rise = _require_finite_float(rise_mm, "rise_mm")
    thickness = _require_finite_float(thickness_mm, "thickness_mm")
    width = _require_finite_float(width_mm, "width_mm")
    nv = _require_positive_int(n_voussoirs, "n_voussoirs")
    if not (span > 0.0 and rise > 0.0 and thickness > 0.0 and width > 0.0):
        raise AssertionError("X.03 DXF arch dimensions must be strictly positive")

    raw_lines = dxf_text.splitlines()
    if len(raw_lines) < 4 or len(raw_lines) % 2 != 0:
        raise AssertionError(f"X.03 DXF must consist of even group-code/value line pairs, got {len(raw_lines)} lines")

    pairs: list[tuple[int, str]] = []
    for idx in range(0, len(raw_lines), 2):
        try:
            code = int(raw_lines[idx].strip())
        except ValueError as exc:
            raise AssertionError(f"X.03 DXF non-integer group code at line {idx + 1}: {raw_lines[idx]!r}") from exc
        pairs.append((code, raw_lines[idx + 1].strip()))

    if pairs[-1] != (0, "EOF"):
        raise AssertionError("X.03 DXF missing terminal (0, 'EOF') marker")

    acadver: str | None = None
    insunits: int | None = None
    section: str | None = None
    awaiting_sec_name = False
    entities: list[dict[str, Any]] = []
    cur_ent: dict[str, Any] | None = None

    i = 0
    while i < len(pairs):
        code, val = pairs[i]
        if code == 999:
            i += 1
            continue
        if code == 0 and val == "SECTION":
            if cur_ent is not None:
                entities.append(cur_ent)
                cur_ent = None
            awaiting_sec_name = True
            i += 1
            continue
        if awaiting_sec_name:
            if code != 2:
                raise AssertionError(f"X.03 DXF expected group code 2 after SECTION, got ({code}, {val!r})")
            section = val
            awaiting_sec_name = False
            i += 1
            continue
        if code == 0 and val == "ENDSEC":
            if cur_ent is not None:
                entities.append(cur_ent)
                cur_ent = None
            section = None
            i += 1
            continue

        if section == "HEADER" and code == 9:
            if i + 1 >= len(pairs):
                raise AssertionError(f"X.03 DXF truncated HEADER variable {val}")
            v_code, v_val = pairs[i + 1]
            if val == "$ACADVER" and v_code == 1:
                acadver = v_val
            elif val == "$INSUNITS" and v_code == 70:
                try:
                    insunits = int(v_val)
                except ValueError as exc:
                    raise AssertionError(f"X.03 DXF non-integer $INSUNITS: {v_val!r}") from exc
            i += 2
            continue

        if section == "ENTITIES":
            if code == 0:
                if cur_ent is not None:
                    entities.append(cur_ent)
                cur_ent = None if val == "EOF" else {"type": val}
            elif cur_ent is not None:
                cur_ent.setdefault("fields", []).append((code, val))
        i += 1

    if section is not None or awaiting_sec_name:
        raise AssertionError(f"X.03 DXF unclosed SECTION {section!r} before EOF")
    if acadver not in ("AC1015",):
        raise AssertionError(f"X.03 DXF expected R2000 $ACADVER 'AC1015', got {acadver!r}")
    if insunits != 4:
        raise AssertionError(f"X.03 DXF expected millimeter $INSUNITS = 4, got {insunits!r}")

    cut_segs: list[tuple[Pt2, Pt2]] = []
    mountain_segs: list[tuple[Pt2, Pt2]] = []

    for ent in entities:
        if ent["type"] != "LINE":
            raise AssertionError(f"X.03 DXF unexpected non-LINE entity {ent['type']!r} in ENTITIES")
        fmap: dict[int, str] = {c: v for c, v in ent.get("fields", [])}
        layer = fmap.get(8, "")
        try:
            x0 = float(fmap[10])
            z0 = float(fmap[20])
            y_plane0 = float(fmap.get(30, "0.0"))
            x1 = float(fmap[11])
            z1 = float(fmap[21])
            y_plane1 = float(fmap.get(31, "0.0"))
        except (KeyError, ValueError) as exc:
            raise AssertionError(f"X.03 DXF malformed LINE coordinates: {fmap}") from exc
        if not all(math.isfinite(c) for c in (x0, z0, y_plane0, x1, z1, y_plane1)):
            raise AssertionError("X.03 DXF non-finite LINE coordinate")
        if abs(y_plane0) > 1e-5 or abs(y_plane1) > 1e-5:
            raise AssertionError(f"X.03 DXF elevation LINE must lie in plane 30/31 == 0.0, got ({y_plane0}, {y_plane1})")
        if math.hypot(x1 - x0, z1 - z0) <= 1e-6:
            raise AssertionError(f"X.03 DXF zero-length LINE on layer {layer!r}")
        if layer == "CUT":
            cut_segs.append(((x0, z0), (x1, z1)))
        elif layer == "MOUNTAIN":
            mountain_segs.append(((x0, z0), (x1, z1)))
        else:
            raise AssertionError(f"X.03 DXF LINE on unexpected layer {layer!r}")

    if len(cut_segs) != 4 * nv:
        raise AssertionError(f"X.03 DXF expected {4 * nv} CUT segments ({nv} quads), found {len(cut_segs)}")
    if len(mountain_segs) != nv:
        raise AssertionError(f"X.03 DXF expected {nv} MOUNTAIN thrust-line segments, found {len(mountain_segs)}")

    def arch_z(x: float) -> float:
        u = 2.0 * x / span
        return rise * (1.0 - u * u)

    def arch_normal(x: float) -> Pt2:
        dz_dx = -8.0 * rise * x / (span * span)
        mag = math.hypot(dz_dx, 1.0)
        return (-dz_dx / mag, 1.0 / mag)

    half_t = 0.5 * thickness
    expected_stations = [-0.5 * span + k * (span / nv) for k in range(nv + 1)]

    # Reconstruct each 4-segment CUT group into a closed 4-vertex cycle, verify parabolic corners, and sum shoelace area
    quad_areas: list[float] = []
    for q_idx in range(nv):
        segs4 = cut_segs[4 * q_idx : 4 * (q_idx + 1)]
        nodes: list[Pt2] = []

        def _node_id(pt: Pt2) -> int:
            for n_i, ex in enumerate(nodes):
                if math.hypot(pt[0] - ex[0], pt[1] - ex[1]) <= tol_mm:
                    return n_i
            nodes.append(pt)
            return len(nodes) - 1

        adj_q: dict[int, list[int]] = {}
        edges_q: set[tuple[int, int]] = set()
        for p_a, p_b in segs4:
            u = _node_id(p_a)
            v = _node_id(p_b)
            if u == v:
                raise AssertionError(f"X.03 DXF CUT quad {q_idx} has collapsed segment")
            ek = (min(u, v), max(u, v))
            if ek in edges_q:
                raise AssertionError(f"X.03 DXF CUT quad {q_idx} has duplicate edge")
            edges_q.add(ek)
            adj_q.setdefault(u, []).append(v)
            adj_q.setdefault(v, []).append(u)

        if len(nodes) != 4 or any(len(nbrs) != 2 for nbrs in adj_q.values()):
            raise AssertionError(
                f"X.03 DXF CUT quad {q_idx} is not a closed 4-vertex cycle (unique_nodes={len(nodes)})"
            )
        cycle = [0, adj_q[0][0]]
        while len(cycle) < 4:
            prev_n, cur_n = cycle[-2], cycle[-1]
            nxts = [w for w in adj_q[cur_n] if w != prev_n]
            if not nxts or nxts[0] in cycle:
                raise AssertionError(f"X.03 DXF CUT quad {q_idx} failed single-cycle traversal")
            cycle.append(nxts[0])
        if 0 not in adj_q[cycle[-1]]:
            raise AssertionError(f"X.03 DXF CUT quad {q_idx} does not close back to start vertex")

        sx0, sx1 = expected_stations[q_idx], expected_stations[q_idx + 1]
        sz0, sz1 = arch_z(sx0), arch_z(sx1)
        nx0, nz0 = arch_normal(sx0)
        nx1, nz1 = arch_normal(sx1)
        expected_corners = (
            (sx0 - half_t * nx0, sz0 - half_t * nz0),
            (sx0 + half_t * nx0, sz0 + half_t * nz0),
            (sx1 + half_t * nx1, sz1 + half_t * nz1),
            (sx1 - half_t * nx1, sz1 - half_t * nz1),
        )
        matched_node_ids: set[int] = set()
        for ec in expected_corners:
            for n_i, nd in enumerate(nodes):
                if math.hypot(nd[0] - ec[0], nd[1] - ec[1]) <= tol_mm:
                    matched_node_ids.add(n_i)
                    break
        if len(matched_node_ids) != 4:
            raise AssertionError(
                f"X.03 DXF CUT quad {q_idx} vertices {nodes} do not match parabolic voussoir corners"
            )

        loop_pts = [nodes[c_i] for c_i in cycle]
        q_area = _polygon_shoelace_area(loop_pts)
        if q_area <= 0.0:
            raise AssertionError(f"X.03 DXF CUT quad {q_idx} has zero shoelace area")
        quad_areas.append(q_area)

    # Verify MOUNTAIN chords sit on the parabolic centerline z(x) = f * (1 - (2x/L)^2) across the N_v + 1 stations
    for m_idx, (p_a, p_b) in enumerate(mountain_segs):
        xa, za = (p_a, p_b)[0] if p_a[0] <= p_b[0] else (p_b, p_a)[0]
        xb, zb = (p_a, p_b)[1] if p_a[0] <= p_b[0] else (p_b, p_a)[1]
        exp_xa = expected_stations[m_idx]
        exp_xb = expected_stations[m_idx + 1]
        if (
            abs(xa - exp_xa) > tol_mm
            or abs(xb - exp_xb) > tol_mm
            or abs(za - arch_z(exp_xa)) > tol_mm
            or abs(zb - arch_z(exp_xb)) > tol_mm
        ):
            raise AssertionError(
                f"X.03 DXF MOUNTAIN chord {m_idx} ({xa:.3f},{za:.3f})->({xb:.3f},{zb:.3f}) "
                f"deviates from parabolic stations ({exp_xa:.3f},{arch_z(exp_xa):.3f})->({exp_xb:.3f},{arch_z(exp_xb):.3f})"
            )

    dxf_area_mm2 = sum(quad_areas)
    dxf_extruded_vol_mm3 = dxf_area_mm2 * width
    if expected_volume_mm3 is not None:
        exp_v = _require_finite_float(expected_volume_mm3, "expected_volume_mm3")
        rel_err = abs(dxf_extruded_vol_mm3 - exp_v) / max(abs(exp_v), 1e-9)
        if rel_err > 1e-4:
            raise AssertionError(
                f"X.03 DXF shoelace extruded volume {dxf_extruded_vol_mm3:.4f} mm^3 disagrees with "
                f"3D volume {exp_v:.4f} mm^3 (rel_err={rel_err:.6e} > 1e-4)"
            )

    return {
        "dxf_acadver": acadver,
        "dxf_insunits": insunits,
        "dxf_cut_segments": len(cut_segs),
        "dxf_closed_quads": len(quad_areas),
        "dxf_mountain_chords": len(mountain_segs),
        "dxf_shoelace_area_mm2": round(dxf_area_mm2, 4),
        "dxf_extruded_volume_mm3": round(dxf_extruded_vol_mm3, 4),
    }


def audit_x03_equilibrium_and_sky_cooling(
    span_mm: float = 6000.0,
    rise_mm: float = 2000.0,
    radial_thickness_mm: float = 400.0,
    operating_eccentricity_mm: float = 18.0,
    uniform_load_kn_m: float = 12.0,
    expected_thrust_kn: float | None = None,
    ambient_t_k: float = 303.15,
    q_solar_w_m2: float = 890.0,
    r_solar: float = 0.96,
    eps_win: float = 0.95,
    eps_out: float = 0.90,
    eps_atm_win: float = 0.25,
    eps_atm_out: float = 0.92,
    h_c_w_m2_k: float = 8.3,
    min_q_net_w_m2: float = 80.0,
    max_delta_t_c: float = -4.5,
) -> dict[str, float]:
    """Verify parabolic horizontal thrust H = q L^2 / (8 f), Heyman |e| <= t/6, and 2-band sky-cooling bounds."""
    from toolchain_uga import compute_x03_sky_cooling_envelope

    span = _require_finite_float(span_mm, "span_mm")
    rise = _require_finite_float(rise_mm, "rise_mm")
    t_mm = _require_finite_float(radial_thickness_mm, "radial_thickness_mm")
    ecc_mm = _require_finite_float(operating_eccentricity_mm, "operating_eccentricity_mm")
    q_kn_m = _require_finite_float(uniform_load_kn_m, "uniform_load_kn_m")
    t_amb = _require_finite_float(ambient_t_k, "ambient_t_k")
    q_sol = _require_finite_float(q_solar_w_m2, "q_solar_w_m2")
    r_sol = _require_finite_float(r_solar, "r_solar")
    e_win = _require_finite_float(eps_win, "eps_win")
    e_out = _require_finite_float(eps_out, "eps_out")
    ea_win = _require_finite_float(eps_atm_win, "eps_atm_win")
    ea_out = _require_finite_float(eps_atm_out, "eps_atm_out")
    h_c = _require_finite_float(h_c_w_m2_k, "h_c_w_m2_k")
    min_q = _require_finite_float(min_q_net_w_m2, "min_q_net_w_m2")
    max_dt = _require_finite_float(max_delta_t_c, "max_delta_t_c")

    if not (span > 0.0 and rise > 0.0 and t_mm > 0.0 and q_kn_m > 0.0):
        raise AssertionError("X.03 span, rise, thickness, and uniform load must be strictly positive")
    if not (
        q_sol >= 0.0
        and 0.0 <= r_sol <= 1.0
        and 0.0 < e_win <= 1.0
        and 0.0 <= e_out <= 1.0
        and 0.0 <= ea_win <= 1.0
        and 0.0 <= ea_out <= 1.0
        and h_c > 0.0
        and t_amb > 0.0
    ):
        raise AssertionError("X.03 radiative/convective parameters out of physical bounds")

    span_m = span * 1e-3
    rise_m = rise * 1e-3
    h_computed_kn = q_kn_m * (span_m * span_m) / (8.0 * rise_m)
    if expected_thrust_kn is not None:
        h_exp = _require_finite_float(expected_thrust_kn, "expected_thrust_kn")
        if abs(h_computed_kn - h_exp) > 1e-6:
            raise AssertionError(
                f"X.03 horizontal thrust mismatch: formula q*L^2/(8*f) = {h_computed_kn:.6f} kN != {h_exp:.6f} kN"
            )

    kern_mm = t_mm / 6.0
    if abs(ecc_mm) > kern_mm + 1e-9:
        raise AssertionError(
            f"X.03 Heyman middle-third kern breach: |e| = {abs(ecc_mm):.3f} mm > t/6 = {kern_mm:.3f} mm"
        )

    sky = compute_x03_sky_cooling_envelope(
        ambient_t_k=t_amb,
        q_solar_w_m2=q_sol,
        r_solar=r_sol,
        eps_win=e_win,
        eps_out=e_out,
        eps_atm_win=ea_win,
        eps_atm_out=ea_out,
        h_c_w_m2_k=h_c,
    )
    if sky["q_net_at_ambient_W_m2"] < min_q:
        raise AssertionError(
            f"X.03 sky-cooling flux {sky['q_net_at_ambient_W_m2']:.2f} W/m^2 < {min_q:.2f} W/m^2 floor"
        )
    if sky["sub_ambient_delta_T_C"] > max_dt:
        raise AssertionError(
            f"X.03 sub-ambient equilibrium drop {sky['sub_ambient_delta_T_C']:.2f} C > {max_dt:.2f} C ceiling"
        )

    return {
        "horizontal_thrust_kN": round(h_computed_kn, 6),
        "heyman_kern_limit_mm": round(kern_mm, 4),
        "operating_eccentricity_mm": round(abs(ecc_mm), 4),
        "q_net_at_ambient_W_m2": round(sky["q_net_at_ambient_W_m2"], 4),
        "sub_ambient_delta_T_C": round(sky["sub_ambient_delta_T_C"], 4),
    }


def run_x03_vault_checks(files_dir: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    """Verify X.03 7-voussoir GLB, Part-21 STEP, 3MF, and DXF shoelace parity + equilibrium/sky-cooling knockouts."""
    from toolchain_uga import NS_3MF_CORE, parse_3mf_model, parse_glb

    params = manifest.get("parameters", {})
    exp = manifest["expected_geometry"]

    nv = _require_positive_int(params.get("voussoir_count"), "voussoir_count")
    span_mm = _require_finite_float(params.get("span_mm"), "span_mm")
    rise_mm = _require_finite_float(params.get("rise_mm"), "rise_mm")
    t_mm = _require_finite_float(params.get("radial_thickness_mm"), "radial_thickness_mm")
    b_mm = _require_finite_float(params.get("width_mm"), "width_mm")
    h_kn = _require_finite_float(params.get("horizontal_thrust_kN"), "horizontal_thrust_kN")
    ecc_mm = _require_finite_float(params.get("operating_eccentricity_mm"), "operating_eccentricity_mm")
    r_sol = _require_finite_float(params.get("solar_reflectance_R"), "solar_reflectance_R")
    eps_w = _require_finite_float(params.get("emissivity_8_13um"), "emissivity_8_13um")
    t_amb = _require_finite_float(params.get("ambient_T_K"), "ambient_T_K")

    ref_arch = build_parametric_x03_arch(
        span_mm=span_mm,
        rise_mm=rise_mm,
        thickness_mm=t_mm,
        width_mm=b_mm,
        n_voussoirs=nv,
    )
    exp_vol = _require_finite_float(exp.get("analytical_volume"), "analytical_volume")
    if abs(ref_arch["analytical_volume_mm3"] - exp_vol) > 1e-2:
        raise AssertionError(
            f"X.03 analytical arch volume {ref_arch['analytical_volume_mm3']:.4f} disagrees with manifest {exp_vol:.4f}"
        )

    # 1. GLB chunk arithmetic and 7-block closed hexahedral 2-manifold check
    glb_raw = (files_dir / "x03_artifact.glb").read_bytes()
    parsed_glb = parse_glb(glb_raw)
    c0_len, _ = struct.unpack_from("<2I", glb_raw, 12)
    c1_len, _ = struct.unpack_from("<2I", glb_raw, 20 + c0_len)
    if 20 + c0_len + 8 + c1_len != len(glb_raw):
        raise AssertionError("X.03 GLB chunk lengths do not sum to total byte length")

    glb_verts = parsed_glb["vertices"]
    glb_tris = parsed_glb["triangles"]
    _assert_vertex_congruence(ref_arch["vertices"], glb_verts, "X.03 GLB vs parametric arch", tol=1e-2)
    glb_blocks = verify_multi_voussoir_hexahedra(glb_verts, glb_tris, nv, "X.03 GLB")
    if (
        glb_blocks["vertices"] != exp["vertices"]
        or glb_blocks["edges"] != exp["edges"]
        or glb_blocks["faces"] != exp["faces"]
        or glb_blocks["euler_characteristic"] != 2 * nv
        or abs(glb_blocks["total_signed_volume_mm3"] - exp_vol) / exp_vol > 1e-6
    ):
        raise AssertionError(f"X.03 GLB topology/volume mismatch: {glb_blocks}")

    # 2. STEP Part-21 faceted POLY_LOOP B-rep sketch check
    step_txt = (files_dir / "x03_artifact.step").read_text(encoding="utf-8")
    step_verts, step_tris, step_cp_count = parse_step_faceted_brep(step_txt)
    _assert_vertex_congruence(glb_verts, step_verts, "X.03 STEP", tol=1e-2)
    step_blocks = verify_multi_voussoir_hexahedra(step_verts, step_tris, nv, "X.03 STEP")
    if abs(step_blocks["total_signed_volume_mm3"] - exp_vol) / exp_vol > 1e-6:
        raise AssertionError("X.03 STEP signed volume disagrees with analytical arch volume")

    # 3. 3MF Core 1.2.3 archive check (OPC entries, millimeter units, identity transform, 7-block congruence)
    tmf_raw = (files_dir / "x03_artifact.3mf").read_bytes()
    with zipfile.ZipFile(io.BytesIO(tmf_raw), "r") as zf:
        names = set(zf.namelist())
        for req_entry in ("[Content_Types].xml", "_rels/.rels", "3D/3dmodel.model"):
            if req_entry not in names:
                raise AssertionError(f"X.03 3MF archive missing required OPC entry {req_entry}")
        root = parse_3mf_model(zf.read("3D/3dmodel.model"), "x03_artifact.3mf")
    if root.attrib.get("unit") != "millimeter":
        raise AssertionError(f"X.03 3MF unit must be 'millimeter', got {root.attrib.get('unit')!r}")
    ns = {"m": NS_3MF_CORE}
    _verify_x03_3mf_identity_build_transform(root, ns)

    tmf_verts: list[Vec3] = []
    for v_el in root.findall("m:resources/m:object/m:mesh/m:vertices/m:vertex", ns):
        try:
            vx = float(v_el.attrib["x"])
            vy = float(v_el.attrib["y"])
            vz = float(v_el.attrib["z"])
        except (KeyError, ValueError) as exc:
            raise AssertionError(f"Invalid X.03 3MF vertex attribute: {exc}") from exc
        if not (math.isfinite(vx) and math.isfinite(vy) and math.isfinite(vz)):
            raise AssertionError("Non-finite X.03 3MF vertex coordinate")
        tmf_verts.append((vx, vy, vz))

    nv_tmf = len(tmf_verts)
    tmf_tris: list[Tri] = []
    for t_el in root.findall("m:resources/m:object/m:mesh/m:triangles/m:triangle", ns):
        try:
            i0 = int(t_el.attrib["v1"])
            i1 = int(t_el.attrib["v2"])
            i2 = int(t_el.attrib["v3"])
        except (KeyError, ValueError) as exc:
            raise AssertionError(f"Invalid X.03 3MF triangle index attribute: {exc}") from exc
        if not (0 <= i0 < nv_tmf and 0 <= i1 < nv_tmf and 0 <= i2 < nv_tmf):
            raise AssertionError(f"X.03 3MF triangle index ({i0}, {i1}, {i2}) out of bounds for {nv_tmf} vertices")
        tmf_tris.append((i0, i1, i2))

    _assert_vertex_congruence(glb_verts, tmf_verts, "X.03 3MF", tol=1e-2)
    tmf_blocks = verify_multi_voussoir_hexahedra(tmf_verts, tmf_tris, nv, "X.03 3MF")
    if abs(tmf_blocks["total_signed_volume_mm3"] - exp_vol) / exp_vol > 1e-6:
        raise AssertionError("X.03 3MF signed volume disagrees with analytical arch volume")

    # 4. DXF R2000 elevation template check (28 CUT segments -> 7 closed quads, shoelace * width == 3D volume, 7 MOUNTAIN chords)
    dxf_txt = (files_dir / "x03_artifact.dxf").read_text(encoding="utf-8")
    dxf_audit = parse_and_audit_x03_dxf(
        dxf_txt,
        span_mm=span_mm,
        rise_mm=rise_mm,
        thickness_mm=t_mm,
        width_mm=b_mm,
        n_voussoirs=nv,
        expected_volume_mm3=glb_blocks["total_signed_volume_mm3"],
    )

    # 5. Equilibrium & sky-cooling audit + derived manifest telemetry checks + in-process negative controls
    eq_sky = audit_x03_equilibrium_and_sky_cooling(
        span_mm=span_mm,
        rise_mm=rise_mm,
        radial_thickness_mm=t_mm,
        operating_eccentricity_mm=ecc_mm,
        uniform_load_kn_m=12.0,
        expected_thrust_kn=h_kn,
        ambient_t_k=t_amb,
        q_solar_w_m2=890.0,
        r_solar=r_sol,
        eps_win=eps_w,
    )

    m_kern = _require_finite_float(params.get("heyman_kern_limit_mm"), "heyman_kern_limit_mm")
    m_ext_area = _require_finite_float(params.get("extrados_area_m2"), "extrados_area_m2")
    m_q_net = _require_finite_float(params.get("sky_cooling_q_net_W_m2"), "sky_cooling_q_net_W_m2")
    m_dt = _require_finite_float(params.get("sub_ambient_delta_T_C"), "sub_ambient_delta_T_C")
    m_bay_w = _require_finite_float(params.get("bay_passive_cooling_W"), "bay_passive_cooling_W")
    expected_bay_w = eq_sky["q_net_at_ambient_W_m2"] * ref_arch["extrados_area_m2"]
    if (
        abs(m_kern - eq_sky["heyman_kern_limit_mm"]) > 1e-2
        or abs(m_ext_area - ref_arch["extrados_area_m2"]) > 1e-3
        or abs(m_q_net - eq_sky["q_net_at_ambient_W_m2"]) > 1e-2
        or abs(m_dt - eq_sky["sub_ambient_delta_T_C"]) > 1e-2
        or abs(m_bay_w - expected_bay_w) > 0.2
    ):
        raise AssertionError(
            "X.03 manifest derived parameters disagree with recomputed arch/sky-cooling telemetry"
        )

    # Negative control A: browser knockout eccentricity |e| = 95.0 mm > t/6 = 66.67 mm
    try:
        audit_x03_equilibrium_and_sky_cooling(
            span_mm=span_mm,
            rise_mm=rise_mm,
            radial_thickness_mm=t_mm,
            operating_eccentricity_mm=95.0,
        )
    except AssertionError as exc:
        if "Heyman middle-third kern breach" not in str(exc):
            raise AssertionError(f"X.03 kern knockout failed for unexpected reason: {exc}") from exc
    else:
        raise AssertionError("X.03 kern knockout (|e| = 95.0 mm > 66.67 mm) was NOT rejected")

    # Negative control B: high convective loss h_c = 28.0 W/(m^2*K) passes q_net(T_a) >= 80 W/m^2 but fails Delta_T_eq <= -4.5 C
    try:
        audit_x03_equilibrium_and_sky_cooling(
            span_mm=span_mm,
            rise_mm=rise_mm,
            radial_thickness_mm=t_mm,
            operating_eccentricity_mm=ecc_mm,
            h_c_w_m2_k=28.0,
        )
    except AssertionError as exc:
        if "sub-ambient equilibrium drop" not in str(exc):
            raise AssertionError(f"X.03 marginal convective knockout failed for unexpected reason: {exc}") from exc
    else:
        raise AssertionError("X.03 marginal convective knockout (h_c = 28.0 W/(m^2*K)) was NOT rejected")

    return {
        "glb_bytes": len(glb_raw),
        "glb_json_chunk_bytes": c0_len,
        "glb_bin_chunk_bytes": c1_len,
        "connected_components_beta0": glb_blocks["component_count_beta0"],
        "block_volumes_mm3": glb_blocks["block_volumes_mm3"],
        "glb_signed_volume_mm3": round(glb_blocks["total_signed_volume_mm3"], 4),
        "step_cartesian_points": step_cp_count,
        "step_vertex_points": step_blocks["vertices"],
        "step_advanced_faces": step_blocks["faces"],
        "step_signed_volume_mm3": round(step_blocks["total_signed_volume_mm3"], 4),
        "threemf_vertices": tmf_blocks["vertices"],
        "threemf_faces": tmf_blocks["faces"],
        "threemf_signed_volume_mm3": round(tmf_blocks["total_signed_volume_mm3"], 4),
        "dxf_cut_segments": dxf_audit["dxf_cut_segments"],
        "dxf_closed_quads": dxf_audit["dxf_closed_quads"],
        "dxf_mountain_chords": dxf_audit["dxf_mountain_chords"],
        "dxf_shoelace_area_mm2": dxf_audit["dxf_shoelace_area_mm2"],
        "dxf_extruded_volume_mm3": dxf_audit["dxf_extruded_volume_mm3"],
        "extrados_area_m2": round(ref_arch["extrados_area_m2"], 4),
        "horizontal_thrust_kN": eq_sky["horizontal_thrust_kN"],
        "heyman_kern_limit_mm": eq_sky["heyman_kern_limit_mm"],
        "q_net_at_ambient_W_m2": eq_sky["q_net_at_ambient_W_m2"],
        "sub_ambient_delta_T_C": eq_sky["sub_ambient_delta_T_C"],
    }
