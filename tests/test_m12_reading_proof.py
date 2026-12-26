"""Folio M.12, "Reading a machine-checked proof": data integrity, Lean fidelity, captions, copy and CSP.

- src/data/m12_reading_proof.json hashes to the SHA-256 the pages carry (English and Spanish);
- every structured value the figures draw (axiom badges, errors per theorem, names each proof mentions,
  #eval values) equals what Lean's recorded output says when it is parsed again, and the table twins in the
  built pages equal the data; the browser module's own re-check (run under node) finds no difference;
- every figure carries an honest-limits caption and every drawn figure a title and a description, in both
  languages;
- the overclaims removed from the prototype and superlatives are absent; the module never touches innerHTML
  or inline styles.

Planted-defect cases put each fault in (a tampered data file, a badge changed to the wrong axiom, a removed
honest-limits caption, a removed title, an overclaim, an innerHTML write) and check that it is reported.
The node part is skipped when node is not installed; nothing here runs Lean or the network.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_m12_reading_proof_data as gen  # noqa: E402
from folios.math import m12_reading_proof as section  # noqa: E402

SRC = ROOT / "src"
DATA = SRC / "data" / "m12_reading_proof.json"
MODULE = SRC / "modules" / "m12-reading-proof.mjs"
CSS = SRC / "m12-reading-proof.css"
PAGES = {"en": SRC / "math" / "m12" / "index.html", "es": SRC / "es-mx" / "math" / "m12" / "index.html"}
SECTION_SRC = ROOT / "tools" / "folios" / "math" / "m12_reading_proof.py"

CSP_FORBIDDEN = (
    re.compile(r"\.innerHTML\b"),
    re.compile(r"\.outerHTML\b"),
    re.compile(r"insertAdjacentHTML"),
    re.compile(r"\.style\s*(\.|\[|=)"),
    re.compile(r"setAttribute\(\s*[\"']style[\"']"),
    re.compile(r"\beval\s*\("),
    re.compile(r"new\s+Function\s*\("),
    re.compile(r"\bon[a-z]+\s*=\s*[\"']"),
)


def section_html(page: str) -> str:
    start = page.index('<section class="m12p"')
    end = page.index('<!-- /m12p -->', start)
    return page[start:end]


def figure_blocks(sec: str) -> list[str]:
    parts = re.split(r'(?=<section class="m12p-figure")', sec)
    return [p for p in parts if p.startswith('<section class="m12p-figure"')]


def lean_defects(data: dict) -> list[str]:
    """Structured values that differ from Lean's recorded output, parsed again (Python twin of recheck())."""
    out = []
    runs = list(data["chain"]["runs"].items()) + [("omega", data["chain"]["omega_variant"])]
    for key, run in runs:
        ax, errs, uses = gen.parse_axioms(run["output"]), gen.parse_errors(run["output"], run["source"]), gen.parse_uses(run["output"])
        for name in data["chain"]["theorems"]:
            t = run["theorems"][name]
            present = re.search(rf"^theorem {name} ", run["source"], re.M) is not None
            if t["present"] != present:
                out.append(f"{key}/{name}: present")
            if t["present"]:
                if t["axioms"] != ax.get(name):
                    out.append(f"{key}/{name}: axioms {t['axioms']} != Lean {ax.get(name)}")
                if t["errors"] != errs.get(name, []):
                    out.append(f"{key}/{name}: errors")
                if t["uses"] != uses.get(name):
                    out.append(f"{key}/{name}: uses")
            elif name in ax or t["axioms"] is not None:
                out.append(f"{key}/{name}: absent theorem has axioms")
    lab = gen.parse_axioms(data["labels"]["output"])
    for row in data["labels"]["rows"]:
        if row["axioms"] != lab.get(row["name"]):
            out.append(f"labels/{row['name']}: axioms")
    st = data["misstated"]["statement"]
    if st["axioms"] != gen.parse_axioms(st["output"]).get("looks_like_x_is_five"):
        out.append("misstated: axioms")
    v = data["misstated"]["values"]
    pairs_line = re.search(r"^x-5: (.*)$", v["output"], re.M).group(1)
    if v["pairs"] != [[int(a), int(b)] for a, b in re.findall(r"\((\d+), (\d+)\)", pairs_line)]:
        out.append("values: pairs")
    for label in ("read", "meant"):
        got = [int(n) for n in re.findall(r"\d+", re.search(rf"^{label}: (.*)$", v["output"], re.M).group(1))]
        if v[label] != got:
            out.append(f"values: {label}")
    for key, f in data["repository"]["files"].items():
        if "text" in f:
            b = f["text"].encode("utf-8")
            if len(b) != f["size_bytes"] or hashlib.sha256(b).hexdigest() != f["sha256"]:
                out.append(f"{key}: quoted text does not match its recorded size or SHA-256")
    return out


def page_defects(page: str, data_bytes: bytes) -> list[str]:
    """What a built page gets wrong about the data file, the table twins, captions and figure names."""
    out = []
    data = json.loads(data_bytes.decode("utf-8"))
    sec = section_html(page)
    if "context" in data:
        out += context_defects(data)
    m = re.search(r'data-m12-proof data-sha256="([0-9a-f]{64})"', sec)
    if not m or m.group(1) != hashlib.sha256(data_bytes).hexdigest():
        out.append("hash: page SHA-256 does not match the data file")
    for key, run in data["chain"]["runs"].items():
        for name, t in run["theorems"].items():
            row = re.search(rf'<tr data-m12-run="{key}" data-m12-theorem="{name}">(.*?)</tr>', sec, re.S)
            if not row:
                out.append(f"table: no row for {key}/{name}")
                continue
            cell = re.search(r'data-m12-axioms="([^"]*)"', row.group(1))
            if not cell or json.loads(cell.group(1).replace("&quot;", '"')) != t["axioms"]:
                out.append(f"table: badge for {key}/{name} differs from Lean")
            st = re.search(r'data-m12-status="(\w+)"', row.group(1))
            if not st or st.group(1) != section.node_status(t):
                out.append(f"table: status for {key}/{name}")
    for row in data["labels"]["rows"]:
        cell = re.search(rf'<tr data-m12-label="{re.escape(section.esc(row["name"]))}">.*?data-m12-axioms="([^"]*)"', sec, re.S)
        if not cell or json.loads(cell.group(1).replace("&quot;", '"')) != row["axioms"]:
            out.append(f"table: label badge for {row['name']} differs from Lean")
    for x, val in data["misstated"]["values"]["pairs"]:
        if f'<tr data-m12-x="{x}"><th scope="row"><code>{x}</code></th><td data-m12-value="{val}">' not in sec:
            out.append(f"table: x = {x}")
    blocks = figure_blocks(sec)
    if len(blocks) != FIGURE_SECTIONS:
        out.append(f"figures: {len(blocks)} figure sections, expected {FIGURE_SECTIONS}")
    figures = re.findall(r'<figure class="m12p-fig[^"]*"[^>]*>.*?</figure>', sec, re.S)
    if len(figures) != FIGURE_ELEMENTS:
        out.append(f"figures: {len(figures)} figure elements, expected {FIGURE_ELEMENTS}")
    for i, block in enumerate(figures, 1):
        lim = re.search(r'<p class="m12p-limit" data-m12-limit>(.*?)</p>', block, re.S)
        texts = re.findall(r'data-en="([^"]+)" data-es="([^"]+)"', lim.group(1)) if lim else []
        if len(texts) < 2 or any(len(en) < 40 or len(es) < 40 for en, es in texts[1:]):
            out.append(f"figure {i}: honest-limits caption missing or empty")
        cred = re.search(r'<p class="m12p-credit" data-m12-credit="[^"]+">(.*?)</p>', block, re.S)
        ctexts = re.findall(r'data-en="([^"]+)" data-es="([^"]+)"', cred.group(1)) if cred else []
        if len(ctexts) < 2 or any(len(en) < 30 or len(es) < 30 for en, es in ctexts[1:]):
            out.append(f"figure {i}: credit line missing or empty")
    stages = re.findall(r'<div class="m12p-stage[^"]*" data-m12-fig="(\w+)"([^>]*)>', sec)
    if sorted(k for k, _ in stages) != sorted(STAGES):
        out.append("figures: drawn stages missing")
    if "context" in data:
        out += context_page_defects(sec, data)
    for kind, attrs in stages:
        for a in ("data-title-en", "data-title-es", "data-desc-en", "data-desc-es"):
            if not re.search(rf'{a}="[^"]{{12,}}"', attrs):
                out.append(f"figure {kind}: {a} (its SVG title or description) missing")
    return out


FIGURE_SECTIONS = 10
FIGURE_ELEMENTS = 11
STAGES = ("chain", "labels", "strip", "timeline", "criteria", "lanes", "scale", "trust", "people")
COPYRIGHT = "Copyright 2026 Anthropic, PBC"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def context_defects(data: dict) -> list[str]:
    """Python twin of contextChecks() in the module: the context against itself and the repository reads."""
    out = []
    ctx = data["context"]
    ids = [s["id"] for s in ctx["sources"]]
    if len(ids) != len(set(ids)):
        out.append("sources: duplicate id")
    ids = set(ids)
    for s in ctx["sources"]:
        if not s["url"].startswith("https://") or not s["licence"] or not DATE_RE.match(s["read_on"]):
            out.append(f"source {s['id']}: url, licence or date read missing")
    for c in ctx["credits"]:
        if not c["sources"] or any(i not in ids for i in c["sources"]):
            out.append(f"credit {c['id']}: no source in the data file")
        if not c["line"]["en"].strip() or not c["line"]["es"].strip():
            out.append(f"credit {c['id']}: empty line")
    for lang in ("en", "es"):
        if COPYRIGHT not in ctx["credit_lines"]["flt"][lang]:
            out.append(f"credit line ({lang}): '{COPYRIGHT}' missing")
    for t in ctx["timeline"]:
        if not DATE_RE.match(t["date"]) or not t["where"].startswith("https://"):
            out.append(f"timeline {t['id']}: date or URL missing")
        if not t["careful"]["en"].strip() or not t["careful"]["es"].strip():
            out.append(f"timeline {t['id']}: no careful line")
        if any(i not in ids for i in t["sources"]):
            out.append(f"timeline {t['id']}: unknown source")
    files = data["repository"]["files"]
    for s in ctx["scale"]:
        c = s["check"]
        if c["kind"] == "file_size" and files[c["file"]]["size_bytes"] != s["value"]:
            out.append(f"scale {s['id']}: {s['value']} differs from the file size")
        if c["kind"] == "readme":
            ex = files["readme"]["excerpts"].get(c["excerpt"], {"text": ""})
            if c["text"] not in ex["text"] or int(c["text"].replace(",", "")) != s["value"]:
                out.append(f"scale {s['id']}: {s['value']} differs from the README line")
        if c["kind"] == "cited" and c["quote"] not in s["label"]["en"]:
            out.append(f"scale {s['id']}: cited number without its quotation")
    nodes = {n["id"] for n in ctx["people"]["nodes"]}
    for e in ctx["people"]["edges"]:
        if e["from"] not in nodes or e["to"] not in nodes or e["source"] not in ids:
            out.append(f"edge {e['from']}->{e['to']}: unknown end or source")
    for r in ctx["trust"]["rows"]:
        for col in ctx["trust"]["columns"]:
            v = r["cells"].get(col["id"])
            if not v or v["value"] not in ("yes", "no", "partial", "not stated", "quoted") or v["source"] not in ids:
                out.append(f"trust {r['id']}/{col['id']}: missing value or source")
    return out


def context_page_defects(sec: str, data: dict) -> list[str]:
    """The built section against the context: credits, timeline, people list, scale table, sources list."""
    out = []
    ctx = data["context"]
    ids = {s["id"] for s in ctx["sources"]}
    for c in ctx["credits"]:
        m = re.search(rf'<li data-m12-credit-id="{re.escape(c["id"])}" data-m12-sources="([^"]*)">', sec)
        if not m:
            out.append(f"credits: {c['id']} missing from the front block")
        elif not m.group(1).split() or any(i not in ids for i in m.group(1).split()):
            out.append(f"credits: {c['id']} has no source in the data file")
    if COPYRIGHT not in sec:
        out.append(f"credits: '{COPYRIGHT}' missing")
    if sec.index('data-m12-credits') > sec.index('<section class="m12p-figure"'):
        out.append("credits: the front block is not before figure 1")
    for t in ctx["timeline"]:
        row = re.search(rf'<tr data-m12-event="{re.escape(t["id"])}"[^>]*>(.*?)</tr>', sec, re.S)
        if not row or f'datetime="{t["date"]}"' not in row.group(1) or f'href="{section.esc(t["where"])}"' not in row.group(1):
            out.append(f"timeline {t['id']}: row, date or link missing")
        elif not re.search(r'<td data-m12-careful><span data-en="[^"]{20,}" data-es="[^"]{20,}"', row.group(1)):
            out.append(f"timeline {t['id']}: careful line missing")
    for n in ctx["people"]["nodes"]:
        if f'data-m12-person="{n["id"]}"' not in sec:
            out.append(f"people: {n['id']} not in the ordered list")
    for s in ctx["scale"]:
        # A number stated in words by its source ("13 million") is compared by its English attribute.
        shown = f'<span data-en="{s["display"]["en"]}"' if s.get("display") else f'{s["value"]:,}</td>'
        if f'<tr data-m12-scale="{s["id"]}">' not in sec or f'<td data-m12-value="{s["value"]}">{shown}' not in sec:
            out.append(f"scale {s['id']}: table value differs from the data file")
    for s in ctx["sources"]:
        if f'<li data-m12-source="{s["id"]}">' not in sec:
            out.append(f"sources: {s['id']} missing from the credits and licences list")
    if f'<q>{section.esc(ctx["rh"]["quote"])}</q>' not in sec and section.esc(ctx["rh"]["quote"]) not in sec:
        out.append("timeline: the joint statement's sentence is missing")
    if f'href="{ctx["rh"]["url"]}"' not in sec or f'as of {ctx["rh"]["as_of"]}' not in sec:
        out.append("timeline: the RH link or its as-of stamp is missing")
    return out


