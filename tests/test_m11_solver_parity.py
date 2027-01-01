#!/usr/bin/env python3
"""Solver parity, exact rational zero-density algebra, 2D Kakeya needle kinematics, planted-defect, and grounding tests for Folio M.11."""
from __future__ import annotations

from fractions import Fraction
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
from folios.headlines import HEADLINES  # noqa: E402
from folios.math import m11  # noqa: E402
from folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m11" / "verify_m11_kakeya_zero_density.py"
SKILL_MD = ROOT / "skills" / "math" / "m11" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_m11_kakeya_zero_density.py.txt"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_MATH_JS = ROOT / "src" / "modules" / "playgrounds-math.mjs"
CACHE_JSON = ROOT / "data" / "folio-citations.cache.json"
EN_HTML = ROOT / "src" / "math" / "m11" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m11" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m11_kakeya_zero_density", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _CleanParagraphWordCounter(html.parser.HTMLParser):
    """Count visible <p> paragraphs while ignoring <script>, <style>, and <svg> subtrees."""

    def __init__(self) -> None:
        super().__init__()
        self._in_p = 0
        self._skip = 0
        self.p_texts: list[str] = []
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in ("script", "style", "svg"):
            self._skip += 1
        elif t == "p" and self._skip == 0:
            self._in_p += 1
            if self._in_p == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in ("script", "style", "svg") and self._skip > 0:
            self._skip -= 1
        elif t == "p" and self._in_p > 0:
            self._in_p -= 1
            if self._in_p == 0:
                txt = " ".join("".join(self._buf).split())
                self._buf = []
                if txt:
                    self.p_texts.append(txt)

    def handle_data(self, data: str) -> None:
        if self._in_p > 0 and self._skip == 0:
            self._buf.append(data)


def _count_clean_p_words(html_text: str) -> tuple[int, int]:
    counter = _CleanParagraphWordCounter()
    counter.feed(html_text)
    words = sum(len(p.split()) for p in counter.p_texts)
    return words, len(counter.p_texts)


def _count_raw_p_words(html_text: str) -> tuple[int, int]:
    paras = re.findall(r"<p[^>]*>(.*?)</p>", html_text, re.S)
    words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in paras)
    return words, len(paras)


