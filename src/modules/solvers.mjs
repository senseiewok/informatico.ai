/**
 * @module solvers
 * Interactive mathematical, tectonic (1:50 + 1:5 Maxwell-Cremona & High-Tech Gerberette),
 * and continuum (Stokes-Brinkman, Herschel-Bulkley, Terzaghi, ASCE 7-22) plate solvers,
 * Universal Reactive SVG & Control Animation Engine, 4-stage Ciechanowski steppers,
 * and Distill.pub equation-to-diagram highlighting.
 */

const SVG_NS = "http://www.w3.org/2000/svg";
const ARCH_LANG_LISTENERS = new WeakMap();
const ARCH_LANG_OBSERVERS = new WeakMap();
const MATH_LANG_LISTENERS = new WeakMap();
const MATH_LANG_OBSERVERS = new WeakMap();
const ENG_LANG_LISTENERS = new WeakMap();
const ENG_LANG_OBSERVERS = new WeakMap();
const PHYS_LANG_LISTENERS = new WeakMap();
const PHYS_LANG_OBSERVERS = new WeakMap();

function createSvgNode(tag, attrs = {}, text = "") {
  const el = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    el.setAttribute(k, String(v));
  }
  if (text) el.textContent = text;
  return el;
}

/**
 * Smoothly tween a range input from its current value to targetVal over durationMs.
 */
function tweenRangeSlider(slider, targetVal, durationMs = 340) {
  if (!slider) return;
  const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const min = parseFloat(slider.min) || 0;
  const max = parseFloat(slider.max) || 100;
  const step = parseFloat(slider.step) || 0.01;
  const stepDecimals = (String(slider.step || "").split(".")[1] || "").length;
  const snapStep = (val) =>
    step >= 1
      ? Math.round(val / step) * step
      : Number((Math.round((val - min) / step) * step + min).toFixed(Math.min(6, Math.max(2, stepDecimals))));
  const clampedTarget = Math.max(min, Math.min(max, targetVal));

  if (reduced || durationMs <= 0) {
    slider.value = String(snapStep(clampedTarget));
    slider.dispatchEvent(new Event("input", { bubbles: true }));
    return;
  }

  const startVal = parseFloat(slider.value) || min;
  const startTime = performance.now();

  function tick(now) {
    const t = Math.min(1.0, (now - startTime) / durationMs);
    const ease = 1.0 - Math.pow(1.0 - t, 3); // cubic ease-out
    const cur = snapStep(startVal + (clampedTarget - startVal) * ease);
    slider.value = String(cur);
    slider.dispatchEvent(new Event("input", { bubbles: true }));
    if (t < 1.0) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

/**
 * Interactive Fullscreen Stage Controller (Law 6 & Fullscreen Observatory Mode)
 */
export function initFullscreenControls(scope = document) {
  scope.querySelectorAll(".tp-plate").forEach((plate) => {
    const head = plate.querySelector(".tp-plate-head");
    if (!head) return;
    let fsBtn = head.querySelector(".tp-fullscreen-btn");
    if (!fsBtn) {
      fsBtn = document.createElement("button");
      fsBtn.type = "button";
      fsBtn.className = "tp-fullscreen-btn";
      fsBtn.setAttribute("aria-label", "Toggle Fullscreen Stage");
      const svg = createSvgNode("svg", {
        viewBox: "0 0 24 24",
        width: "13",
        height: "13",
        fill: "none",
        stroke: "currentColor",
        "stroke-width": "2.2",
        "aria-hidden": "true",
      });
      const p = createSvgNode("path", {
        d: "M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3",
      });
      svg.appendChild(p);
      fsBtn.appendChild(svg);
      const span = document.createElement("span");
      span.textContent = "Stage ⛶";
      fsBtn.appendChild(span);
      head.appendChild(fsBtn);
    }
    if (fsBtn.dataset.bound === "true") return;
    fsBtn.dataset.bound = "true";

    const updateBtnState = () => {
      const isFs = document.fullscreenElement === plate || document.webkitFullscreenElement === plate;
      fsBtn.setAttribute("aria-pressed", isFs ? "true" : "false");
      const span = fsBtn.querySelector("span");
      if (span) span.textContent = isFs ? "Exit ⛶" : "Stage ⛶";
    };

    fsBtn.addEventListener("click", () => {
      const isFs = document.fullscreenElement === plate || document.webkitFullscreenElement === plate;
      if (!isFs) {
        if (plate.requestFullscreen) {
          plate.requestFullscreen();
        } else if (plate.webkitRequestFullscreen) {
          plate.webkitRequestFullscreen();
        }
      } else {
        if (document.exitFullscreen) {
          document.exitFullscreen();
        } else if (document.webkitExitFullscreen) {
          document.webkitExitFullscreen();
        }
      }
      setTimeout(updateBtnState, 50);
    });

    plate.addEventListener("keydown", (e) => {
      if ((e.key === "f" || e.key === "F") && !e.target.matches("input, textarea, select")) {
        e.preventDefault();
        fsBtn.click();
      }
    });
  });

  if (!document.__tpFsChangeBound) {
    document.__tpFsChangeBound = true;
    const onFsChange = () => {
      window.dispatchEvent(new Event("resize"));
      document.querySelectorAll(".tp-fullscreen-btn").forEach((btn) => {
        const plate = btn.closest(".tp-plate");
        const isFs = plate && (document.fullscreenElement === plate || document.webkitFullscreenElement === plate);
        btn.setAttribute("aria-pressed", isFs ? "true" : "false");
        const span = btn.querySelector("span");
        if (span) span.textContent = isFs ? "Exit ⛶" : "Stage ⛶";
      });
    };
    document.addEventListener("fullscreenchange", onFsChange);
    document.addEventListener("webkitfullscreenchange", onFsChange);
  }
}

/**
 * Open the Layer 2 Deep Lab drawer when the reader explicitly engages an Act II
 * inline scrubber or equation chip that controls Plate A/B inside the drawer.
 */
function ensureDeepLabOpen(targetEl) {
  const drawer = targetEl && typeof targetEl.closest === "function"
    ? targetEl.closest("details.tp-deep-lab-drawer")
    : null;
  if (drawer && !drawer.open) {
    drawer.open = true;
  }
}

/**
 * Bret Victor Explorable In-Sentence Scrubbable Tokens (.tp-scrub)
 */
export function initScrubbableTokens(scope = document) {
  scope.querySelectorAll(".tp-scrub").forEach((scrub) => {
    if (scrub.dataset.scrubBound === "true") return;
    scrub.dataset.scrubBound = "true";
    scrub.setAttribute("tabindex", "0");
    scrub.setAttribute("role", "slider");

    let activeSlider = null;
    const explicitTarget = scrub.getAttribute("data-target-slider");
    if (explicitTarget) {
      activeSlider = document.getElementById(explicitTarget) ||
        ((explicitTarget === "0" || explicitTarget === "1")
          ? document.querySelector(`[id^="tp-bw-s${explicitTarget}-"], [data-bw-slider="${explicitTarget}"]`)
          : null);
    }
    else if (scrub.id === "tp-inline-phi") activeSlider = document.getElementById("tp-eng-phi");
    else if (scrub.id === "tp-inline-tau0") activeSlider = document.getElementById("tp-e02-tau0");
    else if (scrub.id === "tp-inline-surcharge") activeSlider = document.getElementById("tp-e05-surcharge");
    else if (scrub.id === "tp-inline-sds") activeSlider = document.getElementById("tp-e06-sds");
    else if (scrub.id === "tp-inline-prime") activeSlider = document.getElementById("tp-math-prime");
    else if (scrub.id === "tp-inline-rise") activeSlider = document.getElementById("tp-arch-rise");
    else if (scrub.id === "tp-inline-atp") activeSlider = document.getElementById("p-slider-atp");
    else if (scrub.id === "tp-inline-cf") {
      const targetId = scrub.getAttribute("data-target-slider");
      activeSlider = (targetId && document.getElementById(targetId)) || document.querySelector('input[data-cf-slider="primary"]');
    }
    if (!activeSlider) {
      activeSlider = scope.querySelector('.tp-plate input[type="range"], .tp-bounty-workbench input[type="range"]') || document.querySelector('.tp-plate input[type="range"], .tp-bounty-workbench input[type="range"]');
    }
    const syncAria = () => {
      if (!activeSlider) {
        scrub.setAttribute("aria-label", scrub.textContent.trim() || "Interactive parameter scrubber");
        scrub.setAttribute("aria-valuemin", "0");
        scrub.setAttribute("aria-valuemax", "100");
        scrub.setAttribute("aria-valuenow", "50");
        return;
      }
      const min = activeSlider.min || "0";
      const max = activeSlider.max || "100";
      const val = activeSlider.value || min;
      const labelEl = activeSlider.id ? document.querySelector(`label[for="${activeSlider.id}"]`) : null;
      const labelText = (labelEl && labelEl.textContent.trim()) || scrub.getAttribute("aria-label") || scrub.textContent.trim() || "Parameter scrubber";
      scrub.setAttribute("aria-label", labelText);
      scrub.setAttribute("aria-valuemin", String(min));
      scrub.setAttribute("aria-valuemax", String(max));
      scrub.setAttribute("aria-valuenow", String(val));
      scrub.setAttribute("aria-valuetext", scrub.textContent.trim() || String(val));
    };
    syncAria();
    if (activeSlider) {
      activeSlider.addEventListener("input", syncAria);
    }

    let isDragging = false;
    let startX = 0;
    let startVal = 0;

    const onPointerDown = (e) => {
      if (!activeSlider) return;
      ensureDeepLabOpen(activeSlider);
      isDragging = true;
      startX = e.clientX;
      startVal = parseFloat(activeSlider.value) || 0;
      scrub.setPointerCapture(e.pointerId);
      scrub.classList.add("tp-scrubbing");
      e.preventDefault();
    };

    const onPointerMove = (e) => {
      if (!isDragging || !activeSlider) return;
      const dx = e.clientX - startX;
      const min = parseFloat(activeSlider.min) || 0;
      const max = parseFloat(activeSlider.max) || 100;
      const step = parseFloat(activeSlider.step) || 0.1;
      const span = max - min;
      const change = (dx / 200) * span;
      let newVal = Math.max(min, Math.min(max, startVal + change));
      if (step >= 1.0) newVal = Math.round(newVal / step) * step;
      activeSlider.value = newVal;
      activeSlider.dispatchEvent(new Event("input", { bubbles: true }));
    };

    const onPointerUp = (e) => {
      if (!isDragging) return;
      isDragging = false;
      scrub.classList.remove("tp-scrubbing");
      try { scrub.releasePointerCapture(e.pointerId); } catch (_) {}
    };

    scrub.addEventListener("pointerdown", onPointerDown);
    scrub.addEventListener("pointermove", onPointerMove);
    scrub.addEventListener("pointerup", onPointerUp);
    scrub.addEventListener("pointercancel", onPointerUp);

    scrub.addEventListener("keydown", (e) => {
      if (!activeSlider) return;
      const step = parseFloat(activeSlider.step) || 0.1;
      const min = parseFloat(activeSlider.min) || 0;
      const max = parseFloat(activeSlider.max) || 100;
      let cur = parseFloat(activeSlider.value) || 0;
      if (e.key === "ArrowRight" || e.key === "ArrowUp") {
        e.preventDefault();
        ensureDeepLabOpen(activeSlider);
        activeSlider.value = Math.min(max, cur + step);
        activeSlider.dispatchEvent(new Event("input", { bubbles: true }));
      } else if (e.key === "ArrowLeft" || e.key === "ArrowDown") {
        e.preventDefault();
        ensureDeepLabOpen(activeSlider);
        activeSlider.value = Math.max(min, cur - step);
        activeSlider.dispatchEvent(new Event("input", { bubbles: true }));
      }
    });
  });
}

/**
 * Universal Reactive SVG & Control Animation Engine across all 24 Folios.
 * Ensures every Folio's SVG stage and controls animate smoothly on slider input,
 * stage stepper clicks, and interactive Auto-Sweep exploration.
 */
export function initUniversalSvgAndControlAnimations(scope = document) {
  const reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  scope.querySelectorAll(".tp-plate").forEach((plate) => {
    if (plate.dataset.animBound === "true") return;
    plate.dataset.animBound = "true";

    const svg = plate.querySelector("svg.tp-svg-stage");
    const sliders = Array.from(plate.querySelectorAll('input[type="range"]'));
    const stepper = plate.querySelector(".tp-stepper");
    const stepBtns = Array.from(plate.querySelectorAll(".tp-step-btn[data-step-desc]"));

    // 1. Enhance static SVG strokes with animated flow classes & build the Live Vector Overlay
    let liveGroup = null;
    let harmonicPath = null;
    let beaconGroup = null;
    let beaconRing = null;
    let beaconLabel = null;
    let telemetryText = null;
    let artPossibleGroup = null;
    let quantumPacketPath = null;
    let phaseNeedleLine = null;
    let cremonaPolygon = null;
    let michellArchPath = null;
    let attractorPath = null;
    let attractorOrb = null;
    let loupeGroup = null;
    let loupeReadout = null;
    let qedVerdictLabel = null;
    let knockoutActive = false;
    let blochVectorLine = null;
    let blochEquatorialEllipse = null;
    let wefRibbonPath = null;
    let quantumWefReadout = null;

    const mountEl = plate.closest("[data-folio-id]") || document.getElementById("tp-folio-mount");
    const folioId = (mountEl && mountEl.getAttribute("data-folio-id")) || "";
    const folioCat = folioId ? folioId.charAt(0).toUpperCase() : "M";
    const isMathPlate = folioId.charAt(0).toUpperCase() === "M";

    const isPlainChart = Boolean(svg && svg.getAttribute("data-plain-chart") === "1");
    const isTwoPanelCf = Boolean(
      svg && svg.querySelector("#tp-c01-rescue-curve, #tp-c02-pcl-rect, #tp-c03-lnp-1, #tp-c04-surge-curve, #tp-c05-edit-curve, #tp-c06-cosh-curve")
    );
    const stageXPositions = isTwoPanelCf ? [398, 472, 546, 618] : [125, 268, 412, 555];
    const streamXMin = isTwoPanelCf ? 385 : 65;
    const streamXSpan = isTwoPanelCf ? 255 : 550;
    let primaryDynamicCurves = [];

    if (svg) {
      // Tag primary dashed/accent paths so they carry living flux motion
      svg.querySelectorAll("path, polyline, line").forEach((el, idx) => {
        const dash = el.getAttribute("stroke-dasharray");
        const stroke = el.getAttribute("stroke") || "";
        if (dash || (idx === 1 && stroke.includes("var(--tp-"))) {
          el.classList.add("tp-svg-flow-line");
        }
      });

      // Capture primary schematic curves on folios without custom [data-*] curve handlers so sliders visibly morph them
      // (never on a plain chart: moving a plotted curve off its axes would misstate it).
      if (!isTwoPanelCf && !isPlainChart) {
        primaryDynamicCurves = Array.from(svg.querySelectorAll("path, polyline")).filter((el) => {
          if (el.getAttribute("data-custom-curve") === "1" || folioId === "A.03" || svg.querySelector("#tp-p02-wave-path")) return false;
          const stroke = el.getAttribute("stroke") || "";
          return stroke.includes("var(--tp-") && !el.closest(".tp-svg-live-layer");
        });
      }

      liveGroup = svg.querySelector(".tp-svg-live-layer");
      if (!liveGroup) {
        liveGroup = createSvgNode("g", { class: "tp-svg-live-layer", "pointer-events": "none" });

        // Harmonic response wave linking slider state to visual frequency/amplitude
        harmonicPath = createSvgNode("path", {
          class: "tp-svg-harmonic-wave tp-svg-flow-line",
          d: isTwoPanelCf
            ? "M 385 176 Q 450 156 512 176 T 640 176"
            : "M 65 176 Q 202 152 340 176 T 615 176",
          fill: "none",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.5",
          "stroke-opacity": isTwoPanelCf ? "0.35" : "0.52",
          "stroke-dasharray": "5 5",
        });
        liveGroup.appendChild(harmonicPath);

        // Layer 1: Scale-Reactive Force & Flux Vector Field (4 stage vectors)
        const vectorGroup = createSvgNode("g", { class: "tp-svg-vector-field" });
        stageXPositions.forEach((vx, vIdx) => {
          const arrowG = createSvgNode("g", {
            class: "tp-vector-arrow",
            "data-vector-idx": String(vIdx),
            transform: `translate(${vx}, ${isTwoPanelCf ? 196 : 182})`,
          });
          const shaft = createSvgNode("line", {
            class: "tp-vector-shaft",
            x1: "0",
            y1: "0",
            x2: "22",
            y2: "-12",
            stroke: vIdx % 2 === 0 ? "var(--tp-prussian)" : "var(--tp-verdigris)",
            "stroke-width": "1.5",
            "stroke-opacity": "0.62",
          });
          const head = createSvgNode("polygon", {
            class: "tp-vector-head",
            points: "22,-12 16,-13 19,-8",
            fill: vIdx % 2 === 0 ? "var(--tp-prussian)" : "var(--tp-verdigris)",
            "fill-opacity": "0.72",
          });
          arrowG.appendChild(shaft);
          arrowG.appendChild(head);
          vectorGroup.appendChild(arrowG);
        });
        liveGroup.appendChild(vectorGroup);

        // Layer 2: Lagrangian Particle / Ion Advection Stream (8 particles along trajectory)
        const particleGroup = createSvgNode("g", { class: "tp-svg-particle-stream" });
        for (let pIdx = 0; pIdx < 8; pIdx++) {
          const pCircle = createSvgNode("circle", {
            class: "tp-svg-particle",
            "data-particle-idx": String(pIdx),
            cx: String(streamXMin + pIdx * (streamXSpan / 8)),
            cy: "162",
            r: pIdx % 2 === 0 ? "3.0" : "2.2",
            fill: pIdx % 3 === 0 ? "var(--tp-minium)" : "var(--tp-verdigris)",
            "fill-opacity": "0.75",
          });
          particleGroup.appendChild(pCircle);
        }
        liveGroup.appendChild(particleGroup);

        // Layer 3: Stage Spotlight Beacon + Expanding Phase-Transition Wavefront Ripples
        beaconGroup = createSvgNode("g", {
          class: "tp-svg-beacon",
          transform: `translate(${stageXPositions[0]}, 118)`,
        });
        ["tp-wave-ring", "tp-wave-ring tp-wave-ring-2", "tp-wave-ring tp-wave-ring-3"].forEach((cls) => {
          const wRing = createSvgNode("circle", {
            class: cls,
            cx: "0",
            cy: "0",
            r: "9",
            fill: "var(--tp-verdigris)",
            "fill-opacity": "0.08",
            stroke: "var(--tp-verdigris)",
            "stroke-width": "1.1",
          });
          beaconGroup.appendChild(wRing);
        });
        beaconRing = createSvgNode("circle", {
          class: "tp-svg-beacon-ring",
          cx: "0",
          cy: "0",
          r: "12",
          fill: "var(--tp-verdigris)",
          "fill-opacity": "0.14",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.4",
          "stroke-dasharray": "3 2",
        });
        const beaconDot = createSvgNode("circle", {
          class: "tp-svg-beacon-dot",
          cx: "0",
          cy: "0",
          r: "4.0",
          fill: "var(--tp-minium)",
          stroke: "var(--tp-vellum)",
          "stroke-width": "1.4",
        });
        beaconLabel = createSvgNode("text", {
          x: "0",
          y: "-16",
          "text-anchor": "middle",
          "font-size": "8.5",
          "font-weight": "700",
          fill: "var(--tp-prussian)",
          opacity: "0",
        }, "STAGE 1 LOCUS");
        beaconGroup.appendChild(beaconRing);
        beaconGroup.appendChild(beaconDot);
        beaconGroup.appendChild(beaconLabel);
        liveGroup.appendChild(beaconGroup);

        // Layer 4: Subtle Futuristic Telemetry Reticles & Phase-Scan Beam
        const hudGroup = createSvgNode("g", {
          class: "tp-svg-futuristic-hud",
          "aria-hidden": "true",
        });
        const hudLeft = isTwoPanelCf ? 378 : 26;
        const hudRight = 654;
        const hudTop = 18;
        const hudBottom = 214;
        const cornerBrackets = createSvgNode("path", {
          class: "tp-svg-corner-reticle",
          d: `M ${hudLeft} ${hudTop + 10} V ${hudTop} H ${hudLeft + 10} M ${hudRight - 10} ${hudTop} H ${hudRight} V ${hudTop + 10} M ${hudLeft} ${hudBottom - 10} V ${hudBottom} H ${hudLeft + 10} M ${hudRight - 10} ${hudBottom} H ${hudRight} V ${hudBottom - 10}`,
          fill: "none",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.15",
          "stroke-opacity": "0.42",
        });
        const orbitReticle = createSvgNode("circle", {
          class: "tp-svg-orbit-reticle",
          cx: String(hudRight - 14),
          cy: String(hudTop + 14),
          r: "6.5",
          fill: "none",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.1",
          "stroke-dasharray": "4 3",
          "stroke-opacity": "0.55",
        });
        const scanBeam = createSvgNode("line", {
          class: "tp-svg-scan-beam",
          x1: String(hudLeft + 12),
          y1: String(hudTop + 4),
          x2: String(hudLeft + 12),
          y2: String(hudBottom - 4),
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.1",
          "stroke-dasharray": "2 4",
          "stroke-opacity": "0.18",
        });
        hudGroup.appendChild(cornerBrackets);
        hudGroup.appendChild(orbitReticle);
        hudGroup.appendChild(scanBeam);
        liveGroup.appendChild(hudGroup);

        // Layer 5: Pillar-Specific "Art of the Possible" Vector Micro-Observatory
        artPossibleGroup = createSvgNode("g", {
          class: "tp-svg-art-possible-layer",
          "data-pillar-cat": folioCat,
          "aria-hidden": "true",
        });

        // 5A. Pillar-Specific Kinetic Choreography
        const choreoGroup = createSvgNode("g", { class: "tp-svg-pillar-choreography" });
        if (folioCat === "M") {
          // Mathematics: Lean 4 Proof Dependency DAG & Eight-Square Tensor Contraction Loom
          const dagCoords = isTwoPanelCf
            ? [[395, 148], [448, 112], [505, 86], [562, 104], [622, 68]]
            : [[82, 146], [198, 108], [328, 84], [462, 102], [596, 62]];
          for (let dIdx = 0; dIdx < dagCoords.length - 1; dIdx++) {
            const [x1, y1] = dagCoords[dIdx];
            const [x2, y2] = dagCoords[dIdx + 1];
            const cxM = ((x1 + x2) * 0.5).toFixed(1);
            const cyM = (Math.min(y1, y2) - 16).toFixed(1);
            const edge = createSvgNode("path", {
              class: "tp-svg-proof-dag-edge tp-svg-flow-line",
              d: `M ${x1} ${y1} Q ${cxM} ${cyM} ${x2} ${y2}`,
              fill: "none",
              stroke: dIdx === 2 ? "var(--tp-verdigris)" : "var(--tp-prussian)",
              "stroke-width": "1.6",
              "stroke-opacity": "0.48",
              "stroke-dasharray": "6 4",
            });
            choreoGroup.appendChild(edge);
          }
          dagCoords.forEach(([nx, ny], nIdx) => {
            const node = createSvgNode("circle", {
              class: "tp-svg-proof-dag-node",
              cx: String(nx),
              cy: String(ny),
              r: nIdx === dagCoords.length - 1 ? "4.6" : "3.2",
              fill: nIdx === dagCoords.length - 1 ? "var(--tp-verdigris)" : "var(--tp-prussian)",
              "fill-opacity": "0.75",
            });
            choreoGroup.appendChild(node);
          });
          const loomGroup = createSvgNode("g", {
            class: "tp-svg-tensor-loom",
            transform: "translate(596, 62)",
          });
          const octagram = createSvgNode("polygon", {
            class: "tp-svg-octagram-ring",
            points: "0,-15 4,-4 15,0 4,4 0,15 -4,4 -15,0 -4,-4",
            fill: "none",
            stroke: "var(--tp-verdigris)",
            "stroke-width": "1.15",
            "stroke-opacity": "0.62",
          });
          const qedSeal = createSvgNode("circle", {
            class: "tp-svg-qed-seal",
            cx: "0",
            cy: "0",
            r: "11",
            fill: "none",
            stroke: "var(--tp-prussian)",
            "stroke-width": "1.1",
            "stroke-dasharray": "3 2",
            "stroke-opacity": "0.58",
          });
          qedVerdictLabel = createSvgNode("text", {
            class: "tp-svg-qed-verdict-label",
            x: "0",
            y: "24",
            "text-anchor": "middle",
            "font-size": "7.5",
            "font-weight": "700",
            fill: "var(--tp-verdigris)",
            opacity: "0.86",
          }, "MODEL DIAGRAM");
          loomGroup.appendChild(octagram);
          loomGroup.appendChild(qedSeal);
          loomGroup.appendChild(qedVerdictLabel);
          choreoGroup.appendChild(loomGroup);
        } else if (folioCat === "P") {
          // Physics: WKB Quantum / Kinetic Wavepacket Envelope + Kuramoto Phase Rotor
          quantumPacketPath = createSvgNode("path", {
            class: "tp-svg-quantum-packet",
            d: "M 70 132 Q 180 92 310 132 T 580 132",
            fill: "none",
            stroke: "var(--tp-prussian)",
            "stroke-width": "1.7",
            "stroke-opacity": "0.52",
          });
          choreoGroup.appendChild(quantumPacketPath);
          const rotorGroup = createSvgNode("g", {
            class: "tp-svg-braid-rosette",
            transform: "translate(596, 62)",
          });
          const rotorRing = createSvgNode("circle", {
            class: "tp-svg-octagram-ring",
            cx: "0",
            cy: "0",
            r: "13",
            fill: "none",
            stroke: "var(--tp-verdigris)",
            "stroke-width": "1.2",
            "stroke-dasharray": "4 2",
            "stroke-opacity": "0.6",
          });
          phaseNeedleLine = createSvgNode("line", {
            class: "tp-svg-phase-needle",
            x1: "0",
            y1: "0",
            x2: "10",
            y2: "-7",
            stroke: "var(--tp-minium)",
            "stroke-width": "1.6",
          });
          qedVerdictLabel = createSvgNode("text", {
            class: "tp-svg-qed-verdict-label",
            x: "0",
            y: "24",
            "text-anchor": "middle",
            "font-size": "7.5",
            "font-weight": "700",
            fill: "var(--tp-verdigris)",
            opacity: "0.86",
          }, "PHASE COHERENT");
          rotorGroup.appendChild(rotorRing);
          rotorGroup.appendChild(phaseNeedleLine);
          rotorGroup.appendChild(qedVerdictLabel);
          choreoGroup.appendChild(rotorGroup);
        } else if (folioCat === "E") {
          // Civil Engineering: Karman Vortex-Shedding Street + Michell Funicular Truss Arch
          michellArchPath = createSvgNode("path", {
            class: "tp-svg-michell-arch",
            d: "M 85 168 Q 340 48 595 168",
            fill: "none",
            stroke: "var(--tp-prussian)",
            "stroke-width": "1.8",
            "stroke-opacity": "0.38",
            "stroke-dasharray": "8 4",
          });
          choreoGroup.appendChild(michellArchPath);
          [190, 290, 390, 490].forEach((vx, kIdx) => {
            const vRing = createSvgNode("circle", {
              class: "tp-svg-karman-vortex tp-svg-octagram-ring",
              "data-karman-idx": String(kIdx),
              cx: String(vx),
              cy: String(kIdx % 2 === 0 ? 112 : 138),
              r: String(7 + kIdx * 1.5),
              fill: "none",
              stroke: kIdx % 2 === 0 ? "var(--tp-verdigris)" : "var(--tp-prussian)",
              "stroke-width": "1.2",
              "stroke-dasharray": "5 3",
              "stroke-opacity": "0.52",
            });
            choreoGroup.appendChild(vRing);
          });
          qedVerdictLabel = createSvgNode("text", {
            class: "tp-svg-qed-verdict-label",
            x: "592",
            y: "84",
            "text-anchor": "middle",
            "font-size": "7.5",
            "font-weight": "700",
            fill: "var(--tp-verdigris)",
            opacity: "0.86",
          }, "SAFETY PASS");
          choreoGroup.appendChild(qedVerdictLabel);
        } else {
          // Architecture: Solar Caustic Ray Fan + Maxwell-Cremona Reciprocal Force Polygon
          for (let rIdx = 0; rIdx < 5; rIdx++) {
            const ray = createSvgNode("line", {
              class: "tp-svg-caustic-ray",
              "data-ray-idx": String(rIdx),
              x1: "110",
              y1: "28",
              x2: String(210 + rIdx * 78),
              y2: "178",
              stroke: "var(--tp-minium)",
              "stroke-width": "1.0",
              "stroke-opacity": "0.24",
              "stroke-dasharray": "3 3",
            });
            choreoGroup.appendChild(ray);
          }
          const cremonaGroup = createSvgNode("g", {
            class: "tp-svg-cremona-rosette",
            transform: "translate(596, 62)",
          });
          cremonaPolygon = createSvgNode("polygon", {
            class: "tp-svg-cremona-polygon",
            points: "0,-14 14,-3 9,13 -9,13 -14,-3",
            fill: "var(--tp-verdigris)",
            "fill-opacity": "0.10",
            stroke: "var(--tp-verdigris)",
            "stroke-width": "1.35",
            "stroke-opacity": "0.68",
          });
          qedVerdictLabel = createSvgNode("text", {
            class: "tp-svg-qed-verdict-label",
            x: "0",
            y: "25",
            "text-anchor": "middle",
            "font-size": "7.5",
            "font-weight": "700",
            fill: "var(--tp-verdigris)",
            opacity: "0.86",
          }, "ΣF = 0 CLOSED");
          cremonaGroup.appendChild(cremonaPolygon);
          cremonaGroup.appendChild(qedVerdictLabel);
          choreoGroup.appendChild(cremonaGroup);
        }
        artPossibleGroup.appendChild(choreoGroup);

        // 5B. Interactive 1:5 Precision Vector Loupe (toggled by [1:5 Loupe] button)
        loupeGroup = createSvgNode("g", {
          class: "tp-svg-precision-loupe",
          transform: "translate(518, 96)",
        });
        const loupeBg = createSvgNode("circle", {
          cx: "0",
          cy: "0",
          r: "38",
          fill: "var(--tp-vellum)",
          "fill-opacity": "0.92",
          stroke: "var(--tp-prussian)",
          "stroke-width": "1.6",
          "vector-effect": "non-scaling-stroke",
        });
        const loupeVernier = createSvgNode("circle", {
          class: "tp-svg-octagram-ring",
          cx: "0",
          cy: "0",
          r: "32",
          fill: "none",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.1",
          "stroke-dasharray": "4 3",
          "vector-effect": "non-scaling-stroke",
        });
        const loupeCrossH = createSvgNode("line", {
          x1: "-34",
          y1: "0",
          x2: "34",
          y2: "0",
          stroke: "var(--tp-prussian)",
          "stroke-width": "0.8",
          "stroke-opacity": "0.35",
        });
        const loupeCrossV = createSvgNode("line", {
          x1: "0",
          y1: "-34",
          x2: "0",
          y2: "34",
          stroke: "var(--tp-prussian)",
          "stroke-width": "0.8",
          "stroke-opacity": "0.35",
        });
        const loupeGlyph = createSvgNode("polygon", {
          class: "tp-svg-loupe-glyph",
          points: "-16,12 0,-18 16,12",
          fill: "var(--tp-verdigris)",
          "fill-opacity": "0.16",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.5",
          "vector-effect": "non-scaling-stroke",
        });
        loupeReadout = createSvgNode("text", {
          x: "0",
          y: "26",
          "text-anchor": "middle",
          "font-size": "7.2",
          "font-weight": "700",
          fill: "var(--tp-prussian)",
        }, "1:5 LOUPE · PASS");
        loupeGroup.appendChild(loupeBg);
        loupeGroup.appendChild(loupeVernier);
        loupeGroup.appendChild(loupeCrossH);
        loupeGroup.appendChild(loupeCrossV);
        loupeGroup.appendChild(loupeGlyph);
        loupeGroup.appendChild(loupeReadout);
        artPossibleGroup.appendChild(loupeGroup);

        // 5C. Parametric Lissajous / Lorenz Phase-Space Attractor (toggled by [Phase Attractor] button)
        const attractorGroup = createSvgNode("g", {
          class: "tp-svg-phase-attractor-group",
        });
        attractorPath = createSvgNode("path", {
          class: "tp-svg-phase-attractor",
          d: "M 340 110 C 390 60 440 160 340 110",
          fill: "none",
          stroke: "var(--tp-minium)",
          "stroke-width": "1.75",
          "stroke-opacity": "0.78",
        });
        attractorOrb = createSvgNode("circle", {
          class: "tp-svg-attractor-orb",
          cx: "340",
          cy: "110",
          r: "4.2",
          fill: "var(--tp-minium)",
          stroke: "var(--tp-vellum)",
          "stroke-width": "1.2",
        });
        attractorGroup.appendChild(attractorPath);
        attractorGroup.appendChild(attractorOrb);
        artPossibleGroup.appendChild(attractorGroup);

        // 5D. Interactive Cross-Field Quantum Bloch / Surface-Code & WEF Global Resilience Bridge
        const qWefGroup = createSvgNode("g", {
          class: "tp-svg-quantum-wef-bridge",
        });
        const blochSphere = createSvgNode("circle", {
          cx: "162",
          cy: "96",
          r: "32",
          fill: "var(--tp-vellum)",
          "fill-opacity": "0.90",
          stroke: "var(--tp-prussian)",
          "stroke-width": "1.5",
        });
        blochEquatorialEllipse = createSvgNode("ellipse", {
          cx: "162",
          cy: "96",
          rx: "32",
          ry: "11",
          fill: "none",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.1",
          "stroke-dasharray": "3 2",
        });
        blochVectorLine = createSvgNode("line", {
          class: "tp-svg-bloch-vector",
          x1: "162",
          y1: "96",
          x2: "180",
          y2: "72",
          stroke: "var(--tp-minium)",
          "stroke-width": "2.0",
        });
        const blochKetLabel = createSvgNode("text", {
          x: "162",
          y: "142",
          "text-anchor": "middle",
          "font-size": "7.2",
          "font-weight": "700",
          fill: "var(--tp-prussian)",
        }, "|ψ⟩ BLOCH · STIM QEC");
        wefRibbonPath = createSvgNode("path", {
          class: "tp-svg-wef-ribbon tp-svg-flow-line",
          d: "M 194 96 C 268 54 362 138 446 96",
          fill: "none",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "2.0",
          "stroke-dasharray": "6 4",
        });
        const wefHubBox = createSvgNode("rect", {
          x: "446",
          y: "68",
          width: "126",
          height: "56",
          rx: "4",
          fill: "var(--tp-vellum)",
          "fill-opacity": "0.92",
          stroke: "var(--tp-verdigris)",
          "stroke-width": "1.5",
        });
        const wefTitle = createSvgNode("text", {
          x: "509",
          y: "86",
          "text-anchor": "middle",
          "font-size": "7.2",
          "font-weight": "700",
          fill: "var(--tp-verdigris)",
        }, "WEF CROSS-FIELD BRIDGE");
        quantumWefReadout = createSvgNode("text", {
          x: "509",
          y: "102",
          "text-anchor": "middle",
          "font-size": "6.8",
          "font-weight": "600",
          fill: "var(--tp-ink)",
        }, "FeMoCo N₂ · 60Hz Grid · ML-KEM");
        const ossSubLabel = createSvgNode("text", {
          x: "509",
          y: "115",
          "text-anchor": "middle",
          "font-size": "6.3",
          fill: "var(--tp-prussian)",
        }, "OSS: Stim · PyPSA · Lean 4");
        qWefGroup.appendChild(blochSphere);
        qWefGroup.appendChild(blochEquatorialEllipse);
        qWefGroup.appendChild(blochVectorLine);
        qWefGroup.appendChild(blochKetLabel);
        qWefGroup.appendChild(wefRibbonPath);
        qWefGroup.appendChild(wefHubBox);
        qWefGroup.appendChild(wefTitle);
        qWefGroup.appendChild(quantumWefReadout);
        qWefGroup.appendChild(ossSubLabel);
        artPossibleGroup.appendChild(qWefGroup);

        liveGroup.appendChild(artPossibleGroup);

        // A plate that plots quantities keeps only what it plots: always-on decoration over it reads as data.
        // The lenses a reader switches on (loupe, attractor, quantum) still work.
        if (isPlainChart) {
          [harmonicPath, vectorGroup, particleGroup, beaconGroup, hudGroup, choreoGroup].forEach((node) => {
            node.setAttribute("visibility", "hidden");
          });
          const box = svg.viewBox.baseVal;
          svg.appendChild(createSvgNode("text", {
            class: "tp-svg-model-label",
            x: String(box.x + box.width - 26),
            y: String(box.y + box.height - 3),
            "text-anchor": "end",
            "font-size": "7.5",
            "font-weight": "700",
            fill: "var(--tp-verdigris)",
          }, "MODEL DIAGRAM"));
        }
        svg.appendChild(liveGroup);
      }
    }

    let currentStageIdx = 0;

    // Record initial slider defaults for Reset
    const initialValues = sliders.map((s) => parseFloat(s.value) || 0);

    function getNormalizedSliders() {
      const s0 = sliders[0];
      const s1 = sliders[1];
      let aNorm = 0.55;
      let bNorm = 0.50;
      if (s0) {
        const min0 = parseFloat(s0.min) || 0;
        const max0 = parseFloat(s0.max) || 100;
        aNorm = Math.max(0.0, Math.min(1.0, ((parseFloat(s0.value) || min0) - min0) / Math.max(1e-6, max0 - min0)));
      }
      if (s1) {
        const min1 = parseFloat(s1.min) || 0;
        const max1 = parseFloat(s1.max) || 100;
        bNorm = Math.max(0.0, Math.min(1.0, ((parseFloat(s1.value) || min1) - min1) / Math.max(1e-6, max1 - min1)));
      }
      return { aNorm, bNorm };
    }

    function syncSvgToControls() {
      if (!svg) return;
      const { aNorm, bNorm } = getNormalizedSliders();

      // Update CSS flow duration based on primary drive
      const flowDuration = (2.4 - aNorm * 1.45).toFixed(2) + "s";
      svg.style.setProperty("--tp-flow-duration", flowDuration);

      // Morph primary schematic curves slightly on single-panel folios so every diagram responds to sliders
      primaryDynamicCurves.forEach((curveEl, cIdx) => {
        const dy = ((aNorm - 0.5) * (cIdx % 2 === 0 ? -14 : 11) + (bNorm - 0.5) * 8).toFixed(1);
        const sy = (1 + (aNorm - 0.5) * 0.08 * (cIdx === 0 ? 1 : -1)).toFixed(3);
        curveEl.setAttribute("transform", `translate(0, ${dy}) scale(1, ${sy})`);
        curveEl.style.transformOrigin = "340px 135px";
      });

      // Update harmonic wave path & stage beacon position
      if (harmonicPath) {
        const amp = Math.round(10 + aNorm * 24);
        const midY = Math.round(168 - bNorm * 20);
        if (isTwoPanelCf) {
          harmonicPath.setAttribute(
            "d",
            `M 385 ${midY} Q 449 ${midY - amp} 512 ${midY} T 640 ${midY}`
          );
        } else {
          harmonicPath.setAttribute(
            "d",
            `M 60 ${midY} Q 198 ${midY - amp} 340 ${midY} T 620 ${midY}`
          );
        }
      }

      if (beaconGroup) {
        const baseX = stageXPositions[currentStageIdx] || stageXPositions[0];
        const offsetX = Math.round((aNorm - 0.5) * (isTwoPanelCf ? 24 : 44));
        const targetY = Math.round(142 - aNorm * 54 + (bNorm - 0.5) * 24);
        beaconGroup.setAttribute("transform", `translate(${baseX + offsetX}, ${targetY})`);
      }

      // Update Scale-Reactive Force Vector Arrows based on slider state
      svg.querySelectorAll(".tp-vector-arrow").forEach((arrowG, vIdx) => {
        const len = 14 + aNorm * 18 + (vIdx % 2 === 0 ? bNorm * 6 : -bNorm * 4);
        const angle = -0.35 - bNorm * 0.55 + vIdx * 0.12;
        const x2 = (Math.cos(angle) * len).toFixed(1);
        const y2 = (Math.sin(angle) * len).toFixed(1);
        const hx1 = (Math.cos(angle - 0.32) * (len - 5.5)).toFixed(1);
        const hy1 = (Math.sin(angle - 0.32) * (len - 5.5)).toFixed(1);
        const hx2 = (Math.cos(angle + 0.32) * (len - 5.5)).toFixed(1);
        const hy2 = (Math.sin(angle + 0.32) * (len - 5.5)).toFixed(1);
        const shaft = arrowG.querySelector(".tp-vector-shaft");
        const head = arrowG.querySelector(".tp-vector-head");
        if (shaft) {
          shaft.setAttribute("x2", x2);
          shaft.setAttribute("y2", y2);
        }
        if (head) {
          head.setAttribute("points", `${x2},${y2} ${hx1},${hy1} ${hx2},${hy2}`);
        }
      });

      // Update Lagrangian Particle Stream coordinates & radii
      const ampP = 10 + aNorm * 24;
      const midYP = 168 - bNorm * 20;
      svg.querySelectorAll(".tp-svg-particle").forEach((pEl, pIdx) => {
        const t = ((pIdx / 8) + aNorm * 0.65 + bNorm * 0.35) % 1.0;
        const px = streamXMin + t * streamXSpan;
        const py = midYP - Math.sin(t * Math.PI * 2.0) * ampP * 0.68;
        pEl.setAttribute("cx", px.toFixed(1));
        pEl.setAttribute("cy", py.toFixed(1));
        pEl.setAttribute("r", (2.0 + (pIdx % 2) * 0.9 + aNorm * 1.2).toFixed(1));
      });

      if (telemetryText) {
        telemetryText.textContent = `LIVE DRIVE ${(aNorm * 100).toFixed(0)}% · BIAS ${(bNorm * 100).toFixed(0)}%`;
      }

      // Layer 5 Live Mathematical & Physical Geometry Synthesis
      if (quantumPacketPath) {
        const pts = [];
        const kWave = 2.5 + aNorm * 4.5;
        const envSigma = 110 + bNorm * 85;
        for (let i = 0; i <= 28; i++) {
          const u = i / 28;
          const x = 68 + u * 540;
          const dx = x - (240 + aNorm * 180);
          const env = Math.exp(-(dx * dx) / (2 * envSigma * envSigma));
          const y = 126 - env * 36 * Math.cos(u * Math.PI * kWave * 2.0 + bNorm * Math.PI);
          pts.push(`${i === 0 ? "M" : "L"} ${x.toFixed(1)} ${y.toFixed(1)}`);
        }
        quantumPacketPath.setAttribute("d", pts.join(" "));
      }

      if (phaseNeedleLine) {
        const theta = (aNorm * 2.0 + bNorm) * Math.PI * 2.0;
        phaseNeedleLine.setAttribute("x2", (Math.cos(theta) * 12).toFixed(1));
        phaseNeedleLine.setAttribute("y2", (Math.sin(theta) * 12).toFixed(1));
      }

      if (michellArchPath) {
        const archPeakY = Math.round(78 - aNorm * 42);
        michellArchPath.setAttribute("d", `M 85 168 Q 340 ${archPeakY} 595 168`);
        michellArchPath.setAttribute("stroke-width", (1.4 + aNorm * 2.2).toFixed(2));
      }

      svg.querySelectorAll(".tp-svg-karman-vortex").forEach((vEl, kIdx) => {
        const baseX = 180 + kIdx * 96 + (aNorm - 0.5) * 34;
        const baseY = (kIdx % 2 === 0 ? 108 : 142) + (bNorm - 0.5) * (kIdx % 2 === 0 ? -14 : 14);
        const rad = 6.5 + kIdx * 1.4 + aNorm * 4.0;
        vEl.setAttribute("cx", baseX.toFixed(1));
        vEl.setAttribute("cy", baseY.toFixed(1));
        vEl.setAttribute("r", rad.toFixed(1));
      });

      svg.querySelectorAll(".tp-svg-caustic-ray").forEach((rayEl, rIdx) => {
        const srcX = 95 + aNorm * 85;
        const dstX = 185 + rIdx * 76 + (bNorm - 0.5) * 48;
        rayEl.setAttribute("x1", srcX.toFixed(1));
        rayEl.setAttribute("x2", dstX.toFixed(1));
      });

      if (cremonaPolygon) {
        const sA = 10 + aNorm * 7;
        const sB = 9 + bNorm * 7;
        cremonaPolygon.setAttribute(
          "points",
          `0,${(-sA).toFixed(1)} ${sB.toFixed(1)},-3 ${(sA * 0.68).toFixed(1)},${sB.toFixed(1)} ${(-sA * 0.68).toFixed(1)},${sB.toFixed(1)} ${(-sB).toFixed(1)},-3`
        );
      }

      if (attractorPath) {
        const aPts = [];
        const freqX = 1 + Math.round(aNorm * 2);
        const freqY = 2 + Math.round(bNorm * 2);
        const delta = (aNorm + bNorm) * Math.PI;
        const cxA = isTwoPanelCf ? 512 : 340;
        const cyA = 108;
        for (let j = 0; j <= 40; j++) {
          const tA = (j / 40) * Math.PI * 2.0;
          const ax = cxA + Math.sin(freqX * tA + delta) * (68 + aNorm * 36);
          const ay = cyA + Math.sin(freqY * tA) * (34 + bNorm * 22);
          aPts.push(`${j === 0 ? "M" : "L"} ${ax.toFixed(1)} ${ay.toFixed(1)}`);
          if (j === 12 && attractorOrb) {
            attractorOrb.setAttribute("cx", ax.toFixed(1));
            attractorOrb.setAttribute("cy", ay.toFixed(1));
          }
        }
        attractorPath.setAttribute("d", aPts.join(" "));
      }

      if (loupeReadout) {
        loupeReadout.textContent = knockoutActive
          ? "1:5 KNOCKOUT FRACTURE"
          : `1:5 LOUPE · ${(aNorm * 100).toFixed(0)}% / ${(bNorm * 100).toFixed(0)}%`;
      }

      if (blochVectorLine && blochEquatorialEllipse && wefRibbonPath) {
        const thetaBloch = (aNorm * 1.65 + 0.15) * Math.PI;
        const phiBloch = bNorm * Math.PI * 2.0;
        const bx = 162 + Math.sin(thetaBloch) * Math.cos(phiBloch) * 28;
        const by = 96 - Math.cos(thetaBloch) * 28;
        blochVectorLine.setAttribute("x2", bx.toFixed(1));
        blochVectorLine.setAttribute("y2", by.toFixed(1));
        blochEquatorialEllipse.setAttribute("ry", (6 + bNorm * 10).toFixed(1));
        const ctrlY1 = (54 + (aNorm - 0.5) * 46).toFixed(1);
        const ctrlY2 = (138 - (bNorm - 0.5) * 46).toFixed(1);
        wefRibbonPath.setAttribute("d", `M 194 96 C 268 ${ctrlY1} 362 ${ctrlY2} 446 96`);
      }

      if (quantumWefReadout) {
        const pL = (Math.pow(0.45, 2 + Math.round(aNorm * 5)) * 100).toFixed(3);
        quantumWefReadout.textContent = `QEC ε_L=${pL}% → WEF Grid/N₂`;
      }

      // Auto-detect extremal p = 2 knockout on M.01 or explicit knockout button
      const s0Val = sliders[0] ? parseFloat(sliders[0].value) : 5;
      const isAutoP2Knockout = folioId === "M.01" && s0Val <= 2.01;
      // Math plates show no generic knockout state: it was not tied to any folio's mathematics.
      const effectiveKnockout = !isMathPlate && (knockoutActive || isAutoP2Knockout);
      plate.classList.toggle("is-svg-knockout-active", effectiveKnockout);
      if (qedVerdictLabel) {
        if (effectiveKnockout) {
          qedVerdictLabel.textContent = folioCat === "M" ? "FRACTURED (p=2)" : "BOUNDARY FRACTURE";
          qedVerdictLabel.setAttribute("fill", "var(--tp-minium)");
        } else {
          qedVerdictLabel.textContent =
            folioCat === "M"
              ? "MODEL DIAGRAM"
              : folioCat === "P"
              ? "MODEL DIAGRAM"
              : folioCat === "E"
              ? "MODEL DIAGRAM"
              : "ΣF = 0 (MODEL)";
          qedVerdictLabel.setAttribute("fill", "var(--tp-verdigris)");
        }
      }
    }

    // Continuous Lagrangian Particle Advection Loop (pauses when offscreen or reduced-motion)
    if (!reducedMotion && svg) {
      let particleRaf = null;
      let isVisible = true;
      let phaseOffset = 0;

      const stepParticles = () => {
        if (!isVisible) {
          particleRaf = null;
          return;
        }
        const { aNorm, bNorm } = getNormalizedSliders();
        phaseOffset = (phaseOffset + 0.0035 * (0.6 + aNorm * 1.4)) % 1.0;
        const ampP = 10 + aNorm * 24;
        const midYP = 168 - bNorm * 20;
        svg.querySelectorAll(".tp-svg-particle").forEach((pEl, pIdx) => {
          const t = ((pIdx / 8) + phaseOffset) % 1.0;
          const px = streamXMin + t * streamXSpan;
          const py = midYP - Math.sin(t * Math.PI * 2.0) * ampP * 0.68;
          pEl.setAttribute("cx", px.toFixed(1));
          pEl.setAttribute("cy", py.toFixed(1));
        });
        particleRaf = requestAnimationFrame(stepParticles);
      };

      if ("IntersectionObserver" in window) {
        const io = new IntersectionObserver((entries) => {
          entries.forEach((entry) => {
            isVisible = entry.isIntersecting;
            if (isVisible && !particleRaf) {
              particleRaf = requestAnimationFrame(stepParticles);
            }
          });
        }, { threshold: 0.05 });
        io.observe(svg);
      } else {
        particleRaf = requestAnimationFrame(stepParticles);
      }
    }

    sliders.forEach((s) => {
      s.addEventListener("input", syncSvgToControls);
    });
    syncSvgToControls();

    // 2. Bind Stepper Buttons to animate SVG Beacon + Tween Sliders to Stage Presets
    const stagePresets =
      folioId === "E.02"
        ? [
            [23 / 95, 0.3 / 7.5],
            [23 / 95, 1.9 / 7.5],
            [23 / 95, 3.5 / 7.5],
            [10 / 95, 1.9 / 7.5],
          ]
        : folioId === "E.03"
          ? [
              [80 / 320, 2.3 / 2.3],
              [80 / 320, 0.45 / 2.3],
              [80 / 320, 0.45 / 2.3],
              [170 / 320, 0.45 / 2.3],
            ]
          : folioId === "A.17"
            ? [
                [0.0, 10.0 / 45.0],
                [0.0, 22.5 / 45.0],
                [6.0 / 20.0, 10.0 / 45.0],
                [16.0 / 20.0, 20.0 / 45.0],
              ]
            : folioId === "A.18"
              ? [
                  [4.0 / 20.0, 35.0 / 55.0],
                  [4.0 / 20.0, 20.0 / 55.0],
                  [16.0 / 20.0, 35.0 / 55.0],
                  [0.0, 35.0 / 55.0],
                ]
              : [
                [0.24, 0.28],
                [0.52, 0.45],
                [0.78, 0.62],
                [0.92, 0.35],
              ];

    stepBtns.forEach((btn, idx) => {
      btn.addEventListener("click", () => {
        currentStageIdx = idx % 4;
        if (beaconLabel) {
          beaconLabel.textContent = `STAGE ${currentStageIdx + 1} LOCUS`;
        }
        const preset = stagePresets[currentStageIdx];
        if (sliders[0] && preset) {
          const min0 = parseFloat(sliders[0].min) || 0;
          const max0 = parseFloat(sliders[0].max) || 100;
          tweenRangeSlider(sliders[0], min0 + preset[0] * (max0 - min0), 340);
        }
        if (sliders[1] && preset) {
          const min1 = parseFloat(sliders[1].min) || 0;
          const max1 = parseFloat(sliders[1].max) || 100;
          tweenRangeSlider(sliders[1], min1 + preset[1] * (max1 - min1), 340);
        }
        if (!reducedMotion && svg && svg.animate) {
          svg.animate(
            [{ transform: "scale(0.992)" }, { transform: "scale(1)" }],
            { duration: 240, easing: "cubic-bezier(0.22, 1, 0.36, 1)" }
          );
        }
      });
    });

    // 3. Inject Interactive Auto-Sweep & Reset Controls into the Stepper Bar
    if (stepper && sliders.length > 0 && !stepper.querySelector("[data-auto-sweep]")) {
      let sweepId = null;
      let sweepStart = 0;

      const sweepBtn = document.createElement("button");
      sweepBtn.type = "button";
      sweepBtn.className = "tp-step-btn tp-sweep-btn";
      sweepBtn.setAttribute("data-auto-sweep", "true");
      sweepBtn.setAttribute("aria-pressed", "false");
      sweepBtn.textContent = "▶ Auto-Sweep";

      const stopSweep = () => {
        if (sweepId) {
          cancelAnimationFrame(sweepId);
          sweepId = null;
        }
        sweepBtn.setAttribute("aria-pressed", "false");
        sweepBtn.textContent = "▶ Auto-Sweep";
      };

      const runSweep = (now) => {
        if (!sweepId) return;
        const elapsed = (now - sweepStart) * 0.001;
        sliders.forEach((s, i) => {
          const min = parseFloat(s.min) || 0;
          const max = parseFloat(s.max) || 100;
          const step = parseFloat(s.step) || 0.01;
          const phase = i === 0 ? elapsed * 1.15 : elapsed * 0.78 + 1.1;
          const norm = 0.5 + 0.42 * Math.sin(phase);
          let val = min + norm * (max - min);
          if (step >= 1) val = Math.round(val / step) * step;
          s.value = String(val);
          s.dispatchEvent(new Event("input", { bubbles: true }));
        });
        sweepId = requestAnimationFrame(runSweep);
      };

      sweepBtn.addEventListener("click", () => {
        if (sweepId) {
          stopSweep();
        } else {
          sweepStart = performance.now();
          sweepBtn.setAttribute("aria-pressed", "true");
          sweepBtn.textContent = "⏸ Pause Sweep";
          sweepId = requestAnimationFrame(runSweep);
        }
      });

      // Stop auto-sweep immediately if the user grabs a slider manually
      sliders.forEach((s) => {
        s.addEventListener("pointerdown", () => {
          if (sweepId) stopSweep();
        });
      });

      const resetBtn = document.createElement("button");
      resetBtn.type = "button";
      resetBtn.className = "tp-step-btn tp-reset-btn";
      resetBtn.setAttribute("data-reset-controls", "true");
      resetBtn.textContent = "↺ Reset";
      resetBtn.addEventListener("click", () => {
        if (sweepId) stopSweep();
        sliders.forEach((s, i) => {
          tweenRangeSlider(s, initialValues[i], 280);
        });
      });

      const loupeBtn = document.createElement("button");
      loupeBtn.type = "button";
      loupeBtn.className = "tp-step-btn tp-lens-btn";
      loupeBtn.setAttribute("data-svg-lens", "loupe");
      loupeBtn.setAttribute("aria-pressed", "false");
      loupeBtn.textContent = "🔍 1:5 Loupe";
      loupeBtn.addEventListener("click", () => {
        const active = plate.classList.toggle("is-svg-loupe-active");
        loupeBtn.setAttribute("aria-pressed", active ? "true" : "false");
      });

      const attractorBtn = document.createElement("button");
      attractorBtn.type = "button";
      attractorBtn.className = "tp-step-btn tp-lens-btn";
      attractorBtn.setAttribute("data-svg-lens", "attractor");
      attractorBtn.setAttribute("aria-pressed", "false");
      attractorBtn.textContent = "∞ Attractor";
      attractorBtn.addEventListener("click", () => {
        const active = plate.classList.toggle("is-svg-attractor-active");
        attractorBtn.setAttribute("aria-pressed", active ? "true" : "false");
      });

      const knockoutBtn = document.createElement("button");
      knockoutBtn.type = "button";
      knockoutBtn.className = "tp-step-btn tp-knockout-btn";
      knockoutBtn.setAttribute("data-svg-knockout", "true");
      knockoutBtn.setAttribute("aria-pressed", "false");
      knockoutBtn.textContent = "⚡ Counterfactual";
      knockoutBtn.addEventListener("click", () => {
        knockoutActive = !knockoutActive;
        knockoutBtn.setAttribute("aria-pressed", knockoutActive ? "true" : "false");
        if (folioId === "M.01" && sliders[0]) {
          tweenRangeSlider(sliders[0], knockoutActive ? 2 : 5, 280);
        } else {
          syncSvgToControls();
        }
      });

      const qWefBtn = document.createElement("button");
      qWefBtn.type = "button";
      qWefBtn.className = "tp-step-btn tp-lens-btn";
      qWefBtn.setAttribute("data-svg-lens", "quantum-wef");
      qWefBtn.setAttribute("aria-pressed", "false");
      qWefBtn.textContent = "⚛ Quantum · WEF";
      qWefBtn.addEventListener("click", () => {
        const active = plate.classList.toggle("is-svg-quantum-wef-active");
        qWefBtn.setAttribute("aria-pressed", active ? "true" : "false");
      });

      stepper.appendChild(sweepBtn);
      stepper.appendChild(loupeBtn);
      stepper.appendChild(attractorBtn);
      // The generic Quantum (QEC epsilon_L) lens and Counterfactual knockout are left off math plates:
      // their values are not computed from any math folio's mathematics.
      if (!isMathPlate) {
        stepper.appendChild(qWefBtn);
        // On a plain chart the knockout would only relabel hidden decoration, so it is left off.
        if (!isPlainChart) stepper.appendChild(knockoutBtn);
      }
      stepper.appendChild(resetBtn);
    }
  });
}

export function initPlateSolvers(scope = document) {
  initFullscreenControls(scope);
  initScrubbableTokens(scope);

  // 1. Bidirectional Equation-to-Diagram Highlighting
  scope.querySelectorAll("[data-eq-target]").forEach((chip) => {
    if (chip.dataset.bound === "true") return;
    chip.dataset.bound = "true";
    const targetId = chip.getAttribute("data-eq-target");
    const setHighlight = (active) => {
      chip.setAttribute("data-active", active ? "true" : "false");
      if (!targetId) return;
      const el = document.getElementById(targetId);
      if (el) {
        el.classList.toggle("tp-svg-highlighted", active);
      }
    };
    chip.addEventListener("mouseenter", () => setHighlight(true));
    chip.addEventListener("mouseleave", () => setHighlight(false));
    chip.addEventListener("focus", () => setHighlight(true));
    chip.addEventListener("blur", () => setHighlight(false));
    chip.addEventListener("click", () => {
      if (targetId) ensureDeepLabOpen(document.getElementById(targetId));
      setHighlight(true);
    });
  });

  // 2. Ciechanowski 4-Stage Stepper Buttons
  scope.querySelectorAll(".tp-step-btn[data-step-desc]").forEach((btn) => {
    if (btn.dataset.bound === "true") return;
    btn.dataset.bound = "true";
    btn.addEventListener("click", () => {
      const group = btn.closest(".tp-stepper");
      if (group) {
        group.querySelectorAll(".tp-step-btn[data-step-desc]").forEach((b) => {
          b.setAttribute("aria-pressed", "false");
        });
      }
      btn.setAttribute("aria-pressed", "true");
      const targetOutId = btn.getAttribute("data-step-target");
      const desc = btn.getAttribute("data-step-desc");
      if (targetOutId && desc) {
        const outEl = document.getElementById(targetOutId);
        if (outEl) outEl.textContent = desc;
      }
    });
  });

  const getActiveSlug = () =>
    scope.querySelector("[data-folio-slug]")?.getAttribute("data-folio-slug") ||
    document.querySelector("[data-folio-slug]")?.getAttribute("data-folio-slug") ||
    "";

  const syncSvgStageTelemetry = (slug, badgeText) => {
    if (!badgeText) return;
    const headerBadge =
      scope.querySelector(".tp-plate-live-badge[data-svg-live-telemetry]") ||
      document.querySelector(".tp-plate-live-badge[data-svg-live-telemetry]");
    if (headerBadge) {
      headerBadge.textContent = `[LIVE ${slug.toUpperCase()}] ${badgeText}`;
      return;
    }
  };
  scope.querySelectorAll('input[type="range"]').forEach((inp) => {
    if (inp.dataset.svgTelemetryBound === "true") return;
    inp.dataset.svgTelemetryBound = "true";
    inp.addEventListener("input", () => {
      const slug = getActiveSlug();
      const r0 = scope.querySelector(".tp-readout-strip .tp-readout-v")?.textContent || inp.value;
      if (slug) syncSvgStageTelemetry(slug, r0);
    });
  });

  // 3. Architecture Tectonic Solvers (Folios A.01-A.06)
  const archSpanInput = document.getElementById("tp-arch-rise");
  const archLoadInput = document.getElementById("tp-arch-load");
  if (archSpanInput && archLoadInput && archSpanInput.dataset.bound !== "true") {
    archSpanInput.dataset.bound = "true";
    const updateArch = () => {
      const slug = getActiveSlug() || "a01";
      const v0 = parseFloat(archSpanInput.value) || 4.5;
      const v1 = parseFloat(archLoadInput.value) || 0.032;

      const riseLabel = document.getElementById("tp-arch-rise-val");
      const loadLabel = document.getElementById("tp-arch-load-val");
      const inlineRise = document.getElementById("tp-inline-rise");
      const thrustOut = document.getElementById("tp-readout-thrust");
      const kernOut = document.getElementById("tp-readout-kern");
      const outR2 = document.getElementById("tp-readout-arch-r2");
      const statusBox = document.getElementById("tp-readout-arch-box");
      const statusOut = document.getElementById("tp-readout-arch-status");
      const archPath = document.getElementById("tp-svg-thrust-line");

      if (slug === "a02") {
        const doc = scope?.ownerDocument || document;
        const isEs = ((doc?.documentElement?.getAttribute?.("lang") || "").toLowerCase()).startsWith("es");
        const rawLam = Number.parseFloat(archSpanInput.value);
        const rawVlap = Number.parseFloat(archLoadInput.value);
        const lam = Number.isFinite(rawLam) ? Math.min(0.45, Math.max(0.15, rawLam)) : 0.25;
        const vlap = Number.isFinite(rawVlap) ? Math.min(32.0, Math.max(0.0, rawVlap)) : 18.4;
        const lamStr = lam.toFixed(2);
        const vlapStr = vlap.toFixed(1);
        if (riseLabel) riseLabel.textContent = `λ = ${lamStr}`;
        if (loadLabel) loadLabel.textContent = `${vlapStr} kN`;
        if (inlineRise) {
          inlineRise.textContent = `λ = ${lamStr}`;
          if (inlineRise.getAttribute("role") === "slider") {
            inlineRise.setAttribute("aria-valuenow", lamStr);
            inlineRise.setAttribute(
              "aria-valuetext",
              isEs
                ? `Relación de enganche recíproco λ = ${lamStr}`
                : `Reciprocal engagement ratio λ = ${lamStr}`
            );
          }
        }
        const mlap = vlap * (1.493 * lam) * (1.0 - lam);
        const util = (vlap / 18.4) * ((lam * (1.0 - lam)) / 0.1875) * 0.64;
        const utilRoundedStr = util.toFixed(3);
        const within = Number(utilRoundedStr) <= 1.0;
        const sf = 3.74 * (0.64 / Math.max(0.1, util));
        const r0Txt = `${vlapStr} kN`;
        const r1Txt = `${mlap.toFixed(2)} kN·m`;
        const r2Txt = isEs
          ? `${utilRoundedStr} ${within ? "≤ 1.000 (ilustrativo)" : "> 1.000 (ilustrativo)"}`
          : `${utilRoundedStr} ${within ? "≤ 1.000 (illustrative)" : "> 1.000 (illustrative)"}`;
        const r3Txt = within
          ? (isEs ? `SF = ${sf.toFixed(2)} (ilustrativo)` : `SF = ${sf.toFixed(2)} (illustrative)`)
          : (isEs ? "SUSTITUTO > 1.000 (MODELO ILUSTRATIVO)" : "SURROGATE > 1.000 (ILLUSTRATIVE MODEL)");
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", within ? "false" : "true");

        const byId = (id) => scope?.querySelector?.("#" + id) || doc?.getElementById?.(id) || null;
        const lapShift = Math.round(((lam - 0.25) / 0.20) * 16.0);
        const xLeft = 80 + lapShift;
        const xRight = 170 - lapShift;
        const yTop = 50 + lapShift;
        const yBot = 135 - lapShift;
        const barTop = byId("tp-a02-bar-top");
        const barRight = byId("tp-a02-bar-right");
        const barBottom = byId("tp-a02-bar-bottom");
        const barLeft = byId("tp-a02-bar-left");
        const lap1 = byId("tp-a02-lap-1");
        const lap2 = byId("tp-a02-lap-2");
        const lap3 = byId("tp-a02-lap-3");
        const lap4 = byId("tp-a02-lap-4");
        if (barTop) { barTop.setAttribute("y1", String(yTop)); barTop.setAttribute("y2", String(yTop)); }
        if (barBottom) { barBottom.setAttribute("y1", String(yBot)); barBottom.setAttribute("y2", String(yBot)); }
        if (barRight) { barRight.setAttribute("x1", String(xRight)); barRight.setAttribute("x2", String(xRight)); }
        if (barLeft) { barLeft.setAttribute("x1", String(xLeft)); barLeft.setAttribute("x2", String(xLeft)); }
        if (lap1) { lap1.setAttribute("cx", String(xRight)); lap1.setAttribute("cy", String(yTop)); }
        if (lap2) { lap2.setAttribute("cx", String(xRight)); lap2.setAttribute("cy", String(yBot)); }
        if (lap3) { lap3.setAttribute("cx", String(xLeft)); lap3.setAttribute("cy", String(yBot)); }
        if (lap4) { lap4.setAttribute("cx", String(xLeft)); lap4.setAttribute("cy", String(yTop)); }

        const momBar = byId("tp-a02-moment-bar");
        const momLbl = byId("tp-a02-moment-lbl");
        const pinLbl = byId("tp-a02-pinwheel-lbl");
        const barH = Math.max(8, Math.min(108, Math.round((mlap / 11.82) * 104.0)));
        if (momBar) {
          momBar.setAttribute("y", String(167 - barH));
          momBar.setAttribute("height", String(barH));
          momBar.setAttribute("fill", within ? "var(--tp-prussian)" : "var(--tp-minium)");
        }
        if (momLbl) {
          momLbl.setAttribute("y", String(Math.min(150, 160 - barH)));
          momLbl.textContent = `M_lap: ${r1Txt}`;
        }
        if (pinLbl) {
          pinLbl.textContent = isEs
            ? `Molinete de 4 vigas (λ = ${lamStr} · V_lap = ${vlapStr} kN)`
            : `4-Beam Pinwheel (λ = ${lamStr} · V_lap = ${vlapStr} kN)`;
        }
        syncSvgStageTelemetry("a02", `M_lap: ${r1Txt}`);
        return;
      }
      if (slug === "a03") {
        const doc = scope?.ownerDocument || document;
        const isEs = ((doc?.documentElement?.getAttribute?.("lang") || "").toLowerCase()).startsWith("es");
        const rawH = Number.parseFloat(archSpanInput.value);
        const rawDt = Number.parseFloat(archLoadInput.value);
        const H = Number.isFinite(rawH) ? Math.max(0.0, rawH) : 9.0;
        const dT = Number.isFinite(rawDt) ? Math.max(0.0, rawDt) : 11.2;
        const hStr = H.toFixed(1);
        if (riseLabel) riseLabel.textContent = `${hStr} m`;
        if (loadLabel) loadLabel.textContent = `${dT.toFixed(1)} K`;
        if (inlineRise) {
          inlineRise.textContent = `H = ${hStr} m`;
          inlineRise.setAttribute("aria-valuenow", hStr);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs ? `Altura de cavidad de doble piel H = ${hStr} m` : `Double-Skin Cavity Stack Height H = ${hStr} m`
          );
        }
        const rho0 = 1.2;
        const g = 9.81;
        const tExt = 303.0;
        const zetaTot = 9.3;
        const areaM = 0.047;
        const dp = rho0 * g * H * (dT / tExt);
        const vel = dp > 0 ? Math.sqrt((2.0 * dp) / (zetaTot * rho0)) : 0.0;
        const flow = Math.round(areaM * vel * 3600.0);
        const vRef = Math.sqrt((2.0 * g * 9.0 * 11.2) / (zetaTot * tExt));
        const ach = (24.21 * (vel / vRef)).toFixed(2);
        if (thrustOut) thrustOut.textContent = `${dp.toFixed(2)} Pa`;
        if (kernOut) kernOut.textContent = `${vel.toFixed(2)} m/s (${flow} m³/h·m)`;
        if (outR2) {
          outR2.textContent = isEs
            ? "0.11 (supuesto; método EN ISO 52022-3)"
            : "0.11 (assumed; EN ISO 52022-3 method)";
        }
        if (statusOut) {
          statusOut.textContent = isEs
            ? `${ach} ACH · 285 EML (ilustrativo)`
            : `${ach} ACH · 285 EML (illustrative)`;
        }
        if (thrustOut) syncSvgStageTelemetry("a03", thrustOut.textContent);
        return;
      }
      if (slug === "a04") {
        const doc = scope?.ownerDocument || document;
        const isEs = ((doc?.documentElement?.getAttribute?.("lang") || "").toLowerCase()).startsWith("es");
        const a = v0;
        const c = v1;
        const aStr = a.toFixed(2);
        const cStr = c.toFixed(2);
        if (riseLabel) riseLabel.textContent = `${aStr} m`;
        if (loadLabel) loadLabel.textContent = `${cStr} m`;
        if (inlineRise) {
          inlineRise.textContent = `a = ${aStr} m`;
          inlineRise.setAttribute("aria-valuenow", aStr);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs
              ? `Brazo interior de la gerberette a = ${aStr} m`
              : `Gerberette cantilever arm a = ${aStr} m`
          );
        }
        const vpReaction = 4800.0;
        const aMm = Math.round(a * 1000.0);
        const cMm = Math.round(c * 1000.0);
        const exactMm = aMm > 0 && cMm > 0 && Math.abs(a * 1000.0 - aMm) < 1e-9 && Math.abs(c * 1000.0 - cMm) < 1e-9;
        const tieTension = exactMm ? (vpReaction * aMm) / cMm : (vpReaction * a) / c;
        const sf = 3.12 * (1280.0 / Math.max(100.0, tieTension));
        const withinSf = sf >= 1.5;
        const tieStr = tieTension.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
        const sfStr = sf.toFixed(2);
        const r0Txt = isEs
          ? "Unos 48 m (texto fijo de referencia)"
          : "About 48 m (fixed reference text)";
        const r1Txt = isEs
          ? `${tieStr} kN (SF = ${sfStr}, ilustrativo)`
          : `${tieStr} kN (SF = ${sfStr}, illustrative)`;
        const r2Txt = isEs
          ? "τ_pod = 15 años / τ_frame = 100 años (texto fijo)"
          : "τ_pod = 15 yr / τ_frame = 100 yr (fixed text)";
        const r3Txt = withinSf
          ? (isEs
              ? "m = 0 (modelo de crujía de 8 nudos) · SF ≥ 1.50 (ilustrativo)"
              : "m = 0 (8-joint bay model) · SF ≥ 1.50 (illustrative)")
          : (isEs
              ? "SF < 1.50 (sustituto ilustrativo; m = 0 en crujía de 8 nudos)"
              : "SF < 1.50 (illustrative tie surrogate; m = 0 in 8-joint bay)");
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", withinSf ? "false" : "true");

        const a04Truss1 = doc.getElementById("tp-a04-truss-1");
        const a04Truss2 = doc.getElementById("tp-a04-truss-2");
        const a04Label = doc.getElementById("tp-a04-svg-label");
        if (a04Truss1) {
          const camberY1 = Math.round(86 - (a - 1.6) * 8.0);
          const camberY2 = Math.round(134 - (a - 1.6) * 8.0);
          a04Truss1.setAttribute("d", `M 175 82 Q 340 ${camberY1} 505 82`);
          if (a04Truss2) a04Truss2.setAttribute("d", `M 175 130 Q 340 ${camberY2} 505 130`);
        }
        if (a04Label) {
          const tieIntStr = Math.round(tieTension).toLocaleString("en-US");
          a04Label.textContent = isEs
            ? `Modelo de exoesqueleto · T_tie = ${tieIntStr} kN (V_p supuesto = 4,800 kN)`
            : `Exoskeleton model · T_tie = ${tieIntStr} kN (assumed V_p = 4,800 kN)`;
        }
        syncSvgStageTelemetry("a04", r1Txt);
        return;
      }
      if (slug === "a05") {
        // Folio A.05 Eyring decay (assumed V = 2400 m³, S = 1075 m²) + illustrative linear T_60 surrogates for STI and C_50.
        const rawAlpha = parseFloat(archSpanInput.value);
        const rawP = parseFloat(archLoadInput.value);
        const alpha =
          Number.isFinite(rawAlpha) && rawAlpha > 0.0 && rawAlpha < 1.0
            ? Math.min(0.72, Math.max(0.12, rawAlpha))
            : 0.44;
        const pQrd =
          Number.isFinite(rawP) && rawP >= 5.0 && rawP <= 23.0
            ? 5 + 2 * Math.floor((rawP - 5.0) / 2.0 + 0.5)
            : 13;
        const docLang = (document.documentElement?.getAttribute("lang") || "en").toLowerCase();
        const isEs = docLang.startsWith("es");
        const alphaStr = alpha.toFixed(2);
        if (riseLabel) riseLabel.textContent = `α_bar = ${alphaStr}`;
        if (loadLabel) loadLabel.textContent = `p = ${pQrd}`;
        if (inlineRise) {
          inlineRise.textContent = `α_bar = ${alphaStr}`;
          inlineRise.setAttribute("aria-valuenow", alphaStr);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs
              ? `Coeficiente medio de absorción igual a ${alphaStr}`
              : `Mean acoustic absorption coefficient equals ${alphaStr}`
          );
        }
        const t60 = (0.161 * 2400.0) / (-1075.0 * Math.log(1.0 - alpha));
        const sti = Math.min(0.88, Math.max(0.42, 0.74 - 0.22 * (t60 - 0.62)));
        const c50Val = 4.8 - 6.5 * (t60 - 0.62);
        const t60Str = t60.toFixed(2);
        const stiStr = sti.toFixed(2);
        const rawC50 = c50Val.toFixed(1);
        const c50Str = Number(rawC50) === 0 ? "0.0" : rawC50;
        const meetsSti = Number(stiStr) >= 0.68;
        const r0Txt = isEs
          ? `${t60Str} s (vs 1.85 s sin tratar, ilustrativo)`
          : `${t60Str} s (vs 1.85 s illustrative untreated)`;
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) {
          kernOut.textContent = isEs
            ? `${stiStr} (${meetsSti ? "meta del folio ≥ 0.68" : "bajo meta del folio 0.68"})`
            : `${stiStr} (${meetsSti ? "folio target ≥ 0.68" : "below folio target 0.68"})`;
        }
        if (outR2) outR2.textContent = `${Number(c50Str) >= 0 ? "+" : ""}${c50Str} dB`;
        if (statusOut) {
          statusOut.textContent = isEs
            ? "TEXTO FIJO · ESTIMACIONES ILUSTRATIVAS DEL MODELO (NO MEDIDAS)"
            : "FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)";
        }
        if (statusBox) statusBox.setAttribute("data-alert", meetsSti ? "false" : "true");
        const eyringCurve = document.getElementById("tp-svg-stage-1");
        const eyringLbl = document.getElementById("tp-a05-eyring-label");
        if (eyringCurve) {
          const tRef0 = (0.161 * 2400.0) / (-1075.0 * Math.log(1.0 - 0.44));
          let dx;
          if (t60 <= tRef0) {
            dx = 305.0 * (t60 / tRef0);
          } else if (t60 <= 1.85) {
            dx = 305.0 + 195.0 * ((t60 - tRef0) / (1.85 - tRef0));
          } else {
            dx = 500.0 + 56.0 * Math.min(1.0, (t60 - 1.85) / (2.82 - 1.85));
          }
          const xEnd = 60 + Math.min(556, Math.max(90, Math.floor(dx + 0.5)));
          eyringCurve.setAttribute("d", `M 60 36 L ${xEnd} 182`);
        }
        if (eyringLbl) {
          eyringLbl.textContent = isEs
            ? `Eyring: ${t60Str} s · STI ${stiStr} (ilustr.)`
            : `Eyring: ${t60Str} s · STI ${stiStr} (illus.)`;
        }
        syncSvgStageTelemetry("a05", r0Txt);
        return;
      }
      if (slug === "a06") {
        const rawTau = parseFloat(archSpanInput.value);
        const rawH = parseFloat(archLoadInput.value);
        const tau = Number.isFinite(rawTau) && rawTau > 0 ? rawTau : 3.2;
        const hUv = Number.isFinite(rawH) && rawH >= 0 ? rawH : 45.0;
        if (riseLabel) riseLabel.textContent = `${tau.toFixed(1)} d`;
        if (loadLabel) loadLabel.textContent = `${hUv.toFixed(0)} mJ/cm²`;
        if (inlineRise) inlineRise.textContent = `τ = ${tau.toFixed(1)} d`;
        const cOut = 3.0 + (140.0 - 3.0) * Math.exp(-1.12 * tau);
        const rem = ((140.0 - cOut) / 140.0) * 100.0;
        const logRed = 5.4 * (hUv / 45.0);
        const remStr = rem.toFixed(1);
        const logRedStr = logRed.toFixed(2);
        const meetsTargets = Number(remStr) >= 85.0 && Number(logRedStr) >= 4.0;
        if (thrustOut) thrustOut.textContent = `${remStr}% (140 → ${cOut.toFixed(1)} mg/L)`;
        if (kernOut) kernOut.textContent = `${logRedStr}-Log (${hUv.toFixed(0)} mJ/cm²)`;
        if (outR2) outR2.textContent = `60.0 °C · v = 0.65 m/s (fixed text)`;
        if (statusOut) {
          statusOut.textContent = meetsTargets
            ? "AT OR ABOVE ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)"
            : "BELOW ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)";
        }
        if (statusBox) statusBox.setAttribute("data-alert", meetsTargets ? "false" : "true");
        return;
      }
      if (slug === "a07") {
        // Folio A.07 Kubelka-Munk infinite-thickness reflectance R_inf = 1 / (1 + x + sqrt(x^2 + 2x))
        // + collapsed 1-parameter diffuse radiosity multiplier 1 / (1 - R_inf * 0.61) + direct cot(theta_sun).
        const rawTheta = parseFloat(archSpanInput.value);
        const rawKs = parseFloat(archLoadInput.value);
        const thetaSun =
          Number.isFinite(rawTheta) && rawTheta > 0.0
            ? Math.min(75.0, Math.max(15.0, rawTheta))
            : 42.0;
        const ks =
          Number.isFinite(rawKs) && rawKs > 0.0
            ? Math.min(2.5, Math.max(0.05, rawKs))
            : 0.48;
        const docLang = (document.documentElement?.getAttribute("lang") || "en").toLowerCase();
        const isEs = docLang.startsWith("es");
        const thetaStr = thetaSun.toFixed(1);
        const ksStr = ks.toFixed(2);
        const thetaRad = (thetaSun * Math.PI) / 180.0;
        const cotTheta = Math.cos(thetaRad) / Math.sin(thetaRad);
        const cotStr = cotTheta.toFixed(2);
        const rInf = 1.0 / (1.0 + ks + Math.sqrt(ks * ks + 2.0 * ks));
        const bGainPct = (1.0 / (1.0 - rInf * 0.61) - 1.0) * 100.0;
        const rInfStr = rInf.toFixed(3);
        const gainStr = bGainPct.toFixed(1);

        if (riseLabel) riseLabel.textContent = `${thetaStr}°`;
        if (loadLabel) loadLabel.textContent = `K/S = ${ksStr}`;
        if (inlineRise) {
          inlineRise.textContent = isEs
            ? `Elevación Solar Incidente = ${thetaStr}°`
            : `Incident Solar Elevation = ${thetaStr}°`;
          inlineRise.setAttribute("aria-valuenow", thetaStr);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs
              ? `Elevación solar incidente igual a ${thetaStr} grados`
              : `Incident solar elevation equals ${thetaStr} degrees`
          );
        }

        const r0Txt = isEs
          ? `${rInfStr} (con K/S = ${ksStr}, modelo)`
          : `${rInfStr} (at K/S = ${ksStr}, model)`;
        const r1Txt = isEs
          ? `+${gainStr}% (F_12 = 0.61 supuesto, modelo)`
          : `+${gainStr}% (assumed F_12 = 0.61, model)`;
        const r2Txt = isEs
          ? `cot ${thetaStr}° = ${cotStr} (615 · 465 nm fijos)`
          : `cot ${thetaStr}° = ${cotStr} (615 · 465 nm fixed)`;
        const r3Txt = isEs
          ? "MODELO LAMBERTIANO · NO ES ESPECIFICACIÓN (TEXTO FIJO)"
          : "LAMBERTIAN MODEL · NOT A DESIGN SPEC (FIXED TEXT)";

        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", "false");

        const sunShaft = document.getElementById("tp-a07-sun-shaft");
        const wallLbl = document.getElementById("tp-a07-wall-label");
        const kmCurve = document.getElementById("tp-a07-km-curve");
        if (sunShaft) {
          const dx = Math.floor(63.0 * cotTheta + 0.5);
          const xBotL = Math.min(342, Math.max(165, 185 + dx));
          const xBotR = Math.min(392, Math.max(215, 235 + dx));
          sunShaft.setAttribute("points", `185,24 235,24 ${xBotR},142 ${xBotL},142`);
        }
        if (wallLbl) {
          wallLbl.textContent = isEs
            ? `θ_sun = ${thetaStr}° · R_∞ = ${rInfStr} · Rebote +${gainStr}% (modelo)`
            : `θ_sun = ${thetaStr}° · R_∞ = ${rInfStr} · Gain +${gainStr}% (model)`;
        }
        if (kmCurve) {
          const stations = [
            [435, 4.0],
            [488, 3.2],
            [540, 1.8],
            [592, 1.0],
            [645, 0.75],
          ];
          const knots = stations.map(([xPx, multK]) => {
            const xEff = ks * multK;
            const rSt = 1.0 / (1.0 + xEff + Math.sqrt(xEff * xEff + 2.0 * xEff));
            const yPx = (170.0 - 128.0 * rSt).toFixed(1);
            return `${xPx} ${yPx}`;
          });
          kmCurve.setAttribute("d", `M ${knots.join(" L ")}`);
        }
        syncSvgStageTelemetry("a07", r0Txt);
        return;
      }
      if (slug === "a08") {
        // Folio A.08 simplified noon balance: P_sun = (1 − R_sol) * 1000, P_sky = 116.4 * (ε_LWIR / 0.95),
        // P_net = P_sky − P_sun, ΔT_sub = −P_net / 13.9 (assumed I_sol = 1000 W/m², h_comb = 13.9 W/(m²·K)).
        const rawR = parseFloat(archSpanInput.value);
        const rawEps = parseFloat(archLoadInput.value);
        const rSol = Number.isFinite(rawR) && rawR > 0 ? Math.min(0.99, Math.max(0.85, rawR)) : 0.97;
        const epsLwir = Number.isFinite(rawEps) && rawEps > 0 ? Math.min(0.99, Math.max(0.65, rawEps)) : 0.95;
        const rMilli = Math.round(rSol * 1000);
        const rDisp = rMilli % 10 === 0 ? rSol.toFixed(2) : rSol.toFixed(3);
        if (riseLabel) riseLabel.textContent = `R = ${rDisp}`;
        if (loadLabel) loadLabel.textContent = `ε = ${epsLwir.toFixed(2)}`;
        if (inlineRise) inlineRise.textContent = `R = ${rDisp}`;
        const pSun = (1.0 - rSol) * 1000.0;
        const pSky = 116.4 * (epsLwir / 0.95);
        const pNet = pSky - pSun;
        const pNetRounded = Number(pNet.toFixed(1));
        const deltaT = -pNet / 13.9;
        const dTRounded = Number(deltaT.toFixed(1));
        const pNetStr =
          pNetRounded > 0
            ? `+${pNetRounded.toFixed(1)}`
            : pNetRounded < 0
              ? `−${Math.abs(pNetRounded).toFixed(1)}`
              : "0.0";
        const dTStr =
          dTRounded < 0
            ? `−${Math.abs(dTRounded).toFixed(1)} °C Below Ambient (Model)`
            : dTRounded > 0
              ? `+${dTRounded.toFixed(1)} °C Above Ambient (Model)`
              : "0.0 °C At Ambient (Model)";
        const isCooling = pNetRounded > 0;
        if (thrustOut) thrustOut.textContent = `${pSun.toFixed(1)} W/m² (R_sol = ${(rSol * 100.0).toFixed(1)}%)`;
        if (kernOut) kernOut.textContent = `${pNetStr} W/m² (Noon Sun, Model)`;
        if (outR2) outR2.textContent = dTStr;
        if (statusOut) {
          statusOut.textContent = isCooling
            ? "NET COOLING IN MODEL (P_net > 0)"
            : "NET SOLAR HEATING IN MODEL (P_net ≤ 0)";
        }
        if (statusBox) statusBox.setAttribute("data-alert", isCooling ? "false" : "true");
        const rSolarTxt = document.getElementById("tp-a08-rsolar-text");
        const pNetTxt = document.getElementById("tp-a08-pnet-text");
        const emCurve = document.getElementById("tp-a08-emissivity-curve");
        if (rSolarTxt) {
          rSolarTxt.textContent = `Reflectance R_solar = ${(rSol * 100.0).toFixed(1)}% (Abs = ${((1.0 - rSol) * 100.0).toFixed(1)}%)`;
        }
        if (pNetTxt) {
          pNetTxt.textContent = `ε_LWIR = ${(epsLwir * 100.0).toFixed(1)}% · Model P_net = ${pNetStr} W/m²`;
        }
        if (emCurve) {
          const plateauY = (180.0 - epsLwir * (136.0 / 0.95)).toFixed(1);
          emCurve.setAttribute("d", `M 75 174 L 295 174 L 355 ${plateauY} L 585 ${plateauY} L 625 168`);
        }
        return;
      }
      if (slug === "a09") {
        // Folio A.09 Timoshenko hygroscopic wood bilayer slider heuristic (baseline 1.42 m⁻¹, 240 mm cap, [12%, 92%] vent).
        const doc = scope?.ownerDocument || document;
        const isEs = ((doc?.documentElement?.getAttribute?.("lang") || "").toLowerCase()).startsWith("es");
        const rawDmc = Number.parseFloat(archSpanInput.value);
        const rawH = Number.parseFloat(archLoadInput.value);
        const dMc = Number.isFinite(rawDmc) ? Math.min(12.0, Math.max(1.0, rawDmc)) : 6.0;
        const hMm = Number.isFinite(rawH) ? Math.min(14.0, Math.max(3.0, rawH)) : 6.0;
        const dMcStr = dMc.toFixed(1);
        const hStr = hMm.toFixed(1);
        if (riseLabel) riseLabel.textContent = `${dMcStr}%`;
        if (loadLabel) loadLabel.textContent = `${hStr} mm`;
        if (inlineRise) {
          inlineRise.textContent = `ΔMC = +${dMcStr}%`;
          inlineRise.setAttribute("aria-valuenow", dMcStr);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs
              ? `Cambio en el contenido de humedad de la madera igual a +${dMcStr} por ciento`
              : `Wood moisture content shift equals +${dMcStr} percent`
          );
        }
        const kappa = 1.42 * (dMc / 6.0) * (6.0 / hMm);
        const radiusM = 1.0 / Math.max(0.1, kappa);
        const tipMm = Math.min(240.0, 0.5 * kappa * 0.425 * 0.425 * 1000.0);
        const ventPct = Math.min(92.0, Math.max(12.0, 64.5 * (kappa / 1.42)));
        const highStroke = kappa >= 0.45;
        const kappaStr = kappa.toFixed(2);
        const radStr = radiusM.toFixed(2);
        const tipStr = tipMm.toFixed(1);
        const ventStr = ventPct.toFixed(1);
        const r0Txt = `${kappaStr} m⁻¹ (R = ${radStr} m)`;
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) {
          kernOut.textContent = isEs
            ? `${tipStr} mm (con L = 425 mm)`
            : `${tipStr} mm (at L = 425 mm)`;
        }
        if (outR2) {
          outR2.textContent = isEs
            ? `${ventStr}% área libre (ilustrativo)`
            : `${ventStr}% Free Area (Illustrative)`;
        }
        if (statusOut) {
          statusOut.textContent = highStroke
            ? isEs
              ? "ACTUACIÓN SIN MOTORES (MODELO)"
              : "ACTUATION WITHOUT MOTORS (MODEL)"
            : isEs
              ? "CARRERA HIGROSCÓPICA BAJA (MODELO)"
              : "LOW HYGROSCOPIC STROKE (MODEL)";
        }
        if (statusBox) statusBox.setAttribute("data-alert", highStroke ? "false" : "true");

        const byId = (id) => scope?.querySelector?.("#" + id) || doc?.getElementById?.(id) || null;
        const activePly = byId("tp-a09-active-ply");
        const passivePly = byId("tp-a09-passive-ply");
        const curvTxt = byId("tp-a09-svg-curv-text");
        const opDot = byId("tp-a09-op-dot");
        const ventTxt = byId("tp-a09-vent-text");
        const uTip = Math.min(1.0, Math.max(0.0, tipMm / 240.0));
        const innerCtrlY = Math.floor(142.0 - 13.0 * uTip + 0.5);
        const innerTipX = Math.floor(295.0 - 28.0 * uTip + 0.5);
        const innerTipY = Math.floor(142.0 - 110.0 * uTip + 0.5);
        if (passivePly) passivePly.setAttribute("d", `M 65 142 Q 185 ${innerCtrlY} ${innerTipX} ${innerTipY}`);
        if (activePly) activePly.setAttribute("d", `M 65 148 Q 188 ${innerCtrlY + 6} ${innerTipX + 4} ${innerTipY + 5}`);
        if (opDot) {
          const kNorm = Math.min(1.0, Math.max(0.0, kappa / 2.84));
          opDot.setAttribute("cx", (380.0 + 245.0 * kNorm).toFixed(1));
          opDot.setAttribute("cy", (172.0 - 116.0 * kNorm).toFixed(1));
          opDot.setAttribute("fill", highStroke ? "var(--tp-minium)" : "var(--tp-sienna)");
        }
        if (curvTxt) {
          curvTxt.textContent = isEs
            ? `Modelo: κ = ${kappaStr} m⁻¹ · δ_tip = ${tipStr} mm`
            : `Model: κ = ${kappaStr} m⁻¹ · δ_tip = ${tipStr} mm`;
        }
        if (ventTxt) {
          ventTxt.textContent = isEs
            ? `Vent.: ${ventStr}% (ilustr.) · No es método de diseño`
            : `Vent: ${ventStr}% (illus.) · Not a Design Method`;
        }
        syncSvgStageTelemetry(
          "a09",
          isEs
            ? `Curvatura bicapa: ${r0Txt}`
            : `Bilayer curvature: ${r0Txt}`
        );
        return;
      }
      if (slug === "a10") {
        // Folio A.10 model: tan(γ_2/2) = cos α tan(γ_1/2) with γ_1 = θ (the slider), cos φ = sin α cos(γ_2/2), ν_xy = −tan² φ,
        // (the unit-cell width is 2b sin α cos(γ_2/2), so the smaller fold γ_2 belongs in cos φ, not θ),
        // and illustrative SHGC = 0.60 * (1 − 0.845 cos θ) (assumed SHGC_glass = 0.60, η_shade = 0.845).
        const rawTheta = parseFloat(archSpanInput.value);
        const rawAlpha = parseFloat(archLoadInput.value);
        const thetaDeg = Number.isFinite(rawTheta) && rawTheta > 0 ? rawTheta : 36.0;
        const alphaDeg = Number.isFinite(rawAlpha) && rawAlpha > 0 ? rawAlpha : 64.0;
        if (riseLabel) riseLabel.textContent = `${thetaDeg.toFixed(1)}°`;
        if (loadLabel) loadLabel.textContent = `${alphaDeg.toFixed(1)}°`;
        if (inlineRise) inlineRise.textContent = `Origami Deployment Fold Angle = ${thetaDeg.toFixed(1)}°`;
        const alphaRad = (alphaDeg * Math.PI) / 180.0;
        const thetaRad = (thetaDeg * Math.PI) / 180.0;
        const gamma2Rad = 2.0 * Math.atan(Math.cos(alphaRad) * Math.tan(thetaRad / 2.0));
        const gamma2 = (gamma2Rad * 180.0) / Math.PI;
        const cosPhi = Math.min(0.9999, Math.sin(alphaRad) * Math.cos(gamma2Rad / 2.0));
        const tanPhi = Math.sqrt(Math.max(0.0, 1.0 - cosPhi * cosPhi)) / cosPhi;
        const nuXy = -(tanPhi * tanPhi);
        const shgc = 0.60 * (1.0 - 0.845 * Math.cos(thetaRad));
        const redPct = 84.5 * Math.cos(thetaRad);
        const nuStr = nuXy.toFixed(2).replace("-", "−");
        const shgcStr = shgc.toFixed(2);
        const redStr = redPct.toFixed(1);
        if (thrustOut) thrustOut.textContent = `${nuStr} (Model, −tan² φ)`;
        if (kernOut) kernOut.textContent = `${shgcStr} (Model, −${redStr}% vs Bare Glazing)`;
        if (outR2) outR2.textContent = `${gamma2.toFixed(1)}° (Model, γ_1 = θ)`;
        if (statusOut) statusOut.textContent = "1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)";
        if (statusBox) statusBox.setAttribute("data-alert", "false");
        const cellTxt = document.getElementById("tp-a10-svg-cell-text");
        const shgcTxt = document.getElementById("tp-a10-shgc-text");
        const curveEl = document.getElementById("tp-a10-poisson-curve");
        const opDot = document.getElementById("tp-a10-op-dot");
        if (cellTxt) cellTxt.textContent = `ν_xy = −tan² φ ≈ ${nuStr} (Model) · SHGC = ${shgcStr} (Model)`;
        if (shgcTxt) shgcTxt.textContent = `Model Solar Heat Gain vs Bare Glazing: −${redStr}%`;
        if (curveEl) {
          const knots = [];
          for (let thKnot = 10; thKnot <= 80; thKnot += 10) {
            const g2K = 2.0 * Math.atan(Math.cos(alphaRad) * Math.tan((thKnot * Math.PI) / 360.0));
            const cpK = Math.min(0.9999, Math.sin(alphaRad) * Math.cos(g2K / 2.0));
            const tpK = Math.sqrt(Math.max(0.0, 1.0 - cpK * cpK)) / cpK;
            const nuK = tpK * tpK;
            const kx = 380.0 + ((thKnot - 10.0) / 70.0) * 245.0;
            const ky = 62.0 + Math.min(1.0, nuK / 1.80) * 116.0;
            knots.push(`${kx.toFixed(1)} ${ky.toFixed(1)}`);
          }
          curveEl.setAttribute("d", `M ${knots.join(" L ")}`);
        }
        if (opDot) {
          const tNorm = Math.max(0.0, Math.min(1.0, (thetaDeg - 10.0) / 70.0));
          const dotX = 380.0 + tNorm * 245.0;
          const dotY = 62.0 + Math.min(1.0, Math.abs(nuXy) / 1.80) * 116.0;
          opDot.setAttribute("cx", dotX.toFixed(1));
          opDot.setAttribute("cy", dotY.toFixed(1));
        }
        return;
      }
      if (slug === "a11") {
        // Folio A.11: 3D 4-rib crown reciprocal pyramid (L=10 m, P_0=100 kN) + 2D parabolic Airy membrane (w_0=10 kN/m^2) + fixed roof-only 8-13 um sky-cooling arithmetic.
        const doc = scope?.ownerDocument || document;
        const isEs = ((doc?.documentElement?.getAttribute?.("lang") || "").toLowerCase()).startsWith("es");
        const rawZeta = Number.parseFloat(archSpanInput.value);
        const rawRise = Number.parseFloat(archLoadInput.value);
        const zeta = Number.isFinite(rawZeta)
          ? Math.min(2.0, Math.max(0.5, Math.round(rawZeta * 20.0) / 20.0))
          : 1.15;
        const riseRatio = Number.isFinite(rawRise)
          ? Math.min(0.30, Math.max(0.08, Math.round(rawRise * 100.0) / 100.0))
          : 0.16;
        archSpanInput.value = zeta.toFixed(2);
        archLoadInput.value = riseRatio.toFixed(2);

        const pLoadKn = zeta * 100.0;
        const hRibKn = pLoadKn / (8.0 * riseRatio);
        const vRibKn = 0.25 * pLoadKn;
        const nRibKn = Math.sqrt(hRibKn * hRibKn + vRibKn * vRibKn);

        const hProjKnM = (zeta * 10.0 * 10.0) / (16.0 * riseRatio);
        const detHPhi = hProjKnM * hProjKnM;

        const qNet = 134.0 - (1.0 - 0.96) * 890.0;
        const deltaT = -qNet / 13.9;

        const zetaTxt = zeta.toFixed(2);
        const riseTxt = riseRatio.toFixed(2);
        const hProjTxt = hProjKnM.toFixed(2);
        const detTxt = detHPhi.toFixed(1);
        const nRibTxt = nRibKn.toFixed(1);
        const hRibTxt = hRibKn.toFixed(1);
        const qNetTxt = qNet.toFixed(1);
        const dtAbsTxt = Math.abs(deltaT).toFixed(2);

        const r0Txt = `−${hProjTxt} kN/m · det(H_Φ) = +${detTxt} (kN/m)²`;
        const r1Txt = isEs
          ? `Nervio N = ${nRibTxt} kN · Empuje H = ${hRibTxt} kN (Γ ⊥ Γ*)`
          : `Rib N = ${nRibTxt} kN · Thrust H = ${hRibTxt} kN (Γ ⊥ Γ*)`;
        const r2Txt = isEs
          ? `${qNetTxt} W/m² a T_a · ΔT_eq ≈ −${dtAbsTxt} °C (Cálculo Fijo Azotea)`
          : `${qNetTxt} W/m² at T_a · ΔT_eq ≈ −${dtAbsTxt} °C (Fixed Roof Calc)`;
        const r3Txt = isEs
          ? "MODELO EXPLICATIVO · NO ES MÉTODO DE DISEÑO"
          : "EXPLANATORY MODEL · NOT A DESIGN METHOD";

        if (riseLabel) riseLabel.textContent = `ζ = ${zetaTxt}`;
        if (loadLabel) loadLabel.textContent = `f/L = ${riseTxt}`;
        if (inlineRise) {
          inlineRise.textContent = `ζ = ${zetaTxt}`;
          inlineRise.setAttribute("aria-valuenow", zetaTxt);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs
              ? `Escala del poliedro de fuerzas recíprocas igual a ${zetaTxt}`
              : `Reciprocal force polyhedron scale equals ${zetaTxt}`
          );
        }
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", "false");

        const byId = (id) => scope?.querySelector?.("#" + id) || doc?.getElementById?.(id) || null;
        const formTitle = byId("tp-a11-form-title");
        const dualTitle = byId("tp-a11-dual-title");
        const footerTxt = byId("tp-a11-footer-text");
        const vaultCurve = byId("tp-a11-vault-curve");
        const innerCurve = byId("tp-a11-inner-curve");
        const load1 = byId("tp-a11-load-1");
        const load2 = byId("tp-a11-load-2");
        const load3 = byId("tp-a11-load-3");
        const airySvgTxt = byId("tp-a11-airy-text");
        const dualSvgTxt = byId("tp-a11-dual-text");
        const dualGroup = byId("tp-a11-dual-group");
        const ctrlY = 124.0 - ((riseRatio - 0.08) / 0.22) * 96.0;
        const quadYAt = (t) => (1.0 - t) * (1.0 - t) * 162.0 + 2.0 * (1.0 - t) * t * ctrlY + t * t * 162.0;
        if (vaultCurve) {
          vaultCurve.setAttribute("d", `M 52 162 Q 195 ${ctrlY.toFixed(1)} 338 162`);
        }
        if (innerCurve) {
          const innerCtrlY = 132.0 - ((riseRatio - 0.08) / 0.22) * 78.0;
          innerCurve.setAttribute("d", `M 86 142 Q 195 ${innerCtrlY.toFixed(1)} 304 142`);
        }
        const sideY2 = quadYAt((110.0 - 52.0) / 286.0).toFixed(1);
        const crownY2 = quadYAt(0.5).toFixed(1);
        if (load1) load1.setAttribute("y2", sideY2);
        if (load2) load2.setAttribute("y2", crownY2);
        if (load3) load3.setAttribute("y2", sideY2);
        if (dualGroup) {
          const sc = 0.72 + ((zeta - 0.5) / 1.5) * 0.44;
          dualGroup.setAttribute("transform", `translate(508, 108) scale(${sc.toFixed(2)})`);
        }
        if (formTitle) {
          formTitle.textContent = isEs
            ? "Diagrama de Forma Γ: Bóveda 4 Nervios y Cáscara Airy 2D (L = 10 m)"
            : "Form Diagram Γ: 4-Rib Vault & 2D Airy Shell (L = 10 m)";
        }
        if (dualTitle) {
          dualTitle.textContent = isEs
            ? "Pirámide de Fuerzas Recíprocas 5 Caras Γ* (N_i ∝ A_i*)"
            : "Reciprocal 5-Face Force Pyramid Γ* (N_i ∝ A_i*)";
        }
        if (footerTxt) {
          footerTxt.textContent = isEs
            ? "Modelo Explicativo · Dual Γ ⊥ Γ* · No Es Método de Diseño"
            : "Explanatory Model · Γ ⊥ Γ* Dual · Not a Design Method";
        }
        if (airySvgTxt) {
          airySvgTxt.textContent = isEs
            ? `Airy 2D: H_proj = ${hProjTxt} kN/m · det(H_Φ) = +${detTxt} (kN/m)²`
            : `2D Airy: H_proj = ${hProjTxt} kN/m · det(H_Φ) = +${detTxt} (kN/m)²`;
        }
        if (dualSvgTxt) {
          dualSvgTxt.textContent = isEs
            ? `Celda 3D Γ*: Nervio N = ${nRibTxt} kN · Empuje H = ${hRibTxt} kN`
            : `3D Cell Γ*: Rib N = ${nRibTxt} kN · Thrust H = ${hRibTxt} kN`;
        }
        syncSvgStageTelemetry(
          "a11",
          isEs
            ? `Nervio 3D: ${nRibTxt} kN · Empuje H: ${hRibTxt} kN · Airy: ${hProjTxt} kN/m`
            : `3D Rib: ${nRibTxt} kN · Thrust H: ${hRibTxt} kN · Airy: ${hProjTxt} kN/m`
        );
        return;
      }
      if (slug === "a12") {
        // Folio A.12: 3-strut Snelson tensegrity prism (R=3 m, H=4 m, twist=30 deg) + linear 8-13 um sky-cooling arithmetic.
        const doc = scope?.ownerDocument || document;
        const isEs = ((doc?.documentElement?.getAttribute?.("lang") || "").toLowerCase()).startsWith("es");
        const rawT0 = Number.parseFloat(archSpanInput.value);
        const rawEps = Number.parseFloat(archLoadInput.value);
        const t0Kn = Number.isFinite(rawT0)
          ? Math.min(320.0, Math.max(40.0, Math.round(rawT0 / 5.0) * 5.0))
          : 185.0;
        const eps = Number.isFinite(rawEps)
          ? Math.min(0.99, Math.max(0.70, Math.round(rawEps * 100.0) / 100.0))
          : 0.96;
        archSpanInput.value = t0Kn.toFixed(0);
        archLoadInput.value = eps.toFixed(2);

        const R = 3.0;
        const H = 4.0;
        const sqrt3 = Math.sqrt(3.0);
        const lSaddle = Math.sqrt(H * H + (2.0 - sqrt3) * R * R);
        const lStrut = Math.sqrt(H * H + (2.0 + sqrt3) * R * R);
        const qV = t0Kn / lSaddle;
        const tRing = qV * R;
        const tStrutAbs = qV * lStrut;
        const kMech = ((8.0 * sqrt3 * H * H) / (4.0 * H * H + R * R)) * qV;

        const qNet = eps * 133.75 - 30.0;
        const deltaT = -qNet / 18.9;
        const dtSign = deltaT < 0 ? "−" : "+";
        const dtAbsTxt = Math.abs(deltaT).toFixed(1);
        const stiffTxt = kMech.toFixed(1);
        const strutTxt = tStrutAbs.toFixed(1);
        const ringTxt = tRing.toFixed(1);
        const qNetTxt = qNet.toFixed(1);
        const t0Txt = t0Kn.toFixed(0);
        const epsTxt = eps.toFixed(2);

        const r0Txt = isEs
          ? `+${stiffTxt} kN/m (Prisma 3 Puntales, Libre)`
          : `+${stiffTxt} kN/m (3-Strut Prism, Free-Free)`;
        const r1Txt = isEs
          ? `Puntal −${strutTxt} kN · Aro +${ringTxt} kN (s=1, m=1)`
          : `Strut −${strutTxt} kN · Ring +${ringTxt} kN (s=1, m=1)`;
        const r2Txt = isEs
          ? `${qNetTxt} W/m² a T_a · ΔT ≈ ${dtSign}${dtAbsTxt} °C (Modelo)`
          : `${qNetTxt} W/m² at T_a · ΔT ≈ ${dtSign}${dtAbsTxt} °C (Model)`;
        const r3Txt = isEs
          ? "MODELO EXPLICATIVO · NO ES MÉTODO DE DISEÑO"
          : "EXPLANATORY MODEL · NOT A DESIGN METHOD";

        if (riseLabel) riseLabel.textContent = `${t0Txt} kN`;
        if (loadLabel) loadLabel.textContent = `ε = ${epsTxt}`;
        if (inlineRise) {
          inlineRise.textContent = `t_0 = ${t0Txt} kN`;
          inlineRise.setAttribute("aria-valuenow", t0Txt);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs
              ? `Pretensado de cable diagonal igual a ${t0Txt} kilonewtons`
              : `Saddle cable prestress equals ${t0Txt} kilonewtons`
          );
        }
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", "false");

        const byId = (id) => scope?.querySelector?.("#" + id) || doc?.getElementById?.(id) || null;
        const stiffSvgTxt = byId("tp-a12-stiff-text");
        const coolSvgTxt = byId("tp-a12-cool-text");
        const cableNet = byId("tp-a12-cable-net");
        const irRay = byId("tp-a12-ir-ray");
        if (stiffSvgTxt) {
          stiffSvgTxt.textContent = isEs
            ? `Prisma 3 puntales: uᵀK_Gu = +${stiffTxt} kN/m · Puntal −${strutTxt} kN`
            : `3-Strut Prism: uᵀK_Gu = +${stiffTxt} kN/m · Strut −${strutTxt} kN`;
        }
        if (coolSvgTxt) {
          coolSvgTxt.textContent = isEs
            ? `Modelo (ε=${epsTxt}): q_net(T_a) = ${qNetTxt} W/m² · ΔT ≈ ${dtSign}${dtAbsTxt} °C`
            : `Model (ε=${epsTxt}): q_net(T_a) = ${qNetTxt} W/m² · ΔT ≈ ${dtSign}${dtAbsTxt} °C`;
        }
        if (cableNet) {
          const cableW = 1.2 + ((t0Kn - 40.0) / 280.0) * 1.8;
          cableNet.setAttribute("stroke-width", cableW.toFixed(2));
        }
        if (irRay) {
          const rayW = 1.8 + ((eps - 0.70) / 0.29) * 2.0;
          irRay.setAttribute("stroke-width", rayW.toFixed(2));
        }
        syncSvgStageTelemetry(
          "a12",
          isEs
            ? `Rigidez mecanismo: +${stiffTxt} kN/m · Flujo neto: ${qNetTxt} W/m²`
            : `Mechanism stiffness: +${stiffTxt} kN/m · Net flux: ${qNetTxt} W/m²`
        );
        return;
      }
      if (slug === "a13") {
        // Folio A.13 idealized spherical-cap model: R = (L^2 + 4 f^2)/(8 f), Zoelly p_cl, illustrative gamma_kd.
        const rawT = parseFloat(archSpanInput.value);
        const rawE = parseFloat(archLoadInput.value);
        const tMm = Number.isFinite(rawT) ? Math.min(140.0, Math.max(40.0, Math.round(rawT / 5.0) * 5.0)) : 90.0;
        const eGpa = Number.isFinite(rawE) ? Math.min(45.0, Math.max(15.0, Math.round(rawE))) : 30.0;
        archSpanInput.value = tMm.toFixed(1);
        archLoadInput.value = eGpa.toFixed(1);
        const tM = tMm / 1000.0;
        const spanM = 31.6;
        const riseCapM = 4.2;
        const radiusM = (spanM * spanM + 4.0 * riseCapM * riseCapM) / (8.0 * riseCapM);
        const nu = 0.20;
        const qSw = (2400.0 * 9.80665 * tM) / 1000.0;
        const qTot = qSw + 1.20;
        const sigmaMem = ((qTot * radiusM) / (2.0 * tM)) / 1000.0;
        const cFac = 1.0 / Math.sqrt(3.0 * (1.0 - nu * nu));
        const pCl = 2.0 * cFac * (eGpa * 1e6) * (tM / radiusM) * (tM / radiusM);
        const gamma = 0.14 + 0.32 * Math.exp(-0.1 * Math.sqrt(radiusM / tM));
        const pAct = gamma * pCl;
        const lam = pAct / qTot;
        const tTxt = tMm.toFixed(1);
        const eTxt = eGpa.toFixed(1);
        const r0Txt = `${sigmaMem.toFixed(3)} MPa (Crown, Model Service Load)`;
        const r1Txt = `${pCl.toFixed(1)} kN/m² (Idealized Linear Elastic)`;
        const r2Txt = `γ_kd = ${gamma.toFixed(3)} ⇒ p_cr = ${pAct.toFixed(1)} kN/m² (Model)`;
        const r3Txt = `${lam.toFixed(1)} (Model Value · Not a Structural Check)`;
        const docLang = (document.documentElement?.getAttribute("lang") || "en").toLowerCase();
        const isEs = docLang.startsWith("es");
        if (riseLabel) riseLabel.textContent = `${tTxt} mm`;
        if (loadLabel) loadLabel.textContent = `${eTxt} GPa`;
        if (inlineRise) {
          inlineRise.textContent = isEs
            ? `Espesor de la Corona del Cascarón = ${tTxt} mm`
            : `Shell Crown Thickness = ${tTxt} mm`;
          inlineRise.setAttribute("aria-valuenow", tTxt);
          inlineRise.setAttribute(
            "aria-valuetext",
            isEs
              ? `Espesor de la corona del cascarón igual a ${tTxt} milímetros`
              : `Shell crown thickness equals ${tTxt} millimeters`
          );
        }
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", lam >= 3.0 ? "false" : "true");
        syncSvgStageTelemetry("a13", `${r2Txt} · λ_b = ${lam.toFixed(1)}`);

        const shellCurve = document.getElementById("tp-a13-shell-curve");
        if (shellCurve) {
          shellCurve.setAttribute("stroke-width", (2.0 + (tMm / 90.0) * 2.5).toFixed(2));
        }
        const barScalePx = (pKpa) => 116.0 * Math.sqrt(Math.min(1.0, Math.max(0.0, pKpa) / 1050.0));
        const setBarAndLabel = (barId, lblId, pKpa, lblTxt) => {
          const h = barScalePx(pKpa);
          const barY = 168.0 - h;
          const barEl = document.getElementById(barId);
          const lblEl = document.getElementById(lblId);
          if (barEl) {
            barEl.setAttribute("y", barY.toFixed(2));
            barEl.setAttribute("height", h.toFixed(2));
          }
          if (lblEl) {
            lblEl.setAttribute("y", (barY - 6.0).toFixed(2));
            lblEl.textContent = lblTxt;
          }
        };
        setBarAndLabel("tp-a13-pcl-bar", "tp-a13-pcl-lbl", pCl, `${pCl.toFixed(1)} kPa`);
        setBarAndLabel("tp-a13-act-bar", "tp-a13-pact-lbl", pAct, `${pAct.toFixed(1)} kPa`);
        setBarAndLabel("tp-a13-q-bar", "tp-a13-q-lbl", qTot, `${qTot.toFixed(2)} kPa`);
        return;
      }
      if (slug === "a17") {
        // Folio A.17 bending-active elastic timber gridshell (R = 20.0 m, a = 0.50 m, 20 x 20 quadrant, b = 50 mm).
        // Pinned constant A17_MAX_KAPPA_G is checked offline by skills/architecture/a17/verify_a17_elastic_gridshell.py.
        const A17_MAX_KAPPA_G = 0.02500162791446796;
        const fmtA17 = (val, dec) => {
          if (val < 0.0) return "-" + fmtA17(-val, dec);
          const scale = Math.pow(10, dec);
          const scaled = Math.floor(val * scale + 0.5 + 1e-12);
          if (dec === 0) return String(scaled);
          const intPart = Math.floor(scaled / scale);
          const fracPart = String(scaled % scale).padStart(dec, "0");
          return `${intPart}.${fracPart}`;
        };
        const rawK = parseFloat(archSpanInput.value);
        const rawD = parseFloat(archLoadInput.value);
        const kSer = !Number.isNaN(rawK) ? Math.min(20.0, Math.max(0.0, rawK)) : 6.0;
        const dMm = !Number.isNaN(rawD) ? Math.min(75.0, Math.max(30.0, rawD)) : 40.0;
        const rM = 20.0;
        const aSpaceM = 0.50;
        const lEffM = 10.0;
        const bM = 0.050;
        const dM = dMm / 1000.0;
        const sBM = 1.0;
        const eMpa = 11000.0;
        const ePa = 11.0e9;
        const sigmaLimitMpa = 0.65 * 32.0;
        const gKd = 0.25;
        const qServ = 1.60;

        const sigmaCrownMpa = (0.5 * eMpa * dM) / rM;
        const sigmaMaxGeodMpa = 0.5 * eMpa * bM * A17_MAX_KAPPA_G;
        const sigmaMaxBiaxMpa = sigmaCrownMpa + sigmaMaxGeodMpa;
        const formingUtil = sigmaMaxBiaxMpa / sigmaLimitMpa;
        const withinForming = sigmaMaxBiaxMpa <= sigmaLimitMpa;

        const a1M2 = bM * dM;
        const i1M4 = (bM * dM * dM * dM) / 12.0;
        const kSerNM = kSer * 1e6;
        const numSlip = kSerNM * lEffM * lEffM;
        const denSlip = numSlip + Math.PI * Math.PI * ePa * a1M2 * sBM;
        const gamma1 = denSlip > 0.0 ? numSlip / denSlip : 0.0;
        const gammaEff = (2.0 * gamma1) / (1.0 + gamma1);

        const ei0NM2 = 2.0 * ePa * i1M4;
        const eiEffNM2 = 2.0 * ePa * (i1M4 + gammaEff * a1M2 * dM * dM);
        const gainRatio = eiEffNM2 / ei0NM2;

        const bMemNM = (2.0 * ePa * a1M2) / aSpaceM;
        const dEffNM = eiEffNM2 / aSpaceM;
        const pCrClKnM2 = ((4.0 / (rM * rM)) * Math.sqrt(bMemNM * dEffNM)) / 1000.0;
        const pCrActKnM2 = gKd * pCrClKnM2;
        const sfBuckling = pCrActKnM2 / qServ;
        const withinBuckling = sfBuckling >= 3.0;

        const sig2 = fmtA17(sigmaMaxBiaxMpa, 2);
        const limStr = fmtA17(sigmaLimitMpa, 2);
        const sigStr = !withinForming && sig2 === limStr ? fmtA17(sigmaMaxBiaxMpa, 3) : sig2;
        const utilStr = fmtA17(formingUtil, 3);
        const eiEffStr = fmtA17(eiEffNM2 / 1e3, 3);
        const ei0Str = fmtA17(ei0NM2 / 1e3, 3);
        const gainStr = fmtA17(gainRatio, 2);
        const geffStr = fmtA17(gammaEff, 4);
        const sf2 = fmtA17(sfBuckling, 2);
        const sfStr = !withinBuckling && sf2 === "3.00" ? fmtA17(sfBuckling, 3) : sf2;

        const r0Txt = "75.72° (14.28° Shear · Floor 45.0° · Fixed Grid)";
        const r1Txt = `${sigStr} MPa ${withinForming ? "≤" : ">"} ${limStr} MPa (Util ${utilStr}, model)`;
        const r2Txt = `${eiEffStr} kN·m² (${gainStr}× vs. ${ei0Str} Sliding · γ_eff = ${geffStr})`;
        let r3Txt = "";
        if (withinForming && withinBuckling) {
          r3Txt = `SF = ${sfStr} ≥ 3.00 · Within Forming & Buckling Bounds`;
        } else if (!withinForming && withinBuckling) {
          r3Txt = `SF = ${sfStr} ≥ 3.00 · FORMING OVERSTRESS (> ${limStr} MPa)`;
        } else if (withinForming && !withinBuckling) {
          r3Txt = `SF = ${sfStr} < 3.00 · UNLOCKED SLIP BUCKLING DEFICIT`;
        } else {
          r3Txt = `SF = ${sfStr} < 3.00 · FORMING & BUCKLING DEFICIT`;
        }
        const okState = withinForming && withinBuckling;
        if (riseLabel) riseLabel.textContent = `${fmtA17(kSer, 1)} kN/mm`;
        if (loadLabel) loadLabel.textContent = `${fmtA17(dMm, 1)} mm`;
        if (inlineRise) inlineRise.textContent = `Shear-Block Slip Stiffness = ${fmtA17(kSer, 1)} kN/mm`;
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", okState ? "false" : "true");
        syncSvgStageTelemetry("a17", `Peak Mid-Edge Forming Stress: ${r1Txt}`);

        const archOuter = document.getElementById("tp-a17-arch-outer");
        const archInner = document.getElementById("tp-a17-arch-inner");
        const blocksGrp = document.getElementById("tp-a17-blocks");
        const archLbl = document.getElementById("tp-a17-arch-lbl");
        const formBar = document.getElementById("tp-a17-form-bar");
        const stiffBar = document.getElementById("tp-a17-stiff-bar");
        const sfBar = document.getElementById("tp-a17-sf-bar");
        const formLbl = document.getElementById("tp-a17-form-lbl");
        const stiffLbl = document.getElementById("tp-a17-stiff-lbl");
        const sfLbl = document.getElementById("tp-a17-sf-lbl");
        const statusLbl = document.getElementById("tp-a17-status-lbl");

        const gapPx = 8.0 + ((dMm - 30.0) / 45.0) * 14.0;
        const apexOuterY = Math.round(46.0 - gapPx * 0.35);
        const apexInnerY = Math.round(apexOuterY + gapPx);
        if (archOuter) archOuter.setAttribute("d", `M 48 160 Q 196 ${apexOuterY} 344 160`);
        if (archInner) archInner.setAttribute("d", `M 54 166 Q 196 ${apexInnerY} 338 166`);
        if (blocksGrp) {
          blocksGrp.setAttribute("fill-opacity", fmtA17(0.14 + 0.72 * gammaEff, 2));
          blocksGrp.setAttribute("stroke-dasharray", kSer <= 0.01 ? "2,2" : "none");
        }
        if (archLbl) {
          archLbl.textContent = `γ_corner = 75.72° · K_ser = ${fmtA17(kSer, 1)} kN/mm · d = ${fmtA17(dMm, 1)} mm · γ_eff = ${geffStr}`;
        }
        const formH = Math.max(8, Math.min(118, Math.round((sigmaMaxBiaxMpa / 20.80) * 72.0)));
        const stiffH = Math.max(8, Math.min(118, Math.round(Math.min(1.45, (eiEffNM2 / 1e3) / 65.48) * 69.0)));
        const sfH = Math.max(8, Math.min(118, Math.round(Math.min(2.2, sfBuckling / 5.30) * 48.0)));
        if (formBar) { formBar.setAttribute("y", String(176 - formH)); formBar.setAttribute("height", String(formH)); }
        if (stiffBar) { stiffBar.setAttribute("y", String(176 - stiffH)); stiffBar.setAttribute("height", String(stiffH)); }
        if (sfBar) { sfBar.setAttribute("y", String(176 - sfH)); sfBar.setAttribute("height", String(sfH)); }
        if (formLbl) { formLbl.setAttribute("y", String(Math.min(98, 169 - formH))); formLbl.textContent = `${sigStr} MPa`; }
        if (stiffLbl) { stiffLbl.setAttribute("y", String(169 - stiffH)); stiffLbl.textContent = `${fmtA17(eiEffNM2 / 1e3, 1)} kN·m²`; }
        if (sfLbl) { sfLbl.setAttribute("y", String(Math.min(143, 169 - sfH))); sfLbl.textContent = `SF ${sfStr}`; }
        if (statusLbl) {
          statusLbl.textContent = okState
            ? `${gainStr}× Stiffness Gain · Within Forming & Buckling Bounds · Model Only (Not a Design Method)`
            : `${gainStr}× Stiffness Gain · Outside Forming or Buckling Bounds · Model Only (Not a Design Method)`;
          statusLbl.setAttribute("fill", okState ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        return;
      }
      if (slug === "a18") {
        // Folio A.18 36-strip Hottel crossed-string + specular down-bounce + Stefan-Boltzmann street-canyon model.
        // Pinned constant A18_I_BEAM_W_M2 is checked offline by skills/architecture/a18/verify_a18_courtyard_canyon.py.
        const A18_I_BEAM_W_M2 = 880.0;
        const A18_I_DIFF_W_M2 = 110.0;
        const A18_SIGMA = 5.670374419e-8;
        const A18_H_M = 12.0;
        const A18_EPS_LW = 0.92;
        const fmtA18 = (val, dec) => {
          if (val < 0.0) return "-" + fmtA18(-val, dec);
          const scale = Math.pow(10, dec);
          const scaled = Math.floor(val * scale + 0.5 + 1e-12);
          if (dec === 0) return String(scaled);
          const intPart = Math.floor(scaled / scale);
          const fracPart = String(scaled % scale).padStart(dec, "0");
          return `${intPart}.${fracPart}`;
        };
        const solveLinA18 = (mat, rhs) => {
          const n = rhs.length;
          const a = mat.map((row, idx) => [...row, rhs[idx]]);
          for (let col = 0; col < n; col += 1) {
            let piv = col;
            for (let r = col + 1; r < n; r += 1) {
              if (Math.abs(a[r][col]) > Math.abs(a[piv][col])) piv = r;
            }
            if (piv !== col) {
              const tmp = a[col];
              a[col] = a[piv];
              a[piv] = tmp;
            }
            const div = a[col][col];
            for (let c = col; c <= n; c += 1) a[col][c] /= div;
            for (let r = 0; r < n; r += 1) {
              if (r !== col && a[r][col] !== 0.0) {
                const fac = a[r][col];
                for (let c = col; c <= n; c += 1) a[r][c] -= fac * a[col][c];
              }
            }
          }
          return a.map((row) => row[n]);
        };

        const rawW = parseFloat(archSpanInput.value);
        const rawB = parseFloat(archLoadInput.value);
        const wM = !Number.isNaN(rawW) ? Math.min(24.0, Math.max(4.0, rawW)) : 8.0;
        const bDeg = !Number.isNaN(rawB) ? Math.min(80.0, Math.max(25.0, rawB)) : 60.0;

        const m = 12;
        const strips = [];
        const dz = A18_H_M / m;
        for (let k = 0; k < m; k += 1) {
          const zHi = A18_H_M - k * dz;
          const zLo = A18_H_M - (k + 1) * dz;
          strips.push({ face: "L", p1: [0.0, zHi], p2: [0.0, zLo], len: dz, lo: zLo, hi: zHi });
        }
        const dx = wM / m;
        for (let k = 0; k < m; k += 1) {
          const xLo = k * dx;
          const xHi = (k + 1) * dx;
          strips.push({ face: "F", p1: [xLo, 0.0], p2: [xHi, 0.0], len: dx, lo: xLo, hi: xHi });
        }
        for (let k = 0; k < m; k += 1) {
          const zLo = k * dz;
          const zHi = (k + 1) * dz;
          strips.push({ face: "R", p1: [wM, zLo], p2: [wM, zHi], len: dz, lo: zLo, hi: zHi });
        }
        const n = strips.length;
        const vf = Array.from({ length: n }, () => new Array(n).fill(0.0));
        const vfSky = new Array(n).fill(0.0);
        for (let i = 0; i < n; i += 1) {
          const si = strips[i];
          const [p1, p2] = [si.p1, si.p2];
          for (let j = 0; j < n; j += 1) {
            const sj = strips[j];
            if (si.face === sj.face) continue;
            const [q1, q2] = [sj.p1, sj.p2];
            const cr = Math.hypot(p1[0] - q1[0], p1[1] - q1[1]) + Math.hypot(p2[0] - q2[0], p2[1] - q2[1]);
            const un = Math.hypot(p2[0] - q1[0], p2[1] - q1[1]) + Math.hypot(p1[0] - q2[0], p1[1] - q2[1]);
            vf[i][j] = Math.max(0.0, (cr - un) / (2.0 * si.len));
          }
          const crS = Math.hypot(p1[0] - wM, p1[1] - A18_H_M) + Math.hypot(p2[0], p2[1] - A18_H_M);
          const unS = Math.hypot(p2[0] - wM, p2[1] - A18_H_M) + Math.hypot(p1[0], p1[1] - A18_H_M);
          vfSky[i] = Math.max(0.0, (crS - unS) / (2.0 * si.len));
        }

        const beta = (bDeg * Math.PI) / 180.0;
        const sinB = Math.sin(beta);
        const cosB = Math.cos(beta);
        const tanB = Math.tan(beta);
        const cotB = 1.0 / tanB;
        const xSh = A18_H_M * cotB;
        const zSh = Math.max(0.0, A18_H_M - wM * tanB);
        const ovA18 = (a0, a1, b0, b1) => Math.max(0.0, Math.min(a1, b1) - Math.max(a0, b0));

        const evalProf = (wSpec, wDiff, wAbs, wU, fDiff, fAbs, fU, calcNight) => {
          const eCol = new Array(n).fill(0.0);
          for (let i = 0; i < n; i += 1) {
            const s = strips[i];
            if (s.face === "F") eCol[i] += A18_I_BEAM_W_M2 * sinB * (ovA18(s.lo, s.hi, xSh, wM) / s.len);
            else if (s.face === "R") eCol[i] += A18_I_BEAM_W_M2 * cosB * (ovA18(s.lo, s.hi, zSh, A18_H_M) / s.len);
          }
          const specRibbons = [];
          if (wSpec > 0.0 && A18_H_M > zSh) {
            let curFace = "R";
            let cLo = zSh;
            let cHi = A18_H_M;
            let curI = A18_I_BEAM_W_M2 * wSpec;
            const dzDrop = wM * tanB;
            while (curI > 1e-12 && cHi > cLo + 1e-12) {
              specRibbons.push([curFace, cLo, cHi, curI]);
              const fHi = Math.min(cHi, dzDrop);
              if (fHi > cLo) {
                const xLo = curFace === "R" ? wM - fHi * cotB : cLo * cotB;
                const xHi = curFace === "R" ? wM - cLo * cotB : fHi * cotB;
                for (let i = m; i < 2 * m; i += 1) {
                  const o = ovA18(strips[i].lo, strips[i].hi, xLo, xHi);
                  if (o > 0.0) eCol[i] += curI * sinB * (o / strips[i].len);
                }
              }
              const wLoSrc = Math.max(cLo, dzDrop);
              if (cHi > wLoSrc) {
                const opp = curFace === "R" ? "L" : "R";
                const oLo = wLoSrc - dzDrop;
                const oHi = cHi - dzDrop;
                for (let i = 0; i < n; i += 1) {
                  if (strips[i].face === opp) {
                    const o = ovA18(strips[i].lo, strips[i].hi, oLo, oHi);
                    if (o > 0.0) eCol[i] += curI * cosB * (o / strips[i].len);
                  }
                }
                curFace = opp;
                cLo = oLo;
                cHi = oHi;
                curI *= wSpec;
              } else {
                break;
              }
            }
          }

          const matSw = Array.from({ length: n }, () => new Array(n).fill(0.0));
          const rhsSw = new Array(n).fill(0.0);
          for (let i = 0; i < n; i += 1) {
            const isW = strips[i].face !== "F";
            const rD = isW ? wDiff : fDiff;
            const rH = rD + (isW ? wSpec : 0.0);
            rhsSw[i] = rD * eCol[i] + rH * A18_I_DIFF_W_M2 * vfSky[i];
            for (let j = 0; j < n; j += 1) matSw[i][j] = (i === j ? 1.0 : 0.0) - rH * vf[i][j];
          }
          const jSw = solveLinA18(matSw, rhsSw);
          const pIn = wM * (A18_I_BEAM_W_M2 * sinB + A18_I_DIFF_W_M2);
          let pEsc = 0.0;
          const qSwAbs = new Array(n).fill(0.0);
          for (let i = 0; i < n; i += 1) {
            const aExt = strips[i].face !== "F" ? wAbs : fAbs;
            let gD = A18_I_DIFF_W_M2 * vfSky[i];
            for (let j = 0; j < n; j += 1) gD += vf[i][j] * jSw[j];
            qSwAbs[i] = aExt * (eCol[i] + gD);
            pEsc += strips[i].len * vfSky[i] * jSw[i];
          }
          const albedoEff = pEsc / pIn;

          const tAirK = 34.0 + 273.15;
          const tCoreK = 27.0 + 273.15;
          const jSkyDay = 0.78 * A18_SIGMA * Math.pow(tAirK, 4);
          const tK = new Array(n).fill(tAirK + 4.0);
          let jLw = new Array(n).fill(A18_SIGMA * Math.pow(tAirK, 4));
          for (let it = 0; it < 45; it += 1) {
            let maxChg = 0.0;
            const jNext = new Array(n).fill(0.0);
            for (let i = 0; i < n; i += 1) {
              const uSub = strips[i].face !== "F" ? wU : fU;
              let gLw = vfSky[i] * jSkyDay;
              for (let j = 0; j < n; j += 1) gLw += vf[i][j] * jLw[j];
              const ti = tK[i];
              const fv = qSwAbs[i] + A18_EPS_LW * (gLw - A18_SIGMA * Math.pow(ti, 4)) - 10.5 * (ti - tAirK) - uSub * (ti - tCoreK);
              const df = -4.0 * A18_EPS_LW * A18_SIGMA * Math.pow(ti, 3) - 10.5 - uSub;
              const dt = -fv / df;
              const tn = ti + dt;
              tK[i] = tn;
              const ji = A18_EPS_LW * A18_SIGMA * Math.pow(tn, 4) + (1.0 - A18_EPS_LW) * gLw;
              jNext[i] = ji;
              maxChg = Math.max(maxChg, Math.abs(dt), Math.abs(ji - jLw[i]));
            }
            jLw = jNext;
            if (maxChg < 1e-12) break;
          }

          const rPed = 0.14;
          const hPed = 1.70;
          const zPed = 1.10;
          const aTot = 2.0 * Math.PI * rPed * hPed + Math.PI * rPed * rPed;
          const fpBeam = (2.0 * rPed * hPed * cosB + Math.PI * rPed * rPed * sinB) / aTot;
          let tmrtAcc = 0.0;
          for (let q = 0; q < 8; q += 1) {
            const xp = (0.35 + 0.30 * ((q + 0.5) / 8.0)) * wM;
            const subtended = (ax, az, bx, bz) => {
              let da = (Math.atan2(bz - zPed, bx - xp) - Math.atan2(az - zPed, ax - xp)) % (2.0 * Math.PI);
              if (da < 0.0) da += 2.0 * Math.PI;
              if (da > Math.PI) da = 2.0 * Math.PI - da;
              return da / (2.0 * Math.PI);
            };
            const wSky = subtended(wM, A18_H_M, 0.0, A18_H_M);
            let swDiffP = wSky * A18_I_DIFF_W_M2;
            let lwP = wSky * jSkyDay;
            for (let i = 0; i < n; i += 1) {
              const ws = subtended(strips[i].p1[0], strips[i].p1[1], strips[i].p2[0], strips[i].p2[1]);
              swDiffP += ws * jSw[i];
              lwP += ws * jLw[i];
            }
            let swColP = zPed + xp * tanB > A18_H_M ? fpBeam * A18_I_BEAM_W_M2 : 0.0;
            for (const [rFace, rLo, rHi, beamI] of specRibbons) {
              const zHit = rFace === "R" ? zPed + (wM - xp) * tanB : zPed + xp * tanB;
              if (zHit >= rLo && zHit <= rHi) swColP += fpBeam * beamI;
            }
            const sRad = 0.62 * (swColP + swDiffP) + 0.97 * lwP;
            tmrtAcc += Math.pow(sRad / (0.97 * A18_SIGMA), 0.25) - 273.15;
          }
          const tmrtC = tmrtAcc / 8.0;
          let tfDaySum = 0.0;
          for (let i = m; i < 2 * m; i += 1) tfDaySum += tK[i] - 273.15;
          const tFloorDayC = tfDaySum / m;

          let qNight = 0.0;
          if (calcNight) {
            const tAirNK = 23.0 + 273.15;
            const tCoreNK = 29.5 + 273.15;
            const jSkyNight = 0.72 * A18_SIGMA * Math.pow(tAirNK, 4);
            const tnK = new Array(n).fill(0.5 * (tAirNK + tCoreNK));
            let jN = new Array(n).fill(A18_SIGMA * Math.pow(tnK[0], 4));
            for (let it = 0; it < 45; it += 1) {
              let maxChg = 0.0;
              const jNext = new Array(n).fill(0.0);
              for (let i = 0; i < n; i += 1) {
                const uSub = strips[i].face !== "F" ? wU : fU;
                let gN = vfSky[i] * jSkyNight;
                for (let j = 0; j < n; j += 1) gN += vf[i][j] * jN[j];
                const ti = tnK[i];
                const fv = A18_EPS_LW * (gN - A18_SIGMA * Math.pow(ti, 4)) - 5.5 * (ti - tAirNK) - uSub * (ti - tCoreNK);
                const df = -4.0 * A18_EPS_LW * A18_SIGMA * Math.pow(ti, 3) - 5.5 - uSub;
                const dt = -fv / df;
                const tn = ti + dt;
                tnK[i] = tn;
                const ji = A18_EPS_LW * A18_SIGMA * Math.pow(tn, 4) + (1.0 - A18_EPS_LW) * gN;
                jNext[i] = ji;
                maxChg = Math.max(maxChg, Math.abs(dt), Math.abs(ji - jN[i]));
              }
              jN = jNext;
              if (maxChg < 1e-12) break;
            }
            let qSum = 0.0;
            for (let i = m; i < 2 * m; i += 1) {
              let gN = vfSky[i] * jSkyNight;
              for (let j = 0; j < n; j += 1) gN += vf[i][j] * jN[j];
              qSum += strips[i].len * A18_EPS_LW * (A18_SIGMA * Math.pow(tnK[i], 4) - gN);
            }
            qNight = qSum / wM;
          }
          return { tmrtC, tFloorDayC, albedoEff, qNight };
        };

        const court = evalProf(0.0, 0.50, 0.50, 5.5, 0.28, 0.72, 6.5, true);
        const glass = evalProf(0.42, 0.06, 0.30, 1.8, 0.08, 0.92, 3.8, false);

        const aspectHw = A18_H_M / wM;
        const svfFloor = Math.sqrt(1.0 + aspectHw * aspectHw) - aspectHw;
        const shadePct = Math.min(100.0, (xSh / wM) * 100.0);
        const withinDay = court.tmrtC <= 50.00;
        const withinNight = court.qNight >= 30.00;
        const okState = withinDay && withinNight;

        const hwStr = fmtA18(aspectHw, 2);
        const shadeStr = fmtA18(shadePct, 1);
        const svfStr = fmtA18(svfFloor, 4);
        const r0Txt = `H/W = ${hwStr} · ${shadeStr}% Floor Shade · ψ_sky = ${svfStr}`;

        const tmrt2 = fmtA18(court.tmrtC, 2);
        const tmrtStr = !withinDay && tmrt2 === "50.00" ? fmtA18(court.tmrtC, 3) : tmrt2;
        const tfCStr = fmtA18(court.tFloorDayC, 2);
        const albStr = fmtA18(court.albedoEff, 3);
        const r1Txt = `${tmrtStr} °C ${withinDay ? "≤" : ">"} 50.00 °C (Floor ${tfCStr} °C · α_eff = ${albStr}, model)`;

        const diffG = glass.tmrtC - court.tmrtC;
        const tgStr = fmtA18(glass.tmrtC, 2);
        const tfGStr = fmtA18(glass.tFloorDayC, 2);
        const absDiffStr = fmtA18(Math.abs(diffG), 2);
        const r2Txt =
          diffG >= -1e-9
            ? `${tgStr} °C (+${absDiffStr} °C vs. Courtyard · Asphalt ${tfGStr} °C, model)`
            : `${tgStr} °C (−${absDiffStr} °C Unshaded Albedo · Asphalt ${tfGStr} °C, model)`;

        const qn2 = fmtA18(court.qNight, 2);
        const qnStr = !withinNight && qn2 === "30.00" ? fmtA18(court.qNight, 3) : qn2;
        let r3Txt = "";
        if (withinDay && withinNight) {
          r3Txt = `${qnStr} W/m² ≥ 30.00 · Within Day Shade & Night Purge Bounds`;
        } else if (!withinDay && withinNight) {
          r3Txt = `${qnStr} W/m² ≥ 30.00 · DAYTIME RADIANT OVERHEAT (> 50.00 °C)`;
        } else if (withinDay && !withinNight) {
          r3Txt = `${qnStr} W/m² < 30.00 · NOCTURNAL SKY-TRAP DEFICIT`;
        } else {
          r3Txt = `${qnStr} W/m² < 30.00 · DAY OVERHEAT & NIGHT SKY-TRAP`;
        }

        const isEsDoc = (document.documentElement?.getAttribute?.("lang") || "").toLowerCase().startsWith("es");
        if (riseLabel) riseLabel.textContent = `${fmtA18(wM, 1)} m`;
        if (loadLabel) loadLabel.textContent = `${fmtA18(bDeg, 0)}°`;
        if (inlineRise) {
          const inlineText = isEsDoc
            ? `Ancho de Calle = ${fmtA18(wM, 1)} m`
            : `Street Canyon Width = ${fmtA18(wM, 1)} m`;
          inlineRise.textContent = inlineText;
          inlineRise.setAttribute("aria-valuenow", fmtA18(wM, 1));
          inlineRise.setAttribute("aria-valuetext", inlineText);
        }
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", okState ? "false" : "true");
        syncSvgStageTelemetry("a18", `Daytime Courtyard Walkway T_mrt: ${r1Txt}`);

        const wallL = document.getElementById("tp-a18-wall-l");
        const wallR = document.getElementById("tp-a18-wall-r");
        const floorEl = document.getElementById("tp-a18-floor");
        const shadowPoly = document.getElementById("tp-a18-shadow");
        const bounceRay = document.getElementById("tp-a18-bounce-ray");
        const canyonLbl = document.getElementById("tp-a18-canyon-lbl");
        const courtBar = document.getElementById("tp-a18-court-bar");
        const glassBar = document.getElementById("tp-a18-glass-bar");
        const nightBar = document.getElementById("tp-a18-night-bar");
        const courtLbl = document.getElementById("tp-a18-court-lbl");
        const glassLbl = document.getElementById("tp-a18-glass-lbl");
        const nightLbl = document.getElementById("tp-a18-night-lbl");
        const statusLbl = document.getElementById("tp-a18-status-lbl");

        const pxPerM = 8.4;
        const cxSvg = 196.0;
        const roofSvgY = 66.0;
        const floorSvgY = 166.8;
        const halfCanyon = 0.5 * wM * pxPerM;
        const lx = cxSvg - halfCanyon;
        const rx = cxSvg + halfCanyon;
        if (wallL) wallL.setAttribute("x", fmtA18(lx - 26.0, 1));
        if (wallR) wallR.setAttribute("x", fmtA18(rx, 1));
        if (floorEl) {
          floorEl.setAttribute("x1", fmtA18(lx, 1));
          floorEl.setAttribute("x2", fmtA18(rx, 1));
        }
        if (shadowPoly) {
          if (xSh < wM) {
            const xHitSvg = lx + xSh * pxPerM;
            shadowPoly.setAttribute(
              "points",
              `${fmtA18(lx, 1)},${roofSvgY} ${fmtA18(xHitSvg, 1)},${floorSvgY} ${fmtA18(lx, 1)},${floorSvgY}`
            );
          } else {
            const yHitSvg = floorSvgY - zSh * pxPerM;
            shadowPoly.setAttribute(
              "points",
              `${fmtA18(lx, 1)},${roofSvgY} ${fmtA18(rx, 1)},${fmtA18(yHitSvg, 1)} ${fmtA18(rx, 1)},${floorSvgY} ${fmtA18(lx, 1)},${floorSvgY}`
            );
          }
        }
        if (bounceRay) {
          const zMidLit = 0.5 * (zSh + A18_H_M);
          const ySrc = floorSvgY - zMidLit * pxPerM;
          const xDstM = wM - zMidLit * cotB;
          const xDst = xDstM >= 0.0 ? lx + xDstM * pxPerM : lx;
          const yDst = xDstM >= 0.0 ? floorSvgY : floorSvgY - (zMidLit - wM * tanB) * pxPerM;
          bounceRay.setAttribute("x1", fmtA18(rx, 1));
          bounceRay.setAttribute("y1", fmtA18(ySrc, 1));
          bounceRay.setAttribute("x2", fmtA18(xDst, 1));
          bounceRay.setAttribute("y2", fmtA18(yDst, 1));
        }
        if (canyonLbl) {
          canyonLbl.textContent = `W = ${fmtA18(wM, 1)} m (H/W = ${hwStr}) · β_⊥ = ${fmtA18(bDeg, 0)}° · Shade ${shadeStr}%`;
        }
        const courtH = Math.max(8, Math.min(118, Math.round((court.tmrtC / 72.0) * 108.0)));
        const glassH = Math.max(8, Math.min(118, Math.round((glass.tmrtC / 72.0) * 108.0)));
        const nightH = Math.max(8, Math.min(118, Math.round((court.qNight / 68.0) * 108.0)));
        if (courtBar) { courtBar.setAttribute("y", String(176 - courtH)); courtBar.setAttribute("height", String(courtH)); }
        if (glassBar) { glassBar.setAttribute("y", String(176 - glassH)); glassBar.setAttribute("height", String(glassH)); }
        if (nightBar) { nightBar.setAttribute("y", String(176 - nightH)); nightBar.setAttribute("height", String(nightH)); }
        if (courtLbl) { courtLbl.setAttribute("y", String(169 - courtH)); courtLbl.textContent = `${tmrtStr} °C`; }
        if (glassLbl) { glassLbl.setAttribute("y", String(169 - glassH)); glassLbl.textContent = `${tgStr} °C`; }
        if (nightLbl) { nightLbl.setAttribute("y", String(169 - nightH)); nightLbl.textContent = `${qnStr} W/m²`; }
        if (statusLbl) {
          statusLbl.textContent = okState
            ? `Within Day Shade (≤ 50.00 °C) & Night Purge (≥ 30.00 W/m²) · Model Only (Not a Design Method)`
            : `Outside Day Shade or Night Sky-Purge Window · Model Only (Not a Design Method)`;
          statusLbl.setAttribute("fill", okState ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        return;
      }
      if (slug === "a19") {
        // Folio A.19 single-bay 4-corner eave-and-sill braced bamboo-timber wind frame model.
        // Constants match skills/architecture/a19/verify_a19_bamboo_timber_joints.py.
        const A19_H_M = 2.60;
        const A19_A_EAVE_M2 = 2.60;
        const A19_RHO = 1.225;
        const A19_CP = 1.15;
        const A19_KF = 25.0;
        const A19_KJ = 120.0;
        const A19_ALPHA = 0.06;
        const A19_M_SPLIT = 1.60;
        const A19_M_RES = 0.40;
        const A19_TH_LIM = 0.050;
        const A19_XI0 = 0.020;

        const fmtA19 = (val, dec) => {
          if (val < 0.0) return "-" + fmtA19(-val, dec);
          const scale = Math.pow(10, dec);
          const scaled = Math.floor(val * scale + 0.5 + 1e-12);
          if (dec === 0) return String(scaled);
          const intPart = Math.floor(scaled / scale);
          const fracPart = String(scaled % scale).padStart(dec, "0");
          return `${intPart}.${fracPart}`;
        };

        const rawVg = parseFloat(archSpanInput.value);
        const rawMy = parseFloat(archLoadInput.value);
        const vg = !Number.isNaN(rawVg) ? Math.min(55.0, Math.max(15.0, rawVg)) : 42.0;
        const my = !Number.isNaN(rawMy) ? Math.min(2.40, Math.max(0.50, rawMy)) : 1.15;

        const qPa = 0.5 * A19_RHO * vg * vg;
        const fKn = (A19_CP * qPa * A19_A_EAVE_M2) / 1000.0;
        const mTot = fKn * A19_H_M;
        const mCorner = mTot / 4.0;
        const thetaY = my / A19_KJ;
        const thetaEl = mCorner / (A19_KF + A19_KJ);
        const mjEl = A19_KJ * thetaEl;

        let split = false;
        let yielded = false;
        let theta = thetaEl;
        let mj = mjEl;

        if (my >= A19_M_SPLIT && mjEl >= A19_M_SPLIT) {
          split = true;
        } else if (mjEl > my) {
          yielded = true;
          const kPost = A19_KF + A19_ALPHA * A19_KJ;
          const thetaDuct = (mCorner - my * (1.0 - A19_ALPHA)) / kPost;
          const mjDuct = my + A19_ALPHA * A19_KJ * (thetaDuct - thetaY);
          if (mjDuct >= A19_M_SPLIT) {
            split = true;
          } else {
            theta = thetaDuct;
            mj = mjDuct;
          }
        }

        let edBayJ = 0.0;
        let xiEq = A19_XI0;
        if (split) {
          mj = A19_M_RES;
          theta = Math.max(0.0, (mCorner - A19_M_RES) / A19_KF);
          yielded = false;
        } else {
          const plasticRot = Math.max(0.0, theta - thetaY);
          edBayJ = 16.0 * my * (1.0 - A19_ALPHA) * plasticRot * 1000.0;
          const esBayJ = 0.5 * mTot * theta * 1000.0;
          xiEq = A19_XI0 + (esBayJ > 0.0 ? edBayJ / (4.0 * Math.PI * esBayJ) : 0.0);
        }

        const withinSplit = !split;
        const withinDrift = theta <= A19_TH_LIM;
        const okState = withinSplit && withinDrift;
        const thetaMrad = theta * 1000.0;
        const swayMm = theta * A19_H_M * 1000.0;
        const xiPct = xiEq * 100.0;

        const r0Txt = `F_w = ${fmtA19(fKn, 2)} kN · M_corner = ${fmtA19(mCorner, 2)} kN·m (q_g = ${fmtA19(qPa, 0)} Pa, model)`;
        const r1Txt = split
          ? `SPLIT AT 1.60 kN·m → Residual 0.40 kN·m (Brittle Culm Fracture, model)`
          : `M_j = ${fmtA19(mj, 2)} kN·m ≤ 1.60 kN·m (${yielded ? "Fuse Yielded" : "Elastic"} · Unsplit, model)`;
        const th2 = fmtA19(thetaMrad, 2);
        const thStr = !withinDrift && th2 === "50.00" ? fmtA19(thetaMrad, 3) : th2;
        const r2Txt = `${thStr} mrad ${withinDrift ? "≤" : ">"} 50.00 mrad (Sway ${fmtA19(swayMm, 1)} mm, model)`;
        let r3Txt = "";
        if (okState) {
          r3Txt = `${fmtA19(edBayJ, 1)} J/cycle · ξ_eq = ${fmtA19(xiPct, 1)}% · Within Split & Sway Bounds`;
        } else if (split) {
          r3Txt = `0.0 J/cycle · ξ_eq = 2.0% · BRITTLE CULM SPLIT (M_j Hit 1.60 kN·m)`;
        } else {
          r3Txt = `${fmtA19(edBayJ, 1)} J/cycle · ξ_eq = ${fmtA19(xiPct, 1)}% · EXCESSIVE SHELTER SWAY (> 50.00 mrad)`;
        }

        const isEsDoc = (document.documentElement?.getAttribute?.("lang") || "").toLowerCase().startsWith("es");
        if (riseLabel) riseLabel.textContent = `${fmtA19(vg, 0)} m/s`;
        if (loadLabel) loadLabel.textContent = `${fmtA19(my, 2)} kN·m`;
        if (inlineRise) {
          const inlineText = isEsDoc
            ? `Ráfaga Máxima de Viento = ${fmtA19(vg, 0)} m/s`
            : `Peak Wind Gust Speed = ${fmtA19(vg, 0)} m/s`;
          inlineRise.textContent = inlineText;
          inlineRise.setAttribute("aria-valuenow", fmtA19(vg, 0));
          inlineRise.setAttribute("aria-valuetext", inlineText);
        }
        if (thrustOut) thrustOut.textContent = r0Txt;
        if (kernOut) kernOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (statusOut) statusOut.textContent = r3Txt;
        if (statusBox) statusBox.setAttribute("data-alert", okState ? "false" : "true");
        syncSvgStageTelemetry("a19", r0Txt);

        const postL = document.getElementById("tp-a19-post-l");
        const postR = document.getElementById("tp-a19-post-r");
        const eaveEl = document.getElementById("tp-a19-eave");
        const nodeTl = document.getElementById("tp-a19-node-tl");
        const nodeTr = document.getElementById("tp-a19-node-tr");
        const frameLbl = document.getElementById("tp-a19-frame-lbl");
        const mjBar = document.getElementById("tp-a19-mj-bar");
        const driftBar = document.getElementById("tp-a19-drift-bar");
        const xiBar = document.getElementById("tp-a19-xi-bar");
        const mjLbl = document.getElementById("tp-a19-mj-lbl");
        const driftLbl = document.getElementById("tp-a19-drift-lbl");
        const xiLbl = document.getElementById("tp-a19-xi-lbl");
        const statusLbl = document.getElementById("tp-a19-status-lbl");

        const swaySvgPx = Math.min(48.0, thetaMrad * 0.65);
        const topLx = fmtA19(88.0 + swaySvgPx, 1);
        const topRx = fmtA19(256.0 + swaySvgPx, 1);
        if (postL) postL.setAttribute("x2", topLx);
        if (postR) postR.setAttribute("x2", topRx);
        if (eaveEl) {
          eaveEl.setAttribute("x1", topLx);
          eaveEl.setAttribute("x2", topRx);
        }
        if (nodeTl) nodeTl.setAttribute("cx", topLx);
        if (nodeTr) nodeTr.setAttribute("cx", topRx);
        if (frameLbl) {
          frameLbl.textContent = `v_g = ${fmtA19(vg, 0)} m/s · M_y = ${fmtA19(my, 2)} kN·m · Sway ${fmtA19(swayMm, 1)} mm`;
        }

        const mjPlot = split ? A19_M_SPLIT : mj;
        const mjH = Math.max(8, Math.min(118, Math.round((mjPlot / 1.80) * 108.0)));
        const driftH = Math.max(8, Math.min(118, Math.round((thetaMrad / 72.0) * 108.0)));
        const xiH = Math.max(8, Math.min(118, Math.round((xiPct / 30.0) * 108.0)));
        if (mjBar) { mjBar.setAttribute("y", String(176 - mjH)); mjBar.setAttribute("height", String(mjH)); }
        if (driftBar) { driftBar.setAttribute("y", String(176 - driftH)); driftBar.setAttribute("height", String(driftH)); }
        if (xiBar) { xiBar.setAttribute("y", String(176 - xiH)); xiBar.setAttribute("height", String(xiH)); }
        if (mjLbl) { mjLbl.setAttribute("y", String(169 - mjH)); mjLbl.textContent = split ? "SPLIT" : `${fmtA19(mj, 2)} kN·m`; }
        if (driftLbl) { driftLbl.setAttribute("y", String(169 - driftH)); driftLbl.textContent = `${thStr} mrad`; }
        if (xiLbl) { xiLbl.setAttribute("y", String(169 - xiH)); xiLbl.textContent = `${fmtA19(xiPct, 1)}%`; }
        if (statusLbl) {
          statusLbl.textContent = okState
            ? `Ductile Fuse Active (≤ 1.60 kN·m & ≤ 50.00 mrad) · Model Only (Not a Design Method)`
            : split
              ? `Brittle Hollow-Culm Split at 1.60 kN·m · Model Only (Not a Design Method)`
              : `Outside 50.00 mrad Shelter Sway Window · Model Only (Not a Design Method)`;
          statusLbl.setAttribute("fill", okState ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        return;
      }
      if (slug === "a16") {
        // Folio A.16 dynamic relaxation of the A.15 model net (30 m square, 10 x 10 bays, w = 0.30 kN/m2 fixed).
        // The undamped explicit update is stable below dt_max = 2 sqrt(m / lambda_max), with lambda_max = A16_LAMBDA_COEFF * q
        // (4 (1 + cos(pi / 10)) = 7.804226), and the converged sag is A16_SAG_COEFF * w L^2 / q (the A.15 solve). Both
        // constants come from skills/architecture/a16/verify_a16_dynamic_relaxation.py, which fails if they drift.
        const A16_LAMBDA_COEFF = 7.804226;
        const A16_SAG_COEFF = 0.073098;
        const qD = v0;
        const mT = v1;
        const dtRef = 0.1;
        const wL = 0.3;
        const spanM = 30.0;
        const dtMax = 2.0 * Math.sqrt(Math.max(1e-9, mT) / (A16_LAMBDA_COEFF * Math.max(1e-9, qD)));
        const ratio = dtRef / dtMax;
        const sag = (A16_SAG_COEFF * wL * spanM * spanM) / Math.max(1e-9, qD);
        const stable = ratio < 1.0;
        if (riseLabel) riseLabel.textContent = `${qD.toFixed(0)} kN/m`;
        if (loadLabel) loadLabel.textContent = `${mT.toFixed(2)} t`;
        if (inlineRise) inlineRise.textContent = `q = ${qD.toFixed(0)} kN/m`;
        if (thrustOut) thrustOut.textContent = `${dtMax.toFixed(4)} s (Δt_max = 2 √(m / λ_max))`;
        if (kernOut) kernOut.textContent = `${ratio.toFixed(2)} × the Limit · ${stable ? "Stable" : "Unstable"}`;
        if (outR2) outR2.textContent = `${sag.toFixed(3)} m (Sag / Span 1/${(spanM / Math.max(1e-9, sag)).toFixed(1)})`;
        if (statusOut) statusOut.textContent = "231 steps (30 Restores · q = 10 kN/m · m = 1 t · Δt = 0.10 s)";
        if (statusBox) statusBox.setAttribute("data-alert", stable ? "false" : "true");
        const net = document.getElementById("tp-a16-net");
        if (net) {
          const k = Math.min(2.0, sag / 1.974);
          net.setAttribute("transform", `translate(0 60) scale(1 ${k.toFixed(4)}) translate(0 -60)`);
        }
        const spanLbl = document.getElementById("tp-a16-span-lbl");
        if (spanLbl) spanLbl.textContent = `L = 30.0 m · q = ${qD.toFixed(0)} kN/m · m = ${mT.toFixed(2)} t · sag ${sag.toFixed(3)} m`;
        const limBar = document.getElementById("tp-a16-lim-bar");
        const sagBar = document.getElementById("tp-a16-sag-bar");
        const limLbl = document.getElementById("tp-a16-lim-lbl");
        const sagLbl = document.getElementById("tp-a16-sag-lbl");
        const limH = Math.max(4, Math.min(130, Math.round((dtMax / 0.2264) * 48)));
        const sagH = Math.max(4, Math.min(130, Math.round((sag / 1.974) * 48)));
        if (limBar) { limBar.setAttribute("y", String(168 - limH)); limBar.setAttribute("height", String(limH)); }
        if (sagBar) { sagBar.setAttribute("y", String(168 - sagH)); sagBar.setAttribute("height", String(sagH)); }
        if (limLbl) { limLbl.setAttribute("y", String(160 - limH)); limLbl.textContent = `${dtMax.toFixed(4)} s`; }
        if (sagLbl) { sagLbl.setAttribute("y", String(160 - sagH)); sagLbl.textContent = `${sag.toFixed(3)} m`; }
        return;
      }
      if (slug === "a15") {
        // Folio A.15 force density cable net (30 m square, 10 x 10 bays, edge nodes fixed, one q in every bar).
        // The sag equations are linear in w / q, so the center sag is A15_SAG_COEFF * w L^2 / q, and the steepest
        // edge bar drops A15_EDGE_DROP_COEFF * w / q over its 3 m plan length. Both constants come from
        // skills/architecture/a15/verify_a15_force_density_net.py, which fails if they drift from its solve.
        const A15_SAG_COEFF = 0.073098;
        const A15_EDGE_DROP_COEFF = 25.945;
        const qD = v0;
        const wL = v1;
        const spanM = 30.0;
        const bayM = 3.0;
        const sag = (A15_SAG_COEFF * wL * spanM * spanM) / Math.max(1e-9, qD);
        const dzEdge = (A15_EDGE_DROP_COEFF * wL) / Math.max(1e-9, qD);
        const sMax = qD * Math.sqrt(bayM * bayM + dzEdge * dzEdge);
        const A15_POISSON_K = 0.07367;
        const zCont = (A15_POISSON_K * wL * spanM * spanM) / Math.max(1e-9, qD);
        const spanRatio = spanM / Math.max(1e-9, sag);
        if (riseLabel) riseLabel.textContent = `${qD.toFixed(0)} kN/m`;
        if (loadLabel) loadLabel.textContent = `${wL.toFixed(2)} kN/m²`;
        if (inlineRise) inlineRise.textContent = `q = ${qD.toFixed(0)} kN/m`;
        if (thrustOut) thrustOut.textContent = `${sag.toFixed(3)} m (Sag / Span 1/${spanRatio.toFixed(1)})`;
        if (kernOut) kernOut.textContent = `${sMax.toFixed(2)} kN (Edge Bar · All Bars in Tension)`;
        if (outR2) outR2.textContent = `${zCont.toFixed(3)} m (z_c = 0.07367 w L² / q)`;
        if (statusOut) statusOut.textContent = "0.992 (10 × 10 Bays · Same for Every q and w)";
        if (statusBox) statusBox.setAttribute("data-alert", "false");
        const net = document.getElementById("tp-a15-net");
        if (net) {
          const k = Math.min(2.0, sag / 1.974);
          net.setAttribute("transform", `translate(0 60) scale(1 ${k.toFixed(4)}) translate(0 -60)`);
        }
        const spanLbl = document.getElementById("tp-a15-span-lbl");
        if (spanLbl) spanLbl.textContent = `L = 30.0 m · q = ${qD.toFixed(0)} kN/m · w = ${wL.toFixed(2)} kN/m² · sag ${sag.toFixed(3)} m`;
        const sagBar = document.getElementById("tp-a15-sag-bar");
        const forceBar = document.getElementById("tp-a15-force-bar");
        const sagLbl = document.getElementById("tp-a15-sag-lbl");
        const forceLbl = document.getElementById("tp-a15-force-lbl");
        const sagH = Math.max(4, Math.min(130, Math.round((sag / 1.974) * 48)));
        const forceH = Math.max(4, Math.min(130, Math.round((sMax / 30.99) * 31)));
        if (sagBar) { sagBar.setAttribute("y", String(168 - sagH)); sagBar.setAttribute("height", String(sagH)); }
        if (forceBar) { forceBar.setAttribute("y", String(168 - forceH)); forceBar.setAttribute("height", String(forceH)); }
        if (sagLbl) { sagLbl.setAttribute("y", String(160 - sagH)); sagLbl.textContent = `${sag.toFixed(3)} m`; }
        if (forceLbl) { forceLbl.setAttribute("y", String(160 - forceH)); forceLbl.textContent = `${sMax.toFixed(2)} kN`; }
        return;
      }
      if (slug === "a14") {
        // Folio A.14 idealized Pucher membrane shear model: N_xy = q_0 a b / (2 h), sigma_1,2 = +/- N_xy / t.
        const aM = v0;
        const hM = v1;
        const tMm = 40.0;
        const tM = tMm / 1000.0;
        const qSw = (2400.0 * 9.80665 * tM) / 1000.0;
        const qTot = qSw + 0.80;
        const cTwist = (aM * aM) / hM;
        const nXy = (qTot * cTwist) / 2.0;
        const sig1 = (nXy / tM) / 1000.0;
        const sig2 = -sig1;
        const lamComp = (0.45 * 35.0) / Math.max(1e-9, Math.abs(sig2));
        const areaM2 = 4.0 * aM * aM;
        const qStormM3h = areaM2 * (50.0 / 1000.0);
        const qStormLs = (qStormM3h / 3600.0) * 1000.0;
        if (riseLabel) riseLabel.textContent = `${aM.toFixed(1)} m`;
        if (loadLabel) loadLabel.textContent = `${hM.toFixed(1)} m`;
        if (inlineRise) inlineRise.textContent = `a = b = ${aM.toFixed(1)} m`;
        if (thrustOut) thrustOut.textContent = `${nXy.toFixed(2)} kN/m (Uniform in Model Quadrant)`;
        if (kernOut) kernOut.textContent = `${sig2.toFixed(3)} MPa (Quadrant Field, Model Service Load)`;
        if (outR2) outR2.textContent = `λ_comp = ${lamComp.toFixed(1)} (80.0% Savings vs 200 mm)`;
        if (statusOut) statusOut.textContent = `${qStormLs.toFixed(1)} L/s (${qStormM3h.toFixed(1)} m³/h, ${areaM2.toFixed(0)} m² Model Roof)`;
        if (statusBox) statusBox.setAttribute("data-alert", lamComp >= 3.0 ? "false" : "true");
        const umbL = document.getElementById("tp-a14-umbrella-l");
        const umbR = document.getElementById("tp-a14-umbrella-r");
        const rule1 = document.getElementById("tp-a14-rule-1");
        const rule2 = document.getElementById("tp-a14-rule-2");
        const rainPath = document.getElementById("tp-a14-rain");
        const spanLbl = document.getElementById("tp-a14-span-lbl");
        const sig1Bar = document.getElementById("tp-a14-sig1-bar");
        const sig2Bar = document.getElementById("tp-a14-sig2-bar");
        const nxyDot = document.getElementById("tp-a14-nxy-dot");
        const sig1Lbl = document.getElementById("tp-a14-sig1-lbl");
        const sig2Lbl = document.getElementById("tp-a14-sig2-lbl");
        const nxyLbl = document.getElementById("tp-a14-nxy-lbl");
        const halfPx = 72 + ((aM - 6.0) / 12.0) * 78;
        const dropPx = 15 + ((hM - 1.0) / 5.0) * 50;
        const tipY = Math.round(130 - dropPx);
        const lx = Math.round(198 - halfPx);
        const rx = Math.round(198 + halfPx);
        if (umbL) umbL.setAttribute("points", `${lx},${tipY} 198,130 198,144 ${lx},${tipY + 12}`);
        if (umbR) umbR.setAttribute("points", `198,130 ${rx},${tipY} ${rx},${tipY + 12} 198,144`);
        if (rule1) {
          rule1.setAttribute("x1", String(Math.round(lx + halfPx * 0.2)));
          rule1.setAttribute("y1", String(Math.round(tipY + dropPx * 0.2)));
        }
        if (rule2) {
          rule2.setAttribute("x1", String(Math.round(rx - halfPx * 0.2)));
          rule2.setAttribute("y1", String(Math.round(tipY + dropPx * 0.2)));
        }
        if (rainPath) {
          rainPath.setAttribute("d", `M ${lx + 28} ${tipY - 4} L 184 116`);
        }
        if (spanLbl) spanLbl.textContent = `2a = ${(2.0 * aM).toFixed(1)} m · h = ${hM.toFixed(1)} m · Q = ${qStormLs.toFixed(1)} L/s`;
        const barH = Math.max(8, Math.min(40, Math.round((sig1 / 3.0) * 36)));
        if (sig1Bar) {
          sig1Bar.setAttribute("y", String(100 - barH));
          sig1Bar.setAttribute("height", String(barH));
        }
        if (sig2Bar) {
          sig2Bar.setAttribute("y", "100");
          sig2Bar.setAttribute("height", String(barH));
        }
        if (sig1Lbl) {
          sig1Lbl.setAttribute("y", String(92 - barH));
          sig1Lbl.textContent = `+${sig1.toFixed(3)} MPa`;
        }
        if (sig2Lbl) {
          sig2Lbl.setAttribute("y", String(114 + barH));
          sig2Lbl.textContent = `${sig2.toFixed(3)} MPa`;
        }
        if (nxyDot) {
          const dotY = Math.max(54, Math.min(156, Math.round(156 - (nXy / 285.0) * 102)));
          nxyDot.setAttribute("cy", String(dotY));
          if (nxyLbl) nxyLbl.setAttribute("y", String(dotY - 14));
        }
        if (nxyLbl) nxyLbl.textContent = `${nXy.toFixed(2)} kN/m`;
        return;
      }

      const rawRise = parseFloat(archSpanInput.value);
      const rawAsym = parseFloat(archLoadInput.value);
      const rise = Number.isFinite(rawRise) && rawRise > 0 ? rawRise : 4.5;
      const asym = Number.isFinite(rawAsym) && rawAsym >= 0 ? rawAsym : 0.032;
      const span = 18.0;
      const thickness = 0.6;
      const qLoad = 24.0;
      const thrustH = (qLoad * span * span) / (8.0 * rise);
      const asymMm = Math.round(Math.abs(asym) * 1000);
      const kernMm = Math.round((thickness / 6.0) * 1000);
      const safe = asymMm <= kernMm;

      if (riseLabel) riseLabel.textContent = rise.toFixed(2) + " m";
      if (loadLabel) loadLabel.textContent = asymMm + " mm";
      if (inlineRise) inlineRise.textContent = "f = " + rise.toFixed(2) + " m";
      if (thrustOut) thrustOut.textContent = thrustH.toFixed(1) + " kN";
      if (kernOut) kernOut.textContent = asymMm + " / " + kernMm + " mm";
      // Slot 3 is the middle-third check (receives data-alert); slot 4 text (thermal node) is fixed illustrative text.
      if (outR2) {
        if (!safe) {
          outR2.textContent = "OUTSIDE MIDDLE THIRD (|e| > t/6, MODEL)";
        } else if (asymMm === 0) {
          outR2.textContent = "INSIDE MIDDLE THIRD (e = 0 mm, CENTERED)";
        } else {
          const safetyFactor = (thickness * 1000.0) / (2.0 * asymMm);
          outR2.textContent = "INSIDE MIDDLE THIRD (SF " + safetyFactor.toFixed(2) + ")";
        }
      }
      const r2Box = document.getElementById("tp-readout-arch-r2-box");
      if (r2Box) r2Box.setAttribute("data-alert", safe ? "false" : "true");
      if (statusOut) statusOut.textContent = "T_si = 16.4 °C > T_dew = 9.3 °C";
      if (statusBox) statusBox.setAttribute("data-alert", "false");

      if (archPath) {
        const apexY = Math.round(103 - (rise - 2.5) * 24);
        const shiftX = Math.round(260 + asym * 320);
        archPath.setAttribute("d", "M 60 190 Q " + shiftX + " " + apexY + " 460 190");
      }
      const cremonaH = document.getElementById("tp-svg-cremona-h");
      const cremonaR1 = document.getElementById("tp-svg-cremona-r1");
      const cremonaR2 = document.getElementById("tp-svg-cremona-r2");
      const cremonaPole = document.getElementById("tp-svg-cremona-pole");
      const cremonaLabel = document.getElementById("tp-svg-cremona-label");
      if (cremonaH && cremonaR1 && cremonaR2 && cremonaPole && cremonaLabel) {
        const poleX = Math.max(4, Math.min(75, Math.round(95 - (thrustH / 216.0) * 50)));
        cremonaH.setAttribute("x1", String(poleX));
        cremonaR1.setAttribute("x1", String(poleX));
        cremonaR2.setAttribute("x1", String(poleX));
        cremonaPole.setAttribute("cx", String(poleX));
        cremonaLabel.setAttribute("x", "15");
        cremonaLabel.textContent = "O (H=" + thrustH.toFixed(0) + " kN)";
      }
    };
    archSpanInput.addEventListener("input", updateArch);
    archLoadInput.addEventListener("input", updateArch);
    const refreshBilingualArch = () => {
      const active = getActiveSlug() || "a01";
      if (active === "a02" || active === "a03" || active === "a04" || active === "a05" || active === "a07" || active === "a09" || active === "a11" || active === "a12" || active === "a13" || active === "a18" || active === "a19") {
        updateArch();
      }
    };
    if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      const prevFn = ARCH_LANG_LISTENERS.get(window);
      if (prevFn && typeof window.removeEventListener === "function") {
        window.removeEventListener("tp-lang-change", prevFn);
      }
      window.addEventListener("tp-lang-change", refreshBilingualArch);
      ARCH_LANG_LISTENERS.set(window, refreshBilingualArch);
    }
    const archDocEl = (scope?.ownerDocument || document)?.documentElement;
    if (typeof MutationObserver === "function" && archDocEl && archDocEl.nodeType === 1) {
      const prevObs = ARCH_LANG_OBSERVERS.get(archDocEl);
      if (prevObs && typeof prevObs.disconnect === "function") {
        prevObs.disconnect();
      }
      const obs = new MutationObserver(refreshBilingualArch);
      obs.observe(archDocEl, { attributes: true, attributeFilter: ["lang"] });
      ARCH_LANG_OBSERVERS.set(archDocEl, obs);
    }
    const initArchSlug = getActiveSlug() || "a01";
    if (
      initArchSlug === "a01" ||
      initArchSlug === "a02" ||
      initArchSlug === "a03" ||
      initArchSlug === "a04" ||
      initArchSlug === "a05" ||
      initArchSlug === "a06" ||
      initArchSlug === "a07" ||
      initArchSlug === "a08" ||
      initArchSlug === "a09" ||
      initArchSlug === "a10" ||
      initArchSlug === "a11" ||
      initArchSlug === "a12" ||
      initArchSlug === "a13" ||
      initArchSlug === "a17" ||
      initArchSlug === "a18" ||
      initArchSlug === "a19"
    ) {
      updateArch();
    }
  }

  // 4. Math Modularity, Spectral, Combinatorics, PFR, Neuro-Symbolic & Complexity Solvers (M.01-M.06)
  const mathPrimeInput = document.getElementById("tp-math-prime");
  const mathClauseInput = document.getElementById("tp-math-clause");
  if (mathPrimeInput && mathClauseInput && mathPrimeInput.dataset.bound !== "true") {
    mathPrimeInput.dataset.bound = "true";
    let m08RefPair = null;
    const updateMath = () => {
      const slug = getActiveSlug() || "m01";
      const p0 = parseFloat(mathPrimeInput.value);
      const p1 = parseFloat(mathClauseInput.value);
      const v0 = Number.isFinite(p0) ? p0 : 5.0;
      const v1 = Number.isFinite(p1) ? p1 : 4.26;

      const pLabel = document.getElementById("tp-math-prime-val");
      const cLabel = document.getElementById("tp-math-clause-val");
      const inlineP = document.getElementById("tp-inline-prime");
      const barrierOut = document.getElementById("tp-readout-barrier");
      const fluxOut = document.getElementById("tp-readout-flux");
      const ethOut = document.getElementById("tp-readout-eth");
      const qedBox = document.getElementById("tp-readout-qed-box");
      const qedOut = document.getElementById("tp-readout-qed");
      const stage4Dot = document.getElementById("tp-svg-stage-4");

      // Slider labels in the folio's own units. For these folios the readouts are the essay's stated values;
      // the lab does not model them, so it only updates the labels.
      const LABEL_UNITS = { m05: ["k_aux = ", "α = "], m07: [" kW", " modes"], m12: ["moves = ", "kernels = "], m19: ["k = ", "η = "] };
      const decimals = (el) => ((el.step || "1").split(".")[1] || "").length;
      const fmt = (el, unit) => {
        const v = parseFloat(el.value).toFixed(decimals(el));
        return unit.trimEnd().endsWith("=") ? `${unit}${v}` : `${v}${unit}`;
      };
      if (LABEL_UNITS[slug]) {
        const [u0, u1] = LABEL_UNITS[slug];
        const t0 = fmt(mathPrimeInput, u0);
        const t1 = fmt(mathClauseInput, u1);
        if (pLabel) pLabel.textContent = t0;
        if (cLabel) cLabel.textContent = t1;
        if (inlineP) {
          const name = (document.querySelector('label[for="tp-math-prime"] span')?.textContent || "").replace(/\s*\(.*\)\s*$/, "").trim();
          inlineP.textContent = u0.trimEnd().endsWith("=") || !name ? t0 : `${name} = ${t0}`;
        }
        if (slug === "m07") {
          const pkText = document.getElementById("tp-m07-pk-text");
          const modesText = document.getElementById("tp-m07-modes-text");
          const modesInt = Math.round(parseFloat(mathClauseInput.value) || 32);
          if (pkText) pkText.textContent = `PMP Co-State Taper (P_k = ${t0} \u2192 Convex-Loss Arc)`;
          if (modesText) modesText.textContent = `${modesInt} Modes`;
        }
        return;
      }

      if (slug === "m06") {
        // Folio M.06: Razborov F_2 parity trials r in [1, 10] (B=10 toy OR block) & independent chain length L in [5, 40].
        const isEs = (document.documentElement?.getAttribute("lang") || "").toLowerCase().startsWith("es");
        const rRaw = parseFloat(mathPrimeInput.value);
        const lRaw = parseFloat(mathClauseInput.value);
        const rVal = Number.isFinite(rRaw) ? Math.max(1, Math.min(10, Math.round(rRaw))) : 5;
        const lVal = Number.isFinite(lRaw) ? Math.max(5, Math.min(40, Math.round(lRaw))) : 20;
        if (pLabel) pLabel.textContent = `r = ${rVal}`;
        if (cLabel) cLabel.textContent = `L = ${lVal}`;
        if (inlineP) {
          inlineP.textContent = `r = ${rVal}`;
          if (inlineP.getAttribute("role") === "slider") {
            inlineP.setAttribute("aria-valuenow", String(rVal));
            inlineP.setAttribute(
              "aria-valuetext",
              isEs
                ? `Pruebas de paridad F2 de Razborov r = ${rVal}`
                : `Razborov F2 parity trials r = ${rVal}`
            );
          }
        }

        const supDigits = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
        const toSup = (num) => String(num).split("").map((ch) => supDigits[ch] || ch).join("");
        const comb10 = [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1];
        let spanB10 = 0;
        for (let s = 1; s <= rVal; s += 1) spanB10 += comb10[s];
        const spanFmt = spanB10 >= 1000 ? `${Math.floor(spanB10 / 1000)},${String(spanB10 % 1000).padStart(3, "0")}` : String(spanB10);

        const missPct = (100 / Math.pow(2, rVal)).toFixed(3);
        const highRaw = 100 * Math.pow(0.99723, lVal);
        const lowRaw = 100 * Math.pow(0.9566, lVal);
        const highStr = highRaw.toFixed(1);
        const lowStr = lowRaw.toFixed(1);
        const supR = toSup(rVal);
        const supL = toSup(lVal);

        const r0Text = isEs
          ? `2⁻${supR} = ${missPct}% fallo · ${spanFmt} / 1,023 términos F₂ (B=10)`
          : `2⁻${supR} = ${missPct}% miss · ${spanFmt} / 1,023 B=10 F₂ terms`;
        const r1Text = isEs
          ? `${highStr}% vs ${lowStr}% (0.99723${supL} vs 0.9566${supL}, supuesto)`
          : `${highStr}% vs ${lowStr}% (0.99723${supL} vs 0.9566${supL}, assumed)`;
        const r2Text = isEs
          ? "Texto fijo · A→E directo 15 min → A→C→D→E 8 min (D⁽⁴⁾)"
          : "Fixed Text · A→E direct 15 min → A→C→D→E 8 min (D⁽⁴⁾)";
        const r3Text = isEs
          ? "Texto fijo · arXiv:2610.06783 reportado, no revisado aquí"
          : "Fixed Text · arXiv:2610.06783 reported, not checked here";

        if (barrierOut) barrierOut.textContent = r0Text;
        if (fluxOut) fluxOut.textContent = r1Text;
        if (ethOut) ethOut.textContent = r2Text;
        if (qedOut) qedOut.textContent = r3Text;
        if (qedBox) qedBox.setAttribute("data-alert", "false");

        const tFrac = (lVal - 5) / 35;
        const markerCx = (115 + tFrac * 465).toFixed(1);
        const highCy = (185 - (highRaw / 100) * 140).toFixed(1);
        const lowCy = (185 - (lowRaw / 100) * 140).toFixed(1);

        const svgStage = document.getElementById("tp-m06-svg-stage");
        const highDot = document.getElementById("tp-m06-high-dot");
        const lowDot = document.getElementById("tp-m06-low-dot");
        const svgNote = document.getElementById("tp-m06-svg-note");
        const svgHigh = document.getElementById("tp-m06-svg-high");
        const svgLow = document.getElementById("tp-m06-svg-low");
        const svgFoot = document.getElementById("tp-m06-svg-foot");
        if (svgStage) {
          svgStage.setAttribute(
            "aria-label",
            isEs
              ? "Decaimiento de fallo por paridad F2 de Razborov y curvas de supervivencia de cadena independiente (ilustración, no datos)"
              : "Razborov F2 parity miss decay and independent step-chain survival curves (illustration, not data)"
          );
        }
        if (highDot) {
          highDot.setAttribute("cx", markerCx);
          highDot.setAttribute("cy", highCy);
        }
        if (lowDot) {
          lowDot.setAttribute("cx", markerCx);
          lowDot.setAttribute("cy", lowCy);
        }
        if (svgNote) svgNote.textContent = isEs ? "Ilustración, no datos" : "Illustration, not data";
        if (svgHigh) {
          svgHigh.textContent = isEs
            ? `Supuesto 0.99723^L: ${highStr}% en L = ${lVal}`
            : `Assumed 0.99723^L: ${highStr}% at L = ${lVal}`;
        }
        if (svgLow) {
          svgLow.textContent = isEs
            ? `Supuesto 0.9566^L: ${lowStr}% en L = ${lVal}`
            : `Assumed 0.9566^L: ${lowStr}% at L = ${lVal}`;
        }
        if (svgFoot) {
          svgFoot.textContent = isEs
            ? `Razborov F₂ r = ${rVal} (2⁻${supR} = ${missPct}% fallo · ${spanFmt} / 1,023 términos B=10) · 5 ciudades D⁽⁴⁾ = 8 min`
            : `Razborov F₂ r = ${rVal} (2⁻${supR} = ${missPct}% miss · ${spanFmt} / 1,023 B=10 terms) · 5-city D⁽⁴⁾ = 8 min`;
        }
        const badgeMsg = isEs
          ? `r = ${rVal} (2⁻${supR} = ${missPct}% fallo) · L = ${lVal} (${highStr}% vs ${lowStr}%)`
          : `r = ${rVal} (2⁻${supR} = ${missPct}% miss) · L = ${lVal} (${highStr}% vs ${lowStr}%)`;
        syncSvgStageTelemetry("m06", badgeMsg);
        return;
      }

      if (slug === "m01") {
        // Folio M.01: Exact Fermat exponent classification (p in [2, 11]) & Shimura genus dim S_2(Gamma_0(N)) (N in [2, 37]).
        const isEs = (document.documentElement?.getAttribute("lang") || "").toLowerCase().startsWith("es");
        const pRaw = parseFloat(mathPrimeInput.value);
        const nRaw = parseFloat(mathClauseInput.value);
        const pVal = Number.isFinite(pRaw) ? Math.max(2, Math.min(11, Math.round(pRaw))) : 5;
        const nVal = Number.isFinite(nRaw) ? Math.max(2, Math.min(37, Math.round(nRaw))) : 2;
        if (pLabel) pLabel.textContent = `p = ${pVal}`;
        if (cLabel) cLabel.textContent = `N = ${nVal}`;
        if (inlineP) {
          inlineP.textContent = `p = ${pVal}`;
          if (inlineP.getAttribute("role") === "slider") {
            inlineP.setAttribute("aria-valuenow", String(pVal));
            inlineP.setAttribute(
              "aria-valuetext",
              isEs ? `Exponente de Fermat p = ${pVal}` : `Fermat exponent p = ${pVal}`
            );
          }
        }

        const supDigits = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
        const toSup = (num) => String(num).split("").map((ch) => supDigits[ch] || ch).join("");

        let expSummary = "";
        if (pVal === 2) {
          expSummary = isEs
            ? "p = 2: existe 3² + 4² = 5² (pitagórico; Fermat inicia en p ≥ 3)"
            : "p = 2: 3² + 4² = 5² exists (Pythagorean; Fermat claim starts at p ≥ 3)";
        } else if (pVal === 3) {
          expSummary = isEs
            ? "p = 3: descenso de Euler 1770 (16 ∤ 2³ impide escala 2⁻⁸ de Frey; requiere p ≥ 5)"
            : "p = 3: Euler 1770 descent (16 ∤ 2³ blocks Frey 2⁻⁸ scaling; prime p ≥ 5 needed)";
        } else if (pVal === 5 || pVal === 7 || pVal === 11) {
          expSummary = isEs
            ? `p = ${pVal} (primo impar ≥ 5): Frey Δ_E = 2⁻⁸(abc)${toSup(2 * pVal)} · nivel de Ribet N = 2`
            : `p = ${pVal} (odd prime ≥ 5): Frey Δ_E = 2⁻⁸(abc)${toSup(2 * pVal)} · Ribet level N = 2`;
        } else if (pVal === 4) {
          expSummary = isEs
            ? "p = 4: descenso infinito de Fermat en x⁴ + y⁴ = z² (caso base d = 4)"
            : "p = 4: Fermat infinite descent on x⁴ + y⁴ = z² (base case d = 4)";
        } else if (pVal % 4 === 0) {
          expSummary = isEs
            ? `p = ${pVal}: se reduce vía (a${toSup(pVal / 4)})⁴ a d = 4 (descenso infinito de Fermat)`
            : `p = ${pVal}: reduces via (a${toSup(pVal / 4)})⁴ to d = 4 (Fermat infinite descent)`;
        } else {
          let oddPrime = pVal;
          for (const q of [3, 5, 7, 11]) {
            if (pVal % q === 0) {
              oddPrime = q;
              break;
            }
          }
          const kQuot = pVal / oddPrime;
          if (isEs) {
            const tailEs = oddPrime === 3 ? "caso Euler 1770" : "caso Frey–Ribet–Wiles";
            expSummary = `p = ${pVal}: se reduce vía (a${toSup(kQuot)})${toSup(oddPrime)} al primo impar q = ${oddPrime} (${tailEs})`;
          } else {
            const tail = oddPrime === 3 ? "Euler 1770 case" : "Frey–Ribet–Wiles case";
            expSummary = `p = ${pVal}: reduces via (a${toSup(kQuot)})${toSup(oddPrime)} to odd prime q = ${oddPrime} (${tail})`;
          }
        }

        const gcdInt = (a, b) => {
          let x = Math.abs(a);
          let y = Math.abs(b);
          while (y !== 0) {
            const t = x % y;
            x = y;
            y = t;
          }
          return x;
        };
        const eulerPhi = (m) => {
          let res = m;
          let rem = m;
          for (let f = 2; f * f <= rem; f += 1) {
            if (rem % f === 0) {
              while (rem % f === 0) rem = Math.floor(rem / f);
              res -= Math.floor(res / f);
            }
          }
          if (rem > 1) res -= Math.floor(res / rem);
          return res;
        };

        let mu = 1;
        let nu2 = nVal % 4 === 0 ? 0 : 1;
        let nu3 = nVal % 9 === 0 ? 0 : 1;
        let remN = nVal;
        for (let q = 2; q * q <= remN; q += 1) {
          if (remN % q === 0) {
            let qPow = 1;
            while (remN % q === 0) {
              remN = Math.floor(remN / q);
              qPow *= q;
            }
            mu *= Math.floor(qPow / q) * (q + 1);
            if (nu2 !== 0) {
              const chi4 = q === 2 ? 0 : q % 4 === 1 ? 1 : -1;
              nu2 *= 1 + chi4;
            }
            if (nu3 !== 0) {
              const chi3 = q === 3 ? 0 : q % 3 === 1 ? 1 : -1;
              nu3 *= 1 + chi3;
            }
          }
        }
        if (remN > 1) {
          const q = remN;
          mu *= q + 1;
          if (nu2 !== 0) {
            const chi4 = q === 2 ? 0 : q % 4 === 1 ? 1 : -1;
            nu2 *= 1 + chi4;
          }
          if (nu3 !== 0) {
            const chi3 = q === 3 ? 0 : q % 3 === 1 ? 1 : -1;
            nu3 *= 1 + chi3;
          }
        }

        let nuInf = 0;
        for (let d = 1; d <= nVal; d += 1) {
          if (nVal % d === 0) {
            nuInf += eulerPhi(gcdInt(d, Math.floor(nVal / d)));
          }
        }
        const dimS2 = Math.floor((12 + mu - 3 * nu2 - 4 * nu3 - 6 * nuInf) / 12);
        const cuspNote = isEs
          ? (dimS2 === 0 ? "espacio cuspidal nulo" : "formas cuspidales no nulas")
          : (dimS2 === 0 ? "zero cusp space" : "nonzero cusp forms");

        if (barrierOut) {
          barrierOut.textContent = expSummary;
        }
        if (fluxOut) {
          fluxOut.textContent = `dim S₂(Γ₀(${nVal})) = ${dimS2} (μ = ${mu}, ν₂ = ${nu2}, ν₃ = ${nu3}, ν_∞ = ${nuInf}; ${cuspNote})`;
        }
        if (ethOut) {
          ethOut.textContent = isEs
            ? "Texto fijo · 2^o(n) según su README (no revisado aquí)"
            : "Fixed Text · 2^o(n) stated by its README (not checked here)";
        }
        if (qedOut) {
          qedOut.textContent = isEs
            ? "Texto fijo · 29,511 teoremas según su README (no compilado aquí)"
            : "Fixed Text · 29,511 theorems per README (not built here)";
        }
        if (qedBox) qedBox.setAttribute("data-alert", "false");
        const stage5Dot = document.getElementById("tp-svg-stage-5");
        if (stage4Dot) {
          const usesFrey = pVal === 5 || pVal === 7 || pVal === 10 || pVal === 11;
          stage4Dot.setAttribute("r", usesFrey ? "9" : "7");
        }
        if (stage5Dot) {
          const closesAtZero = pVal >= 3 && dimS2 === 0;
          stage5Dot.setAttribute("fill", closesAtZero ? "var(--tp-verdigris)" : "var(--tp-minium)");
          stage5Dot.setAttribute("r", dimS2 === 0 ? "7" : "9");
        }
        const svgTitle = document.getElementById("tp-math-svg-title");
        const svgNote = document.getElementById("tp-m01-svg-note");
        const peakUnbridged = document.getElementById("tp-m01-peak-unbridged");
        const peakBridged = document.getElementById("tp-m01-peak-bridged");
        if (svgTitle) {
          svgTitle.textContent = isEs
            ? "Diagrama de cinco etapas de modularidad de Fermat y cierre cuspidal en nivel dos (ilustración, no datos)"
            : "Five-stage Fermat modularity barrier diagram and level-two cusp-space closure (illustration, not data)";
        }
        if (svgNote) svgNote.textContent = isEs ? "Ilustración, no datos" : "Illustration, not data";
        if (peakUnbridged) {
          peakUnbridged.textContent = isEs
            ? "Pico sin puente: 8.39 (valor ilustrativo)"
            : "Unbridged peak: 8.39 (model value)";
        }
        if (peakBridged) {
          peakBridged.textContent = isEs
            ? "Pico con puente: 3.59 (valor ilustrativo)"
            : "Bridged peak: 3.59 (model value)";
        }
        syncSvgStageTelemetry("m01", `${expSummary} · dim S₂(Γ₀(${nVal})) = ${dimS2}`);
        return;
      }

      if (slug === "m03") {
        // Folio M.03: Ternary grid & affine 3-point line counts in F_3^n, plus 4x4 block-recursion exponent log_4(R).
        const isEs = (document.documentElement?.getAttribute("lang") || "").toLowerCase().startsWith("es");
        const nRaw = parseFloat(mathPrimeInput.value);
        const rRaw = parseFloat(mathClauseInput.value);
        const nVal = Number.isFinite(nRaw) ? Math.max(3, Math.min(8, Math.round(nRaw))) : 8;
        const rVal = Number.isFinite(rRaw) ? Math.max(46, Math.min(49, Math.round(rRaw))) : 48;
        const supDigits = { 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸" };
        const nSup = supDigits[nVal] || `^${nVal}`;
        if (pLabel) pLabel.textContent = `n = ${nVal}`;
        if (cLabel) cLabel.textContent = `R = ${rVal}`;
        if (inlineP) {
          inlineP.textContent = `n = ${nVal}`;
          if (inlineP.getAttribute("role") === "slider") {
            inlineP.setAttribute("aria-valuenow", String(nVal));
            inlineP.setAttribute(
              "aria-valuetext",
              isEs
                ? `Dimensión afín n = ${nVal} en F3^${nVal}`
                : `Affine dimension n = ${nVal} in F3^${nVal}`
            );
          }
        }

        const fmtComma = (num) => Math.floor(num).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
        const ptsCount = Math.pow(3, nVal);
        const linesCount = (ptsCount * (ptsCount - 1)) / 6;
        const expLog4 = Math.log(rVal) / Math.log(4.0);
        const strassenExp = Math.log2(7.0);

        if (barrierOut) {
          barrierOut.textContent = isEs
            ? `${fmtComma(ptsCount)} puntos en F₃${nSup} · ${fmtComma(linesCount)} rectas de tres puntos`
            : `${fmtComma(ptsCount)} points in F₃${nSup} · ${fmtComma(linesCount)} three-point lines`;
        }
        if (fluxOut) {
          if (rVal === 49) {
            fluxOut.textContent = isEs
              ? `log₄(49) = ${expLog4.toFixed(4)} = log₂(7) (Strassen 7² = 49 sobre cualquier anillo)`
              : `log₄(49) = ${expLog4.toFixed(4)} = log₂(7) (Strassen 7² = 49 over any ring)`;
          } else if (rVal === 48) {
            fluxOut.textContent = isEs
              ? `log₄(48) = ${expLog4.toFixed(4)} vs log₂(7) = ${strassenExp.toFixed(4)} (si es bilineal; R = 48 complejo reportado)`
              : `log₄(48) = ${expLog4.toFixed(4)} vs log₂(7) = ${strassenExp.toFixed(4)} (if bilinear; complex R = 48 reported)`;
          } else {
            fluxOut.textContent = isEs
              ? `log₄(${rVal}) = ${expLog4.toFixed(4)} (bajo R = 48 bilineal complejo reportado; no reportado sobre ℂ)`
              : `log₄(${rVal}) = ${expLog4.toFixed(4)} (below reported complex bilinear R = 48; not reported over ℂ)`;
          }
        }
        if (ethOut) {
          ethOut.textContent = isEs
            ? "Texto fijo · 512 en F₃⁸ (FunSearch 2023); 20 en F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)"
            : "Fixed Text · 512 in F₃⁸ (FunSearch 2023); 20 in F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)";
        }
        if (qedOut) {
          qedOut.textContent = isEs
            ? "Texto fijo · 48 < 49 productos complejos (AlphaEvolve arXiv:2506.13131; no reproducido aquí)"
            : "Fixed Text · 48 < 49 complex products (AlphaEvolve arXiv:2506.13131; not reproduced here)";
        }
        if (qedBox) qedBox.setAttribute("data-alert", rVal >= 48 ? "false" : "true");

        const tDim = (nVal - 3.0) / 5.0;
        const dotCx = (80.0 + tDim * 210.0).toFixed(1);
        const upperDot = document.getElementById("tp-m03-upper-dot");
        const lowerDot = document.getElementById("tp-m03-lower-dot");
        if (upperDot) {
          upperDot.setAttribute("cx", dotCx);
          upperDot.setAttribute("cy", (148.0 - tDim * 86.0).toFixed(1));
        }
        if (lowerDot) {
          lowerDot.setAttribute("cx", dotCx);
          lowerDot.setAttribute("cy", (148.0 - tDim * 42.0).toFixed(1));
        }
        const svgStage = document.getElementById("tp-m03-svg-stage");
        const svgUpper = document.getElementById("tp-m03-svg-upper");
        const svgLower = document.getElementById("tp-m03-svg-lower");
        const svgNaive = document.getElementById("tp-m03-svg-naive");
        const svgStrassen = document.getElementById("tp-m03-svg-strassen");
        const svgAlphaBar = document.getElementById("tp-m03-alpha-bar");
        const svgAlpha = document.getElementById("tp-m03-svg-alpha");
        const svgNote = document.getElementById("tp-m03-svg-note");
        const alphaBarH = Math.round((100.0 * rVal) / 64.0);
        const alphaBarY = 165 - alphaBarH;
        if (svgStage) {
          svgStage.setAttribute(
            "aria-label",
            isEs
              ? "Corredor de crecimiento de conjuntos cap y conteo de productos matriciales 4x4 (ilustración, sin escala)"
              : "Cap set growth corridor and 4x4 matrix multiplication product counts (illustration, not to scale)"
          );
        }
        if (svgUpper) {
          svgUpper.textContent = isEs
            ? "Techo Ellenberg-Gijswijt: o(2.756^n)"
            : "Ellenberg-Gijswijt Upper: o(2.756^n)";
        }
        if (svgLower) {
          svgLower.textContent = isEs
            ? "FunSearch n = 8: 512 (productos: 2.1810^n)"
            : "FunSearch n = 8: 512 (products: 2.1810^n)";
        }
        if (svgNaive) svgNaive.textContent = isEs ? "Estándar: 64" : "Naive: 64";
        if (svgStrassen) svgStrassen.textContent = "Strassen: 49";
        if (svgAlphaBar) {
          svgAlphaBar.setAttribute("y", String(alphaBarY));
          svgAlphaBar.setAttribute("height", String(alphaBarH));
        }
        if (svgAlpha) {
          svgAlpha.setAttribute("y", String(alphaBarY - 8));
          svgAlpha.textContent = `R = ${rVal}`;
        }
        if (svgNote) svgNote.textContent = isEs ? "Ilustración, sin escala" : "Illustration, not to scale";

        if (barrierOut) syncSvgStageTelemetry("m03", barrierOut.textContent);
        return;
      }

      if (slug === "m04") {
        // Folio M.04: Polynomial Freiman-Ruzsa coset ceilings (teorth/pfr README) & uniform self-doubling bound.
        const kRaw = parseFloat(mathPrimeInput.value);
        const drRaw = parseFloat(mathClauseInput.value);
        const kStep = Number.isFinite(kRaw) ? Math.max(6, Math.min(40, Math.round(kRaw * 5.0))) : 12;
        const drStep = Number.isFinite(drRaw) ? Math.max(2, Math.min(60, Math.round(drRaw * 20.0))) : 17;
        const kVal = kStep / 5.0;
        const drVal = drStep / 20.0;
        if (pLabel) pLabel.textContent = `K = ${kVal.toFixed(1)}`;
        if (cLabel) cLabel.textContent = `d_R = ${drVal.toFixed(2)}`;
        if (inlineP) inlineP.textContent = `K = ${kVal.toFixed(1)}`;

        const fmtComma = (n) => Math.floor(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
        const coset12 = fmtComma(2.0 * Math.pow(kVal, 12.0));
        const coset11 = fmtComma(2.0 * Math.pow(kVal, 11.0));
        const log2K = Math.log2(kVal);
        const strictFeasible = drVal < log2K - 1e-9;

        if (barrierOut) {
          barrierOut.textContent = `≤ ${coset12} cosets (⌊2·K¹²⌋ at K = ${kVal.toFixed(1)} · Liao README ⌊2·K¹¹⌋ = ${coset11})`;
        }
        if (fluxOut) {
          if (strictFeasible) {
            const slack = log2K - drVal;
            fluxOut.textContent = `d_R = ${drVal.toFixed(2)} < log₂(${kVal.toFixed(1)}) = ${log2K.toFixed(4)} bits (slack +${slack.toFixed(4)} bits; strict in F₂ⁿ)`;
          } else {
            fluxOut.textContent = `d_R = ${drVal.toFixed(2)} ≥ log₂(${kVal.toFixed(1)}) = ${log2K.toFixed(4)} bits (impossible for uniform U_A)`;
          }
        }
        if (ethOut) {
          ethOut.textContent = "Fixed Text · 22,028,942 ordered pairs (4,694 × 4,693; Lean progress not checked)";
        }
        if (qedOut) {
          qedOut.textContent = "Fixed Text · Finite F₂⁴ has 65,535 nonempty sets (307 cosets); teorth/pfr not built here";
        }
        if (qedBox) qedBox.setAttribute("data-alert", strictFeasible ? "false" : "true");
        if (barrierOut) syncSvgStageTelemetry("m04", barrierOut.textContent);
        return;
      }

      if (slug === "m14") {
        const dRaw = parseFloat(mathPrimeInput.value);
        const mRaw = parseFloat(mathClauseInput.value);
        const dVal = Number.isFinite(dRaw) ? Math.max(2, Math.min(24, Math.round(dRaw))) : 8;
        const mDeg = Number.isFinite(mRaw) && mRaw < 4 ? 3 : 5;
        if (pLabel) pLabel.textContent = `d = ${dVal}`;
        if (cLabel) cLabel.textContent = `M = ${mDeg}`;
        if (inlineP) inlineP.textContent = `d = ${dVal}`;

        // Lattice benchmarks & 46-state offline Laguerre-Gaussian Cohn-Elkies bounds (from verify_m14_sphere_packing.py)
        const LATTICE_MAP = {
          2: { name: "A_2", formula: "π/√12", dens: Math.PI / Math.sqrt(12.0), tau: "6", settled: true, note: "A_2 HEXAGONAL LATTICE MATCHED (d = 2)" },
          3: { name: "D_3 (FCC)", formula: "π/(3√2)", dens: Math.PI / (3.0 * Math.sqrt(2.0)), tau: "12", settled: true, note: "FCC MATCHED (HALES FLYSPECK, d = 3)" },
          4: { name: "D_4", formula: "π^2/16", dens: (Math.PI * Math.PI) / 16.0, tau: "24", settled: false, note: "OPEN DENSITY GAP (τ_4 = 24 BY MUSIN 2008)" },
          5: { name: "D_5", formula: "π^2/(15√2)", dens: (Math.PI * Math.PI) / (15.0 * Math.sqrt(2.0)), tau: "40", settled: false, note: "OPEN DENSITY GAP (D_5 CHECKERBOARD BENCHMARK, d = 5)" },
          6: { name: "E_6", formula: "π^3/(48√3)", dens: Math.pow(Math.PI, 3) / (48.0 * Math.sqrt(3.0)), tau: "72", settled: false, note: "OPEN DENSITY GAP (E_6 ROOT LATTICE BENCHMARK, d = 6)" },
          7: { name: "E_7", formula: "π^3/105", dens: Math.pow(Math.PI, 3) / 105.0, tau: "126", settled: false, note: "OPEN DENSITY GAP (E_7 ROOT LATTICE BENCHMARK, d = 7)" },
          8: { name: "E_8", formula: "π^4/384", dens: Math.pow(Math.PI, 4) / 384.0, tau: "240", settled: true, note: "E_8 MATCHED BY VIAZOVSKA LP LIMIT (d = 8)" },
          24: { name: "Λ_24 (Leech)", formula: "π^12/12!", dens: Math.pow(Math.PI, 12) / 479001600.0, tau: "196,560", settled: true, note: "LEECH Λ_24 MATCHED BY CKMRV LP LIMIT (d = 24)" },
        };
        const M14_CE_TABLE = {
          2: { 3: { b: 0.93634487, rc: 1.0039 }, 5: { b: 0.91288099, rc: 1.2844 } },
          3: { 3: { b: 0.83725701, rc: 1.0801 }, 5: { b: 0.79391091, rc: 1.3340 } },
          4: { 3: { b: 0.70041477, rc: 1.2162 }, 5: { b: 0.67247746, rc: 1.3893 } },
          5: { 3: { b: 0.63314933, rc: 1.2188 }, 5: { b: 0.56142333, rc: 1.4382 } },
          6: { 3: { b: 0.54229833, rc: 1.2826 }, 5: { b: 0.46951712, rc: 1.5191 } },
          7: { 3: { b: 0.46170607, rc: 1.3433 }, 5: { b: 0.38301484, rc: 1.5657 } },
          8: { 3: { b: 0.34648564, rc: 1.4776 }, 5: { b: 0.30354062, rc: 1.6683 } },
          9: { 3: { b: 0.33128798, rc: 1.4746 }, 5: { b: 0.25018522, rc: 1.6965 } },
          10: { 3: { b: 0.27904851, rc: 1.5275 }, 5: { b: 0.20243870, rc: 1.7399 } },
          11: { 3: { b: 0.23459474, rc: 1.5787 }, 5: { b: 0.16365333, rc: 1.7828 } },
          12: { 3: { b: 0.19691831, rc: 1.6283 }, 5: { b: 0.13223211, rc: 1.8250 } },
          13: { 3: { b: 0.16508405, rc: 1.6764 }, 5: { b: 0.10681998, rc: 1.8666 } },
          14: { 3: { b: 0.13825075, rc: 1.7232 }, 5: { b: 0.08628903, rc: 1.9075 } },
          15: { 3: { b: 0.11567622, rc: 1.7687 }, 5: { b: 0.06971146, rc: 1.9477 } },
          16: { 3: { b: 0.09671424, rc: 1.8132 }, 5: { b: 0.05632984, rc: 1.9873 } },
          17: { 3: { b: 0.08080731, rc: 1.8565 }, 5: { b: 0.04552881, rc: 2.0262 } },
          18: { 3: { b: 0.06747768, rc: 1.8989 }, 5: { b: 0.03681005, rc: 2.0645 } },
          19: { 3: { b: 0.05631809, rc: 1.9403 }, 5: { b: 0.02977086, rc: 2.1022 } },
          20: { 3: { b: 0.04698268, rc: 1.9809 }, 5: { b: 0.02408625, rc: 2.1393 } },
          21: { 3: { b: 0.03917867, rc: 2.0207 }, 5: { b: 0.01949416, rc: 2.1758 } },
          22: { 3: { b: 0.03265880, rc: 2.0597 }, 5: { b: 0.01578336, rc: 2.2117 } },
          23: { 3: { b: 0.02721471, rc: 2.0980 }, 5: { b: 0.01278364, rc: 2.2471 } },
          24: { 3: { b: 0.08746583, rc: 2.2508 }, 5: { b: 0.00895512, rc: 2.3127 } },
        };
        const gammaHalfPlusOne = (dim) => {
          if (dim % 2 === 0) {
            let acc = 1.0;
            for (let k = 2; k <= dim / 2; k += 1) acc *= k;
            return acc;
          }
          let acc = Math.sqrt(Math.PI);
          for (let num = 1; num <= dim; num += 2) acc *= num / 2.0;
          return acc;
        };
        const lat = LATTICE_MAP[dVal] || {
          name: `D_${dVal}`,
          formula: "checkerboard",
          dens: Math.pow(Math.PI, 0.5 * dVal) / (Math.pow(2.0, 0.5 * (dVal + 2.0)) * gammaHalfPlusOne(dVal)),
          tau: String(2 * dVal * (dVal - 1)),
          settled: false,
          note: `OPEN DENSITY GAP (D_${dVal} CHECKERBOARD BENCHMARK, d = ${dVal})`,
        };
        const ce = M14_CE_TABLE[dVal][mDeg];
        const densShow = lat.dens;
        const ceShow = ce.b;
        const ratio = ceShow / Math.max(1e-12, densShow);

        if (barrierOut) {
          barrierOut.textContent = `${densShow.toFixed(6)} (${lat.name}, ${lat.formula}, τ = ${lat.tau})`;
        }
        if (fluxOut) {
          fluxOut.textContent = `${ceShow.toFixed(6)} (M = ${mDeg}, r_cut = ${ce.rc.toFixed(4)}, model)`;
        }
        if (ethOut) {
          ethOut.textContent = dVal === 8
            ? `${ratio.toFixed(4)}x (E_8 density, shown optimal: 1.0000x)`
            : dVal === 24
              ? `${ratio.toFixed(4)}x (CKMRV modular limit: 1.0000x)`
              : lat.settled
                ? `${ratio.toFixed(4)}x (deg-${mDeg} LP vs ${lat.name}, optimal: 1.0000x)`
                : `${ratio.toFixed(4)}x (deg-${mDeg} LP vs ${lat.name})`;
        }
        if (qedOut) {
          qedOut.textContent = lat.note;
        }
        if (qedBox) qedBox.setAttribute("data-alert", lat.settled ? "false" : "true");

        const latBar = document.getElementById("tp-m14-lat-bar");
        const ceBar = document.getElementById("tp-m14-ce-bar");
        const m14Pt = document.getElementById("tp-m14-point");
        const statusLbl = document.getElementById("tp-m14-status-lbl");
        const logMap = (val) => Math.max(8, Math.min(136, Math.round(136 - Math.min(1.0, Math.max(0.0, -Math.log10(Math.max(1e-6, val)) / 5.4)) * 124)));
        const hLat = logMap(densShow);
        const hCe = logMap(ceShow);
        if (latBar) {
          latBar.setAttribute("y", String(184 - hLat));
          latBar.setAttribute("height", String(hLat));
        }
        if (ceBar) {
          ceBar.setAttribute("y", String(184 - hCe));
          ceBar.setAttribute("height", String(hCe));
        }
        if (m14Pt) {
          const cx = Math.round(56 + ((dVal - 2) / 22.0) * 286);
          const cy = 184 - hLat;
          m14Pt.setAttribute("cx", String(cx));
          m14Pt.setAttribute("cy", String(cy));
        }
        if (statusLbl) {
          const tag = lat.name.split(" ")[0];
          statusLbl.textContent = `d = ${dVal} (${tag}): Δ = ${densShow.toFixed(6)} · Deg-${mDeg} LP = ${ceShow.toFixed(6)}`;
        }
        if (barrierOut) syncSvgStageTelemetry("m14", barrierOut.textContent);
        return;
      }

      if (slug === "m02") {
        // Folio M.02: Ingham 3(1 − σ)/(2 − σ) & Huxley 12(1 − σ)/5 envelope beside Guth–Maynard 30(1 − σ)/13,
        // plus main-term log-bound E_IH(σ)·ln T across σ ∈ [0.52, 0.98], ln T ∈ [4.0, 20.0].
        const sRaw = parseFloat(mathPrimeInput.value);
        const tRaw = parseFloat(mathClauseInput.value);
        const sCent = Number.isFinite(sRaw) ? Math.max(52, Math.min(98, Math.round(sRaw * 100))) : 75;
        const tHalf = Number.isFinite(tRaw) ? Math.max(8, Math.min(40, Math.round(tRaw * 2))) : 20;
        const sigma = sCent / 100.0;
        const lnT = tHalf / 2.0;
        const sText = sigma.toFixed(2);
        const tText = lnT.toFixed(1);
        mathPrimeInput.value = sText;
        mathClauseInput.value = tText;
        if (pLabel) pLabel.textContent = `σ = ${sText}`;
        if (cLabel) cLabel.textContent = `ln T = ${tText}`;
        if (inlineP) {
          inlineP.textContent = `σ = ${sText}`;
          inlineP.setAttribute("aria-valuenow", sText);
          const docLang = ((document.documentElement && document.documentElement.getAttribute("lang")) || "").toLowerCase();
          inlineP.setAttribute(
            "aria-valuetext",
            docLang.startsWith("es")
              ? `Umbral de parte real sigma igual a ${sText}`
              : `Real part threshold sigma equals ${sText}`
          );
        }
        const eIng = (3.0 * (100 - sCent)) / (200 - sCent);
        const eHux = (12.0 * (100 - sCent)) / 500.0;
        const eGm = (30.0 * (100 - sCent)) / 1300.0;
        const eIH = sCent < 75 ? eIng : eHux;
        const who = sCent === 75 ? "Ingham = Huxley" : sCent < 75 ? "Ingham < Huxley" : "Huxley < Ingham";
        const r0 = `${eIH.toFixed(4)} (σ = ${sText}, ${who}; GM ${eGm.toFixed(4)})`;
        const eLog = (eIH * lnT).toFixed(3);
        const gmLog = (eGm * lnT).toFixed(3);
        const r1 = `E_IH·ln T = ${eLog} (GM ${gmLog} at ln T = ${tText}, main term)`;
        if (barrierOut) barrierOut.textContent = r0;
        if (fluxOut) fluxOut.textContent = r1;
        if (ethOut) ethOut.textContent = "Fixed Text · Stated by anthropics/formal-math README (not built here)";
        if (qedOut) qedOut.textContent = "Fixed Text · h_G² / 2 ≤ λ_2 ≤ 2 h_G (classical; analogy only)";
        if (qedBox) qedBox.setAttribute("data-alert", "false");
        syncSvgStageTelemetry("m02", `${r0} · E_IH·ln T = ${eLog}`);
        return;
      }

      if (slug === "m08") {
        // Folio M.08: Planck-weighted Cohen-Kappauf metamer projection & Weber-Fechner (c_k = 0) log-geodesic.
        const tK = Math.max(2700, Math.min(9500, Math.round((Number.isFinite(p0) ? p0 : 6500) / 100) * 100));
        const tGeo = Math.max(0.0, Math.min(1.0, Math.round((Number.isFinite(p1) ? p1 : 0.5) * 50) / 50));
        const fmtHalfUp = (val, dec) => {
          const factor = Math.pow(10, dec);
          const absScaled = Math.floor(Math.abs(val) * factor + 0.5 + 1e-12) / factor;
          const signed = val < 0 && absScaled > 0 ? -absScaled : absScaled;
          return signed.toFixed(dec);
        };
        const tStr = fmtHalfUp(tGeo, 2);
        if (pLabel) pLabel.textContent = `${tK} K`;
        if (cLabel) cLabel.textContent = `t = ${tStr}`;
        if (inlineP) {
          const docLang = ((document.documentElement && document.documentElement.getAttribute("lang")) || "").toLowerCase();
          const isEs = docLang.startsWith("es");
          inlineP.textContent = isEs
            ? `Temperatura de cuerpo negro = ${tK} K`
            : `Illuminant Blackbody Temp = ${tK} K`;
          inlineP.setAttribute("aria-valuenow", String(tK));
          inlineP.setAttribute(
            "aria-valuetext",
            isEs
              ? `Temperatura de cuerpo negro del iluminante igual a ${tK} kelvin`
              : `Illuminant blackbody temperature equals ${tK} kelvin`
          );
        }

        const x0 = [0.19, 0.20, 0.64];
        const x1 = [0.63, 0.09, 0.52];
        const omega = 0.017;
        const aK = 1.0 / (omega * omega);
        const lr0 = Math.log(x1[0] / x0[0]);
        const lr1 = Math.log(x1[1] / x0[1]);
        const lr2 = Math.log(x1[2] / x0[2]);
        const dsFull = Math.sqrt(aK * (lr0 * lr0 + lr1 * lr1 + lr2 * lr2));
        const dsAtT = tGeo * dsFull;
        const xGeo = [
          Math.pow(x0[0], 1.0 - tGeo) * Math.pow(x1[0], tGeo),
          Math.pow(x0[1], 1.0 - tGeo) * Math.pow(x1[1], tGeo),
          Math.pow(x0[2], 1.0 - tGeo) * Math.pow(x1[2], tGeo),
        ];
        const xChd = [
          (1.0 - tGeo) * x0[0] + tGeo * x1[0],
          (1.0 - tGeo) * x0[1] + tGeo * x1[1],
          (1.0 - tGeo) * x0[2] + tGeo * x1[2],
        ];
        const chromAng = (pt) => {
          const s = pt[0] + pt[1] + pt[2];
          return (Math.atan2(pt[1] / s - 1.0 / 3.0, pt[0] / s - 1.0 / 3.0) * 180.0) / Math.PI;
        };
        const rawDiff = chromAng(xChd) - chromAng(xGeo);
        const hueShift = ((((rawDiff + 180.0) % 360.0) + 360.0) % 360.0) - 180.0;

        // 81-band (380..780 nm, 5 nm) Planck-weighted 6500 K blackbody metamer drift
        const c2 = 1.438776877e7;
        const buildAT = (tk) => {
          const num560 = Math.expm1(c2 / (560.0 * tk));
          const rows = new Array(81);
          for (let n = 0; n < 81; n += 1) {
            const lam = 380.0 + 5.0 * n;
            const sNorm = Math.pow(560.0 / lam, 5) * (num560 / Math.expm1(c2 / (lam * tk)));
            const w = sNorm * 5.0;
            const sC = Math.exp(-0.5 * Math.pow((lam - 445.0) / 22.0, 2));
            const mC = Math.exp(-0.5 * Math.pow((lam - 540.0) / 32.0, 2));
            const lC = Math.exp(-0.5 * Math.pow((lam - 570.0) / 36.0, 2)) + 0.18 * Math.exp(-0.5 * Math.pow((lam - 445.0) / 20.0, 2));
            rows[n] = [w * lC, w * mC, w * sC];
          }
          return rows;
        };
        if (!m08RefPair) {
          const a6500 = buildAT(6500.0);
          const g6 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
          for (let n = 0; n < 81; n += 1) {
            for (let p = 0; p < 3; p += 1) {
              for (let q = 0; q < 3; q += 1) g6[p][q] += a6500[n][p] * a6500[n][q];
            }
          }
          const det6 = g6[0][0] * (g6[1][1] * g6[2][2] - g6[1][2] * g6[2][1])
            - g6[0][1] * (g6[1][0] * g6[2][2] - g6[1][2] * g6[2][0])
            + g6[0][2] * (g6[1][0] * g6[2][1] - g6[1][1] * g6[2][0]);
          const inv6 = [
            [(g6[1][1] * g6[2][2] - g6[1][2] * g6[2][1]) / det6, (g6[0][2] * g6[2][1] - g6[0][1] * g6[2][2]) / det6, (g6[0][1] * g6[1][2] - g6[0][2] * g6[1][1]) / det6],
            [(g6[1][2] * g6[2][0] - g6[1][0] * g6[2][2]) / det6, (g6[0][0] * g6[2][2] - g6[0][2] * g6[2][0]) / det6, (g6[0][2] * g6[1][0] - g6[0][0] * g6[1][2]) / det6],
            [(g6[1][0] * g6[2][1] - g6[1][1] * g6[2][0]) / det6, (g6[0][1] * g6[2][0] - g6[0][0] * g6[2][1]) / det6, (g6[0][0] * g6[1][1] - g6[0][1] * g6[1][0]) / det6],
          ];
          const delta = new Array(81);
          const cDelta = [0, 0, 0];
          for (let n = 0; n < 81; n += 1) {
            delta[n] = 0.14 * Math.sin((2.0 * Math.PI * n) / 16.0) + 0.09 * Math.cos((2.0 * Math.PI * n) / 9.0);
            cDelta[0] += a6500[n][0] * delta[n];
            cDelta[1] += a6500[n][1] * delta[n];
            cDelta[2] += a6500[n][2] * delta[n];
          }
          const wDelta = [
            inv6[0][0] * cDelta[0] + inv6[0][1] * cDelta[1] + inv6[0][2] * cDelta[2],
            inv6[1][0] * cDelta[0] + inv6[1][1] * cDelta[1] + inv6[1][2] * cDelta[2],
            inv6[2][0] * cDelta[0] + inv6[2][1] * cDelta[1] + inv6[2][2] * cDelta[2],
          ];
          const rho1 = new Array(81);
          const rho2 = new Array(81);
          for (let n = 0; n < 81; n += 1) {
            const r1 = 0.50 + 0.12 * Math.sin((2.0 * Math.PI * n) / 80.0);
            const b6 = delta[n] - (a6500[n][0] * wDelta[0] + a6500[n][1] * wDelta[1] + a6500[n][2] * wDelta[2]);
            rho1[n] = r1;
            rho2[n] = r1 + b6;
          }
          m08RefPair = { a6500, rho1, rho2 };
        }
        const aT = tK === 6500 ? m08RefPair.a6500 : buildAT(tK);
        const c1 = [0, 0, 0];
        const c2s = [0, 0, 0];
        for (let n = 0; n < 81; n += 1) {
          const r1 = m08RefPair.rho1[n];
          const r2 = m08RefPair.rho2[n];
          c1[0] += aT[n][0] * r1; c1[1] += aT[n][1] * r1; c1[2] += aT[n][2] * r1;
          c2s[0] += aT[n][0] * r2; c2s[1] += aT[n][1] * r2; c2s[2] += aT[n][2] * r2;
        }
        const ml0 = Math.log(c2s[0] / c1[0]);
        const ml1 = Math.log(c2s[1] / c1[1]);
        const ml2 = Math.log(c2s[2] / c1[2]);
        const dsMet = Math.sqrt(aK * (ml0 * ml0 + ml1 * ml1 + ml2 * ml2));

        const hueAbsStr = fmtHalfUp(Math.abs(hueShift), 2);
        const signPrefix = hueShift < 0.0 && hueAbsStr !== "0.00" ? "−" : "+";
        const dsTStr = fmtHalfUp(dsAtT, 2);
        const dsFullStr = fmtHalfUp(dsFull, 2);
        const dsMetStr = fmtHalfUp(dsMet, 2);
        const matchNote = tK === 6500 ? "6500 K match" : "shifted lamp";

        const r0 = `Δs_geo(${tStr}) = ${dsTStr} (full = ${dsFullStr}, model)`;
        const r1 = `${signPrefix}${hueAbsStr}° at t = ${tStr} (flat chord vs. log-arc)`;
        const r2 = `Δs_met(${tK} K) = ${dsMetStr} (${matchNote}, model)`;
        const r3 = "c_k = 0 Weber–Fechner metric (flat log-cone model)";
        if (barrierOut) barrierOut.textContent = r0;
        if (fluxOut) fluxOut.textContent = r1;
        if (ethOut) ethOut.textContent = r2;
        if (qedOut) qedOut.textContent = r3;
        if (qedBox) qedBox.setAttribute("data-alert", "false");

        const geoDot = document.getElementById("tp-m08-geo-dot");
        if (geoDot) {
          const omt = 1.0 - tGeo;
          const bx = omt * omt * 115.0 + 2.0 * omt * tGeo * 195.0 + tGeo * tGeo * 295.0;
          const by = omt * omt * 148.0 + 2.0 * omt * tGeo * 72.0 + tGeo * tGeo * 112.0;
          geoDot.setAttribute("cx", fmtHalfUp(bx, 1));
          geoDot.setAttribute("cy", fmtHalfUp(by, 1));
        }
        const deText = document.getElementById("tp-m08-de-text");
        if (deText) {
          deText.textContent = `Δs_geo(${tStr}) = ${dsTStr} · Chord Shift ${signPrefix}${hueAbsStr}° (Model)`;
        }
        const illumText = document.getElementById("tp-m08-illum-text");
        if (illumText) {
          illumText.textContent = `Planck T_illum = ${tK} K · Δs_met = ${dsMetStr} · dim ker(Π_T) = ∞`;
        }
        const metWave = document.getElementById("tp-m08-metamer-wave");
        if (metWave) {
          const sw = Math.min(2.9, 2.0 + dsMet * 0.65);
          metWave.setAttribute("stroke-width", fmtHalfUp(sw, 2));
        }
        syncSvgStageTelemetry("m08", `T = ${tK} K · ${r0} · ${signPrefix}${hueAbsStr}° · Δs_met = ${dsMetStr}`);
        return;
      }

      if (slug === "m09") {
        // Folio M.09: 1D Gaussian Bures-Wasserstein McCann geodesic & 4-bin [0,1] log-domain Sinkhorn scaling
        // (parity with skills/math/m09/verify_m09_wasserstein_sinkhorn.py).
        const fmtHalfUp = (val, dec) => {
          const factor = Math.pow(10, dec);
          const absScaled = Math.floor(Math.abs(val) * factor + 0.5 + 1e-12) / factor;
          const signed = val < 0 && absScaled > 0 ? -absScaled : absScaled;
          return signed.toFixed(dec);
        };
        const tGeo = Math.max(0.0, Math.min(1.0, Number(fmtHalfUp(Number.isFinite(p0) ? p0 : 0.5, 2))));
        const epsReg = Math.max(0.01, Math.min(0.5, Number(fmtHalfUp(Number.isFinite(p1) ? p1 : 0.05, 2))));
        const docLang = ((document.documentElement && document.documentElement.getAttribute("lang")) || "").toLowerCase();
        const isEs = docLang.startsWith("es");

        const tStr = fmtHalfUp(tGeo, 2);
        const epsStr = fmtHalfUp(epsReg, 2);
        if (pLabel) pLabel.textContent = `t = ${tStr}`;
        if (cLabel) cLabel.textContent = `ε = ${epsStr}`;
        if (inlineP) {
          inlineP.textContent = `t = ${tStr}`;
          inlineP.setAttribute("aria-valuenow", tStr);
          inlineP.setAttribute(
            "aria-valuetext",
            isEs
              ? `Tiempo de transporte geodésico de McCann t igual a ${tStr}`
              : `McCann geodesic transport time t equal to ${tStr}`
          );
        }

        const m0 = -1.05;
        const s0 = 0.83;
        const m1 = 1.05;
        const s1 = 1.47;
        const dm = m1 - m0;
        const ds = s1 - s0;
        const w2SqTotal = dm * dm + ds * ds;
        const mT = (1.0 - tGeo) * m0 + tGeo * m1;
        const sT = (1.0 - tGeo) * s0 + tGeo * s1;
        const w2Sq0t = Math.pow(mT - m0, 2) + Math.pow(sT - s0, 2);
        const sMixT = Math.sqrt((1.0 - tGeo) * s0 * s0 + tGeo * s1 * s1 + tGeo * (1.0 - tGeo) * dm * dm);

        const mu0 = [0.15, 0.35, 0.35, 0.15];
        const mu1 = [0.10, 0.25, 0.40, 0.25];
        const logMu0 = mu0.map((w) => Math.log(w));
        const logMu1 = mu1.map((w) => Math.log(w));
        const cost = [0, 1, 2, 3].map((i) => [0, 1, 2, 3].map((j) => Math.pow((i - j) / 3.0, 2)));
        const lse = (arr) => {
          let mx = arr[0];
          for (let k = 1; k < arr.length; k += 1) if (arr[k] > mx) mx = arr[k];
          let s = 0.0;
          for (let k = 0; k < arr.length; k += 1) s += Math.exp(arr[k] - mx);
          return mx + Math.log(s);
        };
        const fDual = [0.0, 0.0, 0.0, 0.0];
        const gDual = [0.0, 0.0, 0.0, 0.0];
        let pi = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
        let iters = 0;
        for (let it = 1; it <= 300; it += 1) {
          for (let i = 0; i < 4; i += 1) {
            fDual[i] = epsReg * logMu0[i] - epsReg * lse([0, 1, 2, 3].map((j) => (gDual[j] - cost[i][j]) / epsReg));
          }
          for (let j = 0; j < 4; j += 1) {
            gDual[j] = epsReg * logMu1[j] - epsReg * lse([0, 1, 2, 3].map((i) => (fDual[i] - cost[i][j]) / epsReg));
          }
          pi = [0, 1, 2, 3].map((i) => [0, 1, 2, 3].map((j) => Math.exp((fDual[i] + gDual[j] - cost[i][j]) / epsReg)));
          let rowErr = 0.0;
          let colErr = 0.0;
          for (let i = 0; i < 4; i += 1) {
            rowErr += Math.abs(pi[i][0] + pi[i][1] + pi[i][2] + pi[i][3] - mu0[i]);
            colErr += Math.abs(pi[0][i] + pi[1][i] + pi[2][i] + pi[3][i] - mu1[i]);
          }
          iters = it;
          if (Math.max(rowErr, colErr) < 1e-12) break;
        }
        let entCost = 0.0;
        for (let i = 0; i < 4; i += 1) {
          for (let j = 0; j < 4; j += 1) entCost += pi[i][j] * cost[i][j];
        }
        const exactLp = 1.0 / 30.0;
        const bias = Math.max(0.0, entCost - exactLp);

        const w2FullStr = fmtHalfUp(w2SqTotal, 2);
        const w20tStr = fmtHalfUp(w2Sq0t, 2);
        const mtStr = fmtHalfUp(mT, 2);
        const stStr = fmtHalfUp(sT, 2);
        const smixStr = fmtHalfUp(sMixT, 2);
        const costStr = fmtHalfUp(entCost, 4);
        const biasStr = fmtHalfUp(bias, 4);

        let regText = "";
        if (epsReg <= 0.02) {
          regText = isEs
            ? "ACOPLAMIENTO DE BAJO DESENFOQUE (sesgo < 10⁻⁴, modelo 1D y 4 nodos)"
            : "LOW-BLUR COUPLING (bias < 10⁻⁴, 1D Gaussian & 4-bin model)";
        } else if (epsReg <= 0.15) {
          regText = isEs
            ? "SUAVIZADO ENTRÓPICO MODERADO (sesgo O(ε), modelo 1D y 4 nodos)"
            : "MODERATE ENTROPIC SMOOTHING (O(ε) bias, 1D Gaussian & 4-bin model)";
        } else {
          regText = isEs
            ? "DIFUSIÓN ENTRÓPICA AMPLIA (alto sesgo O(ε), modelo 1D y 4 nodos)"
            : "DIFFUSE ENTROPIC SPREAD (high O(ε) blur, 1D Gaussian & 4-bin model)";
        }

        const r0 = isEs
          ? `W_2²(0→${tStr}) = ${w20tStr} (total W_2² = ${w2FullStr}, modelo)`
          : `W_2²(0→${tStr}) = ${w20tStr} (full W_2² = ${w2FullStr}, model)`;
        const r1 = isEs
          ? `m_${tStr} = ${mtStr} · σ_${tStr} = ${stStr} (mezcla σ = ${smixStr}, modelo)`
          : `m_${tStr} = ${mtStr} · σ_${tStr} = ${stStr} (mixture σ = ${smixStr}, model)`;
        const r2 = isEs
          ? `${iters} pasos en ε = ${epsStr} (⟨C,π_ε⟩ = ${costStr}, sesgo +${biasStr}, modelo)`
          : `${iters} steps at ε = ${epsStr} (⟨C,π_ε⟩ = ${costStr}, bias +${biasStr}, model)`;

        if (barrierOut) barrierOut.textContent = r0;
        if (fluxOut) fluxOut.textContent = r1;
        if (ethOut) ethOut.textContent = r2;
        if (qedOut) qedOut.textContent = regText;
        if (qedBox) qedBox.setAttribute("data-alert", "false");

        const packet = document.getElementById("tp-m09-geodesic-packet");
        if (packet) {
          const xc = 95.0 + 200.0 * tGeo;
          const hw = 36.0 * sT;
          const yCtrl = 185.0 - 108.0 / sT;
          packet.setAttribute(
            "d",
            `M ${fmtHalfUp(xc - hw, 1)} 185.0 Q ${fmtHalfUp(xc, 1)} ${fmtHalfUp(yCtrl, 1)} ${fmtHalfUp(xc + hw, 1)} 185.0`
          );
        }
        const mapCurve = document.getElementById("tp-m09-map-curve");
        if (mapCurve) {
          const sw = 2.4 + 8.0 * epsReg;
          mapCurve.setAttribute("stroke-width", fmtHalfUp(sw, 2));
        }
        const opDot = document.getElementById("tp-m09-op-dot");
        if (opDot) {
          const omt = 1.0 - tGeo;
          const bx = omt * omt * 390.0 + 2.0 * omt * tGeo * 507.5 + tGeo * tGeo * 625.0;
          const by = omt * omt * 172.0 + 2.0 * omt * tGeo * 112.0 + tGeo * tGeo * 52.0;
          opDot.setAttribute("cx", fmtHalfUp(bx, 1));
          opDot.setAttribute("cy", fmtHalfUp(by, 1));
        }
        const w2Text = document.getElementById("tp-m09-svg-w2-text");
        if (w2Text) {
          w2Text.textContent = isEs
            ? `W₂²(0→${tStr}) = ${w20tStr} (total ${w2FullStr}) · m_t = ${mtStr}, σ_t = ${stStr}`
            : `W₂²(0→${tStr}) = ${w20tStr} (full ${w2FullStr}) · m_t = ${mtStr}, σ_t = ${stStr}`;
        }
        const skText = document.getElementById("tp-m09-sinkhorn-text");
        if (skText) {
          skText.textContent = isEs
            ? `Log-Sinkhorn (4 nodos): ε = ${epsStr} · ${iters} pasos · sesgo +${biasStr}`
            : `4-Bin Log-Sinkhorn: ε = ${epsStr} · ${iters} steps · bias +${biasStr}`;
        }
        syncSvgStageTelemetry("m09", `${r0} · ${r2}`);
        return;
      }

      if (slug === "m13") {
        // Folio M.13: Shannon Zero-Error Capacity & Lovasz Theta Sandwich on Odd Cycles C_n
        // (parity with skills/math/m13/verify_m13_shannon_capacity.py).
        const m13Doc = (typeof scope !== "undefined" && scope?.ownerDocument) || document;
        const docLang = ((m13Doc.documentElement && m13Doc.documentElement.getAttribute("lang")) || "").toLowerCase();
        const isEs = docLang.startsWith("es");
        const rawN = Math.round(v0);
        const n = rawN >= 5 ? (rawN % 2 === 1 ? rawN : rawN + 1) : 5;
        const k = Math.max(1, Math.min(5, Math.round(v1)));
        if (pLabel) pLabel.textContent = `n = ${n}`;
        if (cLabel) cLabel.textContent = `k = ${k}`;
        if (inlineP) {
          inlineP.textContent = `n = ${n}`;
          inlineP.setAttribute("aria-valuenow", String(n));
          inlineP.setAttribute(
            "aria-valuetext",
            isEs ? `Longitud del ciclo impar n igual a ${n}` : `Odd cycle length n equal to ${n}`
          );
        }
        const alpha = Math.floor((n - 1) / 2);
        const cosPiN = Math.cos(Math.PI / n);
        const theta = (n * cosPiN) / (1.0 + cosPiN);
        const alphaStar = n / 2.0;
        const chiBar = Math.floor((n + 1) / 2);
        let rate = alpha;
        if (n === 5) {
          rate = k === 1 ? 2.0 : Math.pow(Math.pow(5.0, Math.floor(k / 2)) * Math.pow(2.0, k % 2), 1.0 / k);
        } else if (n === 7) {
          const c7Rates = { 1: 3.0, 2: Math.sqrt(10.0), 3: Math.pow(33.0, 1.0 / 3.0), 4: Math.pow(108.0, 1.0 / 4.0), 5: Math.pow(367.0, 1.0 / 5.0) };
          rate = c7Rates[k] || 3.0;
        } else {
          const c2Sizes = { 9: 18.0, 11: 27.0, 13: 39.0 };
          const c2 = c2Sizes[n] || (alpha * alpha);
          rate = k === 1 ? alpha : Math.pow(Math.pow(c2, Math.floor(k / 2)) * Math.pow(alpha, k % 2), 1.0 / k);
        }
        const gap = Math.max(0.0, theta - rate);
        const r0 = n === 5
          ? (isEs ? `${theta.toFixed(6)} (cerrado Θ(C_5) = √5)` : `${theta.toFixed(6)} (closed Θ(C_5) = √5)`)
          : (isEs ? `${theta.toFixed(6)} (cota superior ϑ(C_${n}))` : `${theta.toFixed(6)} (upper bound ϑ(C_${n}))`);
        const r1 = isEs
          ? `${rate.toFixed(6)} en n = ${n}, k = ${k}`
          : `${rate.toFixed(6)} at n = ${n}, k = ${k}`;
        const r2 = `${alpha} ≤ ${theta.toFixed(4)} ≤ ${alphaStar.toFixed(3)} ≤ ${chiBar}`;
        let r3 = "";
        if (n === 5) {
          r3 = gap < 1e-6
            ? (isEs ? `${gap.toFixed(6)} (CERRADO EN C_5)` : `${gap.toFixed(6)} (CLOSED ON C_5)`)
            : k === 1
              ? (isEs ? `${gap.toFixed(6)} (USO SIMPLE k = 1)` : `${gap.toFixed(6)} (SINGLE USE k = 1)`)
              : (isEs
                ? `${gap.toFixed(6)} (BLOQUE IMPAR k = ${k}; k PAR CIERRA LA BRECHA)`
                : `${gap.toFixed(6)} (ODD BLOCK k = ${k}; EVEN k CLOSES GAP)`);
        } else {
          r3 = isEs ? `${gap.toFixed(6)} (BRECHA ABIERTA)` : `${gap.toFixed(6)} (OPEN GAP)`;
        }
        if (barrierOut) barrierOut.textContent = r0;
        if (fluxOut) fluxOut.textContent = r1;
        if (ethOut) ethOut.textContent = r2;
        if (qedOut) qedOut.textContent = r3;
        const m13Dot = document.getElementById("tp-svg-math-point");
        if (m13Dot) {
          const pts = [[62, 152], [136, 126], [210, 98], [284, 72], [344, 50]];
          const step = Math.min(4, Math.max(0, Math.round((n - 5) / 2)));
          m13Dot.setAttribute("cx", String(pts[step][0]));
          m13Dot.setAttribute("cy", String(pts[step][1]));
        }
        syncSvgStageTelemetry("m13", `C_${n}, k = ${k} · ϑ = ${theta.toFixed(4)} · ${r1}`);
        return;
      }

      if (slug === "m15") {
        // Folio M.15: Diagonal Ramsey Numbers, Paley P(17), Rational Erdos Floor & Book Bounds.
        const kRaw = parseFloat(mathPrimeInput.value);
        const pRaw = parseFloat(mathClauseInput.value);
        const kVal = Number.isFinite(kRaw) ? Math.max(3, Math.min(10, Math.round(kRaw))) : 5;
        const pStep = Number.isFinite(pRaw) ? Math.max(4, Math.min(16, Math.round(pRaw * 20.0))) : 10;
        const pVal = pStep / 20.0;
        mathPrimeInput.value = String(kVal);
        mathClauseInput.value = pVal.toFixed(2);
        if (pLabel) pLabel.textContent = `k = ${kVal}`;
        if (cLabel) cLabel.textContent = `p = ${pVal.toFixed(2)}`;
        if (inlineP) {
          const isEs = (document.documentElement?.getAttribute("lang") || "").toLowerCase().startsWith("es");
          inlineP.textContent = `k = ${kVal}`;
          inlineP.setAttribute("aria-valuenow", String(kVal));
          inlineP.setAttribute(
            "aria-valuetext",
            isEs ? `Tamaño objetivo de clique k = ${kVal}` : `Clique Target Size k = ${kVal}`,
          );
        }

        const pNum = BigInt(pStep);
        const qNum = 20n - pNum;
        const combBig = (nInt, rInt) => {
          if (rInt < 0 || rInt > nInt) return 0n;
          const rUse = Math.min(rInt, nInt - rInt);
          let num = 1n;
          for (let i = 1; i <= rUse; i++) {
            num = (num * BigInt(nInt - rUse + i)) / BigInt(i);
          }
          return num;
        };
        const floorForK = (kIter) => {
          const mIt = BigInt((kIter * (kIter - 1)) / 2);
          const denIt = 20n ** mIt;
          const sumIt = (pNum ** mIt) + (qNum ** mIt);
          let nIt = kIter - 1;
          while (combBig(nIt + 1, kIter) * sumIt < denIt) {
            nIt += 1;
          }
          return nIt + 1;
        };
        const mEdges = BigInt((kVal * (kVal - 1)) / 2);
        const denom = 20n ** mEdges;
        const sumPow = (pNum ** mEdges) + (qNum ** mEdges);
        const floorVal = floorForK(kVal);
        const n1 = floorVal - 1;
        const expScaled = (combBig(n1, kVal) * sumPow * 1000000000n + denom / 2n) / denom;
        const expFloat = Number(expScaled) / 1e9;
        const esBinom = Number(combBig(2 * kVal - 2, kVal - 1));
        const spencerScale = (Math.SQRT2 / Math.E) * kVal * Math.pow(2.0, kVal / 2.0);
        const balFloorMap = { 3: 4, 4: 7, 5: 12, 6: 18, 7: 28, 8: 43, 9: 66, 10: 101 };
        const balFloor = balFloorMap[kVal] || floorVal;

        if (barrierOut) {
          barrierOut.textContent = `R(${kVal}, ${kVal}) ≥ ${floorVal} (n_1 = ${n1}, E = ${expFloat.toFixed(6)})`;
        }
        if (fluxOut) {
          fluxOut.textContent = `C(${2 * kVal - 2}, ${kVal - 1}) = ${esBinom.toLocaleString("en-US")} · Spencer LLL ${spencerScale.toFixed(2)} (asymptotic leading term, not a bound at this k)`;
        }
        if (ethOut) {
          if (kVal === 3) {
            ethOut.textContent = "R(3, 3) = 6 (C_5 witness & Goodman K_6 min 2 triangles)";
          } else if (kVal === 4) {
            ethOut.textContent = "R(4, 4) = 18 (Paley P(17) over F_17 & R(3,4) + R(4,3))";
          } else if (kVal === 5) {
            ethOut.textContent = "43 ≤ R(5, 5) ≤ 46 (Exoo 1989; Angeltveit–McKay 2026)";
          } else {
            ethOut.textContent = `${balFloor} ≤ R(${kVal}, ${kVal}) ≤ ${esBinom.toLocaleString("en-US")} · asymp. Book (4 − ε)^k`;
          }
        }
        if (qedOut) {
          if (kVal === 3) {
            qedOut.textContent = "SETTLED AT 6 (ALL 32,768 K_6 COLORINGS HAVE ≥ 2 K_3)";
          } else if (kVal === 4) {
            qedOut.textContent = "SETTLED AT 18 (PALEY SRG(17, 8, 3, 4) HAS 0 MONO K_4)";
          } else if (kVal === 5) {
            qedOut.textContent = "OPEN FINITE WINDOW [43, 46] · BASE [√2, 4 − ε]";
          } else {
            qedOut.textContent = `OPEN ASYMPTOTIC GAP (k = ${kVal}) · BASE [√2, 4 − ε]`;
          }
        }
        if (qedBox) qedBox.setAttribute("data-alert", kVal <= 4 ? "false" : "true");

        const floorCurve = document.getElementById("tp-m15-floor-curve");
        const floorBar = document.getElementById("tp-m15-floor-bar");
        const ceilBar = document.getElementById("tp-m15-ceil-bar");
        const m15Pt = document.getElementById("tp-m15-point");
        const m15Status = document.getElementById("tp-m15-status-lbl");
        const cx = 60 + (kVal - 3) * 38;
        const mapLogH = (val) => Math.max(10, Math.min(154, Math.round((Math.log10(Math.max(2.0, val)) / 4.75) * 154)));
        if (floorCurve) {
          const dPts = [];
          for (let kIt = 3; kIt <= 10; kIt++) {
            const xIt = 60 + (kIt - 3) * 38;
            const yIt = 184 - mapLogH(floorForK(kIt));
            dPts.push(`${kIt === 3 ? "M" : "L"} ${xIt} ${yIt}`);
          }
          floorCurve.setAttribute("d", dPts.join(" "));
        }
        const hFloor = mapLogH(floorVal);
        const hCeil = mapLogH(esBinom);
        if (floorBar) {
          floorBar.setAttribute("x", String(cx - 10));
          floorBar.setAttribute("y", String(184 - hFloor));
          floorBar.setAttribute("height", String(hFloor));
        }
        if (ceilBar) {
          ceilBar.setAttribute("x", String(cx + 9));
          ceilBar.setAttribute("y", String(184 - hCeil));
          ceilBar.setAttribute("height", String(hCeil));
        }
        if (m15Pt) {
          m15Pt.setAttribute("cx", String(cx));
          m15Pt.setAttribute("cy", String(184 - hFloor));
        }
        if (m15Status) {
          m15Status.textContent = `k = ${kVal}, p = ${pVal.toFixed(2)}: floor ≥ ${floorVal} · C(${2 * kVal - 2},${kVal - 1}) = ${esBinom.toLocaleString("en-US")}`;
        }
        if (barrierOut) syncSvgStageTelemetry("m15", barrierOut.textContent);
        return;
      }

      if (slug === "m16") {
        // Folio M.16: Three-Term Arithmetic Progressions, Base-(2d-1) Behrend Shells & Odd-Modulus Cyclic DFT.
        const dRaw = parseFloat(mathPrimeInput.value);
        const mRaw = parseFloat(mathClauseInput.value);
        const dVal = Number.isFinite(dRaw) ? Math.max(2, Math.min(8, Math.round(dRaw))) : 5;
        const mVal = Number.isFinite(mRaw) ? Math.max(2, Math.min(6, Math.round(mRaw))) : 4;
        if (pLabel) pLabel.textContent = `d = ${dVal}`;
        if (cLabel) cLabel.textContent = `m = ${mVal}`;
        if (inlineP) inlineP.textContent = `d = ${dVal}`;

        const maxSingle = (dVal - 1) * (dVal - 1);
        const maxSum = mVal * maxSingle;
        let dp = new Array(maxSum + 1).fill(0n);
        dp[0] = 1n;
        for (let step = 0; step < mVal; step++) {
          const nxt = new Array(maxSum + 1).fill(0n);
          for (let cur = 0; cur <= maxSum; cur++) {
            const ways = dp[cur];
            if (ways === 0n) continue;
            for (let c = 0; c < dVal; c++) {
              nxt[cur + c * c] += ways;
            }
          }
          dp = nxt;
        }
        let modalR2 = 0;
        let modalSize = 0n;
        for (let r2 = 0; r2 <= maxSum; r2++) {
          if (dp[r2] > modalSize) {
            modalSize = dp[r2];
            modalR2 = r2;
          }
        }
        const totalGrid = BigInt(dVal) ** BigInt(mVal);
        const numShells = BigInt(maxSum + 1);
        const pigeonFloor = (totalGrid + numShells - 1n) / numShells;
        const radix = 2 * dVal - 1;
        const ambientN = BigInt(radix) ** BigInt(mVal);

        // Exact shifted base-3 {0, 1} Cantor count in {1, ..., ambientN} (digits of n - 1 in {0, 1})
        const trits = [];
        let tmp = ambientN - 1n;
        while (tmp > 0n) {
          trits.push(Number(tmp % 3n));
          tmp /= 3n;
        }
        trits.reverse();
        let cantorCount = 0n;
        let tight = true;
        const kTrits = trits.length;
        for (let idx = 0; idx < kTrits; idx++) {
          const rem = BigInt(kTrits - idx - 1);
          const tr = trits[idx];
          if (tr === 0) {
            continue;
          } else if (tr === 1) {
            cantorCount += 1n << rem;
          } else {
            cantorCount += 1n << (rem + 1n);
            tight = false;
            break;
          }
        }
        if (tight) cantorCount += 1n;

        const fmtBig = (b) => b.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
        if (barrierOut) {
          barrierOut.textContent = `|B(${dVal}, ${mVal})| = ${fmtBig(modalSize)} on R*² = ${modalR2} (in N = ${fmtBig(ambientN)}, base ${radix})`;
        }
        if (fluxOut) {
          fluxOut.textContent = `Pigeonhole ≥ ${fmtBig(pigeonFloor)} (${fmtBig(totalGrid)} / ${numShells.toString()} shells) · Cantor C_3(${fmtBig(ambientN)}) = ${fmtBig(cantorCount)}`;
        }
        if (ethOut) {
          ethOut.textContent = "r_3(9) = 5, r_3(14) = 8, r_3(20) = 9, r_3(24) = 10 · max |Â(r)| = 5.15 at N = 20 (M = 41)";
        }
        if (qedOut) {
          qedOut.textContent = "OPEN EXPONENT GAP β ∈ [1/9, 1/2] · FINITE CROSSOVER REGIME";
        }
        if (qedBox) qedBox.setAttribute("data-alert", "true");

        const shellCurve = document.getElementById("tp-m16-shell-curve");
        const pigeonLine = document.getElementById("tp-m16-pigeon-line");
        const shellBar = document.getElementById("tp-m16-shell-bar");
        const cantorBar = document.getElementById("tp-m16-cantor-bar");
        const m16Pt = document.getElementById("tp-m16-point");
        const m16Status = document.getElementById("tp-m16-status-lbl");

        const maxRef = Math.max(Number(cantorCount), Number(modalSize), 4);
        const logDenom = Math.log10(maxRef + 1.0);
        const mapH = (valNum) => Math.max(6, Math.min(144, Math.round((Math.log10(Math.max(1.0, valNum) + 1.0) / Math.max(0.6, logDenom)) * 140)));

        if (shellCurve) {
          const pts = [];
          for (let r2 = 0; r2 <= maxSum; r2++) {
            const xCoord = Math.round(56 + (maxSum > 0 ? (r2 / maxSum) : 0) * 244);
            const hVal = dp[r2] > 0n ? mapH(Number(dp[r2])) : 2;
            pts.push(`${r2 === 0 ? "M" : "L"} ${xCoord} ${184 - hVal}`);
          }
          shellCurve.setAttribute("d", pts.join(" "));
        }
        const hModal = mapH(Number(modalSize));
        const hPigeon = mapH(Number(pigeonFloor));
        const hCantor = mapH(Number(cantorCount));
        const modalX = Math.round(56 + (maxSum > 0 ? (modalR2 / maxSum) : 0.35) * 244);

        if (pigeonLine) {
          pigeonLine.setAttribute("y1", String(184 - hPigeon));
          pigeonLine.setAttribute("y2", String(184 - hPigeon));
        }
        if (shellBar) {
          shellBar.setAttribute("x", String(modalX - 9));
          shellBar.setAttribute("y", String(184 - hModal));
          shellBar.setAttribute("height", String(hModal));
        }
        if (cantorBar) {
          cantorBar.setAttribute("y", String(184 - hCantor));
          cantorBar.setAttribute("height", String(hCantor));
        }
        if (m16Pt) {
          m16Pt.setAttribute("cx", String(modalX));
          m16Pt.setAttribute("cy", String(184 - hModal));
        }
        if (m16Status) {
          m16Status.textContent = `d = ${dVal}, m = ${mVal} (b = ${radix}): |B| = ${fmtBig(modalSize)} at R*² = ${modalR2} · C_3 = ${fmtBig(cantorCount)}`;
        }
        if (barrierOut) syncSvgStageTelemetry("m16", barrierOut.textContent);
        return;
      }
      if (slug === "m17") {
        // Folio M.17: Hadwiger-Nelson chromatic number of the plane.
        // Constants match skills/math/m17/verify_m17_plane_chromatic.py, which fails if they drift.
        const M17_HEX_GAP_RATIO = 1.322876; // sqrt(7) / 2
        const M17_D_MIN = 0.755929; // 2 / sqrt(7)
        const M17_THETA_STAR_DEG = 33.557310; // 2 * arcsin(1 / (2 * sqrt(3)))
        const dTile = parseFloat(mathPrimeInput.value);
        const thetaDeg = parseFloat(mathClauseInput.value);
        const dSame = M17_HEX_GAP_RATIO * dTile;
        const marginIn = 1.0 - dTile;
        const marginSame = dSame - 1.0;
        const margin = Math.min(marginIn, marginSame);
        const valid7 = dTile < 1.0 && dSame > 1.0;
        const chordLen = 2.0 * Math.sqrt(3.0) * Math.sin(((thetaDeg * Math.PI) / 180.0) / 2.0);
        const chordDelta = Math.abs(chordLen - 1.0);
        const regimeText = valid7
          ? "Valid 7-Coloring"
          : (dTile >= 1.0 ? "Unit Pair Inside One Tile" : "Same-Color Clash Across Tiles");

        if (pLabel) pLabel.textContent = `d = ${dTile.toFixed(2)}`;
        if (cLabel) cLabel.textContent = `θ = ${thetaDeg.toFixed(2)}°`;
        if (inlineP) inlineP.textContent = `d = ${dTile.toFixed(2)}`;
        if (barrierOut) {
          barrierOut.textContent = `d_same = ${dSame.toFixed(4)} (d_in = ${dTile.toFixed(4)} · ratio √7/2 = 1.3229)`;
        }
        if (fluxOut) {
          const sign = margin >= 0 ? "+" : "";
          fluxOut.textContent = `Margin ${sign}${margin.toFixed(4)} · ${regimeText} (window ${M17_D_MIN.toFixed(4)} < d < 1.0000)`;
        }
        if (ethOut) {
          const lockLbl = chordDelta < 0.005
            ? "unit edge closed"
            : (chordLen < 1.0 ? "tips inside 1" : (thetaDeg < 59.5 ? "tips apart, 12 3-col." : "tips apart"));
          ethOut.textContent = `L_tip(${thetaDeg.toFixed(2)}°) = ${chordLen.toFixed(4)} (${lockLbl} · θ* = ${M17_THETA_STAR_DEG.toFixed(4)}°)`;
        }
        if (qedOut) {
          qedOut.textContent = "Fixed Text · Moser (7v, 11e, 384 4-col.) · Golomb (10v, 18e, 2,280 4-col.) · Open χ(ℝ²) ∈ {5, 6, 7}";
        }
        if (qedBox) qedBox.setAttribute("data-alert", valid7 ? "false" : "true");

        const mapBarH = (val) => Math.max(8, Math.min(130, Math.round((val / 1.8) * 124)));
        const hIn = mapBarH(dTile);
        const hSame = mapBarH(dSame);
        const hChord = mapBarH(chordLen);
        const dinBar = document.getElementById("tp-m17-din-bar");
        const dsameBar = document.getElementById("tp-m17-dsame-bar");
        const chordBar = document.getElementById("tp-m17-chord-bar");
        const dinLbl = document.getElementById("tp-m17-din-lbl");
        const dsameLbl = document.getElementById("tp-m17-dsame-lbl");
        const chordLbl = document.getElementById("tp-m17-chord-lbl");
        const m17Status = document.getElementById("tp-m17-status-lbl");
        if (dinBar) {
          dinBar.setAttribute("y", String(176 - hIn));
          dinBar.setAttribute("height", String(hIn));
        }
        if (dsameBar) {
          dsameBar.setAttribute("y", String(176 - hSame));
          dsameBar.setAttribute("height", String(hSame));
        }
        if (chordBar) {
          chordBar.setAttribute("y", String(176 - hChord));
          chordBar.setAttribute("height", String(hChord));
        }
        if (dinLbl) {
          dinLbl.setAttribute("y", String(170 - hIn));
          dinLbl.textContent = dTile.toFixed(4);
        }
        if (dsameLbl) {
          dsameLbl.setAttribute("y", String(170 - hSame));
          dsameLbl.textContent = dSame.toFixed(4);
        }
        if (chordLbl) {
          chordLbl.setAttribute("y", String(170 - hChord));
          chordLbl.textContent = chordLen.toFixed(4);
        }
        if (m17Status) {
          m17Status.textContent = `d = ${dTile.toFixed(2)} · d_same = ${dSame.toFixed(4)} · ${regimeText} · L_tip = ${chordLen.toFixed(4)}`;
        }
        if (barrierOut) syncSvgStageTelemetry("m17", barrierOut.textContent);
        return;
      }
      if (slug === "m18") {
        // Folio M.18: Erdos distinct distances on square grid S_m vs clipped Eisenstein hexagon H_R.
        // Exact integer quadratic norms match skills/math/m18/verify_m18_distinct_distances.py.
        const mRaw = parseFloat(mathPrimeInput.value);
        const rRaw = parseFloat(mathClauseInput.value);
        const mSide = Number.isFinite(mRaw) ? Math.max(2, Math.min(20, Math.round(mRaw))) : 6;
        const rHex = Number.isFinite(rRaw) ? Math.max(1, Math.min(10, Math.round(rRaw))) : 3;

        const sqSet = new Set();
        const rhombSet = new Set();
        for (let dx = -(mSide - 1); dx <= mSide - 1; dx++) {
          for (let dy = -(mSide - 1); dy <= mSide - 1; dy++) {
            if (dx === 0 && dy === 0) continue;
            if (dx >= 0 && dy >= 0) {
              sqSet.add(dx * dx + dy * dy);
            }
            rhombSet.add(dx * dx + dx * dy + dy * dy);
          }
        }
        const hexSet = new Set();
        const maxDiff = 2 * rHex;
        for (let da = -maxDiff; da <= maxDiff; da++) {
          for (let db = -maxDiff; db <= maxDiff; db++) {
            if (da === 0 && db === 0) continue;
            if (Math.abs(da + db) <= maxDiff) {
              hexSet.add(da * da + da * db + db * db);
            }
          }
        }

        const nSq = mSide * mSide;
        const dSq = sqSet.size;
        const dRhomb = rhombSet.size;
        const sqRatio = (dSq * Math.sqrt(Math.log(nSq))) / nSq;
        const twoCircleFloor = nSq === 2 ? 1 : Math.ceil(Math.sqrt((nSq - 2) / 2.0));

        const nHex = 3 * rHex * (rHex + 1) + 1;
        const dHex = hexSet.size;
        const hexRatio = (dHex * Math.sqrt(Math.log(nHex))) / nHex;

        const lnHex = Math.log(nHex);
        const sqrtLnHex = Math.sqrt(lnHex);
        const szekelyCurve = Math.pow(nHex, 0.8);
        const gkCurve = nHex / lnHex;

        if (pLabel) pLabel.textContent = `m = ${mSide}`;
        if (cLabel) cLabel.textContent = `R = ${rHex}`;
        if (inlineP) inlineP.textContent = `m = ${mSide}`;
        if (barrierOut) {
          barrierOut.textContent = `S_${mSide} (${nSq} pts): D_sq = ${dSq} · D_sq √(ln n)/n = ${sqRatio.toFixed(4)} · floor ⌈√((n−2)/2)⌉ = ${twoCircleFloor}`;
        }
        if (fluxOut) {
          fluxOut.textContent = `H_${rHex} (${nHex} pts): D_hex = ${dHex} · D_hex √(ln n)/n = ${hexRatio.toFixed(4)} (unclipped ${mSide}×${mSide} rhombus: ${dRhomb})`;
        }
        if (ethOut) {
          ethOut.textContent = `c = 1 curves (n = ${nHex}): n^(4/5) = ${szekelyCurve.toFixed(4)} · n/ln n = ${gkCurve.toFixed(4)} · √(ln n) = ${sqrtLnHex.toFixed(4)}`;
        }
        if (qedOut) {
          qedOut.textContent = "Fixed Text · S_3 lift: 968 rot. + 280 trans. = 1,248 quads · Ω(n/log n) vs. O(n/√log n)";
        }
        if (qedBox) qedBox.setAttribute("data-alert", hexRatio < sqRatio ? "false" : "true");

        const barScale = Math.max(45.0, dSq, dHex, dRhomb, gkCurve);
        const mapBarH = (val) => Math.max(8, Math.min(132, Math.round((val / barScale) * 124)));
        const hSq = mapBarH(dSq);
        const hHex = mapBarH(dHex);
        const hRhomb = mapBarH(dRhomb);
        const hGk = mapBarH(gkCurve);
        const sqBar = document.getElementById("tp-m18-sq-bar");
        const hexBar = document.getElementById("tp-m18-hex-bar");
        const rhombBar = document.getElementById("tp-m18-rhomb-bar");
        const gkBar = document.getElementById("tp-m18-gk-bar");
        const sqLbl = document.getElementById("tp-m18-sq-lbl");
        const hexLbl = document.getElementById("tp-m18-hex-lbl");
        const rhombLbl = document.getElementById("tp-m18-rhomb-lbl");
        const gkLbl = document.getElementById("tp-m18-gk-lbl");
        const m18Status = document.getElementById("tp-m18-status-lbl");
        if (sqBar) {
          sqBar.setAttribute("y", String(176 - hSq));
          sqBar.setAttribute("height", String(hSq));
        }
        if (hexBar) {
          hexBar.setAttribute("y", String(176 - hHex));
          hexBar.setAttribute("height", String(hHex));
        }
        if (rhombBar) {
          rhombBar.setAttribute("y", String(176 - hRhomb));
          rhombBar.setAttribute("height", String(hRhomb));
        }
        if (gkBar) {
          gkBar.setAttribute("y", String(176 - hGk));
          gkBar.setAttribute("height", String(hGk));
        }
        if (sqLbl) {
          sqLbl.setAttribute("y", String(170 - hSq));
          sqLbl.textContent = String(dSq);
        }
        if (hexLbl) {
          hexLbl.setAttribute("y", String(170 - hHex));
          hexLbl.textContent = String(dHex);
        }
        if (rhombLbl) {
          rhombLbl.setAttribute("y", String(170 - hRhomb));
          rhombLbl.textContent = String(dRhomb);
        }
        if (gkLbl) {
          gkLbl.setAttribute("y", String(170 - hGk));
          gkLbl.textContent = gkCurve.toFixed(2);
        }
        if (m18Status) {
          m18Status.textContent = `S_${mSide} (${nSq} pts): ${dSq} spans · H_${rHex} (${nHex} pts): ${dHex} spans · ${mSide}×${mSide} rhombus: ${dRhomb} spans`;
        }
        if (barrierOut) syncSvgStageTelemetry("m18", barrierOut.textContent);
        return;
      }

      if (slug === "m10") {
        // Folio M.10: Simplicial Filtration Scale epsilon in [15.0, 140.0] nm (step 5.0, t = 2*epsilon)
        // across three fixed schematic H_1 teaching bars ([38, 116], [48, 96], [60, 72] nm), paired with
        // dimensionless display jitter index sigma in [0.02, 0.35] (never equated to nanometers).
        const langAttr = (document.documentElement && document.documentElement.getAttribute("lang")) || "en";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const eRaw = parseFloat(mathPrimeInput.value);
        const sRaw = parseFloat(mathClauseInput.value);
        const roundHalfUp = (val) => Math.floor(val + 0.5);
        const eStep = Number.isFinite(eRaw) ? roundHalfUp((eRaw - 15.0) / 5.0) : 10;
        const epsNm = Math.max(15.0, Math.min(140.0, 15.0 + 5.0 * eStep));
        const sigCent = Number.isFinite(sRaw) ? Math.max(2, Math.min(35, roundHalfUp(sRaw * 100.0))) : 8;
        const epsStr = epsNm.toFixed(1);
        const diamStr = (2.0 * epsNm).toFixed(1);
        const sigStr = (sigCent < 10 ? `0.0${sigCent}` : `0.${sigCent}`);

        const pCap = document.querySelector('label[for="tp-math-prime"] span:first-child');
        if (pCap) {
          pCap.textContent = isEs ? "Escala de Filtración Simplicial" : "Simplicial Filtration Scale";
        }
        const cCap = document.querySelector('label[for="tp-math-clause"] span:first-child');
        if (cCap) {
          cCap.textContent = isEs ? "Ruido de Perturbación" : "Point-Cloud Perturbation Noise";
        }
        if (pLabel) pLabel.textContent = `${epsStr} nm`;
        if (cLabel) cLabel.textContent = `σ = ${sigStr}`;
        if (inlineP) {
          inlineP.textContent = isEs
            ? `Escala de filtración simplicial = ${epsStr} nm`
            : `Simplicial Filtration Scale = ${epsStr} nm`;
          if (inlineP.getAttribute("role") === "slider") {
            inlineP.setAttribute("aria-valuenow", epsStr);
            inlineP.setAttribute(
              "aria-valuetext",
              isEs
                ? `Escala de filtración simplicial épsilon = ${epsStr} nanómetros`
                : `Simplicial filtration scale epsilon = ${epsStr} nanometers`
            );
          }
        }

        const bars = [
          [38.0, 116.0, "tp-m10-h1-bar-main"],
          [48.0, 96.0, "tp-m10-h1-bar-mid"],
          [60.0, 72.0, "tp-m10-h1-bar-short"],
        ];
        let activeCount = 0;
        for (let bIdx = 0; bIdx < bars.length; bIdx += 1) {
          const [bStart, bEnd, elId] = bars[bIdx];
          const isActive = epsNm >= bStart && epsNm < bEnd;
          if (isActive) activeCount += 1;
          const barEl = document.getElementById(elId);
          if (barEl) barEl.setAttribute("stroke-opacity", isActive ? "1" : "0.38");
        }
        const scanXPx = (roundHalfUp((380.0 + 1.96 * (epsNm - 15.0)) * 10.0) / 10.0).toFixed(1);
        const scanLine = document.getElementById("tp-m10-eps-scan");
        if (scanLine) {
          scanLine.setAttribute("x1", scanXPx);
          scanLine.setAttribute("x2", scanXPx);
        }

        const r0Text = isEs
          ? "Texto fijo · β₀ = 1 · β₁ = 3 · β₂ = 0 · χ = 7 − 10 + 1 = −2"
          : "Fixed Text · β₀ = 1 · β₁ = 3 · β₂ = 0 · χ = 7 − 10 + 1 = −2";
        const r1Text = isEs
          ? `ε = ${epsStr} nm (t = ${diamStr} nm) · ${activeCount}/3 barras H₁ esquemáticas activas ([38, 116] nm)`
          : `ε = ${epsStr} nm (t = ${diamStr} nm) · ${activeCount}/3 schematic H₁ bars active ([38, 116] nm)`;
        const r2Text = isEs
          ? `σ = ${sigStr} (índice adimensional; d_B ≤ ||f − g||_∞ exige unidades iguales)`
          : `σ = ${sigStr} (dimensionless display index; d_B ≤ ||f − g||_∞ needs matching units)`;
        const r3Text = isEs
          ? "Texto fijo · MODELO EXPLICATIVO · NO ES MÉTODO DE DISEÑO"
          : "Fixed Text · EXPLANATORY MODEL · NOT A DESIGN METHOD";

        if (barrierOut) barrierOut.textContent = r0Text;
        if (fluxOut) fluxOut.textContent = r1Text;
        if (ethOut) ethOut.textContent = r2Text;
        if (qedOut) qedOut.textContent = r3Text;
        if (qedBox) qedBox.setAttribute("data-alert", "false");

        const svgStage = document.getElementById("tp-m10-svg-stage");
        if (svgStage) {
          svgStage.setAttribute(
            "aria-label",
            isEs
              ? "2-esqueleto bandera combinatorio abstracto de 7 vértices (|V|=7, |E|=10, |F|=1, beta_0=1, beta_1=3, chi=-2) y código de barras esquemático H0/H1 (ilustración, no datos)"
              : "Abstract combinatorial 7-vertex flag 2-skeleton (|V|=7, |E|=10, |F|=1, beta_0=1, beta_1=3, chi=-2) and schematic H0/H1 persistence barcode diagram (illustration, not data)"
          );
        }
        const leftHead = document.getElementById("tp-m10-svg-left-head");
        if (leftHead) {
          leftHead.textContent = isEs
            ? "2-Esqueleto Bandera, 7 Vértices (|V|=7, |E|=10, |F|=1)"
            : "7-Vertex Flag 2-Skeleton (|V|=7, |E|=10, |F|=1)";
        }
        const bettiText = document.getElementById("tp-m10-svg-betti-text");
        if (bettiText) {
          bettiText.textContent = isEs
            ? "Invariantes fijos: β₀ = 1 · β₁ = 3 ciclos · χ = −2"
            : "Fixed Invariants: β₀ = 1 · β₁ = 3 Loops · χ = −2";
        }
        const rightHead = document.getElementById("tp-m10-svg-right-head");
        if (rightHead) {
          rightHead.textContent = isEs
            ? "Código de Barras Esquemático (Eje [15, 140] nm)"
            : "Schematic Barcode ([15, 140] nm Teaching Axis)";
        }
        const barNote = document.getElementById("tp-m10-svg-bar-note");
        if (barNote) {
          barNote.textContent = isEs
            ? "Barra H₁: [38, 116] nm (ilustrativa)"
            : "H₁ bar: [38, 116] nm (illustrative)";
        }
        const stabText = document.getElementById("tp-m10-stab-text");
        if (stabText) {
          stabText.textContent = isEs
            ? `ε=${epsStr} nm (${activeCount}/3) · d_B ≤ ||f−g||_∞ (ilustración, no datos)`
            : `ε=${epsStr} nm (${activeCount}/3) · d_B ≤ ||f−g||_∞ (illustration, not data)`;
        }
        syncSvgStageTelemetry("m10", `${r1Text} · σ = ${sigStr}`);
        return;
      }

      if (slug === "m11") {
        // Folio M.11: Euclidean delta-tube direction scaling (unit cylinder diameter delta in [0.005, 0.100])
        // and Riemann zeta zero-density exponents c(sigma)*(1 - sigma) (o(1) omitted) for sigma in [0.52, 0.98].
        const langAttr = (document.documentElement && document.documentElement.getAttribute("lang")) || "en";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const dRaw = parseFloat(mathPrimeInput.value);
        const sRaw = parseFloat(mathClauseInput.value);
        const dMilli = Number.isFinite(dRaw) ? Math.max(5, Math.min(100, Math.round(dRaw * 1000))) : 20;
        const sCent = Number.isFinite(sRaw) ? Math.max(52, Math.min(98, Math.round(sRaw * 100))) : 75;
        const delta = dMilli / 1000.0;
        const sigma = sCent / 100.0;
        const dStr = delta.toFixed(3);
        const sStr = sigma.toFixed(2);

        if (pLabel) pLabel.textContent = `δ = ${dStr}`;
        if (cLabel) cLabel.textContent = `σ = ${sStr}`;
        if (inlineP) {
          inlineP.textContent = `δ = ${dStr}`;
          inlineP.setAttribute("aria-valuenow", dStr);
          inlineP.setAttribute(
            "aria-valuetext",
            isEs ? `Ancho del tubo de Kakeya δ = ${dStr}` : `Kakeya tube width δ = ${dStr}`
          );
        }

        const fmtComma = (num) => Math.floor(num).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
        const dirScale = Math.floor(1000000 / (dMilli * dMilli));
        const slabVol = Math.PI * delta;

        const oneMinusS = (100 - sCent) / 100.0;
        const twoMinusS = (200 - sCent) / 100.0;
        const eGm = (30.0 * oneMinusS) / 13.0;
        const eIng = (3.0 * oneMinusS) / twoMinusS;
        const eHux = (12.0 * oneMinusS) / 5.0;
        const eBest = Math.min(eIng, eGm);
        const regime = sCent < 70 ? "Ingham < GM" : sCent === 70 ? "Ingham = GM" : "GM < Ingham";

        const r0Text = isEs
          ? `δ = ${dStr}: ⌊1/δ²⌋ = ${fmtComma(dirScale)} dirs · placa 2D πδ = ${slabVol.toFixed(4)} · dim_H = 3 (preprint)`
          : `δ = ${dStr}: ⌊1/δ²⌋ = ${fmtComma(dirScale)} dirs · 2D slab πδ = ${slabVol.toFixed(4)} · dim_H = 3 (preprint)`;
        const r1Text = `σ = ${sStr}: GM ${eGm.toFixed(4)} · Ingham ${eIng.toFixed(4)} · Huxley ${eHux.toFixed(4)} (${regime})`;
        if (barrierOut) barrierOut.textContent = r0Text;
        if (fluxOut) fluxOut.textContent = r1Text;
        if (ethOut) {
          ethOut.textContent = isEs
            ? "Texto fijo · longitud x^(17/30+o(1)), 17/30 ≈ 0.5667 (resumen de Guth–Maynard)"
            : "Fixed Text · length x^(17/30+o(1)), 17/30 ≈ 0.5667 (Guth–Maynard abstract)";
        }
        if (qedOut) {
          qedOut.textContent = isEs
            ? "Texto fijo · No listado en el README de anthropics/formal-math (leído 2026-11-14)"
            : "Fixed Text · Not listed in anthropics/formal-math README (read 2026-11-14)";
        }
        if (qedBox) qedBox.setAttribute("data-alert", "false");

        const tubeW = (1.1 + 28.0 * delta).toFixed(2);
        for (let tIdx = 1; tIdx <= 6; tIdx += 1) {
          const tLine = document.getElementById(`tp-m11-tube-${tIdx}`);
          if (tLine) tLine.setAttribute("stroke-width", tubeW);
        }
        const tubeRing = document.getElementById("tp-m11-tube-ring");
        if (tubeRing) tubeRing.setAttribute("r", (8.0 + 120.0 * delta).toFixed(1));
        const tubeText = document.getElementById("tp-m11-tube-text");
        if (tubeText) {
          tubeText.textContent = `δ = ${dStr} · ⌊1/δ²⌋ = ${fmtComma(dirScale)} dirs · dim_H = 3 (preprint)`;
        }

        const xSvg = (366.0 + 560.0 * (sigma - 0.5)).toFixed(1);
        const ySvg = (166.0 - 100.0 * eBest).toFixed(1);
        const sigmaLine = document.getElementById("tp-m11-sigma-line");
        if (sigmaLine) {
          sigmaLine.setAttribute("x1", xSvg);
          sigmaLine.setAttribute("x2", xSvg);
        }
        const sigmaPt = document.getElementById("tp-m11-sigma-pt");
        if (sigmaPt) {
          sigmaPt.setAttribute("cx", xSvg);
          sigmaPt.setAttribute("cy", ySvg);
          sigmaPt.setAttribute("fill", sCent < 70 ? "var(--tp-prussian)" : "var(--tp-verdigris)");
        }
        const expText = document.getElementById("tp-m11-exp-text");
        if (expText) {
          expText.textContent = isEs
            ? `σ = ${sStr} · Envolvente min(Ingham, GM) = ${eBest.toFixed(4)} (${regime}) · Ilustración, no datos`
            : `σ = ${sStr} · Envelope min(Ingham, GM) = ${eBest.toFixed(4)} (${regime}) · Illustration, not data`;
        }
        syncSvgStageTelemetry("m11", `${r0Text} · ${r1Text}`);
        return;
      }
    };
    mathPrimeInput.addEventListener("input", updateMath);
    mathClauseInput.addEventListener("input", updateMath);
    const refreshBilingualMath = () => {
      const active = getActiveSlug() || "m01";
      if (active === "m01" || active === "m06" || active === "m09" || active === "m10" || active === "m11" || active === "m13") updateMath();
    };
    if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      const prevFn = MATH_LANG_LISTENERS.get(window);
      if (prevFn && typeof window.removeEventListener === "function") {
        window.removeEventListener("tp-lang-change", prevFn);
      }
      window.addEventListener("tp-lang-change", refreshBilingualMath);
      MATH_LANG_LISTENERS.set(window, refreshBilingualMath);
    }
    const mathDocEl = (scope?.ownerDocument || document)?.documentElement;
    if (typeof MutationObserver === "function" && mathDocEl && mathDocEl.nodeType === 1) {
      const prevObs = MATH_LANG_OBSERVERS.get(mathDocEl);
      if (prevObs && typeof prevObs.disconnect === "function") {
        prevObs.disconnect();
      }
      const obs = new MutationObserver(refreshBilingualMath);
      obs.observe(mathDocEl, { attributes: true, attributeFilter: ["lang"] });
      MATH_LANG_OBSERVERS.set(mathDocEl, obs);
    }
    if ((getActiveSlug() || "m01") === "m01" || getActiveSlug() === "m02" || getActiveSlug() === "m03" || getActiveSlug() === "m04" || getActiveSlug() === "m06" || getActiveSlug() === "m07" || getActiveSlug() === "m08" || getActiveSlug() === "m09" || getActiveSlug() === "m10" || getActiveSlug() === "m11" || getActiveSlug() === "m13" || getActiveSlug() === "m14" || getActiveSlug() === "m15" || getActiveSlug() === "m16" || getActiveSlug() === "m17" || getActiveSlug() === "m18") updateMath();
  }

  // 5. Engineering Stokes-Brinkman (E.01), Acoustic Metamaterials (E.03) & Enthalpy Cores (E.04)
  const engPhiInput = document.getElementById("tp-eng-phi");
  const engRadiusInput = document.getElementById("tp-eng-radius");
  if (engPhiInput && engRadiusInput && engPhiInput.dataset.bound !== "true") {
    engPhiInput.dataset.bound = "true";
    const updateEng = () => {
      const slug = getActiveSlug() || "e01";
      const p0 = parseFloat(engPhiInput.value);
      const p1 = parseFloat(engRadiusInput.value);
      const v0 = Number.isFinite(p0) ? p0 : 0.72;
      const v1 = Number.isFinite(p1) ? p1 : 12.0;

      const phiLabel = document.getElementById("tp-eng-phi-val");
      const radLabel = document.getElementById("tp-eng-radius-val");
      const inlinePhi = document.getElementById("tp-inline-phi");
      const kappaOut = document.getElementById("tp-readout-kappa");
      const deffOut = document.getElementById("tp-readout-deff");
      const outR2 = document.getElementById("tp-readout-eng-r2");
      const percBox = document.getElementById("tp-readout-perc-box");
      const percOut = document.getElementById("tp-readout-perc");
      const engPoint = document.getElementById("tp-svg-eng-point");

      if (slug === "e03") {
        // Reduced model of Folio E.03 (illustrative explanation, not an acoustic or structural design method):
        // Dry air near 20 °C (ν = 1.516e-5 m²/s) gives δ_v(f) = 1000 * √(ν / (π f)) mm (0.174 mm at 160 Hz);
        // fixed cavity resonance f_0 = 160 Hz with assumed surrogates Re(Z_s/Z_0) = 1.04 / (r_neck / 0.65)^1.35
        // and Im(Z_s/Z_0) = 4.0 * (f / 160 − 160 / f), giving normal-incidence absorption α = 1 − |R|².
        const fHz = !Number.isNaN(p0) ? Math.min(400.0, Math.max(80.0, p0)) : 160.0;
        const rNeck = !Number.isNaN(p1) ? Math.min(2.50, Math.max(0.20, p1)) : 0.65;
        const fInt = Math.round(fHz);
        if (phiLabel) phiLabel.textContent = `${fInt} Hz`;
        if (radLabel) radLabel.textContent = `${rNeck.toFixed(2)} mm`;
        if (inlinePhi) {
          const inlineText = `Drive Frequency = ${fInt} Hz`;
          inlinePhi.textContent = inlineText;
          inlinePhi.setAttribute("aria-valuenow", String(fInt));
          inlinePhi.setAttribute("aria-valuetext", inlineText);
        }
        const NU_AIR = 1.516e-5;
        const dv = Math.sqrt(NU_AIR / (Math.PI * fInt)) * 1000.0;
        const rRatio = rNeck / 0.65;
        const reZ = 1.04 / Math.pow(rRatio, 1.35);
        const imZ = 4.0 * (fInt / 160.0 - 160.0 / fInt);
        const rSq = ((reZ - 1.0) * (reZ - 1.0) + imZ * imZ) / ((reZ + 1.0) * (reZ + 1.0) + imZ * imZ);
        const alphaP = 1.0 - rSq;
        const atRes = fInt === 160;
        const imSign = imZ >= -1e-9 ? "+" : "−";
        const imAbsStr = Math.abs(imZ).toFixed(2);
        const alphaBand = alphaP >= 0.90;
        const alphaStr = !alphaBand && alphaP.toFixed(4) === "0.9000" ? alphaP.toFixed(5) : alphaP.toFixed(4);
        const regimeText = alphaP >= 0.99
          ? "NEAR CRITICAL MATCH (α ≥ 0.99, model)"
          : alphaBand
            ? "HIGH-ABSORPTION BAND (0.90 ≤ α < 0.99, model)"
            : reZ > 1.0
              ? "OVERDAMPED OR DETUNED (α < 0.90, model)"
              : "UNDERDAMPED OR DETUNED (α < 0.90, model)";
        if (kappaOut) kappaOut.textContent = `${dv.toFixed(3)} mm (at ${fInt} Hz, model)`;
        if (deffOut) deffOut.textContent = `Z_s / Z_0 = ${reZ.toFixed(2)} ${imSign} ${imAbsStr} i (model${atRes ? ", at f_0" : ""})`;
        if (outR2) outR2.textContent = `α = ${alphaStr} (${alphaBand ? "≥ 0.90 model band" : "< 0.90 detuned, model"})`;
        if (percOut) percOut.textContent = regimeText;
        if (percBox) percBox.setAttribute("data-alert", alphaBand ? "false" : "true");

        const absCurve = document.getElementById("tp-svg-stage-1");
        if (absCurve) {
          const pts = [];
          for (let fSw = 80; fSw <= 400; fSw += 5) {
            const imSw = 4.0 * (fSw / 160.0 - 160.0 / fSw);
            const rSw = ((reZ - 1.0) * (reZ - 1.0) + imSw * imSw) / ((reZ + 1.0) * (reZ + 1.0) + imSw * imSw);
            const aSw = 1.0 - rSw;
            const xSw = 60.0 + ((fSw - 80.0) / 320.0) * 560.0;
            const ySw = 180.0 - 148.0 * aSw;
            pts.push(`${fSw === 80 ? "M" : "L"} ${xSw.toFixed(1)} ${ySw.toFixed(1)}`);
          }
          absCurve.setAttribute("d", pts.join(" "));
        }
        const opDot = document.getElementById("tp-e03-op-dot");
        if (opDot) {
          const xOp = 60.0 + ((fInt - 80.0) / 320.0) * 560.0;
          const yOp = 180.0 - 148.0 * alphaP;
          opDot.setAttribute("cx", xOp.toFixed(1));
          opDot.setAttribute("cy", yOp.toFixed(1));
          opDot.setAttribute("fill", alphaBand ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        const peakTxt = document.getElementById("tp-e03-peak-text");
        if (peakTxt) {
          peakTxt.textContent = `Model α(f) = ${alphaStr} at f = ${fInt} Hz (δ_v = ${dv.toFixed(3)} mm)`;
        }
        const statusTxt = document.getElementById("tp-e03-status-text");
        if (statusTxt) {
          statusTxt.textContent = `Z_s/Z_0 = ${reZ.toFixed(2)} ${imSign} ${imAbsStr}i · ${regimeText}`;
        }
        if (outR2) syncSvgStageTelemetry("e03", "Normal-Incidence Absorption (α): " + outR2.textContent);
        return;
      }
      if (slug === "e04") {
        // Folio E.04 balanced counter-current enthalpy recovery teaching model (C_r = 1, parity with
        // skills/engineering/e04/verify_e04_enthalpy_ntu.py; explanatory model, not an HVAC design method).
        const ntuS = Number.isFinite(p0) ? Math.min(12.0, Math.max(1.0, p0)) : 7.5;
        const ntuM = Number.isFinite(p1) ? Math.min(8.0, Math.max(0.5, p1)) : 3.85;
        const doc = scope?.ownerDocument || document;
        const langAttr = (doc?.documentElement?.getAttribute?.("lang") || "en").toLowerCase();
        const isEs = langAttr.startsWith("es");
        const ntuSStr = ntuS.toFixed(1);
        const ntuMStr = ntuM.toFixed(2);
        if (phiLabel) phiLabel.textContent = `NTU = ${ntuSStr}`;
        if (radLabel) radLabel.textContent = `NTU_m = ${ntuMStr}`;
        if (inlinePhi) {
          const inlineTxt = `NTU = ${ntuSStr}`;
          inlinePhi.textContent = inlineTxt;
          inlinePhi.setAttribute("aria-valuenow", ntuSStr);
          inlinePhi.setAttribute(
            "aria-valuetext",
            isEs
              ? `Unidades de transferencia sensible NTU igual a ${ntuSStr}`
              : `Sensible transfer units NTU equals ${ntuSStr}`
          );
        }
        const epsS = ntuS / (1.0 + ntuS);
        const epsL = ntuM / (1.0 + ntuM);
        const epsLRef = 3.85 / 4.85;
        const tFrost = -3.0 - 9.5 * (epsL / epsLRef);
        const fmtDegC = (tVal) => {
          const mag = Math.abs(tVal).toFixed(1);
          if (Number(mag) === 0) return mag;
          return tVal < 0.0 ? `−${mag}` : mag;
        };
        const epsSPct = (epsS * 100.0).toFixed(1);
        const epsLPct = (epsL * 100.0).toFixed(1);
        const tFrostStr = fmtDegC(tFrost);
        const r0Txt = isEs
          ? `${epsSPct}% (NTU = ${ntuSStr}, modelo)`
          : `${epsSPct}% (NTU = ${ntuSStr}, model)`;
        const r1Txt = isEs
          ? `${epsLPct}% (NTU_m = ${ntuMStr}, modelo)`
          : `${epsLPct}% (NTU_m = ${ntuMStr}, model)`;
        const r2Txt = isEs
          ? `${tFrostStr} °C (estimación lineal ilustrativa; −3.0 °C sólo sensible)`
          : `${tFrostStr} °C (illustrative linear estimate; −3.0 °C sensible-only)`;
        const r3Txt = isEs
          ? "FLUJO BALANCEADO C_r = 1 · MODELO EDUCATIVO (TEXTO FIJO)"
          : "BALANCED C_r = 1 · TEACHING MODEL (FIXED TEXT)";
        if (kappaOut) kappaOut.textContent = r0Txt;
        if (deffOut) deffOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (percOut) percOut.textContent = r3Txt;
        if (percBox) percBox.setAttribute("data-alert", "false");

        const mapX = (uVal) => 60.0 + (Math.min(12.0, Math.max(0.0, uVal)) / 12.0) * 560.0;
        const mapY = (eVal) => 185.0 - 152.0 * Math.min(1.0, Math.max(0.0, eVal));
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const ccCurve = findEl("tp-e04-cc-curve");
        if (ccCurve) {
          const pts = [];
          for (let idx = 0; idx <= 24; idx += 1) {
            const u = 0.5 * idx;
            const e = u / (1.0 + u);
            pts.push(`${idx === 0 ? "M" : "L"} ${mapX(u).toFixed(1)} ${mapY(e).toFixed(1)}`);
          }
          ccCurve.setAttribute("d", pts.join(" "));
        }
        const parCurve = findEl("tp-e04-par-curve");
        if (parCurve) {
          const pts = [];
          for (let idx = 0; idx <= 24; idx += 1) {
            const u = 0.5 * idx;
            const e = 0.5 * (1.0 - Math.exp(-2.0 * u));
            pts.push(`${idx === 0 ? "M" : "L"} ${mapX(u).toFixed(1)} ${mapY(e).toFixed(1)}`);
          }
          parCurve.setAttribute("d", pts.join(" "));
        }
        const sensDot = findEl("tp-e04-sens-dot");
        if (sensDot) {
          sensDot.setAttribute("cx", mapX(ntuS).toFixed(1));
          sensDot.setAttribute("cy", mapY(epsS).toFixed(1));
        }
        const latDot = findEl("tp-e04-lat-dot");
        if (latDot) {
          latDot.setAttribute("cx", mapX(ntuM).toFixed(1));
          latDot.setAttribute("cy", mapY(epsL).toFixed(1));
        }
        const sensTxt = findEl("tp-e04-sens-text");
        if (sensTxt) {
          sensTxt.textContent = isEs
            ? `Sensible a contracorriente ε_s = ${epsSPct}% (NTU = ${ntuSStr}, modelo)`
            : `Sensible Counter-Current ε_s = ${epsSPct}% (NTU = ${ntuSStr}, model)`;
        }
        const latTxt = findEl("tp-e04-lat-text");
        if (latTxt) {
          latTxt.textContent = isEs
            ? `Latente en membrana ε_l = ${epsLPct}% (NTU_m = ${ntuMStr}, modelo)`
            : `Latent Membrane ε_l = ${epsLPct}% (NTU_m = ${ntuMStr}, model)`;
        }
        const statusTxt = findEl("tp-e04-status-text");
        if (statusTxt) {
          statusTxt.textContent = isEs
            ? `Tope flujo paralelo ε_máx = 50.0% · Escarcha est. ${tFrostStr} °C (ilustrativo)`
            : `Parallel-Flow Ceiling ε_max = 50.0% · Frost Est. ${tFrostStr} °C (illustrative)`;
        }
        const svgTitle = findEl("tp-e04-svg-title");
        if (svgTitle) {
          svgTitle.textContent = isEs
            ? "Efectividad a contracorriente balanceada NTU / (1 + NTU) frente al tope de 50% en flujo paralelo de NTU 0 a 12"
            : "Balanced counter-current effectiveness NTU / (1 + NTU) versus 50% parallel-flow ceiling across NTU 0 to 12";
        }
        syncSvgStageTelemetry(
          "e04",
          isEs ? `Efectividad sensible (ε_s): ${r0Txt}` : `Sensible Effectiveness (ε_s): ${r0Txt}`
        );
        return;
      }
      if (slug === "e07") {
        // Reduced model of Folio E.07 (illustrative explanation, not a bridge, structural, or wind design method):
        // B = 36.0 m, f_α = 0.235 Hz (f_α B = 8.46 m/s) gives U_red = U / (f_α B) and K = 2π / U_red;
        // illustrative threshold U_crit = 76.4 m/s. Net damping (+2.84%) and PINN stress error (1.42%) are fixed text.
        const uWind = !Number.isNaN(p0) && Number.isFinite(p0) ? Math.min(85.0, Math.max(20.0, p0)) : 52.0;
        const lamPde = !Number.isNaN(p1) && Number.isFinite(p1) ? Math.min(2.00, Math.max(0.10, p1)) : 1.00;
        const bDeck = 36.0;
        const fAlpha = 0.235;
        const uCrit = 76.4;
        const uRed = uWind / (fAlpha * bDeck);
        const kRed = (2.0 * Math.PI) / uRed;
        const stable = uWind < uCrit;
        if (phiLabel) phiLabel.textContent = `${uWind.toFixed(1)} m/s`;
        if (radLabel) radLabel.textContent = `λ = ${lamPde.toFixed(2)}`;
        if (inlinePhi) {
          const inlineText = `Mean Wind Velocity = ${uWind.toFixed(1)} m/s`;
          inlinePhi.textContent = inlineText;
          inlinePhi.setAttribute("aria-valuenow", uWind.toFixed(1));
          inlinePhi.setAttribute("aria-valuetext", inlineText);
        }
        if (kappaOut) {
          kappaOut.textContent = `${uRed.toFixed(2)} · K = ${kRed.toFixed(2)} (U = ${uWind.toFixed(1)} m/s, model)`;
        }
        if (deffOut) {
          deffOut.textContent = "+2.84% ref (fixed text; U_crit = 76.4 m/s, not computed)";
        }
        if (outR2) {
          outR2.textContent = "1.42% ref (fixed text; untested, no network trained)";
        }
        if (percOut) {
          percOut.textContent = stable
            ? "STABLE IN MODEL (U < 76.4 m/s threshold)"
            : "FLUTTER IN MODEL (U ≥ 76.4 m/s threshold)";
        }
        if (percBox) percBox.setAttribute("data-alert", stable ? "false" : "true");
        const opDot = document.getElementById("tp-e07-op-dot");
        if (opDot) {
          const xSvg = 410.0 + ((uWind - 20.0) / 65.0) * 225.0;
          const qRatio = uWind / uCrit;
          const ySvg = 122.0 + 38.0 * qRatio * qRatio;
          opDot.setAttribute("cx", xSvg.toFixed(1));
          opDot.setAttribute("cy", ySvg.toFixed(1));
          opDot.setAttribute("fill", stable ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        const flutterTxt = document.getElementById("tp-e07-svg-flutter-text");
        if (flutterTxt) {
          flutterTxt.textContent = `U/(f_α B) = ${uRed.toFixed(2)} · K = ${kRed.toFixed(2)} · U_crit = 76.4 m/s (model)`;
        }
        const pinnTxt = document.getElementById("tp-e07-pinn-text");
        if (pinnTxt) {
          pinnTxt.textContent = `λ_pde = ${lamPde.toFixed(2)} · 1.42% stress ref (fixed text, untested)`;
        }
        if (kappaOut) syncSvgStageTelemetry("e07", "Reduced Wind Velocity U/(f_α B): " + kappaOut.textContent);
        return;
      }
      if (slug === "e08") {
        // Folio E.08 illustrative Peck-Mair Gaussian surface settlement trough & EPB-TBM teaching model
        // (parity with skills/engineering/e08/verify_e08_peck_mair_tbm.py; explanatory model, not a design method).
        const pFace = Number.isFinite(p0) ? Math.min(360.0, Math.max(80.0, p0)) : 210.0;
        const vlPct = Number.isFinite(p1) ? Math.min(2.50, Math.max(0.20, p1)) : 0.75;
        const doc = scope?.ownerDocument || document;
        const langAttr = (doc?.documentElement?.getAttribute?.("lang") || "en").toLowerCase();
        const isEs = langAttr.startsWith("es");
        const pfStr = pFace.toFixed(1);
        const vlStr = vlPct.toFixed(2);
        if (phiLabel) phiLabel.textContent = `${pfStr} kPa`;
        if (radLabel) radLabel.textContent = `${vlStr}%`;
        if (inlinePhi) {
          inlinePhi.textContent = `P_face = ${pfStr} kPa`;
          inlinePhi.setAttribute("aria-valuenow", pfStr);
          inlinePhi.setAttribute(
            "aria-valuetext",
            isEs
              ? `Presión supuesta de soporte del frente P_face igual a ${pfStr} kilopascales`
              : `Assumed TBM face support pressure P_face equals ${pfStr} kilopascals`
          );
        }
        const dTun = 9.8;
        const iTrough = 12.0;
        const vs = (vlPct / 100.0) * (Math.PI * dTun * dTun) / 4.0;
        const sMax = vs / (Math.sqrt(2.0 * Math.PI) * iTrough);
        const sMaxMm = sMax * 1000.0;
        const invBeta = iTrough / (Math.exp(-0.5) * sMax);
        const inside = invBeta >= 500.0;

        const round10 = Math.round(invBeta / 10.0) * 10;
        let denomStr = round10.toLocaleString("en-US");
        if (round10 === 500 || (inside && round10 < 500) || (!inside && round10 > 500)) {
          const round1 = Math.round(invBeta);
          if (round1 !== 500 && !((inside && round1 < 500) || (!inside && round1 > 500))) {
            denomStr = round1.toLocaleString("en-US");
          } else if (inside && invBeta === 500.0) {
            denomStr = "500";
          } else {
            denomStr = invBeta.toFixed(6);
            for (let digits = 1; digits <= 6; digits += 1) {
              const cand = invBeta.toFixed(digits);
              const fnum = Number(cand);
              if ((inside && fnum > 500.0) || (!inside && fnum < 500.0)) {
                denomStr = cand;
                break;
              }
            }
          }
        }
        const sMaxStr = sMaxMm.toFixed(1);
        const cmpSym = inside ? "≤" : ">";

        const r0Txt = isEs
          ? "12.0 m (K = 0.50, z_0 = 24.0 m, arcilla sup.)"
          : "12.0 m (K = 0.50, z_0 = 24.0 m, surface clay)";
        const r1Txt = isEs
          ? `${sMaxStr} mm (en V_L = ${vlStr}%, ilustrativo)`
          : `${sMaxStr} mm (at V_L = ${vlStr}%, illustrative)`;
        const r2Txt = isEs
          ? `1 / ${denomStr} (${cmpSym} 1/500 límite del modelo)`
          : `1 / ${denomStr} (${cmpSym} 1/500 model limit)`;
        const r3Txt = isEs
          ? (inside ? "DENTRO DEL MODELO (FRENTE SUPUESTO)" : "FUERA DEL MODELO (β_max > 1/500, ILUSTRATIVO)")
          : (inside ? "WITHIN MODEL WINDOW (ASSUMED FACE BALANCE)" : "OUTSIDE MODEL WINDOW (β_max > 1/500, ILLUSTRATIVE)");

        if (kappaOut) kappaOut.textContent = r0Txt;
        if (deffOut) deffOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (percOut) percOut.textContent = r3Txt;
        if (percBox) percBox.setAttribute("data-alert", inside ? "false" : "true");

        const mapX = (yVal) => 340.0 + 7.5 * Math.min(36.0, Math.max(-36.0, yVal));
        const mapY = (sMm) => 42.0 + Math.min(72.0, Math.max(0.0, sMm) * 1.15);
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);

        const troughPath = findEl("tp-e08-trough-path");
        if (troughPath) {
          const pts = [];
          for (let idx = 0; idx <= 24; idx += 1) {
            const ySample = -36.0 + 3.0 * idx;
            const sSampleMm = sMaxMm * Math.exp(-0.5 * (ySample / iTrough) * (ySample / iTrough));
            const cmd = idx === 0 ? "M" : "L";
            pts.push(`${cmd} ${mapX(ySample).toFixed(1)} ${mapY(sSampleMm).toFixed(1)}`);
          }
          troughPath.setAttribute("d", pts.join(" "));
        }
        const centerDot = findEl("tp-e08-center-dot");
        if (centerDot) {
          centerDot.setAttribute("cy", mapY(sMaxMm).toFixed(1));
        }
        const smaxTxt = findEl("tp-e08-smax-text");
        if (smaxTxt) {
          smaxTxt.textContent = isEs
            ? `Modelo: S_max = ${sMaxStr} mm · β_max = 1 / ${denomStr} (V_L = ${vlStr}%, i = 12.0 m)`
            : `Model: S_max = ${sMaxStr} mm · β_max = 1 / ${denomStr} (V_L = ${vlStr}%, i = 12.0 m)`;
        }
        const tbmTxt = findEl("tp-e08-tbm-text");
        if (tbmTxt) {
          tbmTxt.textContent = isEs
            ? `P_face supuesta = ${pfStr} kPa (no acoplada) · D = 9.8 m, z_0 = 24.0 m · Propuesta GNN (no probada)`
            : `Assumed P_face = ${pfStr} kPa (uncoupled) · D = 9.8 m, z_0 = 24.0 m · GNN proposal (untested)`;
        }
        const svgTitle = findEl("tp-e08-svg-title");
        if (svgTitle) {
          svgTitle.textContent = isEs
            ? "Cubeta gaussiana superficial ilustrativa de Peck–Mair S(y) = S_max exp(−y² / 2i²) entre −36 y +36 m sobre un modelo de túnel EPB de 9.8 m a z_0 = 24.0 m"
            : "Illustrative Peck–Mair Gaussian surface settlement trough S(y) = S_max exp(−y² / 2i²) across −36 to +36 m above a 9.8 m EPB tunnel model at z_0 = 24.0 m";
        }
        syncSvgStageTelemetry(
          "e08",
          isEs
            ? `Asentamiento máximo (S_max): ${r1Txt}`
            : `Centerline Settlement (S_max): ${r1Txt}`
        );
        return;
      }
      if (slug === "e09") {
        // Folio E.09 illustrative 28-day two-wall calcite crack-closure & smooth-plate cubic flow teaching model
        // (parity with skills/engineering/e09/verify_e09_washburn_calcite.py; explanatory model, not a design method).
        const w0 = Number.isFinite(p0) ? Math.min(0.80, Math.max(0.10, p0)) : 0.30;
        const kHeal = Number.isFinite(p1) ? Math.min(2.20, Math.max(0.40, p1)) : 1.20;
        const doc = scope?.ownerDocument || document;
        const langAttr = (doc?.documentElement?.getAttribute?.("lang") || "en").toLowerCase();
        const isEs = langAttr.startsWith("es");
        const w0Str = w0.toFixed(2);
        const khStr = kHeal.toFixed(2);
        if (phiLabel) phiLabel.textContent = `${w0Str} mm`;
        if (radLabel) radLabel.textContent = `${khStr}×`;
        if (inlinePhi) {
          inlinePhi.textContent = `w_0 = ${w0Str} mm`;
          inlinePhi.setAttribute("aria-valuenow", w0Str);
          inlinePhi.setAttribute(
            "aria-valuetext",
            isEs
              ? `Apertura inicial de fisura w_0 igual a ${w0Str} milímetros`
              : `Initial crack aperture w_0 equals ${w0Str} millimeters`
          );
        }
        const lambdaRef = 0.25 * Math.log(50.0 / 3.0);
        const theta = (lambdaRef * kHeal) / w0;
        const remRatio = Math.exp(-theta);
        const wRem = w0 * remRatio;
        const etaSeal = 1.0 - remRatio;
        const flowRatio = remRatio * remRatio * remRatio;
        const flowCutPct = (1.0 - flowRatio) * 100.0;
        const stiffPct = (0.40 + 0.60 * etaSeal) * 100.0;
        const wLim = 0.375 * kHeal;
        const sealed = w0 <= wLim + 1e-12;

        const etaStr = (etaSeal * 100.0).toFixed(1);
        const wRemStr = wRem.toFixed(3);
        const flowCutStr = flowCutPct.toFixed(2);
        const stiffStr = stiffPct.toFixed(1);
        const wLim2 = wLim.toFixed(2);
        const need3dp = (!sealed && Number(wLim2) >= Number(w0Str)) || (sealed && Number(wLim2) < Number(w0Str));
        const wLimStr = need3dp ? wLim.toFixed(3) : wLim2;

        const r0Txt = isEs
          ? `${etaStr}% (w_rem = ${wRemStr} mm, ilustrativo)`
          : `${etaStr}% (w_rem = ${wRemStr} mm, illustrative)`;
        const r1Txt = isEs
          ? `−${flowCutStr}% (placas lisas ideales w³)`
          : `−${flowCutStr}% (idealized smooth-plate w³)`;
        const r2Txt = isEs
          ? `${stiffStr}% (sustituto lineal no calibrado)`
          : `${stiffStr}% (uncalibrated linear surrogate)`;
        const r3Txt = isEs
          ? (sealed
              ? `DENTRO DEL MODELO (w_0 ≤ ${wLimStr} mm, ilustrativo)`
              : `FUERA DEL MODELO (w_0 > ${wLimStr} mm, ilustrativo)`)
          : (sealed
              ? `WITHIN MODEL WINDOW (w_0 ≤ ${wLimStr} mm, illustrative)`
              : `OUTSIDE MODEL WINDOW (w_0 > ${wLimStr} mm, illustrative)`);

        if (kappaOut) kappaOut.textContent = r0Txt;
        if (deffOut) deffOut.textContent = r1Txt;
        if (outR2) outR2.textContent = r2Txt;
        if (percOut) percOut.textContent = r3Txt;
        if (percBox) percBox.setAttribute("data-alert", sealed ? "false" : "true");

        const mapX = (wVal) => 60.0 + ((Math.min(0.80, Math.max(0.10, wVal)) - 0.10) / 0.70) * 560.0;
        const mapY = (fVal) => 180.0 - 148.0 * Math.min(1.0, Math.max(0.0, fVal));
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);

        const healCurve = findEl("tp-e09-heal-curve");
        const leakCurve = findEl("tp-e09-leak-curve");
        if (healCurve || leakCurve) {
          const hPts = [];
          const lPts = [];
          for (let idx = 0; idx <= 28; idx += 1) {
            const wSample = 0.10 + 0.025 * idx;
            const remS = Math.exp(-(lambdaRef * kHeal) / wSample);
            const etaS = 1.0 - remS;
            const leakS = remS * remS * remS;
            const px = mapX(wSample).toFixed(1);
            const cmd = idx === 0 ? "M" : "L";
            hPts.push(`${cmd} ${px} ${mapY(etaS).toFixed(1)}`);
            lPts.push(`${cmd} ${px} ${mapY(leakS).toFixed(1)}`);
          }
          if (healCurve) healCurve.setAttribute("d", hPts.join(" "));
          if (leakCurve) leakCurve.setAttribute("d", lPts.join(" "));
        }
        const opDot = findEl("tp-e09-op-dot");
        if (opDot) {
          opDot.setAttribute("cx", mapX(w0).toFixed(1));
          opDot.setAttribute("cy", mapY(etaSeal).toFixed(1));
        }
        const limLine = findEl("tp-e09-limit-line");
        if (limLine) {
          const lx = mapX(wLim).toFixed(1);
          limLine.setAttribute("x1", lx);
          limLine.setAttribute("x2", lx);
        }
        const crackTxt = findEl("tp-e09-svg-crack-text");
        if (crackTxt) {
          crackTxt.textContent = isEs
            ? `Modelo: w_0 = ${w0Str} mm → w_rem = ${wRemStr} mm (η_seal = ${etaStr}%, k_heal = ${khStr}×)`
            : `Model: w_0 = ${w0Str} mm → w_rem = ${wRemStr} mm (η_seal = ${etaStr}%, k_heal = ${khStr}×)`;
        }
        const cwiTxt = findEl("tp-e09-cwi-text");
        if (cwiTxt) {
          cwiTxt.textContent = isEs
            ? `Cambio de flujo cúbico w³: −${flowCutStr}% · Ventana w_0 ≤ ${wLimStr} mm (ilustrativo)`
            : `Cubic w³ flow change: −${flowCutStr}% · Window w_0 ≤ ${wLimStr} mm (illustrative)`;
        }
        const svgTitle = findEl("tp-e09-svg-title");
        if (svgTitle) {
          svgTitle.textContent = isEs
            ? "Cierre ilustrativo de fisura por calcita bacteriana η_seal(w_0) a 28 días y flujo cúbico residual (w_rem / w_0)³ entre 0.10 y 0.80 mm"
            : "Illustrative 28-day bacterial calcite crack closure η_seal(w_0) and smooth-plate cubic residual flow (w_rem / w_0)³ across apertures 0.10 to 0.80 mm";
        }
        syncSvgStageTelemetry(
          "e09",
          isEs
            ? `Cierre por calcita (η_seal): ${r0Txt}`
            : `Calcite Closure (η_seal): ${r0Txt}`
        );
        return;
      }
      if (slug === "e10") {
        // Folio E.10 linear model: τ_0(t) = τ_00 + A_thix t against gravity shear ρ g v t / √3,
        // with ρ = 2,200 kg/m³ and τ_00 = 420 Pa (the folio's stated assumptions). H_buck is not computed.
        const aThix = v0;
        const vBuild = v1;
        if (phiLabel) phiLabel.textContent = `${aThix.toFixed(2)} Pa/s`;
        if (radLabel) radLabel.textContent = `${vBuild.toFixed(1)} m/hr`;
        if (inlinePhi) inlinePhi.textContent = `A_thix = ${aThix.toFixed(2)} Pa/s`;
        const v = vBuild / 3600.0;
        const rate = (2200.0 * 9.81 * v) / Math.sqrt(3.0);
        const yields = aThix < rate;
        const hPlast = yields ? v * (420.0 / (rate - aThix)) : Infinity;
        if (kappaOut) kappaOut.textContent = yields ? `H ≈ ${hPlast.toFixed(2)} m (ρ = 2,200 kg/m³ assumed)` : "No plastic limit in this linear model";
        if (deffOut) deffOut.textContent = `A_thix ${aThix.toFixed(2)} ${yields ? "<" : "≥"} ρgv/√3 ≈ ${rate.toFixed(1)} Pa/s`;
        if (percOut) percOut.textContent = yields ? "NOT BUILDABLE AT THESE SETTINGS (model)" : "NO PLASTIC COLLAPSE (model; buckling not checked)";
        if (percBox) percBox.setAttribute("data-alert", yields ? "true" : "false");
        if (kappaOut) syncSvgStageTelemetry("e10", kappaOut.textContent);
        return;
      }
      if (slug === "e11") {
        // Folio E.11: compliance by the rough scaling c ∝ 1/(V/V_0) and volume reduction 1 − V/V_0 (both stated
        // as illustrative). The inerter and filter readouts are fixed values from the folio.
        const vFrac = v0;
        const muB = v1;
        if (phiLabel) phiLabel.textContent = `V/V_0 = ${vFrac.toFixed(2)}`;
        if (radLabel) radLabel.textContent = `μ_b = ${muB.toFixed(2)}`;
        if (inlinePhi) inlinePhi.textContent = `V/V_0 = ${vFrac.toFixed(2)}`;
        if (kappaOut) kappaOut.textContent = `≈ ${(1.0 / Math.max(0.05, vFrac)).toFixed(1)}× (c ∝ 1/(V/V_0), illustrative)`;
        if (deffOut) deffOut.textContent = `−${((1.0 - vFrac) * 100.0).toFixed(0)}% (1 − V/V_0; CO2e assumed proportional)`;
        return;
      }
      if (slug === "e12") {
        // Reduced model of Folio E.12 (illustrative explanation, not a grid design or simulation method):
        // f_0 = 60 Hz, ΔP = 1.2 GW on S_base = 125/7 ≈ 17.86 GW gives K = f_0 ΔP / (2 S_base) = 2.016 Hz
        // and RoCoF_0 = K / H_virt; fast reserves close the deficit linearly over T_d = 6/7 s (240 Euler steps);
        // model protection boundary is 59.1 Hz; CBF filter enforces df/dt >= -α_CBF h with h = f - 59.1 Hz.
        const hVirt = Number.isFinite(p0) ? Math.min(8.0, Math.max(1.0, p0)) : 4.8;
        const alphaCbf = Number.isFinite(p1) ? Math.min(5.0, Math.max(0.5, p1)) : 2.4;
        if (phiLabel) phiLabel.textContent = `${hVirt.toFixed(1)} s`;
        if (radLabel) radLabel.textContent = `${alphaCbf.toFixed(1)} s⁻¹`;
        if (inlinePhi) inlinePhi.textContent = `Virtual Synchronous Inertia Constant = ${hVirt.toFixed(1)} s`;
        const K = 2.016;
        const tD = 6.0 / 7.0;
        const fTrip = 59.1;
        const rocof0 = K / hVirt;
        const steps = 240;
        const dt = tD / steps;
        let f = 60.0;
        let maxCorr = 0.0;
        for (let i = 0; i < steps; i += 1) {
          const nominal = -rocof0 * (1.0 - (i * dt) / tD);
          const rate = Math.max(nominal, -alphaCbf * (f - fTrip));
          maxCorr = Math.max(maxCorr, rate - nominal);
          f += rate * dt;
        }
        const extraMw = Math.round((maxCorr * hVirt / K) * 1200.0);
        const filterActive = extraMw > 0;
        const rocofOk = rocof0 < 0.5;
        const rocofStr = !rocofOk && rocof0.toFixed(2) === "0.50" ? rocof0.toFixed(3) : rocof0.toFixed(2);
        const marginStr = `+${Math.max(0.0, f - fTrip).toFixed(2)}`;
        if (kappaOut) kappaOut.textContent = `${f.toFixed(2)} Hz (model value)`;
        if (deffOut) deffOut.textContent = `${rocofStr} Hz/s (${rocofOk ? "< 0.50 model limit" : "≥ 0.50 model limit"})`;
        if (outR2) outR2.textContent = `${marginStr} Hz above 59.1 Hz trip (model)`;
        if (percOut) percOut.textContent = filterActive ? `ACTIVE · +${extraMw} MW requested (model)` : "IDLE · constraint slack (model)";
        if (percBox) percBox.setAttribute("data-alert", rocofOk && !filterActive ? "false" : "true");
        const freqCurve = document.getElementById("tp-e12-freq-curve");
        if (freqCurve) {
          const dipY = Math.min(168.0, Math.max(126.0, 124.0 + (60.0 - f) * 48.0));
          const midY = 124.0 + (dipY - 124.0) * 0.38;
          const tailY = 124.0 + (dipY - 124.0) * 0.22;
          freqCurve.setAttribute(
            "d",
            `M 386 124 Q 456 ${dipY.toFixed(1)} 526 ${midY.toFixed(1)} L 626 ${tailY.toFixed(1)}`
          );
        }
        const nadirText = document.getElementById("tp-e12-nadir-text");
        if (nadirText) {
          nadirText.textContent = `Model VSM Frequency Nadir: ${f.toFixed(2)} Hz (RoCoF ${rocofStr} Hz/s)`;
        }
        const statusText = document.getElementById("tp-e12-status-text");
        if (statusText) {
          statusText.textContent = filterActive
            ? `CBF-QP ACTIVE (+${extraMw} MW) · ${marginStr} Hz above 59.1 Hz trip (model)`
            : `CBF-QP IDLE · ${marginStr} Hz above 59.1 Hz trip (model)`;
        }
        if (kappaOut) syncSvgStageTelemetry("e12", "Grid Frequency Nadir (f_min): " + kappaOut.textContent);
        return;
      }
      if (slug === "e13") {
        // Reduced model of Folio E.13 (Biot 3D poroelasticity, Skempton B, Mohr-Coulomb fault slip):
        // K_d = 12.0 GPa, K_s = 36.0 GPa, phi = 0.20, K_f(brine) = 2.2 GPa, K_f(CO2) = 0.20 GPa,
        // sigma_v = 50.0 MPa, p_0 = 20.0 MPa, beta = 30 deg, mu_f = 0.60, alpha_fault = 1.0 (uncoupled sigma_h = k_0 * sigma_v).
        const deltaP = Number.isFinite(p0) ? Math.max(0.0, p0) : 4.5;
        const k0 = Number.isFinite(p1) ? Math.max(0.1, p1) : 0.72;
        if (phiLabel) phiLabel.textContent = `${deltaP.toFixed(1)} MPa`;
        if (radLabel) radLabel.textContent = `k_0 = ${k0.toFixed(2)}`;
        if (inlinePhi) inlinePhi.textContent = `Δp_inj = ${deltaP.toFixed(1)} MPa`;
        const kd = 12.0;
        const ks = 36.0;
        const phiP = 0.20;
        const alpha = 1.0 - kd / ks;
        const cDrain = 1.0 / kd - 1.0 / ks;
        const bBrine = cDrain / (cDrain + phiP * (1.0 / 2.2 - 1.0 / ks));
        const bCo2 = cDrain / (cDrain + phiP * (1.0 / 0.20 - 1.0 / ks));
        const sigmaV = 50.0;
        const sigmaH = k0 * sigmaV;
        const sigma3 = Math.min(sigmaV, sigmaH);
        const betaRad = (30.0 * Math.PI) / 180.0;
        const sigmaN = 0.5 * (sigmaV + sigmaH) - 0.5 * (sigmaV - sigmaH) * Math.cos(2.0 * betaRad);
        const tau = Math.abs(0.5 * (sigmaV - sigmaH) * Math.sin(2.0 * betaRad));
        const p0Hyd = 20.0;
        const muF = 0.60;
        const totalP = p0Hyd + deltaP;
        const sigmaNEff = sigmaN - totalP;
        const dpCrit = sigmaN - tau / muF - p0Hyd;
        const slipMargin = dpCrit - deltaP;
        const tensileMargin = sigma3 - totalP;
        const tensileSafe = sigmaNEff > 0.0 && tensileMargin > 0.0;
        const slipTend = sigmaNEff > 0.0 ? tau / sigmaNEff : Infinity;
        const slipSafe = sigmaNEff > 0.0 && slipTend < muF;
        if (kappaOut) kappaOut.textContent = `α = ${alpha.toFixed(3)} · B = ${bBrine.toFixed(3)} / ${bCo2.toFixed(3)} (model)`;
        if (deffOut) {
          const slipText = slipTend.toFixed(3) === "0.600" ? slipTend.toFixed(4) : slipTend.toFixed(3);
          deffOut.textContent = sigmaNEff <= 0.0
            ? `σ'_n ≤ 0 · tensile breach (Δp_crit = ${dpCrit.toFixed(2)} MPa, model)`
            : `${slipText} ${slipSafe ? "<" : "≥"} 0.60 (Δp_crit = ${dpCrit.toFixed(2)} MPa, model)`;
        }
        const fmtSigned = (val) => `${val >= 0.0 ? "+" : ""}${val.toFixed(2)}`;
        if (outR2) outR2.textContent = `Slip ${fmtSigned(slipMargin)} MPa · Tensile ${fmtSigned(tensileMargin)} MPa (model)`;
        if (percOut) {
          percOut.textContent = !tensileSafe
            ? "TENSILE HYDRAULIC BREACH (model, uncoupled σ_h)"
            : !slipSafe
              ? "ABOVE MOHR–COULOMB SLIP THRESHOLD (model, uncoupled σ_h)"
              : "BELOW SLIP THRESHOLD (model, uncoupled σ_h)";
        }
        if (percBox) percBox.setAttribute("data-alert", tensileSafe && slipSafe ? "false" : "true");
        if (engPoint) {
          const cx = Math.max(48, Math.min(330, Math.round(40 + Math.max(0, sigmaNEff) * 6.4)));
          const cy = Math.max(38, Math.min(182, Math.round(184 - tau * 9.5)));
          engPoint.setAttribute("cx", String(cx));
          engPoint.setAttribute("cy", String(cy));
        }
        return;
      }
      if (slug === "e14") {
        // Reduced closed-form model of Folio E.14 (van Genuchten-Mualem + Lu-Godt-Wu suction stress + infinite slope):
        // alpha_vG = 0.02 kPa^-1, n = 1.60 (m = 0.375), gamma = 19.0 kN/m^3, c' = 2.0 kPa, phi' = 28.0 deg, z = 2.0 m.
        const psi = Number.isFinite(p0) ? Math.max(0.0, p0) : 24.0;
        const beta = Number.isFinite(p1) ? Math.max(5.0, Math.min(85.0, p1)) : 34.0;
        if (phiLabel) phiLabel.textContent = `${psi.toFixed(1)} kPa`;
        if (radLabel) radLabel.textContent = `${beta.toFixed(1)}°`;
        if (inlinePhi) inlinePhi.textContent = `ψ = ${psi.toFixed(1)} kPa`;
        const alphaVg = 0.02;
        const nExp = 1.60;
        const mExp = 1.0 - 1.0 / nExp;
        let se = 1.0;
        let kr = 1.0;
        let sigmaS = 0.0;
        if (psi > 0.0) {
          se = Math.pow(1.0 + Math.pow(alphaVg * psi, nExp), -mExp);
          const u = Math.min(1.0, Math.max(0.0, Math.pow(se, 1.0 / mExp)));
          const inner = u >= 1.0 ? 1.0 : u <= 0.0 ? 0.0 : -Math.expm1(mExp * Math.log1p(-u));
          kr = Math.sqrt(se) * inner * inner;
          sigmaS = -se * psi;
        }
        const gamma = 19.0;
        const cEff = 2.0;
        const phiDeg = 28.0;
        const zDepth = 2.0;
        const betaRad = (beta * Math.PI) / 180.0;
        const phiRad = (phiDeg * Math.PI) / 180.0;
        const tanBeta = Math.tan(betaRad);
        const tanPhi = Math.tan(phiRad);
        const denomShear = gamma * zDepth * Math.sin(betaRad) * Math.cos(betaRad);
        const sigmaNNet = gamma * zDepth * Math.cos(betaRad) * Math.cos(betaRad);
        const sigmaNEff = sigmaNNet - sigmaS;
        const fs = tanPhi / tanBeta + (cEff - sigmaS * tanPhi) / denomShear;
        const sText = Math.abs(sigmaS) < 0.005 ? "0.00" : sigmaS.toFixed(2).replace("-", "−");
        if (kappaOut) kappaOut.textContent = `S_e = ${se.toFixed(3)} · K_r = ${kr.toFixed(4)} (model)`;
        if (deffOut) deffOut.textContent = `${sText} kPa (σ'_n = ${sigmaNEff.toFixed(2)} kPa, model)`;
        if (outR2) outR2.textContent = `FS = ${fs.toFixed(3)} (τ = ${denomShear.toFixed(2)} kPa, model)`;
        if (percOut) {
          percOut.textContent = fs < 1.0
            ? "BELOW LIMIT EQUILIBRIUM (FS < 1.0, model)"
            : fs < 1.2
              ? "MARGINAL EQUILIBRIUM (1.0 <= FS < 1.2, model)"
              : "ABOVE LIMIT EQUILIBRIUM (FS >= 1.2, model)";
        }
        if (percBox) percBox.setAttribute("data-alert", fs >= 1.0 ? "false" : "true");
        if (engPoint) {
          const cx = Math.max(48, Math.min(348, Math.round(48 + (psi / 120.0) * 300)));
          const cy = Math.max(36, Math.min(184, Math.round(184 - (Math.abs(sigmaS) / 70.0) * 144)));
          engPoint.setAttribute("cx", String(cx));
          engPoint.setAttribute("cy", String(cy));
        }
        return;
      }
      if (slug === "e15") {
        // Reduced closed-form model of Folio E.15 (Bazant Type II Size Effect Law + Hillerborg FPZ):
        // B*f'_t = 4.20 MPa, E' = 34.0 GPa, f'_t = 3.20 MPa, g(alpha_0) = 1.12, g'(alpha_0) = 3.80.
        const dMm = Number.isFinite(p0) ? Math.max(10.0, p0) : 400.0;
        const d0Mm = Number.isFinite(p1) ? Math.max(10.0, p1) : 220.0;
        if (phiLabel) phiLabel.textContent = `${dMm.toFixed(1)} mm`;
        if (radLabel) radLabel.textContent = `${d0Mm.toFixed(1)} mm`;
        if (inlinePhi) inlinePhi.textContent = `D = ${dMm.toFixed(1)} mm`;
        const bft = 4.20;
        const epGpa = 34.0;
        const gA0 = 1.12;
        const gpA0 = 3.80;
        const betaB = dMm / d0Mm;
        const retRatio = 1.0 / Math.sqrt(1.0 + betaB);
        const sigmaN = bft * retRatio;
        const slope = -betaB / (2.0 * (1.0 + betaB));
        const gf = (bft * bft * d0Mm * gA0) / epGpa;
        const cf = (d0Mm * gA0) / gpA0;
        const slopeText = Math.abs(slope) < 0.0005 ? "0.000" : slope.toFixed(3).replace("-", "−");
        if (kappaOut) kappaOut.textContent = `β_B = ${betaB.toFixed(3)} · G_f = ${gf.toFixed(2)} N/m (model)`;
        if (deffOut) deffOut.textContent = `σ_N = ${sigmaN.toFixed(3)} MPa (${(retRatio * 100.0).toFixed(1)}% of B f'_t, model)`;
        if (outR2) outR2.textContent = `s = ${slopeText} · c_f = ${cf.toFixed(2)} mm (model)`;
        if (percOut) {
          percOut.textContent = betaB <= 0.15
            ? "QUASI-PLASTIC LIMIT (β_B <= 0.15, model)"
            : betaB <= 10.0
              ? "QUASI-BRITTLE TRANSITION (0.15 < β_B <= 10, model)"
              : "LEFM BRITTLE ASYMPTOTE (β_B > 10, model)";
        }
        if (percBox) percBox.setAttribute("data-alert", betaB > 10.0 ? "true" : "false");
        const logDMin = Math.log10(50.0);
        const logDMax = Math.log10(2400.0);
        const logSMin = Math.log10(0.6);
        const logSMax = Math.log10(4.5);
        const mapX = (dVal) => 52.0 + ((Math.log10(dVal) - logDMin) / (logDMax - logDMin)) * 296.0;
        const mapY = (sVal) => Math.max(36.0, Math.min(180.0, 176.0 - ((Math.log10(sVal) - logSMin) / (logSMax - logSMin)) * 128.0));
        const lefmLine = document.getElementById("tp-e15-lefm-line");
        if (lefmLine) {
          const xCross = Math.max(52.0, Math.min(348.0, mapX(d0Mm)));
          const yPlastic = mapY(bft);
          const sMaxD = bft * Math.sqrt(d0Mm / 2400.0);
          lefmLine.setAttribute("x1", xCross.toFixed(1));
          lefmLine.setAttribute("y1", yPlastic.toFixed(1));
          lefmLine.setAttribute("x2", "348.0");
          lefmLine.setAttribute("y2", mapY(sMaxD).toFixed(1));
        }
        const selCurve = document.getElementById("tp-e15-sel-curve");
        if (selCurve) {
          const pts = [];
          const steps = 16;
          for (let i = 0; i <= steps; i += 1) {
            const dSample = 50.0 * Math.pow(2400.0 / 50.0, i / steps);
            const sSample = bft / Math.sqrt(1.0 + dSample / d0Mm);
            pts.push(`${i === 0 ? "M" : "L"} ${mapX(dSample).toFixed(1)} ${mapY(sSample).toFixed(1)}`);
          }
          selCurve.setAttribute("d", pts.join(" "));
        }
        if (engPoint) {
          const cx = Math.max(52, Math.min(348, Math.round(mapX(dMm))));
          const cy = Math.max(36, Math.min(180, Math.round(mapY(sigmaN))));
          engPoint.setAttribute("cx", String(cx));
          engPoint.setAttribute("cy", String(cy));
        }
        return;
      }
      if (slug === "e16") {
        // Reduced closed-form model of Folio E.16 (Shields V_c + Sheppard-Melville + HEC-18 CSU + Melville-Chiew K_t):
        // Circular pier a* = 2.00 m, approach depth y_1 = 3.00 m, quartz sand d_50 = 2.00 mm (0.002 m),
        // specific gravity s = 2.65, critical Shields theta_c = 0.045, g = 9.81 m/s^2, K_1 = 1.0, K_2 = 1.0, K_3 = 1.1.
        const iRatio = Number.isFinite(p0) ? Math.max(0.45, Math.min(1.0, p0)) : 0.85;
        const tdHours = Number.isFinite(p1) ? Math.max(2.0, Math.min(240.0, p1)) : 24.0;
        if (phiLabel) phiLabel.textContent = `V_1 / V_c = ${iRatio.toFixed(2)}`;
        if (radLabel) radLabel.textContent = `${tdHours.toFixed(1)} h`;
        if (inlinePhi) inlinePhi.textContent = `V_1 / V_c = ${iRatio.toFixed(2)}`;
        const aStar = 2.0;
        const y1 = 3.0;
        const d50 = 0.002;
        const gAcc = 9.81;
        const uStarC = Math.sqrt(0.045 * (2.65 - 1.0) * gAcc * d50);
        const vc = 5.75 * uStarC * Math.log10((5.53 * y1) / d50);
        const v1 = iRatio * vc;
        const fr1 = v1 / Math.sqrt(gAcc * y1);
        const yOverA = y1 / aStar;
        const aOverD = aStar / d50;
        const f1 = Math.tanh(Math.pow(yOverA, 0.4));
        const f2 = Math.max(0.0, 1.0 - 1.2 * Math.pow(Math.log(iRatio), 2));
        const f3 = aOverD / (0.4 * Math.pow(aOverD, 1.2) + 10.6 * Math.pow(aOverD, -0.13));
        const ysSmEq = 2.5 * aStar * f1 * f2 * f3;
        const csuCap = fr1 <= 0.8 ? 2.4 : 3.0;
        const ysCsuEq = Math.min(
          csuCap * aStar,
          2.0 * 1.0 * 1.0 * 1.1 * y1 * Math.pow(aStar / y1, 0.65) * Math.pow(fr1, 0.43),
        );
        const teDays = yOverA <= 6.0
          ? 30.89 * (aStar / v1) * (iRatio - 0.4) * Math.pow(yOverA, 0.25)
          : 48.26 * (aStar / v1) * (iRatio - 0.4);
        const evalKt = (hVal) => {
          const dVal = hVal / 24.0;
          if (dVal >= teDays) return 1.0;
          const arg = Math.abs((1.0 / iRatio) * Math.log(dVal / teDays));
          return Math.exp(-0.03 * Math.pow(arg, 1.6));
        };
        const kt = evalKt(tdHours);
        const ysTrans = kt * ysSmEq;
        if (kappaOut) kappaOut.textContent = `y_s(t_d) = ${ysTrans.toFixed(3)} m · y_s,SM = ${ysSmEq.toFixed(3)} m (model)`;
        if (deffOut) deffOut.textContent = `y_s,CSU = ${ysCsuEq.toFixed(3)} m · K_t = ${kt.toFixed(4)} (model)`;
        if (outR2) outR2.textContent = `V_c = ${vc.toFixed(3)} m/s · t_e = ${teDays.toFixed(2)} d (model)`;
        if (percOut) {
          percOut.textContent = kt < 0.65
            ? "RAPID INITIAL EXCAVATION (K_t < 0.65, model)"
            : kt < 0.90
              ? "TRANSIENT HYDROGRAPH LAG (0.65 <= K_t < 0.90, model)"
              : "NEAR-EQUILIBRIUM MATURITY (K_t >= 0.90, model)";
        }
        if (percBox) percBox.setAttribute("data-alert", ysTrans >= 2.0 ? "true" : "false");
        const logTMin = Math.log10(2.0);
        const logTMax = Math.log10(240.0);
        const mapX = (hVal) => 52.0 + ((Math.log10(hVal) - logTMin) / (logTMax - logTMin)) * 296.0;
        const mapY = (yMeters) => Math.max(36.0, Math.min(180.0, 176.0 - (yMeters / 2.8) * 134.4));
        const ySmVal = mapY(ysSmEq);
        const yCsuVal = mapY(ysCsuEq);
        const smLine = document.getElementById("tp-e16-sm-eq-line");
        if (smLine) {
          const ySmSvg = ySmVal.toFixed(1);
          smLine.setAttribute("y1", ySmSvg);
          smLine.setAttribute("y2", ySmSvg);
        }
        const csuLine = document.getElementById("tp-e16-csu-eq-line");
        if (csuLine) {
          const yCsuSvg = yCsuVal.toFixed(1);
          csuLine.setAttribute("y1", yCsuSvg);
          csuLine.setAttribute("y2", yCsuSvg);
        }
        const smLabel = document.getElementById("tp-e16-sm-label");
        const csuLabel = document.getElementById("tp-e16-csu-label");
        const smHigher = ySmVal <= yCsuVal; // smaller SVG y means deeper scour (higher on chart)
        if (smLabel) {
          const smY = smHigher ? Math.max(35.0, ySmVal - 6.0) : Math.min(179.0, ySmVal + 11.0);
          smLabel.setAttribute("y", smY.toFixed(1));
          smLabel.textContent = `S/M eq. y_s,SM = ${ysSmEq.toFixed(3)} m (t_e = ${teDays.toFixed(1)} d)`;
        }
        if (csuLabel) {
          const csuY = smHigher ? Math.min(179.0, yCsuVal + 11.0) : Math.max(35.0, yCsuVal - 6.0);
          csuLabel.setAttribute("y", csuY.toFixed(1));
          csuLabel.textContent = `HEC-18 CSU = ${ysCsuEq.toFixed(3)} m`;
        }
        const scourCurve = document.getElementById("tp-e16-scour-curve");
        if (scourCurve) {
          const pts = [];
          const steps = 16;
          for (let i = 0; i <= steps; i += 1) {
            const hSample = 2.0 * Math.pow(240.0 / 2.0, i / steps);
            const ySample = evalKt(hSample) * ysSmEq;
            pts.push(`${i === 0 ? "M" : "L"} ${mapX(hSample).toFixed(1)} ${mapY(ySample).toFixed(1)}`);
          }
          scourCurve.setAttribute("d", pts.join(" "));
        }
        if (engPoint) {
          const cx = Math.max(52, Math.min(348, Math.round(mapX(tdHours))));
          const cy = Math.max(36, Math.min(180, Math.round(mapY(ysTrans))));
          engPoint.setAttribute("cx", String(cx));
          engPoint.setAttribute("cy", String(cy));
        }
        return;
      }
      if (slug === "e17") {
        // Folio E.17: Time-transformed Fickian chloride diffusion vs instantaneous plug-in shortcut.
        // Assumed model parameters match skills/engineering/e17/verify_e17_chloride_diffusion.py.
        const mVal = Number.isFinite(p0) ? Math.max(0.0, Math.min(0.65, p0)) : 0.30;
        const dtYr = Number.isFinite(p1) ? Math.max(5.0, Math.min(100.0, p1)) : 50.0;
        if (phiLabel) phiLabel.textContent = `m = ${mVal.toFixed(2)}`;
        if (radLabel) radLabel.textContent = `${dtYr.toFixed(1)} yr`;
        if (inlinePhi) inlinePhi.textContent = `m = ${mVal.toFixed(2)}`;

        const E17_T0_YR = 28.0 / 365.25;
        const E17_D0_MM2_YR = 10.0e-12 * 1.0e6 * 365.25 * 86400.0; // 315.576 mm^2/yr
        const E17_XC_MM = 50.0;
        const E17_C0 = 0.05;
        const E17_CS = 0.80;
        const E17_CREF = 0.40;
        const E17_TPLAT_YR = 25.0;
        const E17_TAU_STAR = 2359.123706; // (50 / (2 * erfc^-1(0.35 / 0.75)))^2

        // Cody / Abramowitz-Stegun 7.1.26 rational Chebyshev erfc(z) for z >= 0 (max error < 1.5e-7)
        const erfcPos = (z) => {
          if (z <= 0.0) return 1.0;
          if (z > 8.5) return 0.0;
          const t = 1.0 / (1.0 + 0.3275911 * z);
          const poly = (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t;
          return poly * Math.exp(-z * z);
        };

        const tAge = E17_T0_YR + dtYr;
        let tauInt = E17_D0_MM2_YR * dtYr;
        let tauPlug = E17_D0_MM2_YR * dtYr;
        let tauPlat = E17_D0_MM2_YR * dtYr;
        let dtIntStar = E17_TAU_STAR / E17_D0_MM2_YR;
        let dtPlugStar = dtIntStar;

        if (mVal > 1e-12) {
          tauInt = ((E17_D0_MM2_YR * Math.pow(E17_T0_YR, mVal)) / (1.0 - mVal))
            * (Math.pow(tAge, 1.0 - mVal) - Math.pow(E17_T0_YR, 1.0 - mVal));
          tauPlug = E17_D0_MM2_YR * Math.pow(E17_T0_YR / tAge, mVal) * dtYr;
          if (tAge <= E17_TPLAT_YR) {
            tauPlat = tauInt;
          } else {
            const tauAtPlat = ((E17_D0_MM2_YR * Math.pow(E17_T0_YR, mVal)) / (1.0 - mVal))
              * (Math.pow(E17_TPLAT_YR, 1.0 - mVal) - Math.pow(E17_T0_YR, 1.0 - mVal));
            tauPlat = tauAtPlat + E17_D0_MM2_YR * Math.pow(E17_T0_YR / E17_TPLAT_YR, mVal) * (tAge - E17_TPLAT_YR);
          }
          const tIntStar = Math.pow(
            Math.pow(E17_T0_YR, 1.0 - mVal) + ((1.0 - mVal) * E17_TAU_STAR) / (E17_D0_MM2_YR * Math.pow(E17_T0_YR, mVal)),
            1.0 / (1.0 - mVal),
          );
          dtIntStar = tIntStar - E17_T0_YR;
          let lo = E17_T0_YR;
          let hi = Math.max(200.0, tIntStar * 16.0);
          while (E17_D0_MM2_YR * Math.pow(E17_T0_YR / hi, mVal) * (hi - E17_T0_YR) < E17_TAU_STAR) {
            hi *= 2.0;
          }
          for (let it = 0; it < 80; it += 1) {
            const mid = 0.5 * (lo + hi);
            if (E17_D0_MM2_YR * Math.pow(E17_T0_YR / mid, mVal) * (mid - E17_T0_YR) < E17_TAU_STAR) {
              lo = mid;
            } else {
              hi = mid;
            }
          }
          dtPlugStar = 0.5 * (lo + hi) - E17_T0_YR;
        }

        const spanC = E17_CS - E17_C0;
        const cInt = E17_C0 + spanC * erfcPos(E17_XC_MM / (2.0 * Math.sqrt(tauInt)));
        const cPlug = E17_C0 + spanC * erfcPos(E17_XC_MM / (2.0 * Math.sqrt(tauPlug)));
        const cPlat = E17_C0 + spanC * erfcPos(E17_XC_MM / (2.0 * Math.sqrt(tauPlat)));
        const tauRatio = tauPlug / tauInt;
        const timeRatio = dtPlugStar / dtIntStar;

        const fmtYr = (yVal) => (yVal >= 1000.0 ? ">1,000 yr" : `${yVal.toFixed(1)} yr`);
        if (kappaOut) {
          kappaOut.textContent = `C_int = ${cInt.toFixed(3)}% · Plug-In ${cPlug.toFixed(3)}% (Plat. ${cPlat.toFixed(3)}%, model)`;
        }
        if (deffOut) {
          deffOut.textContent = `Δt_int* = ${fmtYr(dtIntStar)} vs. Plug-In ${fmtYr(dtPlugStar)} (${timeRatio.toFixed(2)}×, model)`;
        }
        if (outR2) {
          outR2.textContent = `τ_int = ${Math.round(tauInt).toLocaleString("en-US")} mm² · τ_plug / τ_int = ${tauRatio.toFixed(3)} (model)`;
        }
        const intAbove = cInt >= E17_CREF;
        const plugAbove = cPlug >= E17_CREF;
        if (percOut) {
          percOut.textContent = intAbove && !plugAbove
            ? "INTEGRATED ABOVE 0.40% · PLUG-IN BELOW (model)"
            : intAbove && plugAbove
              ? "BOTH ABOVE ASSUMED 0.40% MARKER (model)"
              : "BELOW ASSUMED 0.40% MARKER (model)";
        }
        if (percBox) percBox.setAttribute("data-alert", intAbove ? "true" : "false");

        const mapX = (xMm) => 48.0 + (xMm / 100.0) * 304.0;
        const mapY = (cPct) => Math.max(30.0, Math.min(180.0, 180.0 - (cPct / 0.80) * 150.0));
        const intCurve = document.getElementById("tp-e17-int-curve");
        const plugCurve = document.getElementById("tp-e17-plug-curve");
        if (intCurve || plugCurve) {
          const ptsInt = [];
          const ptsPlug = [];
          for (let i = 0; i <= 10; i += 1) {
            const xMm = i * 10.0;
            const ci = E17_C0 + spanC * erfcPos(xMm / (2.0 * Math.sqrt(tauInt)));
            const cp = E17_C0 + spanC * erfcPos(xMm / (2.0 * Math.sqrt(tauPlug)));
            ptsInt.push(`${i === 0 ? "M" : "L"} ${mapX(xMm).toFixed(1)} ${mapY(ci).toFixed(1)}`);
            ptsPlug.push(`${i === 0 ? "M" : "L"} ${mapX(xMm).toFixed(1)} ${mapY(cp).toFixed(1)}`);
          }
          if (intCurve) intCurve.setAttribute("d", ptsInt.join(" "));
          if (plugCurve) plugCurve.setAttribute("d", ptsPlug.join(" "));
        }
        if (engPoint) {
          engPoint.setAttribute("cx", "200");
          engPoint.setAttribute("cy", String(Math.round(mapY(cInt))));
        }
        const plugPt = document.getElementById("tp-e17-plug-point");
        if (plugPt) {
          plugPt.setAttribute("cx", "200");
          plugPt.setAttribute("cy", String(Math.round(mapY(cPlug))));
        }
        const mapBarH = (cPct) => Math.max(8, Math.min(136, Math.round((cPct / 0.80) * 136.0)));
        const hInt = mapBarH(cInt);
        const hPlug = mapBarH(cPlug);
        const hPlat = mapBarH(cPlat);
        const intBar = document.getElementById("tp-e17-int-bar");
        const plugBar = document.getElementById("tp-e17-plug-bar");
        const platBar = document.getElementById("tp-e17-plat-bar");
        const intLbl = document.getElementById("tp-e17-int-lbl");
        const plugLbl = document.getElementById("tp-e17-plug-lbl");
        const platLbl = document.getElementById("tp-e17-plat-lbl");
        const e17Status = document.getElementById("tp-e17-status-lbl");
        if (intBar) {
          intBar.setAttribute("y", String(176 - hInt));
          intBar.setAttribute("height", String(hInt));
        }
        if (plugBar) {
          plugBar.setAttribute("y", String(176 - hPlug));
          plugBar.setAttribute("height", String(hPlug));
        }
        if (platBar) {
          platBar.setAttribute("y", String(176 - hPlat));
          platBar.setAttribute("height", String(hPlat));
        }
        if (intLbl) {
          intLbl.setAttribute("y", String(170 - hInt));
          intLbl.textContent = `${cInt.toFixed(3)}%`;
        }
        if (plugLbl) {
          plugLbl.setAttribute("y", String(170 - hPlug));
          plugLbl.textContent = `${cPlug.toFixed(3)}%`;
        }
        if (platLbl) {
          platLbl.setAttribute("y", String(170 - hPlat));
          platLbl.textContent = `${cPlat.toFixed(3)}%`;
        }
        if (e17Status) {
          e17Status.textContent = `m = ${mVal.toFixed(2)} · Δt = ${dtYr.toFixed(1)} yr · C_int = ${cInt.toFixed(3)}% vs. Plug-In ${cPlug.toFixed(3)}% · Not a design method`;
        }
        if (kappaOut) syncSvgStageTelemetry("e17", kappaOut.textContent);
        return;
      }
      if (slug === "e18") {
        // Folio E.18: home heat pump, its Carnot floor, and three losses removed in all six orders.
        // Assumed values match skills/engineering/e18/verify_e18_heat_pump_floor.py.
        const waterC = Number.isFinite(p0) ? Math.max(25, Math.min(60, p0)) : 45;
        const outdoorC = Number.isFinite(p1) ? Math.max(-15, Math.min(15, p1)) : 5;
        const degC = (t) => `${t < 0 ? "−" : ""}${Math.abs(t).toFixed(0)} °C`;
        const isEs = (document.documentElement?.getAttribute?.("lang") || "").toLowerCase().startsWith("es");
        if (phiLabel) phiLabel.textContent = degC(waterC);
        if (radLabel) radLabel.textContent = degC(outdoorC);
        if (inlinePhi) inlinePhi.textContent = degC(waterC);

        const KINDS = ["water", "machine", "gaps"];
        const electricity = (tw, on) => {
          const hot = (on.includes("water") ? tw : 20) + (on.includes("gaps") ? 2 : 0);
          const cold = outdoorC - (on.includes("gaps") ? 6 : 0);
          return ((10 * (hot - cold)) / (hot + 273.15)) / (on.includes("machine") ? 0.5 : 1);
        };
        const drawn = electricity(waterC, KINDS);
        const floor = electricity(waterC, []);
        const ideal = electricity(waterC, ["water"]);
        const first = {};
        const last = {};
        for (const k of KINDS) {
          first[k] = drawn - electricity(waterC, KINDS.filter((x) => x !== k));
          last[k] = electricity(waterC, [k]) - floor;
        }
        const wins = { water: 0, machine: 0, gaps: 0 };
        for (const a of KINDS) {
          for (const b of KINDS) {
            if (b === a) continue;
            const c = KINDS.find((x) => x !== a && x !== b);
            const saved = {
              [a]: first[a],
              [b]: electricity(waterC, [b, c]) - electricity(waterC, [c]),
              [c]: last[c],
            };
            wins[KINDS.reduce((m, k) => (saved[k] > saved[m] ? k : m), "water")] += 1;
          }
        }
        const sole = KINDS.find((k) => wins[k] === 6);
        const f2 = (x) => x.toFixed(2);
        if (kappaOut) {
          const times = (drawn / floor).toFixed(1);
          kappaOut.textContent = isEs
            ? `W = ${f2(drawn)} · Piso ${f2(floor)} (${times}× el piso, modelo)`
            : `W = ${f2(drawn)} · Floor ${f2(floor)} (${times}× the floor, model)`;
        }
        if (deffOut) {
          deffOut.textContent = isEs
            ? `COP = ${f2(10 / drawn)} · Máquina perfecta, sin saltos, con esta agua ${f2(10 / ideal)} (modelo)`
            : `COP = ${f2(10 / drawn)} · Perfect machine, no gaps, at this water ${f2(10 / ideal)} (model)`;
        }
        if (outR2) {
          const sum = f2(first.water + first.machine + first.gaps);
          outR2.textContent = isEs
            ? `Agua ${f2(first.water)} · Máquina ${f2(first.machine)} · Saltos ${f2(first.gaps)} (suma ${sum}, sobre el piso ${f2(drawn - floor)})`
            : `Water ${f2(first.water)} · Machine ${f2(first.machine)} · Gaps ${f2(first.gaps)} (sum ${sum}, above the floor ${f2(drawn - floor)})`;
        }
        if (percOut) {
          const NAMES_ES = { water: "EL AGUA", machine: "LA MÁQUINA", gaps: "LOS SALTOS" };
          if (isEs) {
            percOut.textContent = sole
              ? `PRIMER LUGAR EN LOS 6 ÓRDENES: ${NAMES_ES[sole]}`
              : `DEPENDE DEL ORDEN · AGUA ${wins.water}, MÁQUINA ${wins.machine}, SALTOS ${wins.gaps} DE 6`;
          } else {
            percOut.textContent = sole
              ? `${sole.toUpperCase()} RANKS FIRST IN ALL 6 ORDERS`
              : `DEPENDS ON ORDER · WATER ${wins.water}, MACHINE ${wins.machine}, GAPS ${wins.gaps} OF 6`;
          }
        }
        if (percBox) percBox.setAttribute("data-alert", sole ? "false" : "true");

        const mapX = (tw) => 48 + ((tw - 25) / 35) * 304;
        const mapY = (w) => 180 - (w / 5.5) * 150;
        const curve = (on) => {
          const pts = [];
          for (let tw = 25; tw <= 60; tw += 5) {
            pts.push(`${tw === 25 ? "M" : "L"} ${mapX(tw).toFixed(1)} ${mapY(electricity(tw, on)).toFixed(1)}`);
          }
          return pts.join(" ");
        };
        const setAttrs = (id, attrs) => {
          const el = document.getElementById(id);
          if (el) Object.entries(attrs).forEach(([k, val]) => el.setAttribute(k, String(val)));
        };
        setAttrs("tp-e18-real-curve", { d: curve(KINDS) });
        setAttrs("tp-e18-ideal-curve", { d: curve(["water"]) });
        setAttrs("tp-e18-floor-line", { y1: mapY(floor).toFixed(1), y2: mapY(floor).toFixed(1) });
        if (engPoint) {
          engPoint.setAttribute("cx", mapX(waterC).toFixed(1));
          engPoint.setAttribute("cy", mapY(drawn).toFixed(1));
        }
        for (const k of KINDS) {
          const hFirst = Math.max(1, Math.round((first[k] / 2.6) * 130));
          const hLast = Math.max(1, Math.round((last[k] / 2.6) * 130));
          setAttrs(`tp-e18-${k}-first`, { y: 176 - hFirst, height: hFirst });
          setAttrs(`tp-e18-${k}-last`, { y: 176 - hLast, height: hLast });
          setAttrs(`tp-e18-${k}-lbl`, { y: 170 - hFirst });
          const lbl = document.getElementById(`tp-e18-${k}-lbl`);
          if (lbl) lbl.textContent = `${f2(first[k])} / ${f2(last[k])}`;
        }
        const e18Status = document.getElementById("tp-e18-status-lbl");
        if (e18Status) {
          e18Status.textContent = isEs
            ? `Agua ${degC(waterC)} · Afuera ${degC(outdoorC)} · ${f2(drawn)} unidades usadas, piso ${f2(floor)} · No es un método de diseño`
            : `Water ${degC(waterC)} · Outdoors ${degC(outdoorC)} · ${f2(drawn)} units used, floor ${f2(floor)} · Not a design method`;
        }
        if (kappaOut) syncSvgStageTelemetry("e18", kappaOut.textContent);
        return;
      }

      const phi = v0;
      const radiusNm = v1;
      const phiC = 0.5927;
      const solid = 1.0 - phi;
      const kappa = (radiusNm * radiusNm * Math.pow(phi, 3)) / (4.0 * Math.max(solid * solid, 1e-6));
      const brinkmanLen = Math.sqrt(kappa);
      const percolating = phi > phiC;
      const dEffRatio = percolating ? Math.pow((phi - phiC) / (1.0 - phiC), 1.3) : 0.0;

      if (phiLabel) phiLabel.textContent = "φ = " + phi.toFixed(3);
      if (radLabel) radLabel.textContent = "a_f = " + radiusNm.toFixed(1) + " nm";
      if (inlinePhi) inlinePhi.textContent = "φ = " + phi.toFixed(3);
      if (kappaOut) kappaOut.textContent = brinkmanLen.toFixed(2) + " nm";
      if (deffOut) deffOut.textContent = dEffRatio.toFixed(3) + " D_0";
      // Slot 3 is the percolation regime; slot 4 (Helmholtz-Hodge) is a stated property and is not touched.
      if (outR2) outR2.textContent = percolating ? "SUPERCRITICAL (φ > 0.5927, model)" : "SUBCRITICAL (φ ≤ 0.5927, model)";
      const e01Caption = document.getElementById("tp-e01-svg-caption");
      if (e01Caption) {
        e01Caption.textContent = "Porosity Void Fraction φ · Brinkman Screening √κ = " + brinkmanLen.toFixed(2) + " nm";
      }
      if (engPoint) {
        const cx = Math.round(60 + ((phi - 0.45) / 0.47) * 530);
        const cy = percolating ? Math.round(185 - dEffRatio * 198) : 185;
        engPoint.setAttribute("cx", String(cx));
        engPoint.setAttribute("cy", String(cy));
      }
      if (kappaOut) syncSvgStageTelemetry("e01", "Brinkman Screening (√κ): " + kappaOut.textContent);
    };
    engPhiInput.addEventListener("input", updateEng);
    engRadiusInput.addEventListener("input", updateEng);
    const refreshBilingualEng = () => {
      const active = getActiveSlug() || "e01";
      if (active === "e04" || active === "e08" || active === "e09" || active === "e18") updateEng();
    };
    if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      const prevFn = ENG_LANG_LISTENERS.get(window);
      if (prevFn && typeof window.removeEventListener === "function") {
        window.removeEventListener("tp-lang-change", prevFn);
      }
      window.addEventListener("tp-lang-change", refreshBilingualEng);
      ENG_LANG_LISTENERS.set(window, refreshBilingualEng);
    }
    const engDocEl = (scope?.ownerDocument || document)?.documentElement;
    if (typeof MutationObserver === "function" && engDocEl && engDocEl.nodeType === 1) {
      const prevObs = ENG_LANG_OBSERVERS.get(engDocEl);
      if (prevObs && typeof prevObs.disconnect === "function") {
        prevObs.disconnect();
      }
      const obs = new MutationObserver(refreshBilingualEng);
      obs.observe(engDocEl, { attributes: true, attributeFilter: ["lang"] });
      ENG_LANG_OBSERVERS.set(engDocEl, obs);
    }
    const initEngSlug = getActiveSlug() || "e01";
    if (["e01", "e10", "e12", "e16", "e17", "e18"].includes(initEngSlug) || initEngSlug === "e08" || initEngSlug === "e03" || initEngSlug === "e04" || initEngSlug === "e07" || initEngSlug === "e09") updateEng();
  }

  // 6. Physics Solvers (P.01-P.06)
  const physAtpInput = document.getElementById("p-slider-atp");
  const physVmInput = document.getElementById("p-slider-vm");
  if (physAtpInput && physVmInput && physAtpInput.dataset.bound !== "true") {
    physAtpInput.dataset.bound = "true";
    const updatePhys = () => {
      const slug = getActiveSlug() || "p01";
      const raw0 = parseFloat(physAtpInput.value);
      const raw1 = parseFloat(physVmInput.value);
      const v0 = Number.isFinite(raw0) ? raw0 : 18.4;
      const v1 = Number.isFinite(raw1) ? raw1 : -30.0;

      const atpOut = document.getElementById("out-atp");
      const vmOut = document.getElementById("out-vm");
      const inlineAtp = document.getElementById("tp-inline-atp");
      const effOut = document.getElementById("out-eff");
      const ratioOut = document.getElementById("out-ratio");
      const outR2 = document.getElementById("out-r2");
      const statusOut = document.getElementById("out-status");

      if (slug === "p02") {
        // Folio P.02 reduced Sakaguchi-Kuramoto / Ott-Antonsen all-to-all Lorentzian model
        // (parity with skills/physics/p02/verify_p02_kuramoto_cilia.py).
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const hPcl = Number.isFinite(raw0) ? Math.min(10.0, Math.max(2.0, raw0)) : 7.0;
        const solids = Number.isFinite(raw1) ? Math.min(10.0, Math.max(1.0, raw1)) : 2.0;
        if (atpOut) atpOut.textContent = `${hPcl.toFixed(1)} μm`;
        if (vmOut) vmOut.textContent = `${solids.toFixed(1)}%`;
        if (inlineAtp) inlineAtp.textContent = `h_PCL = ${hPcl.toFixed(1)} μm`;

        const lC = 7.0;
        const hCol = 3.5;
        const f0 = 14.0;
        const gamma = Math.PI;
        const alpha = Math.PI / 6.0;
        const k0 = 32.0;
        const lam0 = 24.0;
        const s = Math.min(1.0, Math.max(0.0, (hPcl - hCol) / (lC - hCol)));
        const drag = (1.0 + 0.20 * Math.pow(solids / 2.0, 2)) / 1.20;
        const kEff = (k0 * s * s) / drag;
        const kC = (2.0 * gamma) / Math.cos(alpha);
        const kRatio = kEff / kC;
        const fDrive = (f0 * s) / drag;

        let rOrder = 0.0;
        let fColl = 0.0;
        let vWave = 0.0;
        let regime = "";
        if (hPcl <= hCol || s <= 0.0) {
          regime = isEs
            ? "COLAPSO ESTÉRICO (h_PCL ≤ 3.5 μm, MODELO)"
            : "STERIC COLLAPSE (h_PCL ≤ 3.5 μm, MODEL)";
        } else if (kEff <= kC) {
          regime = isEs
            ? "DESINCRONIZADA (K ≤ K_c, MODELO)"
            : "DESYNCHRONIZED (K ≤ K_c, MODEL)";
        } else {
          rOrder = Math.sqrt(1.0 - kC / kEff);
          const omega = 2.0 * Math.PI * fDrive - 0.5 * kEff * Math.sin(alpha) * (1.0 + rOrder * rOrder);
          fColl = omega / (2.0 * Math.PI);
          vWave = lam0 * fColl;
          regime = rOrder >= 0.70
            ? (isEs ? "ONDA METACRÓNICA SINCRONIZADA (r ≥ 0.70, MODELO)" : "SYNCHRONIZED METACHRONAL WAVE (r ≥ 0.70, MODEL)")
            : (isEs ? "COHERENCIA PARCIAL (0 < r < 0.70, MODELO)" : "PARTIAL COHERENCE (0 < r < 0.70, MODEL)");
        }

        const modWord = isEs ? "modelo" : "model";
        const unlockedWord = isEs ? "desacoplada" : "unlocked";
        const assumedWord = isEs ? "asumida" : "assumed";
        const noWaveWord = isEs ? "sin onda coherente" : "no coherent wave";
        if (effOut) {
          effOut.textContent = rOrder > 0.0
            ? `${fColl.toFixed(2)} Hz (f_drive = ${fDrive.toFixed(2)} Hz, ${modWord})`
            : `0.00 Hz (f_drive = ${fDrive.toFixed(2)} Hz, ${unlockedWord}, ${modWord})`;
        }
        if (ratioOut) {
          ratioOut.textContent = rOrder > 0.0
            ? `${vWave.toFixed(1)} μm/s (λ_0 = 24 μm ${assumedWord}, ${modWord})`
            : `0.0 μm/s (${noWaveWord}, ${modWord})`;
        }
        if (outR2) {
          outR2.textContent = `${rOrder.toFixed(3)} (K/K_c = ${kRatio.toFixed(2)}, ${modWord})`;
        }
        if (statusOut) statusOut.textContent = regime;
        const statusBox = findEl("out-status-box");
        if (statusBox) statusBox.setAttribute("data-alert", rOrder > 0.0 ? "false" : "true");

        const mucusH = 24.0 + (solids - 1.0) * 1.5;
        const mucusBottom = 148.0 - (hPcl - 2.0) * 8.0;
        const mucusY = mucusBottom - mucusH;
        const mucusBar = findEl("tp-p02-mucus-bar");
        if (mucusBar) {
          mucusBar.setAttribute("y", mucusY.toFixed(1));
          mucusBar.setAttribute("height", mucusH.toFixed(1));
          mucusBar.setAttribute("fill-opacity", Math.min(0.42, 0.12 + 0.03 * solids).toFixed(2));
        }
        const amp = rOrder > 0.0 ? 4.0 + 14.0 * rOrder : 0.0;
        const baseY = mucusBottom + 10.0;
        const hi = (baseY - amp).toFixed(1);
        const lo = (baseY + amp).toFixed(1);
        const by = baseY.toFixed(1);
        const wavePath = findEl("tp-p02-wave-path");
        if (wavePath) {
          wavePath.setAttribute(
            "d",
            `M 80 ${by} Q 112.5 ${hi} 145 ${by} Q 177.5 ${lo} 210 ${by} ` +
            `Q 242.5 ${hi} 275 ${by} Q 307.5 ${lo} 340 ${by} ` +
            `Q 372.5 ${hi} 405 ${by} Q 437.5 ${lo} 470 ${by} ` +
            `Q 502.5 ${hi} 535 ${by} Q 567.5 ${lo} 600 ${by}`
          );
        }
        const bannerText = findEl("tp-p02-banner-text");
        if (bannerText) {
          bannerText.textContent = isEs
            ? `Sakaguchi–Kuramoto (modelo) · r = ${rOrder.toFixed(3)} · f_coll = ${fColl.toFixed(2)} Hz · v_wave = ${vWave.toFixed(1)} μm/s`
            : `Sakaguchi–Kuramoto (model) · r = ${rOrder.toFixed(3)} · f_coll = ${fColl.toFixed(2)} Hz · v_wave = ${vWave.toFixed(1)} μm/s`;
        }
        const subText = findEl("tp-p02-sub-text");
        if (subText) {
          subText.textContent = isEs
            ? `h_PCL = ${hPcl.toFixed(1)} μm · sólidos w = ${solids.toFixed(1)}% · K/K_c = ${kRatio.toFixed(2)} (α = π/6, λ_0 = 24 μm asumida)`
            : `h_PCL = ${hPcl.toFixed(1)} μm · solids w = ${solids.toFixed(1)}% · K/K_c = ${kRatio.toFixed(2)} (α = π/6, λ_0 = 24 μm assumed)`;
        }
        if (effOut) syncSvgStageTelemetry("p02", effOut.textContent);
        return;
      }
      if (slug === "p03") {
        // Folio P.03 de Gennes flexible-chain scaling, 4-parameter Carreau (1972, a=2, n=0.30),
        // Ogston (1958) static void fraction K, and piecewise subdiffusion teaching closure
        // (checked by skills/physics/p03/verify_p03_mucus_rheology.py; not medical advice).
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const wPct = Number.isFinite(raw0) ? Math.min(10.0, Math.max(1.0, raw0)) : 2.0;
        const dpNm = Number.isFinite(raw1) ? Math.min(150.0, Math.max(20.0, raw1)) : 65.0;
        if (atpOut) atpOut.textContent = `${wPct.toFixed(1)} %`;
        if (vmOut) vmOut.textContent = `${dpNm.toFixed(0)} nm`;
        if (inlineAtp) {
          const wStr = wPct.toFixed(1);
          inlineAtp.textContent = `w = ${wStr}%`;
          inlineAtp.setAttribute("aria-valuenow", wStr);
          inlineAtp.setAttribute(
            "aria-valuetext",
            isEs ? `Fracción de sólidos de mucina w = ${wStr}%` : `Mucin Solids Fraction w = ${wStr}%`
          );
        }

        const xiNm = 140.0 * Math.pow(2.0 / wPct, 0.75);
        const ratio = dpNm / xiNm;
        const alpha = dpNm < xiNm
          ? Math.max(0.10, Math.min(0.95, 1.0 - 0.40 * ratio))
          : Math.max(0.05, 0.20 * (xiNm / dpNm));
        const rP = 0.5 * dpNm;
        const kVoid = Math.exp(-Math.PI * Math.pow(rP / xiNm, 2));
        const eta0 = 0.01 * Math.exp(0.85 * wPct);
        const etaInf = 0.001;
        const lam = 0.05 * Math.pow(wPct, 1.8);
        const x10 = lam * 10.0;
        const etaCilia = etaInf + (eta0 - etaInf) * Math.pow(1.0 + x10 * x10, (0.30 - 1.0) / 2.0);
        const plugSolids = wPct >= 7.0;
        const caged = dpNm >= xiNm;

        let regime;
        if (!caged && !plugSolids) {
          regime = isEs
            ? "PENETRACIÓN MÓVIL (d_p < ξ, MODELO)"
            : "MOBILE PENETRATION (d_p < ξ, MODEL)";
        } else if (!caged && plugSolids) {
          regime = isEs
            ? "TAPÓN DENSO, PARTÍCULA PEQUEÑA (w ≥ 7%, d_p < ξ, MODELO)"
            : "HIGH-SOLIDS PLUG, SMALL PARTICLE (w ≥ 7%, d_p < ξ, MODEL)";
        } else if (caged && !plugSolids) {
          regime = isEs
            ? "ATRAPAMIENTO ESTÉRICO (d_p ≥ ξ, MODELO)"
            : "STERIC CAGING (d_p ≥ ξ, MODEL)";
        } else {
          regime = isEs
            ? "DETENCIÓN EN TAPÓN DE MOCO (w ≥ 7%, d_p ≥ ξ, MODELO)"
            : "MUCUS PLUG ARREST (w ≥ 7%, d_p ≥ ξ, MODEL)";
        }

        if (effOut) {
          effOut.textContent = isEs
            ? `${xiNm.toFixed(1)} nm (w = ${wPct.toFixed(1)}%, modelo ξ_0 = 140 nm)`
            : `${xiNm.toFixed(1)} nm (w = ${wPct.toFixed(1)}%, ξ_0 = 140 nm model)`;
        }
        if (ratioOut) {
          ratioOut.textContent = isEs
            ? `${alpha.toFixed(3)} (d_p/ξ = ${ratio.toFixed(3)}, K = ${kVoid.toFixed(3)}, modelo)`
            : `${alpha.toFixed(3)} (d_p/ξ = ${ratio.toFixed(3)}, K = ${kVoid.toFixed(3)}, model)`;
        }
        if (outR2) {
          outR2.textContent = isEs
            ? `${eta0.toFixed(3)} Pa·s (η(10 s⁻¹) = ${etaCilia.toFixed(3)} Pa·s, modelo)`
            : `${eta0.toFixed(3)} Pa·s (η(10 s⁻¹) = ${etaCilia.toFixed(3)} Pa·s, model)`;
        }
        if (statusOut) statusOut.textContent = regime;
        const statusBox = findEl("out-status-box");
        if (statusBox) statusBox.setAttribute("data-alert", caged ? "true" : "false");

        const activeY2 = 180.0 - 145.0 * alpha;
        const activeLine = findEl("tp-p03-active-line");
        if (activeLine) {
          activeLine.setAttribute("y2", activeY2.toFixed(1));
          activeLine.setAttribute("stroke", caged ? "var(--tp-minium)" : "var(--tp-verdigris)");
        }
        const bannerText = findEl("tp-p03-banner-text");
        if (bannerText) {
          bannerText.textContent = isEs
            ? `Modelo · w = ${wPct.toFixed(1)}% · ξ = ${xiNm.toFixed(1)} nm · d_p = ${dpNm.toFixed(0)} nm · α = ${alpha.toFixed(3)}`
            : `Model · w = ${wPct.toFixed(1)}% · ξ = ${xiNm.toFixed(1)} nm · d_p = ${dpNm.toFixed(0)} nm · α = ${alpha.toFixed(3)}`;
          bannerText.setAttribute("fill", caged ? "var(--tp-minium)" : "var(--tp-verdigris)");
        }
        const subText = findEl("tp-p03-sub-text");
        if (subText) {
          subText.textContent = isEs
            ? `Vacío Ogston K = ${kVoid.toFixed(3)} · η_0 = ${eta0.toFixed(3)} Pa·s · η(10 s⁻¹) = ${etaCilia.toFixed(3)} Pa·s`
            : `Ogston void K = ${kVoid.toFixed(3)} · η_0 = ${eta0.toFixed(3)} Pa·s · η(10 s⁻¹) = ${etaCilia.toFixed(3)} Pa·s`;
        }
        if (effOut) syncSvgStageTelemetry("p03", effOut.textContent);
        return;
      }
      if (slug === "p04") {
        // Folio P.04 ideal 1:1 Donnan & de Gennes 9/4 two-gel algebraic teaching model
        // (verified by skills/physics/p04/verify_p04_donnan_brush.py; not medical advice).
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const gCl = Number.isFinite(raw0) ? Math.min(2.0, Math.max(0.0, raw0)) : 1.0;
        const gNa = Number.isFinite(raw1) ? Math.min(3.0, Math.max(0.5, raw1)) : 1.0;
        if (atpOut) atpOut.textContent = `${gCl.toFixed(1)} x`;
        if (vmOut) vmOut.textContent = `${gNa.toFixed(1)} x`;
        if (inlineAtp) {
          const gClStr = gCl.toFixed(1);
          inlineAtp.textContent = `g_Cl = ${gClStr} x`;
          inlineAtp.setAttribute("aria-valuenow", gClStr);
          inlineAtp.setAttribute(
            "aria-valuetext",
            isEs ? `Factor de conductancia CFTR g_Cl = ${gClStr} x` : `CFTR Conductance Factor g_Cl = ${gClStr} x`
          );
        }

        const rtJMol = 8.314462618 * 310.0;
        const cS = 150.0;
        const h0Um = 7.0;
        const cf0Mm = 8.4;
        const jNet = 2.0 * gCl - 1.5 * gNa;
        const wPct = 2.0 * Math.exp(0.3 * (0.5 - jNet));
        const piMuc = 200.0 * Math.pow(wPct / 2.0, 2.25);
        const piBrush0 = rtJMol * (Math.hypot(2.0 * cS, cf0Mm) - 2.0 * cS);
        let hPcl = h0Um;
        if (piMuc > piBrush0) {
          const u = piMuc / rtJMol;
          const cfEq = Math.sqrt(u * u + 4.0 * cS * u);
          hPcl = cfEq > 0.0 ? Math.min(h0Um, h0Um * (cf0Mm / cfEq)) : h0Um;
        }
        const signJ = jNet >= 0.0 ? "+" : "−";
        const jStr = `${signJ}${Math.abs(jNet).toFixed(2)}`;
        const isAlert = hPcl < 3.5;
        let regimeText;
        if (hPcl >= 6.5) {
          regimeText = isEs
            ? "CEPILLO HIDRATADO (h_PCL ≥ 6.5 μm, MODELO)"
            : "HYDRATED BRUSH (h_PCL ≥ 6.5 μm, MODEL)";
        } else if (hPcl >= 3.5) {
          regimeText = isEs
            ? "COMPRESIÓN PARCIAL (3.5 ≤ h_PCL < 6.5 μm, MODELO)"
            : "PARTIAL COMPRESSION (3.5 ≤ h_PCL < 6.5 μm, MODEL)";
        } else {
          regimeText = isEs
            ? "COLAPSO OSMÓTICO (h_PCL < 3.5 μm, MODELO)"
            : "OSMOTIC COLLAPSE (h_PCL < 3.5 μm, MODEL)";
        }
        if (effOut) {
          effOut.textContent = isEs
            ? `${hPcl.toFixed(2)} μm (Π_cepillo,0 = ${piBrush0.toFixed(1)} Pa, modelo)`
            : `${hPcl.toFixed(2)} μm (Π_brush,0 = ${piBrush0.toFixed(1)} Pa, model)`;
        }
        if (ratioOut) {
          ratioOut.textContent = isEs
            ? `${piMuc.toFixed(1)} Pa (w = ${wPct.toFixed(2)}%, modelo)`
            : `${piMuc.toFixed(1)} Pa (w = ${wPct.toFixed(2)}%, model)`;
        }
        if (outR2) {
          outR2.textContent = isEs
            ? `${jStr} μEq/(cm²·h) (modelo)`
            : `${jStr} μEq/(cm²·h) (model)`;
        }
        if (statusOut) statusOut.textContent = regimeText;
        const statusBox = findEl("out-status-box");
        if (statusBox) statusBox.setAttribute("data-alert", isAlert ? "true" : "false");

        const opDot = findEl("tp-p04-op-dot");
        if (opDot) {
          const wClamped = Math.max(0.5, Math.min(9.5, wPct));
          const opX = 70.0 + ((wClamped - 0.5) / 9.0) * 540.0;
          const loLog = Math.log10(20.0);
          const hiLog = Math.log10(10000.0);
          const lv = Math.log10(Math.max(20.0, Math.min(10000.0, piMuc)));
          const opY = 180.0 - ((lv - loLog) / (hiLog - loLog)) * 148.0;
          opDot.setAttribute("cx", opX.toFixed(1));
          opDot.setAttribute("cy", opY.toFixed(1));
          opDot.setAttribute("fill", isAlert ? "var(--tp-minium)" : (hPcl >= 6.5 ? "var(--tp-verdigris)" : "var(--tp-sienna)"));
        }
        const bannerText = findEl("tp-p04-banner-text");
        if (bannerText) {
          bannerText.textContent = isEs
            ? `Cepillo de Donnan (modelo) · h_PCL = ${hPcl.toFixed(2)} μm · Π_muc = ${piMuc.toFixed(1)} Pa · J_net = ${jStr}`
            : `Donnan Brush (model) · h_PCL = ${hPcl.toFixed(2)} μm · Π_muc = ${piMuc.toFixed(1)} Pa · J_net = ${jStr}`;
        }
        const subText = findEl("tp-p04-sub-text");
        if (subText) {
          subText.textContent = isEs
            ? `Sólidos del modelo w = ${wPct.toFixed(2)}% · log Π_muc (20–10,000 Pa) · c_s = 150 mM, c_f0 = 8.40 mM`
            : `Model mucus solids w = ${wPct.toFixed(2)}% · log Π_muc (20–10,000 Pa) · c_s = 150 mM, c_f0 = 8.40 mM`;
        }
        if (effOut) syncSvgStageTelemetry("p04", effOut.textContent);
        return;
      }
      if (slug === "p05") {
        // Folio P.05 1D truncated parabolic WKB & Bell (1959) tunneling model at assumed T = 310 K
        // using CODATA-2022 SI constants and stated free-atom masses m_H = 1.007825032 u, m_D = 2.014101778 u.
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const dxAng = Number.isFinite(raw0) ? Math.min(1.40, Math.max(0.85, raw0)) : 0.95;
        const dvKcal = Number.isFinite(raw1) ? Math.min(10.0, Math.max(4.0, raw1)) : 8.0;
        if (atpOut) atpOut.textContent = `Δx = ${dxAng.toFixed(2)} Å`;
        if (vmOut) vmOut.textContent = `ΔV = ${dvKcal.toFixed(1)} kcal/mol`;
        if (inlineAtp) inlineAtp.textContent = `Δx = ${dxAng.toFixed(2)} Å`;
        const hbar = 1.054571817e-34;
        const kb = 1.380649e-23;
        const kcalMolJ = 4184.0 / 6.02214076e23;
        const amuKg = 1.66053906892e-27;
        const mH = 1.007825032 * amuKg;
        const mD = 2.014101778 * amuKg;
        const tempK = 310.0;
        const dxM = dxAng * 1.0e-10;
        const dvJ = dvKcal * kcalMolJ;
        const actH = (Math.PI * dxM * Math.sqrt(2.0 * mH * dvJ)) / (2.0 * hbar);
        const tWkbH = Math.exp(-actH);
        const omH = (2.0 * Math.sqrt((2.0 * dvJ) / mH)) / dxM;
        const omD = (2.0 * Math.sqrt((2.0 * dvJ) / mD)) / dxM;
        const ubH = (hbar * omH) / (kb * tempK);
        const ubD = (hbar * omD) / (kb * tempK);
        const kapH = ubH < 1.0e-12 ? 1.0 : (0.5 * ubH) / Math.sin(0.5 * ubH);
        const kapD = ubD < 1.0e-12 ? 1.0 : (0.5 * ubD) / Math.sin(0.5 * ubD);
        const kapRatio = kapH / kapD;
        const sup = (s) => s.replace(/[-0-9]/g, (c) => "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"["-0123456789".indexOf(c)]);
        const [mant, ex] = tWkbH.toExponential(2).split("e");
        const sciStr = `${mant} × 10${sup(String(Number(ex)))}`;
        const modWord = isEs ? "modelo" : "model";
        const atWord = isEs ? "a" : "at";
        const zpeWord = isEs ? "sin ZPE" : "ZPE excluded";
        if (effOut) effOut.textContent = `${sciStr} (Δx = ${dxAng.toFixed(2)} Å, ${modWord})`;
        if (ratioOut) ratioOut.textContent = `${kapH.toFixed(2)} (u_b = ${ubH.toFixed(2)} ${atWord} 310 K, ${modWord})`;
        if (outR2) outR2.textContent = `${kapRatio.toFixed(2)} (κ_D = ${kapD.toFixed(2)}; ${zpeWord}, ${modWord})`;
        if (statusOut) {
          statusOut.textContent = isEs
            ? (ubH >= 4.0 ? "CORRECCIÓN DE TÚNEL MODERADA (u_b ≥ 4.0 MODELO)" : "CORRECCIÓN DE TÚNEL DÉBIL (u_b < 4.0 MODELO)")
            : (ubH >= 4.0 ? "MODERATE TUNNELING CORRECTION (u_b ≥ 4.0 MODEL)" : "WEAK TUNNELING CORRECTION (u_b < 4.0 MODEL)");
        }
        const crestText = findEl("tp-p05-crest-text");
        if (crestText) {
          crestText.textContent = isEs
            ? `Cresta Parabólica ΔV = ${dvKcal.toFixed(1)} kcal/mol · T = 310 K (asumida)`
            : `Parabolic Barrier Crest ΔV = ${dvKcal.toFixed(1)} kcal/mol · T = 310 K (assumed)`;
        }
        const telemText = findEl("tp-p05-telemetry-text");
        if (telemText) {
          telemText.textContent = `Δx = ${dxAng.toFixed(2)} Å · T_WKB(H) = ${sciStr} · κ_tun(H) = ${kapH.toFixed(2)} · κ_H/κ_D = ${kapRatio.toFixed(2)}`;
        }
        const halfSpan = 42.0 + (dxAng - 0.85) * 90.0;
        const lx = 290.0 - halfSpan;
        const rx = 290.0 + halfSpan;
        const turnY = 148.0;
        const apexY = 98.0 - ((dvKcal - 4.0) / 6.0) * 45.0;
        const ctrlY = 2.0 * apexY - turnY;
        const barrierPath = findEl("tp-p05-barrier-path");
        if (barrierPath) {
          barrierPath.setAttribute(
            "d",
            `M 80 175 L ${lx.toFixed(1)} ${turnY.toFixed(0)} Q 290 ${ctrlY.toFixed(1)} ${rx.toFixed(1)} ${turnY.toFixed(0)} L 560 175`
          );
        }
        const wavePath = findEl("tp-p05-wave-path");
        if (wavePath) {
          const amp = Math.max(4.0, Math.min(16.0, 26.0 - 0.85 * actH));
          const hi = (turnY - amp).toFixed(1);
          const lo = (turnY + amp).toFixed(1);
          wavePath.setAttribute(
            "d",
            `M ${(lx - 140).toFixed(1)} 148 Q ${(lx - 122.5).toFixed(1)} 128 ${(lx - 105).toFixed(1)} 148 ` +
            `Q ${(lx - 87.5).toFixed(1)} 168 ${(lx - 70).toFixed(1)} 148 Q ${(lx - 52.5).toFixed(1)} 128 ${(lx - 35).toFixed(1)} 148 ` +
            `Q ${(lx - 17.5).toFixed(1)} 168 ${lx.toFixed(1)} 148 L ${rx.toFixed(1)} 148 ` +
            `Q ${(rx + 17.5).toFixed(1)} ${hi} ${(rx + 35).toFixed(1)} 148 Q ${(rx + 52.5).toFixed(1)} ${lo} ${(rx + 70).toFixed(1)} 148 ` +
            `Q ${(rx + 87.5).toFixed(1)} ${hi} ${(rx + 105).toFixed(1)} 148 Q ${(rx + 122.5).toFixed(1)} ${lo} ${(rx + 140).toFixed(1)} 148`
          );
        }
        if (effOut) syncSvgStageTelemetry("p05", effOut.textContent);
        return;
      }
      if (slug === "p06") {
        const nNe = v0;
        const vmBias = v1;
        if (atpOut) atpOut.textContent = `${nNe.toFixed(1)} k_B T`;
        if (vmOut) vmOut.textContent = `${vmBias.toFixed(0)} mV`;
        if (inlineAtp) inlineAtp.textContent = `drive = ${nNe.toFixed(1)} k_B T`;
        // The readouts on this page are the essay's stated reference values; this lab does not model them, so it only updates the slider labels.
        return;
      }
      if (slug === "p07") {
        const hMm = v0;
        const xMode = v1;
        if (atpOut) atpOut.textContent = `h = ${hMm.toFixed(0)} mm`;
        if (vmOut) vmOut.textContent = `δ_wing = ${xMode.toFixed(0)}°`;
        if (inlineAtp) inlineAtp.textContent = `h = ${hMm.toFixed(0)} mm`;
        // The readouts on this page are the essay's stated reference values; this lab does not model them, so it only updates the slider labels.
        return;
      }
      if (slug === "p08") {
        // Folio P.08 law: 2 d sqrt(n_f^2 - sin^2 θ_i) = m λ, read in second order (m = 2)
        // (checked by skills/physics/p08/verify_p08_bragg_brdf.py).
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const thetaDeg = Number.isFinite(raw0) ? Math.min(75.0, Math.max(0.0, raw0)) : 28.0;
        const dNm = Number.isFinite(raw1) ? Math.min(360.0, Math.max(140.0, raw1)) : 240.0;
        const round0 = (v) => String(Math.floor(v + 0.5 + 1e-12));
        const round1Signed = (v) => {
          const sign = v < 0 ? "-" : "";
          const mag = Math.floor(Math.abs(v) * 10.0 + 0.5 + 1e-12) / 10.0;
          return sign + mag.toFixed(1);
        };
        const thetaStr = round0(thetaDeg);
        const dStr = round0(dNm);
        if (atpOut) atpOut.textContent = `θ_i = ${thetaStr}°`;
        if (vmOut) vmOut.textContent = `d_film = ${dStr} nm`;
        if (inlineAtp) {
          inlineAtp.textContent = `θ_i = ${thetaStr}°`;
          inlineAtp.setAttribute("aria-valuenow", thetaStr);
          inlineAtp.setAttribute(
            "aria-valuetext",
            isEs ? `Ángulo de visión incidente θ_i = ${thetaStr}°` : `Incident viewing angle θ_i = ${thetaStr}°`
          );
        }
        const nFilm = 2.45;
        const order = 2.0;
        const sinTheta = Math.sin((thetaDeg * Math.PI) / 180.0);
        const lam0 = (2.0 * dNm * nFilm) / order;
        const lamTheta = (2.0 * dNm * Math.sqrt(nFilm * nFilm - sinTheta * sinTheta)) / order;
        const dLam = lamTheta - lam0;
        const lam0Str = round0(lam0);
        const lamThetaStr = round1Signed(lamTheta);
        const dLamStr = Math.abs(dLam) < 0.05 ? "0.0" : round1Signed(dLam).replace("-", "−");
        const visible = lamTheta >= 380.0 && lamTheta <= 780.0;
        if (effOut) {
          effOut.textContent = isEs
            ? `λ_peak = ${lam0Str} nm a 0° (m = 2)`
            : `λ_peak = ${lam0Str} nm at 0° (m = 2)`;
        }
        if (ratioOut) {
          ratioOut.textContent = isEs
            ? `Δλ = ${dLamStr} nm (a θ_i = ${thetaStr}°)`
            : `Δλ = ${dLamStr} nm (at θ_i = ${thetaStr}°)`;
        }
        if (outR2) {
          outR2.textContent = isEs
            ? "F ≈ 0.18 (valor ilustrativo fijo) · GGX α_r = 0.04"
            : "F ≈ 0.18 (fixed illustrative value) · GGX α_r = 0.04";
        }
        if (statusOut) {
          statusOut.textContent = isEs
            ? (visible ? "PICO EN BANDA VISIBLE (MODELO)" : "PICO FUERA DE BANDA VISIBLE (MODELO)")
            : (visible ? "PEAK IN VISIBLE BAND (MODEL)" : "PEAK OUTSIDE VISIBLE BAND (MODEL)");
        }
        const statusBox = findEl("out-status-box");
        if (statusBox) statusBox.setAttribute("data-alert", visible ? "false" : "true");
        const layerText = findEl("tp-p08-layer-text");
        if (layerText) {
          layerText.textContent = isEs
            ? `Capa dieléctrica TiO₂ (n_f = 2.45 · d_film = ${dStr} nm)`
            : `TiO₂ Dielectric Layer (n_f = 2.45 · d_film = ${dStr} nm)`;
        }
        const svgText = findEl("tp-p08-lambda-text");
        if (svgText) {
          svgText.textContent = isEs
            ? `Pico λ(0°) = ${lam0Str} nm → λ(${thetaStr}°) = ${lamThetaStr} nm (m = 2 · Δλ = ${dLamStr} nm)`
            : `Peak λ(0°) = ${lam0Str} nm → λ(${thetaStr}°) = ${lamThetaStr} nm (m = 2 · Δλ = ${dLamStr} nm)`;
        }
        const rayIn = findEl("tp-p08-ray-in");
        const rayRef1 = findEl("tp-p08-ray-ref1");
        const rayRef2 = findEl("tp-p08-ray-ref2");
        const dx = 18.0 + 78.0 * sinTheta;
        if (rayIn) rayIn.setAttribute("x1", (155.0 - dx).toFixed(1));
        if (rayRef1) rayRef1.setAttribute("x2", (155.0 + dx).toFixed(1));
        if (rayRef2) rayRef2.setAttribute("x2", (221.0 + dx).toFixed(1));
        syncSvgStageTelemetry("p08", `λ(${thetaStr}°) = ${lamThetaStr} nm (Δλ = ${dLamStr} nm)`);
        return;
      }
      if (slug === "p09") {
        // Folio P.09: Taylor 49.29° cone, Gañán-Calvo rescaling & assumed Rayleigh ratio
        // (checked by skills/physics/p09/verify_p09_taylor_cone.py).
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const qFlow = v0;
        const kCond = v1;
        if (atpOut) atpOut.textContent = `Q = ${qFlow.toFixed(2)} μL/min`;
        if (vmOut) vmOut.textContent = `K = ${kCond.toFixed(2)} S/m`;
        if (inlineAtp) {
          inlineAtp.textContent = `Q = ${qFlow.toFixed(2)} μL/min`;
          inlineAtp.setAttribute("aria-valuenow", qFlow.toFixed(2));
          inlineAtp.setAttribute(
            "aria-valuetext",
            isEs ? `Caudal volumétrico Q = ${qFlow.toFixed(2)} μL/min` : `Liquid volumetric flow rate Q = ${qFlow.toFixed(2)} μL/min`
          );
        }
        // 2.42 μm is a fixed reference at Q = 1.20 μL/min, K = 0.45 S/m, rescaled by the Gañán-Calvo exponents.
        const dDrop = 2.42 * Math.pow(qFlow / 1.20, 0.5) * Math.pow(0.45 / Math.max(0.04, kCond), 1 / 6);
        const qRatio = 0.68; // assumed, not computed
        const inWindow = dDrop >= 1.5 && dDrop <= 3.5;
        const atRef = Math.abs(qFlow - 1.20) < 1e-9 && Math.abs(kCond - 0.45) < 1e-9;
        if (effOut) effOut.textContent = isEs ? `49.29° (cero de P_{1/2})` : `49.29° (P_{1/2} Zero)`;
        if (ratioOut) {
          ratioOut.textContent = isEs
            ? `${dDrop.toFixed(2)} μm (${atRef ? "referencia fija, " : ""}${inWindow ? "en" : "fuera de"} ventana 1.5–3.5 μm)`
            : `${dDrop.toFixed(2)} μm (${atRef ? "fixed reference, " : ""}${inWindow ? "in" : "outside"} 1.5–3.5 μm window)`;
        }
        if (outR2) {
          outR2.textContent = isEs
            ? `${qRatio.toFixed(2)} (supuesta, sin calcular)`
            : `${qRatio.toFixed(2)} (assumed, not computed)`;
        }
        if (statusOut) {
          statusOut.textContent = isEs
            ? (inWindow ? "DENTRO DE LA VENTANA DEL MODELO" : "FUERA DE LA VENTANA DEL MODELO")
            : (inWindow ? "INSIDE MODEL WINDOW" : "OUTSIDE MODEL WINDOW");
        }
        const statusBox = findEl("out-status-box");
        if (statusBox) statusBox.setAttribute("data-alert", inWindow ? "false" : "true");
        // Live-sync Plate P.09-A along quadratic Bézier M 380 165 Q 485 115 625 58
        // calibrated so d = 1.5 μm -> y = 136 (t = 0.284342) and d = 3.5 μm -> y = 92 (t = 0.696058).
        const opDot = findEl("tp-p09-op-dot");
        if (opDot) {
          const tLow = 0.284342;
          const tHigh = 0.696058;
          const t = Math.min(1.0, Math.max(0.0, tLow + ((dDrop - 1.5) / 2.0) * (tHigh - tLow)));
          const omt = 1.0 - t;
          const bx = omt * omt * 380.0 + 2.0 * omt * t * 485.0 + t * t * 625.0;
          const by = omt * omt * 165.0 + 2.0 * omt * t * 115.0 + t * t * 58.0;
          opDot.setAttribute("cx", bx.toFixed(1));
          opDot.setAttribute("cy", by.toFixed(1));
          opDot.setAttribute("fill", inWindow ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        const coneText = findEl("tp-p09-svg-cone-text");
        if (coneText) {
          const refLabel = atRef
            ? (isEs ? "referencia fija" : "fixed reference")
            : (isEs ? "reescalado del modelo" : "model rescaled");
          coneText.textContent = `P_{1/2}(cos 130.7°) = 0 · d_drop = ${dDrop.toFixed(2)} μm (${refLabel})`;
        }
        const rayleighText = findEl("tp-p09-rayleigh-text");
        if (rayleighText) {
          rayleighText.textContent = isEs
            ? `Razón de carga q / q_R = ${qRatio.toFixed(2)} (supuesta, < 1.00)`
            : `Charge Ratio q / q_R = ${qRatio.toFixed(2)} (assumed, < 1.00)`;
        }
        return;
      }
      if (slug === "p10") {
        // Folio P.10 Haldane-Raghu two-valley Chern number & illustrative slider model
        // (checked by skills/physics/p10/verify_p10_haldane_chern.py).
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        const mT = Number.isFinite(raw0) ? Math.min(0.90, Math.max(0.05, raw0)) : 0.55;
        const sigDef = Number.isFinite(raw1) ? Math.min(0.80, Math.max(0.0, raw1)) : 0.30;
        if (atpOut) atpOut.textContent = `m_T = ${mT.toFixed(2)}`;
        if (vmOut) vmOut.textContent = `σ_def = ${sigDef.toFixed(2)}`;
        if (inlineAtp) {
          const mtStr = mT.toFixed(2);
          inlineAtp.textContent = `m_T = ${mtStr}`;
          inlineAtp.setAttribute("aria-valuenow", mtStr);
          inlineAtp.setAttribute(
            "aria-valuetext",
            isEs ? `Parámetro de ruptura de inversión temporal m_T = ${mtStr}` : `Time-reversal breaking parameter m_T = ${mtStr}`
          );
        }
        const mP = 0.25;
        const gapClosing = Math.abs(mT - mP) < 1e-12;
        const chern = gapClosing ? null : (mT > mP ? 1 : 0);
        const gapPct = Math.abs(mT - mP) * 47.3;
        const transPct = chern === 1
          ? Math.max(96.5, 99.9 - 0.4 * sigDef)
          : Math.max(18.0, 92.0 - 85.0 * sigDef);
        const fmt1 = (v) => (Math.floor(v * 10.0 + 0.5 + 1e-12) / 10.0).toFixed(1);
        const gapPctStr = fmt1(gapPct);
        const transPctStr = fmt1(transPct);
        const isAlert = chern !== 1;
        let chernText;
        let verdictText;
        if (chern === 1) {
          chernText = isEs ? "C = +1 (Fase Topológica)" : "C = +1 (Topological Phase)";
          verdictText = isEs ? "MODO DE BORDE ESPERADO (C ≠ 0, MODELO)" : "EDGE MODE EXPECTED (C ≠ 0, MODEL)";
        } else if (gapClosing) {
          chernText = isEs ? "C indefinido (Cierre de Brecha)" : "C undefined (Dirac Gap Closing)";
          verdictText = isEs ? "CIERRE DE BRECHA (Punto de Dirac, C indefinido)" : "GAP CLOSING (Dirac Point, C undefined)";
        } else {
          chernText = isEs ? "C = 0 (Fase Trivial)" : "C = 0 (Trivial Phase)";
          verdictText = isEs ? "SIN MODO DE BORDE PROTEGIDO (C = 0, MODELO)" : "NO PROTECTED EDGE MODE (C = 0, MODEL)";
        }
        if (effOut) effOut.textContent = chernText;
        if (ratioOut) {
          ratioOut.textContent = isEs
            ? `${gapPctStr}% (brecha |m_T − m_P|, modelo)`
            : `${gapPctStr}% (|m_T − m_P| model gap)`;
        }
        if (outR2) {
          outR2.textContent = isEs
            ? `${transPctStr}% (modelo ilustrativo)`
            : `${transPctStr}% (illustrative model)`;
        }
        if (statusOut) statusOut.textContent = verdictText;
        const statusBox = findEl("out-status-box");
        if (statusBox) statusBox.setAttribute("data-alert", isAlert ? "true" : "false");

        const opDot = findEl("tp-p10-op-dot");
        if (opDot) {
          const tNorm = (mT - 0.05) / (0.90 - 0.05);
          const opX = 420.0 + tNorm * 165.0;
          const opY = 158.0 - tNorm * 92.0;
          opDot.setAttribute("cx", opX.toFixed(1));
          opDot.setAttribute("cy", opY.toFixed(1));
          opDot.setAttribute("fill", chern === 1 ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        const chiralLine = findEl("tp-p10-chiral-line");
        if (chiralLine) {
          chiralLine.setAttribute("stroke-opacity", chern === 1 ? "1.0" : "0.2");
        }
        const transText = findEl("tp-p10-svg-trans-text");
        if (transText) {
          const cShort = chern === 1 ? "+1" : (gapClosing ? (isEs ? "indef." : "undef") : "0");
          transText.textContent = isEs
            ? `Chern C = ${cShort} · Transmisión modelo T = ${transPctStr}%`
            : `Chern Number C = ${cShort} · Model Forward Transmission T = ${transPctStr}%`;
        }
        const gapText = findEl("tp-p10-gap-text");
        if (gapText) {
          const cShort = chern === 1 ? "+1" : (gapClosing ? (isEs ? "indef." : "undef") : "0");
          const gapLabel = chern === 1
            ? (isEs ? "Brecha topológica modelo" : "Model Topological Bandgap")
            : (gapClosing
              ? (isEs ? "Brecha modelo (cierre)" : "Model Bandgap (Closing)")
              : (isEs ? "Brecha trivial modelo" : "Model Trivial Bandgap"));
          gapText.textContent = `${gapLabel} Δω/ω_0 = ${gapPctStr}% (C = ${cShort})`;
        }
        if (effOut) syncSvgStageTelemetry("p10", effOut.textContent);
        return;
      }
      if (slug === "p11") {
        // Folio P.11 rotated surface-code threshold scaling & bilingual slider model
        // (checked by skills/physics/p11/verify_p11_surface_code_femoco.py).
        const doc = scope?.ownerDocument || document;
        const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
        const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
        const isEs = langAttr.toLowerCase().startsWith("es");
        let dCode = Number.isFinite(raw0) ? Math.round(raw0) : 27;
        dCode = Math.min(31, Math.max(5, dCode));
        if (dCode % 2 === 0) dCode = dCode < 31 ? dCode + 1 : 31;
        const pPhys = Number.isFinite(raw1) ? Math.min(0.015, Math.max(0.0005, raw1)) : 0.001;
        if (atpOut) atpOut.textContent = `d = ${dCode}`;
        if (vmOut) vmOut.textContent = `p = ${pPhys.toFixed(4)}`;
        if (inlineAtp) {
          inlineAtp.textContent = `d = ${dCode}`;
          inlineAtp.setAttribute("aria-valuenow", String(dCode));
          inlineAtp.setAttribute(
            "aria-valuetext",
            isEs ? `Distancia de código superficial rotado d = ${dCode}` : `Rotated surface-code distance d = ${dCode}`
          );
        }
        const pTh = 0.01;
        const expHalf = Math.floor((dCode + 1) / 2);
        const pLogRaw = 0.03 * Math.pow(pPhys / pTh, expHalf);
        const pLog = Math.min(0.5, pLogRaw);
        const cappedHalf = pLogRaw >= 0.5;
        const nPhys = 2 * dCode * dCode;
        const nBare = nPhys - 1;
        const atTh = Math.abs(pPhys - pTh) <= 1e-12;
        const belowTh = pPhys < pTh - 1e-12;
        const meetsTarget = belowTh && pLog < 1e-12;
        const sup = (s) => s.replace(/[-0-9]/g, (c) => "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"["-0123456789".indexOf(c)]);
        const [mant, ex] = pLog.toExponential(1).split("e");
        const sciStr = `${mant} × 10${sup(String(Number(ex)))}`;
        let effText;
        let statusText;
        let isAlert = true;
        if (meetsTarget) {
          effText = isEs ? `${sciStr} (Tolerante a Fallos)` : `${sciStr} (Fault-Tolerant)`;
          statusText = isEs ? "SOLO ESTIMACIÓN DE RECURSOS" : "RESOURCE ESTIMATE ONLY";
          isAlert = false;
        } else if (belowTh) {
          effText = isEs ? `${sciStr} (Bajo Umbral, > 10⁻¹²)` : `${sciStr} (Sub-Threshold, > 10⁻¹²)`;
          statusText = isEs
            ? "BAJO UMBRAL 1% · SUBE d PARA < 10⁻¹² (MODELO)"
            : "BELOW 1% THRESHOLD · RAISE d FOR < 10⁻¹² (MODEL)";
        } else if (atTh) {
          effText = isEs ? `${sciStr} (En Umbral 1%)` : `${sciStr} (At 1% Threshold)`;
          statusText = isEs
            ? "EN UMBRAL MODELO 1% (SIN SUPRESIÓN CON d)"
            : "AT 1% MODEL THRESHOLD (NO d SUPPRESSION)";
        } else {
          effText = cappedHalf
            ? (isEs ? "0.50 (Tope 50%, > p_th)" : "0.50 (50% Flip Cap, > p_th)")
            : (isEs ? `${sciStr} (Amplificado, > p_th)` : `${sciStr} (Amplified, > p_th)`);
          statusText = isEs
            ? "SOBRE UMBRAL MODELO 1% (AMPLIFICACIÓN DE ERROR)"
            : "ABOVE 1% MODEL THRESHOLD (ERROR AMPLIFICATION)";
        }
        if (effOut) effOut.textContent = effText;
        if (ratioOut) {
          ratioOut.textContent = isEs
            ? `${nPhys.toLocaleString("en-US")} Físicos / Lógico`
            : `${nPhys.toLocaleString("en-US")} Physical / Logical`;
        }
        if (outR2) {
          outR2.textContent = isEs
            ? "≤ 1.0 kcal/mol (Meta, No Ejecutada)"
            : "≤ 1.0 kcal/mol (Target, Not Run)";
        }
        if (statusOut) statusOut.textContent = statusText;
        const statusBox = findEl("out-status-box");
        if (statusBox) statusBox.setAttribute("data-alert", isAlert ? "true" : "false");

        const paramsText = findEl("tp-p11-params-text");
        if (paramsText) {
          const cmpSym = belowTh ? "<" : (atTh ? "=" : ">");
          paramsText.textContent = isEs
            ? `d = ${dCode} (parche 2d²−1 = ${nBare.toLocaleString("en-US")}) · p = ${pPhys.toFixed(4)} ${cmpSym} p_th = 0.01`
            : `d = ${dCode} (patch 2d²−1 = ${nBare.toLocaleString("en-US")}) · p = ${pPhys.toFixed(4)} ${cmpSym} p_th = 0.01`;
        }
        const plogText = findEl("tp-p11-plog-text");
        if (plogText) {
          const pDisp = (!belowTh && !atTh && cappedHalf) ? (isEs ? "0.50 (tope)" : "0.50 (cap)") : sciStr;
          plogText.textContent = isEs
            ? `p_L = ${pDisp} / ciclo (escala modelo)`
            : `p_L = ${pDisp} per cycle (Model Scaling)`;
        }
        const opDot = findEl("tp-p11-op-dot");
        if (opDot) {
          const dNorm = (dCode - 5.0) / (31.0 - 5.0);
          const opX = 366.0 + dNorm * 180.0;
          opDot.setAttribute("cx", opX.toFixed(1));
          opDot.setAttribute("fill", meetsTarget ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        const suppBar = findEl("tp-p11-supp-bar");
        if (suppBar) {
          const negLog = Math.min(18.0, Math.max(0.3, -Math.log10(Math.max(1e-18, pLog))));
          const barW = Math.min(220.0, Math.max(10.0, (negLog / 18.0) * 220.0));
          suppBar.setAttribute("width", barW.toFixed(1));
          suppBar.setAttribute("fill", belowTh ? "var(--tp-verdigris)" : "var(--tp-minium)");
        }
        if (effOut) syncSvgStageTelemetry("p11", effOut.textContent);
        return;
      }
      if (slug === "p12") {
        const negLogKn = v0;
        const reK = v1;
        const kn = Math.pow(10, -negLogKn);
        if (atpOut) atpOut.textContent = `Kn = ${kn.toExponential(1)}`;
        if (vmOut) vmOut.textContent = `Re = ${Math.round(reK * 1000).toLocaleString("en-US")}`;
        if (inlineAtp) inlineAtp.textContent = `Kn = ${kn.toExponential(1)}`;
        const safe = negLogKn >= 2.0;
        const sup = (s) => s.replace(/[-0-9]/g, (c) => "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"["-0123456789".indexOf(c)]);
        const [mant, ex] = kn.toExponential(1).split("e");
        if (ratioOut) ratioOut.textContent = `O(Kn) = ${mant} × 10${sup(String(Number(ex)))} (MODEL SCALING)`;
        if (statusOut) statusOut.textContent = safe ? "CONTINUUM REGIME (Kn ≤ 0.01; MODEL LABEL, NOT A PROOF)" : "RAREFIED REGIME (Kn > 0.01): CONTINUUM LIMIT NOT REACHED";
        return;
      }
      if (slug === "p13") {
        // Folio P.13: 1.5-layer QG periodic Rossby storm-packet rollout (parity with verify_p13_neural_weather_surrogate.py).
        const rawLead = parseFloat(physAtpInput.value);
        const rawBeta = parseFloat(physVmInput.value);
        const leadDays = Number.isFinite(rawLead) ? Math.min(15.0, Math.max(1.0, rawLead)) : 10.0;
        const betaS = Number.isFinite(rawBeta) ? Math.min(1.0, Math.max(0.0, rawBeta)) : 0.35;
        const dtDay = 0.25;
        const nSteps = Math.max(1, Math.round(leadDays / dtDay));
        const uStar = 0.288;
        const bStar = 6.2208;
        const kD = 3.0;
        const g2 = 0.010 * betaS;
        const g4 = 0.00025 * betaS;
        const eps = 0.025 * betaS;
        const pb = 0.032 * betaS;

        let e0 = 0.0;
        let z0 = 0.0;
        let eSu = 0.0;
        let zSu = 0.0;
        let rmseNum = 0.0;
        for (let k = 1; k <= 8; k += 1) {
          const amp0 = 1.0 / (1.0 + 0.08 * (k - 1) * (k - 1));
          const mag2_0 = amp0 * amp0;
          e0 += mag2_0 / (k * k + kD * kD);
          z0 += mag2_0;

          const w = k * uStar - (bStar * k) / (k * k + kD * kD);
          const half = 0.5 * w * dtDay;
          const denom = 1.0 + half * half;
          const gRe = (1.0 - half * half) / denom;
          const gIm = (-2.0 * half) / denom;

          let cRe = amp0 * (k % 2 === 0 ? 1.0 : -1.0);
          let cIm = 0.0;
          let sRe = cRe;
          let sIm = 0.0;
          const rate = eps - g2 * k * k - g4 * k * k * k * k;
          const ampStep = Math.exp(rate * dtDay);
          const ph = -pb * k * dtDay;
          const pRe = Math.cos(ph);
          const pIm = Math.sin(ph);
          const mRe = (gRe * pRe - gIm * pIm) * ampStep;
          const mIm = (gRe * pIm + gIm * pRe) * ampStep;

          for (let s = 0; s < nSteps; s += 1) {
            const ncRe = cRe * gRe - cIm * gIm;
            const ncIm = cRe * gIm + cIm * gRe;
            cRe = ncRe;
            cIm = ncIm;
            const nsRe = sRe * mRe - sIm * mIm;
            const nsIm = sRe * mIm + sIm * mRe;
            sRe = nsRe;
            sIm = nsIm;
          }
          const mag2S = sRe * sRe + sIm * sIm;
          eSu += mag2S / (k * k + kD * kD);
          zSu += mag2S;
          const dr = sRe - cRe;
          const di = sIm - cIm;
          rmseNum += dr * dr + di * di;
        }
        const eRatio = eSu / e0;
        const zRatio = zSu / z0;
        const zEonly = zRatio / Math.max(1e-12, eRatio);
        const nrmse = Math.sqrt(rmseNum / z0);
        const dualPass = Math.abs(eRatio - 1.0) <= 0.05 && Math.abs(zRatio - 1.0) <= 0.10 && nrmse <= 0.35;

        if (atpOut) atpOut.textContent = `${leadDays.toFixed(1)} days (${nSteps} steps)`;
        if (vmOut) vmOut.textContent = `β_s = ${betaS.toFixed(2)}`;
        if (inlineAtp) inlineAtp.textContent = `T = ${leadDays.toFixed(1)} days`;
        if (effOut) effOut.textContent = `E/E₀ = ${eRatio.toFixed(3)} · Z/Z₀ = ${zRatio.toFixed(3)} (MODEL VALUE)`;
        if (ratioOut) ratioOut.textContent = `E-only Z/Z₀ = ${zEonly.toFixed(3)} · NRMSE = ${nrmse.toFixed(3)}`;
        if (outR2) outR2.textContent = `Classical & Hybrid: E/E₀ = 1.000 · Z/Z₀ = 1.000`;
        if (statusOut) {
          statusOut.textContent = dualPass
            ? "WITHIN DUAL E+Z GUARD (1D QG MODEL)"
            : "SURROGATE CONSERVATION DRIFT (HYBRID GUARD NEEDED)";
        }
        const barE = document.getElementById("p13-svg-bar-e");
        const barZ = document.getElementById("p13-svg-bar-z");
        const barEo = document.getElementById("p13-svg-bar-eonly");
        const txtStat = document.getElementById("p13-svg-status");
        if (barE) barE.setAttribute("width", String(Math.round(Math.min(1.2, eRatio) * 180)));
        if (barZ) barZ.setAttribute("width", String(Math.round(Math.min(1.2, zRatio) * 180)));
        if (barEo) barEo.setAttribute("width", String(Math.round(Math.min(1.2, zEonly) * 180)));
        if (txtStat) {
          txtStat.textContent = `Day ${leadDays.toFixed(1)} · β_s=${betaS.toFixed(2)} · Surrogate E/E₀=${eRatio.toFixed(3)}, Z/Z₀=${zRatio.toFixed(3)} · E-only Z/Z₀=${zEonly.toFixed(3)}`;
        }
        return;
      }

      // Folio P.01: 3-state, 2-cycle Hill-Keizer-Seifert non-equilibrium gating model
      // (parity with skills/physics/p01/verify_p01_keizer_fdt.py).
      const doc = scope?.ownerDocument || document;
      const findEl = (id) => scope?.querySelector?.(`#${id}`) || doc.getElementById(id);
      const langAttr = doc?.documentElement?.getAttribute?.("lang") || "";
      const isEs = langAttr.toLowerCase().startsWith("es");
      const aAtp = Number.isFinite(raw0) ? Math.min(25.0, Math.max(0.0, raw0)) : 18.4;
      const vmMv = Number.isFinite(raw1) ? Math.min(20.0, Math.max(-80.0, raw1)) : -30.0;

      const rGas = 8.314462618;
      const tempK = 310.15;
      const faraday = 96485.33212;
      const rtOverFMv = ((rGas * tempK) / faraday) * 1000.0;
      const e1 = 0.0;
      const e2 = 1.0;
      const e3Zero = 3.5;
      const zGate = 0.60;
      const theta = 0.50;
      const kA0 = 1.0;
      const kB0 = 20.0;
      const kC0 = 8.0;
      const kS0 = 0.15;

      const e3 = e3Zero + zGate * (vmMv / rtOverFMv);
      const k12A = kA0 * Math.exp(theta * aAtp);
      const k21A = kA0 * Math.exp(e2 - e1);
      const k23 = kB0 * Math.exp(0.5 * (e2 - e3));
      const k32 = kB0 * Math.exp(0.5 * (e3 - e2));
      const k31 = kC0;
      const k13 = kC0 * Math.exp(e1 - e3 - (1.0 - theta) * aAtp);
      const k21S = kS0;
      const k12S = kS0 * Math.exp(e1 - e2 - (1.0 - theta) * aAtp);

      const w12 = k12A + k12S;
      const w21 = k21A + k21S;
      const t1 = w21 * (k31 + k32) + k23 * k31;
      const t2 = w12 * (k31 + k32) + k13 * k32;
      const t3 = w12 * k23 + k13 * (w21 + k23);
      const zNorm = t1 + t2 + t3;
      const p1 = t1 / zNorm;
      const p2 = t2 / zNorm;
      const p3 = t3 / zNorm;

      const jProd = k23 * p2 - k32 * p3;
      const jAtp = k12A * p1 - k21A * p2;
      const isEq = aAtp === 0.0;
      const etaC = isEq ? 0.0 : (Math.abs(jAtp) > 0.0 ? jProd / jAtp : 0.0);
      const rDf = !isEq && etaC > 0.0 ? 1.0 / etaC : null;

      const edges = [
        [k12A * p1, k21A * p2],
        [k23 * p2, k32 * p3],
        [k31 * p3, k13 * p1],
        [k21S * p2, k12S * p1],
      ];
      let sigmaEdges = 0.0;
      for (const [vp, vm] of edges) {
        if (vp > 0.0 && vm > 0.0) sigmaEdges += (vp - vm) * Math.log(vp / vm);
      }

      const c2Zero = (w12 + k13) + (w21 + k23) + (k32 + k31);
      const c0P = -(w12 * k23 * k31 - w21 * k32 * k13);
      const c0PP = -(w12 * k23 * k31 + w21 * k32 * k13);
      const lam1 = -c0P / zNorm;
      const twoDProd = (-c0PP - 2.0 * c2Zero * lam1 * lam1) / zNorm;
      const qTur = !isEq && Math.abs(jProd) > 1e-12 ? (sigmaEdges * twoDProd) / (jProd * jProd) : null;

      let statusTxt = "";
      if (isEq) {
        statusTxt = isEs
          ? "EQUILIBRIO · BALANCE DETALLADO (J = 0, MODELO)"
          : "EQUILIBRIUM · DETAILED BALANCE (J = 0, MODEL)";
      } else if (rDf !== null && rDf > 2.0) {
        statusTxt = isEs
          ? "TRAMPA DISIPATIVA DESACOPLADA (R_df > 2.0, MODELO)"
          : "UNCOUPLED DISSIPATIVE TRAP (R_df > 2.0, MODEL)";
      } else if (aAtp < 2.0) {
        statusTxt = isEs
          ? "IMPULSO BAJO CERCA DEL EQUILIBRIO (A_ATP < 2 k_B T, MODELO)"
          : "LOW-DRIVE NEAR-EQUILIBRIUM (A_ATP < 2 k_B T, MODEL)";
      } else if (etaC < 0.75) {
        statusTxt = isEs
          ? "ACOPLAMIENTO LIMITADO POR DESLIZAMIENTO (η_c < 0.75, MODELO)"
          : "SLIP-LIMITED COUPLING (η_c < 0.75, MODEL)";
      } else {
        statusTxt = isEs
          ? "CICLO ACOPLADO ESTABLE (η_c ≥ 0.75, MODELO)"
          : "STABLE COUPLED CYCLE (η_c ≥ 0.75, MODEL)";
      }

      const modelTag = isEs ? "modelo" : "model";
      const aStr = aAtp.toFixed(1);
      if (atpOut) atpOut.textContent = `${aStr} k_B T`;
      if (vmOut) vmOut.textContent = `${vmMv.toFixed(0)} mV`;
      if (inlineAtp) {
        inlineAtp.textContent = `A_ATP = ${aStr} k_B T`;
        inlineAtp.setAttribute("aria-valuenow", aStr);
        inlineAtp.setAttribute(
          "aria-valuetext",
          isEs ? `Afinidad química A_ATP = ${aStr} k_B T` : `Chemical drive affinity A_ATP = ${aStr} k_B T`
        );
      }

      if (isEq || rDf === null || qTur === null) {
        if (effOut) effOut.textContent = `${etaC.toFixed(3)} (${isEs ? "equilibrio" : "equilibrium"}, J_prod = ${jProd.toFixed(3)} s⁻¹, ${modelTag})`;
        if (ratioOut) ratioOut.textContent = `— (${isEs ? "balance detallado" : "detailed balance"}, Σ̇ = 0.00 k_B/s, ${modelTag})`;
        if (outR2) outR2.textContent = `P_O^eq = ${p3.toFixed(3)} · Q_23 = 0.000 s⁻¹ (${modelTag})`;
      } else {
        if (effOut) effOut.textContent = `${etaC.toFixed(3)} (J_prod = ${jProd.toFixed(3)} s⁻¹, ${modelTag})`;
        if (ratioOut) ratioOut.textContent = `${rDf.toFixed(3)} (Σ̇ = ${sigmaEdges.toFixed(2)} k_B/s, ${modelTag})`;
        if (outR2) outR2.textContent = `P_O = ${p3.toFixed(3)} · Q_TUR = ${qTur.toFixed(2)} ≥ 2 (${modelTag})`;
      }
      if (statusOut) statusOut.textContent = statusTxt;

      const coupledOk = !isEq && aAtp >= 2.0 && etaC >= 0.75 && rDf !== null && rDf <= 2.0;
      const statusBox = findEl("out-status-box");
      if (statusBox) statusBox.setAttribute("data-alert", coupledOk ? "false" : "true");
      const strokeCol = coupledOk ? "var(--tp-verdigris)" : "var(--tp-minium)";
      const ringEl = findEl("tp-p01-cycle-ring");
      if (ringEl) ringEl.setAttribute("stroke", strokeCol);
      const driveTxt = findEl("tp-p01-drive-text");
      if (driveTxt) driveTxt.textContent = `A_ATP = ${aAtp.toFixed(1)} k_B T`;
      const dotEl = findEl("tp-p01-op-dot");
      if (dotEl) {
        const dotX = 345.0 + (aAtp / 25.0) * 270.0;
        const dotY = 172.0 - Math.min(1.0, p3 / 0.30) * 124.0;
        dotEl.setAttribute("cx", dotX.toFixed(1));
        dotEl.setAttribute("cy", dotY.toFixed(1));
        dotEl.setAttribute("fill", strokeCol);
      }
      const statSvg = findEl("tp-p01-status-text");
      if (statSvg) {
        statSvg.textContent = isEq || qTur === null
          ? `P_O^eq = ${p3.toFixed(3)} · J_prod = 0.000 s⁻¹ · Q_23 = 0`
          : `P_O = ${p3.toFixed(3)} · J_prod = ${jProd.toFixed(3)} s⁻¹ · Q_TUR = ${qTur.toFixed(2)}`;
        statSvg.setAttribute("fill", strokeCol);
      }
      if (effOut) syncSvgStageTelemetry("p01", effOut.textContent);
    };
    physAtpInput.addEventListener("input", updatePhys);
    physVmInput.addEventListener("input", updatePhys);
    const refreshBilingualPhys = () => {
      const curPhysSlug = getActiveSlug();
      if (curPhysSlug === "p01" || curPhysSlug === "p02" || curPhysSlug === "p03" || curPhysSlug === "p04" || curPhysSlug === "p08" || curPhysSlug === "p10" || curPhysSlug === "p11") updatePhys();
    };
    if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      const prevFn = PHYS_LANG_LISTENERS.get(window);
      if (prevFn && typeof window.removeEventListener === "function") {
        window.removeEventListener("tp-lang-change", prevFn);
      }
      window.addEventListener("tp-lang-change", refreshBilingualPhys);
      PHYS_LANG_LISTENERS.set(window, refreshBilingualPhys);
    }
    const physLangRoot = (scope?.ownerDocument || document)?.documentElement;
    if (typeof MutationObserver === "function" && physLangRoot && typeof physLangRoot.nodeType === "number") {
      const prevObs = PHYS_LANG_OBSERVERS.get(physLangRoot);
      if (prevObs && typeof prevObs.disconnect === "function") {
        prevObs.disconnect();
      }
      const obs = new MutationObserver(refreshBilingualPhys);
      obs.observe(physLangRoot, { attributes: true, attributeFilter: ["lang"] });
      PHYS_LANG_OBSERVERS.set(physLangRoot, obs);
    }
    const initPhysSlug = getActiveSlug() || "p01";
    if (initPhysSlug === "p01" || initPhysSlug === "p02" || initPhysSlug === "p03" || initPhysSlug === "p04" || initPhysSlug === "p05" || initPhysSlug === "p08" || initPhysSlug === "p10" || initPhysSlug === "p11" || initPhysSlug === "p13") updatePhys();
  }

  // 7. Engineering & Construction E.02: Herschel-Bulkley Concrete Pumping Solver
  const tau0Input = document.getElementById("tp-e02-tau0");
  const dpInput = document.getElementById("tp-e02-dp");
  if (tau0Input && dpInput && tau0Input.dataset.bound !== "true") {
    tau0Input.dataset.bound = "true";
    const updateE02 = () => {
      const rawTau0 = parseFloat(tau0Input.value);
      const rawDp = parseFloat(dpInput.value);
      const tau0 = Number.isFinite(rawTau0) && rawTau0 > 0 && rawTau0 <= 1e6 ? rawTau0 : 28.0;
      const dpKpa = Number.isFinite(rawDp) && rawDp > 0 && rawDp <= 1e6 ? rawDp : 2.4;
      const pipeRadiusM = 0.0625;
      const dpPaM = dpKpa * 1000.0;
      const tauWall = (dpPaM * pipeRadiusM) / 2.0;
      const needsSuperplasticizer = tauWall <= tau0;
      const plugRatio = needsSuperplasticizer ? 1.0 : Math.max(0.0, Math.min(1.0, tau0 / tauWall));

      const n = 0.65;
      const K = 8.5;
      const mExp = 1.0 / n;
      const yd3PerM3 = 1.0 / Math.pow(0.9144, 3);
      // Closed-form laminar Herschel–Bulkley pipe integral (Chilton & Stainsby 1998; reduces to Buckingham–Reiner at n = 1).
      // Homogeneous suspension with assumed R = 62.5 mm, K = 8.5 Pa·s^n, n = 0.65; no wall lubrication layer is modeled.
      let qM3Hr = 0.0;
      if (!needsSuperplasticizer) {
        const om = 1.0 - plugRatio;
        const radialMoment =
          Math.pow(om, mExp + 3.0) / (mExp + 3.0) +
          (2.0 * plugRatio * Math.pow(om, mExp + 2.0)) / (mExp + 2.0) +
          (plugRatio * plugRatio * Math.pow(om, mExp + 1.0)) / (mExp + 1.0);
        const qM3S = Math.PI * Math.pow(pipeRadiusM, 3) * Math.pow(tauWall / K, mExp) * radialMoment;
        qM3Hr = qM3S * 3600.0;
      }

      const tau0Val = document.getElementById("tp-e02-tau0-val");
      const dpVal = document.getElementById("tp-e02-dp-val");
      const wallOut = document.getElementById("tp-e02-readout-tauw");
      const plugOut = document.getElementById("tp-e02-readout-plug");
      const flowOut = document.getElementById("tp-e02-readout-flow");
      const statusBox = document.getElementById("tp-e02-readout-status-box");
      const statusOut = document.getElementById("tp-e02-readout-status");

      const inlineTau0 = document.getElementById("tp-inline-tau0");
      if (inlineTau0) {
        const tauText = "τ_0 = " + tau0.toFixed(1) + " Pa";
        inlineTau0.textContent = tauText;
        inlineTau0.setAttribute("aria-valuenow", String(tau0));
        inlineTau0.setAttribute("aria-valuetext", tauText);
      }
      if (tau0Val) tau0Val.textContent = tau0.toFixed(1) + " Pa";
      if (dpVal) dpVal.textContent = dpKpa.toFixed(2) + " kPa/m";
      if (wallOut) wallOut.textContent = tauWall.toFixed(1) + " Pa";
      if (plugOut) plugOut.textContent = (plugRatio * 100.0).toFixed(1) + "% (" + (plugRatio * pipeRadiusM * 1000.0).toFixed(1) + " mm)";
      if (flowOut) {
        if (needsSuperplasticizer) {
          flowOut.textContent = "0.0 m³/hr (τ_w ≤ τ_0, model)";
        } else {
          const qYd3Hr = qM3Hr * yd3PerM3;
          const m3Str = qM3Hr < 0.05 ? "< 0.1" : qM3Hr.toFixed(1);
          const yd3Str = qYd3Hr < 0.05 ? "< 0.1" : qYd3Hr.toFixed(1);
          flowOut.textContent = m3Str + " m³/hr (" + yd3Str + " yd³/hr) · model, K = 8.5 Pa·sⁿ, n = 0.65";
        }
      }
      if (statusOut) {
        statusOut.textContent = needsSuperplasticizer
          ? "NOT MOBILIZED IN THE MODEL (τ_w ≤ τ_0)"
          : "MOBILIZED IN THE MODEL (τ_w > τ_0)";
      }
      if (statusBox) statusBox.setAttribute("data-alert", needsSuperplasticizer ? "true" : "false");

      const plugCircle = document.getElementById("tp-e02-svg-plug-circle");
      const plugRadiusText = document.getElementById("tp-e02-svg-plug-text");
      const velocityProfilePath = document.getElementById("tp-e02-svg-velocity-path");
      const velocityPlugLine = document.getElementById("tp-e02-svg-velocity-plug");

      if (plugCircle) {
        const svgPipeR = 64;
        const rPix = needsSuperplasticizer ? svgPipeR : Math.max(4, Math.round(svgPipeR * plugRatio));
        plugCircle.setAttribute("r", String(rPix));
        plugCircle.setAttribute("fill", needsSuperplasticizer ? "var(--tp-minium)" : "var(--tp-prussian)");
      }
      if (plugRadiusText) {
        plugRadiusText.textContent = needsSuperplasticizer
          ? "Plug fills the pipe (τ_w ≤ τ_0, model)"
          : "Plug Core: r_p = " + (plugRatio * pipeRadiusM * 1000.0).toFixed(1) + " mm (" + (plugRatio * 100.0).toFixed(1) + "% R)";
      }
      if (velocityProfilePath && velocityPlugLine) {
        if (needsSuperplasticizer) {
          velocityProfilePath.setAttribute("d", "M 480 50 L 480 170");
          velocityPlugLine.setAttribute("x1", "480");
          velocityPlugLine.setAttribute("x2", "480");
          velocityPlugLine.setAttribute("y1", "50");
          velocityPlugLine.setAttribute("y2", "170");
        } else {
          const maxU = Math.max(2, Math.min(150, Math.round(21.0 * Math.pow(qM3Hr, 0.42))));
          const apexX = 480 + maxU;
          const plugYTop = 110 - Math.round(60.0 * plugRatio);
          const plugYBot = 110 + Math.round(60.0 * plugRatio);
          const ctrlX = apexX;
          const ctrlYTop = Math.round(50 + (plugYTop - 50) * 0.5);
          const ctrlYBot = Math.round(170 - (170 - plugYBot) * 0.5);
          velocityPlugLine.setAttribute("x1", String(apexX));
          velocityPlugLine.setAttribute("x2", String(apexX));
          velocityPlugLine.setAttribute("y1", String(plugYTop));
          velocityPlugLine.setAttribute("y2", String(plugYBot));
          velocityProfilePath.setAttribute(
            "d",
            "M 480 50 Q " + ctrlX + " " + ctrlYTop + " " + apexX + " " + plugYTop + " L " + apexX + " " + plugYBot + " Q " + ctrlX + " " + ctrlYBot + " 480 170"
          );
        }
      }
      if (wallOut) syncSvgStageTelemetry("e02", "Wall Shear Stress: " + wallOut.textContent);
    };
    tau0Input.addEventListener("input", updateE02);
    dpInput.addEventListener("input", updateE02);
    updateE02();
  }

  // 8. Engineering & Construction E.05: Terzaghi Consolidation, CFA Piling & Liquefaction Surcharge Solver
  const e05SurchargeInput = document.getElementById("tp-e05-surcharge");
  const e05CvInput = document.getElementById("tp-e05-cv");
  if (e05SurchargeInput && e05CvInput && e05SurchargeInput.dataset.bound !== "true") {
    e05SurchargeInput.dataset.bound = "true";
    const updateE05 = () => {
      const dq = parseFloat(e05SurchargeInput.value) || 120.0;
      const cv = parseFloat(e05CvInput.value) || 3.2;
      const hDr = 6.0;
      const tYears = 3.6;
      const tv = (cv * tYears) / (hDr * hDr);
      const uAvg = tv <= 0.286
        ? Math.sqrt((4.0 * tv) / Math.PI)
        : 1.0 - (8.0 / (Math.PI * Math.PI)) * Math.exp((-Math.PI * Math.PI * tv) / 4.0);
      const uAvgClamped = Math.max(0.05, Math.min(0.995, uAvg));

      const settlementMm = (dq / 120.0) * 66.7 * uAvgClamped;
      const sigmaV0Prime = 200.0;
      const deltaUResidual = dq * (1.0 - uAvgClamped);
      const ru = Math.min(0.98, deltaUResidual / sigmaV0Prime);
      const sigmaVPrime = Math.max(4.0, sigmaV0Prime * (1.0 - ru));

      const qSkin = 2380.0 * (1.0 - 0.65 * ru);
      const qToe = 1980.0 * (1.0 - 0.35 * ru);
      const qUlt = Math.max(650.0, qSkin + qToe);
      const pDesign = 1400.0 + dq * 1.25;
      const fs = qUlt / pDesign;
      const needsWickDrains = ru >= 0.70 || fs < 2.0;
      const e05Doc = scope?.ownerDocument || document;
      const isEs = ((e05Doc?.documentElement?.getAttribute?.("lang") || e05Doc?.documentElement?.lang || "").toLowerCase()).startsWith("es");

      const dqVal = document.getElementById("tp-e05-surcharge-val");
      const cvVal = document.getElementById("tp-e05-cv-val");
      const inlineDq = document.getElementById("tp-inline-surcharge");
      const uOut = document.getElementById("tp-e05-readout-u");
      const qultOut = document.getElementById("tp-e05-readout-qult");
      const ruOut = document.getElementById("tp-e05-readout-ru");
      const statusBox = document.getElementById("tp-e05-readout-status-box");
      const statusOut = document.getElementById("tp-e05-readout-status");

      if (dqVal) dqVal.textContent = dq.toFixed(0) + " kPa";
      if (cvVal) cvVal.textContent = cv.toFixed(1) + (isEs ? " m²/año" : " m²/yr");
      if (inlineDq) inlineDq.textContent = "Delta_q = " + dq.toFixed(0) + " kPa";
      if (uOut) {
        uOut.textContent = (uAvgClamped * 100).toFixed(1) + "% (S_c = " + settlementMm.toFixed(1) + (isEs ? " mm, modelo)" : " mm, model)");
      }
      if (qultOut) {
        qultOut.textContent = Math.round(qUlt).toLocaleString("en-US") + " kN (FS = " + fs.toFixed(2) + (isEs ? ", modelo)" : ", model)");
      }
      if (ruOut) ruOut.textContent = ru.toFixed(2) + " (σ'_v = " + sigmaVPrime.toFixed(0) + " kPa)";
      if (statusOut) {
        statusOut.textContent = isEs
          ? (needsWickDrains
            ? "FS DEL MODELO < 2.0 O r_u ≥ 0.70 · ILUSTRATIVO, NO ES DISEÑO DE SITIO"
            : "FS DEL MODELO ≥ 2.0 · ILUSTRATIVO, NO ES DISEÑO DE SITIO")
          : (needsWickDrains
            ? "MODEL FS < 2.0 OR r_u ≥ 0.70 · ILLUSTRATIVE, NOT A SITE DESIGN"
            : "MODEL FS ≥ 2.0 · ILLUSTRATIVE, NOT A SITE DESIGN");
      }
      if (statusBox) statusBox.setAttribute("data-alert", needsWickDrains ? "true" : "false");

      const isoPath = document.getElementById("tp-e05-svg-isochrone");
      const svgLabel = document.getElementById("tp-e05-svg-label");
      if (isoPath) {
        const bulgeX = Math.round(360 + Math.min(265, deltaUResidual * 2.1));
        isoPath.setAttribute("d", "M 360 30 Q " + bulgeX + " 112 360 195");
      }
      if (svgLabel) {
        svgLabel.textContent = "U_avg = " + (uAvgClamped * 100).toFixed(1) + "% · Q_ult = " + Math.round(qUlt).toLocaleString("en-US") + " kN";
      }
      if (uOut) {
        syncSvgStageTelemetry(
          "e05",
          isEs
            ? "U_avg = " + (uAvgClamped * 100).toFixed(1) + "% · Q_ult = " + Math.round(qUlt).toLocaleString("en-US") + " kN (modelo)"
            : "U_avg = " + (uAvgClamped * 100).toFixed(1) + "% · Q_ult = " + Math.round(qUlt).toLocaleString("en-US") + " kN (model)"
        );
      }
    };
    e05SurchargeInput.addEventListener("input", updateE05);
    e05CvInput.addEventListener("input", updateE05);
    const refreshBilingualE05 = () => {
      if ((getActiveSlug() || "e05") === "e05") updateE05();
    };
    if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      const prevFn = ENG_LANG_LISTENERS.get(window);
      if (prevFn && typeof window.removeEventListener === "function") {
        window.removeEventListener("tp-lang-change", prevFn);
      }
      window.addEventListener("tp-lang-change", refreshBilingualE05);
      ENG_LANG_LISTENERS.set(window, refreshBilingualE05);
    }
    const e05DocEl = (scope?.ownerDocument || document)?.documentElement;
    if (typeof MutationObserver === "function" && e05DocEl && e05DocEl.nodeType === 1) {
      const prevObs = ENG_LANG_OBSERVERS.get(e05DocEl);
      if (prevObs && typeof prevObs.disconnect === "function") {
        prevObs.disconnect();
      }
      const obs = new MutationObserver(refreshBilingualE05);
      obs.observe(e05DocEl, { attributes: true, attributeFilter: ["lang"] });
      ENG_LANG_OBSERVERS.set(e05DocEl, obs);
    }
    updateE05();
  }

  // 9. Engineering & Construction E.06: ASCE 7-22 Inelastic Response Spectra & Seismic Base-Isolation Solver
  const e06SdsInput = document.getElementById("tp-e06-sds");
  const e06DampInput = document.getElementById("tp-e06-damping");
  if (e06SdsInput && e06DampInput && e06SdsInput.dataset.bound !== "true") {
    e06SdsInput.dataset.bound = "true";
    const updateE06 = () => {
      const sds = parseFloat(e06SdsInput.value) || 1.00;
      const betaEff = parseFloat(e06DampInput.value) || 0.22;
      const tM = 2.85;
      const bTable = [[0.02, 0.8], [0.05, 1.0], [0.10, 1.2], [0.20, 1.5], [0.30, 1.7], [0.40, 1.9], [0.50, 2.0]];
      const b = Math.max(0.02, Math.min(0.50, betaEff));
      let bM = 2.0;
      for (let i = 1; i < bTable.length; i += 1) {
        if (b <= bTable[i][0]) {
          const [x0, y0] = bTable[i - 1];
          const [x1, y1] = bTable[i];
          bM = y0 + ((b - x0) / (x1 - x0)) * (y1 - y0);
          break;
        }
      }
      const sd1 = sds * 0.60;
      const gMm = 9810.0;
      const dMMm = (gMm * sd1 * tM) / (4.0 * Math.PI * Math.PI * bM);
      const csIsolated = sd1 / (tM * bM);
      const reductionPct = Math.max(10.0, (1.0 - csIsolated / sds) * 100.0);
      const moatExceeded = dMMm > 400.0;
      const e06Doc = scope?.ownerDocument || document;
      const isEs = ((e06Doc?.documentElement?.getAttribute?.("lang") || "").toLowerCase()).startsWith("es");

      const sdsVal = document.getElementById("tp-e06-sds-val");
      const dampVal = document.getElementById("tp-e06-damping-val");
      const inlineSds = document.getElementById("tp-inline-sds");
      const tmOut = document.getElementById("tp-e06-readout-tm");
      const dmOut = document.getElementById("tp-e06-readout-dm");
      const csOut = document.getElementById("tp-e06-readout-cs");
      const statusBox = document.getElementById("tp-e06-readout-status-box");
      const statusOut = document.getElementById("tp-e06-readout-status");

      if (sdsVal) sdsVal.textContent = sds.toFixed(2) + " g";
      if (dampVal) dampVal.textContent = (betaEff * 100).toFixed(1) + "%";
      if (inlineSds) inlineSds.textContent = "S_DS = " + sds.toFixed(2) + " g";
      if (tmOut) tmOut.textContent = "T_M = " + tM.toFixed(2) + " s (B_M = " + bM.toFixed(2) + ")";
      if (dmOut) {
        dmOut.textContent = isEs
          ? dMMm.toFixed(0) + " mm (fosa asumida 400 mm)"
          : dMMm.toFixed(0) + " mm (assumed moat 400 mm)";
      }
      if (csOut) {
        csOut.textContent = isEs
          ? "V_b / W = " + csIsolated.toFixed(3) + " (−" + reductionPct.toFixed(0) + "% frente a S_DS)"
          : "V_b / W = " + csIsolated.toFixed(3) + " (−" + reductionPct.toFixed(0) + "% vs S_DS)";
      }
      if (statusOut) {
        statusOut.textContent = isEs
          ? (moatExceeded
            ? "SUPERA LA FOSA ASUMIDA · NO ES VERIFICACIÓN NORMATIVA"
            : "DENTRO DE LA FOSA ASUMIDA · NO ES VERIFICACIÓN NORMATIVA")
          : (moatExceeded
            ? "EXCEEDS ASSUMED MOAT · NOT A CODE CHECK"
            : "WITHIN ASSUMED MOAT · NOT A CODE CHECK");
      }
      if (statusBox) statusBox.setAttribute("data-alert", moatExceeded ? "true" : "false");

      const loopPoly = document.getElementById("tp-e06-svg-loop");
      const loopLabel = document.getElementById("tp-e06-svg-label");
      const driftDot = document.getElementById("tp-e06-svg-drift");
      if (loopPoly) {
        const halfW = Math.min(125, Math.max(45, Math.round(dMMm * 0.38)));
        const halfH = Math.min(68, Math.max(22, Math.round(betaEff * 185)));
        const x1 = 505 - halfW;
        const x2 = 505 - Math.round(halfW * 0.55);
        const x3 = 505 + halfW;
        const x4 = 505 + Math.round(halfW * 0.55);
        const y1 = 110 + halfH;
        const y2 = 110 - Math.round(halfH * 0.55);
        const y3 = 110 - halfH;
        const y4 = 110 + Math.round(halfH * 0.55);
        loopPoly.setAttribute("points", x1 + "," + y1 + " " + x2 + "," + y2 + " " + x3 + "," + y3 + " " + x4 + "," + y4);
      }
      if (driftDot) {
        const cy = Math.max(95, Math.min(178, Math.round(185 - csIsolated * 160)));
        driftDot.setAttribute("cy", String(cy));
      }
      if (loopLabel) {
        loopLabel.textContent = isEs
          ? "Lazo bilineal LRB · D_M = " + dMMm.toFixed(0) + " mm · β_eff = " + (betaEff * 100).toFixed(1) + "%"
          : "Bilinear LRB Loop · D_M = " + dMMm.toFixed(0) + " mm · β_eff = " + (betaEff * 100).toFixed(1) + "%";
      }
      if (dmOut) {
        syncSvgStageTelemetry(
          "e06",
          isEs
            ? "D_M = " + dMMm.toFixed(0) + " mm · C_s = " + csIsolated.toFixed(3) + " (modelo)"
            : "D_M = " + dMMm.toFixed(0) + " mm · C_s = " + csIsolated.toFixed(3) + " (model)"
        );
      }
    };
    e06SdsInput.addEventListener("input", updateE06);
    e06DampInput.addEventListener("input", updateE06);
    const refreshBilingualE06 = () => {
      if ((getActiveSlug() || "e06") === "e06") updateE06();
    };
    if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      const prevFn = ENG_LANG_LISTENERS.get(window);
      if (prevFn && typeof window.removeEventListener === "function") {
        window.removeEventListener("tp-lang-change", prevFn);
      }
      window.addEventListener("tp-lang-change", refreshBilingualE06);
      ENG_LANG_LISTENERS.set(window, refreshBilingualE06);
    }
    const e06DocEl = (scope?.ownerDocument || document)?.documentElement;
    if (typeof MutationObserver === "function" && e06DocEl && e06DocEl.nodeType === 1) {
      const prevObs = ENG_LANG_OBSERVERS.get(e06DocEl);
      if (prevObs && typeof prevObs.disconnect === "function") {
        prevObs.disconnect();
      }
      const obs = new MutationObserver(refreshBilingualE06);
      obs.observe(e06DocEl, { attributes: true, attributeFilter: ["lang"] });
      ENG_LANG_OBSERVERS.set(e06DocEl, obs);
    }
    updateE06();
  }

  // 9b. Pillar V Biophysical Ion-Channel & Curative Therapeutics Solvers (CF.01-CF.06 / c01-c06)
  const cfPrimary = scope.querySelector('input[data-cf-slider="primary"]') || document.querySelector('input[data-cf-slider="primary"]');
  const cfSecondary = scope.querySelector('input[data-cf-slider="secondary"]') || document.querySelector('input[data-cf-slider="secondary"]');
  if (cfPrimary && cfSecondary && cfPrimary.dataset.bound !== "true") {
    cfPrimary.dataset.bound = "true";
    const slug = cfPrimary.getAttribute("data-cf-slug") || "c01";
    const updateCf = () => {
      const v0 = parseFloat(cfPrimary.value) || 0;
      const v1 = parseFloat(cfSecondary.value) || 0;
      const lbl0 = document.getElementById(cfPrimary.id + "-val");
      const lbl1 = document.getElementById(cfSecondary.id + "-val");
      if (lbl0) lbl0.textContent = String(v0);
      if (lbl1) lbl1.textContent = String(v1);
      const inlineCf = document.getElementById("tp-inline-cf");
      if (inlineCf) {
        const baseName = inlineCf.textContent.split("=")[0].trim();
        inlineCf.textContent = baseName + " = " + v0;
      }

      const r0 = document.getElementById("tp-" + slug + "-readout-0");
      const r1 = document.getElementById("tp-" + slug + "-readout-1");
      const r2 = document.getElementById("tp-" + slug + "-readout-2");
      const r3 = document.getElementById("tp-" + slug + "-readout-3");
      const box = document.getElementById("tp-" + slug + "-readout-status-box");

      if (slug === "c01") {
        // Wyman dual-corrector allostery & potentiator gating
        const dG = Math.max(1.2, 8.4 - 6.2 * v0 - 1.1 * v1);
        const bandC = Math.min(92.0, Math.max(2.0, 88.0 * Math.pow(v0, 1.15)));
        const po = Math.min(0.88, Math.max(0.04, 0.08 + 0.78 * v0 * v1));
        const sweat = -(12.0 + 46.0 * v0 * v1);
        if (r0) r0.textContent = dG.toFixed(2) + " kcal/mol";
        if (r1) r1.textContent = bandC.toFixed(1) + "% of Wild-Type";
        if (r2) r2.textContent = "P_o = " + po.toFixed(2);
        if (r3) r3.textContent = sweat.toFixed(1) + " mmol/L" + (po >= 0.5 ? " (Rescued)" : " (Sub-Threshold)");
        if (box) box.setAttribute("data-alert", po < 0.35 ? "true" : "false");

        const rescueCurve = document.getElementById("tp-c01-rescue-curve");
        const barrierDot = document.getElementById("tp-c01-barrier-dot");
        const openDot = document.getElementById("tp-c01-open-dot");
        const barrierLbl = document.getElementById("tp-c01-barrier-label");
        const bandcBar = document.getElementById("tp-c01-bandc-bar");
        const bandcTxt = document.getElementById("tp-c01-bandc-txt");
        const peakY = Math.round(36 + (8.4 - dG) * 12.5);
        const openY = Math.round(168 - po * 135);
        if (rescueCurve) rescueCurve.setAttribute("d", `M 294 170 Q 405 ${peakY} 508 162 T 644 ${openY}`);
        if (barrierDot) barrierDot.setAttribute("cy", String(Math.round(42 + (8.4 - dG) * 11.5)));
        if (openDot) openDot.setAttribute("cy", String(openY));
        if (barrierLbl) barrierLbl.textContent = `Rescued Barrier: ${dG.toFixed(2)} kcal/mol (VX-445/121 + VX-661)`;
        if (bandcBar) bandcBar.setAttribute("width", String(Math.round(2.04 * bandC)));
        if (bandcTxt) bandcTxt.textContent = `Band C = ${bandC.toFixed(1)}% WT · P_o = ${po.toFixed(2)}`;
      } else if (slug === "c02") {
        // Two-Gel Brush Osmometry: v0 = solids %, v1 = ENaC blockade
        const effSolids = Math.max(1.2, v0 * (1.0 - 0.38 * v1));
        const piM = 0.08 * Math.pow(effSolids, 2.25);
        const hPcl = piM <= 3.0 ? 7.0 : Math.max(2.2, 7.0 * Math.pow(3.0 / piM, 0.33));
        const vMcc = piM >= 5.5 ? 0.0 : Math.max(0.2, 6.8 * (1.0 - piM / 6.0));
        const healthy = piM <= 3.0;
        if (r0) r0.textContent = piM.toFixed(2) + " kPa (vs 3.0 kPa)";
        if (r1) r1.textContent = hPcl.toFixed(2) + " μm";
        if (r2) r2.textContent = vMcc.toFixed(1) + " mm/min";
        if (r3) r3.textContent = healthy ? "HYDRATED GEL-ON-BRUSH" : "OSMOTIC BRUSH COMPRESSION";
        if (box) box.setAttribute("data-alert", healthy ? "false" : "true");

        const pclRect = document.getElementById("tp-c02-pcl-rect");
        const mucusSlab = document.getElementById("tp-c02-mucus-slab");
        const pclTxt = document.getElementById("tp-c02-pcl-txt");
        const opDot = document.getElementById("tp-c02-op-dot");
        const pclH = Math.round(hPcl * 11.0);
        const pclY = 180 - pclH;
        if (pclRect) {
          pclRect.setAttribute("y", String(pclY));
          pclRect.setAttribute("height", String(pclH));
        }
        if (mucusSlab) mucusSlab.setAttribute("y", String(Math.max(36, pclY - 38)));
        if (pclTxt) pclTxt.textContent = `h_PCL = ${hPcl.toFixed(2)} μm (${healthy ? "Beating Cilia" : "Crushed Brush"})`;
        if (opDot) {
          opDot.setAttribute("cx", String(Math.min(635, Math.max(305, Math.round(295 + effSolids * 42)))));
          opDot.setAttribute("cy", String(Math.min(195, Math.max(52, Math.round(54 + (7.0 - hPcl) * 28)))));
        }
      } else if (slug === "c03") {
        // Inhaled mRNA-LNP Percolation: v0 = diameter nm, v1 = porosity phi
        const phiC = 0.5927;
        const surv = Math.max(55.0, 96.5 - 0.08 * Math.max(0, v0 - 50));
        const perc = v1 > phiC ? Math.pow((v1 - phiC) / (1.0 - phiC), 1.3) * Math.exp(-Math.pow(v0 / 95.0, 2)) : 0.0;
        const margin = v1 - phiC;
        const trans = Math.min(42.0, perc * 95.0);
        if (r0) r0.textContent = surv.toFixed(1) + "% Intact";
        if (r1) r1.textContent = "D_eff / D₀ = " + perc.toFixed(3);
        if (r2) r2.textContent = (margin >= 0 ? "+" : "") + margin.toFixed(3) + " vs φ_c";
        if (r3) r3.textContent = v1 > phiC ? trans.toFixed(1) + "% Transfection" : "SUBCRITICAL MUCUS ARREST";
        if (box) box.setAttribute("data-alert", v1 <= phiC ? "true" : "false");

        const opDot = document.getElementById("tp-c03-op-dot");
        const lnp1 = document.getElementById("tp-c03-lnp-1");
        const lnp2 = document.getElementById("tp-c03-lnp-2");
        const stTxt = document.getElementById("tp-c03-status-txt");
        const rPx = String(Math.max(4.5, Math.min(13.5, v0 / 10.5)).toFixed(1));
        if (lnp1) lnp1.setAttribute("r", rPx);
        if (lnp2) lnp2.setAttribute("r", rPx);
        if (opDot) {
          opDot.setAttribute("cx", String(Math.round(298 + ((v0 - 45) / 120) * 335)));
          opDot.setAttribute("cy", String(Math.min(198, Math.max(48, Math.round(196 - perc * 360)))));
        }
        if (stTxt) stTxt.textContent = `2r_p = ${v0.toFixed(0)} nm · φ = ${v1.toFixed(3)} (${v1 > phiC ? "Percolating" : "Steric Trap"})`;
      } else if (slug === "c04") {
        // Suppressor ACE-tRNA & NMD Escape: v0 = tRNA/eRF1 ratio, v1 = EJC stripping
        const rt = v0 / (v0 + 1.0);
        const mrna = Math.min(95.0, 15.0 + 80.0 * rt * v1);
        const rescue = (mrna * rt);
        if (r0) r0.textContent = (rt * 100).toFixed(1) + "% per Ribosome";
        if (r1) r1.textContent = mrna.toFixed(1) + "% of Wild-Type";
        if (r2) r2.textContent = rescue.toFixed(1) + "% WT Cl⁻ Current";
        if (r3) r3.textContent = rescue >= 15.0 ? "THERAPEUTIC READTHROUGH PASS" : "BELOW 15% CLINICAL THRESHOLD";
        if (box) box.setAttribute("data-alert", rescue < 15.0 ? "true" : "false");

        const surgeCurve = document.getElementById("tp-c04-surge-curve");
        const opDot = document.getElementById("tp-c04-op-dot");
        const mrnaBar = document.getElementById("tp-c04-mrna-bar");
        const mrnaTxt = document.getElementById("tp-c04-mrna-txt");
        const endY = Math.max(38, Math.min(194, Math.round(196 - rescue * 2.5)));
        const midY = Math.max(75, Math.min(192, Math.round(196 - rescue * 1.35)));
        if (surgeCurve) surgeCurve.setAttribute("d", `M 296 196 Q 450 ${midY} 642 ${endY}`);
        if (opDot) {
          opDot.setAttribute("cx", String(Math.min(638, Math.max(305, Math.round(296 + (v0 / 5.0) * 340)))));
          opDot.setAttribute("cy", String(endY));
        }
        if (mrnaBar) mrnaBar.setAttribute("width", String(Math.round(mrna * 2.04)));
        if (mrnaTxt) mrnaTxt.textContent = `Steady-State mRNA = ${mrna.toFixed(1)}% WT · Cl⁻ = ${rescue.toFixed(1)}%`;
      } else if (slug === "c05") {
        // Base & Prime Editing: v0 = RNP dose, v1 = MOI
        const abe = 68.0 * (1.0 - Math.exp(-1.35 * v0));
        const pe = 48.0 * (1.0 - Math.exp(-1.1 * v0));
        const aav = Math.pow(1.0 - Math.exp(-v1), 2) * 94.0;
        if (r0) r0.textContent = abe.toFixed(1) + "% Allelic Rescue";
        if (r1) r1.textContent = pe.toFixed(1) + "% Allelic Rescue";
        if (r2) r2.textContent = aav.toFixed(1) + "% Dual-AAV Yield";
        if (r3) r3.textContent = abe >= 20.0 ? "<0.8% Indels · DSB-Free Pass" : "INCREASE RNP / MOI DOSE";
        if (box) box.setAttribute("data-alert", abe < 20.0 ? "true" : "false");

        const editCurve = document.getElementById("tp-c05-edit-curve");
        const opDot = document.getElementById("tp-c05-op-dot");
        const aavBar = document.getElementById("tp-c05-aav-bar");
        const aavTxt = document.getElementById("tp-c05-aav-txt");
        const endY = Math.max(38, Math.min(190, Math.round(196 - abe * 2.3)));
        if (editCurve) editCurve.setAttribute("d", `M 294 196 Q 405 ${Math.round(196 - abe * 2.0)} 642 ${endY}`);
        if (opDot) {
          opDot.setAttribute("cx", String(Math.min(638, Math.max(305, Math.round(294 + (v0 / 3.0) * 340)))));
          opDot.setAttribute("cy", String(endY));
        }
        if (aavBar) aavBar.setAttribute("width", String(Math.round(aav * 2.04)));
        if (aavTxt) aavTxt.textContent = `Dual-AAV Splicing = ${aav.toFixed(1)}% · ABE = ${abe.toFixed(1)}%`;
      } else if (slug === "c06") {
        // Phage-Antibiotic Biofilm Synergy: v0 = lyase activity, v1 = log10 PFU
        const thiele = Math.max(0.45, 4.2 * (1.0 - 0.80 * v0));
        const eta = Math.tanh(thiele) / thiele;
        const logRed = -(1.2 + 3.2 * eta + 0.35 * (v1 - 6.0));
        if (r0) r0.textContent = "Φ = " + thiele.toFixed(2);
        if (r1) r1.textContent = "η = " + eta.toFixed(3);
        if (r2) r2.textContent = logRed.toFixed(2) + " log₁₀ CFU/mL";
        if (r3) r3.textContent = "8.0% US · 7.6% CA · 11.5% AU";
        if (box) box.setAttribute("data-alert", thiele > 2.2 ? "true" : "false");

        const penFill = document.getElementById("tp-c06-penetration-fill");
        const coshCurve = document.getElementById("tp-c06-cosh-curve");
        const opDot = document.getElementById("tp-c06-op-dot");
        const thTxt = document.getElementById("tp-c06-thiele-txt");
        if (penFill) penFill.setAttribute("height", String(Math.round(24 + eta * 112)));
        const endY = Math.min(198, Math.max(68, Math.round(52 + eta * 142)));
        if (coshCurve) coshCurve.setAttribute("d", `M 294 48 C 405 ${Math.round(48 + eta * 82)}, 490 ${Math.round(48 + eta * 124)}, 642 ${endY}`);
        if (opDot) {
          opDot.setAttribute("cx", String(Math.min(638, Math.max(305, Math.round(294 + v0 * 340)))));
          opDot.setAttribute("cy", String(endY));
        }
        if (thTxt) thTxt.textContent = `Thiele Φ = ${thiele.toFixed(2)} · Penetration η = ${(eta * 100).toFixed(0)}%`;
      }
    };
    cfPrimary.addEventListener("input", updateCf);
    cfSecondary.addEventListener("input", updateCf);
    updateCf();
  }

  // 10. Activate Universal SVG & Control Animation Engine, Split-Stage Workbench & Motion Plates
  initUniversalSvgAndControlAnimations(scope);
  initSplitWorkbenchToggle(scope);
}


/**
 * Widescreen Split-Stage Workbench Toggle ([data-plate-layout-toggle])
 * Switches .tp-plate-split-workbench between side-by-side "split" and full-width "stacked" modes.
 */
export function initSplitWorkbenchToggle(scope = document) {
  scope.querySelectorAll("[data-plate-layout-toggle]").forEach((btn) => {
    if (btn.dataset.toggleBound === "true") return;
    btn.dataset.toggleBound = "true";
    btn.addEventListener("click", () => {
      const plate = btn.closest(".tp-plate");
      if (!plate) return;
      const workbench = plate.querySelector(".tp-plate-split-workbench");
      if (!workbench) return;
      const isSplit = workbench.getAttribute("data-layout-mode") !== "stacked";
      const nextMode = isSplit ? "stacked" : "split";
      workbench.setAttribute("data-layout-mode", nextMode);
      btn.setAttribute("aria-pressed", nextMode === "split" ? "true" : "false");
      btn.textContent = nextMode === "split" ? "Split Workbench ◫" : "Stacked Cinema ▭";
      window.dispatchEvent(new Event("resize"));
    });
  });
}

/**
 * Scite-Grounded Editorial Still / Local Motion Video (.webp) / Live SVG Vector Overlay Controller
 * Operates 100% natively under Content-Security-Policy: img-src 'self'; media-src 'none'.
 */
