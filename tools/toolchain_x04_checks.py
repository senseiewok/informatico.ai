#!/usr/bin/env python3
"""Cross-format byte-level GLB, 3MF, and R2000 DXF origami crease checks for Toolbox X.04.

Independently verifies:
  1. Clean-room ASCII DXF (AC1015, $INSUNITS=4 mm) layer table (CUT/MOUNTAIN/VALLEY with
     CONTINUOUS/DASHED/DASHDOT linetypes), planar Z=0 LINE-only entities, closed 8-edge CUT
     perimeter loop, and 4 interior crease lines.
  2. Interior degree-4 crease vertex geometry from parsed DXF coordinates: sector angles
     (78 deg / 102 deg), Kawasaki-Justin alternating sum (|sum (-1)^(i-1) alpha_i| <= 1e-2 deg),
     Maekawa crease parity (|M - V| == 2), plus an in-memory perturbed-angle negative control.
  3. 3MF Core 1.2.3 millimeter mesh (single <object>, matching <build><item> without transform,
     finite coordinates), watertightness, vertex congruence with GLB, and independent signed
     +Z-facing Cavalieri projected-area volume check (Area_xy * h = 24,000.0 * 6.0 = 144,000.0 mm^3).
"""

from __future__ import annotations

import io
import math
import zipfile
from pathlib import Path
from typing import Any
import xml.etree.ElementTree as ET

from toolchain_x01_checks import (
    _assert_vertex_congruence,
    verify_strict_single_shell_2_manifold,
)

Vec3 = tuple[float, float, float]
Tri = tuple[int, int, int]
DxfLine = tuple[str, float, float, float, float]

NS_3MF_CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"


def parse_dxf_header_and_lines(dxf_text: str) -> dict[str, Any]:
    """Parse ASCII DXF group-code pairs for HEADER, LAYER table, and planar Z=0 LINE entities."""
    raw_lines = dxf_text.splitlines()
    if len(raw_lines) < 10 or len(raw_lines) % 2 != 0:
        raise AssertionError(f"x04 DXF has malformed odd/short group-code line count ({len(raw_lines)})")

    pairs: list[tuple[str, str]] = []
    for idx in range(0, len(raw_lines), 2):
        pairs.append((raw_lines[idx].strip(), raw_lines[idx + 1].strip()))

    if pairs[-1] != ("0", "EOF"):
        raise AssertionError("x04 DXF missing terminating (0, EOF) marker")

    acadver: str | None = None
    insunits: int | None = None
    layers: dict[str, dict[str, Any]] = {}
    lines: list[DxfLine] = []

    section: str | None = None
    in_layer_table = False
    cur_layer: dict[str, Any] | None = None
    cur_line: dict[str, Any] | None = None

    i = 0
    n = len(pairs)
    while i < n:
        code, val = pairs[i]
        if code == "0" and val == "SECTION":
            if i + 1 >= n or pairs[i + 1][0] != "2":
                raise AssertionError("x04 DXF SECTION missing group-code 2 name")
            section = pairs[i + 1][1]
            in_layer_table = False
            cur_layer = None
            cur_line = None
            i += 2
            continue
        if code == "0" and val == "ENDSEC":
            if cur_layer is not None and "name" in cur_layer:
                layers[cur_layer["name"]] = cur_layer
                cur_layer = None
            if cur_line is not None:
                lines.append(_finalize_dxf_line(cur_line))
                cur_line = None
            section = None
            in_layer_table = False
            i += 1
            continue

        if section == "HEADER":
            if code == "9" and val == "$ACADVER" and i + 1 < n and pairs[i + 1][0] == "1":
                acadver = pairs[i + 1][1]
                i += 2
                continue
            if code == "9" and val == "$INSUNITS" and i + 1 < n and pairs[i + 1][0] == "70":
                try:
                    insunits = int(pairs[i + 1][1])
                except ValueError as exc:
                    raise AssertionError(f"x04 DXF invalid $INSUNITS value: {pairs[i + 1][1]!r}") from exc
                i += 2
                continue

        elif section == "TABLES":
            if code == "0" and val == "TABLE" and i + 1 < n and pairs[i + 1] == ("2", "LAYER"):
                in_layer_table = True
                i += 2
                continue
            if code == "0" and val == "ENDTAB":
                if cur_layer is not None and "name" in cur_layer:
                    layers[cur_layer["name"]] = cur_layer
                    cur_layer = None
                in_layer_table = False
                i += 1
                continue
            if in_layer_table:
                if code == "0" and val == "LAYER":
                    if cur_layer is not None and "name" in cur_layer:
                        layers[cur_layer["name"]] = cur_layer
                    cur_layer = {}
                elif cur_layer is not None:
                    if code == "2":
                        cur_layer["name"] = val
                    elif code == "6":
                        cur_layer["linetype"] = val
                    elif code == "62":
                        try:
                            cur_layer["aci_color"] = int(val)
                        except ValueError as exc:
                            raise AssertionError(f"x04 DXF invalid layer ACI color: {val!r}") from exc

        elif section == "ENTITIES":
            if code == "0":
                if cur_line is not None:
                    lines.append(_finalize_dxf_line(cur_line))
                    cur_line = None
                if val == "LINE":
                    cur_line = {}
                else:
                    raise AssertionError(f"x04 DXF unexpected non-LINE entity {val!r} in ENTITIES")
            elif cur_line is not None:
                if code == "8":
                    cur_line["layer"] = val
                elif code in ("10", "20", "30", "11", "21", "31"):
                    try:
                        fval = float(val)
                    except ValueError as exc:
                        raise AssertionError(f"x04 DXF non-numeric LINE coordinate {code}={val!r}") from exc
                    if not math.isfinite(fval):
                        raise AssertionError(f"x04 DXF non-finite LINE coordinate {code}={val!r}")
                    cur_line[code] = fval

        i += 1

    return {
        "acadver": acadver,
        "insunits": insunits,
        "layers": layers,
        "lines": lines,
    }


