#!/usr/bin/env python3
"""Solver parity, exact rational Timoshenko/ABD bilayer algebra, playground kinematics, planted-defect, and grounding tests for Folio A.09."""
from __future__ import annotations

from fractions import Fraction
import html.parser
import importlib.util
import json
import math
import os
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
from folios.architecture import a09  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402
from folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402

VERIFIER = ROOT / "skills" / "architecture" / "a09" / "verify_a09_timoshenko_hygroscopic.py"
SKILL_MD = ROOT / "skills" / "architecture" / "a09" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_a09_timoshenko_hygroscopic.py.txt"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ARCH_JS = ROOT / "src" / "modules" / "playgrounds-architecture.mjs"
CACHE_JSON = ROOT / "data" / "folio-citations.cache.json"
EN_HTML = ROOT / "src" / "architecture" / "a09" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "architecture" / "a09" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_a09_timoshenko_hygroscopic", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _find_node_cmd() -> tuple[list[str], dict[str, str]] | None:
    node_bin = shutil.which("node")
    if node_bin:
        return [node_bin], dict(os.environ)
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        vscode_exe = Path(local_app) / "Programs" / "Microsoft VS Code" / "Code.exe"
        if vscode_exe.is_file():
            env = dict(os.environ)
            env["ELECTRON_RUN_AS_NODE"] = "1"
            return [str(vscode_exe)], env
    return None


class _ParagraphWordCounter(html.parser.HTMLParser):
    """Count <p> paragraphs via HTMLParser (both all <p> and clean non-script/style/svg <p>)."""

    def __init__(self) -> None:
        super().__init__()
        self._in_p = 0
        self._skip = 0
        self.all_p_texts: list[str] = []
        self.clean_p_texts: list[str] = []
        self._all_buf: list[str] = []
        self._clean_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in ("script", "style", "svg"):
            self._skip += 1
        if t == "p":
            self._in_p += 1
            if self._in_p == 1:
                self._all_buf = [" "]
                self._clean_buf = [" "]
        elif self._in_p > 0:
            self._all_buf.append(" ")
            if self._skip == 0:
                self._clean_buf.append(" ")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in ("script", "style", "svg") and self._skip > 0:
            self._skip -= 1
        if t == "p" and self._in_p > 0:
            self._in_p -= 1
            if self._in_p == 0:
                all_txt = " ".join("".join(self._all_buf).split())
                clean_txt = " ".join("".join(self._clean_buf).split())
                self._all_buf = []
                self._clean_buf = []
                self.all_p_texts.append(all_txt)
                if clean_txt:
                    self.clean_p_texts.append(clean_txt)
        elif self._in_p > 0:
            self._all_buf.append(" ")
            if self._skip == 0:
                self._clean_buf.append(" ")

    def handle_data(self, data: str) -> None:
        if self._in_p > 0:
            self._all_buf.append(data)
            if self._skip == 0:
                self._clean_buf.append(data)


def _count_p_words(html_text: str) -> tuple[int, int, int, int]:
    depth_paras = re.findall(r"<p[^>]*>(.*?)</p>", html_text, re.S)
    depth_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in depth_paras)
    counter = _ParagraphWordCounter()
    counter.feed(html_text)
    clean_words = sum(len(p.split()) for p in counter.clean_p_texts)
    return depth_words, len(depth_paras), clean_words, len(counter.clean_p_texts)


