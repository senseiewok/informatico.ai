/**
 * @module main
 * Native ES6 Module entry point for Informatico.ai (/).
 * Coordinates theme plates, bilingual Web Component audio player, standalone HTML Folio loading,
 * interactive solvers, per-Folio bilingual crosswords, SKILL.md companions, and Essay Zero trace-sentence.
 */
import { initThemePlate } from "./theme-plate.mjs";
import { initPlateSolvers } from "./solvers.mjs";
import { initCompanionAndLedger } from "./companion-ledger.mjs";
import { initFolioRouter } from "./folio-router.mjs";
import { initPlateWebGL } from "./webgl-observatory.mjs";
import { initArticleAudio } from "./article-audio.mjs";
import { initFolioPuzzles } from "./folio-puzzle.mjs";
import { initPhysicsDiscoveryCrucible } from "./physics-discovery-crucible.mjs";
import { initGlbViewers } from "./glb-viewer.mjs";
import { initTraceSentence } from "./trace-sentence.mjs";
import { initFeaturedSpotlight } from "./featured-spotlight.mjs";
import { initLabLink } from "./lab-link.mjs";
import { initFilmFacade } from "./film-facade.mjs";
import { initCardImages } from "./card-images.mjs";
import { initPlaygrounds } from "./playground-host.mjs";
import { initLearningTools } from "./learning-tools.mjs";

const loadSpace = (scope) => import("./space-observatory.mjs").then((m) => m.initSpaceHero(scope));

/**
 * The /space/ stage starts at once. The cover's (data-space-lazy) is a still picture until a fifth of it
 * shows and the page has finished loading, so the live module never competes with the first screen; with reduced motion or Save-Data it waits for a button.
 */
function initSpaceStages(scope) {
  const stages = [...scope.querySelectorAll("[data-space-hero-stage]")];
  if (stages.some((s) => !s.hasAttribute("data-space-lazy"))) {
    loadSpace(scope).catch(() => {});
    import("./space-record.mjs").then((r) => r.initSpaceRecord(scope)).catch(() => {});
    return;
  }
  stages.forEach((stage) => {
    let started = false;
    let io = null;
    const start = (btn) => {
      if (started) return;
      started = true;
      if (io) io.disconnect();
      stage.removeEventListener("click", onClick);
      loadSpace(scope).then(() => {
        // The press that loaded the module still counts: pick its scene, or start the picture if it is not running.
        if (btn && (btn.hasAttribute("data-space-scene") || stage.getAttribute("data-space-view") !== "3d")) btn.click();
      }).catch(() => {
        // The module did not arrive: the still stays, and the next press tries again.
        started = false;
        stage.addEventListener("click", onClick);
      });
    };
    const onClick = (e) => {
      const btn = e.target.closest("button");
      if (btn) start(btn);
    };
    stage.addEventListener("click", onClick);
    const waits = matchMedia("(prefers-reduced-motion: reduce)").matches || navigator.connection?.saveData;
    if (waits || typeof IntersectionObserver === "undefined") return;
    io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) start(null);
    }, { threshold: 0.2 });
    const watch = () => setTimeout(() => {
      if (!started) io.observe(stage.querySelector(".tp-space-stage-stack") || stage);
    }, 200);
    if (document.readyState === "complete") watch();
    else window.addEventListener("load", watch, { once: true });
  });
}

function bootMagazine(scope = document) {
  initThemePlate();
  initFeaturedSpotlight(scope);
  initFilmFacade(scope);
  initCardImages(scope);
  initArticleAudio(scope);
  initLearningTools(scope);
  initPlaygrounds(scope);
  initSpaceStages(scope);
  initPlateSolvers(scope);
  initCompanionAndLedger(scope);
  initPlateWebGL(scope);
  initFolioPuzzles(scope);
  initPhysicsDiscoveryCrucible(scope);
  initGlbViewers(scope);
  initTraceSentence(scope);
}

initLabLink();
bootMagazine(document);
initFolioRouter((newArticleRoot) => {
  bootMagazine(newArticleRoot);
});
