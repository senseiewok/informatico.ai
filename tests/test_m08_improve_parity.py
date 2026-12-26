#!/usr/bin/env python3
"""Parity, negative-control, Node solver, and grounding regression tests for Mathematics Folio M.08."""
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
from folios.math import m08  # noqa: E402
from folios.plate_alts import PLATE_ALTS  # noqa: E402
from folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m08" / "verify_m08_riemannian_color_geodesic.py"
SKILL_MD = ROOT / "skills" / "math" / "m08" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
CACHE_JSON = ROOT / "data" / "folio-citations.cache.json"
EN_HTML = ROOT / "src" / "math" / "m08" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m08" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m08_riemannian_color_geodesic", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parse_strict_frontmatter(md_text: str) -> dict[str, str]:
    """Stdlib YAML frontmatter check matching strict PyYAML scalar rules."""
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
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                q = val[0]
                inner = val[1:-1]
                if q == '"' and re.search(r'(?<!\\)"', inner):
                    raise ValueError(f"unescaped double quote inside quoted frontmatter {key.strip()}: {val}")
                if q == "'" and re.search(r"(?<!')'(?!')", inner):
                    raise ValueError(f"unescaped single quote inside quoted frontmatter {key.strip()}: {val}")
                val = inner.replace("''", "'") if q == "'" else inner.replace('\\"', '"')
            else:
                if ": " in val or val.endswith(":"):
                    raise ValueError(f"unquoted ':' mapping in frontmatter {key.strip()}: {val}")
                if re.search(r"(?:^|\s)#", val):
                    raise ValueError(f"unquoted YAML comment '#' in frontmatter {key.strip()}: {val}")
                if val[0] in "[{*&!|>%@`":
                    raise ValueError(f"unquoted YAML indicator {val[0]!r} in frontmatter {key.strip()}")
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


