"""Guard: bounty pages must say plainly that they are not prize entries (grounding review, 2026-11-13)."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))

# A readout or gate label must never read as a prize organizer's verdict.
PRIZE_VERDICT = re.compile(r"(XPRIZE|Holcim|Cooling Prize|IStructE|Erd\u0151s|AIMO)[^<>\"]{0,40}(Verdict|Veredicto|\bGate\b)")
# Words that would make a navigation entry read as a result: a verdict, a pass, a win or an award.
# The readout labels are matched as printed (PASS, FAIL, APROBADO); the ordinary words in any case. "Gate" alone
# is not here (an essay title says "Four-Gate Operator Sieve"); PRIZE_VERDICT catches it next to a prize name.
VERDICT_WORD = re.compile(
    r"\b(?:PASS(?:ED)?|FAIL(?:ED)?|APROBADO|(?i:verdicts?|veredictos?|w[oi]n|wins|winners?|winning|gan[oó]|ganador(?:a|es|as)?|"
    r"award(?:ed)?|galard[oó]n(?:ado)?|premiad[oa]s?))\b"
)
PRIZE_NAME = re.compile(r"XPRIZE|Holcim|Cooling Prize|IStructE|AIMO|Erd\u0151s")
COVERS = (SRC / "index.html", SRC / "es-mx" / "index.html")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class _Collector(HTMLParser):
    """Every string a reader gets from one element (found by tag, or by tag and id): its text and its data-en,
    data-es, alt, aria-label and title values. Scripts and styles are left out."""

    def __init__(self, tag: str, ident: str | None = None) -> None:
        super().__init__(convert_charrefs=True)
        self.tag, self.ident = tag, ident
        # data-search values (the Contents drawer's search text) are kept apart: a reader does not see them.
        self.search: list[str] = []
        self.depth = 0
        self.stack: list[str] = []  # open tags inside the element, so a stray end tag cannot close it early
        self.skip = 0
        self.found = 0
        self.strings: list[str] = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if self.depth == 0 and tag == self.tag and (self.ident is None or attrs.get("id") == self.ident):
            self.depth = 1
            self.stack = [tag]
            self.found += 1
        elif self.depth and tag not in VOID:
            self.stack.append(tag)
            self.depth = len(self.stack)
        if self.depth:
            if tag in ("script", "style"):
                self.skip += 1
            for name in ("data-en", "data-es", "alt", "aria-label", "title"):
                if attrs.get(name):
                    self.strings.append(attrs[name])
            if attrs.get("data-search"):
                self.search.append(attrs["data-search"])

    def handle_startendtag(self, tag, attrs):
        if self.depth:
            for name, value in attrs:
                if name in ("data-en", "data-es", "alt", "aria-label", "title") and value:
                    self.strings.append(value)

    def handle_endtag(self, tag):
        # Close up to the matching open tag, as a browser does; an end tag with no open match is ignored.
        if self.depth and tag not in VOID and tag in self.stack:
            if tag in ("script", "style") and self.skip:
                self.skip -= 1
            while self.stack and self.stack.pop() != tag:
                pass
            self.depth = len(self.stack)

    def handle_data(self, data):
        if self.depth and not self.skip and data.strip():
            self.strings.append(data)


def strings_in(html: str, tag: str, ident: str | None = None) -> list[str]:
    parser = _Collector(tag, ident)
    parser.feed(html)
    parser.close()
    if parser.found != 1:
        raise AssertionError(f"expected one <{tag}{' id=' + ident if ident else ''}>, found {parser.found}")
    return parser.strings


def search_strings_in(html: str, tag: str, ident: str | None = None) -> list[str]:
    """The data-search values inside one element: what the Contents drawer matches a typed query against."""
    parser = _Collector(tag, ident)
    parser.feed(html)
    parser.close()
    if parser.found != 1:
        raise AssertionError(f"expected one <{tag}{' id=' + ident if ident else ''}>, found {parser.found}")
    return parser.search


class BountyBoundaryTests(unittest.TestCase):
    def pages(self) -> list[Path]:
        out = [SRC / "bounties" / "index.html", SRC / "es-mx" / "bounties" / "index.html"]
        for n in range(1, 7):
            out.append(SRC / "bounties" / f"b{n:02d}" / "index.html")
            out.append(SRC / "es-mx" / "bounties" / f"b{n:02d}" / "index.html")
        return out

    def test_every_bounty_page_carries_the_not_a_prize_entry_notice(self) -> None:
        import build_longform_folios as blf

        for page in self.pages():
            html = page.read_text(encoding="utf-8")
            self.assertIn("tp-bounty-boundary", html, page)
            self.assertIn(blf.esc(blf.BOUNTY_BOUNDARY_ES), html, page)
            if "es-mx" not in page.parts:
                self.assertIn(blf.esc(blf.BOUNTY_BOUNDARY_EN), html, page)

    def test_cover_main_names_no_prize_sum_or_verdict(self) -> None:
        """Checks the cover's <main> only (EN and es-MX): everything a reader gets there (text, both languages of
        each data-en/data-es pair, alt and aria-label values) names no prize, no sum of money and no verdict
        word, and <main> links to /bounties/, where the open-problems section and its notice live since the
        magazine pass of 2026-11-28. It does not look at the masthead or the Contents drawer; those are covered
        by test_cover_contents_drawer_may_name_prizes_but_never_a_verdict and
        test_no_label_reads_as_a_prize_verdict."""
        named = re.compile(
            r"XPRIZE|Holcim|Cooling Prize|IStructE|AIMO|Erd\u0151s Problem|\$\s?\d|\bawards?\b|\bpassed\b|\bfailed\b"
            r"|\baprobad[oa]s?\b|galard[oó]n(?:ad[oa]s?)?|\bganaron\b|\bfinalist(?:a|as|s)?\b",
            re.I,
        )
        for page in COVERS:
            html = page.read_text(encoding="utf-8")
            strings = strings_in(html, "main")
            self.assertGreater(len(strings), 150, page)
            for text in strings:
                hit = named.search(text) or VERDICT_WORD.search(text)
                self.assertIsNone(hit, f"{page}: {hit.group(0) if hit else ''!r} in {text!r}")
            main = html[html.index("<main"):html.index("</main>")]
            self.assertIn('href="bounties/"', main, page)
            self.assertNotIn("tp-bounty-crucible", main, page)

    def test_cover_contents_drawer_may_name_prizes_but_never_a_verdict(self) -> None:
        """A decision, written down: the site-wide Contents drawer (<dialog id="tp-contents"> + modules/contents-index.mjs)
        lists every essay. Since the plain headlines (magazine pass, phase 3) it shows each essay's headline, and the
        technical title, which may name a prize and its sum ("$5M XPRIZE Quantum Applications"), stays in the entry's
        search text so a reader can still find the essay by it. That is navigation and is allowed, shown or
        searched. What neither may carry is a word that reads as a result: a verdict, a pass, a win or an
        award."""
        raw_idx = (SRC / "modules" / "contents-index.mjs").read_text(encoding="utf-8")
        m_idx = re.search(r"export const CONTENTS_INDEX = (\[.*\]);\s*\Z", raw_idx, re.S)
        self.assertIsNotNone(m_idx, "contents-index.mjs must export CONTENTS_INDEX")
        idx_rows = json.loads(m_idx.group(1))
        idx_strings = [s for r in idx_rows for s in (r["id"], r["en"], r["es"])]
        idx_search = [r["search"] for r in idx_rows]

        for page in COVERS:
            html = page.read_text(encoding="utf-8")
            strings = strings_in(html, "dialog", "tp-contents") + idx_strings
            search = search_strings_in(html, "dialog", "tp-contents") + idx_search
            self.assertGreater(len(strings), 72, page)
            self.assertGreater(len(search), 72, page)
            named = [s for s in search if re.search(PRIZE_NAME.pattern, s, re.I)]
            self.assertGreaterEqual(len(named), 4, f"{page}: the bounty essays can be found by their prize's name")
            for text in strings:
                hit = VERDICT_WORD.search(text)
                self.assertIsNone(hit, f"{page}: {hit.group(0) if hit else ''!r} in the Contents drawer: {text!r}")
            # The search text is lower case, so the readout labels are matched in any case there.
            for text in search:
                hit = re.search(VERDICT_WORD.pattern, text, re.I)
                self.assertIsNone(hit, f"{page}: {hit.group(0) if hit else ''!r} in the Contents search text: {text!r}")
        for bad in ("XPRIZE Carbon: PASS", "Ganador del Holcim", "Award-winning vault", "Erdős #30 Verdict", "Veredicto", "we won"):
            self.assertIsNotNone(VERDICT_WORD.search(bad), bad)
        for fine in ("$5M XPRIZE Quantum Applications", "Global Cooling Prize", "Holcim Awards 2025 names", "Passive cooling", "The Four-Gate Operator Sieve"):
            self.assertIsNone(VERDICT_WORD.search(fine), fine)

    def test_no_label_reads_as_a_prize_verdict(self) -> None:
        """The whole document of every bounty page and of the two covers (masthead, Contents drawer and <main>):
        no prize name is followed within a few words by Verdict, Veredicto or Gate."""
        for page in self.pages() + list(COVERS):
            html = page.read_text(encoding="utf-8")
            self.assertIn("<body", html, page)
            hit = PRIZE_VERDICT.search(html[html.index("<body"):])
            self.assertIsNone(hit, f"{page}: {hit.group(0) if hit else ''}")
        self.assertIsNotNone(PRIZE_VERDICT.search("XPRIZE Carbon Verdict"))

    def test_b05_matches_verifier_mdl_and_rejects_planted_defect(self) -> None:
        import importlib.util

        script = ROOT / "bounties" / "bounty_p2_pysr_pysindy_pde_discovery.py"
        spec = importlib.util.spec_from_file_location("bounty_p2", script)
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

        with self.assertRaisesRegex(ValueError, "noise_sigma must be finite and non-negative"):
            mod.evaluate_pysr_pysindy_discovery(noise_sigma=-0.05)
        with self.assertRaisesRegex(ValueError, "noise_sigma must be a finite real number"):
            mod.evaluate_pysr_pysindy_discovery(noise_sigma=float("nan"))
        with self.assertRaisesRegex(ValueError, "noise_sigma must be a finite real number"):
            mod.evaluate_pysr_pysindy_discovery(noise_sigma=True)
        with self.assertRaisesRegex(ValueError, "noise_sigma must be a finite real number"):
            mod.evaluate_pysr_pysindy_discovery(noise_sigma=10**400)
        with self.assertRaisesRegex(ValueError, "stlsq_lambda must be finite and positive"):
            mod.evaluate_pysr_pysindy_discovery(stlsq_lambda=0.0)
        with self.assertRaisesRegex(ValueError, "stlsq_lambda must be a finite real number"):
            mod.evaluate_pysr_pysindy_discovery(stlsq_lambda=float("inf"))
        with self.assertRaisesRegex(ValueError, "mdl_penalty must be finite and non-negative"):
            mod.evaluate_pysr_pysindy_discovery(mdl_penalty=-0.1)

        low_noise = mod.evaluate_pysr_pysindy_discovery(noise_sigma=0.01, stlsq_lambda=0.05)
        self.assertEqual(low_noise["active_pde_terms"], ["u*u_x", "u_xx"])
        self.assertEqual(low_noise["pysr_selected_law"], "-u * u_x + 0.10 * u_xx + 0.005 * u^3")
        self.assertEqual(low_noise["verdict"], "FAIL")

        at_00996 = mod.evaluate_pysr_pysindy_discovery(noise_sigma=0.02, stlsq_lambda=0.0996)
        self.assertEqual(at_00996["active_pde_terms"], ["u*u_x", "u_xx"])
        self.assertEqual(at_00996["verdict"], "PASS")
        at_010 = mod.evaluate_pysr_pysindy_discovery(noise_sigma=0.02, stlsq_lambda=0.10)
        self.assertEqual(at_010["active_pde_terms"], ["u*u_x"])
        self.assertEqual(at_010["verdict"], "FAIL")

        bad_flag = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--unknown-flag"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(bad_flag.returncode, 0)

        normal = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal.returncode, 0, normal.stdout + normal.stderr)
        payload = json.loads(normal.stdout)
        self.assertEqual(payload["verdict"], "PASS")
        self.assertEqual(payload["active_pde_terms"], ["u*u_x", "u_xx"])
        expected_weights = [0.0, 0.0, 0.0, -0.9992, 0.0996, 0.0]
        self.assertEqual(len(payload["stlsq_weights"]), len(expected_weights))
        for got_w, exp_w in zip(payload["stlsq_weights"], expected_weights):
            self.assertAlmostEqual(got_w, exp_w, places=6)
        self.assertAlmostEqual(payload["pysr_mdl_score"], -1073.4509, places=4)

        defect = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--planted-defect", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(defect.returncode, 0, defect.stdout + defect.stderr)
        defect_payload = json.loads(defect.stdout)
        self.assertEqual(defect_payload["verdict"], "FAIL")
        self.assertEqual(defect_payload["overfit_case"]["verdict"], "FAIL")
        self.assertEqual(defect_payload["overfit_case"]["active_pde_terms"], ["u*u_x", "u_xx", "u^3"])
        self.assertEqual(defect_payload["underfit_case"]["verdict"], "FAIL")
        self.assertEqual(defect_payload["underfit_case"]["active_pde_terms"], ["u*u_x"])
        self.assertEqual(defect_payload["low_noise_mdl_case"]["verdict"], "FAIL")
        self.assertTrue(defect_payload["low_noise_mdl_case"]["exact_support_recovered"])
        self.assertEqual(
            defect_payload["low_noise_mdl_case"]["pysr_selected_law"],
            "-u * u_x + 0.10 * u_xx + 0.005 * u^3",
        )

        for path in (
            SRC / "bounties" / "b05" / "index.html",
            SRC / "es-mx" / "bounties" / "b05" / "index.html",
            ROOT / "skills" / "bounties" / "b05" / "SKILL.md",
            SRC / "modules" / "physics-discovery-crucible.mjs",
        ):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("1360.87", text, path)
            self.assertNotIn("1360.9", text, path)
            if path.suffix != ".mjs":
                self.assertIn("1073.45", text, path)

        en_html = (SRC / "bounties" / "b05" / "index.html").read_text(encoding="utf-8")
        es_html = (SRC / "es-mx" / "bounties" / "b05" / "index.html").read_text(encoding="utf-8")
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", en_html, re.S))
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", es_html, re.S))
        self.assertGreaterEqual(en_words, 4100, f"EN <p> words fell below 4,100 floor (got {en_words})")
        self.assertGreaterEqual(es_words, 4100, f"ES-MX <p> words fell below 4,100 floor (got {es_words})")
        self.assertLess(en_words, 5167, f"improve pass must shorten EN <p> words (< 5167, got {en_words})")
        self.assertLess(es_words, 5601, f"improve pass must shorten ES-MX <p> words (< 5601, got {es_words})")
        self.assertNotIn("demuestran el descubrimiento automatizado", es_html)
        for path in (
            SRC / "bounties" / "b05" / "index.html",
            SRC / "es-mx" / "bounties" / "b05" / "index.html",
            ROOT / "skills" / "bounties" / "b05" / "SKILL.md",
        ):
            txt = path.read_text(encoding="utf-8")
            self.assertNotIn("Cover, Physics Hub", txt, path)
            self.assertNotIn("la Portada, el Hub", txt, path)

        import shutil

        node = shutil.which("node")
        if node:
            mjs_uri = (SRC / "modules" / "physics-discovery-crucible.mjs").resolve().as_uri()
            node_script = f"""
