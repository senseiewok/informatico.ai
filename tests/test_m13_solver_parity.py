#!/usr/bin/env python3
"""Solver parity, exact SRG/Hoffman/rank algebra, planted-defect, and grounding tests for Folio M.13."""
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

from folios import PLATE_CAPTIONS  # noqa: E402
from folios.math import m13  # noqa: E402
from folios.plate_alts import PLATE_ALTS  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m13" / "verify_m13_shannon_capacity.py"
SKILL_MD = ROOT / "skills" / "math" / "m13" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_m13_shannon_capacity.py.txt"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "math" / "m13" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m13" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m13_shannon_capacity", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _extract_balanced_block(src: str, header: str) -> str:
    start = src.index(header)
    brace_open = src.index("{", start)
    depth = 0
    for idx in range(brace_open, len(src)):
        ch = src[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return src[start : idx + 1]
    raise ValueError(f"Unbalanced braces for {header}")


def _eval_js_m13(n_val: int, k_val: int, lang: str = "en") -> dict[str, str]:
    node = shutil.which("node")
    if not node:
        raise unittest.SkipTest("node not installed")
    src = SOLVERS_JS.read_text(encoding="utf-8")
    block = _extract_balanced_block(src, 'if (slug === "m13") {')
    harness = f"""
const attrs = {{}};
const makeEl = () => ({{
  textContent: "",
  _attrs: {{}},
  setAttribute(k, v) {{ this._attrs[k] = String(v); }},
  getAttribute(k) {{ return this._attrs[k] || null; }},
}});
const pLabel = makeEl();
const cLabel = makeEl();
const inlineP = makeEl();
const barrierOut = makeEl();
const fluxOut = makeEl();
const ethOut = makeEl();
const qedOut = makeEl();
const m13Dot = makeEl();
let telemetry = "";
const syncSvgStageTelemetry = (s, msg) => {{ telemetry = `${{s}}:${{msg}}`; }};
const document = {{
  documentElement: {{ getAttribute: (k) => (k === "lang" ? {json.dumps(lang)} : null) }},
  getElementById: (id) => (id === "tp-svg-math-point" ? m13Dot : null),
}};
function run(slug, v0, v1) {{
  {block}
}}
run("m13", {n_val}, {k_val});
console.log(JSON.stringify({{
  pLabel: pLabel.textContent,
  cLabel: cLabel.textContent,
  inlineP: inlineP.textContent,
  ariaValueNow: inlineP.getAttribute("aria-valuenow"),
  ariaValueText: inlineP.getAttribute("aria-valuetext"),
  r0: barrierOut.textContent,
  r1: fluxOut.textContent,
  r2: ethOut.textContent,
  r3: qedOut.textContent,
  dotCx: m13Dot.getAttribute("cx"),
  dotCy: m13Dot.getAttribute("cy"),
  telemetry,
}}));
"""
    proc = subprocess.run(
        [node, "-e", harness],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(proc.stdout.strip())


class M13SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate_and_plate_caption_parity(self) -> None:
        self.assertEqual(m13.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(m13.FOLIO["date_published"], "2026-11-21")
        self.assertEqual(m13.FOLIO["date_redated"], "2026-11-21")
        self.assertEqual(
            m13.FOLIO["primary_kernel"],
            "skills/math/m13/verify_m13_shannon_capacity.py",
        )
        self.assertTrue(VERIFIER.is_file())
        self.assertTrue(CHECKER_TXT.is_file())
        checker_raw = CHECKER_TXT.read_text(encoding="utf-8")
        self.assertIn("srg_algebra_ok", checker_raw)
        self.assertNotIn("\x08", checker_raw)
        self.assertNotIn("oxtimes", checker_raw)
        self.assertEqual(m13.PLATE_CAPTION["alt"], PLATE_ALTS["m13"])
        self.assertEqual(PLATE_CAPTIONS["m13"]["alt"], PLATE_ALTS["m13"])
        self.assertLessEqual(len(m13.PLATE_CAPTION["alt"]), 125)

    def test_no_ascii_backspace_control_character_in_sources_or_outputs(self) -> None:
        for path in (
            ROOT / "tools" / "folios" / "math" / "m13.py",
            VERIFIER,
            SKILL_MD,
            EN_HTML,
            ES_HTML,
        ):
            raw = path.read_text(encoding="utf-8")
            self.assertNotIn("\x08", raw, f"Unexpected ASCII backspace \\x08 in {path}")
            self.assertNotIn("oxtimes", raw, f"Corrupted \\boxtimes escape in {path}")
        self.assertIn("G^{⊠k}", SKILL_MD.read_text(encoding="utf-8"))

    def test_verifier_passes_clean_and_fails_planted_defect(self) -> None:
        clean = self.v.run_verification(planted_defect=False)
        self.assertEqual(clean["status"], "PASS")
        self.assertAlmostEqual(clean["c5_slider"]["lovasz_theta"], math.sqrt(5.0), places=5)
        self.assertAlmostEqual(clean["c7_slider"]["lovasz_theta"], 3.317667, places=5)
        self.assertAlmostEqual(clean["c7_slider"]["best_lower_rate"], 3.257866, places=5)
        self.assertEqual(clean["haemers_schlafli"]["vartheta_sbar"], 9.0)
        self.assertEqual(clean["haemers_schlafli"]["vartheta_s"], 3.0)
        self.assertEqual(clean["haemers_schlafli"]["haemers_rank_bound"], 7)

        defect = self.v.run_verification(planted_defect=True)
        self.assertEqual(defect["status"], "FAIL")
        self.assertFalse(defect["c5_umbrella"]["umbrella_ok"])
        self.assertFalse(defect["haemers_schlafli"]["haemers_ok"])
        self.assertIsNone(defect["haemers_schlafli"]["vartheta_sbar"])

        proc = subprocess.run(
            [sys.executable, str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)

    def test_invalid_inputs_raise_expected_value_error_messages(self) -> None:
        with self.assertRaisesRegex(ValueError, "cycle_n must be an integer"):
            self.v.evaluate_odd_cycle_slider(cycle_n=True, block_k=2)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "block_k must be an integer"):
            self.v.evaluate_odd_cycle_slider(cycle_n=5, block_k=False)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"odd integer >= 5"):
            self.v.evaluate_odd_cycle_slider(cycle_n=4, block_k=2)
        with self.assertRaisesRegex(ValueError, r"odd integer >= 5"):
            self.v.evaluate_odd_cycle_slider(cycle_n=3, block_k=2)
        with self.assertRaisesRegex(ValueError, r"block_k must lie in \[1, 5\]"):
            self.v.evaluate_odd_cycle_slider(cycle_n=5, block_k=0)
        with self.assertRaisesRegex(ValueError, r"block_k must lie in \[1, 5\]"):
            self.v.evaluate_odd_cycle_slider(cycle_n=5, block_k=6)

    def test_js_python_solver_parity_en_and_es(self) -> None:
        cases = [(5, 1), (5, 2), (5, 3), (7, 2), (7, 5), (9, 2), (9, 3), (11, 2), (13, 2)]
        expected_dots = {5: ("62", "152"), 7: ("136", "126"), 9: ("210", "98"), 11: ("284", "72"), 13: ("344", "50")}
        for n_val, k_val in cases:
            py = self.v.evaluate_odd_cycle_slider(cycle_n=n_val, block_k=k_val)
            en = _eval_js_m13(n_val, k_val, lang="en")
            es = _eval_js_m13(n_val, k_val, lang="es-MX")

            expected_r2 = (
                f"{py['alpha_single']} ≤ {py['lovasz_theta']:.4f} ≤ "
                f"{py['fractional_alpha_star']:.3f} ≤ {py['clique_cover_chi_bar']}"
            )
            self.assertEqual(en["pLabel"], f"n = {n_val}")
            self.assertEqual(en["cLabel"], f"k = {k_val}")
            self.assertEqual(en["ariaValueNow"], str(n_val))
            self.assertIn(f"{py['lovasz_theta']:.6f}", en["r0"])
            self.assertIn(f"{py['best_lower_rate']:.6f}", en["r1"])
            self.assertEqual(en["r2"], expected_r2)
            self.assertEqual(es["r2"], expected_r2)
            self.assertIn(f"{py['open_gap']:.6f}", en["r3"])
            self.assertEqual((en["dotCx"], en["dotCy"]), expected_dots[n_val])
            self.assertTrue(en["telemetry"].startswith("m13:"))

            self.assertIn(f"{py['lovasz_theta']:.6f}", es["r0"])
            self.assertIn(f"{py['best_lower_rate']:.6f} en n = {n_val}, k = {k_val}", es["r1"])
            self.assertIn("ciclo impar", es["ariaValueText"])
            if n_val == 5 and k_val == 2:
                self.assertIn("CERRADO EN C_5", es["r3"])
                self.assertIn("CLOSED ON C_5", en["r3"])
            elif n_val > 5:
                self.assertIn("BRECHA ABIERTA", es["r3"])
                self.assertIn("OPEN GAP", en["r3"])

    def test_init_plate_solvers_live_lang_toggle_and_remount_cleanup(self) -> None:
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node not installed")
        ids = [
            "tp-math-prime", "tp-math-clause", "tp-math-prime-val", "tp-math-clause-val",
            "tp-inline-prime", "tp-readout-barrier", "tp-readout-flux", "tp-readout-eth",
            "tp-readout-qed-box", "tp-readout-qed", "tp-svg-math-point",
        ]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = val;
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const activeObservers = new Set();
globalThis.MutationObserver = class {{
  constructor(cb) {{ this.cb = cb; }}
  observe() {{ activeObservers.add(this); }}
  disconnect() {{ activeObservers.delete(this); }}
}};
const langListeners = new Set();
globalThis.window = {{
  location: {{ pathname: '/math/m13/' }},
  addEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.add(fn); }},
  removeEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.delete(fn); }},
}};
const sharedDocEl = new El('html');
sharedDocEl.nodeType = 1;
sharedDocEl.setAttribute('lang', 'en');
const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});

