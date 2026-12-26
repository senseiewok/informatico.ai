#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic standalone Python verifier for Cross-Scale Essay ES.14 · Porosity & Throats.

Supports `--planted-defect`, which substitutes naive void/arithmetic-mean proxies for series
conductance, skips s-t connectivity on the isolated-sink bridge, uses the harmonic proxy on
the 1D parallel thermal bridge, and injects a `sorry` theorem into the temporary Lean 4 audit
copy, failing closed (exit 1).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import time
import unicodedata

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no article text to compare with
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e14_porosity_throat_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    PLATE_SLUG,
    SLUG,
    _LEAN_SECONDS,
    evaluate_porosity_throat_sieve,
    extract_number_tokens,
)

FORMULA_RE = re.compile(r"[=√∂²³⁴∑∫δ_^]|\bexp\(")
CLINICAL_SEO_RE = re.compile(r"clinic|clínic|patient|paciente|treat|tratamient|medical|médic", re.I)
DANGLING_WORDS = {
    "a", "an", "the", "and", "or", "of", "to", "in", "with", "by", "for", "under",
    "y", "de", "del", "la", "el", "los", "las", "en", "con", "por",
}
DECIMAL_COMMA_RE = re.compile(r"\d,\d{1,2}(?!\d)")
INLINE_DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s,;)\"']+")
ALLOWED_BLOCK_TYPES = {"p", "bridge", "analogy", "equation", "table"}

EXPECTED_DOIS = (
    "10.1007/bf02120313",
    "10.1017/s0305004100032680",
    "10.1029/wr012i003p00513",
    "10.2136/sssaj1980.03615995004400050002x",
    "10.1002/cjce.5450640302",
    "10.1103/physrevlett.85.4104",
    "10.1126/science.1223012",
    "10.1103/physreve.87.052107",
    "10.1002/2015wr017937",
    "10.1617/s11527-016-0829-1",
)

EXPECTED_THEOREMS = (
    "si_conductance_porosity_homogeneity",
    "wiener_cleared_gap_identity",
    "wiener_series_le_parallel",
    "wiener_equality_iff_uniform",
    "poiseuille_half_radius_bottleneck_witness",
    "poiseuille_quarter_radius_throat_witness",
    "pinched_throat_positive_volume_witness",
    "wheatstone_cross_throat_identity",
    "wheatstone_balanced_and_rayleigh_monotonicity",
    "asymmetric_bridge_and_isolated_sink_witness",
    "parallel_thermal_bridge_and_five_regime_separation",
)

BANNED_PHRASES = (
    "our " + "lab",
    "nuestro " + "laboratorio",
    "senseiewok" + ".ai",
)


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _parse_frontmatter(md_text: str) -> dict[str, str]:
    lines = md_text.splitlines()
    _require(bool(lines) and lines[0].strip() == "---", "SKILL.md must begin with YAML --- frontmatter")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    _require(end_idx is not None, "SKILL.md frontmatter missing closing ---")
    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta


def _collect_bilingual_pairs(essay: dict) -> list[tuple[str, str, str]]:
    pairs: list[tuple[str, str, str]] = [
        ("seo.title", essay["seo"][0], essay["seo"][2]),
        ("seo.desc", essay["seo"][1], essay["seo"][3]),
        ("kicker", essay["kicker_en"], essay["kicker_es"]),
        ("reading_time", essay["reading_time_en"], essay["reading_time_es"]),
        ("title", essay["title_en"], essay["title_es"]),
        ("standfirst", essay["standfirst_en"], essay["standfirst_es"]),
        ("card_dek", essay["card_dek_en"], essay["card_dek_es"]),
        ("ai_line", essay["ai_line_en"], essay["ai_line_es"]),
        ("predict.question", essay["predict"]["question_en"], essay["predict"]["question_es"]),
        ("predict.explain", essay["predict"]["explain_en"], essay["predict"]["explain_es"]),
    ]
    for idx, ch in enumerate(essay["predict"]["choices"]):
        pairs.append((f"predict.choice[{idx}]", ch["en"], ch["es"]))
    for s_idx, sec in enumerate(essay["sections"]):
        pairs.append((f"section[{s_idx}].h2", sec["h2_en"], sec["h2_es"]))
        pairs.append((f"section[{s_idx}].short", sec["short_en"], sec["short_es"]))
        for b_idx, blk in enumerate(sec["blocks"]):
            btype = blk["type"]
            _require(btype in ALLOWED_BLOCK_TYPES, f"Unsupported block type: {btype}")
            if btype == "p":
                pairs.append((f"section[{s_idx}].block[{b_idx}].p", blk["en"], blk["es"]))
            elif btype in ("bridge", "analogy"):
                pairs.append((f"section[{s_idx}].block[{b_idx}].kicker", blk["kicker_en"], blk["kicker_es"]))
                pairs.append((f"section[{s_idx}].block[{b_idx}].title", blk["title_en"], blk["title_es"]))
                for p_idx, (p_en, p_es) in enumerate(blk["paras"]):
                    pairs.append((f"section[{s_idx}].block[{b_idx}].para[{p_idx}]", p_en, p_es))
            elif btype == "equation":
                pairs.append((f"section[{s_idx}].block[{b_idx}].eq_label", blk["label_en"], blk["label_es"]))
                pairs.append((f"section[{s_idx}].block[{b_idx}].eq_note", blk["note_en"], blk["note_es"]))
            elif btype == "table":
                pairs.append((f"section[{s_idx}].block[{b_idx}].caption", blk["caption_en"], blk["caption_es"]))
                for h_idx, (h_en, h_es) in enumerate(zip(blk["headers_en"], blk["headers_es"])):
                    pairs.append((f"section[{s_idx}].block[{b_idx}].header[{h_idx}]", h_en, h_es))
                for r_idx, row in enumerate(blk["rows"]):
                    for c_idx, cell in enumerate(row):
                        c_en, c_es = cell if isinstance(cell, (tuple, list)) else (str(cell), str(cell))
                        pairs.append((f"section[{s_idx}].block[{b_idx}].row[{r_idx}][{c_idx}]", c_en, c_es))
    for n_idx, sn in enumerate(essay["sidenotes"]):
        pairs.append((f"sidenote[{n_idx}].label", sn["label_en"], sn["label_es"]))
        pairs.append((f"sidenote[{n_idx}].body", sn["en"], sn["es"]))
    for src_idx, src in enumerate(essay["sources"]):
        pairs.append((f"source[{src_idx}].role", src["role_en"], src["role_es"]))
    return pairs


