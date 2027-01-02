#!/usr/bin/env python3
"""Tests for the zero-HTML-bloat Curiosity Lenses & local-only reading memory chooser."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover
    sync_playwright = None

from tests.test_a11y_axe import _load_csp_header, find_chrome
from tests.test_film_facade_browser import serve_with_headers
from tests.test_magazine_cover import page

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
ROUTER_JS = SRC / "modules" / "folio-router.mjs"
INDEX_MJS = SRC / "modules" / "contents-index.mjs"


def _load_contents_index() -> list[dict]:
    text = INDEX_MJS.read_text(encoding="utf-8")
    m = re.search(r"export const CONTENTS_INDEX = (\[.*\]);\s*\Z", text, re.S)
    assert m is not None, "contents-index.mjs must export CONTENTS_INDEX JSON array"
    return json.loads(m.group(1))


class ContentsChooserMarkupTests(unittest.TestCase):
    def test_html_stays_bloat_free_and_css_rules_present(self) -> None:
        css = (SRC / "informatico.css").read_text(encoding="utf-8")
        for selector in (".tp-contents-controls", ".tp-contents-lens-btn", ".tp-contents-continue", 'li[data-read="true"]'):
            self.assertIn(selector, css)

        index_rows = _load_contents_index()
        self.assertGreater(len(index_rows), 80)
        for row in index_rows:
            self.assertNotIn("data-item-key", row)
            self.assertRegex(row["path"], r"^[a-z0-9-]+(?:/[a-z0-9-]+)*/$")

        for rel in ("index.html", "es-mx/index.html", "engineering/e07/index.html", "es-mx/math/m11/index.html"):
            dialog = page(rel).by_id("tp-contents")
            self.assertIsNotNone(dialog, rel)
            # Chooser controls and drawer list items hydrate from shared modules/contents-index.mjs with zero HTML bloat.
            self.assertIsNone(dialog.by_id("tp-contents-continue"), rel)
            groups = [ol for ol in dialog.find_all("ol") if "data-contents-group" in ol.attrs]
            self.assertGreaterEqual(len(groups), 11, rel)
            inline_items = [
                li for li in dialog.find_all("li")
                if "data-contents-item" in li.attrs or "data-contents-bounty-item" in li.attrs
            ]
            self.assertEqual(inline_items, [], rel)

    def test_folio_router_is_csp_safe_and_api_free(self) -> None:
        for mod_path in (ROUTER_JS, INDEX_MJS):
            js = mod_path.read_text(encoding="utf-8")
            code_only = re.sub(r"/\*.*?\*/|//[^\n]*", "", js, flags=re.S)
            self.assertNotIn(".innerHTML", code_only, mod_path.name)
            self.assertNotIn(".style.", code_only, mod_path.name)
            self.assertNotIn("fetch(", code_only, mod_path.name)
            self.assertNotIn("XMLHttpRequest", code_only, mod_path.name)
            self.assertNotIn("https://", code_only, mod_path.name)
            self.assertNotIn("http://", code_only, mod_path.name)
            for forbidden in ("coming soon", "release date", "publishing date", "world economic forum", "gates foundation"):
                self.assertNotIn(forbidden, js.lower(), mod_path.name)


@unittest.skipIf(shutil.which("node") is None, "Node.js is not installed")
class ContentsChooserNodeModuleTests(unittest.TestCase):
    def test_node_es_module_lenses_localstorage_and_allowlist(self) -> None:
        router_uri = ROUTER_JS.resolve().as_uri()
        script = f"""
import assert from "node:assert/strict";
import {{ normalizeItemKey, lensesForKey, hydrateContentsDialog, initFolioRouter }} from {json.dumps(router_uri)};
import {{ CONTENTS_INDEX }} from {json.dumps(INDEX_MJS.resolve().as_uri())};

assert.equal(normalizeItemKey("../../engineering/e07/"), "engineering/e07/");
assert.equal(normalizeItemKey("./es-mx/math/m11/"), "math/m11/");
assert.equal(normalizeItemKey("javascript:alert(1)"), "");
assert.equal(normalizeItemKey("https://evil.example/x/"), "");
assert.equal(normalizeItemKey("/absolute/path/"), "");

