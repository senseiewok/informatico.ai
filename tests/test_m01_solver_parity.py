"""Folio M.01: standalone verifier parity, Shimura genus vs P^1(Z/NZ) coset-cycle verification,
Frey u=2 Weierstrass minimality, named negative controls, bilingual Node ES-module solver parity,
Scite cache sync, claim-strength clearance, and improve-mode word-count reduction bounds."""
from __future__ import annotations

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
from tools.folios.math import m01  # noqa: E402
from tools.folios.plate_alts import PLATE_ALTS  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m01" / "verify_m01_modularity_genus.py"
SKILL_MD = ROOT / "skills" / "math" / "m01" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_m01_modularity_genus.py.txt"
EN_HTML = ROOT / "src" / "math" / "m01" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m01" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m01_modularity_genus", VERIFIER)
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


class M01SolverParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_shimura_genus_matches_projective_line_cosets_and_frey_u2_weierstrass(self) -> None:
        zero_levels: list[int] = []
        for n_val in range(2, 38):
            m_a = self.v.shimura_cusp_dim_exact(n_val)
            m_b = self.v.projective_line_cosets_dim(n_val)
            self.assertTrue(m_a["integral_nonneg"], f"Non-integral genus at N={n_val}")
            self.assertEqual(
                (m_a["N"], m_a["mu"], m_a["nu2"], m_a["nu3"], m_a["nu_inf"], m_a["dim"]),
                (m_b["N"], m_b["mu"], m_b["nu2"], m_b["nu3"], m_b["nu_inf"], m_b["dim"]),
                f"Method A vs Method B mismatch at N={n_val}",
            )
            if m_a["dim"] == 0:
                zero_levels.append(n_val)

        self.assertEqual(zero_levels, [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 18, 25])
        self.assertEqual(self.v.shimura_cusp_dim_exact(2)["dim"], 0)
        self.assertEqual(self.v.shimura_cusp_dim_exact(11)["dim"], 1)
        self.assertEqual(self.v.shimura_cusp_dim_exact(12)["nu_inf"], 6)
        self.assertEqual(self.v.shimura_cusp_dim_exact(12)["dim"], 0)
        self.assertEqual(self.v.shimura_cusp_dim_exact(23)["dim"], 2)
        self.assertEqual(self.v.shimura_cusp_dim_exact(30)["dim"], 3)
        self.assertEqual(self.v.shimura_cusp_dim_exact(37)["dim"], 2)

        for p_val, want_v2 in ((5, 2), (7, 6), (11, 14)):
            frey = self.v.evaluate_frey_u2_weierstrass(p_val)
            self.assertTrue(frey["minimal_semistable_at_2"])
            self.assertTrue(frey["u2_scaling_identities_ok"])
            self.assertTrue(frey["v2_matches_2p_v2b_minus_8"])
            self.assertEqual(frey["v2_c4"], 0)
            self.assertEqual(frey["v2_delta_minimal"], want_v2)

    def test_verifier_passes_clean_and_fails_planted_defect(self) -> None:
        clean = self.v.run_verification(planted_defect=False)
        self.assertEqual(clean["status"], "PASS")
        self.assertEqual(clean["first_nonzero_level"], 11)
        self.assertEqual(clean["level_12"]["nu_inf"], 6)
        self.assertEqual(clean["level_12"]["dim"], 0)

        defect = self.v.run_verification(planted_defect=True)
        self.assertEqual(defect["status"], "FAIL")
        self.assertFalse(defect["checks"]["shimura_matches_projective_line_cosets_2_to_37"])
        self.assertFalse(defect["checks"]["shimura_genus_integral_across_2_to_37"])
        self.assertEqual(defect["level_12"]["nu_inf"], 4)
        self.assertEqual(defect["level_12"]["dim"], 1)

        proc = subprocess.run(
            [sys.executable, str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc.returncode, 1)

    def test_negative_controls_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"Pythagorean triple 3\^2 \+ 4\^2 = 5\^2 exists at p=2"):
            self.v.evaluate_frey_u2_weierstrass(2)
        with self.assertRaisesRegex(ValueError, r"u=2 Weierstrass model is non-integral at p=3: a2=2, a4=1/2"):
            self.v.evaluate_frey_u2_weierstrass(3)
        with self.assertRaisesRegex(ValueError, r"u=2 Weierstrass model is non-integral at p=6: a2=31/2"):
            self.v.evaluate_frey_u2_weierstrass(6)
        with self.assertRaisesRegex(ValueError, r"Frey normalization requires gcd\(a,b,c\)=1, 2\|b, and a == -1 \(mod 4\)"):
            self.v.evaluate_frey_u2_weierstrass(5, a=2, b=-1, c=1)
        with self.assertRaisesRegex(ValueError, r"Frey normalization requires gcd\(a,b,c\)=1, 2\|b, and a == -1 \(mod 4\)"):
            self.v.evaluate_frey_u2_weierstrass(5, a=-1, b=2, c=2)
        with self.assertRaisesRegex(ValueError, r"Coefficient a must be an integer"):
            self.v.evaluate_frey_u2_weierstrass(5, a=True, b=2)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"Exponent p must lie in \[2, 11\]"):
            self.v.evaluate_m01_slider(12, 2)
        with self.assertRaisesRegex(ValueError, r"Modular level N must lie in \[2, 37\]"):
            self.v.evaluate_m01_slider(5, 38)
        with self.assertRaisesRegex(ValueError, "Exponent p must be finite"):
            self.v.evaluate_m01_slider(True, 2)  # type: ignore[arg-type]

    def test_default_readouts_and_bilingual_node_browser_parity_for_m01(self) -> None:
        ref = self.v.evaluate_m01_slider(5, 2)
        readouts = m01.FOLIO["readouts"]
        for idx in range(4):
            self.assertEqual(readouts[idx]["value"], ref["readouts"][idx])
            self.assertEqual(readouts[idx].get("value_es"), ref["readouts_es"][idx])
            self.assertTrue(readouts[idx].get("label_es"), f"readout {idx} missing label_es")
        self.assertIn("Fixed Text", readouts[2]["value"])
        self.assertIn("Fixed Text", readouts[3]["value"])
        self.assertEqual(len(m01.LONGFORM_DATA["walkthrough"]), 3)
        self.assertIn("why_it_matters", m01.LONGFORM_DATA)

        found = _find_node_cmd()
        if not found:
            self.skipTest("Node runtime not found")
        node_cmd, env = found

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        cases = [
            (5, 2),
            (2, 2),
            (2.5, 10.5),
            (3, 2),
            (4, 4),
            (6, 9),
            (7, 11),
            (8, 12),
            (9, 25),
            (10, 36),
            (11, 37),
        ]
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
  const liveBadge = new El('tp-m01-live-badge');
  const inlineAttrs = sliderRole ? {{ role: sliderRole }} : {{}};
  const nodes = {{
    'tp-math-prime': new El('tp-math-prime', '5', '1'),
    'tp-math-clause': new El('tp-math-clause', '2', '1'),
    'tp-math-prime-val': new El('tp-math-prime-val'),
    'tp-math-clause-val': new El('tp-math-clause-val'),
    'tp-inline-prime': new El('tp-inline-prime', 'p = 5', '1', inlineAttrs),
    'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
    'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
    'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
    'tp-readout-qed-box': new El('tp-readout-qed-box'),
    'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
    'tp-svg-stage-4': new El('tp-svg-stage-4'),
    'tp-svg-stage-5': new El('tp-svg-stage-5'),
    'tp-math-svg-title': new El('tp-math-svg-title'),
    'tp-m01-svg-note': new El('tp-m01-svg-note'),
    'tp-m01-peak-unbridged': new El('tp-m01-peak-unbridged'),
    'tp-m01-peak-bridged': new El('tp-m01-peak-bridged'),
  }};
  globalThis.window = {{ location: {{ pathname: lang.startsWith('es') ? '/es-mx/math/m01/' : '/math/m01/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm01' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm01' }};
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
    stage4R: nodes['tp-svg-stage-4'].getAttribute('r'),
    stage5R: nodes['tp-svg-stage-5'].getAttribute('r'),
    stage5Fill: nodes['tp-svg-stage-5'].getAttribute('fill'),
    svgTitle: nodes['tp-math-svg-title'].textContent,
    svgNote: nodes['tp-m01-svg-note'].textContent,
    peakUnbridged: nodes['tp-m01-peak-unbridged'].textContent,
    peakBridged: nodes['tp-m01-peak-bridged'].textContent,
    badge: liveBadge.textContent,
  }});
  const key = `${{lang}}:${{sliderRole || 'plain'}}`;
  out[key] = {{ init: snap(), rows: [] }};
  const pairs = {json.dumps(cases)};
  for (let idx = 0; idx < pairs.length; idx += 1) {{
    const [pVal, nVal] = pairs[idx];
    nodes['tp-math-prime'].value = String(pVal);
    nodes['tp-math-clause'].value = String(nVal);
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
            for (p_in, n_in), got in zip(cases, data[lang_key]["rows"]):
                want = self.v.evaluate_m01_slider(p_in, n_in)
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
                    f"Mismatch at ({p_in}, {n_in}) lang={lang_key}",
                )
                self.assertEqual(got["alert"], want["alert"])
                self.assertEqual(got["stage4R"], want["stage4R"])
                self.assertEqual(got["stage5R"], want["stage5R"])
                self.assertEqual(got["stage5Fill"], want["stage5Fill"])
                self.assertEqual(got["badge"], want["badge_es" if is_es else "badge_en"])
                if is_es:
                    self.assertIn("Diagrama de cinco etapas", got["svgTitle"])
                    self.assertEqual(got["svgNote"], "Ilustración, no datos")
                    self.assertIn("valor ilustrativo", got["peakUnbridged"])
                else:
                    self.assertIn("Five-stage Fermat modularity", got["svgTitle"])
                    self.assertEqual(got["svgNote"], "Illustration, not data")
                    self.assertIn("model value", got["peakUnbridged"])

    def test_scite_cache_headlines_svg_and_improve_word_budget(self) -> None:
        self.assertEqual(m01.FOLIO["date_published"], "2026-10-18")
        self.assertEqual(m01.FOLIO["current_edition"], "REV 1.5")
        self.assertEqual(m01.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m01.FOLIO["primary_kernel"], "tools/folios/math/m01.py")
        self.assertEqual(m01.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(m01.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertTrue(VERIFIER.is_file())
        self.assertTrue(CHECKER_TXT.is_file())
        self.assertEqual(m01.PLATE_CAPTION["alt"], PLATE_ALTS["m01"])
        self.assertEqual(PLATE_CAPTIONS["m01"]["alt"], PLATE_ALTS["m01"])
        self.assertLessEqual(len(m01.PLATE_CAPTION["alt"]), 125)

        self.assertEqual(m01.FOLIO["scite"], m01.LONGFORM_DATA["scite"])
        self.assertEqual(m01.FOLIO["scite"]["fetched_on"], "2026-11-30")
        self.assertEqual(m01.FOLIO["scite"]["citing_publications"], 2279)
        self.assertEqual(m01.FOLIO["scite"]["mentioning"], 1306)
        self.assertIn("(illustration, not data)", m01.META_3D[0])
        self.assertNotIn("Frey → QED", m01.META_3D[1])
        self.assertIn("(illustration, not data)", m01.LONGFORM_DATA["svg"])
        self.assertIn('id="tp-svg-stage-4"', m01.LONGFORM_DATA["svg"])
        self.assertIn('id="tp-svg-stage-5"', m01.LONGFORM_DATA["svg"])
        self.assertNotIn("5. QED", m01.LONGFORM_DATA["svg"])

        next_lines = json.loads((ROOT / "data" / "next-lines.json").read_text(encoding="utf-8"))
        self.assertNotRegex(next_lines["m01"]["en"], r"\bprov(?:e|es|ed|en|ing)\b", next_lines["m01"]["en"])

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.2307/2118559",
            "doi:10.2307/2118560",
            "doi:10.1006/jcss.2001.1774",
            "doi:10.1145/3372885.3373824",
            "doi:10.1126/science.ade2216",
            "doi:10.1162/qss_a_00146",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])
        scite_rec = cache["scite:10.2307/2118559"]
        self.assertEqual(scite_rec["fetched"], "2026-11-30")
        self.assertEqual(scite_rec["citing_publications"], 2279)
        self.assertEqual(scite_rec["mentioning"], 1306)

        hl = headlines.HEADLINES["m01"]
        self.assertIn(hl["support_en"], m01.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], m01.ES_TRANSLATION["plain_es"])

        en_html = EN_HTML.read_text(encoding="utf-8")
        es_html = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("skills/math/m01/verify_m01_modularity_genus.py", en_html)
        self.assertIn("(illustration, not data)", en_html)
        self.assertIn("(illustration, not data)", es_html)
        self.assertIn('id="tp-svg-stage-4"', en_html)
        self.assertIn('id="tp-svg-stage-5"', en_html)
        self.assertNotIn(">5. QED<", en_html)
        self.assertNotIn(">5. QED<", es_html)
        self.assertNotIn("29,511-page", en_html)
        self.assertIn("29,511 theorem pages", en_html)
        self.assertIn("29,511 páginas de teoremas", es_html)
        self.assertIn("would refute the Exponential Time Hypothesis", en_html)
        self.assertIn("refutaría la Hipótesis del Tiempo Exponencial", es_html)
        self.assertIn("espacio cuspidal nulo", es_html)
        self.assertIn("Diagrama de cinco etapas", es_html)

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_m01_modularity_genus.py", skill_txt)
        self.assertNotIn("No script in this repository recomputes them yet", skill_txt)

        en_clean = re.sub(r"<(script|style|svg|pre|math)\b.*?</\1>", " ", en_html, flags=re.S)
        es_clean = re.sub(r"<(script|style|svg|pre|math)\b.*?</\1>", " ", es_html, flags=re.S)
        en_paras = re.findall(r"<p\b[^>]*>(.*?)</p>", en_clean, re.S)
        es_paras = re.findall(r"<p\b[^>]*>(.*?)</p>", es_clean, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        # <p\b> boundary and <pre>/<svg> stripping prevent non-prose blocks from inflating en_words
        self.assertLess(en_words, sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p[^>]*>(.*?)</p>", en_html, re.S)))
        # Improve mode: strictly shorter than pre-run <p\b> baselines (2,889 EN / 2,903 ES) and >= 2,700 floor
        self.assertGreaterEqual(en_words, 2700)
        self.assertLess(en_words, 2889, f"EN <p> words ({en_words}) must be strictly shorter than 2,889")
        self.assertGreaterEqual(es_words, 2700)
        self.assertLess(es_words, 2903, f"ES <p> words ({es_words}) must be strictly shorter than 2,903")
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