import {{ initPhysicsDiscoveryCrucible }} from {json.dumps(mjs_uri)};

function makeNode(tag = "div", initAttrs = {{}}) {{
  const attrs = new Map(Object.entries(initAttrs).map(([k, v]) => [k, String(v)]));
  let txt = "";
  return {{
    tagName: tag.toUpperCase(),
    value: initAttrs.value ?? "",
    dataset: {{}},
    listeners: new Map(),
    get textContent() {{ return txt; }},
    set textContent(v) {{ txt = String(v); }},
    get innerHTML() {{ throw new Error("CSP innerHTML"); }},
    set innerHTML(_v) {{ throw new Error("CSP innerHTML"); }},
    get style() {{ throw new Error("CSP style"); }},
    set style(_v) {{ throw new Error("CSP style"); }},
    setAttribute(k, v) {{ attrs.set(k, String(v)); }},
    getAttribute(k) {{ return attrs.has(k) ? attrs.get(k) : null; }},
    addEventListener(ev, fn) {{ this.listeners.set(ev, fn); }},
    removeEventListener() {{}},
  }};
}}

let lastObsCb = null;
globalThis.MutationObserver = class {{
  constructor(cb) {{ lastObsCb = cb; }}
  observe() {{}}
  disconnect() {{}}
}};

