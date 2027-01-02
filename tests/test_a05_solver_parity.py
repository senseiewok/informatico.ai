#!/usr/bin/env python3
"""Parity, strict input-validation, grounding, QRD Gauss-sum, playground-to-solver, CSP/SVG, and bilingual JS tests for Architecture Folio A.05."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import html.parser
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

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.architecture import a05 as a05_folio  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402
from folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402
from folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402
from folios.seo_copy import FOLIO_SEO  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a05" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a05" / "index.html", "es"),
)
VERIFIER_PATH = ROOT / "skills" / "architecture" / "a05" / "verify_a05_sabine_eyring_qrd.py"
SKILL_MD = ROOT / "skills" / "architecture" / "a05" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ARCH_PATH = ROOT / "src" / "modules" / "playgrounds-architecture.mjs"
CACHE_PATH = ROOT / "data" / "folio-citations.cache.json"
READOUT_IDS = (
    "tp-readout-thrust",
    "tp-readout-kern",
    "tp-readout-arch-r2",
    "tp-readout-arch-status",
)
EXPECTED_A05_DOIS = (
    "10.1103/physrevx.7.021034",
    "10.1121/1.1915175",
    "10.1121/1.2118327",
    "10.1121/1.380425",
    "10.1121/1.382601",
    "10.1121/1.384464",
    "10.1121/1.393907",
    "10.1121/1.393908",
    "10.1121/1.423870",
    "10.1145/3372885.3373824",
    "10.1145/3524456",
    "10.1162/qss_a_00146",
)


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_a05_sabine_eyring_qrd", VERIFIER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load verifier {VERIFIER_PATH}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _ParagraphWordCounter(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._skip = 0
        self._buf: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ("script", "style"):
            self._skip += 1
        elif tag == "p" and not self._skip:
            self._depth += 1
            if self._depth == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self._skip:
            self._skip -= 1
        elif tag == "p" and self._depth > 0:
            self._depth -= 1
            if self._depth == 0:
                text = " ".join("".join(self._buf).split())
                if text:
                    self.paragraphs.append(text)

    def handle_data(self, data: str) -> None:
        if self._depth > 0 and not self._skip:
            self._buf.append(data)


class _AnalogyBoxExtractor(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_box = 0
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        cls = attr_map.get("class") or ""
        if self._in_box > 0:
            self._in_box += 1
        elif "tp-analogy-box" in cls.split():
            self._in_box = 1

    def handle_endtag(self, tag: str) -> None:
        if self._in_box > 0:
            self._in_box -= 1

    def handle_data(self, data: str) -> None:
        if self._in_box > 0:
            self._buf.append(data)

    def text(self) -> str:
        return " ".join("".join(self._buf).split())


class _ElementTextByIdExtractor(html.parser.HTMLParser):
    def __init__(self, wanted_ids: tuple[str, ...]) -> None:
        super().__init__()
        self._wanted = set(wanted_ids)
        self._active_id: str | None = None
        self._depth = 0
        self._buf: list[str] = []
        self.by_id: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        el_id = attr_map.get("id")
        if self._active_id is not None:
            self._depth += 1
        elif el_id in self._wanted:
            self._active_id = el_id
            self._depth = 1
            self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if self._active_id is not None:
            self._depth -= 1
            if self._depth == 0:
                self.by_id[self._active_id] = " ".join("".join(self._buf).split())
                self._active_id = None

    def handle_data(self, data: str) -> None:
        if self._active_id is not None:
            self._buf.append(data)


def extract_readout_slots(html_text: str) -> dict[str, str]:
    ext = _ElementTextByIdExtractor(READOUT_IDS)
    ext.feed(html_text)
    ext.close()
    missing = [rid for rid in READOUT_IDS if rid not in ext.by_id]
    if missing:
        raise ValueError(f"missing readout slot id(s): {missing}")
    return ext.by_id


def _count_visible_p_words(page: Path) -> int:
    parser = _ParagraphWordCounter()
    parser.feed(page.read_text(encoding="utf-8"))
    parser.close()
    return sum(len(p.split()) for p in parser.paragraphs)


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _parse_js_float(raw: object) -> float:
    if isinstance(raw, bool):
        return math.nan
    if isinstance(raw, (int, float)):
        return float(raw)
    try:
        return float(str(raw).strip())
    except ValueError:
        return math.nan


def evaluate_a05_browser_slider(
    alpha_bar: object = 0.44,
    p_qrd: object = 13,
    lang: str = "en",
) -> dict[str, object]:
    """Mirror src/modules/solvers.mjs a05 branch 1-to-1 across EN and ES-MX."""
    raw_alpha = _parse_js_float(alpha_bar)
    raw_p = _parse_js_float(p_qrd)
    is_es = lang.lower().startswith("es")

    if math.isfinite(raw_alpha) and 0.0 < raw_alpha < 1.0:
        a_eff = min(0.72, max(0.12, raw_alpha))
    else:
        a_eff = 0.44

    if math.isfinite(raw_p) and 5.0 <= raw_p <= 23.0:
        p_eff = 5 + 2 * math.floor((raw_p - 5.0) / 2.0 + 0.5)
    else:
        p_eff = 13

    t60 = (0.161 * 2400.0) / (-1075.0 * math.log(1.0 - a_eff))
    sti = min(0.88, max(0.42, 0.74 - 0.22 * (t60 - 0.62)))
    c50_val = 4.8 - 6.5 * (t60 - 0.62)

    a_str = _js_to_fixed(a_eff, 2)
    t60_str = _js_to_fixed(t60, 2)
    sti_str = _js_to_fixed(sti, 2)
    raw_c50 = _js_to_fixed(c50_val, 1)
    c50_str = "0.0" if float(raw_c50) == 0.0 else raw_c50
    meets_sti = float(sti_str) >= 0.68
    c50_prefix = "+" if float(c50_str) >= 0.0 else ""
    t_ref0 = (0.161 * 2400.0) / (-1075.0 * math.log(1.0 - 0.44))
    if t60 <= t_ref0:
        dx = 305.0 * (t60 / t_ref0)
    elif t60 <= 1.85:
        dx = 305.0 + 195.0 * ((t60 - t_ref0) / (1.85 - t_ref0))
    else:
        dx = 500.0 + 56.0 * min(1.0, (t60 - 1.85) / (2.82 - 1.85))
    x_end = 60 + min(556, max(90, math.floor(dx + 0.5)))

    if is_es:
        r0_txt = f"{t60_str} s (vs 1.85 s sin tratar, ilustrativo)"
        r1_txt = f"{sti_str} ({'meta del folio ≥ 0.68' if meets_sti else 'bajo meta del folio 0.68'})"
        r3_txt = "TEXTO FIJO · ESTIMACIONES ILUSTRATIVAS DEL MODELO (NO MEDIDAS)"
        eyring_lbl = f"Eyring: {t60_str} s · STI {sti_str} (ilustr.)"
        aria_valtxt = f"Coeficiente medio de absorción igual a {a_str}"
    else:
        r0_txt = f"{t60_str} s (vs 1.85 s illustrative untreated)"
        r1_txt = f"{sti_str} ({'folio target ≥ 0.68' if meets_sti else 'below folio target 0.68'})"
        r3_txt = "FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)"
        eyring_lbl = f"Eyring: {t60_str} s · STI {sti_str} (illus.)"
        aria_valtxt = f"Mean acoustic absorption coefficient equals {a_str}"

    return {
        "alpha_label": f"α_bar = {a_str}",
        "p_label": f"p = {p_eff}",
        "inline_alpha": f"α_bar = {a_str}",
        "aria_valuenow": a_str,
        "aria_valuetext": aria_valtxt,
        "t60_unrounded": t60,
        "sti_unrounded": sti,
        "x_end": x_end,
        "r0": r0_txt,
        "r1": r1_txt,
        "r2": f"{c50_prefix}{c50_str} dB",
        "r3": r3_txt,
        "alert": "false" if meets_sti else "true",
        "eyring_d": f"M 60 36 L {x_end} 182",
        "eyring_lbl": eyring_lbl,
        "live_badge": f"[LIVE A05] {r0_txt}",
    }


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
            if re.search(r"(?:^|\s)#", val):
                raise ValueError(f"unquoted YAML comment '#' in frontmatter {key.strip()}: {val}")
            if val[0] in "[{*&!|>%@`":
                raise ValueError(f"unquoted YAML indicator {val[0]!r} in frontmatter {key.strip()}")
            if "<" in val or ">" in val:
                raise ValueError(f"angle bracket in frontmatter {key.strip()}: {val}")
        parsed[key.strip()] = val
    return parsed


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


class A05SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_solvers_mjs_static_wiring_and_init_hook(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "a05") {', js_src)
        self.assertIn("const rawAlpha = parseFloat(archSpanInput.value);", js_src)
        self.assertIn("const rawP = parseFloat(archLoadInput.value);", js_src)
        self.assertIn("const meetsSti = Number(stiStr) >= 0.68;", js_src)
        self.assertIn("FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)", js_src)
        self.assertIn('syncSvgStageTelemetry("a05", r0Txt);', js_src)
        self.assertRegex(js_src, r'initArchSlug\s*===\s*"a05"')
        self.assertIn('active === "a05"', js_src)

        svg_src = a05_folio.LONGFORM_DATA["svg"]
        self.assertEqual(svg_src.count('data-custom-curve="1"'), 2)
        self.assertIn('id="tp-svg-stage-1"', svg_src)
        self.assertIn('id="tp-a05-eyring-label"', svg_src)

    def test_metadata_scite_cache_and_non_design_boundaries(self) -> None:
        self.assertEqual(
            a05_folio.FOLIO["primary_kernel"],
            "skills/architecture/a05/verify_a05_sabine_eyring_qrd.py",
        )
        self.assertTrue(VERIFIER_PATH.is_file())
        self.assertTrue(a05_folio.FOLIO.get("reference_only_verifier"))
        self.assertEqual(
            a05_folio.FOLIO["kernel_verdict"],
            "Checked against stdlib Sabine–Eyring & QRD script",
        )
        self.assertEqual(
            a05_folio.FOLIO["kernel_verdict_es"],
            "Comprobado con el script stdlib de Sabine–Eyring y QRD",
        )
        self.assertEqual(a05_folio.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(a05_folio.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(a05_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(a05_folio.PLATE_CAPTION["alt"], PLATE_ALTS["a05"])
        self.assertEqual(a05_folio.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["a05"])
        self.assertLessEqual(len(a05_folio.PLATE_CAPTION["alt"]), 125)
        self.assertIn("period-7", a05_folio.META_3D[0].lower())
        self.assertNotIn("7-well", a05_folio.META_3D[0].lower())
        self.assertIn("11 stepped strips", a05_folio.META_3D[1].lower())
        self.assertIn("uncalibrated", a05_folio.META_3D[1].lower())
        self.assertEqual(a05_folio.ES_TRANSLATION["deep_es"], "")
        self.assertTrue(bool(a05_folio.LONGFORM_DATA.get("why_it_matters")))

        self.assertIn(HEADLINES["a05"]["support_en"], a05_folio.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["a05"]["support_es"], a05_folio.ES_TRANSLATION["plain_es"])
        self.assertIn(
            "none of its numbers may be used on a real room or structure",
            a05_folio.LONGFORM_DATA["act1_plain_bridge"].lower(),
        )
        seo_t_en, seo_d_en, seo_t_es, seo_d_es = FOLIO_SEO["a05"]
        self.assertTrue(20 <= len(seo_t_en) <= 70)
        self.assertTrue(60 <= len(seo_d_en) <= 160)
        self.assertTrue(20 <= len(seo_t_es) <= 70)
        self.assertTrue(60 <= len(seo_d_es) <= 160)
        self.assertIn("not a design method", seo_d_en.lower())
        self.assertIn("no método de diseño", seo_d_es.lower())
        self.assertNotIn("real echo", PLAYGROUNDS_META["a05"]["prompt_en"].lower())

        cache = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        for d in EXPECTED_A05_DOIS:
            self.assertIn(f"doi:{d}", cache)
            self.assertTrue(cache[f"doi:{d}"].get("found"))
            self.assertIn(f"scite:{d}", cache)
            self.assertTrue(cache[f"scite:{d}"].get("found"))
            self.assertFalse(cache[f"scite:{d}"].get("retracted"))

        sc_cache = cache["scite:10.1121/1.1915175"]
        self.assertEqual(sc_cache["citing_publications"], 258)
        self.assertEqual(sc_cache["citing_publications"], a05_folio.FOLIO["scite"]["citing_publications"])
        self.assertEqual(sc_cache["supporting"], a05_folio.FOLIO["scite"]["supporting"])
        self.assertEqual(sc_cache["mentioning"], a05_folio.FOLIO["scite"]["mentioning"])
        self.assertEqual(sc_cache["contrasting"], a05_folio.FOLIO["scite"]["contrasting"])
        classified_total = sc_cache["supporting"] + sc_cache["mentioning"] + sc_cache["contrasting"]
        self.assertEqual(classified_total, 88)
        self.assertEqual(classified_total + sc_cache["unclassified"], sc_cache["total_smart_citations"])
        summary = a05_folio.FOLIO["scite"]["summary"]
        self.assertIn("[observed: Scite ML citation classification, accessed 2026-12-26", summary)
        self.assertIn("258 citing publications", summary)
        self.assertIn("distinct from 88 classified citation statements", summary)
        self.assertNotIn("98 classified citation statements", summary)
        self.assertIn("out of 98 total smart citations including 10 unclassified", summary)

    def test_earned_verifier_discrete_bounces_qrd_composite_criterion_and_html_parity(self) -> None:
        se = self.v.evaluate_sabine_eyring(2400.0, 1075.0, 0.44)
        self.assertAlmostEqual(se["t60_eyring_unrounded_s"], 0.619921, places=5)
        self.assertEqual(se["t60_eyring_2dp_s"], 0.62)
        self.assertAlmostEqual(se["t60_sabine_unrounded_s"], 0.816913, places=5)
        self.assertEqual(se["t60_sabine_2dp_s"], 0.82)
        self.assertGreater(se["sabine_minus_eyring_s"], 0.19)

        mfp = self.v.simulate_eyring_discrete_bounces(2400.0, 1075.0, 0.44)
        self.assertAlmostEqual(mfp["k60_bounces"], (-6.0 * math.log(10.0)) / math.log(0.56), places=11)
        self.assertAlmostEqual(mfp["t60_metric_s"], se["t60_eyring_unrounded_s"], places=11)

        # Wideband QRD harmonic-spatial DFT Gauss-sum criterion (gcd(m, N) == 1 across m = 1..N-1)
        expected_composite_zeros = {9: 12, 15: 64, 21: 120}
        for mod_n in range(5, 24, 2):
            band = self.v.evaluate_schroeder_qrd_band(mod_n, 500.0, 343.0)
            self.assertLess(band["parseval_max_error"], 1e-10)
            self.assertLess(band["m1_max_dft_error"], 1e-10)
            exp_non_flat = [m for m in range(1, mod_n) if math.gcd(m, mod_n) > 1]
            self.assertEqual(band["non_flat_harmonics"], exp_non_flat)
            if mod_n in expected_composite_zeros:
                self.assertFalse(band["is_prime"])
                self.assertEqual(band["zero_energy_lobes"], expected_composite_zeros[mod_n])
                self.assertGreater(band["band_max_dft_error"], 2.9)
            else:
                self.assertTrue(band["is_prime"])
                self.assertEqual(band["zero_energy_lobes"], 0)
                self.assertLess(band["band_max_dft_error"], 1e-12)

        prime_wells = self.v.evaluate_schroeder_qrd_wells(13)
        self.assertEqual(len(prime_wells["residues"]), 13)
        self.assertAlmostEqual(prime_wells["dft_nontrivial_mag"], math.sqrt(13.0), places=12)
        self.assertLess(prime_wells["max_dft_mag_error"], 1e-12)

        normal_rep = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal_rep["status"], "PASS")
        planted_rep = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted_rep["status"], "FAIL")
        self.assertGreaterEqual(len(planted_rep["failures"]), 10)
        self.assertTrue(any("Eyring" in f for f in planted_rep["failures"]), planted_rep["failures"])
        self.assertTrue(any("QRD" in f for f in planted_rep["failures"]), planted_rep["failures"])

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER_PATH), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0)
        opt_json = json.loads(opt_fail.stdout)
        self.assertEqual(opt_json["status"], "FAIL")
        self.assertTrue(any("Eyring" in f for f in opt_json["failures"]))
        self.assertTrue(any("QRD" in f for f in opt_json["failures"]))

        below_32 = evaluate_a05_browser_slider(0.32, 13.0)
        boundary_33 = evaluate_a05_browser_slider(0.33, 13.0)
        pass_34 = evaluate_a05_browser_slider(0.34, 13.0)
        self.assertEqual(below_32["r0"], "0.93 s (vs 1.85 s illustrative untreated)")
        self.assertEqual(below_32["r1"], "0.67 (below folio target 0.68)")
        self.assertEqual(below_32["alert"], "true")
        self.assertEqual(boundary_33["r1"], "0.68 (folio target ≥ 0.68)")
        self.assertEqual(boundary_33["alert"], "false")
        self.assertEqual(pass_34["r0"], "0.87 s (vs 1.85 s illustrative untreated)")
        self.assertEqual(pass_34["r1"], "0.69 (folio target ≥ 0.68)")
        self.assertEqual(pass_34["alert"], "false")

        prev_x_end: int | None = None
        for i_a in range(31):
            a_pt = round(0.12 + i_a * 0.02, 2)
            ev_ref_row = evaluate_a05_browser_slider(a_pt, 13)
            x_end_val = int(ev_ref_row["x_end"])
            t60_val = float(ev_ref_row["t60_unrounded"])
            self.assertEqual(x_end_val < 560, t60_val < 1.85)
            self.assertEqual(x_end_val > 560, t60_val > 1.85)
            if prev_x_end is not None:
                self.assertLess(x_end_val, prev_x_end)
            prev_x_end = x_end_val
            for p_pt in range(5, 24, 2):
                ev = evaluate_a05_browser_slider(a_pt, float(p_pt))
                sti_disp = float(str(ev["r1"]).split()[0])
                self.assertEqual(ev["r3"], "FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)")
                if ev["alert"] == "false":
                    self.assertGreaterEqual(sti_disp, 0.68)
                else:
                    self.assertLess(sti_disp, 0.68)

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        parsed_fm = parse_strict_frontmatter(skill_txt)
        self.assertEqual(parsed_fm["name"], "tectonic-acoustics-sabine-eyring")
        self.assertIn("verify_a05_sabine_eyring_qrd.py --planted-defect", skill_txt)
        self.assertIn("not an architectural or room-acoustics design method", skill_txt.lower())
        self.assertIn("none of its numbers", skill_txt.lower())

        uk_rx = re.compile(r"\b(?:theatre|theatres|centre|centres|metre|metres|modelling|neighbour)\b", re.I)
        forbidden_design_rx = re.compile(
            r"design[\s-]+study|untested design proposal|propuesta de diseño no probada|meta de diseño|estudio de diseño|\bscreening\b",
            re.I,
        )
        ref_slider = evaluate_a05_browser_slider(0.44, 13, lang="en")

        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            self.assertIsNone(uk_rx.search(txt), f"UK spelling in {page}: {uk_rx.search(txt)}")
            self.assertIsNone(
                forbidden_design_rx.search(txt),
                f"Rule-5 forbidden design-study/screening phrase in {page}: {forbidden_design_rx.search(txt)}",
            )

            slots = extract_readout_slots(txt)
            self.assertEqual(slots["tp-readout-thrust"], ref_slider["r0"], page.name)
            self.assertEqual(slots["tp-readout-kern"], ref_slider["r1"], page.name)
            self.assertEqual(slots["tp-readout-arch-r2"], ref_slider["r2"], page.name)
            self.assertEqual(slots["tp-readout-arch-status"], ref_slider["r3"], page.name)

            box_ext = _AnalogyBoxExtractor()
            box_ext.feed(txt)
            box_ext.close()
            box_txt = box_ext.text()
            if lang == "en":
                self.assertIn("Mean Acoustic Absorption Coefficient", box_txt, page.name)
                self.assertIn("Schroeder QRD Prime Modulus", box_txt, page.name)
            else:
                self.assertIn("Coeficiente de Absorción Acústica Promedio", box_txt, page.name)
                self.assertIn("Módulo Primo QRD de Schroeder", box_txt, page.name)
                self.assertNotIn("Mean Acoustic Absorption Coefficient", box_txt, page.name)
                self.assertNotIn("Schroeder QRD Prime Modulus", box_txt, page.name)
            self.assertIsNone(
                re.search(r"[=^√]|\.\.|\b[A-Za-z]_[A-Za-z0-9]+\b", box_txt),
                f"Symbol or range token leaked into Pace 3 of {page}: {box_txt}",
            )

            self.assertIn('<span id="tp-arch-rise-val">α_bar = 0.44</span>', txt)
            self.assertIn('<span id="tp-arch-load-val">p = 13</span>', txt)
            self.assertIn('<span id="tp-inline-rise" class="tp-scrub">α_bar = 0.44</span>', txt)
            self.assertNotIn("tectonic_verify.py", txt)
            self.assertNotIn("7-well", txt.lower())
            self.assertNotIn("structural &amp; civil engineering specification bridge", txt.lower())
            self.assertIn('data-en="Checked against stdlib Sabine–Eyring &amp; QRD script"', txt)
            self.assertIn("verify_a05_sabine_eyring_qrd.py", txt)
            why_m = re.search(r'class="tp-why-matters-lead"[\s\S]{0,400}?<p\s+data-en="([^"]+)"', txt)
            self.assertIsNotNone(why_m, f"Missing .tp-why-matters-lead <p data-en> in {page}")
            self.assertIn("Listening in an echoey room", why_m.group(1) if why_m else "")

            p_words = _count_visible_p_words(page)
            self.assertGreaterEqual(p_words, 2000, f"{page} fell below 2,000 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLess(p_words, 3901, f"improve mode must shorten EN <p> words (< 3901, got {p_words})")
                declared_wc = int(a05_folio.FOLIO["word_count"].split()[0].replace(",", ""))
                self.assertLessEqual(abs(p_words - declared_wc), 80, f"word_count {declared_wc} drifted from {p_words}")
                self.assertIn("not an architectural or room-acoustics design method", txt.lower())
                self.assertIn("none of its numbers may be used on a real room or structure", txt.lower())
                self.assertIn("where the analogy stops:", txt.lower())
                self.assertIn("258 citing publications", txt.lower())
                self.assertIn("gcd(m, n) = 1", txt.lower())
            else:
                self.assertLess(p_words, 4047, f"improve mode must shorten ES-MX <p> words (< 4047, got {p_words})")
                self.assertIn("no un método de diseño arquitectónico ni acústico", txt.lower())
                self.assertIn("ninguna de sus cifras puede usarse en una sala ni estructura real", txt.lower())
                self.assertIn("donde termina la analogía:", txt.lower())
                self.assertIn("gcd(m, n) = 1", txt.lower())

    def test_clap_playground_matches_deep_lab_eyring_and_sti_model(self) -> None:
        pg_src = PLAYGROUNDS_ARCH_PATH.read_text(encoding="utf-8")
        a05_block = pg_src[pg_src.index("function a05(pg)") : pg_src.index("function a06(pg)")]
        self.assertNotIn("0.86 - 0.14", a05_block)
        self.assertNotIn("rt60: 2.65", a05_block)
        self.assertNotIn("rt60: 1.15", a05_block)
        self.assertIn("(0.161 * 2400.0) / (-1075.0 * Math.log(1.0 - alpha))", a05_block)
        self.assertIn("0.74 - 0.22 * (t60 - 0.62)", a05_block)

        for _preset_id, alpha_p, exp_t60, exp_sti in self.v.PLAYGROUND_PRESETS:
            st_py = self.v.evaluate_a05_state(alpha_p, 13)
            self.assertEqual(st_py["t60_str"], exp_t60)
            self.assertEqual(st_py["sti_str"], exp_sti)

        found = _find_node_cmd()
        if found is None:
            if os.environ.get("INFORMATICO_ALLOW_NO_NODE") == "1":
                self.skipTest("No Node/Electron runtime available (INFORMATICO_ALLOW_NO_NODE=1)")
            self.fail("No Node/Electron runtime available for playground parity check")
        cmd_prefix, env = found
        pg_uri = PLAYGROUNDS_ARCH_PATH.resolve().as_uri()
        harness = f"""
