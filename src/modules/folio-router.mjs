/**
 * @module folio-router
 * Site navigation for Informatico.ai: the Contents dialog (the seven sections, curiosity lenses,
 * local-only reading memory, and every essay and tool one click from any page) with live search.
 * Zero HTML bloat, zero network calls, zero inline styles, strict relative-path allowlist.
 *
 * While the dialog is open the page behind it does not scroll (html.tp-contents-open in informatico.css) and
 * closing puts the page back where it was. The dialog's heading takes the opening focus (autofocus in the HTML),
 * so a phone does not raise its keyboard and resize the view; the search field is focused only where there is a
 * keyboard and a fine pointer.
 */

import { CONTENTS_INDEX } from "./contents-index.mjs";

const KEY_LENS = "informatico.contents.lens.v1";
const KEY_UNREAD = "informatico.contents.unread.v1";
const KEY_READ = "informatico.read.v1";
const KEY_LAST = "informatico.last.v1";
const VALID_LENSES = new Set(["all", "build", "ai", "classics"]);
const SAFE_ITEM_KEY_RE = /^[a-z0-9-]+(?:\/[a-z0-9-]+)*\/$/;
const SAFE_REL_PREFIX_RE = /^(?:|\.\/|(?:\.\.\/)+)$/;
const MAX_READ_ITEMS = 120;

const LENS_DEFS = [
  { id: "all", en: "All", es: "Todo" },
  { id: "build", en: "Build & Shelter", es: "Construir y habitar" },
  { id: "ai", en: "AI & Frontier", es: "IA y frontera" },
  { id: "classics", en: "Classics & Tools", es: "Clásicos y herramientas" },
];

export function normalizeItemKey(href) {
  if (typeof href !== "string" || !href) return "";
  let s = href.split("#")[0].split("?")[0].trim();
  if (!s || s.includes(":") || s.startsWith("/")) return "";
  while (s.startsWith("./") || s.startsWith("../")) {
    s = s.startsWith("./") ? s.slice(2) : s.slice(3);
  }
  if (s.startsWith("es-mx/")) {
    s = s.slice(6);
  }
  return SAFE_ITEM_KEY_RE.test(s) ? s : "";
}

export function lensesForKey(key) {
  const parts = String(key || "").split("/").filter(Boolean);
  const section = parts[0] || "";
  const slug = parts[1] || "";
  if (section === "engineering") {
    if (slug === "golf-gti" || slug === "mini-jcw") return ["build", "classics"];
    if (slug === "e07" || slug === "e08" || slug === "e12") return ["build", "ai"];
    return ["build"];
  }
  if (section === "architecture") {
    if (slug === "sagrada-familia") return ["build", "classics"];
    if (slug === "a08") return ["build", "ai"];
    return ["build"];
  }
  if (section === "physics") {
    return slug === "p07" || slug === "p08" ? ["build", "ai"] : ["ai"];
  }
  if (section === "math") {
    return slug === "m07" || slug === "m08" ? ["build", "ai"] : ["ai"];
  }
  if (section === "timegravity") return ["ai"];
  if (section === "space") return ["ai"];
  if (section === "bounties") {
    return slug === "b03" || slug === "b04" ? ["build", "classics"] : ["ai", "classics"];
  }
  if (section === "toolchain") {
    if (slug === "x03" || slug === "x05" || slug === "x06" || !/^x\d+$/.test(slug)) {
      return ["build", "classics"];
    }
    return ["classics"];
  }
  if (section === "essays") return ["build", "ai"];
  return ["build"];
}

function readStorage(key) {
  try {
    return typeof window !== "undefined" && window.localStorage ? window.localStorage.getItem(key) : null;
  } catch {
    return null;
  }
}

function writeStorage(key, value) {
  try {
    if (typeof window !== "undefined" && window.localStorage) window.localStorage.setItem(key, value);
  } catch {
    // Ignore storage quota or private-browsing blocks cleanly.
  }
}

function removeStorage(key) {
  try {
    if (typeof window !== "undefined" && window.localStorage) window.localStorage.removeItem(key);
  } catch {
    // Ignore storage blocks cleanly.
  }
}

