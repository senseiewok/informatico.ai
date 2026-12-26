/**
 * @module learning-tools
 * Reading tools for Informatico.ai (Law 25): the short or full view of an article, and a word list whose entries
 * open to a plain definition. No quizzes. Zero-build ES6, strict-CSP safe: no HTML string sinks, no inline style.
 */

const DEPTH_KEY = "informatico.readerDepth.v1";
const memoryStore = new Map();

const UI_STRINGS = {
  en: {
    depthLabel: "View",
    depthStory: "Short",
    depthFull: "Full",
    depthHintStory: "The story, the model to try and the word list.",
    depthHintFull: "Everything: ",
    depthParts: ["the story", "the model", "the proof", "the data lab"],
    depthAnd: " and ",
    minRead: (n) => `${n} min read`,
    expandDeep: "Show the proof and technical part ↓",
    collapseDeep: "Back to the short view ↑",
    glossKicker: "Tap a word for its meaning",
    closeBtn: "Close",
  },
  es: {
    depthLabel: "Vista",
    depthStory: "Corta",
    depthFull: "Completa",
    depthHintStory: "La historia, el modelo para probar y la lista de palabras.",
    depthHintFull: "Todo: ",
    depthParts: ["la historia", "el modelo", "la demostración", "el laboratorio de datos"],
    depthAnd: " y ",
    minRead: (n) => `${n} min de lectura`,
    expandDeep: "Ver la demostración y la parte técnica ↓",
    collapseDeep: "Volver a la vista corta ↑",
    glossKicker: "Toca una palabra para ver qué significa",
    closeBtn: "Cerrar",
  },
};

function safeGet(key) {
  try {
    if (typeof window !== "undefined" && window.localStorage) {
      const val = window.localStorage.getItem(key);
      if (val !== null) return val;
    }
  } catch (_err) {
    // Fallback to memory store
  }
  return memoryStore.get(key) || null;
}

function safeSet(key, val) {
  memoryStore.set(key, val);
  try {
    if (typeof window !== "undefined" && window.localStorage) {
      window.localStorage.setItem(key, val);
    }
  } catch (_err) {
    // Ignore storage quota or private-mode errors
  }
}

function getLang() {
  const lang = (document.documentElement.lang || "en").toLowerCase();
  return lang.startsWith("es") ? "es" : "en";
}

function clearNode(node) {
  while (node.firstChild) {
    node.removeChild(node.firstChild);
  }
}

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null) node.textContent = text;
  return node;
}

function pick(obj, baseKey, lang) {
  return obj[`${baseKey}_${lang}`] || obj[`${baseKey}_en`] || "";
}

const FOLDED = '[data-depth-tier="deep"]';
const WORDS_PER_MINUTE = 250; // the pace the published times use
// Not reading text: controls, the toy, the cards, the crossword, the source list and the data lab.
const NOT_READING =
  "script, style, nav, button, svg, tp-article-audio, .tp-playground, .tp-lt-card, .tp-lt-depth-host, " +
  ".tp-depth-fold-banner, .tp-puzzle-atelier, .tp-sources-list, .tp-deep-lab-drawer, .tp-es-dossier";

/** Minutes to read the text a reader can see now: folded blocks and closed <details> do not count. */
export function visibleReadingMinutes(mount) {
  const readable = new Map();
  const isReadable = (node) => {
    if (!node || node === mount) return true;
    if (!readable.has(node)) {
      const shut = node.parentElement && node.parentElement.matches("details:not([open])") && node.tagName !== "SUMMARY";
      readable.set(node, !shut && !node.matches(NOT_READING) && getComputedStyle(node).display !== "none" && isReadable(node.parentElement));
    }
    return readable.get(node);
  };
  let words = 0;
  const walker = document.createTreeWalker(mount, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const found = walker.currentNode.data.match(/[\p{L}\p{N}][^\s]*/gu);
    if (found && isReadable(walker.currentNode.parentElement)) words += found.length;
  }
  return Math.max(1, Math.round(words / WORDS_PER_MINUTE));
}

function depthHint(mount, t, isStory) {
  if (isStory) return t.depthHintStory;
  const present = [true, mount.querySelector(".tp-playground"), true, mount.querySelector(".tp-deep-lab-drawer")];
  const parts = t.depthParts.filter((_part, i) => present[i]);
  const last = parts.pop();
  return `${t.depthHintFull}${parts.length ? parts.join(", ") + t.depthAnd : ""}${last}.`;
}

