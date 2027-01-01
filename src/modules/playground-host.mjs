/**
 * @module playground-host
 * Phenomenon-first interactive playground host for Informatico.ai (Law 24).
 * Zero innerHTML, zero inline style attributes/mutations (strict CSP & Trusted Types compliant),
 * HiDPI <canvas> scaling, IntersectionObserver rAF pausing, Light/Dark CSS variable sync,
 * atomic EN/ES-MX switching, and WebGL2 resize dispatch when opening the Deep Lab drawer.
 */

const W = 760;
const H = 400;

const PILLAR_LOADERS = {
  math: () => import("./playgrounds-math.mjs"),
  architecture: () => import("./playgrounds-architecture.mjs"),
  engineering: () => import("./playgrounds-engineering.mjs"),
  physics: () => import("./playgrounds-physics.mjs"),
  bounties: () => import("./playgrounds-bounties.mjs"),
  toolchain: () => import("./playgrounds-toolchain.mjs"),
  timegravity: () => import("./playgrounds-timegravity.mjs"),
  essays: () => import("./playgrounds-essays.mjs"),
  space: () => import("./playgrounds-space.mjs"),
};

function isEsActive() {
  const lang = (document.documentElement.lang || "").toLowerCase();
  const dlang = (document.documentElement.dataset.lang || "").toLowerCase();
  return lang.startsWith("es") || dlang.startsWith("es");
}

function readPalette() {
  const cs = getComputedStyle(document.documentElement);
  const v = (name, fb) => cs.getPropertyValue(name).trim() || fb;
  const dark =
    document.documentElement.getAttribute("data-theme") === "blueprint" ||
    document.documentElement.getAttribute("data-theme") === "dark" ||
    document.documentElement.getAttribute("data-plate-theme") === "dark";
  return {
    dark,
    bg: v("--tp-stone", dark ? "#14110e" : "#f6f1e7"),
    card: v("--tp-vellum", dark ? "#1c1814" : "#fbf8f1"),
    deep: v("--tp-stone-deep", dark ? "#26211b" : "#e9e1d2"),
    mortar: v("--tp-mortar", dark ? "#2c261f" : "#ece5d7"),
    ink: v("--tp-ink", dark ? "#f3ede2" : "#1c1814"),
    graphite: v("--tp-graphite", dark ? "#d9d0c2" : "#3b352e"),
    slate: v("--tp-slate", dark ? "#b3a898" : "#5a5248"),
    rule: v("--tp-rule", dark ? "rgba(243,237,226,0.18)" : "rgba(28,24,20,0.16)"),
    ruleStrong: v("--tp-rule-strong", dark ? "rgba(243,237,226,0.38)" : "rgba(28,24,20,0.36)"),
    minium: v("--tp-minium", dark ? "#ff9b8a" : "#b0301e"),
    prussian: v("--tp-prussian", dark ? "#8ac8ff" : "#153556"),
    verdigris: v("--tp-verdigris", dark ? "#63e6be" : "#185c4b"),
    sienna: v("--tp-sienna", dark ? "#ffb46b" : "#9c4514"),
    fontSans: '"Space Grotesk", system-ui, -apple-system, sans-serif',
    fontSerif: '"Source Serif 4", Georgia, serif',
    fontMono: '"IBM Plex Mono", ui-monospace, monospace',
  };
}

