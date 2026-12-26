#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standalone deterministic verifier for Cross-Scale Essay ES.18 (how-to-trust-this).

Pure Python standard library, zero network calls, `-O`-safe fail-closed assertions.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no article text to compare with
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e18_how_to_trust_this import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    audit_lean_companion,
    evaluate_compartment_balance,
    evaluate_provenance_dag_gates,
    evaluate_renkin_vs_amsden,
    extract_number_tokens,
    extract_pareto_frontier,
    pareto_dominates,
)

_ES_DECIMAL_COMMA_RE = re.compile(r"\d,\d")


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _check_bilingual_parity() -> dict[str, int]:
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


def run_verification(planted_defect: bool = False) -> dict[str, object]:
    # Gate 1: Compartmental conservation
    bal = evaluate_compartment_balance([(400, 180, 140, 80), (350, 140, 120, 90), (250, 100, 100, 50)])
    _require(bal["conserved"] and bal["bounded"], "Compartmental conservation failed")
    _require(bal["penetrated_fraction_exact"] == "11/50", f"Unexpected fraction: {bal['penetrated_fraction_exact']}")

    # Gate 2: Renkin vs. Amsden reconciliation
    r40 = evaluate_renkin_vs_amsden(40, 110)
    r120 = evaluate_renkin_vs_amsden(120, 110)
    _require(r40["renkin_ratio_exact"] == "49/121", f"Unexpected Renkin(40,110): {r40['renkin_ratio_exact']}")
    _require(r120["renkin_ratio_exact"] == "0/1", f"Unexpected Renkin(120,110): {r120['renkin_ratio_exact']}")
    _require(abs(float(r40["amsden_ratio"]) - 0.8809626836) < 1e-6, f"Unexpected Amsden(40,110): {r40['amsden_ratio']}")
    _require(abs(float(r120["amsden_ratio"]) - 0.3963761522) < 1e-6, f"Unexpected Amsden(120,110): {r120['amsden_ratio']}")
    _require(r120["amsden_positive_above_cutoff"], "Expected Amsden positive tail above rigid cutoff")

    # Gate 3: Pareto dominance & exclusion
    pts = [(90, 20), (70, 50), (60, 40), (30, 85), (25, 80)]
    front = extract_pareto_frontier(pts)
    _require(front == [(90, 20), (70, 50), (30, 85)], f"Unexpected Pareto frontier: {front}")
    _require(not pareto_dominates((70, 50), (70, 50)), "Pareto dominance violated irreflexivity")
    _require(pareto_dominates((70, 50), (60, 40)), "Expected (70,50) to dominate (60,40)")

    # Gate 4: Provenance DAG & planted-defect control
    clean = evaluate_provenance_dag_gates()
    _require(bool(clean["composite_pass"]), "Clean provenance DAG unexpectedly failed")
    for defect in ("untagged_mesh", "dropped_negation", "omitted_coda_item", "bovine_pka_leak"):
        bad = evaluate_provenance_dag_gates(planted_defect=defect)
        _require(not bad["composite_pass"], f"Provenance DAG failed to catch {defect}")

    if planted_defect:
        sim_bad = evaluate_provenance_dag_gates(planted_defect="dropped_negation")
        _require(bool(sim_bad["composite_pass"]), "planted_defect_caught: dropped_negation vetoed composite provenance receipt")

    if IN_REPO:
        parity = _check_bilingual_parity()
        dois = _check_cached_dois()
    lean_info = audit_lean_companion()

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "compartment_fraction": bal["penetrated_fraction_exact"],
        "renkin_40_110": r40["renkin_ratio_exact"],
        "renkin_120_110": r120["renkin_ratio_exact"],
        "amsden_120_110": r120["amsden_ratio"],
        "pareto_frontier_count": len(front),
        "lean_theorems": lean_info["theorems"],
        "lean_compiled": lean_info["compiled_with_lean"],
    }
    if IN_REPO:
        out.update({
            "bilingual_blocks_checked": parity["checked_blocks"],
            "cached_dois": dois,
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Informatico.ai Cross-Scale Essay ES.18.")
    ap.add_argument("--planted-defect", action="store_true", help="Run fail-closed planted-defect negative control.")
    args = ap.parse_args()
    try:
        report = run_verification(planted_defect=args.planted_defect)
    except AssertionError as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
