"""JS/Python parity and live-computation tests for ES.13 embedding-sieve predicates.

Verifies that `src/modules/cross-scale-essays.mjs` computes `disjointIntersections`,
`unmatchedInwardRays`, `zeroAreaFaces`, and `signedVolumeMm3` live from the mesh
coordinates rather than returning hardcoded branch constants:

1. Evaluates both the JS module (via Node.js) and the Python reference implementation
   (`tools/folios/essays/e13_embedding_steric_sieve.py`) across `w_in = 24, 34, 40, 42, 44, 46, 48` mm
   and asserts exact agreement on every field.
2. Positive controls against hardcoded branch constants:
   - Asserts counts vary across slider regimes (`24 -> (0, 0)`, `40 -> (58, 30)`, `42..48 -> (52, 28)`).
     Note: on the 5-cell conforming U-trough mesh, all four widths `w_in = 42, 44, 46, 48` mm share
     the same affine self-intersection chamber (`x_1 < 0 < 40 < x_2`), so the exact rational Python
     and JS predicates both genuinely yield `(52, 28)` while `signed_volume_mm3` varies strictly
     (`10440, 8880, 7320, 5760`).
   - Feeds non-U-trough custom meshes (clean tetrahedron, intersecting triangle pair, and a
     vertex-perturbed U-trough producing counts outside `{0, 52, 58}` and `{0, 28, 30}`) directly
     into JS `auditTriangleMesh` and Python `audit_triangle_mesh` and asserts exact parity.
   - Asserts `src/modules/cross-scale-essays.mjs` contains no hardcoded `isPinch ? 58` /
     `isSelfInt ? 52` / `isPinch ? 30` / `isSelfInt ? 28` branch constants.
"""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays import e13_embedding_steric_sieve as e13  # noqa: E402

MODULE_PATH = ROOT / "src" / "modules" / "cross-scale-essays.mjs"


def _run_node(script: str) -> dict:
    proc = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(proc.stdout)