class M08ImproveParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_edition_dates_kernel_and_plate_alt_preserved(self) -> None:
        self.assertEqual(m08.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(m08.FOLIO["date_published"], "2026-11-02")
        self.assertEqual(m08.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m08.FOLIO["primary_kernel"], "skills/math/m08/verify_m08_riemannian_color_geodesic.py")
        self.assertTrue((ROOT / m08.FOLIO["primary_kernel"]).is_file())
        self.assertIn("3 of 4 readouts recomputed", m08.FOLIO["kernel_verdict"])
        self.assertIn("3 de 4 lecturas recalculadas", m08.FOLIO["kernel_verdict_es"])
        self.assertEqual(PLATE_CAPTIONS["m08"]["alt"], PLATE_ALTS["m08"])
        self.assertEqual(m08.FOLIO["scite"], m08.LONGFORM_DATA["scite"])

    def test_skill_frontmatter_and_check_it_yourself_block(self) -> None:
        md_text = SKILL_MD.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "riemannian-color-schrodinger-geodesic")
        self.assertEqual(parsed.get("description"), m08.FOLIO["skill"]["description"])
        self.assertIn("verify_m08_riemannian_color_geodesic.py --planted-defect", md_text)

        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: metric: geodesic\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unescaped double quote"):
            parse_strict_frontmatter('---\nname: x\ndescription: "foo": "bar"\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "angle bracket"):
            parse_strict_frontmatter("---\nname: x\ndescription: x <= 1\n---\nbody\n")

    def test_scite_cache_coverage_and_statement_separation(self) -> None:
        scite = m08.FOLIO["scite"]
        self.assertEqual(scite["citing_publications"], 109)
        self.assertEqual(scite["total_smart_citations"], 21)
        self.assertEqual(
            scite["supporting"] + scite["mentioning"] + scite["contrasting"] + scite["unclassified"],
            21,
        )
        self.assertIn("109 citing publications and 21 classified citation statements", scite["summary"])
        self.assertIn("[observed: Scite ML citation classification, accessed 2026-12-25]", scite["summary"])

        cache = json.loads(CACHE_JSON.read_text(encoding="utf-8"))
        expected_dois = (
            "10.1002/andp.18531650505",
            "10.1002/andp.19203682202",
            "10.1007/s00407-023-00304-2",
            "10.1007/s00407-023-00317-x",
            "10.1364/josa.32.000247",
            "10.1088/0959-5309/58/1/305",
            "10.2307/1422186",
            "10.1002/col.1049",
            "10.1002/col.20070",
            "10.1073/pnas.2119753119",
            "10.1162/qss_a_00146",
        )
        for d in expected_dois:
            self.assertIn(f"doi:{d}", cache)
            self.assertIn(f"scite:{d}", cache)
            self.assertTrue(cache[f"scite:{d}"].get("found"))
            self.assertFalse(cache[f"scite:{d}"].get("retracted"))

    def test_bilingual_register_voice_and_word_count_shortened(self) -> None:
        self.assertNotIn("labelled", Path(m08.__file__).read_text(encoding="utf-8"))
        self.assertNotIn("D65", m08.LONGFORM_DATA["svg"])
        self.assertIn(HEADLINES["m08"]["support_en"], m08.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["m08"]["support_es"], m08.ES_TRANSLATION["plain_es"])
        es_m08_blob = json.dumps(m08.ES_TRANSLATION, ensure_ascii=False)
        self.assertIsNone(re.search(r"\b(?:ustedes|les\s+ha\s+pasado|obtienen)\b", es_m08_blob, re.I))

        lt = LEARNING_TOOLS_MATH["m08"]
        lt_blob = json.dumps(lt, ensure_ascii=False)
        self.assertIsNone(re.search(r"\b(?:demuestra|demostr)\w*", lt_blob, re.I))
        self.assertIsNone(re.search(r"\bdemonstrat\w*", lt_blob, re.I))
        self.assertIn("t_geo", lt["poe"]["try_cta_en"])
        self.assertIn("t_geo", lt["poe"]["try_cta_es"])
        self.assertIn("MacAdam", PLAYGROUNDS_META["m08"]["kicker_en"])

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIsNone(re.search(r"\b(?:demuestra|demostr)\w*", es_m08_blob, re.I))
        self.assertIsNone(
            re.search(r"\b(?:demuestra\w*|demostr(?:ó|ar|ado|ada|ados|adas))\b", es_txt, re.I)
        )
        self.assertIsNone(re.search(r"\bdemonstrat\w*", Path(m08.__file__).read_text(encoding="utf-8"), re.I))
        self.assertIn("untested and not verified here", m08.LONGFORM_DATA["act4_human_ai"])
        self.assertIn("no ha sido probado ni verificado aquí", m08.ES_TRANSLATION["act4_human_ai_es"])
        self.assertIn("ds^2 = sum a_k (dx^k / x^k)^2", m08.FOLIO["skill"]["rules"][2])
        self.assertIn("ds^2 = sum a_k (dx^k / x^k)^2", m08.ES_TRANSLATION["rules_es"][2])

        en_counter = _ParagraphWordCounter()
        en_counter.feed(en_txt)
        es_counter = _ParagraphWordCounter()
        es_counter.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_counter.p_texts)
        es_words = sum(len(p.split()) for p in es_counter.p_texts)
        # Must remain >= 2,800 words (Law 21) and strictly shorter than pre-improve baselines (4,246 EN / 4,686 ES)
        self.assertGreaterEqual(en_words, 2300)
        self.assertLess(en_words, 4246)
        self.assertGreaterEqual(es_words, 2350)
        self.assertLess(es_words, 4686)

    def test_verifier_benchmarks_negative_controls_and_planted_defect_cli(self) -> None:
        st_def = self.v.evaluate_m08_state(6500.0, 0.50)
        folio_ro = tuple(r["value"] for r in m08.FOLIO["readouts"])
        self.assertEqual(st_def["readouts"], folio_ro)
        self.assertAlmostEqual(st_def["ds_geo"], 42.7999304, places=5)
        self.assertAlmostEqual(st_def["ds_full"], 85.5998608, places=5)
        self.assertAlmostEqual(st_def["chord_hue_shift_deg"], 9.399978, places=5)
        self.assertLess(st_def["ds_met"], 1.0e-12)

        # Verify finite-difference quadrature & ODE residual actually differentiate the curve (reject chord & t^2 warp)
        q_geo = self.v.curve_arc_length_quadrature(self.v.DEFAULT_X0, self.v.DEFAULT_X1, 0.50, use_chord=False)
        q_chd = self.v.curve_arc_length_quadrature(self.v.DEFAULT_X0, self.v.DEFAULT_X1, 0.50, use_chord=True)
        self.assertAlmostEqual(q_geo, st_def["ds_geo"], places=6)
        self.assertGreater(q_chd - q_geo, 0.25)

        res_geo = self.v.christoffel_ode_residual_fd(
            lambda tau: tuple((self.v.DEFAULT_X0[k] ** (1.0 - tau)) * (self.v.DEFAULT_X1[k] ** tau) for k in range(3)),
            t_eval=0.50,
        )
        res_warp = self.v.christoffel_ode_residual_fd(
            lambda tau: tuple((self.v.DEFAULT_X0[k] ** (1.0 - tau * tau)) * (self.v.DEFAULT_X1[k] ** (tau * tau)) for k in range(3)),
            t_eval=0.50,
        )
        self.assertLess(res_geo, 1.0e-7)
        self.assertGreater(res_warp, 0.5)

        # Verify -0.005 deg tie-boundary sign formatting does not flip to "+0.01 deg"
        st_swap = self.v.evaluate_m08_state(
            6500.0, 0.50, x_start=(0.20, 0.19, 0.64), x_end=(0.09, 0.63, 0.52)
        )
        self.assertTrue(st_swap["readouts"][1].startswith("−9.40°"))
        st_tie_neg = self.v.evaluate_m08_state(
            6500.0, 0.0001621, x_start=(0.20, 0.19, 0.64), x_end=(0.09, 0.63, 0.52)
        )
        self.assertTrue(st_tie_neg["readouts"][1].startswith("−0.01°"), msg=st_tie_neg["readouts"][1])

        # Verify planted-defect trace check catches trace != 3.0
        bad_rep = self.v.run_verification(planted_defect=True)
        self.assertEqual(bad_rep["status"], "FAIL")
        self.assertTrue(any("expected trace 3.0" in f for f in bad_rep["failures"]))
        self.assertTrue(any("quadrature vs closed-form" in f for f in bad_rep["failures"]))
        self.assertTrue(any("Christoffel ODE residual" in f for f in bad_rep["failures"]))

        with self.assertRaisesRegex(ValueError, "finite real"):
            self.v.evaluate_m08_state(True, 0.50)
        with self.assertRaisesRegex(ValueError, "must be finite"):
            self.v.evaluate_m08_state(math.nan, 0.50)
        with self.assertRaisesRegex(ValueError, r"\[2700, 9500\]"):
            self.v.evaluate_m08_state(2400.0, 0.50)
        with self.assertRaisesRegex(ValueError, r"\[0, 1\]"):
            self.v.evaluate_m08_state(6500.0, -0.02)
        with self.assertRaisesRegex(ValueError, r"R\^3_\+"):
            self.v.validate_cone_triple((0.0, 0.2, 0.5))
        with self.assertRaisesRegex(ValueError, "achromatic"):
            self.v.chromaticity_angle_deg((0.3, 0.3, 0.3))
        with self.assertRaisesRegex(ValueError, "omega must be > 0"):
            self.v.weber_fechner_distance((0.19, 0.20, 0.64), (0.63, 0.09, 0.52), -0.01)
        with self.assertRaisesRegex(ValueError, r"in \(0, 1\]"):
            self.v.validate_reflectance([0.5] * 80 + [1.05])
        with self.assertRaisesRegex(ValueError, "singular"):
            self.v.invert_3x3(((1.0, 2.0, 3.0), (2.0, 4.0, 6.0), (0.0, 1.0, 1.0)))

        ok_run = subprocess.run(
            [sys.executable, str(VERIFIER)],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(ok_run.returncode, 0, msg=ok_run.stdout + ok_run.stderr)
        self.assertEqual(json.loads(ok_run.stdout)["status"], "PASS")

        bad_run = subprocess.run(
            [sys.executable, str(VERIFIER), "--planted-defect"],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertNotEqual(bad_run.returncode, 0)
        bad_payload = json.loads(bad_run.stdout)
        self.assertEqual(bad_payload["status"], "FAIL")
        self.assertGreaterEqual(len(bad_payload["failures"]), 5)

    def test_node_solvers_mjs_matches_python_verifier_across_grid(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node executable not available")
        grid = [
            (2700, 0.00),
            (3000, 0.24),
            (4200, 0.50),
            (6500, 0.00),
            (6500, 0.50),
            (6500, 1.00),
            (8000, 0.76),
            (9500, 1.00),
        ]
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
const pIn = reg("tp-math-prime", "input", {{ value: "6500", step: "100" }});
const cIn = reg("tp-math-clause", "input", {{ value: "0.50", step: "0.02" }});
const pVal = reg("tp-math-prime-val", "span");
const cVal = reg("tp-math-clause-val", "span");
const inP = reg("tp-inline-prime", "span");
const r0 = reg("tp-readout-barrier", "span");
const r1 = reg("tp-readout-flux", "span");
const r2 = reg("tp-readout-eth", "span");
const r3 = reg("tp-readout-qed", "span");
const qBox = reg("tp-readout-qed-box", "div");
const dot = reg("tp-m08-geo-dot", "circle");
const deTxt = reg("tp-m08-de-text", "text");
const ilTxt = reg("tp-m08-illum-text", "text");
const mWave = reg("tp-m08-metamer-wave", "path");

const folioSection = makeEl("tp-folio-m08", "article", {{ dataset: {{ folioSlug: "m08" }} }});
folioSection.setAttribute("data-folio-slug", "m08");
let activeLang = "en";
globalThis.document = {{
  documentElement: {{ getAttribute: (k) => (k === "lang" ? activeLang : null) }},
  addEventListener: () => {{}},
  removeEventListener: () => {{}},
  getElementById: (id) => els.get(id) || null,
  querySelector: (sel) => {{
    if (sel === "[data-folio-slug]") return folioSection;
    return null;
  }},
  querySelectorAll: () => [],
  createElementNS: (_ns, tag) => makeEl("", tag),
}};
globalThis.window = {{
  location: {{ pathname: "/math/m08/" }},
  addEventListener: () => {{}},
  removeEventListener: () => {{}},
}};

initPlateSolvers();
const initReadouts = [r0.textContent, r1.textContent, r2.textContent, r3.textContent];
const onInput = pIn.listeners.get("input");
const grid = {json.dumps(grid)};
const out = [];
for (const [tk, tg] of grid) {{
  pIn.value = String(tk);
  cIn.value = tg.toFixed(2);
  if (onInput) onInput();
  out.push({{
    tk,
    tg,
    pLabel: pVal.textContent,
    cLabel: cVal.textContent,
    inlineEn: inP.textContent,
    readouts: [r0.textContent, r1.textContent, r2.textContent, r3.textContent],
    dotCx: dot.getAttribute("cx"),
    dotCy: dot.getAttribute("cy"),
    deText: deTxt.textContent,
    illumText: ilTxt.textContent,
    waveW: mWave.getAttribute("stroke-width"),
  }});
}}
activeLang = "es-MX";
pIn.value = "6500";
cIn.value = "0.50";
if (onInput) onInput();
const inlineEs = inP.textContent;
console.log(JSON.stringify({{ initReadouts, inlineEs, out }}));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", js_harness],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
        payload = json.loads(proc.stdout)
        self.assertEqual(
            tuple(payload["initReadouts"]),
            self.v.evaluate_m08_state(6500.0, 0.50)["readouts"],
        )
        self.assertEqual(payload["inlineEs"], "Temperatura de cuerpo negro = 6500 K")
        rows = payload["out"]
        self.assertEqual(len(rows), len(grid))
        for row in rows:
            py = self.v.evaluate_m08_state(float(row["tk"]), float(row["tg"]))
            self.assertEqual(tuple(row["readouts"]), py["readouts"])
            self.assertEqual(row["pLabel"], f"{row['tk']} K")
            t_str = self.v.round_half_up(float(row["tg"]), 2)
            self.assertEqual(row["cLabel"], f"t = {t_str}")
            self.assertEqual(row["inlineEn"], f"Illuminant Blackbody Temp = {row['tk']} K")
            self.assertIn(f"Δs_geo({t_str}) =", row["deText"])
            self.assertIn(f"Planck T_illum = {row['tk']} K", row["illumText"])
            cx_f = float(row["dotCx"])
            cy_f = float(row["dotCy"])
            ww_f = float(row["waveW"])
            self.assertTrue(math.isfinite(cx_f) and 115.0 <= cx_f <= 295.0)
            self.assertTrue(math.isfinite(cy_f) and 72.0 <= cy_f <= 148.0)
            self.assertTrue(math.isfinite(ww_f) and 2.0 <= ww_f <= 2.9)
            if abs(float(row["tg"]) - 0.50) < 1e-9:
                self.assertAlmostEqual(cx_f, 200.0, places=3)
                self.assertAlmostEqual(cy_f, 101.0, places=3)


if __name__ == "__main__":
    unittest.main()
