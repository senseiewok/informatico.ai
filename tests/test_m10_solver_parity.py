"""Folio M.10: standalone verifier parity, F_2 7-vertex flag 2-skeleton homology and Euler-Poincare
checks, Edelsbrunner-Letscher-Zomorodian 2D Vietoris-Rips persistence pairing on the 10-point ring
(r_1 = 35.54 px, 4-hop death r_4 = 109.37 px) and 15-point figure-8, named negative controls,
bilingual Node ES-module solver parity, Scite cache sync, distillation & analogy-limit checks,
and improve-mode word-count reduction bounds."""
from __future__ import annotations

from html.parser import HTMLParser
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

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from tools.folios import PLATE_CAPTIONS, headlines  # noqa: E402
from tools.folios.math import m10  # noqa: E402
from tools.folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m10" / "verify_m10_persistent_homology.py"
SKILL_MD = ROOT / "skills" / "math" / "m10" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_m10_persistent_homology.py.txt"
EN_HTML = ROOT / "src" / "math" / "m10" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m10" / "index.html"


class _ParagraphCounter(HTMLParser):
    """HTMLParser-based <p> word and paragraph counter (skips <script> and <style>)."""

    def __init__(self) -> None:
        super().__init__()
        self._in_p = 0
        self._skip = 0
        self._buf: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ("script", "style"):
            self._skip += 1
        elif tag == "p" and not self._skip:
            self._in_p += 1
            if self._in_p == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self._skip:
            self._skip -= 1
        elif tag == "p" and self._in_p:
            self._in_p -= 1
            if self._in_p == 0:
                txt = " ".join("".join(self._buf).split())
                if txt:
                    self.paragraphs.append(txt)

    def handle_data(self, data: str) -> None:
        if self._in_p and not self._skip:
            self._buf.append(data)


def _count_visible_p(path: Path) -> tuple[int, int]:
    parser = _ParagraphCounter()
    parser.feed(path.read_text(encoding="utf-8"))
    return len(parser.paragraphs), sum(len(p.split()) for p in parser.paragraphs)


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m10_persistent_homology", VERIFIER)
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


