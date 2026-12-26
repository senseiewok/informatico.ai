#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic standalone Python verifier for Cross-Scale Essay ES.13 · Winding & Steric Sieves.

Supports `--planted-defect`, which substitutes naive V_signed > 0 + positive-hit-only ray filtering,
omits the rigid steric throat gate at xi = 55.0 nm, and injects a `sorry` theorem into the temporary
Lean 4 audit copy, failing closed (exit 1).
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

from folios.essays.e13_embedding_steric_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    PLATE_SLUG,
    SLUG,
    _LEAN_SECONDS,
    evaluate_embedding_steric_sieve,
    extract_number_tokens,
)

FORMULA_RE = re.compile(r"[=√∂²³∑∫δ_^]|\bexp\(")
CLINICAL_SEO_RE = re.compile(r"clinic|clínic|patient|paciente|treat|tratamient", re.I)
DANGLING_WORDS = {
    "a", "an", "the", "and", "or", "of", "to", "in", "with", "by", "for", "under",
    "y", "de", "del", "la", "el", "los", "las", "en", "con", "por",
}
DECIMAL_COMMA_RE = re.compile(r"\d,\d{1,2}(?!\d)")
INLINE_DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s,;)\"']+")
ALLOWED_BLOCK_TYPES = {"p", "bridge", "analogy", "equation", "table"}

EXPECTED_DOIS = (
    "10.1080/10867651.1997.10487472",
    "10.1145/280814.280947",
    "10.1021/ma980922a",
    "10.1126/science.1223012",
    "10.1145/2185520.2185544",
    "10.1145/2461912.2461916",
    "10.1145/2461912.2461957",
    "10.1145/2897824.2925901",
)

EXPECTED_THEOREMS = (
    "si_embedding_steric_homogeneity",
    "uchannel_euler_poincare_invariant",
    "positive_volume_under_self_intersection_witness",
    "signed_volume_winding_chamber_identity",
    "critical_self_intersection_iff",
    "thin_wall_neck_failure_witness",
    "naive_positive_ray_blindness_witness",
    "orient2d_diag_zero",
    "orient2d_skew_symmetry",
    "steric_pore_clearance_monotone",
    "five_regime_sieve_separation",
)

BANNED_PHRASES = (
    "our " + "lab",
    "nuestro " + "laboratorio",
    "senseiewok" + ".ai",
)


