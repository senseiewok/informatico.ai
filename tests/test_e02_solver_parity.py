#!/usr/bin/env python3
"""Parity, negative-control, safety-boundary, and browser JS solver tests for Engineering Folio E.02."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.folios.engineering import e02  # noqa: E402

PIPE_RADIUS_M = 0.0625
HB_K = 8.5
HB_N = 0.65
YD3_PER_M3 = 1.0 / (0.9144 ** 3)

BOUNDARY_EN = "explanation, not a design method"
BOUNDARY_EN_2 = "none of its numbers may be used on a real structure"
BOUNDARY_ES = "no es un método de diseño"
BOUNDARY_ES_2 = "ninguno de sus números puede usarse en una estructura real"

FORBIDDEN_WORKFLOW_RX = re.compile(
    r"(?i)\bdesign\s+(?:sketch|study|tool|mix)\b"
    r"|\bscreen(?:s|ed|ing)?\s+(?:it|them|candidates?|mixes?|pipes?|pours?|designs?|structures?)\b"
    r"|\bscreening\s+(?:tool|method|check|step|test|study|loop)\b"
)


def _require_finite_float(val: object, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {val!r}")
    out = float(val)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {val!r}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _js_round(val: float) -> int:
    return math.floor(float(val) + 0.5)


def evaluate_e02(
    tau0_pa: object = 28.0,
    dp_kpa_m: object = 2.4,
    *,
    r_m: object = PIPE_RADIUS_M,
    k_val: object = HB_K,
    n_val: object = HB_N,
) -> dict[str, object]:
    """Reference closed-form laminar Herschel-Bulkley pipe-flow model (Chilton & Stainsby 1998)."""
    tau0 = _require_finite_float(tau0_pa, "tau0_pa")
    dp = _require_finite_float(dp_kpa_m, "dp_kpa_m")
    rad = _require_finite_float(r_m, "r_m")
    k_con = _require_finite_float(k_val, "k_val")
    n_idx = _require_finite_float(n_val, "n_val")

    if tau0 <= 0.0:
        raise ValueError(f"tau0_pa must be strictly positive (> 0), got {tau0}")
    if dp <= 0.0:
        raise ValueError(f"dp_kpa_m must be strictly positive (> 0), got {dp}")
    if rad <= 0.0:
        raise ValueError(f"r_m must be strictly positive (> 0), got {rad}")
    if k_con <= 0.0:
        raise ValueError(f"k_val must be strictly positive (> 0), got {k_con}")
    if n_idx <= 0.0:
        raise ValueError(f"n_val must be strictly positive (> 0), got {n_idx}")

    tau_w = (dp * 1000.0 * rad) / 2.0
    locked = tau_w <= tau0
    plug_ratio = 1.0 if locked else max(0.0, min(1.0, tau0 / tau_w))
    m_exp = 1.0 / n_idx

    q_m3_hr = 0.0
    if not locked:
        om = 1.0 - plug_ratio
        radial_moment = (
            (om ** (m_exp + 3.0)) / (m_exp + 3.0)
            + (2.0 * plug_ratio * (om ** (m_exp + 2.0))) / (m_exp + 2.0)
            + (plug_ratio * plug_ratio * (om ** (m_exp + 1.0))) / (m_exp + 1.0)
        )
        q_m3_s = math.pi * (rad ** 3) * ((tau_w / k_con) ** m_exp) * radial_moment
        q_m3_hr = q_m3_s * 3600.0

    q_yd3_hr = q_m3_hr * YD3_PER_M3
    tau_w_str = f"{_js_to_fixed(tau_w, 1)} Pa"
    plug_mm = plug_ratio * rad * 1000.0
    plug_pct = plug_ratio * 100.0
    plug_readout = f"{_js_to_fixed(plug_pct, 1)}% ({_js_to_fixed(plug_mm, 1)} mm)"

    if locked:
        flow_readout = "0.0 m³/hr (τ_w ≤ τ_0, model)"
        status_readout = "NOT MOBILIZED IN THE MODEL (τ_w ≤ τ_0)"
        alert = "true"
        r_pix = 64
        fill = "var(--tp-minium)"
        svg_plug_text = "Plug fills the pipe (τ_w ≤ τ_0, model)"
        plug_x = 480
        plug_y1 = 50
        plug_y2 = 170
        vel_d = "M 480 50 L 480 170"
    else:
        m3_str = "< 0.1" if q_m3_hr < 0.05 else _js_to_fixed(q_m3_hr, 1)
        yd3_str = "< 0.1" if q_yd3_hr < 0.05 else _js_to_fixed(q_yd3_hr, 1)
        flow_readout = f"{m3_str} m³/hr ({yd3_str} yd³/hr) · model, K = 8.5 Pa·sⁿ, n = 0.65"
        status_readout = "MOBILIZED IN THE MODEL (τ_w > τ_0)"
        alert = "false"
        r_pix = max(4, _js_round(64.0 * plug_ratio))
        fill = "var(--tp-prussian)"
        svg_plug_text = f"Plug Core: r_p = {_js_to_fixed(plug_mm, 1)} mm ({_js_to_fixed(plug_pct, 1)}% R)"
        max_u = max(2, min(150, _js_round(21.0 * (q_m3_hr ** 0.42))))
        plug_x = 480 + max_u
        plug_y1 = 110 - _js_round(60.0 * plug_ratio)
        plug_y2 = 110 + _js_round(60.0 * plug_ratio)
        ctrl_x = plug_x
        ctrl_y_top = _js_round(50 + (plug_y1 - 50) * 0.5)
        ctrl_y_bot = _js_round(170 - (170 - plug_y2) * 0.5)
        vel_d = f"M 480 50 Q {ctrl_x} {ctrl_y_top} {plug_x} {plug_y1} L {plug_x} {plug_y2} Q {ctrl_x} {ctrl_y_bot} 480 170"

    inline_text = f"τ_0 = {_js_to_fixed(tau0, 1)} Pa"
    tau0_aria_now = str(int(tau0)) if float(tau0).is_integer() else str(tau0)
    return {
        "tau_w": tau_w,
        "plug_ratio": plug_ratio,
        "q_m3_hr": q_m3_hr,
        "q_yd3_hr": q_yd3_hr,
        "locked": locked,
        "inline_tau0": inline_text,
        "inline_aria_now": tau0_aria_now,
        "inline_aria_text": inline_text,
        "tau0_label": f"{_js_to_fixed(tau0, 1)} Pa",
        "dp_label": f"{_js_to_fixed(dp, 2)} kPa/m",
        "wall_readout": tau_w_str,
        "plug_readout": plug_readout,
        "flow_readout": flow_readout,
        "status_readout": status_readout,
        "alert": alert,
        "r_pix": r_pix,
        "fill": fill,
        "svg_plug_text": svg_plug_text,
        "plug_x": plug_x,
        "plug_x2": plug_x,
        "plug_y1": plug_y1,
        "plug_y2": plug_y2,
        "vel_d": vel_d,
        "live_badge": f"[LIVE E02] Wall Shear Stress: {tau_w_str}",
    }


class E02NumbersAndParityTests(unittest.TestCase):
    def test_default_readouts_and_buckingham_reiner_limit(self) -> None:
        res = evaluate_e02(28.0, 2.4)
        self.assertAlmostEqual(res["tau_w"], 75.0, places=12)
        self.assertAlmostEqual(res["plug_ratio"], 28.0 / 75.0, places=12)
        self.assertAlmostEqual(res["q_m3_hr"], 6.575698665, places=6)
        self.assertAlmostEqual(res["q_yd3_hr"], 8.600689345, places=6)

        values = {r["label"]: r["value"] for r in e02.FOLIO["readouts"]}
        self.assertEqual(values["Wall Shear Stress"], res["wall_readout"])
        self.assertEqual(values["Plug Core Radius Ratio"], res["plug_readout"])
        self.assertEqual(values["Discharge Output"], res["flow_readout"])
        self.assertEqual(values["Pumping State"], res["status_readout"])

        # At n = 1 (Bingham plastic), the closed-form HB integral equals Buckingham-Reiner identically.
        for tau0_test in (10.0, 28.0, 60.0):
            hb_n1 = evaluate_e02(tau0_test, 2.4, n_val=1.0)["q_m3_hr"]
            phi = tau0_test / 75.0
            q_newton_m3_hr = (math.pi * (PIPE_RADIUS_M ** 3) * 75.0 / (4.0 * HB_K)) * 3600.0
            br_exact = q_newton_m3_hr * (1.0 - (4.0 / 3.0) * phi + (1.0 / 3.0) * (phi ** 4))
            self.assertAlmostEqual(hb_n1, br_exact, places=12)

    def test_walkthrough_thresholds_and_near_arrest_display(self) -> None:
        just_above = evaluate_e02(28.0, 0.90)
        locked = evaluate_e02(28.0, 0.80)
        self.assertFalse(just_above["locked"])
        self.assertEqual(just_above["wall_readout"], "28.1 Pa")
        self.assertEqual(just_above["plug_readout"], "99.6% (62.2 mm)")
        self.assertIn("< 0.1 m³/hr", just_above["flow_readout"])
        self.assertEqual(just_above["svg_plug_text"], "Plug Core: r_p = 62.2 mm (99.6% R)")

        self.assertTrue(locked["locked"])
        self.assertEqual(locked["wall_readout"], "25.0 Pa")
        self.assertEqual(locked["flow_readout"], "0.0 m³/hr (τ_w ≤ τ_0, model)")
        self.assertEqual(locked["status_readout"], "NOT MOBILIZED IN THE MODEL (τ_w ≤ τ_0)")

        hi_tau = evaluate_e02(68.0, 2.40)
        lo_tau = evaluate_e02(20.0, 2.40)
        at_lock = evaluate_e02(75.0, 2.40)
        self.assertEqual(hi_tau["plug_readout"], "90.7% (56.7 mm)")
        self.assertIn("0.1 m³/hr", hi_tau["flow_readout"])
        self.assertEqual(lo_tau["plug_readout"], "26.7% (16.7 mm)")
        self.assertIn("9.2 m³/hr", lo_tau["flow_readout"])
        self.assertTrue(at_lock["locked"])

        walk = " ".join(e02.LONGFORM_DATA["walkthrough"])
        for token in (
            "0.90 kPa/m",
            "28.1 Pa",
            "99.6%",
            "0.896 kPa/m",
            "0.80 kPa/m",
            "25.0 Pa",
            "90.7%",
            "26.7%",
            "9.2 m³/hr",
            "#tp-svg-stage-1",
        ):
            self.assertIn(token, walk)

    def test_negative_inputs_raise_expected_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"tau0_pa must be strictly positive"):
            evaluate_e02(0.0, 2.4)
        with self.assertRaisesRegex(ValueError, r"tau0_pa must be strictly positive"):
            evaluate_e02(-5.0, 2.4)
        with self.assertRaisesRegex(ValueError, r"dp_kpa_m must be strictly positive"):
            evaluate_e02(28.0, 0.0)
        with self.assertRaisesRegex(ValueError, r"n_val must be strictly positive"):
            evaluate_e02(28.0, 2.4, n_val=0.0)
        with self.assertRaisesRegex(ValueError, r"must be a finite real number"):
            evaluate_e02(True, 2.4)
        with self.assertRaisesRegex(ValueError, r"must be finite"):
            evaluate_e02(float("nan"), 2.4)

    def test_browser_js_solver_parity_full_grid(self) -> None:
        node = shutil.which("node")
        if node is None:
            self.skipTest("Node.js not available for solvers.mjs parity check")
        solvers_url = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        harness = f"""
