#!/usr/bin/env python3
"""Parity and negative-control tests for Toolbox X.04 (Miura-Ori GLB/3MF/DXF)."""

from __future__ import annotations

import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from toolchain_uga import parse_glb, verify_folio_assets  # noqa: E402
from toolchain_x04_checks import (  # noqa: E402
    NS_3MF_CORE,
    audit_miura_dxf_crease_pattern,
    compute_independent_cavalieri_volume,
    parse_dxf_header_and_lines,
    parse_x04_3mf_mesh,
    run_x04_origami_checks,
)


def evaluate_x04_browser_readouts(gamma_deg: float, thickness_mm: float, knockout: bool = False) -> dict[str, object]:
    """Mirror src/modules/glb-viewer.mjs lines 1183-1187 and 1263-1273 for X.04."""
    c_base = max(0.15, math.cos(math.radians(78.0)))
    c_now = max(0.15, math.cos(math.radians(gamma_deg)))
    scale = (c_now / c_base, 1.0, thickness_mm / 6.0)
    obtuse = 108.0 if knockout else (180.0 - gamma_deg)
    kawasaki = gamma_deg - obtuse + (180.0 - gamma_deg) - gamma_deg
    vol = 24000.0 * thickness_mm
    passed = (not knockout) and abs(kawasaki) < 1e-4
    return {
        "scale": scale,
        "obtuse_deg": obtuse,
        "kawasaki_deg": kawasaki,
        "volume_mm3": vol,
        "pass": passed,
    }