def run_verification(planted_defect: bool = False) -> dict:
    _LEAN_SECONDS[0] = 0.0
    t0 = time.perf_counter()
    syn = evaluate_porosity_throat_sieve(planted_defect=planted_defect)
    kernel_s = time.perf_counter() - t0 - _LEAN_SECONDS[0]
    if IN_REPO:  # a speed budget for our own machines, not a fact about the article
        _require(kernel_s < 1.5, f"Pure Python kernel exceeded 1.5 s budget: {kernel_s:.3f} s")

    t_uni = syn["tube_uniform"]
    t_half = syn["tube_half"]
    t_qtr = syn["tube_quarter"]
    t_pinch = syn["tube_pinched"]
    b_bal0 = syn["bridge_bal_0"]
    b_bal16 = syn["bridge_bal_16"]
    b_asy0 = syn["bridge_asym_0"]
    b_asy16 = syn["bridge_asym_16"]
    b_iso = syn["bridge_isolated"]
    th_shunt = syn["thermal_shunt"]
    lean = syn["lean"]

    failures: list[str] = []

    def _chk(cond: bool, msg: str) -> None:
        if not cond:
            failures.append(msg)

    # 1. Series Poiseuille r^4 constriction regimes
    _chk(t_uni["void_frac_exact"] == "1/1" and t_uni["g_ser_exact"] == "16/1" and bool(t_uni["flow_pass"]), "tube_uniform mismatch")
    _chk(t_half["void_frac_exact"] == "37/40" and abs(float(t_half["void_frac"]) - 0.925) < 1e-12, "tube_half void != 37/40")
    _chk(t_half["g_par_exact"] == "29/2" and t_half["g_ser_exact"] == "32/5", "tube_half G_par/G_ser rational mismatch")
    _chk(abs(float(t_half["g_ser_fraction_of_uniform"]) - 0.4) < 1e-12, "tube_half drop from uniform != 60%")
    _chk(not bool(t_half["flow_pass"]), "tube_half false-passed conductance floor 8.0")

    _chk(t_qtr["void_frac_exact"] == "29/32" and t_qtr["g_ser_exact"] == "32/53", "tube_quarter rational mismatch")
    _chk(abs(float(t_qtr["overprediction_ratio"]) - (122165.0 / 5120.0)) < 1e-9, "tube_quarter overprediction ratio mismatch")
    _chk(not bool(t_qtr["flow_pass"]), "tube_quarter false-passed conductance floor 8.0")

    _chk(t_pinch["void_frac_exact"] == "9/10" and t_pinch["g_par_exact"] == "72/5", "tube_pinched void/G_par mismatch")
    _chk(t_pinch["g_ser_exact"] == "0/1" and not bool(t_pinch["st_connected"]), "tube_pinched must have G_ser = 0")
    _chk(not bool(t_pinch["flow_pass"]), "tube_pinched false-passed conductance floor")

    # 2. 4-node Kirchhoff Wheatstone bridge regimes
    _chk(b_bal0["g_eff_exact"] == "16/1" and b_bal16["g_eff_exact"] == "16/1", "balanced bridge invariance failed")
    _chk(abs(float(b_bal0["v1"]) - 0.5) < 1e-12 and abs(float(b_bal0["v2"]) - 0.5) < 1e-12, "balanced bridge potentials != 0.5")
    _chk(b_asy0["g_eff_exact"] == "32/17" and b_asy16["g_eff_exact"] == "304/49", "asymmetric bridge jump mismatch")
    _chk(float(b_asy16["g_eff"]) > float(b_asy0["g_eff"]) and bool(b_asy16["bridge_pass"]), "Rayleigh monotonicity check failed")
    _chk(abs(float(b_iso["mean_edge_g"]) - 9.6) < 1e-12 and b_iso["g_eff_exact"] == "0/1", "isolated sink G_eff mismatch")
    _chk(not bool(b_iso["st_connected"]) and float(b_iso["lambda2"]) == 0.0, "isolated sink must have lambda2 = 0")
    _chk(not bool(b_iso["bridge_pass"]), "isolated_sink false-passed bridge conductance gate")

    # 3. 1D parallel thermal-bridge dual
    _chk(th_shunt["g_par_exact"] == "5/2" and th_shunt["g_ser_exact"] == "32/29", "thermal shunt rational mismatch")
    _chk(abs(float(th_shunt["leakage_multiplier"]) - (145.0 / 64.0)) < 1e-9, "thermal shunt multiplier != 145/64")
    _chk(not bool(th_shunt["within_budget"]), "thermal_shunt false-passed 1.50 flux budget")

    # 4. Lean 4 Prelude formal checks
    _chk(lean["imports"] == 0, f"Unexpected Lean imports: {lean['imports']}")
    _chk(not lean["forbidden_tokens"], f"Forbidden Lean tokens: {lean['forbidden_tokens']}")
    _chk(lean["theorem_count"] == 11, f"Expected 11 Lean theorems, got {lean['theorem_count']}")
    _chk(tuple(lean["theorem_names"]) == EXPECTED_THEOREMS, f"Unexpected theorem names: {lean['theorem_names']}")
    _chk(bool(lean["wiener_fraction_identity"]), "Fraction Wiener identity check failed")
    if lean["lean_available"]:
        _chk(bool(lean["compiled"]), "PorosityThroatSieve.lean failed Lean 4 compilation")

    if IN_REPO:
        # 5. Metadata, SEO, word budget, non-design boundary, bilingual numeric parity, and offline DOI cache checks
        _chk(ESSAY["code"] == CODE and ESSAY["slug"] == SLUG and ESSAY["plate_slug"] == PLATE_SLUG, "ESSAY keys mismatch")
        t_en, d_en, t_es, d_es = ESSAY["seo"]
        for t_str in (t_en, t_es):
            _chk(18 <= len(t_str) <= 52, f"SEO title length out of 18..52: {len(t_str)} {t_str!r}")
        for d_str in (d_en, d_es):
            _chk(110 <= len(d_str) <= 158 and d_str.endswith("."), f"SEO desc budget failed: {len(d_str)} {d_str!r}")
            _chk(not FORMULA_RE.search(d_str), f"Formula char in SEO desc: {d_str!r}")
            _chk(not CLINICAL_SEO_RE.search(d_str), f"Clinical/medical term in SEO desc: {d_str!r}")
            last_word = re.findall(r"[\wÀ-ÿ]+", d_str)[-1].lower()
            _chk(last_word not in DANGLING_WORDS, f"Dangling end word in SEO desc: {d_str!r}")

        sec1_en = ESSAY["sections"][0]["blocks"][0]["en"]
        sec1_es = ESSAY["sections"][0]["blocks"][0]["es"]
        _chk("not a hydraulic, structural, thermal, or clinical design method" in sec1_en, "Missing EN Section I non-design boundary")
        _chk("no un método de diseño hidráulico, estructural, térmico ni clínico" in sec1_es, "Missing ES Section I non-design boundary")

        pairs = _collect_bilingual_pairs(ESSAY)
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        source_dois = [s["doi"].lower() for s in ESSAY["sources"]]
        _chk(tuple(source_dois) == EXPECTED_DOIS, f"Unexpected source DOIs: {source_dois}")

    def _fold(s: str) -> str:
        return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()

    if IN_REPO:
        for src in ESSAY["sources"]:
            doi = src["doi"].lower()
            entry = cache.get(f"doi:{doi}", {})
            _chk(bool(entry.get("found")), f"Uncached DOI {doi}")
            _chk(entry.get("year") == src.get("year"), f"Year mismatch for {doi}: {entry.get('year')} != {src.get('year')}")
            first_author = str(entry.get("first_author") or "")
            _chk(bool(first_author) and _fold(first_author) in _fold(src["citation"]), f"Author mismatch for {doi}")

    en_prose_words = 0
    if IN_REPO:
        for sec in ESSAY["sections"]:
            for blk in sec["blocks"]:
                if blk["type"] == "p":
                    en_prose_words += len(blk["en"].split())
                elif blk["type"] in ("bridge", "analogy"):
                    for p_en, _ in blk["paras"]:
                        en_prose_words += len(p_en.split())
        _chk(1800 <= en_prose_words <= 2400, f"EN prose word budget out of 1800..2400: {en_prose_words}")

    cf_en_count = 0
    cf_es_count = 0
    if IN_REPO:
        for field, en_txt, es_txt in pairs:
            _chk(not DECIMAL_COMMA_RE.search(es_txt), f"es-MX decimal comma in {field}: {es_txt!r}")
            for banned in BANNED_PHRASES:
                _chk(banned not in en_txt.lower() and banned not in es_txt.lower(), f"Banned phrase {banned!r} in {field}")
            for match in INLINE_DOI_RE.finditer(en_txt + " " + es_txt):
                doi = match.group(0).rstrip(".,;)").lower()
                _chk(doi in source_dois, f"Inline DOI {doi} missing from sources")
            cf_en_count += len(re.findall(r"cystic fibrosis", en_txt, re.I))
            cf_es_count += len(re.findall(r"fibrosis quística", es_txt, re.I))
            en_nums = extract_number_tokens(en_txt)
            es_nums = extract_number_tokens(es_txt)
            _chk(en_nums == es_nums, f"EN/es-MX numeric parity mismatch in {field}: {en_nums} != {es_nums}")
        _chk(cf_en_count <= 2 and cf_es_count <= 2, f"CF mentions exceed <= 2 limit: en={cf_en_count}, es={cf_es_count}")

        skill_md = (ROOT / ESSAY["skill_path"]).read_text(encoding="utf-8")
        meta = _parse_frontmatter(skill_md)
        _chk(meta.get("name") == SLUG, f"SKILL.md name must match folder {SLUG!r}, got {meta.get('name')!r}")
        _chk(meta.get("license") == "MIT", "SKILL.md license mismatch")
        _chk(len(meta.get("description", "")) >= 40, "SKILL.md description missing or too short")
        _chk(bool(meta.get("compatibility")), "SKILL.md compatibility missing")
        _chk("not a hydraulic, structural, geotechnical, thermal, or clinical design method" in skill_md, "Missing SKILL.md non-design boundary")
        _chk(not (ROOT / "src" / "research").exists(), "Unexpected src/research directory in informatico.ai")

    if failures:
        raise AssertionError("; ".join(failures))

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "tube_half_void_frac": t_half["void_frac"],
        "tube_half_g_ser": t_half["g_ser"],
        "tube_quarter_overpred": round(float(t_qtr["overprediction_ratio"]), 4),
        "bridge_asym_jump": [round(float(b_asy0["g_eff"]), 4), round(float(b_asy16["g_eff"]), 4)],
        "isolated_sink_lambda2": b_iso["lambda2"],
        "thermal_shunt_ratio": round(float(th_shunt["leakage_multiplier"]), 4),
        "lean_theorems": lean["theorem_count"],
        "lean_compiled": lean["compiled"],
        "kernel_seconds": round(kernel_s, 4),
    }
    if IN_REPO:
        out.update({
            "en_prose_words": en_prose_words,
        })
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Cross-Scale Essay ES.14")
    parser.add_argument("--planted-defect", action="store_true", help="Inject defect and fail closed")
    args = parser.parse_args()
    try:
        out = run_verification(planted_defect=args.planted_defect)
        print(json.dumps(out, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