def _finalize_dxf_line(entry: dict[str, Any]) -> DxfLine:
    for req in ("layer", "10", "20", "11", "21"):
        if req not in entry:
            raise AssertionError(f"x04 DXF LINE entity missing required group code {req!r}: {entry}")
    for z_code in ("30", "31"):
        if z_code in entry and not (math.isfinite(entry[z_code]) and abs(entry[z_code]) <= 1e-6):
            raise AssertionError(f"x04 DXF LINE entity has non-planar Z coordinate {z_code}={entry[z_code]!r}")
    return (
        str(entry["layer"]),
        float(entry["10"]),
        float(entry["20"]),
        float(entry["11"]),
        float(entry["21"]),
    )


def _audit_closed_cut_perimeter(cut_lines: list[DxfLine]) -> None:
    """Verify the 8 CUT lines form one closed, non-degenerate planar perimeter loop."""
    if len(cut_lines) != 8:
        raise AssertionError(f"x04 DXF CUT layer count {len(cut_lines)} != 8")
    adj: dict[tuple[float, float], list[tuple[float, float]]] = {}
    for _, x0, y0, x1, y1 in cut_lines:
        seg_len = math.hypot(x1 - x0, y1 - y0)
        if not (math.isfinite(seg_len) and seg_len > 1e-2):
            raise AssertionError(f"x04 DXF degenerate CUT line length={seg_len:.6f}")
        k0 = (round(x0, 3), round(y0, 3))
        k1 = (round(x1, 3), round(y1, 3))
        if k0 == k1:
            raise AssertionError(f"x04 DXF zero-span CUT line at {k0}")
        adj.setdefault(k0, []).append(k1)
        adj.setdefault(k1, []).append(k0)

    if len(adj) != 8 or any(len(nbrs) != 2 for nbrs in adj.values()):
        raise AssertionError(f"x04 DXF CUT perimeter is not a closed 8-vertex loop (vertices={len(adj)})")

    start = next(iter(adj))
    visited: set[tuple[float, float]] = set()
    stack = [start]
    while stack:
        cur = stack.pop()
        if cur in visited:
            continue
        visited.add(cur)
        stack.extend(adj[cur])
    if len(visited) != 8:
        raise AssertionError(f"x04 DXF CUT perimeter is disconnected (visited {len(visited)} of 8 vertices)")


