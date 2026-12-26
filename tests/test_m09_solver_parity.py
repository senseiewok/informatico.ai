#!/usr/bin/env python3
"""Parity, PDE/Sinkhorn verification, negative-control, Node solver, and grounding tests for Folio M.09."""
from __future__ import annotations

import html.parser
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

from folios import PLATE_CAPTIONS  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402
from folios.learning_tools_math import LEARNING_TOOLS_MATH  # noqa: E402
from folios.math import m09  # noqa: E402
from folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m09" / "verify_m09_wasserstein_sinkhorn.py"
SKILL_MD = ROOT / "skills" / "math" / "m09" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
CACHE_JSON = ROOT / "data" / "folio-citations.cache.json"
EN_HTML = ROOT / "src" / "math" / "m09" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m09" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m09_wasserstein_sinkhorn", VERIFIER)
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
        if val:
            if ": " in val or val.endswith(":"):
                raise ValueError(f"unquoted ':' mapping in frontmatter {key.strip()}: {val}")
            if "<" in val or ">" in val:
                raise ValueError(f"angle bracket in frontmatter {key.strip()}: {val}")
        parsed[key.strip()] = val
    return parsed


class _ParagraphWordCounter(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_p = 0
        self._skip = 0
        self.p_texts: list[str] = []
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ("script", "style"):
            self._skip += 1
        elif tag == "p" and self._skip == 0:
            self._in_p += 1
            if self._in_p == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self._skip > 0:
            self._skip -= 1
        elif tag == "p" and self._in_p > 0:
            self._in_p -= 1
            if self._in_p == 0:
                txt = " ".join("".join(self._buf).split())
                if txt:
                    self.p_texts.append(txt)
                self._buf = []

    def handle_data(self, data: str) -> None:
        if self._in_p > 0 and self._skip == 0:
            self._buf.append(data)


class M09SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_edition_dates_kernel_and_plate_caption_preserved(self) -> None:
        self.assertEqual(m09.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(m09.FOLIO["date_published"], "2026-11-03")
        self.assertEqual(m09.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m09.FOLIO["primary_kernel"], "skills/math/m09/verify_m09_wasserstein_sinkhorn.py")
        self.assertTrue((ROOT / m09.FOLIO["primary_kernel"]).is_file())
        self.assertEqual(m09.PLATE_CAPTION["alt"], PLATE_ALTS["m09"])
        self.assertEqual(m09.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["m09"])
        self.assertEqual(PLATE_CAPTIONS["m09"]["alt"], PLATE_ALTS["m09"])
        self.assertLessEqual(len(m09.PLATE_CAPTION["alt"]), 125)
        self.assertEqual(m09.FOLIO["scite"], m09.LONGFORM_DATA["scite"])

    def test_skill_frontmatter_and_check_it_yourself_block(self) -> None:
        md_text = SKILL_MD.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "wasserstein-optimal-transport-benamou-brenier")
        self.assertEqual(parsed.get("description"), m09.FOLIO["skill"]["description"])
        self.assertIn("verify_m09_wasserstein_sinkhorn.py --planted-defect", md_text)

    def test_scite_and_crossref_cache_coverage(self) -> None:
        scite = m09.FOLIO["scite"]
        self.assertEqual(scite["citing_publications"], 2593)
        self.assertEqual(scite["total_smart_citations"], 2223)
        self.assertEqual(
            scite["supporting"] + scite["mentioning"] + scite["contrasting"] + scite["unclassified"],
            2223,
        )
        self.assertIn("2,593 citing publications and 2,223 classified citation statements", scite["summary"])
        cache = json.loads(CACHE_JSON.read_text(encoding="utf-8"))
        expected_dois = (
            "10.1002/cpa.3160440402",
            "10.1006/aima.1997.1634",
            "10.1007/s002110050002",
            "10.1081/pde-100002243",
            "10.1016/j.exmath.2018.01.002",
            "10.1561/2200000073",
            "10.1016/j.cell.2019.01.006",
            "10.1016/j.cell.2019.02.026",
            "10.1038/s41586-018-0393-7",
            "10.1038/s41586-018-0394-6",
            "10.1162/qss_a_00146",
        )
        for d in expected_dois:
            self.assertIn(f"doi:{d}", cache)
            self.assertTrue(cache[f"doi:{d}"].get("found"))
            self.assertIn(f"scite:{d}", cache)
            self.assertTrue(cache[f"scite:{d}"].get("found"))
            self.assertFalse(cache[f"scite:{d}"].get("retracted"))

    def test_bilingual_register_voice_and_word_count_shortened(self) -> None:
        self.assertIn(HEADLINES["m09"]["support_en"], m09.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["m09"]["support_es"], m09.ES_TRANSLATION["plain_es"])
        self.assertIn("¿Has notado", m09.ES_TRANSLATION["plain_es"])
        self.assertNotIn("¿Han notado", m09.ES_TRANSLATION["plain_es"])
        self.assertIn("[0.15, 0.35, 0.35, 0.15]", m09.ES_TRANSLATION["act2_deepening_es"])
        self.assertIn("[0.10, 0.25, 0.40, 0.25]", m09.ES_TRANSLATION["act2_deepening_es"])
        es_blob = json.dumps(m09.ES_TRANSLATION, ensure_ascii=False)
        self.assertIsNone(re.search(r"\b(?:ustedes|han\s+notado|demuestra|demostr)\w*", es_blob, re.I))
        self.assertNotIn("bimodal", m09.LONGFORM_DATA["act2_intuition"].lower())
        self.assertNotIn("bimodal", m09.ES_TRANSLATION["act2_intuition_es"].lower())

        lt = LEARNING_TOOLS_MATH["m09"]
        self.assertIn("4.8196", lt["worked_example"]["step1_body_en"])
        self.assertIn("twice the minimum fluid kinetic action", lt["worked_example"]["step1_body_en"])
        self.assertIn("el doble de la acción cinética mínima", lt["worked_example"]["step1_body_es"])
        self.assertIn("1.15", lt["worked_example"]["step2_body_en"])

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIn("verify_m09_wasserstein_sinkhorn.py", en_txt)
        self.assertIn("verify_m09_wasserstein_sinkhorn.py", es_txt)

        en_counter = _ParagraphWordCounter()
        en_counter.feed(en_txt)
        es_counter = _ParagraphWordCounter()
        es_counter.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_counter.p_texts)
        es_words = sum(len(p.split()) for p in es_counter.p_texts)
        # Strictly shorter than pre-improve baselines (4,696 EN / 5,086 ES) while >= 2,800 (Law 21)
        self.assertGreaterEqual(en_words, 2800)
        self.assertLess(en_words, 4696)
        self.assertGreaterEqual(es_words, 2800)
        self.assertLess(es_words, 5086)
        self.assertGreaterEqual(len(en_counter.p_texts), 45)
        self.assertGreaterEqual(len(es_counter.p_texts), 45)

    def test_verifier_benchmarks_negative_controls_and_planted_defect(self) -> None:
        st_def = self.v.evaluate_m09_state(0.50, 0.05)
        folio_ro = tuple(r["value"] for r in m09.FOLIO["readouts"])
        self.assertEqual(st_def["readouts"], folio_ro)
        self.assertAlmostEqual(st_def["w2_sq_total"], 4.8196, places=8)
        self.assertAlmostEqual(st_def["w2_sq_0t"], 1.2049, places=8)
        self.assertAlmostEqual(st_def["m_t"], 0.0, places=10)
        self.assertAlmostEqual(st_def["s_t"], 1.15, places=10)
        self.assertAlmostEqual(st_def["s_mix_t"], math.sqrt(2.5274), places=8)
        self.assertEqual(st_def["sinkhorn_iterations"], 96)
        self.assertAlmostEqual(st_def["sinkhorn_lp_cost"], 1.0 / 30.0, places=12)
        self.assertGreater(st_def["sinkhorn_bias"], 2.8e-3)

        # Round-1 review regressions: (a) eps=0.03 bias > 1e-4 must not report bias < 1e-4;
        # (b) unrounded (0.504, 0.046) quantizes to (0.50, 0.05);
        # (c) 5e-10 marginal sum drift normalizes cleanly and converges at tol=1e-12;
        # (d) continuity_pde_residual_fd handles boundary t in {0.0, 1.0}.
        st_002 = self.v.evaluate_m09_state(0.50, 0.02)
        st_003 = self.v.evaluate_m09_state(0.50, 0.03)
        self.assertLess(st_002["sinkhorn_bias"], 1.0e-4)
        self.assertIn("bias < 10⁻⁴", st_002["regime"])
        self.assertGreater(st_003["sinkhorn_bias"], 1.0e-4)
        self.assertNotIn("bias < 10⁻⁴", st_003["regime"])
        self.assertEqual(self.v.evaluate_m09_state(0.504, 0.046)["readouts"], st_def["readouts"])
        sk_drift = self.v.evaluate_log_domain_sinkhorn(
            epsilon=0.05,
            mu0=(0.333333333, 0.333333333, 0.166666667, 0.1666666665),
        )
        self.assertTrue(sk_drift["converged"])
        self.assertLess(self.v.continuity_pde_residual_fd(0.0, 0.0), 1.0e-8)
        self.assertLess(self.v.continuity_pde_residual_fd(1.0, 0.0), 1.0e-8)

        rep_ok = self.v.run_verification(planted_defect=False)
        self.assertEqual(rep_ok["status"], "PASS")
        rep_bad = self.v.run_verification(planted_defect=True)
        self.assertEqual(rep_bad["status"], "FAIL")
        self.assertTrue(any("Hamilton-Jacobi PDE" in f for f in rep_bad["failures"]))
        self.assertTrue(any("continuity PDE" in f for f in rep_bad["failures"]))
        self.assertTrue(any("Sinkhorn" in f for f in rep_bad["failures"]))

        with self.assertRaisesRegex(ValueError, "finite real"):
            self.v.evaluate_m09_state(True, 0.05)
        with self.assertRaisesRegex(ValueError, "must be finite"):
            self.v.evaluate_m09_state(math.nan, 0.05)
        with self.assertRaisesRegex(ValueError, r"\[0, 1\]"):
            self.v.evaluate_m09_state(1.05, 0.05)
        with self.assertRaisesRegex(ValueError, r"\[0\.01, 0\.50\]"):
            self.v.evaluate_m09_state(0.50, 0.005)
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            self.v.evaluate_bures_wasserstein_1d(s0=-0.2)
        with self.assertRaisesRegex(ValueError, "epsilon must be > 0"):
            self.v.evaluate_log_domain_sinkhorn(epsilon=0.0)
        with self.assertRaisesRegex(ValueError, "sum to 1.0"):
            self.v.evaluate_log_domain_sinkhorn(mu0=(0.5, 0.2, 0.1, 0.1))
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            self.v.evaluate_log_domain_sinkhorn(mu1=(0.0, 0.35, 0.40, 0.25))

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0)
        self.assertEqual(json.loads(opt_fail.stdout)["status"], "FAIL")

    def test_node_solvers_mjs_matches_python_verifier_across_grid(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node executable not available")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        m09_block = js[js.index('if (slug === "m09")'):]
        m09_block = m09_block[: m09_block.index('if (slug === "m11")')]
        self.assertNotIn(".innerHTML", m09_block)
        self.assertNotIn(".style.", m09_block)

        grid = [
            (round(k * 0.05, 2), round(0.01 + ((k * 7) % 50) * 0.01, 2))
            for k in range(21)
        ] + [(0.50, 0.05), (0.85, 0.30), (0.15, 0.02), (0.15, 0.03), (0.504, 0.046), (1.00, 0.50)]
        js_harness = f"""
import {{ initPlateSolvers }} from {json.dumps(SOLVERS_JS.as_uri())};

function makeEl(id, tag = "div", extra = {{}}) {{
  const attrs = new Map();
  return {{
    id,
    tagName: tag.toUpperCase(),
    textContent: "",
    value: extra.value ?? "",
    step: extra.step ?? "",
    dataset: extra.dataset ?? {{}},
    listeners: new Map(),
    children: [],
    setAttribute(k, v) {{ attrs.set(k, String(v)); }},
    getAttribute(k) {{ return attrs.has(k) ? attrs.get(k) : null; }},
    addEventListener(ev, fn) {{ this.listeners.set(ev, fn); }},
    querySelector() {{ return null; }},
    querySelectorAll() {{ return []; }},
    appendChild(ch) {{ this.children.push(ch); return ch; }},
  }};
}}

const els = new Map();
const reg = (id, tag, extra) => {{ const e = makeEl(id, tag, extra); els.set(id, e); return e; }};
const pIn = reg("tp-math-prime", "input", {{ value: "0.50", step: "0.05" }});
const cIn = reg("tp-math-clause", "input", {{ value: "0.05", step: "0.01" }});
const pVal = reg("tp-math-prime-val", "span");
const cVal = reg("tp-math-clause-val", "span");
const inP = reg("tp-inline-prime", "span");
const r0 = reg("tp-readout-barrier", "span");
const r1 = reg("tp-readout-flux", "span");
const r2 = reg("tp-readout-eth", "span");
const r3 = reg("tp-readout-qed", "span");
const qBox = reg("tp-readout-qed-box", "div");
const pkt = reg("tp-m09-geodesic-packet", "path");
const mapC = reg("tp-m09-map-curve", "path");
const dot = reg("tp-m09-op-dot", "circle");
const w2Txt = reg("tp-m09-svg-w2-text", "text");
const skTxt = reg("tp-m09-sinkhorn-text", "text");

const folioSection = makeEl("tp-folio-m09", "article", {{ dataset: {{ folioSlug: "m09" }} }});
folioSection.setAttribute("data-folio-slug", "m09");
let activeLang = "en";
const winListeners = new Map();
globalThis.document = {{
  documentElement: {{ getAttribute: (k) => (k === "lang" ? activeLang : null) }},
  addEventListener: () => {{}},
  removeEventListener: () => {{}},
  getElementById: (id) => els.get(id) || null,
  querySelector: (sel) => (sel === "[data-folio-slug]" ? folioSection : null),
  querySelectorAll: () => [],
  createElementNS: (_ns, tag) => makeEl("", tag),
}};
globalThis.window = {{
  location: {{ pathname: "/math/m09/" }},
  addEventListener: (ev, fn) => winListeners.set(ev, fn),
  removeEventListener: () => {{}},
}};

initPlateSolvers();
const initState = {{
  readouts: [r0.textContent, r1.textContent, r2.textContent, r3.textContent],
  packetD: pkt.getAttribute("d"),
  mapSw: mapC.getAttribute("stroke-width"),
  dotCx: dot.getAttribute("cx"),
  dotCy: dot.getAttribute("cy"),
  w2Text: w2Txt.textContent,
  skText: skTxt.textContent,
}};
const onInput = pIn.listeners.get("input");
const out = [];
for (const [tg, ep] of {json.dumps(grid)}) {{
  pIn.value = String(tg);
  cIn.value = String(ep);
  if (onInput) onInput();
  out.push({{
    tg,
    ep,
    pLabel: pVal.textContent,
    cLabel: cVal.textContent,
    readouts: [r0.textContent, r1.textContent, r2.textContent, r3.textContent],
    packetD: pkt.getAttribute("d"),
    dotCx: dot.getAttribute("cx"),
    dotCy: dot.getAttribute("cy"),
  }});
}}
activeLang = "es-MX";
pIn.value = "0.50";
cIn.value = "0.05";
if (winListeners.get("tp-lang-change")) winListeners.get("tp-lang-change")();
const esReadouts = [r0.textContent, r1.textContent, r2.textContent, r3.textContent];
console.log(JSON.stringify({{ initState, out, esReadouts }}));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", js_harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
        payload = json.loads(proc.stdout)

        init_s = payload["initState"]
        def_py = self.v.evaluate_m09_state(0.50, 0.05)
        self.assertEqual(tuple(init_s["readouts"]), def_py["readouts"])
        self.assertEqual(tuple(payload["esReadouts"]), def_py["readouts_es"])

        svg = m09.LONGFORM_DATA["svg"]
        self.assertIn(f'd="{init_s["packetD"]}"', svg)
        self.assertIn(f'stroke-width="{init_s["mapSw"]}"', svg)
        self.assertIn(f'cx="{init_s["dotCx"]}"', svg)
        self.assertIn(f'cy="{init_s["dotCy"]}"', svg)
        self.assertIn(f'>{init_s["w2Text"]}</text>', svg)
        self.assertIn(f'>{init_s["skText"]}</text>', svg)

        for row in payload["out"]:
            py = self.v.evaluate_m09_state(float(row["tg"]), float(row["ep"]))
            self.assertEqual(tuple(row["readouts"]), py["readouts"])
            self.assertEqual(row["pLabel"], f"t = {self.v.round_half_up(float(row['tg']), 2)}")
            self.assertEqual(row["cLabel"], f"ε = {self.v.round_half_up(float(row['ep']), 2)}")


if __name__ == "__main__":
    unittest.main()
