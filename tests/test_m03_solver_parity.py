"""Folio M.03: standalone verifier parity, zero-symmetry F_3^n cap-set & 1-saturated 20-cap checks,
Strassen/Brent 64 & 4,096 tensor equations + non-commutative 2x2 block checks, named negative
controls, bilingual Node ES-module solver parity, Scite cache sync, distillation & analogy-limit
checks, and improve-mode word-count reduction bounds."""
from __future__ import annotations

import importlib.util
import itertools
import json
import math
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
from tools.folios.math import m03  # noqa: E402
from tools.folios.plate_alts import PLATE_ALTS  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m03" / "verify_m03_capset_strassen.py"
SKILL_MD = ROOT / "skills" / "math" / "m03" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_m03_capset_strassen.py.txt"
EN_HTML = ROOT / "src" / "math" / "m03" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m03" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m03_capset_strassen", VERIFIER)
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


class M03SolverParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_cap_sets_zero_symmetry_1_saturation_and_slice_rank_saddle(self) -> None:
        for dim, want in ((1, 2), (2, 4), (3, 9)):
            self.assertEqual(self.v.exact_max_cap_f3(dim), want)
            self.assertEqual(self.v.exact_max_cap_f3_zero_symmetry(dim), want)

        cap20 = self.v.pellegrino_20_cap_f3_4()
        self.assertEqual(self.v.validate_cap_set_third_point(cap20, 4), 20)
        self.assertEqual(self.v.validate_cap_set_triples(cap20, 4), 20)

        pel = self.v.audit_pellegrino_20_cap_f3_4(planted_defect=False)
        self.assertTrue(pel["third_point_validator_ok"])
        self.assertTrue(pel["all_1140_triples_line_free"])
        self.assertEqual(pel["outside_points_total"], 61)
        self.assertEqual(pel["outside_points_completing_line"], 61)
        self.assertTrue(pel["inclusion_maximal_1_saturated"])

        for n in range(1, 5):
            pts = list(itertools.product((0, 1, 2), repeat=n))
            seen_lines = {
                tuple(sorted((a, b, tuple((-x - y) % 3 for x, y in zip(a, b)))))
                for a, b in itertools.combinations(pts, 2)
            }
            self.assertEqual(len(seen_lines), self.v.count_affine_lines_f3(n))

        self.assertEqual(self.v.count_affine_lines_f3(4), 1080)
        self.assertEqual(3 ** 8, 6561)
        self.assertEqual(self.v.count_affine_lines_f3(8), 7173360)

        eg = self.v.ellenberg_gijswijt_saddle()
        self.assertAlmostEqual(eg["x0"], 0.5930703308, places=9)
        self.assertLess(abs(eg["poly_residual"]), 1e-14)
        self.assertLess(abs(eg["derivative"]), 1e-14)
        self.assertAlmostEqual(eg["c_eg"], 2.755104613, places=8)
        self.assertLess(eg["c_eg"], 2.756)
        for step in range(1, 1000):
            x_test = step / 1000.0
            val = (1.0 + x_test + x_test * x_test) / (x_test ** (2.0 / 3.0))
            self.assertGreaterEqual(val + 1e-14, eg["c_eg"])

        self.assertEqual(eg["c_6561_512_digits"], 779)
        self.assertAlmostEqual(eg["log10_c_6561_512"], 778.85404218, places=7)
        self.assertAlmostEqual(10.0 ** (eg["log10_c_6561_512"] - 778.0), 7.145657, places=5)
        self.assertAlmostEqual(eg["funsearch_product_root_512_1_8"], 2.181015465, places=8)

    def test_strassen_7_and_49_product_brent_equations_and_noncommutative_blocks(self) -> None:
        u2, v2, w2 = self.v.strassen_2x2_factors(planted_defect=False)
        self.assertEqual(self.v.verify_brent_equations(u2, v2, w2, 2), 64)
        u4, v4, w4 = self.v.kronecker_4x4_from_2x2(u2, v2, w2)
        self.assertEqual(len(u4), 49)
        self.assertEqual(self.v.verify_brent_equations(u4, v4, w4, 4), 4096)
        self.assertTrue(self.v.verify_noncommutative_block_recursion(u2, v2, w2, swap_factor_order=False))
        self.assertFalse(self.v.verify_noncommutative_block_recursion(u2, v2, w2, swap_factor_order=True))
        self.assertAlmostEqual(math.log(49.0) / math.log(4.0), math.log2(7.0), places=14)
        self.assertAlmostEqual(math.log(48.0) / math.log(4.0), 2.79248125, places=7)
        self.assertLess(math.log(48.0) / math.log(4.0), math.log2(7.0))

    def test_verifier_passes_clean_and_fails_planted_defect(self) -> None:
        clean = self.v.run_verification(planted_defect=False)
        self.assertEqual(clean["status"], "PASS")
        self.assertEqual(clean["default_slider"]["points_f3_n"], 6561)
        self.assertEqual(clean["default_slider"]["affine_lines_f3_n"], 7173360)

        defect = self.v.run_verification(planted_defect=True)
        self.assertEqual(defect["status"], "FAIL")
        self.assertFalse(defect["checks"]["pellegrino_20_cap_f3_4_line_free_and_1_saturated"])
        self.assertFalse(defect["checks"]["strassen_64_and_4096_brent_equations_and_noncommutative_blocks"])

        proc = subprocess.run(
            [sys.executable, str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc.returncode, 1)

    def test_negative_controls_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, "Collinear three-point line detected"):
            self.v.validate_cap_set_third_point([(0, 0, 0), (0, 0, 1), (0, 0, 2)], 3)
        with self.assertRaisesRegex(ValueError, "Triple sums to zero mod 3"):
            self.v.validate_cap_set_triples([(1, 2, 0), (2, 1, 0), (0, 0, 0)], 3)
        with self.assertRaisesRegex(ValueError, r"coordinates in \{0, 1, 2\}"):
            self.v.validate_cap_set_third_point([(0, 0, 3)], 3)
        with self.assertRaisesRegex(ValueError, r"coordinates in \{0, 1, 2\}"):
            self.v.validate_cap_set_third_point([(True, 0, 0)], 3)  # type: ignore[list-item]
        with self.assertRaisesRegex(ValueError, "Cap set points must be distinct"):
            self.v.validate_cap_set_third_point([(1, 1), (1, 1)], 2)
        with self.assertRaisesRegex(ValueError, "1 <= n <= 3"):
            self.v.exact_max_cap_f3(4)
        with self.assertRaisesRegex(ValueError, "1 <= n <= 3"):
            self.v.exact_max_cap_f3_zero_symmetry(4)
        u2, v2, w2 = self.v.strassen_2x2_factors()
        w2_bad = [list(r) for r in w2]
        w2_bad[0][0] += 1
        with self.assertRaisesRegex(ValueError, "Brent tensor identity failed on 4 of 64 equations"):
            self.v.verify_brent_equations(u2, v2, w2_bad, 2)
        with self.assertRaisesRegex(ValueError, "Matrix size m must be a positive integer"):
            self.v.verify_brent_equations([[1, 0, 0, 0]], [[1, 0, 0, 0]], [[1, 0, 0, 0]], -2)
        with self.assertRaisesRegex(ValueError, "Matrix size m must be a positive integer"):
            self.v.verify_brent_equations([[1]], [[1]], [[1]], True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "Each factor row must have 1 integer entries"):
            self.v.verify_brent_equations([[1.0]], [[1]], [[1]], 1)  # type: ignore[list-item]
        # Independent planted_defect test on validate_cap_set_third_point:
        non_origin_line = [(0, 0, 1), (1, 0, 1), (2, 0, 1)]
        with self.assertRaisesRegex(ValueError, "Collinear three-point line detected"):
            self.v.validate_cap_set_third_point(non_origin_line, 3, planted_defect=False)
        self.assertEqual(self.v.validate_cap_set_third_point(non_origin_line, 3, planted_defect=True), 3)
        with self.assertRaisesRegex(ValueError, "Collinear three-point line detected"):
            self.v.validate_cap_set_third_point(self.v.pellegrino_20_cap_f3_4(), 4, planted_defect=True)
        with self.assertRaisesRegex(ValueError, r"Dimension n must lie in \[3, 8\]"):
            self.v.evaluate_m03_js_model(2, 48)
        with self.assertRaisesRegex(ValueError, r"Dimension n must lie in \[3, 8\]"):
            self.v.evaluate_m03_js_model(2.6, 48)
        with self.assertRaisesRegex(ValueError, r"Dimension n must lie in \[3, 8\]"):
            self.v.evaluate_m03_js_model(8.4, 48)
        with self.assertRaisesRegex(ValueError, r"Scalar multiplication target R must lie in \[46, 49\]"):
            self.v.evaluate_m03_js_model(8, 45)
        with self.assertRaisesRegex(ValueError, r"Scalar multiplication target R must lie in \[46, 49\]"):
            self.v.evaluate_m03_js_model(8, 49.4)
        with self.assertRaisesRegex(ValueError, "Dimension n must be finite"):
            self.v.evaluate_m03_js_model(True, 48)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "Rank R must be finite"):
            self.v.evaluate_m03_js_model(8, float("nan"))
        # JS half-up rounding parity at .5 boundaries (4.5 -> 5, 46.5 -> 47)
        half = self.v.evaluate_m03_js_model(4.5, 46.5)
        self.assertEqual(half["n"], 5)
        self.assertEqual(half["R"], 47)

    def test_default_readouts_and_bilingual_node_browser_parity_for_m03(self) -> None:
        ref = self.v.evaluate_m03_js_model(8, 48)
        readouts = m03.FOLIO["readouts"]
        for idx in range(4):
            self.assertEqual(readouts[idx]["value"], ref["readouts"][idx])
            self.assertEqual(readouts[idx].get("value_es"), ref["readouts_es"][idx])
            self.assertTrue(readouts[idx].get("label_es"), f"readout {idx} missing label_es")
        self.assertIn("Fixed Text", readouts[2]["value"])
        self.assertIn("Fixed Text", readouts[3]["value"])
        self.assertIn("Texto fijo", readouts[2]["value_es"])
        self.assertIn("Texto fijo", readouts[3]["value_es"])

        found = _find_node_cmd()
        if not found:
            self.skipTest("Node runtime not found")
        node_cmd, env = found

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        cases = [(8, 48), (3, 49), (4, 48), (5, 47), (6, 47), (7, 49), (8, 46)]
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
    this.classList = {{ add() {{}}, remove() {{}} }};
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
  const liveBadge = new El('tp-m03-live-badge');
  const inlineAttrs = sliderRole ? {{ role: sliderRole }} : {{}};
  const nodes = {{
    'tp-math-prime': new El('tp-math-prime', '8', '1'),
    'tp-math-clause': new El('tp-math-clause', '48', '1'),
    'tp-math-prime-val': new El('tp-math-prime-val'),
    'tp-math-clause-val': new El('tp-math-clause-val'),
    'tp-inline-prime': new El('tp-inline-prime', 'n = 8', '1', inlineAttrs),
    'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
    'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
    'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
    'tp-readout-qed-box': new El('tp-readout-qed-box'),
    'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
    'tp-m03-svg-stage': new El('tp-m03-svg-stage', '', '1', {{
      'aria-label': 'Cap set growth corridor and 4x4 matrix multiplication product counts (illustration, not to scale)',
    }}),
    'tp-m03-upper-dot': new El('tp-m03-upper-dot'),
    'tp-m03-lower-dot': new El('tp-m03-lower-dot'),
    'tp-m03-svg-upper': new El('tp-m03-svg-upper'),
    'tp-m03-svg-lower': new El('tp-m03-svg-lower'),
    'tp-m03-svg-naive': new El('tp-m03-svg-naive'),
    'tp-m03-svg-strassen': new El('tp-m03-svg-strassen'),
    'tp-m03-alpha-bar': new El('tp-m03-alpha-bar', '', '1', {{ y: '90', height: '75' }}),
    'tp-m03-svg-alpha': new El('tp-m03-svg-alpha', 'R = 48', '1', {{ y: '82' }}),
    'tp-m03-svg-note': new El('tp-m03-svg-note'),
  }};
  globalThis.window = {{ location: {{ pathname: lang.startsWith('es') ? '/es-mx/math/m03/' : '/math/m03/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm03' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm03' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      return null;
    }},
    querySelectorAll: (sel) => (sel === '.tp-scrub' && sliderRole ? [nodes['tp-inline-prime']] : []),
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
    dotCx: nodes['tp-m03-upper-dot'].getAttribute('cx'),
    upperCy: nodes['tp-m03-upper-dot'].getAttribute('cy'),
    lowerCy: nodes['tp-m03-lower-dot'].getAttribute('cy'),
    svgAria: nodes['tp-m03-svg-stage'].getAttribute('aria-label'),
    svgUpper: nodes['tp-m03-svg-upper'].textContent,
    svgLower: nodes['tp-m03-svg-lower'].textContent,
    svgNaive: nodes['tp-m03-svg-naive'].textContent,
    alphaBarY: nodes['tp-m03-alpha-bar'].getAttribute('y'),
    alphaBarH: nodes['tp-m03-alpha-bar'].getAttribute('height'),
    svgAlphaY: nodes['tp-m03-svg-alpha'].getAttribute('y'),
    svgAlpha: nodes['tp-m03-svg-alpha'].textContent,
    svgNote: nodes['tp-m03-svg-note'].textContent,
    badge: liveBadge.textContent,
  }});
  const key = `${{lang}}:${{sliderRole || 'plain'}}`;
  out[key] = {{ init: snap(), rows: [] }};
  const pairs = {json.dumps(cases)};
  for (let idx = 0; idx < pairs.length; idx += 1) {{
    const [nVal, rVal] = pairs[idx];
    nodes['tp-math-prime'].value = String(nVal);
    nodes['tp-math-clause'].value = String(rVal);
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

        self.assertIsNone(data["en:plain"]["init"]["ariaNow"])
        self.assertIsNone(data["en:plain"]["init"]["ariaText"])

        for lang_key, is_es in (("en:slider", False), ("es-MX:slider", True)):
            init_got = data[lang_key]["init"]
            self.assertEqual(init_got["readouts"], ref["readouts_es" if is_es else "readouts"])
            self.assertEqual(init_got["ariaNow"], "8")
            self.assertEqual(
                init_got["ariaText"],
                ref["ariaValueText_es" if is_es else "ariaValueText_en"],
            )
            self.assertEqual(init_got["badge"], ref["badge_es" if is_es else "badge_en"])
            for (n_in, r_in), got in zip(cases, data[lang_key]["rows"]):
                want = self.v.evaluate_m03_js_model(n_in, r_in)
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
                    f"Mismatch at ({n_in}, {r_in}) lang={lang_key}",
                )
                self.assertEqual(got["alert"], want["alert"])
                self.assertEqual(got["dotCx"], want["dot_cx"])
                self.assertEqual(got["upperCy"], want["dot_upper_cy"])
                self.assertEqual(got["lowerCy"], want["dot_lower_cy"])
                self.assertLessEqual(float(got["lowerCy"]), 148.0)
                self.assertEqual(got["alphaBarH"], want["alpha_bar_h"])
                self.assertEqual(got["alphaBarY"], want["alpha_bar_y"])
                self.assertEqual(got["svgAlphaY"], want["alpha_text_y"])
                if r_in == 49:
                    self.assertEqual(got["alphaBarH"], "77")
                    self.assertEqual(got["alphaBarY"], "88")
                    self.assertEqual(got["svgAlphaY"], "80")
                self.assertEqual(got["badge"], want["badge_es" if is_es else "badge_en"])
                self.assertEqual(got["svgAlpha"], f"R = {r_in}")
                if is_es:
                    self.assertIn("(ilustración, sin escala)", got["svgAria"])
                    self.assertEqual(got["svgNote"], "Ilustración, sin escala")
                    self.assertEqual(got["svgNaive"], "Estándar: 64")
                    self.assertIn("(productos: 2.1810^n)", got["svgLower"])
                else:
                    self.assertIn("(illustration, not to scale)", got["svgAria"])
                    self.assertEqual(got["svgNote"], "Illustration, not to scale")
                    self.assertEqual(got["svgNaive"], "Naive: 64")
                    self.assertIn("(products: 2.1810^n)", got["svgLower"])

    def test_scite_cache_headlines_frontmatter_and_improve_word_budget(self) -> None:
        self.assertEqual(m03.FOLIO["date_published"], "2026-10-29")
        self.assertEqual(m03.FOLIO["current_edition"], "REV 1.4")
        self.assertEqual(m03.FOLIO["date_redated"], "2026-11-14")
        self.assertNotIn("governing_law_latex", m03.FOLIO)
        self.assertEqual(m03.FOLIO["primary_kernel"], "tools/folios/math/m03.py")
        self.assertEqual(m03.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(m03.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertTrue(VERIFIER.is_file())
        self.assertTrue(CHECKER_TXT.is_file())
        self.assertEqual(m03.PLATE_CAPTION["alt"], PLATE_ALTS["m03"])
        self.assertEqual(PLATE_CAPTIONS["m03"]["alt"], PLATE_ALTS["m03"])
        self.assertLessEqual(len(m03.PLATE_CAPTION["alt"]), 125)

        self.assertEqual(m03.FOLIO["scite"], m03.LONGFORM_DATA["scite"])
        self.assertEqual(m03.FOLIO["scite"]["fetched_on"], "2027-01-01")
        self.assertEqual(m03.FOLIO["scite"]["citing_publications"], 2752)
        self.assertEqual(m03.FOLIO["scite"]["mentioning"], 763)
        self.assertIn("(illustration, not data)", m03.META_3D[0])
        self.assertIn("(illustration, not to scale)", m03.LONGFORM_DATA["svg"])
        self.assertNotIn('font-size="11"', m03.LONGFORM_DATA["svg"])
        self.assertIn("Where the analogy stops:", m03.LONGFORM_DATA["act2_analogy"])
        self.assertIn("Donde termina la analogía:", m03.ES_TRANSLATION["act2_analogy_es"])
        self.assertFalse(m03.ES_TRANSLATION["act2_analogy_es"].startswith("Imagina"))

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.1038/s41586-023-06924-6",
            "doi:10.4007/annals.2017.185.1.8",
            "doi:10.4007/annals.2017.185.1.7",
            "doi:10.1007/bf02165411",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])
        scite_rec = cache["scite:10.1038/s41586-023-06924-6"]
        self.assertEqual(scite_rec["fetched"], "2027-01-01")
        self.assertEqual(scite_rec["citing_publications"], 2752)
        self.assertEqual(scite_rec["mentioning"], 763)

        hl = headlines.HEADLINES["m03"]
        self.assertIn(hl["support_en"].casefold(), m03.LONGFORM_DATA["act1_plain_bridge"].casefold())
        self.assertIn(hl["support_es"].casefold(), m03.ES_TRANSLATION["plain_es"].casefold())

        chron_rows = [" — ".join(r[1:]) for r in m03.LONGFORM_DATA["chronology"]]
        chron_es = json.loads((ROOT / "data" / "chronology-es.json").read_text(encoding="utf-8"))["m03"]
        self.assertEqual(set(chron_rows), set(chron_es))
        for en_line, es_line in chron_es.items():
            self.assertNotEqual(en_line, es_line)
            self.assertEqual(sorted(re.findall(r"\d+", en_line)), sorted(re.findall(r"\d+", es_line)))
            self.assertNotRegex(es_line, r"\busted(?:es)?\b")

        en_html = EN_HTML.read_text(encoding="utf-8")
        es_html = ES_HTML.read_text(encoding="utf-8")
        import html as _html
        es_no_badges = re.sub(r'\s*<a class="tp-scite-badge-link"[^>]*>.*?</a>', "", es_html)
        es_visible = " ".join(_html.unescape(re.sub(r"<[^>]+>", "", es_no_badges)).split())
        for en_line in chron_rows:
            self.assertIn(chron_es[en_line], es_visible)
        self.assertNotIn("frontier_ai_math_catalog.py", en_html)
        self.assertIn("tools/folios/math/m03.py", en_html)
        self.assertIn("skills/math/m03/verify_m03_capset_strassen.py", en_html)
        self.assertIn("Not independently verified", en_html)
        self.assertIn("Sin verificación independiente", es_html)

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_m03_capset_strassen.py", skill_txt)
        self.assertNotIn("No script in this repository recomputes them yet", skill_txt)

        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_html, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_html, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        # Strict <p\b> visible prose words (excluding <pre>/<picture>/<progress>): strictly shorter than 2,414 EN / 2,553 ES
        en_clean = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", en_html, flags=re.S)
        es_clean = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", es_html, flags=re.S)
        en_p_only = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", en_clean, re.S))
        es_p_only = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", es_clean, re.S))
        self.assertLess(en_p_only, 2414, f"EN visible <p> words ({en_p_only}) must be shorter than 2,414")
        self.assertLess(es_p_only, 2553, f"ES visible <p> words ({es_p_only}) must be shorter than 2,553")
        self.assertGreaterEqual(en_words, 2700)
        self.assertLess(en_words, 5187)
        self.assertGreaterEqual(es_words, 2700)
        self.assertLess(es_words, 5174)
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
