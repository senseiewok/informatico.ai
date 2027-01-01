#!/usr/bin/env python3
"""Generate deterministic 8-body closed 2-manifold CAD kit for S.02 Lunar Base.

Pure Python 3 standard library. Emits under
  src/space/lunar-base-oxygen-vaults-mobility/files/:
    - lunar_base_rover_kit.glb   (single glTF 2.0 primitive, Y-up meters, UNSIGNED_SHORT)
    - lunar_base_rover_kit.3mf   (XML-escaped 3MF package, model object)
    - manifest.json              (SHA-256 digests, units, educational boundary stamps)

8 disjoint genus-0 closed 2-manifold bodies (Euler chi = 2 each, total chi = 16),
with >= 2 mm clearance between every pair so vertices never weld:
  1. Sintered Regolith Funicular Catenary Habitat Vault
  2. Bioregenerative Aeroponic Farming Vault Wing
  3. Molten Regolith Electrolysis (MRE) Oxygen Reactor Frustum
  4. 1/6-g Articulated Lunar Hopper Main Chassis Cabin
  5-8. Four Grouser-Cylinder Lunar Wheels (12 raised tread ribs each)
"""
from __future__ import annotations

import hashlib
import json
import math
import struct
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "src" / "space" / "lunar-base-oxygen-vaults-mobility" / "files"

BodyMesh = tuple[str, list[tuple[float, float, float]], list[tuple[int, int, int]], tuple[float, float, float]]


def _signed_volume(verts: list[tuple[float, float, float]], tris: list[tuple[int, int, int]]) -> float:
    total = 0.0
    for i, j, k in tris:
        x1, y1, z1 = verts[i]
        x2, y2, z2 = verts[j]
        x3, y3, z3 = verts[k]
        total += (
            x1 * (y2 * z3 - z2 * y3)
            + y1 * (z2 * x3 - x2 * z3)
            + z1 * (x2 * y3 - y2 * x3)
        )
    return total / 6.0