class El {{
  constructor(id, val = '', text = '', min = '0', max = '100', step = '0.1') {{
    this.id = id;
    this.value = String(val);
    this.min = String(min);
    this.max = String(max);
    this.step = String(step);
    this.textContent = String(text);
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
    this.children = [];
    this.classList = {{ add() {{}}, remove() {{}}, toggle() {{}} }};
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  dispatchEvent(ev) {{
    const arr = this.listeners[ev.type] || [];
    for (const fn of arr) fn(ev);
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
  appendChild(c) {{ this.children.push(c); return c; }}
  closest(sel) {{
    if (sel === '[data-folio-id]') return mountEl;
    if (sel === '.tp-plate') return plateEl;
    if (sel === '.tp-stepper') return stepperEl;
    return null;
  }}
  querySelector(sel) {{
    if (sel === 'svg.tp-svg-stage') return null;
    if (sel === '.tp-stepper') return stepperEl;
    if (sel === '[data-auto-sweep]') return null;
    return null;
  }}
  querySelectorAll(sel) {{
    if (sel === 'input[type="range"]') return [nodes['tp-e02-tau0'], nodes['tp-e02-dp']];
    if (sel === '.tp-step-btn[data-step-desc]') return stepBtns;
    return [];
  }}
}}
const mountEl = new El('tp-folio-mount');
mountEl.setAttribute('data-folio-id', 'E.02');
mountEl.setAttribute('data-folio-slug', 'e02');
const plateEl = new El('tp-e02-plate');
const stepperEl = new El('tp-e02-stepper');
const stepBtns = [0, 1, 2, 3].map((i) => {{
  const b = new El('step-' + i);
  b.setAttribute('data-step-desc', 'Stage ' + (i + 1));
  return b;
}});
const nodes = {{
  'tp-folio-mount': mountEl,
  'tp-e02-tau0': new El('tp-e02-tau0', '28.0', '', '5.0', '100.0', '1.0'),
  'tp-e02-dp': new El('tp-e02-dp', '2.40', '', '0.5', '8.0', '0.1'),
  'tp-e02-tau0-val': new El('tp-e02-tau0-val'),
  'tp-e02-dp-val': new El('tp-e02-dp-val'),
  'tp-inline-tau0': new El('tp-inline-tau0', '', 'τ_0 = 28.0 Pa'),
  'tp-e02-readout-tauw': new El('tp-e02-readout-tauw'),
  'tp-e02-readout-plug': new El('tp-e02-readout-plug'),
  'tp-e02-readout-flow': new El('tp-e02-readout-flow'),
  'tp-e02-readout-status-box': new El('tp-e02-readout-status-box'),
  'tp-e02-readout-status': new El('tp-e02-readout-status'),
  'tp-e02-svg-plug-circle': new El('tp-e02-svg-plug-circle'),
  'tp-e02-svg-plug-text': new El('tp-e02-svg-plug-text'),
  'tp-e02-svg-velocity-path': new El('tp-e02-svg-velocity-path'),
  'tp-e02-svg-velocity-plug': new El('tp-e02-svg-velocity-plug'),
  'tp-live-badge': new El('tp-live-badge'),
}};
globalThis.window = {{ location: {{ pathname: '/engineering/e02/' }}, addEventListener() {{}}, dispatchEvent() {{}}, matchMedia: () => ({{ matches: true }}) }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e02' : null) }},
  addEventListener() {{}},
  createElement: (tag) => new El(tag),
  createElementNS: (_ns, tag) => new El(tag),
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel.includes('data-svg-live-telemetry')) return nodes['tp-live-badge'];
    if (sel.includes('data-folio-slug')) return mountEl;
    return null;
  }},
  querySelectorAll: (sel) => {{
    if (sel === '.tp-scrub') return [nodes['tp-inline-tau0']];
    if (sel === '.tp-plate') return [plateEl];
    if (sel === '.tp-step-btn[data-step-desc]') return stepBtns;
    return [];
  }},
}};
const snap = (t0, dp) => ({{
  t0,
  dp,
  inline_tau0: nodes['tp-inline-tau0'].textContent,
  inline_aria_now: nodes['tp-inline-tau0'].getAttribute('aria-valuenow'),
  inline_aria_text: nodes['tp-inline-tau0'].getAttribute('aria-valuetext'),
  tau0_label: nodes['tp-e02-tau0-val'].textContent,
  dp_label: nodes['tp-e02-dp-val'].textContent,
  wall_readout: nodes['tp-e02-readout-tauw'].textContent,
  plug_readout: nodes['tp-e02-readout-plug'].textContent,
  flow_readout: nodes['tp-e02-readout-flow'].textContent,
  status_readout: nodes['tp-e02-readout-status'].textContent,
  alert: nodes['tp-e02-readout-status-box'].getAttribute('data-alert'),
  r_pix: Number(nodes['tp-e02-svg-plug-circle'].getAttribute('r')),
  fill: nodes['tp-e02-svg-plug-circle'].getAttribute('fill'),
  svg_plug_text: nodes['tp-e02-svg-plug-text'].textContent,
  plug_x: Number(nodes['tp-e02-svg-velocity-plug'].getAttribute('x1')),
  plug_x2: Number(nodes['tp-e02-svg-velocity-plug'].getAttribute('x2')),
  plug_y1: Number(nodes['tp-e02-svg-velocity-plug'].getAttribute('y1')),
  plug_y2: Number(nodes['tp-e02-svg-velocity-plug'].getAttribute('y2')),
  vel_d: nodes['tp-e02-svg-velocity-path'].getAttribute('d'),
  live_badge: nodes['tp-live-badge'].textContent,
}});
const {{ initPlateSolvers, initUniversalSvgAndControlAnimations }} = await import({json.dumps(solvers_url)});
initPlateSolvers();
initUniversalSvgAndControlAnimations();
const rows = [snap(28.0, 2.4)];
for (let ti = 5; ti <= 100; ti += 1) {{
  for (let di = 5; di <= 80; di += 1) {{
    const dp = di / 10.0;
    nodes['tp-e02-tau0'].value = String(ti);
    nodes['tp-e02-dp'].value = dp.toFixed(2);
    const trigger = ((ti + di) % 2 === 0) ? nodes['tp-e02-tau0'] : nodes['tp-e02-dp'];
    trigger.dispatchEvent(new Event('input'));
    rows.push(snap(ti, dp));
  }}
}}
const invalid = [];
for (const [badTau, badDp] of [['NaN', '2.4'], ['', ''], ['0', '0'], ['-5', '-2'], ['Infinity', 'Infinity'], ['1e308', '1e308']]) {{
  nodes['tp-e02-tau0'].value = badTau;
  nodes['tp-e02-dp'].value = badDp;
  nodes['tp-e02-dp'].dispatchEvent(new Event('input'));
  invalid.push(snap(28.0, 2.4));
}}
const stages = [];
for (const btn of stepBtns) {{
  btn.dispatchEvent(new Event('click'));
  stages.push(snap(parseFloat(nodes['tp-e02-tau0'].value), parseFloat(nodes['tp-e02-dp'].value)));
}}
console.log(JSON.stringify({{ rows, invalid, stages }}));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        payload = json.loads(proc.stdout.strip())
        rows = payload["rows"]
        invalid = payload["invalid"]
        stages = payload["stages"]
        self.assertEqual(len(rows), 1 + 96 * 76)
        keys = (
            "inline_tau0",
            "inline_aria_now",
            "inline_aria_text",
            "tau0_label",
            "dp_label",
            "wall_readout",
            "plug_readout",
            "flow_readout",
            "status_readout",
            "alert",
            "r_pix",
            "fill",
            "svg_plug_text",
            "plug_x",
            "plug_x2",
            "plug_y1",
            "plug_y2",
            "vel_d",
            "live_badge",
        )
        for row in rows:
            exp = evaluate_e02(row["t0"], row["dp"])
            for key in keys:
                self.assertEqual(
                    row[key],
                    exp[key],
                    f"JS mismatch on (tau0={row['t0']}, dp={row['dp']})[{key}]: {row[key]!r} != {exp[key]!r}",
                )

        default_exp = evaluate_e02(28.0, 2.4)
        self.assertEqual(len(invalid), 6)
        for idx, inv_row in enumerate(invalid):
            for key in keys:
                self.assertEqual(inv_row[key], default_exp[key], f"Invalid fallback #{idx} mismatch on {key}")
                self.assertNotIn("NaN", str(inv_row[key]))
                self.assertNotIn("Infinity", str(inv_row[key]))

        # Stage 1..4 presets must match E.02's 4 physical stages (arrest -> default plug -> sheared annulus -> lowered tau_0)
        self.assertEqual(len(stages), 4)
        self.assertEqual(stages[0]["alert"], "true")
        self.assertEqual(stages[0]["flow_readout"], "0.0 m³/hr (τ_w ≤ τ_0, model)")
        self.assertEqual(stages[1]["plug_readout"], "37.3% (23.3 mm)")
        self.assertEqual(stages[1]["flow_readout"], default_exp["flow_readout"])
        self.assertEqual(stages[2]["wall_readout"], "125.0 Pa")
        self.assertEqual(stages[3]["tau0_label"], "15.0 Pa")
        self.assertEqual(stages[3]["plug_readout"], "20.0% (12.5 mm)")


