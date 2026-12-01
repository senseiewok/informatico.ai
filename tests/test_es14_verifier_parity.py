"""Deterministic parity, negative-control, and frontend observatory tests for ES.14 (`porosity-throat-conductance-sieve`)."""
from __future__ import annotations

from fractions import Fraction
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "skills" / "essays" / "porosity-throat-conductance-sieve"))

from folios.essays.e14_porosity_throat_sieve import (  # noqa: E402
    _strip_lean_comments,
    evaluate_parallel_thermal_bridge,
    evaluate_poiseuille_series_neck,
    solve_wheatstone_bridge_exact,
    wiener_two_segment_bounds,
)
from verify_essay_porosity_throat import run_verification  # noqa: E402


class ES14VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.14")
        self.assertEqual(report["lean_theorems"], 11)
        with self.assertRaisesRegex(
            AssertionError,
            r"tube_pinched false-passed conductance floor",
        ):
            run_verification(planted_defect=True)

        # Finding 3 regression: verifier must still fail closed under `python -O`
        ver_py = ROOT / "skills" / "essays" / "porosity-throat-conductance-sieve" / "verify_essay_porosity_throat.py"
        opt_bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(ver_py), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(opt_bad.returncode, 1, opt_bad.stdout + opt_bad.stderr)
        self.assertIn("tube_pinched false-passed conductance floor", opt_bad.stdout)

    def test_wiener_bounds_and_poiseuille_neck_regimes(self) -> None:
        wb_eq = wiener_two_segment_bounds(9, 1, 16, 16)
        self.assertEqual(wb_eq["g_par"], Fraction(16, 1))
        self.assertEqual(wb_eq["g_ser"], Fraction(16, 1))
        self.assertEqual(wb_eq["gap"], Fraction(0, 1))

        wb_00 = wiener_two_segment_bounds(9, 1, 0, 0)
        self.assertEqual(wb_00["g_par"], Fraction(0, 1))
        self.assertEqual(wb_00["g_ser"], Fraction(0, 1))

        t_uni = evaluate_poiseuille_series_neck(r1=2, r2=2)
        t_half = evaluate_poiseuille_series_neck(r1=2, r2=1)
        t_qtr = evaluate_poiseuille_series_neck(r1=2, r2=Fraction(1, 2))
        t_pin = evaluate_poiseuille_series_neck(r1=2, r2=0)

        self.assertEqual(t_uni["g_ser_exact"], "16/1")
        self.assertTrue(t_uni["flow_pass"])

        self.assertEqual(t_half["void_frac_exact"], "37/40")
        self.assertEqual(t_half["g_par_exact"], "29/2")
        self.assertEqual(t_half["g_ser_exact"], "32/5")
        self.assertAlmostEqual(float(t_half["g_ser_fraction_of_uniform"]), 0.4, places=12)
        self.assertFalse(t_half["flow_pass"])

        self.assertEqual(t_qtr["void_frac_exact"], "29/32")
        self.assertEqual(t_qtr["g_ser_exact"], "32/53")
        self.assertAlmostEqual(float(t_qtr["overprediction_ratio"]), 122165.0 / 5120.0, places=10)

        self.assertEqual(t_pin["void_frac_exact"], "9/10")
        self.assertEqual(t_pin["g_par_exact"], "72/5")
        self.assertEqual(t_pin["g_ser_exact"], "0/1")
        self.assertFalse(t_pin["st_connected"])
        self.assertFalse(t_pin["flow_pass"])

    def test_kirchhoff_wheatstone_balanced_rayleigh_isolated_and_floating_interior(self) -> None:
        bal0 = solve_wheatstone_bridge_exact(16, 16, 16, 16, 0)
        bal9 = solve_wheatstone_bridge_exact(16, 16, 16, 16, 9)
        self.assertEqual(bal0["g_eff_exact"], "16/1")
        self.assertEqual(bal9["g_eff_exact"], "16/1")
        self.assertGreater(float(bal0["lambda2"]), 0.0)

        # Monotone Rayleigh climb on asymmetric bridge (16, 1, 1, 16)
        vals = [float(solve_wheatstone_bridge_exact(16, 1, 1, 16, e)["g_eff"]) for e in (0, 2, 8, 16)]
        self.assertEqual(solve_wheatstone_bridge_exact(16, 1, 1, 16, 0)["g_eff_exact"], "32/17")
        self.assertEqual(solve_wheatstone_bridge_exact(16, 1, 1, 16, 16)["g_eff_exact"], "304/49")
        for i in range(len(vals) - 1):
            self.assertLess(vals[i], vals[i + 1])

        # Isolated sink (16, 16, 0, 0, 16): positive mean edge g=9.6 yet G_eff=0, lambda2=0
        iso = solve_wheatstone_bridge_exact(16, 16, 0, 0, 16)
        self.assertAlmostEqual(float(iso["mean_edge_g"]), 9.6, places=12)
        self.assertEqual(iso["g_eff_exact"], "0/1")
        self.assertEqual(float(iso["lambda2"]), 0.0)
        self.assertFalse(iso["st_connected"])
        self.assertFalse(iso["bridge_pass"])

        # Singular floating interior component (0, 0, 0, 0, 16) fails closed cleanly without ZeroDivisionError
        flt = solve_wheatstone_bridge_exact(0, 0, 0, 0, 16)
        self.assertEqual(flt["g_eff_exact"], "0/1")
        self.assertEqual(float(flt["lambda2"]), 0.0)
        self.assertFalse(flt["st_connected"])
        self.assertFalse(flt["bridge_pass"])

        # Finding 1 & 5 regressions: single-branch bridges (0/0 formula degeneracy) & tiny conductances
        br_top = solve_wheatstone_bridge_exact(16, 0, 16, 0, 0)
        br_bot = solve_wheatstone_bridge_exact(0, 16, 0, 16, 0)
        self.assertEqual(br_top["g_eff_exact"], "8/1")
        self.assertEqual(br_bot["g_eff_exact"], "8/1")
        self.assertTrue(br_top["st_connected"])
        self.assertGreater(float(br_top["spanning_lambda2"]), 0.0)
        self.assertTrue(br_top["bridge_pass"])
        self.assertTrue(br_bot["bridge_pass"])

        tiny = Fraction(1, 10**13)
        br_tiny = solve_wheatstone_bridge_exact(tiny, tiny, tiny, tiny, tiny, g_req=Fraction(1, 10**14))
        self.assertEqual(br_tiny["g_eff_exact"], f"1/{10**13}")
        self.assertGreater(float(br_tiny["spanning_lambda2"]), 0.0)
        self.assertTrue(br_tiny["bridge_pass"])

        # Round-2 scale-invariance regression: 1e-15 isolated sink still reports lambda2 == 0.0
        t15 = Fraction(1, 10**15)
        iso_t15 = solve_wheatstone_bridge_exact(t15, t15, 0, 0, t15, g_req=t15 / 10)
        self.assertEqual(float(iso_t15["lambda2"]), 0.0)
        self.assertFalse(iso_t15["bridge_pass"])

        # Finding 2 regression: g12 = 8 on (16, 1, 1, 16) is 56/11 (~5.0909)
        asym8 = solve_wheatstone_bridge_exact(16, 1, 1, 16, 8)
        self.assertEqual(asym8["g_eff_exact"], "56/11")

    def test_parallel_thermal_bridge_and_invalid_input_guards(self) -> None:
        th = evaluate_parallel_thermal_bridge()
        self.assertEqual(th["g_par_exact"], "5/2")
        self.assertEqual(th["g_ser_exact"], "32/29")
        self.assertAlmostEqual(float(th["leakage_multiplier"]), 145.0 / 64.0, places=12)
        self.assertFalse(th["within_budget"])

        # Finding 4 regression: zero-conductance insulator returns None instead of -1.0 sentinel
        th_zero = evaluate_parallel_thermal_bridge(w1=9, w2=1, g1=0, g2=16)
        self.assertEqual(th_zero["g_par_exact"], "8/5")
        self.assertEqual(th_zero["g_ser_exact"], "0/1")
        self.assertIsNone(th_zero["leakage_multiplier"])
        self.assertFalse(th_zero["within_budget"])

        with self.assertRaisesRegex(ValueError, r"^Segment weights w1 and w2 must be strictly positive$"):
            wiener_two_segment_bounds(0, 1, 16, 1)
        with self.assertRaisesRegex(ValueError, r"^Segment conductances g1 and g2 must be non-negative$"):
            wiener_two_segment_bounds(9, 1, -1, 16)
        with self.assertRaisesRegex(ValueError, r"^Tube radii must satisfy r1 > 0 and 0 <= r2 <= r1$"):
            evaluate_poiseuille_series_neck(r1=2, r2=3)
        with self.assertRaisesRegex(ValueError, r"^All bridge edge conductances must be non-negative$"):
            solve_wheatstone_bridge_exact(16, -1, 1, 16, 0)
        with self.assertRaisesRegex(ValueError, r"^Thermal flux budget must be strictly positive$"):
            evaluate_parallel_thermal_bridge(max_flux_budget=0)

    def test_single_pass_lean_comment_stripper_exposes_line_comment_trick(self) -> None:
        tricky = "-- /-\ntheorem sneaky : True := by sorry\n-- -/\n"
        stripped = _strip_lean_comments(tricky)
        self.assertIn("sorry", stripped)

    def test_frontend_mjs_conductance_sieve_dom_parity(self) -> None:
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
const ratioInput = new FakeEl("input", {{ value: "0.50" }});
const g12Input = new FakeEl("input", {{ value: "8" }});
const koBtn = new FakeEl("button", {{ "aria-pressed": "false" }});
const statusEl = new FakeEl("p");
const voidBar = new FakeEl("rect");
const gparBar = new FakeEl("rect");
const gserBar = new FakeEl("rect");
const neckPassage = new FakeEl("rect");
const neckTop = new FakeEl("rect");
const neckBot = new FakeEl("rect");
const diagEdge = new FakeEl("line");
const rayCurve = new FakeEl("polyline");
const rayDot = new FakeEl("circle");
const readKeys = ["rratio", "g12", "voidbar", "gparbar", "gserbar", "overpred", "tgate", "geff", "bridge_svg", "lam2", "tshunt"];
const readEls = Object.fromEntries(readKeys.map((k) => [k, new FakeEl("span", {{ "data-cs-read": k }})]));
const instRoot = {{
  hasAttribute: (k) => Boolean(instRoot._ready && k === "data-cs-ready"),
  setAttribute: (k, v) => {{ if (k === "data-cs-ready") instRoot._ready = v; }},
  querySelector: (sel) => ({{
    '[data-cs-input="rratio"]': ratioInput,
    '[data-cs-input="g12"]': g12Input,
    '[data-cs-knockout]': koBtn,
    '[data-cs-status]': statusEl,
    '[data-cs-bar="void"]': voidBar,
    '[data-cs-bar="gpar"]': gparBar,
    '[data-cs-bar="gser"]': gserBar,
    '[data-cs-neck="passage"]': neckPassage,
    '[data-cs-neck="top"]': neckTop,
    '[data-cs-neck="bot"]': neckBot,
    '[data-cs-diag]': diagEdge,
    '[data-cs-rayleigh-curve]': rayCurve,
    '[data-cs-rayleigh-dot]': rayDot,
  }})[sel] || null,
  querySelectorAll: (sel) => sel === "[data-cs-read]" ? Object.values(readEls) : [],
}};
globalThis.document = {{
  documentElement: {{ lang: "en" }},
  querySelectorAll: (sel) => sel === '[data-cs-instrument="conductance_sieve"]' ? [instRoot] : [],
}};
globalThis.window = {{
  addEventListener: (ev, fn) => {{ (listeners[ev] = listeners[ev] || []).push(fn); }},
}};
await import({json.dumps(mjs_url)});
const snap = () => ({{
  rratio: readEls.rratio.textContent,
  voidbar: readEls.voidbar.textContent,
  gserbar: readEls.gserbar.textContent,
  overpred: readEls.overpred.textContent,
  tgate: readEls.tgate.textContent,
  geff: readEls.geff.textContent,
  bridgeSvg: readEls.bridge_svg.textContent,
  tshunt: readEls.tshunt.textContent,
  state: statusEl.getAttribute("data-state"),
}});
const sHalf = snap();
ratioInput.value = "0.00"; g12Input.value = "16"; ratioInput.trigger("input");
const sPinch = snap();
koBtn.trigger("click");
const sKo = snap();
globalThis.document.documentElement.lang = "es-MX";
(listeners["tp-lang-change"] || []).forEach((fn) => fn());
const sKoEs = snap();
globalThis.document.documentElement.lang = "en";
ratioInput.value = "0.60"; ratioInput.trigger("input");
const sKoHigh = snap();
koBtn.trigger("click");
ratioInput.value = "1.00"; g12Input.value = "0"; ratioInput.trigger("input");
const sUni = snap();
console.log(JSON.stringify({{ sHalf, sPinch, sKo, sKoEs, sKoHigh, sUni }}));
"""
        res = subprocess.run(["node", "--input-type=module", "-e", harness], capture_output=True, text=True, encoding="utf-8", timeout=15)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        out = json.loads(res.stdout.strip())

        self.assertIn("0.925", out["sHalf"]["voidbar"])
        self.assertIn("6.40", out["sHalf"]["gserbar"])
        self.assertEqual(out["sHalf"]["overpred"], "2.266×")
        self.assertEqual(out["sHalf"]["geff"], "5.091 (2.70× vs. 0)")
        self.assertEqual(out["sHalf"]["bridgeSvg"], "G_eff = 5.09 (e = 8.0)")
        self.assertEqual(out["sHalf"]["state"], "defect")

        # Finding 2 SSR HTML parity check
        en_html = (ROOT / "src" / "essays" / "porosity-throat-conductance-sieve" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "essays" / "porosity-throat-conductance-sieve" / "index.html").read_text(encoding="utf-8")
        self.assertIn("5.091 (2.70× vs. 0)", en_html)
        self.assertIn("5.091 (2.70× frente a 0)", es_html)
        self.assertIn("G_eff = 5.09 (e = 8.0)", en_html)

        self.assertIn("0.900", out["sPinch"]["voidbar"])
        self.assertIn("CHOKED", out["sPinch"]["tgate"])
        self.assertIn("6.204", out["sPinch"]["geff"])

        self.assertIn("FALSE-PASS", out["sKo"]["tgate"])
        self.assertIn("FALSE-PASS", out["sKo"]["tshunt"])
        self.assertIn("FALSO PASE", out["sKoEs"]["tgate"])
        self.assertIn("FALSO PASE", out["sKoEs"]["tshunt"])

        # Finding 6 regression: knockout mode displays G_par consistently even when G_ser >= 8.0
        self.assertIn("Uses G_par = 14.61", out["sKoHigh"]["gserbar"])
        self.assertIn("14.61", out["sKoHigh"]["tgate"])

        self.assertIn("16.00", out["sUni"]["tgate"])
        self.assertIn("PASS", out["sUni"]["tgate"])
        self.assertIn("1.882", out["sUni"]["geff"])
        self.assertEqual(out["sUni"]["state"], "pass")


if __name__ == "__main__":
    unittest.main()
