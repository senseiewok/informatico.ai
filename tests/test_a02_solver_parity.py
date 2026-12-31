#!/usr/bin/env python3
"""Parity, cyclic-matrix equilibrium, verifier CLI, playground, and bilingual JS solver tests for Folio A.02."""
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

from folios.architecture import a02 as a02_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a02" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a02" / "index.html", "es"),
)
VERIFIER_PATH = ROOT / "skills" / "architecture" / "a02" / "verify_a02_reciprocal_nexorade.py"
SKILL_MD = ROOT / "skills" / "architecture" / "a02" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ARCH_PATH = ROOT / "src" / "modules" / "playgrounds-architecture.mjs"

_spec = importlib.util.spec_from_file_location("verify_a02_reciprocal_nexorade", VERIFIER_PATH)
assert _spec is not None and _spec.loader is not None
vmod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vmod)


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
    def test_verifier_cli_passes_and_planted_defect_fails_under_opt(self) -> None:
        self.assertTrue(VERIFIER_PATH.is_file(), f"Missing verifier script: {VERIFIER_PATH}")
        res_ok = subprocess.run(
            [sys.executable, str(VERIFIER_PATH)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)
        payload_ok = json.loads(res_ok.stdout)
        self.assertEqual(payload_ok["status"], "PASS")
        self.assertEqual(payload_ok["folio_id"], "A.02")
        self.assertEqual(payload_ok["failures"], [])

        res_bad = subprocess.run(
            [sys.executable, "-O", str(VERIFIER_PATH), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertNotEqual(res_bad.returncode, 0, "Planted defect must fail under python -O")
        payload_bad = json.loads(res_bad.stdout)
        self.assertEqual(payload_bad["status"], "FAIL")
        self.assertTrue(payload_bad["failures"])

    def test_solvers_and_playground_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "a02") {', js_src)
        self.assertIn("const utilRoundedStr = util.toFixed(3);", js_src)
        self.assertIn("const within = Number(utilRoundedStr) <= 1.0;", js_src)
        self.assertIn('syncSvgStageTelemetry("a02", `M_lap: ${r1Txt}`);', js_src)
        self.assertIn('active === "a02" || active === "a03"', js_src)
        self.assertIn('archSpanInput.addEventListener("input", updateArch);', js_src)
        self.assertIn('archLoadInput.addEventListener("input", updateArch);', js_src)
        self.assertRegex(js_src, r'initArchSlug\s*===\s*"a02"')

        self.assertTrue(PLAYGROUNDS_ARCH_PATH.is_file(), f"Missing {PLAYGROUNDS_ARCH_PATH}")
        pg_src = PLAYGROUNDS_ARCH_PATH.read_text(encoding="utf-8")
        self.assertIn("const totalBeams = 2 * N;", pg_src)
        self.assertIn("0.26 + 0.22 * leverFactor", pg_src)
        self.assertIn("NO ACTIVE ROOF RING", pg_src)
        self.assertIn("unsupported[prev] = true;", pg_src)
        self.assertIn("Effective Arm:", pg_src)
        self.assertNotIn("Notch Lever Arm: ${leverFactor.toFixed(3)} L", pg_src)

        pg_intact = vmod.evaluate_a02_playground(0.30, ())
        pg_ref025 = vmod.evaluate_a02_playground(0.25, ())
        pg_inner = vmod.evaluate_a02_playground(0.30, (8,))
        pg_outer = vmod.evaluate_a02_playground(0.30, (0,))
        pg_empty = vmod.evaluate_a02_playground(0.30, tuple(range(16)))
        pg_broken_outer = vmod.evaluate_a02_playground(0.15, (1, 8, 9, 10, 11, 12, 13, 14, 15))
        self.assertLessEqual(pg_intact["max_util"], 0.72)
        self.assertTrue(pg_intact["equilibrium"])
        self.assertAlmostEqual(pg_ref025["max_util"], 0.6427, places=3)
        self.assertGreater(pg_inner["max_util"], 0.72)
        self.assertLessEqual(pg_inner["max_util"], 1.0)
        self.assertTrue(pg_inner["equilibrium"])
        self.assertTrue(pg_outer["unsupported"][8])
        self.assertTrue(pg_outer["unsupported"][7])
        self.assertGreater(pg_outer["max_util"], 1.0)
        self.assertFalse(pg_outer["equilibrium"])
        self.assertEqual(pg_empty["active_count"], 0)
        self.assertFalse(pg_empty["equilibrium"])
        self.assertTrue(pg_broken_outer["unsupported"][0])
        self.assertGreater(pg_broken_outer["max_util"], 1.0)
        self.assertFalse(pg_broken_outer["equilibrium"])

    def test_pinwheel_statics_cyclic_matrix_thresholds_and_built_html_boundaries(self) -> None:
        self.assertEqual(a02_folio.FOLIO["primary_kernel"], "skills/architecture/a02/verify_a02_reciprocal_nexorade.py")
        self.assertEqual(a02_folio.FOLIO["kernel_verdict"], "Checked against stdlib reciprocal-nexorade script")
        self.assertEqual(a02_folio.FOLIO["kernel_verdict_es"], "Comprobado con el script stdlib de nexorade recíproca")
        self.assertEqual(a02_folio.FOLIO["current_edition"], "REV 1.3")
        self.assertEqual(a02_folio.FOLIO["date_published"], "2026-10-25")
        self.assertEqual(a02_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(a02_folio.FOLIO["reading_time"], "8 MIN READ")
        self.assertEqual(a02_folio.LONGFORM_DATA["reading_time"], "8 MIN READ")

        base = vmod.evaluate_pin_contact_lap_beam(0.25, 18.4, 1.493)
        self.assertEqual(base["arm_a_q"], Fraction(1493, 4000))
        self.assertEqual(base["m_lap_q"], Fraction(103017, 20000))
        self.assertEqual(base["arm_a_m"], 0.373)
        self.assertEqual(base["m_lap_kn_m"], 5.15)
        self.assertEqual(base["vertical_residual_q"], 0)
        self.assertEqual(base["moment_outer_residual_q"], 0)
        self.assertEqual(base["moment_consistency_q"], 0)

        loop4 = vmod.solve_cyclic_pinwheel_matrix(valence_n=4, lam=0.25, nodal_tip_loads_kn=None, length_m=1.493)
        self.assertTrue(loop4["gauss_matches_closed_form"])
        self.assertEqual(loop4["det_gauss_q"], Fraction(255, 256))
        self.assertEqual(loop4["v_lap_q"], [Fraction(92, 5)] * 4)
        self.assertEqual(loop4["max_beam_fy_residual_q"], 0)
        self.assertEqual(loop4["max_beam_moment_residual_q"], 0)
        self.assertEqual(loop4["global_vertical_residual_q"], 0)

        asym4 = vmod.solve_cyclic_pinwheel_matrix(valence_n=4, lam=0.25, nodal_tip_loads_kn=(13.8, 0.0, 0.0, 0.0))
        self.assertTrue(asym4["gauss_matches_closed_form"])
        self.assertEqual(asym4["max_beam_fy_residual_q"], 0)
        self.assertEqual(asym4["max_beam_moment_residual_q"], 0)
        self.assertEqual(asym4["global_vertical_residual_q"], 0)
        self.assertEqual(asym4["v_lap_q"][1] / asym4["v_lap_q"][0], Fraction(1, 4))
        self.assertEqual(asym4["v_lap_q"][2] / asym4["v_lap_q"][0], Fraction(1, 16))
        self.assertEqual(asym4["v_lap_q"][3] / asym4["v_lap_q"][0], Fraction(1, 64))

        sweep_lo = vmod.evaluate_a02_browser_slider(0.15, 18.4, "en")
        sweep_hi = vmod.evaluate_a02_browser_slider(0.45, 18.4, "en")
        grid_min = vmod.evaluate_a02_browser_slider(0.15, 8.0, "en")
        grid_max = vmod.evaluate_a02_browser_slider(0.45, 32.0, "en")
        just_safe = vmod.evaluate_a02_browser_slider(0.25, 28.4, "en")
        just_alert = vmod.evaluate_a02_browser_slider(0.25, 28.8, "en")
        just_alert_es = vmod.evaluate_a02_browser_slider(0.25, 28.8, "es-MX")
        edge_043_220 = vmod.evaluate_a02_browser_slider(0.43, 22.0, "en")
        zero_shear = vmod.evaluate_a02_browser_slider(0.25, 0.0, "en")
        clamp_low_lam = vmod.evaluate_a02_browser_slider(0.0, 18.4, "en")

        self.assertEqual(sweep_lo["r1"], "3.50 kN·m")
        self.assertEqual(sweep_hi["r1"], "6.80 kN·m")
        self.assertEqual(grid_min["r1"], "1.52 kN·m")
        self.assertEqual(grid_max["r1"], "11.82 kN·m")
        self.assertEqual(just_safe["r2"], "0.988 ≤ 1.000 (illustrative)")
        self.assertEqual(just_safe["alert"], "false")
        self.assertEqual(just_alert["r2"], "1.002 > 1.000 (illustrative)")
        self.assertEqual(just_alert["r3"], "SURROGATE > 1.000 (ILLUSTRATIVE MODEL)")
        self.assertEqual(just_alert_es["r2"], "1.002 > 1.000 (ilustrativo)")
        self.assertEqual(just_alert_es["r3"], "SUSTITUTO > 1.000 (MODELO ILUSTRATIVO)")
        self.assertEqual(just_alert["alert"], "true")
        self.assertGreater(edge_043_220["util_unrounded"], 1.0)
        self.assertEqual(edge_043_220["r2"], "1.000 ≤ 1.000 (illustrative)")
        self.assertEqual(edge_043_220["r3"], "SF = 2.39 (illustrative)")
        self.assertEqual(zero_shear["r1"], "0.00 kN·m")
        self.assertEqual(zero_shear["r3"], "SF = 23.94 (illustrative)")
        self.assertEqual(clamp_low_lam["lam_label"], "λ = 0.15")
        self.assertEqual(clamp_low_lam["r1"], "3.50 kN·m")

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a structural design method", skill_txt.lower())
        self.assertIn("none of its numbers may be used on a real structure", skill_txt.lower())
        self.assertIn("28.75 kn", skill_txt.lower())
        self.assertIn("verify_a02_reciprocal_nexorade.py", skill_txt)

        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            ref_slider = vmod.evaluate_a02_browser_slider(0.25, 18.4, "es-MX" if lang == "es" else "en")
            expected_readouts = (ref_slider["r0"], ref_slider["r1"], ref_slider["r2"], ref_slider["r3"])
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(str(tok), scope, page.name)
            self.assertNotIn("tectonic_verify.py", txt)
            self.assertNotIn("1.00 > 1.00", txt)
            self.assertNotIn("1.000 > 1.000", txt)
            self.assertNotIn("(M_lap = 5.15 kN·m)", txt)
            self.assertNotIn("Addendum (2026-12-31)", txt)
            self.assertNotIn("Model: 1,280 kN (SF 3.74)", txt)
            self.assertIn("Ref (λ = 0.25): 5.15 kN·m", txt)
            self.assertNotIn("a medio tramo", txt.lower())
            self.assertNotIn("assumed span l = 1.493", txt.lower())
            self.assertNotIn("notch shear above capacity", txt.lower())
            self.assertIn("villard de honnecourt", txt.lower())
            self.assertIn("verify_a02_reciprocal_nexorade.py", txt)
            self.assertIsNone(re.search(r"\boften\b", txt, re.I), f"Unsourced 'often' in {page}")
            self.assertIsNone(re.search(r"\bsuelen\b", txt, re.I), f"Unsourced 'suelen' in {page}")

            p_words = _count_visible_p_words(page)
            rx_paras = re.findall(r"<p[^>]*>(.*?)</p>", txt, re.S)
            rx_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in rx_paras)
            self.assertGreaterEqual(p_words, 1900, f"{page.name} fell below 1,900 HTMLParser <p> words ({p_words})")
            self.assertGreaterEqual(rx_words, 2700, f"{page.name} fell below 2,700 monograph <p> words ({rx_words})")
            self.assertGreaterEqual(len(rx_paras), 52, f"{page.name} fell below 52 <p> paragraphs ({len(rx_paras)})")
            if lang == "en":
                self.assertLess(p_words, 2189, f"improve mode must shorten EN HTMLParser <p> words (< 2189, got {p_words})")
                self.assertLess(rx_words, 3043, f"improve mode must shorten EN monograph <p> words (< 3043, got {rx_words})")
                self.assertIn("not a structural design method", txt.lower())
                self.assertIn("none of its numbers may be used on a real structure", txt.lower())
                self.assertIn("assumed member length l = 1.493 m", txt.lower())
                self.assertIn("28.75 kn", txt.lower())
                self.assertIn("1.52 to 11.82 kn·m", txt.lower())
            else:
                self.assertLess(p_words, 2014, f"improve mode must shorten ES-MX HTMLParser <p> words (< 2014, got {p_words})")
                self.assertLess(rx_words, 2867, f"improve mode must shorten ES-MX monograph <p> words (< 2867, got {rx_words})")
                self.assertIn("no un método de diseño estructural", txt.lower())
                self.assertIn("en un punto intermedio de la siguiente", txt.lower())
                self.assertIn("ninguna cifra", txt.lower())
                self.assertIn("28.75 kn", txt.lower())
                self.assertIn("nota a.02-a", txt.lower())
                self.assertIn("nota a.02-b", txt.lower())
                self.assertNotIn("Gelez, Aubry, and Vaudeville", txt)
                self.assertNotIn("Jockwer, Steiger, and Frangi", txt)
                self.assertNotIn("Dietsch and Brandner", txt)

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"lam must be a finite real number"):
            vmod.evaluate_pin_contact_lap_beam(lam=False)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"lam must lie strictly inside \(0, 1\)"):
            vmod.evaluate_pin_contact_lap_beam(lam=1.0)
        with self.assertRaisesRegex(ValueError, r"lam must lie strictly inside \(0, 1\)"):
            vmod.evaluate_pin_contact_lap_beam(lam=0.0)
        with self.assertRaisesRegex(ValueError, r"v_lap_kn must be strictly positive"):
            vmod.evaluate_pin_contact_lap_beam(v_lap_kn=0.0)
        with self.assertRaisesRegex(ValueError, r"length_m must be finite"):
            vmod.evaluate_pin_contact_lap_beam(length_m=math.nan)
        with self.assertRaisesRegex(ValueError, r"valence_n must be >= 3"):
            vmod.solve_cyclic_pinwheel_matrix(valence_n=2)
        with self.assertRaisesRegex(ValueError, r"lam must be non-negative"):
            vmod.evaluate_a02_browser_slider(lam=-0.1, v_lap_kn=18.4)
        with self.assertRaisesRegex(ValueError, r"v_lap_kn must be non-negative"):
            vmod.evaluate_a02_browser_slider(lam=0.25, v_lap_kn=-1.0)
        with self.assertRaisesRegex(ValueError, r"beam_index must be < 16"):
            vmod.evaluate_a02_playground(0.30, (16,))

    def test_browser_solvers_mjs_matches_python_across_full_bilingual_grid(self) -> None:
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
  constructor(id, val = '', initialAttrs = {{}}) {{
    this.id = id;
    this.value = String(val);
    this.step = '0.01';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{ ...initialAttrs }};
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
  'tp-inline-rise': new El('tp-inline-rise', '', {{ role: 'slider' }}),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
  'tp-a02-moment-bar': new El('tp-a02-moment-bar'),
  'tp-a02-moment-lbl': new El('tp-a02-moment-lbl'),
  'tp-a02-pinwheel-lbl': new El('tp-a02-pinwheel-lbl'),
}};
const liveBadge = new El('tp-live-badge', '', {{ 'data-svg-live-telemetry': 'true' }});
let activeLang = 'en';
const winListeners = {{}};
globalThis.window = {{
  location: {{ pathname: '/architecture/a02/' }},
  addEventListener(ev, fn) {{ winListeners[ev] = fn; }},
  removeEventListener(ev, fn) {{ if (winListeners[ev] === fn) delete winListeners[ev]; }},
}};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? activeLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a02' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a02' }};
    if (sel === '.tp-plate-live-badge[data-svg-live-telemetry]') return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const initSnapshot = {{
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  barH: nodes['tp-a02-moment-bar'].getAttribute('height'),
  badge: liveBadge.textContent,
}};
// Verify live tp-lang-change refreshes readouts & clobbered SVG labels without touching sliders
nodes['tp-arch-rise'].value = '0.35';
nodes['tp-arch-load'].value = '28.8';
nodes['tp-arch-rise'].listeners['input']();
activeLang = 'es-MX';
nodes['tp-a02-moment-lbl'].textContent = 'M_lap: 5.15 kN·m';
nodes['tp-a02-pinwheel-lbl'].textContent = 'Molinete de 4 vigas (λ = 0.25 · V_lap = 18.4 kN)';
if (winListeners['tp-lang-change']) winListeners['tp-lang-change']();
const langSwitchSnapshot = {{
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  aria: nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
  momLbl: nodes['tp-a02-moment-lbl'].textContent,
  pinLbl: nodes['tp-a02-pinwheel-lbl'].textContent,
}};
// Verify continuous finite negative clamping in DOM
nodes['tp-arch-rise'].value = '-0.05';
nodes['tp-arch-load'].value = '-1.0';
activeLang = 'en';
nodes['tp-arch-rise'].listeners['input']();
const negClampSnapshot = {{
  lamLabel: nodes['tp-arch-rise-val'].textContent,
  vlapLabel: nodes['tp-arch-load-val'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
}};
const cases = {json.dumps(grid_cases)};
const resultsEn = {{}};
const resultsEs = {{}};
for (const langTag of ['en', 'es-MX']) {{
  activeLang = langTag;
  const bucket = langTag === 'en' ? resultsEn : resultsEs;
  for (let idx = 0; idx < cases.length; idx++) {{
    const [lam, vlap] = cases[idx];
    nodes['tp-arch-rise'].value = String(lam);
    nodes['tp-arch-load'].value = String(vlap);
    if (idx % 2 === 0) nodes['tp-arch-rise'].listeners['input']();
    else nodes['tp-arch-load'].listeners['input']();
    bucket[`${{lam}}_${{vlap}}`] = [
      nodes['tp-arch-rise-val'].textContent,
      nodes['tp-arch-load-val'].textContent,
      nodes['tp-inline-rise'].textContent,
      nodes['tp-inline-rise'].getAttribute('aria-valuenow'),
      nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
      nodes['tp-readout-thrust'].textContent,
      nodes['tp-readout-kern'].textContent,
      nodes['tp-readout-arch-r2'].textContent,
      nodes['tp-readout-arch-status'].textContent,
      nodes['tp-readout-arch-box'].getAttribute('data-alert'),
    ];
  }}
}}
console.log(JSON.stringify({{ init: initSnapshot, langSwitch: langSwitchSnapshot, negClamp: negClampSnapshot, gridCount: cases.length, en: resultsEn, es: resultsEs }}));
"""
        res = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        js_map = json.loads(res.stdout)

        folio_ro = [r["value"] for r in a02_folio.FOLIO["readouts"]]
        init_js = js_map["init"]
        self.assertEqual([init_js["r0"], init_js["r1"], init_js["r2"], init_js["r3"]], folio_ro)
        self.assertEqual(init_js["alert"], "false")
        self.assertEqual(init_js["barH"], "45")
        self.assertEqual(init_js["badge"], "[LIVE A02] M_lap: 5.15 kN·m")
        sw_es = vmod.evaluate_a02_browser_slider(0.35, 28.8, "es-MX")
        self.assertEqual(js_map["langSwitch"]["r2"], sw_es["r2"])
        self.assertEqual(js_map["langSwitch"]["r3"], sw_es["r3"])
        self.assertEqual(js_map["langSwitch"]["aria"], sw_es["aria_valuetext"])
        self.assertEqual(js_map["langSwitch"]["momLbl"], f"M_lap: {sw_es['r1']}")
        self.assertEqual(js_map["langSwitch"]["pinLbl"], "Molinete de 4 vigas (λ = 0.35 · V_lap = 28.8 kN)")
        self.assertEqual(js_map["negClamp"]["lamLabel"], "λ = 0.15")
        self.assertEqual(js_map["negClamp"]["vlapLabel"], "0.0 kN")
        self.assertEqual(js_map["negClamp"]["r1"], "0.00 kN·m")
        self.assertEqual(js_map["gridCount"], 1893)

        for lang_tag, bucket_key in (("en", "en"), ("es-MX", "es")):
            results = js_map[bucket_key]
            for lam_val, v_val in grid_cases:
                py_ev = vmod.evaluate_a02_browser_slider(lam_val, v_val, lang_tag)
                key_l = int(lam_val) if float(lam_val).is_integer() else lam_val
                key_v = int(v_val) if float(v_val).is_integer() else v_val
                got = results[f"{key_l}_{key_v}"]
                expected = [
                    py_ev["lam_label"],
                    py_ev["vlap_label"],
                    py_ev["inline_lam"],
                    py_ev["aria_valuenow"],
                    py_ev["aria_valuetext"],
                    py_ev["r0"],
                    py_ev["r1"],
                    py_ev["r2"],
                    py_ev["r3"],
                    py_ev["alert"],
                ]
                self.assertEqual(got, expected, f"JS/Python mismatch at ({lam_val}, {v_val}, {lang_tag})")


if __name__ == "__main__":
    unittest.main()