class X04OrigamiParityTests(unittest.TestCase):
    FILES_DIR = ROOT / "src" / "toolchain" / "x04" / "files"
    MAKE_SCRIPT = ROOT / "skills" / "toolchain" / "x04" / "make_x04.py"

    def test_committed_x04_verifier_passes_with_origami_checks(self) -> None:
        res = verify_folio_assets(
            slug="x04",
            files_dir=self.FILES_DIR,
            script_path=self.MAKE_SCRIPT,
            planted_defect_only=False,
        )
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["verified_files"], ["x04_artifact.glb", "x04_artifact.3mf", "x04_artifact.dxf"])
        self.assertEqual(res["geometry_checks"]["vertices"], 18)
        self.assertEqual(res["geometry_checks"]["edges"], 48)
        self.assertEqual(res["geometry_checks"]["faces"], 32)
        self.assertEqual(res["geometry_checks"]["euler_characteristic"], 2)
        self.assertAlmostEqual(res["geometry_checks"]["signed_volume_mm3"], 144000.0, places=3)

        oc = res["x04_origami_checks"]
        self.assertEqual(oc["dxf_acadver"], "AC1015")
        self.assertEqual(oc["dxf_insunits"], 4)
        self.assertEqual(oc["dxf_kawasaki_knockout"], "REJECTED_AS_EXPECTED")
        self.assertEqual(oc["threemf_vertices"], 18)
        self.assertEqual(oc["threemf_faces"], 32)
        self.assertAlmostEqual(oc["threemf_signed_volume_mm3"], 144000.0, places=3)
        self.assertAlmostEqual(oc["cavalieri_independent_check"]["projected_area_xy_mm2"], 24000.0, places=3)
        self.assertAlmostEqual(oc["cavalieri_independent_check"]["uniform_z_thickness_mm"], 6.0, places=3)
        self.assertAlmostEqual(oc["cavalieri_independent_check"]["cavalieri_volume_mm3"], 144000.0, places=3)

        audit = oc["dxf_crease_audit"]
        self.assertEqual(audit["layer_line_counts"], {"CUT": 8, "MOUNTAIN": 3, "VALLEY": 1})
        self.assertAlmostEqual(audit["kawasaki_alternating_sum_deg"], 0.0, places=4)
        self.assertEqual(audit["maekawa_abs_diff"], 2)
        self.assertEqual(sorted(round(a, 2) for a in audit["sector_angles_deg"]), [78.0, 78.0, 102.0, 102.0])

    def test_planted_defect_mode_raises_explicit_error(self) -> None:
        with self.assertRaisesRegex(AssertionError, r"PLANTED_DEFECT_CAUGHT.*Kawasaki"):
            verify_folio_assets(
                slug="x04",
                files_dir=self.FILES_DIR,
                script_path=self.MAKE_SCRIPT,
                planted_defect_only=True,
            )

    def test_negative_controls_reject_dxf_3mf_and_cavalieri_defects(self) -> None:
        dxf_txt = (self.FILES_DIR / "x04_artifact.dxf").read_text(encoding="utf-8")
        parsed = parse_dxf_header_and_lines(dxf_txt)

        # 1. Perturb one interior crease ray by +6 deg -> Kawasaki must fail
        bad_kawasaki = list(parsed["lines"])
        for idx, (layer, x0, y0, x1, y1) in enumerate(bad_kawasaki):
            if layer == "MOUNTAIN" and abs(y0 - 75.0) < 1e-2 and abs(y1 - 150.0) < 1e-2:
                r = math.hypot(x1 - x0, y1 - y0)
                rad = math.radians(108.0)
                bad_kawasaki[idx] = (layer, x0, y0, x0 + r * math.cos(rad), y0 + r * math.sin(rad))
                break
        with self.assertRaisesRegex(AssertionError, r"Kawasaki alternating sum violated"):
            audit_miura_dxf_crease_pattern(bad_kawasaki, expected_gamma_deg=78.0)

        # 2. Drop the VALLEY crease -> crease count must fail
        missing_valley = [ln for ln in parsed["lines"] if ln[0] != "VALLEY"]
        with self.assertRaisesRegex(AssertionError, r"crease LINE count"):
            audit_miura_dxf_crease_pattern(missing_valley, expected_gamma_deg=78.0)

        # 3. Flip VALLEY into MOUNTAIN -> reaches Maekawa parity check at interior vertex
        all_mountain = [("MOUNTAIN" if ln[0] == "VALLEY" else ln[0], ln[1], ln[2], ln[3], ln[4]) for ln in parsed["lines"]]
        with self.assertRaisesRegex(AssertionError, r"Maekawa parity violated"):
            audit_miura_dxf_crease_pattern(all_mountain, expected_gamma_deg=78.0)

        # 4. Break CUT perimeter closure -> CUT loop check must fail
        open_cut = list(parsed["lines"])
        for idx, (layer, x0, y0, x1, y1) in enumerate(open_cut):
            if layer == "CUT":
                open_cut[idx] = (layer, x0, y0, x1 + 5.0, y1)
                break
        with self.assertRaisesRegex(AssertionError, r"CUT perimeter is not a closed 8-vertex loop"):
            audit_miura_dxf_crease_pattern(open_cut, expected_gamma_deg=78.0)

        # 5. Non-LINE entity and non-zero Z in DXF -> parser must reject
        bad_entity_dxf = dxf_txt.replace("0\nLINE\n", "0\nCIRCLE\n", 1)
        with self.assertRaisesRegex(AssertionError, r"unexpected non-LINE entity 'CIRCLE'"):
            parse_dxf_header_and_lines(bad_entity_dxf)
        bad_z_dxf = dxf_txt.replace("30\n0.00000\n", "30\n5.00000\n", 1)
        with self.assertRaisesRegex(AssertionError, r"non-planar Z coordinate"):
            parse_dxf_header_and_lines(bad_z_dxf)

        # 6. 3MF NaN vertex, empty <build/>, and unexpected <item transform> -> must reject
        nan_3mf = (
            f'<model unit="millimeter" xmlns="{NS_3MF_CORE}"><resources><object id="1" type="model">'
            '<mesh><vertices><vertex x="NaN" y="0" z="0"/></vertices><triangles/></mesh></object></resources>'
            '<build><item objectid="1"/></build></model>'
        ).encode("utf-8")
        with self.assertRaisesRegex(AssertionError, r"non-finite vertex"):
            parse_x04_3mf_mesh(nan_3mf)

        empty_build_3mf = (
            f'<model unit="millimeter" xmlns="{NS_3MF_CORE}"><resources><object id="1" type="model">'
            '<mesh><vertices><vertex x="0" y="0" z="0"/></vertices><triangles/></mesh></object></resources>'
            '<build/></model>'
        ).encode("utf-8")
        with self.assertRaisesRegex(AssertionError, r"<build> expected exactly 1 <item>"):
            parse_x04_3mf_mesh(empty_build_3mf)

        transformed_3mf = (
            f'<model unit="millimeter" xmlns="{NS_3MF_CORE}"><resources><object id="1" type="model">'
            '<mesh><vertices><vertex x="0" y="0" z="0"/></vertices><triangles/></mesh></object></resources>'
            '<build><item objectid="1" transform="2 0 0 0 2 0 0 0 2 0 0 0"/></build></model>'
        ).encode("utf-8")
        with self.assertRaisesRegex(AssertionError, r"unexpected transform"):
            parse_x04_3mf_mesh(transformed_3mf)

        # 7. Non-uniform vertical Z offset and flipped top-sheet triangle -> Cavalieri must reject
        glb = parse_glb((self.FILES_DIR / "x04_artifact.glb").read_bytes())
        bad_verts = list(glb["vertices"])
        v0 = bad_verts[0]
        bad_verts[0] = (v0[0], v0[1], v0[2] + 2.0)
        with self.assertRaisesRegex(AssertionError, r"vertical Z-offset is not uniform"):
            compute_independent_cavalieri_volume(bad_verts, glb["triangles"])

        flipped_top_tris = list(glb["triangles"])
        a, b, c = flipped_top_tris[0]
        flipped_top_tris[0] = (a, c, b)
        with self.assertRaisesRegex(AssertionError, r"not \+Z-facing"):
            compute_independent_cavalieri_volume(glb["vertices"], flipped_top_tris)

    def test_browser_slider_and_knockout_parity(self) -> None:
        base = evaluate_x04_browser_readouts(78.0, 6.0, knockout=False)
        self.assertTrue(base["pass"])
        self.assertAlmostEqual(base["kawasaki_deg"], 0.0, places=6)
        self.assertAlmostEqual(base["volume_mm3"], 144000.0, places=4)
        self.assertEqual(base["scale"], (1.0, 1.0, 1.0))

        ko = evaluate_x04_browser_readouts(78.0, 6.0, knockout=True)
        self.assertFalse(ko["pass"])
        self.assertAlmostEqual(ko["obtuse_deg"], 108.0, places=6)
        self.assertAlmostEqual(ko["kawasaki_deg"], -6.0, places=6)

        clamped = evaluate_x04_browser_readouts(85.0, 12.0, knockout=False)
        self.assertTrue(clamped["pass"])
        self.assertAlmostEqual(clamped["scale"][0], 0.15 / math.cos(math.radians(78.0)), places=6)
        self.assertAlmostEqual(clamped["scale"][2], 2.0, places=6)
        self.assertAlmostEqual(clamped["volume_mm3"], 288000.0, places=4)

    def test_built_html_discloses_boundary_and_three_formats_only(self) -> None:
        en_html = (ROOT / "src" / "toolchain" / "x04" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "toolchain" / "x04" / "index.html").read_text(encoding="utf-8")
        self.assertIn("explanation, not a design method", en_html)
        self.assertIn("explicación, no un método de diseño", es_html)
        self.assertIn("max(0.15, cos(γ))/cos(78°)", en_html)
        self.assertIn("max(0.15, cos(γ))/cos(78°)", es_html)
        self.assertIn("connecting discrete geometric constraints to folded-sheet mechanisms", en_html)
        self.assertIn("ligando restricciones angulares discretas con mecanismos plegados", es_html)
        self.assertNotIn("sixty-eight percent", en_html.lower())
        self.assertNotIn("sesenta y ocho por ciento", es_html.lower())
        self.assertNotIn("import the solid STEP shell", en_html)
        self.assertNotIn("importa el sólido STEP", es_html)
        self.assertNotIn("absolute certainty", en_html.lower())
        self.assertNotIn("certeza absoluta", es_html.lower())

        manifest = json.loads((self.FILES_DIR / "manifest.json").read_text(encoding="utf-8"))
        glb = parse_glb((self.FILES_DIR / "x04_artifact.glb").read_bytes())
        oc = run_x04_origami_checks(self.FILES_DIR, manifest, glb["vertices"], glb["triangles"])
        self.assertEqual(oc["dxf_kawasaki_knockout"], "REJECTED_AS_EXPECTED")


if __name__ == "__main__":
    unittest.main()