assert.deepEqual(lensesForKey("engineering/e01/"), ["build"]);
assert.deepEqual(lensesForKey("engineering/e07/"), ["build", "ai"]);
assert.deepEqual(lensesForKey("engineering/golf-gti/"), ["build", "classics"]);
assert.deepEqual(lensesForKey("architecture/a08/"), ["build", "ai"]);
assert.deepEqual(lensesForKey("physics/p01/"), ["ai"]);
assert.deepEqual(lensesForKey("math/m11/"), ["ai"]);
assert.deepEqual(lensesForKey("timegravity/t01/"), ["ai"]);
assert.deepEqual(lensesForKey("bounties/b04/"), ["build", "classics"]);
assert.deepEqual(lensesForKey("toolchain/x01/"), ["classics"]);
assert.deepEqual(lensesForKey("toolchain/street-tree-shade/"), ["build", "classics"]);

class MockEl {{
  constructor(tag) {{
    this.tagName = tag.toUpperCase();
    this.attrs = {{}};
    this.children = [];
    this.parentNode = null;
    this.listeners = {{}};
    this.hidden = false;
    this.textContent = "";
    this.id = "";
    this.className = "";
    this.value = "";
    this.open = false;
    this.dataset = {{}};
    this.classList = {{
      add: () => {{}},
      remove: () => {{}},
      toggle: () => {{}},
    }};
  }}
  setAttribute(k, v) {{
    const s = String(v);
    this.attrs[k] = s;
    if (k === "id") this.id = s;
    if (k === "class") this.className = s;
  }}
  getAttribute(k) {{
    return Object.prototype.hasOwnProperty.call(this.attrs, k) ? this.attrs[k] : null;
  }}
  removeAttribute(k) {{
    delete this.attrs[k];
    if (k === "data-bound") delete this.dataset.bound;
  }}
  appendChild(child) {{
    child.parentNode = this;
    this.children.push(child);
    return child;
  }}
  insertBefore(node, ref) {{
    node.parentNode = this;
    const i = this.children.indexOf(ref);
    if (i >= 0) this.children.splice(i, 0, node);
    else this.children.push(node);
    return node;
  }}
  addEventListener(type, fn) {{
    (this.listeners[type] ||= []).push(fn);
  }}
  dispatch(type, ev = {{}}) {{
    for (const fn of this.listeners[type] || []) fn(ev);
  }}
  walk() {{
    const out = [];
    for (const c of this.children) {{
      out.push(c, ...c.walk());
    }}
    return out;
  }}
  matches(sel) {{
    if (sel.startsWith("#")) return this.id === sel.slice(1);
    if (sel.startsWith(".")) return this.className.split(/\\s+/).includes(sel.slice(1));
    const attrM = sel.match(/^([a-z0-9]*)\\[([^\\]=]+)(?:="([^"]*)")?\\](?::not\\(\\[hidden\\]\\))?$/i);
    if (attrM) {{
      if (attrM[1] && this.tagName.toLowerCase() !== attrM[1].toLowerCase()) return false;
      const val = this.getAttribute(attrM[2]);
      if (val === null) return false;
      if (attrM[3] !== undefined && val !== attrM[3]) return false;
      if (sel.endsWith(":not([hidden])") && this.hidden) return false;
      return true;
    }}
    return this.tagName.toLowerCase() === sel.toLowerCase();
  }}
  querySelector(sel) {{
    return this.querySelectorAll(sel)[0] || null;
  }}
  querySelectorAll(sel) {{
    const parts = sel.split(",").map((s) => s.trim());
    return this.walk().filter((el) => parts.some((p) => {{
      if (p.includes(" ")) {{
        const [anc, desc] = p.split(/\\s+/, 2);
        return el.matches(desc) && el.parentNode && (el.parentNode.matches(anc) || el.parentNode.parentNode?.matches(anc));
      }}
      return el.matches(p);
    }}));
  }}
}}

const store = new Map();
const docEl = new MockEl("html");
docEl.lang = "en";
const dialog = new MockEl("dialog");
dialog.setAttribute("id", "tp-contents");
dialog.showModal = () => {{ dialog.open = true; }};
dialog.close = () => {{ dialog.open = false; dialog.dispatch("close"); }};
const inner = new MockEl("div");
inner.setAttribute("class", "tp-contents-inner");
const search = new MockEl("input");
search.setAttribute("id", "tp-contents-search");
const empty = new MockEl("p");
empty.setAttribute("id", "tp-contents-empty");
empty.hidden = true;
const colEng = new MockEl("section");
colEng.setAttribute("class", "tp-contents-col");
const olEng = new MockEl("ol");
const liE01 = new MockEl("li");
liE01.setAttribute("data-contents-item", "");
liE01.setAttribute("data-search", "e01 sponge");
const aE01 = new MockEl("a");
aE01.setAttribute("href", "./engineering/e01/");
const tE01 = new MockEl("span");
tE01.setAttribute("class", "tp-contents-title");
tE01.setAttribute("data-en", "Sponge water");
tE01.setAttribute("data-es", "Agua en esponja");
aE01.appendChild(tE01);
liE01.appendChild(aE01);
olEng.appendChild(liE01);
colEng.appendChild(olEng);

