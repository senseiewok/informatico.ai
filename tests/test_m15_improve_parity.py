#!/usr/bin/env python3
"""Parity, 13-control negative falsification, grounding, and 104-state JS solver tests for Folio M.15."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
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

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.headlines import HEADLINES  # noqa: E402
from folios.math import m15  # noqa: E402
from folios.plate_alts import PLATE_ALTS  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m15" / "verify_m15_ramsey_bounds.py"
SKILL_MD = ROOT / "skills" / "math" / "m15" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "math" / "m15" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m15" / "index.html"

EXPECTED_M15_DOIS = (
    "10.1112/plms/s2-30.1.264",
    "10.1090/S0002-9904-1947-08785-1",
    "10.4153/CJM-1955-001-4",
    "10.1080/00029890.1959.11989408",
    "10.1016/0097-3165(75)90071-0",
    "10.1002/jgt.3190120406",
    "10.1002/jgt.3190130113",
    "10.1002/jgt.3190190304",
    "10.4007/annals.2009.170.941",
    "10.1215/00127094-2022-0048",
    "10.4007/annals.2026.203.3.4",
    "10.1002/jgt.70029",
    "10.1162/qss_a_00146",
)


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m15_ramsey_bounds", VERIFIER)
    if not spec or not spec.loader:
        raise RuntimeError(f"Could not load verifier spec from {VERIFIER}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _js_round_pos(val: float) -> int:
    return int(math.floor(val + 0.5))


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
                if q == '"':
                    trailing_bs = len(inner) - len(inner.rstrip("\\"))
                    if trailing_bs % 2 == 1:
                        raise ValueError(f"escaped closing double quote in frontmatter {key.strip()}: {val}")
                    if re.search(r'(?<!\\)(?:\\\\)*"', inner):
                        raise ValueError(f"unescaped double quote inside quoted frontmatter {key.strip()}: {val}")
                if q == "'" and "'" in inner.replace("''", ""):
                    raise ValueError(f"unescaped single quote inside quoted frontmatter {key.strip()}: {val}")
                val = inner.replace("''", "'") if q == "'" else inner.replace('\\"', '"')
            else:
                if ": " in val or val.endswith(":"):
                    raise ValueError(f"unquoted ':' mapping in frontmatter {key.strip()}: {val}")
                if re.search(r"(?:^|\s)#", val):
                    raise ValueError(f"unquoted YAML comment '#' in frontmatter {key.strip()}: {val}")
                if val[0] in "[{*&!|>%@`'\"":
                    raise ValueError(f"unquoted YAML indicator {val[0]!r} in frontmatter {key.strip()}")
            if "<" in val or ">" in val:
                raise ValueError(f"angle bracket in frontmatter {key.strip()}: {val}")
        parsed[key.strip()] = val
    return parsed


class M15ImproveParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_edition_dates_and_plate_alt_preserved(self) -> None:
        self.assertEqual(m15.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(m15.FOLIO["date_published"], "2026-11-21")
        self.assertEqual(m15.FOLIO["date_redated"], "2026-11-21")
        self.assertEqual(m15.PLATE_CAPTION["alt"], PLATE_ALTS["m15"])

    def test_skill_frontmatter_is_strict_yaml_safe_with_planted_defects(self) -> None:
        md_text = SKILL_MD.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "diagonal-ramsey-paley-book-bounds")
        self.assertEqual(parsed.get("description"), m15.FOLIO["skill"]["description"])
        self.assertIn("restated classical degree arguments", md_text)

        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: bound: ramsey\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unescaped double quote"):
            parse_strict_frontmatter('---\nname: x\ndescription: "foo": "bar"\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "escaped closing double quote"):
            parse_strict_frontmatter('---\nname: x\ndescription: "unclosed\\"\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "unquoted YAML indicator"):
            parse_strict_frontmatter('---\nname: x\ndescription: "unclosed\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "unquoted YAML indicator"):
            parse_strict_frontmatter('---\nname: x\ndescription: "foo" bar\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "unescaped single quote"):
            parse_strict_frontmatter("---\nname: x\ndescription: 'a'''b'\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "angle bracket"):
            parse_strict_frontmatter("---\nname: x\ndescription: E[X_k] < 1\n---\nbody\n")

    def test_scite_cache_separation_and_distillation_and_spanish_parity(self) -> None:
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in EXPECTED_M15_DOIS:
            cr = cache.get(f"doi:{doi.lower()}")
            self.assertIsNotNone(cr, f"Missing doi:{doi.lower()} in folio-citations.cache.json")
            self.assertTrue(cr.get("found"), f"Unresolved Crossref entry for {doi}")
            sc = cache.get(f"scite:{doi.lower()}")
            self.assertIsNotNone(sc, f"Missing scite:{doi.lower()} in folio-citations.cache.json")
            self.assertTrue(sc.get("found"), f"Unresolved Scite entry for {doi}")
            self.assertFalse(sc.get("retracted"), f"Retracted Scite entry for {doi}")
            self.assertEqual(
                sc["supporting"] + sc["mentioning"] + sc["contrasting"] + sc["unclassified"],
                sc["total_smart_citations"],
                doi,
            )

        scite = m15.FOLIO["scite"]
        self.assertEqual(scite["citing_publications"], 2586)
        self.assertEqual(scite["total_smart_citations"], 891)
        self.assertNotEqual(scite["citing_publications"], scite["total_smart_citations"])
        self.assertEqual(
            scite["supporting"] + scite["mentioning"] + scite["contrasting"] + scite["unclassified"],
            891,
        )
        self.assertIn("2,586 citing publications and 891 classified citation statements", scite["summary"])
        self.assertIn("[observed: Scite ML citation classification, accessed 2026-12-20]", scite["summary"])

        for dropcap in (m15.LONGFORM_DATA["act1_dropcap"], m15.ES_TRANSLATION["act1_dropcap_es"]):
            words = dropcap.split()
            self.assertGreaterEqual(len(words), 130)
            self.assertLessEqual(len(words), 165)
            self.assertIsNone(re.search(r"[=√∂²³∑∫^]", dropcap))
            sents = [s for s in re.split(r"[.!?]+\s+", dropcap.strip()) if s]
            self.assertGreaterEqual(len(sents), 3)
            for s in sents:
                self.assertLessEqual(len(s.rstrip(".!?").split()), 30, s)

        en_bridge = m15.LONGFORM_DATA["act1_plain_bridge"].strip()
        es_bridge = m15.ES_TRANSLATION["plain_es"].strip()
        self.assertTrue(130 <= len(en_bridge.split()) <= 170)
        self.assertTrue(130 <= len(es_bridge.split()) <= 170)
        en_sents = [s for s in re.split(r"[.!?]+\s+", en_bridge) if s]
        es_sents = [s for s in re.split(r"[.!?]+\s+", es_bridge) if s]
        self.assertLessEqual(abs(len(en_sents) - len(es_sents)), 2)
        self.assertIn(HEADLINES["m15"]["support_en"], en_bridge)
        self.assertIn(HEADLINES["m15"]["support_es"], es_bridge)
        self.assertIn("reúne a seis personas cualesquiera", es_bridge)
        self.assertIn("si pintas de rojo o azul", es_bridge)
        self.assertNotIn("reúnan", es_bridge)
        self.assertNotIn("si pintan", es_bridge)

        self.assertFalse(m15.ES_TRANSLATION["act2_analogy_es"].lstrip().startswith("Imagina"))
        self.assertIn("sin usar cuasialeatoriedad", m15.ES_TRANSLATION["act2_deepening_es"])
        self.assertNotIn("cuasialgebraicidad", m15.ES_TRANSLATION["act2_deepening_es"])
        self.assertIn("evitar un grupo de cuatro de un solo color", m15.ES_TRANSLATION["pullquote_es"])
        self.assertNotIn("definen los cliques de cuatro", m15.ES_TRANSLATION["pullquote_es"])
        es_source_blob = "\n".join(
            str(x)
            for v in m15.ES_TRANSLATION.values()
            for x in (v.values() if isinstance(v, dict) else (v if isinstance(v, list) else (v,)))
        )
        demostrar_verb_rx = re.compile(r"\bdem(?:uestr\w*|ostr(?!aci|ativ)\w*)", re.I)
        for sample in ("para demostrar que", "demuestre que", "demostrado que", "demostrando", "demostró", "demuestra"):
            self.assertIsNotNone(demostrar_verb_rx.search(sample), sample)
        for allowed in ("una demostración combinatoria", "fuerza demostrativa"):
            self.assertIsNone(demostrar_verb_rx.search(allowed), allowed)
        self.assertIsNone(demostrar_verb_rx.search(es_source_blob))

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertNotRegex(en_txt, r"Everyday Analogy:</strong>\s*Everyday analogy")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIsNone(demostrar_verb_rx.search(es_txt))

        rect_widths = [int(w) for w in re.findall(r'<rect x="378"[^>]*width="(\d+)"', m15.LONGFORM_DATA["svg"])]
        self.assertEqual(rect_widths, [288, 288])
        self.assertLessEqual(378 + 288, 680)

    def test_verifier_13_negative_controls_and_planted_defect_cli(self) -> None:
        with self.assertRaisesRegex(ValueError, r"clique_k must be an integer"):
            self.v.validate_slider_inputs(True, 0.50)
        with self.assertRaisesRegex(ValueError, r"clique_k must be an integer"):
            self.v.validate_slider_inputs(5.0, 0.50)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"clique_k must lie in \[3, 10\]"):
            self.v.validate_slider_inputs(2, 0.50)
        with self.assertRaisesRegex(ValueError, r"red_p must lie on the 0\.05 step grid"):
            self.v.validate_slider_inputs(5, 0.53)
        with self.assertRaisesRegex(ValueError, r"red_p must lie in \[0\.20, 0\.80\]"):
            self.v.validate_slider_inputs(5, 0.15)
        with self.assertRaisesRegex(ValueError, r"red_p must be finite"):
            self.v.validate_slider_inputs(5, float("nan"))
        with self.assertRaisesRegex(ValueError, r"n must be a non-negative integer"):
            self.v.expected_monochromatic_cliques(-1, 5, Fraction(1, 2))
        with self.assertRaisesRegex(ValueError, r"p_frac must be a Fraction"):
            self.v.expected_monochromatic_cliques(11, 5, 0.5)  # type: ignore[arg-type]

        with self.assertRaisesRegex(ValueError, r"C_5 witness failed"):
            self.v.verify_r33_c5_and_exhaustive_k6(corrupt_c5_chord=True)
        with self.assertRaisesRegex(ValueError, r"Goodman K_6 degree identity mismatched"):
            self.v.verify_r33_c5_and_exhaustive_k6(corrupt_goodman_formula=True)
        with self.assertRaisesRegex(ValueError, r"Z_8 circulant"):
            self.v.verify_r34_circulant8_and_parity(corrupt_bipartite_steps=True)
        with self.assertRaisesRegex(ValueError, r"Paley P\(17\) failed SRG"):
            self.v.verify_r44_paley17(corrupt_nonresidue_edges=True)
        with self.assertRaisesRegex(ValueError, r"Paley P\(17\) failed self-complementarity"):
            self.v.verify_r44_paley17(corrupt_multiplier=True)
        with self.assertRaisesRegex(ValueError, r"Paley P\(17\) failed \(K_4, K_4\)-freeness"):
            self.v.verify_r44_paley17(plant_mono_k4=True)
        with self.assertRaisesRegex(ValueError, r"Balanced first-moment witness mismatch at k=3"):
            self.v.verify_probabilistic_and_asymptotic_table(allow_weak_le_one=True)
        with self.assertRaisesRegex(ValueError, r"Balanced first-moment witness mismatch"):
            self.v.verify_probabilistic_and_asymptotic_table(drop_blue_term=True)
        with self.assertRaisesRegex(ValueError, r"Expected plateau n_1\(4, 0\.45\) = 6"):
            self.v.verify_probabilistic_and_asymptotic_table(corrupt_k4_plateau=True)
        with self.assertRaisesRegex(ValueError, r"Strict convexity at p=1/2 violated"):
            self.v.verify_probabilistic_and_asymptotic_table(corrupt_off_half_convexity=True)
        with self.assertRaisesRegex(ValueError, r"Strict grid argmax at p=0\.50 violated"):
            self.v.verify_probabilistic_and_asymptotic_table(corrupt_grid_argmax_tie=True)
        with self.assertRaisesRegex(ValueError, r"requires a prime q >= 5 with q == 1 \(mod 4\)"):
            self.v.count_paley_monochromatic_k5(25)
        with self.assertRaisesRegex(ValueError, r"requires a prime q >= 5 with q == 1 \(mod 4\)"):
            self.v.count_paley_monochromatic_k5(19)
        with self.assertRaisesRegex(ValueError, r"Paley P\(37\) failed 5-clique check"):
            self.v.verify_paley_37_and_41_k5(plant_p37_red_k5=True)

        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        report = json.loads(ok.stdout)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["states_checked"], 104)
        self.assertEqual(report["r33_exhaustive_k6"]["k6_extremal_coloring_count"], 1760)
        self.assertEqual(report["paley_37_and_41_k5"]["p41_red_k5_count"], 205)

        bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertNotEqual(bad.returncode, 0)
        bad_report = json.loads(bad.stdout)
        self.assertEqual(bad_report["status"], "FAIL")
        self.assertEqual(bad_report["controls_caught"], 13)
        self.assertEqual(bad_report["uncaught_controls"], [])
        for tag in (
            "c5_chord:",
            "goodman_identity:",
            "z8_bipartite:",
            "paley17_nonresidue:",
            "paley17_multiplier:",
            "paley17_planted_k4:",
            "weak_le_one_k3:",
            "dropped_blue_term:",
            "k4_plateau:",
            "off_half_convexity:",
            "grid_argmax_tie:",
            "paley_composite_25:",
            "paley37_planted_k5:",
        ):
            self.assertIn(tag, bad_report["error"])

    def test_node_es_module_104_state_solver_parity_and_csp(self) -> None:
        node_info = _find_node_cmd()
        if not node_info:
            self.skipTest("node runtime unavailable")
        node_cmd, node_env = node_info
        solvers_uri = SOLVERS_JS.resolve().as_uri()
        harness = f"""