def audit_miura_dxf_crease_pattern(
    lines: list[DxfLine],
    expected_gamma_deg: float = 78.0,
    tol_deg: float = 1e-2,
) -> dict[str, Any]:
    """Audit DXF CUT loop, crease line counts, interior degree-4 Kawasaki sum, and Maekawa parity."""
    counts = {"CUT": 0, "MOUNTAIN": 0, "VALLEY": 0}
    for layer, *_ in lines:
        if layer not in counts:
            raise AssertionError(f"x04 DXF unexpected layer {layer!r}")
        counts[layer] += 1

    cut_lines = [ln for ln in lines if ln[0] == "CUT"]
    _audit_closed_cut_perimeter(cut_lines)

    crease_lines = [ln for ln in lines if ln[0] in ("MOUNTAIN", "VALLEY")]
    if len(crease_lines) != 4:
        raise AssertionError(
            f"x04 DXF crease LINE count {len(crease_lines)} != 4 (counts={counts})"
        )

    # Group interior crease endpoints (rounded to 1e-3 mm) to locate interior degree-4 nodes
    node_inc: dict[tuple[float, float], list[tuple[str, float, float]]] = {}
    for layer, x0, y0, x1, y1 in crease_lines:
        dx, dy = x1 - x0, y1 - y0
        seg_len = math.hypot(dx, dy)
        if not (math.isfinite(seg_len) and seg_len > 1e-2):
            raise AssertionError(f"x04 DXF degenerate crease line length={seg_len:.6f} on layer {layer}")
        k0 = (round(x0, 3), round(y0, 3))
        k1 = (round(x1, 3), round(y1, 3))
        if k0 == k1:
            raise AssertionError(f"x04 DXF collapsed crease endpoints at {k0} on layer {layer}")
        node_inc.setdefault(k0, []).append((layer, dx, dy))
        node_inc.setdefault(k1, []).append((layer, -dx, -dy))

    interior_nodes = [(pt, inc) for pt, inc in node_inc.items() if len(inc) == 4]
    if len(interior_nodes) != 1:
        raise AssertionError(
            f"x04 DXF expected exactly 1 interior degree-4 crease vertex, found {len(interior_nodes)}"
        )

    node_xy, incident = interior_nodes[0]
    m_count = sum(1 for layer, _, _ in incident if layer == "MOUNTAIN")
    v_count = sum(1 for layer, _, _ in incident if layer == "VALLEY")
    maekawa_diff = abs(m_count - v_count)
    if maekawa_diff != 2:
        raise AssertionError(
            f"x04 DXF Maekawa parity violated at {node_xy}: M={m_count}, V={v_count}, |M-V|={maekawa_diff} != 2"
        )
    if counts["MOUNTAIN"] != 3 or counts["VALLEY"] != 1:
        raise AssertionError(
            f"x04 DXF layer LINE counts {counts} != expected {{'CUT': 8, 'MOUNTAIN': 3, 'VALLEY': 1}}"
        )

    bearings = sorted((math.degrees(math.atan2(dy, dx)) % 360.0) for _, dx, dy in incident)
    sectors = [
        (bearings[(idx + 1) % 4] - bearings[idx]) % 360.0
        for idx in range(4)
    ]
    total_deg = sum(sectors)
    if not (math.isfinite(total_deg) and abs(total_deg - 360.0) <= tol_deg):
        raise AssertionError(f"x04 DXF sector angles sum to {total_deg:.6f} deg != 360 deg")

    kawasaki_sum = sectors[0] - sectors[1] + sectors[2] - sectors[3]
    if not (math.isfinite(kawasaki_sum) and abs(kawasaki_sum) <= tol_deg):
        raise AssertionError(
            f"x04 DXF Kawasaki alternating sum violated at {node_xy}: "
            f"sectors={[round(s, 4) for s in sectors]}, sum={kawasaki_sum:.6f} deg"
        )

    expected_sorted = sorted([expected_gamma_deg, expected_gamma_deg, 180.0 - expected_gamma_deg, 180.0 - expected_gamma_deg])
    actual_sorted = sorted(sectors)
    for act, exp_ang in zip(actual_sorted, expected_sorted):
        if not (math.isfinite(act) and abs(act - exp_ang) <= tol_deg):
            raise AssertionError(
                f"x04 DXF sector angle {act:.4f} deg != expected {exp_ang:.4f} deg (all={[round(s, 4) for s in sectors]})"
            )

    return {
        "layer_line_counts": counts,
        "interior_vertex_mm": [node_xy[0], node_xy[1]],
        "sector_angles_deg": [round(s, 4) for s in sectors],
        "kawasaki_alternating_sum_deg": round(kawasaki_sum, 6),
        "maekawa_mountain_count": m_count,
        "maekawa_valley_count": v_count,
        "maekawa_abs_diff": maekawa_diff,
    }