function createAudioHelper() {
  let ctx = null;
  let activeNodes = [];

  function stop() {
    activeNodes.forEach((n) => {
      try {
        if (typeof n.stop === "function") n.stop();
        if (typeof n.disconnect === "function") n.disconnect();
      } catch (_e) { /* already stopped */ }
    });
    activeNodes = [];
  }

  function ensureCtx() {
    if (typeof window === "undefined") return null;
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return null;
    if (!ctx) ctx = new AC();
    if (ctx.state === "suspended") {
      ctx.resume().catch(() => {});
    }
    return ctx;
  }

  function playTone({ freq = 140, duration = 1.6, attenuation = 1.0 } = {}) {
    stop();
    const ac = ensureCtx();
    if (!ac) return false;
    const now = ac.currentTime;
    const osc = ac.createOscillator();
    const gain = ac.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(freq, now);
    const peak = Math.min(0.14, Math.max(0.008, 0.14 * attenuation));
    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.exponentialRampToValueAtTime(peak, now + 0.04);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
    osc.connect(gain);
    gain.connect(ac.destination);
    osc.start(now);
    osc.stop(now + duration + 0.02);
    activeNodes.push(osc, gain);
    return true;
  }

  function playClap({ rt60 = 1.4 } = {}) {
    stop();
    const ac = ensureCtx();
    if (!ac) return false;
    const dur = Math.min(3.0, Math.max(0.25, rt60));
    const len = Math.floor(ac.sampleRate * dur);
    const buf = ac.createBuffer(1, len, ac.sampleRate);
    const ch = buf.getChannelData(0);
    const tau = dur / 6.9;
    for (let i = 0; i < len; i++) {
      const t = i / ac.sampleRate;
      const env = i < 400 ? 1.0 : Math.exp(-t / tau);
      ch[i] = (Math.random() * 2 - 1) * env;
    }
    const src = ac.createBufferSource();
    src.buffer = buf;
    const filter = ac.createBiquadFilter();
    filter.type = "lowpass";
    filter.frequency.value = rt60 > 1.8 ? 3800 : rt60 > 0.8 ? 2200 : 1100;
    const gain = ac.createGain();
    gain.gain.value = 0.14;
    src.connect(filter);
    filter.connect(gain);
    gain.connect(ac.destination);
    src.start();
    activeNodes.push(src, filter, gain);
    return true;
  }

  return { playTone, playClap, stop };
}