class E02BoundaryAndBuiltPageTests(unittest.TestCase):
    def test_source_boundaries_wording_and_scite_cache(self) -> None:
        self.assertIn(BOUNDARY_EN, e02.LONGFORM_DATA["act1_body"])
        self.assertIn(BOUNDARY_EN_2, e02.LONGFORM_DATA["act1_body"])
        self.assertIn(BOUNDARY_ES, e02.ES_TRANSLATION["plain_es"])
        self.assertIn(BOUNDARY_ES_2, e02.ES_TRANSLATION["plain_es"])
        self.assertIn(BOUNDARY_EN, e02.FOLIO["skill"]["rules"][0].lower())
        self.assertEqual(e02.FOLIO["primary_kernel"], "tools/folios/engineering/e02.py")
        self.assertEqual(e02.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(e02.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertIn("The analogy stops at the pipe wall", e02.LONGFORM_DATA["act2_analogy"])

        src_txt = Path(e02.__file__).read_text(encoding="utf-8")
        self.assertNotRegex(src_txt, r"(?i)\b(?:typically|often|usually|modelling|labelled|grey)\b")
        self.assertIn("10.1145/3524456", " ".join(e02.LONGFORM_DATA["sources"]))
        self.assertIn("10.1061/(ASCE)0733-9429(1998)124:5(522)", " ".join(e02.LONGFORM_DATA["sources"]))

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        scite_rec = cache["scite:10.1016/j.cemconcomp.2015.11.002"]
        self.assertEqual(scite_rec["fetched"], "2026-11-30")
        self.assertEqual(scite_rec["citing_publications"], 154)
        self.assertEqual(scite_rec["total_smart_citations"], 46)
        self.assertFalse(scite_rec["retracted"])
        self.assertNotEqual(
            scite_rec["citing_publications"],
            scite_rec["supporting"] + scite_rec["mentioning"] + scite_rec["contrasting"],
        )

    def test_built_pages_skill_svg_and_improve_word_budget(self) -> None:
        en_path = ROOT / "src" / "engineering" / "e02" / "index.html"
        es_path = ROOT / "src" / "es-mx" / "engineering" / "e02" / "index.html"
        skill_path = ROOT / "skills" / "engineering" / "e02" / "SKILL.md"
        en = en_path.read_text(encoding="utf-8")
        es = es_path.read_text(encoding="utf-8")
        skill = skill_path.read_text(encoding="utf-8")

        self.assertIn(BOUNDARY_EN, en)
        self.assertIn(BOUNDARY_EN_2, en)
        self.assertIn(BOUNDARY_ES, es)
        self.assertIn(BOUNDARY_ES_2, es)
        self.assertIn("Not independently verified", en)
        self.assertIn("Sin verificación independiente", es)
        self.assertIn("not a design method", skill.lower())
        self.assertIn("Chilton & Stainsby 1998", skill)
        # Exact SSR-to-hydration SVG & scrubber parity at defaults (28.0 Pa, 2.40 kPa/m) on both EN and ES-MX
        default_res = evaluate_e02(28.0, 2.4)
        self.assertIn('data-eq-target="tp-svg-stage-1"', en)
        self.assertIn('data-eq-target="tp-svg-stage-1"', es)
        for page_name, html_doc in (("en", en), ("es", es)):
            self.assertIn('<g id="tp-svg-stage-1">', html_doc, page_name)
            self.assertIn('id="tp-e02-svg-velocity-path" data-custom-curve="1"', html_doc, page_name)
            self.assertIn(f'd="{default_res["vel_d"]}"', html_doc, page_name)
            self.assertIn('id="tp-e02-svg-velocity-plug" x1="526" y1="88" x2="526" y2="132"', html_doc, page_name)
            self.assertIn('id="tp-e02-svg-plug-text" x="72" y="198" font-size="10" fill="var(--tp-prussian)">Plug Core: r_p = 23.3 mm (37.3% R)<', html_doc, page_name)
            self.assertIn('id="tp-inline-tau0" class="tp-scrub">τ_0 = 28.0 Pa<', html_doc, page_name)

        en_article = en[en.index('<div id="tp-folio-mount"') :]
        es_article = es[es.index('<div id="tp-folio-mount"') :]
        self.assertNotRegex(en_article, r"(?i)\b(?:grey|labelled|modelled)\b")
        for text in (en_article, es_article, skill):
            self.assertNotRegex(text, FORBIDDEN_WORKFLOW_RX)

        # Improve-mode envelope: strictly shorter than pre-pass baselines (4781 EN, 4770 ES true <p>), >= 4200 floor
        en_true_paras = re.findall(r"<p\b[^>]*>(.*?)</p>", en, re.S)
        es_true_paras = re.findall(r"<p\b[^>]*>(.*?)</p>", es, re.S)
        en_true_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_true_paras)
        es_true_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_true_paras)
        self.assertGreaterEqual(en_true_words, 4200)
        self.assertLess(en_true_words, 4781, f"EN true <p> words {en_true_words} must be < 4781")
        self.assertGreaterEqual(es_true_words, 4200)
        self.assertLess(es_true_words, 4770, f"ES true <p> words {es_true_words} must be < 4770")
        self.assertGreaterEqual(len(en_true_paras), 52)
        self.assertGreaterEqual(len(es_true_paras), 52)


if __name__ == "__main__":
    unittest.main()
