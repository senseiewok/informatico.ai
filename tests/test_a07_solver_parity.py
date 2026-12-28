#!/usr/bin/env python3
"""Solver parity, Kubelka-Munk two-flux & radiosity verification, CSP/SVG, and grounding tests for Folio A.07."""
from __future__ import annotations

import html.parser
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
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios import PLATE_CAPTIONS  # noqa: E402
from folios.architecture import a07  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402
from folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402

VERIFIER = ROOT / "skills" / "architecture" / "a07" / "verify_a07_kubelka_munk_radiosity.py"
SKILL_MD = ROOT / "skills" / "architecture" / "a07" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
CACHE_JSON = ROOT / "data" / "folio-citations.cache.json"
EN_HTML = ROOT / "src" / "architecture" / "a07" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "architecture" / "a07" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_a07_kubelka_munk_radiosity", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parse_strict_frontmatter(md_text: str) -> dict[str, str]:
    fm = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", md_text, re.S)
    if not fm:
        raise ValueError("missing YAML frontmatter")
    parsed: dict[str, str] = {}
    for raw_line in fm.group(1).splitlines():
        key, sep, val = raw_line.partition(":")
        if sep != ":" or not key.strip():
            raise ValueError(f"invalid YAML mapping line: {raw_line!r}")
        val = val.strip()
        if val:
            if ": " in val or val.endswith(":"):
                raise ValueError(f"unquoted ':' mapping in frontmatter {key.strip()}: {val}")
            if "<" in val or ">" in val:
                raise ValueError(f"angle bracket in frontmatter {key.strip()}: {val}")
        parsed[key.strip()] = val
    return parsed


