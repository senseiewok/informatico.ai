#!/usr/bin/env python3
"""Parity, planted-defect, negative-control, and Node ES-module solver tests for Folio M.18."""
from __future__ import annotations

import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from tools.folios.math import m18  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m18" / "verify_m18_distinct_distances.py"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
SKILL_MD = ROOT / "skills" / "math" / "m18" / "SKILL.md"
PAGES = (
    ROOT / "src" / "math" / "m18" / "index.html",
    ROOT / "src" / "es-mx" / "math" / "m18" / "index.html",
)


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m18_distinct_distances", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class M18DistinctDistancesParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_square_and_eisenstein_hexagonal_norms_and_rhombus_control(self) -> None:
        sq5 = self.v.square_grid_metrics(5)
        self.assertEqual(sq5["points"], 25)
        self.assertEqual(sq5["distinct_distances"], 14)
        self.assertEqual(sq5["collision_count"], 0)

        sq6 = self.v.square_grid_metrics(6)
        self.assertEqual(sq6["points"], 36)
        self.assertEqual(sq6["distinct_distances"], 19)
        self.assertEqual(sq6["collisions"][25], [(0, 5), (3, 4)])
        self.assertEqual(sq6["equal_length_quadruples"], 115120)
        self.assertEqual(sq6["cauchy_schwarz_floor"], 14)
        self.assertEqual(sq6["two_circle_floor"], 5)
        self.assertAlmostEqual(sq6["erdos_norm_ratio"], 0.999093, places=5)

        sq10 = self.v.square_grid_metrics(10)
        self.assertEqual(sq10["points"], 100)
        self.assertEqual(sq10["distinct_distances"], 50)
        self.assertAlmostEqual(sq10["erdos_norm_ratio"], 1.072983, places=5)

        hex3 = self.v.eisenstein_hex_metrics(3)
        self.assertEqual(hex3["points"], 37)
        self.assertEqual(hex3["distinct_distances"], 15)
        self.assertTrue(hex3["difference_disk_matches"])
        self.assertEqual(hex3["equal_length_quadruples"], 175248)
        self.assertEqual(hex3["cauchy_schwarz_floor"], 11)
        self.assertAlmostEqual(hex3["erdos_norm_ratio"], 0.770368, places=5)

        rhomb6 = self.v.unclipped_rhombus_distances(6)
        self.assertEqual(rhomb6, 20)
        self.assertLess(hex3["distinct_distances"], sq6["distinct_distances"])
        self.assertLess(sq6["distinct_distances"], rhomb6)

        hex5 = self.v.eisenstein_hex_metrics(5)
        self.assertEqual(hex5["points"], 91)
        self.assertEqual(hex5["distinct_distances"], 34)
        self.assertAlmostEqual(hex5["erdos_norm_ratio"], 0.793537, places=5)

        hex10 = self.v.eisenstein_hex_metrics(10)
        self.assertEqual(hex10["points"], 331)
        self.assertEqual(hex10["distinct_distances"], 109)
        self.assertAlmostEqual(hex10["erdos_norm_ratio"], 109.0 * math.sqrt(math.log(331.0)) / 331.0, places=6)

    def test_elekes_sharir_rational_3d_line_lifting_bijection(self) -> None:
        lift = self.v.verify_elekes_sharir_lift(3)
        self.assertEqual(lift["points"], 9)
        self.assertEqual(lift["ordered_pairs"], 72)
        self.assertEqual(lift["pair_quadruples_checked"], 5184)
        self.assertEqual(lift["equal_length_quadruples"], 1248)
        self.assertEqual(lift["proper_rotations_finite_z"], 968)
        self.assertEqual(lift["half_turns_at_z0"], 280)
        self.assertEqual(lift["pure_translations_at_infinity"], 280)
        self.assertEqual(lift["false_intersections"], 0)
        self.assertEqual(lift["bijection_mismatches"], 0)

    def test_crossing_bound_density_guard_and_negative_inputs_raise_expected_messages(self) -> None:
        self.assertEqual(self.v.crossing_lower_bound(4, 6), 0.0)
        self.assertEqual(self.v.crossing_lower_bound(7, 21), 6.0)
        self.assertAlmostEqual(self.v.crossing_lower_bound(20, 190), (190 ** 3) / (64.0 * 400.0), places=9)

        with self.assertRaisesRegex(ValueError, r"Point count n must be an integer >= 2"):
            self.v.two_circle_floor(1)
        with self.assertRaisesRegex(ValueError, r"Point count n must be an integer >= 2"):
            self.v.two_circle_floor(True)
        with self.assertRaisesRegex(ValueError, r"Scaling curves require an integer point count n >= 4"):
            self.v.scaling_reference_curves(3)
        with self.assertRaisesRegex(ValueError, r"Square grid side m must be an integer >= 2"):
            self.v.square_grid_metrics(1)
        with self.assertRaisesRegex(ValueError, r"Rhombus side m must be an integer >= 2"):
            self.v.unclipped_rhombus_distances(1)
        with self.assertRaisesRegex(ValueError, r"Hexagon radius R must be an integer >= 1"):
            self.v.eisenstein_hex_metrics(0)
        with self.assertRaisesRegex(ValueError, r"Crossing bound requires integer vertices >= 3 and edges >= 0"):
            self.v.crossing_lower_bound(2, 1)
        with self.assertRaisesRegex(ValueError, r"Lift grid side must be an integer >= 2"):
            self.v.verify_elekes_sharir_lift(1)

    def test_cli_verifier_and_all_planted_defects(self) -> None:
        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

        for flag in (
            "--planted-defect",
            "--planted-defect=euclidean-on-axial",
            "--planted-defect=crossing-below-4v",
        ):
            bad = subprocess.run(
                [sys.executable, "-X", "utf8", str(VERIFIER), flag],
                capture_output=True, text=True, encoding="utf-8", timeout=30,
            )
            self.assertNotEqual(bad.returncode, 0, flag)
            self.assertEqual(json.loads(bad.stdout)["status"], "FAIL", flag)

    def test_scite_cache_and_skill_parity_and_built_pages(self) -> None:
        self.assertEqual(self.v.two_circle_floor(2 * (94906265 ** 2) + 3), 94906266)
        with self.assertRaisesRegex(ValueError, r"Distinct endpoints"):
            self.v.lift_line_intersection_exact((0, 0), (1, 0), (0, 0), (2, 0))

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        s_gk = cache["scite:10.4007/annals.2015.181.1.2"]
        for key in ("citing_publications", "supporting", "mentioning", "contrasting", "retracted"):
            self.assertEqual(s_gk[key], m18.FOLIO["scite"][key])
        self.assertNotEqual(
            m18.FOLIO["scite"]["citing_publications"],
            m18.FOLIO["scite"]["supporting"] + m18.FOLIO["scite"]["mentioning"] + m18.FOLIO["scite"]["contrasting"],
        )

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        for r in m18.FOLIO["readouts"]:
            self.assertIn(r["value"], skill_txt)

        for page in PAGES:
            self.assertTrue(page.is_file(), page)
            txt = page.read_text(encoding="utf-8")
            for r in m18.FOLIO["readouts"]:
                self.assertIn(r["value"], txt, page)
            nodes = re.findall(r'<circle\b[^>]*data-h3-node="1"', txt)
            self.assertEqual(len(nodes), 37, page)

    def test_node_es_module_solver_parity(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node runtime unavailable")
        solvers_uri = SOLVERS_JS.resolve().as_uri()
        cases = [(6, 3), (5, 2), (10, 5), (20, 10)]
        harness = f"""
class El {{
  constructor(id, value = '') {{
    this.id = id;
    this.value = String(value);
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const liveBadge = new El('tp-m18-live-badge');
const nodes = {{
  'tp-math-prime': new El('tp-math-prime', '6'),
  'tp-math-clause': new El('tp-math-clause', '3'),
  'tp-math-prime-val': new El('tp-math-prime-val'),
  'tp-math-clause-val': new El('tp-math-clause-val'),
  'tp-inline-prime': new El('tp-inline-prime'),
  'tp-readout-barrier': new El('tp-readout-barrier'),
  'tp-readout-flux': new El('tp-readout-flux'),
  'tp-readout-eth': new El('tp-readout-eth'),
  'tp-readout-qed': new El('tp-readout-qed'),
  'tp-readout-qed-box': new El('tp-readout-qed-box'),
  'tp-m18-sq-bar': new El('tp-m18-sq-bar'),
  'tp-m18-hex-bar': new El('tp-m18-hex-bar'),
  'tp-m18-rhomb-bar': new El('tp-m18-rhomb-bar'),
  'tp-m18-gk-bar': new El('tp-m18-gk-bar'),
  'tp-m18-sq-lbl': new El('tp-m18-sq-lbl'),
  'tp-m18-hex-lbl': new El('tp-m18-hex-lbl'),
  'tp-m18-rhomb-lbl': new El('tp-m18-rhomb-lbl'),
  'tp-m18-gk-lbl': new El('tp-m18-gk-lbl'),
  'tp-m18-status-lbl': new El('tp-m18-status-lbl'),
}};
globalThis.window = {{ location: {{ pathname: '/math/m18/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm18' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm18' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  pLabel: nodes['tp-math-prime-val'].textContent,
  cLabel: nodes['tp-math-clause-val'].textContent,
  inlineP: nodes['tp-inline-prime'].textContent,
  r0: nodes['tp-readout-barrier'].textContent,
  r1: nodes['tp-readout-flux'].textContent,
  r2: nodes['tp-readout-eth'].textContent,
  r3: nodes['tp-readout-qed'].textContent,
  alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
  sqBarY: nodes['tp-m18-sq-bar'].getAttribute('y'),
  sqBarH: nodes['tp-m18-sq-bar'].getAttribute('height'),
  hexBarY: nodes['tp-m18-hex-bar'].getAttribute('y'),
  hexBarH: nodes['tp-m18-hex-bar'].getAttribute('height'),
  rhombBarY: nodes['tp-m18-rhomb-bar'].getAttribute('y'),
  rhombBarH: nodes['tp-m18-rhomb-bar'].getAttribute('height'),
  gkBarY: nodes['tp-m18-gk-bar'].getAttribute('y'),
  gkBarH: nodes['tp-m18-gk-bar'].getAttribute('height'),
  status: nodes['tp-m18-status-lbl'].textContent,
}});
const out = {{ init: snap(), rows: [] }};
for (const [mVal, rVal] of {json.dumps(cases)}) {{
  nodes['tp-math-prime'].value = String(mVal);
  nodes['tp-math-clause'].value = String(rVal);
  nodes['tp-math-prime'].listeners['input']();
  out.rows.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True, text=True, encoding="utf-8", timeout=20, check=True,
        )
        payload = json.loads(proc.stdout)
        init = payload["init"]
        self.assertEqual(init["pLabel"], "m = 6")
        self.assertEqual(init["cLabel"], "R = 3")
        self.assertEqual(init["inlineP"], "m = 6")
        for idx in range(4):
            self.assertEqual(init[f"r{idx}"], m18.FOLIO["readouts"][idx]["value"])
        self.assertEqual(init["alert"], "false")
        self.assertEqual(init["badge"], f"[LIVE M18] {m18.FOLIO['readouts'][0]['value']}")

        svg_src = m18.LONGFORM_DATA["svg"]
        self.assertIn(f'id="tp-m18-sq-bar" x="364" y="{init["sqBarY"]}" width="52" height="{init["sqBarH"]}"', svg_src)
        self.assertIn(f'id="tp-m18-hex-bar" x="438" y="{init["hexBarY"]}" width="52" height="{init["hexBarH"]}"', svg_src)
        self.assertIn(f'id="tp-m18-rhomb-bar" x="512" y="{init["rhombBarY"]}" width="52" height="{init["rhombBarH"]}"', svg_src)
        self.assertIn(f'id="tp-m18-gk-bar" x="586" y="{init["gkBarY"]}" width="52" height="{init["gkBarH"]}"', svg_src)
        self.assertIn(f'>{init["status"]}</text>', svg_src)

        for idx, (m_val, r_val) in enumerate(cases):
            sq = self.v.square_grid_metrics(m_val)
            hx = self.v.eisenstein_hex_metrics(r_val)
            rh = self.v.unclipped_rhombus_distances(m_val)
            cv = self.v.scaling_reference_curves(hx["points"])
            row = payload["rows"][idx]
            self.assertEqual(
                row["r0"],
                f"S_{m_val} ({sq['points']} pts): D_sq = {sq['distinct_distances']} · D_sq √(ln n)/n = {sq['erdos_norm_ratio']:.4f} · floor ⌈√((n−2)/2)⌉ = {sq['two_circle_floor']}",
            )
            self.assertEqual(
                row["r1"],
                f"H_{r_val} ({hx['points']} pts): D_hex = {hx['distinct_distances']} · D_hex √(ln n)/n = {hx['erdos_norm_ratio']:.4f} (unclipped {m_val}×{m_val} rhombus: {rh})",
            )
            self.assertEqual(
                row["r2"],
                f"c = 1 curves (n = {hx['points']}): n^(4/5) = {cv['szekely_n_4_5']:.4f} · n/ln n = {cv['guth_katz_unit']:.4f} · √(ln n) = {cv['sqrt_ln_n']:.4f}",
            )


if __name__ == "__main__":
    unittest.main()
