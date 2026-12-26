#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standalone deterministic verifier for Cross-Scale Essay ES.23 (fracture-size-effect-fatigue-sieve).

Pure Python standard library, zero network calls, `-O`-safe fail-closed assertions.
Checks:
  1. Gate 1: Rational Inglis-Kirsch uniaxial elliptical stress concentration K_t = 1 + 2*r
     (circular Kirsch hole r = 1 -> 3, slender notches r = 2, 4, 8, 16 -> 5, 9, 17, 33,
     nominal 1/5 load failing at r = 4 where peak = 9/5 > 1; planted defect K_t = 1).
  2. Gate 2: Griffith dimensionless energy release G/G_c = (sigma/sigma_0)^2 * (a/a_0)
     and Bažant Type-2 quasibrittle size effect (sigma_N/f_0)^2 = 1 / (1 + D/D_0)
     across beta in {1/4, 1, 3, 8, 15}, proving strict harmonic ceiling below both asymptotes
     and crossover 1/sqrt(2) (~0.7071 < 0.80) at beta = 1 (planted defect: naive min(1, 1/sqrt(beta))).
  3. Gate 3: Stage-II Paris-Erdogan fatigue life at m = 4 (exact rational stress cliff
     s = 5/4 -> 256/625 = 40.96%, s = 2 -> 1/16, initial-flaw dominance 19 vs 19/2 at a_i = 1/10,
     a_c = 1), log-space (x = ln a) composite Simpson vs midpoint quadrature across m in {2, 3, 4}
     (including exact logarithmic m = 2 branch, < 1e-12 vs closed form at Y = 1), and empirical
     Feddersen finite-width secant correction Y(2a/W) = sqrt(sec(pi*a/W)) across
     2*a_c/W in {0.00, 0.20, 0.40, 0.60, 0.70} (planted defect: linear 1/s stress scaling).
  4. Litster (1975) 2D fluid lipid-bilayer pore nucleation r_c = gamma / sigma (1/sigma scaling).
  5. Bilingual EN / es-MX prose & table numeric parity, zero es-MX decimal commas, and 11 cached DOIs.
  6. Pure Lean 4 Prelude companion FractureSizeFatigueSieve.lean (>= 15 theorems, 0 imports, 0 sorry/axiom).
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import sys
import time

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no article text to compare with
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e23_fracture_size_effect_fatigue_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    audit_lean_companion,
    evaluate_bazant_size_effect,
    evaluate_griffith_balance,
    evaluate_inglis_notch,
    evaluate_litster_2d_pore,
    evaluate_paris_m4_rational,
    extract_number_tokens,
    integrate_paris_logspace,
    solve_paris_closed_form_infinite,
)

_ES_DECIMAL_COMMA_RE = re.compile(r"\d,\d")


def _require(cond: bool, msg: str) -> None:
    """Fail-closed check that survives `python -O` (never stripped like bare `assert`)."""
    if not cond:
        raise AssertionError(msg)


