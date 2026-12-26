#!/usr/bin/env python3
"""Parity, analytical piecewise hybrid ODE cross-checks, negative-control, safety-boundary,
and browser JS solver tests for Engineering Folio E.12."""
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

from folios.engineering import e12 as e12_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "engineering" / "e12" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "engineering" / "e12" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "engineering" / "e12" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"

F0_HZ = 60.0
DELTA_P_GW = 1.2
S_BASE_GW = 125.0 / 7.0  # 17.857142857... GW so f_0 * Delta_P / (2 * S_base) == 2.016 Hz exact
K_HZ = 2.016
T_D_SEC = 6.0 / 7.0
F_TRIP_HZ = 59.1
EULER_STEPS = 240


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


def _require_closed_interval(value: object, name: str, lo: float, hi: float) -> float:
    out = _require_number(value, name)
    if not (lo <= out <= hi):
        raise ValueError(f"{name} must lie inside [{lo}, {hi}], got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def solve_e12_exact_piecewise_ode(
    h_virt_s: object = 4.8,
    alpha_cbf_s_inv: object = 2.4,
    *,
    f0_hz: object = F0_HZ,
    f_trip_hz: object = F_TRIP_HZ,
    delta_p_gw: object = DELTA_P_GW,
    s_base_gw: object = S_BASE_GW,
    t_d_sec: object = T_D_SEC,
) -> dict[str, float | bool]:
    """Exact analytical solution of df/dt = max(-R0*(1 - t/Td), -alpha*(f - f_trip)) on [0, Td]."""
    h_v = _require_positive(h_virt_s, "h_virt_s")
    alpha = _require_positive(alpha_cbf_s_inv, "alpha_cbf_s_inv")
    f0 = _require_positive(f0_hz, "f0_hz")
    f_trip = _require_positive(f_trip_hz, "f_trip_hz")
    if f0 <= f_trip:
        raise ValueError(f"f0_hz ({f0}) must exceed f_trip_hz ({f_trip})")
    dp = _require_positive(delta_p_gw, "delta_p_gw")
    s_base = _require_positive(s_base_gw, "s_base_gw")
    t_d = _require_positive(t_d_sec, "t_d_sec")

    k_val = (f0 * dp) / (2.0 * s_base)
    r0 = k_val / h_v
    y0 = f0 - f_trip

    # Phase 1: check when nominal trajectory y_nom(t) = y0 - r0*(t - t^2/(2*Td)) hits alpha*y == r0*(1 - t/Td).
    if alpha * y0 < r0:
        t_probe0 = min(t_d, 1e-9)
        y_probe0 = y0 - r0 * (t_probe0 - (t_probe0 * t_probe0) / (2.0 * t_d))
        if alpha * y_probe0 < r0 * (1.0 - t_probe0 / t_d):
            t_on = 0.0
            y_on = y0
            barrier_engaged = True
        else:
            t_on = t_d
            y_on = y0 - 0.5 * r0 * t_d
            barrier_engaged = False
    else:
        a_q = (alpha * r0) / (2.0 * t_d)
        b_q = r0 * ((1.0 / t_d) - alpha)
        c_q = alpha * y0 - r0
        disc = b_q * b_q - 4.0 * a_q * c_q
        if disc <= 0.0:
            t_on = t_d
            y_on = y0 - 0.5 * r0 * t_d
            barrier_engaged = False
        else:
            sqrt_d = math.sqrt(disc)
            r_small = (-b_q - sqrt_d) / (2.0 * a_q)
            if 0.0 <= r_small < t_d:
                # Verify strict transversal crossing into active region just past r_small
                t_probe = min(t_d, r_small + 1e-9)
                y_probe = y0 - r0 * (t_probe - (t_probe * t_probe) / (2.0 * t_d))
                if alpha * y_probe < r0 * (1.0 - t_probe / t_d):
                    t_on = r_small
                    y_on = y0 - r0 * (t_on - (t_on * t_on) / (2.0 * t_d))
                    barrier_engaged = True
                else:
                    t_on = t_d
                    y_on = y0 - 0.5 * r0 * t_d
                    barrier_engaged = False
            else:
                t_on = t_d
                y_on = y0 - 0.5 * r0 * t_d
                barrier_engaged = False

    if not barrier_engaged:
        f_nadir = f_trip + y_on
        return {
            "rocof0_hz_s": r0,
            "f_nadir_hz": f_nadir,
            "cbf_margin_hz": f_nadir - f_trip,
            "max_corr_hz_s": 0.0,
            "extra_mw_exact": 0.0,
            "extra_mw_round": 0,
            "barrier_engaged": False,
        }

    # Phase 2: exponential barrier y_cbf(t) = y_on * exp(-alpha*(t - t_on)) on [t_on, t_off],
    # where g(t) = alpha * y_cbf(t) - r0 * (1 - t / t_d) crosses from <= 0 to > 0 at t = t_d.
    def g_gap(t_val: float) -> float:
        return alpha * y_on * math.exp(-alpha * (t_val - t_on)) - r0 * (1.0 - t_val / t_d)

    lo = max(t_on, t_on + 1e-12)
    hi = t_d
    # Find bracket past t_on where g_gap < 0
    t_mid_seed = t_on + 1e-7 * (t_d - t_on)
    if g_gap(t_mid_seed) < 0.0:
        lo = t_mid_seed
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if g_gap(mid) <= 0.0:
            lo = mid
        else:
            hi = mid
    t_off = 0.5 * (lo + hi)
    y_off = y_on * math.exp(-alpha * (t_off - t_on))

    # Peak correction c(t) = r0*(1 - t/t_d) - alpha*y_on*exp(-alpha*(t - t_on)) on [t_on, t_off]
    arg = (alpha * alpha * t_d * y_on) / r0
    t_star = t_on + (math.log(arg) / alpha) if arg > 0.0 else t_on
    t_peak = min(t_off, max(t_on, t_star))
    max_corr = max(
        0.0,
        r0 * (1.0 - t_peak / t_d) - alpha * y_on * math.exp(-alpha * (t_peak - t_on)),
    )

    # Phase 3: remaining unfiltered linear ramp on [t_off, t_d]
    y_end = y_off - (r0 * ((t_d - t_off) ** 2)) / (2.0 * t_d)
    f_nadir = f_trip + y_end
    extra_mw_exact = (max_corr * h_v / k_val) * (dp * 1000.0)
    return {
        "rocof0_hz_s": r0,
        "f_nadir_hz": f_nadir,
        "cbf_margin_hz": y_end,
        "max_corr_hz_s": max_corr,
        "extra_mw_exact": extra_mw_exact,
        "extra_mw_round": round(extra_mw_exact),
        "barrier_engaged": extra_mw_exact > 0.0,
    }