class A09SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate_and_plate_caption_parity(self) -> None:
        self.assertEqual(a09.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(a09.FOLIO["date_published"], "2026-11-03")
        self.assertEqual(a09.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(a09.FOLIO["reading_time"], a09.LONGFORM_DATA["reading_time"])
        self.assertEqual(a09.FOLIO["word_count"], a09.LONGFORM_DATA["word_count"])
        self.assertEqual(
            a09.FOLIO["primary_kernel"],
            "skills/architecture/a09/verify_a09_timoshenko_hygroscopic.py",
        )
        self.assertTrue((ROOT / a09.FOLIO["primary_kernel"]).is_file())
        self.assertEqual(a09.PLATE_CAPTION["alt"], PLATE_ALTS["a09"])
        self.assertEqual(a09.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["a09"])
        self.assertEqual(PLATE_CAPTIONS["a09"]["alt"], PLATE_ALTS["a09"])
        self.assertLessEqual(len(a09.PLATE_CAPTION["alt"]), 125)
        self.assertTrue(CHECKER_TXT.is_file())
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_a09_timoshenko_hygroscopic.py --planted-defect", skill_txt)
        self.assertNotIn("tectonic_verify.py", skill_txt)

    def test_exact_rational_timoshenko_sos_identity_and_abd_laminate_equivalence(self) -> None:
        f_ref = self.v.timoshenko_geometry_factor_exact(Fraction(2, 1), Fraction(53, 5))
        self.assertEqual(f_ref, Fraction(3180, 6881))
        self.assertEqual(
            self.v.timoshenko_geometry_factor_exact(Fraction(1, 1), Fraction(1, 1)),
            Fraction(3, 2),
        )

        # Stationary maximum f(m*, n) = 1.5 iff m^2 * n == 1 (E_1 * h_1^2 == E_2 * h_2^2)
        for p, q in ((1, 1), (2, 1), (3, 2), (5, 3), (7, 4)):
            m_star = Fraction(q, p)
            n_sq = Fraction(p * p, q * q)
            self.assertEqual(self.v.timoshenko_geometry_factor_exact(m_star, n_sq), Fraction(3, 2))
            sos = self.v.timoshenko_sos_excess_exact(m_star, n_sq)
            self.assertEqual(sos["lhs"], Fraction(0, 1))
            self.assertEqual(sos["diff"], Fraction(0, 1))

        m_float_star = 1.0 / math.sqrt(10.6)
        phys_star = self.v.evaluate_timoshenko_bilayer_physical(m_ratio=m_float_star, n_ratio=10.6)
        self.assertAlmostEqual(phys_star["geometry_factor_f"], 1.5, places=12)

        # Independent 2x2 ABD Euler-Bernoulli laminate solve matches Timoshenko to 0 rational error
        for m_q, n_q, h_mm, dmc in (
            (Fraction(2, 1), Fraction(53, 5), Fraction(6, 1000), Fraction(6, 1)),
            (Fraction(1, 1), Fraction(1, 1), Fraction(6, 1000), Fraction(6, 1)),
            (Fraction(3, 2), Fraction(8, 1), Fraction(9, 1000), Fraction(4, 1)),
            (Fraction(1, 2), Fraction(12, 1), Fraction(5, 1000), Fraction(10, 1)),
        ):
            abd = self.v.solve_abd_bilayer_equilibrium_exact(
                delta_mc_pct=dmc,
                total_h_m=h_mm,
                m_ratio=m_q,
                n_ratio=n_q,
            )
            f_tim = self.v.timoshenko_geometry_factor_exact(m_q, n_q)
            k_tim = (f_tim * (self.v.ALPHA_T_EXACT - self.v.ALPHA_L_EXACT) * dmc) / h_mm
            self.assertEqual(abd["kappa_m_inv"], k_tim)
            self.assertGreater(abd["interface_stress_jump_pa"], 0)

        abd_ref = self.v.solve_abd_bilayer_equilibrium_exact()
        self.assertEqual(abd_ref["kappa_m_inv"], Fraction(48972, 34405))

    def test_kinematics_negative_controls_and_planted_defect_under_optimize(self) -> None:
        phys = self.v.evaluate_timoshenko_bilayer_physical()
        self.assertEqual(self.v._js_to_fixed(phys["geometry_factor_f"], 4), "0.4621")
        self.assertEqual(self.v._js_to_fixed(phys["kappa_unrounded_m_inv"], 4), "1.4234")
        self.assertEqual(phys["kappa_rounded_2dp"], 1.42)
        self.assertEqual(phys["tip_parabolic_1dp_mm"], 128.6)
        self.assertEqual(phys["tip_arc_1dp_mm"], 124.7)

        st_def = self.v.evaluate_a09_browser_slider(6.0, 6.0, strict=True)
        self.assertEqual(st_def["readouts"], tuple(r["value"] for r in a09.FOLIO["readouts"]))

        with self.assertRaisesRegex(ValueError, "finite real"):
            self.v.evaluate_timoshenko_bilayer_physical(delta_mc_pct=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "must be finite"):
            self.v.evaluate_timoshenko_bilayer_physical(total_thickness_h_mm=math.nan)
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            self.v.evaluate_timoshenko_bilayer_physical(m_ratio=0.0)
        with self.assertRaisesRegex(ValueError, r"\(0, 28\.0\]"):
            self.v.evaluate_timoshenko_bilayer_physical(delta_mc_pct=30.0)
        with self.assertRaisesRegex(ValueError, "alpha_l < alpha_t"):
            self.v.evaluate_timoshenko_bilayer_physical(alpha_t_per_mc=0.001, alpha_l_per_mc=0.002)
        with self.assertRaisesRegex(ValueError, "fiber saturation"):
            self.v.solve_abd_bilayer_equilibrium_exact(delta_mc_pct=Fraction(29, 1))
        with self.assertRaisesRegex(ValueError, r"\[1\.0, 12\.0\]"):
            self.v.evaluate_a09_browser_slider(0.5, 6.0, strict=True)
        with self.assertRaisesRegex(ValueError, r"\[3\.0, 14\.0\]"):
            self.v.evaluate_a09_browser_slider(6.0, 15.0, strict=True)

        rep_ok = self.v.run_verification(planted_defect=False)
        self.assertEqual(rep_ok["status"], "PASS")
        rep_bad = self.v.run_verification(planted_defect=True)
        self.assertEqual(rep_bad["status"], "FAIL")
        self.assertGreaterEqual(len(rep_bad["failures"]), 6)
        self.assertTrue(any("lower 12.0% vent clamp" in f for f in rep_bad["failures"]))
        self.assertTrue(any("playground 30% RH" in f for f in rep_bad["failures"]))
        self.assertTrue(any("playground 92% RH" in f for f in rep_bad["failures"]))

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

    def test_static_js_csp_and_species_hygiene(self) -> None:
        js = SOLVERS_JS.read_text(encoding="utf-8")
        a09_block = js[js.index('if (slug === "a09")'):]
        a09_block = a09_block[: a09_block.index('if (slug === "a10")')]
        self.assertNotIn(".innerHTML", a09_block)
        self.assertNotIn(".style.", a09_block)
        self.assertNotIn("document.getElementById", a09_block)

        pg_js = PLAYGROUNDS_ARCH_JS.read_text(encoding="utf-8")
        pg_a09_block = pg_js[pg_js.index("function a09(pg)"):]
        pg_a09_block = pg_a09_block[: pg_a09_block.index("function a10(pg)")]
        self.assertNotIn("spruce", pg_a09_block.lower())
        self.assertNotIn(".innerHTML", pg_a09_block)
        self.assertNotIn(".style.", pg_a09_block)

    def test_node_solvers_mjs_and_playground_kinematics_parity(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("node executable not available")
        cmd_prefix, env = found

        cases = [
            [6.0, 6.0],
            [1.0, 14.0],
            [3.0, 9.5],
            [3.0, 9.0],
            [12.0, 6.0],
            [11.5, 6.0],
            [6.0, 3.0],
            [0.0, 0.0],
            [20.0, 25.0],
            ["NaN", "NaN"],
        ]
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
            "tp-a09-active-ply",
            "tp-a09-passive-ply",
            "tp-a09-svg-curv-text",
            "tp-a09-op-dot",
            "tp-a09-vent-text",
        ]
        harness = f"""
import {{ initPlateSolvers }} from {json.dumps(SOLVERS_JS.resolve().as_uri())};
import {{ PLAYGROUNDS }} from {json.dumps(PLAYGROUNDS_ARCH_JS.resolve().as_uri())};

function makeEl(id, tag = "div", extra = {{}}) {{
  const attrs = new Map();
  let txt = "";
  return {{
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
    hasAttribute(k) {{ return attrs.has(k); }},
    addEventListener(ev, fn) {{ this.listeners.set(ev, fn); }},
    querySelector() {{ return null; }},
    querySelectorAll() {{ return []; }},
    appendChild(ch) {{ this.children.push(ch); return ch; }},
  }};
}}

let lastObsCb = null;
globalThis.MutationObserver = class {{
  constructor(cb) {{ lastObsCb = cb; }}
  observe() {{}}
}};

function runLang(lang) {{
  lastObsCb = null;
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, makeEl(id)]));
  const liveTelem = makeEl("tp-svg-live-telemetry", "span");
  nodes["tp-arch-rise"].value = "6.0";
  nodes["tp-arch-load"].value = "6.0";
  const folioSection = makeEl("tp-folio-a09", "article", {{ dataset: {{ folioSlug: "a09" }} }});
  folioSection.setAttribute("data-folio-slug", "a09");
  const winListeners = new Map();
  globalThis.window = {{
    location: {{ pathname: "/architecture/a09/" }},
    addEventListener: (ev, fn) => winListeners.set(ev, fn),
    removeEventListener: () => {{}},
  }};
  const docEl = makeEl("html", "html");
  docEl.setAttribute("lang", lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === "data-folio-slug" ? "a09" : null) }},
    addEventListener: () => {{}},
    removeEventListener: () => {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === "[data-folio-slug]") return folioSection;
      if (sel.includes("[data-svg-live-telemetry]")) return liveTelem;
      if (sel.startsWith("#")) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
    createElementNS: (_ns, tag) => makeEl("", tag),
  }};
  initPlateSolvers();
  const snap = () => ({{
    riseLabel: nodes["tp-arch-rise-val"].textContent,
    loadLabel: nodes["tp-arch-load-val"].textContent,
    inlineText: nodes["tp-inline-rise"].textContent,
    ariaText: nodes["tp-inline-rise"].getAttribute("aria-valuetext"),
    readouts: [
      nodes["tp-readout-thrust"].textContent,
      nodes["tp-readout-kern"].textContent,
      nodes["tp-readout-arch-r2"].textContent,
      nodes["tp-readout-arch-status"].textContent,
    ],
    alertAttr: nodes["tp-readout-arch-box"].getAttribute("data-alert"),
    activeD: nodes["tp-a09-active-ply"].getAttribute("d"),
    passiveD: nodes["tp-a09-passive-ply"].getAttribute("d"),
    dotCx: nodes["tp-a09-op-dot"].getAttribute("cx"),
    dotCy: nodes["tp-a09-op-dot"].getAttribute("cy"),
    dotFill: nodes["tp-a09-op-dot"].getAttribute("fill"),
    curvTxt: nodes["tp-a09-svg-curv-text"].textContent,
    ventTxt: nodes["tp-a09-vent-text"].textContent,
    telem: liveTelem.textContent,
  }});
  const initSnap = snap();
  const onInput = nodes["tp-arch-rise"].listeners.get("input");
  const rows = [];
  for (const [dmc, hm] of {json.dumps(cases)}) {{
    nodes["tp-arch-rise"].value = String(dmc);
    nodes["tp-arch-load"].value = String(hm);
    if (onInput) onInput();
    rows.push(snap());
  }}
  nodes["tp-arch-rise"].value = "6.0";
  nodes["tp-arch-load"].value = "6.0";
  const altLang = lang === "en" ? "es-MX" : "en";
  docEl.setAttribute("lang", altLang);
  const langEvFn = winListeners.get("tp-lang-change");
  if (!langEvFn) throw new Error("missing tp-lang-change window listener");
  langEvFn();
  const toggledViaEvent = snap();

  docEl.setAttribute("lang", lang);
  if (!lastObsCb) throw new Error("missing MutationObserver callback");
  lastObsCb();
  const toggledBackViaObserver = snap();
  return {{ initSnap, rows, toggledViaEvent, toggledBackViaObserver }};
}}

let toggleCb = null;
let rangeCb = null;
let rangeFmt = null;
let keyCb = null;
let loopFn = null;
let lastSliderVal = 30;
let lastInsightEn = "";
let lastInsightEs = "";
let pgLangEs = false;
const readoutLines = [];
const parsedReadouts = [];
const pillLines = [];
function parseHostReadouts(str) {{
  const pair = /^([^:=≈]+?)\\s*(?:[:=]|(?=≈))\\s*(.+)$/;
  const out = [];
  for (const part of String(str).split(/ · |\\s{{3,}}/)) {{
    const m = part.match(pair);
    if (m) out.push([m[1], m[2]]);
  }}
  return out;
}}
const mockCanvas = makeEl("pg-canvas", "canvas");
const mockPg = {{
  W: 760,
  H: 380,
  canvas: mockCanvas,
  pal: {{ dark: false, card: "#fff", ink: "#111", slate: "#555", rule: "#ccc", ruleStrong: "#333", minium: "#b0301e", verdigris: "#185c4b", prussian: "#153556", sienna: "#9c4514" }},
  c2d: {{
    save() {{}}, restore() {{}}, beginPath() {{}}, moveTo() {{}}, quadraticCurveTo() {{}}, lineTo() {{}}, closePath() {{}}, fill() {{}}, stroke() {{}},
  }},
  reducedMotion: () => true,
  addToggleGroup(cfg) {{ let tv = cfg.value || ""; toggleCb = cfg.onChange; return {{ setValue(v) {{ tv = String(v); mockPg._lastToggle = tv; }} }}; }},
  addRange(cfg) {{ rangeCb = cfg.onInput; rangeFmt = cfg.formatValue; return {{ setValue(v) {{ lastSliderVal = v; }} }}; }},
  setInsight(en, es) {{ lastInsightEn = en; lastInsightEs = es; }},
  onKey(fn) {{ keyCb = fn; }},
  startLoop(fn) {{ loopFn = fn; }},
  clear() {{}},
  roundRect() {{}},
  line() {{}},
  circle() {{}},
  pill(s) {{ pillLines.push(String(s)); }},
  text(s, _x, _y, opts) {{
    if (opts && opts.readout) {{
      readoutLines.push(String(s));
      parsedReadouts.push(...parseHostReadouts(s));
    }}
  }},
  L(en, es) {{ return pgLangEs ? (es || en) : en; }},
}};
PLAYGROUNDS.a09(mockPg);
const pgInitEn = lastInsightEn;
const pgInitEs = lastInsightEs;
const fmtEn30 = rangeFmt ? rangeFmt(30, false) : "";
const fmtEs30 = rangeFmt ? rangeFmt(30, true) : "";
rangeCb(35);
loopFn(0);
const pg35En = lastInsightEn;
const pg35Readouts = [...readoutLines];
const pg35ParsedEn = [...parsedReadouts];
readoutLines.length = 0;
parsedReadouts.length = 0;
pgLangEs = true;
loopFn(0);
const pg35ParsedEs = [...parsedReadouts];
pgLangEs = false;
readoutLines.length = 0;
parsedReadouts.length = 0;
toggleCb("rain");
loopFn(0);
const pgToggleRainSlider = lastSliderVal;
readoutLines.length = 0;
parsedReadouts.length = 0;
keyCb({{ key: "d" }});
keyCb({{ key: "r" }});
pillLines.length = 0;
loopFn(0);
const pgRainSlider = lastSliderVal;
const pgRainEn = lastInsightEn;
const pgRainEs = lastInsightEs;
const pgRainPillEn = pillLines[0] || "";
const pgRainReadouts = [...readoutLines];
keyCb({{ key: "ArrowRight" }});
const pgAfterArrowRightClamp = lastSliderVal;
keyCb({{ key: "r" }});
keyCb({{ key: "ArrowLeft" }});
const pgAfterArrowLeft = lastSliderVal;
rangeCb(59);
pillLines.length = 0;
loopFn(0);
const pg59Pill = pillLines[0] || "";
const pg59Toggle = mockPg._lastToggle || "";
const pg59En = lastInsightEn;
rangeCb(60);
pillLines.length = 0;
loopFn(0);
const pg60Pill = pillLines[0] || "";
const pg60Toggle = mockPg._lastToggle || "";
const pg60En = lastInsightEn;
pgLangEs = true;
pillLines.length = 0;
loopFn(0);
const pg60PillEs = pillLines[0] || "";
pgLangEs = false;

console.log(JSON.stringify({{
  en: runLang("en"),
  es: runLang("es-MX"),
  canvasTabIndex: mockCanvas.getAttribute("tabindex"),
  pgInitEn,
  pgInitEs,
  fmtEn30,
  fmtEs30,
  pg35En,
  pg35Readouts,
  pg35ParsedEn,
  pg35ParsedEs,
  pgToggleRainSlider,
  pgRainSlider,
  pgRainEn,
  pgRainEs,
  pgRainPillEn,
  pgRainReadouts,
  pgAfterArrowRightClamp,
  pgAfterArrowLeft,
  pg59Pill,
  pg59Toggle,
  pg59En,
  pg60Pill,
  pg60Toggle,
  pg60En,
  pg60PillEs,
}}));
"""
        proc = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=25,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
        payload = json.loads(proc.stdout)

        d0 = self.v.evaluate_a09_browser_slider(6.0, 6.0, strict=True)
        self.assertEqual(tuple(payload["en"]["initSnap"]["readouts"]), d0["readouts"])
        self.assertEqual(tuple(payload["es"]["initSnap"]["readouts"]), d0["readouts_es"])
        self.assertEqual(payload["en"]["initSnap"]["curvTxt"], d0["svg_curv_text_en"])
        self.assertEqual(payload["es"]["initSnap"]["curvTxt"], d0["svg_curv_text_es"])
        self.assertEqual(payload["en"]["initSnap"]["ventTxt"], d0["svg_vent_text_en"])
        self.assertEqual(payload["es"]["initSnap"]["ventTxt"], d0["svg_vent_text_es"])

        # Both tp-lang-change and MutationObserver update readouts, ARIA valuetext, SVG captions, and telemetry
        self.assertEqual(tuple(payload["en"]["toggledViaEvent"]["readouts"]), d0["readouts_es"])
        self.assertEqual(payload["en"]["toggledViaEvent"]["ariaText"], d0["aria_valuetext_es"])
        self.assertEqual(payload["en"]["toggledViaEvent"]["ventTxt"], d0["svg_vent_text_es"])
        self.assertIn("Curvatura bicapa", payload["en"]["toggledViaEvent"]["telem"])
        self.assertEqual(tuple(payload["en"]["toggledBackViaObserver"]["readouts"]), d0["readouts"])
        self.assertEqual(payload["en"]["toggledBackViaObserver"]["ariaText"], d0["aria_valuetext_en"])
        self.assertIn("Bilayer curvature", payload["en"]["toggledBackViaObserver"]["telem"])

        # Initial SVG markup in a09.py matches t=0 JS hydration state
        svg = a09.LONGFORM_DATA["svg"]
        self.assertIn(f'd="{d0["svg_active_d"]}"', svg)
        self.assertIn(f'd="{d0["svg_passive_d"]}"', svg)
        self.assertIn(f'cx="{d0["svg_dot_cx"]}"', svg)
        self.assertIn(f'cy="{d0["svg_dot_cy"]}"', svg)
        self.assertIn(f'>{d0["svg_curv_text_en"]}</text>', svg)
        self.assertIn(f'>{d0["svg_vent_text_en"]}</text>', svg)

        # Under +Delta_MC > 0, swelling active ply must lie on the convex outer (longer) chord while passive ply restrains the concave inner chord
        act_nums = [float(v) for v in re.findall(r"\d+(?:\.\d+)?", d0["svg_active_d"])]
        pas_nums = [float(v) for v in re.findall(r"\d+(?:\.\d+)?", d0["svg_passive_d"])]
        act_chord = math.hypot(act_nums[4] - act_nums[0], act_nums[5] - act_nums[1])
        pas_chord = math.hypot(pas_nums[4] - pas_nums[0], pas_nums[5] - pas_nums[1])
        self.assertGreater(act_chord, pas_chord)
        self.assertGreater(act_nums[1], pas_nums[1])

        py_inputs = [
            (6.0, 6.0),
            (1.0, 14.0),
            (3.0, 9.5),
            (3.0, 9.0),
            (12.0, 6.0),
            (11.5, 6.0),
            (6.0, 3.0),
            (0.0, 0.0),
            (20.0, 25.0),
            (float("nan"), float("nan")),
        ]
        self.assertEqual(len(payload["en"]["rows"]), len(py_inputs))
        self.assertEqual(len(payload["es"]["rows"]), len(py_inputs))
        for (dmc, hm), row_en, row_es in zip(py_inputs, payload["en"]["rows"], payload["es"]["rows"], strict=True):
            py_res = self.v.evaluate_a09_browser_slider(dmc, hm)
            self.assertEqual(tuple(row_en["readouts"]), py_res["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_res["readouts_es"])
            self.assertEqual(row_en["riseLabel"], py_res["rise_label"])
            self.assertEqual(row_en["loadLabel"], py_res["load_label"])
            self.assertEqual(row_en["inlineText"], py_res["inline_text"])
            self.assertEqual(row_en["ariaText"], py_res["aria_valuetext_en"])
            self.assertEqual(row_es["ariaText"], py_res["aria_valuetext_es"])
            self.assertEqual(row_en["alertAttr"], py_res["data_alert"])
            self.assertEqual(row_en["activeD"], py_res["svg_active_d"])
            self.assertEqual(row_en["passiveD"], py_res["svg_passive_d"])
            self.assertEqual(row_en["dotCx"], py_res["svg_dot_cx"])
            self.assertEqual(row_en["dotCy"], py_res["svg_dot_cy"])
            self.assertEqual(row_en["dotFill"], py_res["svg_dot_fill"])
            self.assertEqual(row_en["curvTxt"], py_res["svg_curv_text_en"])
            self.assertEqual(row_es["curvTxt"], py_res["svg_curv_text_es"])
            self.assertEqual(row_en["ventTxt"], py_res["svg_vent_text_en"])
            self.assertEqual(row_es["ventTxt"], py_res["svg_vent_text_es"])

        # Layer 1 Playground checks (EN + ES-MX formatValue, host readout parser, toggle & keyboard)
        self.assertEqual(payload["canvasTabIndex"], "0")
        self.assertEqual(payload["fmtEn30"], "30% RH")
        self.assertEqual(payload["fmtEs30"], "30% HR")
        pg30 = self.v.evaluate_a09_playground(30.0)
        pg35 = self.v.evaluate_a09_playground(35.0)
        pg92 = self.v.evaluate_a09_playground(92.0)
        self.assertIn("beech", payload["pgInitEn"].lower())
        self.assertIn("haya", payload["pgInitEs"].lower())
        self.assertNotIn("−", payload["pgInitEn"])
        self.assertNotIn("-", payload["pgInitEn"])
        self.assertRegex(payload["pgInitEn"], r"model ΔMC = \d+\.\d+%")
        self.assertIn("model ΔMC = 6.5%", payload["pgInitEn"])
        self.assertIn("30% HR", payload["pgInitEs"])
        self.assertIn("ΔMC modelo = 6.5%", payload["pgInitEs"])
        self.assertIn(f"κ = {pg30['kappa_2dp']:.2f} m⁻¹", payload["pgInitEn"])
        self.assertIn(f"κ = {pg30['kappa_2dp']:.2f} m⁻¹", payload["pgInitEs"])
        self.assertIn("κ = 1.42 m⁻¹", payload["pg35En"])
        self.assertTrue(any("κ = 1.42 m⁻¹" in s for s in payload["pg35Readouts"]))
        en_labels = {k for k, _ in payload["pg35ParsedEn"]}
        es_labels = {k for k, _ in payload["pg35ParsedEs"]}
        self.assertEqual(en_labels, {"Humidity", "κ", "Fin"})
        self.assertEqual(es_labels, {"Humedad", "κ", "Apertura"})
        self.assertEqual(payload["pgToggleRainSlider"], 92)
        self.assertEqual(payload["pgRainSlider"], 92)
        self.assertIn(f"κ = {pg92['kappa_2dp']:.2f} m⁻¹", payload["pgRainEn"])
        self.assertIn("92% HR", payload["pgRainEs"])
        self.assertIn("ΔMC modelo = 0.3%", payload["pgRainEs"])
        self.assertIn(f"κ = {pg92['kappa_2dp']:.2f} m⁻¹", payload["pgRainEs"])
        self.assertEqual(payload["pgRainPillEn"], "FLAT SHUT · SHADED (MODEL)")
        self.assertEqual(payload["pg59Pill"], "CURLED OPEN · DAYLIGHT")
        self.assertEqual(payload["pg59Toggle"], "dry")
        self.assertEqual(payload["pg60Pill"], "FLAT SHUT · SHADED (MODEL)")
        self.assertEqual(payload["pg60Toggle"], "rain")
        self.assertNotEqual(payload["pg59En"], payload["pg60En"])
        self.assertEqual(payload["pg60PillEs"], "PLANA Y CERRADA (MODELO)")
        self.assertTrue(any(f"κ = {pg92['kappa_2dp']:.2f} m⁻¹" in s for s in payload["pgRainReadouts"]))
        self.assertEqual(payload["pgAfterArrowRightClamp"], 95)
        self.assertEqual(payload["pgAfterArrowLeft"], 87)

    def test_bilingual_citations_voice_and_shorter_word_count(self) -> None:
        self.assertIn(HEADLINES["a09"]["support_en"], a09.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["a09"]["support_es"], a09.ES_TRANSLATION["plain_es"])

        es_blob = json.dumps(a09.ES_TRANSLATION, ensure_ascii=False)
        self.assertIsNone(re.search(r"\b(?:ustedes|vosotros|ordenador|fichero|demuestra|demostró|demostraron)\b", es_blob, re.I))

        cache = json.loads(CACHE_JSON.read_text(encoding="utf-8"))
        primary_doi = a09.FOLIO["scite"]["doi"].lower()
        self.assertIn(f"scite:{primary_doi}", cache)
        self.assertTrue(cache[f"scite:{primary_doi}"]["found"])
        self.assertFalse(cache[f"scite:{primary_doi}"]["retracted"])
        a09_src_blob = json.dumps(
            [a09.FOLIO, a09.LONGFORM_DATA, a09.DISPATCH, a09.ES_TRANSLATION],
            ensure_ascii=False,
        )
        extracted_dois = sorted({
            m.rstrip(".,;)]\"'\\").lower()
            for m in re.findall(r"10\.\d{4,9}/[^\s\"'<>)\]]+", a09_src_blob)
        })
        self.assertGreaterEqual(len(extracted_dois), 8)
        for d in extracted_dois:
            self.assertIn(f"doi:{d}", cache)
            self.assertTrue(cache[f"doi:{d}"]["found"])
            if f"scite:{d}" in cache:
                self.assertFalse(cache[f"scite:{d}"]["retracted"])

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("not a design method", a09.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertNotIn("Ukrainian-born", a09.LONGFORM_DATA["act1_dropcap"])
        self.assertIn("cellulose fiber orientation", a09.LONGFORM_DATA["act1_body"])
        self.assertIn("Dónde termina la analogía:", a09.ES_TRANSLATION["act2_analogy_es"])
        self.assertIn("A.02 + E.04 + A.08 → A.09", a09.ES_TRANSLATION["bridge_es"])
        self.assertIn("podrían", a09.ES_TRANSLATION["act4_deepening_es"])
        self.assertIn("not a design method", en_txt.lower())
        self.assertIn("no como método de diseño", es_txt.lower())
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIn("verify_a09_timoshenko_hygroscopic.py", en_txt)
        self.assertIn("verify_a09_timoshenko_hygroscopic.py", es_txt)
        self.assertNotIn("tectonic_verify.py", en_txt)
        self.assertNotIn("tectonic_verify.py", es_txt)

        en_raw_w, en_raw_p, en_clean_w, _ = _count_p_words(en_txt)
        es_raw_w, es_raw_p, es_clean_w, _ = _count_p_words(es_txt)

        # Strictly shorter than pre-improve baselines (depth-contract 3681 EN / 4149 ES; clean <p> 2673 EN / 3139 ES) while >= 2700 depth-contract & >= 52 <p>
        self.assertGreaterEqual(en_raw_w, 2700)
        self.assertLess(en_raw_w, 3681)
        self.assertGreaterEqual(es_raw_w, 2700)
        self.assertLess(es_raw_w, 4149)
        self.assertGreaterEqual(en_clean_w, 2400)
        self.assertLess(en_clean_w, 2673)
        self.assertGreaterEqual(es_clean_w, 2400)
        self.assertLess(es_clean_w, 3139)
        self.assertGreaterEqual(en_raw_p, 52)
        self.assertGreaterEqual(es_raw_p, 52)


if __name__ == "__main__":
    unittest.main()