def attributed_number_defects(text: str) -> list[str]:
    """A number such as "13 million" may appear only with its source named nearby (in the same sentence, or in the
    row header of its table cell: 600 characters of markup cover both)."""
    out = []
    for number, who in section.ATTRIBUTED_NUMBERS:
        for m in re.finditer(re.escape(number), text):
            window = text[max(0, m.start() - 600):m.end() + 200]
            if who not in window:
                out.append(f"unattributed: {number}")
    return out


def module_defects(src: str) -> list[str]:
    out = [f"CSP: {p.pattern}" for p in CSP_FORBIDDEN if p.search(src)]
    for needle in ('createElementNS', 'svg("title"', 'svg("desc"', "data-title-", "data-desc-", "crypto.subtle",
                   "prefers-reduced-motion", "data-sha256"):
        if needle not in src:
            out.append(f"module: missing {needle}")
    return out


SURNAMES = ("Alex Best",)
SUPERLATIVE_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in section.SUPERLATIVES) + r")\b", re.I)


def copy_defects(text: str, superlatives: bool = True) -> list[str]:
    out = [f"overclaim: {s}" for s in section.OVERCLAIMS if s.lower() in text.lower()]
    if superlatives:
        # Surnames are not superlatives: Alex Best is an author of flt-regular.
        scan = text
        for name in SURNAMES:
            scan = scan.replace(name, "")
        out += [f"superlative: {m.group(0)}" for m in SUPERLATIVE_RE.finditer(scan)]
    return out


def module_copy(src: str) -> str:
    """The user-facing strings of the module (its LABELS table)."""
    return src[src.index("const LABELS = {"): src.index("/* ---")]


def section_copy() -> str:
    """The section's prose: string literals of m12_reading_proof.py, minus the guard lists themselves."""
    text = SECTION_SRC.read_text(encoding="utf-8")
    text = text[text.index("def esc("):]
    return text


