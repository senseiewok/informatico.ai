#!/usr/bin/env python3
"""Solver parity, 3D polyhedral statics, 2D Airy concavity, roof sky-cooling arithmetic, planted-defect, and grounding tests for Folio A.11."""
from __future__ import annotations

from fractions import Fraction
import html.parser
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.architecture import a11  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402

VERIFIER = ROOT / "skills" / "architecture" / "a11" / "verify_a11_polyhedral_statics.py"
SKILL_MD = ROOT / "skills" / "architecture" / "a11" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_a11_polyhedral_statics.py.txt"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ARCH_JS = ROOT / "src" / "modules" / "playgrounds-architecture.mjs"
EN_HTML = ROOT / "src" / "architecture" / "a11" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "architecture" / "a11" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_a11_polyhedral_statics", VERIFIER)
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


class A11SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = _load_verifier()

    def test_3d_crown_polyhedron_and_2d_airy_across_parameters(self) -> None:
        cases = [
            (0.50, 0.16),
            (1.15, 0.16),
            (2.00, 0.16),
            (1.15, 0.08),
            (1.15, 0.30),
            (1.50, 0.22),
        ]
        for zeta, rise in cases:
            with self.subTest(zeta=zeta, rise=rise):
                poly = self.mod.solve_3d_crown_polyhedron(zeta_dual=zeta, rise_ratio=rise)
                airy = self.mod.solve_2d_airy_membrane(zeta_dual=zeta, rise_ratio=rise, mode="concave")
                self.assertLess(poly["closure_residual_kn"], 1e-12)
                self.assertLess(poly["max_cross_orthogonality_err"], 1e-12)
                self.assertLess(poly["max_edge_orthogonality_err"], 1e-12)
                self.assertLess(poly["max_normal_alignment_err"], 1e-12)
                self.assertLess(poly["form_equilibrium_residual_kn"], 1e-11)
                self.assertAlmostEqual(poly["dual_side_area_kn"], poly["n_rib_closed_form_kn"], places=10)
                self.assertTrue(airy["is_pure_compression"])
                self.assertLess(airy["pucher_residual_kn_m2"], 1e-10)
                self.assertAlmostEqual(airy["det_h_phi_kn_m_sq"], airy["h_proj_kn_m"] ** 2, places=8)

    def test_roof_cooling_rational_arithmetic_and_crossover(self) -> None:
        ref = self.mod.evaluate_sky_cooling_exact(Fraction(96, 100))
        self.assertEqual(ref["q_solar_abs_w_m2"], Fraction(178, 5))
        self.assertEqual(ref["q_net_w_m2"], Fraction(492, 5))
        self.assertEqual(ref["delta_t_eq_c"], Fraction(-984, 139))
        self.assertEqual(ref["r_solar_crossover"], Fraction(378, 445))

        low = self.mod.evaluate_sky_cooling_exact(Fraction(4, 5))
        self.assertEqual(low["q_net_w_m2"], Fraction(-44, 1))
        self.assertGreater(low["delta_t_eq_c"], 0)

    def test_negative_controls_and_input_validation(self) -> None:
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            self.mod.solve_3d_crown_polyhedron(zeta_dual=0.0, rise_ratio=0.16)
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            self.mod.solve_3d_crown_polyhedron(zeta_dual=1.15, rise_ratio=-0.10)
        with self.assertRaisesRegex(ValueError, "finite"):
            self.mod.solve_2d_airy_membrane(zeta_dual=float("nan"), rise_ratio=0.16)
        with self.assertRaisesRegex(ValueError, "finite real"):
            self.mod.solve_2d_airy_membrane(zeta_dual=True, rise_ratio=0.16)
        with self.assertRaisesRegex(ValueError, r"mode must be"):
            self.mod.solve_2d_airy_membrane(mode="invalid")
        with self.assertRaisesRegex(ValueError, r"outside \[0\.5, 2\.0\]"):
            self.mod.evaluate_a11_browser_slider(0.45, 0.16, strict=True)
        with self.assertRaisesRegex(ValueError, r"outside \[0\.08, 0\.3\]"):
            self.mod.evaluate_a11_browser_slider(1.15, 0.35, strict=True)
        with self.assertRaisesRegex(ValueError, r"in \[0, 1\]"):
            self.mod.evaluate_sky_cooling_exact(Fraction(-1, 10))
        with self.assertRaisesRegex(ValueError, r"in \[0, 1\]"):
            self.mod.evaluate_sky_cooling_exact(Fraction(11, 10))
        with self.assertRaisesRegex(ValueError, "must be a Fraction"):
            self.mod.evaluate_sky_cooling_exact(0.96)  # type: ignore[arg-type]

        saddle = self.mod.solve_2d_airy_membrane(mode="saddle")
        self.assertFalse(saddle["is_pure_compression"])
        self.assertLess(saddle["det_h_phi_kn_m_sq"], 0.0)
        self.assertGreater(saddle["pucher_residual_kn_m2"], 1.0)

        tension = self.mod.solve_2d_airy_membrane(mode="tension")
        self.assertFalse(tension["is_pure_compression"])
        self.assertGreater(tension["det_h_phi_kn_m_sq"], 0.0)
        self.assertGreater(tension["trace_h_phi_kn_m"], 0.0)

    def test_verifier_cli_and_planted_defect_under_optimize(self) -> None:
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
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(planted.returncode, 1, planted.stdout + planted.stderr)
        planted_rep = json.loads(planted.stdout)
        self.assertEqual(planted_rep["status"], "FAIL")
        self.assertLess(planted_rep["default_summary"]["closure_residual_kn"], 1e-12)
        joined_fail = " | ".join(planted_rep["failures"])
        self.assertIn("3D face-to-rib orthogonality", joined_fail)
        self.assertIn("3D form-projected nodal equilibrium", joined_fail)
        self.assertTrue(CHECKER_TXT.is_file(), f"missing standalone checker {CHECKER_TXT}")
        standalone_ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(CHECKER_TXT)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(standalone_ok.returncode, 0, standalone_ok.stdout + standalone_ok.stderr)
        standalone_bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(CHECKER_TXT), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(standalone_bad.returncode, 1, standalone_bad.stdout + standalone_bad.stderr)

    def test_walkthrough_endpoint_numbers_match_solver(self) -> None:
        z_lo = self.mod.evaluate_a11_browser_slider(0.50, 0.16, strict=True)
        z_hi = self.mod.evaluate_a11_browser_slider(2.00, 0.16, strict=True)
        r_lo = self.mod.evaluate_a11_browser_slider(1.15, 0.08, strict=True)
        r_hi = self.mod.evaluate_a11_browser_slider(1.15, 0.30, strict=True)
        wt_en = " ".join(a11.LONGFORM_DATA["walkthrough"])
        wt_es = " ".join(a11.ES_TRANSLATION["walkthrough_es"])
        for text in (wt_en, wt_es):
            for st in (z_lo, z_hi, r_lo, r_hi):
                self.assertIn(self.mod._js_to_fixed(st["n_rib_kn"], 1), text)
                self.assertIn(self.mod._js_to_fixed(st["h_rib_kn"], 1), text)
                self.assertIn(self.mod._js_to_fixed(st["h_proj_kn_m"], 2), text)
                self.assertIn(self.mod._js_to_fixed(st["det_h_phi_kn_m_sq"], 1), text)

    def test_node_js_solver_parity_en_and_es(self) -> None:
        node_info = _find_node_cmd()
        if node_info is None:
            self.skipTest("Node runtime unavailable")
        node_cmd, env = node_info

        solvers_url = SOLVERS_JS.resolve().as_uri()
        cases = [
            (0.50, 0.16),
            (0.825, 0.165),
            (1.15, 0.16),
            (1.15, 0.08),
            (1.15, 0.30),
            (2.00, 0.16),
            (0.10, 0.01),
            (5.00, 0.90),
        ]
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
            "tp-a11-form-title",
            "tp-a11-dual-title",
            "tp-a11-footer-text",
            "tp-a11-vault-curve",
            "tp-a11-inner-curve",
            "tp-a11-load-1",
            "tp-a11-load-2",
            "tp-a11-load-3",
            "tp-a11-airy-text",
            "tp-a11-dual-text",
            "tp-a11-dual-group",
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
  nodes['tp-arch-rise'].value = '1.15';
  nodes['tp-arch-load'].value = '0.16';
  const folioSection = makeEl('tp-folio-a11', 'article', {{ dataset: {{ folioSlug: 'a11' }} }});
  folioSection.setAttribute('data-folio-slug', 'a11');
  const docEl = makeEl('html', 'html');
  docEl.setAttribute('lang', lang);
  globalThis.window = {{
    location: {{ pathname: '/architecture/a11/' }},
    addEventListener: () => {{}},
    removeEventListener: () => {{}},
  }};
  const doc = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a11' : null) }},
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
  const initReadout0 = nodes['tp-readout-thrust'].textContent;
  const onRise = nodes['tp-arch-rise'].listeners.get('input');
  const onLoad = nodes['tp-arch-load'].listeners.get('input');
  if (!onRise) throw new Error('tp-arch-rise input listener not attached');
  if (!onLoad) throw new Error('tp-arch-load input listener not attached');
  nodes['tp-arch-rise'].value = 'not-a-number';
  nodes['tp-arch-load'].value = '';
  onRise({{ target: nodes['tp-arch-rise'] }});
  const fallbackZ = nodes['tp-arch-rise'].value;
  const fallbackR = nodes['tp-arch-load'].value;
  let idx = 0;
  for (const [z, r] of {json.dumps(cases)}) {{
    nodes['tp-arch-rise'].value = String(z);
    nodes['tp-arch-load'].value = String(r);
    if (idx % 2 === 0) {{
      onRise({{ target: nodes['tp-arch-rise'] }});
    }} else {{
      onLoad({{ target: nodes['tp-arch-load'] }});
    }}
    idx += 1;
    out.push({{
      lang, z, r,
      init_r0: initReadout0,
      fallback_z: fallbackZ,
      fallback_r: fallbackR,
      val_z: nodes['tp-arch-rise'].value,
      val_r: nodes['tp-arch-load'].value,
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
      form_title: nodes['tp-a11-form-title'].textContent,
      dual_title: nodes['tp-a11-dual-title'].textContent,
      footer_txt: nodes['tp-a11-footer-text'].textContent,
      airy_svg: nodes['tp-a11-airy-text'].textContent,
      dual_svg: nodes['tp-a11-dual-text'].textContent,
      vault_d: nodes['tp-a11-vault-curve'].getAttribute('d'),
      inner_d: nodes['tp-a11-inner-curve'].getAttribute('d'),
      load2_y2: nodes['tp-a11-load-2'].getAttribute('y2'),
      dual_xform: nodes['tp-a11-dual-group'].getAttribute('transform'),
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
        for row in rows:
            py = self.mod.evaluate_a11_browser_slider(row["z"], row["r"], strict=False)
            want = list(py["readouts_es"] if row["lang"].startswith("es") else py["readouts"])
            self.assertEqual(row["fallback_z"], "1.15")
            self.assertEqual(row["fallback_r"], "0.16")
            self.assertIn("44.92", row["init_r0"])
            self.assertEqual(row["val_z"], f"{py['zeta_dual']:.2f}", row)
            self.assertEqual(row["val_r"], f"{py['rise_ratio']:.2f}", row)
            self.assertEqual(row["readouts"], want, row)
            self.assertEqual(row["data_alert"], py["data_alert"], row)
            self.assertEqual(row["aria_now"], f"{py['zeta_dual']:.2f}", row)
            self.assertIn(f"{py['zeta_dual']:.2f}", row["aria_txt"])
            self.assertEqual(row["rise_lbl"], f"ζ = {py['zeta_dual']:.2f}", row)
            self.assertEqual(row["load_lbl"], f"f/L = {py['rise_ratio']:.2f}", row)
            self.assertIn(self.mod._js_to_fixed(py["n_rib_kn"], 1), row["live_telem"])
            self.assertIn(self.mod._js_to_fixed(py["h_rib_kn"], 1), row["live_telem"])
            self.assertIn(self.mod._js_to_fixed(py["h_proj_kn_m"], 2), row["airy_svg"])
            self.assertIn(self.mod._js_to_fixed(py["det_h_phi_kn_m_sq"], 1), row["airy_svg"])
            self.assertIn(self.mod._js_to_fixed(py["n_rib_kn"], 1), row["dual_svg"])
            self.assertTrue(row["vault_d"].startswith("M 52 162 Q 195 "))
            self.assertTrue(row["inner_d"].startswith("M 86 142 Q 195 "))
            self.assertTrue(row["dual_xform"].startswith("translate(508, 108) scale("))
            self.assertGreater(float(row["load2_y2"]), 90.0)
            if row["lang"].startswith("es"):
                self.assertIn("Diagrama de Forma", row["form_title"])
                self.assertIn("Pirámide de Fuerzas", row["dual_title"])
                self.assertIn("Modelo Explicativo", row["footer_txt"])
                self.assertIn("Airy 2D:", row["airy_svg"])
                self.assertIn("Celda 3D", row["dual_svg"])
            else:
                self.assertIn("Form Diagram", row["form_title"])
                self.assertIn("Reciprocal 5-Face Force Pyramid", row["dual_title"])
                self.assertIn("Explanatory Model", row["footer_txt"])

    def test_playground_dimensionless_ratio_and_keyboard_focus(self) -> None:
        src = PLAYGROUNDS_ARCH_JS.read_text(encoding="utf-8")
        start = src.index("function a11(pg)")
        end = src.index("function a12(pg)", start)
        body = src[start:end]
        self.assertIn("sol.H / sol.totalW", body)
        self.assertNotIn("sol.H * 14", body)
        self.assertIn('setAttribute("tabindex", "0")', body)
        self.assertNotIn("ZERO STEEL REBAR", body)

    def test_bilingual_grounding_headlines_boundaries_and_shorter_word_count(self) -> None:
        self.assertEqual(a11.FOLIO["date_published"], "2026-11-07")
        self.assertEqual(a11.FOLIO["word_count"], a11.LONGFORM_DATA["word_count"])
        self.assertEqual(a11.FOLIO["reading_time"], a11.LONGFORM_DATA["reading_time"])
        self.assertIn(HEADLINES["a11"]["support_en"], a11.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["a11"]["support_es"], a11.ES_TRANSLATION["plain_es"])

        es_blob = json.dumps(a11.ES_TRANSLATION, ensure_ascii=False)
        self.assertNotIn("(/toolchain/x03/)", es_blob)
        self.assertIn("(/es-mx/toolchain/x03/)", es_blob)
        self.assertNotIn("rebar", es_blob.lower())

        en_html = EN_HTML.read_text(encoding="utf-8")
        es_html = ES_HTML.read_text(encoding="utf-8")
        en_words, _ = _count_p_words(en_html)
        es_words, _ = _count_p_words(es_html)
        self.assertLess(en_words, 3030, f"EN word count must be shorter than baseline 3030 ({en_words})")
        self.assertLess(es_words, 3426, f"ES word count must be shorter than baseline 3426 ({es_words})")

        declared_wc = int(a11.FOLIO["word_count"].split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs {en_words}")

        self.assertIn("not a structural design method", en_html.lower())
        self.assertIn("none of its numbers may be used on a real structure", en_html.lower())
        self.assertIn("no un método de diseño", es_html.lower())
        self.assertIn("ninguno de sus números puede usarse en una estructura real", es_html.lower())

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_a11_polyhedral_statics.py", skill_txt)
        self.assertNotIn("No script in this repository recomputes them yet", skill_txt)


if __name__ == "__main__":
    unittest.main()