// First mount m01 with N = 2, then remount m13 with n = 7, k = 5 on the same window/documentElement
let slug = 'm01';
const m01Nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
m01Nodes['tp-math-prime'].value = '5';
m01Nodes['tp-math-clause'].value = '2';
globalThis.document = {{
  documentElement: sharedDocEl,
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? slug : null) }},
  addEventListener() {{}},
  getElementById: (id) => m01Nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => slug }} : null),
  querySelectorAll: () => [],
}};
initPlateSolvers(globalThis.document);

slug = 'm13';
const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
nodes['tp-math-prime'].value = '7';
nodes['tp-math-clause'].value = '5';
globalThis.document = {{
  documentElement: sharedDocEl,
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? slug : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => slug }} : null),
  querySelectorAll: () => [],
}};
initPlateSolvers(globalThis.document);
const bootEn = [nodes['tp-readout-barrier'].textContent, nodes['tp-readout-flux'].textContent, nodes['tp-readout-qed'].textContent];
sharedDocEl.setAttribute('lang', 'es-MX');
for (const obs of [...activeObservers]) obs.cb();
const toggledEs = [nodes['tp-readout-barrier'].textContent, nodes['tp-readout-flux'].textContent, nodes['tp-readout-qed'].textContent];
sharedDocEl.setAttribute('lang', 'en');
for (const fn of [...langListeners]) fn();
const backEn = [nodes['tp-readout-barrier'].textContent, nodes['tp-readout-flux'].textContent, nodes['tp-readout-qed'].textContent];
console.log(JSON.stringify({{ bootEn, toggledEs, backEn, listeners: langListeners.size, observers: activeObservers.size }}));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        out = json.loads(proc.stdout.strip())
        self.assertEqual(out["listeners"], 1)
        self.assertEqual(out["observers"], 1)
        self.assertIn("upper bound ϑ(C_7)", out["bootEn"][0])
        self.assertIn("3.257866 at n = 7, k = 5", out["bootEn"][1])
        self.assertIn("OPEN GAP", out["bootEn"][2])
        self.assertIn("cota superior ϑ(C_7)", out["toggledEs"][0])
        self.assertIn("3.257866 en n = 7, k = 5", out["toggledEs"][1])
        self.assertIn("BRECHA ABIERTA", out["toggledEs"][2])
        self.assertEqual(out["backEn"], out["bootEn"])


if __name__ == "__main__":
    unittest.main()