class DataAndLean(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.bytes = DATA.read_bytes()
        cls.data = json.loads(cls.bytes.decode("utf-8"))
        cls.pages = {k: p.read_text(encoding="utf-8") for k, p in PAGES.items()}

    def test_data_file_hash_matches_both_pages(self):
        want = hashlib.sha256(self.bytes).hexdigest()
        self.assertEqual(section.data_sha256(), want)
        self.assertNotIn(b"\r", self.bytes, "the hashed data file must keep LF endings")
        self.assertIn("src/data/m12_reading_proof.json text eol=lf", (ROOT / ".gitattributes").read_text(encoding="utf-8"))
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                self.assertIn(f'data-sha256="{want}"', page)

    def test_provenance_recorded(self):
        d = self.data
        self.assertTrue(d["lean_version"].startswith("Lean (version 4.36.0"), d["lean_version"])
        self.assertRegex(d["run_date"], r"^\d{4}-\d{2}-\d{2}$")
        for run in list(d["chain"]["runs"].values()) + [d["chain"]["omega_variant"], d["labels"], d["misstated"]["statement"], d["misstated"]["values"]]:
            self.assertTrue(run["source"].strip() and run["output"].strip())
            self.assertEqual(run["command"], f"lean {run['file']}")
        repo = d["repository"]
        self.assertEqual(repo["commit"], "6e837e75355538c7f80bab5b956861e86c4eacc2")
        self.assertEqual(repo["files"]["challenge"]["size_bytes"], 868)
        self.assertEqual(sorted(d["chain"]["runs"]), ["none", "stepA", "stepB"], "no stepC knockout")

    def test_every_badge_equals_recorded_lean_output(self):
        self.assertEqual(lean_defects(self.data), [])
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                self.assertEqual(page_defects(page, self.bytes), [])

    def test_knockout_tells_the_honest_story(self):
        runs = self.data["chain"]["runs"]
        a = runs["stepA"]["theorems"]
        # stepA removed: the error is at stepB only; stepC compiles without complaint but its label shows the gap.
        self.assertTrue(a["stepB"]["errors"])
        self.assertEqual(a["stepC"]["errors"], [])
        self.assertEqual(a["stepC"]["axioms"], ["sorryAx"])
        self.assertEqual(section.node_status(a["stepC"]), "gap")
        for name in ("stepA", "stepB", "stepC"):
            self.assertEqual(runs["none"]["theorems"][name]["axioms"], [])
        omega = self.data["chain"]["omega_variant"]["theorems"]["stepC"]
        self.assertNotIn("sorryAx", omega["axioms"])
        self.assertEqual(self.data["misstated"]["values"]["read"], [0, 1, 2, 3, 4, 5])
        self.assertEqual(self.data["misstated"]["values"]["meant"], [5])
        self.assertEqual(self.data["misstated"]["statement"]["axioms"], [])

    def test_intro_numbers_are_quoted_from_the_readme(self):
        ex = self.data["repository"]["files"]["readme"]["excerpts"]
        self.assertIn("60,475", ex["modules"]["text"])
        self.assertIn("Linux or macOS", ex["platform"]["text"])
        self.assertIn("5 h 32 min", ex["build_time"]["text"])
        self.assertIn("153 GB", ex["build_time"]["text"])
        sec = section_html(self.pages["en"])
        for s in ("60,475", "5 h 32 min", "153 GB", "Linux or macOS", "868 bytes"):
            self.assertIn(s, sec)

    def test_m12_unified_structure_and_m19_ml_kem_split(self):
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                act1_at = page.index('id="act1-heading-m12"')
                act2_at = page.index('id="act2-heading-m12"')
                act3_at = page.index('id="act3-heading-m12"')
                sec_at = page.index('<section class="m12p"')
                tour_at = page.index('data-m12-tour-nav')
                act4_at = page.index('id="act4-heading-m12"')
                self.assertLess(act1_at, act2_at)
                self.assertLess(act2_at, act3_at)
                self.assertLess(act3_at, sec_at)
                self.assertLess(sec_at, tour_at)
                self.assertLess(tour_at, act4_at)
                self.assertIn('href="#act3-heading-m12"', page)
                self.assertIn('href="#act4-heading-m12"', page)
                self.assertNotIn("FIPS 203", page)
                self.assertNotIn("Module-LWE", page)
                self.assertNotIn("second, separate topic", page)
                self.assertNotIn("segundo tema, aparte", page)
                self.assertNotIn('class="tp-audio-scope', page)
                self.assertIn("VP ≠ VNP", page)
        catalog = json.loads((SRC / "data" / "magazine_catalog.json").read_text(encoding="utf-8"))
        parents_by_id = {f["folio_id"]: f.get("parent_folios", []) for folios in catalog["pillars"].values() for f in folios}
        visiting, visited = set(), set()
        def dfs(fid):
            self.assertNotIn(fid, visiting, f"Cycle detected in parent_folios involving {fid}")
            if fid in visited:
                return
            visiting.add(fid)
            for p in parents_by_id.get(fid, []):
                dfs(p)
            visiting.remove(fid)
            visited.add(fid)
        for fid in parents_by_id:
            dfs(fid)
        m19_en = (SRC / "math" / "m19" / "index.html").read_text(encoding="utf-8")
        m19_es = (SRC / "es-mx" / "math" / "m19" / "index.html").read_text(encoding="utf-8")
        self.assertIn("FIPS 203", m19_en)
        self.assertIn("Module-LWE", m19_en)
        self.assertIn("FIPS 203", m19_es)


class PlantedDefects(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.bytes = DATA.read_bytes()
        cls.data = json.loads(cls.bytes.decode("utf-8"))
        cls.page = PAGES["en"].read_text(encoding="utf-8")

    def _rehash(self, data: dict) -> tuple[bytes, str]:
        b = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        old = hashlib.sha256(self.bytes).hexdigest()
        return b, self.page.replace(old, hashlib.sha256(b).hexdigest())

    def test_tampered_data_file_is_caught(self):
        tampered = self.bytes.replace(b"sorryAx", b"sorryAy", 1)
        self.assertIn("hash: page SHA-256 does not match the data file", page_defects(self.page, tampered))

    def test_badge_changed_to_wrong_axiom_is_caught(self):
        data = json.loads(self.bytes)
        data["chain"]["runs"]["stepA"]["theorems"]["stepC"]["axioms"] = ["propext"]
        self.assertTrue(any("stepA/stepC: axioms" in d for d in lean_defects(data)))
        # Even with the page hash updated to the tampered file, the table twin no longer matches it.
        b, page = self._rehash(data)
        self.assertTrue(any("badge for stepA/stepC" in d for d in page_defects(self.page, b) + page_defects(page, b)))
        label = json.loads(self.bytes)
        label["labels"]["rows"][1]["axioms"] = ["propext", "Quot.sound"]
        self.assertIn("labels/lem: axioms", lean_defects(label))

    def test_page_cell_changed_is_caught(self):
        bad = self.page.replace('data-m12-axioms="[&quot;sorryAx&quot;]"', 'data-m12-axioms="[]"', 1)
        self.assertNotEqual(bad, self.page)
        self.assertTrue(any(d.startswith("table: badge") for d in page_defects(bad, self.bytes)))

    def test_missing_honest_limits_caption_is_caught(self):
        sec = section_html(self.page)
        figures = re.findall(r'<figure class="m12p-fig[^"]*"[^>]*>.*?</figure>', sec, re.S)
        self.assertEqual(len(figures), FIGURE_ELEMENTS)
        for i, block in enumerate(figures):
            with self.subTest(figure=i + 1):
                cut = re.sub(r'<p class="m12p-limit" data-m12-limit>.*?</p>', "", block, count=1, flags=re.S)
                self.assertIn(f"figure {i + 1}: honest-limits caption missing or empty", page_defects(self.page.replace(block, cut), self.bytes))

    def test_removed_title_or_description_is_caught(self):
        for attr in ("data-title-en", "data-title-es", "data-desc-en"):
            with self.subTest(attr=attr):
                bad = re.sub(rf'(data-m12-fig="strip"[^>]*?) {attr}="[^"]*"', r"\1", self.page, count=1)
                self.assertNotEqual(bad, self.page)
                self.assertIn(f"figure strip: {attr} (its SVG title or description) missing", page_defects(bad, self.bytes))
        src = MODULE.read_text(encoding="utf-8")
        self.assertIn('module: missing svg("title"', module_defects(src.replace('svg("title"', 'svg("g"')))

    def test_overclaims_and_superlatives_are_caught(self):
        for planted in section.OVERCLAIMS:
            with self.subTest(planted=planted):
                self.assertIn(f"overclaim: {planted}", copy_defects("clean text. " + planted))
        self.assertEqual(copy_defects("this is the best figure"), ["superlative: best"])

    def test_csp_violations_are_caught(self):
        src = MODULE.read_text(encoding="utf-8")
        for planted in ("el.innerHTML = x;", "el.style.opacity = 0;", 'el.setAttribute("style", "x");', "eval(s);"):
            with self.subTest(planted=planted):
                self.assertTrue(any(d.startswith("CSP:") for d in module_defects(src + "\n" + planted)))


class CopyAndModule(unittest.TestCase):
    def test_no_overclaims_or_superlatives_in_sources_and_pages(self):
        src = MODULE.read_text(encoding="utf-8")
        self.assertEqual(copy_defects(section_copy()), [])
        self.assertEqual(copy_defects(module_copy(src)), [])
        for lang, path in PAGES.items():
            with self.subTest(lang=lang):
                page = path.read_text(encoding="utf-8")
                self.assertEqual(copy_defects(page, superlatives=False), [], "overclaim on the built page")
                self.assertEqual(copy_defects(section_html(page)), [], "superlative in the new section")

    def test_section_copy_has_the_brief_fixes(self):
        sec = section_html(PAGES["en"].read_text(encoding="utf-8"))
        es = section_html(PAGES["es"].read_text(encoding="utf-8"))
        self.assertIn("natural numbers (0, 1, 2, …)", sec)
        self.assertIn("números naturales de Lean (0, 1, 2, …)", es)
        self.assertIn("a step someone left blank, or one Lean filled in after an error", sec)
        self.assertIn("A knockout tests which names a proof mentions, not what is logically needed", sec)
        self.assertIn("every checker trusts Lean&#x27;s logic", sec)
        self.assertNotIn('data-m12-ko="stepC"', sec)
        self.assertIn("Cómo leer una demostración verificada por máquina", es)

    def test_module_is_csp_safe_and_complete(self):
        self.assertEqual(module_defects(MODULE.read_text(encoding="utf-8")), [])
        css = CSS.read_text(encoding="utf-8")
        self.assertNotIn("url(#", css)
        self.assertIn("m12p-badge.is-red", css)

    def test_standard_axioms_plain_gap_and_native_red(self):
        self.assertFalse(any(section.is_red(a) or section.is_amber(a) for a in section.STANDARD_AXIOMS))
        self.assertTrue(section.is_red("sorryAx"))
        self.assertTrue(section.is_red("nd._native.native_decide.ax_1_1"))
        # An axiom the author declared is amber, not red (council decision with the axiom-label tool).
        self.assertFalse(section.is_red("myAxiom"))
        self.assertTrue(section.is_amber("myAxiom"))
        self.assertEqual(section.axiom_kind("native_looking"), "author")

    def test_python_axiom_parser_twin(self):
        self.assertEqual(gen.parse_axioms("'h'' depends on axioms: [propext]"), {"h'": ["propext"]})
        self.assertEqual(gen.parse_axioms("'big' depends on axioms: [propext,\n  Classical.choice,\n  Quot.sound]"),
                         {"big": ["propext", "Classical.choice", "Quot.sound"]})


CONTEXT_SRC = ROOT / "tools" / "m12_reading_proof_context.py"
RH_OVERCLAIM = "proves the Riemann Hypothesis as accepted by mathematicians"


class ContextAndCredits(unittest.TestCase):
    """Credits front and center, the timeline, the people list, the scale ruler, the trust card and the sources."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.bytes = DATA.read_bytes()
        cls.data = json.loads(cls.bytes.decode("utf-8"))
        cls.ctx = cls.data["context"]
        cls.pages = {k: p.read_text(encoding="utf-8") for k, p in PAGES.items()}

    def _rehash(self, data: dict) -> tuple[bytes, str]:
        b = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        return b, self.pages["en"].replace(hashlib.sha256(self.bytes).hexdigest(), hashlib.sha256(b).hexdigest())

    def test_context_is_consistent_and_complete(self):
        self.assertEqual(context_defects(self.data), [])
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                self.assertEqual(context_page_defects(section_html(page), self.data), [])

    def test_every_credit_has_a_source_and_the_licence_line_is_exact(self):
        ids = {s["id"] for s in self.ctx["sources"]}
        for c in self.ctx["credits"]:
            self.assertTrue(c["sources"] and set(c["sources"]) <= ids, c["id"])
        sec = section_html(self.pages["en"])
        self.assertIn(COPYRIGHT, self.ctx["credit_lines"]["flt"]["en"])
        self.assertIn(section.esc(self.ctx["credit_lines"]["flt"]["en"]), sec)
        for name in ("Kevin Buzzard", "Richard Taylor", "Andrew Yang", "Matthew Jasper", "Salvatore Mercuri",
                     "Javier López-Contreras", "flt-regular", "Mathlib", "Leonardo de Moura", "Sebastian Ullrich",
                     "Equational Theories Project", "PFR", "nanoda", "Chris Bailey", "comparator", "Kim Morrison",
                     "Gerhard Frey", "Jean-Pierre Serre", "Kenneth A. Ribet", "Andrew Wiles", "Christophe Breuil",
                     "Ralph Furman", "Josh Alman", "Virginia Vassilevska Williams", "Anthropic, PBC"):
            self.assertIn(section.esc(name), sec[: sec.index('id="m12p-fig-timeline"')], f"{name} not in the front block")
        self.assertIn("Proof discovered autonomously by Claude (Anthropic); verified and communicated by the listed authors.",
                      json.dumps(self.ctx["credits"], ensure_ascii=False).replace('\\"', '"'))
        self.assertIn("usually dated around 1637", sec)
        self.assertIn("Our translation", sec)

    def test_timeline_items_have_date_url_and_careful_line(self):
        self.assertGreaterEqual(len(self.ctx["timeline"]), 8)
        for t in self.ctx["timeline"]:
            with self.subTest(item=t["id"]):
                self.assertRegex(t["date"], DATE_RE)
                self.assertTrue(t["where"].startswith("https://"))
                self.assertTrue(t["careful"]["en"].strip() and t["careful"]["es"].strip())
        self.assertEqual([t["date"] for t in self.ctx["timeline"]], sorted(t["date"] for t in self.ctx["timeline"]))
        self.assertEqual(self.ctx["rh"]["quote"], "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct")
        self.assertLess(len(self.ctx["rh"]["quote"].split()), 15)
        for t in self.ctx["timeline"]:
            if t.get("quote"):
                self.assertLess(len(t["quote"].split()), 15, t["id"])

    def test_people_nodes_all_appear_in_the_ordered_list(self):
        for lang, page in self.pages.items():
            sec = section_html(page)
            listed = re.findall(r'data-m12-person="([\w-]+)"', sec)
            with self.subTest(lang=lang):
                self.assertEqual(listed, [n["id"] for b in self.ctx["people"]["bands"] for n in self.ctx["people"]["nodes"] if n["band"] == b["id"]])

    def test_scale_numbers_equal_the_data_file(self):
        files = self.data["repository"]["files"]
        by = {s["id"]: s["value"] for s in self.ctx["scale"]}
        self.assertEqual(by["challenge"], files["challenge"]["size_bytes"])
        self.assertEqual(by["intree"], files["intree"]["size_bytes"])
        self.assertEqual((by["challenge"], by["intree"], by["theorems"], by["modules"], by["declarations"]),
                         (868, 218187, 29511, 60475, 1052234))
        self.assertIn("29,511", files["readme"]["excerpts"]["theorems"]["text"])
        self.assertIn("1052234", files["readme"]["excerpts"]["nanoda"]["text"])

    def test_numbers_from_posts_stay_attributed(self):
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                self.assertEqual(attributed_number_defects(section_html(page)), [])
        self.assertIn("unattributed: 13 million", attributed_number_defects("The proof has 13 million lines."))

    def test_leanchecker_runs_are_recorded_not_invented(self):
        lc = self.ctx["leanchecker"]
        runs = {r["label"]: r for r in lc["runs"]}
        self.assertEqual(sorted(runs), ["control", "default", "fresh", "paranoid"])
        for k in ("default", "paranoid", "fresh"):
            self.assertEqual(runs[k]["exit"], 0)
            self.assertTrue(runs[k]["output"].startswith("replaying Chain"))
        self.assertNotEqual(runs["control"]["exit"], 0)
        self.assertIn("not an external verifier", lc["doc"]["text"])

    def test_planted_defects_are_caught(self):
        sec = section_html(self.pages["en"])
        # 1. remove a credit from the front block
        cut = re.sub(r'<li data-m12-credit-id="ribet".*?</li>', "", sec, count=1, flags=re.S)
        self.assertIn("credits: ribet missing from the front block", context_page_defects(cut, self.data))
        # ... or strip its source in the data
        data = json.loads(self.bytes)
        data["context"]["credits"][3]["sources"] = []
        self.assertTrue(any("no source" in d for d in context_defects(data)))
        # 2. change a number (data, then page)
        data = json.loads(self.bytes)
        next(s for s in data["context"]["scale"] if s["id"] == "declarations")["value"] = 1052235
        self.assertIn("scale declarations: 1052235 differs from the README line", context_defects(data))
        bad = sec.replace('<td data-m12-value="60475">60,475</td>', '<td data-m12-value="60475">60,476</td>')
        self.assertNotEqual(bad, sec)
        self.assertIn("scale modules: table value differs from the data file", context_page_defects(bad, self.data))
        # 3. drop a title (alt) from a drawn figure
        bad = re.sub(r'(data-m12-fig="people"[^>]*?) data-title-en="[^"]*"', r"\1", self.pages["en"], count=1)
        self.assertIn("figure people: data-title-en (its SVG title or description) missing", page_defects(bad, self.bytes))
        # 4. remove a credit line under a figure
        bad = self.pages["en"].replace('<p class="m12p-credit" data-m12-credit="leanchecker,site_lean">', '<p class="m12p-x">', 1)
        self.assertNotEqual(bad, self.pages["en"])
        self.assertTrue(any("credit line missing" in d for d in page_defects(bad, self.bytes)))
        # 5. a timeline item without its careful line or link
        data = json.loads(self.bytes)
        data["context"]["timeline"][2]["careful"]["es"] = " "
        data["context"]["timeline"][3]["where"] = "anthropic.com"
        found = context_defects(data)
        self.assertIn("timeline flt: no careful line", found)
        self.assertIn("timeline xena_flt: date or URL missing", found)
        # 6. a person node missing from the list
        bad = sec.replace('data-m12-person="ribet"', 'data-m12-person="x"', 1)
        self.assertIn("people: ribet not in the ordered list", context_page_defects(bad, self.data))
        # 7. superlative and overclaim injected
        self.assertIn("superlative: masterpiece", copy_defects("a masterpiece of checking"))
        self.assertIn("overclaim: as accepted by mathematicians", copy_defects("Lean " + RH_OVERCLAIM + "."))
        self.assertIn("superlative: revolutionary", copy_defects("a revolutionary proof"))
        # 8. the copyright string altered
        data = json.loads(self.bytes)
        data["context"]["credit_lines"]["flt"]["en"] = data["context"]["credit_lines"]["flt"]["en"].replace("Anthropic, PBC", "Anthropic")
        self.assertIn(f"credit line (en): '{COPYRIGHT}' missing", context_defects(data))
        # 9. the RH stamp removed
        bad = sec.replace(f"as of {self.ctx['rh']['as_of']}", "recently")
        self.assertIn("timeline: the RH link or its as-of stamp is missing", context_page_defects(bad, self.data))

    def test_forbidden_strings_absent_from_context_and_section(self):
        self.assertEqual(copy_defects(CONTEXT_SRC.read_text(encoding="utf-8")), [])
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                sec = section_html(page)
                self.assertEqual(copy_defects(sec), [])
                self.assertNotIn(RH_OVERCLAIM, sec)

    def test_series_links_and_honest_retitle(self):
        from folios.math import m01, m02, m06, m12  # noqa: PLC0415

        en = section_html(self.pages["en"])
        for slug in ("m01", "m02", "m06"):
            self.assertIn(f'href="../{slug}/"', en)
        for mod in (m01, m02, m06):
            src = mod.LONGFORM_DATA["sources"] if "sources" in mod.LONGFORM_DATA else mod.FOLIO["sources"]
            self.assertIn("M.12 (../m12/#reading-proof-m12)", src[0])
        for slug in ("m01", "m02", "m06"):
            page = (SRC / "math" / slug / "index.html").read_text(encoding="utf-8")
            self.assertIn('<a class="tp-cite-link" href="../m12/#reading-proof-m12">M.12</a>', page)
        self.assertEqual(m12.FOLIO["title"], "Reading a Machine-Checked Proof")
        self.assertIn("walkthrough of what the 2026 Fermat formalization actually did", m12.FOLIO["subtitle"])
        self.assertIn("lo que realmente hizo la formalización de Fermat", m12.ES_TRANSLATION["subtitle_es"])
        self.assertNotIn("second, separate topic", en)
        self.assertNotIn("segundo tema, aparte", section_html(self.pages["es"]))


MOVE_LABEL_RE = re.compile(
    r'<p class="m12p-card-k m12p-move-k" data-m12-move-label="([\d ]+)" data-m12-figure="(\d+)" data-en="([^"]*)" data-es="([^"]*)"')
FIGURE_OF_SECTION = {"m12p-fig-timeline": 1, "m12p-fig-criteria": 2, "m12p-fig-knockout": 3, "m12p-fig-misstated": 4,
                     "m12p-fig-statement": 5, "m12p-fig-checkers": 6, "m12p-fig-lanes": 7, "m12p-fig-scale": 8,
                     "m12p-fig-trust": 9, "m12p-fig-people": 10}


def move_label_defects(sec: str, data: dict) -> list[str]:
    """Every move label on the page (figure headings and cards) against the data's move list: the numbers it carries,
    the figure it sits in, and its words. Every move must be labelled at least once on its own figure."""
    out = []
    moves = {m["n"]: m for m in data["context"]["moves"]}
    seen_on_primary = set()
    for block in figure_blocks(sec):
        sid = re.search(r'id="(m12p-fig-[\w-]+)"', block).group(1)
        fig = FIGURE_OF_SECTION[sid]
        for nums, figure, en, es in MOVE_LABEL_RE.findall(block):
            ns = [int(x) for x in nums.split()]
            if int(figure) != fig:
                out.append(f"{sid}: label says figure {figure}, it sits in figure {fig}")
            for n in ns:
                m = moves.get(n)
                if not m:
                    out.append(f"{sid}: move {n} is not in the data")
                    continue
                if fig != m["figure"] and fig not in m.get("also", []):
                    out.append(f"{sid}: move {n} is on figure {m['figure']} in the data, labelled on figure {fig}")
                if fig == m["figure"]:
                    seen_on_primary.add(n)
            if len(ns) == 1:
                n = ns[0]
                if n in moves and not (en.startswith(f"Move {n} · {section.esc(moves[n]['name']['en'])}")
                                       and es.startswith(f"Paso {n} · {section.esc(moves[n]['name']['es'])}")):
                    out.append(f"{sid}: label words differ from move {n} in the data")
            elif not en.startswith("Moves " + ", ".join(str(n) for n in ns[:-1]) + f" and {ns[-1]}"):
                out.append(f"{sid}: label numbers differ from the data ({nums})")
    for n in moves:
        if n not in seen_on_primary:
            out.append(f"move {n}: not labelled on its figure ({moves[n]['figure']})")
    # The criteria table names each move by its number and its figure, from the data.
    for c in data["context"]["criteria"]:
        row = re.search(rf'<tr data-m12-criterion="{c["n"]}">(.*?)</tr>', sec, re.S)
        if not row:
            out.append(f"criterion {c['n']}: row missing")
            continue
        for n in c["moves"]:
            if f"Move {n} · {section.esc(moves[n]['name']['en'])} (figure {moves[n]['figure']})" not in row.group(1):
                out.append(f"criterion {c['n']}: move {n} label differs from the data")
    return out


FONT_ATTR_RE = re.compile(r'"font-size":\s*([\d.]+)')
FONT_HTML_RE = re.compile(r'font-size="([\d.]+)"')
BUILDER_SRC = ROOT / "tools" / "folios" / "math" / "m12_reading_proof.py"


def font_size_defects(*sources: str) -> list[str]:
    """SVG text below 12 units in the module or the builder (literal sizes; the module's FS constant is checked too)."""
    out = []
    for src in sources:
        for m in FONT_ATTR_RE.finditer(src):
            if float(m.group(1)) < 12:
                out.append(f"font-size {m.group(1)}")
        for m in FONT_HTML_RE.finditer(src):
            if float(m.group(1)) < 12:
                out.append(f"font-size {m.group(1)}")
        fs = re.search(r"export const FS = Object\.freeze\(\{([^}]*)\}\)", src)
        if fs:
            for v in re.findall(r":\s*([\d.]+)", fs.group(1)):
                if float(v) < 12:
                    out.append(f"FS {v}")
    return out


# Words of praise are not allowed anywhere on the M.12 page; these technical phrases use the same words literally.
TECHNICAL_PHRASES = ("best known attack", "tamaño máximo")


def whole_page_superlatives(page: str) -> list[str]:
    scan = page
    for phrase in SURNAMES + TECHNICAL_PHRASES:
        scan = re.sub(re.escape(phrase), "", scan, flags=re.I)
    return [f"superlative: {m.group(0)}" for m in SUPERLATIVE_RE.finditer(scan)]


class PolishAndAccuracy(unittest.TestCase):
    """The 2026-11-29 review fixes: move numbering, accuracy, Spanish, American English, design and robustness."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.bytes = DATA.read_bytes()
        cls.data = json.loads(cls.bytes.decode("utf-8"))
        cls.ctx = cls.data["context"]
        cls.pages = {k: p.read_text(encoding="utf-8") for k, p in PAGES.items()}

    def test_moves_are_numbered_in_page_order_and_labels_match(self):
        self.assertEqual([m["n"] for m in self.ctx["moves"]], [1, 2, 3, 4, 5, 6])
        figs = [m["figure"] for m in self.ctx["moves"]]
        self.assertEqual(figs, sorted(figs), "moves follow the order of their figures")
        crit = {c["n"]: c["moves"] for c in self.ctx["criteria"]}
        self.assertEqual(crit[2], [], "criterion 2 (library compiles) has no move of its own")
        nanoda_move = next(m["n"] for m in self.ctx["moves"] if m["figure"] == 6 and "checker" in m["name"]["en"])
        self.assertIn(nanoda_move, crit[4], "independent checkers accept the proof -> the nanoda card (figure 6)")
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                self.assertEqual(move_label_defects(section_html(page), self.data), [])

    def test_a_move_label_that_disagrees_with_the_data_is_caught(self):
        sec = section_html(self.pages["en"])
        bad = sec.replace('data-m12-move-label="5" data-m12-figure="6" data-en="Move 5 · ', 'data-m12-move-label="3" data-m12-figure="6" data-en="Move 3 · ', 1)
        self.assertNotEqual(bad, sec)
        self.assertTrue(any("move 3 is on figure 4" in d for d in move_label_defects(bad, self.data)))
        data = json.loads(self.bytes)
        data["context"]["moves"][4]["figure"] = 7
        data["context"]["moves"][4].pop("also")
        self.assertTrue(any("move 5" in d for d in move_label_defects(sec, data)))
        with self.assertRaises(ValueError):
            section._move_label(self.ctx, [3], 6)

    def test_no_svg_text_below_12_units_in_the_sources(self):
        mod = MODULE.read_text(encoding="utf-8")
        self.assertEqual(font_size_defects(mod, BUILDER_SRC.read_text(encoding="utf-8")), [])
        self.assertEqual(font_size_defects('svg("text", { "font-size": 10.5 })'), ["font-size 10.5"])
        self.assertEqual(font_size_defects("export const FS = Object.freeze({ small: 11, body: 13 });"), ["FS 11"])
        css = CSS.read_text(encoding="utf-8")
        self.assertIn("max-width: 25.5rem", css)
        self.assertIn("vector-effect: non-scaling-stroke", css)
        self.assertIn("--m12-quiet: #857e75", css)
        self.assertIn("--m12-quiet: #827a70", css)
        self.assertNotRegex(css, r"border-radius:\s*\d", "radii come from the --m12-r-* tokens")
        self.assertNotRegex(mod, r"\brx:\s*\d", "SVG radii come from R")

    def test_trust_card_cells_and_source_links(self):
        rows = {r["id"]: r["cells"] for r in self.ctx["trust"]["rows"]}
        self.assertEqual((rows["eth"]["second"]["value"], rows["eth"]["compared"]["value"], rows["eth"]["human"]["value"]),
                         ("yes", "yes", "not stated"))
        self.assertIn("through Comparator, by the independently implemented kernel nanoda", rows["eth"]["second"]["text"]["en"])
        self.assertEqual(rows["flt"]["human"]["value"], "partial")
        self.assertEqual([rows["flt"]["human"]["source"]] + rows["flt"]["human"]["also"], ["flt_post", "xena_flt"])
        idx = {s["id"]: s for s in self.ctx["sources"]}
        for lang, page in self.pages.items():
            sec = section_html(page)
            marks = re.findall(r'class="m12p-srcmark" data-m12-srcmark="(\w+)" aria-label="([^"]+)"', sec)
            with self.subTest(lang=lang):
                self.assertGreaterEqual(len(marks), 36)
                word = "source" if lang == "en" else "fuente"
                for sid, label in marks:
                    self.assertEqual(label, f"{word}: {section.esc(idx[sid]['title'])}")
                self.assertNotIn('aria-label="source" ', sec)

    def test_accuracy_fixes(self):
        nodes = {n["id"]: n for n in self.ctx["people"]["nodes"]}
        self.assertNotIn("1974", json.dumps(nodes["inputs"], ensure_ascii=False))
        self.assertEqual(nodes["claude"]["label"], "AI agents")
        self.assertIn("2023-11-19", nodes["imperial"]["year"]["en"])
        self.assertIn("created", nodes["imperial"]["year"]["en"])
        tl = {t["id"]: t for t in self.ctx["timeline"]}
        self.assertEqual(tl["apsp"]["date"], "2026-10-05")
        self.assertIn("We hereby certify that both the statement and the proof … are correct.", tl["rh_check"]["careful"]["en"])
        self.assertIn("rallied to verify", tl["rh_check"]["careful"]["en"])
        credits = {c["id"]: c for c in self.ctx["credits"]}
        self.assertNotIn("doi_ribet", credits["frey"]["sources"])
        self.assertIn("Henrik Böving", credits["comparator"]["name"])
        for who in ("W. T. Gowers", "Ben Green", "Freddie Manners", "Terence Tao"):
            self.assertIn(who, credits["etp_pfr"]["line"]["en"])
        sandbox = self.data["repository"]["files"]["runsh"]["excerpts"]["sandbox"]["text"]
        self.assertIn("which is moot when you built the tree yourself", sandbox)
        scale = {s["id"]: s for s in self.ctx["scale"]}
        self.assertIn("15,531,759 are code", scale["rh_lines"]["label"]["en"])
        self.assertIn("lines in all", scale["rh_lines"]["label"]["en"])
        for lang, page in self.pages.items():
            sec = section_html(page)
            with self.subTest(lang=lang):
                self.assertNotIn("not by Anthropic", page)
                self.assertNotIn("no por Anthropic", page)
                self.assertNotIn(", no Anthropic.", page)
                self.assertIn("Anthropic&#x27;s own mathematicians", sec)
                self.assertIn("released the proof on his personal site", sec)
                self.assertIn("The joint statement is by the Lean FRO and the Mathlib Initiative", sec)
                self.assertIn("Nobody in the sources read here claims that mathematicians yet understand the argument", sec)
                # The Apache License 2.0 text is linked beside the copyright notice.
                for m in re.finditer(r'<p class="m12p-credit" data-m12-credit="[^"]*">(.*?)</p>', sec, re.S):
                    if "Copyright 2026 Anthropic, PBC" in m.group(1):
                        self.assertIn(f'href="{section.APACHE_URL}"', m.group(1))

    def test_spanish_and_american_english(self):
        es = section_html(self.pages["es"])
        en = section_html(self.pages["en"])
        for gone in ("dos potencias iguales", "por automático", "notas de prensa", "dice que compilaron",
                     "no está probado", "enunciado probado", "public domain (1670 text)\">"):
            self.assertNotIn(gone, es)
        self.assertIn("dominio público (texto de 1670)", es)
        self.assertIn("dos potencias del mismo grado", es)
        british = re.compile(r"\b(licence|licences|formalis\w+|colour\w*|centre|labelled)\b", re.I)
        # Only shown text counts: attribute names and data keys (data-m12-..., "licence" keys) are not prose.
        shown = re.sub(r'data-m12-[\w-]+="[^"]*"', "", en)
        self.assertEqual(british.findall(re.sub(r"<[^>]+>", " ", shown)), [])
        for attr in re.findall(r'data-(?:(?:title|desc)-)?(?:en|es)="([^"]*)"', en):
            self.assertEqual(british.findall(attr), [], attr)

    def test_retitled_page_has_no_ml_kem_framing_on_top(self):
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                hero = page[page.index('<section class="tp-hero">'):page.index("</section>", page.index('<section class="tp-hero">'))]
                self.assertNotIn("egg carton", hero.lower())
                self.assertNotIn("cartón de huevos", hero.lower())
                self.assertIn(section.esc(section.WHY_EN), hero)
                self.assertNotIn("data-m12-second-topic", page)
                bar = re.search(r'<nav class="tp-act-jump-bar".*?</nav>', page, re.S).group(0)
                self.assertEqual(len(re.findall(r'class="tp-act-pill', bar)), 9, "the jump bar keeps its eight section pills and Play")
        from folio_puzzles_data import FOLIO_PUZZLES  # noqa: PLC0415
        self.assertIn("Reading a Machine-Checked Proof", FOLIO_PUZZLES["m12"]["title_en"])
        self.assertIn("ML-KEM", FOLIO_PUZZLES["m19"]["title_en"])

    def test_no_superlatives_on_the_whole_m12_page(self):
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                self.assertEqual(whole_page_superlatives(page), [])
        self.assertEqual(whole_page_superlatives("los retículos son la mejor apuesta actual"), ["superlative: mejor"])

    def test_credits_grouped_and_front(self):
        sec = section_html(self.pages["en"])
        groups = re.findall(r'<details class="m12p-credit-group" id="[^"]+" data-m12-credit-group="(\w+)"( open)?>', sec)
        self.assertEqual([g for g, _ in groups], [g["id"] for g in self.ctx["credit_groups"]])
        self.assertEqual([bool(o) for _, o in groups], [False] * len(groups))
        self.assertLess(sec.index("data-m12-credit-strip"), sec.index('<details class="m12p-credit-group"'))
        self.assertLess(sec.index("data-m12-credits"), sec.index('<section class="m12p-figure"'))
        for fig in ("m12p-fig-scale", "m12p-fig-trust", "m12p-fig-people"):
            block = next(b for b in figure_blocks(sec) if f'id="{fig}"' in b)
            cred = re.search(r'<p class="m12p-credit" data-m12-credit="([^"]*)">(.*?)</p>', block, re.S)
            self.assertIn("flt-short", cred.group(1), fig)
            self.assertNotIn("Javier López-Contreras", cred.group(2), f"{fig}: the full Fermat credit is not repeated")
            self.assertIn('href="#m12p-sources" data-m12-backlink', block)

    def test_robustness_in_the_built_page(self):
        sha = hashlib.sha256(self.bytes).hexdigest()
        mod = MODULE.read_text(encoding="utf-8")
        for lang, page in self.pages.items():
            with self.subTest(lang=lang):
                self.assertIn(f"m12-reading-proof.mjs?v={sha[:12]}", page)
                self.assertIn(f"m12-reading-proof.css?v={sha[:12]}", page)
                self.assertEqual(section_html(page).count('aria-live="polite"'), 3, "one polite region per interactive figure")
        self.assertIn("?v=${String(sha).slice(0, 12)}", mod)
        self.assertIn("verifyAndCheck", mod)
        self.assertIn("recheckCrash", mod)
        self.assertIn("data file hash matches", mod)
        self.assertNotIn("matched the recorded reads", mod)
        es = section_html(self.pages["es"])
        self.assertRegex(es, r'<pre class="m12p-quote" lang="en"')
        self.assertRegex(es, r'<blockquote class="m12p-quote is-prose" lang="en"')
        self.assertIn('<q lang="en">', es)

    def test_improve_mode_fixed_readouts_skill_yaml_and_offline_excerpts(self):
        from html.parser import HTMLParser  # noqa: PLC0415
        from folios.math import m12  # noqa: PLC0415

        self.assertEqual(m12.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(m12.FOLIO["date_redated"], "2026-12-01")
        for ro in m12.FOLIO["readouts"]:
            self.assertRegex(ro["value"], r"(?i)\bfixed\b", ro)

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
                if val and not (len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'")):
                    if ": " in val:
                        raise ValueError(f"unquoted ': ' in frontmatter {key.strip()}: {val}")
                    if re.search(r"(?:^|\s)#", val):
                        raise ValueError(f"unquoted YAML comment '#' in frontmatter {key.strip()}: {val}")
                    if val[0] in "[{*&!|>%@`":
                        raise ValueError(f"unquoted YAML indicator {val[0]!r} in frontmatter {key.strip()}")
                elif len(val) >= 2:
                    val = val[1:-1]
                parsed[key.strip()] = val
            return parsed

        skill_md = (ROOT / "skills" / "math" / "m12" / "SKILL.md").read_text(encoding="utf-8")
        fm_parsed = parse_strict_frontmatter(skill_md)
        self.assertEqual(fm_parsed.get("description"), m12.FOLIO["skill"]["description"])
        with self.assertRaisesRegex(ValueError, "unquoted YAML comment '#'"):
            parse_strict_frontmatter("---\nname: x\ndescription: moves (knockouts, #print axioms)\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unquoted ': '"):
            parse_strict_frontmatter("---\nname: x\ndescription: moves: knockouts\n---\nbody\n")

        gen.verify_offline_excerpts(self.data)
        mutated = json.loads(self.bytes)
        mutated["repository"]["files"]["readme"]["excerpts"]["comparator"]["text"] = "tampered"
        with self.assertRaisesRegex(ValueError, "offline excerpt readme/comparator differs"):
            gen.verify_offline_excerpts(mutated)
        bad_range = json.loads(self.bytes)
        bad_range["repository"]["files"]["readme"]["excerpts"]["no_tool"]["line_end"] = 999
        with self.assertRaisesRegex(ValueError, "offline excerpt readme/no_tool has invalid line range"):
            gen.verify_offline_excerpts(bad_range)
        extra_key = json.loads(self.bytes)
        extra_key["repository"]["files"]["readme"]["excerpts"]["stale"] = {"text": "x", "line_start": 1, "line_end": 1}
        with self.assertRaisesRegex(ValueError, "offline excerpt key set mismatch for 'readme'"):
            gen.verify_offline_excerpts(extra_key)
        bad_full = json.loads(self.bytes)
        bad_full["repository"]["files"]["challenge"]["text"] += " "
        with self.assertRaisesRegex(ValueError, "offline full text for 'challenge' does not match"):
            gen.verify_offline_excerpts(bad_full)
        missing = json.loads(self.bytes)
        missing["repository"]["files"].pop("runsh")
        with self.assertRaisesRegex(ValueError, "offline repository entry missing or mismatched for 'runsh'"):
            gen.verify_offline_excerpts(missing)

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_json = Path(tmpdir) / "m12_reading_proof.json"
            tmp_json.write_bytes(self.bytes)
            self.assertEqual(gen.add_context(["--offline", "--reuse-checker"], out_path=tmp_json), 0)
            self.assertEqual(tmp_json.read_bytes(), self.bytes)
            no_ctx = json.loads(self.bytes)
            no_ctx.pop("context", None)
            tmp_json.write_text(json.dumps(no_ctx), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "--reuse-checker requires recorded context.leanchecker"):
                gen.add_context(["--offline", "--reuse-checker"], out_path=tmp_json)

        class _ProseExtractor(HTMLParser):
            VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
            PROSE_ATTRS = ("data-en", "data-es", "data-title-en", "data-title-es", "data-desc-en", "data-desc-es", "alt", "aria-label", "title")

            def __init__(self) -> None:
                super().__init__(convert_charrefs=True)
                self.skip_depth = 0
                self.chunks: list[str] = []

            def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
                t = tag.lower()
                if t in ("script", "style"):
                    self.skip_depth += 1
                    return
                if self.skip_depth == 0:
                    self.chunks.append(" ")
                    for k, v in attrs:
                        if k in self.PROSE_ATTRS and v:
                            self.chunks.append(f"\n{v}\n")

            def handle_endtag(self, tag: str) -> None:
                t = tag.lower()
                if t in ("script", "style") and self.skip_depth > 0:
                    self.skip_depth -= 1
                elif self.skip_depth == 0 and t not in self.VOID_TAGS:
                    self.chunks.append(" ")

            def handle_data(self, data: str) -> None:
                if self.skip_depth == 0 and data:
                    self.chunks.append(data)

        allow_path = ROOT / "data" / "m12-quoted-sources.allow"
        allow = [
            ln.strip()
            for ln in allow_path.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")
        ]
        self.assertEqual(len(allow), 4)
        neg = r"(?:\b(?:not|never|no|nothing|cannot|can't|doesn't|does not|did not|without|nor|neither|rather than|instead of|ni|sin|nada|ningún|ninguna|ninguno)\b[^.;:]{0,40})"
        sin_before = re.compile(r"\bsin(?:\s|\u00a0|&nbsp;|[*_])+$", re.I)
        err_pats = [
            r"\b(?:dis)?prov(?:e|es|ed|en|ing)\b",
            r"certif\w+",
            r"confirm\w*",
            r"guarantee\w*",
            r"annihilat\w+",
            r"irrefutabl\w+",
            r"definitive\w*",
            r"breakthrough\w*",
            r"first[- ]ever\b",
            r"revolutioniz\w*",
            r"revolucion\w*",
            r"sign alone",
            r"demuestra\w*",
            r"certific\w+",
            r"confirma\w*",
            r"garantiza\w*",
        ]
        pub_pats = [
            r"this session",
            r"in this conversation",
            r"council (?:seat|review|pass|round)",
            r"review round",
            r"HR[ _-]submission",
            r"CF (?:dad|mom|mum|father|mother|parent)",
            r"\bmy (?:son|daughter|child|kid)\b",
            r"\bemployer\b",
            r"\bembargo\b",
            r"speaker note",
        ]

        def scan_html_claims(html_doc: str, label: str) -> list[str]:
            ex = _ProseExtractor()
            ex.feed(html_doc)
            ex.close()
            leaked: list[str] = []
            for ln in "".join(ex.chunks).splitlines():
                for sent in re.split(r"(?<=[.!?;])\s+|\s\|\s", ln):
                    sent = sent.strip()
                    if not sent or any(a in sent for a in allow):
                        continue
                    for is_pub, pats in ((False, err_pats), (True, pub_pats)):
                        for pat in pats:
                            for m in re.finditer(pat, sent, flags=re.I):
                                before = sent[max(0, m.start() - 60):m.start()]
                                if not is_pub and re.search(neg + r"$", before, flags=re.I):
                                    continue
                                if m.group(0).lower() == "embargo" and sin_before.search(before):
                                    continue
                                leaked.append(f"{label} [{m.group(0)}]: {sent[:140]}")
            return leaked

        for lang, page in self.pages.items():
            self.assertEqual(scan_html_claims(page, lang), [])
        self.assertTrue(scan_html_claims('<div data-desc-en="Each mark proves the theorem."></div>', "planted_attr"))
        self.assertTrue(scan_html_claims("<p>Checked in this session.</p>", "planted_pub"))
        self.assertEqual(scan_html_claims("<script >var proves = 1;</script ><p>Sin embargo, sigue abierto.</p>", "clean_script"), [])


NODE_SCRIPT = r"""
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { createHash } from "node:crypto";
const [modPath, dataPath, want] = process.argv.slice(2);
const m = await import(pathToFileURL(modPath).href);
const bytes = readFileSync(dataPath);
const out = { hash: (await m.verifyBytes(bytes, want)).ok };
const data = JSON.parse(bytes.toString("utf8"));
out.clean = await m.recheck(data);
const wrong = JSON.parse(bytes.toString("utf8"));
wrong.chain.runs.stepA.theorems.stepC.axioms = ["propext"];
out.wrong = await m.recheck(wrong);
const tampered = Buffer.from(bytes);
tampered[100] = tampered[100] ^ 1;
out.tampered = (await m.verifyBytes(tampered, want)).ok;
// The data changed AND the page hash updated to match it: the hash check passes, the module's re-check must not.
const rehashed = Buffer.from(JSON.stringify(wrong, null, 1) + "\n", "utf8");
const rehashedSha = createHash("sha256").update(rehashed).digest("hex");
const vr = await m.verifyAndCheck(rehashed, rehashedSha);
out.rehashed = { error: vr.error, failures: vr.failures || [] };
// A file whose hash matches but whose shape is wrong: recheck() throws, and the page shows the error state.
const broken = Buffer.from('{"chain": {}}\n', "utf8");
out.crash = (await m.verifyAndCheck(broken, createHash("sha256").update(broken).digest("hex"))).error;
out.okCheck = (await m.verifyAndCheck(bytes, want)).error;
out.statuses = Object.fromEntries(Object.entries(data.chain.runs).map(([k, r]) =>
  [k, data.chain.theorems.map((n) => m.nodeStatus(r.theorems[n]))]));
out.live = m.liveText(data.chain.runs.stepA, data.chain.theorems, "en");
out.state = m.parseState("?state=stepB,read&t=0.4");
out.stateLinks = m.parseState("?state=links");
out.red = ["propext", "Classical.choice", "Quot.sound", "sorryAx", "nd._native.native_decide.ax_1_1"].map(m.isRed);
out.kinds = ["propext", "sorryAx", "nd._native.native_decide.ax_1_1", "myAxiom", "Foo.bar_ax", "native_looking"].map((a) => [m.classifyAxiom(a), m.isRed(a), m.isAmber(a)]);
out.parsed = {
  apostrophe: m.parseAxiomsDetailed("'h'' depends on axioms: [propext]\n'h''' does not depend on any axioms"),
  wrapped: m.parseAxiomsDetailed("'big' depends on axioms: [propext,\n  Classical.choice,\n  Quot.sound]\n'small' does not depend on any axioms"),
  unread: m.parseAxiomsDetailed("X.lean:1:0: warning: declaration uses `sorry`\n'odd' depends on axioms (garbled)\n'ok' does not depend on any axioms"),
};
out.FS = m.FS;
out.schedule = m.koSchedule([false, false, true]);
out.scheduleCapped = m.koSchedule(Array(10).fill(true));
out.linkCounts = m.linkCounts(data);

// A minimal fake DOM (set after the import, so the module does not boot itself) to run the drawing code.
let animateCalls = 0;
class El {
  constructor(tag) { this.tagName = tag; this.attrs = {}; this.children = []; this.anims = []; this.listeners = {}; this.textContent = ""; this.cls = new Set(); }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  hasAttribute(k) { return k in this.attrs; }
  removeAttribute(k) { delete this.attrs[k]; }
  append(...kids) { this.children.push(...kids); }
  replaceChildren(...kids) { this.children = kids; }
  animate(keyframes, opts) { animateCalls += 1; const a = { keyframes, opts, pause() {} }; this.anims.push(a); return a; }
  addEventListener(type, fn) { (this.listeners[type] = this.listeners[type] || []).push(fn); }
  click() { (this.listeners.click || []).forEach((fn) => fn({})); }
  get classList() { const s = this.cls; return { toggle: (c, on) => (on ? s.add(c) : s.delete(c)), add: (c) => s.add(c) }; }
  querySelector(sel) { return this.sub ? this.sub[sel] || null : null; }
}
let reduce = false;
globalThis.document = {
  createElementNS: (ns, tag) => new El(tag), createElement: (tag) => new El(tag), createTextNode: (text) => ({ text }),
  documentElement: { lang: "en", classList: { add() {} } },
};
globalThis.window = { matchMedia: () => ({ matches: reduce }), location: { search: "" }, addEventListener() {} };
const walk = (el, acc = []) => { if (el && el.tagName) { acc.push(el); el.children.forEach((c) => walk(c, acc)); } return acc; };
const textOf = (el) => el.children.map((c) => (c.text !== undefined ? c.text : textOf(c))).join("");
const stage = (kind) => { const s = new El("div"); for (const k of ["data-title-en", "data-desc-en"]) s.setAttribute(k, kind + " " + k); return s; };
const fontSizes = (el) => walk(el).filter((e) => e.getAttribute("font-size") !== null).map((e) => Number(e.getAttribute("font-size")));
out.minFont = {};

const chain = stage("chain");
out.draw = { badges: {}, anims: {} };
m.drawChain(chain, data, { ko: "none" }, false);
for (const ko of ["stepA", "stepB", "none"]) {
  const anims = m.drawChain(chain, data, { ko }, true);
  out.draw.anims[ko] = anims.map((a) => ({ delay: a.opts.delay, duration: a.opts.duration, easing: a.opts.easing }));
  const els = walk(chain.children[0]);
  out.draw.badges[ko] = Object.fromEntries(els.filter((e) => e.getAttribute("data-node")).map((g) =>
    [g.getAttribute("data-node"), [g.getAttribute("data-status"), walk(g).filter((e) => e.getAttribute("data-badge")).map((b) => b.getAttribute("data-badge"))]]));
  out.draw.edges = out.draw.edges || {};
  out.draw.edges[ko] = els.filter((e) => e.getAttribute("data-edge")).map((e) => e.getAttribute("data-edge"));
}
out.minFont.chain = Math.min(...fontSizes(chain.children[0]));
const svgRoot = chain.children[0];
out.draw.named = svgRoot.getAttribute("role") === "img" && svgRoot.children[0].tagName === "title" && svgRoot.children[1].tagName === "desc"
  && textOf(svgRoot.children[0]) === "chain data-title-en";
out.draw.aria = [svgRoot.getAttribute("aria-labelledby"), svgRoot.getAttribute("aria-describedby")];
const labels = stage("labels");
m.drawLabels(labels, data);
out.minFont.labels = Math.min(...fontSizes(labels.children[0]));
out.draw.labelBadges = walk(labels.children[0]).filter((e) => e.getAttribute("data-badge")).map((b) => [b.getAttribute("data-row"), b.getAttribute("data-badge"), b.getAttribute("class")]);
out.draw.labelWords = walk(labels.children[0]).filter((e) => e.getAttribute("data-axiom-word")).map((e) => [e.getAttribute("data-axiom-word"), textOf(e)]);
out.draw.labelUnreadReal = walk(labels.children[0]).filter((e) => e.getAttribute("data-unread")).length;
// Planted: an author-declared axiom (amber, with its words) and a line Lean printed that cannot be read.
const planted = JSON.parse(bytes.toString("utf8"));
planted.labels.rows.push({ name: "uses_my_axiom", axioms: ["propext", "myAxiom"] });
planted.labels.output += "\n'uses_my_axiom' depends on axioms: [propext, myAxiom]\n'garbled' depends on axioms [no colon]";
const labels2 = stage("labels");
m.drawLabels(labels2, planted);
const l2 = walk(labels2.children[0]);
out.draw.amber = {
  badges: l2.filter((e) => e.getAttribute("data-row") === "uses_my_axiom").map((b) => [b.getAttribute("data-badge"), b.getAttribute("class")]),
  words: l2.filter((e) => e.getAttribute("data-axiom-word") === "author").map(textOf),
  unread: l2.filter((e) => e.getAttribute("data-unread")).map((e) => e.getAttribute("data-unread")),
  unreadTitle: l2.filter((e) => e.getAttribute("data-part") === "unread-title").map(textOf),
};
const strip = stage("strip");
out.draw.stripHidden = m.drawStrip(strip, data, false, true).length;
const anims = m.drawStrip(strip, data, true, true);
const sEls = walk(strip.children[0]);
out.minFont.strip = Math.min(...fontSizes(strip.children[0]));
out.draw.strip = {
  anims: anims.map((a) => a.opts.duration),
  bars: sEls.filter((e) => e.getAttribute("class") === "m12p-bar").map((e) => [Number(e.getAttribute("data-value")), Number(e.getAttribute("height"))]),
  ticks: sEls.filter((e) => e.getAttribute("class") === "m12p-tick").length,
  on: sEls.filter((e) => e.getAttribute("data-on") === "true").map((e) => Number(e.getAttribute("data-x"))),
};
// Context figures: what is drawn equals the data.
const tl = stage("timeline");
out.draw.timelineHidden = m.drawTimeline(tl, data, false, true).length;
out.draw.timelineAnims = m.drawTimeline(tl, data, true, true).length;
const tlEls = walk(tl.children[0]);
out.minFont.timeline = Math.min(...fontSizes(tl.children[0]));
out.draw.timeline = tlEls.filter((e) => e.getAttribute("data-event")).map((e) => [e.getAttribute("data-event"), e.getAttribute("data-kind")]);
out.draw.timelineMarks = tlEls.filter((e) => e.getAttribute("data-kind") && (e.tagName === "circle" || e.tagName === "rect")).map((e) => [e.tagName, e.getAttribute("data-kind")]);
out.draw.timelineLinks = tlEls.filter((e) => e.getAttribute("data-link")).map((e) => e.getAttribute("data-link"));
const sc = stage("scale");
m.drawScale(sc, data);
out.minFont.scale = Math.min(...fontSizes(sc.children[0]));
const scEls = walk(sc.children[0]);
out.draw.scale = scEls.filter((e) => e.getAttribute("data-scale")).map((e) => [e.getAttribute("data-scale"), Number(e.getAttribute("data-value"))]);
out.draw.scaleEllipsis = scEls.some((e) => e.children.some((c) => typeof c.text === "string" && c.text.includes("…")));
// Label blocks on the ruler never overlap: each value line sits below the previous label's last line.
out.draw.scaleBlocks = scEls.filter((e) => e.getAttribute("data-scale")).map((g) => {
  const texts = walk(g).filter((e) => e.tagName === "text");
  const value = texts[0];
  const desc = texts[1];
  const lines = desc.children.length;
  return [Number(value.getAttribute("y")), Number(desc.getAttribute("y")) + (lines - 1) * 15];
});
const pe = stage("people");
pe.setAttribute("data-describedby", "m12p-people-list");
m.drawPeople(pe, data);
const peEls = walk(pe.children[0]);
out.minFont.people = Math.min(...fontSizes(pe.children[0]));
out.draw.peopleDescribed = pe.children[0].getAttribute("aria-describedby");
out.draw.people = peEls.filter((e) => e.getAttribute("data-person")).map((e) => [e.getAttribute("data-person"), e.getAttribute("data-shape")]);
out.draw.peopleMarkSizes = [...new Set(peEls.filter((e) => /m12p-pmark /.test(e.getAttribute("class") || "")).map((e) => e.tagName === "circle" ? 2 * Number(e.getAttribute("r")) : Number(e.getAttribute("width"))))];
out.draw.peopleEdges = peEls.filter((e) => e.getAttribute("data-edge")).map((e) => e.getAttribute("data-edge"));
const tr = stage("trust");
const lay = m.drawTrust(tr, data);
const trEls = walk(tr.children[0]);
out.minFont.trust = Math.min(...fontSizes(tr.children[0]));
out.draw.trust = trEls.filter((e) => e.getAttribute("data-trust")).map((e) => [e.getAttribute("data-trust"), e.getAttribute("data-value")]);
out.draw.trustWords = Object.fromEntries(trEls.filter((e) => e.getAttribute("data-trust")).map((g) => [g.getAttribute("data-trust"), textOf(walk(g).find((e) => e.tagName === "text"))]));
const note = trEls.find((e) => e.getAttribute("data-part") === "trust-note");
const vb = tr.children[0].getAttribute("viewBox").split(" ").map(Number);
out.draw.trustFit = { height: vb[3], noteLastY: Number(note.getAttribute("y")) + (note.children.length - 1) * 17, lay };
out.draw.trustHeads = trEls.filter((e) => /^trust-(head|num)$/.test(e.getAttribute("data-part") || "")).map(textOf);
const cr = stage("criteria");
m.drawCriteria(cr, data);
out.minFont.criteria = Math.min(...fontSizes(cr.children[0]));
const crEls = walk(cr.children[0]);
out.draw.criteriaLinks = crEls.filter((e) => e.getAttribute("data-link")).map((e) => e.getAttribute("data-link"));
out.draw.criteriaEnds = crEls.filter((e) => e.getAttribute("data-link")).map((e) => e.getAttribute("d").split(" ").slice(-1)[0] + "|" + e.getAttribute("d").split(" ")[1]);
const la = stage("lanes");
m.drawLanes(la, data);
out.minFont.lanes = Math.min(...fontSizes(la.children[0]));
const laEls = walk(la.children[0]);
out.draw.lanes = laEls.filter((e) => e.getAttribute("data-lc")).map((e) => e.getAttribute("data-lc"));
out.draw.lanesText = laEls.filter((e) => e.getAttribute("data-lc")).map((g) => walk(g).filter((e) => e.tagName === "tspan").map(textOf).join(" "));
// Legend strips: words for every mark the figure draws.
out.legend = {};
for (const fig of ["timeline", "people", "trust", "scale"]) {
  const el = new El("div");
  const keys = m.legendStrip(el, fig, "es");
  out.legend[fig] = { keys, words: walk(el).filter((e) => e.tagName === "span").map((e) => e.textContent) };
}
// Planted defects in the context must fail the browser re-check.
const ctxFails = async (fn) => { const d = JSON.parse(bytes.toString("utf8")); fn(d); return (await m.recheck(d)).failures; };
out.plantedCtx = {
  credit: await ctxFails((d) => { d.context.credits[0].sources = []; }),
  number: await ctxFails((d) => { d.context.scale.find((s) => s.id === "modules").value = 60476; }),
  careful: await ctxFails((d) => { d.context.timeline[0].careful.en = ""; }),
  url: await ctxFails((d) => { d.context.timeline[1].where = "not a link"; }),
  checker: await ctxFails((d) => { d.context.leanchecker.runs[0].exit = 1; }),
  edge: await ctxFails((d) => { d.context.people.edges[0].to = "nobody"; }),
  copyright: await ctxFails((d) => { d.context.credit_lines.flt.en = d.context.credit_lines.flt.en.replace("Anthropic, PBC", "Anthropic"); }),
  moveOrder: await ctxFails((d) => { const a = d.context.moves[0]; d.context.moves[0] = d.context.moves[1]; d.context.moves[1] = a; }),
};

// mountFigures on a fake page, with motion allowed and with reduced motion.
function fakePage() {
  const sub = {};
  const kinds = ["chain", "labels", "strip", "timeline", "criteria", "lanes", "scale", "trust", "people"];
  for (const k of kinds) sub[`[data-m12-fig="${k}"]`] = stage(k);
  for (const k of ["chain", "strip", "timeline"]) sub[`[data-m12-live="${k}"]`] = new El("p");
  sub['[data-m12-console="chain"] code'] = new El("code");
  const ko = ["none", "stepA", "stepB"].map((k) => { const b = new El("button"); b.setAttribute("data-m12-ko", k); return b; });
  const read = new El("button");
  const rings = new El("button");
  sub["[data-m12-read]"] = read;
  sub["[data-m12-rings]"] = rings;
  const status = new El("p");
  const statusText = new El("span");
  status.sub = { "[data-m12-status-text]": statusText };
  sub["[data-m12-status]"] = status;
  const legends = ["timeline", "people", "trust", "scale"].map((f) => { const e = new El("div"); e.setAttribute("data-m12-legend", f); return e; });
  const tourLinks = ["m12p-fig-timeline", "m12p-fig-knockout", "m12p-fig-misstated", "m12p-fig-checkers"].map((id) => { const a = new El("a"); a.setAttribute("data-m12-tour-link", id); return a; });
  const all = { "[data-m12-ko]": ko, "[data-m12-legend]": legends, "[data-m12-tour-link]": tourLinks };
  const root = new El("section");
  root.sub = sub;
  root.querySelectorAll = (sel) => all[sel] || [];
  return { root, sub, ko, read, rings, statusText, legends, tourLinks };
}
function run(reduced) {
  reduce = reduced;
  animateCalls = 0;
  const p = fakePage();
  m.mountFigures(p.root, data, out.clean.checked);
  const tourState = () => p.tourLinks.map((a) => [a.getAttribute("data-m12-tour-link"), a.cls.has("is-active"), a.getAttribute("aria-current")]);
  const res = { afterLoad: animateCalls, tourInit: tourState() };
  p.tourLinks[2].click();
  res.tourAfterClick = tourState();
  m.bindTourNav(p.root).setActive("m12p-fig-people");
  res.tourDeepLink = tourState();
  res.liveOnLoad = ["chain", "strip", "timeline"].map((k) => p.sub[`[data-m12-live="${k}"]`].textContent);
  res.status = p.statusText.textContent;
  const strip = walk(p.sub['[data-m12-fig="strip"]'].children[0]);
  res.readDrawn = strip.filter((e) => e.getAttribute("data-on") === "true").map((e) => Number(e.getAttribute("data-x")));
  res.linksDrawn = walk(p.sub['[data-m12-fig="timeline"]'].children[0]).filter((e) => e.getAttribute("data-link")).length;
  res.legendItems = p.legends.map((e) => walk(e).filter((x) => x.getAttribute("data-legend")).length);
  p.ko[1].click();
  res.afterClick = animateCalls;
  res.chainAfterClick = walk(p.sub['[data-m12-fig="chain"]'].children[0]).filter((e) => e.getAttribute("data-node")).map((e) => e.getAttribute("data-status"));
  res.liveAfterClick = p.sub['[data-m12-live="chain"]'].textContent;
  p.rings.click();
  res.timelineLive = p.sub['[data-m12-live="timeline"]'].textContent;
  res.afterAll = animateCalls;
  return res;
}
out.mountMotion = run(false);
out.mountReduced = run(true);
console.log(JSON.stringify(out));
"""

NODE = shutil.which("node")
if NODE is None:
    # A skipped browser-logic suite must be visible in the output, not only in the skip count.
    print("WARNING: node is not installed; tests.test_m12_reading_proof.BrowserLogicUnderNode (the module's own "
          "re-check, drawing, motion and reduced-motion tests) is SKIPPED.", file=sys.stderr)


@unittest.skipIf(NODE is None, "node is not installed: the browser-logic suite did not run")
class BrowserLogicUnderNode(unittest.TestCase):
    """The module's pure functions, drawing code and mountFigures() run under node with a fake DOM."""

    @classmethod
    def setUpClass(cls) -> None:
        with tempfile.TemporaryDirectory() as d:
            script = Path(d) / "check.mjs"
            script.write_text(NODE_SCRIPT, encoding="utf-8")
            r = subprocess.run(
                [NODE, str(script), str(MODULE), str(DATA), hashlib.sha256(DATA.read_bytes()).hexdigest()],
                capture_output=True, text=True, encoding="utf-8", timeout=60,
            )
        if r.returncode != 0:
            raise AssertionError(r.stderr)
        cls.out = json.loads(r.stdout)

    def test_hash_and_recheck_pass_on_the_real_file(self):
        self.assertTrue(self.out["hash"])
        self.assertEqual(self.out["clean"]["failures"], [])
        self.assertGreaterEqual(self.out["clean"]["checked"], 60)
        self.assertIsNone(self.out["okCheck"])

    def test_planted_defects_fail_in_the_browser_logic(self):
        self.assertFalse(self.out["tampered"])
        self.assertIn("stepA/stepC: axioms", self.out["wrong"]["failures"])

    def test_page_hash_updated_with_tampered_data_is_caught_by_the_module(self):
        # The page's SHA-256 was updated to the tampered file, so the hash check passes; the re-check still fails.
        self.assertEqual(self.out["rehashed"]["error"], "recheck")
        self.assertIn("stepA/stepC: axioms", self.out["rehashed"]["failures"])

    def test_recheck_crash_shows_the_error_state(self):
        self.assertEqual(self.out["crash"], "crash")

    def test_status_live_text_and_state_hook(self):
        self.assertEqual(self.out["statuses"], {
            "none": ["stands", "stands", "stands"],
            "stepA": ["removed", "breaks", "gap"],
            "stepB": ["stands", "removed", "breaks"],
        })
        self.assertIn("stepC gets no error of its own, yet its label now reads sorryAx", self.out["live"])
        self.assertEqual(self.out["state"], {"ko": "stepB", "read": True, "links": False, "t": 0.4})
        self.assertEqual(self.out["stateLinks"]["links"], True)
        self.assertEqual(self.out["red"], [False, False, False, True, True])

    def test_knockout_motion_timing(self):
        # Each step: an optional 400 ms edge draw, then a 160 ms badge crossfade; the cascade never passes 2 s.
        s = self.out["schedule"]
        self.assertEqual([(x["edgeDur"], x["badgeDur"]) for x in s], [(0, 160), (0, 160), (400, 160)])
        self.assertEqual(s[-1]["end"], 880)
        self.assertLessEqual(self.out["scheduleCapped"][-1]["end"], 2000 + 1e-6)

    def test_drawn_badges_edges_and_strip_equal_the_data(self):
        data = json.loads(DATA.read_bytes())
        draw = self.out["draw"]
        self.assertTrue(draw["named"], "the drawn SVG has role=img, a <title> and a <desc> from the page")
        self.assertEqual(draw["aria"], ["m12p-chain-svg-t", "m12p-chain-svg-d"], "the long description is in aria-describedby")
        for ko, run in data["chain"]["runs"].items():
            for name, t in run["theorems"].items():
                want = t["axioms"] if t["axioms"] else (["not in the file"] if t["axioms"] is None else ["no axioms"])
                self.assertEqual(draw["badges"][ko][name], [section.node_status(t), want], f"{ko}/{name}")
            edges = sorted(f"{u}->{n}" for n, t in run["theorems"].items() for u in (t["uses"] or []))
            self.assertEqual(sorted(draw["edges"][ko]), edges, ko)
        # One propagation, top to bottom: three badges change and one edge (stepB->stepC) draws in before its badge.
        anims = draw["anims"]["stepA"]
        self.assertEqual(len(anims), 4)
        self.assertEqual([a["delay"] for a in anims], sorted(a["delay"] for a in anims))
        self.assertTrue(all(a["easing"] == "cubic-bezier(.2,0,0,1)" for a in anims))
        self.assertLessEqual(max(a["delay"] + a["duration"] for a in anims), 2000)
        rows = data["labels"]["rows"] + [{"name": "looks_like_x_is_five", "axioms": data["misstated"]["statement"]["axioms"]}]
        want = [[r["name"], a, "m12p-badge is-red" if section.is_red(a) else "m12p-badge"] for r in rows for a in (r["axioms"] or ["no axioms"])]
        self.assertEqual(draw["labelBadges"], [[r, a, c if a != "no axioms" else "m12p-badge"] for r, a, c in want])
        pairs = data["misstated"]["values"]["pairs"]
        strip = draw["strip"]
        self.assertEqual(draw["stripHidden"], 0, "the hidden row does not animate")
        self.assertEqual(strip["anims"], [150], "the row Lean read appears in one 150 ms fade")
        self.assertEqual(strip["bars"], [[v, v * 12] for _, v in pairs if v > 0], "only nonzero values get bars")
        self.assertEqual(strip["ticks"], sum(1 for _, v in pairs if v == 0), "zero is a tick, not a tall bar")
        self.assertEqual(sorted(strip["on"]), sorted(data["misstated"]["values"]["meant"] + data["misstated"]["values"]["read"]))

    def test_context_figures_draw_the_data(self):
        data = json.loads(DATA.read_bytes())
        ctx = data["context"]
        draw = self.out["draw"]
        drawn = [t for t in ctx["timeline"] if t["drawn"]]
        self.assertEqual(draw["timeline"], [[t["id"], t["kind"]] for t in drawn], "oldest first, as in the data")
        shapes = {"claim": "circle", "check": "circle", "toolfix": "rect"}
        self.assertEqual(draw["timelineMarks"], [[shapes[t["kind"]], t["kind"]] for t in drawn])
        self.assertEqual(draw["timelineHidden"], 0, "nothing moves until the button is pressed")
        links = sorted(f"{t['id']}->{t['checks']}" for t in drawn if t.get("checks"))
        self.assertEqual(sorted(draw["timelineLinks"]), links)
        self.assertEqual(draw["timelineAnims"], len(links), "one draw-in per check-to-claim line, once")
        self.assertEqual(self.out["linkCounts"], {"checks": len(links), "claims": len({t["checks"] for t in drawn if t.get("checks")})})
        self.assertEqual(sorted(draw["scale"]), sorted([s["id"], s["value"]] for s in ctx["scale"]))
        self.assertFalse(draw["scaleEllipsis"], "no ruler label is cut with an ellipsis")
        blocks = draw["scaleBlocks"]
        for (v1, last1), (v2, _) in zip(blocks, blocks[1:]):
            self.assertGreater(v2 - 12, last1, "a ruler label overlaps the one above it")
        self.assertEqual(draw["people"], [[n["id"], n["shape"]] for n in ctx["people"]["nodes"]])
        self.assertEqual(draw["peopleMarkSizes"], [16], "every node is drawn the same size")
        self.assertIn("m12p-people-list", draw["peopleDescribed"].split())
        self.assertEqual(sorted(draw["peopleEdges"]), sorted(f"{e['from']}->{e['to']}" for e in ctx["people"]["edges"]))
        want = [[f"{r['id']}/{c['id']}", r["cells"][c["id"]]["value"]] for r in ctx["trust"]["rows"] for c in ctx["trust"]["columns"] if c["id"] != "who"]
        self.assertEqual(draw["trust"], want)
        self.assertEqual(sorted(draw["criteriaLinks"]), sorted(f"{c['n']}->{mv}" for c in ctx["criteria"] for mv in c["moves"]))
        self.assertFalse(any(x.startswith("2->") for x in draw["criteriaLinks"]), "criterion 2 has no move: no connector")
        self.assertEqual(len(set(draw["criteriaEnds"])), len(draw["criteriaEnds"]), "no two connectors share both ends")
        self.assertEqual(draw["lanes"], [r["label"] for r in ctx["leanchecker"]["runs"]])
        for r, shown in zip(ctx["leanchecker"]["runs"], draw["lanesText"]):
            self.assertEqual(shown, " ".join(r["output"].split()), "every printed line is drawn whole")

    def test_trust_card_words_heads_and_fit(self):
        draw = self.out["draw"]
        words = {"yes": "yes", "partial": "inpart", "no": "no", "not stated": "notstated"}
        data = json.loads(DATA.read_bytes())
        svg_cols = [c for c in data["context"]["trust"]["columns"] if c["id"] != "who"]
        for r in data["context"]["trust"]["rows"]:
            for c in svg_cols:
                self.assertEqual(draw["trustWords"][f"{r['id']}/{c['id']}"], words[r["cells"][c["id"]]["value"]])
        fit = draw["trustFit"]
        self.assertLess(fit["noteLastY"] + 4, fit["height"], "the wrapped key fits inside the viewBox")
        heads = draw["trustHeads"]
        self.assertEqual(len(heads), 5 + 5, "a word above each column number, then the number")
        self.assertEqual(heads[1::2], ["1", "2", "3", "4", "5"])
        self.assertFalse(any(h.isdigit() for h in heads[0::2]), "each column head is a word, not only a digit")

    def test_axiom_colors_words_and_parsing(self):
        # Standard: neutral. sorryAx and native: red. Any other axiom: amber, "an extra assumption declared by the author".
        self.assertEqual(self.out["kinds"], [["standard", False, False], ["gap", True, False], ["native", True, False],
                                             ["author", False, True], ["author", False, True], ["author", False, True]])
        p = self.out["parsed"]
        self.assertEqual(p["apostrophe"]["found"], {"h'": ["propext"], "h''": []})
        self.assertEqual(p["wrapped"]["found"], {"big": ["propext", "Classical.choice", "Quot.sound"], "small": []})
        self.assertEqual(p["wrapped"]["unread"], [])
        self.assertEqual(p["unread"]["found"], {"ok": []})
        self.assertEqual(p["unread"]["unread"], ["'odd' depends on axioms (garbled)"], "unreadable lines are kept verbatim")
        draw = self.out["draw"]
        self.assertIn(["gap", "unfinished: a gap"], draw["labelWords"])
        self.assertIn(["native", "trusts compiled code"], draw["labelWords"])
        self.assertEqual(draw["labelUnreadReal"], 0, "the real Lean output has no unreadable axiom line")
        amber = draw["amber"]
        self.assertEqual(amber["badges"], [["propext", "m12p-badge"], ["myAxiom", "m12p-badge is-amber"]])
        self.assertEqual(amber["words"], ["an extra assumption declared by the author"])
        self.assertEqual(amber["unread"], ["'garbled' depends on axioms [no colon]"])
        self.assertEqual(amber["unreadTitle"], ["I could not read this line"])

    def test_no_svg_text_below_12_units(self):
        self.assertEqual(self.out["FS"], {"small": 13.5, "body": 14.5, "title": 15.5})
        for fig, size in self.out["minFont"].items():
            self.assertGreaterEqual(size, 13.5, fig)

    def test_legend_strips_name_every_mark(self):
        for fig, got in self.out["legend"].items():
            with self.subTest(figure=fig):
                self.assertTrue(got["keys"])
                self.assertEqual(len(got["words"]), len(got["keys"]))
                self.assertTrue(all(w.strip() for w in got["words"]), "every swatch carries a word")

    def test_mount_motion_and_reduced_motion(self):
        mo, rd = self.out["mountMotion"], self.out["mountReduced"]
        # Nothing moves on load, with or without reduced motion; one announcement on load (the status line).
        self.assertEqual(mo["afterLoad"], 0)
        self.assertEqual(mo["liveOnLoad"], ["", "", ""], "no live region speaks on load")
        self.assertIn("data file hash matches", mo["status"])
        self.assertGreater(mo["afterClick"], 0, "a knockout click starts the propagation")
        self.assertEqual([x[1:] for x in mo["tourInit"]], [[True, "location"], [False, None], [False, None], [False, None]])
        self.assertEqual([x[1:] for x in mo["tourAfterClick"]], [[False, None], [False, None], [True, "location"], [False, None]])
        self.assertEqual([x[1:] for x in mo["tourDeepLink"]], [[False, None], [False, None], [False, None], [True, "location"]])
        # Round-2 self-description, Spanish completeness, and accuracy regressions
        for lang, page in (("en", PAGES["en"].read_text(encoding="utf-8")), ("es", PAGES["es"].read_text(encoding="utf-8"))):
            self.assertIn("26 min", page.lower(), lang)
            self.assertIn('data-m12-tour-nav', page, lang)
            self.assertNotIn('class="tp-audio-scope', page, lang)
            self.assertNotIn("II.4 · ML-KEM Counterfactual", page, lang)
            self.assertNotIn('data-m12-status role="status"', page, lang)
            self.assertNotIn("”environment hacking”", page, lang)
            self.assertNotIn("{'en':", page, lang)
        es_page = PAGES["es"].read_text(encoding="utf-8")
        self.assertIn('aria-label="Secciones de este ensayo"', es_page)
        shown_es = re.sub(r"<[^>]+>", " ", es_page)
        for leaked in ("publicado not stated", "licencia: not stated", "Sobre quiénes se apoya", ": The Lean proof",
                       "Lean and the Lean FRO", "the maintainers listed at"):
            self.assertNotIn(leaked, shown_es, leaked)
        self.assertIsNone(re.search(r"(?<!About )the Lean FRO", shown_es))
        self.assertIn("En quiénes se apoya", shown_es)
        self.assertIn("La demostración en Lean", shown_es)
        self.assertIn("Nota de Fermat", shown_es)
        self.assertIn("Agentes de IA", shown_es)
        self.assertIn("lema de elevación", shown_es)
        self.assertIn("Cómo leer una demostración verificada por máquina", es_page)
        ctx = json.loads(DATA.read_bytes())["context"]
        mathlib_node = next(n for n in ctx["people"]["nodes"] if n["id"] == "mathlib")
        flt_reg = next(n for n in ctx["people"]["nodes"] if n["id"] == "flt_regular")
        self.assertNotIn("2017–2026", json.dumps(mathlib_node, ensure_ascii=False))
        self.assertIn("2021-10-25", flt_reg["year"]["en"])
        eth_oai = next(t for t in ctx["timeline"] if t["id"] == "eth_openai")
        vp_tl = next(t for t in ctx["timeline"] if t["id"] == "vpvnp")
        kernels_tl = next(t for t in ctx["timeline"] if t["id"] == "kernels")
        self.assertNotIn("has not yet reported", eth_oai["careful"]["en"])
        self.assertIn("history.md", vp_tl["careful"]["en"])
        self.assertIn("lean4lean", kernels_tl["line"]["en"])
        self.assertIn("four small patches of our own", next(r for r in ctx["trust"]["rows"] if r["id"] == "flt")["cells"]["second"]["text"]["en"])
        # Reduced motion: no animation is ever started, and the end states are drawn at once.
        self.assertEqual((rd["afterLoad"], rd["afterClick"], rd["afterAll"]), (0, 0, 0))
        data = json.loads(DATA.read_bytes())
        self.assertEqual(sorted(rd["readDrawn"]), sorted(data["misstated"]["values"]["meant"] + data["misstated"]["values"]["read"]))
        self.assertGreater(rd["linksDrawn"], 0)
        self.assertEqual(rd["chainAfterClick"], ["removed", "breaks", "gap"])
        self.assertIn("stepA removed", rd["liveAfterClick"])
        self.assertEqual(rd["legendItems"], [4, 4, 4, 2])

    def test_timeline_live_text_comes_from_the_data(self):
        lc = self.out["linkCounts"]
        words = ["no", "one", "two", "three", "four", "five", "six"]
        text = self.out["mountMotion"]["timelineLive"]
        self.assertIn(f"{words[lc['checks']]} checks", text)
        self.assertIn(f"on {words[lc['claims']]} claims", text)

    def test_planted_context_defects_fail_in_the_browser_logic(self):
        planted = self.out["plantedCtx"]
        for key, needle in (("credit", "credit "), ("number", "scale modules"), ("careful", "careful line"),
                            ("url", "date and link"), ("checker", "leanchecker default"), ("edge", "edge "),
                            ("copyright", "credit line: copyright"), ("moveOrder", "moves: numbered")):
            with self.subTest(planted=key):
                self.assertTrue(any(needle in f for f in planted[key]), planted[key])

    def test_unified_axiom_parser_parity_and_planted_defect(self):
        mod_text = MODULE.read_text(encoding="utf-8")
        self.assertIn('from "./math-reading-tools.mjs"', mod_text)
        self.assertIn("parseAxiomLines", mod_text)
        self.assertNotIn("const NATIVE_RE", mod_text)
        self.assertNotIn("const AXIOM_LINE_RE", mod_text)

        tools_mod = SRC / "modules" / "math-reading-tools.mjs"
        tools_data = SRC / "data" / "math_reading_tools.json"
        probe = r"""
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

const [m12Url, toolsUrl, m12DataPath, toolsDataPath] = process.argv.slice(1);
const m12 = await import(pathToFileURL(m12Url).href);
const tools = await import(pathToFileURL(toolsUrl).href);
const m12Data = JSON.parse(readFileSync(m12DataPath, "utf8"));
const toolsData = JSON.parse(readFileSync(toolsDataPath, "utf8")).payload;

const ROLE_TO_KIND = {
  toneNeutralLabel: "standard",
  toneSorryLabel: "gap",
  toneCompilerLabel: "native",
  toneCustomLabel: "author",
};

const MESSAGE_RE = /^[\w./-]+\.lean:\d+:\d+: /;

function expectedUnread(unrecognized) {
  const out = [];
  let inBrokenWrap = false;
  for (const line of unrecognized) {
    if (!line.trim() || MESSAGE_RE.test(line)) {
      inBrokenWrap = false;
      continue;
    }
    if (inBrokenWrap && /^\s+\S/.test(line)) {
      out.push(line);
      continue;
    }
    inBrokenWrap = false;
    if (/^'/.test(line) || /axiom/i.test(line)) {
      out.push(line);
      if (/^'.+' depends on axioms: \[/.test(line)) inBrokenWrap = true;
    }
  }
  return out;
}

function compareParity(cases, classifyFn = m12.classifyAxiom, parseFn = m12.parseAxiomsDetailed) {
  const diffs = [];
  for (const c of cases) {
    const tOut = tools.parseAxiomLines(c.output);
    const mOut = parseFn(c.output);
    const pOnly = parseFn === m12.parseAxiomsDetailed ? m12.parseAxioms(c.output) : mOut.found;
    const tFound = Object.fromEntries(tOut.theorems.map((t) => [t.theorem, t.axioms.map((a) => a.name)]));
    if (JSON.stringify(tFound) !== JSON.stringify(mOut.found)) {
      diffs.push(`found mismatch in ${c.id}: ${JSON.stringify(tFound)} vs ${JSON.stringify(mOut.found)}`);
    }
    if (JSON.stringify(mOut.found) !== JSON.stringify(pOnly)) {
      diffs.push(`parseAxioms mismatch in ${c.id}`);
    }
    const wantUnread = expectedUnread(tOut.unrecognized);
    if (JSON.stringify(wantUnread) !== JSON.stringify(mOut.unread)) {
      diffs.push(`unread mismatch in ${c.id}: ${JSON.stringify(wantUnread)} vs ${JSON.stringify(mOut.unread)}`);
    }
    for (const th of tOut.theorems) {
      for (const ax of th.axioms) {
        const wantKind = ROLE_TO_KIND[tools.classifyAxiom(ax.name).roleKey];
        const gotKind = classifyFn(ax.name);
        if (wantKind !== gotKind) {
          diffs.push(`kind mismatch for ${ax.name} in ${c.id}: ${wantKind} vs ${gotKind}`);
        }
        if (classifyFn === m12.classifyAxiom) {
          if (m12.isRed(ax.name) !== (wantKind === "gap" || wantKind === "native")) {
            diffs.push(`isRed mismatch for ${ax.name}`);
          }
          if (m12.isAmber(ax.name) !== (wantKind === "author")) {
            diffs.push(`isAmber mismatch for ${ax.name}`);
          }
        }
      }
    }
  }
  return diffs;
}

const omegaOut = m12Data.chain.omega_variant ? [{ id: "m12/chain/omega_variant", output: m12Data.chain.omega_variant.output }] : [];
const cases = [
  ...toolsData.axiom_cases.map((c) => ({ id: `tools/${c.id}`, output: c.output })),
  { id: "m12/labels", output: m12Data.labels.output },
  { id: "m12/misstated", output: m12Data.misstated.statement.output },
  ...Object.entries(m12Data.chain.runs).map(([k, r]) => ({ id: `m12/chain/${k}`, output: r.output })),
  ...omegaOut,
  { id: "edge/guillemets_and_natives", output: "'e1' depends on axioms: [propext, «a, b», alternative_choice, foo._native.bv_decide.ax_1_2, foo._native.Lean.Elab.ax_1]\n'e2' does not depend on any axioms" },
  { id: "edge/native_negative_and_legacy", output: "'e3' depends on axioms: [native_looking, x._native..ax_1, x._native.tactic.ax_foo, Lean.ofReduceBool, Lean.trustCompiler, sorryAx, Quot.sound, Classical.choice]" },
  { id: "edge/unclosed_wrap_and_garbled", output: "'big' depends on axioms: [propext,\n  Classical.choice,\n  Quot.sound\n'garbled' depends on axioms (no colon)\nX.lean:2:1: warning: declaration uses `sorry`\n'ok' does not depend on any axioms" },
];

const parityDiffs = compareParity(cases);
const plantedClassDiffs = compareParity(
  [{ id: "planted_class", output: "'p' depends on axioms: [myAxiom]" }],
  () => "standard",
  m12.parseAxiomsDetailed
);
const plantedParseDiffs = compareParity(
  [{ id: "planted_parse", output: "'p' depends on axioms: [propext]" }],
  m12.classifyAxiom,
  () => ({ found: { p: ["sorryAx"] }, unread: [] })
);
const plantedUnreadDiffs = compareParity(
  [{ id: "planted_unread", output: "'big' depends on axioms: [propext,\n  Classical.choice" }],
  m12.classifyAxiom,
  () => ({ found: {}, unread: ["'big' depends on axioms: [propext,"] })
);
console.log(JSON.stringify({ caseCount: cases.length, parityDiffs, plantedClassDiffs, plantedParseDiffs, plantedUnreadDiffs }));
"""
        proc = subprocess.run(
            [NODE, "--input-type=module", "-e", probe, str(MODULE), str(tools_mod), str(DATA), str(tools_data)],
            capture_output=True, text=True, encoding="utf-8", check=True, timeout=60,
        )
        res = json.loads(proc.stdout)
        self.assertGreaterEqual(res["caseCount"], 16)
        self.assertEqual(res["parityDiffs"], [])
        self.assertTrue(res["plantedClassDiffs"], "planted classification divergence must fail parity check")
        self.assertTrue(res["plantedParseDiffs"], "planted parse divergence must fail parity check")
        self.assertTrue(res["plantedUnreadDiffs"], "planted unread wrap divergence must fail parity check")


if __name__ == "__main__":
    unittest.main()
