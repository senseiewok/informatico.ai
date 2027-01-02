"""Folio M.06: standalone verifier parity, tropical (min, +) missing-inverse & 5-city W^(4) vs
Floyd-Warshall verification, exhaustive Razborov-Smolensky F_2 OR parity & ANF degree checks,
named negative controls, bilingual Node ES-module solver parity, Scite cache sync, distillation
& analogy-limit checks, and improve-mode word-count reduction bounds."""
from __future__ import annotations

from fractions import Fraction
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from tools.folios import PLATE_CAPTIONS, headlines  # noqa: E402
from tools.folios.math import m06  # noqa: E402
from tools.folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402
from tools.folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m06" / "verify_m06_minplus_razborov_prm.py"
SKILL_MD = ROOT / "skills" / "math" / "m06" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_m06_minplus_razborov_prm.py.txt"
EN_HTML = ROOT / "src" / "math" / "m06" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m06" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m06_minplus_razborov_prm", VERIFIER)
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


class M06SolverParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_five_city_tropical_squaring_matches_floyd_warshall_and_razborov_f2(self) -> None:
        apsp = self.v.evaluate_five_city_minplus(planted_defect=False)
        self.assertTrue(apsp["no_additive_inverse_verified"])
        self.assertTrue(apsp["all_25_pairs_match_floyd_warshall"])
        self.assertEqual(apsp["direct_a_to_e_min"], 15)
        self.assertEqual(apsp["two_hop_a_to_e_min"], 15)
        self.assertEqual(apsp["two_hop_a_to_d_min"], 6)
        self.assertEqual(apsp["a_to_e_shortest_min"], 8)
        self.assertEqual(apsp["naive_cubic_4096"], 68719476736)

        # Disconnected vertex + negative edge weight must keep INF_DIST absorbing (+inf + (-5) = +inf)
        neg_mat = [
            [0, self.v.INF_DIST, self.v.INF_DIST],
            [self.v.INF_DIST, 0, -5],
            [self.v.INF_DIST, self.v.INF_DIST, 0],
        ]
        self.assertEqual(self.v.tropical_minplus_product(neg_mat, neg_mat)[0][2], self.v.INF_DIST)
        self.assertEqual(self.v.floyd_warshall_apsp(neg_mat)[0][2], self.v.INF_DIST)

        f2_b10 = self.v.razborov_f2_single_trial_audit(10, planted_defect=False)
        self.assertEqual(f2_b10["nonzero_inputs_checked"], 1023)
        self.assertEqual(f2_b10["masks_per_input"], 1024)
        self.assertEqual(f2_b10["zero_input_false_positives"], 0)
        self.assertTrue(f2_b10["all_nonzero_single_trial_miss_exact_half"])
        self.assertEqual(f2_b10["weight2_single_trial_miss"], "1/2")

        f2_b3 = self.v.razborov_f2_multitrial_exhaustive(3, 3, planted_defect=False)
        self.assertTrue(f2_b3["all_multitrial_checks_ok"])
        for r_key, want_tables in (("1", 8), ("2", 64), ("3", 512)):
            row = f2_b3["by_r"][r_key]
            self.assertEqual(row["tables_checked"], want_tables)
            self.assertEqual(row["false_positives_on_zero"], 0)
            self.assertTrue(row["all_nonzero_miss_exact_2_neg_r"])
            self.assertTrue(row["degree_le_r_and_zero_const"])
            self.assertLessEqual(row["max_anf_degree"], int(r_key))

    def test_verifier_passes_clean_and_fails_planted_defect(self) -> None:
        clean = self.v.run_verification(planted_defect=False)
        self.assertEqual(clean["status"], "PASS")
        self.assertAlmostEqual(clean["default_slider"]["miss_pct"], 3.125, places=9)
        self.assertEqual(clean["default_slider"]["monomial_span_b10"], 637)

        defect = self.v.run_verification(planted_defect=True)
        self.assertEqual(defect["status"], "FAIL")
        self.assertFalse(defect["checks"]["five_city_w4_matches_floyd_warshall"])
        self.assertFalse(defect["checks"]["f2_b10_single_trial_exact_half_across_1023_inputs"])
        self.assertFalse(defect["checks"]["f2_b3_multitrial_anf_degree_and_2_neg_r_miss"])
        self.assertEqual(defect["razborov_f2_b10_audit"]["weight2_single_trial_miss"], "1/4")
        self.assertEqual(defect["five_city_apsp"]["a_to_e_shortest_min"], 15)

        proc = subprocess.run(
            [sys.executable, str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc.returncode, 1)

    def test_negative_controls_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"Tropical min\(3, x\) = 7 has no solution.*no additive inverse"):
            self.v.solve_tropical_addition_equation(3, 7)
        with self.assertRaisesRegex(ValueError, "Tropical operands must be integers"):
            self.v.solve_tropical_addition_equation(True, 3)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "Min-plus product requires non-empty square matrices"):
            self.v.tropical_minplus_product([[0, 1]], [[0, 1]])
        with self.assertRaisesRegex(ValueError, r"Parity trial count r must lie in \[1, 10\]"):
            self.v.evaluate_m06_slider(0, 20)
        with self.assertRaisesRegex(ValueError, r"Parity trial count r must lie in \[1, 10\]"):
            self.v.evaluate_m06_slider(0.6, 20)
        with self.assertRaisesRegex(ValueError, r"Parity trial count r must lie in \[1, 10\]"):
            self.v.evaluate_m06_slider(10.4, 20)
        with self.assertRaisesRegex(ValueError, r"Parity trial count r must lie in \[1, 10\]"):
            self.v.evaluate_m06_slider(11, 20)
        with self.assertRaisesRegex(ValueError, r"Reasoning chain length L must lie in \[5, 40\]"):
            self.v.evaluate_m06_slider(5, 4)
        with self.assertRaisesRegex(ValueError, r"Reasoning chain length L must lie in \[5, 40\]"):
            self.v.evaluate_m06_slider(5, 4.6)
        with self.assertRaisesRegex(ValueError, r"Reasoning chain length L must lie in \[5, 40\]"):
            self.v.evaluate_m06_slider(5, 40.4)
        with self.assertRaisesRegex(ValueError, r"Reasoning chain length L must lie in \[5, 40\]"):
            self.v.evaluate_m06_slider(5, 41)
        with self.assertRaisesRegex(ValueError, "Parity trial count r must be finite"):
            self.v.evaluate_m06_slider(True, 20)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "Reasoning chain length L must be finite"):
            self.v.evaluate_m06_slider(5, float("nan"))

    def test_default_readouts_and_bilingual_node_browser_parity_for_m06(self) -> None:
        ref = self.v.evaluate_m06_slider(5, 20)
        readouts = m06.FOLIO["readouts"]
        for idx in range(4):
            self.assertEqual(readouts[idx]["value"], ref["readouts"][idx])
            self.assertEqual(readouts[idx].get("value_es"), ref["readouts_es"][idx])
            self.assertTrue(readouts[idx].get("label_es"), f"readout {idx} missing label_es")
        self.assertIn("Fixed Text", readouts[2]["value"])
        self.assertIn("Fixed Text", readouts[3]["value"])
        self.assertEqual(len(m06.LONGFORM_DATA["walkthrough"]), 3)
        self.assertIn("why_it_matters", m06.LONGFORM_DATA)

        found = _find_node_cmd()
        if not found:
            self.skipTest("Node runtime not found")
        node_cmd, env = found

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        cases = [(r_val, l_val) for r_val in range(1, 11) for l_val in range(5, 41)]
        self.assertEqual(len(cases), 360)
        harness = f"""
class El {{
  constructor(id, val = '', step = '1', attrs = {{}}) {{
    this.id = id;
    this.value = String(val);
    this.step = String(step);
    this.textContent = String(val);
    this.dataset = {{}};
    this.attrs = {{ ...attrs }};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  fire(ev) {{
    for (const fn of (this.listeners[ev] || [])) fn();
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const {{ initPlateSolvers }} = await import(process.argv[1]);

const out = {{}};
for (const [lang, sliderRole] of [['en', 'slider'], ['es-MX', 'slider'], ['en', '']]) {{
  const liveBadge = new El('tp-m06-live-badge');
  const inlineAttrs = sliderRole ? {{ role: sliderRole }} : {{}};
  const nodes = {{
    'tp-math-prime': new El('tp-math-prime', '5', '1'),
    'tp-math-clause': new El('tp-math-clause', '20', '1'),
    'tp-math-prime-val': new El('tp-math-prime-val'),
    'tp-math-clause-val': new El('tp-math-clause-val'),
    'tp-inline-prime': new El('tp-inline-prime', 'r = 5', '1', inlineAttrs),
    'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
    'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
    'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
    'tp-readout-qed-box': new El('tp-readout-qed-box'),
    'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
    'tp-m06-svg-stage': new El('tp-m06-svg-stage', '', '1', {{
      'aria-label': 'Independent step-chain survival curves with Razborov F2 parity trial summary (illustration, not data)',
    }}),
    'tp-m06-high-dot': new El('tp-m06-high-dot'),
    'tp-m06-low-dot': new El('tp-m06-low-dot'),
    'tp-m06-svg-note': new El('tp-m06-svg-note'),
    'tp-m06-svg-high': new El('tp-m06-svg-high'),
    'tp-m06-svg-low': new El('tp-m06-svg-low'),
    'tp-m06-svg-foot': new El('tp-m06-svg-foot'),
  }};
  globalThis.window = {{ location: {{ pathname: lang.startsWith('es') ? '/es-mx/math/m06/' : '/math/m06/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm06' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm06' }};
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
    ariaNow: nodes['tp-inline-prime'].getAttribute('aria-valuenow'),
    ariaText: nodes['tp-inline-prime'].getAttribute('aria-valuetext'),
    readouts: [
      nodes['tp-readout-barrier'].textContent,
      nodes['tp-readout-flux'].textContent,
      nodes['tp-readout-eth'].textContent,
      nodes['tp-readout-qed'].textContent,
    ],
    alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
    highCx: nodes['tp-m06-high-dot'].getAttribute('cx'),
    highCy: nodes['tp-m06-high-dot'].getAttribute('cy'),
    lowCx: nodes['tp-m06-low-dot'].getAttribute('cx'),
    lowCy: nodes['tp-m06-low-dot'].getAttribute('cy'),
    svgAria: nodes['tp-m06-svg-stage'].getAttribute('aria-label'),
    svgNote: nodes['tp-m06-svg-note'].textContent,
    svgHigh: nodes['tp-m06-svg-high'].textContent,
    svgLow: nodes['tp-m06-svg-low'].textContent,
    svgFoot: nodes['tp-m06-svg-foot'].textContent,
    badge: liveBadge.textContent,
  }});
  const key = `${{lang}}:${{sliderRole || 'plain'}}`;
  out[key] = {{ init: snap(), rows: [] }};
  const pairs = {json.dumps(cases)};
  for (let idx = 0; idx < pairs.length; idx += 1) {{
    const [rVal, lVal] = pairs[idx];
    nodes['tp-math-prime'].value = String(rVal);
    nodes['tp-math-clause'].value = String(lVal);
    if (idx % 2 === 0) nodes['tp-math-prime'].fire('input');
    else nodes['tp-math-clause'].fire('input');
    out[key].rows.push(snap());
  }}
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            node_cmd + ["--input-type=module", "-e", harness, solvers_uri],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=20,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)

        # Roleless inline span must never receive aria-valuenow/aria-valuetext (axe aria-allowed-attr)
        self.assertIsNone(data["en:plain"]["init"]["ariaNow"])
        self.assertIsNone(data["en:plain"]["init"]["ariaText"])

        for lang_key, is_es in (("en:slider", False), ("es-MX:slider", True)):
            init_got = data[lang_key]["init"]
            self.assertEqual(init_got["readouts"], ref["readouts_es" if is_es else "readouts"])
            self.assertEqual(init_got["ariaNow"], "5")
            self.assertEqual(
                init_got["ariaText"],
                ref["ariaValueText_es" if is_es else "ariaValueText_en"],
            )
            for (r_in, l_in), got in zip(cases, data[lang_key]["rows"]):
                want = self.v.evaluate_m06_slider(r_in, l_in)
                self.assertEqual(got["pLabel"], want["pLabel"])
                self.assertEqual(got["cLabel"], want["cLabel"])
                self.assertEqual(got["inlineP"], want["inlineP"])
                self.assertEqual(got["ariaNow"], want["ariaValueNow"])
                self.assertEqual(
                    got["ariaText"],
                    want["ariaValueText_es" if is_es else "ariaValueText_en"],
                )
                self.assertEqual(
                    got["readouts"],
                    want["readouts_es" if is_es else "readouts"],
                    f"Mismatch at ({r_in}, {l_in}) lang={lang_key}",
                )
                self.assertEqual(got["alert"], "false")
                self.assertEqual(got["highCx"], want["marker_cx"])
                self.assertEqual(got["highCy"], want["high_cy"])
                self.assertEqual(got["lowCx"], want["marker_cx"])
                self.assertEqual(got["lowCy"], want["low_cy"])
                self.assertEqual(got["badge"], want["badge_es" if is_es else "badge_en"])
                high_str = self.v._js_to_fixed(100.0 * (self.v.P_STEP_HIGH ** want["L"]), 1)
                low_str = self.v._js_to_fixed(100.0 * (self.v.P_STEP_LOW ** want["L"]), 1)
                miss_str = self.v._js_to_fixed(want["miss_pct"], 3)
                sup_r = self.v._to_sup(want["r"])
                span_fmt = f"{want['monomial_span_b10']:,}"
                if is_es:
                    self.assertEqual(
                        got["svgAria"],
                        "Curvas de supervivencia de cadena independiente con resumen de paridad F2 de Razborov (ilustración, no datos)",
                    )
                    self.assertEqual(got["svgNote"], "Ilustración, no datos")
                    self.assertEqual(got["svgHigh"], f"Supuesto 0.99723^L: {high_str}% en L = {want['L']}")
                    self.assertEqual(got["svgLow"], f"Supuesto 0.9566^L: {low_str}% en L = {want['L']}")
                    self.assertEqual(
                        got["svgFoot"],
                        f"Razborov F₂ r = {want['r']} (2⁻{sup_r} = {miss_str}% fallo · {span_fmt} / 1,023 términos B=10) · 5 ciudades D⁽⁴⁾ = 8 min",
                    )
                else:
                    self.assertEqual(
                        got["svgAria"],
                        "Independent step-chain survival curves with Razborov F2 parity trial summary (illustration, not data)",
                    )
                    self.assertEqual(got["svgNote"], "Illustration, not data")
                    self.assertEqual(got["svgHigh"], f"Assumed 0.99723^L: {high_str}% at L = {want['L']}")
                    self.assertEqual(got["svgLow"], f"Assumed 0.9566^L: {low_str}% at L = {want['L']}")
                    self.assertEqual(
                        got["svgFoot"],
                        f"Razborov F₂ r = {want['r']} (2⁻{sup_r} = {miss_str}% miss · {span_fmt} / 1,023 B=10 terms) · 5-city D⁽⁴⁾ = 8 min",
                    )

    def test_scite_cache_headlines_analogy_limits_and_improve_word_budget(self) -> None:
        self.assertEqual(m06.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(m06.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(m06.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m06.FOLIO["primary_kernel"], "tools/folios/math/m06.py")
        self.assertEqual(m06.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertTrue(VERIFIER.is_file())
        self.assertTrue(CHECKER_TXT.is_file())
        self.assertEqual(m06.PLATE_CAPTION["alt"], PLATE_ALTS["m06"])
        self.assertEqual(PLATE_CAPTIONS["m06"]["alt"], PLATE_ALTS["m06"])
        self.assertEqual(m06.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["m06"])
        self.assertEqual(PLATE_CAPTIONS["m06"]["caption"], m06.PLATE_CAPTION["caption"])
        self.assertLessEqual(len(m06.PLATE_CAPTION["alt"]), 125)
        self.assertEqual(m06.FOLIO["word_count"], m06.LONGFORM_DATA["word_count"])
        self.assertEqual(m06.FOLIO["reading_time"], m06.LONGFORM_DATA["reading_time"])

        self.assertEqual(m06.FOLIO["scite"], m06.LONGFORM_DATA["scite"])
        self.assertEqual(m06.FOLIO["scite"]["fetched_on"], "2026-12-29")
        self.assertEqual(m06.FOLIO["scite"]["citing_publications"], 187)
        self.assertEqual(m06.FOLIO["scite"]["mentioning"], 115)
        self.assertIn("(illustration, not data)", m06.META_3D[0])
        self.assertIn("(illustration, not data)", m06.LONGFORM_DATA["svg"])
        self.assertTrue(
            m06.LONGFORM_DATA["svg"].startswith('<svg class="tp-svg-stage" id="tp-m06-svg-stage"'),
            "class='tp-svg-stage' must lead <svg> so plain-chart detection and tests match",
        )
        self.assertNotIn("parity miss decay", m06.LONGFORM_DATA["svg"])
        self.assertNotIn('font-size="10"', m06.LONGFORM_DATA["svg"])
        self.assertNotIn('font-size="11"', m06.LONGFORM_DATA["svg"])
        self.assertIn('id="tp-m06-svg-low" x="335" y="114"', m06.LONGFORM_DATA["svg"])

        pg_meta = PLAYGROUNDS_META["m06"]
        self.assertNotIn("Two-Hop", pg_meta["title_en"])
        self.assertNotIn("Dos Tramos", pg_meta["title_es"])
        self.assertIn("Multi-Hop", pg_meta["title_en"])
        self.assertIn("Varios Tramos", pg_meta["title_es"])
        self.assertIn("click two towns", pg_meta["prompt_en"])
        self.assertIn("elige dos ciudades", pg_meta["prompt_es"])
        self.assertIn("varios tramos", pg_meta["prompt_es"])
        # Positive control: on the 5-city graph, 2-hop W^(2)[0][4] stays 15 min while 3-hop W^(4)[0][4] is 8 min
        apsp_ref = self.v.evaluate_five_city_minplus(planted_defect=False)
        self.assertEqual(apsp_ref["two_hop_a_to_e_min"], apsp_ref["direct_a_to_e_min"])
        self.assertLess(apsp_ref["a_to_e_shortest_min"], apsp_ref["two_hop_a_to_e_min"])
        self.assertIn("Where the analogy stops:", m06.LONGFORM_DATA["act2_analogy"])
        self.assertIn("Donde termina la analogía:", m06.ES_TRANSLATION["act2_analogy_es"])
        self.assertNotIn("nineteen-seventies", m06.LONGFORM_DATA["act1_dropcap"])
        self.assertNotIn("min(a, x) = b has no additive inverse", m06.FOLIO["steps"][0])
        self.assertIn("min(a, x) = b has no solution", m06.FOLIO["steps"][0])
        self.assertNotIn("min(a, x) = b no tiene inverso aditivo", m06.ES_TRANSLATION["steps_es"][0])
        self.assertIn("min(a, x) = b no tiene solución", m06.ES_TRANSLATION["steps_es"][0])
        self.assertNotIn("min(3, x) = 7 carece de inverso aditivo", m06.ES_TRANSLATION["deep_es"])
        self.assertIn('id="tp-m06-low-dot" cx="314.3" cy="127.4"', m06.LONGFORM_DATA["svg"])
        for path_id, key in (("tp-svg-stage-1", "high_cy"), ("tp-m06-low-curve", "low_cy")):
            m = re.search(rf'id="{path_id}" d="([^"]+)"', m06.LONGFORM_DATA["svg"])
            assert m is not None
            pts = [(float(x), float(y)) for x, y in re.findall(r"([0-9.]+)\s+([0-9.]+)", m.group(1))]
            for l_step in range(5, 41):
                st = self.v.evaluate_m06_slider(5, l_step)
                cx, cy = float(st["marker_cx"]), float(st[key])
                for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                    if x0 - 0.1 <= cx <= x1 + 0.1:
                        t_seg = 0.0 if x1 == x0 else (cx - x0) / (x1 - x0)
                        y_interp = y0 + t_seg * (y1 - y0)
                        self.assertLessEqual(abs(cy - y_interp), 0.35, f"{path_id} off at L={l_step}")
                        break
        self.assertNotIn("grouping parameter at zero", m06.LONGFORM_DATA["act2_plain_primer"])
        self.assertNotIn("parámetro de agrupación en cero", m06.ES_TRANSLATION["act2_plain_primer_es"])

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.1137/15m1024524",
            "doi:10.1145/3186893",
            "doi:10.1016/0925-7721(95)00022-2",
            "doi:10.1145/3372885.3373824",
            "doi:10.1016/j.xcrm.2024.101544",
            "doi:10.1162/qss_a_00146",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])
        scite_rec = cache["scite:10.1137/15m1024524"]
        self.assertEqual(scite_rec["fetched"], "2026-12-29")
        self.assertEqual(scite_rec["citing_publications"], 187)
        self.assertEqual(scite_rec["mentioning"], 115)

        hl = headlines.HEADLINES["m06"]
        self.assertIn(hl["support_en"], m06.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], m06.ES_TRANSLATION["plain_es"])

        en_html = EN_HTML.read_text(encoding="utf-8")
        es_html = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("skills/math/m06/verify_m06_minplus_razborov_prm.py", en_html)
        self.assertIn("(illustration, not data)", en_html)
        self.assertIn("Where the analogy stops:", en_html)
        self.assertIn("Donde termina la analogía:", es_html)
        for page_label, page_txt in (("en", en_html), ("es-mx", es_html)):
            stage_match = re.search(r'<svg class="tp-svg-stage"[^>]*>', page_txt)
            self.assertIsNotNone(stage_match, f"{page_label} missing leading <svg class='tp-svg-stage'>")
            assert stage_match is not None
            self.assertIn('data-plain-chart="1"', stage_match.group(0))

        import html as _html

        chron_rows = [" — ".join(r[1:]) for r in m06.LONGFORM_DATA["chronology"]]
        chron_es = json.loads((ROOT / "data" / "chronology-es.json").read_text(encoding="utf-8"))["m06"]
        self.assertEqual(set(chron_rows), set(chron_es))
        es_no_badges = re.sub(r'\s*<a class="tp-scite-badge-link"[^>]*>.*?</a>', "", es_html)
        es_visible = " ".join(_html.unescape(re.sub(r"<[^>]+>", "", es_no_badges)).split())
        for en_line, es_line in chron_es.items():
            self.assertNotEqual(en_line, es_line)
            self.assertEqual(sorted(re.findall(r"\d+", en_line)), sorted(re.findall(r"\d+", es_line)))
            self.assertIn(es_line, es_visible)

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_m06_minplus_razborov_prm.py", skill_txt)
        self.assertNotIn("No script in this repository recomputes them yet", skill_txt)

        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_html, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_html, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        # Strict <p\b> visible prose words: shorter than pre-run baselines (2,820 EN / 2,996 ES; 2,804 stripped EN)
        en_clean = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", en_html, flags=re.S)
        es_clean = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", es_html, flags=re.S)
        en_p_only = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", en_clean, re.S))
        es_p_only = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", es_clean, re.S))
        en_stripped = sum(
            len(
                " ".join(
                    _html.unescape(
                        re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style|svg|pre|math)\b.*?</\1>", " ", p, flags=re.S))
                    ).split()
                ).split()
            )
            for p in re.findall(r"<p\b[^>]*>(.*?)</p>", en_clean, re.S)
        )
        declared_wc = int(re.sub(r"\D", "", m06.FOLIO["word_count"]))
        declared_min = int(re.sub(r"\D", "", m06.FOLIO["reading_time"]))
        self.assertLessEqual(abs(declared_min - declared_wc / 250.0), 0.51)
        self.assertLessEqual(abs(en_stripped - declared_wc), 0.05 * en_stripped, f"declared {declared_wc} vs {en_stripped}")
        self.assertGreaterEqual(en_stripped, 2400)
        self.assertLess(en_stripped, 2804, f"EN stripped <p> words ({en_stripped}) must be shorter than 2,804")
        self.assertGreaterEqual(en_p_only, 2400)
        self.assertLess(en_p_only, 2820, f"EN <p\\b> words ({en_p_only}) must be shorter than 2,820")
        self.assertGreaterEqual(es_p_only, 2500)
        self.assertLess(es_p_only, 2996, f"ES <p\\b> words ({es_p_only}) must be shorter than 2,996")
        self.assertGreaterEqual(en_words, 2700)
        self.assertLess(en_words, 3745, f"EN <p> words ({en_words}) must be strictly shorter than 3,745")
        self.assertGreaterEqual(es_words, 2700)
        self.assertLess(es_words, 3927, f"ES <p> words ({es_words}) must be strictly shorter than 3,927")
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
