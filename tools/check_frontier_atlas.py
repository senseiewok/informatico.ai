#!/usr/bin/env python3
"""Deterministic validator for The Frontier Atlas (data/frontier_atlas.json).

Enforces:
  - Schema shape, unique IDs, coordinate bounds (960x720), and minimum node spacing (>= 52 units)
  - Strict epistemic state enums, origin tags, representation tags, and typed edge enums (no "unlocks")
  - PROVED_MEASURED nodes require formal_proof, exact_certificate, or replicated_measurement
  - OPEN_FRONTIER / CONJECTURE_PROPOSED nodes require barrier_en, barrier_es, and >= 1 failure entry
  - Primary DOIs resolve in data/folio-citations.cache.json and href routes resolve to built EN/ES pages
  - Squeeze bounds satisfy scale_min <= floor_value <= ceiling_value <= scale_max with non-empty unit
  - Zero hype words on non-proved nodes, zero Peninsular Spanish terms, zero withdrawn refs, zero lab leakage
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DOMAINS = frozenset({"math", "physics", "bridge"})
ORIGINS = frozenset({"ai_verifier_frontier", "human_landmark", "open_quest"})
STATES = frozenset(
    {
        "PROVED_MEASURED",
        "BOUND_CONSTRUCTED",
        "SINGLE_RESULT_LEAD",
        "CONJECTURE_PROPOSED",
        "OPEN_FRONTIER",
    }
)
REPRESENTATIONS = frozenset({"R1", "R2", "R3", "R4", "R5", "R6", "P-MEAS", "P-DERIV", "P-SIM"})
WAITS_ON = frozenset({"PROOF", "THEORY", "MODEL", "EXPERIMENT", "BUILD"})
EDGE_TYPES = frozenset({"FORMALIZES", "REDUCES_TO", "BOUNDS", "TRANSFERS_METHOD"})
CHECK_TYPES = frozenset(
    {
        "formal_proof",
        "exact_certificate",
        "replicated_measurement",
        "evaluator_verified",
        "sat_checker",
        "own_script",
        "source_quote",
        "model_report",
    }
)
STRONG_CHECK_TYPES = frozenset({"formal_proof", "exact_certificate", "replicated_measurement"})

PENINSULAR_RE = re.compile(r"\b(?:ordenador(?:es)?|fichero(?:s)?|vosotros|vosotras|zumo(?:s)?|gafas)\b", re.I)
HYPE_EN_RE = re.compile(
    r"\b(?:unlocks?|unlocked|guarantees?|guaranteed|certif(?:y|ies|ied)|solves?|solved|proves?|proved|proven)\b",
    re.I,
)
NEGATED_HYPE_EN_RE = re.compile(
    r"(?<!why )(?<!\bor )\b(?:does not|do not|never|cannot|can't|not|no|zero(?:\s+\w+){0,3})\s+(?:unlock|guarantee|certify|solve|prove)\w*",
    re.I,
)
HYPE_ES_RE = re.compile(
    r"\b(?:desbloque\w*|garanti(?:z[ao]\w*|zar)|certific(?:a\w*|ar|ó)|resuelv\w*|resuelto\w*|demuestr\w*|demostrad[oa]s?)\b",
    re.I,
)
NEGATED_HYPE_ES_RE = re.compile(
    r"(?:\b(?:no(?:\s+se)?|nunca(?:\s+\w+){0,5}\s+ni|nunca|jam[aá]s|sin|carecen?\s+de)\s+(?:desbloque|garanti|certific|resuelv|resuelt|demuestr|demostrad)\w*"
    r"|\bning[uú]n[oa]?(?:\s+\w+){0,6}\s+(?:resuelv|demuestr|garanti|certific|desbloque)\w*)",
    re.I,
)
HREF_ROUTE_RE = re.compile(r"^(?!es-mx/)[a-z0-9-]+(?:/[a-z0-9-]+)*/$")
CLEAN_REL_FILE_RE = re.compile(r"^(?:skills|tools|tests|bounties|src|data)/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.[A-Za-z0-9]+$")
CLI_COMMAND_RE = re.compile(
    r"^python (?:(?P<script>(?:skills|tools|bounties)/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.py)(?: --(?:planted-defect(?:=[a-z0-9_-]+)?|offline))?"
    r"|-m unittest (?P<ut>tests\.test_[a-z0-9_]+))$"
)
REPO_PATH_RE = re.compile(r"(?<![A-Za-z0-9_./\\-])[./\\]*(?:skills|tools|tests|bounties|src|data)[/\\][A-Za-z0-9_./\\-]*")
TRAVERSAL_TOKEN_RE = re.compile(r"(?:^|[\s'\"(])\.\.(?:/|\\)")
UNITTEST_REF_RE = re.compile(r"(?<![A-Za-z0-9_.])tests\.[A-Za-z0-9_.]+")
VERIFIER_NAME_RE = re.compile(r"\bverify_[A-Za-z0-9_]+\.py\b")
TEST_FILE_NAME_RE = re.compile(r"\btest_[a-z0-9_]+\.py\b")

SQUEEZE_UNITS_ES: dict[str, str] = {
    "d=4 density Δ₄": "densidad d=4 Δ₄",
    "exponent β in exp(-c·log^β N)": "exponente β en exp(-c·log^β N)",
    "growth base c in c^n": "base de crecimiento c en c^n",
    "zero-density exponent A, uniform in σ": "exponente de densidad de ceros A, uniforme en σ",
    "zero-error capacity Θ(C₇)": "capacidad de error cero Θ(C₇)",
    "vertices for R(5, 5)": "vértices para R(5, 5)",
    "colors χ(ℝ²)": "colores χ(ℝ²)",
    "elements |A(500)|": "elementos |A(500)|",
}
LAB_LEAK_RE = re.compile(
    "senseiewok" + r"\.ai|\bour " + r"lab\b|nuestro " + r"laboratorio|nuestra " + r"misi[oó]n",
    re.I,
)
WITHDRAWN_FRAGMENTS = (
    "github.com/anthropics/theorem-riscv",
    "github.com/openai/formal-math-qrh",
    "github.com/openai/navier-stokes-formal",
    "github.com/openai/erdos-unit-distance",
    "10.1126/science.adx2026",
    "10.1098/rspa.1954.0152",
    "10.1085/jgp.202012676",
    "10.1016/j.jcf.2021.08.014",
    "10.1016/j.jcf.2021.03.013",
    "10.1016/0031-8914(64)90154-1",
    "10.1038/s41563-020-00845-y",
    "10.1146/annurev-fluid-010719-060144",
    "arxiv.org/abs/2405.10935",
    "arxiv:2405.10935",
    "arxiv.org/abs/2501.16499",
    "ethisfalse",
    "eightsquare.lean",
    "eth refutation",
    "refutación eth",
)

ELEVATION_BANDS = {
    "PROVED_MEASURED": (60, 212),
    "BOUND_CONSTRUCTED": (224, 432),
    "SINGLE_RESULT_LEAD": (224, 432),
    "CONJECTURE_PROPOSED": (444, 675),
    "OPEN_FRONTIER": (444, 675),
}


def _strip_invisible(text: str) -> str:
    return "".join(ch for ch in text if ch != "\u00ad" and unicodedata.category(ch) != "Cf")


def _has_unnegated_hype(text: str, lang: str = "en") -> str | None:
    norm = _strip_invisible(text)
    if lang == "es":
        cleaned = NEGATED_HYPE_ES_RE.sub("", norm)
        m = HYPE_ES_RE.search(cleaned)
    else:
        cleaned = NEGATED_HYPE_EN_RE.sub("", norm)
        m = HYPE_EN_RE.search(cleaned)
    return m.group(0) if m else None


def _all_strings(obj) -> list[str]:
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, list):
        out: list[str] = []
        for item in obj:
            out.extend(_all_strings(item))
        return out
    if isinstance(obj, dict):
        out = []
        for val in obj.values():
            out.extend(_all_strings(val))
        return out
    return []


def validate_atlas(data: dict, *, root: Path = ROOT, check_built_routes: bool = True) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["atlas root must be a JSON object"]

    for req_key in ("schema_version", "updated", "drawing_choices", "credits", "territories", "nodes", "edges", "quests"):
        if req_key not in data:
            errors.append(f"missing top-level key {req_key!r}")

    upd = data.get("updated")
    if not isinstance(upd, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", upd):
        errors.append(f"updated must be ISO YYYY-MM-DD string, got {upd!r}")
    else:
        try:
            dt.date.fromisoformat(upd)
        except ValueError:
            errors.append(f"updated is not a valid calendar date: {upd!r}")

    dc = data.get("drawing_choices") or {}
    if not isinstance(dc, dict) or not isinstance(dc.get("en"), str) or not dc["en"].strip() or not isinstance(dc.get("es"), str) or not dc["es"].strip():
        errors.append("drawing_choices must define non-empty 'en' and 'es'")

    cr = data.get("credits") or {}
    if not isinstance(cr, dict) or not isinstance(cr.get("en"), str) or not cr["en"].strip() or not isinstance(cr.get("es"), str) or not cr["es"].strip():
        errors.append("credits must define non-empty 'en' and 'es'")
    elif cr["en"].strip() == cr["es"].strip():
        errors.append("credits.es must be localized, not identical to credits.en")

    territories = data.get("territories")
    territory_by_id: dict[str, dict] = {}
    if not isinstance(territories, list) or len(territories) < 4:
        errors.append("territories must be a non-empty list (>= 4 regions)")
    else:
        for tidx, terr in enumerate(territories):
            if not isinstance(terr, dict):
                errors.append(f"territories[{tidx}] must be an object")
                continue
            tid = terr.get("id")
            if not isinstance(tid, str) or not tid.strip() or tid in territory_by_id:
                errors.append(f"invalid or duplicate territory id {tid!r}")
                continue
            territory_by_id[tid] = terr
            for k in ("msc_tag", "title_en", "title_es", "tone", "glyph"):
                if not isinstance(terr.get(k), str) or not terr[k].strip():
                    errors.append(f"territory {tid}: missing {k}")
            for k in ("x", "y", "w", "h"):
                v = terr.get(k)
                if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or v < 0:
                    errors.append(f"territory {tid}: invalid numeric box field {k}={v!r}")

    cache_path = root / "data" / "folio-citations.cache.json"
    if not cache_path.is_file():
        errors.append(f"missing citation cache: {cache_path}")
        cache_map: dict[str, object] = {}
    else:
        cache_map = {k.lower(): v for k, v in json.loads(cache_path.read_text(encoding="utf-8")).items()}

    nodes = data.get("nodes")
    if not isinstance(nodes, list) or len(nodes) < 12:
        errors.append("nodes must be a non-empty list (>= 12 nodes)")
        return errors

    root_resolved = root.resolve()
    known_verifiers: set[str] = set()
    for scan_dir in ("skills", "tools"):
        base_dir = root / scan_dir
        if base_dir.is_dir():
            for vp in base_dir.rglob("verify_*.py"):
                known_verifiers.add(vp.name)

    def _check_repo_refs(nid_label: str, field_label: str, text_val: str) -> None:
        if TRAVERSAL_TOKEN_RE.search(text_val) or "/../" in text_val or "\\..\\" in text_val:
            errors.append(f"{nid_label}: {field_label} contains disallowed parent-directory traversal {text_val!r}")
        for pm in REPO_PATH_RE.finditer(text_val):
            rel_tok = pm.group(0).rstrip(".,;:)")
            if ".." in Path(rel_tok).parts or not CLEAN_REL_FILE_RE.fullmatch(rel_tok):
                errors.append(f"{nid_label}: {field_label} contains malformed repo path {rel_tok!r}")
                continue
            cand = (root / rel_tok).resolve()
            if not cand.is_relative_to(root_resolved) or not cand.is_file():
                errors.append(f"{nid_label}: {field_label} references missing repo file {rel_tok!r}")
        for um in UNITTEST_REF_RE.finditer(text_val):
            mod_tok = um.group(0).rstrip(".,;:)")
            if mod_tok.endswith(".py"):
                continue
            parts = mod_tok.split(".")
            if len(parts) != 2 or not re.fullmatch(r"test_[a-z0-9_]+", parts[1]):
                errors.append(f"{nid_label}: {field_label} must reference a 2-part tests.test_<module> target, got {mod_tok!r}")
                continue
            mod_rel = f"tests/{parts[1]}.py"
            cand = (root / mod_rel).resolve()
            if not cand.is_relative_to(root_resolved) or not cand.is_file():
                errors.append(f"{nid_label}: {field_label} references missing test module {mod_rel!r}")
        for vm in VERIFIER_NAME_RE.finditer(text_val):
            vname = vm.group(0)
            if vname not in known_verifiers:
                errors.append(f"{nid_label}: {field_label} references unknown verifier script {vname!r}")
        for tm in TEST_FILE_NAME_RE.finditer(text_val):
            tname = tm.group(0)
            if not (root / "tests" / tname).is_file():
                errors.append(f"{nid_label}: {field_label} references missing test file tests/{tname}")

    node_by_id: dict[str, dict] = {}
    coords: list[tuple[str, float, float, str, str, str]] = []
    tcoords: list[tuple[str, str, float, float, str, str, str]] = []
    qcoords: list[tuple[str, float, float, str, str, str]] = []

    for idx, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"nodes[{idx}] must be an object")
            continue
        nid = node.get("id")
        if not isinstance(nid, str) or not nid.strip():
            errors.append(f"nodes[{idx}] missing string id")
            continue
        if nid in node_by_id:
            errors.append(f"duplicate node id {nid!r}")
            continue
        node_by_id[nid] = node

        code = node.get("code")
        if not isinstance(code, str) or not code.strip():
            errors.append(f"{nid}: missing non-empty string code")

        domain = node.get("domain")
        if not isinstance(domain, str) or domain not in DOMAINS:
            errors.append(f"{nid}: invalid domain {domain!r}")
        origin = node.get("origin")
        if not isinstance(origin, str) or origin not in ORIGINS:
            errors.append(f"{nid}: invalid origin {origin!r}")
        state = node.get("epistemic_state")
        if not isinstance(state, str) or state not in STATES:
            errors.append(f"{nid}: invalid epistemic_state {state!r}")

        # One main answer to "what is this waiting on"; settled entries and the site-policy entry ("about") carry an explicit null.
        waits = node.get("waits_on", "missing")
        if state == "PROVED_MEASURED" or nid == "about":
            if waits is not None:
                errors.append(f"{nid}: waits_on must be null for a settled entry or the site-policy entry, got {waits!r}")
        elif not isinstance(waits, str) or waits not in WAITS_ON:
            errors.append(f"{nid}: waits_on must be one of {sorted(WAITS_ON)}, got {waits!r}")
        elif not str(node.get("barrier_en") or "").strip() or not str(node.get("barrier_es") or "").strip():
            errors.append(f"{nid}: waits_on needs a barrier sentence in both languages")

        reps = node.get("representations")
        if not isinstance(reps, list) or not reps or any(not isinstance(r, str) or r not in REPRESENTATIONS for r in reps):
            errors.append(f"{nid}: representations must be a non-empty subset of {sorted(REPRESENTATIONS)}")

        x, y = node.get("x"), node.get("y")
        if (
            isinstance(x, bool)
            or isinstance(y, bool)
            or not isinstance(x, (int, float))
            or not isinstance(y, (int, float))
            or not (math.isfinite(float(x)) and math.isfinite(float(y)))
            or not (55 <= x <= 905 and 60 <= y <= 675)
        ):
            errors.append(f"{nid}: coordinates ({x!r}, {y!r}) outside safe viewBox [55..905, 60..675]")
        else:
            if isinstance(state, str) and state in ELEVATION_BANDS:
                ymin, ymax = ELEVATION_BANDS[state]
                if not (ymin <= y <= ymax):
                    errors.append(f"{nid}: y={y} outside {state} elevation band [{ymin}..{ymax}]")
            coords.append((nid, float(x), float(y), str(code or ""), str(node.get("short_en") if isinstance(node.get("short_en"), str) else ""), str(node.get("short_es") if isinstance(node.get("short_es"), str) else "")))

        terr_id = node.get("territory")
        tx, ty = node.get("tx"), node.get("ty")
        if not isinstance(terr_id, str) or terr_id not in territory_by_id:
            errors.append(f"{nid}: unknown territory {terr_id!r}")
        elif (
            isinstance(tx, bool)
            or isinstance(ty, bool)
            or not isinstance(tx, (int, float))
            or not isinstance(ty, (int, float))
            or not (math.isfinite(float(tx)) and math.isfinite(float(ty)))
        ):
            errors.append(f"{nid}: invalid territory coordinates ({tx!r}, {ty!r})")
        else:
            tcoords.append((nid, terr_id, float(tx), float(ty), str(code or ""), str(node.get("short_en") if isinstance(node.get("short_en"), str) else ""), str(node.get("short_es") if isinstance(node.get("short_es"), str) else "")))

        qx, qy = node.get("qx"), node.get("qy")
        if (
            isinstance(qx, bool)
            or isinstance(qy, bool)
            or not isinstance(qx, (int, float))
            or not isinstance(qy, (int, float))
            or not (math.isfinite(float(qx)) and math.isfinite(float(qy)))
            or not (46 <= qx <= 938 and 76 <= qy <= 686)
        ):
            errors.append(f"{nid}: quadrant coordinates ({qx!r}, {qy!r}) outside safe viewBox [46..938, 76..686]")
        else:
            qcoords.append((nid, float(qx), float(qy), str(code or ""), str(node.get("short_en") if isinstance(node.get("short_en"), str) else ""), str(node.get("short_es") if isinstance(node.get("short_es"), str) else "")))

        for base_field in ("title", "short", "summary"):
            raw_en = node.get(f"{base_field}_en")
            raw_es = node.get(f"{base_field}_es")
            en_val = raw_en.strip() if isinstance(raw_en, str) else ""
            es_val = raw_es.strip() if isinstance(raw_es, str) else ""
            if not en_val:
                errors.append(f"{nid}: missing {base_field}_en")
            if not es_val:
                errors.append(f"{nid}: missing {base_field}_es")
            if base_field in ("title", "summary") and en_val and en_val == es_val:
                errors.append(f"{nid}: {base_field}_es must be localized, not identical to {base_field}_en")

        if state != "PROVED_MEASURED":
            for lang_tag, txt_field in (
                ("en", "title_en"), ("en", "short_en"), ("en", "summary_en"), ("en", "barrier_en"),
                ("es", "title_es"), ("es", "short_es"), ("es", "summary_es"), ("es", "barrier_es"),
            ):
                val = node.get(txt_field)
                if isinstance(val, str):
                    hit = _has_unnegated_hype(val, lang=lang_tag)
                    if hit:
                        errors.append(f"{nid}: disallowed verdict/hype word {hit!r} in non-proved {txt_field}")

        href = node.get("href") or ""
        if not isinstance(href, str) or not HREF_ROUTE_RE.fullmatch(href):
            errors.append(f"{nid}: invalid relative route href {href!r}")
        elif check_built_routes:
            src_root = (root / "src").resolve()
            es_root = (root / "src" / "es-mx").resolve()
            en_page = (root / "src" / href.strip("/") / "index.html").resolve()
            es_page = (root / "src" / "es-mx" / href.strip("/") / "index.html").resolve()
            if not en_page.is_relative_to(src_root) or not en_page.is_file():
                errors.append(f"{nid}: href target missing {href.strip('/')}/index.html")
            if not es_page.is_relative_to(es_root) or not es_page.is_file():
                errors.append(f"{nid}: href Spanish target missing es-mx/{href.strip('/')}/index.html")

        doi = node.get("primary_doi")
        if doi is not None:
            if not isinstance(doi, str):
                errors.append(f"{nid}: primary_doi {doi!r} must be a string")
            else:
                doi_key = f"doi:{doi.lower()}"
                rec = cache_map.get(doi_key)
                sc_rec = cache_map.get(f"scite:{doi.lower()}")
                if not isinstance(rec, dict) or rec.get("found") is not True:
                    errors.append(f"{nid}: primary_doi {doi!r} not confirmed in data/folio-citations.cache.json (found != true)")
                if isinstance(sc_rec, dict) and sc_rec.get("retracted"):
                    errors.append(f"{nid}: primary_doi {doi!r} is flagged retracted in citation cache")
        else:
            src_ref = node.get("source_ref")
            if not isinstance(src_ref, str) or not src_ref.strip():
                errors.append(f"{nid}: non-empty source_ref required when primary_doi is null")

        checks = node.get("checks")
        if not isinstance(checks, list) or not checks:
            errors.append(f"{nid}: checks must be a non-empty list")
        else:
            for cidx, c in enumerate(checks):
                if not isinstance(c, dict) or not isinstance(c.get("type"), str) or c.get("type") not in CHECK_TYPES or not isinstance(c.get("ref"), str) or not c.get("ref", "").strip():
                    errors.append(f"{nid}: invalid check entry {c!r}")
                else:
                    cref = c["ref"].strip()
                    if c["type"] in ("own_script", "sat_checker") and not CLEAN_REL_FILE_RE.fullmatch(cref):
                        errors.append(f"{nid}: checks[{cidx}].ref for {c['type']} must be a clean relative repo file path, got {cref!r}")
                    _check_repo_refs(nid, f"checks[{cidx}].ref", cref)
            if state == "PROVED_MEASURED" and not any(isinstance(c, dict) and isinstance(c.get("type"), str) and c.get("type") in STRONG_CHECK_TYPES for c in checks):
                errors.append(f"{nid}: PROVED_MEASURED requires a formal_proof, exact_certificate, or replicated_measurement check")

        vg = node.get("verifier_gap")
        if not isinstance(vg, dict):
            errors.append(f"{nid}: missing verifier_gap object")
        else:
            for k in ("search_signal", "checker_coverage"):
                v = vg.get(k)
                if isinstance(v, bool) or not isinstance(v, int) or not (0 <= v <= 100):
                    errors.append(f"{nid}: verifier_gap.{k} must be int 0..100")
            if not isinstance(vg.get("note_en"), str) or not vg.get("note_en", "").strip() or not isinstance(vg.get("note_es"), str) or not vg.get("note_es", "").strip():
                errors.append(f"{nid}: verifier_gap needs note_en and note_es")
            elif state != "PROVED_MEASURED":
                for lang_tag, key in (("en", "note_en"), ("es", "note_es")):
                    hit = _has_unnegated_hype(vg.get(key, ""), lang=lang_tag)
                    if hit:
                        errors.append(f"{nid}: disallowed verdict/hype word {hit!r} in verifier_gap.{key}")

        sq = node.get("squeeze")
        if sq is not None:
            if not isinstance(sq, dict):
                errors.append(f"{nid}: squeeze must be object or null")
            else:
                try:
                    raw_vals = [sq["scale_min"], sq["floor_value"], sq["ceiling_value"], sq["scale_max"]]
                    if any(isinstance(val, bool) or not isinstance(val, (int, float)) for val in raw_vals):
                        raise TypeError("squeeze numeric fields must be int or float")
                    smin, fl, ce, smax = (float(val) for val in raw_vals)
                    if not all(math.isfinite(val) for val in (smin, fl, ce, smax)):
                        raise ValueError("non-finite float")
                    if not (smin <= fl <= ce <= smax) or smin == smax:
                        errors.append(f"{nid}: squeeze monotonicity violated ({smin} <= {fl} <= {ce} <= {smax})")
                    elif state != "PROVED_MEASURED" and fl == ce:
                        errors.append(f"{nid}: non-proved squeeze cannot collapse floor == ceiling ({fl})")
                except (KeyError, TypeError, ValueError):
                    errors.append(f"{nid}: squeeze numeric fields invalid")
                if not isinstance(sq.get("closed"), bool):
                    errors.append(f"{nid}: squeeze requires boolean closed field")
                elif state != "PROVED_MEASURED" and sq.get("closed") is True:
                    errors.append(f"{nid}: non-proved node cannot set squeeze.closed=true")
                if not isinstance(sq.get("unit"), str) or not sq.get("unit", "").strip():
                    errors.append(f"{nid}: squeeze requires non-empty unit")
                elif sq["unit"] not in SQUEEZE_UNITS_ES:
                    errors.append(f"{nid}: squeeze.unit {sq['unit']!r} missing Spanish entry in SQUEEZE_UNITS_ES")
                for key in ("floor_label_en", "floor_label_es", "ceiling_label_en", "ceiling_label_es", "note_en", "note_es"):
                    if not isinstance(sq.get(key), str) or not sq.get(key, "").strip():
                        errors.append(f"{nid}: squeeze missing {key}")
                if state != "PROVED_MEASURED":
                    for lang_tag, key in (("en", "note_en"), ("es", "note_es")):
                        if isinstance(sq.get(key), str):
                            hit = _has_unnegated_hype(sq[key], lang=lang_tag)
                            if hit:
                                errors.append(f"{nid}: disallowed verdict/hype word {hit!r} in squeeze.{key}")

        bp = node.get("boundary_poke")
        if not isinstance(bp, dict):
            errors.append(f"{nid}: missing boundary_poke")
        else:
            for key in ("title_en", "title_es", "shallow_claim_en", "shallow_claim_es", "defect_kind", "verifier_catches_en", "verifier_catches_es", "cli_command"):
                if not isinstance(bp.get(key), str) or not bp.get(key, "").strip():
                    errors.append(f"{nid}: boundary_poke missing {key}")
            for ref_key in ("cli_command", "verifier_catches_en", "verifier_catches_es"):
                if isinstance(bp.get(ref_key), str) and bp[ref_key].strip():
                    if ref_key == "cli_command" and not CLI_COMMAND_RE.fullmatch(bp[ref_key].strip()):
                        errors.append(f"{nid}: boundary_poke.cli_command violates allowlist grammar: {bp[ref_key]!r}")
                    _check_repo_refs(nid, f"boundary_poke.{ref_key}", bp[ref_key].strip())

        failures = node.get("failures")
        if not isinstance(failures, list):
            errors.append(f"{nid}: failures must be a list")
        else:
            bar_en = node.get("barrier_en")
            bar_es = node.get("barrier_es")
            if state in ("OPEN_FRONTIER", "CONJECTURE_PROPOSED"):
                if not isinstance(bar_en, str) or not bar_en.strip() or not isinstance(bar_es, str) or not bar_es.strip():
                    errors.append(f"{nid}: {state} requires non-empty barrier_en and barrier_es")
                elif bar_en.strip() == bar_es.strip():
                    errors.append(f"{nid}: barrier_es must be localized, not identical to barrier_en")
                if len(failures) < 1:
                    errors.append(f"{nid}: {state} requires at least one entry in failures")
            for fidx, fail in enumerate(failures):
                if not isinstance(fail, dict) or any(not isinstance(fail.get(k), str) or not fail.get(k, "").strip() for k in ("label_en", "label_es", "detail_en", "detail_es")):
                    errors.append(f"{nid}: failures[{fidx}] incomplete")
                elif state != "PROVED_MEASURED":
                    for lang_tag, key in (("en", "detail_en"), ("es", "detail_es")):
                        hit = _has_unnegated_hype(fail[key], lang=lang_tag)
                        if hit:
                            errors.append(f"{nid}: disallowed verdict/hype word {hit!r} in failures[{fidx}].{key}")

    for i in range(len(coords)):
        id_a, ax, ay, code_a, en_a, es_a = coords[i]
        for lang_tag, short_a in (("en", en_a), ("es", es_a)):
            wa = max(76.0, len(f"{code_a} · {short_a}") * 7.2 + 12.0)
            ax0, ax1 = ax - wa / 2.0, ax + wa / 2.0
            if ax0 < 18.0 or ax1 > 942.0:
                errors.append(f"label clip ({lang_tag}): {id_a} pill [{ax0:.1f}..{ax1:.1f}] outside [18..942]")
        for j in range(i + 1, len(coords)):
            id_b, bx, by, code_b, en_b, es_b = coords[j]
            dist = math.hypot(ax - bx, ay - by)
            if dist < 52.0:
                errors.append(f"node overlap risk: {id_a} and {id_b} are {dist:.1f} units apart (< 52)")
            for lang_tag, sa, sb in (("en", en_a, en_b), ("es", es_a, es_b)):
                wa = max(76.0, len(f"{code_a} · {sa}") * 7.2 + 12.0)
                wb = max(76.0, len(f"{code_b} · {sb}") * 7.2 + 12.0)
                ax0, ax1, ay0, ay1 = ax - wa / 2.0, ax + wa / 2.0, ay + 14.0, ay + 35.0
                bx0, bx1, by0, by1 = bx - wb / 2.0, bx + wb / 2.0, by + 14.0, by + 35.0
                if ax0 < bx1 + 4.0 and ax1 + 4.0 > bx0 and ay0 < by1 + 2.0 and ay1 + 2.0 > by0:
                    errors.append(f"label overlap ({lang_tag}): {id_a} and {id_b} pills collide")

    for i in range(len(tcoords)):
        id_a, ta, ax, ay, code_a, en_a, es_a = tcoords[i]
        tb = territory_by_id[ta]
        bx0, by0, bw, bh = float(tb["x"]), float(tb["y"]), float(tb["w"]), float(tb["h"])
        for lang_tag, short_a in (("en", en_a), ("es", es_a)):
            wa = max(76.0, len(f"{code_a} · {short_a}") * 7.2 + 12.0)
            ax0, ax1, ay1 = ax - wa / 2.0, ax + wa / 2.0, ay + 35.0
            if ax0 < bx0 + 4.0 or ax1 > bx0 + bw - 4.0 or ay < by0 + 68.0 or ay1 > by0 + bh - 6.0:
                errors.append(f"territory clip ({lang_tag}): {id_a} pill outside territory {ta}")
        for j in range(i + 1, len(tcoords)):
            id_b, _, bx, by, code_b, en_b, es_b = tcoords[j]
            dist = math.hypot(ax - bx, ay - by)
            if dist < 72.0:
                errors.append(f"territory overlap risk: {id_a} and {id_b} are {dist:.1f} units apart (< 72)")
            for lang_tag, sa, sb in (("en", en_a, en_b), ("es", es_a, es_b)):
                wa = max(76.0, len(f"{code_a} · {sa}") * 7.2 + 12.0)
                wb = max(76.0, len(f"{code_b} · {sb}") * 7.2 + 12.0)
                ax0, ax1, ay0, ay1 = ax - wa / 2.0, ax + wa / 2.0, ay + 14.0, ay + 35.0
                bx0p, bx1p, by0p, by1p = bx - wb / 2.0, bx + wb / 2.0, by + 14.0, by + 35.0
                if ax0 < bx1p + 4.0 and ax1 + 4.0 > bx0p and ay0 < by1p + 2.0 and ay1 + 2.0 > by0p:
                    errors.append(f"territory label overlap ({lang_tag}): {id_a} and {id_b} pills collide")

    for i in range(len(qcoords)):
        id_a, ax, ay, code_a, en_a, es_a = qcoords[i]
        for lang_tag, short_a in (("en", en_a), ("es", es_a)):
            wa = max(76.0, len(f"{code_a} · {short_a}") * 7.2 + 12.0)
            ax0, ax1 = ax - wa / 2.0, ax + wa / 2.0
            if ax0 < 46.0 or ax1 > 938.0 or ay + 35.0 > 686.0:
                errors.append(f"quadrant clip ({lang_tag}): {id_a} pill outside [46..938, 76..686]")
        for j in range(i + 1, len(qcoords)):
            id_b, bx, by, code_b, en_b, es_b = qcoords[j]
            dist = math.hypot(ax - bx, ay - by)
            if dist < 72.0:
                errors.append(f"quadrant overlap risk: {id_a} and {id_b} are {dist:.1f} units apart (< 72)")
            for lang_tag, sa, sb in (("en", en_a, en_b), ("es", es_a, es_b)):
                wa = max(76.0, len(f"{code_a} · {sa}") * 7.2 + 12.0)
                wb = max(76.0, len(f"{code_b} · {sb}") * 7.2 + 12.0)
                ax0, ax1, ay0, ay1 = ax - wa / 2.0, ax + wa / 2.0, ay + 14.0, ay + 35.0
                bx0p, bx1p, by0p, by1p = bx - wb / 2.0, bx + wb / 2.0, by + 14.0, by + 35.0
                if ax0 < bx1p + 4.0 and ax1 + 4.0 > bx0p and ay0 < by1p + 2.0 and ay1 + 2.0 > by0p:
                    errors.append(f"quadrant label overlap ({lang_tag}): {id_a} and {id_b} pills collide")

    edges = data.get("edges")
    edge_ids: set[str] = set()
    edge_by_id: dict[str, dict] = {}
    if not isinstance(edges, list) or not edges:
        errors.append("edges must be a non-empty list")
    else:
        for eidx, edge in enumerate(edges):
            if not isinstance(edge, dict):
                errors.append(f"edges[{eidx}] must be an object")
                continue
            eid = edge.get("id")
            if not isinstance(eid, str) or not eid.strip() or eid in edge_ids:
                errors.append(f"invalid or duplicate edge id {eid!r}")
                continue
            edge_ids.add(eid)
            edge_by_id[eid] = edge
            etype = edge.get("edge_type")
            if not isinstance(etype, str) or etype not in EDGE_TYPES:
                errors.append(f"edge {eid}: invalid edge_type {etype!r}")
            efrom, eto = edge.get("from"), edge.get("to")
            if not isinstance(efrom, str) or not isinstance(eto, str) or efrom not in node_by_id or eto not in node_by_id:
                errors.append(f"edge {eid}: unknown endpoint {efrom!r} -> {eto!r}")
            elif efrom == eto:
                errors.append(f"edge {eid}: self-loop not allowed")
            for k in ("note_en", "note_es", "citation_ref"):
                val = edge.get(k)
                if not isinstance(val, str) or not val.strip():
                    errors.append(f"edge {eid}: missing {k}")
            if isinstance(edge.get("note_en"), str) and isinstance(edge.get("note_es"), str) and edge["note_en"].strip() == edge["note_es"].strip():
                errors.append(f"edge {eid}: note_es must be localized, not identical to note_en")
            for lang_tag, key in (("en", "note_en"), ("es", "note_es")):
                if isinstance(edge.get(key), str):
                    hit = _has_unnegated_hype(edge[key], lang=lang_tag)
                    if hit:
                        errors.append(f"edge {eid}: disallowed hype word {hit!r} in {key}")

    quests = data.get("quests")
    quest_ids: set[str] = set()
    if not isinstance(quests, list) or len(quests) < 1:
        errors.append("quests must be a non-empty list")
    else:
        for qidx, q in enumerate(quests):
            if not isinstance(q, dict):
                errors.append(f"quests[{qidx}] must be an object")
                continue
            qid = q.get("id")
            if not isinstance(qid, str) or not qid.strip() or qid in quest_ids:
                errors.append(f"invalid or duplicate quest id {qid!r}")
                continue
            quest_ids.add(qid)
            for k in ("title_en", "title_es", "summary_en", "summary_es"):
                if not isinstance(q.get(k), str) or not q.get(k, "").strip():
                    errors.append(f"quest {qid}: missing {k}")
            for base_k in ("title", "summary"):
                if isinstance(q.get(f"{base_k}_en"), str) and isinstance(q.get(f"{base_k}_es"), str) and q[f"{base_k}_en"].strip() == q[f"{base_k}_es"].strip():
                    errors.append(f"quest {qid}: {base_k}_es must be localized")
            for lang_tag, key in (("en", "summary_en"), ("es", "summary_es")):
                if isinstance(q.get(key), str):
                    hit = _has_unnegated_hype(q[key], lang=lang_tag)
                    if hit:
                        errors.append(f"quest {qid}: disallowed hype word {hit!r} in {key}")
            q_nodes = q.get("node_ids")
            q_node_set: set[str] = set()
            if not isinstance(q_nodes, list) or not q_nodes:
                errors.append(f"quest {qid}: node_ids must be a non-empty list")
            else:
                for nid in q_nodes:
                    if not isinstance(nid, str) or nid not in node_by_id:
                        errors.append(f"quest {qid}: unknown node_id {nid!r}")
                    else:
                        q_node_set.add(nid)
            q_edges = q.get("edge_ids")
            if not isinstance(q_edges, list):
                errors.append(f"quest {qid}: edge_ids must be a list")
            else:
                for eid in q_edges:
                    if not isinstance(eid, str) or eid not in edge_ids:
                        errors.append(f"quest {qid}: unknown edge_id {eid!r}")
                    else:
                        edge_obj = edge_by_id[eid]
                        ef, et = edge_obj.get("from"), edge_obj.get("to")
                        if not isinstance(ef, str) or not isinstance(et, str) or ef not in q_node_set or et not in q_node_set:
                            errors.append(f"quest {qid}: edge {eid} endpoint outside quest node_ids")

    for s in _all_strings(data):
        norm = _strip_invisible(s)
        low = norm.lower()
        if PENINSULAR_RE.search(norm):
            errors.append(f"Peninsular Spanish term disallowed: {s[:80]!r}")
        if LAB_LEAK_RE.search(norm):
            errors.append(f"Self-referential lab leakage disallowed: {s[:80]!r}")
        for frag in WITHDRAWN_FRAGMENTS:
            if frag in low:
                errors.append(f"Withdrawn reference {frag!r} disallowed: {s[:80]!r}")

    return errors


def check_parity(root: Path = ROOT) -> list[str]:
    src_json = root / "data" / "frontier_atlas.json"
    pub_json = root / "src" / "data" / "frontier_atlas.json"
    if not src_json.is_file():
        return [f"missing {src_json}"]
    if not pub_json.is_file():
        return [f"missing published copy {pub_json}"]
    h1 = hashlib.sha256(src_json.read_bytes()).hexdigest()
    h2 = hashlib.sha256(pub_json.read_bytes()).hexdigest()
    if h1 != h2:
        return [f"SHA-256 mismatch between data/frontier_atlas.json ({h1[:12]}) and src/data/frontier_atlas.json ({h2[:12]})"]
    updated_val = json.loads(src_json.read_text(encoding="utf-8")).get("updated", "")
    errors: list[str] = []
    css_p = root / "src" / "frontier-atlas.css"
    mjs_p = root / "src" / "modules" / "frontier-atlas.mjs"
    css_v = hashlib.sha256(css_p.read_bytes()).hexdigest()[:8] if css_p.is_file() else ""
    mjs_v = hashlib.sha256(mjs_p.read_bytes()).hexdigest()[:8] if mjs_p.is_file() else ""
    if mjs_p.is_file():
        mjs_txt = mjs_p.read_text(encoding="utf-8")
        m_sq = re.search(r"\bes\s*:\s*\{.*?squeezeUnits\s*:\s*\{([^}]*)\}", mjs_txt, re.S)
        if not m_sq:
            errors.append("src/modules/frontier-atlas.mjs missing I18N.es.squeezeUnits map")
        else:
            js_pairs: dict[str, str] = {}
            bad_js_line = False
            for raw_line in m_sq.group(1).splitlines():
                line = raw_line.strip()
                if not line:
                    continue
                lm = re.fullmatch(r'"([^"]+)"\s*:\s*"([^"]+)"\s*,?', line)
                if not lm:
                    errors.append(f"unparseable line in frontier-atlas.mjs I18N.es.squeezeUnits: {line!r}")
                    bad_js_line = True
                    break
                js_pairs[lm.group(1)] = lm.group(2)
            if not bad_js_line and js_pairs != SQUEEZE_UNITS_ES:
                errors.append("SQUEEZE_UNITS_ES out of sync with I18N.es.squeezeUnits in frontier-atlas.mjs")
    for rel in ("src/atlas/index.html", "src/es-mx/atlas/index.html"):
        hp = root / rel
        if not hp.is_file():
            errors.append(f"missing built atlas page {rel}")
            continue
        html = hp.read_text(encoding="utf-8")
        if f'data-sha256="{h1}"' not in html:
            errors.append(f"stale data-sha256 in {rel}")
        if isinstance(updated_val, str) and updated_val and f'"dateModified": "{updated_val}"' not in html:
            errors.append(f"stale dateModified in {rel} (expected {updated_val})")
        if css_v and f"frontier-atlas.css?v={css_v}" not in html:
            errors.append(f"stale frontier-atlas.css version in {rel}")
        if mjs_v and f"frontier-atlas.mjs?v={mjs_v}" not in html:
            errors.append(f"stale frontier-atlas.mjs version in {rel}")
    return errors


def main() -> int:
    data_path = ROOT / "data" / "frontier_atlas.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    errors = validate_atlas(data, root=ROOT, check_built_routes=True)
    errors.extend(check_parity(ROOT))
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(
        f"PASS: frontier_atlas.json valid ({len(data['nodes'])} nodes, {len(data['edges'])} edges, {len(data['quests'])} quests, 0 findings)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
