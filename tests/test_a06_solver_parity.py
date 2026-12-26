#!/usr/bin/env python3
"""Parity, isolated negative-control, and browser JS solver tests for Architecture Folio A.06."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import html.parser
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
sys.path.insert(0, str(ROOT / "tools"))

from folios.architecture import a06 as a06_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a06" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a06" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "architecture" / "a06" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"


class _ParagraphWordCounter(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._buf: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "p":
            self._depth += 1
            if self._depth == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "p" and self._depth > 0:
            self._depth -= 1
            if self._depth == 0:
                text = " ".join("".join(self._buf).split())
                if text:
                    self.paragraphs.append(text)

    def handle_data(self, data: str) -> None:
        if self._depth > 0:
            self._buf.append(data)


def _count_visible_p_words(page: Path) -> int:
    parser = _ParagraphWordCounter()
    parser.feed(page.read_text(encoding="utf-8"))
    return sum(len(p.split()) for p in parser.paragraphs)


def _require_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return out


def _require_positive(value: object, name: str) -> float:
    out = _require_number(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _require_nonnegative(value: object, name: str) -> float:
    out = _require_number(value, name)
    if out < 0.0:
        raise ValueError(f"{name} must be non-negative (>= 0), got {out}")
    return out


def _require_open_unit_interval(value: object, name: str) -> float:
    out = _require_number(value, name)
    if not (0.0 < out < 1.0):
        raise ValueError(f"{name} must lie strictly inside (0, 1), got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def evaluate_subsurface_wetland_hrt(
    area_m2: float = 48.0,
    total_depth_m: float = 0.80,
    dry_cap_m: float = 0.15,
    porosity_phi: float = 0.38,
    flow_q_m3_d: float = 3.7,
) -> dict[str, float]:
    area = _require_positive(area_m2, "area_m2")
    depth = _require_positive(total_depth_m, "total_depth_m")
    cap = _require_nonnegative(dry_cap_m, "dry_cap_m")
    if cap >= depth:
        raise ValueError(
            f"dry_cap_m={cap} must be strictly less than total_depth_m={depth} for positive saturated depth"
        )
    phi = _require_open_unit_interval(porosity_phi, "porosity_phi")
    flow = _require_positive(flow_q_m3_d, "flow_q_m3_d")

    sat_depth_m = depth - cap
    pore_volume_m3 = area * sat_depth_m * phi
    tau_hrt_d = pore_volume_m3 / flow
    mass_balance_residual = flow * tau_hrt_d - pore_volume_m3
    return {
        "saturated_depth_m": round(sat_depth_m, 4),
        "pore_volume_m3": round(pore_volume_m3, 6),
        "tau_hrt_unrounded_d": tau_hrt_d,
        "tau_hrt_1dp_d": float(_js_to_fixed(tau_hrt_d, 1)),
        "mass_balance_residual_m3": mass_balance_residual,
    }


def evaluate_kadlec_knight_kc_star(
    tau_hrt_d: float = 3.2,
    c_in_mg_l: float = 140.0,
    c_star_mg_l: float = 3.0,
    k_per_day: float = 1.12,
) -> dict[str, float]:
    tau = _require_positive(tau_hrt_d, "tau_hrt_d")
    c_in = _require_positive(c_in_mg_l, "c_in_mg_l")
    c_star = _require_nonnegative(c_star_mg_l, "c_star_mg_l")
    if c_star >= c_in:
        raise ValueError(f"c_star_mg_l={c_star} must be strictly less than c_in_mg_l={c_in}")
    k_val = _require_positive(k_per_day, "k_per_day")

    c_out = c_star + (c_in - c_star) * math.exp(-k_val * tau)
    removal_pct = ((c_in - c_out) / c_in) * 100.0
    ode_slope = -k_val * (c_out - c_star)
    analytic_slope = -k_val * (c_in - c_star) * math.exp(-k_val * tau)
    return {
        "c_out_unrounded_mg_l": c_out,
        "c_out_1dp_mg_l": float(_js_to_fixed(c_out, 1)),
        "removal_unrounded_pct": removal_pct,
        "removal_1dp_pct": float(_js_to_fixed(removal_pct, 1)),
        "ode_residual": ode_slope - analytic_slope,
    }


def evaluate_single_slope_uvc(
    h_uv_mj_cm2: float = 45.0,
    slope_log_per_mj_cm2: float = 0.12,
) -> dict[str, float]:
    h_val = _require_nonnegative(h_uv_mj_cm2, "h_uv_mj_cm2")
    slope = _require_positive(slope_log_per_mj_cm2, "slope_log_per_mj_cm2")
    log_red = slope * h_val
    return {
        "log_reduction_unrounded": log_red,
        "log_reduction_2dp": float(_js_to_fixed(log_red, 2)),
    }


def evaluate_a06_browser_slider(
    tau_hrt_d: float = 3.2,
    h_uv_mj_cm2: float = 45.0,
) -> dict[str, object]:
    """Mirror src/modules/solvers.mjs a06 branch, including parseFloat/Number.isFinite fallbacks."""
    tau_raw = _require_number(tau_hrt_d, "tau_hrt_d")
    h_raw = _require_number(h_uv_mj_cm2, "h_uv_mj_cm2")
    if tau_raw < 0.0:
        raise ValueError(f"tau_hrt_d must be non-negative (>= 0), got {tau_raw}")
    if h_raw < 0.0:
        raise ValueError(f"h_uv_mj_cm2 must be non-negative (>= 0), got {h_raw}")

    tau_eff = tau_raw if tau_raw > 0.0 else 3.2
    h_eff = h_raw
    c_out = 3.0 + (140.0 - 3.0) * math.exp(-1.12 * tau_eff)
    rem = ((140.0 - c_out) / 140.0) * 100.0
    log_red = 5.4 * (h_eff / 45.0)
    rem_str = _js_to_fixed(rem, 1)
    log_red_str = _js_to_fixed(log_red, 2)
    meets = float(rem_str) >= 85.0 and float(log_red_str) >= 4.0
    return {
        "tau_label": f"{_js_to_fixed(tau_eff, 1)} d",
        "h_label": f"{_js_to_fixed(h_eff, 0)} mJ/cm²",
        "inline_tau": f"τ = {_js_to_fixed(tau_eff, 1)} d",
        "c_out_unrounded": c_out,
        "rem_unrounded": rem,
        "log_red_unrounded": log_red,
        "r0": f"{rem_str}% (140 → {_js_to_fixed(c_out, 1)} mg/L)",
        "r1": f"{log_red_str}-Log ({_js_to_fixed(h_eff, 0)} mJ/cm²)",
        "r2": "60.0 °C · v = 0.65 m/s (fixed text)",
        "r3": (
            "AT OR ABOVE ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)"
            if meets
            else "BELOW ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)"
        ),
        "alert": "false" if meets else "true",
    }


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


class A06SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "a06") {', js_src)
        self.assertIn("const rawTau = parseFloat(archSpanInput.value);", js_src)
        self.assertIn("const rawH = parseFloat(archLoadInput.value);", js_src)
        self.assertIn("const logRedStr = logRed.toFixed(2);", js_src)
        self.assertIn("const meetsTargets = Number(remStr) >= 85.0 && Number(logRedStr) >= 4.0;", js_src)
        self.assertIn("60.0 °C · v = 0.65 m/s (fixed text)", js_src)
        self.assertRegex(js_src, r'initArchSlug\s*===\s*"a06"')

    def test_wetland_uvc_models_thresholds_and_built_html_boundaries(self) -> None:
        self.assertEqual(a06_folio.FOLIO["primary_kernel"], "tools/folios/architecture/a06.py")
        self.assertEqual(a06_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(a06_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(a06_folio.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(a06_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertNotIn("spec_plate", a06_folio.FOLIO)
        self.assertLessEqual(len(a06_folio.PLATE_CAPTION["alt"]), 125)
        self.assertNotIn("uv-c fluence basin", a06_folio.META_3D[0].lower())
        self.assertIn("uncalibrated", a06_folio.META_3D[1].lower())

        hrt = evaluate_subsurface_wetland_hrt(48.0, 0.80, 0.15, 0.38, 3.7)
        self.assertAlmostEqual(hrt["saturated_depth_m"], 0.65, places=6)
        self.assertAlmostEqual(hrt["pore_volume_m3"], 11.856, places=6)
        self.assertAlmostEqual(hrt["tau_hrt_unrounded_d"], 11.856 / 3.7, places=12)
        self.assertEqual(hrt["tau_hrt_1dp_d"], 3.2)
        self.assertAlmostEqual(hrt["mass_balance_residual_m3"], 0.0, places=12)

        kc = evaluate_kadlec_knight_kc_star(3.2, 140.0, 3.0, 1.12)
        self.assertAlmostEqual(kc["c_out_unrounded_mg_l"], 6.803725, places=5)
        self.assertEqual(kc["c_out_1dp_mg_l"], 6.8)
        self.assertAlmostEqual(kc["removal_unrounded_pct"], 95.140196, places=5)
        self.assertEqual(kc["removal_1dp_pct"], 95.1)
        self.assertAlmostEqual(kc["ode_residual"], 0.0, places=12)

        uv45 = evaluate_single_slope_uvc(45.0, 0.12)
        uv33 = evaluate_single_slope_uvc(33.0, 0.12)
        uv34 = evaluate_single_slope_uvc(34.0, 0.12)
        self.assertAlmostEqual(uv45["log_reduction_unrounded"], 5.4, places=12)
        self.assertEqual(uv45["log_reduction_2dp"], 5.40)
        self.assertEqual(uv33["log_reduction_2dp"], 3.96)
        self.assertEqual(uv34["log_reduction_2dp"], 4.08)

        tau_below = evaluate_a06_browser_slider(1.8, 45.0)
        tau_pass = evaluate_a06_browser_slider(2.0, 45.0)
        h_below_33 = evaluate_a06_browser_slider(3.2, 33.0)
        h_pass_34 = evaluate_a06_browser_slider(3.2, 34.0)
        self.assertEqual(tau_below["r0"], "84.8% (140 → 21.2 mg/L)")
        self.assertEqual(tau_below["alert"], "true")
        self.assertEqual(tau_pass["r0"], "87.4% (140 → 17.6 mg/L)")
        self.assertEqual(tau_pass["alert"], "false")
        self.assertEqual(h_below_33["r1"], "3.96-Log (33 mJ/cm²)")
        self.assertEqual(h_below_33["r3"], "BELOW ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)")
        self.assertEqual(h_below_33["alert"], "true")
        self.assertEqual(h_pass_34["r1"], "4.08-Log (34 mJ/cm²)")
        self.assertEqual(h_pass_34["r3"], "AT OR ABOVE ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)")
        self.assertEqual(h_pass_34["alert"], "false")

        for i_t in range(27):
            tau_pt = round(0.8 + i_t * 0.2, 1)
            for h_pt in range(10, 81):
                ev = evaluate_a06_browser_slider(tau_pt, float(h_pt))
                rem_disp = float(str(ev["r0"]).split("%")[0])
                log_disp = float(str(ev["r1"]).split("-Log")[0])
                self.assertEqual(ev["r2"], "60.0 °C · v = 0.65 m/s (fixed text)")
                if ev["alert"] == "false":
                    self.assertGreaterEqual(rem_disp, 85.0, f"BOD contradiction at ({tau_pt}, {h_pt})")
                    self.assertGreaterEqual(log_disp, 4.0, f"UV-C contradiction at ({tau_pt}, {h_pt})")
                else:
                    self.assertTrue(
                        rem_disp < 85.0 or log_disp < 4.0,
                        f"False alert at ({tau_pt}, {h_pt}): {ev}",
                    )

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_txt, re.S)
        self.assertIsNotNone(fm_match, "Missing YAML frontmatter in SKILL.md")
        for line in (fm_match.group(1) if fm_match else "").splitlines():
            key, sep, rest = line.partition(": ")
            self.assertEqual(sep, ": ", f"Malformed frontmatter line: {line}")
            self.assertNotIn(": ", rest, f"Unquoted nested colon in SKILL.md frontmatter: {line}")
        self.assertIn("not a plumbing, wetland, or infection-control design method", skill_txt.lower())
        self.assertIn("none of its numbers may be used on a real building or water system", skill_txt.lower())
        self.assertIn("3.96-log", skill_txt.lower())

        ref_slider = evaluate_a06_browser_slider(3.2, 45.0)
        expected_readouts = (ref_slider["r0"], ref_slider["r1"], ref_slider["r2"], ref_slider["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(str(tok), scope, page.name)
            self.assertIn('<span id="tp-arch-rise-val">3.2 d</span>', txt)
            self.assertIn('<span id="tp-arch-load-val">45 mJ/cm²</span>', txt)
            self.assertIn('<span id="tp-inline-rise" class="tp-scrub">τ = 3.2 d</span>', txt)
            self.assertIn('data-custom-curve="1"', txt)
            self.assertNotIn("tectonic_verify.py", txt)
            self.assertNotIn("(design study)", txt.lower())
            self.assertNotIn("(estudio de diseño)", txt.lower())
            self.assertNotIn("plumbing design study", txt.lower())
            self.assertNotIn("uv-c sterile plumbing", txt.lower())
            self.assertNotIn("coupled subsurface filtration and photolysis", txt.lower())
            self.assertNotIn("uv-c fluence basin", txt.lower())
            self.assertNotIn("washed basalt", txt.lower())
            self.assertNotIn("grava de basalto", txt.lower())
            self.assertNotIn("transfers oxygen", txt.lower())
            self.assertNotIn("transferencia de oxígeno", txt.lower())
            self.assertIn("do not connect", txt.lower())
            self.assertIn("csi 22 13 00", txt.lower())
            self.assertNotIn("copper-silver", txt.lower())
            self.assertNotIn("grifo", txt.lower())

            p_words = _count_visible_p_words(page)
            declared_wc = int(a06_folio.FOLIO["word_count"].split()[0].replace(",", ""))
            # The declared count is the English one; the Spanish page is shorter.
            allowed = 60 if lang == "en" else 200
            self.assertLessEqual(abs(p_words - declared_wc), allowed, f"word_count {declared_wc} drifted from {p_words}")
            self.assertGreaterEqual(p_words, 2350, f"{page.name} fell below 2,350 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLess(p_words, 4452, f"improve mode must shorten EN <p> words (< 4452, got {p_words})")
                self.assertIn("not a plumbing, wetland, or infection-control design method", txt.lower())
                self.assertIn("none of its model numbers may be used on a real building or water system", txt.lower())
                self.assertIn("3.96-log", txt.lower())
                self.assertIn("1,444 citing publications", txt.lower())
            else:
                self.assertLess(p_words, 4441, f"improve mode must shorten ES-MX <p> words (< 4441, got {p_words})")
                self.assertIn("no un método de diseño hidráulico, sanitario ni clínico", txt.lower())
                self.assertIn("ninguna de sus cifras puede usarse en un edificio ni en una red de agua real", txt.lower())
                self.assertIn("3.96-log", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"tau_hrt_d must be a finite real number"):
            evaluate_kadlec_knight_kc_star(tau_hrt_d=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"tau_hrt_d must be strictly positive"):
            evaluate_kadlec_knight_kc_star(tau_hrt_d=0.0)
        with self.assertRaisesRegex(ValueError, r"c_star_mg_l=.* must be strictly less than c_in_mg_l"):
            evaluate_kadlec_knight_kc_star(c_in_mg_l=10.0, c_star_mg_l=10.0)
        with self.assertRaisesRegex(ValueError, r"k_per_day must be finite"):
            evaluate_kadlec_knight_kc_star(k_per_day=math.nan)
        with self.assertRaisesRegex(ValueError, r"porosity_phi must lie strictly inside \(0, 1\)"):
            evaluate_subsurface_wetland_hrt(porosity_phi=1.0)
        with self.assertRaisesRegex(ValueError, r"porosity_phi must lie strictly inside \(0, 1\)"):
            evaluate_subsurface_wetland_hrt(porosity_phi=0.0)
        with self.assertRaisesRegex(ValueError, r"dry_cap_m=.* must be strictly less than total_depth_m"):
            evaluate_subsurface_wetland_hrt(total_depth_m=0.80, dry_cap_m=0.80)
        with self.assertRaisesRegex(ValueError, r"flow_q_m3_d must be strictly positive"):
            evaluate_subsurface_wetland_hrt(flow_q_m3_d=0.0)
        with self.assertRaisesRegex(ValueError, r"h_uv_mj_cm2 must be non-negative"):
            evaluate_single_slope_uvc(h_uv_mj_cm2=-1.0)
        with self.assertRaisesRegex(ValueError, r"tau_hrt_d must be non-negative"):
            evaluate_a06_browser_slider(tau_hrt_d=-0.2, h_uv_mj_cm2=45.0)
        with self.assertRaisesRegex(ValueError, r"h_uv_mj_cm2 must be non-negative"):
            evaluate_a06_browser_slider(tau_hrt_d=3.2, h_uv_mj_cm2=-5.0)

    def test_browser_solvers_mjs_matches_python_reference_and_folio_readouts_across_full_grid(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (round(0.8 + i_t * 0.2, 1), float(h_pt))
            for i_t in range(27)
            for h_pt in range(10, 81)
        ] + [(3.2, 0.0), (0.0, 45.0)]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '0.2';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const nodes = {{
  'tp-arch-rise': new El('tp-arch-rise', '3.2'),
  'tp-arch-load': new El('tp-arch-load', '45'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
}};
globalThis.window = {{ location: {{ pathname: '/architecture/a06/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a06' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'a06' }} : null),
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
if (typeof nodes['tp-arch-rise'].listeners['input'] !== 'function') {{
  throw new Error('Missing input listener on tp-arch-rise');
}}
if (typeof nodes['tp-arch-load'].listeners['input'] !== 'function') {{
  throw new Error('Missing input listener on tp-arch-load');
}}
const initSnapshot = {{
  riseLbl: nodes['tp-arch-rise-val'].textContent,
  loadLbl: nodes['tp-arch-load-val'].textContent,
  inlineLbl: nodes['tp-inline-rise'].textContent,
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
}};
// Verify Slider 2 listener alone drives updates at the H_UV = 33 boundary
nodes['tp-arch-load'].value = '33';
nodes['tp-arch-load'].listeners['input']();
const load33Only = {{
  r1: nodes['tp-readout-kern'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
}};
// Verify NaN strings fall back to A.06 defaults (3.2 d, 45 mJ/cm²), never A.01 defaults
nodes['tp-arch-rise'].value = 'NaN';
nodes['tp-arch-load'].value = 'NaN';
nodes['tp-arch-rise'].listeners['input']();
const nanFallback = {{
  riseLbl: nodes['tp-arch-rise-val'].textContent,
  loadLbl: nodes['tp-arch-load-val'].textContent,
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
}};
const cases = {json.dumps(grid_cases)};
const results = {{}};
for (let idx = 0; idx < cases.length; idx++) {{
  const [tau, huv] = cases[idx];
  nodes['tp-arch-rise'].value = String(tau);
  nodes['tp-arch-load'].value = String(huv);
  if (idx % 2 === 0) nodes['tp-arch-rise'].listeners['input']();
  else nodes['tp-arch-load'].listeners['input']();
  results[`${{tau}}_${{huv}}`] = [
    nodes['tp-arch-rise-val'].textContent,
    nodes['tp-arch-load-val'].textContent,
    nodes['tp-inline-rise'].textContent,
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
    nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  ];
}}
console.log(JSON.stringify({{ init: initSnapshot, load33Only, nanFallback, gridCount: cases.length, results }}));
"""
        res = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=25,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        js_map = json.loads(res.stdout)

        folio_ro = [r["value"] for r in a06_folio.FOLIO["readouts"]]
        init_js = js_map["init"]
        self.assertEqual(init_js["riseLbl"], "3.2 d")
        self.assertEqual(init_js["loadLbl"], "45 mJ/cm²")
        self.assertEqual(init_js["inlineLbl"], "τ = 3.2 d")
        self.assertEqual([init_js["r0"], init_js["r1"], init_js["r2"], init_js["r3"]], folio_ro)
        self.assertEqual(init_js["alert"], "false")

        load33 = js_map["load33Only"]
        self.assertEqual(load33["r1"], "3.96-Log (33 mJ/cm²)")
        self.assertEqual(load33["r3"], "BELOW ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)")
        self.assertEqual(load33["alert"], "true")

        nan_fb = js_map["nanFallback"]
        self.assertEqual(nan_fb["riseLbl"], "3.2 d")
        self.assertEqual(nan_fb["loadLbl"], "45 mJ/cm²")
        self.assertEqual(nan_fb["r0"], "95.1% (140 → 6.8 mg/L)")
        self.assertEqual(nan_fb["r1"], "5.40-Log (45 mJ/cm²)")

        self.assertEqual(js_map["gridCount"], 1919)
        results = js_map["results"]
        for tau_val, h_val in grid_cases:
            py_ev = evaluate_a06_browser_slider(tau_val, h_val)
            key_t = int(tau_val) if float(tau_val).is_integer() else tau_val
            key_h = int(h_val) if float(h_val).is_integer() else h_val
            got = results[f"{key_t}_{key_h}"]
            expected = [
                py_ev["tau_label"],
                py_ev["h_label"],
                py_ev["inline_tau"],
                py_ev["r0"],
                py_ev["r1"],
                py_ev["r2"],
                py_ev["r3"],
                py_ev["alert"],
            ]
            self.assertEqual(got, expected, f"JS/Python mismatch at ({tau_val}, {h_val})")


if __name__ == "__main__":
    unittest.main()
