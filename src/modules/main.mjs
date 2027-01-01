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

function bootMagazine(scope = document) {
  initThemePlate();
  initFeaturedSpotlight(scope);
  initFilmFacade(scope);
  initCardImages(scope);
  initArticleAudio(scope);
  initLearningTools(scope);
  initPlaygrounds(scope);
  if (scope.querySelector("[data-space-hero-stage]")) {
    import("./space-observatory.mjs").then((m) => m.initSpaceHero(scope)).catch(() => {});
  }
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