import {{ PLAYGROUNDS }} from {json.dumps(pg_uri)};
let toggleOpts = null;
let drawFn = null;
let onChangeFn = null;
let keyFn = null;
let pgEs = false;
let insightEn = '';
let insightEs = '';
const texts = [];
let playedRt60 = [];
let btnClick = null;
const pg = {{
  W: 760,
  H: 400,
  pal: {{ slate: '#555', card: '#fff', ruleStrong: '#222', sienna: '#941', ink: '#111', minium: '#b32', prussian: '#135', verdigris: '#276' }},
  c2d: {{ save() {{}}, restore() {{}}, strokeRect() {{}}, beginPath() {{}}, arc() {{}}, stroke() {{}}, moveTo() {{}}, lineTo() {{}}, set strokeStyle(_v) {{}}, set lineWidth(_v) {{}}, set globalAlpha(_v) {{}} }},
  audio: {{ playClap({{ rt60 }}) {{ playedRt60.push(rt60); }} }},
  reducedMotion: () => false,
  requestDraw() {{}},
  clear() {{}},
  L: (en, es) => (pgEs ? es : en),
  text(s) {{ texts.push(String(s)); }},
  roundRect() {{}},
  line() {{}},
  circle() {{}},
  pill() {{}},
  setInsight(en, es) {{ insightEn = String(en); insightEs = String(es); }},
  onPointer() {{}},
  onKey(fn) {{ keyFn = fn; }},
  addToggleGroup(cfg) {{ toggleOpts = cfg.options; onChangeFn = cfg.onChange; }},
  addButton(cfg) {{ btnClick = cfg.onClick; }},
  startLoop(fn) {{ drawFn = fn; }},
}};
PLAYGROUNDS.a05(pg);
const out = {{}};
for (const opt of toggleOpts) {{
  texts.length = 0;
  playedRt60 = [];
  pgEs = false;
  onChangeFn(opt.id);
  btnClick();
  drawFn(0.016, 0.016);
  const tLine = texts.find((s) => s.startsWith('T_60:'));
  const sLine = texts.find((s) => s.includes('STI (lin.) ='));
  texts.length = 0;
  pgEs = true;
  drawFn(0.016, 0.032);
  const sLineEs = texts.find((s) => s.includes('STI lineal ='));
  keyFn({{ key: 'Enter' }});
  out[opt.id] = {{
    tLine,
    sLine,
    sLineEs,
    insightEn,
    insightEs,
    labelEs: opt.labelEs,
    played: playedRt60[0],
    keyPlayed: playedRt60[1],
  }};
}}
process.stdout.write(JSON.stringify(out));
"""
        proc = subprocess.run(
            cmd_prefix + ["--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Playground Node harness failed:\n{proc.stderr}\n{proc.stdout}")
        got = json.loads(proc.stdout)
        for preset_id, alpha_p, exp_t60, exp_sti in (
            ("concrete", 0.18, "1.81", "0.48"),
            ("wood", 0.44, "0.62", "0.74"),
            ("velvet", 0.64, "0.35", "0.80"),
        ):
            st = self.v.evaluate_a05_state(alpha_p, 13)
            self.assertEqual(got[preset_id]["tLine"], f"T_60: {exp_t60} s")
            self.assertEqual(got[preset_id]["sLine"], f"ᾱ = {alpha_p:.2f} · STI (lin.) = {exp_sti}")
            self.assertEqual(got[preset_id]["sLineEs"], f"ᾱ = {alpha_p:.2f} · STI lineal = {exp_sti}")
            self.assertIn(f"ᾱ = {alpha_p:.2f}", got[preset_id]["labelEs"])
            for ins in (got[preset_id]["insightEn"], got[preset_id]["insightEs"]):
                self.assertIn(f"ᾱ = {alpha_p:.2f}", ins)
                self.assertIn(f"{exp_t60} s", ins)
                self.assertIn(exp_sti, ins)
            self.assertAlmostEqual(got[preset_id]["played"], st["t60_eyring_s"], places=10)
            self.assertAlmostEqual(got[preset_id]["keyPlayed"], st["t60_eyring_s"], places=10)

    def test_strict_input_validation_and_planted_defects_with_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"alpha_bar must be a finite real number"):
            self.v.evaluate_sabine_eyring(alpha_bar=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"alpha_bar must lie strictly inside \(0, 1\)"):
            self.v.evaluate_sabine_eyring(alpha_bar=1.0)
        with self.assertRaisesRegex(ValueError, r"alpha_bar must lie strictly inside \(0, 1\)"):
            self.v.evaluate_sabine_eyring(alpha_bar=0.0)
        with self.assertRaisesRegex(ValueError, r"volume_m3 must be strictly positive"):
            self.v.evaluate_sabine_eyring(volume_m3=-10.0)
        with self.assertRaisesRegex(ValueError, r"area_m2 must be finite"):
            self.v.evaluate_sabine_eyring(area_m2=math.nan)
        with self.assertRaisesRegex(ValueError, r"prime_p=9 must be an odd prime"):
            self.v.evaluate_schroeder_qrd_wells(prime_p=9)
        with self.assertRaisesRegex(ValueError, r"prime_p=15 must be an odd prime"):
            self.v.evaluate_schroeder_qrd_wells(prime_p=15)
        with self.assertRaisesRegex(ValueError, r"modulus_n=12 must be an odd integer"):
            self.v.evaluate_schroeder_qrd_band(modulus_n=12)
        with self.assertRaisesRegex(ValueError, r"alpha_bar must lie in \[0\.12, 0\.72\]"):
            self.v.validate_a05_slider_domain(alpha_bar=4.5, p_qrd=13)
        with self.assertRaisesRegex(ValueError, r"p_qrd=3 must be an odd integer stop in \[5, 23\]"):
            self.v.validate_a05_slider_domain(alpha_bar=0.44, p_qrd=3)
        with self.assertRaisesRegex(ValueError, r"p_qrd=12 must be an odd integer stop in \[5, 23\]"):
            self.v.validate_a05_slider_domain(alpha_bar=0.44, p_qrd=12)
        with self.assertRaisesRegex(ValueError, r"p_qrd=99 must be an odd integer stop in \[5, 23\]"):
            self.v.validate_a05_slider_domain(alpha_bar=0.44, p_qrd=99)
        with self.assertRaisesRegex(ValueError, r"missing readout slot id"):
            extract_readout_slots('<div id="tp-readout-thrust">0.62 s</div>')
        corrupted_slots = extract_readout_slots(
            '<span id="tp-readout-thrust">10.62 s (vs 1.85 s illustrative untreated)</span>'
            '<span id="tp-readout-kern">0.74 (folio target ≥ 0.68)</span>'
            '<span id="tp-readout-arch-r2">+4.8 dB</span>'
            '<span id="tp-readout-arch-status">FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)</span>'
        )
        self.assertNotEqual(corrupted_slots["tp-readout-thrust"], "0.62 s (vs 1.85 s illustrative untreated)")
        with self.assertRaisesRegex(ValueError, r"unquoted ':' mapping"):
            parse_strict_frontmatter("---\nname: x\ndescription: mode: bad\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, r"angle bracket"):
            parse_strict_frontmatter("---\nname: x\ndescription: STI >= 0.68\n---\nbody\n")

    def test_browser_solvers_mjs_grid_bilingual_lang_toggle_csp_and_fallbacks(self) -> None:
        found = _find_node_cmd()
        if found is None:
            if os.environ.get("INFORMATICO_ALLOW_NO_NODE") == "1":
                self.skipTest("No Node/Electron runtime available (INFORMATICO_ALLOW_NO_NODE=1)")
            self.fail("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        readouts = a05_folio.FOLIO["readouts"]
        grid_cases: list[tuple[object, object]] = [
            (round(0.12 + i_a * 0.02, 2), p_pt)
            for i_a in range(31)
            for p_pt in range(5, 24, 2)
        ] + [
            (0.33, 13),
            (0.2322, 13),
            ("NaN", "NaN"),
            ("4.5", "0.032"),
            ("0", "3"),
            ("1.0", "99"),
            ("0.05", "12"),
            ("0.95", "6"),
        ]
        harness = f"""
