#!/usr/bin/env python3
"""Tests for The Frontier Atlas (/atlas/ and /es-mx/atlas/), its validator, ESM logic, and browser UI."""
from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover
    sync_playwright = None

from tests.test_a11y_axe import _load_csp_header, find_chrome
from tests.test_film_facade_browser import serve_with_headers

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DATA_JSON = ROOT / "data" / "frontier_atlas.json"
PUB_JSON = SRC / "data" / "frontier_atlas.json"
MODULE_JS = SRC / "modules" / "frontier-atlas.mjs"
VERIFIER_PY = ROOT / "skills" / "atlas" / "frontier" / "verify_atlas_frontier.py"

sys.path.insert(0, str(ROOT / "tools"))
from check_frontier_atlas import check_parity, validate_atlas  # noqa: E402


class FrontierAtlasValidatorTests(unittest.TestCase):
    def test_clean_atlas_and_parity_pass(self) -> None:
        data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
        self.assertEqual(validate_atlas(data, root=ROOT, check_built_routes=True), [])
        self.assertEqual(check_parity(ROOT), [])

    def test_five_planted_defects_are_caught(self) -> None:
        base = json.loads(DATA_JSON.read_text(encoding="utf-8"))

        # 1. FunSearch mislabeled PROVED_MEASURED with model_report only
        d1 = copy.deepcopy(base)
        for n in d1["nodes"]:
            if n["id"] == "m03":
                n["epistemic_state"] = "PROVED_MEASURED"
                n["checks"] = [{"type": "model_report", "ref": "model-only"}]
        self.assertTrue(any("PROVED_MEASURED" in e for e in validate_atlas(d1, root=ROOT, check_built_routes=False)))

        # 2. Untyped "unlocks" edge
        d2 = copy.deepcopy(base)
        d2["edges"][0]["edge_type"] = "unlocks"
        self.assertTrue(any("edge_type" in e for e in validate_atlas(d2, root=ROOT, check_built_routes=False)))

        # 3. Missing failures on OPEN_FRONTIER
        d3 = copy.deepcopy(base)
        for n in d3["nodes"]:
            if n["id"] == "m13":
                n["failures"] = []
        self.assertTrue(any("failures" in e for e in validate_atlas(d3, root=ROOT, check_built_routes=False)))

        # 4. Unknown DOI not in citation cache
        d4 = copy.deepcopy(base)
        d4["nodes"][0]["primary_doi"] = "10.9999/not-in-cache-defect"
        self.assertTrue(any("primary_doi" in e for e in validate_atlas(d4, root=ROOT, check_built_routes=False)))

        # 5. Inverted squeeze floor > ceiling
        d5 = copy.deepcopy(base)
        for n in d5["nodes"]:
            if n.get("squeeze"):
                n["squeeze"]["floor_value"], n["squeeze"]["ceiling_value"] = 999, 1
                break
        self.assertTrue(any("squeeze" in e for e in validate_atlas(d5, root=ROOT, check_built_routes=False)))

    def test_waits_on_is_required_for_open_entries_and_null_for_settled_ones(self) -> None:
        base = json.loads(DATA_JSON.read_text(encoding="utf-8"))
        for nid, value in (("t05", None), ("t05", "LUCK"), ("m01", "PROOF"), ("about", "BUILD")):
            d = copy.deepcopy(base)
            next(n for n in d["nodes"] if n["id"] == nid)["waits_on"] = value
            self.assertTrue(any("waits_on" in e for e in validate_atlas(d, root=ROOT, check_built_routes=False)), (nid, value))
        gone = copy.deepcopy(base)
        del gone["nodes"][0]["waits_on"]
        self.assertTrue(any("waits_on" in e for e in validate_atlas(gone, root=ROOT, check_built_routes=False)))

    def test_loop1_hardened_validation_guards(self) -> None:
        base = json.loads(DATA_JSON.read_text(encoding="utf-8"))

        # Untrusted/malformed hrefs must fail even when check_built_routes=False
        for bad_href in ("javascript:alert(1)/", "HTTPS://evil.example/", "../../etc/passwd/", 'math/m01/" onclick="x/'):
            d = copy.deepcopy(base)
            d["nodes"][0]["href"] = bad_href
            self.assertTrue(any("href" in e for e in validate_atlas(d, root=ROOT, check_built_routes=False)), bad_href)

        # Boolean in verifier_gap or inf in squeeze must fail
        d_bool = copy.deepcopy(base)
        d_bool["nodes"][0]["verifier_gap"]["search_signal"] = True
        self.assertTrue(any("verifier_gap" in e for e in validate_atlas(d_bool, root=ROOT, check_built_routes=False)))

        d_inf = copy.deepcopy(base)
        for n in d_inf["nodes"]:
            if n.get("squeeze"):
                n["squeeze"]["scale_max"] = float("inf")
                break
        self.assertTrue(any("squeeze" in e for e in validate_atlas(d_inf, root=ROOT, check_built_routes=False)))

        # Missing code or missing source_ref when primary_doi is None
        d_code = copy.deepcopy(base)
        del d_code["nodes"][0]["code"]
        self.assertTrue(any("code" in e for e in validate_atlas(d_code, root=ROOT, check_built_routes=False)))

        d_src = copy.deepcopy(base)
        d_src["nodes"][0]["primary_doi"] = None
        d_src["nodes"][0]["source_ref"] = ""
        self.assertTrue(any("source_ref" in e for e in validate_atlas(d_src, root=ROOT, check_built_routes=False)))

        # Malformed list items must produce validation errors rather than crashing
        d_bad_types = copy.deepcopy(base)
        d_bad_types["nodes"][0]["checks"] = ["not-a-dict"]
        d_bad_types["quests"][0] = "not-a-dict"
        errs = validate_atlas(d_bad_types, root=ROOT, check_built_routes=False)
        self.assertTrue(any("check entry" in e for e in errs))
        self.assertTrue(any("quests[0]" in e for e in errs))

        # Regex bypasses: Nano solves (word ending in no) and Our lab's
        d_regex = copy.deepcopy(base)
        d_regex["nodes"][2]["epistemic_state"] = "OPEN_FRONTIER"
        d_regex["nodes"][2]["summary_en"] = "Nano solves every hard barrier trivially."
        d_regex["nodes"][2]["barrier_en"] = "Blocked by our " + "lab's gap."
        errs_r = validate_atlas(d_regex, root=ROOT, check_built_routes=False)
        self.assertTrue(any("hype" in e for e in errs_r), errs_r)
        self.assertTrue(any("leakage" in e for e in errs_r), errs_r)

    def test_loop2_bypass_guards(self) -> None:
        base = json.loads(DATA_JSON.read_text(encoding="utf-8"))

        # 2A-1: found=false DOI in citation cache must fail
        d_doi = copy.deepcopy(base)
        d_doi["nodes"][0]["primary_doi"] = "10.1146/annurev-fluid-010719-060144"
        errs = validate_atlas(d_doi, root=ROOT, check_built_routes=False)
        self.assertTrue(any("found != true" in e or "Withdrawn" in e for e in errs), errs)

        # 2A-2: zero-width smuggling, "Why not prove", inflections, Spanish hype
        d_hype = copy.deepcopy(base)
        for n in d_hype["nodes"]:
            if n["epistemic_state"] != "PROVED_MEASURED":
                n["summary_en"] = "This sol\u200bves every conjecture and guarantees optimality."
                n["summary_es"] = "Esta conjetura demuestra y resuelve todo."
                break
        errs_h = validate_atlas(d_hype, root=ROOT, check_built_routes=False)
        self.assertTrue(any("summary_en" in e for e in errs_h), errs_h)
        self.assertTrue(any("summary_es" in e for e in errs_h), errs_h)

        d_why = copy.deepcopy(base)
        for n in d_why["nodes"]:
            if n["epistemic_state"] != "PROVED_MEASURED":
                n["summary_en"] = "Why not prove Riemann today?"
                break
        self.assertTrue(any("summary_en" in e for e in validate_atlas(d_why, root=ROOT, check_built_routes=False)))

        # 2A-3 + 2A-5: squeeze.closed=true on open frontier, outside quest edge, wrong y-band, es-mx href
        d_inv = copy.deepcopy(base)
        for n in d_inv["nodes"]:
            if n["id"] == "m13":
                n["squeeze"]["closed"] = True
                n["y"] = 80
                n["href"] = "es-mx/math/m13/"
        d_inv["quests"][0]["edge_ids"] = list(d_inv["quests"][0]["edge_ids"]) + ["e1"]
        errs_i = validate_atlas(d_inv, root=ROOT, check_built_routes=False)
        self.assertTrue(any("closed=true" in e for e in errs_i), errs_i)
        self.assertTrue(any("elevation band" in e for e in errs_i), errs_i)
        self.assertTrue(any("href" in e for e in errs_i), errs_i)
        self.assertTrue(any("outside quest node_ids" in e for e in errs_i), errs_i)

        # 2A-4: unhashable list / non-string ints return validation errors instead of crashing
        d_unhash = copy.deepcopy(base)
        d_unhash["nodes"][0]["origin"] = ["open_quest"]
        d_unhash["nodes"][0]["title_en"] = 123
        d_unhash["edges"][0]["from"] = ["m01"]
        errs_u = validate_atlas(d_unhash, root=ROOT, check_built_routes=False)
        self.assertTrue(any("invalid origin" in e for e in errs_u), errs_u)
        self.assertTrue(any("unknown endpoint" in e for e in errs_u), errs_u)

    def test_territories_quadrant_and_credits_guards(self) -> None:
        base = json.loads(DATA_JSON.read_text(encoding="utf-8"))

        d_cred = copy.deepcopy(base)
        d_cred["credits"] = {"en": "", "es": ""}
        self.assertTrue(any("credits" in e for e in validate_atlas(d_cred, root=ROOT, check_built_routes=False)))

        d_terr = copy.deepcopy(base)
        d_terr["nodes"][0]["tx"] = 10
        errs_t = validate_atlas(d_terr, root=ROOT, check_built_routes=False)
        self.assertTrue(any("territory clip" in e for e in errs_t), errs_t)

        d_quad = copy.deepcopy(base)
        d_quad["nodes"][1]["qx"] = d_quad["nodes"][0]["qx"]
        d_quad["nodes"][1]["qy"] = d_quad["nodes"][0]["qy"]
        errs_q = validate_atlas(d_quad, root=ROOT, check_built_routes=False)
        self.assertTrue(any("quadrant" in e for e in errs_q), errs_q)

    def test_missing_repo_script_or_verifier_refs_are_caught(self) -> None:
        base = json.loads(DATA_JSON.read_text(encoding="utf-8"))

        d_check = copy.deepcopy(base)
        d_check["nodes"][0]["checks"][0] = {"type": "own_script", "ref": "skills/math/m99/verify_m99_missing.py"}
        errs_c = validate_atlas(d_check, root=ROOT, check_built_routes=False)
        self.assertTrue(any("missing repo file" in e for e in errs_c), errs_c)

        for traversal_ref in (
            "../outside_repo_script.py",
            "skills/../tools/check_frontier_atlas.py",
            "./skills/math/m99/missing.py",
            "/skills/math/m99/missing.py",
            r"skills\math\m99\missing.py",
        ):
            d_trav = copy.deepcopy(base)
            d_trav["nodes"][0]["checks"][0] = {"type": "evaluator_verified", "ref": traversal_ref}
            errs_tr = validate_atlas(d_trav, root=ROOT, check_built_routes=False)
            self.assertTrue(len(errs_tr) > 0, traversal_ref)

        for bad_cmd in (
            "python -m unittest tests.test_m99_missing_suite",
            "python -m unittest tests.test_m12_reading_proof.NonExistentSuite",
            "python ../skills/math/m16/verify_m16_progression_bounds.py --planted-defect",
            "python ../outside_repo_script.py",
        ):
            d_cli = copy.deepcopy(base)
            d_cli["nodes"][0]["boundary_poke"]["cli_command"] = bad_cmd
            errs_u = validate_atlas(d_cli, root=ROOT, check_built_routes=False)
            self.assertTrue(len(errs_u) > 0, bad_cmd)

        d_prose = copy.deepcopy(base)
        d_prose["nodes"][0]["boundary_poke"]["verifier_catches_en"] = "verify_m99_ghost.py rejects invalid inputs."
        errs_p = validate_atlas(d_prose, root=ROOT, check_built_routes=False)
        self.assertTrue(any("unknown verifier script" in e for e in errs_p), errs_p)

        d_unit = copy.deepcopy(base)
        sq_node = next(n for n in d_unit["nodes"] if n.get("squeeze"))
        sq_node["squeeze"]["unit"] = "bits per channel use"
        errs_sq = validate_atlas(d_unit, root=ROOT, check_built_routes=False)
        self.assertTrue(any("SQUEEZE_UNITS_ES" in e for e in errs_sq), errs_sq)

    def test_skill_verifier_cli_normal_and_planted_defect(self) -> None:
        ok = subprocess.run([sys.executable, "-X", "utf8", str(VERIFIER_PY)], capture_output=True, text=True, encoding="utf-8", timeout=30)
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

        bad = subprocess.run([sys.executable, "-X", "utf8", str(VERIFIER_PY), "--planted-defect"], capture_output=True, text=True, encoding="utf-8", timeout=30)
        self.assertNotEqual(bad.returncode, 0)
        self.assertEqual(json.loads(bad.stdout)["status"], "FAIL")

    def test_updated_date_format_and_html_date_modified_parity(self) -> None:
        import tempfile

        base = json.loads(DATA_JSON.read_text(encoding="utf-8"))
        for bad_updated in ("", "2027/01/01", "2027-13-40", 20270101):
            d_bad = copy.deepcopy(base)
            d_bad["updated"] = bad_updated
            errs = validate_atlas(d_bad, root=ROOT, check_built_routes=False)
            self.assertTrue(any("updated" in e for e in errs), (bad_updated, errs))

        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            (troot / "data").mkdir(parents=True)
            (troot / "src" / "data").mkdir(parents=True)
            (troot / "src" / "atlas").mkdir(parents=True)
            (troot / "src" / "es-mx" / "atlas").mkdir(parents=True)
            raw = DATA_JSON.read_bytes()
            (troot / "data" / "frontier_atlas.json").write_bytes(raw)
            (troot / "src" / "data" / "frontier_atlas.json").write_bytes(raw)
            en_html = (SRC / "atlas" / "index.html").read_text(encoding="utf-8").replace(
                f'"dateModified": "{base["updated"]}"',
                '"dateModified": "2020-01-01"',
            )
            (troot / "src" / "atlas" / "index.html").write_text(en_html, encoding="utf-8")
            (troot / "src" / "es-mx" / "atlas" / "index.html").write_text(
                (SRC / "es-mx" / "atlas" / "index.html").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            parity_errs = check_parity(troot)
            self.assertTrue(any("dateModified" in e for e in parity_errs), parity_errs)

    def test_m02_m03_a17_grounding_attribution_and_parity(self) -> None:
        data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
        by_id = {n["id"]: n for n in data["nodes"]}

        m03 = by_id["m03"]
        self.assertIn("Romera-Paredes", m03["summary_en"])
        self.assertIn("Romera-Paredes", m03["summary_es"])
        self.assertIn("o(2.756ⁿ)", m03["summary_en"])
        self.assertIn("elevando el piso bajo o(2.756ⁿ)", m03["summary_es"])
        self.assertEqual(m03["checks"][0], {"type": "own_script", "ref": "skills/math/m03/verify_m03_capset_strassen.py"})
        self.assertNotIn("verifies the 512-point", m03["verifier_gap"]["note_en"])
        self.assertNotIn("comprueba el ejemplo de 512", m03["verifier_gap"]["note_es"])
        self.assertNotIn("comprueba cotas para n <= 4", m03["verifier_gap"]["note_es"])
        self.assertIn("conjuntos cap (n <= 4)", m03["verifier_gap"]["note_es"])

        import build_frontier_atlas

        self.assertEqual(
            build_frontier_atlas._load_atlas_modified(ROOT / "data" / "nonexistent_atlas.json", default="2026-12-01"),
            "2026-12-01",
        )

        m02_vg = by_id["m02"]["verifier_gap"]
        self.assertNotIn("finite boxes", m02_vg["note_en"])
        self.assertNotIn("cajas finitas", m02_vg["note_es"])
        self.assertIn("Alpöge", m02_vg["note_en"])
        self.assertIn("Lean FRO", m02_vg["note_en"])
        self.assertIn("Alpöge", m02_vg["note_es"])
        self.assertIn("Lean FRO", m02_vg["note_es"])
        self.assertNotIn("anuncio en Lean", m02_vg["note_es"])

        a17 = by_id["a17"]
        self.assertIn("por flexión activa", a17["summary_es"])
        self.assertIn("diferencias finitas", a17["summary_es"])




def _strip_js_comments(src: str) -> str:
    """Strip JS // and /* */ comments while preserving string, template, and regex literals."""
    out: list[str] = []
    i = 0
    n = len(src)
    regex_prev = frozenset("=(,[!?:;&|+-*~^%<>/{}\n")
    last_sig = ""
    while i < n:
        ch = src[i]
        nxt = src[i + 1] if i + 1 < n else ""
        if ch == "/" and nxt == "/":
            i += 2
            while i < n and src[i] != "\n":
                i += 1
            continue
        if ch == "/" and nxt == "*":
            i += 2
            while i + 1 < n and not (src[i] == "*" and src[i + 1] == "/"):
                i += 1
            i += 2
            continue
        if ch in ('"', "'", "`"):
            q = ch
            out.append(ch)
            i += 1
            while i < n:
                c = src[i]
                out.append(c)
                if c == "\\" and i + 1 < n:
                    i += 1
                    out.append(src[i])
                elif c == q:
                    i += 1
                    break
                i += 1
            last_sig = q
            continue
        if ch == "/" and (not last_sig or last_sig in regex_prev):
            out.append(ch)
            i += 1
            in_class = False
            while i < n:
                c = src[i]
                out.append(c)
                if c == "\\" and i + 1 < n:
                    i += 1
                    out.append(src[i])
                elif c == "[":
                    in_class = True
                elif c == "]" and in_class:
                    in_class = False
                elif c == "/" and not in_class:
                    i += 1
                    while i < n and src[i].isalpha():
                        out.append(src[i])
                        i += 1
                    break
                elif c == "\n":
                    i += 1
                    break
                i += 1
            last_sig = "/"
            continue
        out.append(ch)
        if not ch.isspace():
            last_sig = ch
        i += 1
    return "".join(out)


class FrontierAtlasMarkupTests(unittest.TestCase):
    def test_built_en_and_es_pages_match_sha_and_contain_fallback(self) -> None:
        expected_sha = hashlib.sha256(PUB_JSON.read_bytes()).hexdigest()
        for rel in ("atlas/index.html", "es-mx/atlas/index.html"):
            html = (SRC / rel).read_text(encoding="utf-8")
            self.assertIn(f'data-sha256="{expected_sha}"', html, rel)
            self.assertIn('class="fa-drawing-choices"', html, rel)
            self.assertIn('class="fa-ledger-table"', html, rel)
            self.assertEqual(html.count('class="skip-link"'), 1, f"{rel} should have single skip-link")
            self.assertNotRegex(html, r"<script(?![^>]*type=\"application/ld\+json\")(?![^>]*src=)", rel)
            self.assertNotIn(" style=", html, rel)

        for hub_rel in ("math/index.html", "physics/index.html", "es-mx/math/index.html", "es-mx/physics/index.html"):
            hub_html = (SRC / hub_rel).read_text(encoding="utf-8")
            self.assertIn('class="fa-hub-callout"', hub_html, hub_rel)
            self.assertIn("atlas/", hub_html, hub_rel)

        es_atlas = (SRC / "es-mx/atlas/index.html").read_text(encoding="utf-8")
        self.assertIn("; densidad d=4 Δ₄</span>", es_atlas)
        self.assertNotIn("d=4 density Δ₄</span>", es_atlas)

    def test_esm_is_strict_csp_safe(self) -> None:
        # Prove regex containing '"' does not invert string parity and let "/*" hide code
        tricky = 'const re = /[^\\s"<>]+/; const a = "/*"; el.innerHTML = "https://evil.example"; const b = "*/";'
        stripped = _strip_js_comments(tricky)
        self.assertIn(".innerHTML", stripped)
        self.assertIn("https://evil.example", stripped)

        js = MODULE_JS.read_text(encoding="utf-8")
        code_only = _strip_js_comments(js)
        for forbidden in (
            ".innerHTML",
            ".outerHTML",
            "insertAdjacentHTML",
            "document.write",
            "eval(",
            "new Function",
            ".style.",
            'setAttribute("style"',
            "setAttribute('style'",
        ):
            self.assertNotIn(forbidden, code_only)
        urls = re.findall(r"https?://[^\s\"'`<>]+", code_only)
        for u in urls:
            self.assertTrue(
                u == "http://www.w3.org/2000/svg" or u.startswith("https://doi.org/"),
                f"Disallowed URL in ESM: {u}",
            )

    def test_edge_e3_attributes_external_lean_repos_without_unattributed_verified(self) -> None:
        verif_en_rx = re.compile(r"\bverif(?:y|ies|ied)\b", re.I)
        verif_es_rx = re.compile(r"\bverific(?:a|ó|o|aron|ad[oa]s?)\b", re.I)
        for sample_en in ("Verified PFR", "verifies PFR", "verify PFR"):
            self.assertRegex(sample_en, verif_en_rx)
        for sample_es in ("Verificó PFR", "Repositorios verificaron PFR", "verificada", "verificados"):
            self.assertRegex(sample_es, verif_es_rx)

        data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
        e3 = next((e for e in data["edges"] if e.get("id") == "e3"), None)
        self.assertIsNotNone(e3, "Missing edge e3 in frontier_atlas.json")
        self.assertIn("teorth/pfr", e3["note_en"])
        self.assertIn("teorth/equational_theories", e3["note_en"])
        self.assertIn("teorth/pfr", e3["note_es"])
        self.assertIn("teorth/equational_theories", e3["note_es"])
        self.assertIn("pairs", e3["note_en"])
        self.assertIn("22M de pares", e3["note_es"])
        self.assertNotRegex(e3["note_en"], verif_en_rx, "Edge e3 must not use unattributed 'verified'")
        self.assertNotRegex(e3["note_es"], verif_es_rx, "Edge e3 must not use unattributed 'verificó'")
        self.assertNotRegex(e3["note_en"], re.compile(r"\b(?:checked|reviewed)\b[^.;]*\b22M\b", re.I))
        self.assertNotRegex(e3["note_es"], re.compile(r"\b(?:revisaron|revisó)\b[^.;]*\b22M\b", re.I))


@unittest.skipIf(shutil.which("node") is None, "Node.js is not installed")
class FrontierAtlasNodeModuleTests(unittest.TestCase):
    def test_pure_atlas_functions_in_node(self) -> None:
        mod_uri = MODULE_JS.resolve().as_uri()
        data_uri = DATA_JSON.resolve().as_uri()
        script = f"""
import assert from "node:assert/strict";
import fs from "node:fs";
import {{
  validateAtlasData,
  parseAtlasUrlState,
  getNodePosition,
  safeHref,
  filterNodes,
  computeQuestState,
  computeSqueezeGeometry,
  evaluateBoundaryPoke,
}} from {json.dumps(mod_uri)};

const data = JSON.parse(fs.readFileSync(new URL({json.dumps(data_uri)}), "utf8"));
assert.equal(validateAtlasData(data), true);
assert.deepEqual(
  parseAtlasUrlState("?view=quadrant&quest=search-vs-proof&node=m13&edge=REDUCES_TO&waits=PROOF", data),
  {{ viewMode: "quadrant", activeQuest: "search-vs-proof", selectedId: "m13", activeEdgeType: "REDUCES_TO", activeWaits: "PROOF" }}
);
assert.deepEqual(
  parseAtlasUrlState("?view=evil&quest=nope&node=../../etc&edge=unlocks&waits=evil", data),
  {{ viewMode: "territories", activeQuest: "all", selectedId: null, activeEdgeType: null, activeWaits: "all" }}
);
const m03 = data.nodes.find((n) => n.id === "m03");
assert.deepEqual(getNodePosition(m03, "territories"), {{ x: m03.tx, y: m03.ty }});
assert.deepEqual(getNodePosition(m03, "quadrant"), {{ x: m03.qx, y: m03.qy }});
assert.deepEqual(getNodePosition(m03, "elevation"), {{ x: m03.x, y: m03.y }});
assert.equal(validateAtlasData({{ nodes: [], edges: [], quests: [] }}), false);
assert.equal(validateAtlasData({{ nodes: [null], edges: [], quests: [] }}), false);
const protoOrigin = structuredClone(data);
protoOrigin.nodes[0].origin = "toString";
assert.equal(validateAtlasData(protoOrigin), false);
const nanCoord = structuredClone(data);
nanCoord.nodes[0].x = Number.NaN;
assert.equal(validateAtlasData(nanCoord), false);

const badQuests = structuredClone(data);
badQuests.quests = [null];
assert.equal(validateAtlasData(badQuests), false);
const badFailures = structuredClone(data);
badFailures.nodes[0].failures = 123;
assert.equal(validateAtlasData(badFailures), false);
const badChecks = structuredClone(data);
badChecks.nodes[0].checks = [null];
assert.equal(validateAtlasData(badChecks), false);
const badSqueeze = structuredClone(data);
const sqNode = badSqueeze.nodes.find((n) => n.squeeze);
sqNode.squeeze.floor_value = sqNode.squeeze.ceiling_value + 10;
assert.equal(validateAtlasData(badSqueeze), false);
const badVg = structuredClone(data);
badVg.nodes[0].verifier_gap.search_signal = "bad";
assert.equal(validateAtlasData(badVg), false);

assert.equal(safeHref("..", "math/m01/"), "../math/m01/");
assert.equal(safeHref("..", "javascript:alert(1)/"), "#");
assert.equal(safeHref("javascript://", "math/m01/"), "../math/m01/");
assert.equal(safeHref("..", "https://evil.example/"), "#");
assert.equal(safeHref("..", "../../etc/passwd/"), "#");

const aiNodes = filterNodes(data.nodes, {{ origin: "ai_verifier_frontier" }});
assert.ok(aiNodes.has("m03"));
assert.ok(!aiNodes.has("t00"));
const lab = filterNodes(data.nodes, {{ waits: "EXPERIMENT" }});
assert.deepEqual([...lab].sort(), ["t04", "t05", "t06", "t08", "t12"]);
const byAnswer = ["PROOF", "THEORY", "MODEL", "EXPERIMENT", "BUILD"].map((w) => filterNodes(data.nodes, {{ waits: w }}).size);
assert.equal(byAnswer.reduce((a, b) => a + b, 0), data.nodes.filter((n) => n.waits_on !== null).length);
const badWaits = structuredClone(data);
badWaits.nodes.find((n) => n.id === "t05").waits_on = "LUCK";
assert.equal(validateAtlasData(badWaits), false);

const qState = computeQuestState(data.quests, "search-vs-proof");
assert.ok(qState.nodeIds.has("m03") && qState.nodeIds.has("b01"));
assert.ok(qState.edgeIds.has("e5"));

const m13 = data.nodes.find((n) => n.id === "m13");
const sq = computeSqueezeGeometry(m13.squeeze, 16, 268);
assert.ok(sq.floorX < sq.ceilX && sq.gapWidth > 2);

const idlePoke = evaluateBoundaryPoke(m13, false, "en");
const activePoke = evaluateBoundaryPoke(m13, true, "es");
assert.equal(idlePoke.poked, false);
assert.equal(activePoke.poked, true);
assert.notEqual(idlePoke.body, activePoke.body);
"""
        res = subprocess.run(["node", "--input-type=module", "-e", script], capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


@unittest.skipIf(sync_playwright is None, "Playwright is not installed")
class FrontierAtlasBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.chrome = find_chrome()
        if not cls.chrome:
            raise unittest.SkipTest("Playwright Chromium binary is not installed")
        csp = _load_csp_header()
        cls.httpd, cls.base_url = serve_with_headers(SRC, {"Content-Security-Policy": csp})

    @classmethod
    def tearDownClass(cls) -> None:
        if hasattr(cls, "httpd"):
            cls.httpd.shutdown()
            cls.httpd.server_close()

    def test_interactive_atlas_desktop_mobile_light_dark(self) -> None:
        shots_env = os.environ.get("FRONTIER_ATLAS_SHOTS", "").strip()
        shots_dir = Path(shots_env) if shots_env else None
        if shots_dir:
            shots_dir.mkdir(parents=True, exist_ok=True)

        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=self.chrome, headless=True)
            try:
                for route, tag in (("atlas/", "en"), ("es-mx/atlas/", "es")):
                    for vp_name, vp in (("desktop", {"width": 1440, "height": 900}), ("mobile", {"width": 375, "height": 812})):
                        context = browser.new_context(viewport=vp, device_scale_factor=2)
                        page = context.new_page()
                        errors: list[str] = []
                        page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
                        page.on("console", lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None)

                        page.goto(self.base_url + route, wait_until="networkidle")
                        page.wait_for_selector("#fa-atlas-svg .fa-node")

                        # Verify zero horizontal overflow
                        overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                        self.assertLessEqual(overflow, 1, f"{route} {vp_name} overflow={overflow}")

                        # Open standards attribution present; Walliman omitted per IP/Grounding Council
                        credits_txt = page.text_content(".fa-drawing-choices") or ""
                        self.assertIn("MSC2020", credits_txt)
                        self.assertIn("ACM CCS 2012", credits_txt)
                        self.assertIn("PhySH", credits_txt)
                        self.assertIn("Stokes", credits_txt)
                        self.assertNotIn("Walliman", credits_txt)

                        # Accessibility attributes, single skip-link & 24px+ touch hit target on mobile
                        self.assertEqual(page.locator("a.skip-link").count(), 1)
                        self.assertEqual(page.get_attribute("#fa-visible-count", "role"), "status")
                        self.assertIsNone(page.get_attribute("#fa-inspector", "aria-live"))
                        self.assertIsNotNone(page.query_selector("#fa-live-announcer[role='status']"))
                        self.assertEqual(page.get_attribute('[data-view-mode="territories"]', "aria-pressed"), "true")
                        # Verify responsive full-screen-width sizing, height fit, and Full-Width toggle
                        svg_box = page.locator("#fa-atlas-svg").bounding_box()
                        self.assertIsNotNone(svg_box)
                        if vp_name == "desktop":
                            self.assertGreaterEqual(svg_box["width"], 960.0)
                            self.assertLessEqual(svg_box["height"], 700.0)
                            self.assertGreaterEqual(svg_box["height"], 500.0)
                            self.assertTrue(page.is_visible("#fa-expand-toggle"))
                            self.assertEqual(page.get_attribute("#fa-expand-toggle", "aria-pressed"), "false")
                            page.click("#fa-expand-toggle")
                            self.assertEqual(page.get_attribute("#fa-expand-toggle", "aria-pressed"), "true")
                            self.assertTrue(page.evaluate("() => document.querySelector('.fa-workbench').classList.contains('is-map-fullwidth')"))
                            expanded_box = page.locator("#fa-atlas-svg").bounding_box()
                            self.assertIsNotNone(expanded_box)
                            self.assertGreaterEqual(expanded_box["width"], 1340.0)
                            self.assertLessEqual(expanded_box["height"], 760.0)
                            exp_overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                            self.assertLessEqual(exp_overflow, 1, f"{route} {vp_name} expanded overflow={exp_overflow}")
                            if shots_dir and tag == "en":
                                page.screenshot(path=str(shots_dir / "atlas-desktop-fullwidth-light.png"), full_page=False)
                            page.click("#fa-expand-toggle")
                            self.assertEqual(page.get_attribute("#fa-expand-toggle", "aria-pressed"), "false")
                        elif vp_name == "mobile":
                            self.assertGreaterEqual(svg_box["width"], 330.0)
                            self.assertFalse(page.is_visible("#fa-expand-toggle"))
                            box = page.locator('[data-node-id="m03"] .fa-node-hit').bounding_box()
                            self.assertIsNotNone(box)
                            self.assertGreaterEqual(box["width"], 24.0)
                            self.assertGreaterEqual(box["height"], 24.0)

                        # Verify Pause/Resume motion toggle (WCAG 2.2.2)
                        page.click("#fa-motion-toggle")
                        self.assertEqual(page.get_attribute("#fa-motion-toggle", "aria-pressed"), "true")
                        self.assertTrue(page.evaluate("() => document.getElementById('fa-atlas-svg').classList.contains('is-svg-paused')"))
                        page.click("#fa-motion-toggle")
                        self.assertEqual(page.get_attribute("#fa-motion-toggle", "aria-pressed"), "false")

                        # Verify zero label pill overlap across all 3 views
                        overlap_js = """() => {
                          const pills = Array.from(document.querySelectorAll('.fa-node-label-bg')).map((r) => {
                            const b = r.getBoundingClientRect();
                            return { x0: b.left, x1: b.right, y0: b.top, y1: b.bottom };
                          });
                          let cols = 0;
                          for (let i = 0; i < pills.length; i++) {
                            for (let j = i + 1; j < pills.length; j++) {
                              const a = pills[i], b = pills[j];
                              if (a.x0 < b.x1 && a.x1 > b.x0 && a.y0 < b.y1 && a.y1 > b.y0) cols++;
                            }
                          }
                          return cols;
                        }"""
                        self.assertEqual(page.evaluate(overlap_js), 0, f"{route} {vp_name} territories label overlap")

                        page.click('[data-view-mode="quadrant"]')
                        page.wait_for_timeout(460)
                        self.assertEqual(page.get_attribute('[data-view-mode="quadrant"]', "aria-pressed"), "true")
                        self.assertEqual(page.evaluate(overlap_js), 0, f"{route} {vp_name} quadrant label overlap")
                        quad_svg_box = page.locator("#fa-atlas-svg").bounding_box()
                        x_axis_box = page.locator("#fa-layer-quadrant .fa-quad-axis-label").first.bounding_box()
                        self.assertIsNotNone(quad_svg_box)
                        self.assertIsNotNone(x_axis_box)
                        self.assertLessEqual(x_axis_box["y"] + x_axis_box["height"], quad_svg_box["y"] + quad_svg_box["height"] + 1.0)
                        if shots_dir and tag == "en" and vp_name == "desktop":
                            page.screenshot(path=str(shots_dir / "atlas-quadrant-light.png"), full_page=False)

                        page.click('[data-view-mode="elevation"]')
                        page.wait_for_timeout(460)
                        self.assertEqual(page.get_attribute('[data-view-mode="elevation"]', "aria-pressed"), "true")
                        self.assertEqual(page.evaluate(overlap_js), 0, f"{route} {vp_name} elevation label overlap")
                        if shots_dir and tag == "en" and vp_name == "desktop":
                            page.screenshot(path=str(shots_dir / "atlas-elevation-light.png"), full_page=False)

                        page.click('[data-view-mode="territories"]')
                        page.wait_for_timeout(460)

                        # Select Quest I and verify summary + Guided Quest Narrative bridge + node highlight
                        page.click('[data-quest-id="search-vs-proof"]')
                        summary_visible = page.is_visible(".fa-quest-summary")
                        self.assertTrue(summary_visible)
                        self.assertTrue(page.is_visible(".fa-quest-bridge"))
                        if tag == "es":
                            self.assertIn("base de crecimiento c en c^n", page.text_content(".fa-inspector") or "")
                            self.assertNotIn("growth base c in c^n", page.text_content(".fa-inspector") or "")

                        # Click node M.13 (open frontier with Squeeze Bar)
                        page.click('[data-node-id="m13"]')
                        self.assertEqual(page.get_attribute('[data-node-id="m13"]', "aria-pressed"), "true")
                        self.assertEqual(page.get_attribute('[data-node-id="m03"]', "aria-pressed"), "false")
                        self.assertIn("M.13", page.text_content(".fa-insp-title") or "")
                        self.assertIsNotNone(page.query_selector(".fa-squeeze-svg"))

                        # Clicking a typed dependency jump moves focus to inspector heading (not body)
                        edge_jump = page.locator(".fa-edge-jump").first
                        if edge_jump.count() > 0:
                            edge_jump.click()
                            focused_id = page.evaluate("() => document.activeElement ? document.activeElement.id : ''")
                            self.assertEqual(focused_id, "fa-insp-title")
                            page.click('[data-node-id="m13"]')

                        # Toggle 1-Click Boundary Poke
                        page.click("#fa-poke-toggle")
                        self.assertEqual(page.get_attribute("#fa-poke-toggle", "aria-pressed"), "true")
                        self.assertIsNotNone(page.query_selector(".fa-poke-panel.is-caught"))

                        # Test clickable edge-type spotlight toggle, stage Escape clear & keyboard nav
                        page.click('[data-edge-filter="REDUCES_TO"]')
                        self.assertEqual(page.get_attribute('[data-edge-filter="REDUCES_TO"]', "aria-pressed"), "true")
                        self.assertGreater(page.locator(".fa-edge.is-dimmed").count(), 0)
                        page.keyboard.press("Escape")
                        self.assertEqual(page.get_attribute('[data-edge-filter="REDUCES_TO"]', "aria-pressed"), "false")

                        page.focus('[data-node-id="m03"]')
                        page.keyboard.press("ArrowRight")
                        moved_id = page.evaluate("() => document.activeElement?.getAttribute('data-node-id') || ''")
                        self.assertTrue(moved_id and moved_id != "m03", f"Expected ArrowRight to move focus from m03, got {moved_id!r}")
                        page.keyboard.press("Home")
                        self.assertEqual(page.evaluate("() => document.activeElement?.getAttribute('data-node-id') || ''"), "m03")
                        page.click('[data-node-id="m13"]')
                        page.click("#fa-poke-toggle")

                        if shots_dir and tag == "en":
                            page.screenshot(path=str(shots_dir / f"atlas-territories-{vp_name}-light.png"), full_page=False)
                            page.click("#tp-blueprint-toggle")
                            page.wait_for_timeout(120)
                            page.screenshot(path=str(shots_dir / f"atlas-territories-{vp_name}-dark.png"), full_page=False)

                        # Verify keyboard-focusable edge tooltip corridor & Copy link control
                        self.assertTrue(page.is_visible("#fa-copy-link"))
                        first_edge_hit = page.locator(".fa-edge-hit").first
                        first_edge_hit.focus()
                        self.assertFalse(page.evaluate("() => document.getElementById('fa-edge-tooltip').classList.contains('is-hidden')"))
                        page.keyboard.press("Escape")
                        self.assertTrue(page.evaluate("() => document.getElementById('fa-edge-tooltip').classList.contains('is-hidden')"))

                        # Verify deep-link URL hydration + ?t=0.5 deterministic frozen-time URL hook
                        page.goto(self.base_url + route + "?view=quadrant&quest=search-vs-proof&node=m13&edge=REDUCES_TO&t=0.5", wait_until="networkidle")
                        page.wait_for_selector("#fa-atlas-svg .fa-node")
                        self.assertTrue(page.evaluate("() => document.documentElement.classList.contains('is-svg-frozen-time')"))
                        self.assertEqual(page.get_attribute('[data-view-mode="quadrant"]', "aria-pressed"), "true")
                        self.assertEqual(page.get_attribute('[data-quest-id="search-vs-proof"]', "aria-pressed"), "true")
                        self.assertEqual(page.get_attribute('[data-node-id="m13"]', "aria-pressed"), "true")
                        self.assertEqual(page.get_attribute('[data-edge-filter="REDUCES_TO"]', "aria-pressed"), "true")

                        self.assertEqual(errors, [], f"Console/Page errors on {route} {vp_name}: {errors}")
                        context.close()

                # Extra responsive viewport checks: 1920x1080 wide desktop, 1366x768 laptop & 1024x768 tablet
                for vp_name, vp in (("wide1920", {"width": 1920, "height": 1080}), ("laptop1366", {"width": 1366, "height": 768}), ("tablet1024", {"width": 1024, "height": 768})):
                    context = browser.new_context(viewport=vp, device_scale_factor=2)
                    page = context.new_page()
                    errors: list[str] = []
                    page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
                    page.on("console", lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None)

                    page.goto(self.base_url + "atlas/", wait_until="networkidle")
                    page.wait_for_selector("#fa-atlas-svg .fa-node")
                    overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                    self.assertLessEqual(overflow, 1, f"atlas/ {vp_name} overflow={overflow}")
                    svg_box = page.locator("#fa-atlas-svg").bounding_box()
                    self.assertIsNotNone(svg_box)
                    if vp_name == "wide1920":
                        self.assertGreaterEqual(svg_box["width"], 1360.0)
                        self.assertLessEqual(svg_box["height"], 880.0)
                        page.click("#fa-expand-toggle")
                        expanded_box = page.locator("#fa-atlas-svg").bounding_box()
                        self.assertIsNotNone(expanded_box)
                        self.assertGreaterEqual(expanded_box["width"], 1800.0)
                        self.assertLessEqual(expanded_box["height"], 940.0)
                        exp_overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                        self.assertLessEqual(exp_overflow, 1, f"atlas/ {vp_name} expanded overflow={exp_overflow}")
                        page.click("#fa-expand-toggle")
                        page.click('[data-view-mode="quadrant"]')
                        page.wait_for_timeout(460)
                        page.evaluate("""() => {
                          const mh = document.querySelector('.tp-masthead');
                          const ctrl = document.querySelector('.fa-controls');
                          if (mh && ctrl) window.scrollTo({top: ctrl.getBoundingClientRect().top + window.scrollY - mh.getBoundingClientRect().height - 8, behavior: 'instant'});
                        }""")
                        page.wait_for_timeout(120)
                        fit_axis = page.locator("#fa-layer-quadrant .fa-quad-axis-label").first.bounding_box()
                        self.assertIsNotNone(fit_axis)
                        self.assertLessEqual(fit_axis["y"] + fit_axis["height"], 1080.0)
                        if shots_dir:
                            page.screenshot(path=str(shots_dir / "atlas-quadrant-1920-fitted.png"), full_page=False)
                    elif vp_name == "laptop1366":
                        self.assertLessEqual(svg_box["height"], 570.0)
                        page.click('[data-view-mode="quadrant"]')
                        page.wait_for_timeout(460)
                        page.evaluate("""() => {
                          const mh = document.querySelector('.tp-masthead');
                          const ctrl = document.querySelector('.fa-controls');
                          if (mh && ctrl) window.scrollTo({top: ctrl.getBoundingClientRect().top + window.scrollY - mh.getBoundingClientRect().height - 8, behavior: 'instant'});
                        }""")
                        page.wait_for_timeout(120)
                        fit_axis = page.locator("#fa-layer-quadrant .fa-quad-axis-label").first.bounding_box()
                        self.assertIsNotNone(fit_axis)
                        self.assertLessEqual(fit_axis["y"] + fit_axis["height"], 768.0)
                        if shots_dir:
                            page.screenshot(path=str(shots_dir / "atlas-quadrant-1366-fitted.png"), full_page=False)
                    else:
                        self.assertGreaterEqual(svg_box["width"], 940.0)
                        self.assertLessEqual(svg_box["height"], 570.0)
                        self.assertFalse(page.is_visible("#fa-expand-toggle"))
                    self.assertEqual(page.evaluate(overlap_js), 0, f"atlas/ {vp_name} label overlap")
                    self.assertEqual(errors, [], f"Console/Page errors on atlas/ {vp_name}: {errors}")
                    context.close()

                # Verify paired masthead breakpoint (1279px) on EN and ES-MX:
                # 985px, 1240px & 1279px hide inline nav, keep Dark button inside viewport, and reveal sections in Contents dialog.
                # 1280px displays inline nav cleanly with Dark button inside viewport.
                for route in ("atlas/", "es-mx/atlas/"):
                    for w in (985, 1240, 1279, 1280):
                        context = browser.new_context(viewport={"width": w, "height": 800}, device_scale_factor=2)
                        page = context.new_page()
                        page.goto(self.base_url + route, wait_until="networkidle")
                        page.wait_for_selector(".tp-masthead-slim")
                        nav_visible = page.is_visible(".tp-masthead-slim .tp-nav")
                        dark_btn = page.locator("#tp-blueprint-toggle").bounding_box()
                        self.assertIsNotNone(dark_btn, f"{route} {w}px missing Dark button")
                        self.assertLessEqual(dark_btn["x"] + dark_btn["width"], w, f"{route} {w}px Dark button clips viewport: {dark_btn}")
                        if w <= 1279:
                            self.assertFalse(nav_visible, f"{route} {w}px expected inline nav hidden")
                            page.click(".tp-contents-btn")
                            page.wait_for_selector(".tp-contents[open]")
                            self.assertTrue(page.is_visible(".tp-contents-sections"), f"{route} {w}px Contents dialog must reveal .tp-contents-sections")
                            if shots_dir and route == "atlas/" and w == 985:
                                page.screenshot(path=str(shots_dir / "masthead-985-contents-en.png"), full_page=False)
                        else:
                            self.assertTrue(nav_visible, f"{route} {w}px expected inline nav visible")
                        context.close()
            finally:
                browser.close()


if __name__ == "__main__":
    unittest.main()