const colMath = new MockEl("section");
colMath.setAttribute("class", "tp-contents-col");
const olMath = new MockEl("ol");
const liM11 = new MockEl("li");
liM11.setAttribute("data-contents-item", "");
liM11.setAttribute("data-search", "m11 kakeya");
const aM11 = new MockEl("a");
aM11.setAttribute("href", "./math/m11/");
aM11.setAttribute("aria-current", "page");
const tM11 = new MockEl("span");
tM11.setAttribute("class", "tp-contents-title");
tM11.setAttribute("data-en", "Lines in every direction");
tM11.setAttribute("data-es", "Agujas en toda dirección");
aM11.appendChild(tM11);
liM11.appendChild(aM11);
olMath.appendChild(liM11);
colMath.appendChild(olMath);

inner.appendChild(search);
inner.appendChild(empty);
inner.appendChild(colEng);
inner.appendChild(colMath);
dialog.appendChild(inner);

const winListeners = {{}};
globalThis.Element = MockEl;
globalThis.document = {{
  documentElement: docEl,
  createElement: (tag) => new MockEl(tag),
  getElementById: (id) => dialog.id === id ? dialog : dialog.querySelector("#" + id),
  querySelectorAll: (sel) => dialog.querySelectorAll(sel),
}};
globalThis.window = {{
  scrollX: 0,
  scrollY: 0,
  innerWidth: 1200,
  localStorage: {{
    getItem: (k) => store.has(k) ? store.get(k) : null,
    setItem: (k, v) => store.set(k, String(v)),
    removeItem: (k) => store.delete(k),
  }},
  addEventListener: (t, fn) => (winListeners[t] ||= []).push(fn),
  scrollTo: () => {{}},
}};

// Seed an injected bogus key first to prove allowlist ignores unknown keys.
store.set("informatico.last.v1", "javascript:alert(1)");
initFolioRouter();

// Visiting m11 records math/m11/ and marks it read.
assert.deepEqual(JSON.parse(store.get("informatico.read.v1")), ["math/m11/"]);
assert.equal(store.get("informatico.last.v1"), "math/m11/");
assert.equal(liM11.getAttribute("data-read"), "true");
// Continue bar is hidden on the same page.
assert.equal(dialog.querySelector("#tp-contents-continue").hidden, true);

// Clicking Build & Shelter hides m11, shows e01, and persists lens.
const buildBtn = dialog.querySelector('[data-contents-lens="build"]');
buildBtn.dispatch("click");
assert.equal(store.get("informatico.contents.lens.v1"), "build");
assert.equal(liE01.hidden, false);
assert.equal(liM11.hidden, true);

// Simulate navigating to cover (no aria-current) and re-initializing: Continue bar shows math/m11/.
aM11.removeAttribute("aria-current");
dialog.removeAttribute("data-bound");
const oldControls = dialog.querySelector(".tp-contents-controls");
inner.children = inner.children.filter((c) => c !== oldControls);
initFolioRouter();

assert.equal(store.get("informatico.contents.lens.v1"), "build");
assert.equal(dialog.querySelector("#tp-contents-continue").hidden, false);
assert.equal(dialog.querySelector("#tp-contents-continue-link").getAttribute("href"), "./math/m11/");
assert.equal(dialog.querySelector("#tp-contents-continue-link").textContent, "Lines in every direction");

// Toggle Unread only under All hides m11.
dialog.querySelector('[data-contents-lens="all"]').dispatch("click");
dialog.querySelector('[data-contents-unread]').dispatch("click");
assert.equal(liM11.hidden, true);
assert.equal(liE01.hidden, false);

