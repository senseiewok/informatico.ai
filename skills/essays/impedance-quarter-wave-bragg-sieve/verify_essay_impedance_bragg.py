#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standalone deterministic verifier for Cross-Scale Essay ES.17 (impedance-quarter-wave-bragg-sieve).

Pure Python standard library, zero network calls, `-O`-safe fail-closed assertions.
Checks:
  1. Rational single-interface impedance mismatch (effort convention Gamma = (Z2-Z1)/(Z2+Z1),
     R+T=1, reciprocity, scale invariance, benchmarks Z2/Z1 in {2, 9, 100}).
  2. Rational lossless slab & quarter-wave transformer between Z1=1 and Z2=9: geometric mean Zm=3
     (R=0, T=1), arithmetic-mean trap Zm=5 (R=64/289, T=225/289), over-stiff Zm=10 and under-soft
     Zm=1/2 both worse than bare R_0=16/25, and half-wave delta=pi invisibility (T=9/25).
  3. Rational periodic N-bilayer Bragg stack (ZA=1, ZB=2, Z0=1): stop-band edge cos^2(delta) < 1/9,
     exact center transmissions for N=1,2,4,6 (T4=1024/66049), exact Stokes incoherent comparison
     (T_Stokes=1/2 for 2N=8 active interfaces, ratio 66049/2048 ~ 32.25x), general-Z0 Redheffer sum,
     and half-wave delta=pi transparency T_N=1.
  4. Three-way independent complex parity (2x2 transfer matrix vs. Chebyshev U_{N-1} closed form vs.
     independent 2(K+1)x2(K+1) 1D BVP continuity Gaussian elimination) on BOTH symmetric (Z_L=Z_R)
     and asymmetric (Z_L != Z_R) ambients, including complex phase agreement < 1e-12.
  5. Bilingual EN / es-MX prose & table numeric parity, zero es-MX decimal commas, and 10 cached DOIs.
  6. Pure Lean 4 Prelude companion ImpedanceBraggSieve.lean (>= 13 theorems, 0 imports, 0 sorry/axiom).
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

from folios.essays.e17_impedance_quarter_wave_bragg_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    audit_lean_companion,
    chebyshev_u,
    evaluate_bragg_stack_center,
    evaluate_quarter_wave_slab,
    evaluate_single_interface,
    evaluate_stokes_incoherent_stack,
    extract_number_tokens,
    solve_1d_bvp_continuity,
    solve_chebyshev_bragg_stack,
    solve_transfer_matrix_stack,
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

    _pair(ESSAY["standfirst_en"], ESSAY["standfirst_es"], "standfirst")
    _pair(ESSAY["plate_caption_en"], ESSAY["plate_caption_es"], "plate_caption")
    _pair(ESSAY["ai_line_en"], ESSAY["ai_line_es"], "ai_line")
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
    _require(len(sources) >= 10, f"Expected >= 10 primary sources, got {len(sources)}")
    for src in sources:
        key = f"doi:{src['doi'].lower()}"
        rec = cache.get(key)
        _require(bool(rec and rec.get("found")), f"Source {src['id']} ({key}) missing from offline DOI cache")
        fa = (rec.get("first_author") or "").lower()
        if fa:
            _require(fa in src["citation"].lower(), f"Source {src['id']} citation omits cached first_author {fa!r}")
    return len(sources)


