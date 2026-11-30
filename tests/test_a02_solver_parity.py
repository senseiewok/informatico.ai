#!/usr/bin/env python3
"""Parity, isolated negative-control, and browser JS solver tests for Architecture Folio A.02."""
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

from folios.architecture import a02 as a02_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a02" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a02" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "architecture" / "a02" / "SKILL.md"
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


def _require_open_unit_interval(value: object, name: str) -> float:
    out = _require_number(value, name)
    if not (0.0 < out < 1.0):
        raise ValueError(f"{name} must lie strictly inside (0, 1), got {out}")
    return out


def _require_int_at_least(value: object, name: str, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer, got {value!r}")
    if value < minimum:
        raise ValueError(f"{name} must be >= {minimum}, got {value}")
    return value


def evaluate_pin_contact_lap_beam(
    lam: float = 0.25,
    v_lap_kn: float = 18.4,
    length_m: float = 1.493,
) -> dict[str, float]:
    lam_val = _require_open_unit_interval(lam, "lam")
    v_kn = _require_positive(v_lap_kn, "v_lap_kn")
    len_m = _require_positive(length_m, "length_m")

    arm_a_m = lam_val * len_m
    r_outer_kn = v_kn * (1.0 - lam_val)
    r_inner_kn = v_kn * lam_val
    m_lap_kn_m = v_kn * arm_a_m * (1.0 - lam_val)
    vertical_residual_kn = (r_outer_kn + r_inner_kn) - v_kn
    moment_outer_residual_kn_m = r_inner_kn * len_m - v_kn * arm_a_m
    return {
        "arm_a_m": round(arm_a_m, 3),
        "arm_a_unrounded_m": arm_a_m,
        "r_outer_kn": r_outer_kn,
        "r_inner_kn": r_inner_kn,
        "m_lap_unrounded_kn_m": m_lap_kn_m,
        "m_lap_kn_m": round(m_lap_kn_m, 2),
        "vertical_residual_kn": vertical_residual_kn,
        "moment_outer_residual_kn_m": moment_outer_residual_kn_m,
    }


def evaluate_symmetric_pinwheel_loop(
    valence_n: int = 4,
    lam: float = 0.25,
    nodal_tip_load_kn: float = 13.8,
    length_m: float = 1.493,
) -> dict[str, float]:
    n_bars = _require_int_at_least(valence_n, "valence_n", 3)
    lam_val = _require_open_unit_interval(lam, "lam")
    p_kn = _require_positive(nodal_tip_load_kn, "nodal_tip_load_kn")
    len_m = _require_positive(length_m, "length_m")

    arm_a_m = lam_val * len_m
    r_perimeter_kn = p_kn
    v_lap_kn = p_kn / (1.0 - lam_val)
    m_lap_kn_m = r_perimeter_kn * arm_a_m
    bar_moment_residual = -v_lap_kn * arm_a_m + (v_lap_kn - p_kn) * len_m
    global_vertical_residual = n_bars * r_perimeter_kn - n_bars * p_kn
    return {
        "valence_n": float(n_bars),
        "v_lap_kn": v_lap_kn,
        "m_lap_unrounded_kn_m": m_lap_kn_m,
        "m_lap_kn_m": round(m_lap_kn_m, 2),
        "bar_moment_residual_kn_m": bar_moment_residual,
        "global_vertical_residual_kn": global_vertical_residual,
    }


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def evaluate_a02_browser_slider(
    lam: float = 0.25,
    v_lap_kn: float = 18.4,
) -> dict[str, object]:
    """Mirror src/modules/solvers.mjs a02 branch, including JS Number.prototype.toFixed half-away-from-zero."""
    lam_raw = _require_number(lam, "lam")
    v_raw = _require_number(v_lap_kn, "v_lap_kn")
    if lam_raw < 0.0:
        raise ValueError(f"lam must be non-negative (>= 0), got {lam_raw}")
    if v_raw < 0.0:
        raise ValueError(f"v_lap_kn must be non-negative (>= 0), got {v_raw}")

    lam_eff = lam_raw if lam_raw != 0.0 else 4.5
    v_eff = v_raw if v_raw != 0.0 else 0.032
    mlap = v_eff * (1.493 * lam_eff) * (1.0 - lam_eff)
    util = (v_eff / 18.4) * ((lam_eff * (1.0 - lam_eff)) / 0.1875) * 0.64
    util_rounded_str = _js_to_fixed(util, 3)
    within = float(util_rounded_str) <= 1.0
    sf = 3.74 * (0.64 / max(0.1, util))
    return {
        "lam_label": f"λ = {_js_to_fixed(lam_eff, 2)}",
        "vlap_label": f"{_js_to_fixed(v_eff, 1)} kN",
        "inline_lam": f"λ = {_js_to_fixed(lam_eff, 2)}",
        "mlap_unrounded": mlap,
        "util_unrounded": util,
        "sf_unrounded": sf,
        "r0": f"{_js_to_fixed(v_eff, 1)} kN",
        "r1": f"{_js_to_fixed(mlap, 2)} kN·m",
        "r2": f"{util_rounded_str} {'≤ 1.000 (illustrative)' if within else '> 1.000 (illustrative)'}",
        "r3": f"SF = {_js_to_fixed(sf, 2)} (illustrative)" if within else "SURROGATE > 1.000 (ILLUSTRATIVE MODEL)",
        "alert": "false" if within else "true",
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


class A02SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "a02") {', js_src)
        self.assertIn("const utilRoundedStr = util.toFixed(3);", js_src)
        self.assertIn("const within = Number(utilRoundedStr) <= 1.0;", js_src)
        self.assertIn('archSpanInput.addEventListener("input", updateArch);', js_src)
        self.assertIn('archLoadInput.addEventListener("input", updateArch);', js_src)
        self.assertRegex(js_src, r'initArchSlug\s*===\s*"a02"')

    def test_pinwheel_statics_thresholds_and_built_html_boundaries(self) -> None:
        self.assertEqual(a02_folio.FOLIO["primary_kernel"], "tools/folios/architecture/a02.py")
        self.assertEqual(a02_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(a02_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(a02_folio.FOLIO["current_edition"], "REV 1.3")
        self.assertEqual(a02_folio.FOLIO["date_redated"], "2026-11-14")

        base = evaluate_pin_contact_lap_beam(0.25, 18.4, 1.493)
        self.assertEqual(base["arm_a_m"], 0.373)
        self.assertEqual(base["m_lap_kn_m"], 5.15)
        self.assertAlmostEqual(base["vertical_residual_kn"], 0.0, places=12)
        self.assertAlmostEqual(base["moment_outer_residual_kn_m"], 0.0, places=12)

        loop4 = evaluate_symmetric_pinwheel_loop(valence_n=4, lam=0.25, nodal_tip_load_kn=13.8, length_m=1.493)
        self.assertAlmostEqual(loop4["v_lap_kn"], 18.4, places=12)
        self.assertAlmostEqual(loop4["m_lap_unrounded_kn_m"], base["m_lap_unrounded_kn_m"], places=12)
        self.assertAlmostEqual(loop4["bar_moment_residual_kn_m"], 0.0, places=12)
        self.assertAlmostEqual(loop4["global_vertical_residual_kn"], 0.0, places=12)

        sweep_lo = evaluate_a02_browser_slider(0.15, 18.4)
        sweep_hi = evaluate_a02_browser_slider(0.45, 18.4)
        grid_min = evaluate_a02_browser_slider(0.15, 8.0)
        grid_max = evaluate_a02_browser_slider(0.45, 32.0)
        just_safe = evaluate_a02_browser_slider(0.25, 28.4)
        just_alert = evaluate_a02_browser_slider(0.25, 28.8)
        edge_043_220 = evaluate_a02_browser_slider(0.43, 22.0)

        self.assertEqual(sweep_lo["r1"], "3.50 kN·m")
        self.assertEqual(sweep_hi["r1"], "6.80 kN·m")
        self.assertEqual(grid_min["r1"], "1.52 kN·m")
        self.assertEqual(grid_max["r1"], "11.82 kN·m")
        self.assertLess(sweep_lo["util_unrounded"], sweep_hi["util_unrounded"])
        self.assertEqual(just_safe["r2"], "0.988 ≤ 1.000 (illustrative)")
        self.assertEqual(just_safe["alert"], "false")
        self.assertEqual(just_alert["r2"], "1.002 > 1.000 (illustrative)")
        self.assertEqual(just_alert["r3"], "SURROGATE > 1.000 (ILLUSTRATIVE MODEL)")
        self.assertEqual(just_alert["alert"], "true")
        self.assertGreater(edge_043_220["util_unrounded"], 1.0)
        self.assertEqual(edge_043_220["r2"], "1.000 ≤ 1.000 (illustrative)")
        self.assertEqual(edge_043_220["r3"], "SF = 2.39 (illustrative)")
        self.assertEqual(edge_043_220["alert"], "false")

        for i_l in range(31):
            lam_pt = round(0.15 + i_l * 0.01, 2)
            for i_v in range(61):
                v_pt = round(8.0 + i_v * 0.4, 1)
                ev_pt = evaluate_a02_browser_slider(lam_pt, v_pt)
                r2_str = str(ev_pt["r2"])
                num_prefix = float(r2_str.split()[0])
                if "≤ 1.000" in r2_str:
                    self.assertLessEqual(num_prefix, 1.0, f"Contradiction at ({lam_pt}, {v_pt}): {r2_str}")
                else:
                    self.assertGreater(num_prefix, 1.0, f"Contradiction at ({lam_pt}, {v_pt}): {r2_str}")

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a structural design method", skill_txt.lower())
        self.assertIn("none of its numbers may be used on a real structure", skill_txt.lower())
        self.assertIn("28.75 kn", skill_txt.lower())

        ref_slider = evaluate_a02_browser_slider(0.25, 18.4)
        expected_readouts = (ref_slider["r0"], ref_slider["r1"], ref_slider["r2"], ref_slider["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(str(tok), scope, page.name)
            self.assertNotIn("tectonic_verify.py", txt)
            self.assertNotIn("1.00 > 1.00", txt)
            self.assertNotIn("1.000 > 1.000", txt)
            self.assertNotIn("a medio tramo", txt.lower())
            self.assertNotIn("assumed span l = 1.493", txt.lower())
            self.assertNotIn("notch shear above capacity", txt.lower())
            self.assertIn("villard de honnecourt", txt.lower())
            self.assertIsNone(re.search(r"\boften\b", txt, re.I), f"Unsourced 'often' in {page}")
            self.assertIsNone(re.search(r"\bsuelen\b", txt, re.I), f"Unsourced 'suelen' in {page}")

            p_words = _count_visible_p_words(page)
            self.assertGreaterEqual(p_words, 2800, f"{page.name} fell below 2,800 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLess(p_words, 4086, f"improve mode must shorten EN <p> words (< 4086, got {p_words})")
                self.assertIn("not a structural design method", txt.lower())
                self.assertIn("none of its numbers may be used on a real structure", txt.lower())
                self.assertIn("assumed member length l = 1.493 m", txt.lower())
                self.assertIn("28.75 kn", txt.lower())
                self.assertIn("1.52 to 11.82 kn·m", txt.lower())
            else:
                self.assertLess(p_words, 4109, f"improve mode must shorten ES-MX <p> words (< 4109, got {p_words})")
                self.assertIn("no un método de diseño estructural", txt.lower())
                self.assertIn("en un punto intermedio de la siguiente", txt.lower())
                self.assertIn("ninguna cifra", txt.lower())
                self.assertIn("28.75 kn", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"lam must be a finite real number"):
            evaluate_pin_contact_lap_beam(lam=False)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"lam must lie strictly inside \(0, 1\)"):
            evaluate_pin_contact_lap_beam(lam=1.0)
        with self.assertRaisesRegex(ValueError, r"lam must lie strictly inside \(0, 1\)"):
            evaluate_pin_contact_lap_beam(lam=0.0)
        with self.assertRaisesRegex(ValueError, r"v_lap_kn must be strictly positive"):
            evaluate_pin_contact_lap_beam(v_lap_kn=0.0)
        with self.assertRaisesRegex(ValueError, r"length_m must be finite"):
            evaluate_pin_contact_lap_beam(length_m=math.nan)
        with self.assertRaisesRegex(ValueError, r"valence_n must be >= 3"):
            evaluate_symmetric_pinwheel_loop(valence_n=2)
        with self.assertRaisesRegex(ValueError, r"lam must be non-negative"):
            evaluate_a02_browser_slider(lam=-0.1, v_lap_kn=18.4)
        with self.assertRaisesRegex(ValueError, r"v_lap_kn must be non-negative"):
            evaluate_a02_browser_slider(lam=0.25, v_lap_kn=-1.0)

    def test_browser_solvers_mjs_matches_python_reference_and_folio_readouts_across_full_grid(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (round(0.15 + i_l * 0.01, 2), round(8.0 + i_v * 0.4, 1))
            for i_l in range(31)
            for i_v in range(61)
        ] + [(0.25, 0.0), (0.0, 18.4)]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '0.01';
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
  'tp-arch-rise': new El('tp-arch-rise', '0.25'),
  'tp-arch-load': new El('tp-arch-load', '18.4'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
}};
globalThis.window = {{ location: {{ pathname: '/architecture/a02/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a02' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'a02' }} : null),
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
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
}};
// Verify Slider 2 listener alone drives updates without firing Slider 1
nodes['tp-arch-load'].value = '28.8';
nodes['tp-arch-load'].listeners['input']();
const loadListenerOnly = {{
  r0: nodes['tp-readout-thrust'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
}};
const cases = {json.dumps(grid_cases)};
const out = {{ init: initSnapshot, loadOnly: loadListenerOnly, gridCount: cases.length, mismatches: [] }};
const results = {{}};
for (let idx = 0; idx < cases.length; idx++) {{
  const [lam, vlap] = cases[idx];
  nodes['tp-arch-rise'].value = String(lam);
  nodes['tp-arch-load'].value = String(vlap);
  // Alternate between Slider 1 and Slider 2 listeners across the entire 1,893-point sweep
  if (idx % 2 === 0) nodes['tp-arch-rise'].listeners['input']();
  else nodes['tp-arch-load'].listeners['input']();
  results[`${{lam}}_${{vlap}}`] = [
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
out.results = results;
console.log(JSON.stringify(out));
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

        folio_ro = [r["value"] for r in a02_folio.FOLIO["readouts"]]
        init_js = js_map["init"]
        self.assertEqual([init_js["r0"], init_js["r1"], init_js["r2"], init_js["r3"]], folio_ro)
        self.assertEqual(init_js["alert"], "false")

        load_only = js_map["loadOnly"]
        self.assertEqual(load_only["r0"], "28.8 kN")
        self.assertEqual(load_only["r2"], "1.002 > 1.000 (illustrative)")
        self.assertEqual(load_only["alert"], "true")

        self.assertEqual(js_map["gridCount"], 1893)
        results = js_map["results"]
        for lam_val, v_val in grid_cases:
            py_ev = evaluate_a02_browser_slider(lam_val, v_val)
            key_l = int(lam_val) if float(lam_val).is_integer() else lam_val
            key_v = int(v_val) if float(v_val).is_integer() else v_val
            got = results[f"{key_l}_{key_v}"]
            expected = [
                py_ev["lam_label"],
                py_ev["vlap_label"],
                py_ev["inline_lam"],
                py_ev["r0"],
                py_ev["r1"],
                py_ev["r2"],
                py_ev["r3"],
                py_ev["alert"],
            ]
            self.assertEqual(got, expected, f"JS/Python mismatch at ({lam_val}, {v_val})")


if __name__ == "__main__":
    unittest.main()