import {{ initPlateSolvers, initUniversalSvgAndControlAnimations }} from {json.dumps(solvers_uri)};
const noStyleProxy = new Proxy({{}}, {{
  set(_t, prop) {{ throw new Error('CSP style-src-attr violation on style.' + String(prop)); }}
}});
class El {{
  constructor(id, txt = '', val = '', attrs = {{}}) {{
    this.id = id;
    this.textContent = String(txt);
    this.value = String(val);
    this.min = attrs.min || '';
    this.max = attrs.max || '';
    this.step = attrs.step || '0.02';
    this.dataset = {{}};
    this.attrs = {{ ...attrs }};
    this.listeners = {{}};
    this.children = [];
    this.classList = {{ add() {{}}, remove() {{}}, toggle() {{ return false; }}, contains() {{ return false; }} }};
    this.style = {{ setProperty() {{}} }};
  }}
  addEventListener(ev, fn) {{ (this.listeners[ev] = this.listeners[ev] || []).push(fn); }}
  fire(ev) {{ for (const fn of (this.listeners[ev] || [])) fn(); }}
  setAttribute(k, v) {{
    if (k === 'style') throw new Error('CSP setAttribute style violation');
    this.attrs[k] = String(v);
  }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
  appendChild(c) {{ this.children.push(c); return c; }}
  closest(sel) {{ return sel === '[data-folio-id]' ? {{ getAttribute: () => 'A.05' }} : null; }}
  querySelector() {{ return null; }}
  querySelectorAll() {{ return []; }}
}}
function runSuite(initialLang) {{
  let curLang = initialLang;
  const winListeners = {{}};
  const liveBadge = new El('badge');
  const pathRef = new El('tp-a05-ref', '', '', {{
    'data-custom-curve': '1',
    stroke: 'var(--tp-minium)',
    d: 'M 60 36 L 560 182',
    'stroke-dasharray': '5,4',
  }});
  const pathEyring = new El('tp-svg-stage-1', '', '', {{
    'data-custom-curve': '1',
    stroke: 'var(--tp-verdigris)',
    d: 'M 60 36 L 365 182',
  }});
  pathRef.style = noStyleProxy;
  pathEyring.style = noStyleProxy;
  const eyringLbl = new El('tp-a05-eyring-label', 'Eyring: 0.62 s · STI 0.74 (illus.)');
  const svgPaths = [pathRef, pathEyring];
  const riseSlider = new El('tp-arch-rise', '', '0.44', {{ min: '0.12', max: '0.72', step: '0.02' }});
  const loadSlider = new El('tp-arch-load', '', '13', {{ min: '5', max: '23', step: '2' }});
  const svgStage = new El('svg-a05');
  svgStage.querySelectorAll = (sel) => (sel.includes('path') ? svgPaths : []);
  const plateEl = new El('plate-a05');
  plateEl.querySelector = (sel) => (sel === 'svg.tp-svg-stage' ? svgStage : null);
  plateEl.querySelectorAll = (sel) => (sel === 'input[type="range"]' ? [riseSlider, loadSlider] : []);
  const nodes = {{
    'tp-arch-rise': riseSlider,
    'tp-arch-load': loadSlider,
    'tp-arch-rise-val': new El('tp-arch-rise-val'),
    'tp-arch-load-val': new El('tp-arch-load-val'),
    'tp-inline-rise': new El('tp-inline-rise'),
    'tp-readout-thrust': new El('tp-readout-thrust', {json.dumps(readouts[0]["value"])}),
    'tp-readout-kern': new El('tp-readout-kern', {json.dumps(readouts[1]["value"])}),
    'tp-readout-arch-r2': new El('tp-readout-arch-r2', {json.dumps(readouts[2]["value"])}),
    'tp-readout-arch-box': new El('tp-readout-arch-box'),
    'tp-readout-arch-status': new El('tp-readout-arch-status', {json.dumps(readouts[3]["value"])}),
    'tp-svg-stage-1': pathEyring,
    'tp-a05-eyring-label': eyringLbl,
  }};
  globalThis.window = {{
    location: {{ pathname: initialLang.startsWith('es') ? '/es-mx/architecture/a05/' : '/architecture/a05/' }},
    matchMedia: () => ({{ matches: true }}),
    addEventListener(ev, fn) {{ (winListeners[ev] = winListeners[ev] || []).push(fn); }},
    fire(ev) {{ for (const fn of (winListeners[ev] || [])) fn(); }},
  }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? curLang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a05' : null) }},
    createElement: (t) => new El(t),
    createElementNS: (_ns, t) => new El(t),
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a05' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      if (sel.includes('.tp-readout-v')) return nodes['tp-readout-thrust'];
      return null;
    }},
    querySelectorAll: (sel) => {{
      if (sel === '.tp-plate') return [plateEl];
      if (sel === 'input[type="range"]') return [riseSlider, loadSlider];
      return [];
    }},
  }};
  initPlateSolvers();
  initUniversalSvgAndControlAnimations(globalThis.document);
  const snap = () => [
    nodes['tp-arch-rise-val'].textContent,
    nodes['tp-arch-load-val'].textContent,
    nodes['tp-inline-rise'].textContent,
    nodes['tp-inline-rise'].getAttribute('aria-valuenow'),
    nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
    nodes['tp-readout-arch-box'].getAttribute('data-alert'),
    pathEyring.getAttribute('d'),
    eyringLbl.textContent,
    liveBadge.textContent,
    pathRef.getAttribute('d'),
    pathRef.getAttribute('transform'),
    pathEyring.getAttribute('transform'),
  ];
  const initSnapshot = snap();
  const cases = {json.dumps(grid_cases)};
  const results = [];
  for (let idx = 0; idx < cases.length; idx++) {{
    const [al, pq] = cases[idx];
    riseSlider.value = String(al);
    loadSlider.value = String(pq);
    if (idx % 2 === 0) riseSlider.fire('input');
    else loadSlider.fire('input');
    results.push(snap());
  }}
  riseSlider.value = '0.32';
  loadSlider.value = '13';
  riseSlider.fire('input');
  curLang = initialLang.startsWith('es') ? 'en' : 'es-MX';
  globalThis.window.fire('tp-lang-change');
  const toggledSnapshot = snap();
  return {{ initSnapshot, results, toggledSnapshot }};
}}