function createPlaygroundContext(section) {
  const canvas = section.querySelector(".tp-pg-canvas");
  const bar = section.querySelector(".tp-pg-bar");
  const insightEl = section.querySelector(".tp-pg-insight");
  const c2d = canvas.getContext("2d");

  let pal = readPalette();
  let drawFn = () => {};
  let loopFn = null;
  let rafId = 0;
  let lastTs = 0;
  let elapsed = 0;
  let visible = true;
  let dirty = true;
  let insightEn = "";
  let insightEs = "";
  let readoutEl = null;
  let readoutRows = null;
  let readoutShown = "";
  let painted = [];
  const audio = createAudioHelper();
  const langListeners = [];
  const themeListeners = [];
  const barSyncFns = [];

  const reduceQuery =
    typeof window !== "undefined" && window.matchMedia
      ? window.matchMedia("(prefers-reduced-motion: reduce)")
      : { matches: false };

  function syncBackingSize() {
    const dpr = Math.min(typeof window !== "undefined" ? window.devicePixelRatio || 1 : 1, 2);
    const tw = Math.round(W * dpr);
    const th = Math.round(H * dpr);
    if (canvas.width !== tw || canvas.height !== th) {
      canvas.width = tw;
      canvas.height = th;
    }
    c2d.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function renderOnce(dt = 0) {
    syncBackingSize();
    c2d.save();
    painted = [];
    try {
      if (loopFn) loopFn(dt, elapsed);
      else drawFn();
    } finally {
      c2d.restore();
    }
    if (painted.length) setReadout(painted);
    dirty = false;
  }

  function tick(ts) {
    rafId = 0;
    if (!loopFn || !visible || reduceQuery.matches) {
      if (dirty) renderOnce(0);
      return;
    }
    const dt = lastTs ? Math.min(0.05, Math.max(0, (ts - lastTs) / 1000)) : 0.016;
    lastTs = ts;
    elapsed += dt;
    renderOnce(dt);
    rafId = requestAnimationFrame(tick);
  }

  function requestDraw() {
    dirty = true;
    if (loopFn && visible && !reduceQuery.matches) {
      if (!rafId) rafId = requestAnimationFrame(tick);
      return;
    }
    if (!rafId) {
      rafId = requestAnimationFrame(() => {
        rafId = 0;
        renderOnce(0);
      });
    }
  }

  function setDraw(fn) {
    drawFn = fn;
    loopFn = null;
    requestDraw();
  }

  function startLoop(fn) {
    if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = 0;
    }
    loopFn = fn;
    lastTs = 0;
    requestDraw();
  }

  function stopLoop() {
    loopFn = null;
    if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = 0;
    }
  }

  function updateAria() {
    const es = isEsActive();
    const aria = es ? canvas.getAttribute("data-aria-es") : canvas.getAttribute("data-aria-en");
    if (aria) canvas.setAttribute("aria-label", aria);
    const barAria = es ? bar.getAttribute("data-aria-es") : bar.getAttribute("data-aria-en");
    if (barAria) bar.setAttribute("aria-label", barAria);
  }

  function setInsight(en, es) {
    insightEn = en;
    insightEs = es || en;
    if (insightEl) {
      insightEl.textContent = isEsActive() ? insightEs : insightEn;
    }
  }

  /** Numbers from the drawing as page text, shown only on narrow screens: rows of [label EN, label ES, value, "good" | "bad" | ""]. */
  function setReadout(rows) {
    readoutRows = rows;
    const next = JSON.stringify(rows) + isEsActive();
    if (next === readoutShown) return;
    readoutShown = next;
    if (!readoutEl) {
      readoutEl = document.createElement("dl");
      readoutEl.className = "tp-pg-readout";
      canvas.parentElement.after(readoutEl);
    }
    readoutEl.replaceChildren(...rows.map(([en, es, value, tone]) => {
      const cell = document.createElement("div");
      const name = document.createElement("dt");
      const number = document.createElement("dd");
      name.textContent = isEsActive() ? es : en;
      number.textContent = value;
      if (tone) number.className = `tp-pg-readout-${tone}`;
      cell.append(name, number);
      return cell;
    }));
  }

  /**
   * Text painted in the drawing is about 5 pixels tall on a phone. A text() or pill() call marked `readout` is
   * repeated in the page-text readout: `true` splits "Label: value" (or "=", and " · " between pairs), and
   * [label EN, label ES] names the number when the painted words do not.
   */
  function noteReadout(str, mark, color) {
    if (!mark) return;
    const tone = color === pal.verdigris ? "good" : color === pal.minium ? "bad" : "";
    const pair = /^([^:=≈]+?)\s*(?:[:=]|(?=≈))\s*(.+)$/;
    if (Array.isArray(mark)) {
      const m = str.match(pair);
      painted.push([mark[0], mark[1], m ? m[2] : str, tone]);
      return;
    }
    str.split(/ · |\s{3,}/).forEach((part) => {
      const m = part.match(pair);
      if (m) painted.push([m[1], m[1], m[2], tone]);
    });
  }

  function refreshLanguage() {
    updateAria();
    if (readoutRows) setReadout(readoutRows);
    if (insightEl && (insightEn || insightEs)) {
      insightEl.textContent = isEsActive() ? insightEs : insightEn;
    }
    barSyncFns.forEach((fn) => fn());
    langListeners.forEach((fn) => fn(isEsActive()));
    requestDraw();
  }

  function clearBar() {
    bar.replaceChildren();
    barSyncFns.length = 0;
  }

  function addButton({ labelEn, labelEs, accent = false, pressed = null, onClick }) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = accent ? "tp-pg-btn tp-pg-btn-accent" : "tp-pg-btn";
    if (pressed !== null) btn.setAttribute("aria-pressed", pressed ? "true" : "false");
    const syncLabel = () => {
      btn.textContent = isEsActive() ? labelEs || labelEn : labelEn;
    };
    syncLabel();
    barSyncFns.push(syncLabel);
    btn.addEventListener("click", () => {
      onClick(btn);
      requestDraw();
    });
    bar.appendChild(btn);
    return {
      el: btn,
      setPressed(v) {
        btn.setAttribute("aria-pressed", v ? "true" : "false");
      },
      setLabels(en, es) {
        labelEn = en;
        labelEs = es || en;
        syncLabel();
      },
    };
  }

  function addToggleGroup({ options, value, onChange }) {
    let current = value;
    const btns = [];
    options.forEach((opt) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "tp-pg-btn";
      btn.setAttribute("aria-pressed", opt.id === current ? "true" : "false");
      const syncLabel = () => {
        btn.textContent = isEsActive() ? opt.labelEs || opt.labelEn : opt.labelEn;
      };
      syncLabel();
      barSyncFns.push(syncLabel);
      btn.addEventListener("click", () => {
        current = opt.id;
        btns.forEach((b, idx) => b.setAttribute("aria-pressed", options[idx].id === current ? "true" : "false"));
        onChange(current);
        requestDraw();
      });
      bar.appendChild(btn);
      btns.push(btn);
    });
    return {
      setValue(next) {
        current = next;
        btns.forEach((b, idx) => b.setAttribute("aria-pressed", options[idx].id === current ? "true" : "false"));
      },
    };
  }

  function addRange({ labelEn, labelEs, min, max, step = 1, value, formatValue, onInput }) {
    const wrap = document.createElement("div");
    wrap.className = "tp-pg-range-wrap";
    const id = `tp-pgr-${Math.random().toString(36).slice(2, 8)}`;
    const lbl = document.createElement("label");
    lbl.className = "tp-pg-range-label";
    lbl.setAttribute("for", id);
    const input = document.createElement("input");
    input.id = id;
    input.type = "range";
    input.className = "tp-pg-range";
    input.min = String(min);
    input.max = String(max);
    input.step = String(step);
    input.value = String(value);
    const syncText = () => {
      const vNum = parseFloat(input.value);
      const valStr = formatValue ? formatValue(vNum, isEsActive()) : String(vNum);
      lbl.textContent = `${isEsActive() ? labelEs || labelEn : labelEn}: ${valStr}`;
    };
    syncText();
    barSyncFns.push(syncText);
    input.addEventListener("input", () => {
      syncText();
      onInput(parseFloat(input.value));
      requestDraw();
    });
    wrap.appendChild(lbl);
    wrap.appendChild(input);
    bar.appendChild(wrap);
    return {
      input,
      setValue(v) {
        input.value = String(v);
        syncText();
      },
    };
  }

  function toCanvasXY(ev) {
    const rect = canvas.getBoundingClientRect();
    if (!rect.width || !rect.height) return { x: W / 2, y: H / 2 };
    return {
      x: ((ev.clientX - rect.left) / rect.width) * W,
      y: ((ev.clientY - rect.top) / rect.height) * H,
    };
  }

  /**
   * The canvas has `touch-action: pan-y`: an up-and-down finger scrolls the page, a sideways one plays the toy.
   * So a finger does nothing until it has moved sideways or lifted in place (a tap); once the browser takes the
   * finger to scroll it sends pointercancel, and a toy that never started is left as it was. After a sideways
   * start the finger may go anywhere.
   */
  function onPointer({ down, move, up, click }) {
    const SLOP = 8; // screen pixels
    let activeId = null;
    let waiting = false;
    let startPos = null;
    let startX = 0;
    let startY = 0;
    let moved = false;
    const begin = (ev) => {
      waiting = false;
      if (down) down(startPos, ev);
      requestDraw();
    };
    canvas.addEventListener("pointerdown", (ev) => {
      if (!ev.isPrimary) return;
      activeId = ev.pointerId;
      startPos = toCanvasXY(ev);
      startX = ev.clientX;
      startY = ev.clientY;
      moved = false;
      try {
        canvas.setPointerCapture(ev.pointerId);
      } catch (_e) { /* ignore */ }
      waiting = ev.pointerType === "touch";
      if (!waiting) begin(ev);
    });
    canvas.addEventListener("pointermove", (ev) => {
      const pt = toCanvasXY(ev);
      const isActive = activeId === ev.pointerId;
      if (isActive) {
        const dx = Math.abs(ev.clientX - startX);
        const dy = Math.abs(ev.clientY - startY);
        if (Math.hypot(dx, dy) > (ev.pointerType === "touch" ? SLOP : 3)) moved = true;
        if (waiting) {
          if (dx < SLOP || dx < dy) return;
          begin(ev);
        }
      }
      if (move) move(pt, isActive, ev);
      if (isActive) requestDraw();
    });
    const finish = (ev) => {
      if (activeId !== ev.pointerId) return;
      activeId = null;
      const cancelled = ev.type === "pointercancel";
      try {
        canvas.releasePointerCapture(ev.pointerId);
      } catch (_e) { /* ignore */ }
      if (waiting && (cancelled || moved)) {
        waiting = false;
        return;
      }
      if (waiting) begin(ev);
      const pt = toCanvasXY(ev);
      if (up) up(pt, ev);
      if (click && !moved && !cancelled) click(pt, ev);
      requestDraw();
    };
    canvas.addEventListener("pointerup", finish);
    canvas.addEventListener("pointercancel", finish);
  }

  function onKey(handler) {
    if (!canvas.hasAttribute("tabindex")) {
      canvas.setAttribute("tabindex", "0");
    }
    canvas.addEventListener("focus", () => requestDraw());
    canvas.addEventListener("blur", () => requestDraw());
    canvas.addEventListener("keydown", (ev) => {
      const handled = handler(ev);
      if (handled) {
        ev.preventDefault();
        requestDraw();
      }
    });
  }

  // Drawing primitives
  function clear(bgOverride) {
    c2d.fillStyle = bgOverride || pal.bg;
    c2d.fillRect(0, 0, W, H);
  }

  function line(x1, y1, x2, y2, color, lw = 2, dash = null) {
    c2d.save();
    c2d.strokeStyle = color || pal.ink;
    c2d.lineWidth = lw;
    c2d.lineCap = "round";
    if (dash) c2d.setLineDash(dash);
    c2d.beginPath();
    c2d.moveTo(x1, y1);
    c2d.lineTo(x2, y2);
    c2d.stroke();
    c2d.restore();
  }

  function circle(x, y, r, fill, stroke, lw = 2) {
    c2d.save();
    c2d.beginPath();
    c2d.arc(x, y, Math.max(0.5, r), 0, Math.PI * 2);
    if (fill) {
      c2d.fillStyle = fill;
      c2d.fill();
    }
    if (stroke) {
      c2d.strokeStyle = stroke;
      c2d.lineWidth = lw;
      c2d.stroke();
    }
    c2d.restore();
  }

  function roundRect(x, y, w, h, r, fill, stroke, lw = 1.5) {
    const rad = fill === pal.card ? 0 : Math.min(r, w / 2, h / 2); // panels are square; drawn objects keep their shape
    c2d.save();
    c2d.beginPath();
    c2d.moveTo(x + rad, y);
    c2d.arcTo(x + w, y, x + w, y + h, rad);
    c2d.arcTo(x + w, y + h, x, y + h, rad);
    c2d.arcTo(x, y + h, x, y, rad);
    c2d.arcTo(x, y, x + w, y, rad);
    c2d.closePath();
    if (fill) {
      c2d.fillStyle = fill;
      c2d.fill();
    }
    if (stroke) {
      c2d.strokeStyle = stroke;
      c2d.lineWidth = lw;
      c2d.stroke();
    }
    c2d.restore();
  }

  function arrow(x1, y1, x2, y2, color, lw = 2.2, head = 9) {
    const ang = Math.atan2(y2 - y1, x2 - x1);
    line(x1, y1, x2, y2, color, lw);
    c2d.save();
    c2d.fillStyle = color || pal.ink;
    c2d.beginPath();
    c2d.moveTo(x2, y2);
    c2d.lineTo(x2 - head * Math.cos(ang - 0.42), y2 - head * Math.sin(ang - 0.42));
    c2d.lineTo(x2 - head * Math.cos(ang + 0.42), y2 - head * Math.sin(ang + 0.42));
    c2d.closePath();
    c2d.fill();
    c2d.restore();
  }

  function text(str, x, y, opts = {}) {
    noteReadout(String(str), opts.readout, opts.color);
    c2d.save();
    const size = Math.max(11, opts.size || 13);
    const weight = opts.weight || "600";
    const family = opts.font === "serif" ? pal.fontSerif : opts.font === "mono" ? pal.fontMono : pal.fontSans;
    c2d.font = `${weight} ${size}px ${family}`;
    c2d.fillStyle = opts.color || pal.ink;
    c2d.textAlign = opts.align || "left";
    c2d.textBaseline = opts.baseline || "alphabetic";
    if (opts.maxWidth) c2d.fillText(String(str), x, y, opts.maxWidth);
    else c2d.fillText(String(str), x, y);
    c2d.restore();
  }

  /** A read-only label on the drawing: colored words on the page's own color, so it never looks like a button. */
  function pill(str, x, y, opts = {}) {
    noteReadout(String(str), opts.readout, opts.fill);
    const size = Math.max(12, opts.size || 12);
    c2d.save();
    c2d.font = `700 ${size}px ${pal.fontSans}`;
    const padX = opts.padX || 10;
    const rawW = c2d.measureText(String(str)).width + padX * 2;
    const w = Math.min(rawW, W - 8);
    const h = Math.max(opts.h || 24, size + 10);
    const align = opts.align || "left";
    const rawRx = align === "center" ? x - w / 2 : align === "right" ? x - w : x;
    const rx = Math.max(4, Math.min(W - w - 4, rawRx));
    const ry = y - h / 2;
    c2d.globalAlpha = 0.88;
    c2d.fillStyle = pal.card;
    c2d.fillRect(rx, ry, w, h);
    c2d.globalAlpha = 1;
    const loud = [pal.minium, pal.verdigris, pal.prussian, pal.sienna].includes(opts.fill);
    const legible = [pal.minium, pal.verdigris, pal.prussian, pal.sienna, pal.ink].includes(opts.color);
    c2d.fillStyle = loud ? opts.fill : legible ? opts.color : pal.ink;
    c2d.textAlign = "center";
    c2d.textBaseline = "middle";
    c2d.fillText(String(str), rx + w / 2, y + 0.5, w - padX);
    c2d.restore();
  }

  // Sibling 1-click bridge to Layer 2 Deep Lab (kept outside aria-live .tp-pg-insight and .tp-pg-bar)
  const slugForBridge = section.getAttribute("data-playground-slug");
  const deepLabDrawer =
    (slugForBridge && document.querySelector(`details.tp-deep-lab-drawer[data-deep-lab-slug="${slugForBridge}"]`)) ||
    section.parentElement?.querySelector("details.tp-deep-lab-drawer") ||
    null;
  if (deepLabDrawer && !section.querySelector(".tp-pg-bridge")) {
    const bridgeWrap = document.createElement("div");
    bridgeWrap.className = "tp-pg-bridge";
    const bridgeBtn = document.createElement("button");
    bridgeBtn.type = "button";
    bridgeBtn.className = "tp-pg-bridge-btn";
    const syncBridgeLabel = () => {
      bridgeBtn.textContent = isEsActive()
        ? "Ver las matemáticas · Abrir Laboratorio Profundo ↓"
        : "See the math · Open Deep Lab ↓";
    };
    syncBridgeLabel();
    langListeners.push(syncBridgeLabel);
    bridgeBtn.addEventListener("click", () => {
      if (!deepLabDrawer.open) deepLabDrawer.open = true;
      const summary = deepLabDrawer.querySelector("summary.tp-deep-lab-summary");
      const behavior = reduceQuery.matches ? "auto" : "smooth";
      if (typeof deepLabDrawer.scrollIntoView === "function") {
        deepLabDrawer.scrollIntoView({ behavior, block: "start" });
      }
      if (summary && typeof summary.focus === "function") {
        summary.focus({ preventScroll: true });
      }
    });
    bridgeWrap.appendChild(bridgeBtn);
    section.appendChild(bridgeWrap);
  }

  if (typeof IntersectionObserver !== "undefined") {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          visible = e.isIntersecting;
          if (visible && loopFn && !reduceQuery.matches && !rafId) {
            lastTs = 0;
            rafId = requestAnimationFrame(tick);
          }
        });
      },
      { threshold: 0.05 }
    );
    io.observe(section);
  }

  if (typeof window !== "undefined") {
    window.addEventListener("tp-lang-change", refreshLanguage);
    window.addEventListener("resize", () => {
      pal = readPalette();
      requestDraw();
    });
    if (reduceQuery && typeof reduceQuery.addEventListener === "function") {
      reduceQuery.addEventListener("change", () => requestDraw());
    }
    const mo = new MutationObserver((muts) => {
      for (const m of muts) {
        if (m.attributeName === "data-theme" || m.attributeName === "data-plate-theme") {
          pal = readPalette();
          themeListeners.forEach((fn) => fn());
          requestDraw();
        } else if (m.attributeName === "lang" || m.attributeName === "data-lang") {
          refreshLanguage();
        }
      }
    });
    mo.observe(document.documentElement, { attributes: true });
  }

  updateAria();

  return {
    W,
    H,
    canvas,
    c2d,
    get pal() {
      return pal;
    },
    isEs: isEsActive,
    L: (en, es) => (isEsActive() ? es || en : en),
    reducedMotion: () => Boolean(reduceQuery.matches),
    setDraw,
    startLoop,
    stopLoop,
    requestDraw,
    clearBar,
    addButton,
    addToggleGroup,
    addRange,
    setInsight,
    setReadout,
    onPointer,
    onKey,
    onLangChange: (fn) => langListeners.push(fn),
    onThemeChange: (fn) => themeListeners.push(fn),
    clear,
    line,
    circle,
    roundRect,
    arrow,
    text,
    pill,
    audio,
  };
}