def evaluate_e12_euler_solver(
    h_virt_s: object = 4.8,
    alpha_cbf_s_inv: object = 2.4,
    *,
    steps: int = EULER_STEPS,
    require_rocof_safe: bool = False,
) -> dict[str, object]:
    """Reference 240-step forward-Euler solver matching solvers.mjs slug === 'e12'."""
    h_v = _require_closed_interval(h_virt_s, "h_virt_s", 1.0, 8.0)
    alpha = _require_closed_interval(alpha_cbf_s_inv, "alpha_cbf_s_inv", 0.5, 5.0)
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 1:
        raise ValueError(f"steps must be a positive integer, got {steps!r}")

    rocof0 = K_HZ / h_v
    if require_rocof_safe and rocof0 >= 0.5:
        raise ValueError(f"Initial RoCoF limit exceeded: {rocof0:.3f} Hz/s >= 0.50 Hz/s")

    dt = T_D_SEC / steps
    f_val = F0_HZ
    max_corr = 0.0
    for i in range(steps):
        nominal = -rocof0 * (1.0 - (i * dt) / T_D_SEC)
        rate = max(nominal, -alpha * (f_val - F_TRIP_HZ))
        if rate - nominal > max_corr:
            max_corr = rate - nominal
        f_val += rate * dt

    extra_mw = int(Decimal.from_float((max_corr * h_v / K_HZ) * 1200.0).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    filter_active = extra_mw > 0
    rocof_ok = rocof0 < 0.5
    rocof_2dp = _js_to_fixed(rocof0, 2)
    rocof_str = _js_to_fixed(rocof0, 3) if (not rocof_ok and rocof_2dp == "0.50") else rocof_2dp
    margin_str = f"+{_js_to_fixed(max(0.0, f_val - F_TRIP_HZ), 2)}"
    f_str = _js_to_fixed(f_val, 2)

    dip_y = min(168.0, max(126.0, 124.0 + (60.0 - f_val) * 48.0))
    mid_y = 124.0 + (dip_y - 124.0) * 0.38
    tail_y = 124.0 + (dip_y - 124.0) * 0.22
    curve_d = f"M 386 124 Q 456 {_js_to_fixed(dip_y, 1)} 526 {_js_to_fixed(mid_y, 1)} L 626 {_js_to_fixed(tail_y, 1)}"

    r0 = f"{f_str} Hz (model value)"
    r1 = f"{rocof_str} Hz/s ({'< 0.50 model limit' if rocof_ok else '≥ 0.50 model limit'})"
    r2 = f"{margin_str} Hz above 59.1 Hz trip (model)"
    r3 = f"ACTIVE · +{extra_mw} MW requested (model)" if filter_active else "IDLE · constraint slack (model)"
    svg_status = (
        f"CBF-QP ACTIVE (+{extra_mw} MW) · {margin_str} Hz above 59.1 Hz trip (model)"
        if filter_active
        else f"CBF-QP IDLE · {margin_str} Hz above 59.1 Hz trip (model)"
    )

    return {
        "f_nadir_hz": f_val,
        "rocof0_hz_s": rocof0,
        "extra_mw": extra_mw,
        "filter_active": filter_active,
        "rocof_ok": rocof_ok,
        "phi_label": f"{_js_to_fixed(h_v, 1)} s",
        "rad_label": f"{_js_to_fixed(alpha, 1)} s⁻¹",
        "inline_phi": f"Virtual Synchronous Inertia Constant = {_js_to_fixed(h_v, 1)} s",
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false" if (rocof_ok and not filter_active) else "true",
        "curve_d": curve_d,
        "svg_nadir": f"Model VSM Frequency Nadir: {f_str} Hz (RoCoF {rocof_str} Hz/s)",
        "svg_status": svg_status,
        "live_badge": f"[LIVE E12] Grid Frequency Nadir (f_min): {r0}",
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


class E12SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "e12") {', js_src)
        self.assertIn("const hVirt = Number.isFinite(p0) ? Math.min(8.0, Math.max(1.0, p0)) : 4.8;", js_src)
        self.assertIn("const alphaCbf = Number.isFinite(p1) ? Math.min(5.0, Math.max(0.5, p1)) : 2.4;", js_src)
        self.assertIn('getElementById("tp-e12-freq-curve")', js_src)
        self.assertIn('getElementById("tp-e12-nadir-text")', js_src)
        self.assertIn('getElementById("tp-e12-status-text")', js_src)
        self.assertIn('syncSvgStageTelemetry("e12", "Grid Frequency Nadir (f_min): " + kappaOut.textContent)', js_src)
        self.assertRegex(js_src, r'\["e01",\s*"e10",\s*"e12",\s*"e16",\s*"e17",\s*"e18"\]\.includes')

    def test_analytical_piecewise_ode_convergence_and_worked_states(self) -> None:
        self.assertAlmostEqual((F0_HZ * DELTA_P_GW) / (2.0 * S_BASE_GW), K_HZ, places=12)
        self.assertAlmostEqual(K_HZ / 0.50, 4.032, places=12)

        # Worked benchmarks stated in Folio E.12 prose, steps, and walkthrough
        ref = evaluate_e12_euler_solver(4.8, 2.4, require_rocof_safe=True)
        self.assertEqual((ref["r0"], ref["r1"], ref["r2"], ref["r3"], ref["alert"]), (
            "59.82 Hz (model value)",
            "0.42 Hz/s (< 0.50 model limit)",
            "+0.72 Hz above 59.1 Hz trip (model)",
            "IDLE · constraint slack (model)",
            "false",
        ))
        for idx, key in enumerate(("r0", "r1", "r2", "r3")):
            self.assertEqual(e12_folio.FOLIO["readouts"][idx]["value"], ref[key])

        h12 = evaluate_e12_euler_solver(1.2, 2.4)
        self.assertEqual((h12["r0"], h12["r1"], h12["alert"]), (
            "59.28 Hz (model value)",
            "1.68 Hz/s (≥ 0.50 model limit)",
            "true",
        ))
        h40 = evaluate_e12_euler_solver(4.0, 2.4)
        self.assertEqual(h40["r1"], "0.504 Hz/s (≥ 0.50 model limit)")
        self.assertEqual(h40["alert"], "true")
        h4032 = evaluate_e12_euler_solver(4.032, 2.4)
        self.assertEqual(h4032["r1"], "0.500 Hz/s (≥ 0.50 model limit)")
        self.assertEqual(h4032["alert"], "true")
        h42 = evaluate_e12_euler_solver(4.2, 2.4, require_rocof_safe=True)
        self.assertEqual((h42["r1"], h42["alert"]), ("0.48 Hz/s (< 0.50 model limit)", "false"))

        # Passing-RoCoF states that still engage the CBF filter at tight alpha_CBF = 0.5 s^-1
        cbf_hi_h42 = evaluate_e12_euler_solver(4.2, 0.5)
        self.assertTrue(cbf_hi_h42["rocof_ok"])
        self.assertTrue(cbf_hi_h42["filter_active"])
        self.assertEqual(cbf_hi_h42["alert"], "true")
        cbf_hi_h44 = evaluate_e12_euler_solver(4.4, 0.5)
        self.assertTrue(cbf_hi_h44["rocof_ok"])
        self.assertTrue(cbf_hi_h44["filter_active"])

        # IEEE-754 tangency points where exact alpha * y0 == R0 and alpha < 1/T_d: barrier never engages
        for h_tan, a_tan in ((2.8, 0.8), (3.2, 0.7), (4.48, 0.5)):
            ana_tan = solve_e12_exact_piecewise_ode(h_tan, a_tan)
            self.assertFalse(ana_tan["barrier_engaged"], f"False tangency engagement at {(h_tan, a_tan)}")
            self.assertEqual(ana_tan["extra_mw_exact"], 0.0, f"Nonzero exact MW at {(h_tan, a_tan)}")

        cbf_24 = evaluate_e12_euler_solver(1.0, 2.4)
        self.assertEqual((cbf_24["r0"], cbf_24["extra_mw"], cbf_24["r3"], cbf_24["alert"]), (
            "59.24 Hz (model value)",
            154,
            "ACTIVE · +154 MW requested (model)",
            "true",
        ))
        cbf_05 = evaluate_e12_euler_solver(1.0, 0.5)
        self.assertEqual((cbf_05["r0"], cbf_05["extra_mw"], cbf_05["r3"], cbf_05["alert"]), (
            "59.71 Hz (model value)",
            932,
            "ACTIVE · +932 MW requested (model)",
            "true",
        ))

        # Fine-step Euler (24,000 steps) converges to exact analytical piecewise ODE to < 5e-5 Hz
        for h_test, a_test in ((4.8, 2.4), (1.2, 2.4), (1.0, 2.4), (1.0, 0.5), (2.2, 1.3)):
            exact = solve_e12_exact_piecewise_ode(h_test, a_test)
            fine = evaluate_e12_euler_solver(h_test, a_test, steps=24000)
            self.assertLess(abs(float(fine["f_nadir_hz"]) - float(exact["f_nadir_hz"])), 5.0e-5)

        # Across all 36 x 46 = 1,656 slider states, 240-step Euler stays within 0.003 Hz of exact ODE
        # and preserves Nagumo forward invariance f_nadir >= 59.1 Hz everywhere.
        for i in range(36):
            h_v = round(1.0 + 0.2 * i, 1)
            for j in range(46):
                a_v = round(0.5 + 0.1 * j, 1)
                eul = evaluate_e12_euler_solver(h_v, a_v)
                ana = solve_e12_exact_piecewise_ode(h_v, a_v)
                self.assertGreaterEqual(float(eul["f_nadir_hz"]), F_TRIP_HZ)
                self.assertGreaterEqual(float(ana["f_nadir_hz"]), F_TRIP_HZ)
                self.assertLessEqual(abs(float(eul["f_nadir_hz"]) - float(ana["f_nadir_hz"])), 0.003 + 1e-12)
                self.assertLess(abs(int(eul["extra_mw"]) - float(ana["extra_mw_exact"])), 6.0)

    def test_built_html_skill_frontmatter_scite_and_contraction_bounds(self) -> None:
        self.assertEqual(e12_folio.FOLIO["primary_kernel"], "tools/folios/engineering/e12.py")
        self.assertEqual(e12_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(e12_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(e12_folio.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(e12_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertNotIn("spec_plate", e12_folio.FOLIO)
        self.assertLessEqual(len(e12_folio.PLATE_CAPTION["alt"]), 125)
        self.assertIn("uncalibrated", e12_folio.META_3D[1].lower())

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_txt, re.S)
        self.assertIsNotNone(fm_match, "Missing YAML frontmatter in SKILL.md")
        for line in (fm_match.group(1) if fm_match else "").splitlines():
            _key, sep, rest = line.partition(": ")
            self.assertEqual(sep, ": ", f"Malformed frontmatter line: {line}")
            self.assertNotIn(": ", rest, f"Unquoted nested colon in SKILL.md frontmatter: {line}")
            self.assertNotIn("<", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
            self.assertNotIn(">", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
        self.assertIn("not a power-grid, inverter, or protection-relay design method", skill_txt.lower())
        self.assertIn("none of its assumed model numbers", skill_txt.lower())
        self.assertIn("K = f_0 * Delta_P / (2 * S_base) = 2.016 Hz", skill_txt)
        self.assertIn("RoCoF_0 = K / H_virt", skill_txt)

        cache_data = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        dorfler_scite = cache_data.get("scite:10.1073/pnas.1212134110")
        self.assertIsNotNone(dorfler_scite, "Missing scite:10.1073/pnas.1212134110 in folio-citations.cache.json")
        self.assertEqual(dorfler_scite["citing_publications"], 1043)
        self.assertEqual(dorfler_scite["contrasting"], 5)

        tf_str = e12_folio.LONGFORM_DATA["distill_diagram"]["threshold_fail"]
        self.assertIn("≥ 0.50 Hz/s", tf_str)
        self.assertNotIn("exceeds 0.50 Hz/s", tf_str)
        self.assertNotIn("low inertia activates", tf_str.lower())

        ref = evaluate_e12_euler_solver(4.8, 2.4)
        expected_readouts = (ref["r0"], ref["r1"], ref["r2"], ref["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            raw_bytes = page.read_bytes()
            txt = raw_bytes.decode("utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(tok.replace("<", "&lt;").replace(">", "&gt;"), scope, page.name)
            self.assertIn(f'<span id="tp-eng-phi-val">{ref["phi_label"]}</span>', txt)
            self.assertIn(f'<span id="tp-eng-radius-val">{ref["rad_label"]}</span>', txt)
            self.assertIn(f'<span id="tp-inline-phi" class="tp-scrub">{ref["inline_phi"]}</span>', txt)
            self.assertEqual(txt.count('data-custom-curve="1"'), 2)
            self.assertIn(f'd="{ref["curve_d"]}"', txt)
            self.assertIn('id="tp-e12-svg-title"', txt)
            self.assertNotRegex(txt, r'href="https://(?:doi\.org|scite\.ai/reports)/[^"]*[\]\[\s,;:]"')
            self.assertNotIn("qss_a_00146]", txt)

            main_match = re.search(r"<main\b[^>]*>(.*?)</main>", txt, re.S)
            self.assertIsNotNone(main_match, f"Missing <main> element in {page}")
            main_txt = main_match.group(1) if main_match else txt
            self.assertNotIn("continuum_verify.py", main_txt)
            self.assertNotIn("design study", main_txt.lower())
            self.assertNotRegex(main_txt, r"(?i)\b(?:modelled|neighbours|labelled)\b")

            p_words = _count_visible_p_words(page)
            declared_wc = int(e12_folio.FOLIO["word_count"].split()[0].replace(",", ""))
            if lang == "en":
                self.assertLessEqual(abs(p_words - declared_wc), 80, f"word_count {declared_wc} drifted from {p_words}")
            else:
                self.assertLessEqual(p_words, declared_wc + 750, f"ES word_count {p_words} exceeded +750 expansion over {declared_wc}")
            self.assertGreaterEqual(p_words, 4200, f"{page.name} fell below 4,200 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLess(p_words, 5500, f"improve mode must shorten EN <p> words (< 5500, got {p_words})")
                self.assertLess(len(raw_bytes), 225600, f"improve mode must shorten EN bytes (< 225600, got {len(raw_bytes)})")  # +MathML Core (#229) + Law 25 JSON/hooks (#254) + ES.15 drawer + Law 24 playground + Atlas/ES.18/C.01/E.18/A.19/ES.21/ES.22/ES.23/ES.24 contents
                self.assertIn("not a power-grid, inverter, or protection-relay design method", txt.lower())
                self.assertIn("none of its assumed model numbers may be used on a real power system or structure", txt.lower())
                self.assertIn("3,626 citing publications", txt.lower())
                self.assertIn("1,043 citing publications", txt.lower())
            else:
                self.assertLess(p_words, 5494, f"improve mode must shorten ES-MX <p> words (< 5494, got {p_words})")
                self.assertLess(len(raw_bytes), 230800, f"improve mode must shorten ES-MX bytes (< 230800, got {len(raw_bytes)})")  # +MathML Core (#229) + Law 25 JSON/hooks (#254) + ES.15 drawer + Law 24 playground + Atlas/ES.18/C.01/E.18/A.19/ES.21/ES.22/ES.23 contents
                self.assertIn("no un método de diseño eléctrico, de inversores ni de relevadores", txt.lower())
                self.assertIn("ninguno de sus números puede usarse en una red o estructura real", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"h_virt_s must be a finite real number"):
            evaluate_e12_euler_solver(h_virt_s=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"h_virt_s must be finite"):
            evaluate_e12_euler_solver(h_virt_s=math.nan)
        with self.assertRaisesRegex(ValueError, r"alpha_cbf_s_inv must be finite"):
            evaluate_e12_euler_solver(alpha_cbf_s_inv=math.inf)
        with self.assertRaisesRegex(ValueError, r"h_virt_s must lie inside \[1.0, 8.0\]"):
            evaluate_e12_euler_solver(h_virt_s=0.8)
        with self.assertRaisesRegex(ValueError, r"h_virt_s must lie inside \[1.0, 8.0\]"):
            evaluate_e12_euler_solver(h_virt_s=8.5)
        with self.assertRaisesRegex(ValueError, r"alpha_cbf_s_inv must lie inside \[0.5, 5.0\]"):
            evaluate_e12_euler_solver(alpha_cbf_s_inv=0.2)
        with self.assertRaisesRegex(ValueError, r"steps must be a positive integer"):
            evaluate_e12_euler_solver(steps=0)
        with self.assertRaisesRegex(ValueError, r"Initial RoCoF limit exceeded: 0\.504 Hz/s >= 0\.50 Hz/s"):
            evaluate_e12_euler_solver(h_virt_s=4.0, alpha_cbf_s_inv=2.4, require_rocof_safe=True)
        with self.assertRaisesRegex(ValueError, r"h_virt_s must be strictly positive"):
            solve_e12_exact_piecewise_ode(h_virt_s=0.0)
        with self.assertRaisesRegex(ValueError, r"s_base_gw must be strictly positive"):
            solve_e12_exact_piecewise_ode(s_base_gw=-10.0)
        with self.assertRaisesRegex(ValueError, r"f0_hz .* must exceed f_trip_hz"):
            solve_e12_exact_piecewise_ode(f0_hz=59.0, f_trip_hz=59.1)

    def test_browser_solvers_mjs_matches_python_reference_across_full_1656_grid_and_clamps(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (round(1.0 + 0.2 * i, 1), round(0.5 + 0.1 * j, 1))
            for i in range(36)
            for j in range(46)
        ]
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
const badge = new El('tp-live-badge');
badge.attrs['data-svg-live-telemetry'] = 'true';
const nodes = {{
  'tp-eng-phi': new El('tp-eng-phi', '4.8'),
  'tp-eng-radius': new El('tp-eng-radius', '2.4'),
  'tp-eng-phi-val': new El('tp-eng-phi-val'),
  'tp-eng-radius-val': new El('tp-eng-radius-val'),
  'tp-inline-phi': new El('tp-inline-phi'),
  'tp-readout-kappa': new El('tp-readout-kappa'),
  'tp-readout-deff': new El('tp-readout-deff'),
  'tp-readout-eng-r2': new El('tp-readout-eng-r2'),
  'tp-readout-perc-box': new El('tp-readout-perc-box'),
  'tp-readout-perc': new El('tp-readout-perc'),
  'tp-e12-freq-curve': new El('tp-e12-freq-curve'),
  'tp-e12-nadir-text': new El('tp-e12-nadir-text'),
  'tp-e12-status-text': new El('tp-e12-status-text'),
}};
globalThis.window = {{ location: {{ pathname: '/engineering/e12/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e12' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'e12' }} : (sel.includes('tp-plate-live-badge') ? badge : null)),
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  phi_label: nodes['tp-eng-phi-val'].textContent,
  rad_label: nodes['tp-eng-radius-val'].textContent,
  inline_phi: nodes['tp-inline-phi'].textContent,
  r0: nodes['tp-readout-kappa'].textContent,
  r1: nodes['tp-readout-deff'].textContent,
  r2: nodes['tp-readout-eng-r2'].textContent,
  r3: nodes['tp-readout-perc'].textContent,
  alert: nodes['tp-readout-perc-box'].getAttribute('data-alert'),
  curve_d: nodes['tp-e12-freq-curve'].getAttribute('d'),
  svg_nadir: nodes['tp-e12-nadir-text'].textContent,
  svg_status: nodes['tp-e12-status-text'].textContent,
  live_badge: badge.textContent,
  has_s0_listener: typeof nodes['tp-eng-phi'].listeners['input'] === 'function',
  has_s1_listener: typeof nodes['tp-eng-radius'].listeners['input'] === 'function',
}});
const boot = snap();
const runCase = (v0, v1, useS1 = false) => {{
  nodes['tp-eng-phi'].value = String(v0);
  nodes['tp-eng-radius'].value = String(v1);
  if (useS1) nodes['tp-eng-radius'].listeners['input']();
  else nodes['tp-eng-phi'].listeners['input']();
  return snap();
}};
const grid = {json.dumps(grid_cases)}.map(([h, a], idx) => runCase(h, a, idx % 2 === 1));
const clamps = {{
  nan_both: runCase('not-a-number', 'bad'),
  below_min: runCase(0.0, -2.0),
  above_max: runCase(99.0, 42.0, true),
  exact_cutoff: runCase(4.032, 2.4),
}};
console.log(JSON.stringify({{ boot, grid, clamps }}));
"""
        proc = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Node harness failed:\n{proc.stderr}")
        payload = json.loads(proc.stdout.strip().splitlines()[-1])

        boot = payload["boot"]
        self.assertTrue(boot["has_s0_listener"])
        self.assertTrue(boot["has_s1_listener"])
        ref_boot = evaluate_e12_euler_solver(4.8, 2.4)
        for k in ("phi_label", "rad_label", "inline_phi", "r0", "r1", "r2", "r3", "alert", "curve_d", "svg_nadir", "svg_status", "live_badge"):
            self.assertEqual(boot[k], ref_boot[k], f"Boot hydration mismatch on {k}")

        # Verify clamping edge cases never fall back to E.01 porosity defaults (0.72, 12.0)
        for k in ("phi_label", "rad_label", "r0", "r1", "r2", "r3", "alert"):
            self.assertEqual(payload["clamps"]["nan_both"][k], ref_boot[k], f"NaN fallback mismatch on {k}")
        ref_min = evaluate_e12_euler_solver(1.0, 0.5)
        ref_max = evaluate_e12_euler_solver(8.0, 5.0)
        for k in ("phi_label", "rad_label", "r0", "r1", "r2", "r3", "alert"):
            self.assertEqual(payload["clamps"]["below_min"][k], ref_min[k], f"Lower-clamp mismatch on {k}")
            self.assertEqual(payload["clamps"]["above_max"][k], ref_max[k], f"Upper-clamp mismatch on {k}")
        ref_4032 = evaluate_e12_euler_solver(4.032, 2.4)
        self.assertEqual(payload["clamps"]["exact_cutoff"]["r1"], ref_4032["r1"])

        # Full 36 x 46 = 1,656 state parity check
        self.assertEqual(len(payload["grid"]), len(grid_cases))
        for (h_v, a_v), js_out in zip(grid_cases, payload["grid"]):
            py_out = evaluate_e12_euler_solver(h_v, a_v)
            for k in ("phi_label", "rad_label", "inline_phi", "r0", "r1", "r2", "r3", "alert", "curve_d", "svg_nadir", "svg_status", "live_badge"):
                self.assertEqual(js_out[k], py_out[k], f"Grid mismatch at H={h_v}, alpha={a_v}, key={k}")


if __name__ == "__main__":
    unittest.main()
