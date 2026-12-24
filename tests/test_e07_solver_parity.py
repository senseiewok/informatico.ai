#!/usr/bin/env python3
"""Parity, Scanlan 1971/1996 scaling cross-checks, negative-control, safety-boundary,
and browser JS solver tests for Engineering Folio E.07."""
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
sys.path.insert(0, str(ROOT / "tools"))

from folios.engineering import e07 as e07_folio  # noqa: E402
from folios.plate_alts import PLATE_ALTS  # noqa: E402

PAGES = (
    (ROOT / "src" / "engineering" / "e07" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "engineering" / "e07" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "engineering" / "e07" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"
PUZZLES_PY = ROOT / "tools" / "folio_puzzles_data.py"

B_DECK_M = 36.0
F_ALPHA_HZ = 0.235
U_CRIT_M_S = 76.4

EXPECTED_E07_DOIS = (
    "10.1061/JMCEA3.0001526",
    "10.1119/1.16590",
    "10.1061/(ASCE)0733-9399(1994)120:8(1718)",
    "10.1061/(ASCE)0733-9445(1996)122:7(716)",
    "10.1016/j.engstruct.2005.09.018",
    "10.1061/(ASCE)BE.1943-5592.0000181",
    "10.1061/(ASCE)BE.1943-5592.0000645",
    "10.1073/pnas.1517384113",
    "10.1016/j.jcp.2018.10.045",
    "10.1017/dce.2024.4",
    "10.1162/qss_a_00146",
)


class _ParagraphWordCounter(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._buf: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "p":
            self._depth += 1
            if self._depth == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "p" and self._depth > 0:
            self._depth -= 1
            if self._depth == 0:
                text = " ".join("".join(self._buf).split())
                if text:
                    self.paragraphs.append(text)

    def handle_data(self, data: str) -> None:
        if self._depth > 0:
            self._buf.append(data)


def _count_visible_p_words(html_text: str) -> int:
    parser = _ParagraphWordCounter()
    parser.feed(html_text)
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


def _require_closed_interval(value: object, name: str, lo: float, hi: float) -> float:
    out = _require_number(value, name)
    if not (lo <= out <= hi):
        raise ValueError(f"{name} must lie inside [{lo}, {hi}], got {value!r}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def evaluate_scanlan_torsional_damping(
    zeta_s: object,
    rho_kg_m3: object,
    b_deck_m: object,
    i_alpha_kg_m2_m: object,
    a2_star_1971: object,
) -> dict[str, float | bool]:
    """Verify exact equivalence between Scanlan 1971 (2B^2) and 1994-1996 (B^2) moment conventions."""
    zs = _require_positive(zeta_s, "zeta_s")
    rho = _require_positive(rho_kg_m3, "rho_kg_m3")
    b_val = _require_positive(b_deck_m, "b_deck_m")
    i_alpha = _require_positive(i_alpha_kg_m2_m, "i_alpha_kg_m2_m")
    a2_71 = _require_number(a2_star_1971, "a2_star_1971")
    a2_96 = 2.0 * a2_71

    zeta_net_71 = zs - ((rho * (b_val ** 4)) / (2.0 * i_alpha)) * a2_71
    zeta_net_96 = zs - ((rho * (b_val ** 4)) / (4.0 * i_alpha)) * a2_96
    a2_crit_71 = (2.0 * i_alpha * zs) / (rho * (b_val ** 4))
    return {
        "zeta_net_1971": zeta_net_71,
        "zeta_net_1996": zeta_net_96,
        "a2_star_1996": a2_96,
        "a2_crit_1971": a2_crit_71,
        "flutter_onset": zeta_net_71 <= 0.0,
    }


def evaluate_e07_solver(
    u_wind_m_s: object = 52.0,
    lambda_pde: object = 1.00,
    *,
    b_deck_m: object = B_DECK_M,
    f_alpha_hz: object = F_ALPHA_HZ,
    u_crit_m_s: object = U_CRIT_M_S,
    require_stable: bool = False,
) -> dict[str, object]:
    """Reference solver matching solvers.mjs slug === 'e07'."""
    u_w = _require_closed_interval(u_wind_m_s, "u_wind_m_s", 20.0, 85.0)
    lam = _require_closed_interval(lambda_pde, "lambda_pde", 0.10, 2.00)
    b_d = _require_positive(b_deck_m, "b_deck_m")
    f_a = _require_positive(f_alpha_hz, "f_alpha_hz")
    u_c = _require_positive(u_crit_m_s, "u_crit_m_s")

    if require_stable and u_w >= u_c:
        raise ValueError(f"Model flutter threshold exceeded: {u_w:.1f} m/s >= {u_c:.1f} m/s")

    u_red = u_w / (f_a * b_d)
    k_red = (2.0 * math.pi) / u_red
    stable = u_w < u_c

    u_str = _js_to_fixed(u_w, 1)
    lam_str = _js_to_fixed(lam, 2)
    u_red_str = _js_to_fixed(u_red, 2)
    k_red_str = _js_to_fixed(k_red, 2)
    inline_text = f"Mean Wind Velocity = {u_str} m/s"

    x_svg = 410.0 + ((u_w - 20.0) / 65.0) * 225.0
    q_ratio = u_w / u_c
    y_svg = 122.0 + 38.0 * q_ratio * q_ratio

    r0 = f"{u_red_str} · K = {k_red_str} (U = {u_str} m/s, model)"
    r1 = "+2.84% ref (fixed text; U_crit = 76.4 m/s, not computed)"
    r2 = "1.42% ref (fixed text; untested, no network trained)"
    r3 = (
        "STABLE IN MODEL (U < 76.4 m/s threshold)"
        if stable
        else "FLUTTER IN MODEL (U ≥ 76.4 m/s threshold)"
    )
    svg_flutter = f"U/(f_α B) = {u_red_str} · K = {k_red_str} · U_crit = 76.4 m/s (model)"
    svg_pinn = f"λ_pde = {lam_str} · 1.42% stress ref (fixed text, untested)"

    return {
        "u_red": u_red,
        "k_red": k_red,
        "stable": stable,
        "phi_label": f"{u_str} m/s",
        "rad_label": f"λ = {lam_str}",
        "inline_phi": inline_text,
        "aria_valuenow": u_str,
        "aria_valuetext": inline_text,
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false" if stable else "true",
        "dot_cx": _js_to_fixed(x_svg, 1),
        "dot_cy": _js_to_fixed(y_svg, 1),
        "dot_fill": "var(--tp-verdigris)" if stable else "var(--tp-minium)",
        "svg_flutter": svg_flutter,
        "svg_pinn": svg_pinn,
        "live_badge": f"[LIVE E07] Reduced Wind Velocity U/(f_α B): {r0}",
    }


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


class E07SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "e07") {', js_src)
        self.assertIn("const fAlpha = 0.235;", js_src)
        self.assertNotIn("52.0 / (6.15 * 36.0)", js_src)
        self.assertIn('getElementById("tp-e07-op-dot")', js_src)
        self.assertIn('getElementById("tp-e07-svg-flutter-text")', js_src)
        self.assertIn('getElementById("tp-e07-pinn-text")', js_src)
        self.assertIn('syncSvgStageTelemetry("e07", "Reduced Wind Velocity U/(f_α B): " + kappaOut.textContent)', js_src)
        self.assertIn('initEngSlug === "e07"', js_src)
        self.assertRegex(js_src, r'\["e01",\s*"e10",\s*"e12",\s*"e16",\s*"e17",\s*"e18"\]\.includes')

    def test_scanlan_scaling_identity_and_worked_states(self) -> None:
        self.assertAlmostEqual(F_ALPHA_HZ * B_DECK_M, 8.46, places=12)

        # Verify Scanlan 1971 (2B^2) vs 1994-1996 (B^2) moment-scaling identity and exact values
        sc_neg = evaluate_scanlan_torsional_damping(0.005, 1.225, 36.0, 2.4e6, -0.18)
        self.assertAlmostEqual(float(sc_neg["zeta_net_1971"]), 0.08215736, places=10)
        self.assertAlmostEqual(float(sc_neg["zeta_net_1996"]), 0.08215736, places=10)
        for a2_val in (-0.18, 0.0, 0.08, 0.35):
            sc = evaluate_scanlan_torsional_damping(0.005, 1.225, 36.0, 2.4e6, a2_val)
            self.assertAlmostEqual(float(sc["zeta_net_1971"]), float(sc["zeta_net_1996"]), places=14)
        sc_crit = evaluate_scanlan_torsional_damping(0.005, 1.225, 36.0, 2.4e6, 0.0)
        a2_c = float(sc_crit["a2_crit_1971"])
        self.assertAlmostEqual(a2_c, 0.005 / 0.428652, places=12)
        self.assertFalse(evaluate_scanlan_torsional_damping(0.005, 1.225, 36.0, 2.4e6, 0.5 * a2_c)["flutter_onset"])
        self.assertTrue(evaluate_scanlan_torsional_damping(0.005, 1.225, 36.0, 2.4e6, a2_c)["flutter_onset"])
        self.assertTrue(evaluate_scanlan_torsional_damping(0.005, 1.225, 36.0, 2.4e6, 1.5 * a2_c)["flutter_onset"])

        ref = evaluate_e07_solver(52.0, 1.00, require_stable=True)
        self.assertEqual(
            (ref["r0"], ref["r1"], ref["r2"], ref["r3"], ref["alert"], ref["dot_cx"], ref["dot_cy"]),
            (
                "6.15 · K = 1.02 (U = 52.0 m/s, model)",
                "+2.84% ref (fixed text; U_crit = 76.4 m/s, not computed)",
                "1.42% ref (fixed text; untested, no network trained)",
                "STABLE IN MODEL (U < 76.4 m/s threshold)",
                "false",
                "520.8",
                "139.6",
            ),
        )
        for idx, key in enumerate(("r0", "r1", "r2", "r3")):
            self.assertEqual(e07_folio.FOLIO["readouts"][idx]["value"], ref[key])

        # Worked walkthrough benchmarks (35.0 m/s, 65.0 m/s exact f_alpha check, 76.4 m/s threshold, 78.0 m/s)
        u35 = evaluate_e07_solver(35.0, 1.00, require_stable=True)
        self.assertEqual((u35["r0"], u35["alert"]), ("4.14 · K = 1.52 (U = 35.0 m/s, model)", "false"))

        u65 = evaluate_e07_solver(65.0, 1.00, require_stable=True)
        self.assertEqual(u65["r0"], "7.68 · K = 0.82 (U = 65.0 m/s, model)")

        u_crit = evaluate_e07_solver(76.4, 1.00)
        self.assertEqual(
            (u_crit["r0"], u_crit["r3"], u_crit["alert"], u_crit["dot_cy"], u_crit["dot_fill"]),
            (
                "9.03 · K = 0.70 (U = 76.4 m/s, model)",
                "FLUTTER IN MODEL (U ≥ 76.4 m/s threshold)",
                "true",
                "160.0",
                "var(--tp-minium)",
            ),
        )

        u78 = evaluate_e07_solver(78.0, 2.00)
        self.assertEqual(
            (u78["r0"], u78["rad_label"], u78["alert"]),
            ("9.22 · K = 0.68 (U = 78.0 m/s, model)", "λ = 2.00", "true"),
        )

    def test_built_html_skill_frontmatter_scite_and_contraction_bounds(self) -> None:
        self.assertEqual(e07_folio.FOLIO["primary_kernel"], "tools/folios/engineering/e07.py")
        self.assertEqual(e07_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(e07_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(e07_folio.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(e07_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(e07_folio.FOLIO["scite"]["doi"], "10.1061/JMCEA3.0001526")
        self.assertEqual(e07_folio.FOLIO["scite"]["fetched_on"], "2026-12-19")
        self.assertEqual(e07_folio.FOLIO["scite"]["citing_publications"], 1027)
        self.assertNotIn("2026-12-19", repr(e07_folio.FOLIO["revisions"][0]))
        self.assertIn("in 1991", e07_folio._DROPCAP)
        self.assertIn("D ≈ 2.4 m", e07_folio.FOLIO["sidenote_1"]["body"])
        self.assertIn("St ≈ 0.11", e07_folio.FOLIO["sidenote_1"]["body"])
        self.assertIn("[2 I_α]", e07_folio.FOLIO["governing_law"])
        self.assertIn("U_red = U / (f_α B)", e07_folio.LONGFORM_DATA["act2_intuition"])
        self.assertIn("Sparse Identification of Nonlinear Dynamics (SINDy)", e07_folio.LONGFORM_DATA["act4_human_ai"])
        self.assertNotIn("spec_plate", e07_folio.FOLIO)
        self.assertEqual(e07_folio.PLATE_CAPTION["alt"], PLATE_ALTS["e07"])
        self.assertLessEqual(len(e07_folio.PLATE_CAPTION["alt"]), 125)
        self.assertIn("uncalibrated", e07_folio.META_3D[1].lower())

        puzzles_txt = PUZZLES_PY.read_text(encoding="utf-8")
        e07_puz_match = re.search(r'"e07":\s*\{.*?\n    \},', puzzles_txt, re.S)
        self.assertIsNotNone(e07_puz_match)
        e07_puz_block = e07_puz_match.group(0) if e07_puz_match else ""
        self.assertNotIn("kilometre", e07_puz_block)
        self.assertNotIn("tension is hard to monitor", e07_puz_block)
        self.assertNotIn("on spans of a", e07_puz_block)

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_txt, re.S)
        self.assertIsNotNone(fm_match, "Missing YAML frontmatter in SKILL.md")
        for line in (fm_match.group(1) if fm_match else "").splitlines():
            _key, sep, rest = line.partition(": ")
            self.assertEqual(sep, ": ", f"Malformed frontmatter line: {line}")
            self.assertNotIn(": ", rest, f"Unquoted nested colon in SKILL.md frontmatter: {line}")
            self.assertNotIn("<", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
            self.assertNotIn(">", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
        self.assertIn("not a bridge, structural, or wind design method", skill_txt.lower())
        self.assertIn("none of these assumed model numbers", skill_txt.lower())
        self.assertIn("https://doi.org/10.1061/JMCEA3.0001526", skill_txt)
        self.assertNotIn("design study", skill_txt.lower())
        self.assertNotIn("screening", skill_txt.lower())

        cache_data = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in EXPECTED_E07_DOIS:
            cr_entry = cache_data.get(f"doi:{doi.lower()}")
            self.assertIsNotNone(cr_entry, f"Missing doi:{doi.lower()} in folio-citations.cache.json")
            self.assertTrue(cr_entry.get("found"), f"Unresolved Crossref cache entry for {doi}")
            sc_entry = cache_data.get(f"scite:{doi}")
            self.assertIsNotNone(sc_entry, f"Missing scite:{doi} in folio-citations.cache.json")
            self.assertTrue(sc_entry.get("found"), f"Unresolved Scite cache entry for {doi}")
            self.assertFalse(sc_entry.get("retracted"), f"Retracted Scite entry for {doi}")
        self.assertEqual(cache_data["scite:10.1016/j.jcp.2018.10.045"]["citing_publications"], 30872)
        self.assertEqual(cache_data["scite:10.1061/JMCEA3.0001526"]["citing_publications"], 1027)

        ref = evaluate_e07_solver(52.0, 1.00)
        expected_readouts = (ref["r0"], ref["r1"], ref["r2"], ref["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(tok.replace("<", "&lt;").replace(">", "&gt;"), scope, page.name)
            self.assertIn(f'<span id="tp-eng-phi-val">{ref["phi_label"]}</span>', txt)
            self.assertIn(f'<span id="tp-eng-radius-val">{ref["rad_label"]}</span>', txt)
            self.assertIn(f'<span id="tp-inline-phi" class="tp-scrub">{ref["inline_phi"]}</span>', txt)
            self.assertEqual(txt.count('data-custom-curve="1"'), 1)
            self.assertIn(f'd="{e07_folio._SVG_CURVE_D}"', txt)
            self.assertIn(f'cx="{ref["dot_cx"]}" cy="{ref["dot_cy"]}"', txt)
            self.assertIn('id="tp-e07-svg-title"', txt)
            self.assertNotRegex(txt, r'href="https://(?:doi\.org|scite\.ai/reports)/[^"]*[\]\[\s,;:]"')

            head_match = re.search(r"<head\b[^>]*>(.*?)</head>", txt, re.S)
            head_txt = head_match.group(1) if head_match else ""
            main_match = re.search(r"<main\b[^>]*>(.*?)</main>", txt, re.S)
            self.assertIsNotNone(main_match, f"Missing <main> element in {page}")
            main_txt = main_match.group(1) if main_match else txt
            own_scope = head_txt + "\n" + main_txt
            self.assertNotIn("continuum_verify.py", own_scope)
            self.assertNotIn("design study", own_scope.lower())
            self.assertNotIn("estudio de diseño", own_scope.lower())
            self.assertNotIn("screening", own_scope.lower())
            self.assertNotRegex(main_txt, r"(?i)\b(?:kilometre|modelled|neighbours|labelled)\b")

            p_words = _count_visible_p_words(txt)
            main_p_words = _count_visible_p_words(main_txt)
            declared_wc = int(e07_folio.FOLIO["word_count"].split()[0].replace(",", ""))
            self.assertGreaterEqual(p_words, 4200, f"{page} fell below 4,200 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLessEqual(abs(p_words - declared_wc), 80, f"word_count {declared_wc} drifted from {p_words}")
                # Pre-improve baseline on 2026-12-19 had 4,662 total <p> words and 202,638 total bytes.
                self.assertLess(p_words, 4662, f"improve mode must shorten EN <p> words (< 4662, got {p_words})")
                self.assertLess(main_p_words, 4560, f"improve mode must keep EN <main> <p> words compact ({main_p_words})")
                self.assertLess(len(main_txt.encode("utf-8")), 123500, "EN <main> bytes exceeded contraction ceiling")
                self.assertIn("not a bridge, structural, or wind design method", main_txt.lower())
                self.assertIn("none of its assumed model numbers may be used on a real bridge or structure", main_txt.lower())
                self.assertIn("30,872 citing publications", main_txt.lower())
                self.assertIn("1,027 citing publications", main_txt.lower())
            else:
                # Pre-improve baseline on 2026-12-19 had 4,910 total <p> words and 208,114 total bytes.
                self.assertLess(p_words, 4910, f"improve mode must shorten ES-MX <p> words (< 4910, got {p_words})")
                self.assertLess(main_p_words, 4800, f"improve mode must keep ES-MX <main> <p> words compact ({main_p_words})")
                self.assertLess(len(main_txt.encode("utf-8")), 129000, "ES-MX <main> bytes exceeded contraction ceiling")
                self.assertIn("no un método de diseño estructural, eólico ni de puentes", main_txt.lower())
                self.assertIn("ninguno de sus números supuestos puede usarse en un puente o estructura real", main_txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"u_wind_m_s must be a finite real number"):
            evaluate_e07_solver(u_wind_m_s=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"u_wind_m_s must be finite"):
            evaluate_e07_solver(u_wind_m_s=math.nan)
        with self.assertRaisesRegex(ValueError, r"lambda_pde must be finite"):
            evaluate_e07_solver(lambda_pde=math.inf)
        with self.assertRaisesRegex(ValueError, r"u_wind_m_s must lie inside \[20.0, 85.0\]"):
            evaluate_e07_solver(u_wind_m_s=15.0)
        with self.assertRaisesRegex(ValueError, r"u_wind_m_s must lie inside \[20.0, 85.0\]"):
            evaluate_e07_solver(u_wind_m_s=90.0)
        with self.assertRaisesRegex(ValueError, r"lambda_pde must lie inside \[0.1, 2.0\]"):
            evaluate_e07_solver(lambda_pde=0.05)
        with self.assertRaisesRegex(ValueError, r"b_deck_m must be strictly positive"):
            evaluate_e07_solver(b_deck_m=0.0)
        with self.assertRaisesRegex(ValueError, r"f_alpha_hz must be strictly positive"):
            evaluate_e07_solver(f_alpha_hz=-0.2)
        with self.assertRaisesRegex(ValueError, r"Model flutter threshold exceeded: 76\.4 m/s >= 76\.4 m/s"):
            evaluate_e07_solver(u_wind_m_s=76.4, require_stable=True)
        with self.assertRaisesRegex(ValueError, r"i_alpha_kg_m2_m must be strictly positive"):
            evaluate_scanlan_torsional_damping(0.005, 1.225, 36.0, 0.0, -0.1)

    def test_browser_solvers_mjs_matches_python_reference_across_full_2574_grid_and_clamps(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (round(20.0 + 1.0 * i, 1), round(0.10 + 0.05 * j, 2))
            for i in range(66)
            for j in range(39)
        ]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '1.0';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const badge = new El('tp-live-badge');
badge.attrs['data-svg-live-telemetry'] = 'true';
const nodes = {{
  'tp-eng-phi': new El('tp-eng-phi', '52.0'),
  'tp-eng-radius': new El('tp-eng-radius', '1.00'),
  'tp-eng-phi-val': new El('tp-eng-phi-val'),
  'tp-eng-radius-val': new El('tp-eng-radius-val'),
  'tp-inline-phi': new El('tp-inline-phi'),
  'tp-readout-kappa': new El('tp-readout-kappa'),
  'tp-readout-deff': new El('tp-readout-deff'),
  'tp-readout-eng-r2': new El('tp-readout-eng-r2'),
  'tp-readout-perc-box': new El('tp-readout-perc-box'),
  'tp-readout-perc': new El('tp-readout-perc'),
  'tp-e07-op-dot': new El('tp-e07-op-dot'),
  'tp-e07-svg-flutter-text': new El('tp-e07-svg-flutter-text'),
  'tp-e07-pinn-text': new El('tp-e07-pinn-text'),
}};
globalThis.window = {{ location: {{ pathname: '/engineering/e07/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e07' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'e07' }} : (sel.includes('tp-plate-live-badge') ? badge : null)),
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  phi_label: nodes['tp-eng-phi-val'].textContent,
  rad_label: nodes['tp-eng-radius-val'].textContent,
  inline_phi: nodes['tp-inline-phi'].textContent,
  aria_valuenow: nodes['tp-inline-phi'].getAttribute('aria-valuenow'),
  aria_valuetext: nodes['tp-inline-phi'].getAttribute('aria-valuetext'),
  r0: nodes['tp-readout-kappa'].textContent,
  r1: nodes['tp-readout-deff'].textContent,
  r2: nodes['tp-readout-eng-r2'].textContent,
  r3: nodes['tp-readout-perc'].textContent,
  alert: nodes['tp-readout-perc-box'].getAttribute('data-alert'),
  dot_cx: nodes['tp-e07-op-dot'].getAttribute('cx'),
  dot_cy: nodes['tp-e07-op-dot'].getAttribute('cy'),
  dot_fill: nodes['tp-e07-op-dot'].getAttribute('fill'),
  svg_flutter: nodes['tp-e07-svg-flutter-text'].textContent,
  svg_pinn: nodes['tp-e07-pinn-text'].textContent,
  live_badge: badge.textContent,
  has_s0_listener: typeof nodes['tp-eng-phi'].listeners['input'] === 'function',
  has_s1_listener: typeof nodes['tp-eng-radius'].listeners['input'] === 'function',
}});
const boot = snap();
const runCase = (v0, v1, useS1 = false) => {{
  nodes['tp-eng-phi'].value = String(v0);
  nodes['tp-eng-radius'].value = String(v1);
  if (useS1) nodes['tp-eng-radius'].listeners['input']();
  else nodes['tp-eng-phi'].listeners['input']();
  return snap();
}};
const gridCases = [];
for (let i = 0; i < 66; i += 1) {{
  const u = Math.round((20.0 + i) * 10) / 10;
  for (let j = 0; j < 39; j += 1) {{
    const l = Math.round((0.10 + 0.05 * j) * 100) / 100;
    gridCases.push([u, l]);
  }}
}}
const grid = gridCases.map(([u, l], idx) => runCase(u, l, idx % 2 === 1));
const clamps = {{
  nan_both: runCase('not-a-number', 'bad'),
  below_min: runCase(5.0, -1.0),
  above_max: runCase(150.0, 9.0, true),
  exact_cutoff: runCase(76.4, 1.00),
}};
console.log(JSON.stringify({{ boot, grid, clamps }}));
"""
        proc = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-"],
            input=harness,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Node harness failed:\n{proc.stderr}")
        payload = json.loads(proc.stdout.strip().splitlines()[-1])

        keys = (
            "phi_label",
            "rad_label",
            "inline_phi",
            "aria_valuenow",
            "aria_valuetext",
            "r0",
            "r1",
            "r2",
            "r3",
            "alert",
            "dot_cx",
            "dot_cy",
            "dot_fill",
            "svg_flutter",
            "svg_pinn",
            "live_badge",
        )
        boot = payload["boot"]
        self.assertTrue(boot["has_s0_listener"])
        self.assertTrue(boot["has_s1_listener"])
        ref_boot = evaluate_e07_solver(52.0, 1.00)
        for k in keys:
            self.assertEqual(boot[k], ref_boot[k], f"Boot hydration mismatch on {k}")

        # Verify NaN and out-of-range inputs never fall back to E.01 porosity defaults (0.72, 12.0)
        for k in keys:
            self.assertEqual(payload["clamps"]["nan_both"][k], ref_boot[k], f"NaN fallback mismatch on {k}")
        ref_min = evaluate_e07_solver(20.0, 0.10)
        ref_max = evaluate_e07_solver(85.0, 2.00)
        for k in keys:
            self.assertEqual(payload["clamps"]["below_min"][k], ref_min[k], f"Lower-clamp mismatch on {k}")
            self.assertEqual(payload["clamps"]["above_max"][k], ref_max[k], f"Upper-clamp mismatch on {k}")
        ref_crit = evaluate_e07_solver(76.4, 1.00)
        for k in keys:
            self.assertEqual(payload["clamps"]["exact_cutoff"][k], ref_crit[k], f"Threshold mismatch on {k}")

        self.assertEqual(len(payload["grid"]), len(grid_cases))
        for (u_v, l_v), js_out in zip(grid_cases, payload["grid"]):
            py_out = evaluate_e07_solver(u_v, l_v)
            for k in keys:
                self.assertEqual(js_out[k], py_out[k], f"Grid mismatch at U={u_v}, lambda={l_v}, key={k}")


if __name__ == "__main__":
    unittest.main()