function createSvgPlaygroundContext(section) {
  const svgHost = section.querySelector(".tp-pg-svg-host") || section.querySelector(".tp-pg-frame") || section;
  const bar = section.querySelector(".tp-pg-bar");
  const insightEl = section.querySelector(".tp-pg-insight");
  let pal = readPalette();
  let insightEn = "";
  let insightEs = "";
  let readoutEl = null;
  let readoutRows = null;
  let readoutShown = "";
  const langListeners = [];
  const themeListeners = [];
  const barSyncFns = [];

  function setInsight(en, es) {
    insightEn = en;
    insightEs = es || en;
    if (insightEl) insightEl.textContent = isEsActive() ? insightEs : insightEn;
  }

  function setReadout(rows) {
    readoutRows = rows;
    const next = JSON.stringify(rows) + isEsActive();
    if (next === readoutShown) return;
    readoutShown = next;
    if (!readoutEl) {
      readoutEl = document.createElement("dl");
      readoutEl.className = "tp-pg-readout";
      svgHost.after(readoutEl);
    }
    readoutEl.replaceChildren(...rows.map(([en, es, value, tone]) => {
      const cell = document.createElement("div");
      const name = document.createElement("dt");
      const number = document.createElement("dd");
      name.textContent = isEsActive() ? es : en;
      number.textContent = value;
      if (tone) number.className = `tp-pg-readout-${tone}`;
      cell.append(name, number);
      return cell;
    }));
  }

  function refreshLanguage() {
    const barAria = isEsActive() ? bar.getAttribute("data-aria-es") : bar.getAttribute("data-aria-en");
    if (barAria) bar.setAttribute("aria-label", barAria);
    if (readoutRows) setReadout(readoutRows);
    if (insightEl && (insightEn || insightEs)) insightEl.textContent = isEsActive() ? insightEs : insightEn;
    barSyncFns.forEach((fn) => fn());
    langListeners.forEach((fn) => fn(isEsActive()));
  }

  function clearBar() {
    bar.replaceChildren();
    barSyncFns.length = 0;
  }

  function addButton({ labelEn, labelEs, accent = false, pressed = null, onClick }) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = accent ? "tp-pg-btn tp-pg-btn-accent" : "tp-pg-btn";
    if (pressed !== null) btn.setAttribute("aria-pressed", pressed ? "true" : "false");
    const syncLabel = () => { btn.textContent = isEsActive() ? labelEs || labelEn : labelEn; };
    syncLabel();
    barSyncFns.push(syncLabel);
    btn.addEventListener("click", () => onClick(btn));
    bar.appendChild(btn);
    return {
      el: btn,
      setPressed(v) { btn.setAttribute("aria-pressed", v ? "true" : "false"); },
      setLabels(en, es) { labelEn = en; labelEs = es || en; syncLabel(); },
    };
  }

  function addToggleGroup({ options, value, onChange }) {
    let current = value;
    const buttons = [];
    options.forEach((opt) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "tp-pg-btn";
      btn.setAttribute("aria-pressed", opt.id === current ? "true" : "false");
      const syncLabel = () => { btn.textContent = isEsActive() ? opt.labelEs || opt.labelEn : opt.labelEn; };
      syncLabel();
      barSyncFns.push(syncLabel);
      btn.addEventListener("click", () => {
        current = opt.id;
        buttons.forEach((b, idx) => b.setAttribute("aria-pressed", options[idx].id === current ? "true" : "false"));
        onChange(current);
      });
      bar.appendChild(btn);
      buttons.push(btn);
    });
    return {
      buttons,
      setValue(next) {
        current = next;
        buttons.forEach((b, idx) => b.setAttribute("aria-pressed", options[idx].id === current ? "true" : "false"));
      },
    };
  }

  function addRange({ labelEn, labelEs, min, max, step = 1, value, formatValue, onInput }) {
    const wrap = document.createElement("div");
    wrap.className = "tp-pg-range-wrap";
    const id = `tp-pgr-${Math.random().toString(36).slice(2, 8)}`;
    const lbl = document.createElement("label");
    lbl.className = "tp-pg-range-label";
    lbl.setAttribute("for", id);
    const input = document.createElement("input");
    input.id = id;
    input.type = "range";
    input.className = "tp-pg-range";
    input.min = String(min);
    input.max = String(max);
    input.step = String(step);
    input.value = String(value);
    const syncText = () => {
      const vNum = parseFloat(input.value);
      const valStr = formatValue ? formatValue(vNum, isEsActive()) : String(vNum);
      lbl.textContent = `${isEsActive() ? labelEs || labelEn : labelEn}: ${valStr}`;
    };
    syncText();
    barSyncFns.push(syncText);
    input.addEventListener("input", () => { syncText(); onInput(parseFloat(input.value)); });
    wrap.appendChild(lbl);
    wrap.appendChild(input);
    bar.appendChild(wrap);
    return { input, setValue(v) { input.value = String(v); syncText(); } };
  }

  let mo = null;
  let destroyed = false;
  let refreshQueued = false;
  let themeDirty = false;
  let langDirty = false;

  function destroy() {
    if (destroyed) return;
    destroyed = true;
    if (mo) {
      mo.disconnect();
      mo = null;
    }
    if (typeof window !== "undefined") {
      window.removeEventListener("tp-lang-change", onLangEvent);
    }
  }

  function flushUpdates() {
    refreshQueued = false;
    if (destroyed || !section.isConnected) {
      destroy();
      return;
    }
    const doLang = langDirty;
    const doTheme = themeDirty;
    langDirty = false;
    themeDirty = false;
    if (doTheme) {
      pal = readPalette();
      themeListeners.forEach((fn) => fn());
    }
    if (doLang) {
      refreshLanguage();
    }
  }

  function scheduleUpdate({ theme = false, lang = false } = {}) {
    if (destroyed || !section.isConnected) {
      destroy();
      return;
    }
    if (theme) themeDirty = true;
    if (lang) langDirty = true;
    if (refreshQueued) return;
    refreshQueued = true;
    if (typeof requestAnimationFrame === "function") {
      requestAnimationFrame(flushUpdates);
    } else {
      queueMicrotask(flushUpdates);
    }
  }

  function onLangEvent() {
    scheduleUpdate({ lang: true });
  }

  if (typeof window !== "undefined") {
    window.addEventListener("tp-lang-change", onLangEvent);
    mo = new MutationObserver((muts) => {
      if (!section.isConnected) {
        destroy();
        return;
      }
      let sawTheme = false;
      let sawLang = false;
      for (const m of muts) {
        if (m.attributeName === "data-theme" || m.attributeName === "data-plate-theme") sawTheme = true;
        else if (m.attributeName === "lang" || m.attributeName === "data-lang") sawLang = true;
      }
      if (sawTheme || sawLang) scheduleUpdate({ theme: sawTheme, lang: sawLang });
    });
    mo.observe(document.documentElement, { attributes: true });
  }

  return {
    svgHost,
    get pal() { return pal; },
    isEs: isEsActive,
    L: (en, es) => (isEsActive() ? es || en : en),
    clearBar,
    addButton,
    addToggleGroup,
    addRange,
    setInsight,
    setReadout,
    onLangChange: (fn) => langListeners.push(fn),
    onThemeChange: (fn) => themeListeners.push(fn),
    destroy,
  };
}