def _check_bilingual_parity() -> dict[str, int]:
    """Verify EN/es-MX numeric token parity across all essay prose/tables/sidenotes and zero es-MX decimal commas."""
    checked_blocks = 0

    def _pair(en_txt: str, es_txt: str, ctx: str) -> None:
        nonlocal checked_blocks
        en_toks = extract_number_tokens(en_txt)
        es_toks = extract_number_tokens(es_txt)
        _require(en_toks == es_toks, f"Bilingual numeric drift in {ctx}: {en_toks} != {es_toks}")
        _require(_ES_DECIMAL_COMMA_RE.search(es_txt) is None, f"es-MX decimal comma in {ctx}")
        checked_blocks += 1

    _pair(str(ESSAY["standfirst_en"]), str(ESSAY["standfirst_es"]), "standfirst")
    _pair(str(ESSAY["plate_caption_en"]), str(ESSAY["plate_caption_es"]), "plate_caption")
    _pair(str(ESSAY["ai_line_en"]), str(ESSAY["ai_line_es"]), "ai_line")
    pred = ESSAY["predict"]
    _pair(pred["question_en"], pred["question_es"], "predict.question")
    _pair(pred["explain_en"], pred["explain_es"], "predict.explain")
    for ch in pred["choices"]:
        _pair(ch["en"], ch["es"], f"predict.choice.{ch['id']}")

    for sec in ESSAY["sections"]:
        _pair(sec["h2_en"], sec["h2_es"], f"section.{sec['id']}.h2")
        for blk in sec["blocks"]:
            btype = blk["type"]
            if btype == "p":
                _pair(blk["en"], blk["es"], f"section.{sec['id']}.p")
            elif btype in ("bridge", "analogy"):
                for pe, ps in blk["paras"]:
                    _pair(pe, ps, f"section.{sec['id']}.{btype}")
            elif btype == "equation":
                _pair(blk["note_en"], blk["note_es"], f"section.{sec['id']}.equation")
            elif btype == "table":
                _pair(blk["caption_en"], blk["caption_es"], f"section.{sec['id']}.table.caption")
                _pair(" ".join(blk["headers_en"]), " ".join(blk["headers_es"]), f"section.{sec['id']}.table.headers")
                for row in blk["rows"]:
                    en_row = " ".join(c[0] if isinstance(c, (tuple, list)) else str(c) for c in row)
                    es_row = " ".join(c[1] if isinstance(c, (tuple, list)) else str(c) for c in row)
                    _pair(en_row, es_row, f"section.{sec['id']}.table.row")
    for sn in ESSAY["sidenotes"]:
        _pair(sn["en"], sn["es"], f"sidenote.{sn['label_en']}")
    return {"checked_blocks": checked_blocks}


def _check_cached_dois() -> int:
    cache_path = ROOT / "data" / "folio-citations.cache.json"
    _require(cache_path.is_file(), f"Missing citation cache: {cache_path}")
    cache = json.loads(cache_path.read_text(encoding="utf-8"))
    sources = ESSAY["sources"]
    _require(len(sources) >= 11, f"Expected >= 11 primary sources, got {len(sources)}")
    for src in sources:
        key = f"doi:{src['doi'].lower()}"
        rec = cache.get(key)
        _require(bool(rec and rec.get("found")), f"Source {src['id']} ({key}) missing from offline DOI cache")
        fa = (rec.get("first_author") or "").lower()
        if fa:
            _require(fa in src["citation"].lower(), f"Source {src['id']} citation omits cached first_author {fa!r}")
        if rec.get("year") is not None:
            _require(int(rec["year"]) == int(src["year"]), f"Source {src['id']} year mismatch: {src['year']} != {rec['year']}")
    return len(sources)