function initDepthSwitcher(mount, switcherHost) {
  if (!mount) return;
  const folds = Boolean(switcherHost && mount.querySelector(FOLDED)); // nothing to fold: no switch, links still open closed parts
  if (folds) mount.setAttribute("data-reader-depth", safeGet(DEPTH_KEY) === "story" ? "story" : "full");

  // The published time in the kicker is for the whole article, so the shorter mode counts its own.
  const timeLabel = Array.from(mount.querySelectorAll(".tp-kicker [data-en]")).find((n) => /^\d+ min read$/i.test(n.dataset.en));
  const published = timeLabel && { en: timeLabel.dataset.en, es: timeLabel.dataset.es };
  const syncReadingTime = () => {
    if (!timeLabel) return;
    const isStory = mount.getAttribute("data-reader-depth") === "story";
    const n = isStory ? visibleReadingMinutes(mount) : 0;
    timeLabel.dataset.en = isStory ? UI_STRINGS.en.minRead(n) : published.en;
    timeLabel.dataset.es = isStory ? UI_STRINGS.es.minRead(n) : published.es;
    timeLabel.textContent = timeLabel.dataset[getLang()];
  };

  const setDepth = (mode, remember = true) => {
    mount.setAttribute("data-reader-depth", mode);
    if (remember) safeSet(DEPTH_KEY, mode);
    renderBar();
    syncFoldCtas();
    syncReadingTime();
  };

  /** A link to a section that Story mode folds away opens the full article first; true if the target was hidden. */
  const reveal = (hash) => {
    if (!mount.isConnected || !hash || hash.length < 2) return false;
    let target = null;
    try {
      target = document.getElementById(decodeURIComponent(hash.slice(1)));
    } catch (_err) {
      return false;
    }
    if (!target || !mount.contains(target)) return false;
    let hidden = false;
    if (mount.getAttribute("data-reader-depth") === "story" && target.closest(FOLDED)) {
      setDepth("full", false); // this page only: the reader's choice for other articles stays
      hidden = true;
    }
    for (let box = target.closest("details:not([open])"); box; box = box.parentElement.closest("details:not([open])")) {
      box.open = true;
      hidden = true;
    }
    return hidden;
  };

  const renderBar = () => {
    const lang = getLang();
    const t = UI_STRINGS[lang];
    const current = mount.getAttribute("data-reader-depth") === "story" ? "story" : "full";
    clearNode(switcherHost);

    const wrap = el("div", "tp-depth-bar");
    wrap.setAttribute("role", "group");
    wrap.setAttribute("aria-label", t.depthLabel);

    const lbl = el("span", "tp-depth-label", t.depthLabel);
    wrap.appendChild(lbl);

    const pills = el("div", "tp-depth-pills");
    const mkBtn = (mode, labelText) => {
      const btn = el("button", "tp-depth-btn", labelText);
      btn.type = "button";
      btn.setAttribute("aria-pressed", current === mode ? "true" : "false");
      if (current === mode) btn.classList.add("is-active");
      btn.addEventListener("click", () => {
        setDepth(mode);
      });
      return btn;
    };
    pills.appendChild(mkBtn("story", t.depthStory));
    pills.appendChild(mkBtn("full", t.depthFull));
    wrap.appendChild(pills);

    const hint = el("span", "tp-depth-hint", depthHint(mount, t, current === "story"));
    wrap.appendChild(hint);
    switcherHost.appendChild(wrap);
  };

  const syncFoldCtas = () => {
    const lang = getLang();
    const t = UI_STRINGS[lang];
    const isStory = mount.getAttribute("data-reader-depth") === "story";
    const ctas = mount.querySelectorAll("[data-depth-expand-cta]");
    ctas.forEach((btn) => {
      btn.textContent = isStory ? t.expandDeep : t.collapseDeep;
      if (btn.dataset.depthBound !== "true") {
        btn.dataset.depthBound = "true";
        btn.addEventListener("click", () => {
          setDepth(mount.getAttribute("data-reader-depth") === "story" ? "full" : "story");
        });
      }
    });
  };

  const drawSwitch = () => {
    if (!folds || !switcherHost.isConnected) return;
    renderBar();
    syncFoldCtas();
    syncReadingTime();
  };

  drawSwitch();
  mount.addEventListener("click", (ev) => {
    const link = ev.target.closest && ev.target.closest('a[href^="#"]');
    if (link) reveal(link.getAttribute("href")); // then the browser follows the link to a section that is now there
  });
  const onHash = () => {
    if (reveal(window.location.hash)) document.getElementById(decodeURIComponent(window.location.hash.slice(1))).scrollIntoView();
  };
  window.addEventListener("hashchange", onHash);
  onHash();
  window.addEventListener("tp-lang-change", drawSwitch);
}