// Clear memory wipes all 4 keys and restores items.
dialog.querySelector('[data-clear-reading-memory]').dispatch("click");
assert.equal(store.size, 0);
assert.equal(dialog.querySelector("#tp-contents-continue").hidden, true);
assert.equal(liM11.hidden, false);
// Verify hydrateContentsDialog populates empty <ol data-contents-group="..."> skeletons at nested /es-mx/ depth.
const esDocEl = new MockEl("html");
esDocEl.lang = "es-MX";
const skelDialog = new MockEl("dialog");
skelDialog.setAttribute("id", "tp-contents");
skelDialog.setAttribute("data-active-item", "engineering/e06/");
const secLink = new MockEl("a");
secLink.setAttribute("data-contents-section", "engineering");
secLink.setAttribute("href", "../../engineering/");
skelDialog.appendChild(secLink);
for (const g of ["engineering", "architecture", "physics", "math", "eng-specials", "arch-specials", "timegravity", "essays", "space", "bounties", "toolchain", "city-tools"]) {{
  const ol = new MockEl("ol");
  ol.setAttribute("data-contents-group", g);
  skelDialog.appendChild(ol);
}}
hydrateContentsDialog(skelDialog, {{
  documentElement: esDocEl,
  createElement: (tag) => new MockEl(tag),
  createTextNode: (txt) => {{ const sp = new MockEl("span"); sp.textContent = txt; return sp; }},
}}, CONTENTS_INDEX);
const hydratedItems = skelDialog.querySelectorAll("li[data-contents-item], li[data-contents-bounty-item]");
assert.ok(hydratedItems.length > 80, "expected >80 hydrated items");
const activeLinks = skelDialog.querySelectorAll('a[aria-current="page"]');
assert.equal(activeLinks.length, 1);
assert.equal(activeLinks[0].getAttribute("href"), "../../engineering/e06/");
const activeTitle = activeLinks[0].querySelector(".tp-contents-title");
assert.equal(activeTitle.textContent, activeTitle.getAttribute("data-es"));

console.log("NODE_CHOOSER_OK");
"""
        proc = subprocess.run(
            ["node", "--input-type=module", "-e", script],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("NODE_CHOOSER_OK", proc.stdout)


@unittest.skipIf(sync_playwright is None, "Playwright is not installed in this Python")
class ContentsChooserBrowserTests(unittest.TestCase):
    def test_lenses_localstorage_and_continue_reading_under_strict_csp(self) -> None:
        chrome = find_chrome()
        if chrome is None:
            self.skipTest("No Chromium binary found")
        headers = {"Content-Security-Policy": _load_csp_header()}
        httpd, base_url = serve_with_headers(SRC, headers)
        base_url = base_url.rstrip("/")
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(executable_path=str(chrome), headless=True)
                context = browser.new_context(viewport={"width": 1280, "height": 860})
                tab = context.new_page()
                errors: list[str] = []
                tab.on("pageerror", lambda err: errors.append(str(err)))
                tab.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)

                tab.goto(f"{base_url}/engineering/e07/", wait_until="load")
                tab.wait_for_function("document.getElementById('tp-contents').dataset.bound === 'true'")
                read_list = json.loads(tab.evaluate("localStorage.getItem('informatico.read.v1')"))
                self.assertIn("engineering/e07/", read_list)
                self.assertEqual(tab.evaluate("localStorage.getItem('informatico.last.v1')"), "engineering/e07/")

                tab.goto(f"{base_url}/", wait_until="load")
                tab.wait_for_function("document.getElementById('tp-contents').dataset.bound === 'true'")
                tab.click(".tp-masthead-tools [data-open-contents]")
                tab.wait_for_function("document.getElementById('tp-contents').open === true")

                continue_href = tab.evaluate("document.getElementById('tp-contents-continue-link').getAttribute('href')")
                continue_hidden = tab.evaluate("document.getElementById('tp-contents-continue').hidden")
                self.assertFalse(continue_hidden)
                self.assertEqual(continue_href, "./engineering/e07/")
                self.assertEqual(
                    tab.evaluate("document.querySelector('#tp-contents li[data-item-key=\"engineering/e07/\"]').getAttribute('data-read')"),
                    "true",
                )

                tab.click('#tp-contents [data-contents-lens="ai"]')
                self.assertEqual(tab.evaluate("localStorage.getItem('informatico.contents.lens.v1')"), "ai")
                self.assertTrue(tab.evaluate("document.querySelector('#tp-contents li[data-item-key=\"engineering/e01/\"]').hidden"))
                self.assertFalse(tab.evaluate("document.querySelector('#tp-contents li[data-item-key=\"math/m11/\"]').hidden"))

                tab.set_viewport_size({"width": 375, "height": 812})
                overflow = tab.evaluate("(() => { const d = document.getElementById('tp-contents'); return d.scrollWidth - d.clientWidth; })()")
                self.assertLessEqual(overflow, 0)
                self.assertEqual(errors, [])
                browser.close()
        finally:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