class M11SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate_and_plate_caption_parity(self) -> None:
        self.assertEqual(m11.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(m11.FOLIO["date_published"], "2026-11-07")
        self.assertEqual(m11.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(
            m11.FOLIO["primary_kernel"],
            "skills/math/m11/verify_m11_kakeya_zero_density.py",
        )
        self.assertTrue((ROOT / m11.FOLIO["primary_kernel"]).is_file())
        self.assertEqual(m11.PLATE_CAPTION["alt"], PLATE_ALTS["m11"])
        self.assertEqual(m11.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["m11"])
        self.assertEqual(PLATE_CAPTIONS["m11"]["alt"], PLATE_ALTS["m11"])
        self.assertLessEqual(len(m11.PLATE_CAPTION["alt"]), 125)
        self.assertTrue(CHECKER_TXT.is_file())
        self.assertIn("verify_m11_kakeya_zero_density.py --planted-defect", SKILL_MD.read_text(encoding="utf-8"))

    def test_exact_rational_zero_density_algebra_and_crossovers(self) -> None:
        c70 = self.v.evaluate_zero_density_exact(Fraction(7, 10))
        self.assertEqual(c70["e_ingham"], Fraction(9, 13))
        self.assertEqual(c70["e_gm"], Fraction(9, 13))
        self.assertEqual(c70["e_huxley"], Fraction(18, 25))
        self.assertEqual(c70["e_huxley"] - c70["e_gm"], Fraction(9, 325))

        c75 = self.v.evaluate_zero_density_exact(Fraction(3, 4))
        self.assertEqual(c75["e_ingham"], Fraction(3, 5))
        self.assertEqual(c75["e_huxley"], Fraction(3, 5))
        self.assertEqual(c75["e_gm"], Fraction(15, 26))
        self.assertEqual(c75["e_ingham"] - c75["e_gm"], Fraction(3, 130))

        c72 = self.v.evaluate_zero_density_exact(Fraction(18, 25))
        self.assertEqual(c72["e_ingham"], Fraction(21, 32))
        self.assertEqual(float(c72["e_ingham"]), 0.65625)

        for sc in range(50, 100):
            row = self.v.evaluate_zero_density_exact(Fraction(sc, 100))
            self.assertLess(row["ingham_d2"], 0)
            self.assertLessEqual(row["effective_slope"], Fraction(30, 13))
        self.assertEqual(self.v.SHORT_INTERVAL_EXPONENT, Fraction(17, 30))

    def test_kakeya_2d_needle_domains_3d_scaling_and_negative_controls(self) -> None:
        dom = self.v.evaluate_2d_needle_domains(n_angles=720)
        self.assertAlmostEqual(dom["disk_area"], math.pi / 4.0, places=12)
        self.assertAlmostEqual(dom["equilateral_triangle_area"], 1.0 / math.sqrt(3.0), places=12)
        self.assertAlmostEqual(dom["deltoid_area"], math.pi / 8.0, places=12)
        self.assertLessEqual(dom["max_unit_length_error"], 1e-13)
        self.assertLessEqual(dom["max_triangle_halfplane_excess"], 1e-13)
        self.assertLessEqual(dom["max_deltoid_boundary_error"], 1e-13)

        perron = self.v.evaluate_perron_tree_area_bound(stages_m=8, alpha=0.85)
        self.assertLess(perron["area_ratio_upper_bound"], 0.45)

        # Float-sensitive delta = 0.100 must yield 100 directions (not 99 from 1 / (0.1*0.1))
        t100 = self.v.evaluate_3d_tube_scaling(100)
        t020 = self.v.evaluate_3d_tube_scaling(20)
        t005 = self.v.evaluate_3d_tube_scaling(5)
        self.assertEqual((t100["dir_scale"], t020["dir_scale"], t005["dir_scale"]), (100, 2500, 40000))
        self.assertAlmostEqual(t020["planar_slab_vol"], 0.02 * math.pi, places=12)
        self.assertAlmostEqual(t020["slab_to_bush_ratio"], 0.08, places=12)

        st_def = self.v.evaluate_m11_state(0.020, 0.75, strict=True)
        self.assertEqual(st_def["readouts"], tuple(r["value"] for r in m11.FOLIO["readouts"]))

        with self.assertRaisesRegex(ValueError, "sigma must lie in"):
            self.v.evaluate_zero_density_exact(Fraction(2, 5))
        with self.assertRaisesRegex(ValueError, "delta_milli must lie in"):
            self.v.evaluate_3d_tube_scaling(4)
        with self.assertRaisesRegex(ValueError, "alpha must lie in"):
            self.v.evaluate_perron_tree_area_bound(stages_m=4, alpha=0.5)
        with self.assertRaisesRegex(ValueError, "finite real"):
            self.v.evaluate_m11_state(True, 0.75, strict=True)
        with self.assertRaisesRegex(ValueError, "must be finite"):
            self.v.evaluate_m11_state(math.nan, 0.75, strict=True)
        with self.assertRaisesRegex(ValueError, r"\[0\.005, 0\.100\]"):
            self.v.evaluate_m11_state(0.2, 0.75, strict=True)
        with self.assertRaisesRegex(ValueError, r"\[0\.52, 0\.98\]"):
            self.v.evaluate_m11_state(0.02, 0.50, strict=True)

        rep_ok = self.v.run_verification(planted_defect=False)
        self.assertEqual(rep_ok["status"], "PASS")
        rep_bad = self.v.run_verification(planted_defect=True)
        self.assertEqual(rep_bad["status"], "FAIL")
        self.assertGreaterEqual(len(rep_bad["failures"]), 3)
        joined_fail = "\n".join(rep_bad["failures"])
        self.assertIn("Global envelope slope", joined_fail)
        self.assertIn("Equilateral triangle needle protrusion", joined_fail)
        self.assertIn("Perron 8-stage sprouting", joined_fail)
        self.assertNotEqual(rep_bad["default_state"]["e_gm"], rep_ok["default_state"]["e_gm"])
        self.assertNotEqual(rep_bad["crossover_070"]["e_gm"], rep_ok["crossover_070"]["e_gm"])

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=25,
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0)
        self.assertEqual(json.loads(opt_fail.stdout)["status"], "FAIL")

        # HTML5 </script > closing-tag whitespace regression for _count_clean_p_words
        self.assertEqual(
            _count_clean_p_words("<script>const t = '<p>one two three</p>';</script ><p>real</p>"),
            (1, 1),
        )

        # Descending SVG curve orientation check on Plate M.11-A (exponent higher at sigma=0.50 than sigma=1.00)
        svg = m11.LONGFORM_DATA["svg"]
        expected_y0 = {
            "tp-m11-huxley-curve": 46.0,
            "tp-m11-gm-curve": 50.6,
            "tp-m11-ingham-curve": 66.0,
        }
        for cid, y0_exp in expected_y0.items():
            m_curve = re.search(rf'id="{cid}"[^>]*\bdata-custom-curve="1"[^>]*\bd="([^"]+)"', svg)
            self.assertIsNotNone(m_curve, f"missing SVG curve or data-custom-curve on {cid}")
            pts = [(float(pair.group(1)), float(pair.group(2))) for pair in re.finditer(r"[ML]\s+([\d.]+)\s+([\d.]+)", m_curve.group(1))]
            self.assertGreaterEqual(len(pts), 2)
            self.assertEqual(pts[0], (366.0, y0_exp))
            self.assertEqual(pts[-1], (646.0, 166.0))
            for (x_prev, y_prev), (x_next, y_next) in zip(pts, pts[1:]):
                self.assertLess(x_prev, x_next)
                self.assertLess(y_prev, y_next)

    def test_node_solvers_mjs_and_playground_kinematics_parity(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node executable not available")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        m11_block = js[js.index('if (slug === "m11")'):]
        m11_block = m11_block[: m11_block.index("// 5. Engineering Stokes-Brinkman")]
        self.assertNotIn(".innerHTML", m11_block)
        self.assertNotIn(".style.", m11_block)

        grid_cases = [
            [dm / 1000.0, sc / 100.0]
            for dm in range(5, 101, 5)
            for sc in range(52, 99)
        ]
        cases = grid_cases + [
            [0.001, 0.40],
            [0.250, 0.99],
            ["NaN", "NaN"],
        ]
        ids = [
            "tp-math-prime", "tp-math-clause", "tp-math-prime-val", "tp-math-clause-val",
            "tp-inline-prime", "tp-readout-barrier", "tp-readout-flux", "tp-readout-eth",
            "tp-readout-qed", "tp-readout-qed-box", "tp-m11-tube-1", "tp-m11-tube-2",
            "tp-m11-tube-3", "tp-m11-tube-4", "tp-m11-tube-5", "tp-m11-tube-6",
            "tp-m11-tube-ring", "tp-m11-tube-text", "tp-m11-sigma-line", "tp-m11-sigma-pt",
            "tp-m11-exp-text",
        ]
        harness = f"""
import {{ initPlateSolvers }} from {json.dumps(SOLVERS_JS.resolve().as_uri())};
import {{ PLAYGROUNDS }} from {json.dumps(PLAYGROUNDS_MATH_JS.resolve().as_uri())};

function makeEl(id, tag = "div", extra = {{}}) {{
  const attrs = new Map();
  let txt = "";
  const obj = {{
    id,
    tagName: tag.toUpperCase(),
    nodeType: 1,
    get textContent() {{ return txt; }},
    set textContent(v) {{ txt = String(v); }},
    get innerHTML() {{ throw new Error("CSP sink innerHTML accessed"); }},
    set innerHTML(_v) {{ throw new Error("CSP sink innerHTML mutated"); }},
    get outerHTML() {{ throw new Error("CSP sink outerHTML accessed"); }},
    set outerHTML(_v) {{ throw new Error("CSP sink outerHTML mutated"); }},
    get style() {{ throw new Error("CSP sink .style accessed"); }},
    set style(_v) {{ throw new Error("CSP sink .style mutated"); }},
    value: extra.value ?? "",
    step: extra.step ?? "",
    dataset: extra.dataset ?? {{}},
    listeners: new Map(),
    children: [],
    setAttribute(k, v) {{
      if (String(k).toLowerCase() === "style") throw new Error("CSP sink setAttribute(style)");
      attrs.set(k, String(v));
    }},
    getAttribute(k) {{ return attrs.has(k) ? attrs.get(k) : null; }},
    addEventListener(ev, fn) {{ this.listeners.set(ev, fn); }},
    querySelector() {{ return null; }},
    querySelectorAll() {{ return []; }},
    appendChild(ch) {{ this.children.push(ch); return ch; }},
  }};
  return obj;
}}

let lastObsCb = null;
globalThis.MutationObserver = class {{
  constructor(cb) {{ lastObsCb = cb; }}
  observe() {{}}
}};

function runLang(lang) {{
  lastObsCb = null;
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, makeEl(id)]));
  const liveTelem = makeEl('tp-svg-live-telemetry', 'span');
  nodes['tp-math-prime'].value = '0.02';
  nodes['tp-math-clause'].value = '0.75';
  const folioSection = makeEl('tp-folio-m11', 'article', {{ dataset: {{ folioSlug: 'm11' }} }});
  folioSection.setAttribute('data-folio-slug', 'm11');
  const winListeners = new Map();
  globalThis.window = {{
    location: {{ pathname: '/math/m11/' }},
    addEventListener: (ev, fn) => winListeners.set(ev, fn),
    removeEventListener: () => {{}},
  }};
  const docEl = makeEl('html', 'html');
  docEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm11' : null) }},
    addEventListener: () => {{}},
    removeEventListener: () => {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return folioSection;
      if (sel.includes('[data-svg-live-telemetry]')) return liveTelem;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
    createElementNS: (_ns, tag) => makeEl('', tag),
  }};
  initPlateSolvers();
  const snap = () => ({{
    inlineP: nodes['tp-inline-prime'].textContent,
    readouts: [
      nodes['tp-readout-barrier'].textContent,
      nodes['tp-readout-flux'].textContent,
      nodes['tp-readout-eth'].textContent,
      nodes['tp-readout-qed'].textContent,
    ],
    tubeText: nodes['tp-m11-tube-text'].textContent,
    expText: nodes['tp-m11-exp-text'].textContent,
    tubeW: [1, 2, 3, 4, 5, 6].map((i) => nodes[`tp-m11-tube-${{i}}`].getAttribute('stroke-width')),
    ringR: nodes['tp-m11-tube-ring'].getAttribute('r'),
    lineX1: nodes['tp-m11-sigma-line'].getAttribute('x1'),
    lineX2: nodes['tp-m11-sigma-line'].getAttribute('x2'),
    cx: nodes['tp-m11-sigma-pt'].getAttribute('cx'),
    cy: nodes['tp-m11-sigma-pt'].getAttribute('cy'),
    fill: nodes['tp-m11-sigma-pt'].getAttribute('fill'),
    alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
    telem: liveTelem.textContent,
  }});
  const initSnap = snap();
  const onPrimeInput = nodes['tp-math-prime'].listeners.get('input');
  const onClauseInput = nodes['tp-math-clause'].listeners.get('input');
  if (!onPrimeInput || !onClauseInput) throw new Error('missing slider input listener');
  const rows = [];
  const caseList = {json.dumps(cases)};
  for (let idx = 0; idx < caseList.length; idx += 1) {{
    const [dv, sv] = caseList[idx];
    nodes['tp-math-prime'].value = String(dv);
    nodes['tp-math-clause'].value = String(sv);
    if (idx % 2 === 0) onPrimeInput();
    else onClauseInput();
    rows.push({{
      pLabel: nodes['tp-math-prime-val'].textContent,
      cLabel: nodes['tp-math-clause-val'].textContent,
      ...snap(),
    }});
  }}
  nodes['tp-math-prime'].value = '0.02';
  nodes['tp-math-clause'].value = '0.75';
  const altLang = lang === 'en' ? 'es-MX' : 'en';
  docEl.setAttribute('lang', altLang);
  const langEvFn = winListeners.get('tp-lang-change');
  if (!langEvFn) throw new Error('missing tp-lang-change window listener');
  langEvFn();
  const toggledViaEvent = snap();

  docEl.setAttribute('lang', lang);
  if (!lastObsCb) throw new Error('missing MutationObserver callback');
  lastObsCb();
  const toggledBackViaObserver = snap();
  return {{ initSnap, rows, toggledViaEvent, toggledBackViaObserver }};
}}

let toggleCb = null;
let toggleOpts = [];
let drawFn = null;
let rangeInputCb = null;
let lastSliderVal = 24;
let lastInsightEn = '';
let lastInsightEs = '';
let keyCb = null;
let ptrCfg = null;
let pgLangEs = false;
let capturePoly = false;
const polyPts = [];
const textCalls = [];
const drawnLines = [];
const mockPg = {{
  W: 760,
  H: 400,
  pal: {{ dark: false, card: '#fff', ink: '#111', slate: '#555', ruleStrong: '#333', minium: '#b0301e', verdigris: '#185c4b', prussian: '#153556' }},
  c2d: {{
    save() {{}}, restore() {{}}, beginPath() {{ if (capturePoly) polyPts.length = 0; }},
    moveTo(x, y) {{ if (capturePoly) polyPts.push([x, y]); }},
    lineTo(x, y) {{ if (capturePoly) polyPts.push([x, y]); }},
    arc() {{}}, closePath() {{}}, stroke() {{}}, setLineDash() {{}},
  }},
  addToggleGroup(cfg) {{ toggleCb = cfg.onChange; toggleOpts = cfg.options || []; return {{ setValue() {{}} }}; }},
  addRange(cfg) {{
    rangeInputCb = cfg.onInput;
    const st = cfg.step || 1;
    const mn = cfg.min || 0;
    return {{ setValue(v) {{ lastSliderVal = mn + Math.round((v - mn) / st) * st; }} }};
  }},
  setInsight(en, es) {{ lastInsightEn = en; lastInsightEs = es || ''; }},
  onKey(fn) {{ keyCb = fn; }},
  onPointer(cfg) {{ ptrCfg = cfg; }},
  setDraw(fn) {{ drawFn = fn; }},
  clear() {{}},
  text(s) {{ textCalls.push(String(s)); }},
  roundRect() {{}},
  circle() {{}},
  line(x1, y1, x2, y2, col, lw) {{ if (lw > 4) drawnLines.push([x1, y1, x2, y2]); }},
  L(en, es) {{ return pgLangEs ? (es || en) : en; }},
}};
PLAYGROUNDS.m11(mockPg);
const initInsightEn = lastInsightEn;
const initInsightEs = lastInsightEs;
const deltoidOpt = toggleOpts.find((o) => o.id === 'deltoid') || {{}};
const deltoidLabelEs = deltoidOpt.labelEs || '';
textCalls.length = 0;
drawFn();
const enTexts = [...textCalls];
pgLangEs = true;
textCalls.length = 0;
drawFn();
const esTexts = [...textCalls];
pgLangEs = false;
// Drag pointer to 47 deg: slider and insight must both agree on 47 deg before ArrowRight snaps to 54 deg
const rad47 = (47 * Math.PI) / 180;
ptrCfg.down({{ x: 310 + 90 * Math.cos(rad47), y: 205 + 90 * Math.sin(rad47) }});
const afterDragSlider = lastSliderVal;
const afterDragInsightEn = lastInsightEn;
const afterDragInsightEs = lastInsightEs;
keyCb({{ key: 'ArrowRight' }});
const afterKeySlider = lastSliderVal;
const afterKeyInsight = lastInsightEn;
rangeInputCb(0);
keyCb({{ key: 'ArrowLeft' }});
const afterWrapLeftSlider = lastSliderVal;
const nonArrowRet = keyCb({{ key: 'x' }});

const cx = 310, cy = 205, half = 95, a = 47.5;
const normals = [[0, 1], [-Math.sqrt(3)/2, -0.5], [Math.sqrt(3)/2, -0.5]];
let maxTriExcessPx = -1e9;
toggleCb('triangle');
capturePoly = true;
drawFn();
const triVerts = polyPts.map((p) => [p[0], p[1]]);
capturePoly = false;
for (let deg = 0; deg < 360; deg += 3) {{
  drawnLines.length = 0;
  rangeInputCb(deg);
  drawFn();
  const [x1, y1, x2, y2] = drawnLines[drawnLines.length - 1];
  for (const [px, py] of [[x1 - cx, y1 - cy], [x2 - cx, y2 - cy]]) {{
    for (const [vx, vy] of normals) {{
      const ex = (px * vx + py * vy) - (2 / 3) * half;
      if (ex > maxTriExcessPx) maxTriExcessPx = ex;
    }}
  }}
}}
let maxDeltoidErrPx = 0;
toggleCb('deltoid');
for (let deg = 0; deg < 360; deg += 3) {{
  drawnLines.length = 0;
  rangeInputCb(deg);
  drawFn();
  const [x1, y1, x2, y2] = drawnLines[drawnLines.length - 1];
  const th = (deg * Math.PI) / 180;
  const pMinus = [cx + a * (2 * Math.cos(Math.PI - th) + Math.cos(2 * (Math.PI - th))), cy - a * (2 * Math.sin(Math.PI - th) - Math.sin(2 * (Math.PI - th)))];
  const pPlus = [cx + a * (2 * Math.cos(-th) + Math.cos(-2 * th)), cy - a * (2 * Math.sin(-th) - Math.sin(-2 * th))];
  maxDeltoidErrPx = Math.max(maxDeltoidErrPx, Math.hypot(x1 - pMinus[0], y1 - pMinus[1]), Math.hypot(x2 - pPlus[0], y2 - pPlus[1]));
}}

const roundProbeInputs = [0.49999999999999994, 0.5, -0.5, -0.5000000000000001, -2.5, 4503599627370497];
const roundProbes = roundProbeInputs.map((x) => Object.is(Math.round(x), -0) ? 0 : Math.round(x));

const out = {{
  en: runLang('en'),
  es: runLang('es-MX'),
  maxTriExcessPx,
  maxDeltoidErrPx,
  triVerts,
  initInsightEn,
  initInsightEs,
  deltoidLabelEs,
  enTexts,
  esTexts,
  afterDragSlider,
  afterDragInsightEn,
  afterDragInsightEs,
  afterKeySlider,
  afterKeyInsight,
  afterWrapLeftSlider,
  nonArrowRet,
  roundProbes,
}};
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=25,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
        payload = json.loads(proc.stdout)
        self.assertLessEqual(payload["maxTriExcessPx"], 1e-9)
        self.assertLessEqual(payload["maxDeltoidErrPx"], 1e-9)
        expected_tri = [
            (310.0, 205.0 - (4.0 / 3.0) * 95.0),
            (310.0 + (190.0 / math.sqrt(3.0)), 205.0 + (2.0 / 3.0) * 95.0),
            (310.0 - (190.0 / math.sqrt(3.0)), 205.0 + (2.0 / 3.0) * 95.0),
        ]
        self.assertEqual(len(payload["triVerts"]), 3)
        for (gx, gy), (ex, ey) in zip(payload["triVerts"], expected_tri):
            self.assertAlmostEqual(gx, ex, places=9)
            self.assertAlmostEqual(gy, ey, places=9)
        self.assertIn("Angle 24°", payload["initInsightEn"])
        self.assertIn("Shape area ≈ 0.393", payload["initInsightEn"])
        self.assertIn("Área de la figura ≈ 0.393", payload["initInsightEs"])
        self.assertEqual(payload["deltoidLabelEs"], "Deltoide 3 cúspides (π/8)")
        self.assertIn("SHAPE AREA", payload["enTexts"])
        self.assertIn("0.393", payload["enTexts"])
        self.assertIn("ÁREA DE FIGURA", payload["esTexts"])
        self.assertIn("Kakeya 3D: dim = 3", payload["esTexts"])
        self.assertEqual(payload["afterDragSlider"], 47)
        self.assertIn("Angle 47°", payload["afterDragInsightEn"])
        self.assertIn("Ángulo 47°", payload["afterDragInsightEs"])
        self.assertEqual(payload["afterKeySlider"] % 3, 0)
        self.assertEqual(payload["afterKeySlider"], 54)
        self.assertIn(f"Angle {payload['afterKeySlider']}°", payload["afterKeyInsight"])
        self.assertEqual(payload["afterWrapLeftSlider"], 354)
        self.assertFalse(payload["nonArrowRet"])

        probe_vals = [math.nextafter(0.5, 0.0), 0.5, -0.5, math.nextafter(-0.5, -1.0), -2.5, float(2**52 + 1)]
        self.assertEqual([self.v._js_round(x) for x in probe_vals], payload["roundProbes"])

        d0 = self.v.evaluate_m11_state(0.020, 0.75)
        self.assertEqual(tuple(payload["en"]["initSnap"]["readouts"]), d0["readouts"])
        self.assertEqual(tuple(payload["es"]["initSnap"]["readouts"]), d0["readouts_es"])
        self.assertEqual(payload["en"]["initSnap"]["expText"], d0["svg_exp_text"])
        self.assertEqual(payload["es"]["initSnap"]["expText"], d0["svg_exp_text_es"])

        # Both tp-lang-change window event and MutationObserver must independently update readouts, expText, and live telemetry
        self.assertEqual(tuple(payload["en"]["toggledViaEvent"]["readouts"]), d0["readouts_es"])
        self.assertEqual(payload["en"]["toggledViaEvent"]["expText"], d0["svg_exp_text_es"])
        self.assertIn("placa 2D", payload["en"]["toggledViaEvent"]["telem"])
        self.assertEqual(tuple(payload["en"]["toggledBackViaObserver"]["readouts"]), d0["readouts"])
        self.assertEqual(payload["en"]["toggledBackViaObserver"]["expText"], d0["svg_exp_text"])
        self.assertIn("2D slab", payload["en"]["toggledBackViaObserver"]["telem"])

        self.assertEqual(tuple(payload["es"]["toggledViaEvent"]["readouts"]), d0["readouts"])
        self.assertEqual(payload["es"]["toggledViaEvent"]["expText"], d0["svg_exp_text"])
        self.assertEqual(tuple(payload["es"]["toggledBackViaObserver"]["readouts"]), d0["readouts_es"])
        self.assertEqual(payload["es"]["toggledBackViaObserver"]["expText"], d0["svg_exp_text_es"])

        svg = m11.LONGFORM_DATA["svg"]
        self.assertIn(f'>{payload["en"]["initSnap"]["tubeText"]}</text>', svg)
        self.assertIn(
            f'>{payload["en"]["initSnap"]["expText"].replace("<", "&lt;")}</text>',
            svg,
        )
        for t_idx in range(1, 7):
            self.assertRegex(svg, rf'id="tp-m11-tube-{t_idx}"[^>]*stroke-width="{re.escape(d0["svg_tube_w"])}"')
        self.assertIn(f'r="{d0["svg_ring_r"]}"', svg)
        self.assertIn(f'cx="{payload["en"]["initSnap"]["cx"]}"', svg)
        self.assertIn(f'cy="{payload["en"]["initSnap"]["cy"]}"', svg)

        py_inputs = [(dm / 1000.0, sc / 100.0) for dm in range(5, 101, 5) for sc in range(52, 99)] + [
            (0.001, 0.40), (0.250, 0.99), (float("nan"), float("nan")),
        ]
        self.assertEqual(len(payload["en"]["rows"]), 943)
        for (dv, sv), row_en, row_es in zip(py_inputs, payload["en"]["rows"], payload["es"]["rows"]):
            py_res = self.v.evaluate_m11_state(dv, sv)
            self.assertEqual(tuple(row_en["readouts"]), py_res["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_res["readouts_es"])
            self.assertEqual(row_en["pLabel"], py_res["p_label"])
            self.assertEqual(row_en["cLabel"], py_res["c_label"])
            self.assertEqual(row_en["inlineP"], py_res["p_label"])
            self.assertEqual(row_en["tubeText"], py_res["svg_tube_text"])
            self.assertEqual(row_en["expText"], py_res["svg_exp_text"])
            self.assertEqual(row_es["expText"], py_res["svg_exp_text_es"])
            self.assertEqual(row_en["tubeW"], [py_res["svg_tube_w"]] * 6)
            self.assertEqual(row_en["ringR"], py_res["svg_ring_r"])
            self.assertEqual(row_en["lineX1"], py_res["svg_sigma_x_str"])
            self.assertEqual(row_en["lineX2"], py_res["svg_sigma_x_str"])
            self.assertEqual(row_en["cx"], py_res["svg_sigma_x_str"])
            self.assertEqual(row_en["cy"], py_res["svg_sigma_y_str"])
            self.assertEqual(row_en["fill"], py_res["svg_sigma_fill"])
            self.assertEqual(row_en["alert"], "false")
            self.assertEqual(row_es["alert"], "false")
            self.assertIn(py_res["readouts"][0], row_en["telem"])
            self.assertIn(py_res["readouts_es"][0], row_es["telem"])

    def test_bilingual_citations_voice_and_shorter_word_count(self) -> None:
        self.assertIn(HEADLINES["m11"]["support_en"], m11.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["m11"]["support_es"], m11.ES_TRANSLATION["plain_es"])
        self.assertFalse(m11.ES_TRANSLATION["plain_es"].startswith("Imagina"))

        es_blob = json.dumps(m11.ES_TRANSLATION, ensure_ascii=False)
        self.assertIsNone(re.search(r"\b(?:ustedes|demuestra|demostró)\b", es_blob, re.I))

        cache = json.loads(CACHE_JSON.read_text(encoding="utf-8"))
        primary_doi = m11.FOLIO["scite"]["doi"].lower()
        self.assertIn(f"scite:{primary_doi}", cache)
        self.assertTrue(cache[f"scite:{primary_doi}"]["found"])
        self.assertFalse(cache[f"scite:{primary_doi}"]["retracted"])
        self.assertEqual(
            cache[f"scite:{primary_doi}"]["citing_publications"],
            m11.FOLIO["scite"]["citing_publications"],
        )
        for d in (
            "10.4007/annals.2015.182.1.9",
            "10.1112/mtk.70138",
            "10.4007/annals.2026.203.2.6",
            "10.1093/qmath/os-11.1.201",
            "10.1007/bf01418933",
            "10.1515/crll.1989.399.1",
            "10.1145/3372885.3373824",
            "10.1162/qss_a_00146",
        ):
            self.assertIn(f"doi:{d}", cache)
            self.assertTrue(cache[f"doi:{d}"]["found"])
            if f"scite:{d}" in cache:
                self.assertFalse(cache[f"scite:{d}"]["retracted"])

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertNotIn("Brian Conrey proves", en_txt)
        self.assertNotIn("Brian Conrey demuestra", es_txt)
        self.assertIn("verify_m11_kakeya_zero_density.py", en_txt)
        self.assertIn("verify_m11_kakeya_zero_density.py", es_txt)

        en_raw_w, en_raw_p = _count_raw_p_words(en_txt)
        es_raw_w, es_raw_p = _count_raw_p_words(es_txt)
        en_clean_w, _ = _count_clean_p_words(en_txt)
        es_clean_w, _ = _count_clean_p_words(es_txt)

        # Strictly shorter than pre-improve baselines (raw 3485 EN / 3854 ES; clean 2599 EN / 2965 ES) while >= 2700 raw & >= 52 <p>
        self.assertGreaterEqual(en_raw_w, 2700)
        self.assertLess(en_raw_w, 3485)
        self.assertGreaterEqual(es_raw_w, 2700)
        self.assertLess(es_raw_w, 3854)
        self.assertLess(en_clean_w, 2599)
        self.assertLess(es_clean_w, 2965)
        self.assertGreaterEqual(en_raw_p, 52)
        self.assertGreaterEqual(es_raw_p, 52)


if __name__ == "__main__":
    unittest.main()