function renderGlossaryBar(host, data, slug) {
  if (!host || !Array.isArray(data.glossary) || !data.glossary.length) return;
  const supportsPopover = typeof HTMLElement !== "undefined" && "popover" in HTMLElement.prototype;

  const draw = () => {
    const lang = getLang();
    const t = UI_STRINGS[lang];
    clearNode(host);

    host.appendChild(el("div", "tp-lt-kicker", t.glossKicker));

    const pillRow = el("div", "tp-lt-gloss-row");
    const fallbackBox = el("div", "tp-lt-gloss-fallback");
    fallbackBox.setAttribute("role", "status");
    fallbackBox.setAttribute("aria-live", "polite");

    data.glossary.forEach((item) => {
      const popId = `tp-gloss-${slug}-${item.id}`;
      const btn = el("button", "tp-lt-gloss-pill");
      btn.type = "button";
      btn.appendChild(el("span", "tp-lt-gloss-term", pick(item, "term", lang)));
      if (item.symbol) {
        btn.appendChild(el("code", "tp-lt-gloss-sym", item.symbol));
      }

      if (supportsPopover) {
        btn.setAttribute("popovertarget", popId);
        const pop = el("div", "tp-lt-popover");
        pop.id = popId;
        pop.setAttribute("popover", "auto");
        pop.setAttribute("role", "dialog");
        pop.setAttribute("aria-label", pick(item, "term", lang));

        const head = el("div", "tp-lt-popover-head");
        head.appendChild(el("strong", "tp-lt-popover-title", pick(item, "term", lang)));
        if (item.symbol) {
          head.appendChild(el("code", "tp-lt-popover-sym", item.symbol));
        }
        const closeBtn = el("button", "tp-lt-popover-close", t.closeBtn);
        closeBtn.type = "button";
        closeBtn.setAttribute("popovertarget", popId);
        closeBtn.setAttribute("popovertargetaction", "hide");
        head.appendChild(closeBtn);
        pop.appendChild(head);
        pop.appendChild(el("div", "tp-lt-popover-body", pick(item, "plain", lang)));

        pillRow.appendChild(btn);
        pillRow.appendChild(pop);
      } else {
        btn.addEventListener("click", () => {
          clearNode(fallbackBox);
          fallbackBox.classList.add("is-visible");
          fallbackBox.appendChild(el("strong", "tp-lt-popover-title", pick(item, "term", lang)));
          fallbackBox.appendChild(el("div", "tp-lt-popover-body", pick(item, "plain", lang)));
        });
        pillRow.appendChild(btn);
      }
    });

    host.appendChild(pillRow);
    if (!supportsPopover) {
      host.appendChild(fallbackBox);
    }
  };

  draw();
  window.addEventListener("tp-lang-change", () => {
    if (host.isConnected) draw();
  });
}

export function initLearningTools(scope = document) {
  const root = scope && scope.querySelector ? scope : document;
  const dataScripts = root.querySelectorAll('script[type="application/json"][data-learning-tools]');
  dataScripts.forEach((scriptEl) => {
    if (scriptEl.dataset.ltBound === "true") return;
    scriptEl.dataset.ltBound = "true";

    let data;
    try {
      data = JSON.parse(scriptEl.textContent || "{}");
    } catch (_err) {
      return;
    }
    const slug = scriptEl.getAttribute("data-learning-tools") || data.slug;
    if (!slug) return;

    const mount = root.querySelector(`#tp-folio-mount[data-folio-slug="${slug}"]`) || document.getElementById("tp-folio-mount");
    initDepthSwitcher(mount, root.querySelector(`[data-lt-depth="${slug}"]`));
    renderGlossaryBar(root.querySelector(`[data-lt-gloss="${slug}"]`), data, slug);
  });
}
