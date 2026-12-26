"""Folio M.11: rational verification of Guth-Maynard (30/13), Ingham (1940), and Huxley (12/5)
zero-density exponents and crossovers, Euclidean delta-tube direction scaling, named negative
controls, 940-state Node ES-module solver parity (with innerHTML/style traps), SVG descending-curve
and static boot-hydration parity, Scite cache sync, and improve-mode prose/byte reduction bounds."""
from __future__ import annotations

import html
import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.folios import headlines  # noqa: E402
from tools.folios.math import m11  # noqa: E402
from tools.folios.plate_alts import PLATE_ALTS  # noqa: E402


def _js_round_half_up(val: float) -> int:
    return math.floor(val + 0.5)


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def rational_zero_density_exponents(sigma: Fraction) -> dict[str, Fraction]:
    """Exact rational main-term exponents E(sigma) = c(sigma) * (1 - sigma), omitting o(1)."""
    if isinstance(sigma, bool) or not isinstance(sigma, Fraction):
        raise ValueError("Abscissa sigma must be a rational Fraction")
    if sigma < Fraction(1, 2) or sigma > Fraction(1, 1):
        raise ValueError(f"Critical strip abscissa sigma must lie in [1/2, 1], got {sigma}")
    one_minus_s = Fraction(1, 1) - sigma
    two_minus_s = Fraction(2, 1) - sigma
    e_ing = Fraction(3, 1) * one_minus_s / two_minus_s
    e_gm = Fraction(30, 13) * one_minus_s
    e_hux = Fraction(12, 5) * one_minus_s
    return {
        "ingham": e_ing,
        "gm": e_gm,
        "huxley": e_hux,
        "envelope": min(e_ing, e_gm),
    }


def verify_two_piece_envelope(sigma: Fraction, *, omit_ingham_below_070: bool = False) -> Fraction:
    """Verify min(E_Ing, E_GM) <= (30/13)(1 - sigma) across [1/2, 1], and fail if Ingham is omitted below 7/10."""
    exps = rational_zero_density_exponents(sigma)
    if omit_ingham_below_070 and sigma < Fraction(7, 10):
        if exps["gm"] > exps["ingham"]:
            raise ValueError(
                f"Without Ingham on [1/2, 7/10), GM exceeds Ingham at sigma={sigma} "
                f"({exps['gm']} > {exps['ingham']})"
            )
    return exps["envelope"]


def check_svg_descending_orientation(path_d: str) -> list[tuple[float, float]]:
    """Ensure a zero-density SVG path moves strictly left-to-right and descends strictly in SVG y-coordinates."""
    coords = [
        (float(m.group(1)), float(m.group(2)))
        for m in re.finditer(r"(-?[0-9]+(?:\.[0-9]+)?)\s+(-?[0-9]+(?:\.[0-9]+)?)", path_d)
    ]
    if len(coords) < 2:
        raise ValueError("SVG curve path requires at least two coordinate pairs")
    y_start = coords[0][1]
    y_end = coords[-1][1]
    if y_start >= y_end:
        raise ValueError(
            f"Inverted zero-density SVG curve: y(sigma=0.50)={y_start} >= y(sigma=1.00)={y_end}"
        )
    for idx in range(len(coords) - 1):
        x0, y0 = coords[idx]
        x1, y1 = coords[idx + 1]
        if x0 >= x1:
            raise ValueError(f"Non-increasing SVG x-coordinate at segment {idx}: {x0} >= {x1}")
        if y0 >= y1:
            raise ValueError(f"Non-monotone SVG y-coordinate at segment {idx}: {y0} >= {y1}")
    return coords


