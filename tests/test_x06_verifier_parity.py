#!/usr/bin/env python3
"""Adversarial algebraic-topology, orientability, cross-format, and Node ESM browser parity tests for Toolbox X.06."""

from __future__ import annotations

import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import toolchain_uga  # noqa: E402
from folios.toolchain import x06 as x06_folio  # noqa: E402
from toolchain_x01_checks import parse_step_faceted_brep, verify_strict_single_shell_2_manifold  # noqa: E402
from toolchain_x04_checks import parse_dxf_header_and_lines  # noqa: E402
from toolchain_x06_checks import (  # noqa: E402
    assert_closed_orientable_genus,
    audit_x06_wall_normals_and_void_geometry,
    build_klein_bottle_16_48_32,
    build_two_pinched_sphere_16_48_32,
    compute_simplicial_betti_and_orientability,
    run_x06_topology_checks,
    verify_x06_toroidal_1_cycles,
)


class X06VerifierParityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.files_dir = ROOT / "src" / "toolchain" / "x06" / "files"
        self.make_script = ROOT / "skills" / "toolchain" / "x06" / "make_x06.py"
        self.verify_script = (
            ROOT / "skills" / "toolchain" / "x06" / "verify_x06_toolchain_x06_topological_metamaterial_cell.py"
        )
        self.manifest = json.loads((self.files_dir / "manifest.json").read_text(encoding="utf-8"))

    def test_committed_x06_manifest_sha256_betti_orientability_normals_and_cross_format_parity(self) -> None:
        self.assertEqual(
            hashlib.sha256(self.make_script.read_bytes()).hexdigest(),
            "26eaa6fcb5340f79fc6213fae634c3ce7adb726788140d5c10c318c807b7685a",
        )
        res = toolchain_uga.verify_folio_assets("x06", self.files_dir, self.make_script)
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["verified_files"], ["x06_artifact.glb", "x06_artifact.step", "x06_artifact.3mf"])
        gc = res["geometry_checks"]
        self.assertEqual((gc["vertices"], gc["edges"], gc["faces"], gc["euler_characteristic"]), (16, 48, 32, 0))
        self.assertAlmostEqual(gc["signed_volume_mm3"], 349440.0, places=3)

        x06 = res["x06_topology_checks"]
        self.assertEqual(x06["glb_bytes"], 3036)
        self.assertEqual(20 + x06["glb_json_chunk_bytes"] + 8 + x06["glb_bin_chunk_bytes"], 3036)
        self.assertEqual(x06["connected_components_beta0"], 1)
        self.assertEqual(x06["rank_d1_f2"], 15)
        self.assertEqual(x06["rank_d2_f2"], 31)
        self.assertEqual(x06["betti_f2"], [1, 2, 1])
        self.assertEqual(x06["betti_q"], [1, 2, 1])
        self.assertTrue(x06["coherent_z_fundamental_2_cycle"])
        self.assertEqual(x06["topological_genus_g"], 1)
        self.assertEqual(x06["h1_generator_cycles"]["augmented_rank_h1_basis"], 2)

        wn = x06["wall_normal_audit"]
        self.assertEqual(wn["outer_wall_outward_faces"], 8)
        self.assertEqual(wn["inner_channel_inward_faces"], 8)
        self.assertEqual(wn["top_annular_terrace_faces"], 8)
        self.assertEqual(wn["bottom_annular_terrace_faces"], 8)
        self.assertAlmostEqual(wn["analytical_void_subtracted_volume_mm3"], 349440.0, places=3)
        self.assertAlmostEqual(wn["open_area_porosity_phi"], 0.09, places=6)

        self.assertEqual((x06["step_vertex_points"], x06["step_advanced_faces"]), (16, 32))
        self.assertAlmostEqual(x06["step_signed_volume_mm3"], 349440.0, places=3)
        self.assertEqual((x06["threemf_vertices"], x06["threemf_faces"]), (16, 32))
        self.assertAlmostEqual(x06["threemf_signed_volume_mm3"], 349440.0, places=3)
        self.assertEqual(x06["klein_bottle_knockout"], "REJECTED_AS_EXPECTED")
        self.assertEqual(x06["pinched_sphere_knockout"], "REJECTED_AS_EXPECTED")
        self.assertEqual(x06["genus0_box_knockout"], "REJECTED_AS_EXPECTED")

    def test_planted_defect_mode_and_cli_reject_with_named_errors(self) -> None:
        with self.assertRaisesRegex(AssertionError, r"PLANTED_DEFECT_CAUGHT.*Klein bottle"):
            toolchain_uga.verify_folio_assets("x06", self.files_dir, self.make_script, planted_defect_only=True)

        bad_cli = subprocess.run(
            [sys.executable, "-X", "utf8", str(self.verify_script), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertNotEqual(bad_cli.returncode, 0)
        self.assertIn("PLANTED_DEFECT_CAUGHT", bad_cli.stderr)
        self.assertIn("Klein bottle", bad_cli.stderr)

    def test_algebraic_topology_negative_controls_reject_klein_bottle_pinched_sphere_and_disconnected_chi_zero(self) -> None:
        # 1. 4x4 (16, 48, 32) Klein bottle has chi = 0 and beta_F2 = [1, 2, 1], but fails Z-orientability
        klein_tris = build_klein_bottle_16_48_32()
        klein_hom = compute_simplicial_betti_and_orientability(16, klein_tris)
        self.assertEqual((klein_hom["vertices"], klein_hom["edges"], klein_hom["faces"]), (16, 48, 32))
        self.assertEqual(klein_hom["euler_characteristic"], 0)
        self.assertEqual(klein_hom["betti_f2"], [1, 2, 1])
        self.assertFalse(klein_hom["intrinsically_orientable"])
        self.assertEqual(klein_hom["betti_q"], [1, 1, 0])
        with self.assertRaisesRegex(AssertionError, r"non-orientable surface rejected"):
            assert_closed_orientable_genus(16, klein_tris, expected_genus_g=1)

        # 2. Two-pinched sphere S^2 v S^1 v S^1 has exact (16, 48, 32), paired half-edges, d_2^Z = 0, and beta = [1, 2, 1],
        #    but fails single-umbrella vertex-link manifold check
        pinch_v, pinch_tris = build_two_pinched_sphere_16_48_32()
        pinch_topo = toolchain_uga.check_manifold_topology([(0.0, 0.0, 0.0)] * pinch_v, pinch_tris)
        self.assertTrue(pinch_topo["is_watertight"])
        pinch_hom = compute_simplicial_betti_and_orientability(pinch_v, pinch_tris)
        self.assertEqual((pinch_v, pinch_hom["edges"], pinch_hom["faces"]), (16, 48, 32))
        self.assertEqual(pinch_hom["betti_q"], [1, 2, 1])
        self.assertTrue(pinch_hom["coherent_z_fundamental_2_cycle"])
        self.assertFalse(pinch_hom["strict_single_shell_2_manifold"])
        self.assertIsNone(pinch_hom["topological_genus_g"])
        with self.assertRaisesRegex(AssertionError, r"multi-umbrella pinch"):
            assert_closed_orientable_genus(pinch_v, pinch_tris, expected_genus_g=1)

        # 3. Disconnected unions (T^2 u T^2 and K u K), open cylinder, and pinched S^2 v S^2 v S^2 preserve exact Betti_Q
        g_x06 = toolchain_uga.build_x06_geometry()
        two_tori = list(g_x06["triangles"]) + [(a + 16, b + 16, c + 16) for (a, b, c) in g_x06["triangles"]]
        two_hom = compute_simplicial_betti_and_orientability(32, two_tori)
        self.assertEqual(two_hom["euler_characteristic"], 0)
        self.assertEqual(two_hom["betti_f2"], [2, 4, 2])
        self.assertEqual(two_hom["betti_q"], [2, 4, 2])
        self.assertIsNone(two_hom["topological_genus_g"])
        with self.assertRaisesRegex(AssertionError, r"multiple shells"):
            assert_closed_orientable_genus(32, two_tori, expected_genus_g=1)

        two_klein = list(klein_tris) + [(a + 16, b + 16, c + 16) for (a, b, c) in klein_tris]
        two_klein_hom = compute_simplicial_betti_and_orientability(32, two_klein)
        self.assertEqual(two_klein_hom["betti_f2"], [2, 4, 2])
        self.assertEqual(two_klein_hom["betti_q"], [2, 2, 0])

        open_cyl = [
            (0, 1, 5), (0, 5, 4),
            (1, 2, 6), (1, 6, 5),
            (2, 3, 7), (2, 7, 6),
            (3, 0, 4), (3, 4, 7),
        ]
        cyl_hom = compute_simplicial_betti_and_orientability(8, open_cyl)
        self.assertEqual(cyl_hom["euler_characteristic"], 0)
        self.assertEqual(cyl_hom["betti_q"], [1, 1, 0])
        self.assertIsNone(cyl_hom["topological_genus_g"])

        tet_base = [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)]
        three_pinched_tets = (
            tet_base
            + [(3 if v == 0 else v + 3, 3 if w == 0 else w + 3, 3 if u == 0 else u + 3) for (v, w, u) in tet_base]
            + [(6 if v == 0 else v + 6, 6 if w == 0 else w + 6, 6 if u == 0 else u + 6) for (v, w, u) in tet_base]
        )
        wedge3_hom = compute_simplicial_betti_and_orientability(10, three_pinched_tets)
        self.assertEqual(wedge3_hom["euler_characteristic"], 4)
        self.assertEqual(wedge3_hom["betti_q"], [1, 0, 3])
        self.assertIsNone(wedge3_hom["topological_genus_g"])

        # 4. Flipped triangle 0 on X.06 breaks d_2^Z fundamental 2-cycle closure while keeping rational Betti [1, 2, 1]
        flipped = list(g_x06["triangles"])
        a0, b0, c0 = flipped[0]
        flipped[0] = (a0, c0, b0)
        flip_hom = compute_simplicial_betti_and_orientability(16, flipped)
        self.assertTrue(flip_hom["intrinsically_orientable"])
        self.assertFalse(flip_hom["coherent_z_fundamental_2_cycle"])
        self.assertEqual(flip_hom["betti_q"], [1, 2, 1])
        self.assertIsNone(flip_hom["topological_genus_g"])
        with self.assertRaisesRegex(AssertionError, r"incoherent triangle winding"):
            assert_closed_orientable_genus(16, flipped, expected_genus_g=1)
        self.assertAlmostEqual(toolchain_uga.signed_mesh_volume(g_x06["vertices"], flipped), 285440.0, places=3)

        # 5. Reversing all inner-channel normals outward violates inward channel-wall normal check
        bad_channel_tris = [
            (a, c, b) if (idx % 8 in (2, 3)) else (a, b, c)
            for idx, (a, b, c) in enumerate(g_x06["triangles"])
        ]
        with self.assertRaisesRegex(AssertionError, r"inner channel facet .* points outward"):
            audit_x06_wall_normals_and_void_geometry(
                g_x06["vertices"], bad_channel_tris, [80.0, 80.0, 60.0], [24.0, 24.0, 60.0]
            )

        # 6. Contractible terrace boundary loop fails H_1 basis independence check
        base_hom = assert_closed_orientable_genus(16, g_x06["triangles"], expected_genus_g=1)
        bad_hom = dict(base_hom)
        # Remove edge (0, 4) from _edge_idx to verify missing-edge guard
        bad_edges = dict(base_hom["_edge_idx"])
        del bad_edges[(0, 4)]
        bad_hom["_edge_idx"] = bad_edges
        with self.assertRaisesRegex(AssertionError, r"missing mesh edge"):
            verify_x06_toroidal_1_cycles(bad_hom)

    def test_cross_format_step_and_3mf_negative_controls(self) -> None:
        g_x06 = toolchain_uga.build_x06_geometry()
        step_orig = (self.files_dir / "x06_artifact.step").read_text(encoding="utf-8")

        with tempfile.TemporaryDirectory() as tmp:
            fdir = Path(tmp) / "files"
            shutil.copytree(self.files_dir, fdir)
            step_path = fdir / "x06_artifact.step"

            # 1. Shifted STEP vertices fail GLB coordinate congruence
            shifted = [(x + 10.0, y, z) for (x, y, z) in g_x06["vertices"]]
            toolchain_uga.write_step_ap242(step_path, shifted, g_x06["triangles"], "X06_SHIFTED", {})
            with self.assertRaisesRegex(AssertionError, r"X\.06 STEP: vertex 0 .* differs from GLB"):
                run_x06_topology_checks(fdir, self.manifest)

            # 2. Dropped STEP face in CLOSED_SHELL rejected
            dropped_shell = re.sub(r"(CLOSED_SHELL\s*\(\s*'[^']*'\s*,\s*\()\s*#\d+\s*,", r"\1", step_orig, count=1)
            step_path.write_text(dropped_shell, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, r"CLOSED_SHELL"):
                run_x06_topology_checks(fdir, self.manifest)
            step_path.write_text(step_orig, encoding="utf-8")

            # 3. 3MF non-millimeter unit and non-identity build transform rejected
            tmf_path = fdir / "x06_artifact.3mf"
            with zipfile.ZipFile(tmf_path, "r") as zf:
                entries = {n: zf.read(n) for n in zf.namelist()}
            model_xml = entries["3D/3dmodel.model"].decode("utf-8")

            def _write_3mf(custom_entries: dict[str, bytes]) -> None:
                buf = io.BytesIO()
                with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf_out:
                    for k, v in custom_entries.items():
                        zf_out.writestr(k, v)
                tmf_path.write_bytes(buf.getvalue())

            _write_3mf({**entries, "3D/3dmodel.model": model_xml.replace('unit="millimeter"', 'unit="inch"').encode("utf-8")})
            with self.assertRaisesRegex(AssertionError, r"unit must be 'millimeter'"):
                run_x06_topology_checks(fdir, self.manifest)

            _write_3mf(
                {
                    **entries,
                    "3D/3dmodel.model": model_xml.replace(
                        '<item objectid="1"/>', '<item objectid="1" transform="2 0 0 0 2 0 0 0 2 0 0 0"/>'
                    ).encode("utf-8"),
                }
            )
            with self.assertRaisesRegex(AssertionError, r"non-identity transform"):
                run_x06_topology_checks(fdir, self.manifest)

            # 4. Omitted/empty object id + item objectid fails closed (no None == None pass)
            no_id_xml = model_xml.replace(' id="1"', "", 1).replace(' objectid="1"', "", 1)
            _write_3mf({**entries, "3D/3dmodel.model": no_id_xml.encode("utf-8")})
            with self.assertRaisesRegex(AssertionError, r"objectid is missing or does not match"):
                run_x06_topology_checks(fdir, self.manifest)

    def test_node_esm_x06_inner_channel_deformation_and_custom_exports(self) -> None:
        mjs_path = ROOT / "src" / "modules" / "glb-viewer.mjs"
        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("SKIPPED Node ESM X.06 round-trip: node is not on PATH")
        js_harness = (
            "import fs from 'node:fs';\n"
            f"import {{ parseGlbBuffer, buildParametricMesh, encodeCustomGlbBuffer, encodeCustomStepString, encodeCustomDxfString }} from {json.dumps(mjs_path.as_uri())};\n"
            f"const raw = fs.readFileSync({json.dumps(str(self.files_dir / 'x06_artifact.glb'))});\n"
            "const ab = raw.buffer.slice(raw.byteOffset, raw.byteLength + raw.byteOffset);\n"
            "const parsed = parseGlbBuffer(ab);\n"
            "const mBase = buildParametricMesh(parsed, [1, 1, 1], 'x06', 24, 60);\n"
            "const mWide = buildParametricMesh(parsed, [1, 1, 1], 'x06', 56, 60);\n"
            "const mNarrow = buildParametricMesh(parsed, [1, 1, 1], 'x06', 8, 90);\n"
            "const mClamp = buildParametricMesh(parsed, [1, 1, 1], 'x06', 79, 60);\n"
            "const glbWide = encodeCustomGlbBuffer(parsed, [1, 1, 1], 'x06', 56, 60);\n"
            "const parsedWide = parseGlbBuffer(glbWide);\n"
            "const stepWide = encodeCustomStepString(parsed, [1, 1, 1], 'x06', 56, 60);\n"
            "const dxfWide = encodeCustomDxfString(parsed, [1, 1, 1], 'x06', 56, 60);\n"
            "process.stdout.write(JSON.stringify({\n"
            "  baseVol: mBase.signedVolume,\n"
            "  wideVol: mWide.signedVolume,\n"
            "  narrowVol: mNarrow.signedVolume,\n"
            "  clampVol: mClamp.signedVolume,\n"
            "  glbWideVol: parsedWide.signedVolume,\n"
            "  wideBmin: mWide.bmin,\n"
            "  wideBmax: mWide.bmax,\n"
            "  narrowBmax: mNarrow.bmax,\n"
            "  innerV8x: mWide.positions[8 * 3]\n"
            "}) + '\\n===STEP===\\n' + stepWide + '\\n===DXF===\\n' + dxfWide);\n"
        )
        proc = subprocess.run(
            [node_bin, "--input-type=module", "-e", js_harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=15,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        meta_str, rest = proc.stdout.split("\n===STEP===\n", 1)
        step_wide, dxf_wide = rest.split("\n===DXF===\n", 1)
        meta = json.loads(meta_str)

        # (80^2 - 24^2) * 60 = 349,440; (80^2 - 56^2) * 60 = 195,840; (80^2 - 8^2) * 90 = 570,240
        self.assertAlmostEqual(meta["baseVol"], 349440.0, places=1)
        self.assertAlmostEqual(meta["wideVol"], 195840.0, places=1)
        self.assertAlmostEqual(meta["glbWideVol"], 195840.0, places=1)
        self.assertAlmostEqual(meta["narrowVol"], 570240.0, places=1)
        # Clamped L_i = 79 -> 78 gives (6400 - 78^2) * 60 = 316 * 60 = 18,960.0 mm^3 in both mesh and clamped readout formula
        self.assertAlmostEqual(meta["clampVol"], 18960.0, places=1)
        # Outer cell stays fixed at [-40, 40] x [-40, 40] x [-H/2, H/2] while inner vertex 8 moves to x = -28
        self.assertEqual(meta["wideBmin"], [-40.0, -40.0, -30.0])
        self.assertEqual(meta["wideBmax"], [40.0, 40.0, 30.0])
        self.assertEqual(meta["narrowBmax"], [40.0, 40.0, 45.0])
        self.assertAlmostEqual(meta["innerV8x"], -28.0, places=4)

        # Exported custom STEP at (L_i=56, H=60) parses as a valid genus-1 torus of volume 195,840.0 mm^3
        s_verts, s_tris, _ = parse_step_faceted_brep(step_wide)
        verify_strict_single_shell_2_manifold(len(s_verts), s_tris, "X.06 custom STEP")
        assert_closed_orientable_genus(len(s_verts), s_tris, expected_genus_g=1, label="X.06 custom STEP")
        self.assertAlmostEqual(toolchain_uga.signed_mesh_volume(s_verts, s_tris), 195840.0, places=1)

        # Exported custom DXF is clean-room R2000 (AC1015, $INSUNITS=4) with 12 non-degenerate planar lines
        dxf_txt = "\n".join(dxf_wide.splitlines()[2:]) if dxf_wide.startswith("999\n") else dxf_wide
        parsed_dxf = parse_dxf_header_and_lines(dxf_txt)
        self.assertEqual(parsed_dxf["acadver"], "AC1015")
        self.assertEqual(parsed_dxf["insunits"], 4)
        self.assertEqual(len(parsed_dxf["lines"]), 12)

    def test_folio_prose_distillation_and_edition_invariants(self) -> None:
        from tests.test_headlines import quoted_in, support_zones
        from folios.headlines import supports

        f = x06_folio.FOLIO
        self.assertEqual(f["current_edition"], "REV 1.1")
        self.assertEqual(f["date_redated"], "2026-12-22")
        for field in ("subtitle", "subtitle_es", "why_en", "why_es"):
            for sym in ("χ", "β", "="):
                self.assertNotIn(sym, f[field], f"Raw symbol {sym!r} above human opening in {field}")
        self.assertFalse(f["act2_analogy_es"].startswith("Imagina"))
        self.assertNotIn("narrow bulb neck to his ear", f["act1_dropcap"])
        self.assertIn("Enrico Betti", f["act1_dropcap"])
        self.assertIn("Enrico Betti", f["act1_dropcap_es"])
        self.assertIn("costuras abiertas", f["act1_stakes_es"])
        self.assertNotIn("autointersecadas", f["act1_stakes_es"])
        self.assertIn("(2004)", f["sources"][2])
        for lang, prefix in (("en", ""), ("es", "es-mx/")):
            zones = support_zones("x06", prefix)
            for quote in supports("x06", lang):
                self.assertTrue(
                    any(quoted_in(quote, z) for z in zones),
                    f"x06 {lang} headline support quote missing from built page: {quote!r}",
                )


if __name__ == "__main__":
    unittest.main()