function loadReadKeys() {
  const raw = readStorage(KEY_READ);
  if (!raw) return [];
  try {
    const parsed = JSON.parse(raw);
    if (!Array.isArray(parsed)) return [];
    const seen = new Set();
    const out = [];
    for (const item of parsed) {
      if (typeof item === "string" && SAFE_ITEM_KEY_RE.test(item) && !seen.has(item)) {
        seen.add(item);
        out.push(item);
      }
      if (out.length >= MAX_READ_ITEMS) break;
    }
    return out;
  } catch {
    return [];
  }
}

function saveReadKeys(keys) {
  writeStorage(KEY_READ, JSON.stringify(keys.slice(-MAX_READ_ITEMS)));
}

function buildChooserControls(doc, isEs) {
  const controls = doc.createElement("div");
  controls.className = "tp-contents-controls";

  const lensesGroup = doc.createElement("div");
  lensesGroup.className = "tp-contents-lenses";
  lensesGroup.setAttribute("role", "group");
  lensesGroup.setAttribute("data-aria-en", "Filter by curiosity");
  lensesGroup.setAttribute("data-aria-es", "Filtrar por interés");
  lensesGroup.setAttribute("aria-label", isEs ? "Filtrar por interés" : "Filter by curiosity");

  const lensBtns = [];
  for (const def of LENS_DEFS) {
    const btn = doc.createElement("button");
    btn.type = "button";
    btn.className = "tp-contents-lens-btn";
    btn.setAttribute("data-contents-lens", def.id);
    btn.setAttribute("aria-pressed", def.id === "all" ? "true" : "false");
    btn.setAttribute("data-en", def.en);
    btn.setAttribute("data-es", def.es);
    btn.textContent = isEs ? def.es : def.en;
    lensesGroup.appendChild(btn);
    lensBtns.push(btn);
  }

  const unreadBtn = doc.createElement("button");
  unreadBtn.type = "button";
  unreadBtn.className = "tp-contents-lens-btn tp-contents-unread-btn";
  unreadBtn.setAttribute("data-contents-unread", "");
  unreadBtn.setAttribute("aria-pressed", "false");
  unreadBtn.setAttribute("data-en", "Unread only");
  unreadBtn.setAttribute("data-es", "Sin leer");
  unreadBtn.textContent = isEs ? "Sin leer" : "Unread only";
  lensesGroup.appendChild(unreadBtn);

  const continueBox = doc.createElement("div");
  continueBox.id = "tp-contents-continue";
  continueBox.className = "tp-contents-continue";
  continueBox.hidden = true;

  const continueLabel = doc.createElement("span");
  continueLabel.className = "tp-contents-continue-label";
  continueLabel.setAttribute("data-en", "Continue reading:");
  continueLabel.setAttribute("data-es", "Seguir leyendo:");
  continueLabel.textContent = isEs ? "Seguir leyendo:" : "Continue reading:";

  const continueLink = doc.createElement("a");
  continueLink.id = "tp-contents-continue-link";
  continueLink.className = "tp-contents-continue-link";
  continueLink.setAttribute("href", "./");

  const clearMemoryBtn = doc.createElement("button");
  clearMemoryBtn.type = "button";
  clearMemoryBtn.className = "tp-contents-clear-btn";
  clearMemoryBtn.setAttribute("data-clear-reading-memory", "");
  clearMemoryBtn.setAttribute("data-en", "Clear memory");
  clearMemoryBtn.setAttribute("data-es", "Borrar historial");
  clearMemoryBtn.textContent = isEs ? "Borrar historial" : "Clear memory";

  continueBox.appendChild(continueLabel);
  continueBox.appendChild(continueLink);
  continueBox.appendChild(clearMemoryBtn);

  const statusEl = doc.createElement("p");
  statusEl.id = "tp-contents-status";
  statusEl.className = "tp-contents-status";
  statusEl.setAttribute("aria-live", "polite");
  statusEl.hidden = true;

  controls.appendChild(lensesGroup);
  controls.appendChild(continueBox);
  controls.appendChild(statusEl);

  return { controls, lensBtns, unreadBtn, continueBox, continueLink, clearMemoryBtn, statusEl };
}

function resolveDialogRelPrefix(dialog) {
  const secLink = dialog.querySelector('a[data-contents-section="engineering"]');
  const rawHref = secLink ? secLink.getAttribute("href") || "" : "";
  if (rawHref.endsWith("engineering/")) {
    const candidate = rawHref.slice(0, -"engineering/".length);
    if (SAFE_REL_PREFIX_RE.test(candidate)) return candidate;
  }
  return "./";
}