def compute_independent_cavalieri_volume(vertices: list[Vec3], triangles: list[Tri]) -> dict[str, Any]:
    """Independently sum signed +Z-facing top-sheet projected XY area and verify constant +Z thickness h."""
    if not vertices or not triangles:
        raise AssertionError("x04 Cavalieri audit received empty mesh")
    for v_idx, pt in enumerate(vertices):
        if not (math.isfinite(pt[0]) and math.isfinite(pt[1]) and math.isfinite(pt[2])):
            raise AssertionError(f"x04 Cavalieri audit found non-finite vertex {v_idx}: {pt}")
    n_verts = len(vertices)
    if n_verts % 2 != 0:
        raise AssertionError(f"x04 mesh vertex count {n_verts} is not even (expected top + bottom grids)")
    half = n_verts // 2
    z_offsets = []
    for idx in range(half):
        t_pt = vertices[idx]
        b_pt = vertices[idx + half]
        if not (abs(t_pt[0] - b_pt[0]) <= 1e-4 and abs(t_pt[1] - b_pt[1]) <= 1e-4):
            raise AssertionError(f"x04 top/bottom vertex pair {idx} differs in XY: {t_pt} vs {b_pt}")
        z_offsets.append(t_pt[2] - b_pt[2])

    h_min, h_max = min(z_offsets), max(z_offsets)
    if not (math.isfinite(h_min) and math.isfinite(h_max) and abs(h_max - h_min) <= 1e-4 and h_min > 0.0):
        raise AssertionError(f"x04 vertical Z-offset is not uniform positive: min={h_min:.4f}, max={h_max:.4f}")

    top_area_xy = 0.0
    top_face_count = 0
    for f_idx, (i0, i1, i2) in enumerate(triangles):
        if i0 < half and i1 < half and i2 < half:
            p0, p1, p2 = vertices[i0], vertices[i1], vertices[i2]
            signed_tri_area = 0.5 * (
                (p1[0] - p0[0]) * (p2[1] - p0[1]) - (p2[0] - p0[0]) * (p1[1] - p0[1])
            )
            if not (math.isfinite(signed_tri_area) and signed_tri_area > 0.0):
                raise AssertionError(
                    f"x04 top-sheet triangle {f_idx} is not +Z-facing (signed XY area={signed_tri_area:.6f})"
                )
            top_area_xy += signed_tri_area
            top_face_count += 1

    if top_face_count != 8:
        raise AssertionError(f"x04 expected 8 top-sheet triangles, found {top_face_count}")

    vol_mm3 = top_area_xy * h_min
    if not math.isfinite(vol_mm3):
        raise AssertionError(f"x04 Cavalieri volume is non-finite: {vol_mm3}")

    return {
        "projected_area_xy_mm2": round(top_area_xy, 4),
        "uniform_z_thickness_mm": round(h_min, 4),
        "cavalieri_volume_mm3": round(vol_mm3, 4),
    }


