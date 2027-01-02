#!/usr/bin/env python3
"""Solver parity, 3-strut Snelson prism matrix algebra, sky-cooling arithmetic, planted-defect, and grounding tests for Folio A.12."""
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

from folios.architecture import a12  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402

VERIFIER = ROOT / "skills" / "architecture" / "a12" / "verify_a12_tensegrity_skycooling.py"
SKILL_MD = ROOT / "skills" / "architecture" / "a12" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_a12_tensegrity_skycooling.py.txt"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ARCH_JS = ROOT / "src" / "modules" / "playgrounds-architecture.mjs"
EN_HTML = ROOT / "src" / "architecture" / "a12" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "architecture" / "a12" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_a12_tensegrity_skycooling", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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


class _ParagraphWordCounter(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_p = 0
        self._skip = 0
        self.clean_p_texts: list[str] = []
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in ("script", "style", "svg"):
            self._skip += 1
        if t == "p":
            self._in_p += 1
            if self._in_p == 1:
                self._buf = [" "]
        elif self._in_p > 0 and self._skip == 0:
            self._buf.append(" ")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in ("script", "style", "svg") and self._skip > 0:
            self._skip -= 1
        if t == "p" and self._in_p > 0:
            self._in_p -= 1
            if self._in_p == 0:
                txt = " ".join("".join(self._buf).split())
                self._buf = []
                if txt:
                    self.clean_p_texts.append(txt)
        elif self._in_p > 0 and self._skip == 0:
            self._buf.append(" ")

    def handle_data(self, data: str) -> None:
        if self._in_p > 0 and self._skip == 0:
            self._buf.append(data)


def _count_p_words(html_text: str) -> tuple[int, int]:
    counter = _ParagraphWordCounter()
    counter.feed(html_text)
    words = sum(len(p.split()) for p in counter.clean_p_texts)
    return words, len(counter.clean_p_texts)


class A12SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = _load_verifier()

    def test_matrix_vs_closed_form_across_geometries_and_prestress(self) -> None:
        cases = [
            (185.0, 3.0, 4.0),
            (40.0, 3.0, 4.0),
            (320.0, 3.0, 4.0),
            (100.0, 2.0, 2.5),
            (50.0, 1.0, 1.5),
        ]
        for t0, r_m, h_m in cases:
            with self.subTest(t0=t0, R=r_m, H=h_m):
                mat = self.mod.solve_3strut_prism_matrix(t0_kn=t0, radius_m=r_m, height_m=h_m)
                cf = self.mod.evaluate_3strut_prism_closed_form(t0_kn=t0, radius_m=r_m, height_m=h_m)
                self.assertEqual(mat["calladine_lhs"], 0)
                self.assertEqual(mat["rank_a"], 11)
                self.assertEqual(mat["s"], 1)
                self.assertEqual(mat["m"], 1)
                self.assertGreater(mat["min_strut_clearance_m"], 0.3 * r_m)
                self.assertLess(mat["equilibrium_residual_kn"], 1e-11)
                self.assertLess(mat["mechanism_residual"], 1e-12)
                self.assertAlmostEqual(mat["q_s_over_q_v"], -1.0, places=12)
                self.assertAlmostEqual(mat["q_h_over_q_v"], 1.0 / math.sqrt(3.0), places=12)
                self.assertAlmostEqual(mat["t_strut_kn"], cf["t_strut_kn"], places=10)
                self.assertAlmostEqual(mat["t_ring_kn"], cf["t_ring_kn"], places=10)
                self.assertAlmostEqual(mat["k_mech_free_kn_m"], cf["k_mech_free_kn_m"], places=10)
                self.assertAlmostEqual(mat["k_mech_pinned_kn_m"], 0.5 * cf["k_mech_free_kn_m"], places=10)

    def test_sky_cooling_rational_arithmetic_and_crossover(self) -> None:
        ref = self.mod.evaluate_sky_cooling_exact(Fraction(24, 25))
        self.assertEqual(ref["q_solar_abs_w_m2"], Fraction(30, 1))
        self.assertEqual(ref["q_sky_net_w_m2"], Fraction(642, 5))
        self.assertEqual(ref["q_net_w_m2"], Fraction(492, 5))
        self.assertEqual(ref["delta_t_eq_c"], Fraction(-328, 63))
        self.assertEqual(ref["eps_crossover"], Fraction(24, 107))

        low = self.mod.evaluate_sky_cooling_exact(Fraction(1, 5))
        self.assertEqual(low["q_net_w_m2"], Fraction(-13, 4))
        self.assertGreater(low["delta_t_eq_c"], 0)

    def test_negative_controls_and_input_validation(self) -> None:
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            self.mod.build_3strut_prism(radius_m=0.0, height_m=4.0)
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            self.mod.build_3strut_prism(radius_m=3.0, height_m=-1.0)
        with self.assertRaisesRegex(ValueError, "finite"):
            self.mod.evaluate_3strut_prism_closed_form(t0_kn=float("nan"))
        with self.assertRaisesRegex(ValueError, "finite real"):
            self.mod.evaluate_3strut_prism_closed_form(t0_kn=True)
        with self.assertRaisesRegex(ValueError, r"outside \[40\.0, 320\.0\]"):
            self.mod.evaluate_a12_browser_slider(35.0, 0.96, strict=True)
        with self.assertRaisesRegex(ValueError, r"outside \[0\.7, 0\.99\]"):
            self.mod.evaluate_a12_browser_slider(185.0, 0.65, strict=True)
        with self.assertRaisesRegex(ValueError, r"in \(0, 1\]"):
            self.mod.evaluate_sky_cooling_exact(Fraction(0, 1))
        with self.assertRaisesRegex(ValueError, r"in \(0, 1\]"):
            self.mod.evaluate_sky_cooling_exact(Fraction(11, 10))

        zero = self.mod.solve_3strut_prism_matrix(t0_kn=0.0)
        neg = self.mod.solve_3strut_prism_matrix(t0_kn=-50.0)
        self.assertAlmostEqual(zero["k_mech_free_kn_m"], 0.0, places=12)
        self.assertLess(neg["k_mech_free_kn_m"], 0.0)

        off = self.mod.solve_3strut_prism_matrix(t0_kn=185.0, twist_deg=25.0)
        self.assertEqual((off["rank_a"], off["s"], off["m"]), (12, 0, 0))

        # Degenerate zero-length strut segment must not raise ZeroDivisionError
        deg = self.mod.min_strut_clearance_m(
            [(0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (2.0, 0.0, 0.0)],
            [(0, 1, "strut"), (2, 3, "strut")],
        )
        self.assertAlmostEqual(deg, 1.0, places=12)

    def test_verifier_cli_and_planted_defect(self) -> None:
        normal = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal.returncode, 0, normal.stdout + normal.stderr)
        self.assertEqual(json.loads(normal.stdout)["status"], "PASS")

        planted = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(planted.returncode, 1, planted.stdout + planted.stderr)
        planted_rep = json.loads(planted.stdout)
        self.assertEqual(planted_rep["status"], "FAIL")
        joined_fail = " | ".join(planted_rep["failures"])
        self.assertIn("free-free mechanism stiffness matrix", joined_fail)
        self.assertIn("pinned-base mechanism stiffness", joined_fail)
        self.assertTrue(CHECKER_TXT.is_file(), f"missing standalone checker {CHECKER_TXT}")

    def test_walkthrough_endpoint_numbers_match_solver(self) -> None:
        lo = self.mod.evaluate_a12_browser_slider(40.0, 0.70, strict=True)
        hi = self.mod.evaluate_a12_browser_slider(320.0, 0.99, strict=True)
        wt_en = " ".join(a12.LONGFORM_DATA["walkthrough"])
        wt_es = " ".join(a12.ES_TRANSLATION["walkthrough_es"])
        for text in (wt_en, wt_es):
            self.assertIn(f"+{lo['k_mech_free_kn_m']:.1f}", text)
            self.assertIn(f"+{hi['k_mech_free_kn_m']:.1f}", text)
            self.assertIn(f"\u2212{abs(lo['t_strut_kn']):.1f}", text)
            self.assertIn(f"\u2212{abs(hi['t_strut_kn']):.1f}", text)
            self.assertIn(f"+{lo['t_ring_kn']:.1f}", text)
            self.assertIn(f"+{hi['t_ring_kn']:.1f}", text)
            self.assertIn(f"{lo['q_net_w_m2']:.1f}", text)
            self.assertIn(f"{hi['q_net_w_m2']:.1f}", text)
            self.assertIn(f"\u2212{abs(lo['delta_t_eq_c']):.1f}", text)
            self.assertIn(f"\u2212{abs(hi['delta_t_eq_c']):.1f}", text)

    def test_node_js_solver_parity_en_and_es(self) -> None:
        node_info = _find_node_cmd()
        if node_info is None:
            self.skipTest("Node runtime unavailable")
        node_cmd, env = node_info

        solvers_url = SOLVERS_JS.resolve().as_uri()
        cases = [(40.0, 0.70), (42.5, 0.705), (182.5, 0.965), (185.0, 0.96), (120.0, 0.85), (320.0, 0.99)]
        ids = [
            "tp-arch-rise",
            "tp-arch-load",
            "tp-arch-rise-val",
            "tp-arch-load-val",
            "tp-inline-rise",
            "tp-readout-thrust",
            "tp-readout-kern",
            "tp-readout-arch-r2",
            "tp-readout-arch-box",
            "tp-readout-arch-status",
            "tp-a12-stiff-text",
            "tp-a12-cool-text",
            "tp-a12-cable-net",
            "tp-a12-ir-ray",
        ]
        driver = f"""
import {{ initPlateSolvers }} from {json.dumps(solvers_url)};

function makeEl(id, tag = 'div', extra = {{}}) {{
  const attrs = new Map();
  let txt = '';
  return {{
    id, tagName: tag.toUpperCase(), nodeType: 1,
    get textContent() {{ return txt; }},
    set textContent(v) {{ txt = String(v); }},
    get innerHTML() {{ throw new Error('CSP sink innerHTML accessed'); }},
    set innerHTML(_v) {{ throw new Error('CSP sink innerHTML mutated'); }},
    get outerHTML() {{ throw new Error('CSP sink outerHTML accessed'); }},
    set outerHTML(_v) {{ throw new Error('CSP sink outerHTML mutated'); }},
    get style() {{ throw new Error('CSP sink .style accessed'); }},
    set style(_v) {{ throw new Error('CSP sink .style mutated'); }},
    value: extra.value ?? '',
    dataset: extra.dataset ?? {{}},
    listeners: new Map(),
    setAttribute(k, v) {{
      if (String(k).toLowerCase() === 'style') throw new Error('CSP sink setAttribute(style)');
      attrs.set(k, String(v));
    }},
    getAttribute(k) {{ return attrs.has(k) ? attrs.get(k) : null; }},
    hasAttribute(k) {{ return attrs.has(k); }},
    addEventListener(ev, fn) {{ this.listeners.set(ev, fn); }},
    querySelector() {{ return null; }},
    querySelectorAll() {{ return []; }},
  }};
}}

globalThis.MutationObserver = class {{ constructor() {{}} observe() {{}} }};

const out = [];
for (const lang of ['en', 'es-MX']) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, makeEl(id)]));
  const liveTelem = makeEl('tp-svg-live-telemetry', 'span');
  nodes['tp-arch-rise'].value = '185';
  nodes['tp-arch-load'].value = '0.96';
  const folioSection = makeEl('tp-folio-a12', 'article', {{ dataset: {{ folioSlug: 'a12' }} }});
  folioSection.setAttribute('data-folio-slug', 'a12');
  const docEl = makeEl('html', 'html');
  docEl.nodeType = 1;
  docEl.setAttribute('lang', lang);
  const langListeners = new Set();
  const activeObservers = new Set();
  globalThis.MutationObserver = class {{
    constructor(cb) {{ this.cb = cb; }}
    observe() {{ activeObservers.add(this); }}
    disconnect() {{ activeObservers.delete(this); }}
  }};
  globalThis.window = {{
    location: {{ pathname: '/architecture/a12/' }},
    addEventListener: (ev, fn) => {{ if (ev === 'tp-lang-change') langListeners.add(fn); }},
    removeEventListener: (ev, fn) => {{ if (ev === 'tp-lang-change') langListeners.delete(fn); }},
  }};
  const doc = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a12' : null) }},
    addEventListener: () => {{}},
    removeEventListener: () => {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return folioSection;
      if (sel.includes('[data-svg-live-telemetry]')) return liveTelem;
      const m = sel.match(/^#(.+)$/);
      return m ? (nodes[m[1]] || null) : null;
    }},
    querySelectorAll: () => [],
  }};
  globalThis.document = doc;
  initPlateSolvers(doc);
  const bootReadouts = [
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
  ];
  const altLang = lang === 'en' ? 'es-MX' : 'en';
  docEl.setAttribute('lang', altLang);
  for (const fn of [...langListeners]) fn();
  const toggledReadouts = [
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
  ];
  docEl.setAttribute('lang', lang);
  for (const obs of [...activeObservers]) obs.cb();
  const restoredReadouts = [
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
  ];
  const onRise = nodes['tp-arch-rise'].listeners.get('input');
  const onLoad = nodes['tp-arch-load'].listeners.get('input');
  if (!onRise) throw new Error('tp-arch-rise input listener not attached');
  if (!onLoad) throw new Error('tp-arch-load input listener not attached');
  let idx = 0;
  for (const [t0, eps] of {json.dumps(cases)}) {{
    nodes['tp-arch-rise'].value = String(t0);
    nodes['tp-arch-load'].value = String(eps);
    if (idx % 2 === 0) {{
      onRise({{ target: nodes['tp-arch-rise'] }});
    }} else {{
      onLoad({{ target: nodes['tp-arch-load'] }});
    }}
    idx += 1;
    out.push({{
      lang, t0, eps,
      bootReadouts,
      toggledReadouts,
      restoredReadouts,
      rise_lbl: nodes['tp-arch-rise-val'].textContent,
      load_lbl: nodes['tp-arch-load-val'].textContent,
      live_telem: liveTelem.textContent,
      aria_now: nodes['tp-inline-rise'].getAttribute('aria-valuenow'),
      aria_txt: nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
      readouts: [
        nodes['tp-readout-thrust'].textContent,
        nodes['tp-readout-kern'].textContent,
        nodes['tp-readout-arch-r2'].textContent,
        nodes['tp-readout-arch-status'].textContent,
      ],
      data_alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
      stiff_svg: nodes['tp-a12-stiff-text'].textContent,
      cool_svg: nodes['tp-a12-cool-text'].textContent,
      cable_w: nodes['tp-a12-cable-net'].getAttribute('stroke-width'),
      ir_w: nodes['tp-a12-ir-ray'].getAttribute('stroke-width'),
    }});
  }}
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            node_cmd + ["--input-type=module", "-e", driver],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        rows = json.loads(proc.stdout)
        self.assertEqual(len(rows), 2 * len(cases))
        ref_boot = self.mod.evaluate_a12_browser_slider(185, 0.96, strict=False)
        for row in rows:
            want_boot = list(ref_boot["readouts_es"] if row["lang"].startswith("es") else ref_boot["readouts"])
            want_alt = list(ref_boot["readouts"] if row["lang"].startswith("es") else ref_boot["readouts_es"])
            self.assertEqual(row["bootReadouts"], want_boot, row)
            self.assertEqual(row["toggledReadouts"], want_alt, row)
            self.assertEqual(row["restoredReadouts"], want_boot, row)
            py = self.mod.evaluate_a12_browser_slider(row["t0"], row["eps"], strict=False)
            want = list(py["readouts_es"] if row["lang"].startswith("es") else py["readouts"])
            self.assertEqual(row["readouts"], want, row)
            self.assertEqual(row["data_alert"], py["data_alert"], row)
            self.assertEqual(row["aria_now"], f"{py['t0_kn']:.0f}", row)
            self.assertIn(f"{py['t0_kn']:.0f}", row["aria_txt"])
            self.assertEqual(row["rise_lbl"], f"{py['t0_kn']:.0f} kN", row)
            self.assertEqual(row["load_lbl"], f"ε = {py['eps_lwir']:.2f}", row)
            self.assertIn(f"+{py['k_mech_free_kn_m']:.1f}", row["live_telem"])
            self.assertIn(f"{py['q_net_w_m2']:.1f}", row["live_telem"])
            self.assertIn(f"+{py['k_mech_free_kn_m']:.1f}", row["stiff_svg"])
            self.assertIn(f"\u2212{abs(py['t_strut_kn']):.1f}", row["stiff_svg"])
            self.assertIn(f"{py['eps_lwir']:.2f}", row["cool_svg"])
            self.assertIn(f"{py['q_net_w_m2']:.1f}", row["cool_svg"])
            self.assertIn(f"\u2212{abs(py['delta_t_eq_c']):.1f}", row["cool_svg"])
            self.assertGreater(float(row["cable_w"]), 1.0)
            self.assertGreater(float(row["ir_w"]), 1.0)

    def test_playground_es_label_and_keyboard_focus(self) -> None:
        src = PLAYGROUNDS_ARCH_JS.read_text(encoding="utf-8")
        start = src.index("function a12(pg)")
        end = src.index("function a13(pg)", start)
        body = src[start:end]
        self.assertIn("ESTADO DE TENSEGRIDAD", body)
        self.assertNotIn("ESTADO TENSEGRITY", body)
        self.assertIn('setAttribute("tabindex", "0")', body)

    def test_bilingual_grounding_headlines_boundaries_and_shorter_word_count(self) -> None:
        self.assertEqual(a12.FOLIO["date_published"], "2026-11-07")
        self.assertEqual(a12.FOLIO["word_count"], a12.LONGFORM_DATA["word_count"])
        self.assertEqual(a12.FOLIO["reading_time"], a12.LONGFORM_DATA["reading_time"])
        self.assertIn(HEADLINES["a12"]["support_en"], a12.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["a12"]["support_es"], a12.ES_TRANSLATION["plain_es"])

        es_blob = json.dumps(a12.ES_TRANSLATION, ensure_ascii=False).lower()
        self.assertNotIn("autoestrés", es_blob)
        self.assertNotIn("preestrés", es_blob)

        en_html = EN_HTML.read_text(encoding="utf-8")
        es_html = ES_HTML.read_text(encoding="utf-8")
        en_words, _ = _count_p_words(en_html)
        es_words, _ = _count_p_words(es_html)
        self.assertLess(en_words, 2892, f"EN word count must be shorter than baseline 2892 ({en_words})")
        self.assertLess(es_words, 3366, f"ES word count must be shorter than baseline 3366 ({es_words})")

        declared_wc = int(a12.FOLIO["word_count"].split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs {en_words}")

        self.assertIn("not a structural design method", en_html.lower())
        self.assertIn("none of its numbers may be used on a real structure", en_html.lower())
        self.assertIn("no un método de diseño", es_html.lower())
        self.assertIn("ninguno de sus números puede usarse en una estructura real", es_html.lower())

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_a12_tensegrity_skycooling.py", skill_txt)
        self.assertNotIn("No script in this repository recomputes them yet", skill_txt)


if __name__ == "__main__":
    unittest.main()
