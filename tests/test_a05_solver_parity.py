#!/usr/bin/env python3
"""Parity, strict input-validation, grounding, CSP/SVG, and browser JS solver tests for Architecture Folio A.05."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import html.parser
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
SKILL_MD = ROOT / "skills" / "architecture" / "a05" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"
CACHE_PATH = ROOT / "data" / "folio-citations.cache.json"
READOUT_IDS = (
    "tp-readout-thrust",
    "tp-readout-kern",
    "tp-readout-arch-r2",
    "tp-readout-arch-status",
)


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


def _require_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return out


def _require_positive(value: object, name: str) -> float:
    out = _require_number(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _require_open_unit_interval(value: object, name: str) -> float:
    out = _require_number(value, name)
    if not (0.0 < out < 1.0):
        raise ValueError(f"{name} must lie strictly inside (0, 1), got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    k = 3
    while k * k <= n:
        if n % k == 0:
            return False
        k += 2
    return True


def evaluate_sabine_eyring(
    volume_m3: float = 2400.0,
    area_m2: float = 1075.0,
    alpha_bar: float = 0.44,
) -> dict[str, float]:
    vol = _require_positive(volume_m3, "volume_m3")
    area = _require_positive(area_m2, "area_m2")
    alpha = _require_open_unit_interval(alpha_bar, "alpha_bar")

    t60_sabine = (0.161 * vol) / (area * alpha)
    t60_eyring = (0.161 * vol) / (-area * math.log(1.0 - alpha))
    return {
        "t60_sabine_unrounded_s": t60_sabine,
        "t60_sabine_2dp_s": float(_js_to_fixed(t60_sabine, 2)),
        "t60_eyring_unrounded_s": t60_eyring,
        "t60_eyring_2dp_s": float(_js_to_fixed(t60_eyring, 2)),
        "sabine_minus_eyring_s": t60_sabine - t60_eyring,
    }


def evaluate_schroeder_qrd_wells(
    prime_p: int = 13,
    f0_hz: float = 500.0,
    c_m_s: float = 343.0,
) -> dict[str, object]:
    if isinstance(prime_p, bool) or not isinstance(prime_p, int):
        raise ValueError(f"prime_p must be an odd prime integer, got {prime_p!r}")
    if prime_p < 3 or not _is_prime(prime_p):
        raise ValueError(f"prime_p={prime_p} must be an odd prime >= 3 for flat QRD spectrum")
    f0 = _require_positive(f0_hz, "f0_hz")
    c_snd = _require_positive(c_m_s, "c_m_s")

    wavelength_m = c_snd / f0
    residues = [(n * n) % prime_p for n in range(prime_p)]
    depths_m = [(r * wavelength_m) / (2.0 * prime_p) for r in residues]
    mags = []
    for k in range(1, prime_p):
        re_sum = sum(math.cos((2.0 * math.pi * k * r) / prime_p) for r in residues)
        im_sum = sum(-math.sin((2.0 * math.pi * k * r) / prime_p) for r in residues)
        mags.append(math.hypot(re_sum, im_sum))
    target_mag = math.sqrt(float(prime_p))
    max_mag_err = max(abs(m - target_mag) for m in mags)
    return {
        "residues": residues,
        "depths_m": depths_m,
        "max_depth_m": max(depths_m),
        "dft_nontrivial_mag": target_mag,
        "max_dft_mag_error": max_mag_err,
    }


def validate_a05_slider_domain(alpha_bar: object, p_qrd: object) -> tuple[float, int]:
    """Strict slider-domain check for negative tests (rejects out-of-range or even p_qrd)."""
    alpha = _require_number(alpha_bar, "alpha_bar")
    if alpha < 0.12 or alpha > 0.72:
        raise ValueError(f"alpha_bar must lie in [0.12, 0.72], got {alpha}")
    if isinstance(p_qrd, bool) or not isinstance(p_qrd, int):
        raise ValueError(f"p_qrd must be an odd integer in [5, 23], got {p_qrd!r}")
    if p_qrd < 5 or p_qrd > 23 or p_qrd % 2 == 0:
        raise ValueError(f"p_qrd={p_qrd} must be an odd integer stop in [5, 23]")
    return alpha, p_qrd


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
) -> dict[str, object]:
    """Mirror src/modules/solvers.mjs a05 branch 1-to-1, including fallbacks, odd-stop snapping, and SVG sync."""
    raw_alpha = _parse_js_float(alpha_bar)
    raw_p = _parse_js_float(p_qrd)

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

    t60_str = _js_to_fixed(t60, 2)
    sti_str = _js_to_fixed(sti, 2)
    c50_str = _js_to_fixed(c50_val, 1)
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
    r0_txt = f"{t60_str} s (vs 1.85 s illustrative untreated)"
    return {
        "alpha_label": f"α_bar = {_js_to_fixed(a_eff, 2)}",
        "p_label": f"p = {p_eff}",
        "inline_alpha": f"α_bar = {_js_to_fixed(a_eff, 2)}",
        "t60_unrounded": t60,
        "sti_unrounded": sti,
        "x_end": x_end,
        "r0": r0_txt,
        "r1": f"{sti_str} ({'folio target ≥ 0.68' if meets_sti else 'below folio target 0.68'})",
        "r2": f"{c50_prefix}{c50_str} dB",
        "r3": "FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)",
        "alert": "false" if meets_sti else "true",
        "eyring_d": f"M 60 36 L {x_end} 182",
        "eyring_lbl": f"Eyring: {t60_str} s · STI {sti_str} (illus.)",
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

        svg_src = a05_folio.LONGFORM_DATA["svg"]
        self.assertEqual(svg_src.count('data-custom-curve="1"'), 2)
        self.assertIn('id="tp-svg-stage-1"', svg_src)
        self.assertIn('id="tp-a05-eyring-label"', svg_src)

    def test_metadata_scite_cache_and_non_design_boundaries(self) -> None:
        self.assertEqual(a05_folio.FOLIO["primary_kernel"], "tools/folios/architecture/a05.py")
        self.assertEqual(a05_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(a05_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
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

        # Headlines & SEO bounds
        self.assertIn(HEADLINES["a05"]["support_en"], a05_folio.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["a05"]["support_es"], a05_folio.ES_TRANSLATION["plain_es"])
        self.assertIn("none of its numbers may be used on a real room or structure", a05_folio.LONGFORM_DATA["act1_plain_bridge"].lower())
        seo_t_en, seo_d_en, seo_t_es, seo_d_es = FOLIO_SEO["a05"]
        self.assertTrue(20 <= len(seo_t_en) <= 70)
        self.assertTrue(60 <= len(seo_d_en) <= 160)
        self.assertTrue(20 <= len(seo_t_es) <= 70)
        self.assertTrue(60 <= len(seo_d_es) <= 160)
        self.assertIn("not a design method", seo_d_en.lower())
        self.assertIn("no método de diseño", seo_d_es.lower())
        self.assertNotIn("real echo", PLAYGROUNDS_META["a05"]["prompt_en"].lower())

        # Scite cache synchronization and classified vs unclassified arithmetic
        cache = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        sc_cache = cache["scite:10.1121/1.1915175"]
        self.assertEqual(sc_cache["citing_publications"], a05_folio.FOLIO["scite"]["citing_publications"])
        self.assertEqual(sc_cache["supporting"], a05_folio.FOLIO["scite"]["supporting"])
        self.assertEqual(sc_cache["mentioning"], a05_folio.FOLIO["scite"]["mentioning"])
        self.assertEqual(sc_cache["contrasting"], a05_folio.FOLIO["scite"]["contrasting"])
        classified_total = sc_cache["supporting"] + sc_cache["mentioning"] + sc_cache["contrasting"]
        self.assertEqual(classified_total, 88)
        self.assertEqual(classified_total + sc_cache["unclassified"], sc_cache["total_smart_citations"])
        self.assertFalse(sc_cache["retracted"])
        summary = a05_folio.FOLIO["scite"]["summary"]
        self.assertIn("[observed: Scite ML citation classification, accessed 2026-12-23", summary)
        self.assertIn("distinct from 88 classified citation statements", summary)
        self.assertIn("out of 98 total smart citations including 10 unclassified", summary)
        self.assertNotIn("98 classified citation statements", summary)

    def test_eyring_sabine_qrd_and_built_html_parity(self) -> None:
        se = evaluate_sabine_eyring(2400.0, 1075.0, 0.44)
        self.assertAlmostEqual(se["t60_eyring_unrounded_s"], 0.619921, places=5)
        self.assertEqual(se["t60_eyring_2dp_s"], 0.62)
        self.assertAlmostEqual(se["t60_sabine_unrounded_s"], 0.816913, places=5)
        self.assertEqual(se["t60_sabine_2dp_s"], 0.82)
        self.assertGreater(se["sabine_minus_eyring_s"], 0.19)

        qrd13 = evaluate_schroeder_qrd_wells(13, 500.0, 343.0)
        self.assertLess(float(qrd13["max_dft_mag_error"]), 1e-12)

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
            self.assertEqual(x_end_val < 560, t60_val < 1.85, f"Eyring SVG x_end={x_end_val} crossed 1.85 s ref (x=560) at alpha={a_pt}, t60={t60_val:.4f}")
            self.assertEqual(x_end_val > 560, t60_val > 1.85, f"Eyring SVG x_end={x_end_val} wrong side of 1.85 s ref at alpha={a_pt}, t60={t60_val:.4f}")
            if prev_x_end is not None:
                self.assertLess(x_end_val, prev_x_end, f"Eyring SVG x_end not strictly decreasing at alpha={a_pt}")
            prev_x_end = x_end_val
            for p_pt in range(5, 24, 2):
                ev = evaluate_a05_browser_slider(a_pt, float(p_pt))
                sti_disp = float(str(ev["r1"]).split()[0])
                self.assertEqual(ev["r3"], "FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)")
                if ev["alert"] == "false":
                    self.assertGreaterEqual(sti_disp, 0.68, f"STI alert contradiction at ({a_pt}, {p_pt})")
                else:
                    self.assertLess(sti_disp, 0.68, f"False alert at ({a_pt}, {p_pt})")

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        parsed_fm = parse_strict_frontmatter(skill_txt)
        self.assertEqual(parsed_fm["name"], "tectonic-acoustics-sabine-eyring")
        self.assertIn("not an architectural or room-acoustics design method", skill_txt.lower())
        self.assertIn("none of its numbers", skill_txt.lower())

        uk_rx = re.compile(r"\b(?:theatre|theatres|centre|centres|metre|metres|modelling|neighbour)\b", re.I)
        forbidden_design_rx = re.compile(
            r"design[\s-]+study|untested design proposal|propuesta de diseño no probada|meta de diseño|estudio de diseño|\bscreening\b",
            re.I,
        )
        ref_slider = evaluate_a05_browser_slider(0.44, 13)

        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            self.assertIsNone(uk_rx.search(txt), f"UK spelling in {page}: {uk_rx.search(txt)}")
            self.assertIsNone(
                forbidden_design_rx.search(txt),
                f"Rule-5 forbidden design-study/screening phrase in {page}: {forbidden_design_rx.search(txt)}",
            )

            # Slot-anchored exact readout verification (catches swapped slots or prefixed values like '10.62 s')
            slots = extract_readout_slots(txt)
            self.assertEqual(slots["tp-readout-thrust"], ref_slider["r0"], page.name)
            self.assertEqual(slots["tp-readout-kern"], ref_slider["r1"], page.name)
            self.assertEqual(slots["tp-readout-arch-r2"], ref_slider["r2"], page.name)
            self.assertEqual(slots["tp-readout-arch-status"], ref_slider["r3"], page.name)

            # Pace 3 (.tp-analogy-box) must name both sliders in plain words with zero equations, subscripts, or '..' ranges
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
            self.assertIn('data-en="Not independently verified"', txt)
            why_m = re.search(r'class="tp-why-matters-lead"[\s\S]{0,400}?<p\s+data-en="([^"]+)"', txt)
            self.assertIsNotNone(why_m, f"Missing .tp-why-matters-lead <p data-en> in {page}")
            self.assertIn("Listening in an echoey room", why_m.group(1) if why_m else "")

            p_words = _count_visible_p_words(page)
            self.assertGreaterEqual(p_words, 2800, f"{page} fell below 2,800 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLess(p_words, 4007, f"improve mode must shorten EN <p> words (< 4007, got {p_words})")
                declared_wc = int(a05_folio.FOLIO["word_count"].split()[0].replace(",", ""))
                self.assertLessEqual(abs(p_words - declared_wc), 80, f"word_count {declared_wc} drifted from {p_words}")
                self.assertIn("not an architectural or room-acoustics design method", txt.lower())
                self.assertIn("none of its numbers may be used on a real room or structure", txt.lower())
                self.assertIn("where the analogy stops:", txt.lower())
                self.assertIn("254 citing publications", txt.lower())
            else:
                self.assertLess(p_words, 4446, f"improve mode must shorten ES-MX <p> words (< 4446, got {p_words})")
                self.assertIn("no un método de diseño arquitectónico ni acústico", txt.lower())
                self.assertIn("ninguna de sus cifras puede usarse en una sala ni estructura real", txt.lower())
                self.assertIn("donde termina la analogía:", txt.lower())

    def test_strict_input_validation_and_planted_defects_with_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"alpha_bar must be a finite real number"):
            evaluate_sabine_eyring(alpha_bar=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"alpha_bar must lie strictly inside \(0, 1\)"):
            evaluate_sabine_eyring(alpha_bar=1.0)
        with self.assertRaisesRegex(ValueError, r"alpha_bar must lie strictly inside \(0, 1\)"):
            evaluate_sabine_eyring(alpha_bar=0.0)
        with self.assertRaisesRegex(ValueError, r"volume_m3 must be strictly positive"):
            evaluate_sabine_eyring(volume_m3=-10.0)
        with self.assertRaisesRegex(ValueError, r"area_m2 must be finite"):
            evaluate_sabine_eyring(area_m2=math.nan)
        with self.assertRaisesRegex(ValueError, r"prime_p=9 must be an odd prime"):
            evaluate_schroeder_qrd_wells(prime_p=9)
        with self.assertRaisesRegex(ValueError, r"prime_p=15 must be an odd prime"):
            evaluate_schroeder_qrd_wells(prime_p=15)
        with self.assertRaisesRegex(ValueError, r"alpha_bar must lie in \[0\.12, 0\.72\]"):
            validate_a05_slider_domain(alpha_bar=4.5, p_qrd=13)
        with self.assertRaisesRegex(ValueError, r"p_qrd=3 must be an odd integer stop in \[5, 23\]"):
            validate_a05_slider_domain(alpha_bar=0.44, p_qrd=3)
        with self.assertRaisesRegex(ValueError, r"p_qrd=12 must be an odd integer stop in \[5, 23\]"):
            validate_a05_slider_domain(alpha_bar=0.44, p_qrd=12)
        with self.assertRaisesRegex(ValueError, r"p_qrd=99 must be an odd integer stop in \[5, 23\]"):
            validate_a05_slider_domain(alpha_bar=0.44, p_qrd=99)
        with self.assertRaisesRegex(ValueError, r"missing readout slot id"):
            extract_readout_slots('<div id="tp-readout-thrust">0.62 s</div>')
        # Planted defect: swapped or prefixed readout slot text is caught by slot-anchored equality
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

    def test_browser_solvers_mjs_grid_csp_safe_paths_telemetry_and_fallbacks(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        readouts = a05_folio.FOLIO["readouts"]
        grid_cases: list[tuple[object, object]] = [
            (round(0.12 + i_a * 0.02, 2), p_pt)
            for i_a in range(31)
            for p_pt in range(5, 24, 2)
        ] + [
            (0.33, 13),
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
  location: {{ pathname: '/architecture/a05/' }},
  matchMedia: () => ({{ matches: true }}),
  addEventListener() {{}},
}};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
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

const snap = () => [
  nodes['tp-arch-rise-val'].textContent,
  nodes['tp-arch-load-val'].textContent,
  nodes['tp-inline-rise'].textContent,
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
process.stdout.write(JSON.stringify({{ initSnapshot, results }}));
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

        def expected_tuple(al: object, pq: object) -> list[object]:
            ev = evaluate_a05_browser_slider(al, pq)
            return [
                ev["alpha_label"],
                ev["p_label"],
                ev["inline_alpha"],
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

        self.assertEqual(payload["initSnapshot"], expected_tuple(0.44, 13))
        for (al, pq), js_row in zip(grid_cases, payload["results"]):
            self.assertEqual(js_row, expected_tuple(al, pq), f"JS/Python mismatch at ({al!r}, {pq!r})")


if __name__ == "__main__":
    unittest.main()
