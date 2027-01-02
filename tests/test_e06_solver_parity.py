"""Folio E.06: the numbers the page prints follow from its formulas, the offline verifier
passes and fails closed under --planted-defect, solvers.mjs matches Python in EN and es-MX,
and the safety boundary appears in Act I, the Spanish summary and the skill rules."""
from __future__ import annotations

import importlib.util
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.check_folio_citations import INLINE_DOI_RE, _clean_doi  # noqa: E402
from tools.folios.engineering import e06  # noqa: E402
from tools.folios.headlines import EN_MAX, ES_MAX, HEADLINES, SUPPORT_MIN, supports  # noqa: E402
from tests.test_headlines import BANNED_EN, BANNED_ES, SUPPORT_HYPE, quoted_in, support_zones  # noqa: E402
from tests.test_magazine_cover import Node, page  # noqa: E402

VERIFIER = ROOT / "skills" / "engineering" / "e06" / "verify_e06_seismic_isolation.py"
CITATION_CACHE = ROOT / "data" / "folio-citations.cache.json"
CHRONOLOGY_ES = ROOT / "data" / "chronology-es.json"
SOLVERS_MJS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ENG_MJS = ROOT / "src" / "modules" / "playgrounds-engineering.mjs"
EN_HTML = ROOT / "src" / "engineering" / "e06" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "engineering" / "e06" / "index.html"
SKILL_MD = ROOT / "skills" / "engineering" / "e06" / "SKILL.md"

G_MM = 9810.0
T_M = 2.85
B_TABLE = [(0.02, 0.8), (0.05, 1.0), (0.10, 1.2), (0.20, 1.5), (0.30, 1.7), (0.40, 1.9), (0.50, 2.0)]
BOUNDARY_EN = "explanation, not a design method"
BOUNDARY_ES = "no es un método de diseño"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e06_seismic_isolation", VERIFIER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load verifier at {VERIFIER}")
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


def b_m(beta: float) -> float:
    if not 0.02 <= beta <= 0.50:
        raise ValueError(f"beta_eff out of table range: {beta}")
    for (x0, y0), (x1, y1) in zip(B_TABLE, B_TABLE[1:]):
        if beta <= x1:
            return y0 + (beta - x0) / (x1 - x0) * (y1 - y0)
    raise ValueError("unreachable")


def d_m(sds: float, beta: float) -> float:
    return G_MM * 0.60 * sds * T_M / (4 * math.pi ** 2 * b_m(beta))


def c_s(sds: float, beta: float) -> float:
    return 0.60 * sds / (T_M * b_m(beta))


