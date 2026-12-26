/**
 * @module learning-tools
 * Law 25: Cognitive-Science Learning Architecture for Informatico.ai.
 *
 * Implements five evidence-backed active learning mechanics (zero-build vanilla ES6,
 * strict-CSP safe: zero DOM HTML string sinks and zero inline style mutations):
 *   1. Reader Depth Switcher ("Story & Intuition" vs "Full Monograph")
 *   2. 1-Click POE Prediction Card (Pre-Testing Effect — Richland, Kornell & Kao 2009)
 *   3. Inline Tap-to-Gloss Concept Popovers (Spatial Contiguity — native popover="auto")
 *   4. Faded Worked Example (Full -> Partial -> Your Turn; ICAP — Chi & Wylie 2014)
 *   5. Counterfactual Micro-Checks ("What Breaks If...?") + Leitner Spaced-Retrieval Queue
 *      persisted in localStorage (`informatico.passport.v2`, compatible with v1).
 */

const DEPTH_KEY = "informatico.readerDepth.v1";
const STUDY_KEY = "informatico.passport.v2";
const LEITNER_DAYS = [1, 3, 7, 14];
const memoryStore = new Map();

const UI_STRINGS = {
  en: {
    depthLabel: "Reading mode",
    depthStory: "Story & Intuition",
    depthFull: "Full Monograph",
    depthHintStory: "Focused view: story, playground, glossary, and key checks (formal proofs folded below).",
    depthHintFull: "Complete monograph: story, playground, full derivations and proofs, and deep lab.",
    expandDeep: "Show formal proof & technical section ↓",
    collapseDeep: "Return to Story & Intuition view ↑",
    glossKicker: "Key Ideas & Symbols · Tap Any Card to Gloss",
    glossHint: "Plain-language definitions right where you need them — press Esc or tap outside to close.",
    poeCorrect: "Your prediction matched the mechanism.",
    poeWrong: "Surprising twist — testing a wrong prediction actually sharpens memory.",
    workedCorrect: "Verified against this folio's model.",
    workedWrong: "Not quite — check the proportionality in Steps 1–2 and try again.",
    checkCorrect: "Mental model checked.",
    checkWrong: "Good catch to test — read why this boundary matters and retry anytime.",
    passportSaved: (box, days) => `Saved to your study queue (Box ${box} · next review in ${days}d)`,
    passportDue: (count) => count === 1 ? "1 concept due for review in this folio" : `${count} concepts due for review in this folio`,
    passportCount: (done, total) => `${done} of ${total} active checks practiced on this page`,
    closeBtn: "Close",
  },
  es: {
    depthLabel: "Modo de lectura",
    depthStory: "Historia e Intuición",
    depthFull: "Monografía Completa",
    depthHintStory: "Vista digerible: historia, simulador, glosario y retos clave (pruebas formales plegadas abajo).",
    depthHintFull: "Monografía completa: historia, simulador, derivaciones y demostraciones completas, y laboratorio profundo.",
    expandDeep: "Ver prueba formal y sección técnica ↓",
    collapseDeep: "Volver a Historia e Intuición ↑",
    glossKicker: "Ideas Clave y Símbolos · Toca Cualquier Tarjeta",
    glossHint: "Definiciones en lenguaje sencillo justo donde las necesitas — pulsa Esc o toca afuera para cerrar.",
    poeCorrect: "Tu predicción coincidió con el mecanismo.",
    poeWrong: "Giro inesperado: poner a prueba una predicción que falla afina todavía más la memoria.",
    workedCorrect: "Verificado contra el modelo de este folio.",
    workedWrong: "Casi: revisa la relación en los Pasos 1–2 y vuelve a intentarlo.",
    checkCorrect: "Modelo mental verificado.",
    checkWrong: "Buen punto para probar: lee por qué importa esta frontera y vuelve a intentarlo cuando quieras.",
    passportSaved: (box, days) => `Guardado en tu repaso espaciado (Caja ${box} · próximo repaso en ${days} d)`,
    passportDue: (count) => count === 1 ? "1 concepto listo para repasar en este folio" : `${count} conceptos listos para repasar en este folio`,
    passportCount: (done, total) => `${done} de ${total} retos activos practicados en esta página`,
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

function loadStudyState() {
  const raw = safeGet(STUDY_KEY);
  if (raw) {
    try {
      const parsed = JSON.parse(raw);
      if (parsed && typeof parsed === "object" && parsed.cards && typeof parsed.cards === "object") {
        return parsed;
      }
    } catch (_err) {
      // Fall through to clean state
    }
  }
  return { version: 2, cards: {}, poe: {} };
}

function saveStudyState(state) {
  safeSet(STUDY_KEY, JSON.stringify(state));
}

function recordLeitnerCard(cardId, isCorrect) {
  const state = loadStudyState();
  const prev = state.cards[cardId] || { box: 0, attempts: 0 };
  const nextBox = isCorrect ? Math.min(prev.box + 1, LEITNER_DAYS.length) : 1;
  const days = LEITNER_DAYS[Math.max(0, nextBox - 1)];
  const now = Date.now();
  state.cards[cardId] = {
    box: nextBox,
    attempts: prev.attempts + 1,
    lastCorrect: Boolean(isCorrect),
    updatedAt: now,
    nextReviewAt: now + days * 86400000,
  };
  saveStudyState(state);
  return { box: nextBox, days };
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

function renderPoeCard(host, data, slug) {
  if (!host || !data.poe) return;
  const state = { pickedId: null };
  const stored = loadStudyState();
  if (stored.poe && stored.poe[slug]) {
    state.pickedId = stored.poe[slug];
  }

  const draw = () => {
    const lang = getLang();
    const t = UI_STRINGS[lang];
    const poe = data.poe;
    clearNode(host);

    host.appendChild(el("div", "tp-lt-kicker", pick(poe, "kicker", lang)));
    host.appendChild(el("h3", "tp-lt-title", pick(poe, "question", lang)));

    const list = el("div", "tp-lt-choices");
    list.setAttribute("role", "group");
    list.setAttribute("aria-label", pick(poe, "kicker", lang));

    let pickedChoice = null;
    poe.choices.forEach((c) => {
      const btn = el("button", "tp-lt-choice-btn", pick(c, "label", lang));
      btn.type = "button";
      btn.setAttribute("aria-pressed", state.pickedId === c.id ? "true" : "false");
      if (state.pickedId === c.id) {
        pickedChoice = c;
        btn.classList.add(c.correct ? "is-correct" : "is-wrong");
      } else if (state.pickedId && c.correct) {
        btn.classList.add("is-reveal-correct");
      }
      btn.addEventListener("click", () => {
        state.pickedId = c.id;
        const st = loadStudyState();
        st.poe = st.poe || {};
        st.poe[slug] = c.id;
        saveStudyState(st);
        draw();
      });
      list.appendChild(btn);
    });
    host.appendChild(list);

    const feedback = el("div", "tp-lt-feedback");
    feedback.setAttribute("role", "status");
    feedback.setAttribute("aria-live", "polite");
    if (pickedChoice) {
      feedback.classList.add("is-visible", pickedChoice.correct ? "is-correct" : "is-wrong");
      feedback.appendChild(el("strong", "tp-lt-verdict", pickedChoice.correct ? t.poeCorrect : t.poeWrong));
      feedback.appendChild(el("div", "tp-lt-explain", pick(poe, "explain", lang)));
      feedback.appendChild(el("div", "tp-lt-cta-note", pick(poe, "try_cta", lang)));
    }
    host.appendChild(feedback);
  };

  draw();
  window.addEventListener("tp-lang-change", () => {
    if (host.isConnected) draw();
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
    host.appendChild(el("div", "tp-lt-subhint", t.glossHint));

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

function renderWorkedExample(host, data) {
  if (!host || !data.worked_example) return;
  const state = { pickedId: null };

  const draw = () => {
    const lang = getLang();
    const t = UI_STRINGS[lang];
    const we = data.worked_example;
    clearNode(host);

    host.appendChild(el("div", "tp-lt-kicker", pick(we, "kicker", lang)));
    host.appendChild(el("h3", "tp-lt-title", pick(we, "title", lang)));
    host.appendChild(el("div", "tp-lt-subhint", pick(we, "intro", lang)));

    const grid = el("div", "tp-lt-worked-steps");

    const s1 = el("div", "tp-lt-worked-card is-full");
    s1.appendChild(el("div", "tp-lt-step-badge", pick(we, "step1_label", lang)));
    s1.appendChild(el("div", "tp-lt-step-body", pick(we, "step1_body", lang)));
    grid.appendChild(s1);

    const s2 = el("div", "tp-lt-worked-card is-partial");
    s2.appendChild(el("div", "tp-lt-step-badge", pick(we, "step2_label", lang)));
    s2.appendChild(el("div", "tp-lt-step-body", pick(we, "step2_body", lang)));
    grid.appendChild(s2);

    const s3 = el("div", "tp-lt-worked-card is-turn");
    s3.appendChild(el("div", "tp-lt-step-badge", pick(we, "step3_label", lang)));
    s3.appendChild(el("div", "tp-lt-step-body", pick(we, "step3_question", lang)));

    const choices = el("div", "tp-lt-choices");
    let pickedChoice = null;
    we.step3_choices.forEach((c) => {
      const btn = el("button", "tp-lt-choice-btn", pick(c, "label", lang));
      btn.type = "button";
      btn.setAttribute("aria-pressed", state.pickedId === c.id ? "true" : "false");
      if (state.pickedId === c.id) {
        pickedChoice = c;
        btn.classList.add(c.correct ? "is-correct" : "is-wrong");
      } else if (state.pickedId && c.correct) {
        btn.classList.add("is-reveal-correct");
      }
      btn.addEventListener("click", () => {
        state.pickedId = c.id;
        recordLeitnerCard(`${data.slug}-worked`, c.correct);
        draw();
      });
      choices.appendChild(btn);
    });
    s3.appendChild(choices);

    const fb = el("div", "tp-lt-feedback");
    fb.setAttribute("role", "status");
    fb.setAttribute("aria-live", "polite");
    if (pickedChoice) {
      fb.classList.add("is-visible", pickedChoice.correct ? "is-correct" : "is-wrong");
      fb.appendChild(el("strong", "tp-lt-verdict", pickedChoice.correct ? t.workedCorrect : t.workedWrong));
      fb.appendChild(el("div", "tp-lt-explain", pick(we, "step3_explain", lang)));
    }
    s3.appendChild(fb);
    grid.appendChild(s3);

    host.appendChild(grid);
  };

  draw();
  window.addEventListener("tp-lang-change", () => {
    if (host.isConnected) draw();
  });
}

function renderMicroChecks(host, data) {
  if (!host || !Array.isArray(data.micro_checks) || !data.micro_checks.length) return;
  const localPicks = {};

  const draw = () => {
    const lang = getLang();
    const t = UI_STRINGS[lang];
    const study = loadStudyState();
    clearNode(host);

    const cardsWrap = el("div", "tp-lt-checks-grid");
    let practiced = 0;
    let dueCount = 0;
    const now = Date.now();

    data.micro_checks.forEach((chk) => {
      const card = el("article", "tp-lt-check-card");
      card.appendChild(el("div", "tp-lt-kicker", pick(chk, "kicker", lang)));
      card.appendChild(el("h3", "tp-lt-check-q", pick(chk, "question", lang)));

      const savedCard = study.cards && study.cards[chk.id];
      if (savedCard) {
        practiced += 1;
        if (savedCard.nextReviewAt && savedCard.nextReviewAt <= now) {
          dueCount += 1;
        }
      }

      const choices = el("div", "tp-lt-choices");
      let pickedChoice = null;
      chk.choices.forEach((c) => {
        const btn = el("button", "tp-lt-choice-btn", pick(c, "label", lang));
        btn.type = "button";
        btn.setAttribute("aria-pressed", localPicks[chk.id] === c.id ? "true" : "false");
        if (localPicks[chk.id] === c.id) {
          pickedChoice = c;
          btn.classList.add(c.correct ? "is-correct" : "is-wrong");
        } else if (localPicks[chk.id] && c.correct) {
          btn.classList.add("is-reveal-correct");
        }
        btn.addEventListener("click", () => {
          localPicks[chk.id] = c.id;
          recordLeitnerCard(chk.id, c.correct);
          draw();
        });
        choices.appendChild(btn);
      });
      card.appendChild(choices);

      const fb = el("div", "tp-lt-feedback");
      fb.setAttribute("role", "status");
      fb.setAttribute("aria-live", "polite");
      if (pickedChoice) {
        const latest = loadStudyState().cards[chk.id];
        const box = latest ? latest.box : 1;
        const days = LEITNER_DAYS[Math.max(0, box - 1)];
        fb.classList.add("is-visible", pickedChoice.correct ? "is-correct" : "is-wrong");
        fb.appendChild(el("strong", "tp-lt-verdict", pickedChoice.correct ? t.checkCorrect : t.checkWrong));
        fb.appendChild(el("div", "tp-lt-explain", pick(chk, "explain", lang)));
        fb.appendChild(el("div", "tp-lt-leitner-note", t.passportSaved(box, days)));
      }
      card.appendChild(fb);
      cardsWrap.appendChild(card);
    });

    const summary = el("div", "tp-lt-study-summary");
    summary.appendChild(el("span", "tp-lt-study-pill", t.passportCount(practiced, data.micro_checks.length)));
    if (dueCount > 0) {
      summary.appendChild(el("span", "tp-lt-study-due", t.passportDue(dueCount)));
    }
    host.appendChild(summary);
    host.appendChild(cardsWrap);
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
    renderPoeCard(root.querySelector(`[data-lt-poe="${slug}"]`), data, slug);
    renderGlossaryBar(root.querySelector(`[data-lt-gloss="${slug}"]`), data, slug);
    renderWorkedExample(root.querySelector(`[data-lt-worked="${slug}"]`), data);
    renderMicroChecks(root.querySelector(`[data-lt-checks="${slug}"]`), data);
  });
}
