"""Adversarial 4-format parity, DXF shoelace, Heyman kern, sky-cooling, and negative-control tests for Toolbox Folio X.03."""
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
sys.path.insert(0, str(ROOT / "tools"))

import toolchain_uga  # noqa: E402
from folios.toolchain import x03 as x03_folio  # noqa: E402
from toolchain_x01_checks import parse_step_faceted_brep  # noqa: E402
from toolchain_x03_checks import (  # noqa: E402
    audit_x03_equilibrium_and_sky_cooling,
    build_parametric_x03_arch,
    parse_and_audit_x03_dxf,
    run_x03_vault_checks,
    verify_multi_voussoir_hexahedra,
)


class X03VerifierParityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.files_dir = ROOT / "src" / "toolchain" / "x03" / "files"
        self.make_script = ROOT / "skills" / "toolchain" / "x03" / "make_x03.py"
        self.verify_script = (
            ROOT / "skills" / "toolchain" / "x03" / "verify_x03_toolchain_x03_small_architect_vault_kit.py"
        )
        self.manifest = json.loads((self.files_dir / "manifest.json").read_text(encoding="utf-8"))

    def test_committed_x03_manifest_sha256_seven_hexahedra_dxf_shoelace_and_4format_parity(self) -> None:
        self.assertEqual(
            hashlib.sha256(self.make_script.read_bytes()).hexdigest(),
            "3150b8df70e34655b4bd6882eb47cf2f33c01c71f1a81aae1064849800f55ee9",
        )
        res = toolchain_uga.verify_folio_assets("x03", self.files_dir, self.make_script)
        self.assertEqual(res["status"], "PASS")
        x03 = res["x03_format_checks"]

        self.assertEqual(x03["glb_bytes"], 5320)
        self.assertEqual(20 + x03["glb_json_chunk_bytes"] + 8 + x03["glb_bin_chunk_bytes"], 5320)
        self.assertEqual(x03["connected_components_beta0"], 7)

        bvols = x03["block_volumes_mm3"]
        self.assertEqual(len(bvols), 7)
        for k in range(3):
            self.assertAlmostEqual(bvols[k], bvols[6 - k], places=2)
        expected_vol = 1772362414.4587
        # float32 POSITION encoding in GLB has ~7.28e-8 quantization delta (~129 mm^3 on 1.772e9 mm^3)
        self.assertAlmostEqual(x03["glb_signed_volume_mm3"], 1772362285.4156, delta=5.0)
        self.assertLess(abs(x03["glb_signed_volume_mm3"] - expected_vol) / expected_vol, 1e-6)
        self.assertEqual(x03["step_vertex_points"], 56)
        self.assertEqual(x03["step_advanced_faces"], 84)
        self.assertAlmostEqual(x03["step_signed_volume_mm3"], expected_vol, delta=25.0)
        self.assertEqual(x03["threemf_vertices"], 56)
        self.assertEqual(x03["threemf_faces"], 84)
        self.assertAlmostEqual(x03["threemf_signed_volume_mm3"], expected_vol, delta=25.0)

        self.assertEqual(x03["dxf_cut_segments"], 28)
        self.assertEqual(x03["dxf_closed_quads"], 7)
        self.assertEqual(x03["dxf_mountain_chords"], 7)
        self.assertAlmostEqual(x03["dxf_extruded_volume_mm3"], expected_vol, delta=25.0)
        self.assertAlmostEqual(x03["extrados_area_m2"], 4.6918, places=4)
        self.assertAlmostEqual(x03["horizontal_thrust_kN"], 27.0, places=6)
        self.assertAlmostEqual(x03["heyman_kern_limit_mm"], 400.0 / 6.0, places=4)
        self.assertAlmostEqual(x03["q_net_at_ambient_W_m2"], 98.4273, places=3)
        self.assertAlmostEqual(x03["sub_ambient_delta_T_C"], -7.0775, places=3)

    def test_equilibrium_kern_sky_cooling_and_parameter_negative_controls(self) -> None:
        # 1. Exact middle-third boundary |e| = t/6 = 66.6667 mm passes
        ok_kern = audit_x03_equilibrium_and_sky_cooling(operating_eccentricity_mm=400.0 / 6.0)
        self.assertAlmostEqual(ok_kern["operating_eccentricity_mm"], 400.0 / 6.0, places=4)

        # 2. Slight breach |e| = 66.7 mm > 66.6667 mm and browser knockout |e| = 95.0 mm fail
        for bad_e in (66.7, 95.0, -95.0):
            with self.assertRaisesRegex(AssertionError, r"Heyman middle-third kern breach"):
                audit_x03_equilibrium_and_sky_cooling(operating_eccentricity_mm=bad_e)

        # 3. Horizontal thrust mismatch against q * L^2 / (8 * f)
        with self.assertRaisesRegex(AssertionError, r"horizontal thrust mismatch"):
            audit_x03_equilibrium_and_sky_cooling(expected_thrust_kn=28.0)

        # 4. Degraded solar reflectance R_solar = 0.80 fails net flux floor (< 80 W/m^2)
        with self.assertRaisesRegex(AssertionError, r"sky-cooling flux .* < 80\.00 W/m\^2 floor"):
            audit_x03_equilibrium_and_sky_cooling(r_solar=0.80)

        # 5. Orthogonal high-convection case (h_c = 28 W/(m^2*K)): q_net(T_a) = 98.43 >= 80 passes, Delta_T_eq fails
        with self.assertRaisesRegex(AssertionError, r"sub-ambient equilibrium drop .* > -4\.50 C ceiling"):
            audit_x03_equilibrium_and_sky_cooling(h_c_w_m2_k=28.0)

        # 6. IEEE-754 NaN, bool, out-of-bounds radiative parameters, and non-positive arch dimensions fail closed
        with self.assertRaisesRegex(AssertionError, r"must be finite"):
            audit_x03_equilibrium_and_sky_cooling(operating_eccentricity_mm=float("nan"))
        with self.assertRaisesRegex(AssertionError, r"must be finite"):
            audit_x03_equilibrium_and_sky_cooling(min_q_net_w_m2=float("nan"))
        with self.assertRaisesRegex(AssertionError, r"must be finite"):
            audit_x03_equilibrium_and_sky_cooling(max_delta_t_c=float("nan"))
        for bad_kw in ({"eps_atm_win": -0.5}, {"eps_atm_out": 1.5}, {"q_solar_w_m2": -10.0}):
            with self.assertRaisesRegex(AssertionError, r"out of physical bounds"):
                audit_x03_equilibrium_and_sky_cooling(**bad_kw)
        with self.assertRaisesRegex(AssertionError, r"must be a finite number"):
            build_parametric_x03_arch(rise_mm=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(AssertionError, r"must be strictly positive"):
            build_parametric_x03_arch(rise_mm=0.0)
        with self.assertRaisesRegex(AssertionError, r"must be a positive integer"):
            build_parametric_x03_arch(n_voussoirs=0)

    def test_cross_format_negative_controls_glb_step_3mf_and_dxf(self) -> None:
        # 1. CLI --planted-defect exits non-zero with expected message
        bad_cli = subprocess.run(
            [sys.executable, "-X", "utf8", str(self.verify_script), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertNotEqual(bad_cli.returncode, 0)
        self.assertIn("PLANTED_DEFECT_CAUGHT", bad_cli.stderr)

        # 2. Six-block mesh rejected when 7 blocks are expected; pinched vertex merging two blocks rejected
        arch6 = build_parametric_x03_arch(n_voussoirs=6)
        with self.assertRaisesRegex(AssertionError, r"expected 7 disconnected voussoir components, found 6"):
            verify_multi_voussoir_hexahedra(arch6["vertices"], arch6["triangles"], 7, "X.03 6-block test")

        arch7 = build_parametric_x03_arch(n_voussoirs=7)
        pinched_tris = [
            tuple(0 if idx == 8 else idx for idx in tri)  # type: ignore[misc]
            for tri in arch7["triangles"]
        ]
        with self.assertRaisesRegex(AssertionError, r"isolated unreferenced vertex 8"):
            verify_multi_voussoir_hexahedra(arch7["vertices"], pinched_tris, 7, "X.03 pinched test")

        step_orig = (self.files_dir / "x03_artifact.step").read_text(encoding="utf-8")
        dxf_orig = (self.files_dir / "x03_artifact.dxf").read_text(encoding="utf-8")

        with tempfile.TemporaryDirectory() as tmp:
            fdir = Path(tmp) / "files"
            shutil.copytree(self.files_dir, fdir)
            step_path = fdir / "x03_artifact.step"
            tmf_path = fdir / "x03_artifact.3mf"
            dxf_path = fdir / "x03_artifact.dxf"

            # 3a. Nested /* inside STEP block comment rejected
            nested_comment_step = step_orig.replace("HEADER;", "HEADER;\n/* outer /* nested */", 1)
            step_path.write_text(nested_comment_step, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, r"Nested /\* inside a block comment"):
                run_x03_vault_checks(fdir, self.manifest)

            # 3b. Shifted STEP vertex (+20 mm in X) fails congruence with GLB
            shifted_verts = [(x + 20.0, y, z) for (x, y, z) in arch7["vertices"]]
            toolchain_uga.write_step_ap242(step_path, shifted_verts, arch7["triangles"], "X03_SHIFTED", {})
            with self.assertRaisesRegex(AssertionError, r"X\.03 STEP: vertex 0 .* differs from GLB"):
                run_x03_vault_checks(fdir, self.manifest)

            # 3c. Dropped face in STEP CLOSED_SHELL rejected
            dropped_shell = re.sub(
                r"(CLOSED_SHELL\s*\(\s*'[^']*'\s*,\s*\()\s*#\d+\s*,",
                r"\1",
                step_orig,
                count=1,
            )
            step_path.write_text(dropped_shell, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, r"CLOSED_SHELL"):
                run_x03_vault_checks(fdir, self.manifest)
            step_path.write_text(step_orig, encoding="utf-8")

            # 3d. 3MF negative controls: missing _rels/.rels, unit="inch", non-identity transform, non-numeric transform, OOB index
            with zipfile.ZipFile(tmf_path, "r") as zf:
                entries = {n: zf.read(n) for n in zf.namelist()}
            model_xml = entries["3D/3dmodel.model"].decode("utf-8")

            def _write_3mf(custom_entries: dict[str, bytes]) -> None:
                buf = io.BytesIO()
                with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf_out:
                    for k, v in custom_entries.items():
                        zf_out.writestr(k, v)
                tmf_path.write_bytes(buf.getvalue())

            _write_3mf({k: v for k, v in entries.items() if k != "_rels/.rels"})
            with self.assertRaisesRegex(AssertionError, r"missing required OPC entry _rels/\.rels"):
                run_x03_vault_checks(fdir, self.manifest)

            _write_3mf({**entries, "3D/3dmodel.model": model_xml.replace('unit="millimeter"', 'unit="inch"').encode("utf-8")})
            with self.assertRaisesRegex(AssertionError, r"unit must be 'millimeter'"):
                run_x03_vault_checks(fdir, self.manifest)

            _write_3mf(
                {
                    **entries,
                    "3D/3dmodel.model": model_xml.replace(
                        '<item objectid="1"/>', '<item objectid="1" transform="2 0 0 0 2 0 0 0 2 0 0 0"/>'
                    ).encode("utf-8"),
                }
            )
            with self.assertRaisesRegex(AssertionError, r"non-identity transform"):
                run_x03_vault_checks(fdir, self.manifest)

            _write_3mf(
                {
                    **entries,
                    "3D/3dmodel.model": model_xml.replace(
                        '<item objectid="1"/>', '<item objectid="1" transform="abc"/>'
                    ).encode("utf-8"),
                }
            )
            with self.assertRaisesRegex(AssertionError, r"non-numeric transform"):
                run_x03_vault_checks(fdir, self.manifest)

            _write_3mf({**entries, "3D/3dmodel.model": model_xml.replace('v2="3"', 'v2="999"', 1).encode("utf-8")})
            with self.assertRaisesRegex(AssertionError, r"out of bounds"):
                run_x03_vault_checks(fdir, self.manifest)
            _write_3mf(entries)

            # 3e. DXF negative controls: wrong $INSUNITS, broken CUT quad loop, off-parabola MOUNTAIN chord, shoelace mismatch
            bad_units_dxf = dxf_orig.replace("$INSUNITS\n70\n4", "$INSUNITS\n70\n1", 1)
            dxf_path.write_text(bad_units_dxf, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, r"expected millimeter \$INSUNITS = 4"):
                run_x03_vault_checks(fdir, self.manifest)

            broken_quad_dxf = dxf_orig.replace("-2840.00000", "-2790.00000", 1)
            self.assertNotEqual(broken_quad_dxf, dxf_orig)
            dxf_path.write_text(broken_quad_dxf, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, r"not a closed 4-vertex cycle"):
                run_x03_vault_checks(fdir, self.manifest)

            bad_mtn_dxf = dxf_orig.replace("MOUNTAIN\n10\n-3000.00000\n20\n0.00000", "MOUNTAIN\n10\n-3000.00000\n20\n45.00000", 1)
            self.assertNotEqual(bad_mtn_dxf, dxf_orig)
            dxf_path.write_text(bad_mtn_dxf, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, r"MOUNTAIN chord 0 .* deviates from parabolic stations"):
                run_x03_vault_checks(fdir, self.manifest)
            dxf_path.write_text(dxf_orig, encoding="utf-8")

            # Upside-down CUT templates (negated Z on CUT lines preserves shoelace area, must fail parabolic corner check!)
            flipped_cut_lines = dxf_orig.splitlines()
            in_cut = False
            for li in range(0, len(flipped_cut_lines) - 1, 2):
                c_k, v_k = flipped_cut_lines[li].strip(), flipped_cut_lines[li + 1].strip()
                if c_k == "0":
                    in_cut = False
                elif c_k == "8" and v_k == "CUT":
                    in_cut = True
                elif in_cut and c_k in ("20", "21"):
                    flipped_cut_lines[li + 1] = f"{-float(v_k):.5f}"
            with self.assertRaisesRegex(AssertionError, r"do not match parabolic voussoir corners"):
                parse_and_audit_x03_dxf("\n".join(flipped_cut_lines) + "\n")

            # Injected non-LINE entity, unexpected LINE layer, and missing ENDSEC before EOF all fail closed
            injected_circle = dxf_orig.replace("0\nENDSEC\n0\nEOF", "0\nCIRCLE\n8\nCUT\n10\n0.0\n20\n0.0\n40\n5.0\n0\nENDSEC\n0\nEOF", 1)
            with self.assertRaisesRegex(AssertionError, r"unexpected non-LINE entity 'CIRCLE'"):
                parse_and_audit_x03_dxf(injected_circle)

            valley_line = dxf_orig.replace("8\nMOUNTAIN", "8\nVALLEY", 1)
            with self.assertRaisesRegex(AssertionError, r"LINE on unexpected layer 'VALLEY'"):
                parse_and_audit_x03_dxf(valley_line)

            unclosed_sec = dxf_orig.replace("0\nENDSEC\n0\nEOF", "0\nEOF", 1)
            with self.assertRaisesRegex(AssertionError, r"unclosed SECTION 'ENTITIES' before EOF"):
                parse_and_audit_x03_dxf(unclosed_sec)

            with self.assertRaisesRegex(AssertionError, r"shoelace extruded volume .* disagrees with 3D volume"):
                parse_and_audit_x03_dxf(dxf_orig, expected_volume_mm3=1500000000.0)

            # Spoofed derived telemetry in manifest["parameters"] fails closed
            for bad_field, bad_val in (("extrados_area_m2", 999.0), ("bay_passive_cooling_W", -500.0), ("heyman_kern_limit_mm", 999.0)):
                bad_manifest = json.loads(json.dumps(self.manifest))
                bad_manifest["parameters"][bad_field] = bad_val
                with self.assertRaisesRegex(AssertionError, r"manifest derived parameters disagree"):
                    run_x03_vault_checks(fdir, bad_manifest)

    def test_folio_rule5_readout_parity_and_node_esm_exports(self) -> None:
        f = x03_folio.FOLIO
        dumped = json.dumps(f, ensure_ascii=False).lower()
        for forbidden_phrase in (
            "production-ready",
            "sign-off",
            "complete structural authority",
            "ensuring constructability",
            "six-figure",
            "thousands of dollars",
            "breakthrough",
        ):
            self.assertNotIn(forbidden_phrase, dumped)

        self.assertIn("explanation, not a design method", f["act1_body"])
        self.assertIn("none of its numbers or files may be used on a real structure", f["act1_body"].lower())
        self.assertIn("none of its numbers or files may be used on a real structure", f["act1_plain_bridge"].lower())
        self.assertIn("no un método de diseño estructural", f["plain_es"].lower())
        self.assertIn("ninguna de sus cifras o archivos puede usarse en una estructura real", f["plain_es"].lower())
        self.assertIn("not a structural design method", f["rules"][0])
        self.assertIn("none of their numbers or files may be used on a real structure", f["rules"][0])
        self.assertIn("Where the analogy stops:", f["act2_analogy"])

        # Zero rounded 66.7 mm upper-bound claims (exact t/6 = 400/6 = 66.6667 mm -> 66.67 mm) and exact HTML5 range step alignment
        self.assertNotIn("66.7", dumped)
        for sl in f["sliders"]:
            self.assertEqual((sl["value"] - sl["min"]) % sl["step"], 0, f"HTML5 range step mismatch on {sl['id']}")
            self.assertEqual((sl["max"] - sl["min"]) % sl["step"], 0, f"HTML5 range max step mismatch on {sl['id']}")

        # SSR readout values match runtime glb-viewer.mjs baseline (p0=2000, p1=18), and Readout 1 stays invariant
        self.assertEqual(f["readouts"][0]["value"], "V=56, E=126, F=84 · χ=14")
        self.assertEqual(f["readouts"][1]["value"], "H = 27.0 kN · |e| = 18.0 ≤ 66.67 mm")
        self.assertEqual(f["readouts"][2]["value"], "q_net = 98.4 W/m² · ΔT_eq = −7.08 °C")
        self.assertEqual(f["readouts"][3]["value"], "GLB · STEP · 3MF · DXF PASS")

        mjs_path = ROOT / "src" / "modules" / "glb-viewer.mjs"
        mjs_txt = mjs_path.read_text(encoding="utf-8")
        self.assertNotIn("V=56, E=126, F=84 · KERN BREACH", mjs_txt)
        self.assertIn("const kernLimit = 400.0 / 6.0;", mjs_txt)
        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("SKIPPED Node ESM X.03 round-trip: node is not on PATH")

        js_harness = (
            "import fs from 'node:fs';\n"
            f"import {{ parseGlbBuffer, buildParametricMesh, encodeCustomGlbBuffer, encodeCustomStepString, encodeCustomDxfString }} from {json.dumps(mjs_path.as_uri())};\n"
            f"const raw = fs.readFileSync({json.dumps(str(self.files_dir / 'x03_artifact.glb'))});\n"
            "const ab = raw.buffer.slice(raw.byteOffset, raw.byteOffset + raw.byteLength);\n"
            "const parsed = parseGlbBuffer(ab);\n"
            "const m2000 = buildParametricMesh(parsed, [1, 1, 1], 'x03', 2000, 18);\n"
            "const m2500 = buildParametricMesh(parsed, [1, 1, 1], 'x03', 2500, 95);\n"
            "const glb2000 = encodeCustomGlbBuffer(parsed, [1, 1, 1], 'x03', 2000, 18);\n"
            "const dv = new DataView(glb2000);\n"
            "const c0Len = dv.getUint32(12, true);\n"
            "const gltf2000 = JSON.parse(new TextDecoder().decode(new Uint8Array(glb2000, 20, c0Len)));\n"
            "const p2000 = parseGlbBuffer(glb2000);\n"
            "const exactAccessorBounds = [0, 1, 2].every((d) => gltf2000.accessors[0].min[d] === p2000.bmin[d] && gltf2000.accessors[0].max[d] === p2000.bmax[d]);\n"
            "const glb2500 = encodeCustomGlbBuffer(parsed, [1, 1, 1], 'x03', 2500, 95);\n"
            "const parsed2500 = parseGlbBuffer(glb2500);\n"
            "const step2500 = encodeCustomStepString(parsed, [1, 1, 1], 'x03', 2500, 95);\n"
            "const dxf2500 = encodeCustomDxfString(parsed, [1, 1, 1], 'x03', 2500, 95);\n"
            "process.stdout.write(JSON.stringify({v2000: m2000.signedVolume, v2500: m2500.signedVolume, glbV2500: parsed2500.signedVolume, bmin2500: m2500.bmin, bmax2500: m2500.bmax, exactAccessorBounds}) + '\\n===STEP===\\n' + step2500 + '\\n===DXF===\\n' + dxf2500);\n"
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
        step_2500, dxf_2500 = rest.split("\n===DXF===\n", 1)
        meta = json.loads(meta_str)

        arch_2000 = build_parametric_x03_arch(rise_mm=2000.0)
        arch_2500 = build_parametric_x03_arch(rise_mm=2500.0)
        # Float32Array vertex buffer quantization on ~1.93e9 mm^3 is ~1.8e-7 relative (~340 mm^3)
        for js_vol, exp_v in (
            (meta["v2000"], arch_2000["analytical_volume_mm3"]),
            (meta["v2500"], arch_2500["analytical_volume_mm3"]),
            (meta["glbV2500"], arch_2500["analytical_volume_mm3"]),
        ):
            self.assertLess(abs(js_vol - exp_v) / exp_v, 1e-6)
        self.assertTrue(meta["exactAccessorBounds"])
        # Eccentricity p1 = 95 must NOT stretch bay width b = 600 mm (y in [-300, +300])
        self.assertAlmostEqual(meta["bmin2500"][1], -300.0, places=3)
        self.assertAlmostEqual(meta["bmax2500"][1], 300.0, places=3)

        s_verts, s_tris, _ = parse_step_faceted_brep(step_2500)
        s_blocks = verify_multi_voussoir_hexahedra(s_verts, s_tris, 7, "X.03 JS-exported STEP")
        self.assertLess(
            abs(s_blocks["total_signed_volume_mm3"] - arch_2500["analytical_volume_mm3"])
            / arch_2500["analytical_volume_mm3"],
            1e-6,
        )

        dxf_check = parse_and_audit_x03_dxf(
            dxf_2500,
            span_mm=6000.0,
            rise_mm=2500.0,
            width_mm=600.0,
            n_voussoirs=7,
            expected_volume_mm3=arch_2500["analytical_volume_mm3"],
        )
        self.assertEqual(dxf_check["dxf_closed_quads"], 7)
        self.assertEqual(dxf_check["dxf_mountain_chords"], 7)


if __name__ == "__main__":
    unittest.main()