def _parse_frontmatter(md_text: str) -> dict[str, str]:
    lines = md_text.splitlines()
    assert lines and lines[0].strip() == "---", "SKILL.md must begin with YAML --- frontmatter"
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    assert end_idx is not None, "SKILL.md frontmatter missing closing ---"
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
            assert btype in ALLOWED_BLOCK_TYPES, f"Unsupported block type: {btype}"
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
    syn = evaluate_embedding_steric_sieve(planted_defect=planted_defect)
    kernel_s = time.perf_counter() - t0 - _LEAN_SECONDS[0]
    if IN_REPO:  # a speed budget for our own machines, not a fact about the article
        assert kernel_s < 1.5, f"Pure Python kernel exceeded 1.5 s budget: {kernel_s:.3f} s"

    open_sh = syn["uchannel_open_shell"]
    inv_sh = syn["uchannel_inverted"]
    base = syn["uchannel_admissible"]
    thin = syn["uchannel_thin"]
    pinch = syn["uchannel_pinch"]
    self_int = syn["uchannel_self_intersect"]
    gel_hi = syn["gel_hydrated"]
    gel_mid = syn["gel_mid"]
    gel_lo = syn["gel_dehydrated"]
    lean = syn["lean"]

    failures: list[str] = []

    def _chk(cond: bool, msg: str) -> None:
        if not cond:
            failures.append(msg)

    # 1. Row 1 (open shell) and Row 2 (inverted normals) of the 5-regime diagnostic table
    _chk(open_sh["unpaired_half_edges"] == 4 and not bool(open_sh["manifold_closed"]), "open_shell must have 4 unpaired half-edges")
    _chk(not bool(open_sh["embedded_ok"]) and not bool(open_sh["clearance_ok"]), "open_shell must fail embedding and clearance")

    _chk(bool(inv_sh["manifold_closed"]) and abs(inv_sh["signed_volume_mm3"] - (-24480.0)) < 1.0e-9, "inverted volume != -24480.0")
    _chk(inv_sh["disjoint_intersections"] == 0 and inv_sh["windings_ray"]["floor_core"] == -1, "inverted winding != -1")
    _chk(not bool(inv_sh["embedded_ok"]) and not bool(inv_sh["clearance_ok"]), "inverted_normals must fail embedding and clearance")

    # 2. Combinatorial Euler closure and 1.5e-15 solid-angle vs ray winding agreement across closed U-troughs
    for label, row in (("base", base), ("thin", thin), ("pinch", pinch), ("self_int", self_int)):
        _chk(row["vertices"] == 24 and row["edges"] == 66 and row["faces"] == 44, f"{label} V/E/F mismatch")
        _chk(row["unpaired_half_edges"] == 0 and row["euler_chi"] == 2, f"{label} Euler/half-edge mismatch")
        _chk(row["max_winding_diff"] <= 1.5e-15, f"{label} solid-angle vs ray winding diff > 1.5e-15: {row['max_winding_diff']}")

    # 3. Admissible baseline (24, 10) vs thin neck (34, 10) vs pinch (40, 10) vs self-intersecting (46, 10)
    _chk(abs(base["signed_volume_mm3"] - 24480.0) < 1.0e-9, f"base volume mismatch: {base['signed_volume_mm3']}")
    _chk(
        base["disjoint_intersections"] == 0
        and base["adjacent_improper_intersections"] == 0
        and base["unmatched_inward_rays"] == 0,
        "base intersections/rays non-zero",
    )
    _chk(base["complete_ray_min_mm"] is not None and abs(base["complete_ray_min_mm"] - 8.0) < 1.0e-9, "base t_min != 8.0")
    _chk(bool(base["embedded_ok"]) and bool(base["clearance_ok"]), "base must pass embedding and clearance")

    _chk(abs(thin["signed_volume_mm3"] - 16680.0) < 1.0e-9, f"thin volume mismatch: {thin['signed_volume_mm3']}")
    _chk(
        thin["disjoint_intersections"] == 0
        and thin["adjacent_improper_intersections"] == 0
        and thin["unmatched_inward_rays"] == 0,
        "thin must remain embedded",
    )
    _chk(thin["complete_ray_min_mm"] is not None and abs(thin["complete_ray_min_mm"] - 3.0) < 1.0e-9, "thin t_min != 3.0")
    _chk(bool(thin["embedded_ok"]) and not bool(thin["clearance_ok"]), "thin must pass embedding and fail clearance")

    _chk(abs(pinch["signed_volume_mm3"] - 12000.0) < 1.0e-9, f"pinch volume != +12000: {pinch['signed_volume_mm3']}")
    _chk(
        pinch["zero_area_faces"] == 24
        and pinch["disjoint_intersections"] == 58
        and pinch["unmatched_inward_rays"] == 30,
        "pinch degeneracy mismatch",
    )
    _chk(not bool(pinch["embedded_ok"]) and not bool(pinch["clearance_ok"]), "pinch must fail embedding and clearance")

    _chk(abs(self_int["signed_volume_mm3"] - 7320.0) < 1.0e-9 and self_int["signed_volume_mm3"] > 0.0, "self_int volume != +7320")
    _chk(self_int["zero_area_faces"] == 0, "self_int should have 0 zero-area faces")
    _chk(
        self_int["disjoint_intersections"] == 52
        and self_int["transverse_intersections"] == 44
        and self_int["coplanar_intersections"] == 8,
        f"self_int intersection split mismatch: {self_int['disjoint_intersections']}",
    )
    _chk(self_int["unmatched_inward_rays"] == 28 and abs(self_int["naive_hit_min_mm"] - 10.0) < 1.0e-9, "self_int ray trap mismatch")
    _chk(
        self_int["windings_ray"] == {"floor_core": 1, "left_overlap": 0, "left_upper": -1, "channel_void": 0},
        f"self_int winding chambers mismatch: {self_int['windings_ray']}",
    )
    _chk(not bool(self_int["embedded_ok"]) and not bool(self_int["clearance_ok"]), "self_int false-passed embedding or clearance")

    # 4. Cross-scale steric hydrogel sieve checks
    _chk(abs(gel_hi["c_pore_nm"] - 135.0) < 1.0e-9 and abs(gel_hi["d_over_d0"] - 0.9093549) < 1.0e-5, "gel_hi mismatch")
    _chk(abs(gel_mid["c_pore_nm"] - 55.0) < 1.0e-9 and abs(gel_mid["d_over_d0"] - 0.7769077) < 1.0e-5, "gel_mid mismatch")
    _chk(abs(gel_lo["c_pore_nm"] - (-10.0)) < 1.0e-9 and abs(gel_lo["d_over_d0"] - 0.3467386) < 1.0e-5, "gel_lo mismatch")
    _chk(bool(gel_hi["rigid_pore_pass"]) and not bool(gel_lo["rigid_pore_pass"]), "rigid steric throat gate failed")

    # 5. Lean 4 Prelude formal checks
    _chk(lean["imports"] == 0, f"Unexpected Lean imports: {lean['imports']}")
    _chk(not lean["forbidden_tokens"], f"Forbidden Lean tokens: {lean['forbidden_tokens']}")
    _chk(lean["theorem_count"] == 11, f"Expected 11 Lean theorems (10 main + 1 lemma), got {lean['theorem_count']}")
    _chk(tuple(lean["theorem_names"]) == EXPECTED_THEOREMS, f"Unexpected theorem names: {lean['theorem_names']}")
    _chk(bool(lean["chamber_fraction_identity"]), "Fraction winding-chamber identity failed")
    if lean["lean_available"]:
        _chk(bool(lean["compiled"]), "EmbeddingWindingSieve.lean failed Lean 4 compilation")

    if IN_REPO:
        # 6. Metadata, SEO, word budget, non-design boundary, bilingual numeric parity, and offline DOI cache checks
        _chk(ESSAY["code"] == CODE and ESSAY["slug"] == SLUG and ESSAY["plate_slug"] == PLATE_SLUG, "ESSAY keys mismatch")
        t_en, d_en, t_es, d_es = ESSAY["seo"]
        for t_str in (t_en, t_es):
            _chk(18 <= len(t_str) <= 52, f"SEO title length out of 18..52: {len(t_str)} {t_str!r}")
        for d_str in (d_en, d_es):
            _chk(110 <= len(d_str) <= 158 and d_str.endswith("."), f"SEO desc budget failed: {len(d_str)} {d_str!r}")
            _chk(not FORMULA_RE.search(d_str), f"Formula char in SEO desc: {d_str!r}")
            _chk(not CLINICAL_SEO_RE.search(d_str), f"Clinical term in SEO desc: {d_str!r}")
            last_word = re.findall(r"[\wÀ-ÿ]+", d_str)[-1].lower()
            _chk(last_word not in DANGLING_WORDS, f"Dangling end word in SEO desc: {d_str!r}")

        sec1_en = ESSAY["sections"][0]["blocks"][0]["en"]
        sec1_es = ESSAY["sections"][0]["blocks"][0]["es"]
        _chk("not a structural or manufacturing design method" in sec1_en, "Missing EN Section I non-design boundary")
        _chk("no un método de diseño estructural" in sec1_es, "Missing ES Section I non-design boundary")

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
        _chk("not a structural, mechanical, or additive-manufacturing design method" in skill_md, "Missing SKILL.md non-design boundary")
        _chk(not (ROOT / "src" / "research").exists(), "Unexpected src/research directory in informatico.ai")

    assert not failures, "; ".join(failures)

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "signed_volume_w46_mm3": self_int["signed_volume_mm3"],
        "disjoint_intersections_w46": self_int["disjoint_intersections"],
        "unmatched_rays_w46": self_int["unmatched_inward_rays"],
        "thin_wall_min_mm": thin["complete_ray_min_mm"],
        "d_over_d0_xi200": round(float(gel_hi["d_over_d0"]), 4),
        "d_over_d0_xi55": round(float(gel_lo["d_over_d0"]), 4),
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
    parser = argparse.ArgumentParser(description="Verify Cross-Scale Essay ES.13")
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