def run_verification(planted_defect: bool = False, require_lean: bool = False) -> dict[str, object]:
    t0 = time.perf_counter()

    # 1. Gate 1: Single-interface impedance mismatch, reciprocity & scale invariance
    g1_2 = evaluate_single_interface(1, 2)
    g1_9 = evaluate_single_interface(1, 9)
    g1_9_rev = evaluate_single_interface(9, 1)
    g1_9_scaled = evaluate_single_interface(7, 63)
    g1_100 = evaluate_single_interface(1, 100)

    _require(g1_2["reflectance_exact"] == "1/9" and g1_2["transmittance_exact"] == "8/9", "Z=1->2 mismatch")
    _require(g1_9["reflectance_exact"] == "16/25" and g1_9["transmittance_exact"] == "9/25", "Z=1->9 mismatch")
    _require(g1_9["gamma_exact"] == "4/5" and g1_9_rev["gamma_exact"] == "-4/5", "Reciprocity phase flip failed")
    _require(g1_9_rev["reflectance_exact"] == "16/25" and g1_9_scaled["reflectance_exact"] == "16/25", "Scale/reciprocity failed")
    _require(g1_100["reflectance_exact"] == "9801/10201" and g1_100["transmittance_exact"] == "400/10201", "Z=1->100 mismatch")

    # 2. Gate 2: Quarter-wave matching vs. arithmetic-mean trap vs. worse-than-bare vs. half-wave
    qw_geom = evaluate_quarter_wave_slab(1, 3, 9, cos2=0, planted_defect=planted_defect)
    qw_arith = evaluate_quarter_wave_slab(1, 5, 9, cos2=0, planted_defect=planted_defect)
    qw_stiff = evaluate_quarter_wave_slab(1, 10, 9, cos2=0, planted_defect=planted_defect)
    qw_soft = evaluate_quarter_wave_slab(1, Fraction(1, 2), 9, cos2=0, planted_defect=planted_defect)
    hw_invis = evaluate_quarter_wave_slab(1, 3, 9, cos2=1, planted_defect=planted_defect)

    _require(qw_geom["reflectance_exact"] == "0/1" and qw_geom["transmittance_exact"] == "1/1" and qw_geom["exact_match"] is True, "Zm=3 match failed")
    _require(qw_arith["reflectance_exact"] == "64/289" and qw_arith["transmittance_exact"] == "225/289", "Zm=5 rational failed")
    _require(
        qw_arith["trans_pass"] is False,
        "qw_arith_mean false-passed T >= 0.90 floor: arithmetic-mean proxy claimed T = 1 while exact T = 225/289 ~ 0.7785",
    )
    _require(qw_stiff["reflectance_exact"] == "8281/11881" and qw_stiff["worse_than_bare"] is True, "Zm=10 worse-than-bare failed")
    _require(qw_soft["reflectance_exact"] == "1225/1369" and qw_soft["worse_than_bare"] is True, "Zm=0.5 worse-than-bare failed")
    _require(hw_invis["reflectance_exact"] == "16/25" and hw_invis["transmittance_exact"] == "9/25", "Half-wave invisibility failed")

    # Cross-check every printed Table 1 value against independent 1D BVP Gaussian elimination (< 1e-12)
    table1_cases = [
        (3.0, math.pi / 2.0, 1.0),
        (5.0, math.pi / 2.0, 225.0 / 289.0),
        (10.0, math.pi / 2.0, 3600.0 / 11881.0),
        (0.5, math.pi / 2.0, 144.0 / 1369.0),
        (3.0, math.pi, 9.0 / 25.0),
    ]
    for zm_val, delta_val, t_exp in table1_cases:
        bvp = solve_1d_bvp_continuity([zm_val], [delta_val], 1.0, 9.0)
        _require(abs(float(bvp["transmittance"]) - t_exp) < 1e-12, f"Table 1 BVP drift at Zm={zm_val}, delta={delta_val}: {bvp}")
        _require(abs(float(bvp["energy_sum"]) - 1.0) < 1e-12, f"Table 1 BVP energy drift: {bvp}")

    # 3. Gate 3: Periodic Bragg stack (ZA=1, ZB=2, Z0=1) vs. incoherent Stokes pile-of-plates
    _require(chebyshev_u(-1, 0.3) == 0.0 and chebyshev_u(0, 0.3) == 1.0, "Chebyshev base cases U_{-1}, U_0 failed")
    bragg_1 = evaluate_bragg_stack_center(1, 2, 1, z0=1, planted_defect=planted_defect)
    bragg_2 = evaluate_bragg_stack_center(1, 2, 2, z0=1, planted_defect=planted_defect)
    bragg_4 = evaluate_bragg_stack_center(1, 2, 4, z0=1, planted_defect=planted_defect)
    bragg_6 = evaluate_bragg_stack_center(1, 2, 6, z0=1, planted_defect=planted_defect)

    _require(bragg_1["t_coherent_exact"] == "16/25" and bragg_1["t_stokes_exact"] == "4/5", "N=1 Bragg mismatch")
    _require(bragg_2["t_coherent_exact"] == "64/289" and bragg_2["t_stokes_exact"] == "2/3", "N=2 Bragg mismatch")
    _require(bragg_4["t_coherent_exact"] == "1024/66049" and bragg_4["r_coherent_exact"] == "65025/66049", "N=4 Bragg mismatch")
    _require(bragg_4["t_stokes_exact"] == "1/2" and bragg_4["stokes_active_interfaces"] == 8, "N=4 Stokes mismatch")
    _require(bragg_4["stokes_over_coherent_exact"] == "66049/2048", "N=4 Stokes/coherent ratio mismatch")
    _require(bragg_4["stopband_pass"] is True, "bragg_n4_stopband failed: incoherent Stokes proxy reported T=1/2 > 0.05 while coherent T4=1024/66049 <= 0.05")
    _require(bragg_6["t_coherent_exact"] == "16384/16785409" and bragg_6["t_stokes_exact"] == "2/5", "N=6 Bragg mismatch")
    _require(bragg_4["tau_center_exact"] == "-5/4" and bragg_4["edge_cos2_exact"] == "1/9", "Floquet tau/edge mismatch")
    _require(abs(float(bragg_4["edge_half_width_over_pi"]) - 0.108173448) < 1e-6, "Stop-band half-width drift")

    # General Z0 != ZA, ZB Redheffer 2N+1 interface check (Z0 = 3 -> 9 active interfaces for N = 4)
    # 1/3 (Z0|A) + 7/8 (7 internal A|B) + 1/24 (B|Z0) = 30/24 = 5/4 => T_Stokes = 1 / (1 + 5/4) = 4/9
    stokes_gen = evaluate_stokes_incoherent_stack(1, 2, 4, z0=3)
    _require(stokes_gen["active_interfaces"] == 9, f"Expected 9 active interfaces for Z0=3, N=4: {stokes_gen}")
    _require(stokes_gen["t_stokes_exact"] == "4/9", f"General Z0=3 Redheffer mismatch: {stokes_gen}")

    # Also verify Gate 3 planted-defect branch is active in clean runs (so both defect paths are exercised)
    if not planted_defect:
        bragg_4_def = evaluate_bragg_stack_center(1, 2, 4, z0=1, planted_defect=True)
        _require(bragg_4_def["stopband_pass"] is False, "Gate 3 planted defect must fail stopband_pass")
        stokes_eq = evaluate_stokes_incoherent_stack(2, 2, 4, z0=2)
        _require(stokes_eq["active_interfaces"] == 0 and stokes_eq["t_stokes_exact"] == "1/1", "Equal-impedance Stokes count failed")
        stokes_eq2 = evaluate_stokes_incoherent_stack(2, 2, 4, z0=1)
        _require(stokes_eq2["active_interfaces"] == 2, "Equal-layer differing-ambient Stokes count failed")

    # 4. Three-way complex parity (transfer matrix vs Chebyshev vs 1D BVP) on symmetric & asymmetric ambients
    three_way_cases = [
        (1.0, 2.0, 1, math.pi / 2.0, 1.0, 1.0, 16.0 / 25.0),
        (1.0, 2.0, 2, math.pi / 2.0, 1.0, 1.0, 64.0 / 289.0),
        (1.0, 2.0, 4, math.pi / 2.0, 1.0, 1.0, 1024.0 / 66049.0),
        (1.0, 2.0, 4, math.pi / 2.0, 3.5, 3.5, 1024.0 / 66049.0),  # Z0 cancellation check
        (1.0, 2.0, 6, math.pi / 2.0, 1.0, 1.0, 16384.0 / 16785409.0),
        (1.0, 2.0, 4, math.pi, 1.0, 1.0, 1.0),  # half-wave transparency
        (1.0, 2.0, 4, 0.37 * math.pi, 1.0, 1.0, None),  # off-center passband
        (1.0, 2.0, 4, 0.43 * math.pi, 1.5, 4.2, None),  # asymmetric ambient off-center
        (1.0, 2.0, 3, math.pi / 2.0, 1.5, 4.2, None),  # asymmetric ambient at center
    ]
    for za_v, zb_v, nb, delta_v, zl_v, zr_v, t_exp in three_way_cases:
        tm = solve_transfer_matrix_stack(za_v, zb_v, nb, delta_v, zl_v, zr_v)
        ch = solve_chebyshev_bragg_stack(za_v, zb_v, nb, delta_v, zl_v, zr_v)
        bvp = solve_1d_bvp_continuity([za_v, zb_v] * nb, [delta_v] * (2 * nb), zl_v, zr_v)
        _require(abs(tm["gamma"] - ch["gamma"]) < 1e-12, f"TM vs Chebyshev Gamma drift: {tm} vs {ch}")
        _require(abs(tm["t_amp"] - ch["t_amp"]) < 1e-12, f"TM vs Chebyshev t_amp drift")
        _require(abs(tm["gamma"] - bvp["gamma"]) < 1e-12, f"TM vs BVP complex Gamma drift: {tm['gamma']} vs {bvp['gamma']}")
        _require(abs(tm["t_amp"] - bvp["t_amp"]) < 1e-12, f"TM vs BVP complex t_amp drift: {tm['t_amp']} vs {bvp['t_amp']}")
        _require(abs(float(bvp["energy_sum"]) - 1.0) < 1e-12, f"BVP energy drift: {bvp}")
        if t_exp is not None:
            _require(abs(float(bvp["transmittance"]) - t_exp) < 1e-12, f"BVP vs exact T drift: {bvp['transmittance']} vs {t_exp}")

    if IN_REPO:
        # 5. Bilingual parity & offline DOI cache
        parity = _check_bilingual_parity()
        doi_count = _check_cached_dois()

    # 6. Pure Lean 4 Prelude companion audit
    lean_path = Path(__file__).resolve().parent / "ImpedanceBraggSieve.lean"
    lean_audit = audit_lean_companion(lean_path)
    _require(int(lean_audit["theorem_count"]) >= 13, f"Expected >= 13 Lean theorems, got {lean_audit['theorem_count']}")
    if require_lean:
        _require(bool(lean_audit["compiled"]), "Lean 4 compiler required (--require-lean) but unavailable")

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "gate1_bare_z1_9_r": g1_9["reflectance_exact"],
        "gate2_geom_zm3_t": qw_geom["transmittance_exact"],
        "gate2_arith_zm5_t": qw_arith["transmittance_exact"],
        "gate2_stiff_zm10_r": qw_stiff["reflectance_exact"],
        "gate3_bragg_n4_t": bragg_4["t_coherent_exact"],
        "gate3_stokes_n4_t": bragg_4["t_stokes_exact"],
        "gate3_stokes_over_coherent": bragg_4["stokes_over_coherent_exact"],
        "three_way_cases_verified": len(three_way_cases),
        "lean_theorems": lean_audit["theorem_count"],
        "lean_compiled": lean_audit["compiled"],
        "lean_version": lean_audit["lean_version"],
        "elapsed_seconds": round(time.perf_counter() - t0, 4),
    }
    if IN_REPO:
        out.update({
            "bilingual_blocks_checked": parity["checked_blocks"],
            "cached_dois": doi_count,
        })
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic verifier for Informatico.ai Cross-Scale Essay ES.17.")
    parser.add_argument("--planted-defect", action="store_true", help="Activate planted-defect mode (must exit 1).")
    parser.add_argument("--require-lean", action="store_true", help="Fail closed if the Lean 4 compiler is absent.")
    args = parser.parse_args(argv)
    try:
        report = run_verification(planted_defect=args.planted_defect, require_lean=args.require_lean)
    except AssertionError as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