export function hydrateContentsDialog(dialog, doc = document, index = CONTENTS_INDEX) {
  if (!dialog || !doc || !Array.isArray(index)) return;
  const groupLists = dialog.querySelectorAll("ol[data-contents-group]");
  if (!groupLists || !groupLists.length) return;

  const basePrefix = resolveDialogRelPrefix(dialog);
  const rawActive = dialog.getAttribute("data-active-item") || "";
  const activeItem = SAFE_ITEM_KEY_RE.test(rawActive) ? rawActive : "";
  const isEs = Boolean(doc.documentElement && doc.documentElement.lang === "es-MX");

  const byGroup = new Map();
  for (const entry of index) {
    if (!entry || typeof entry.group !== "string" || typeof entry.path !== "string") continue;
    if (!SAFE_ITEM_KEY_RE.test(entry.path)) continue;
    let bucket = byGroup.get(entry.group);
    if (!bucket) {
      bucket = [];
      byGroup.set(entry.group, bucket);
    }
    bucket.push(entry);
  }

  let markedActive = false;
  groupLists.forEach((ol) => {
    if (ol.querySelector("li")) return;
    const groupKey = ol.getAttribute("data-contents-group") || "";
    const entries = byGroup.get(groupKey) || [];
    for (const entry of entries) {
      const li = doc.createElement("li");
      li.setAttribute(entry.kind === "item" ? "data-contents-item" : "data-contents-bounty-item", "");
      li.setAttribute("data-search", String(entry.search || ""));

      const link = doc.createElement("a");
      link.setAttribute("href", basePrefix + entry.path);
      if (!markedActive && activeItem && entry.path === activeItem) {
        link.setAttribute("aria-current", "page");
        markedActive = true;
      }

      const idSpan = doc.createElement("span");
      idSpan.className = "tp-contents-id";
      idSpan.setAttribute("class", "tp-contents-id");
      idSpan.textContent = String(entry.id || "");

      const titleSpan = doc.createElement("span");
      titleSpan.className = "tp-contents-title";
      titleSpan.setAttribute("class", "tp-contents-title");
      const titleEn = String(entry.en || "");
      const titleEs = String(entry.es || titleEn);
      titleSpan.setAttribute("data-en", titleEn);
      titleSpan.setAttribute("data-es", titleEs);
      titleSpan.textContent = isEs ? titleEs : titleEn;

      link.appendChild(idSpan);
      if (typeof doc.createTextNode === "function") {
        link.appendChild(doc.createTextNode(" "));
      }
      link.appendChild(titleSpan);
      li.appendChild(link);
      ol.appendChild(li);
    }
  });
}