class E06Numbers(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redating_and_kernel_path(self):
        self.assertEqual(e06.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(e06.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(e06.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(
            e06.FOLIO["primary_kernel"],
            "skills/engineering/e06/verify_e06_seismic_isolation.py",
        )
        self.assertTrue(VERIFIER.is_file())

    def test_default_readouts(self):
        self.assertAlmostEqual(b_m(0.22), 1.54, places=6)
        self.assertAlmostEqual(d_m(1.0, 0.22), 276.0, delta=0.5)
        self.assertAlmostEqual(c_s(1.0, 0.22), 0.137, delta=0.0005)
        values = {r["label"]: r["value"] for r in e06.FOLIO["readouts"]}
        self.assertEqual(values["Isolator Displacement D_M"], f"{d_m(1.0, 0.22):.0f} mm (assumed moat 400 mm)")
        self.assertIn(f"{c_s(1.0, 0.22):.3f}", values["Seismic Base Shear Ratio"])
        state = self.v.evaluate_e06_state(1.0, 0.22)
        self.assertEqual(tuple(r["value"] for r in e06.FOLIO["readouts"]), state["readouts_en"])

    def test_prose_numbers(self):
        fixed = 0.60 / 0.65
        iso = 0.60 / T_M
        self.assertAlmostEqual(fixed, 0.92, delta=0.005)
        self.assertAlmostEqual(iso, 0.21, delta=0.005)
        self.assertAlmostEqual(1 - iso / fixed, 0.77, delta=0.005)
        self.assertAlmostEqual(1 - c_s(1.0, 0.22) / fixed, 0.85, delta=0.005)
        lf, es = e06.LONGFORM_DATA, e06.ES_TRANSLATION
        self.assertIn(f"{fixed:.2f} to {c_s(1.0, 0.22):.3f}, about {(1 - c_s(1.0, 0.22) / fixed) * 100:.0f}%", lf["act1_body"])
        self.assertIn(f"{fixed:.2f} g", lf["act1_stakes"])
        self.assertIn(f"{iso:.2f} g", lf["act1_stakes"])
        self.assertIn(f"{fixed:.2f} a {c_s(1.0, 0.22):.3f}", es["deep_es"])
        self.assertIn(f"{d_m(1.0, 0.22):.0f} mm", es["deep_es"])

    def test_walkthrough_thresholds(self):
        # Experiment 1: the moat is first exceeded at the 1.45 g slider step.
        self.assertLessEqual(d_m(1.40, 0.22), 400.0)
        self.assertGreater(d_m(1.45, 0.22), 400.0)
        self.assertAlmostEqual(d_m(1.45, 0.22), 400.1, delta=0.05)
        # Experiment 2: B_M from 8% to 28% damping.
        self.assertAlmostEqual(b_m(0.08), 1.12, places=6)
        self.assertAlmostEqual(b_m(0.28), 1.66, places=6)
        walk = " ".join(e06.LONGFORM_DATA["walkthrough"])
        for token in ("1.45 g", "400.1", "1.12", "1.66"):
            self.assertIn(token, walk)

    def test_b_m_rejects_out_of_range(self):
        with self.assertRaisesRegex(ValueError, "out of table range"):
            b_m(0.6)
        with self.assertRaisesRegex(ValueError, "out of table range"):
            self.v.damping_factor_bm(0.6)
        with self.assertRaisesRegex(ValueError, "finite real number"):
            self.v.damping_factor_bm(True)

    def test_verifier_cli_and_planted_defect_under_optimize(self):
        ok_proc = subprocess.run(
            [sys.executable, str(VERIFIER)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(ok_proc.returncode, 0, ok_proc.stderr)
        ok_data = json.loads(ok_proc.stdout)
        self.assertEqual(ok_data["status"], "PASS")
        self.assertTrue(all(c["ok"] for c in ok_data["checks"]))

        bad_proc = subprocess.run(
            [sys.executable, "-O", str(VERIFIER), "--planted-defect"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(bad_proc.returncode, 0)
        bad_data = json.loads(bad_proc.stdout)
        self.assertEqual(bad_data["status"], "FAIL")
        self.assertTrue(any(not c["ok"] for c in bad_data["checks"]))

    def test_bilinear_greens_theorem_and_moat_crossover(self):
        sds_crit = self.v.critical_moat_sds_g(0.22, 400.0)
        self.assertAlmostEqual(sds_crit, 1.449691, places=5)
        self.assertAlmostEqual(self.v.isolator_displacement_mm(sds_crit, 0.22), 400.0, places=9)
        lrb = self.v.bilinear_hysteresis_mechanics(d_m(1.0, 0.22))
        self.assertLess(lrb["green_rel_err"], 1e-12)
        self.assertAlmostEqual(lrb["e_loop_closed_kn_mm"], lrb["e_loop_green_kn_mm"], places=9)

    def test_browser_solver_constants(self):
        js = SOLVERS_MJS.read_text(encoding="utf-8")
        block = js[js.index("const updateE06"):]
        block = block[: block.index("};")]
        self.assertIn("const tM = 2.85;", block)
        self.assertIn("const sd1 = sds * 0.60;", block)
        self.assertIn("dMMm > 400.0", block)
        self.assertNotIn(".innerHTML", block)
        self.assertNotIn(".style.", block)
        table = re.search(r"const bTable = (\[\[.*?\]\]);", block).group(1)
        pairs = [tuple(map(float, p)) for p in re.findall(r"\[([\d.]+), ([\d.]+)\]", table)]
        self.assertEqual(pairs, B_TABLE)

    def test_solvers_mjs_node_bilingual_parity_and_listener_cleanup(self):
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available")
        cmd_prefix, env = found

        ids = [
            "tp-e06-sds", "tp-e06-damping", "tp-e06-sds-val", "tp-e06-damping-val",
            "tp-inline-sds", "tp-e06-readout-tm", "tp-e06-readout-dm", "tp-e06-readout-cs",
            "tp-e06-readout-status-box", "tp-e06-readout-status",
            "tp-e06-svg-loop", "tp-e06-svg-label", "tp-e06-svg-drift",
        ]
        cases = [
            (0.40, 0.06), (0.60, 0.08), (1.00, 0.22),
            (1.40, 0.22), (1.45, 0.22), (1.60, 0.28), (1.80, 0.32),
        ]
        harness = f"""
class El {{
  constructor(id) {{
    this.id = id;
    this.value = '';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  dispatch(ev) {{
    for (const fn of (this.listeners[ev] || [])) fn();
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const activeObservers = new Set();
globalThis.MutationObserver = class {{
  constructor(cb) {{ this.cb = cb; this.connected = false; }}
  observe() {{ this.connected = true; activeObservers.add(this); }}
  disconnect() {{ this.connected = false; activeObservers.delete(this); }}
}};
const langListeners = new Set();
const winObj = {{
  location: {{ pathname: '/engineering/e06/' }},
  addEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.add(fn); }},
  removeEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.delete(fn); }},
}};
globalThis.window = winObj;
const sharedDocEl = new El('html');
sharedDocEl.nodeType = 1;
const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_MJS.resolve().as_uri())});

function runLang(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['tp-e06-sds'].value = '1.00';
  nodes['tp-e06-damping'].value = '0.22';
  const badge = new El('badge');
  badge.attrs['data-svg-live-telemetry'] = 'true';
  sharedDocEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: sharedDocEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e06' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'e06' }};
      if (sel.includes('data-svg-live-telemetry') || sel.includes('tp-plate-live-badge')) return badge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  initPlateSolvers(globalThis.document);
  const out = [];
  for (const [sds, beta] of {json.dumps(cases)}) {{
    nodes['tp-e06-sds'].value = String(sds);
    nodes['tp-e06-damping'].value = String(beta);
    nodes['tp-e06-sds'].dispatch('input');
    out.push({{
      sds,
      beta,
      readouts: [
        nodes['tp-e06-readout-tm'].textContent,
        nodes['tp-e06-readout-dm'].textContent,
        nodes['tp-e06-readout-cs'].textContent,
        nodes['tp-e06-readout-status'].textContent,
      ],
      alert: nodes['tp-e06-readout-status-box'].getAttribute('data-alert'),
      loopPoints: nodes['tp-e06-svg-loop'].getAttribute('points'),
      driftCy: Number(nodes['tp-e06-svg-drift'].getAttribute('cy')),
      svgLabel: nodes['tp-e06-svg-label'].textContent,
    }});
  }}
  // Live language switch test via tp-lang-change
  nodes['tp-e06-sds'].value = '1.45';
  nodes['tp-e06-damping'].value = '0.22';
  nodes['tp-e06-sds'].dispatch('input');
  sharedDocEl.setAttribute('lang', lang === 'en' ? 'es-MX' : 'en');
  for (const fn of langListeners) fn();
  return {{
    rows: out,
    switchedStatus: nodes['tp-e06-readout-status'].textContent,
    listenerCount: langListeners.size,
    observerCount: activeObservers.size,
  }};
}}
const enRes = runLang('en');
const esRes = runLang('es-MX');
console.log(JSON.stringify({{ en: enRes, es: esRes }}));
"""
        proc = subprocess.run(
            cmd_prefix + ["--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["en"]["listenerCount"], 1)
        self.assertEqual(payload["en"]["observerCount"], 1)
        self.assertEqual(payload["es"]["listenerCount"], 1)
        self.assertEqual(payload["es"]["observerCount"], 1)
        self.assertIn("SUPERA LA FOSA ASUMIDA", payload["en"]["switchedStatus"])
        self.assertIn("EXCEEDS ASSUMED MOAT", payload["es"]["switchedStatus"])

        for row in payload["en"]["rows"]:
            exp = self.v.evaluate_e06_state(row["sds"], row["beta"])
            self.assertEqual(tuple(row["readouts"]), exp["readouts_en"])
            self.assertEqual(row["alert"], "true" if exp["moat_exceeded"] else "false")
            self.assertEqual(row["loopPoints"], exp["svg_loop_points"])
            self.assertEqual(row["driftCy"], exp["svg_drift_cy"])
            self.assertEqual(row["svgLabel"], exp["svg_label_en"])

        for row in payload["es"]["rows"]:
            exp = self.v.evaluate_e06_state(row["sds"], row["beta"])
            self.assertEqual(tuple(row["readouts"]), exp["readouts_es"])
            self.assertEqual(row["alert"], "true" if exp["moat_exceeded"] else "false")
            self.assertEqual(row["svgLabel"], exp["svg_label_es"])
            self.assertNotIn("ASSUMED MOAT", row["readouts"][3])
            self.assertNotIn("assumed moat", row["readouts"][1])

    def test_playground_uses_verified_model_not_fabricated_drifts(self):
        pg_src = PLAYGROUNDS_ENG_MJS.read_text(encoding="utf-8")
        start = pg_src.index("function e06(pg)")
        end = pg_src.index("function e07(pg)")
        block = pg_src[start:end]
        self.assertIn("evalE06Model", block)
        self.assertIn("9810.0", block)
        self.assertIn("explanation, not a design method", block)
        self.assertIn("no es un método de diseño", block)
        self.assertNotIn("fixDriftMm", block)
        self.assertNotIn("2.1× floor acceleration", block)


class E06Boundary(unittest.TestCase):
    def test_source_boundary(self):
        self.assertIn(BOUNDARY_EN, e06.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(BOUNDARY_EN, e06.LONGFORM_DATA["act1_body"])
        self.assertNotIn(BOUNDARY_EN, e06.LONGFORM_DATA["act1_dropcap"])
        dropcap_words = len(e06.LONGFORM_DATA["act1_dropcap"].split())
        self.assertGreaterEqual(dropcap_words, 130)
        self.assertLessEqual(dropcap_words, 165)
        self.assertIn(BOUNDARY_ES, e06.ES_TRANSLATION["plain_es"])
        self.assertIn(BOUNDARY_ES, e06.ES_TRANSLATION["act1_body_es"])
        self.assertIn("sistemas no estructurales", e06.ES_TRANSLATION["act1_body_es"])
        self.assertIn("sus equipos", e06.ES_TRANSLATION["plain_es"])
        self.assertIn("floor acceleration", e06.FOLIO["steps"][3])
        self.assertIn("corrimiento residual", e06.ES_TRANSLATION["act4_human_ai_es"])
        self.assertIn("not a design method", e06.FOLIO["skill"]["rules"][0])
        self.assertIn("Where the analogy stops:", e06.LONGFORM_DATA["act2_analogy"])
        stop_tail = e06.LONGFORM_DATA["act2_analogy"].split("Where the analogy stops:", 1)[1]
        self.assertLess(len(stop_tail.split()), 26)
        self.assertIn("if ", stop_tail)
        self.assertIn("Dónde termina la analogía:", e06.ES_TRANSLATION["act2_analogy_es"])
        self.assertNotIn("EXCEEDS ASSUMED MOAT", " ".join(e06.ES_TRANSLATION["walkthrough_es"]))
        self.assertNotIn("al fluencia", e06.ES_TRANSLATION["act2_intuition_es"])

    def test_built_pages_and_skill(self):
        en = EN_HTML.read_text(encoding="utf-8")
        es = ES_HTML.read_text(encoding="utf-8")
        skill = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn(BOUNDARY_EN, en)
        self.assertIn(BOUNDARY_ES, es)
        self.assertIn("not a design method", skill)
        self.assertIn("verify_e06_seismic_isolation.py", skill)
        for text in (en, es, skill):
            self.assertNotRegex(text, r"(?i)design sketch|screening|recrystalliz")

        # Confirm bilingual contraction relative to pre-improve counts (EN 3297, ES 3480) using
        # the same visible <p> word metric as test_informatico_public.py while honoring its 2700 floor
        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es, re.S)
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        self.assertLess(en_words, 3297)
        self.assertLess(es_words, 3480)
        self.assertGreaterEqual(en_words, 2700)
        self.assertGreaterEqual(es_words, 2700)

    def test_word_count_reading_time_and_citation_parity(self):
        self.assertEqual(e06.FOLIO["word_count"], e06.LONGFORM_DATA["word_count"])
        self.assertEqual(e06.FOLIO["reading_time"], e06.LONGFORM_DATA["reading_time"])
        declared = int(re.sub(r"\D", "", e06.FOLIO["word_count"]))
        minutes = int(re.sub(r"\D", "", e06.FOLIO["reading_time"]))
        self.assertLessEqual(abs(minutes - declared / 250), 0.51)

        def gather_prose(node: Node) -> str:
            parts: list[str] = []
            for child in node.children:
                if isinstance(child, str):
                    parts.append(child)
                elif child.tag not in ("script", "style", "svg", "pre", "math"):
                    parts.append(gather_prose(child))
            return " ".join(" ".join(parts).split())

        def has_excluded_ancestor(node: Node) -> bool:
            cur = node.parent
            while cur is not None:
                if cur.tag in ("script", "style", "svg"):
                    return True
                cur = cur.parent
            return False

        en_root = page("engineering/e06/index.html")
        ntf_words = sum(
            len(gather_prose(p).split())
            for p in en_root.find_all("p")
            if not has_excluded_ancestor(p)
        )
        self.assertLessEqual(abs(ntf_words - declared), 0.1 * ntf_words)
        self.assertLess(ntf_words, 2353)

        scite_meta = e06.FOLIO["scite"]
        self.assertEqual(scite_meta["doi"], "10.1061/9780784415788")
        self.assertEqual(scite_meta["fetched_on"], "2027-01-02")
        self.assertEqual(scite_meta["citing_publications"], 431)
        self.assertEqual(scite_meta["mentioning"], 75)
        self.assertFalse(scite_meta["retracted"])

        sources_joined = " ".join(e06.LONGFORM_DATA["sources"])
        self.assertIn("Brunton", sources_joined)
        self.assertNotIn("Constantinou", sources_joined)

        def extract_dois(blobs: list[str]) -> set[str]:
            return {
                _clean_doi(m).lower()
                for blob in blobs
                for m in INLINE_DOI_RE.findall(str(blob))
            }

        en_blobs = [
            e06.FOLIO["scite"]["summary"],
            e06.DISPATCH["body"],
            e06.LONGFORM_DATA["act1_dropcap"],
            e06.LONGFORM_DATA["act1_plain_bridge"],
            e06.LONGFORM_DATA["act1_body"],
            e06.LONGFORM_DATA["act1_stakes"],
            e06.LONGFORM_DATA["act2_analogy"],
            e06.LONGFORM_DATA["act2_plain_primer"],
            e06.LONGFORM_DATA["act2_intuition"],
            e06.LONGFORM_DATA["act2_deepening"],
            e06.LONGFORM_DATA["act4_human_ai"],
            e06.LONGFORM_DATA["act4_deepening"],
            *e06.LONGFORM_DATA["walkthrough"],
            *(row[1] for row in e06.LONGFORM_DATA["chronology"]),
        ]
        chron_es = json.loads(CHRONOLOGY_ES.read_text(encoding="utf-8")).get("e06", {})
        es_blobs = [
            *(v for v in e06.ES_TRANSLATION.values() if isinstance(v, str)),
            *e06.ES_TRANSLATION["steps_es"],
            *e06.ES_TRANSLATION["rules_es"],
            *e06.ES_TRANSLATION["walkthrough_es"],
            e06.ES_TRANSLATION["sidenote_1_es"]["body"],
            e06.ES_TRANSLATION["sidenote_2_es"]["body"],
            *chron_es.values(),
        ]
        en_inline_dois = extract_dois(en_blobs)
        es_inline_dois = extract_dois(es_blobs)
        source_dois = extract_dois(e06.LONGFORM_DATA["sources"])
        self.assertEqual(len(source_dois), 6)
        self.assertEqual(en_inline_dois, source_dois)
        self.assertEqual(es_inline_dois, source_dois)

        cache = json.loads(CITATION_CACHE.read_text(encoding="utf-8"))
        for key in sorted(source_dois):
            self.assertTrue(cache[f"doi:{key}"]["found"], key)
            self.assertTrue(cache[f"scite:{key}"]["found"], key)
            self.assertFalse(cache[f"scite:{key}"]["retracted"], key)
            self.assertEqual(cache[f"scite:{key}"]["fetched"], "2027-01-02", key)
        self.assertEqual(cache["scite:10.1061/9780784415788"]["citing_publications"], 431)
        self.assertEqual(cache["scite:10.1061/9780784415788"]["mentioning"], 75)

    def test_static_svg_matches_default_solver_state(self):
        v = _load_verifier()
        exp = v.evaluate_e06_state(1.0, 0.22)
        for rel in ("engineering/e06/index.html", "es-mx/engineering/e06/index.html"):
            root = page(rel)
            drift = root.by_id("tp-e06-svg-drift")
            loop = root.by_id("tp-e06-svg-loop")
            label = root.by_id("tp-e06-svg-label")
            self.assertIsNotNone(drift, rel)
            self.assertIsNotNone(loop, rel)
            self.assertIsNotNone(label, rel)
            self.assertEqual(drift.attrs.get("cy"), str(exp["svg_drift_cy"]), rel)
            self.assertEqual(loop.attrs.get("points"), exp["svg_loop_points"], rel)
            self.assertEqual(label.text(), exp["svg_label_en"], rel)

    def test_headline_supports_and_spanish_primer_grounding(self):
        entry = HEADLINES["e06"]
        self.assertLessEqual(len(entry["headline_en"]), EN_MAX)
        self.assertLessEqual(len(entry["headline_es"]), ES_MAX)
        self.assertIsNone(BANNED_EN.search(entry["headline_en"]))
        self.assertIsNone(BANNED_ES.search(entry["headline_es"]))
        for lang, prefix in (("en", ""), ("es", "es-mx/")):
            zones = support_zones("e06", prefix)
            for quote in supports("e06", lang):
                self.assertGreaterEqual(len(quote), SUPPORT_MIN)
                self.assertIsNone(SUPPORT_HYPE.search(quote))
                self.assertTrue(any(quoted_in(quote, z) for z in zones), f"{lang}: {quote}")

        self.assertFalse(e06.LONGFORM_DATA["act2_plain_primer"].lstrip().lower().startswith("two "))
        self.assertFalse(e06.ES_TRANSLATION["act2_plain_primer_es"].lstrip().lower().startswith("dos "))
        primer_symbol_rx = r"[_=^√∑Σ∂≤≥≈→←±×÷α-ωΑ-Ω]|\bbeta\b"
        self.assertNotRegex(e06.LONGFORM_DATA["act2_plain_primer"], primer_symbol_rx)
        self.assertNotRegex(e06.ES_TRANSLATION["act2_plain_primer_es"], primer_symbol_rx)


if __name__ == "__main__":
    unittest.main()