class M10SolverParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_flag_7v_homology_and_elz_vr_ring_and_fig8_barcodes(self) -> None:
        f7 = self.v.evaluate_flag_7v_skeleton(planted_defect=False)
        self.assertEqual(f7["vertices"], 7)
        self.assertEqual(f7["edges"], 10)
        self.assertEqual(f7["triangles"], 1)
        self.assertEqual(f7["tetrahedra"], 0)
        self.assertEqual(f7["unique_flag_triangle"], [0, 1, 2])
        self.assertTrue(f7["three_chordless_4_cycles_verified"])
        self.assertTrue(f7["chain_nilpotent_d1_d2_zero"])
        self.assertEqual(f7["rank_d1"], 6)
        self.assertEqual(f7["rank_d2"], 1)
        self.assertEqual(f7["union_find_components"], 1)
        self.assertEqual(f7["betti_0"], 1)
        self.assertEqual(f7["betti_1"], 3)
        self.assertEqual(f7["betti_2"], 0)
        self.assertEqual(f7["euler_chi"], -2)
        self.assertEqual(f7["euler_betti_alternation"], -2)
        self.assertTrue(f7["non_vr_planar_witness"]["abstract_not_2d_vr"])

        ring_pts = self.v.build_ring_10pt()
        ring_elz = self.v.elz_vr_persistence_2skeleton(ring_pts, planted_defect=False)
        self.assertEqual(ring_elz["essential_h0_count"], 1)
        self.assertEqual(ring_elz["finite_h0_count"], 9)
        self.assertEqual(len(ring_elz["h1_bars_px"]), 1)
        b_ring, d_ring = ring_elz["h1_bars_px"][0]
        self.assertAlmostEqual(b_ring, 115.0 * math.sin(math.pi / 10.0), places=5)
        self.assertAlmostEqual(d_ring, 115.0 * math.sin(2.0 * math.pi / 5.0), places=5)
        # 2-hop (67.60 px) and 3-hop (93.04 px) triangles retract onto an annulus: beta_1 stays 1 at r = 80 px!
        self.assertEqual(self.v.vr_betti_slice(ring_pts, 80.0)["beta_1"], 1)
        self.assertEqual(self.v.vr_betti_slice(ring_pts, 120.0)["beta_1"], 0)

        fig8_pts = self.v.build_fig8_15pt()
        fig8_elz = self.v.elz_vr_persistence_2skeleton(fig8_pts, planted_defect=False)
        self.assertEqual(fig8_elz["essential_h0_count"], 1)
        self.assertEqual(len(fig8_elz["h1_bars_px"]), 2)
        self.assertEqual(self.v.vr_betti_slice(fig8_pts, 48.0)["beta_1"], 2)

    def test_verifier_passes_clean_and_fails_planted_defect(self) -> None:
        clean = self.v.run_verification(planted_defect=False)
        self.assertEqual(clean["status"], "PASS")
        self.assertEqual(clean["failures"], [])
        self.assertAlmostEqual(clean["default_slider"]["longest_h1_diag_dist_nm"], 39.0, places=9)

        defect = self.v.run_verification(planted_defect=True)
        self.assertEqual(defect["status"], "FAIL")
        self.assertFalse(defect["checks"]["flag_7v_chain_nilpotency_d1_d2_zero"])
        self.assertFalse(defect["checks"]["ring_10pt_elz_h1_birth_r1_and_4hop_death_r4"])

        proc = subprocess.run(
            [sys.executable, str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc.returncode, 1)

    def test_negative_controls_raise_named_errors(self) -> None:
        self.assertEqual(self.v._js_to_fixed(-0.2, 1), "-0.2")
        self.assertEqual(self.v._js_to_fixed(-2.3, 1), "-2.3")
        self.assertEqual(self.v._js_to_fixed(-0.01, 1), "0.0")
        with self.assertRaisesRegex(ValueError, r"Chain nilpotency violated:.*!= 0 \(mod 2\)"):
            self.v.verify_chain_nilpotency([[1, 1], [1, 0]], [[1], [1]])
        with self.assertRaisesRegex(ValueError, "F_2 matrix dimension mismatch"):
            self.v.f2_matmul([[1, 0]], [[1]])
        with self.assertRaisesRegex(ValueError, r"Filtration scale eps_nm must lie in \[15\.0, 140\.0\] nm"):
            self.v.evaluate_m10_slider(10.0, 0.08)
        with self.assertRaisesRegex(ValueError, r"Filtration scale eps_nm must lie in \[15\.0, 140\.0\] nm"):
            self.v.evaluate_m10_slider(145.0, 0.08)
        with self.assertRaisesRegex(ValueError, r"Jitter index sigma_dimless must lie in \[0\.02, 0\.35\]"):
            self.v.evaluate_m10_slider(65.0, 0.01)
        with self.assertRaisesRegex(ValueError, r"Jitter index sigma_dimless must lie in \[0\.02, 0\.35\]"):
            self.v.evaluate_m10_slider(65.0, 0.40)
        with self.assertRaisesRegex(ValueError, "Filtration scale eps_nm must be finite"):
            self.v.evaluate_m10_slider(True, 0.08)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "Jitter index sigma_dimless must be finite"):
            self.v.evaluate_m10_slider(65.0, float("nan"))

    def test_default_readouts_and_bilingual_node_browser_parity_for_m10(self) -> None:
        ref = self.v.evaluate_m10_slider(65.0, 0.08)
        readouts = m10.FOLIO["readouts"]
        for idx in range(4):
            self.assertEqual(readouts[idx]["value"], ref["readouts"][idx])
            self.assertEqual(readouts[idx].get("value_es"), ref["readouts_es"][idx])
            self.assertTrue(readouts[idx].get("label_es"), f"readout {idx} missing label_es")
        for sl_idx, sl in enumerate(m10.FOLIO["sliders"]):
            self.assertTrue(sl.get("label_es"), f"slider {sl_idx} missing label_es")
        self.assertIn("Fixed Text", readouts[0]["value"])
        self.assertIn("Fixed Text", readouts[3]["value"])
        self.assertEqual(len(m10.LONGFORM_DATA["walkthrough"]), 3)
        self.assertIn("why_it_matters", m10.LONGFORM_DATA)

        found = _find_node_cmd()
        if not found:
            self.skipTest("Node runtime not found")
        node_cmd, env = found

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        cases = [
            (65.0, 0.08, 65.0, 0.08),
            (15.0, 0.02, 15.0, 0.02),
            (35.0, 0.05, 35.0, 0.05),
            (40.0, 0.10, 40.0, 0.10),
            (50.0, 0.14, 50.0, 0.14),
            (70.0, 0.18, 70.0, 0.18),
            (75.0, 0.22, 75.0, 0.22),
            (95.0, 0.26, 95.0, 0.26),
            (115.0, 0.30, 115.0, 0.30),
            (140.0, 0.35, 140.0, 0.35),
            # Off-step rounding, out-of-range clamping, and non-finite fallbacks
            (67.6, 0.086, 70.0, 0.09),
            ("0", "-1", 15.0, 0.02),
            ("999", "5", 140.0, 0.35),
            ("NaN", "NaN", 65.0, 0.08),
            ("", "", 65.0, 0.08),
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
  const liveBadge = new El('tp-m10-live-badge');
  const pCapSpan = new El('tp-m10-p-cap', 'Simplicial Filtration Scale');
  const cCapSpan = new El('tp-m10-c-cap', 'Point-Cloud Perturbation Noise');
  const inlineAttrs = sliderRole ? {{ role: sliderRole }} : {{}};
  const nodes = {{
    'tp-math-prime': new El('tp-math-prime', '65.0', '5.0'),
    'tp-math-clause': new El('tp-math-clause', '0.08', '0.01'),
    'tp-math-prime-val': new El('tp-math-prime-val'),
    'tp-math-clause-val': new El('tp-math-clause-val'),
    'tp-inline-prime': new El('tp-inline-prime', '65.0 nm', '5.0', inlineAttrs),
    'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
    'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
    'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
    'tp-readout-qed-box': new El('tp-readout-qed-box'),
    'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
    'tp-m10-svg-stage': new El('tp-m10-svg-stage', '', '1', {{
      'aria-label': 'Abstract combinatorial 7-vertex flag 2-skeleton (|V|=7, |E|=10, |F|=1, beta_0=1, beta_1=3, chi=-2) and schematic H0/H1 persistence barcode diagram (illustration, not data)',
    }}),
    'tp-m10-h1-bar-main': new El('tp-m10-h1-bar-main'),
    'tp-m10-h1-bar-mid': new El('tp-m10-h1-bar-mid'),
    'tp-m10-h1-bar-short': new El('tp-m10-h1-bar-short'),
    'tp-m10-eps-scan': new El('tp-m10-eps-scan'),
    'tp-m10-svg-left-head': new El('tp-m10-svg-left-head'),
    'tp-m10-svg-betti-text': new El('tp-m10-svg-betti-text'),
    'tp-m10-svg-right-head': new El('tp-m10-svg-right-head'),
    'tp-m10-svg-bar-note': new El('tp-m10-svg-bar-note'),
    'tp-m10-stab-text': new El('tp-m10-stab-text'),
  }};
  globalThis.window = {{ location: {{ pathname: lang.startsWith('es') ? '/es-mx/math/m10/' : '/math/m10/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm10' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm10' }};
      if (sel === 'label[for="tp-math-prime"] span:first-child') return pCapSpan;
      if (sel === 'label[for="tp-math-clause"] span:first-child') return cCapSpan;
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  initPlateSolvers();
  const snap = () => ({{
    pCap: pCapSpan.textContent,
    cCap: cCapSpan.textContent,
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
    scanX1: nodes['tp-m10-eps-scan'].getAttribute('x1'),
    scanX2: nodes['tp-m10-eps-scan'].getAttribute('x2'),
    barOps: [
      nodes['tp-m10-h1-bar-main'].getAttribute('stroke-opacity'),
      nodes['tp-m10-h1-bar-mid'].getAttribute('stroke-opacity'),
      nodes['tp-m10-h1-bar-short'].getAttribute('stroke-opacity'),
    ],
    svgAria: nodes['tp-m10-svg-stage'].getAttribute('aria-label'),
    svgLeftHead: nodes['tp-m10-svg-left-head'].textContent,
    svgRightHead: nodes['tp-m10-svg-right-head'].textContent,
    svgBarNote: nodes['tp-m10-svg-bar-note'].textContent,
    svgBetti: nodes['tp-m10-svg-betti-text'].textContent,
    svgStab: nodes['tp-m10-stab-text'].textContent,
    badge: liveBadge.textContent,
  }});
  const key = `${{lang}}:${{sliderRole || 'plain'}}`;
  out[key] = {{ init: snap(), rows: [] }};
  const pairs = {json.dumps([[c[0], c[1]] for c in cases])};
  for (let idx = 0; idx < pairs.length; idx += 1) {{
    const [eVal, sVal] = pairs[idx];
    nodes['tp-math-prime'].value = String(eVal);
    nodes['tp-math-clause'].value = String(sVal);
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
            self.assertEqual(init_got["ariaNow"], "65.0")
            self.assertEqual(
                init_got["ariaText"],
                ref["ariaValueText_es" if is_es else "ariaValueText_en"],
            )
            for (e_in, s_in, e_exp, s_exp), got in zip(cases, data[lang_key]["rows"]):
                want = self.v.evaluate_m10_slider(e_exp, s_exp)
                self.assertEqual(got["pCap"], want["pCap_es" if is_es else "pCap_en"])
                self.assertEqual(got["cCap"], want["cCap_es" if is_es else "cCap_en"])
                self.assertEqual(got["pLabel"], want["pLabel"])
                self.assertEqual(got["cLabel"], want["cLabel"])
                self.assertEqual(got["inlineP"], want["inlineP_es" if is_es else "inlineP_en"])
                self.assertEqual(got["ariaNow"], want["ariaValueNow"])
                self.assertEqual(
                    got["ariaText"],
                    want["ariaValueText_es" if is_es else "ariaValueText_en"],
                )
                self.assertEqual(
                    got["readouts"],
                    want["readouts_es" if is_es else "readouts"],
                    f"Mismatch at ({e_in}, {s_in}) lang={lang_key}",
                )
                self.assertEqual(got["alert"], "false")
                self.assertEqual(got["scanX1"], want["scan_x_px"])
                self.assertEqual(got["scanX2"], want["scan_x_px"])
                self.assertEqual(got["barOps"], want["bar_opacities"])
                self.assertEqual(got["svgLeftHead"], want["svg_left_head_es" if is_es else "svg_left_head_en"])
                self.assertEqual(got["svgRightHead"], want["svg_right_head_es" if is_es else "svg_right_head_en"])
                self.assertEqual(got["svgBarNote"], want["svg_bar_note_es" if is_es else "svg_bar_note_en"])
                self.assertEqual(got["svgBetti"], want["svg_betti_es" if is_es else "svg_betti_en"])
                self.assertEqual(got["svgStab"], want["svg_stab_es" if is_es else "svg_stab_en"])
                self.assertLessEqual(len(got["svgLeftHead"]), 56)
                self.assertLessEqual(len(got["svgStab"]), 62)
                self.assertEqual(got["badge"], want["badge_es" if is_es else "badge_en"])
                if is_es:
                    self.assertIn("(ilustración, no datos)", got["svgAria"])
                else:
                    self.assertIn("(illustration, not data)", got["svgAria"])

    def test_scite_cache_headlines_analogy_limits_and_improve_word_budget(self) -> None:
        self.assertEqual(m10.FOLIO["date_published"], "2026-11-03")
        self.assertEqual(m10.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(m10.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(
            m10.FOLIO["primary_kernel"],
            "skills/math/m10/verify_m10_persistent_homology.py",
        )
        self.assertTrue((ROOT / m10.FOLIO["primary_kernel"]).is_file())
        self.assertTrue(VERIFIER.is_file())
        self.assertTrue(CHECKER_TXT.is_file())
        self.assertEqual(m10.PLATE_CAPTION["alt"], PLATE_ALTS["m10"])
        self.assertEqual(PLATE_CAPTIONS["m10"]["alt"], PLATE_ALTS["m10"])
        self.assertEqual(m10.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["m10"])
        self.assertLessEqual(len(m10.PLATE_CAPTION["alt"]), 125)

        sc = m10.FOLIO["scite"]
        self.assertEqual(sc, m10.LONGFORM_DATA["scite"])
        self.assertEqual(sc["fetched_on"], "2026-12-31")
        self.assertEqual(sc["citing_publications"], 2910)
        self.assertEqual(sc["total_smart_citations"], 2350)
        self.assertEqual(sc["mentioning"], 2340)
        self.assertEqual(
            sc["supporting"] + sc["mentioning"] + sc["contrasting"] + sc["unclassified"],
            sc["total_smart_citations"],
        )
        if sc["unclassified"] > 0:
            self.assertNotIn(f"{sc['total_smart_citations']:,} classified citation", sc["summary"])
        self.assertIn("2,350 smart-citation statements", sc["summary"])
        self.assertIn("(illustration, not data)", m10.META_3D[0])
        self.assertIn("(illustration, not data)", m10.LONGFORM_DATA["svg"])
        self.assertIn("Where the analogy stops:", m10.LONGFORM_DATA["act2_analogy"])
        self.assertIn("Donde termina la analogía:", m10.ES_TRANSLATION["act2_analogy_es"])

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.1007/s00454-002-2885-2",
            "doi:10.1007/s00454-006-1276-5",
            "doi:10.1090/s0273-0979-09-01249-x",
            "doi:10.1126/science.1223012",
            "doi:10.1002/2015wr017937",
            "doi:10.1007/s41468-021-00071-5",
            "doi:10.1162/qss_a_00146",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])
        scite_rec = cache["scite:10.1007/s00454-002-2885-2"]
        self.assertEqual(scite_rec["fetched"], "2026-12-31")
        self.assertEqual(scite_rec["citing_publications"], 2910)
        self.assertEqual(scite_rec["total_smart_citations"], 2350)

        hl = headlines.HEADLINES["m10"]
        self.assertIn(hl["support_en"], m10.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], m10.ES_TRANSLATION["plain_es"])

        en_html = EN_HTML.read_text(encoding="utf-8")
        es_html = ES_HTML.read_text(encoding="utf-8")
        for html_doc in (en_html, es_html):
            stage_m = re.search(r'<svg class="tp-svg-stage"[^>]*>', html_doc)
            self.assertIsNotNone(stage_m)
            self.assertIn('data-plain-chart="1"', stage_m.group(0))
        self.assertIn("skills/math/m10/verify_m10_persistent_homology.py", en_html)
        self.assertNotIn("tools/discovery/frontier_ai_math_catalog.py", en_html)
        self.assertNotIn("tools/discovery/frontier_ai_math_catalog.py", es_html)
        self.assertIn("(illustration, not data)", en_html)
        self.assertIn("Where the analogy stops:", en_html)
        self.assertIn("Donde termina la analogía:", es_html)

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_m10_persistent_homology.py", skill_txt)
        self.assertNotIn("No script in this repository recomputes them yet", skill_txt)

        en_p_count, en_p_words = _count_visible_p(EN_HTML)
        es_p_count, es_p_words = _count_visible_p(ES_HTML)
        # Improve mode: strictly shorter than pre-run HTMLParser baselines (2,640 EN / 3,047 ES)
        self.assertLess(en_p_words, 2640, f"EN visible <p> words ({en_p_words}) must be < 2,640")
        self.assertLess(es_p_words, 3047, f"ES visible <p> words ({es_p_words}) must be < 3,047")
        self.assertGreaterEqual(en_p_count, 52)
        self.assertGreaterEqual(es_p_count, 52)
        declared_wc = int(m10.FOLIO["word_count"].split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_p_words - declared_wc), 60)


if __name__ == "__main__":
    unittest.main()