const enOut = runSuite('en');
const esOut = runSuite('es-MX');

// Negative control: verify an unguarded path WITHOUT data-custom-curve="1" triggers noStyleProxy CSP trap.
let negativeCaught = false;
const badPath = new El('bad-p', '', '', {{ stroke: 'var(--tp-minium)', d: 'M 60 36 L 560 182' }});
badPath.style = noStyleProxy;
const badSlider = new El('bad-s', '', '0.44', {{ min: '0.12', max: '0.72', step: '0.02' }});
const badSvg = new El('bad-svg');
badSvg.querySelectorAll = (sel) => (sel.includes('path') ? [badPath] : []);
const badPlate = new El('bad-plate');
badPlate.querySelector = (sel) => (sel === 'svg.tp-svg-stage' ? badSvg : null);
badPlate.querySelectorAll = (sel) => (sel === 'input[type="range"]' ? [badSlider] : []);
const badScope = {{
  querySelector: () => null,
  querySelectorAll: (sel) => (sel === '.tp-plate' ? [badPlate] : []),
}};
try {{
  initUniversalSvgAndControlAnimations(badScope);
  badSlider.fire('input');
}} catch (err) {{
  if (String(err).includes('CSP style-src-attr violation')) negativeCaught = true;
}}
if (!negativeCaught) throw new Error('Negative control failed: unguarded path did not trigger CSP trap');