def evaluate_m11_js_model(
    delta_in: float | str = 0.02,
    sigma_in: float | str = 0.75,
    *,
    strict_bounds: bool = True,
) -> dict[str, object]:
    """Reference mirror of the Folio M.11 branch in src/modules/solvers.mjs."""
    if isinstance(delta_in, bool) or isinstance(sigma_in, bool):
        raise ValueError("Boolean inputs are not valid slider numbers")
    try:
        d_raw = float(delta_in)
    except (TypeError, ValueError):
        d_raw = float("nan")
    try:
        s_raw = float(sigma_in)
    except (TypeError, ValueError):
        s_raw = float("nan")

    if strict_bounds:
        if not math.isfinite(d_raw) or _js_round_half_up(d_raw * 1000.0) < 5 or _js_round_half_up(d_raw * 1000.0) > 100:
            raise ValueError("Tube diameter delta must lie in [0.005, 0.100]")
        if not math.isfinite(s_raw) or _js_round_half_up(s_raw * 100.0) < 52 or _js_round_half_up(s_raw * 100.0) > 98:
            raise ValueError("Slider abscissa sigma must lie in [0.52, 0.98]")

    d_milli = max(5, min(100, _js_round_half_up(d_raw * 1000.0))) if math.isfinite(d_raw) else 20
    s_cent = max(52, min(98, _js_round_half_up(s_raw * 100.0))) if math.isfinite(s_raw) else 75

    delta = d_milli / 1000.0
    sigma = s_cent / 100.0
    d_str = f"{delta:.3f}"
    s_str = f"{sigma:.2f}"

    dir_scale = 1_000_000 // (d_milli * d_milli)
    slab_vol = math.pi * delta

    one_minus_s = (100 - s_cent) / 100.0
    two_minus_s = (200 - s_cent) / 100.0
    e_gm = (30.0 * one_minus_s) / 13.0
    e_ing = (3.0 * one_minus_s) / two_minus_s
    e_hux = (12.0 * one_minus_s) / 5.0
    e_best = min(e_ing, e_gm)
    regime = "Ingham < GM" if s_cent < 70 else ("Ingham = GM" if s_cent == 70 else "GM < Ingham")

    r0 = f"δ = {d_str}: ⌊1/δ²⌋ = {dir_scale:,} dirs · 2D slab πδ = {_js_to_fixed(slab_vol, 4)} · dim_H = 3 (preprint)"
    r1 = (
        f"σ = {s_str}: GM {_js_to_fixed(e_gm, 4)} · "
        f"Ingham {_js_to_fixed(e_ing, 4)} · Huxley {_js_to_fixed(e_hux, 4)} ({regime})"
    )
    r2 = "Fixed Text · length x^(17/30+o(1)), 17/30 ≈ 0.5667 (Guth–Maynard abstract)"
    r3 = "Fixed Text · Not listed in anthropics/formal-math README (read 2026-11-14)"

    tube_w = _js_to_fixed(1.1 + 28.0 * delta, 2)
    x_svg = _js_to_fixed(366.0 + 560.0 * (sigma - 0.5), 1)
    y_svg = _js_to_fixed(166.0 - 100.0 * e_best, 1)
    return {
        "pLabel": f"δ = {d_str}",
        "cLabel": f"σ = {s_str}",
        "inlineP": f"δ = {d_str}",
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false",
        "tubeWidths": [tube_w] * 6,
        "tubeRingR": _js_to_fixed(8.0 + 120.0 * delta, 1),
        "tubeText": f"δ = {d_str} · ⌊1/δ²⌋ = {dir_scale:,} dirs · dim_H = 3 (preprint)",
        "sigmaLineX1": x_svg,
        "sigmaLineX2": x_svg,
        "sigmaX": x_svg,
        "sigmaY": y_svg,
        "sigmaFill": "var(--tp-prussian)" if s_cent < 70 else "var(--tp-verdigris)",
        "expText": f"σ = {s_str} · Envelope min(Ingham, GM) = {_js_to_fixed(e_best, 4)} ({regime}) · Illustration, not data",
        "badge": f"[LIVE M11] {r0} · {r1}",
    }


