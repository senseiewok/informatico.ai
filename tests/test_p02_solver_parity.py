#!/usr/bin/env python3
"""Solver parity, Sakaguchi-Kuramoto RK4 verification, negative-control, and bilingual tests for Folio P.02."""
from __future__ import annotations

import importlib.util
import json
import math
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.physics import p02  # noqa: E402

VERIFIER = ROOT / "skills" / "physics" / "p02" / "verify_p02_kuramoto_cilia.py"
SKILL_MD = ROOT / "skills" / "physics" / "p02" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "physics" / "p02" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p02" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p02_kuramoto_cilia", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class P02SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate(self) -> None:
        self.assertEqual(p02.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(p02.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(p02.FOLIO["date_redated"], "2026-11-02")

    def test_default_and_regimes_match_folio_readouts(self) -> None:
        d0 = self.v.evaluate_sakaguchi_kuramoto_cilia(7.0, 2.0)
        d_low_h = self.v.evaluate_sakaguchi_kuramoto_cilia(5.0, 2.0)
        d_part = self.v.evaluate_sakaguchi_kuramoto_cilia(5.6, 2.0)
        d_col = self.v.evaluate_sakaguchi_kuramoto_cilia(3.0, 2.0)
        d_hi_w = self.v.evaluate_sakaguchi_kuramoto_cilia(7.0, 10.0)
        d_lo_w = self.v.evaluate_sakaguchi_kuramoto_cilia(10.0, 1.0)

        self.assertAlmostEqual(d0["k_c_rad_s"], 4.0 * math.pi / math.sqrt(3.0), delta=1e-6)
        self.assertAlmostEqual(d0["kuramoto_r"], 0.8794, delta=5e-4)
        self.assertAlmostEqual(d0["f_coll_hz"], 11.7422, delta=5e-3)
        self.assertAlmostEqual(d0["v_wave_um_s"], 281.81, delta=0.05)

        self.assertEqual(d_low_h["kuramoto_r"], 0.0)
        self.assertEqual(d_low_h["v_wave_um_s"], 0.0)
        self.assertAlmostEqual(d_part["kuramoto_r"], 0.608, delta=0.002)
        self.assertEqual(d_col["f_drive_hz"], 0.0)
        self.assertEqual(d_hi_w["kuramoto_r"], 0.0)
        self.assertGreater(d_lo_w["v_wave_um_s"], d0["v_wave_um_s"])

        printed = tuple(r["value"] for r in p02.FOLIO["readouts"])
        self.assertEqual(printed, d0["readouts"])

    def test_negative_controls_and_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, r"h_pcl_um must be positive"):
            self.v.evaluate_sakaguchi_kuramoto_cilia(0.0, 2.0)
        with self.assertRaisesRegex(ValueError, r"mucus_solids_pct must be positive"):
            self.v.evaluate_sakaguchi_kuramoto_cilia(7.0, -1.0)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        self.assertIn("critical coupling K_c mismatch", planted["failures"])
        self.assertTrue(any("RK4 synchronized Omega mismatch" in f for f in planted["failures"]))

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0)
        self.assertEqual(json.loads(opt_fail.stdout)["status"], "FAIL")

    def test_node_js_solver_matches_python_verifier_across_points(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        p02_block = js[js.index('if (slug === "p02")'):]
        p02_block = p02_block[: p02_block.index('if (slug === "p03")')]
        self.assertNotIn(".innerHTML", p02_block)
        self.assertNotIn(".style.", p02_block)
        self.assertIn('initPhysSlug === "p02"', js)

        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status",
            "tp-p02-mucus-bar", "tp-p02-wave-path", "tp-p02-banner-text", "tp-p02-sub-text",
        ]
        cases = [[7.0, 2.0], [5.6, 2.0], [5.0, 2.0], [3.0, 2.0], [7.0, 10.0], [10.0, 1.0], ["NaN", "NaN"]]
        harness = f"""
class El {{
  constructor(id) {{ this.id = id; this.value = ''; this.textContent = ''; this.dataset = {{}}; this.attrs = {{}}; this.listeners = {{}}; }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
async function runLang(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['p-slider-atp'].value = '7.0';
  nodes['p-slider-vm'].value = '2.0';
  const liveBadge = new El('badge');
  globalThis.window = {{ location: {{ pathname: '/physics/p02/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p02' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p02' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});
  initPlateSolvers(globalThis.document);
  const snap = () => ({{
    badge: liveBadge.textContent,
    readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
    mucusY: nodes['tp-p02-mucus-bar'].attrs.y || '',
    mucusH: nodes['tp-p02-mucus-bar'].attrs.height || '',
    waveD: nodes['tp-p02-wave-path'].attrs.d || '',
    banner: nodes['tp-p02-banner-text'].textContent,
    sub: nodes['tp-p02-sub-text'].textContent,
  }});
  const init = snap();
  const rows = [];
  for (const [a, b] of {json.dumps(cases)}) {{
    nodes['p-slider-atp'].value = String(a);
    nodes['p-slider-vm'].value = String(b);
    nodes['p-slider-atp'].listeners['input']();
    rows.push(snap());
  }}
  return {{ init, rows }};
}}
console.log(JSON.stringify({{ en: await runLang('en'), es: await runLang('es-MX') }}));
"""
        proc = subprocess.run([node, "--input-type=module", "-e", harness], capture_output=True, text=True, encoding="utf-8", timeout=20, check=True)
        payload = json.loads(proc.stdout)

        svg = p02.LONGFORM_DATA["svg"]
        init_en = payload["en"]["init"]
        self.assertEqual(init_en["badge"], f"[LIVE P02] {p02.FOLIO['readouts'][0]['value']}")
        self.assertIn(f'y="{init_en["mucusY"]}"', svg)
        self.assertIn(f'height="{init_en["mucusH"]}"', svg)
        self.assertIn(f'd="{init_en["waveD"]}"', svg)
        self.assertIn(f'>{init_en["banner"]}</text>', svg)
        self.assertIn(f'>{init_en["sub"]}</text>', svg)

        pts = [(7.0, 2.0), (5.6, 2.0), (5.0, 2.0), (3.0, 2.0), (7.0, 10.0), (10.0, 1.0), (7.0, 2.0)]
        for (h, w), js_row in zip(pts, payload["en"]["rows"]):
            py_res = self.v.evaluate_sakaguchi_kuramoto_cilia(h, w)
            self.assertEqual(tuple(js_row["readouts"]), py_res["readouts"])

        # Spanish hydration localizes readouts cleanly.
        self.assertIn("modelo", payload["es"]["init"]["readouts"][0])
        self.assertEqual(payload["es"]["init"]["readouts"][3], self.v.evaluate_sakaguchi_kuramoto_cilia(7.0, 2.0)["regime_es"])

    def test_grounding_and_clean_prose_invariants(self) -> None:
        from folios.headlines import supports
        from folios.learning_tools_physics import LEARNING_TOOLS_PHYSICS

        for q in supports("p02", "en"):
            self.assertIn(q, p02.LONGFORM_DATA["act1_plain_bridge"])
        for q in supports("p02", "es"):
            self.assertIn(q, p02.ES_TRANSLATION["plain_es"])
        gloss_p02 = LEARNING_TOOLS_PHYSICS["p02"]["glossary"]
        self.assertEqual([g["symbol"] for g in gloss_p02], ["r", "v_wave", "h_PCL", "Re ≪ 1"])
        self.assertEqual(gloss_p02[1]["term_en"], "Metachronal Phase Speed")
        self.assertIn("λ_0 f_coll", gloss_p02[1]["plain_en"])
        self.assertIn("reciprocal strokes", gloss_p02[3]["plain_en"])
        # The quiz that carried this number left the site on 2026-12-25; the article itself has to state it.
        self.assertIn("281.8", json.dumps(p02.LONGFORM_DATA, ensure_ascii=False))
        self.assertNotIn("modelled", p02.LONGFORM_DATA["act1_body"])
        self.assertNotIn("modelling", p02.DISPATCH["body"])
        self.assertNotIn("antiplectic", p02.ES_TRANSLATION["act2_intuition_es"])
        self.assertNotIn("Symplectic", p02.META_3D[0])
        if EN_HTML.exists() and ES_HTML.exists():
            en_txt = EN_HTML.read_text(encoding="utf-8")
            es_txt = ES_HTML.read_text(encoding="utf-8")
            self.assertIn("verify_p02_kuramoto_cilia.py", en_txt)
            self.assertIn("verify_p02_kuramoto_cilia.py", es_txt)
            self.assertNotIn("modelled", en_txt)
            self.assertNotIn("modelling", en_txt)
            self.assertIn("281.8", en_txt)
            self.assertIn("281.8", es_txt)
            self.assertTrue(SKILL_MD.exists())
            skill_txt = SKILL_MD.read_text(encoding="utf-8")
            self.assertIn("verify_p02_kuramoto_cilia.py", skill_txt)
            self.assertIn("not medical advice or a clinical or engineering assessment method", skill_txt)
            self.assertTrue(any("no asesoría médica" in r for r in p02.ES_TRANSLATION["rules_es"]))


if __name__ == "__main__":
    unittest.main()
