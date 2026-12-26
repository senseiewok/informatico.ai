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
    depthHintFull: "Everything, with the derivations and proofs.",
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
    depthHintFull: "Todo, con las derivaciones y demostraciones.",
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

function initDepthSwitcher(mount, switcherHost) {
  if (!mount || !switcherHost) return;
  const saved = safeGet(DEPTH_KEY);
  const initial = saved === "story" ? "story" : "full";
  mount.setAttribute("data-reader-depth", initial);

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
        mount.setAttribute("data-reader-depth", mode);
        safeSet(DEPTH_KEY, mode);
        renderBar();
        syncFoldCtas();
      });
      return btn;
    };
    pills.appendChild(mkBtn("story", t.depthStory));
    pills.appendChild(mkBtn("full", t.depthFull));
    wrap.appendChild(pills);

    const hint = el("span", "tp-depth-hint", current === "story" ? t.depthHintStory : t.depthHintFull);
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
          const next = mount.getAttribute("data-reader-depth") === "story" ? "full" : "story";
          mount.setAttribute("data-reader-depth", next);
          safeSet(DEPTH_KEY, next);
          renderBar();
          syncFoldCtas();
        });
      }
    });
  };

  renderBar();
  syncFoldCtas();
  window.addEventListener("tp-lang-change", () => {
    if (!switcherHost.isConnected) return;
    renderBar();
    syncFoldCtas();
  });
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