function runWorkbench(lang) {{
  lastObsCb = null;
  const winListeners = new Map();
  globalThis.window = {{
    addEventListener: (ev, fn) => winListeners.set(ev, fn),
    removeEventListener: (ev) => winListeners.delete(ev),
  }};
  const docEl = makeNode("html", {{ lang }});
  globalThis.document = {{ documentElement: docEl }};

  const s0 = makeNode("input", {{ min: "0.0", max: "0.25", step: "0.01", value: "0.02" }});
  const s1 = makeNode("input", {{ min: "0.01", max: "0.20", step: "0.01", value: "0.05" }});
  const v0 = makeNode("span", {{ "data-unit": "σ = " }});
  const v1 = makeNode("span", {{ "data-unit": "λ = " }});
  const r = [0, 1, 2, 3].map(() => makeNode("span"));
  const box3 = makeNode("div");
  const lamLine = makeNode("line");
  const wave = makeNode("path");
  const badge = makeNode("text");
  const caption = makeNode("p");
  const opBars = [0, 1, 2, 3, 4, 5].map(() => makeNode("rect"));
  const opLabels = [0, 1, 2, 3, 4, 5].map(() => makeNode("text"));
  const bars = [0, 1, 2, 3].map(() => makeNode("rect"));
  const barVals = [0, 1, 2, 3].map(() => makeNode("text"));
  const btnBench = makeNode("button", {{ "data-bounty-mode": "benchmark" }});
  const btnKnock = makeNode("button", {{ "data-bounty-mode": "knockout" }});

  const selMap = {{
    '[data-bw-slider="0"]': s0, '[data-bw-slider="1"]': s1,
    '[data-bw-val="0"]': v0, '[data-bw-val="1"]': v1,
    '[data-bw-readout="0"]': r[0], '[data-bw-readout="1"]': r[1],
    '[data-bw-readout="2"]': r[2], '[data-bw-readout="3"]': r[3],
    '[data-bw-readout-box="3"]': box3,
    '[data-bw-b05-lambda]': lamLine, '[data-bw-b05-wave]': wave,
    '[data-bw-b05-badge]': badge, '[data-bw-caption]': caption,
    '[data-bw-bar="0"]': bars[0], '[data-bw-bar="1"]': bars[1],
    '[data-bw-bar="2"]': bars[2], '[data-bw-bar="3"]': bars[3],
    '[data-bw-bar-val="0"]': barVals[0], '[data-bw-bar-val="1"]': barVals[1],
    '[data-bw-bar-val="2"]': barVals[2], '[data-bw-bar-val="3"]': barVals[3],
  }};
  for (let k = 0; k < 6; k += 1) {{
    selMap[`[data-bw-b05-op="${{k}}"]`] = opBars[k];
    selMap[`[data-bw-b05-op-label="${{k}}"]`] = opLabels[k];
  }}
  const wb = makeNode("section", {{ "data-bounty-workbench": "b05" }});
  wb.querySelector = (q) => selMap[q] || null;
  wb.querySelectorAll = (q) => (q === "[data-bounty-mode]" ? [btnBench, btnKnock] : []);
  const scope = {{
    querySelector: () => null,
    querySelectorAll: (q) => (q === "[data-bounty-workbench]" ? [wb] : []),
  }};
  initPhysicsDiscoveryCrucible(scope);
  const snap = () => ({{
    out: r.map((x) => x.textContent),
    alert: box3.getAttribute("data-alert"),
    ly: lamLine.getAttribute("y1"),
    badge: badge.textContent,
    caption: caption.textContent,
    barFills: bars.map((b) => b.getAttribute("fill")),
    opBars: opBars.map((b) => ({{
      y: b.getAttribute("y"),
      height: b.getAttribute("height"),
      fill: b.getAttribute("fill"),
      opacity: b.getAttribute("opacity"),
      kept: b.getAttribute("data-kept"),
      clipped: b.getAttribute("data-clipped"),
      weight: b.getAttribute("data-weight"),
    }})),
    opLabels: opLabels.map((t) => ({{
      fill: t.getAttribute("fill"),
      weight: t.getAttribute("font-weight"),
    }})),
  }});
  const setSliders = (sv, lv, useS1 = false) => {{
    s0.value = String(sv);
    s1.value = String(lv);
    (useS1 ? s1 : s0).listeners.get("input")();
    return snap();
  }};
  const defSnap = snap();
  const zeroNoiseSnap = setSliders(0.0, 0.05);
  const edgePassSnap = setSliders(0.02, 0.0996);
  const underSnap = setSliders(0.02, 0.10, true);
  const plantedOverSnap = setSliders(0.22, 0.05);
  btnKnock.listeners.get("click")();
  const knockSnap = snap();
  const highPassSnap = setSliders(0.24, 0.08);
  const lowMdlSnap = setSliders(0.01, 0.05);
  const grid = [];
  for (let si = 0; si <= 25; si += 1) {{
    const sv = Number((si * 0.01).toFixed(2));
    for (let li = 1; li <= 20; li += 1) {{
      const lv = Number((li * 0.01).toFixed(2));
      const g = setSliders(sv, lv);
      grid.push({{
        sv,
        lv,
        ly: Number(g.ly),
        out0: g.out[0],
        ys: g.opBars.map((b) => Number(b.y)),
        hs: g.opBars.map((b) => Number(b.height)),
        fills: g.opBars.map((b) => b.fill),
        lblFills: g.opLabels.map((t) => t.fill),
      }});
    }}
  }}
  btnBench.listeners.get("click")();
  docEl.setAttribute("lang", lang === "en" ? "es-MX" : "en");
  winListeners.get("tp-lang-change")();
  const toggled = snap();
  docEl.setAttribute("lang", lang);
  lastObsCb();
  const toggledBack = snap();
  return {{ defSnap, zeroNoiseSnap, edgePassSnap, underSnap, plantedOverSnap, knockSnap, highPassSnap, lowMdlSnap, grid, toggled, toggledBack }};
}}