// Search ignores capitals and accents: "calefaccion" finds "calefacción".
export function foldText(text) {
  return text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

export function initFolioRouter() {
  const dialog = document.getElementById("tp-contents");
  if (!dialog || dialog.dataset.bound === "true") return;
  dialog.dataset.bound = "true";

  hydrateContentsDialog(dialog, document, CONTENTS_INDEX);

  const openers = document.querySelectorAll("[data-open-contents]");
  const search = document.getElementById("tp-contents-search");
  const empty = document.getElementById("tp-contents-empty");
  const items = dialog.querySelectorAll("li[data-contents-item], li[data-contents-bounty-item]");
  const cols = dialog.querySelectorAll(".tp-contents-col");
  const seriesSections = dialog.querySelectorAll(".tp-contents-series");
  const bountySections = dialog.querySelectorAll(".tp-contents-bounties");
  const sectionList = dialog.querySelector(".tp-contents-sections");
  const root = document.documentElement;
  const initialEs = root.lang === "es-MX";
  let lastOpener = null;
  let pageAt = null;

  const {
    controls,
    lensBtns,
    unreadBtn,
    continueBox,
    continueLink,
    clearMemoryBtn,
    statusEl,
  } = buildChooserControls(document, initialEs);

  if (empty && empty.parentNode) {
    empty.parentNode.insertBefore(controls, empty);
  } else {
    const inner = dialog.querySelector(".tp-contents-inner") || dialog;
    inner.appendChild(controls);
  }

  // Build an allowlisted lookup table from the page's own DOM links before reading localStorage.
  const catalogByKey = new Map();
  const itemMeta = new Map();
  let currentItemKey = "";
  items.forEach((li) => {
    const link = li.querySelector("a[href]");
    if (!link) return;
    const key = normalizeItemKey(link.getAttribute("href") || "");
    if (!key) return;
    const lenses = lensesForKey(key);
    li.setAttribute("data-item-key", key);
    li.setAttribute("data-lens", lenses.join(" "));
    itemMeta.set(li, { key, lenses });
    const titleEl = link.querySelector(".tp-contents-title");
    catalogByKey.set(key, {
      href: link.getAttribute("href") || "",
      titleEn: (titleEl && titleEl.getAttribute("data-en")) || link.textContent || key,
      titleEs: (titleEl && titleEl.getAttribute("data-es")) || link.textContent || key,
    });
    if (link.getAttribute("aria-current") === "page") {
      currentItemKey = key;
    }
  });

  let readList = loadReadKeys();
  if (currentItemKey && catalogByKey.has(currentItemKey)) {
    readList = readList.filter((k) => k !== currentItemKey);
    readList.push(currentItemKey);
    saveReadKeys(readList);
    writeStorage(KEY_LAST, currentItemKey);
  }
  let readSet = new Set(readList);

  const savedLens = readStorage(KEY_LENS);
  let activeLens = savedLens && VALID_LENSES.has(savedLens) ? savedLens : "all";
  let unreadOnly = readStorage(KEY_UNREAD) === "1";

  function syncReadMarkers() {
    items.forEach((li) => {
      const meta = itemMeta.get(li);
      if (meta && readSet.has(meta.key)) {
        li.setAttribute("data-read", "true");
      } else {
        li.removeAttribute("data-read");
      }
    });
  }

  function syncContinueBar(isEs) {
    const lastKey = readStorage(KEY_LAST) || "";
    const entry = SAFE_ITEM_KEY_RE.test(lastKey) ? catalogByKey.get(lastKey) : null;
    if (!entry || lastKey === currentItemKey) {
      continueBox.hidden = true;
      return;
    }
    continueLink.setAttribute("href", entry.href);
    continueLink.textContent = isEs ? entry.titleEs : entry.titleEn;
    continueBox.hidden = false;
  }

  function syncControlText(isEs) {
    controls.querySelectorAll("[data-en][data-es]").forEach((el) => {
      el.textContent = el.getAttribute(isEs ? "data-es" : "data-en") || "";
    });
    dialog.querySelectorAll(".tp-contents-title[data-en][data-es]").forEach((el) => {
      el.textContent = el.getAttribute(isEs ? "data-es" : "data-en") || "";
    });
  }

  function syncLensControls() {
    lensBtns.forEach((btn) => {
      const lens = btn.getAttribute("data-contents-lens") || "";
      btn.setAttribute("aria-pressed", lens === activeLens ? "true" : "false");
    });
    unreadBtn.setAttribute("aria-pressed", unreadOnly ? "true" : "false");
  }

  function lockPage() {
    pageAt = { left: window.scrollX, top: window.scrollY };
    // A scrollbar that takes up width (not an overlay one) leaves a gap when it goes: keep its gutter.
    root.classList.toggle("tp-contents-gutter", window.innerWidth > root.clientWidth);
    root.classList.add("tp-contents-open");
  }

  function unlockPage() {
    root.classList.remove("tp-contents-open", "tp-contents-gutter");
    if (pageAt) window.scrollTo({ left: pageAt.left, top: pageAt.top, behavior: "instant" });
    pageAt = null;
  }

  function setExpanded(value) {
    openers.forEach((btn) => btn.setAttribute("aria-expanded", value ? "true" : "false"));
  }

  function applyFilters() {
    const q = foldText((search && search.value ? search.value : "").trim());
    const isEs = root.lang === "es-MX";
    let shown = 0;
    items.forEach((li) => {
      const haystack = foldText((li.getAttribute("data-search") || "") + " " + (li.textContent || ""));
      const matchSearch = !q || haystack.includes(q);
      const meta = itemMeta.get(li);
      const matchLens = activeLens === "all" || (meta ? meta.lenses.includes(activeLens) : false);
      const matchUnread = !unreadOnly || li.getAttribute("data-read") !== "true";
      const match = matchSearch && matchLens && matchUnread;
      li.hidden = !match;
      if (match) shown += 1;
    });
    seriesSections.forEach((sec) => {
      sec.hidden = !sec.querySelector("li[data-contents-bounty-item]:not([hidden])");
    });
    cols.forEach((col) => {
      col.hidden = !col.querySelector("li[data-contents-item]:not([hidden]), li[data-contents-bounty-item]:not([hidden])");
    });
    bountySections.forEach((sec) => {
      sec.hidden = !sec.querySelector("li[data-contents-bounty-item]:not([hidden])");
    });
    if (empty) empty.hidden = shown > 0;
    const filtered = q !== "" || activeLens !== "all" || unreadOnly;
    statusEl.hidden = !filtered;
    if (filtered) {
      statusEl.textContent = isEs
        ? `Mostrando ${shown} de ${items.length}`
        : `Showing ${shown} of ${items.length}`;
    }
    // The section list is navigation, not a search result: it steps aside while a search is typed.
    if (sectionList) sectionList.hidden = q !== "";
  }

  lensBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = btn.getAttribute("data-contents-lens") || "all";
      if (!VALID_LENSES.has(next)) return;
      activeLens = next;
      writeStorage(KEY_LENS, activeLens);
      syncLensControls();
      applyFilters();
    });
  });

  unreadBtn.addEventListener("click", () => {
    unreadOnly = !unreadOnly;
    writeStorage(KEY_UNREAD, unreadOnly ? "1" : "0");
    syncLensControls();
    applyFilters();
  });

  clearMemoryBtn.addEventListener("click", () => {
    removeStorage(KEY_READ);
    removeStorage(KEY_LAST);
    removeStorage(KEY_LENS);
    removeStorage(KEY_UNREAD);
    readSet = new Set();
    activeLens = "all";
    unreadOnly = false;
    syncReadMarkers();
    syncContinueBar(root.lang === "es-MX");
    syncLensControls();
    applyFilters();
  });

  openers.forEach((btn) => {
    btn.addEventListener("click", () => {
      if (typeof dialog.showModal !== "function" || dialog.open) return;
      lastOpener = btn;
      lockPage();
      dialog.showModal();
      dialog.scrollTop = 0;
      setExpanded(true);
      // A touch screen would answer a focused text field with its keyboard, which resizes the view.
      const typing = "(min-width: 601px) and (hover: hover) and (pointer: fine)";
      if (search && window.matchMedia && window.matchMedia(typing).matches) {
        search.focus({ preventScroll: true });
      }
    });
  });

  dialog.addEventListener("close", () => {
    setExpanded(false);
    if (search && search.value) {
      search.value = "";
    }
    applyFilters();
    if (lastOpener) lastOpener.focus({ preventScroll: true });
    unlockPage();
  });

  dialog.querySelectorAll("[data-close-contents]").forEach((btn) => {
    btn.addEventListener("click", () => dialog.close());
  });

  dialog.addEventListener("click", (ev) => {
    // A plain tap on a link closes the dialog, so the page is unlocked before it leaves (and is not found
    // still open when the reader comes back).
    const link = ev.target instanceof Element ? ev.target.closest("a[href]") : null;
    if (link) {
      const plain = ev.button === 0 && !ev.metaKey && !ev.ctrlKey && !ev.shiftKey && !ev.altKey;
      if (plain && !ev.defaultPrevented) dialog.close();
      return;
    }
    // A click on the backdrop (reported on the dialog itself, at a point outside its box) closes it.
    if (ev.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    const inside =
      ev.clientX >= box.left && ev.clientX <= box.right && ev.clientY >= box.top && ev.clientY <= box.bottom;
    if (!inside) dialog.close();
  });

  if (search) search.addEventListener("input", applyFilters);

  function syncSearchLabels(isEs) {
    if (!search) return;
    const hint = search.getAttribute(isEs ? "data-placeholder-es" : "data-placeholder-en");
    if (hint) search.setAttribute("placeholder", hint);
  }

  // Names that are not visible text (the masthead list, the Close button) follow the language too.
  function syncAriaLabels(isEs) {
    document.querySelectorAll("[data-aria-en][data-aria-es]").forEach((el) => {
      el.setAttribute("aria-label", el.getAttribute(isEs ? "data-aria-es" : "data-aria-en"));
    });
  }

  window.addEventListener("tp-lang-change", (ev) => {
    const isEs = Boolean(ev && ev.detail && ev.detail.isEs);
    syncControlText(isEs);
    syncSearchLabels(isEs);
    syncAriaLabels(isEs);
    syncContinueBar(isEs);
    applyFilters();
  });

  syncReadMarkers();
  syncContinueBar(initialEs);
  syncLensControls();
  applyFilters();
  syncSearchLabels(initialEs);
  syncAriaLabels(initialEs);
}