def run_verification(
    planted_defect: bool = False,
    require_lean: bool = False,
    defect_gate: str = "all",
) -> dict[str, object]:
    if defect_gate not in ("all", "gate1", "gate2", "gate3"):
        raise ValueError("defect_gate must be one of: all, gate1, gate2, gate3")
    t0 = time.perf_counter()
    d1 = planted_defect and defect_gate in ("all", "gate1")
    d2 = planted_defect and defect_gate in ("all", "gate2")
    d3 = planted_defect and defect_gate in ("all", "gate3")

    # 1. Gate 1: Inglis-Kirsch uniaxial stress concentration
    g1_circle = evaluate_inglis_notch(1, Fraction(1, 5), planted_defect=d1)
    g1_2to1 = evaluate_inglis_notch(2, Fraction(1, 5), planted_defect=d1)
    g1_4to1 = evaluate_inglis_notch(4, Fraction(1, 5), planted_defect=d1)
    g1_8to1 = evaluate_inglis_notch(8, Fraction(1, 5), planted_defect=d1)
    g1_16to1 = evaluate_inglis_notch(16, Fraction(1, 5), planted_defect=d1)
    _require(g1_circle["kt_exact"] == "3/1" and g1_circle["peak_stress_ratio_exact"] == "3/5", "Gate 1 circle mismatch")
    _require(g1_2to1["kt_exact"] == "5/1" and g1_2to1["peak_stress_ratio_exact"] == "1/1", "Gate 1 2:1 mismatch")
    _require(g1_4to1["kt_exact"] == "9/1" and g1_4to1["peak_stress_ratio_exact"] == "9/5", "Gate 1 4:1 mismatch")
    _require(g1_8to1["kt_exact"] == "17/1" and g1_16to1["kt_exact"] == "33/1", "Gate 1 slender notch mismatch")
    _require(bool(g1_circle["elastic_ceiling_pass"]), "Gate 1 circle should pass nominal 1/5")
    _require(not bool(g1_4to1["elastic_ceiling_pass"]), "gate1_notch_4to1 false-passed under nominal K_t=1 defect")

    # 2. Gate 2: Griffith balance & Bažant Type-2 size effect
    gr_base = evaluate_griffith_balance(1, 1)
    gr_quad = evaluate_griffith_balance(Fraction(1, 2), 4)
    gr_double_s = evaluate_griffith_balance(2, 1)
    _require(gr_base["g_ratio_exact"] == "1/1", "Griffith unit baseline mismatch")
    _require(gr_quad["g_ratio_exact"] == "1/1" and abs(float(gr_quad["critical_stress_ratio"]) - 0.5) < 1e-12, "Griffith 4a -> 1/2 stress mismatch")
    _require(gr_double_s["g_ratio_exact"] == "4/1", "Griffith 2*sigma -> 4*G mismatch")

    b_small = evaluate_bazant_size_effect(Fraction(1, 4), planted_defect=d2)
    b_cross = evaluate_bazant_size_effect(1, planted_defect=d2)
    b_mid = evaluate_bazant_size_effect(3, planted_defect=d2)
    b_large = evaluate_bazant_size_effect(8, planted_defect=d2)
    b_vlarge = evaluate_bazant_size_effect(15, planted_defect=d2)
    _require(b_small["sigma_sq_exact"] == "4/5" and bool(b_small["floor_pass"]), "Gate 2 beta=1/4 mismatch")
    _require(b_cross["sigma_sq_exact"] == "1/2" and abs(float(b_cross["sigma_amp"]) - math.sqrt(0.5)) < 1e-12, "Gate 2 beta=1 mismatch")
    _require(b_mid["sigma_sq_exact"] == "1/4" and abs(float(b_mid["sigma_amp"]) - 0.5) < 1e-12, "Gate 2 beta=3 mismatch")
    _require(b_large["sigma_sq_exact"] == "1/9" and abs(float(b_large["sigma_amp"]) - 1.0 / 3.0) < 1e-12, "Gate 2 beta=8 mismatch")
    _require(b_vlarge["sigma_sq_exact"] == "1/16" and abs(float(b_vlarge["sigma_amp"]) - 0.25) < 1e-12, "Gate 2 beta=15 mismatch")
    _require(not bool(b_cross["floor_pass"]), "gate2_bazant_crossover false-passed under naive min(1, 1/sqrt(beta)) defect")

    # 3. Gate 3: Stage-II Paris-Erdogan m = 4 rational cliff, flaw dominance & log-space Feddersen quadrature
    p_base = evaluate_paris_m4_rational(1, Fraction(1, 10), 1, planted_defect=d3)
    p_125 = evaluate_paris_m4_rational(Fraction(5, 4), Fraction(1, 10), 1, planted_defect=d3)
    p_200 = evaluate_paris_m4_rational(2, Fraction(1, 10), 1, planted_defect=d3)
    p_2ac = evaluate_paris_m4_rational(1, Fraction(1, 10), 2, planted_defect=d3)
    p_half_ai = evaluate_paris_m4_rational(1, Fraction(1, 20), 1, planted_defect=d3)
    _require(p_base["nf_exact"] == "9/1" and bool(p_base["life_floor_pass"]), "Gate 3 baseline mismatch")
    _require(p_125["nf_exact"] == "2304/625" and p_125["relative_life_exact"] == "256/625", "Gate 3 s=5/4 exact mismatch")
    _require(p_200["nf_exact"] == "9/16" and p_200["relative_life_exact"] == "1/16", "Gate 3 s=2 exact mismatch")
    _require(p_2ac["nf_exact"] == "19/2" and p_half_ai["nf_exact"] == "19/1", "Gate 3 initial-flaw dominance mismatch")
    _require(not bool(p_125["life_floor_pass"]), "gate3_paris_s125 false-passed under linear 1/s stress defect")

    # Cross-check infinite-plate closed forms against log-space Simpson for m in {2, 3, 4}
    for m_val in (2.0, 3.0, 4.0):
        cf = solve_paris_closed_form_infinite(0.1, 1.0, m_val, 1.0)
        q = integrate_paris_logspace(0.1, 1.0, m_val, 1.0, u_max_ratio=0.0, steps=4000)
        _require(abs(q["nf_simpson"] - cf) < 1e-11, f"Log-Simpson vs closed-form drift at m={m_val}")

    # Finite-width Feddersen quadrature (strictly decreasing below infinite-plate 9.0)
    expected_fed = (
        (0.00, 1.00000, 9.00000, 0.00),
        (0.20, 1.02541, 8.91225, -0.98),
        (0.40, 1.11179, 8.66146, -3.76),
        (0.60, 1.30434, 8.28219, -7.98),
        (0.70, 1.48415, 8.05935, -10.45),
    )
    prev_nf = 10.0
    for umax, y_exp, nf_exp, pct_exp in expected_fed:
        res_f = integrate_paris_logspace(0.1, 1.0, 4.0, 1.0, u_max_ratio=umax, steps=4000)
        _require(abs(res_f["y_at_ac"] - y_exp) < 1e-4, f"Feddersen Y({umax}) mismatch")
        _require(abs(res_f["nf_simpson"] - nf_exp) < 1e-4, f"Feddersen N_f({umax}) mismatch")
        _require(abs(res_f["shift_vs_infinite_pct"] - pct_exp) < 0.02, f"Feddersen shift({umax}) mismatch")
        _require(res_f["quadrature_diff"] < 1e-6, f"Simpson vs midpoint drift at u={umax}")
        _require(res_f["nf_simpson"] < prev_nf, f"Finite-width life not strictly decreasing at u={umax}")
        prev_nf = res_f["nf_simpson"]

    # 4. Litster (1975) 2D pore scaling (1/sigma vs Griffith 1/sigma^2)
    lit1 = evaluate_litster_2d_pore(1, 1)
    lit2 = evaluate_litster_2d_pore(1, 2)
    _require(lit1["r_c_exact"] == "1/1" and lit2["r_c_exact"] == "1/2", "Litster 2D pore 1/sigma mismatch")

    if IN_REPO:
        # 5. Bilingual parity & cached DOIs
        bilingual = _check_bilingual_parity()
        doi_count = _check_cached_dois()

    # 6. Lean 4 companion
    lean_path = Path(__file__).resolve().parent / "FractureSizeFatigueSieve.lean"
    lean_info = audit_lean_companion(lean_path, require_lean=require_lean)

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "gate1_kt_4to1": g1_4to1["kt_exact"],
        "gate2_bazant_crossover_sq": b_cross["sigma_sq_exact"],
        "gate3_paris_s125_rel": p_125["relative_life_exact"],
        "feddersen_cases": len(expected_fed),
        "lean_theorems": lean_info["public_theorem_count"],
        "lean_compiled": lean_info["compiled"],
        "elapsed_seconds": round(time.perf_counter() - t0, 4),
    }
    if IN_REPO:
        out.update({
            "cached_dois": doi_count,
            "bilingual_blocks": bilingual["checked_blocks"],
        })
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify Cross-Scale Essay ES.23 (fracture-size-effect-fatigue-sieve).")
    ap.add_argument("--planted-defect", action="store_true", help="Inject planted defects and fail closed.")
    ap.add_argument(
        "--defect-gate",
        choices=("all", "gate1", "gate2", "gate3"),
        default="all",
        help="Select which gate receives a planted defect.",
    )
    ap.add_argument("--require-lean", action="store_true", help="Fail if `lean` executable is not available.")
    args = ap.parse_args(argv)
    try:
        report = run_verification(
            planted_defect=args.planted_defect,
            require_lean=args.require_lean,
            defect_gate=args.defect_gate,
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "error": str(exc)}, indent=2, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