export function initPlaygrounds(scope = document) {
  const root = scope || document;

  root.querySelectorAll("details.tp-deep-lab-drawer").forEach((drawer) => {
    if (drawer.dataset.deepLabBound === "true") return;
    drawer.dataset.deepLabBound = "true";
    drawer.addEventListener("toggle", () => {
      if (drawer.open && typeof window !== "undefined") {
        requestAnimationFrame(() => {
          window.dispatchEvent(new Event("resize"));
        });
      }
    });
  });

  root.querySelectorAll("section.tp-playground[data-playground-slug]").forEach((section) => {
    if (section.dataset.playgroundBound === "true") return;
    section.dataset.playgroundBound = "true";
    const slug = section.getAttribute("data-playground-slug");
    const pillar = section.getAttribute("data-playground-pillar");
    const loader = PILLAR_LOADERS[pillar];
    if (!slug || !loader) return;

    const isSvgMode = section.getAttribute("data-playground-mode") === "svg";
    const ctx = isSvgMode ? createSvgPlaygroundContext(section) : createPlaygroundContext(section);
    loader()
      .then((mod) => {
        const registry = mod.PLAYGROUNDS || mod.default;
        const mount = registry && registry[slug];
        if (typeof mount === "function") {
          mount(ctx);
          if (!isSvgMode && ctx.requestDraw) ctx.requestDraw();
        } else {
          ctx.setInsight(
            "Interactive canvas ready — explore the Deep Lab controls below.",
            "Lienzo interactivo listo — explora los controles del Laboratorio Profundo abajo."
          );
        }
      })
      .catch(() => {
        ctx.setInsight(
          "Open Deep Lab below to run the interactive solver.",
          "Abre el Laboratorio Profundo abajo para usar el simulador."
        );
      });
  });
}