def _ensure_outward(verts: list[tuple[float, float, float]], tris: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    if _signed_volume(verts, tris) < 0.0:
        return [(i, k, j) for i, j, k in tris]
    return tris


def _check_body_manifold(name: str, verts: list[tuple[float, float, float]], tris: list[tuple[int, int, int]]) -> dict:
    edge_count: dict[tuple[int, int], int] = {}
    for a, b, c in tris:
        if a == b or b == c or c == a:
            raise ValueError(f"{name}: degenerate index triangle")
        for u, v in ((a, b), (b, c), (c, a)):
            edge_count[(u, v)] = edge_count.get((u, v), 0) + 1
    for (u, v), cnt in edge_count.items():
        if cnt != 1 or edge_count.get((v, u), 0) != 1:
            raise ValueError(f"{name}: non-manifold edge ({u}, {v}) count={cnt}")
    undir_edges = len(edge_count) // 2
    chi = len(verts) - undir_edges + len(tris)
    vol = _signed_volume(verts, tris)
    if chi != 2 or vol <= 0.0:
        raise ValueError(f"{name}: expected chi=2 and vol>0, got chi={chi}, vol={vol:.6f}")
    return {"name": name, "vertices": len(verts), "triangles": len(tris), "chi": chi, "volume_m3": round(vol, 4)}


def make_funicular_arch(
    name: str,
    cx: float,
    cz: float,
    span: float,
    rise: float,
    thickness: float,
    length: float,
    color: tuple[float, float, float],
    segments: int = 20,
) -> BodyMesh:
    """Thickened parabolic funicular arch shell extruded along Z (closed genus-0 solid, chi=2)."""
    half_l = 0.5 * span
    half_in = half_l - thickness
    z0 = cz - 0.5 * length
    z1 = cz + 0.5 * length

    inner_xy: list[tuple[float, float]] = []
    outer_xy: list[tuple[float, float]] = []
    for i in range(segments + 1):
        u = -1.0 + 2.0 * (i / segments)
        xi = u * half_in
        yi = max(0.0, rise * (1.0 - u * u))
        # Outward unit normal to parabolic curve y = rise * (1 - (x/half_in)^2)
        dy_dx = -2.0 * rise * u / max(half_in, 1e-6)
        nx, ny = -dy_dx, 1.0
        nlen = math.hypot(nx, ny)
        nx /= nlen
        ny /= nlen
        if i == 0:
            xo, yo = -half_l, 0.0
        elif i == segments:
            xo, yo = half_l, 0.0
        else:
            xo, yo = xi + nx * thickness, yi + ny * thickness
        inner_xy.append((cx + xi, yi))
        outer_xy.append((cx + xo, max(0.0, yo)))

    verts: list[tuple[float, float, float]] = []
    m = segments + 1
    # Indices: 0..m-1 inner z0, m..2m-1 outer z0, 2m..3m-1 inner z1, 3m..4m-1 outer z1
    for z in (z0, z1):
        for x, y in inner_xy:
            verts.append((round(x, 5), round(y, 5), round(z, 5)))
        for x, y in outer_xy:
            verts.append((round(x, 5), round(y, 5), round(z, 5)))

    i0, o0, i1, o1 = 0, m, 2 * m, 3 * m
    tris: list[tuple[int, int, int]] = []
    for k in range(segments):
        # Back cap z = z0 (facing -Z)
        tris.append((o0 + k, i0 + k, i0 + k + 1))
        tris.append((o0 + k, i0 + k + 1, o0 + k + 1))
        # Front cap z = z1 (facing +Z)
        tris.append((o1 + k, o1 + k + 1, i1 + k + 1))
        tris.append((o1 + k, i1 + k + 1, i1 + k))
        # Outer arch shell
        tris.append((o0 + k, o0 + k + 1, o1 + k + 1))
        tris.append((o0 + k, o1 + k + 1, o1 + k))
        # Inner tunnel shell
        tris.append((i0 + k, i1 + k, i1 + k + 1))
        tris.append((i0 + k, i1 + k + 1, i0 + k + 1))

    # Left foot strip (k = 0)
    tris.append((i0, o0, o1))
    tris.append((i0, o1, i1))
    # Right foot strip (k = segments)
    e = segments
    tris.append((i0 + e, i1 + e, o1 + e))
    tris.append((i0 + e, o1 + e, o0 + e))

    tris = _ensure_outward(verts, tris)
    return (name, verts, tris, color)


def make_revolved_solid(
    name: str,
    cx: float,
    cy: float,
    cz: float,
    rings_ry: list[tuple[float, float]],
    segs: int,
    color: tuple[float, float, float],
    axis: str = "y",
    grousers: int = 0,
    grouser_amp: float = 0.0,
) -> BodyMesh:
    """Closed genus-0 solid of revolution along Y (reactor) or X (lunar wheel)."""
    verts: list[tuple[float, float, float]] = []
    # Bottom/top pole centers
    for r_base, a_pos in rings_ry:
        for s in range(segs):
            ang = (2.0 * math.pi * s) / segs
            rad = r_base
            if grousers > 0 and grouser_amp > 0.0 and r_base > 0.4 * max(r for r, _ in rings_ry):
                # Sharp raised grouser lugs around wheel tread
                rad += grouser_amp if (s % 2 == 0) else 0.0
            if axis == "y":
                verts.append((round(cx + rad * math.cos(ang), 5), round(cy + a_pos, 5), round(cz + rad * math.sin(ang), 5)))
            else:
                verts.append((round(cx + a_pos, 5), round(cy + rad * math.cos(ang), 5), round(cz + rad * math.sin(ang), 5)))

    bot_idx = len(verts)
    top_idx = bot_idx + 1
    if axis == "y":
        verts.append((round(cx, 5), round(cy + rings_ry[0][1], 5), round(cz, 5)))
        verts.append((round(cx, 5), round(cy + rings_ry[-1][1], 5), round(cz, 5)))
    else:
        verts.append((round(cx + rings_ry[0][1], 5), round(cy, 5), round(cz, 5)))
        verts.append((round(cx + rings_ry[-1][1], 5), round(cy, 5), round(cz, 5)))

    tris: list[tuple[int, int, int]] = []
    for ri in range(len(rings_ry) - 1):
        base0 = ri * segs
        base1 = (ri + 1) * segs
        for s in range(segs):
            sn = (s + 1) % segs
            tris.append((base0 + s, base0 + sn, base1 + sn))
            tris.append((base0 + s, base1 + sn, base1 + s))

    # Bottom cap
    for s in range(segs):
        sn = (s + 1) % segs
        tris.append((bot_idx, sn, s))
    # Top cap
    tbase = (len(rings_ry) - 1) * segs
    for s in range(segs):
        sn = (s + 1) % segs
        tris.append((top_idx, tbase + s, tbase + sn))

    tris = _ensure_outward(verts, tris)
    return (name, verts, tris, color)


def make_rover_chassis(name: str, cx: float, cy: float, cz: float, color: tuple[float, float, float]) -> BodyMesh:
    """Chamfered 1/6-g lunar rover cabin profile extruded symmetrically along X."""
    # Profile in (z_local, y_local) CCW
    prof = [
        (-1.68, 0.0),
        (1.68, 0.0),
        (1.78, 0.42),
        (1.22, 1.15),
        (-0.55, 1.48),
        (-1.55, 1.18),
        (-1.78, 0.50),
    ]
    half_w = 1.02  # Wheels inner faces start at |x| = 1.17 -> 150 mm clearance!
    n = len(prof)
    verts: list[tuple[float, float, float]] = []
    for sx in (-half_w, half_w):
        for zl, yl in prof:
            verts.append((round(cx + sx, 5), round(cy + yl, 5), round(cz + zl, 5)))
    c_left = len(verts)
    c_right = c_left + 1
    zc = sum(p[0] for p in prof) / n
    yc = sum(p[1] for p in prof) / n
    verts.append((round(cx - half_w, 5), round(cy + yc, 5), round(cz + zc, 5)))
    verts.append((round(cx + half_w, 5), round(cy + yc, 5), round(cz + zc, 5)))

    tris: list[tuple[int, int, int]] = []
    for i in range(n):
        inext = (i + 1) % n
        # Side belt
        tris.append((i, inext, n + inext))
        tris.append((i, n + inext, n + i))
        # Left cap
        tris.append((c_left, inext, i))
        # Right cap
        tris.append((c_right, n + i, n + inext))

    tris = _ensure_outward(verts, tris)
    return (name, verts, tris, color)


def build_bodies() -> list[BodyMesh]:
    bodies = [
        make_funicular_arch(
            "Habitat_Funicular_Vault",
            cx=-0.6, cz=-1.4, span=7.4, rise=3.2, thickness=0.68, length=9.2,
            color=(0.66, 0.64, 0.60), segments=20,
        ),
        make_funicular_arch(
            "Farming_Aeroponic_Vault",
            cx=6.2, cz=-1.4, span=5.2, rise=2.6, thickness=0.46, length=7.4,
            color=(0.32, 0.68, 0.56), segments=18,
        ),
        make_revolved_solid(
            "MRE_Oxygen_Reactor",
            cx=-6.9, cy=0.0, cz=-1.8,
            rings_ry=[(1.38, 0.0), (1.42, 0.65), (1.18, 2.4), (0.86, 3.8), (0.62, 4.55)],
            segs=20, color=(0.86, 0.56, 0.24), axis="y",
        ),
        make_rover_chassis("Lunar_Hopper_Cabin", cx=0.0, cy=0.80, cz=8.6, color=(0.88, 0.89, 0.91)),
    ]
    # Four grouser-cylinder wheels: inner face at |x| = 1.38 - 0.20 = 1.18 m (160 mm from chassis +/-1.02 m)
    for label, wx, wz in (
        ("Wheel_Front_Left", -1.38, 9.75),
        ("Wheel_Front_Right", 1.38, 9.75),
        ("Wheel_Rear_Left", -1.38, 7.45),
        ("Wheel_Rear_Right", 1.38, 7.45),
    ):
        bodies.append(
            make_revolved_solid(
                label, cx=wx, cy=0.58, cz=wz,
                rings_ry=[(0.52, -0.20), (0.52, 0.20)],
                segs=24, color=(0.24, 0.27, 0.32), axis="x",
                grousers=12, grouser_amp=0.055,
            )
        )
    return bodies


def compute_vertex_normals(verts: list[tuple[float, float, float]], tris: list[tuple[int, int, int]]) -> list[tuple[float, float, float]]:
    nx = [0.0] * len(verts)
    ny = [0.0] * len(verts)
    nz = [0.0] * len(verts)
    for a, b, c in tris:
        ax, ay, az = verts[a]
        bx, by, bz = verts[b]
        cx, cy, cz = verts[c]
        ux, uy, uz = bx - ax, by - ay, bz - az
        vx, vy, vz = cx - ax, cy - ay, cz - az
        fnx = uy * vz - uz * vy
        fny = uz * vx - ux * vz
        fnz = ux * vy - uy * vx
        for idx in (a, b, c):
            nx[idx] += fnx
            ny[idx] += fny
            nz[idx] += fnz
    out: list[tuple[float, float, float]] = []
    for i in range(len(verts)):
        l = math.sqrt(nx[i] * nx[i] + ny[i] * ny[i] + nz[i] * nz[i])
        if l > 1e-12:
            out.append((nx[i] / l, ny[i] / l, nz[i] / l))
        else:
            out.append((0.0, 1.0, 0.0))
    return out


def pack_glb(bodies: list[BodyMesh], out_path: Path) -> dict:
    all_pos: list[tuple[float, float, float]] = []
    all_nrm: list[tuple[float, float, float]] = []
    all_col: list[tuple[float, float, float]] = []
    all_idx: list[int] = []
    body_stats: list[dict] = []

    for name, verts, tris, color in bodies:
        body_stats.append(_check_body_manifold(name, verts, tris))
        base = len(all_pos)
        normals = compute_vertex_normals(verts, tris)
        all_pos.extend(verts)
        all_nrm.extend(normals)
        all_col.extend([color] * len(verts))
        for a, b, c in tris:
            all_idx.extend([base + a, base + b, base + c])

    if len(all_pos) > 65535:
        raise ValueError("Exceeds UNSIGNED_SHORT index range")

    pos_bytes = b"".join(struct.pack("<3f", *p) for p in all_pos)
    nrm_bytes = b"".join(struct.pack("<3f", *n) for n in all_nrm)
    col_bytes = b"".join(struct.pack("<3f", *c) for c in all_col)
    idx_bytes = b"".join(struct.pack("<H", i) for i in all_idx)
    while len(idx_bytes) % 4 != 0:
        idx_bytes += b"\x00"

    bin_blob = pos_bytes + nrm_bytes + col_bytes + idx_bytes
    off_pos = 0
    off_nrm = off_pos + len(pos_bytes)
    off_col = off_nrm + len(nrm_bytes)
    off_idx = off_col + len(col_bytes)

    xs = [p[0] for p in all_pos]
    ys = [p[1] for p in all_pos]
    zs = [p[2] for p in all_pos]

    gltf = {
        "asset": {
            "version": "2.0",
            "generator": "Informatico.ai make_s02_lunar_kit.py",
            "copyright": "CC0-1.0 educational conceptual geometry; non-flight, non-structural",
        },
        "scene": 0,
        "scenes": [{"name": "LunarBaseRoverKit", "nodes": [0]}],
        "nodes": [{"name": "LunarBaseRoverKit_8Bodies", "mesh": 0}],
        "materials": [{
            "name": "VertexMineralMat",
            "pbrMetallicRoughness": {"metallicFactor": 0.12, "roughnessFactor": 0.78},
        }],
        "meshes": [{
            "name": "LunarBaseRoverKit",
            "primitives": [{
                "attributes": {"POSITION": 0, "NORMAL": 1, "COLOR_0": 2},
                "indices": 3,
                "material": 0,
                "mode": 4,
            }],
        }],
        "buffers": [{"byteLength": len(bin_blob)}],
        "bufferViews": [
            {"buffer": 0, "byteOffset": off_pos, "byteLength": len(pos_bytes), "target": 34962},
            {"buffer": 0, "byteOffset": off_nrm, "byteLength": len(nrm_bytes), "target": 34962},
            {"buffer": 0, "byteOffset": off_col, "byteLength": len(col_bytes), "target": 34962},
            {"buffer": 0, "byteOffset": off_idx, "byteLength": len(idx_bytes), "target": 34963},
        ],
        "accessors": [
            {
                "bufferView": 0, "componentType": 5126, "count": len(all_pos), "type": "VEC3",
                "min": [min(xs), min(ys), min(zs)],
                "max": [max(xs), max(ys), max(zs)],
            },
            {"bufferView": 1, "componentType": 5126, "count": len(all_nrm), "type": "VEC3"},
            {"bufferView": 2, "componentType": 5126, "count": len(all_col), "type": "VEC3"},
            {"bufferView": 3, "componentType": 5123, "count": len(all_idx), "type": "SCALAR"},
        ],
    }

    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    while len(json_bytes) % 4 != 0:
        json_bytes += b" "

    total_len = 12 + 8 + len(json_bytes) + 8 + len(bin_blob)
    glb = (
        struct.pack("<III", 0x46546C67, 2, total_len)
        + struct.pack("<II", len(json_bytes), 0x4E4F534A)
        + json_bytes
        + struct.pack("<II", len(bin_blob), 0x004E4942)
        + bin_blob
    )
    out_path.write_bytes(glb)
    return {
        "bytes": len(glb),
        "vertices": len(all_pos),
        "triangles": len(all_idx) // 3,
        "bodies": body_stats,
        "total_chi": sum(b["chi"] for b in body_stats),
    }


def pack_3mf(bodies: list[BodyMesh], out_path: Path) -> int:
    """Write XML-escaped 3MF container holding all 8 closed manifold bodies as distinct objects."""
    content_types = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        '  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        '  <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
        '</Types>\n'
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        '  <Relationship Target="/3D/3dmodel.model" Id="rel0" '
        'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
        '</Relationships>\n'
    )

    obj_xmls: list[str] = []
    build_items: list[str] = []
    for oid, (name, verts, tris, _color) in enumerate(bodies, start=1):
        safe_name = xml_escape(name, {'"': "&quot;", "'": "&apos;"})
        # Convert Y-up meters to Z-up millimeters for standard 3MF slicing coordinates (preserving right-handedness)
        v_lines = [f'        <vertex x="{x*1000.0:.2f}" y="{-z*1000.0:.2f}" z="{y*1000.0:.2f}"/>' for x, y, z in verts]
        t_lines = [f'        <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in tris]
        obj_xmls.append(
            f'    <object id="{oid}" name="{safe_name}" type="model">\n'
            f'      <mesh>\n'
            f'        <vertices>\n' + "\n".join(v_lines) + '\n        </vertices>\n'
            f'        <triangles>\n' + "\n".join(t_lines) + '\n        </triangles>\n'
            f'      </mesh>\n'
            f'    </object>'
        )
        build_items.append(f'    <item objectid="{oid}"/>')

    title = xml_escape("Lunar Base, Farming Vaults and 1/6-g Mobility Conceptual Kit (Educational)")
    model_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<model unit="millimeter" xml:lang="en-US" '
        'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">\n'
        f'  <metadata name="Title">{title}</metadata>\n'
        '  <metadata name="Description">Eight closed 2-manifold conceptual bodies; educational non-flight geometry.</metadata>\n'
        '  <metadata name="LicenseTerms">CC0-1.0</metadata>\n'
        '  <resources>\n' + "\n".join(obj_xmls) + '\n  </resources>\n'
        '  <build>\n' + "\n".join(build_items) + '\n  </build>\n'
        '</model>\n'
    )

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types.encode("utf-8"))
        zf.writestr("_rels/.rels", rels.encode("utf-8"))
        zf.writestr("3D/3dmodel.model", model_xml.encode("utf-8"))
    return out_path.stat().st_size


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    bodies = build_bodies()
    glb_path = OUT_DIR / "lunar_base_rover_kit.glb"
    tmf_path = OUT_DIR / "lunar_base_rover_kit.3mf"
    man_path = OUT_DIR / "manifest.json"

    glb_info = pack_glb(bodies, glb_path)
    tmf_bytes = pack_3mf(bodies, tmf_path)
    manifest = {
        "kit": "lunar_base_rover_kit",
        "folio": "S.02",
        "license": "CC0-1.0",
        "disclaimer": "Educational conceptual 2-manifold geometry. Not flight-rated, structural, pressure-vessel, or life-support hardware.",
        "glb": {
            "file": glb_path.name,
            "units": "meters (Y-up)",
            "sha256": hashlib.sha256(glb_path.read_bytes()).hexdigest(),
            **glb_info,
        },
        "threemf": {
            "file": tmf_path.name,
            "units": "millimeters (Z-up)",
            "bytes": tmf_bytes,
            "sha256": hashlib.sha256(tmf_path.read_bytes()).hexdigest(),
            "body_count": len(bodies),
        },
    }
    man_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    total_kb = (glb_info["bytes"] + tmf_bytes + man_path.stat().st_size) / 1024.0
    print(f"PASS: wrote 8-body 2-manifold kit (total={total_kb:.1f} KiB, chi={glb_info['total_chi']})")
    print(f"  GLB: {glb_info['bytes']} B, {glb_info['vertices']} verts, {glb_info['triangles']} tris")
    print(f"  3MF: {tmf_bytes} B")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