class E13SieveParityTests(unittest.TestCase):
    def test_js_python_exact_parity_over_slider_widths(self) -> None:
        widths = [24, 34, 40, 42, 44, 46, 48]
        mod_uri = MODULE_PATH.resolve().as_uri()
        js_out = _run_node(
            f"""
import {{ auditUChannelMesh }} from {json.dumps(mod_uri)};
const widths = {json.dumps(widths)};
const rows = {{}};
for (const w of widths) {{
  rows[String(w)] = auditUChannelMesh(w);
}}
console.log(JSON.stringify(rows));
"""
        )

        pairs_seen = set()
        vols_42_48 = []
        for w in widths:
            py = e13.audit_uchannel_embedding(w_in=w)
            js = js_out[str(w)]
            self.assertEqual(js["disjointIntersections"], py["disjoint_intersections"], f"w_in={w} disjoint")
            self.assertEqual(js["unmatchedInwardRays"], py["unmatched_inward_rays"], f"w_in={w} unmatched")
            self.assertEqual(js["zeroAreaFaces"], py["zero_area_faces"], f"w_in={w} zero_area")
            self.assertAlmostEqual(js["signedVolumeMm3"], py["signed_volume_mm3"], places=9, msg=f"w_in={w} vol")
            if py["complete_ray_min_mm"] is None:
                self.assertIsNone(js["completeRayMinMm"], f"w_in={w} completeRayMinMm")
            else:
                self.assertAlmostEqual(js["completeRayMinMm"], py["complete_ray_min_mm"], places=9)
            pairs_seen.add((js["disjointIntersections"], js["unmatchedInwardRays"]))
            if w in (42, 44, 46, 48):
                vols_42_48.append(js["signedVolumeMm3"])

        # Across slider regimes the predicate counts must not be constant.
        self.assertGreaterEqual(len(pairs_seen), 3, f"Expected >= 3 distinct (disjoint, unmatched) pairs: {pairs_seen}")
        self.assertIn((0, 0), pairs_seen)
        self.assertIn((58, 30), pairs_seen)
        self.assertIn((52, 28), pairs_seen)
        # Across w_in = 42, 44, 46, 48 mm signed volume varies strictly even though crossing topology is invariant.
        self.assertEqual(len(set(vols_42_48)), 4, f"Signed volume must vary across 42..48 mm: {vols_42_48}")

    def test_live_predicate_positive_control_on_custom_and_perturbed_meshes(self) -> None:
        # 1. Two disjoint triangles intersecting in 3-space -> exactly 1 disjoint hit.
        tri_verts = [
            (0, 0, 0), (4, 0, 0), (0, 4, 0),
            (1, 1, -2), (1, 1, 2), (3, 1, 0),
        ]
        tri_faces = [(0, 1, 2), (3, 4, 5)]

        # 2. Clean regular tetrahedron -> 0 disjoint hits, 0 unmatched rays.
        tet_verts = [(0, 0, 0), (4, 0, 0), (0, 4, 0), (0, 0, 4)]
        tet_faces = [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)]

        # 3. Vertex-perturbed U-trough (w_in=46, shifting one outer corner vertex) -> distinct non-table count.
        u_verts_f, u_faces = e13.build_uchannel_polyhedron(w_in=46)
        u_verts = [(float(v[0]), float(v[1]), float(v[2])) for v in u_verts_f]
        u_verts[0] = (18.0, u_verts[0][1], 20.0)
        u_verts_q = [(Fraction(str(v[0])), Fraction(str(v[1])), Fraction(str(v[2]))) for v in u_verts]

        cases = [
            ("intersecting_pair", tri_verts, tri_faces,
             [(Fraction(v[0]), Fraction(v[1]), Fraction(v[2])) for v in tri_verts]),
            ("tetrahedron", tet_verts, tet_faces,
             [(Fraction(v[0]), Fraction(v[1]), Fraction(v[2])) for v in tet_verts]),
            ("perturbed_uchannel", u_verts, u_faces, u_verts_q),
        ]

        mod_uri = MODULE_PATH.resolve().as_uri()
        payload = [{"name": name, "verts": verts, "faces": faces} for name, verts, faces, _ in cases]
        js_out = _run_node(
            f"""
import {{ auditTriangleMesh }} from {json.dumps(mod_uri)};
const cases = {json.dumps(payload)};
const out = {{}};
for (const c of cases) {{
  out[c.name] = auditTriangleMesh(c.verts, c.faces);
}}
console.log(JSON.stringify(out));
"""
        )

        for name, _, faces, verts_q in cases:
            py = e13.audit_triangle_mesh(verts_q, faces, probes={})
            js = js_out[name]
            self.assertEqual(js["disjointIntersections"], py["disjoint_intersections"], f"{name} disjoint")
            self.assertEqual(js["unmatchedInwardRays"], py["unmatched_inward_rays"], f"{name} unmatched")

        # Positive control: perturbed U-trough produces counts outside the old hardcoded lookup table {0, 52, 58}.
        self.assertEqual(js_out["intersecting_pair"]["disjointIntersections"], 1)
        self.assertEqual(js_out["tetrahedron"]["disjointIntersections"], 0)
        self.assertNotIn(
            js_out["perturbed_uchannel"]["disjointIntersections"],
            {0, 52, 58},
            "Perturbed mesh should yield a live count outside {0, 52, 58}",
        )

    def test_no_hardcoded_branch_constants_in_cross_scale_essays_module(self) -> None:
        src = MODULE_PATH.read_text(encoding="utf-8")
        self.assertNotRegex(src, r"isPinch\s*\?\s*58")
        self.assertNotRegex(src, r"isSelfInt\s*\?\s*52")
        self.assertNotRegex(src, r"isPinch\s*\?\s*30")
        self.assertNotRegex(src, r"isSelfInt\s*\?\s*28")
        self.assertIn("auditUChannelMesh(", src)


if __name__ == "__main__":
    unittest.main()
