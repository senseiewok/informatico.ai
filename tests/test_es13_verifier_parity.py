"""Deterministic parity, negative-control, and frontend observatory tests for ES.13 (`embedding-winding-steric-sieve`)."""
from __future__ import annotations

from fractions import Fraction
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "skills" / "essays" / "embedding-winding-steric-sieve"))

from folios.essays.e13_embedding_steric_sieve import (  # noqa: E402
    _strip_lean_comments,
    adjacent_triangles_intersect_improperly_exact,
    audit_triangle_mesh,
    audit_uchannel_embedding,
    build_uchannel_polyhedron,
    closed_triangles_intersect_exact,
    evaluate_steric_hydrogel_sieve,
    winding_number_ray_exact,
    winding_number_solid_angle,
)
from verify_essay_embedding_steric import run_verification  # noqa: E402


class ES13VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.13")
        self.assertEqual(report["lean_theorems"], 11)
        with self.assertRaisesRegex(
            AssertionError,
            r"self_int false-passed embedding or clearance",
        ):
            run_verification(planted_defect=True)

    def test_uchannel_regimes_and_pinch(self) -> None:
        r16 = audit_uchannel_embedding(w_in=16)
        r24 = audit_uchannel_embedding(w_in=24)
        r34 = audit_uchannel_embedding(w_in=34)
        r40 = audit_uchannel_embedding(w_in=40)
        r46 = audit_uchannel_embedding(w_in=46)

        self.assertEqual(r16["signed_volume_mm3"], 30720.0)
        self.assertTrue(r16["embedded_ok"])
        self.assertTrue(r16["clearance_ok"])
        self.assertEqual(r16["complete_ray_min_mm"], 10.0)

        self.assertEqual(r24["signed_volume_mm3"], 24480.0)
        self.assertEqual(r24["disjoint_intersections"], 0)
        self.assertEqual(r24["adjacent_improper_intersections"], 0)
        self.assertEqual(r24["unmatched_inward_rays"], 0)
        self.assertEqual(r24["complete_ray_min_mm"], 8.0)
        self.assertTrue(r24["embedded_ok"])
        self.assertTrue(r24["clearance_ok"])

        self.assertEqual(r34["signed_volume_mm3"], 16680.0)
        self.assertEqual(r34["disjoint_intersections"], 0)
        self.assertEqual(r34["adjacent_improper_intersections"], 0)
        self.assertEqual(r34["complete_ray_min_mm"], 3.0)
        self.assertTrue(r34["embedded_ok"])
        self.assertFalse(r34["clearance_ok"])

        self.assertEqual(r40["zero_area_faces"], 24)
        self.assertEqual(r40["disjoint_intersections"], 58)
        self.assertIsNone(r40["complete_ray_min_mm"])
        self.assertFalse(r40["embedded_ok"])

        self.assertEqual(r46["signed_volume_mm3"], 7320.0)
        self.assertEqual(r46["disjoint_intersections"], 52)
        self.assertEqual(r46["unmatched_inward_rays"], 28)
        self.assertIsNone(r46["complete_ray_min_mm"])
        self.assertEqual(r46["windings_ray"], {"floor_core": 1, "left_overlap": 0, "left_upper": -1, "channel_void": 0})
        self.assertFalse(r46["embedded_ok"])
        self.assertFalse(r46["clearance_ok"])

    def test_shared_vertex_pinched_bipyramid_self_intersection_caught(self) -> None:
        # Two triangles sharing apex 0 = (0, 0, 0) where segment (3 -> 4) pierces (0, 1, 2) strictly at (2, 0, 0):
        verts = [
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(4), Fraction(-2), Fraction(0)),
            (Fraction(4), Fraction(2), Fraction(0)),
            (Fraction(1), Fraction(0), Fraction(-2)),
            (Fraction(3), Fraction(0), Fraction(2)),
        ]
        faces = [(0, 1, 2), (0, 3, 4)]
        audit = audit_triangle_mesh(verts, faces, probes={}, t_req_mm=1.0)
        # Disjoint-only test reports 0 because vertex 0 is shared:
        self.assertEqual(audit["disjoint_intersections"], 0)
        # Shared-simplex improper intersection test catches the interior piercing through shared vertex 0:
        self.assertTrue(adjacent_triangles_intersect_improperly_exact(verts, faces[0], faces[1]))
        self.assertEqual(audit["adjacent_improper_intersections"], 1)
        self.assertFalse(audit["embedded_ok"])

        # Conversely, two ordinary faces sharing edge (0, 1) cleanly at 90 degrees have 0 improper intersections:
        clean_verts = [
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(4), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(4), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(4)),
        ]
        self.assertFalse(adjacent_triangles_intersect_improperly_exact(clean_verts, (0, 1, 2), (0, 3, 1)))
        self.assertFalse(
            closed_triangles_intersect_exact(
                (clean_verts[0], clean_verts[1], clean_verts[2]),
                ((Fraction(0), Fraction(0), Fraction(5)), (Fraction(1), Fraction(0), Fraction(5)), (Fraction(0), Fraction(1), Fraction(5))),
            )
        )

    def test_winding_query_on_mesh_boundary_raises_value_error(self) -> None:
        verts, faces = build_uchannel_polyhedron(w_in=24)
        verts_f = [(float(x), float(y), float(z)) for (x, y, z) in verts]
        # (20, 0, 0) lies directly on the z = 0 outer bottom face of the U-channel
        with self.assertRaisesRegex(
            ValueError,
            r"^Query point lies on a mesh face or edge; winding number undefined on boundary$",
        ):
            winding_number_ray_exact(verts, faces, (Fraction(20), Fraction(0), Fraction(0)))
        with self.assertRaisesRegex(
            ValueError,
            r"^Query point lies on a mesh face or edge; winding number undefined on boundary$",
        ):
            winding_number_solid_angle(verts_f, faces, (20.0, 0.0, 0.0))

    def test_invalid_geometry_and_pore_inputs_raise_value_error(self) -> None:
        with self.assertRaisesRegex(
            ValueError,
            r"^Outer block dimensions and inner slot width must be positive with 0 < t_floor < height$",
        ):
            build_uchannel_polyhedron(w_in=0)
        with self.assertRaisesRegex(
            ValueError,
            r"^Outer block dimensions and inner slot width must be positive with 0 < t_floor < height$",
        ):
            audit_uchannel_embedding(w_in=24, height=36, t_floor=36)
        with self.assertRaisesRegex(
            ValueError,
            r"^Particle diameter and mesh spacing must be positive$",
        ):
            evaluate_steric_hydrogel_sieve(d_p_nm=0.0, xi_nm=200.0)

    def test_disconnected_empty_and_isolated_vertex_meshes_fail_closed(self) -> None:
        # 1. Empty face list with 2 vertices satisfies V - E + F = 2, 3F = 2E, unpaired = 0, yet is not a closed 2-manifold:
        empty_audit = audit_triangle_mesh(
            [(Fraction(0), Fraction(0), Fraction(0)), (Fraction(1), Fraction(0), Fraction(0))],
            [],
            probes={},
            t_req_mm=1.0,
        )
        self.assertEqual(empty_audit["euler_chi"], 2)
        self.assertFalse(empty_audit["manifold_closed"])
        self.assertFalse(empty_audit["embedded_ok"])

        # 2. Valid U-trough + 1 unused isolated vertex fails vertex-link manifoldness:
        u_verts, u_faces = build_uchannel_polyhedron(w_in=24)
        iso_audit = audit_triangle_mesh(
            u_verts + [(Fraction(500), Fraction(0), Fraction(0))],
            u_faces,
            probes={},
            t_req_mm=1.0,
        )
        self.assertFalse(iso_audit["manifold_closed"])
        self.assertFalse(iso_audit["embedded_ok"])

        # 3. Disjoint union of U-trough (w_in=24) and a separate inverted tetrahedron far away fails connectedness:
        off = len(u_verts)
        tet_verts = [
            (Fraction(200), Fraction(0), Fraction(0)),
            (Fraction(204), Fraction(0), Fraction(0)),
            (Fraction(200), Fraction(4), Fraction(0)),
            (Fraction(200), Fraction(0), Fraction(4)),
        ]
        # Inverted orientation on the disjoint tetrahedron:
        tet_faces = [
            (off + 0, off + 1, off + 2),
            (off + 0, off + 3, off + 1),
            (off + 0, off + 2, off + 3),
            (off + 1, off + 3, off + 2),
        ]
        disjoint_union_audit = audit_triangle_mesh(
            u_verts + tet_verts,
            u_faces + tet_faces,
            probes={"floor_core": (Fraction(20), Fraction(0), Fraction(5))},
            t_req_mm=1.0,
        )
        self.assertGreater(disjoint_union_audit["signed_volume_mm3"], 0.0)
        self.assertEqual(disjoint_union_audit["disjoint_intersections"], 0)
        self.assertFalse(disjoint_union_audit["manifold_closed"])
        self.assertFalse(disjoint_union_audit["embedded_ok"])

    def test_single_pass_lean_comment_stripper_exposes_line_comment_trick(self) -> None:
        tricky = "-- /-\ntheorem sneaky : True := by sorry\n-- -/\n"
        stripped = _strip_lean_comments(tricky)
        self.assertIn("sorry", stripped)

    def test_frontend_mjs_embedding_sieve_dom_parity(self) -> None:
        mjs_url = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        harness = f"""
const listeners = {{}};
class FakeEl {{
  constructor(tag, attrs = {{}}) {{
    this.tag = tag;
    this.attrs = {{ ...attrs }};
    this.textContent = "";
    this.value = attrs.value || "";
    this.events = {{}};
  }}
  getAttribute(k) {{ return Object.prototype.hasOwnProperty.call(this.attrs, k) ? this.attrs[k] : null; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  hasAttribute(k) {{ return Object.prototype.hasOwnProperty.call(this.attrs, k); }}
  addEventListener(ev, fn) {{ (this.events[ev] = this.events[ev] || []).push(fn); }}
  trigger(ev) {{ (this.events[ev] || []).forEach((fn) => fn()); }}
}}
const winInput = new FakeEl("input", {{ value: "24" }});
const xiInput = new FakeEl("input", {{ value: "200" }});
const koBtn = new FakeEl("button", {{ "aria-pressed": "false" }});
const statusEl = new FakeEl("p");
const volBar = new FakeEl("rect");
const wallBar = new FakeEl("rect");
const leftWall = new FakeEl("rect");
const rightWall = new FakeEl("rect");
const gelCurve = new FakeEl("polyline");
const gelDot = new FakeEl("circle");
const readKeys = ["chamber_tag", "win", "twall", "xi", "vol", "wall", "gel", "wspec", "cgate", "pgate"];
const readEls = Object.fromEntries(readKeys.map((k) => [k, new FakeEl("span", {{ "data-cs-read": k }})]));
const instRoot = {{
  hasAttribute: (k) => Boolean(instRoot._ready && k === "data-cs-ready"),
  setAttribute: (k, v) => {{ if (k === "data-cs-ready") instRoot._ready = v; }},
  querySelector: (sel) => ({{
    '[data-cs-input="win"]': winInput,
    '[data-cs-input="xi"]': xiInput,
    '[data-cs-knockout]': koBtn,
    '[data-cs-status]': statusEl,
    '[data-cs-bar="vol"]': volBar,
    '[data-cs-bar="wall"]': wallBar,
    '[data-es-wall="left"]': leftWall,
    '[data-es-wall="right"]': rightWall,
    '[data-es-gel-curve]': gelCurve,
    '[data-es-gel-dot]': gelDot,
  }})[sel] || null,
  querySelectorAll: (sel) => sel === "[data-cs-read]" ? Object.values(readEls) : [],
}};
globalThis.document = {{
  documentElement: {{ lang: "en" }},
  querySelectorAll: (sel) => sel === '[data-cs-instrument="embedding_sieve"]' ? [instRoot] : [],
}};
globalThis.window = {{
  addEventListener: (ev, fn) => {{ (listeners[ev] = listeners[ev] || []).push(fn); }},
}};
await import({json.dumps(mjs_url)});
const snap = () => ({{
  win: readEls.win.textContent,
  twall: readEls.twall.textContent,
  vol: readEls.vol.textContent,
  wall: readEls.wall.textContent,
  cgate: readEls.cgate.textContent,
  pgate: readEls.pgate.textContent,
  state: statusEl.getAttribute("data-state"),
}});
const s24 = snap();
winInput.value = "46"; xiInput.value = "55"; winInput.trigger("input");
const s46 = snap();
koBtn.trigger("click");
const s46ko = snap();
globalThis.document.documentElement.lang = "es-MX";
(listeners["tp-lang-change"] || []).forEach((fn) => fn());
const s46es = snap();
console.log(JSON.stringify({{ s24, s46, s46ko, s46es }}));
"""
        res = subprocess.run(["node", "--input-type=module", "-e", harness], capture_output=True, text=True, encoding="utf-8", timeout=15)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        out = json.loads(res.stdout.strip())
        self.assertEqual(out["s24"]["win"], "24 mm")
        self.assertEqual(out["s24"]["twall"], "8.0 mm")
        self.assertIn("+24,480", out["s24"]["vol"])
        self.assertEqual(out["s24"]["state"], "pass")

        self.assertEqual(out["s46"]["win"], "46 mm")
        self.assertEqual(out["s46"]["twall"], "−3.0 mm")
        self.assertIn("+7,320", out["s46"]["vol"])
        self.assertIn("Rejected (52 hits)", out["s46"]["cgate"])
        self.assertIn("CAGED", out["s46"]["pgate"])
        self.assertEqual(out["s46"]["state"], "defect")

        self.assertIn("FALSE-PASS", out["s46ko"]["cgate"])
        self.assertIn("FALSE-PASS", out["s46ko"]["pgate"])
        self.assertIn("FALSO PASE", out["s46es"]["cgate"])


if __name__ == "__main__":
    unittest.main()