class _ParagraphWordCounter(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_p = 0
        self._skip = 0
        self.p_texts: list[str] = []
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ("script", "style"):
            self._skip += 1
        elif tag == "p" and self._skip == 0:
            self._in_p += 1
            if self._in_p == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self._skip > 0:
            self._skip -= 1
        elif tag == "p" and self._in_p > 0:
            self._in_p -= 1
            if self._in_p == 0:
                txt = " ".join("".join(self._buf).split())
                if txt:
                    self.p_texts.append(txt)
                self._buf = []

    def handle_data(self, data: str) -> None:
        if self._in_p > 0 and self._skip == 0:
            self._buf.append(data)


class A07SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate_and_plate_caption_synced(self) -> None:
        self.assertEqual(a07.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(a07.FOLIO["date_published"], "2026-11-02")
        self.assertEqual(a07.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(
            a07.FOLIO["primary_kernel"],
            "skills/architecture/a07/verify_a07_kubelka_munk_radiosity.py",
        )
        self.assertTrue((ROOT / a07.FOLIO["primary_kernel"]).is_file())
        self.assertEqual(a07.PLATE_CAPTION["alt"], PLATE_ALTS["a07"])
        self.assertEqual(a07.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["a07"])
        self.assertEqual(PLATE_CAPTIONS["a07"]["alt"], PLATE_ALTS["a07"])
        self.assertLessEqual(len(a07.PLATE_CAPTION["alt"]), 125)
        self.assertEqual(a07.FOLIO["scite"], a07.LONGFORM_DATA["scite"])

    def test_skill_frontmatter_and_check_it_yourself_block(self) -> None:
        md_text = SKILL_MD.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "barragan-kubelka-munk-radiosity")
        self.assertEqual(parsed.get("description"), a07.FOLIO["skill"]["description"])
        self.assertIn("verify_a07_kubelka_munk_radiosity.py --planted-defect", md_text)

    def test_scite_and_crossref_cache_coverage(self) -> None:
        scite = a07.FOLIO["scite"]
        self.assertEqual(scite["citing_publications"], 2962)
        self.assertEqual(scite["total_smart_citations"], 1237)
        self.assertEqual(
            scite["supporting"] + scite["mentioning"] + scite["contrasting"] + scite["unclassified"],
            1237,
        )
        self.assertIn("2,962 citing publications (distinct from 1,237 indexed citation statements", scite["summary"])
        cache = json.loads(CACHE_JSON.read_text(encoding="utf-8"))
        expected_dois = (
            "10.1364/josa.38.000448",
            "10.1364/josa.44.000330",
            "10.1145/800031.808601",
            "10.1145/325165.325171",
            "10.1016/j.cemconres.2004.12.012",
            "10.3758/brm.40.1.304",
            "10.1111/j.1531-314x.2008.00234.x",
            "10.4000/ambiances.606",
            "10.1617/s11527-016-0829-1",
            "10.3989/mc.2025.379124",
            "10.1364/josa.32.000247",
            "10.1162/qss_a_00146",
        )
        for d in expected_dois:
            self.assertIn(f"doi:{d}", cache)
            self.assertTrue(cache[f"doi:{d}"].get("found"))
            self.assertIn(f"scite:{d}", cache)
            self.assertTrue(cache[f"scite:{d}"].get("found"))
            self.assertFalse(cache[f"scite:{d}"].get("retracted"))

    def test_verifier_benchmarks_adding_doubling_neumann_and_negative_controls(self) -> None:
        d0 = self.v.evaluate_a07_state(42.0, 0.48)
        printed = tuple(r["value"] for r in a07.FOLIO["readouts"])
        self.assertEqual(d0["readouts"], printed)
        self.assertAlmostEqual(d0["r_inf"], 0.38894546, places=6)
        self.assertAlmostEqual(d0["bounce_gain_pct"], 31.105713, places=5)
        self.assertAlmostEqual(d0["cot_theta"], 1.1106125, places=6)

        # Walkthrough points match solver 3-decimal readouts
        d_lo = self.v.evaluate_a07_state(18.0, 0.12)
        d_hi = self.v.evaluate_a07_state(68.0, 1.40)
        self.assertEqual(f"{d_lo['r_inf']:.3f}", "0.616")
        self.assertEqual(f"{d_hi['r_inf']:.3f}", "0.218")
        self.assertEqual(f"{d_lo['cot_theta']:.2f}", "3.08")
        self.assertEqual(f"{d_hi['cot_theta']:.2f}", "0.40")

        # Ultra-thin positive slab (u ~ 1e-17) stays smooth without ZeroDivisionError
        r_ultra_thin = self.v.kubelka_munk_finite_slab_black_backing(0.48, 1e-17)
        self.assertGreater(r_ultra_thin, 0.0)
        self.assertLess(r_ultra_thin, 1e-15)

        # Named negative controls with assertRaisesRegex
        with self.assertRaisesRegex(ValueError, r"ks_ratio must be a finite real number"):
            self.v.kubelka_munk_r_inf(True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"ks_ratio must be strictly positive"):
            self.v.kubelka_munk_r_inf(0.0)
        with self.assertRaisesRegex(ValueError, r"ks_ratio must be strictly positive"):
            self.v.kubelka_munk_r_inf(-0.2)
        with self.assertRaisesRegex(ValueError, r"r_inf must lie strictly in \(0, 1\)"):
            self.v.enclosure_radiosity_multiplier(1.0, 0.61)
        with self.assertRaisesRegex(ValueError, r"f_12 must lie in \[0, 1\)"):
            self.v.enclosure_radiosity_multiplier(0.389, 1.0)
        with self.assertRaisesRegex(ValueError, r"theta_sun_deg must lie in \[15\.0, 75\.0\]"):
            self.v.evaluate_a07_state(10.0, 0.48)
        with self.assertRaisesRegex(ValueError, r"ks_ratio must lie in \[0\.05, 2\.5\]"):
            self.v.evaluate_a07_state(42.0, 3.2)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        self.assertGreaterEqual(len(planted["failures"]), 2)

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

    def test_node_js_solver_matches_python_verifier_and_csp_svg_invariants(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        a07_block = js[js.index('if (slug === "a07")') :]
        a07_block = a07_block[: a07_block.index('if (slug === "a08")')]
        self.assertNotIn(".innerHTML", a07_block)
        self.assertNotIn(".style.", a07_block)
        self.assertIn('initArchSlug === "a07"', js)
        self.assertIn('active === "a07"', js)

        ids = [
            "tp-arch-rise",
            "tp-arch-load",
            "tp-arch-rise-val",
            "tp-arch-load-val",
            "tp-inline-rise",
            "tp-readout-thrust",
            "tp-readout-kern",
            "tp-readout-arch-r2",
            "tp-readout-arch-box",
            "tp-readout-arch-status",
            "tp-a07-sun-shaft",
            "tp-a07-wall-label",
            "tp-a07-km-curve",
        ]
        cases: list[list[object]] = [
            [42.0, 0.48],
            [15.0, 0.05],
            [18.0, 0.12],
            [15.25, 0.125],
            [45.0, 1.00],
            [68.0, 1.40],
            [75.0, 2.50],
            ["NaN", "NaN"],
            ["0", "0"],
            ["5.0", "0.01"],
            ["90.0", "9.5"],
        ]
        harness = f"""
import {{ initPlateSolvers, initUniversalSvgAndControlAnimations }} from {json.dumps(SOLVERS_JS.resolve().as_uri())};
const noStyleProxy = new Proxy({{}}, {{
  set(_t, prop) {{ throw new Error('CSP style-src-attr violation on style.' + String(prop)); }}
}});
class El {{
  constructor(id, val = '', attrs = {{}}) {{
    this.id = id;
    this.value = String(val);
    this.min = attrs.min || '';
    this.max = attrs.max || '';
    this.step = attrs.step || '0.01';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{ ...attrs }};
    this.listeners = {{}};
    this.children = [];
    this.classList = {{ add() {{}}, remove() {{}}, toggle() {{ return false; }}, contains() {{ return false; }} }};
    this.style = {{ setProperty() {{}} }};
  }}
  addEventListener(ev, fn) {{ (this.listeners[ev] = this.listeners[ev] || []).push(fn); }}
  fire(ev) {{ for (const fn of (this.listeners[ev] || [])) fn(); }}
  setAttribute(k, v) {{
    if (k === 'style') throw new Error('CSP setAttribute style violation');
    this.attrs[k] = String(v);
  }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
  appendChild(c) {{ this.children.push(c); return c; }}
  closest(sel) {{ return sel === '[data-folio-id]' ? {{ getAttribute: () => 'A.07' }} : null; }}
  querySelector() {{ return null; }}
  querySelectorAll() {{ return []; }}
}}
async function runLang(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['tp-arch-rise'].value = '42.0';
  nodes['tp-arch-rise'].min = '15.0';
  nodes['tp-arch-rise'].max = '75.0';
  nodes['tp-arch-rise'].step = '1.0';
  nodes['tp-arch-load'].value = '0.48';
  nodes['tp-arch-load'].min = '0.05';
  nodes['tp-arch-load'].max = '2.5';
  nodes['tp-arch-load'].step = '0.01';
  const arcPath = new El('tp-a07-radiosity-arc', '', {{ 'data-custom-curve': '1', stroke: '#d6336c' }});
  const refPath = new El('tp-a07-ref-path', '', {{ 'data-custom-curve': '1', stroke: 'var(--tp-prussian)' }});
  nodes['tp-a07-km-curve'].attrs['data-custom-curve'] = '1';
  nodes['tp-a07-km-curve'].attrs['stroke'] = 'var(--tp-minium)';
  arcPath.style = noStyleProxy;
  refPath.style = noStyleProxy;
  nodes['tp-a07-km-curve'].style = noStyleProxy;
  const svgStage = new El('svg-a07');
  svgStage.querySelectorAll = (sel) => (sel.includes('path') ? [arcPath, refPath, nodes['tp-a07-km-curve']] : []);
  const plateEl = new El('plate-a07');
  plateEl.querySelector = (sel) => (sel === 'svg.tp-svg-stage' ? svgStage : null);
  plateEl.querySelectorAll = (sel) => (sel === 'input[type="range"]' ? [nodes['tp-arch-rise'], nodes['tp-arch-load']] : []);
  let curLang = lang;
  const winListeners = {{}};
  const liveBadge = new El('badge');
  globalThis.window = {{
    location: {{ pathname: '/architecture/a07/' }},
    matchMedia: () => ({{ matches: true }}),
    addEventListener(ev, fn) {{ (winListeners[ev] = winListeners[ev] || []).push(fn); }},
    fire(ev) {{ for (const fn of (winListeners[ev] || [])) fn(); }},
  }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? curLang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a07' : null) }},
    createElement: (t) => new El(t),
    createElementNS: (_ns, t) => new El(t),
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a07' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      if (sel.includes('.tp-readout-v')) return nodes['tp-readout-thrust'];
      return null;
    }},
    querySelectorAll: (sel) => {{
      if (sel === '.tp-plate') return [plateEl];
      if (sel === 'input[type="range"]') return [nodes['tp-arch-rise'], nodes['tp-arch-load']];
      return [];
    }},
  }};
  initPlateSolvers(globalThis.document);
  initUniversalSvgAndControlAnimations(globalThis.document);
  const snap = () => ({{
    badge: liveBadge.textContent,
    readouts: [
      nodes['tp-readout-thrust'].textContent,
      nodes['tp-readout-kern'].textContent,
      nodes['tp-readout-arch-r2'].textContent,
      nodes['tp-readout-arch-status'].textContent,
    ],
    alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
    sunPoints: nodes['tp-a07-sun-shaft'].getAttribute('points'),
    wallLbl: nodes['tp-a07-wall-label'].textContent,
    kmCurveD: nodes['tp-a07-km-curve'].getAttribute('d'),
    inlineTxt: nodes['tp-inline-rise'].textContent,
  }});
  const init = snap();
  curLang = lang.startsWith('es') ? 'en' : 'es-MX';
  globalThis.window.fire('tp-lang-change');
  const toggled = snap();
  curLang = lang;
  globalThis.window.fire('tp-lang-change');
  const rows = [];
  const allCases = {json.dumps(cases)};
  for (let idx = 0; idx < allCases.length; idx++) {{
    const [th, ks] = allCases[idx];
    nodes['tp-arch-rise'].value = String(th);
    nodes['tp-arch-load'].value = String(ks);
    if (idx % 2 === 0) nodes['tp-arch-rise'].fire('input');
    else nodes['tp-arch-load'].fire('input');
    rows.push(snap());
  }}
  return {{ init, toggled, rows }};
}}
console.log(JSON.stringify({{ en: await runLang('en'), es: await runLang('es-MX') }}));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=25,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Node harness failed:\n{proc.stderr}\n{proc.stdout}")
        payload = json.loads(proc.stdout)

        svg = a07.LONGFORM_DATA["svg"]
        init_en = payload["en"]["init"]
        d0 = self.v.evaluate_a07_state(42.0, 0.48)
        self.assertEqual(init_en["badge"], f"[LIVE A07] {a07.FOLIO['readouts'][0]['value']}")
        self.assertEqual(tuple(init_en["readouts"]), d0["readouts"])
        self.assertEqual(tuple(payload["en"]["toggled"]["readouts"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]["readouts"]), d0["readouts"])
        self.assertEqual(init_en["alert"], "false")
        self.assertIn(f'points="{init_en["sunPoints"]}"', svg)
        self.assertIn(f'>{init_en["wallLbl"]}</text>', svg)
        self.assertIn(f'd="{init_en["kmCurveD"]}"', svg)

        expected_pts = [
            (42.0, 0.48),
            (15.0, 0.05),
            (18.0, 0.12),
            (15.25, 0.125),
            (45.0, 1.00),
            (68.0, 1.40),
            (75.0, 2.50),
            (42.0, 0.48),
            (42.0, 0.48),
            (15.0, 0.05),
            (75.0, 2.50),
        ]
        for (th, ks), js_row, js_row_es in zip(expected_pts, payload["en"]["rows"], payload["es"]["rows"]):
            py_res = self.v.evaluate_a07_state(th, ks)
            self.assertEqual(tuple(js_row["readouts"]), py_res["readouts"])
            self.assertEqual(js_row["sunPoints"], py_res["sun_shaft_points"])
            self.assertEqual(js_row["kmCurveD"], py_res["km_curve_d"])
            self.assertEqual(js_row["wallLbl"], py_res["wall_label_en"])
            self.assertEqual(tuple(js_row_es["readouts"]), py_res["readouts_es"])
            self.assertEqual(js_row_es["wallLbl"], py_res["wall_label_es"])

    def test_bilingual_boundaries_headlines_and_shorter_word_count(self) -> None:
        self.assertIn(HEADLINES["a07"]["support_en"], a07.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["a07"]["support_es"], a07.ES_TRANSLATION["plain_es"])
        # The quiz that carried these two numbers left the site on 2026-12-25; the article itself has to state them.
        for blob in (json.dumps(a07.LONGFORM_DATA, ensure_ascii=False), json.dumps(a07.ES_TRANSLATION, ensure_ascii=False)):
            self.assertIn("0.389", blob)
            self.assertIn("+31.1%", blob)

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIn("not an architectural specification or lighting design method", en_txt)
        self.assertIn("no una especificación de obra ni un método de diseño arquitectónico", es_txt)
        self.assertIn("No afirma efectos sobre la salud.", es_txt)
        self.assertIn("verify_a07_kubelka_munk_radiosity.py", en_txt)
        self.assertIn("verify_a07_kubelka_munk_radiosity.py", es_txt)
        self.assertNotIn("Design Proposal", en_txt)
        self.assertNotIn("Propuesta de diseño", es_txt)

        en_counter = _ParagraphWordCounter()
        en_counter.feed(en_txt)
        es_counter = _ParagraphWordCounter()
        es_counter.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_counter.p_texts)
        es_words = sum(len(p.split()) for p in es_counter.p_texts)
        # Strictly shorter than post-quiz-removal origin/main baselines (2,469 EN / 2,792 ES) while >= 2,250 (Law 21)
        self.assertGreaterEqual(en_words, 2250)  # lowered 2026-12-26: the quizzes and shared filler these pages were first counted with are gone
        self.assertLess(en_words, 2469)
        self.assertGreaterEqual(es_words, 2350)
        self.assertLess(es_words, 2792)
        declared_wc = int(a07.FOLIO["word_count"].split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs actual {en_words}")
        self.assertGreaterEqual(len(en_counter.p_texts), 45)
        self.assertGreaterEqual(len(es_counter.p_texts), 45)


if __name__ == "__main__":
    unittest.main()