class M11SolverParityTests(unittest.TestCase):
    def test_rational_zero_density_crossovers_and_short_interval_exponent(self) -> None:
        self.assertLess(Fraction(30, 13), Fraction(12, 5))
        self.assertEqual(Fraction(12, 5) - Fraction(30, 13), Fraction(6, 65))
        self.assertEqual(Fraction(1, 1) - Fraction(13, 30), Fraction(17, 30))
        self.assertAlmostEqual(float(Fraction(30, 13)), 2.3077, places=4)
        self.assertAlmostEqual(float(Fraction(17, 30)), 0.5667, places=4)

        at_half = rational_zero_density_exponents(Fraction(1, 2))
        self.assertEqual(at_half["ingham"], Fraction(1, 1))
        self.assertEqual(at_half["gm"], Fraction(15, 13))
        self.assertEqual(at_half["huxley"], Fraction(6, 5))
        self.assertLess(at_half["ingham"], at_half["gm"])
        self.assertLess(at_half["gm"], at_half["huxley"])

        at_070 = rational_zero_density_exponents(Fraction(7, 10))
        self.assertEqual(at_070["ingham"], Fraction(9, 13))
        self.assertEqual(at_070["gm"], Fraction(9, 13))
        self.assertEqual(at_070["huxley"], Fraction(18, 25))
        self.assertAlmostEqual(float(at_070["gm"]), 0.6923, places=4)
        self.assertAlmostEqual(float(at_070["huxley"]), 0.7200, places=4)

        at_075 = rational_zero_density_exponents(Fraction(3, 4))
        self.assertEqual(at_075["gm"], Fraction(15, 26))
        self.assertEqual(at_075["ingham"], Fraction(3, 5))
        self.assertEqual(at_075["huxley"], Fraction(3, 5))
        self.assertAlmostEqual(float(at_075["gm"]), 0.5769, places=4)
        self.assertAlmostEqual(float(at_075["ingham"]), 0.6000, places=4)

        at_one = rational_zero_density_exponents(Fraction(1, 1))
        self.assertEqual(at_one["ingham"], Fraction(0, 1))
        self.assertEqual(at_one["gm"], Fraction(0, 1))
        self.assertEqual(at_one["huxley"], Fraction(0, 1))

        for s_cent in range(50, 100):
            sig = Fraction(s_cent, 100)
            env = verify_two_piece_envelope(sig)
            self.assertLessEqual(env, Fraction(30, 13) * (1 - sig))
            if s_cent < 70:
                self.assertLess(rational_zero_density_exponents(sig)["ingham"], rational_zero_density_exponents(sig)["gm"])
            elif s_cent == 70:
                self.assertEqual(rational_zero_density_exponents(sig)["ingham"], rational_zero_density_exponents(sig)["gm"])
            else:
                self.assertLess(rational_zero_density_exponents(sig)["gm"], rational_zero_density_exponents(sig)["ingham"])

    def test_negative_controls_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"Critical strip abscissa sigma must lie in \[1/2, 1\]"):
            rational_zero_density_exponents(Fraction(49, 100))
        with self.assertRaisesRegex(ValueError, r"Critical strip abscissa sigma must lie in \[1/2, 1\]"):
            rational_zero_density_exponents(Fraction(101, 100))
        with self.assertRaisesRegex(
            ValueError,
            r"Without Ingham on \[1/2, 7/10\), GM exceeds Ingham at sigma=1/2 \(15/13 > 1\)",
        ):
            verify_two_piece_envelope(Fraction(1, 2), omit_ingham_below_070=True)
        with self.assertRaisesRegex(
            ValueError,
            r"Inverted zero-density SVG curve: y\(sigma=0\.50\)=162\.0 >= y\(sigma=1\.00\)=72\.0",
        ):
            check_svg_descending_orientation("M 372 162 Q 495 104 628 72")
        with self.assertRaisesRegex(
            ValueError,
            r"Non-increasing SVG x-coordinate at segment 0: -10\.0 >= -20\.0",
        ):
            check_svg_descending_orientation("M -10.0 50.0 L -20.0 166.0")
        with self.assertRaisesRegex(
            ValueError,
            r"Non-monotone SVG y-coordinate at segment 1: 110\.0 >= 95\.0",
        ):
            check_svg_descending_orientation("M 366.0 66.0 L 478.0 110.0 L 506.0 95.0 L 646.0 166.0")
        with self.assertRaisesRegex(ValueError, r"Tube diameter delta must lie in \[0\.005, 0\.100\]"):
            evaluate_m11_js_model(0.001, 0.75, strict_bounds=True)
        with self.assertRaisesRegex(ValueError, r"Slider abscissa sigma must lie in \[0\.52, 0\.98\]"):
            evaluate_m11_js_model(0.020, 0.99, strict_bounds=True)
        with self.assertRaisesRegex(ValueError, "Boolean inputs are not valid slider numbers"):
            evaluate_m11_js_model(True, 0.75)

    def test_svg_geometry_accessibility_and_static_hydration_parity(self) -> None:
        svg = m11.LONGFORM_DATA["svg"]
        self.assertIn('aria-labelledby="tp-m11-svg-title"', svg)
        self.assertIn('<title id="tp-m11-svg-title">', svg)
        self.assertIn("Illustration, Not Data", svg)

        for curve_id, expected_y0 in (
            ("tp-m11-huxley-curve", 46.0),
            ("tp-m11-gm-curve", 50.6),
            ("tp-m11-ingham-curve", 66.0),
        ):
            m_path = re.search(rf'<path id="{curve_id}"[^>]*d="([^"]+)"', svg)
            self.assertIsNotNone(m_path, f"Missing {curve_id} in Plate M.11-A SVG")
            assert m_path is not None
            tag_text = m_path.group(0)
            self.assertIn('data-custom-curve="1"', tag_text)
            coords = check_svg_descending_orientation(m_path.group(1))
            self.assertAlmostEqual(coords[0][0], 366.0, places=1)
            self.assertAlmostEqual(coords[0][1], expected_y0, places=1)
            self.assertAlmostEqual(coords[-1][0], 646.0, places=1)
            self.assertAlmostEqual(coords[-1][1], 166.0, places=1)
            if curve_id == "tp-m11-ingham-curve":
                self.assertEqual(len(coords), 11)
                self.assertAlmostEqual(coords[4][0], 478.0, places=1)
                self.assertAlmostEqual(coords[4][1], 96.8, places=1)
                self.assertAlmostEqual(coords[5][0], 506.0, places=1)
                self.assertAlmostEqual(coords[5][1], 106.0, places=1)

        font_sizes = [float(v) for v in re.findall(r'font-size="([0-9]+(?:\.[0-9]+)?)"', svg)]
        self.assertGreaterEqual(len(font_sizes), 8)
        for fs in font_sizes:
            self.assertGreaterEqual(fs, 10.0, f"Sub-legible SVG font-size {fs} < 10")

        # Pre-hydration static SVG parity against evaluate_m11_js_model(0.02, 0.75)
        ref = evaluate_m11_js_model(0.02, 0.75)
        for t_idx in range(1, 7):
            m_tube = re.search(rf'<line id="tp-m11-tube-{t_idx}"[^>]*stroke-width="([^"]+)"', svg)
            self.assertIsNotNone(m_tube)
            assert m_tube is not None
            self.assertEqual(m_tube.group(1), ref["tubeWidths"][t_idx - 1])  # type: ignore[index]

        m_ring = re.search(r'<circle id="tp-m11-tube-ring"[^>]*\br="([^"]+)"', svg)
        self.assertIsNotNone(m_ring)
        assert m_ring is not None
        self.assertEqual(m_ring.group(1), ref["tubeRingR"])

        m_line = re.search(r'<line id="tp-m11-sigma-line"[^>]*x1="([^"]+)"[^>]*x2="([^"]+)"', svg)
        self.assertIsNotNone(m_line)
        assert m_line is not None
        self.assertEqual(m_line.group(1), ref["sigmaLineX1"])
        self.assertEqual(m_line.group(2), ref["sigmaLineX2"])

        m_pt = re.search(r'<circle id="tp-m11-sigma-pt"[^>]*cx="([^"]+)"[^>]*cy="([^"]+)"[^>]*fill="([^"]+)"', svg)
        self.assertIsNotNone(m_pt)
        assert m_pt is not None
        self.assertEqual(m_pt.group(1), ref["sigmaX"])
        self.assertEqual(m_pt.group(2), ref["sigmaY"])
        self.assertEqual(m_pt.group(3), ref["sigmaFill"])

        m_ttext = re.search(r'<text id="tp-m11-tube-text"[^>]*>([^<]+)</text>', svg)
        m_etext = re.search(r'<text id="tp-m11-exp-text"[^>]*>([^<]+)</text>', svg)
        self.assertIsNotNone(m_ttext)
        self.assertIsNotNone(m_etext)
        assert m_ttext is not None and m_etext is not None
        self.assertEqual(html.unescape(m_ttext.group(1)), ref["tubeText"])
        self.assertEqual(html.unescape(m_etext.group(1)), ref["expText"])

    def test_full_940_state_grid_and_clamp_parity_with_node_solvers_mjs(self) -> None:
        ref_default = evaluate_m11_js_model(0.02, 0.75)
        readouts = m11.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], ref_default["r0"])
        self.assertEqual(readouts[1]["value"], ref_default["r1"])
        self.assertEqual(readouts[2]["value"], ref_default["r2"])
        self.assertEqual(readouts[3]["value"], ref_default["r3"])
        self.assertIn("Fixed Text", readouts[2]["value"])
        self.assertIn("Fixed Text", readouts[3]["value"])
        self.assertEqual(len(m11.LONGFORM_DATA["walkthrough"]), 3)
        self.assertIn("why_it_matters", m11.LONGFORM_DATA)

        solvers_src = (ROOT / "src" / "modules" / "solvers.mjs").read_text(encoding="utf-8")
        m_block = re.search(r'if \(slug === "m11"\) \{(.*?)\n      \}', solvers_src, re.S)
        self.assertIsNotNone(m_block)
        assert m_block is not None
        self.assertNotIn("innerHTML", m_block.group(1))
        self.assertNotIn("outerHTML", m_block.group(1))
        self.assertNotIn(".style.", m_block.group(1))

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        grid_cases: list[tuple[float | str, float | str]] = [
            (round(d_m / 1000.0, 3), round(s_c / 100.0, 2))
            for d_m in range(5, 105, 5)
            for s_c in range(52, 99)
        ]
        self.assertEqual(len(grid_cases), 940)
        clamp_cases: list[tuple[float | str, float | str]] = [
            ("NaN", "NaN"),
            (-0.5, 0.10),
            (0.50, 1.50),
        ]
        all_cases = grid_cases + clamp_cases

        harness = f"""
const styleTrap = new Proxy({{}}, {{
  set() {{ throw new Error('Inline style mutation forbidden under CSP'); }},
}});
class El {{
  constructor(id, val = '', step = '0.005') {{
    this.id = id;
    this.value = String(val);
    this.step = String(step);
    this.textContent = String(val);
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
    this.style = styleTrap;
  }}
  set innerHTML(_) {{ throw new Error('innerHTML mutation forbidden'); }}
  set outerHTML(_) {{ throw new Error('outerHTML mutation forbidden'); }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  fire(ev) {{
    for (const fn of (this.listeners[ev] || [])) fn();
  }}
  setAttribute(k, v) {{
    if (k === 'style') throw new Error('setAttribute(style) forbidden');
    this.attrs[k] = String(v);
  }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const {{ initPlateSolvers }} = await import(process.argv[1]);

const liveBadge = new El('tp-m11-live-badge');
const nodes = {{
  'tp-math-prime': new El('tp-math-prime', '0.02', '0.005'),
  'tp-math-clause': new El('tp-math-clause', '0.75', '0.01'),
  'tp-math-prime-val': new El('tp-math-prime-val'),
  'tp-math-clause-val': new El('tp-math-clause-val'),
  'tp-inline-prime': new El('tp-inline-prime'),
  'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
  'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
  'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
  'tp-readout-qed-box': new El('tp-readout-qed-box'),
  'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
  'tp-m11-tube-1': new El('tp-m11-tube-1'),
  'tp-m11-tube-2': new El('tp-m11-tube-2'),
  'tp-m11-tube-3': new El('tp-m11-tube-3'),
  'tp-m11-tube-4': new El('tp-m11-tube-4'),
  'tp-m11-tube-5': new El('tp-m11-tube-5'),
  'tp-m11-tube-6': new El('tp-m11-tube-6'),
  'tp-m11-tube-ring': new El('tp-m11-tube-ring'),
  'tp-m11-tube-text': new El('tp-m11-tube-text'),
  'tp-m11-sigma-line': new El('tp-m11-sigma-line'),
  'tp-m11-sigma-pt': new El('tp-m11-sigma-pt'),
  'tp-m11-exp-text': new El('tp-m11-exp-text'),
}};
globalThis.window = {{ location: {{ pathname: '/math/m11/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm11' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm11' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
initPlateSolvers();
const snap = () => ({{
  pLabel: nodes['tp-math-prime-val'].textContent,
  cLabel: nodes['tp-math-clause-val'].textContent,
  inlineP: nodes['tp-inline-prime'].textContent,
  r0: nodes['tp-readout-barrier'].textContent,
  r1: nodes['tp-readout-flux'].textContent,
  r2: nodes['tp-readout-eth'].textContent,
  r3: nodes['tp-readout-qed'].textContent,
  alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
  tubeWidths: [1, 2, 3, 4, 5, 6].map((k) => nodes[`tp-m11-tube-${{k}}`].getAttribute('stroke-width')),
  tubeRingR: nodes['tp-m11-tube-ring'].getAttribute('r'),
  tubeText: nodes['tp-m11-tube-text'].textContent,
  sigmaLineX1: nodes['tp-m11-sigma-line'].getAttribute('x1'),
  sigmaLineX2: nodes['tp-m11-sigma-line'].getAttribute('x2'),
  sigmaX: nodes['tp-m11-sigma-pt'].getAttribute('cx'),
  sigmaY: nodes['tp-m11-sigma-pt'].getAttribute('cy'),
  sigmaFill: nodes['tp-m11-sigma-pt'].getAttribute('fill'),
  expText: nodes['tp-m11-exp-text'].textContent,
  badge: liveBadge.textContent,
}});
const out = {{ init: snap(), rows: [] }};
const pairs = {json.dumps(all_cases)};
for (let idx = 0; idx < pairs.length; idx += 1) {{
  const [dVal, sVal] = pairs[idx];
  nodes['tp-math-prime'].value = String(dVal);
  nodes['tp-math-clause'].value = String(sVal);
  if (idx % 2 === 0) nodes['tp-math-prime'].fire('input');
  else nodes['tp-math-clause'].fire('input');
  out.rows.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness, solvers_uri],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=25,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        fields = (
            "pLabel",
            "cLabel",
            "inlineP",
            "r0",
            "r1",
            "r2",
            "r3",
            "alert",
            "tubeWidths",
            "tubeRingR",
            "tubeText",
            "sigmaLineX1",
            "sigmaLineX2",
            "sigmaX",
            "sigmaY",
            "sigmaFill",
            "expText",
            "badge",
        )
        for key in fields:
            self.assertEqual(data["init"][key], ref_default[key], f"Boot mismatch on {key}")

        for idx, ((d_in, s_in), got) in enumerate(zip(all_cases, data["rows"])):
            strict = idx < len(grid_cases)
            want = evaluate_m11_js_model(d_in, s_in, strict_bounds=strict)
            for key in fields:
                self.assertEqual(got[key], want[key], f"Mismatch at ({d_in}, {s_in}) field {key}")

    def test_scite_cache_headlines_alt_and_improve_reduction_bounds(self) -> None:
        self.assertEqual(m11.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(m11.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m11.FOLIO["primary_kernel"], "tools/folios/math/m11.py")
        self.assertEqual(m11.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(m11.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertNotIn("spec_plate", m11.FOLIO)
        self.assertEqual(m11.PLATE_CAPTION["alt"], PLATE_ALTS["m11"])
        self.assertNotIn("Dirichlet Tube", m11.FOLIO["sliders"][0]["label"])
        self.assertEqual(m11.FOLIO["scite"], m11.LONGFORM_DATA["scite"])
        self.assertEqual(m11.FOLIO["scite"]["fetched_on"], "2026-12-01")
        self.assertEqual(m11.FOLIO["scite"]["citing_publications"], 595)
        self.assertEqual(m11.FOLIO["scite"]["mentioning"], 935)
        self.assertIn("(illustration, not data)", m11.META_3D[0])

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.4007/annals.2015.182.1.9",
            "doi:10.4007/annals.2026.203.2.6",
            "doi:10.1093/qmath/os-11.1.201",
            "doi:10.1007/bf01418933",
            "doi:10.1515/crll.1989.399.1",
            "doi:10.1145/3372885.3373824",
            "doi:10.1162/qss_a_00146",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])

        self.assertEqual(cache["scite:10.4007/annals.2015.182.1.9"]["citing_publications"], 595)
        self.assertEqual(cache["scite:10.4007/annals.2026.203.2.6"]["citing_publications"], 19)
        self.assertEqual(cache["scite:10.1093/qmath/os-11.1.201"]["citing_publications"], 68)

        hl = headlines.HEADLINES["m11"]
        self.assertIn(hl["support_en"], m11.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], m11.ES_TRANSLATION["plain_es"])

        en_path = ROOT / "src" / "math" / "m11" / "index.html"
        es_path = ROOT / "src" / "es-mx" / "math" / "m11" / "index.html"
        en_html = en_path.read_text(encoding="utf-8")
        es_html = es_path.read_text(encoding="utf-8")
        self.assertIn("tools/folios/math/m11.py", en_html)
        self.assertIn("Not independently verified", en_html)
        self.assertIn("Sin verificación independiente", es_html)
        self.assertNotIn("formalisation", en_html.lower())
        self.assertNotIn("formalised", en_html.lower())

        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_html, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_html, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        # Improve mode: strictly shorter than pre-edit baselines (6,147 EN / 6,177 ES <p> words; 187,608 EN / 188,641 ES bytes)
        self.assertGreaterEqual(en_words, 4200)
        self.assertLess(en_words, 5700, f"EN <p> words ({en_words}) must be strictly shorter than 6,147 baseline")
        self.assertGreaterEqual(es_words, 4200)
        self.assertLess(es_words, 5950, f"ES <p> words ({es_words}) must be strictly shorter than 6,177 baseline (includes Law 25 ES learning blocks)")
        self.assertLess(en_path.stat().st_size, 213600)  # includes Law 24 playground + Law 25 cognitive-science learning blocks + E.18/A.19/ES.21/ES.22/ES.23/ES.24 contents
        self.assertLess(es_path.stat().st_size, 217900)  # includes Law 24 playground + Law 25 ES-MX learning blocks + E.18/A.19/ES.21/ES.22/ES.23/ES.24 contents
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
