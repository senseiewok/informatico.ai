"""Deterministic parity, 3-solver agreement, negative-control, and Node ESM frontend tests for ES.24 (`capillary-wicking-kelvin-hysteresis-sieve`)."""
from __future__ import annotations

from fractions import Fraction
from html.parser import HTMLParser
import json
import math
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "skills" / "essays" / "capillary-wicking-kelvin-hysteresis-sieve"))

import build_cross_scale_essays  # noqa: E402
from folios.essays.e24_capillary_wicking_kelvin_hysteresis_sieve import (  # noqa: E402
    ESSAY,
    _filter_elan_shim_output,
    evaluate_cohan_hysteresis,
    evaluate_two_bubble_inversion,
    evaluate_washburn_zero_gravity,
    evaluate_young_laplace_jurin,
    extract_number_tokens,
    find_wide_narrow_crossover,
    integrate_tau_simpson,
    integrate_u_rk4_anchored,
    solve_washburn_gravity_u,
    washburn_gravity_tau,
    water_kelvin_length_nm,
)
from folios.learning_tools_remaining import LEARNING_TOOLS_REMAINING  # noqa: E402
from verify_essay_capillary_kelvin import run_verification  # noqa: E402


class ES24VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect_and_python_O(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.24")
        self.assertEqual(int(report["lean_theorems"]), 16)
        with self.assertRaisesRegex(AssertionError, r"gate1_young_laplace failed"):
            run_verification(planted_defect=True, defect_gate="gate1")
        with self.assertRaisesRegex(AssertionError, r"gate2_washburn_paradox failed"):
            run_verification(planted_defect=True, defect_gate="gate2")
        with self.assertRaisesRegex(AssertionError, r"gate3_cohan_hysteresis failed"):
            run_verification(planted_defect=True, defect_gate="gate3")

        ver_py = ROOT / "skills" / "essays" / "capillary-wicking-kelvin-hysteresis-sieve" / "verify_essay_capillary_kelvin.py"
        for gate_name, expected_msg in (
            ("gate1", "gate1_young_laplace failed"),
            ("gate2", "gate2_washburn_paradox failed"),
            ("gate3", "gate3_cohan_hysteresis failed"),
        ):
            opt_bad = subprocess.run(
                [sys.executable, "-O", "-X", "utf8", str(ver_py), "--planted-defect", "--defect-gate", gate_name],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            self.assertEqual(opt_bad.returncode, 1, opt_bad.stdout + opt_bad.stderr)
            self.assertIn(expected_msg, opt_bad.stdout)

    def test_gate1_young_laplace_two_bubble_and_guards(self) -> None:
        q = evaluate_young_laplace_jurin(Fraction(1, 4), 1)
        hyd = evaluate_young_laplace_jurin(Fraction(1, 4), Fraction(-1, 2))
        bub = evaluate_two_bubble_inversion(1, 2)
        self.assertEqual(q["pressure_ratio_exact"], "4/1")
        self.assertFalse(q["hydrophobic_barrier"])
        self.assertEqual(hyd["pressure_ratio_exact"], "-2/1")
        self.assertTrue(hyd["hydrophobic_barrier"])
        self.assertEqual(bub["pressure_ratio_1_over_2_exact"], "2/1")
        self.assertTrue(bub["small_drains_into_large"])

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_young_laplace_jurin(0)
        with self.assertRaisesRegex(ValueError, r"lie in \[-1, 1\]"):
            evaluate_young_laplace_jurin(1, Fraction(3, 2))
        with self.assertRaisesRegex(TypeError, r"not bool"):
            evaluate_young_laplace_jurin(True)  # type: ignore[arg-type]

    def test_gate2_washburn_three_solvers_underflow_safety_and_guards(self) -> None:
        w = evaluate_washburn_zero_gravity(Fraction(1, 4), 1, 1)
        w_def = evaluate_washburn_zero_gravity(Fraction(1, 4), 1, 1, planted_defect=True)
        self.assertEqual(w["l2_ratio_exact"], "1/4")
        self.assertAlmostEqual(float(w["l_ratio"]), 0.5, places=12)
        self.assertEqual(w["arrive_time_exact"], "4/1")
        self.assertTrue(w["narrow_slower_than_unit"])
        self.assertFalse(w_def["narrow_slower_than_unit"])

        # Wetting-only sign guard (Gate 2 rejects c <= 0)
        with self.assertRaisesRegex(ValueError, r"lie in \(0, 1\]"):
            evaluate_washburn_zero_gravity(Fraction(1, 4), 0)
        with self.assertRaisesRegex(ValueError, r"lie in \(0, 1\]"):
            evaluate_washburn_zero_gravity(Fraction(1, 4), Fraction(-1, 2))

        # Underflow safety at very large tau (no math domain error even at tau = 200)
        self.assertAlmostEqual(solve_washburn_gravity_u(200.0), 1.0, places=12)
        for tau_v in (0.10, 0.50, 1.00, 2.18861979, 4.00):
            u_inv = solve_washburn_gravity_u(tau_v)
            self.assertAlmostEqual(washburn_gravity_tau(u_inv), tau_v, places=12)
            self.assertAlmostEqual(integrate_tau_simpson(u_inv, steps=4000), tau_v, places=6)
            self.assertAlmostEqual(integrate_u_rk4_anchored(tau_v, u_start=0.05, steps=4000), u_inv, places=7)

        cr = find_wide_narrow_crossover(0.25)
        self.assertAlmostEqual(cr["t_cross"], 2.18861979, places=6)
        self.assertAlmostEqual(cr["h_cross"], 0.95695795, places=6)
        self.assertLess(cr["residual"], 1e-12)

    def test_gate3_kelvin_cohan_and_elan_filter(self) -> None:
        self.assertAlmostEqual(water_kelvin_length_nm(), 1.078238, places=4)
        c80 = evaluate_cohan_hysteresis(Fraction(4, 5))
        c50 = evaluate_cohan_hysteresis(Fraction(1, 2))
        c50_def = evaluate_cohan_hysteresis(Fraction(1, 2), planted_defect=True)
        self.assertEqual(c80["rh_evap_exact"], "16/25")
        self.assertEqual(c80["gap_exact"], "4/25")
        self.assertEqual(c50["rh_evap_exact"], "1/4")
        self.assertEqual(c50["gap_exact"], "1/4")
        self.assertTrue(c50["has_hysteresis_gap"])
        self.assertFalse(c50_def["has_hysteresis_gap"])

        with self.assertRaisesRegex(ValueError, r"strictly in \(0, 1\)"):
            evaluate_cohan_hysteresis(1)
        with self.assertRaisesRegex(ValueError, r"strictly in \(0, 1\)"):
            evaluate_cohan_hysteresis(0)
        self.assertIn("sorry", _filter_elan_shim_output("warning: failed to query latest release\nfile.lean:1: warning: uses 'sorry'"))

    def test_verifier_catches_mutated_printed_table_cell(self) -> None:
        for g in LEARNING_TOOLS_REMAINING["capillary-wicking-kelvin-hysteresis-sieve"]["glossary"]:
            en_t = extract_number_tokens(f"{g['term_en']} {g['plain_en']}")
            es_t = extract_number_tokens(f"{g['term_es']} {g['plain_es']}")
            self.assertEqual(en_t, es_t, g["id"])
            self.assertNotRegex(f"{g['term_es']} {g['plain_es']}", r"\d,\d", g["id"])
        sec_g2 = next(s for s in ESSAY["sections"] if s["id"] == "sec-gate2")
        t2 = next(b for b in sec_g2["blocks"] if b["type"] == "table")
        orig = t2["rows"][0][3]
        t2["rows"][0][3] = ("0.9999", "0.9999")
        try:
            with self.assertRaisesRegex(AssertionError, r"Table 2 row 0 ratio mismatch"):
                run_verification(planted_defect=False)
        finally:
            t2["rows"][0][3] = orig

    def test_node_esm_observatory_and_playground_parity_and_strict_csp(self) -> None:
        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node executable not available")

        class _InstParser(HTMLParser):
            def __init__(self) -> None:
                super().__init__()
                self.inputs: dict[str, dict[str, str]] = {}
                self.reads: dict[str, dict[str, str]] = {}
                self.svg_attrs: dict[str, str] = {}
                self.ck_attrs: dict[str, dict[str, str]] = {}
                self._active_read: str | None = None

            def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
                amap = {k: (v if v is not None else "") for k, v in attrs}
                if tag == "svg" and "tp-essay-svg" in amap.get("class", ""):
                    self.svg_attrs = amap
                if "data-cs-input" in amap:
                    self.inputs[amap["data-cs-input"]] = amap
                if "data-cs-read" in amap:
                    rn = amap["data-cs-read"]
                    self.reads[rn] = dict(amap, text="")
                    self._active_read = rn
                for k in amap:
                    if k.startswith("data-ck-"):
                        self.ck_attrs[f"[{k}]"] = amap

            def handle_data(self, data: str) -> None:
                if self._active_read is not None:
                    self.reads[self._active_read]["text"] += data

            def handle_endtag(self, tag: str) -> None:
                self._active_read = None

        p_en = _InstParser()
        p_en.feed(build_cross_scale_essays.render_instrument(ESSAY, is_es=False))
        p_es = _InstParser()
        p_es.feed(build_cross_scale_essays.render_instrument(ESSAY, is_es=True))
        self.assertEqual(set(p_en.inputs), {"pore_r", "cos_th", "log_t", "rh_cond"})
        self.assertEqual(p_es.svg_attrs.get("aria-label"), p_es.svg_attrs.get("data-aria-es"))

        ssr_payload = json.dumps({
            "inputs": p_en.inputs,
            "reads": p_en.reads,
            "svg": p_en.svg_attrs,
            "ck": p_en.ck_attrs,
            "lt": LEARNING_TOOLS_REMAINING["capillary-wicking-kelvin-hysteresis-sieve"],
        })
        js_probe = r"""
import { initCrossScaleEssays } from "./src/modules/cross-scale-essays.mjs";
import { PLAYGROUNDS } from "./src/modules/playgrounds-essays.mjs";
import { initLearningTools } from "./src/modules/learning-tools.mjs";

const SSR = JSON.parse(process.env.ES24_SSR_JSON);

function makeEl(attrs = {}, initVal = "", initText = "") {
  const map = new Map(Object.entries(attrs));
  const listeners = new Map();
  const el = {
    value: initVal,
    textContent: initText,
    getAttribute: (k) => (map.has(k) ? map.get(k) : null),
    setAttribute: (k, v) => { map.set(k, String(v)); },
    hasAttribute: (k) => map.has(k),
    addEventListener: (ev, fn) => { listeners.set(ev, fn); },
    fire: (ev) => { const fn = listeners.get(ev); if (fn) fn(); },
    get style() { throw new Error("CSP violation: .style accessed"); },
  };
  return el;
}

const svgRoot = makeEl(SSR.svg);
const poreInput = makeEl(SSR.inputs.pore_r, SSR.inputs.pore_r.value);
const cosInput = makeEl(SSR.inputs.cos_th, SSR.inputs.cos_th.value);
const logtInput = makeEl(SSR.inputs.log_t, SSR.inputs.log_t.value);
const rhInput = makeEl(SSR.inputs.rh_cond, SSR.inputs.rh_cond.value);
const koBtn = makeEl({ "data-cs-knockout": "" });
const statusEl = makeEl({ "data-cs-status": "" });
const svgEls = Object.fromEntries(Object.entries(SSR.ck).map(([sel, attrs]) => [sel, makeEl(attrs)]));
const readNames = Object.keys(SSR.reads);
const readEls = readNames.map((n) => makeEl(SSR.reads[n], "", SSR.reads[n].text));
const byRead = Object.fromEntries(readNames.map((n, i) => [n, readEls[i]]));

const instRoot = {
  attrs: new Map([["data-cs-instrument", "capillary_kelvin_sieve"]]),
  getAttribute(k) { return this.attrs.get(k) ?? null; },
  setAttribute(k, v) { this.attrs.set(k, String(v)); },
  hasAttribute(k) { return this.attrs.has(k); },
  querySelector(sel) {
    if (sel === ".tp-essay-svg") return svgRoot;
    if (sel === '[data-cs-input="pore_r"]') return poreInput;
    if (sel === '[data-cs-input="cos_th"]') return cosInput;
    if (sel === '[data-cs-input="log_t"]') return logtInput;
    if (sel === '[data-cs-input="rh_cond"]') return rhInput;
    if (sel === "[data-cs-knockout]") return koBtn;
    if (sel === "[data-cs-status]") return statusEl;
    return svgEls[sel] || null;
  },
  querySelectorAll(sel) {
    if (sel === "[data-cs-read]") return readEls;
    return [];
  },
};

const winListeners = [];
globalThis.window = { addEventListener: (ev, fn) => { winListeners.push([ev, fn]); } };
globalThis.document = {
  documentElement: { lang: "en" },
  querySelectorAll(sel) { return sel === '[data-cs-instrument="capillary_kelvin_sieve"]' ? [instRoot] : []; },
};

initCrossScaleEssays(globalThis.document);
const bootReads = Object.fromEntries(readNames.map((n) => [n, byRead[n].textContent]));
const out = {
  boot_reads: bootReads,
  en_default: {
    g1: byRead.g1_gate.textContent,
    g2: byRead.g2_gate.textContent,
    g3: byRead.g3_gate.textContent,
    race: byRead.race_svg.textContent,
    cohan: byRead.cohan_svg.textContent,
    wideDotCy: svgEls["[data-ck-wide-dot]"].getAttribute("cy"),
    narrowDotCy: svgEls["[data-ck-narrow-dot]"].getAttribute("cy"),
  },
};

// Empty-string clampNum fallback test
cosInput.value = "   ";
rhInput.value = "";
cosInput.fire("input");
out.empty_fallback = { cos: byRead.cos_th.textContent, rh: byRead.rh_cond.textContent, g2: byRead.g2_gate.textContent };
rhInput.value = "0.80";

// Test neutral wetting (c = 0.00) and hydrophobic mode (c = -0.50) + wideCurve/pullCurve reactivity
cosInput.value = "0.00";
cosInput.fire("input");
out.en_neutral = {
  g1: byRead.g1_gate.textContent,
  race: byRead.race_svg.textContent,
  status: statusEl.textContent,
  wideCeilY: svgEls["[data-ck-wide-ceiling]"].getAttribute("y1"),
};

cosInput.value = "-0.50";
cosInput.fire("input");
out.en_hydrophobic = {
  g1: byRead.g1_gate.textContent,
  g2: byRead.g2_gate.textContent,
  logt: byRead.log_t.textContent,
  pullPts: svgEls["[data-ck-pull-curve]"].getAttribute("points"),
};
koBtn.fire("click");
out.en_hydrophobic_defect = {
  g1: byRead.g1_gate.textContent,
  ps: byRead.ps_svg.textContent,
  status: statusEl.textContent,
};
koBtn.fire("click");

// Non-default pore_r=1.00 (unit pore EQUAL + agrees at rho=1), log_t=0.60, rh_cond=0.50
cosInput.value = "1.00";
poreInput.value = "1.00";
logtInput.value = "0.60";
rhInput.value = "0.50";
poreInput.fire("input");
koBtn.fire("click");
out.en_unit_defect = {
  race: byRead.race_svg.textContent,
  g1: byRead.g1_gate.textContent,
  g2: byRead.g2_gate.textContent,
  g3: byRead.g3_gate.textContent,
  status: statusEl.textContent,
};
koBtn.fire("click");
poreInput.value = "0.25";
logtInput.value = "0.34";
rhInput.value = "0.80";
poreInput.fire("input");

// Test Spanish toggle + SVG aria-label sync + defect toggle
globalThis.document.documentElement.lang = "es-MX";
winListeners.forEach(([ev, fn]) => { if (ev === "tp-lang-change") fn(); });
out.es_boot_reads = Object.fromEntries(readNames.map((n) => [n, byRead[n].textContent]));
out.es_svg_aria = svgRoot.getAttribute("aria-label");
out.es_default = { g1: byRead.g1_gate.textContent, g3: byRead.g3_gate.textContent };
koBtn.fire("click");
out.es_defect = { g1: byRead.g1_gate.textContent, g2: byRead.g2_gate.textContent, g3: byRead.g3_gate.textContent, state: statusEl.getAttribute("data-state") };

// Test Law 24 playground (canvas text/pill/readout parity, formatValue(v) before onInput(v), ArrowLeft, EN + es-MX)
let rangeCfg = null;
let toggleCfg = null;
let drawFn = null;
let keyFn = null;
let lastInsight = "";
let lastInsightEs = "";
let pgEs = false;
let paintedTexts = [];
let paintedPills = [];
let paintedReadouts = [];
const fakeC2d = { save() {}, restore() {}, beginPath() {}, moveTo() {}, lineTo() {}, stroke() {}, setLineDash() {} };
const pg = {
  c2d: fakeC2d,
  L: (en, es) => (pgEs ? es : en),
  pal: { card: "#fff", ink: "#111", slate: "#555", minium: "#c00", prussian: "#036", verdigris: "#064", sienna: "#a50", rule: "#ccc", ruleStrong: "#999" },
  clear() { paintedTexts = []; paintedPills = []; paintedReadouts = []; },
  line() {}, circle() {}, rect() {}, roundRect() {},
  text(s, _x, _y, opts = {}) { paintedTexts.push(String(s)); if (opts.readout) paintedReadouts.push(opts.readout); },
  pill(s) { paintedPills.push(String(s)); },
  addRange(cfg) { rangeCfg = cfg; return { setValue(v) { cfg.value = v; } }; },
  addToggleGroup(cfg) { toggleCfg = cfg; },
  setInsight(en, es) { lastInsight = en; lastInsightEs = es; },
  setDraw(fn) { drawFn = fn; },
  onKey(fn) { keyFn = fn; },
};
PLAYGROUNDS["capillary-wicking-kelvin-hysteresis-sieve"](pg);
drawFn();
out.pg_boot = { fmt: rangeCfg.formatValue(11), insight: lastInsight, insightEs: lastInsightEs, texts: paintedTexts.slice(), pills: paintedPills.slice(), readouts: paintedReadouts.length };
const fmtBefore = rangeCfg.formatValue(24);
rangeCfg.onInput(24);
drawFn();
out.pg_race_200 = { fmtBefore, insight: lastInsight, texts: paintedTexts.slice() };
const fmtRace2 = rangeCfg.formatValue(10);
out.pg_race_2 = fmtRace2;
const keyHandled = keyFn ? keyFn({ key: "ArrowLeft" }) : false;
out.pg_key_handled = keyHandled;
out.pg_after_left_fmt = rangeCfg.formatValue(rangeCfg.value);
pgEs = true;
rangeCfg.onInput(11);
drawFn();
out.pg_race_es = { texts: paintedTexts.slice(), pills: paintedPills.slice(), insightEs: lastInsightEs };
pgEs = false;
toggleCfg.onChange("cohan");
rangeCfg.onInput(0);
drawFn();
out.pg_cohan_35 = { texts: paintedTexts.slice(), insight: lastInsight };
const fmtCohan50 = rangeCfg.formatValue(6);
rangeCfg.onInput(6);
pgEs = true;
drawFn();
out.pg_cohan_50 = { fmtCohan50, insight: lastInsight, insightEs: lastInsightEs, textsEs: paintedTexts.slice(), pillsEs: paintedPills.slice() };
pgEs = false;
toggleCfg.onChange("paradox");
const fmtParadox25 = rangeCfg.formatValue(0);
rangeCfg.onInput(0);
drawFn();
out.pg_paradox_25 = { fmtParadox25, insight: lastInsight, texts: paintedTexts.slice() };
rangeCfg.onInput(15);
drawFn();
out.pg_paradox_100 = lastInsight;
rangeCfg.onInput(24);
drawFn();
out.pg_paradox_145 = { insight: lastInsight, texts: paintedTexts.slice() };

// Test Law 25 initLearningTools client-side glossary rendering in EN and es-MX
function makeDomNode(tag) {
  const attrs = new Map();
  const listeners = new Map();
  const node = {
    tagName: tag.toUpperCase(),
    className: "",
    textContent: "",
    type: "",
    id: "",
    dataset: {},
    isConnected: true,
    children: [],
    classList: { add(c) { node.className = `${node.className} ${c}`.trim(); } },
    get firstChild() { return node.children[0] || null; },
    appendChild(ch) { node.children.push(ch); return ch; },
    removeChild(ch) { const idx = node.children.indexOf(ch); if (idx >= 0) node.children.splice(idx, 1); return ch; },
    setAttribute(k, v) { attrs.set(k, String(v)); },
    getAttribute(k) { return attrs.has(k) ? attrs.get(k) : null; },
    addEventListener(ev, fn) { listeners.set(ev, fn); },
    click() { const fn = listeners.get("click"); if (fn) fn(); },
    allText() { return [node.textContent, ...node.children.map((c) => c.allText())].join(" ").trim(); },
  };
  return node;
}
globalThis.document.createElement = makeDomNode;
globalThis.document.getElementById = () => null;
const ltScript = makeDomNode("script");
ltScript.setAttribute("data-learning-tools", "capillary-wicking-kelvin-hysteresis-sieve");
ltScript.textContent = JSON.stringify(SSR.lt);
const ltHost = makeDomNode("section");
const ltScope = {
  querySelectorAll(sel) { return sel.includes("data-learning-tools") ? [ltScript] : []; },
  querySelector(sel) { return sel === '[data-lt-gloss="capillary-wicking-kelvin-hysteresis-sieve"]' ? ltHost : null; },
};
globalThis.document.documentElement.lang = "en";
initLearningTools(ltScope);
const firstBtnEn = ltHost.children[1].children[1];
firstBtnEn.click();
out.lt_en = ltHost.allText();
globalThis.document.documentElement.lang = "es-MX";
winListeners.forEach(([ev, fn]) => { if (ev === "tp-lang-change") fn(); });
const secondBtnEs = ltHost.children[1].children[1];
secondBtnEs.click();
out.lt_es = ltHost.allText();

console.log(JSON.stringify(out));
"""
        env = dict(subprocess.os.environ, ES24_SSR_JSON=ssr_payload)
        res = subprocess.run(
            [node_bin, "--input-type=module", "-e", js_probe],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        for rn, info in p_en.reads.items():
            self.assertEqual(data["boot_reads"][rn], info["data-en"], f"SSR EN drift on {rn}")
            self.assertEqual(data["es_boot_reads"][rn], info["data-es"], f"SSR es-MX drift on {rn}")
        self.assertEqual(data["es_svg_aria"], p_en.svg_attrs["data-aria-es"])
        self.assertIn("4.00× suction", data["en_default"]["g1"])
        self.assertEqual(data["en_default"]["g2"], "0.50× speed · h_n/h_w = 1.00")
        self.assertIn("64.0%", data["en_default"]["g3"])
        self.assertEqual(data["en_default"]["race"], "h_w=0.957 h_n=0.957 (t̃=2.19 CROSS)")
        self.assertEqual(data["en_default"]["cohan"], "RH: 80%→64% (Δ=16%)")
        self.assertEqual(data["en_default"]["wideDotCy"], "204.5")
        self.assertEqual(data["en_default"]["narrowDotCy"], "204.5")
        self.assertIn("1.00 (wetting)", data["empty_fallback"]["cos"])
        self.assertIn("80% (r ≈ 2.42 nm)", data["empty_fallback"]["rh"])
        self.assertIn("h_n/h_w = 1.00", data["empty_fallback"]["g2"])
        self.assertIn("neutral", data["en_neutral"]["g1"])
        self.assertIn("flat meniscus", data["en_neutral"]["race"])
        self.assertEqual(data["en_neutral"]["wideCeilY"], "250.0")
        self.assertIn("-2.00× hydrophobic barrier", data["en_hydrophobic"]["g1"])
        self.assertIn("Gate 2 inactive", data["en_hydrophobic"]["g2"])
        self.assertNotIn("crossover", data["en_hydrophobic"]["logt"])
        self.assertIn("304.0,91.6", data["en_hydrophobic"]["pullPts"])
        self.assertIn("DEFECT", data["en_hydrophobic_defect"]["g1"])
        self.assertEqual(data["en_hydrophobic_defect"]["ps"], "DEF: ΔP=-0.50 (true -2.00)")
        self.assertNotIn("0.00× speed vs. 0.00×", data["en_hydrophobic_defect"]["status"])
        self.assertIn("Gate 2 inactive", data["en_hydrophobic_defect"]["status"])
        self.assertEqual(data["en_unit_defect"]["race"], "h_w=0.993 h_n=0.993 (t̃=3.98 EQUAL)")
        self.assertIn("agrees at ρ=1", data["en_unit_defect"]["g1"])
        self.assertIn("agrees at ρ=1", data["en_unit_defect"]["g2"])
        self.assertIn("DEFECT rev. 50.0% (true 25.0%)", data["en_unit_defect"]["g3"])
        self.assertIn("agree at unit radius", data["en_unit_defect"]["status"])
        self.assertIn("4.00× succión", data["es_default"]["g1"])
        self.assertIn("64.0%", data["es_default"]["g3"])
        self.assertIn("DEFECTO 1.00× (oculta 4.00×)", data["es_defect"]["g1"])
        self.assertIn("DEFECTO 2.00× (real 0.50×)", data["es_defect"]["g2"])
        self.assertIn("DEFECTO rev. 80.0% (real 64.0%)", data["es_defect"]["g3"])
        self.assertEqual(data["es_defect"]["state"], "defect")
        self.assertEqual(data["pg_boot"]["fmt"], "t̃* = 2.1886")
        self.assertIn("t̃* = 2.1886", data["pg_boot"]["insight"])
        self.assertIn("ρ_r = 1/4", data["pg_boot"]["insight"])
        self.assertIn("CROSSOVER t̃* = 2.1886", data["pg_boot"]["pills"])
        self.assertEqual(data["pg_boot"]["readouts"], 3)
        self.assertIn("200.00", data["pg_race_200"]["fmtBefore"])
        self.assertIn("3.934", data["pg_race_200"]["insight"])
        self.assertIn("h_n: 3.934", data["pg_race_200"]["texts"])
        self.assertIn("2.00", data["pg_race_2"])
        self.assertTrue(data["pg_key_handled"])
        self.assertIn("120.00", data["pg_after_left_fmt"])
        self.assertIn("h_w: 0.957", data["pg_race_es"]["texts"])
        self.assertIn("CRUCE t̃* = 2.1886", data["pg_race_es"]["pills"])
        self.assertIn("ρ_r = 1/4", data["pg_race_es"]["insightEs"])
        self.assertIn("12.25%", data["pg_cohan_35"]["texts"])
        self.assertIn("ΔRH = 22.75%", data["pg_cohan_35"]["texts"])
        self.assertIn("50.0%", data["pg_cohan_50"]["fmtCohan50"])
        self.assertIn("25.00%", data["pg_cohan_50"]["insight"])
        self.assertIn("% RH", data["pg_cohan_50"]["insightEs"])
        self.assertIn("BRECHA MÁX. 25%", data["pg_cohan_50"]["pillsEs"])
        self.assertIn("0.25", data["pg_paradox_25"]["fmtParadox25"])
        self.assertIn("4.00×", data["pg_paradox_25"]["insight"])
        self.assertIn("reference radius", data["pg_paradox_100"])
        self.assertIn("0.69×", data["pg_paradox_145"]["insight"])
        self.assertIn("1.20×", data["pg_paradox_145"]["insight"])
        self.assertIn("0.69×", data["pg_paradox_145"]["texts"])
        self.assertIn("mean-speed mobility (r²)", data["lt_en"])
        self.assertNotIn("Poiseuille conductance", data["lt_en"])
        self.assertIn("Tiempo gravitacional", data["lt_es"])
        self.assertIn("movilidad media (r²)", data["lt_es"])


if __name__ == "__main__":
    unittest.main()
