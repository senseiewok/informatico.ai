"""Deterministic parity, 3-solver agreement, negative-control, and Node ESM frontend tests for ES.24 (`capillary-wicking-kelvin-hysteresis-sieve`)."""
from __future__ import annotations

from fractions import Fraction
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

from folios.essays.e24_capillary_wicking_kelvin_hysteresis_sieve import (  # noqa: E402
    _filter_elan_shim_output,
    evaluate_cohan_hysteresis,
    evaluate_two_bubble_inversion,
    evaluate_washburn_zero_gravity,
    evaluate_young_laplace_jurin,
    find_wide_narrow_crossover,
    integrate_tau_simpson,
    integrate_u_rk4_anchored,
    solve_washburn_gravity_u,
    washburn_gravity_tau,
    water_kelvin_length_nm,
)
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

    def test_node_esm_observatory_and_playground_parity_and_strict_csp(self) -> None:
        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node executable not available")
        js_probe = r"""
import { initCrossScaleEssays } from "./src/modules/cross-scale-essays.mjs";
import { PLAYGROUNDS } from "./src/modules/playgrounds-essays.mjs";

function makeEl(attrs = {}, initVal = "") {
  const map = new Map(Object.entries(attrs));
  const listeners = new Map();
  const el = {
    value: initVal,
    textContent: "",
    getAttribute: (k) => (map.has(k) ? map.get(k) : null),
    setAttribute: (k, v) => { map.set(k, String(v)); },
    hasAttribute: (k) => map.has(k),
    addEventListener: (ev, fn) => { listeners.set(ev, fn); },
    fire: (ev) => { const fn = listeners.get(ev); if (fn) fn(); },
    get style() { throw new Error("CSP violation: .style accessed"); },
  };
  return el;
}

const poreInput = makeEl({ "data-cs-input": "pore_r" }, "0.25");
const cosInput = makeEl({ "data-cs-input": "cos_th" }, "1.00");
const logtInput = makeEl({ "data-cs-input": "log_t" }, "0.34");
const rhInput = makeEl({ "data-cs-input": "rh_cond" }, "0.80");
const koBtn = makeEl({ "data-cs-knockout": "" });
const statusEl = makeEl({ "data-cs-status": "" });
const svgEls = {
  "[data-ck-wide-ceiling]": makeEl(),
  "[data-ck-wide-curve]": makeEl(),
  "[data-ck-time-line]": makeEl(),
  "[data-ck-narrow-curve]": makeEl(),
  "[data-ck-wide-dot]": makeEl(),
  "[data-ck-narrow-dot]": makeEl(),
  "[data-ck-pull-curve]": makeEl(),
  "[data-ck-spd-curve]": makeEl(),
  "[data-ck-pull-dot]": makeEl(),
  "[data-ck-spd-dot]": makeEl(),
  "[data-ck-cohan-curve]": makeEl(),
  "[data-ck-gap-line]": makeEl(),
  "[data-ck-cohan-dot]": makeEl(),
};
const readNames = ["pore_r", "cos_th", "log_t", "rh_cond", "race_svg", "ps_svg", "cohan_svg", "g1_gate", "g2_gate", "g3_gate"];
const readEls = readNames.map((n) => makeEl({ "data-cs-read": n }));
const byRead = Object.fromEntries(readNames.map((n, i) => [n, readEls[i]]));

const instRoot = {
  attrs: new Map([["data-cs-instrument", "capillary_kelvin_sieve"]]),
  getAttribute(k) { return this.attrs.get(k) ?? null; },
  setAttribute(k, v) { this.attrs.set(k, String(v)); },
  hasAttribute(k) { return this.attrs.has(k); },
  querySelector(sel) {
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
const out = {
  en_default: { g1: byRead.g1_gate.textContent, g2: byRead.g2_gate.textContent, g3: byRead.g3_gate.textContent, cohan: byRead.cohan_svg.textContent },
};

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

// Test Spanish toggle + defect toggle
cosInput.value = "1.00";
cosInput.fire("input");
globalThis.document.documentElement.lang = "es-MX";
winListeners.forEach(([ev, fn]) => { if (ev === "tp-lang-change") fn(); });
out.es_default = { g1: byRead.g1_gate.textContent, g3: byRead.g3_gate.textContent };
koBtn.fire("click");
out.es_defect = { g1: byRead.g1_gate.textContent, g2: byRead.g2_gate.textContent, g3: byRead.g3_gate.textContent, state: statusEl.getAttribute("data-state") };

// Test Law 24 playground (including formatValue(v) called BEFORE onInput(v), keyboard ArrowLeft, unit & wide paradox branches)
let rangeCfg = null;
let toggleCfg = null;
let drawFn = null;
let keyFn = null;
let lastInsight = "";
const fakeC2d = { save() {}, restore() {}, beginPath() {}, moveTo() {}, lineTo() {}, stroke() {}, setLineDash() {} };
const pg = {
  c2d: fakeC2d,
  L: (en, es) => en,
  pal: { card: "#fff", ink: "#111", slate: "#555", minium: "#c00", prussian: "#036", verdigris: "#064", sienna: "#a50", rule: "#ccc", ruleStrong: "#999" },
  clear() {}, line() {}, circle() {}, text() {}, pill() {}, rect() {}, roundRect() {},
  addRange(cfg) { rangeCfg = cfg; return { setValue(v) { cfg.value = v; } }; },
  addToggleGroup(cfg) { toggleCfg = cfg; },
  setInsight(en, es) { lastInsight = en; },
  setDraw(fn) { drawFn = fn; },
  onKey(fn) { keyFn = fn; },
};
PLAYGROUNDS["capillary-wicking-kelvin-hysteresis-sieve"](pg);
const fmtBefore = rangeCfg.formatValue(24);
rangeCfg.onInput(24);
drawFn();
out.pg_race_200 = { fmtBefore, insight: lastInsight };
const fmtRace2 = rangeCfg.formatValue(10);
out.pg_race_2 = fmtRace2;
const keyHandled = keyFn ? keyFn({ key: "ArrowLeft" }) : false;
out.pg_key_handled = keyHandled;
toggleCfg.onChange("cohan");
const fmtCohan50 = rangeCfg.formatValue(6);
rangeCfg.onInput(6);
drawFn();
out.pg_cohan_50 = { fmtCohan50, insight: lastInsight };
toggleCfg.onChange("paradox");
const fmtParadox25 = rangeCfg.formatValue(0);
rangeCfg.onInput(0);
drawFn();
out.pg_paradox_25 = { fmtParadox25, insight: lastInsight };
rangeCfg.onInput(15);
drawFn();
out.pg_paradox_100 = lastInsight;
rangeCfg.onInput(24);
drawFn();
out.pg_paradox_145 = lastInsight;

console.log(JSON.stringify(out));
"""
        res = subprocess.run(
            [node_bin, "--input-type=module", "-e", js_probe],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertIn("4.00× suction", data["en_default"]["g1"])
        self.assertIn("0.50× speed", data["en_default"]["g2"])
        self.assertIn("64.0%", data["en_default"]["g3"])
        self.assertIn("neutral", data["en_neutral"]["g1"])
        self.assertIn("flat meniscus", data["en_neutral"]["race"])
        self.assertEqual(data["en_neutral"]["wideCeilY"], "250.0")
        self.assertIn("-2.00× hydrophobic barrier", data["en_hydrophobic"]["g1"])
        self.assertIn("Gate 2 inactive", data["en_hydrophobic"]["g2"])
        self.assertNotIn("crossover", data["en_hydrophobic"]["logt"])
        self.assertIn("DEFECT", data["en_hydrophobic_defect"]["g1"])
        self.assertNotIn("0.00× speed instead of 0.00×", data["en_hydrophobic_defect"]["status"])
        self.assertIn("4.00× succión", data["es_default"]["g1"])
        self.assertIn("64.0%", data["es_default"]["g3"])
        self.assertIn("DEFECTO", data["es_defect"]["g1"])
        self.assertEqual(data["es_defect"]["state"], "defect")
        self.assertIn("200.00", data["pg_race_200"]["fmtBefore"])
        self.assertIn("3.934", data["pg_race_200"]["insight"])
        self.assertIn("2.00", data["pg_race_2"])
        self.assertTrue(data["pg_key_handled"])
        self.assertIn("50.0%", data["pg_cohan_50"]["fmtCohan50"])
        self.assertIn("25.00%", data["pg_cohan_50"]["insight"])
        self.assertIn("0.25", data["pg_paradox_25"]["fmtParadox25"])
        self.assertIn("4.00×", data["pg_paradox_25"]["insight"])
        self.assertIn("reference radius", data["pg_paradox_100"])
        self.assertIn("speeds up to", data["pg_paradox_145"])


if __name__ == "__main__":
    unittest.main()