console.log(JSON.stringify({{ en: runWorkbench("en"), es: runWorkbench("es-MX") }}));
"""
            proc = subprocess.run(
                [node, "--input-type=module", "-e", node_script],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=20,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
            js_out = json.loads(proc.stdout)
            self.assertEqual(js_out["en"]["defSnap"]["out"][2], "−1073.45 nats (C_tree = 6)")
            self.assertEqual(js_out["en"]["defSnap"]["ly"], "216")
            self.assertEqual(js_out["en"]["defSnap"]["barFills"], ["var(--tp-verdigris)"] * 4)
            self.assertIn("Target benchmark bounds satisfied", js_out["en"]["defSnap"]["caption"])
            self.assertIn("Régimen de Referencia (B05)", js_out["es"]["defSnap"]["caption"])
            self.assertIn("APROBADO", js_out["es"]["defSnap"]["out"][3])
            self.assertEqual(js_out["en"]["toggled"]["caption"], js_out["es"]["defSnap"]["caption"])
            self.assertEqual(js_out["en"]["toggledBack"]["caption"], js_out["en"]["defSnap"]["caption"])
            # Underfit (0.02, 0.10): MDL score depends only on sigma and stays -1073.45 nats (C_tree = 6); ly = 196 at u_xx top
            self.assertEqual(js_out["en"]["underSnap"]["out"][1], "u_t = −u·u_x + 0.10 u_xx")
            self.assertEqual(js_out["en"]["underSnap"]["out"][2], "−1073.45 nats (C_tree = 6)")
            self.assertIn("UNDERFIT", js_out["en"]["underSnap"]["out"][3])
            self.assertEqual(js_out["en"]["underSnap"]["ly"], "196")
            # Knockout (0.22, 0.02): MDL stays C_tree = 6 (-599.65 nats), STLSQ flags OVERFIT, Stage 2 bar red
            self.assertEqual(js_out["en"]["knockSnap"]["out"][2], "−599.65 nats (C_tree = 6)")
            self.assertIn("OVERFIT", js_out["en"]["knockSnap"]["out"][3])
            self.assertEqual(js_out["en"]["knockSnap"]["barFills"][1], "var(--tp-minium)")
            # High-noise passing (0.24, 0.08): all 4 waterfall bars green when pass === true
            self.assertIn("PASS", js_out["en"]["highPassSnap"]["out"][3])
            self.assertEqual(js_out["en"]["highPassSnap"]["barFills"], ["var(--tp-verdigris)"] * 4)
            # Low-noise Pareto loss (0.01, 0.05): synthetic C=11 wins MDL (-1196.60 nats, matching Python low_noise)
            self.assertEqual(
                js_out["en"]["lowMdlSnap"]["out"][2],
                f"−{abs(low_noise['pysr_mdl_score']):.2f} nats (C_tree = 11)",
            )
            self.assertIn("PARETO", js_out["en"]["lowMdlSnap"]["out"][3])

            # Panel 1 operator bars, threshold line & active terms parity (static HTML + 520-state grid + planted control)
            library_terms = ["1", "u", "u_x", "u*u_x", "u_xx", "u^3"]
            old_static_heights = [10.0, 12.0, 14.0, 54.0, 40.0, 8.0]
            old_static_ys = [236.0 - h for h in old_static_heights]
            # Positive control: old static bars disagreed with threshold line and active_pde_terms
            self.assertNotEqual(
                [t for t, y_old in zip(library_terms, old_static_ys) if y_old <= 236.0 - 0.15 * 400.0],
                mod.evaluate_pysr_pysindy_discovery(0.02, 0.15)["active_pde_terms"],
            )
            self.assertNotEqual(
                [t for t, y_old in zip(library_terms, old_static_ys) if y_old <= 236.0 - 0.05 * 400.0],
                mod.evaluate_pysr_pysindy_discovery(0.22, 0.05)["active_pde_terms"],
            )

            class _B05Panel1Parser(HTMLParser):
                def __init__(self) -> None:
                    super().__init__(convert_charrefs=True)
                    self.order: list[str] = []
                    self.ops: dict[int, dict[str, str]] = {}
                    self.labels: dict[int, dict[str, str]] = {}
                    self.lam: dict[str, str] | None = None

                def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
                    ad = {k: (v or "") for k, v in attrs}
                    if "data-bw-b05-op" in ad:
                        idx = int(ad["data-bw-b05-op"])
                        self.ops[idx] = ad
                        self.order.append(f"op:{idx}")
                    elif "data-bw-b05-op-label" in ad:
                        self.labels[int(ad["data-bw-b05-op-label"])] = ad
                    elif "data-bw-b05-lambda" in ad:
                        self.lam = ad
                        self.order.append("lambda")

                def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
                    self.handle_starttag(tag, attrs)

            for html_txt, label in ((en_html, "en"), (es_html, "es")):
                p1 = _B05Panel1Parser()
                p1.feed(html_txt)
                p1.close()
                self.assertIsNotNone(p1.lam, label)
                assert p1.lam is not None
                self.assertEqual(p1.lam["y1"], "216", label)
                self.assertEqual(p1.lam["y2"], "216", label)
                self.assertEqual(sorted(p1.ops), [0, 1, 2, 3, 4, 5], label)
                self.assertEqual(sorted(p1.labels), [0, 1, 2, 3, 4, 5], label)
                self.assertEqual(len(p1.order), 7, label)
                self.assertEqual(p1.order[-1], "lambda", f"{label}: dashed cutoff line must paint above operator bars")
                for k in range(6):
                    ref_bar = js_out[label]["defSnap"]["opBars"][k]
                    ref_lbl = js_out[label]["defSnap"]["opLabels"][k]
                    self.assertEqual(p1.ops[k]["y"], ref_bar["y"], f"{label} op {k} y")
                    self.assertEqual(p1.ops[k]["height"], ref_bar["height"], f"{label} op {k} h")
                    self.assertEqual(p1.ops[k]["fill"], ref_bar["fill"], f"{label} op {k} fill")
                    self.assertEqual(p1.ops[k]["opacity"], ref_bar["opacity"], f"{label} op {k} opacity")
                    self.assertEqual(p1.ops[k]["data-kept"], ref_bar["kept"], f"{label} op {k} kept")
                    self.assertEqual(p1.ops[k]["data-clipped"], ref_bar["clipped"], f"{label} op {k} clipped")
                    self.assertEqual(p1.ops[k]["data-weight"], ref_bar["weight"], f"{label} op {k} weight")
                    self.assertEqual(p1.labels[k]["fill"], ref_lbl["fill"], f"{label} lbl {k}")
                    self.assertEqual(p1.labels[k]["font-weight"], ref_lbl["weight"], f"{label} lbl {k} weight")

            # Spot-check boundary regimes: zero noise, 0.0996 survival edge vs 0.10 underfit, planted overfit, knockout
            self.assertEqual([b["height"] for b in js_out["en"]["zeroNoiseSnap"]["opBars"]], ["0", "0", "0", "84", "40", "0"])
            self.assertEqual(js_out["en"]["defSnap"]["opBars"][3]["clipped"], "true")
            self.assertEqual(js_out["en"]["defSnap"]["opBars"][4]["clipped"], "false")
            self.assertEqual(js_out["en"]["edgePassSnap"]["opBars"][4]["kept"], "true")
            self.assertLessEqual(float(js_out["en"]["edgePassSnap"]["opBars"][4]["y"]), float(js_out["en"]["edgePassSnap"]["ly"]))
            self.assertEqual(js_out["en"]["underSnap"]["opBars"][4]["kept"], "false")
            self.assertGreater(float(js_out["en"]["underSnap"]["opBars"][4]["y"]), float(js_out["en"]["underSnap"]["ly"]))
            self.assertEqual(js_out["en"]["plantedOverSnap"]["opBars"][5]["fill"], "var(--tp-minium)")
            self.assertEqual(js_out["en"]["plantedOverSnap"]["opBars"][1]["fill"], "var(--tp-rule-strong)")
            self.assertEqual(
                [b["fill"] for b in js_out["en"]["knockSnap"]["opBars"]],
                [
                    "var(--tp-minium)",
                    "var(--tp-minium)",
                    "var(--tp-minium)",
                    "var(--tp-verdigris)",
                    "var(--tp-verdigris)",
                    "var(--tp-minium)",
                ],
            )

            # Full 26 x 20 = 520 slider-grid parity against Python evaluate_pysr_pysindy_discovery
            self.assertEqual(len(js_out["en"]["grid"]), 520)
            for row in js_out["en"]["grid"]:
                py_rep = mod.evaluate_pysr_pysindy_discovery(row["sv"], row["lv"])
                bars_above_line = [
                    library_terms[k] for k in range(6) if row["ys"][k] <= row["ly"]
                ]
                self.assertEqual(
                    bars_above_line,
                    py_rep["active_pde_terms"],
                    f"bar-vs-line mismatch at sigma={row['sv']}, lambda={row['lv']}",
                )
                for k, term in enumerate(library_terms):
                    self.assertAlmostEqual(row["ys"][k] + row["hs"][k], 236.0, places=6)
                    is_active = term in py_rep["active_pde_terms"]
                    is_phys = k in (3, 4)
                    want_bar_fill = (
                        ("var(--tp-verdigris)" if is_phys else "var(--tp-minium)")
                        if is_active
                        else "var(--tp-rule-strong)"
                    )
                    want_lbl_fill = (
                        ("var(--tp-verdigris)" if is_phys else "var(--tp-minium)")
                        if is_active
                        else "var(--tp-graphite)"
                    )
                    self.assertEqual(row["fills"][k], want_bar_fill)
                    self.assertEqual(row["lblFills"][k], want_lbl_fill)

    def test_b04_matches_verifier_tolerances_and_rejects_planted_defect_and_bad_inputs(self) -> None:
        import importlib.util

        script = ROOT / "bounties" / "bounty_a1_graphic_statics_sky_cooling.py"
        spec = importlib.util.spec_from_file_location("bounty_a1", script)
        mod = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(mod)

        with self.assertRaisesRegex(ValueError, "span_m must be finite and positive"):
            mod.verify_graphic_statics_and_sky_cooling(span_m=0.0)
        with self.assertRaisesRegex(ValueError, "span_m must be finite and positive"):
            mod.verify_graphic_statics_and_sky_cooling(span_m=float("nan"))
        with self.assertRaisesRegex(ValueError, "rise_m must be finite and positive"):
            mod.verify_graphic_statics_and_sky_cooling(rise_m=-1.0)
        with self.assertRaisesRegex(ValueError, "rise_m must be finite and positive"):
            mod.verify_graphic_statics_and_sky_cooling(rise_m=float("inf"))
        with self.assertRaisesRegex(ValueError, "q_load_kn_m must be finite and positive"):
            mod.verify_graphic_statics_and_sky_cooling(q_load_kn_m=0.0)
        with self.assertRaisesRegex(ValueError, r"ir_emissivity must be finite and lie in \[0, 1\]"):
            mod.verify_graphic_statics_and_sky_cooling(ir_emissivity=-0.1)
        with self.assertRaisesRegex(ValueError, r"solar_albedo must be finite and lie in \[0, 1\]"):
            mod.verify_graphic_statics_and_sky_cooling(solar_albedo=1.05)

        flat_only = mod.verify_graphic_statics_and_sky_cooling(rise_m=1.20, solar_albedo=0.97)
        self.assertAlmostEqual(flat_only["horizontal_thrust_kn"], 213.33, places=2)
        self.assertFalse(flat_only["passes_holcim_and_cooling_benchmark"])

        marginal_dt = mod.verify_graphic_statics_and_sky_cooling(rise_m=2.56, solar_albedo=0.954)
        self.assertAlmostEqual(marginal_dt["net_sky_cooling_w_m2"], 82.4, places=1)
        self.assertAlmostEqual(marginal_dt["sub_ambient_delta_t_c"], -4.4, places=1)
        self.assertFalse(marginal_dt["passes_holcim_and_cooling_benchmark"])

        bad_flag = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--unknown-flag"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(bad_flag.returncode, 0)

        normal = subprocess.run(
            [sys.executable, "-X", "utf8", str(script)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal.returncode, 0, normal.stdout + normal.stderr)
        payload = json.loads(normal.stdout)
        self.assertTrue(payload["passes_holcim_and_cooling_benchmark"])
        self.assertAlmostEqual(payload["rise_to_span_ratio"], 0.160, places=3)
        self.assertAlmostEqual(payload["horizontal_thrust_kn"], 100.00, places=2)
        self.assertAlmostEqual(payload["net_sky_cooling_w_m2"], 98.4, places=1)
        self.assertAlmostEqual(payload["sub_ambient_delta_t_c"], -5.2, places=1)

        defect = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(defect.returncode, 0, defect.stdout + defect.stderr)
        defect_payload = json.loads(defect.stdout)
        self.assertEqual(defect_payload["verdict"], "FAIL")
        self.assertAlmostEqual(defect_payload["flat_arch_case"]["horizontal_thrust_kn"], 213.33, places=2)
        self.assertFalse(defect_payload["flat_arch_case"]["passes_holcim_and_cooling_benchmark"])
        self.assertAlmostEqual(defect_payload["low_albedo_case"]["net_sky_cooling_w_m2"], 8.4, places=1)
        self.assertFalse(defect_payload["low_albedo_case"]["passes_holcim_and_cooling_benchmark"])
        self.assertAlmostEqual(defect_payload["marginal_delta_t_case"]["net_sky_cooling_w_m2"], 82.4, places=1)
        self.assertAlmostEqual(defect_payload["marginal_delta_t_case"]["sub_ambient_delta_t_c"], -4.4, places=1)
        self.assertFalse(defect_payload["marginal_delta_t_case"]["passes_holcim_and_cooling_benchmark"])

        from folios.bounties.b04 import FOLIO as B04_FOLIO

        b04_dump = json.dumps(B04_FOLIO, ensure_ascii=False).lower()
        self.assertNotIn("design study", b04_dump)
        self.assertNotIn("estudio de diseño", b04_dump)
        self.assertNotIn("edinburgh", b04_dump)
        self.assertNotIn("edimburgo", b04_dump)

        for path in (
            SRC / "bounties" / "b04" / "index.html",
            SRC / "es-mx" / "bounties" / "b04" / "index.html",
        ):
            raw = path.read_text(encoding="utf-8")
            head_lower = raw[: raw.index("</head>")].lower()
            self.assertNotIn("design study", head_lower, path)
            self.assertNotIn("estudio de diseño", head_lower, path)
            mount_strings = strings_in(raw, "div", "tp-folio-mount")
            joined = "\n".join(mount_strings).lower()
            self.assertIn("not a structural or thermal design method", joined, path)
            self.assertIn("none of its numbers may be used on a real structure", joined, path)
            self.assertIn("no un método de diseño estructural ni térmico", joined, path)
            self.assertIn("ninguno de sus números puede usarse en una estructura real", joined, path)

        skill_lower = (ROOT / "skills" / "bounties" / "b04" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertNotIn("design study", skill_lower)
        self.assertNotIn("estudio de diseño", skill_lower)
        self.assertNotIn("no planted-defect mode yet", skill_lower)
        self.assertIn("supports --planted-defect", skill_lower)
        self.assertIn("not a design method", skill_lower)
        self.assertIn("none of the numbers in this folio or harness may be used on a real structure", skill_lower)

    def test_b01_matches_verifier_tolerances_and_rejects_planted_defect_and_bad_inputs(self) -> None:
        import importlib.util

        script = ROOT / "bounties" / "bounty_m1_erdos_sidon_lean4.py"
        spec = importlib.util.spec_from_file_location("bounty_m1", script)
        mod = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(mod)

        with self.assertRaisesRegex(ValueError, "limit_n must be a positive integer"):
            mod.mian_chowla_sidon(0)
        with self.assertRaisesRegex(ValueError, "limit_n must be a positive integer"):
            mod.verify_sidon_benchmark(limit_n=-5)
        with self.assertRaisesRegex(ValueError, "limit_n must be a positive integer"):
            mod.verify_sidon_benchmark(limit_n=True)
        with self.assertRaisesRegex(ValueError, "elements must be a sequence of integers"):
            mod.verify_sidon_b2("1248")  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "every element must be an integer"):
            mod.verify_sidon_benchmark(500, [1, True, 4])
        with self.assertRaisesRegex(ValueError, "candidate_elements must not be empty"):
            mod.verify_sidon_benchmark(500, [])

        r100 = mod.verify_sidon_benchmark(100)
        self.assertEqual(r100["mian_chowla_cardinality"], 11)
        self.assertAlmostEqual(r100["erdos_turan_upper_bound"], 14.1623, places=4)
        self.assertTrue(r100["passes_sidon_benchmark"])

        r900 = mod.verify_sidon_benchmark(900)
        self.assertEqual(r900["mian_chowla_cardinality"], 25)
        self.assertAlmostEqual(r900["erdos_turan_upper_bound"], 36.4772, places=4)
        self.assertTrue(r900["passes_sidon_benchmark"])

        # Strict inequality check at fourth power N = 16 where sqrt(16) + 16^(1/4) + 1 == 7.0 exactly.
        r16_eq = mod.verify_sidon_benchmark(16, [1, 2, 3, 4, 5, 6, 7])
        self.assertFalse(r16_eq["within_upper_bound"])
        self.assertFalse(r16_eq["passes_sidon_benchmark"])

        bad_flag = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--unknown-flag"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(bad_flag.returncode, 0)

        normal_text = subprocess.run(
            [sys.executable, "-X", "utf8", str(script)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal_text.returncode, 0, normal_text.stdout + normal_text.stderr)
        self.assertIn("28.0894", normal_text.stdout)
        self.assertIn("PASS", normal_text.stdout)

        normal_json = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal_json.returncode, 0, normal_json.stdout + normal_json.stderr)
        payload = json.loads(normal_json.stdout)
        self.assertEqual(payload["verdict"], "PASS")
        self.assertEqual(payload["mian_chowla_cardinality"], 20)
        self.assertEqual(payload["unique_pairwise_sums"], 210)
        self.assertEqual(payload["collision_count"], 0)
        self.assertAlmostEqual(payload["erdos_turan_upper_bound"], 28.0894, places=4)

        defect = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--planted-defect", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(defect.returncode, 0, defect.stdout + defect.stderr)
        defect_payload = json.loads(defect.stdout)
        self.assertEqual(defect_payload["verdict"], "FAIL")
        self.assertTrue(defect_payload["sub_bound_collision_case"]["in_interval"])
        self.assertTrue(defect_payload["sub_bound_collision_case"]["within_upper_bound"])
        self.assertFalse(defect_payload["sub_bound_collision_case"]["pairwise_sums_unique"])
        self.assertTrue(defect_payload["envelope_breach_case"]["in_interval"])
        self.assertFalse(defect_payload["envelope_breach_case"]["within_upper_bound"])
        self.assertFalse(defect_payload["envelope_breach_case"]["pairwise_sums_unique"])
        self.assertTrue(defect_payload["horizon_escape_case"]["pairwise_sums_unique"])
        self.assertTrue(defect_payload["horizon_escape_case"]["within_upper_bound"])
        self.assertFalse(defect_payload["horizon_escape_case"]["in_interval"])

        from folios.bounties.b01 import FOLIO as B01_FOLIO

        self.assertEqual(B01_FOLIO["current_edition"], "REV 1.3")
        self.assertEqual(B01_FOLIO["date_redated"], "2026-11-15")
        self.assertEqual(
            [ro["value"] for ro in B01_FOLIO["readouts"]],
            [
                "20 elements (at N = 500)",
                "28.0894 (√N + N^(1/4) + 1)",
                "0 collisions (210 unique sums)",
                "PASS · ZERO COLLISIONS",
            ],
        )
        b01_dump = json.dumps(B01_FOLIO, ensure_ascii=False).lower()
        for stale in (
            "28.0933",
            "13.16",
            "26 collision-free",
            "26 elementos",
            "verificadas formalmente en lean 4",
            "al crisol de durante",
            "multi-family review council",
            "consejo de revisión multifamilia",
            "infallible compiler check",
            "verificación de compilador infalible",
        ):
            self.assertNotIn(stale, b01_dump)

        mjs_lower = (SRC / "modules" / "physics-discovery-crucible.mjs").read_text(encoding="utf-8").lower()
        self.assertNotIn("0 sorry", mjs_lower)
        self.assertNotIn("b₂ verified", mjs_lower)
        self.assertIn("math.ceil(bound) - 1", mjs_lower)

        self.assertIn("for every sidon b₂ subset", b01_dump)
        self.assertNotIn("25 or 26 marks", b01_dump)
        self.assertNotIn("everyday analogy:", B01_FOLIO["act2_analogy"].lower())
        self.assertNotIn("analogía cotidiana:", B01_FOLIO["act2_analogy_es"].lower())

        for path in (
            SRC / "bounties" / "b01" / "index.html",
            SRC / "es-mx" / "bounties" / "b01" / "index.html",
            ROOT / "skills" / "bounties" / "b01" / "SKILL.md",
        ):
            txt = path.read_text(encoding="utf-8")
            low = txt.lower()
            self.assertIn("28.0894", txt, path)
            self.assertNotIn("28.0933", low, path)
            self.assertNotIn("verificadas formalmente en lean 4", low, path)
            self.assertNotIn("al crisol de durante", low, path)
            self.assertNotIn("everyday analogy: everyday analogy", low, path)
            self.assertNotIn("analogía cotidiana: analogía cotidiana", low, path)

        b01_skill_lower = (ROOT / "skills" / "bounties" / "b01" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertNotIn("no planted-defect mode yet", b01_skill_lower)
        self.assertIn("supports --planted-defect", b01_skill_lower)

    def test_b03_matches_verifier_tolerances_and_rejects_planted_defect_and_bad_inputs(self) -> None:
        import importlib.util

        script = ROOT / "bounties" / "bounty_e1_simp_carbon_slab.py"
        spec = importlib.util.spec_from_file_location("bounty_e1", script)
        mod = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(mod)

        for bad_vf in (0.0, -0.1, 1.05, float("nan"), float("inf"), True):
            with self.assertRaisesRegex(ValueError, r"vol_frac must be finite and lie in \(0, 1\]"):
                mod.evaluate_simp_mineralized_slab(vol_frac=bad_vf)  # type: ignore[arg-type]
        for bad_co2 in (-0.5, float("nan"), float("inf"), False):
            with self.assertRaisesRegex(ValueError, "co2_mineralized_kg_m2 must be finite and non-negative"):
                mod.evaluate_simp_mineralized_slab(co2_mineralized_kg_m2=bad_co2)  # type: ignore[arg-type]

        # Strict '< 45.0' and '< 1.35' boundary checks: exact 45.0 kg CO2e/m2 and exact 1.35 compliance must fail,
        # while rounded 0.3878 and 0.0942 stay strictly inside the open pass interval.
        exact_45 = mod.evaluate_simp_mineralized_slab(vol_frac=(45.0 + 12.4) / 148.0, co2_mineralized_kg_m2=12.4)
        self.assertAlmostEqual(exact_45["net_embodied_co2_kg_m2"], 45.00, places=2)
        self.assertFalse(exact_45["passes_carbon_ceiling"])
        self.assertFalse(exact_45["passes_simp_slab_benchmark"])
        self.assertEqual(exact_45["verdict"], "FAIL")

        exact_comp = mod.evaluate_simp_mineralized_slab(
            vol_frac=1.0 - (0.35 / 0.40) ** (1.0 / 1.35), co2_mineralized_kg_m2=12.4
        )
        self.assertAlmostEqual(exact_comp["compliance_ratio_c_over_c0"], 1.350, places=3)
        self.assertFalse(exact_comp["passes_compliance_bound"])
        self.assertFalse(exact_comp["passes_simp_slab_benchmark"])
        self.assertEqual(exact_comp["verdict"], "FAIL")

        self.assertEqual(mod.evaluate_simp_mineralized_slab(0.3878, 12.4)["verdict"], "PASS")
        self.assertEqual(mod.evaluate_simp_mineralized_slab(0.3879, 12.4)["verdict"], "FAIL")
        self.assertEqual(mod.evaluate_simp_mineralized_slab(0.0942, 12.4)["verdict"], "PASS")
        self.assertEqual(mod.evaluate_simp_mineralized_slab(0.0941, 12.4)["verdict"], "FAIL")

        bad_flag = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--unknown-flag"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(bad_flag.returncode, 0)

        normal_text = subprocess.run(
            [sys.executable, "-X", "utf8", str(script)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal_text.returncode, 0, normal_text.stdout + normal_text.stderr)
        self.assertIn("39.4", normal_text.stdout)
        self.assertIn("1.224", normal_text.stdout)
        self.assertIn("PASS", normal_text.stdout)

        normal_json = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal_json.returncode, 0, normal_json.stdout + normal_json.stderr)
        payload = json.loads(normal_json.stdout)
        self.assertEqual(payload["verdict"], "PASS")
        self.assertTrue(payload["passes_simp_slab_benchmark"])
        self.assertAlmostEqual(payload["volume_fraction"], 0.35, places=4)
        self.assertAlmostEqual(payload["mass_reduction_pct"], 65.0, places=1)
        self.assertAlmostEqual(payload["raw_embodied_co2_kg_m2"], 51.80, places=2)
        self.assertAlmostEqual(payload["net_embodied_co2_kg_m2"], 39.40, places=2)
        self.assertAlmostEqual(payload["compliance_ratio_c_over_c0"], 1.224, places=3)

        defect = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--planted-defect", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(defect.returncode, 0, defect.stdout + defect.stderr)
        defect_payload = json.loads(defect.stdout)
        self.assertEqual(defect_payload["verdict"], "FAIL")
        for case_key in ("unmineralized_case", "overdense_case", "understiff_case"):
            self.assertEqual(defect_payload[case_key]["verdict"], "FAIL", case_key)
            self.assertFalse(defect_payload[case_key]["passes_simp_slab_benchmark"], case_key)
        self.assertTrue(defect_payload["unmineralized_case"]["passes_compliance_bound"])
        self.assertFalse(defect_payload["unmineralized_case"]["passes_carbon_ceiling"])
        self.assertAlmostEqual(defect_payload["unmineralized_case"]["net_embodied_co2_kg_m2"], 51.80, places=2)
        self.assertTrue(defect_payload["overdense_case"]["passes_compliance_bound"])
        self.assertFalse(defect_payload["overdense_case"]["passes_carbon_ceiling"])
        self.assertAlmostEqual(defect_payload["overdense_case"]["net_embodied_co2_kg_m2"], 61.60, places=2)
        self.assertTrue(defect_payload["understiff_case"]["passes_carbon_ceiling"])
        self.assertFalse(defect_payload["understiff_case"]["passes_compliance_bound"])
        self.assertAlmostEqual(defect_payload["understiff_case"]["compliance_ratio_c_over_c0"], 1.357, places=3)

        from folios.bounties.b03 import FOLIO as B03_FOLIO
        from law_glosses import LAW_GLOSSES

        self.assertEqual(B03_FOLIO["current_edition"], "REV 1.3")
        self.assertEqual(B03_FOLIO["date_redated"], "2026-11-15")
        self.assertNotIn("cost-premium", LAW_GLOSSES["b03"]["en"].lower())
        self.assertNotIn("curva no lineal de costo", LAW_GLOSSES["b03"]["es"].lower())

        b03_dump = json.dumps(B03_FOLIO, ensure_ascii=False).lower()
        for banned in (
            "design study",
            "estudio de diseño",
            "8% of global",
            "8% de las emisiones",
            "l/250 deflection limit",
            "scors a+",
        ):
            self.assertNotIn(banned, b03_dump)

        mjs_lower = (SRC / "modules" / "physics-discovery-crucible.mjs").read_text(encoding="utf-8").lower()
        self.assertNotIn("scors a+", mjs_lower)
        self.assertNotIn("l/250 deflection limit", mjs_lower)

        for path in (
            SRC / "bounties" / "b03" / "index.html",
            SRC / "es-mx" / "bounties" / "b03" / "index.html",
        ):
            raw = path.read_text(encoding="utf-8")
            head_lower = raw[: raw.index("</head>")].lower()
            self.assertNotIn("design study", head_lower, path)
            self.assertNotIn("estudio de diseño", head_lower, path)
            mount_strings = strings_in(raw, "div", "tp-folio-mount")
            joined = "\n".join(mount_strings).lower()
            self.assertIn("not a structural design method", joined, path)
            self.assertIn("none of its numbers may be used on a real structure", joined, path)
            self.assertIn("no un método de diseño estructural", joined, path)
            self.assertIn("ninguno de sus números puede usarse en una estructura real", joined, path)
            self.assertNotIn("scors a+", joined, path)
            self.assertNotIn("does not yet have a planted-defect mode", joined, path)
            self.assertNotIn("todavía no tiene un modo de defecto plantado", joined, path)
            self.assertIn("--planted-defect", joined, path)

        for b_idx in range(1, 7):
            skill_text = (ROOT / "skills" / "bounties" / f"b{b_idx:02d}" / "SKILL.md").read_text(encoding="utf-8")
            fm = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", skill_text, re.S)
            self.assertIsNotNone(fm, f"b{b_idx:02d} SKILL.md missing YAML frontmatter")
            for raw_line in (fm.group(1) if fm else "").splitlines():
                key, sep, val = raw_line.partition(":")
                self.assertEqual(sep, ":", raw_line)
                val_s = val.strip()
                if val_s and not (len(val_s) >= 2 and val_s[0] == val_s[-1] and val_s[0] in ('"', "'")):
                    self.assertNotIn(": ", val_s, f"Unquoted ': ' in b{b_idx:02d} SKILL.md: {raw_line}")
                    self.assertIsNone(re.search(r"(?:^|\s)#", val_s), f"Unquoted '#' in b{b_idx:02d} SKILL.md: {raw_line}")

        b03_skill_lower = (ROOT / "skills" / "bounties" / "b03" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertNotIn("design study", b03_skill_lower)
        self.assertNotIn("estudio de diseño", b03_skill_lower)
        self.assertNotIn("no planted-defect mode yet", b03_skill_lower)
        self.assertIn("supports --planted-defect", b03_skill_lower)
        self.assertIn("explanation only, not a design method", b03_skill_lower)
        self.assertIn("none of the numbers in this folio or harness may be used on a real structure", b03_skill_lower)

    def test_b02_matches_verifier_tolerances_and_rejects_planted_defect_and_bad_inputs(self) -> None:
        import importlib.util

        script = ROOT / "bounties" / "bounty_p1_surface_code_femoco.py"
        spec = importlib.util.spec_from_file_location("bounty_p1", script)
        mod = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(mod)

        for bad_p in (0.0, -0.001, 1.0, 1.2, float("nan"), float("inf"), True):
            with self.assertRaisesRegex(ValueError, r"p_phys must be finite and lie in \(0, 1\)"):
                mod.estimate_femoco_surface_code(p_phys=bad_p)  # type: ignore[arg-type]
            with self.assertRaisesRegex(ValueError, r"p_th must be finite and lie in \(0, 1\)"):
                mod.estimate_femoco_surface_code(p_th=bad_p)  # type: ignore[arg-type]
        for bad_d in (0, 1, 2, -3, 26, 27.0, True):
            with self.assertRaisesRegex(ValueError, r"distance must be an odd integer >= 3"):
                mod.estimate_femoco_surface_code(distance=bad_d)  # type: ignore[arg-type]
        for bad_data in (0, -5, True):
            with self.assertRaisesRegex(ValueError, r"n_data_tiles must be an integer >= 1"):
                mod.estimate_femoco_surface_code(n_data_tiles=bad_data)  # type: ignore[arg-type]
        for bad_fac in (-1, True):
            with self.assertRaisesRegex(ValueError, r"n_factory_tiles must be an integer >= 0"):
                mod.estimate_femoco_surface_code(n_factory_tiles=bad_fac)  # type: ignore[arg-type]

        # Strict boundary checks: p_phys == p_th fails; P_L == 1e-12 fails; shallow d = 15 fails; omitted factories fail.
        at_th = mod.estimate_femoco_surface_code(p_phys=0.01, distance=27)
        self.assertFalse(at_th["sub_threshold"])
        self.assertFalse(at_th["passes_surface_code_benchmark"])
        self.assertEqual(at_th["verdict"], "FAIL")

        p_exact_ceiling = 0.01 * ((1e-12 / 0.03) ** (1.0 / 14.0))
        at_ceil = mod.estimate_femoco_surface_code(p_phys=p_exact_ceiling, distance=27)
        self.assertTrue(at_ceil["sub_threshold"])
        self.assertFalse(at_ceil["meets_survival_ceiling"])
        self.assertEqual(at_ceil["verdict"], "FAIL")

        shallow = mod.estimate_femoco_surface_code(p_phys=0.001, distance=15)
        self.assertEqual(shallow["total_physical_qubits"], 132300)
        self.assertAlmostEqual(shallow["logical_error_per_round"], 3.0e-10, places=15)
        self.assertTrue(shallow["sub_threshold"])
        self.assertFalse(shallow["meets_survival_ceiling"])
        self.assertEqual(shallow["verdict"], "FAIL")

        no_fac = mod.estimate_femoco_surface_code(p_phys=0.001, distance=27, n_factory_tiles=0)
        self.assertTrue(no_fac["sub_threshold"])
        self.assertTrue(no_fac["meets_survival_ceiling"])
        self.assertFalse(no_fac["includes_distillation_factories"])
        self.assertEqual(no_fac["verdict"], "FAIL")

        bad_flag = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--unknown-flag"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(bad_flag.returncode, 0)

        normal_text = subprocess.run(
            [sys.executable, "-X", "utf8", str(script)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal_text.returncode, 0, normal_text.stdout + normal_text.stderr)
        self.assertIn("3.00e-16", normal_text.stdout)
        self.assertIn("428,652", normal_text.stdout)
        self.assertIn("PASS", normal_text.stdout)

        normal_json = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(normal_json.returncode, 0, normal_json.stdout + normal_json.stderr)
        payload = json.loads(normal_json.stdout)
        self.assertEqual(payload["verdict"], "PASS")
        self.assertTrue(payload["passes_surface_code_benchmark"])
        self.assertEqual(payload["code_distance_d"], 27)
        self.assertAlmostEqual(payload["logical_error_per_round"], 3.0e-16, places=21)
        self.assertEqual(payload["total_physical_qubits"], 428652)

        defect = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), "--planted-defect", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(defect.returncode, 0, defect.stdout + defect.stderr)
        defect_payload = json.loads(defect.stdout)
        self.assertEqual(defect_payload["verdict"], "FAIL")
        for case_key in ("above_threshold_case", "shallow_distance_case", "omitted_factory_case"):
            self.assertEqual(defect_payload[case_key]["verdict"], "FAIL", case_key)
            self.assertFalse(defect_payload[case_key]["passes_surface_code_benchmark"], case_key)
        self.assertFalse(defect_payload["above_threshold_case"]["sub_threshold"])
        self.assertTrue(defect_payload["shallow_distance_case"]["sub_threshold"])
        self.assertFalse(defect_payload["shallow_distance_case"]["meets_survival_ceiling"])
        self.assertTrue(defect_payload["omitted_factory_case"]["sub_threshold"])
        self.assertTrue(defect_payload["omitted_factory_case"]["meets_survival_ceiling"])
        self.assertFalse(defect_payload["omitted_factory_case"]["includes_distillation_factories"])

        from folios.bounties.b02 import FOLIO as B02_FOLIO

        self.assertEqual(B02_FOLIO["current_edition"], "REV 1.3")
        self.assertEqual(B02_FOLIO["date_redated"], "2026-11-15")
        b02_dump = json.dumps(B02_FOLIO, ensure_ascii=False).lower()
        for stale in (
            "99.7%",
            "escudo protector indestructible",
            "verificador determinista incorruptible",
            "predecir con certeza",
            "y de los conteos de teselas lógicas de reiher et al. (2017)",
            "450 million metric tons",
            "450 millones de toneladas métricas",
            "global greenhouse gas emissions",
        ):
            self.assertNotIn(stale, b02_dump)
        self.assertNotIn("everyday analogy:", B02_FOLIO["act2_analogy"].lower())
        self.assertNotIn("analogía cotidiana:", B02_FOLIO["act2_analogy_es"].lower())

        mjs_text = (SRC / "modules" / "physics-discovery-crucible.mjs").read_text(encoding="utf-8")
        self.assertIn("pass = p1 < 0.01 && pL < 1e-12;", mjs_text)
        self.assertNotIn("pymatching paired", mjs_text.lower())

        for path in (
            SRC / "bounties" / "b02" / "index.html",
            SRC / "es-mx" / "bounties" / "b02" / "index.html",
        ):
            raw = path.read_text(encoding="utf-8")
            low = raw.lower()
            self.assertNotIn("everyday analogy: everyday analogy", low, path)
            self.assertNotIn("analogía cotidiana: analogía cotidiana", low, path)
            self.assertNotIn("pymatching paired", low, path)
            self.assertNotIn("99.7%", low, path)
            self.assertNotIn("does not yet have a planted-defect mode", low, path)
            self.assertNotIn("todavía no tiene un modo de defecto plantado", low, path)
            self.assertIn("--planted-defect", low, path)

        b02_skill_lower = (ROOT / "skills" / "bounties" / "b02" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertNotIn("no planted-defect mode yet", b02_skill_lower)
        self.assertIn("supports --planted-defect", b02_skill_lower)



class CollectorTests(unittest.TestCase):
    def test_stray_end_tag_does_not_close_the_element_early(self) -> None:
        html = "<main><p>one</div></p><p>two</p></main><p>outside</p>"
        self.assertEqual(strings_in(html, "main"), ["one", "two"])

    def test_verdict_words_and_their_innocent_neighbours(self) -> None:
        for text in ("Verdict: PASSED", "FAILED", "Veredicto", "winners", "ganador", "premiados", "awarded"):
            self.assertIsNotNone(VERDICT_WORD.search(text), text)
        for text in ("pulls the tires toward the asphalt", "lets air pass through", "a pass-through duct", "Holcim Awards"):
            self.assertIsNone(VERDICT_WORD.search(text), text)

if __name__ == "__main__":
    unittest.main()