process.stdout.write(JSON.stringify({{ en: enOut, es: esOut }}));
"""
        proc = subprocess.run(
            cmd_prefix + ["--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Node solvers.mjs harness failed:\n{proc.stderr}\n{proc.stdout}")
        payload = json.loads(proc.stdout)

        def expected_tuple(al: object, pq: object, lang: str) -> list[object]:
            ev = evaluate_a05_browser_slider(al, pq, lang=lang)
            return [
                ev["alpha_label"],
                ev["p_label"],
                ev["inline_alpha"],
                ev["aria_valuenow"],
                ev["aria_valuetext"],
                ev["r0"],
                ev["r1"],
                ev["r2"],
                ev["r3"],
                ev["alert"],
                ev["eyring_d"],
                ev["eyring_lbl"],
                ev["live_badge"],
                "M 60 36 L 560 182",
                None,
                None,
            ]

        self.assertEqual(evaluate_a05_browser_slider(0.2322, 13)["r2"], "+0.0 dB")
        self.assertEqual(self.v.evaluate_a05_state(0.2322, 13)["c50_str"], "+0.0 dB")

        for lang_key, lang_code, toggled_code in (("en", "en", "es-MX"), ("es", "es-MX", "en")):
            suite = payload[lang_key]
            self.assertEqual(suite["initSnapshot"], expected_tuple(0.44, 13, lang_code))
            self.assertEqual(suite["toggledSnapshot"], expected_tuple(0.32, 13, toggled_code))
            for (al, pq), js_row in zip(grid_cases, suite["results"]):
                self.assertEqual(js_row, expected_tuple(al, pq, lang_code), f"{lang_code} mismatch at ({al!r}, {pq!r})")
                if (
                    isinstance(al, (int, float))
                    and not isinstance(al, bool)
                    and 0.12 <= float(al) <= 0.72
                    and isinstance(pq, int)
                    and not isinstance(pq, bool)
                    and 5 <= pq <= 23
                    and pq % 2 == 1
                ):
                    vst = self.v.evaluate_a05_state(float(al), pq)
                    exp_reads = list(vst["readouts_es"] if lang_code.startswith("es") else vst["readouts"])
                    exp_lbl = vst["eyring_label_es"] if lang_code.startswith("es") else vst["eyring_label_en"]
                    self.assertEqual(js_row[5:9], exp_reads, f"verifier vs solvers.mjs readout mismatch at ({al}, {pq}, {lang_code})")
                    self.assertEqual(js_row[9], "false" if vst["meets_sti"] else "true")
                    self.assertEqual(js_row[10], vst["eyring_d"])
                    self.assertEqual(js_row[11], exp_lbl)


if __name__ == "__main__":
    unittest.main()