def parse_x04_3mf_mesh(model_xml: bytes) -> tuple[list[Vec3], list[Tri]]:
    """Parse and validate a single-object, unit-millimeter, untransformed 3MF Core 1.2.3 model."""
    root = ET.fromstring(model_xml)
    if root.attrib.get("unit") != "millimeter":
        raise AssertionError(f"x04 3MF unit {root.attrib.get('unit')!r} != 'millimeter'")
    ns = {"m": NS_3MF_CORE}

    objects = root.findall("m:resources/m:object", ns)
    if len(objects) != 1:
        raise AssertionError(f"x04 3MF expected exactly 1 <object>, found {len(objects)}")
    obj = objects[0]
    obj_id = obj.attrib.get("id")
    if not obj_id:
        raise AssertionError("x04 3MF <object> missing id attribute")

    build_items = root.findall("m:build/m:item", ns)
    if len(build_items) != 1:
        raise AssertionError(f"x04 3MF <build> expected exactly 1 <item>, found {len(build_items)}")
    item = build_items[0]
    if item.attrib.get("objectid") != obj_id:
        raise AssertionError(
            f"x04 3MF <build><item objectid={item.attrib.get('objectid')!r}> != object id {obj_id!r}"
        )
    if "transform" in item.attrib:
        raise AssertionError(f"x04 3MF <build><item> carries unexpected transform={item.attrib['transform']!r}")

    tmf_verts: list[Vec3] = []
    for idx, el in enumerate(obj.findall("m:mesh/m:vertices/m:vertex", ns)):
        try:
            vx, vy, vz = float(el.attrib["x"]), float(el.attrib["y"]), float(el.attrib["z"])
        except (KeyError, ValueError) as exc:
            raise AssertionError(f"x04 3MF malformed vertex {idx}: {exc}") from exc
        if not (math.isfinite(vx) and math.isfinite(vy) and math.isfinite(vz)):
            raise AssertionError(f"x04 3MF non-finite vertex {idx}: ({vx}, {vy}, {vz})")
        tmf_verts.append((vx, vy, vz))

    tmf_tris: list[Tri] = []
    for idx, el in enumerate(obj.findall("m:mesh/m:triangles/m:triangle", ns)):
        try:
            t = (int(el.attrib["v1"]), int(el.attrib["v2"]), int(el.attrib["v3"]))
        except (KeyError, ValueError) as exc:
            raise AssertionError(f"x04 3MF malformed triangle {idx}: {exc}") from exc
        tmf_tris.append(t)

    return tmf_verts, tmf_tris


def _signed_volume(vertices: list[Vec3], triangles: list[Tri]) -> float:
    total = 0.0
    for i0, i1, i2 in triangles:
        a, b, c = vertices[i0], vertices[i1], vertices[i2]
        cx = b[1] * c[2] - b[2] * c[1]
        cy = b[2] * c[0] - b[0] * c[2]
        cz = b[0] * c[1] - b[1] * c[0]
        total += (a[0] * cx + a[1] * cy + a[2] * cz) / 6.0
    return total


