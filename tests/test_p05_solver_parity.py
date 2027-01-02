#!/usr/bin/env python3
"""Solver parity, CODATA-2022 WKB/Bell verification, negative-control, Scite cache, and 5-Pace tests for Folio P.05."""
from __future__ import annotations

import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.headlines import HEADLINES  # noqa: E402
from folios.learning_tools_physics import LEARNING_TOOLS_PHYSICS  # noqa: E402
from folios.physics import p05  # noqa: E402

P05_PY = ROOT / "tools" / "folios" / "physics" / "p05.py"
VERIFIER = ROOT / "skills" / "physics" / "p05" / "verify_p05_wkb_bell_tunneling.py"
SKILL_MD = ROOT / "skills" / "physics" / "p05" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "physics" / "p05" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p05" / "index.html"

BASELINE_EN_VISIBLE_P_WORDS = 5177
BASELINE_ES_VISIBLE_P_WORDS = 5794
BASELINE_EN_STRICT_P_WORDS = 4412
BASELINE_ES_STRICT_P_WORDS = 5029

EXPECTED_P05_DOIS = (
    "10.1007/bf01343196",
    "10.1063/1.1742723",
    "10.1039/tf9595500001",
    "10.1103/revmodphys.35.724",
    "10.1146/annurev-biochem-051710-133623",
    "10.21468/scipostphyscodeb.7",
    "10.1016/j.xcrm.2024.101544",
    "10.1162/qss_a_00146",
)


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p05_wkb_bell_tunneling", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parse_strict_frontmatter(md_text: str) -> dict[str, str]:
    fm = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", md_text, re.S)
    if not fm:
        raise ValueError("missing YAML frontmatter")
    parsed: dict[str, str] = {}
    for raw_line in fm.group(1).splitlines():
        key, sep, val = raw_line.partition(":")
        if sep != ":" or not key.strip():
            raise ValueError(f"invalid YAML mapping line: {raw_line!r}")
        val = val.strip()
        if val and not (len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'")):
            if ": " in val or val.endswith(":"):
                raise ValueError(f"unquoted ':' mapping in frontmatter {key.strip()}: {val}")
            if "<" in val or ">" in val:
                raise ValueError(f"angle bracket in frontmatter {key.strip()}: {val}")
        parsed[key.strip()] = val
    return parsed


class P05SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate(self) -> None:
        self.assertEqual(p05.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(p05.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(p05.FOLIO["date_redated"], "2026-11-02")

    def test_default_and_corner_numbers_match_folio_readouts_and_quadrature(self) -> None:
        res_def = self.v.evaluate_wkb_bell(0.95, 8.0, 310.0)
        res_wide = self.v.evaluate_wkb_bell(1.10, 8.0, 310.0)
        res_sharp = self.v.evaluate_wkb_bell(0.85, 10.0, 310.0)
        res_flat = self.v.evaluate_wkb_bell(1.40, 4.0, 310.0)

        self.assertAlmostEqual(res_def["t_wkb_h"], 4.1492686e-9, delta=1e-11)
        self.assertAlmostEqual(res_def["t_wkb_d"], 1.4144099e-12, delta=1e-14)
        self.assertAlmostEqual(res_def["nu_bar_h_cm1"], 910.90, delta=0.05)
        self.assertAlmostEqual(res_def["u_b_h"], 4.2277, delta=0.001)
        self.assertAlmostEqual(res_def["kappa_tun_h"], 2.4690, delta=0.001)
        self.assertAlmostEqual(res_def["kappa_tun_d"], 1.4996, delta=0.001)
        self.assertAlmostEqual(res_def["bell_ratio_h_over_d"], 1.6465, delta=0.001)
        self.assertAlmostEqual(res_def["t_wkb_h"] / res_wide["t_wkb_h"], 21.061, delta=0.01)

        self.assertLess(res_sharp["u_b_h"], 2.0 * math.pi)
        self.assertAlmostEqual(res_sharp["kappa_tun_h"], 5.5073, delta=0.002)
        self.assertAlmostEqual(res_sharp["bell_ratio_h_over_d"], 2.8179, delta=0.002)
        self.assertAlmostEqual(res_flat["kappa_tun_h"], 1.1945, delta=0.002)
        self.assertAlmostEqual(res_flat["bell_ratio_h_over_d"], 1.0947, delta=0.002)

        printed = tuple(r["value"] for r in p05.FOLIO["readouts"])
        self.assertEqual(printed, res_def["readouts"])

        # Verify physical constants cited in prose:
        # 1) Protium thermal de Broglie wavelength at 310 K: h / sqrt(2 * pi * m_H * k_B * T) = 0.9877 A (~1 A, not 0.5 A).
        h_planck = 2.0 * math.pi * self.v.HBAR_J_S
        lam_th_ang = (h_planck / math.sqrt(2.0 * math.pi * self.v.M_H_KG * self.v.KB_J_K * 310.0)) / self.v.ANGSTROM_TO_M
        self.assertAlmostEqual(lam_th_ang, 0.9877, delta=0.005)
        self.assertIn("about one angstrom at 310 K", p05.LONGFORM_DATA["act1_body"])
        self.assertIn("cercana a un ángstrom a 310 K", p05.ES_TRANSLATION["act1_body_es"])

        # 2) Bell (1959) Eq. 5-7 finite-barrier Kemble truncation shift at (0.85 A, 10.0 kcal/mol, 310 K) is ~4.4% (not 10%).
        dv_kt = (10.0 * self.v.KCAL_PER_MOL_TO_J) / (self.v.KB_J_K * 310.0)
        ub_s = res_sharp["u_b_h"]
        n_q, w_max = 4000, dv_kt + 30.0
        dw = w_max / n_q
        q_trunc = 0.0
        for i in range(n_q):
            w = (i + 0.5) * dw
            perm = 1.0 / (1.0 + math.exp(2.0 * math.pi * (dv_kt - w) / ub_s))
            q_trunc += math.exp(dv_kt - w) * perm * dw
        rel_trunc = (res_sharp["kappa_tun_h"] - q_trunc) / res_sharp["kappa_tun_h"]
        self.assertAlmostEqual(rel_trunc, 0.0443, delta=0.003)
        self.assertIn("about four percent at u_b = 5.28", p05.LONGFORM_DATA["act2_deepening"])
        self.assertIn("cerca de cuatro por ciento en u_b = 5.28", p05.ES_TRANSLATION["act2_deepening_es"])

        # 3) C-H stretch (~2950 cm^-1, reduced mass 12/13 vs 24/14) ZPE KIE at 300-310 K is ~6.4-6.9, and omega_b is in EN & ES rules.
        zpe_ch_305 = math.exp(
            (h_planck * self.v.C_CM_S * 2950.0 / (2.0 * self.v.KB_J_K * 305.0))
            * (1.0 - math.sqrt((12.0 / 13.0) / (24.0 / 14.0)))
        )
        self.assertGreater(zpe_ch_305, 6.2)
        self.assertLess(zpe_ch_305, 7.0)
        self.assertIn("omega_b = 2*sqrt(2*Delta V/m)/Delta x", p05.FOLIO["skill"]["rules"][1])
        self.assertIn("omega_b = 2*sqrt(2*Delta V/m)/Delta x", p05.ES_TRANSLATION["rules_es"][1])

    def test_negative_controls_and_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, r"u_b >= 2\*pi"):
            self.v.evaluate_wkb_bell(0.45, 18.0, 310.0)
        with self.assertRaisesRegex(ValueError, "dx_ang must be positive"):
            self.v.evaluate_wkb_bell(0.0, 8.0, 310.0)
        with self.assertRaisesRegex(ValueError, "dv_kcal_mol must be positive"):
            self.v.evaluate_wkb_bell(0.95, -2.0, 310.0)
        with self.assertRaisesRegex(ValueError, "temp_k must be positive"):
            self.v.evaluate_wkb_bell(0.95, 8.0, 0.0)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        self.assertGreaterEqual(len(planted["failures"]), 1)

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0, "Verifier must fail closed under python -O --planted-defect")
        self.assertEqual(json.loads(opt_fail.stdout)["status"], "FAIL")

    def test_node_js_solver_matches_python_verifier_across_points(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        p05_block = js[js.index('if (slug === "p05")'):]
        p05_block = p05_block[: p05_block.index('if (slug === "p06")')]
        self.assertNotIn(".innerHTML", p05_block)
        self.assertNotIn(".style.", p05_block)
        self.assertIn('initPhysSlug === "p05"', js)

        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status",
            "tp-p05-crest-text", "tp-p05-telemetry-text", "tp-p05-barrier-path", "tp-p05-wave-path",
        ]
        cases = [[0.95, 8.0], [1.10, 8.0], [0.85, 10.0], [1.40, 4.0], ["NaN", "NaN"]]
        harness = f"""
class El {{
  constructor(id) {{ this.id = id; this.value = ''; this.textContent = ''; this.dataset = {{}}; this.attrs = {{}}; this.listeners = {{}}; }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
async function runLang(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['p-slider-atp'].value = '0.95';
  nodes['p-slider-vm'].value = '8.0';
  const liveBadge = new El('badge');
  globalThis.window = {{ location: {{ pathname: '/physics/p05/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p05' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p05' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});
  initPlateSolvers(globalThis.document);
  const snap = () => ({{
    badge: liveBadge.textContent,
    readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
    crest: nodes['tp-p05-crest-text'].textContent,
    telem: nodes['tp-p05-telemetry-text'].textContent,
    barrierD: nodes['tp-p05-barrier-path'].attrs.d || '',
    waveD: nodes['tp-p05-wave-path'].attrs.d || '',
  }});
  const init = snap();
  const rows = [];
  for (const [a, b] of {json.dumps(cases)}) {{
    nodes['p-slider-atp'].value = String(a);
    nodes['p-slider-vm'].value = String(b);
    nodes['p-slider-atp'].listeners['input']();
    rows.push(snap());
  }}
  return {{ init, rows }};
}}
console.log(JSON.stringify({{ en: await runLang('en'), es: await runLang('es-MX') }}));
"""
        proc = subprocess.run([node, "--input-type=module", "-e", harness], capture_output=True, text=True, encoding="utf-8", timeout=20, check=True)
        payload = json.loads(proc.stdout)

        # Static SVG in p05.py must match hydrated initPlateSolvers() at default (0.95, 8.0) with zero jump.
        svg = p05.LONGFORM_DATA["svg"]
        init_en = payload["init"] if "init" in payload else payload["en"]["init"]
        self.assertEqual(init_en["badge"], f"[LIVE P05] {p05.FOLIO['readouts'][0]['value']}")
        self.assertIn(f'id="tp-p05-barrier-path" d="{init_en["barrierD"]}"', svg)
        self.assertIn(f'id="tp-p05-wave-path" d="{init_en["waveD"]}"', svg)
        self.assertIn(f'>{init_en["crest"]}</text>', svg)
        self.assertIn(f'>{init_en["telem"]}</text>', svg)

        pts = [(0.95, 8.0), (1.10, 8.0), (0.85, 10.0), (1.40, 4.0), (0.95, 8.0)]
        for (dx, dv), js_row in zip(pts, payload["en"]["rows"]):
            py_res = self.v.evaluate_wkb_bell(dx, dv, 310.0)
            self.assertEqual(tuple(js_row["readouts"]), py_res["readouts"])
            m_b = re.match(r"^M 80 175 L ([\d.]+) (\d+) Q 290 (-?[\d.]+) ([\d.]+) (\d+) L 560 175$", js_row["barrierD"])
            self.assertIsNotNone(m_b, js_row["barrierD"])
            assert m_b
            lx, turn_y, ctrl_y, rx = float(m_b.group(1)), float(m_b.group(2)), float(m_b.group(3)), float(m_b.group(4))
            apex_y = 0.5 * (turn_y + ctrl_y)
            # True rendered quadratic Bezier crest apex must sit >= 45 px above wave energy level (turn_y = 148) across all [4, 10] kcal/mol!
            self.assertEqual(turn_y, 148.0)
            self.assertLessEqual(apex_y, 98.0)
            self.assertLess(apex_y, turn_y - 45.0)
            self.assertIn(f"{lx:.1f} 148 L {rx:.1f} 148", js_row["waveD"])

        # Spanish hydration localizes readouts and SVG crest label cleanly.
        init_es = payload["es"]["init"]
        self.assertIn("Cresta Parabólica", init_es["crest"])
        self.assertIn("sin ZPE, modelo", init_es["readouts"][2])
        self.assertIn("MODELO)", init_es["readouts"][3])

    def test_withdrawn_chimera_and_stale_numbers_absent(self) -> None:
        stale_tokens = (
            "6.84",
            "0.52 Å",
            "2.90 Å",
            "2.58 Å",
            "16.4 kcal/mol",
            "22.4 kcal/mol",
            "42×",
            "42x",
            "WT-Coupled",
            "11 53 53",
            "13 21 00",
            "1717-1G>A",
            "teletransporte",
            "este folleto",
            "prueba experimentalmente",
            "about half an angstrom",
            "near ten percent",
            "O–H or C–H",
            "O–H o C–H",
        )
        lt_blob = json.dumps(LEARNING_TOOLS_PHYSICS["p05"], ensure_ascii=False)
        for tok in stale_tokens:
            self.assertNotIn(tok, P05_PY.read_text(encoding="utf-8"), tok)
            self.assertNotIn(tok, lt_blob, tok)
            self.assertNotIn(tok, SKILL_MD.read_text(encoding="utf-8"), tok)
            self.assertNotIn(tok, EN_HTML.read_text(encoding="utf-8"), tok)
            self.assertNotIn(tok, ES_HTML.read_text(encoding="utf-8"), tok)
        self.assertNotIn("spec_plate", p05.FOLIO)

    def test_scite_cache_frontmatter_headlines_5pace_and_improve_word_reduction(self) -> None:
        self.assertEqual(p05.FOLIO["scite"], p05.LONGFORM_DATA["scite"])
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        doi_re = re.compile(r"10\.\d{4,9}/[^\s,;\"')\]\\<]+")
        found_dois: list[str] = []
        for src in p05.LONGFORM_DATA["sources"]:
            m_doi = doi_re.search(src)
            m_yr = re.search(r"\((\d{4})\)", src)
            self.assertIsNotNone(m_doi, src)
            self.assertIsNotNone(m_yr, src)
            assert m_doi and m_yr
            doi = m_doi.group(0).rstrip(".").lower()
            found_dois.append(doi)
            cr = cache.get(f"doi:{doi}")
            self.assertIsNotNone(cr, f"Missing doi:{doi} in cache")
            self.assertTrue(cr["found"], doi)
            self.assertEqual(int(m_yr.group(1)), cr["year"], src)
        self.assertEqual(tuple(found_dois), EXPECTED_P05_DOIS)

        parsed = parse_strict_frontmatter(SKILL_MD.read_text(encoding="utf-8"))
        self.assertEqual(parsed.get("name"), "wkb-quantum-tunneling-catalysis")

        hl = HEADLINES["p05"]
        self.assertIn(hl["support_en"], p05.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], p05.ES_TRANSLATION["plain_es"])

        # 5-Pace checks: zero symbols in subtitle, 130..165 dropcap words, explicit analogy stop, no template openers.
        for sub in (p05.FOLIO["subtitle"], p05.ES_TRANSLATION["subtitle_es"]):
            self.assertIsNone(re.search(r"[=/κΔℏ]", sub), sub)
        for drop_txt in (p05.LONGFORM_DATA["act1_dropcap"], p05.ES_TRANSLATION["act1_dropcap_es"]):
            drop_words = re.findall(r"[A-Za-zÀ-ÿ]+(?:[-'][A-Za-zÀ-ÿ]+)*", drop_txt)
            self.assertGreaterEqual(len(drop_words), 130, drop_txt)
            self.assertLessEqual(len(drop_words), 165, drop_txt)
        self.assertFalse(p05.LONGFORM_DATA["act1_dropcap"].startswith("In the summer of"))
        self.assertFalse(p05.ES_TRANSLATION["act1_dropcap_es"].startswith("En el verano de"))
        self.assertFalse(p05.LONGFORM_DATA["act2_analogy"].startswith("Imagine"))
        self.assertIn("The analogy stops at", p05.LONGFORM_DATA["act2_analogy"])
        self.assertIn("La analogía termina en", p05.ES_TRANSLATION["act2_analogy_es"])

        # Built pages must keep their depth (the floors below, lowered on 2026-12-25 when the quiz and shared filler left the page; >= 52 <p>) while being strictly shorter than baseline under both strict <p> and loose <p[^>]*> counts.
        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_txt, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_txt, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        en_strict = re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", en_txt, re.S)
        es_strict = re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", es_txt, re.S)
        en_strict_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_strict)
        es_strict_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_strict)
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)
        self.assertGreaterEqual(en_words, 2700)
        self.assertGreaterEqual(es_words, 2900)
        self.assertLess(en_words, BASELINE_EN_VISIBLE_P_WORDS)
        self.assertLess(es_words, BASELINE_ES_VISIBLE_P_WORDS)
        self.assertLess(en_strict_words, BASELINE_EN_STRICT_P_WORDS)
        self.assertLess(es_strict_words, BASELINE_ES_STRICT_P_WORDS)


if __name__ == "__main__":
    unittest.main()