const styleTrap = new Proxy({{}}, {{
  set() {{ throw new Error('CSP violation: inline .style mutation forbidden'); }}
}});
class El {{
  constructor(id, value = '') {{
    this.id = id;
    this.value = String(value);
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
    this.style = styleTrap;
  }}
  set innerHTML(_) {{ throw new Error('CSP violation: innerHTML forbidden'); }}
  set outerHTML(_) {{ throw new Error('CSP violation: outerHTML forbidden'); }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{
    if (k === 'style') throw new Error('CSP violation: setAttribute(style) forbidden');
    this.attrs[k] = String(v);
  }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const liveBadge = new El('tp-m15-live-badge');
const nodes = {{
  'tp-math-prime': new El('tp-math-prime', '5'),
  'tp-math-clause': new El('tp-math-clause', '0.50'),
  'tp-math-prime-val': new El('tp-math-prime-val'),
  'tp-math-clause-val': new El('tp-math-clause-val'),
  'tp-inline-prime': new El('tp-inline-prime'),
  'tp-readout-barrier': new El('tp-readout-barrier'),
  'tp-readout-flux': new El('tp-readout-flux'),
  'tp-readout-eth': new El('tp-readout-eth'),
  'tp-readout-qed': new El('tp-readout-qed'),
  'tp-readout-qed-box': new El('tp-readout-qed-box'),
  'tp-m15-floor-curve': new El('tp-m15-floor-curve'),
  'tp-m15-floor-bar': new El('tp-m15-floor-bar'),
  'tp-m15-ceil-bar': new El('tp-m15-ceil-bar'),
  'tp-m15-point': new El('tp-m15-point'),
  'tp-m15-status-lbl': new El('tp-m15-status-lbl'),
}};
let currentLang = 'en';
globalThis.window = {{ location: {{ pathname: '/math/m15/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? currentLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm15' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm15' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  pVal: nodes['tp-math-prime'].value,
  cVal: nodes['tp-math-clause'].value,
  pLbl: nodes['tp-math-prime-val'].textContent,
  cLbl: nodes['tp-math-clause-val'].textContent,
  inline: nodes['tp-inline-prime'].textContent,
  ariaNow: nodes['tp-inline-prime'].getAttribute('aria-valuenow'),
  ariaTxt: nodes['tp-inline-prime'].getAttribute('aria-valuetext'),
  r0: nodes['tp-readout-barrier'].textContent,
  r1: nodes['tp-readout-flux'].textContent,
  r2: nodes['tp-readout-eth'].textContent,
  r3: nodes['tp-readout-qed'].textContent,
  alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
  ptCx: nodes['tp-m15-point'].getAttribute('cx'),
  ptCy: nodes['tp-m15-point'].getAttribute('cy'),
  status: nodes['tp-m15-status-lbl'].textContent,
  badge: liveBadge.textContent,
}});
const out = {{ boot: snap(), grid: {{}}, clamps: {{}}, esAria: '' }};
if (typeof nodes['tp-math-prime'].listeners.input !== 'function') throw new Error('missing prime input listener');
if (typeof nodes['tp-math-clause'].listeners.input !== 'function') throw new Error('missing clause input listener');
for (let k = 3; k <= 10; k++) {{
  nodes['tp-math-prime'].value = String(k);
  nodes['tp-math-prime'].listeners.input();
  for (let step = 4; step <= 16; step++) {{
    const pStr = (step / 20).toFixed(2);
    nodes['tp-math-clause'].value = pStr;
    nodes['tp-math-clause'].listeners.input();
    out.grid[`${{k}}_${{pStr}}`] = snap();
  }}
}}
for (const [tag, kv, pv] of [['low', '1', '0.02'], ['high', '99', '0.99'], ['nan', 'abc', 'xyz']]) {{
  nodes['tp-math-prime'].value = kv;
  nodes['tp-math-clause'].value = pv;
  nodes['tp-math-clause'].listeners.input();
  out.clamps[tag] = snap();
}}
currentLang = 'es-MX';
nodes['tp-math-prime'].value = '5';
nodes['tp-math-clause'].value = '0.50';
nodes['tp-math-prime'].listeners.input();
out.esAria = nodes['tp-inline-prime'].getAttribute('aria-valuetext');
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [*node_cmd, "--input-type=module", "-e", harness],
            capture_output=True, text=True, encoding="utf-8", env=node_env, timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)

        # Boot matches default (k=5, p=0.50) and printed FOLIO['readouts']
        boot = payload["boot"]
        self.assertEqual(boot["r0"], m15.FOLIO["readouts"][0]["value"])
        self.assertEqual(boot["r1"], m15.FOLIO["readouts"][1]["value"])
        self.assertEqual(boot["r2"], m15.FOLIO["readouts"][2]["value"])
        self.assertEqual(boot["r3"], m15.FOLIO["readouts"][3]["value"])
        self.assertEqual(boot["ariaNow"], "5")
        self.assertEqual(boot["ariaTxt"], "Clique Target Size k = 5")

        # All 104 grid states match exact Python Fraction verifier
        self.assertEqual(len(payload["grid"]), 104)
        for k in range(3, 11):
            bal_floor = self.v.first_moment_witness_n1(k, Fraction(1, 2)) + 1
            es_binom = math.comb(2 * k - 2, k - 1)
            spencer = _js_to_fixed((math.sqrt(2.0) / math.e) * k * (2.0 ** (k / 2.0)), 2)
            for step in range(4, 17):
                p_frac = Fraction(step, 20)
                p_str = _js_to_fixed(float(p_frac), 2)
                got = payload["grid"][f"{k}_{p_str}"]
                n1 = self.v.first_moment_witness_n1(k, p_frac)
                fl = n1 + 1
                exp_frac = self.v.expected_monochromatic_cliques(n1, k, p_frac)
                exp_scaled = (exp_frac.numerator * 1_000_000_000 + exp_frac.denominator // 2) // exp_frac.denominator
                exp_str = f"{exp_scaled / 1e9:.6f}"
                self.assertEqual(got["pVal"], str(k))
                self.assertEqual(got["cVal"], p_str)
                self.assertEqual(got["inline"], f"k = {k}")
                self.assertEqual(got["ariaNow"], str(k))
                self.assertEqual(got["r0"], f"R({k}, {k}) ≥ {fl} (n_1 = {n1}, E = {exp_str})")
                self.assertEqual(
                    got["r1"],
                    f"C({2 * k - 2}, {k - 1}) = {es_binom:,} · Spencer LLL {spencer} (asymptotic leading term, not a bound at this k)",
                )
                if k >= 6:
                    self.assertEqual(
                        got["r2"],
                        f"{bal_floor} ≤ R({k}, {k}) ≤ {es_binom:,} · asymp. Book (4 − ε)^k",
                    )
                self.assertEqual(got["alert"], "false" if k <= 4 else "true")
                h_floor = max(10, min(154, _js_round_pos((math.log10(max(2.0, fl)) / 4.75) * 154.0)))
                self.assertEqual(got["ptCx"], str(60 + (k - 3) * 38))
                self.assertEqual(got["ptCy"], str(184 - h_floor))
                self.assertEqual(got["status"], f"k = {k}, p = {p_str}: floor ≥ {fl} · C({2 * k - 2},{k - 1}) = {es_binom:,}")
                self.assertIn(got["r0"], got["badge"])

        self.assertEqual(payload["clamps"]["low"]["pVal"], "3")
        self.assertEqual(payload["clamps"]["low"]["cVal"], "0.20")
        self.assertEqual(payload["clamps"]["high"]["pVal"], "10")
        self.assertEqual(payload["clamps"]["high"]["cVal"], "0.80")
        self.assertEqual(payload["clamps"]["nan"]["pVal"], "5")
        self.assertEqual(payload["clamps"]["nan"]["cVal"], "0.50")
        self.assertEqual(payload["esAria"], "Tamaño objetivo de clique k = 5")


if __name__ == "__main__":
    unittest.main()