def run_x04_origami_checks(
    files_dir: Path,
    manifest: dict[str, Any],
    glb_vertices: list[Vec3],
    glb_triangles: list[Tri],
) -> dict[str, Any]:
    """Run full X.04 DXF Kawasaki/Maekawa audit, Kawasaki knockout, 3MF round-trip, and Cavalieri volume check."""
    params = manifest.get("parameters", {})
    exp = manifest.get("expected_geometry", {})
    gamma_deg = float(params.get("acute_sector_angle_deg", 78.0))
    expected_vol = float(exp.get("analytical_volume", 144000.0))

    # 1. Parse and verify x04_artifact.dxf
    dxf_path = files_dir / "x04_artifact.dxf"
    dxf_text = dxf_path.read_text(encoding="utf-8")
    parsed_dxf = parse_dxf_header_and_lines(dxf_text)
    if parsed_dxf["acadver"] != "AC1015":
        raise AssertionError(f"x04 DXF $ACADVER {parsed_dxf['acadver']!r} != 'AC1015'")
    if parsed_dxf["insunits"] != 4:
        raise AssertionError(f"x04 DXF $INSUNITS {parsed_dxf['insunits']!r} != 4 (millimeters)")

    expected_layers = {
        "CUT": ("CONTINUOUS", 7),
        "MOUNTAIN": ("DASHED", 1),
        "VALLEY": ("DASHDOT", 5),
    }
    for lname, (ltype, aci) in expected_layers.items():
        if lname not in parsed_dxf["layers"]:
            raise AssertionError(f"x04 DXF missing LAYER table entry {lname!r}")
        lentry = parsed_dxf["layers"][lname]
        if lentry.get("linetype") != ltype or lentry.get("aci_color") != aci:
            raise AssertionError(
                f"x04 DXF layer {lname} spec {lentry} != expected linetype={ltype}, aci_color={aci}"
            )

    dxf_audit = audit_miura_dxf_crease_pattern(parsed_dxf["lines"], expected_gamma_deg=gamma_deg)

    # 2. In-memory planted-defect Kawasaki knockout: shift the NW MOUNTAIN endpoint so angle -> 108 deg
    bad_lines = list(parsed_dxf["lines"])
    vx, vy = dxf_audit["interior_vertex_mm"]
    perturbed = False
    for idx, (layer, x0, y0, x1, y1) in enumerate(bad_lines):
        if layer == "MOUNTAIN" and abs(x0 - vx) < 1e-2 and abs(y0 - vy) < 1e-2 and abs(y1 - 150.0) < 1e-2:
            r_len = math.hypot(x1 - x0, y1 - y0)
            rad = math.radians(108.0)
            bad_lines[idx] = (layer, x0, y0, x0 + r_len * math.cos(rad), y0 + r_len * math.sin(rad))
            perturbed = True
            break
    if not perturbed:
        raise AssertionError("x04 Kawasaki knockout failed to locate target NW MOUNTAIN crease")
    try:
        audit_miura_dxf_crease_pattern(bad_lines, expected_gamma_deg=gamma_deg)
    except AssertionError as exc:
        if "Kawasaki" not in str(exc):
            raise AssertionError(f"x04 Kawasaki knockout raised unexpected error: {exc}") from exc
    else:
        raise AssertionError("x04 Kawasaki planted-defect knockout (+6 deg) was NOT rejected!")

    # 3. Parse and verify x04_artifact.3mf mesh parity against GLB
    tmf_path = files_dir / "x04_artifact.3mf"
    with zipfile.ZipFile(io.BytesIO(tmf_path.read_bytes()), "r") as zf:
        tmf_verts, tmf_tris = parse_x04_3mf_mesh(zf.read("3D/3dmodel.model"))
    verify_strict_single_shell_2_manifold(len(tmf_verts), tmf_tris, label="x04 3MF")
    tmf_edges = (3 * len(tmf_tris)) // 2
    tmf_chi = len(tmf_verts) - tmf_edges + len(tmf_tris)
    if tmf_chi != 2 or len(tmf_verts) != 18 or len(tmf_tris) != 32:
        raise AssertionError(
            f"x04 3MF topology (V={len(tmf_verts)}, E={tmf_edges}, F={len(tmf_tris)}, chi={tmf_chi}) != expected (18, 48, 32, 2)"
        )
    tmf_vol = _signed_volume(tmf_verts, tmf_tris)
    if not (math.isfinite(tmf_vol) and abs(tmf_vol - expected_vol) <= 1e-2):
        raise AssertionError(f"x04 3MF signed volume {tmf_vol:.4f} != expected {expected_vol:.4f}")
    _assert_vertex_congruence(glb_vertices, tmf_verts, tol=1e-3, label="x04 GLB vs 3MF")

    # 4. Independent Cavalieri Area_xy * h check on GLB mesh
    cavalieri = compute_independent_cavalieri_volume(glb_vertices, glb_triangles)
    if not (math.isfinite(cavalieri["cavalieri_volume_mm3"]) and abs(cavalieri["cavalieri_volume_mm3"] - expected_vol) <= 1e-2):
        raise AssertionError(
            f"x04 Cavalieri volume {cavalieri['cavalieri_volume_mm3']:.4f} != expected {expected_vol:.4f}"
        )

    return {
        "dxf_acadver": parsed_dxf["acadver"],
        "dxf_insunits": parsed_dxf["insunits"],
        "dxf_crease_audit": dxf_audit,
        "dxf_kawasaki_knockout": "REJECTED_AS_EXPECTED",
        "threemf_vertices": len(tmf_verts),
        "threemf_faces": len(tmf_tris),
        "threemf_euler_characteristic": tmf_chi,
        "threemf_signed_volume_mm3": round(tmf_vol, 3),
        "cavalieri_independent_check": cavalieri,
    }
