/**
 * @module cross-scale-essays
 * Zero-dependency interactive instruments for the 6 Informatico.ai Cross-Scale Featured Essays (/essays/):
 *  - [data-cs-instrument="mesoscopic"]  (ES.01): Fluctuation-dissipation, short-wavelength gas saturation vs R^6 T^9
 *    black-body photon localization in ultra-high vacuum (0.15–4 K), paired with Stokes-Einstein & Ogston-Amsden
 *    hindered nanoparticle diffusion in aqueous hydrogels (310.15 K).
 *  - [data-cs-instrument="epistemic"]   (ES.02): Six-tier Epistemic Lattice & 8-mutant falsification inspector comparing
 *    tabletop quantum-gravity deductions (DERIVED (NOT MEASURED)) with Cryo-EM structural gaps (UNRESOLVED vs DELETED).
 *  - [data-cs-instrument="tur_pores"]   (ES.03): Barato-Seifert Thermodynamic Uncertainty Relation (Q_TUR >= 2) on a
 *    biased Markovian clock/gating ring paired with Brinkman porous screening & Kramers barrier escape.
 *  - [data-cs-instrument="kinematic"]   (ES.04): Maxwell-Calladine rank-nullity rigidity vs su(4) microcausality normalizer.
 *  - [data-cs-instrument="island_page"] (ES.05): Unitary QES saddle switch vs subalgebra coarse-graining vs Doob h-transform.
 *  - [data-cs-instrument="wdw_clock"]   (ES.06): 64x64 Page-Wootters clock/branch conditioner & bilateral CPMG parity filter.
 */

const KB = 1.380649e-23;
const HBAR = 1.054571817e-34;
const C_LIGHT = 299792458.0;
const M_HE = 6.6464731e-27;
const ZETA9 = 1.0020083928260822;
const FACT8 = 40320.0;

function lang() {
  return /^es(?:-|$)/i.test(document.documentElement.lang || "") ? "es" : "en";
}

function fmtSci(x) {
  if (!Number.isFinite(x)) return "—";
  if (x === 0) return "0";
  const ax = Math.abs(x);
  if (ax >= 0.01 && ax < 1000) return x.toPrecision(3);
  return x.toExponential(2);
}

function initMesoscopic(root) {
  const logP = root.querySelector('[data-cs-input="logp"]');
  const tempK = root.querySelector('[data-cs-input="temp"]');
  const splitUm = root.querySelector('[data-cs-input="split"]');
  const meshNm = root.querySelector('[data-cs-input="mesh"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const gasBar = root.querySelector('[data-cs-bar="gas"]');
  const photBar = root.querySelector('[data-cs-bar="phot"]');
  const gelBar = root.querySelector('[data-cs-bar="gel"]');
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let knockout = false;

  const MSG = {
    en: {
      ok: "Live regime: in ultra-high vacuum (Kn >> 1), 4 K helium collisions are short-wavelength saturated (independent of split Δx), while thermal photons scale as R⁶T⁹Δx²; at 310 K in hydrogel, Ogston polymer-mesh hindrance suppresses Stokes–Einstein transport.",
      ko: "Planted-defect knockout active: treats polymer hydrogel as pure water (no Ogston fiber hindrance) and falsely scales short-wavelength gas collisions as Δx²—the exact regime confusion the Python verifier rejects.",
    },
    es: {
      ok: "Régimen vivo: en ultra-alto vacío (Kn >> 1), las colisiones de helio a 4 K están saturadas en onda corta (independientes de Δx), mientras los fotones térmicos escalan como R⁶T⁹Δx²; a 310 K en hidrogel, el impedimento de malla de Ogston frena la difusión de Stokes–Einstein.",
      ko: "Apagado / defecto plantado activo: trata el hidrogel como agua pura (sin malla de Ogston) y escala falsamente el gas de onda corta con Δx², la confusión de régimen que el verificador rechaza.",
    },
  };

  function render() {
    const pPa = 10 ** Number(logP ? logP.value : -15);
    const tVac = Number(tempK ? tempK.value : 4.0);
    const dxUm = Number(splitUm ? splitUm.value : 100);
    const xiNm = Number(meshNm ? meshNm.value : 120);
    const dxM = dxUm * 1e-6;

    // 10^-14 kg diamond sphere (rho = 3510 kg/m^3 -> R ≈ 8.79e-7 m)
    const rDiam = Math.cbrt((3 * 1e-14) / (4 * Math.PI * 3510));
    const vTh = Math.sqrt((8 * KB * tVac) / (Math.PI * M_HE));
    const nGas = pPa / (KB * tVac);
    // Kinetic collision saturation rate (independent of dx since lambda_th << dx) vs naive long-wavelength Lambda_gas * dx^2
    const lambdaGasLong = (8 * Math.sqrt(2 * Math.PI) * Math.sqrt(M_HE * KB * tVac) * pPa * rDiam * rDiam) / (3 * HBAR * HBAR);
    const gammaGas = knockout ? (lambdaGasLong * dxM * dxM) : (nGas * Math.PI * rDiam * rDiam * vTh);
    // Dipole scattered black-body photons (Joos-Zeh / Romero-Isart R^6 T^9 dx^2, eps=5.7 diamond)
    const epsRe = (5.7 - 1) / (5.7 + 2);
    const kTherm = (KB * tVac) / (HBAR * C_LIGHT);
    const lambdaSc = ((FACT8 * 8 * ZETA9 * C_LIGHT * (rDiam ** 6)) / (9 * Math.PI)) * (kTherm ** 9) * (epsRe ** 2);
    const gammaPhot = lambdaSc * dxM * dxM;

    // 310.15 K aqueous polymer hydrogel for R_np = 50 nm (100 nm nanoparticle), r_f = 3.5 nm mucin/polymer fiber
    const rNp = 50e-9;
    const rFiber = 3.5e-9;
    const etaWater = 0.691e-3;
    const d0Um2s = ((KB * 310.15) / (6 * Math.PI * etaWater * rNp)) * 1e12;
    const xiM = xiNm * 1e-9;
    const ogston = knockout ? 1.0 : Math.exp(-Math.PI * (((rNp + rFiber) / (xiM + 2 * rFiber)) ** 2));
    const dEffUm2s = d0Um2s * ogston;
    const isEs = lang() === "es";

    if (reads.logp) reads.logp.textContent = `10^${Number(logP.value).toFixed(1)} Pa`;
    if (reads.temp) reads.temp.textContent = `${tVac.toFixed(1)} K`;
    if (reads.split) reads.split.textContent = `${dxUm.toFixed(0)} µm`;
    if (reads.mesh) reads.mesh.textContent = `${xiNm.toFixed(0)} nm`;
    if (reads.gammagas) reads.gammagas.textContent = `${fmtSci(gammaGas)} s⁻¹`;
    if (reads.gammaphot) reads.gammaphot.textContent = `${fmtSci(gammaPhot)} s⁻¹`;
    if (reads.deff) reads.deff.textContent = `${dEffUm2s.toFixed(2)} µm²/s (${(ogston * 100).toFixed(1)}% ${isEs ? "de D₀" : "of D₀"})`;

    // Unified logarithmic scale [10^-12, 10^10 s^-1] across both vacuum decoherence bars so bar length strictly preserves rate ordering
    const mapBar = (val, minLog, maxLog) => {
      const lv = Math.log10(Math.max(val, 10 ** minLog));
      return Math.max(8, Math.min(240, ((lv - minLog) / (maxLog - minLog)) * 240));
    };
    if (gasBar) gasBar.setAttribute("width", mapBar(gammaGas, -12, 10).toFixed(1));
    if (photBar) photBar.setAttribute("width", mapBar(gammaPhot, -12, 10).toFixed(1));
    if (gelBar) gelBar.setAttribute("width", Math.max(8, ogston * 240).toFixed(1));

    if (statusEl) {
      const L = MSG[lang()];
      statusEl.textContent = knockout ? L.ko : L.ok;
      statusEl.setAttribute("data-state", knockout ? "defect" : "pass");
    }
  }

  [logP, tempK, splitUm, meshNm].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initEpistemic(root) {
  const modeSel = root.querySelectorAll("button[data-ep-case]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const badgeEl = root.querySelector('[data-cs-read="badge"]');
  const parentEl = root.querySelector('[data-cs-read="parent"]');
  const mutantEl = root.querySelector('[data-cs-read="mutants"]');
  const statusEl = root.querySelector("[data-cs-status]");
  const hiNode = root.querySelector("[data-ep-highlight]");
  let activeCase = "derived_recast";
  let laxMode = false;

  const CASES = {
    derived_recast: {
      y: 134,
      badgeEn: "DERIVED (NOT MEASURED)",
      badgeEs: "DERIVADO (NO MEDIDO)",
      laxEn: "DERIVED WITHOUT MEASURED PARENT (M3 LEAK!)",
      laxEs: "DERIVADO SIN FILA MADRE MEDIDA (¡FUGA M3!)",
      parentEn: "Parent: T05-LEE2020 (52 µm Eöt-Wash inverse-square data)",
      parentEs: "Fila madre: T05-LEE2020 (datos Eöt-Wash a 52 µm)",
      noteEn: "Exact Fourier–Bessel projection excludes σ > 33 µm at 95%, yet no smeared-kernel raw-data refit or entanglement witness has been measured.",
      noteEs: "La proyección exacta de Fourier–Bessel excluye σ > 33 µm al 95 %, pero no se ha medido ningún testigo ni reajustado los datos crudos.",
      laxNoteEn: "Parent gate disabled: mutant M3_DERIVED_PROPOSED_PARENT survives (7/8 killed), letting unbuilt PROPOSED parents masquerade as DERIVED.",
      laxNoteEs: "Compuerta madre apagada: sobrevive el mutante M3_DERIVED_PROPOSED_PARENT (7/8 eliminados), permitiendo derivar desde filas PROPUESTAS.",
    },
    cryo_rdomain: {
      y: 262,
      badgeEn: "OPEN / UNRESOLVED COORDINATES",
      badgeEs: "ABIERTO / COORDENADAS NO RESUELTAS",
      laxEn: "MEASURED (SMOOTHED HALLUCINATION!)",
      laxEs: "MEDIDO (¡ALUCINACIÓN SUAVIZADA!)",
      parentEn: "Structures: 5UAK & 6MSM (Phe508 present; ~200-aa R-domain disordered)",
      parentEs: "Estructuras: 5UAK y 6MSM (Phe508 presente; dominio R ~200 aa desordenado)",
      noteEn: "Wild-type Phe508 is resolved in 5UAK/6MSM (and deleted in 8EIQ ΔF508), while the flexible R-domain smears out in cryo-EM—honest scripts leave unmodeled atoms blank.",
      noteEs: "Phe508 silvestre está resuelto en 5UAK/6MSM (y ausente en 8EIQ ΔF508), mientras el dominio R flexible no tiene coordenadas 3D: el verificador deja el hueco en blanco.",
      laxNoteEn: "Lax prose defect: interpolates disordered ~200-aa cryo-EM density as if resolved—caught in strict mode by M7_CRYOEM_UNRESOLVED_AS_MEASURED.",
      laxNoteEs: "Defecto de prosa laxa: interpola el dominio R desordenado (~200 aa) como si estuviera resuelto, bloqueado en modo estricto por M7.",
    },
    bmv_witness: {
      y: 198,
      badgeEn: "PROPOSED",
      badgeEs: "PROPUESTO",
      laxEn: "DERIVED (UNBUILT PARENT PROMOTED!)",
      laxEs: "DERIVADO (¡PADRE NO CONSTRUIDO PROMOVIDO!)",
      parentEn: "Preprint / Proposal cap: apparatus not yet realized at 10⁻¹⁴ kg",
      parentEs: "Tope de propuesta: aparato aún no construido a 10⁻¹⁴ kg",
      noteEn: "Whether witnessing entanglement experimentally settles quantum gravity vs non-LOCC classical hybrids remains an active 2025–2026 dispute.",
      noteEs: "Si observar el entrelazamiento decide entre gravedad cuántica e híbridos clásicos sigue en disputa activa en 2025–2026.",
      laxNoteEn: "Parent gate disabled: mutant M3_DERIVED_PROPOSED_PARENT survives (7/8 killed), falsely promoting algebra over an unbuilt T05-BOSE2017 apparatus.",
      laxNoteEs: "Compuerta madre apagada: sobrevive el mutante M3 (7/8 eliminados), promoviendo álgebra sobre un aparato T05-BOSE2017 aún no construido.",
    },
    eotwash_law: {
      y: 68,
      badgeEn: "MEASURED",
      badgeEs: "MEDIDO",
      laxEn: "MEASURED (UNAFFECTED; SUITE FAILS M3)",
      laxEs: "MEDIDO (INTACTO; LA BATERÍA FALLA EN M3)",
      parentEn: "≥ 2 independent collaborations (Lee 2020 Eöt-Wash + Tan 2020 HUST, > 24 mo)",
      parentEs: "≥ 2 colaboraciones independientes (Lee 2020 Eöt-Wash + Tan 2020 HUST, > 24 meses)",
      noteEn: "Peer-reviewed, independently replicated across distinct torsion-balance geometries, and past the 24-month replication window.",
      noteEs: "Revisado por pares, replicado por grupos independientes con geometrías distintas y fuera de la ventana de 24 meses.",
      laxNoteEn: "This replicated Eöt-Wash/HUST row remains MEASURED, but the ledger gate as a whole still fails closed because mutant M3 survives (7/8 killed).",
      laxNoteEs: "Esta fila replicada sigue siendo MEDIDA, pero la compuerta global falla en cerrado porque sobrevive el mutante M3 (7/8 eliminados).",
    },
  };

  function render() {
    const isEs = lang() === "es";
    const c = CASES[activeCase] || CASES.derived_recast;
    if (badgeEl) badgeEl.textContent = laxMode ? (isEs ? c.laxEs : c.laxEn) : (isEs ? c.badgeEs : c.badgeEn);
    if (parentEl) parentEl.textContent = isEs ? c.parentEs : c.parentEn;
    if (mutantEl) mutantEl.textContent = laxMode ? (isEs ? "7/8 eliminados · M3 sobrevive (FALLO)" : "7/8 killed · M3 survives (FAIL)") : (isEs ? "8/8 mutantes eliminados (PASA)" : "8/8 mutants killed (PASS)");
    if (hiNode) hiNode.setAttribute("y", String(c.y - 26));
    if (statusEl) {
      statusEl.textContent = laxMode ? (isEs ? c.laxNoteEs : c.laxNoteEn) : (isEs ? c.noteEs : c.noteEn);
      statusEl.setAttribute("data-state", laxMode ? "defect" : "pass");
    }
  }

  modeSel.forEach((btn) => {
    btn.addEventListener("click", () => {
      activeCase = btn.getAttribute("data-ep-case");
      modeSel.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      laxMode = !laxMode;
      koBtn.setAttribute("aria-pressed", String(laxMode));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initTurPores(root) {
  const affInput = root.querySelector('[data-cs-input="affinity"]');
  const statesInput = root.querySelector('[data-cs-input="states"]');
  const ddgInput = root.querySelector('[data-cs-input="ddg"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const marker = root.querySelector("[data-tur-point]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let knockout = false;

  const MSG = {
    en: {
      ok: "Classical Markovian steady state: Q_TUR = (Var(N)/⟨N⟩²)·(ΔS/k_B) ≥ 2 holds everywhere on and above the bound; lowering a Kramers barrier by ΔΔG‡ multiplies escape/folding rate by exp(ΔΔG‡/k_BT).",
      ko: "Planted-defect knockout: sets thermodynamic affinity A → 0 while claiming directed clock ticks below the 2 k_B floor—a perpetuum-mobile clock rejected by the verifier.",
    },
    es: {
      ok: "Estado estacionario markoviano clásico: Q_TUR = (Var(N)/⟨N⟩²)·(ΔS/k_B) ≥ 2 se cumple siempre; reducir una barrera de Kramers en ΔΔG‡ multiplica la tasa por exp(ΔΔG‡/k_BT).",
      ko: "Apagado / defecto plantado: fija la afinidad termodinámica A → 0 pretendiendo pulsos dirigidos bajo el piso de 2 k_B, rechazado por el verificador.",
    },
  };

  function render() {
    const aff = Number(affInput ? affInput.value : 20);
    const nSt = Number(statesInput ? statesInput.value : 4);
    const ddg = Number(ddgInput ? ddgInput.value : 3.0);

    const aPerStep = Math.max(0.05, aff / nSt);
    const coth = 1 / Math.tanh(0.5 * aPerStep);
    const qTur = knockout ? 0.85 : aPerStep * coth;
    const relVarPerTick = (1 / nSt) * coth;
    const kramersBoost = Math.exp(ddg);

    const isEs = lang() === "es";
    if (reads.affinity) reads.affinity.textContent = `${aff.toFixed(1)} k_B T`;
    if (reads.states) reads.states.textContent = `${nSt}`;
    if (reads.ddg) reads.ddg.textContent = `${ddg.toFixed(1)} k_B T`;
    if (reads.qtur) {
      const okTxt = isEs ? "≥ 2 (PASA)" : "≥ 2 (PASS)";
      const koTxt = isEs ? "< 2 (DEFECTO)" : "< 2 (DEFECT)";
      reads.qtur.textContent = `${qTur.toFixed(3)} ${qTur >= 2.0 ? okTxt : koTxt}`;
    }
    if (reads.relvar) reads.relvar.textContent = relVarPerTick.toFixed(3);
    if (reads.boost) reads.boost.textContent = `${kramersBoost.toFixed(1)}×`;

    if (marker) {
      const x = 70 + Math.min(1, aff / 40) * 340;
      const y = knockout ? 238 : Math.max(55, 210 - Math.min(145, (qTur - 2.0) * 16));
      marker.setAttribute("cx", x.toFixed(1));
      marker.setAttribute("cy", y.toFixed(1));
    }

    if (statusEl) {
      const L = MSG[lang()];
      statusEl.textContent = knockout ? L.ko : L.ok;
      statusEl.setAttribute("data-state", knockout ? "defect" : "pass");
    }
  }

  [affInput, statesInput, ddgInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initKinematic(root) {
  const bracesInput = root.querySelector('[data-cs-input="braces"]');
  const pinInput = root.querySelector('[data-cs-input="pinrank"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const barTruss = root.querySelector('[data-cs-bar="truss"]');
  const barSu4 = root.querySelector('[data-cs-bar="su4"]');
  const barDrift = root.querySelector('[data-cs-bar="drift"]');
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let knockout = false;

  const MSG = {
    en: {
      ok: "Rank–nullity locked: 6 diagonal braces collapse all 6 shear zero-modes of a cubic space frame (18 − 18 = 0), while 9 spatial microcausality commutators [A_A, A_B] = 0 restrict su(4) (dim 15) to su(2)_A ⊕ su(2)_B (dim 6), keeping BMV negativity N = 0.078 gauge-invariant.",
      ko: "Non-local refactorization defect active: unlocks Cartan–Weyl σ_i ⊗ σ_j rotations in su(4) across spacelike-separated arms, allowing arbitrary entanglement drift ΔN = 0.422—violating spatial microcausality.",
    },
    es: {
      ok: "Rango-nulidad bloqueado: 6 diagonales eliminan los 6 modos blandos de corte en una celosía cúbica (18 − 18 = 0), mientras 9 conmutadores de microcausalidad [A_A, A_B] = 0 restringen su(4) (dim 15) a su(2)_A ⊕ su(2)_B (dim 6), fijando la negatividad BMV N = 0.078.",
      ko: "Defecto de refactorización no local activo: desbloquea generadores Cartan–Weyl σ_i ⊗ σ_j en su(4) entre brazos espacialmente separados, induciendo una deriva ΔN = 0.422 que viola la microcausalidad.",
    },
  };

  function render() {
    const braces = Number(bracesInput ? bracesInput.value : 6);
    const pinRank = knockout ? 0 : Number(pinInput ? pinInput.value : 9);
    const isEs = lang() === "es";

    const nFloppyTruss = Math.max(0, 6 - braces);
    const nSelfStress = Math.max(0, braces - 6);
    const nNonlocalZero = 9 - pinRank;
    const gaugeDrift = nNonlocalZero === 0 ? 0.0 : Number((0.0469 * nNonlocalZero).toFixed(3));

    if (reads.braces) reads.braces.textContent = `${braces} / 6`;
    if (reads.pinrank) reads.pinrank.textContent = `${pinRank} / 9`;
    if (reads.trussmodes) {
      reads.trussmodes.textContent = isEs
        ? `${nFloppyTruss} blandos · ${nSelfStress} autotensión`
        : `${nFloppyTruss} floppy · ${nSelfStress} self-stress`;
    }
    if (reads.su4modes) {
      reads.su4modes.textContent = isEs
        ? `${nNonlocalZero} no locales libres (núcleo local = 6)`
        : `${nNonlocalZero} free non-local (local kernel = 6)`;
    }
    if (reads.bmvdrift) {
      reads.bmvdrift.textContent = nNonlocalZero === 0
        ? (isEs ? "ΔN = 0.000 (N = 0.078 invariante)" : "ΔN = 0.000 (N = 0.078 invariant)")
        : (isEs ? `ΔN = ${gaugeDrift.toFixed(3)} (ambiguo)` : `ΔN = ${gaugeDrift.toFixed(3)} (ambiguous)`);
    }

    if (barTruss) barTruss.setAttribute("width", Math.max(8, (nFloppyTruss / 6) * 230).toFixed(1));
    if (barSu4) barSu4.setAttribute("width", Math.max(8, (nNonlocalZero / 9) * 230).toFixed(1));
    if (barDrift) barDrift.setAttribute("width", Math.max(8, (gaugeDrift / 0.43) * 230).toFixed(1));

    if (statusEl) {
      const L = MSG[lang()];
      if (knockout) {
        statusEl.textContent = L.ko;
        statusEl.setAttribute("data-state", "defect");
      } else if (nFloppyTruss > 0 || nNonlocalZero > 0) {
        statusEl.textContent = isEs
          ? `Restricción parcial activa: ${nFloppyTruss} modos blandos mecánicos (${braces}/6 diagonales) y ${nNonlocalZero} generadores no locales libres en su(4) (${pinRank}/9 conmutadores [A_A, A_B] = 0; deriva ΔN = ${gaugeDrift.toFixed(3)}).`
          : `Under-constrained regime active: ${nFloppyTruss} mechanical floppy modes (${braces}/6 diagonal braces) and ${nNonlocalZero} free non-local su(4) generators (${pinRank}/9 [A_A, A_B] = 0 commutators; BMV drift ΔN = ${gaugeDrift.toFixed(3)}).`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = L.ok;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [bracesInput, pinInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initIslandPage(root) {
  const stepInput = root.querySelector('[data-cs-input="stepk"]');
  const hazInput = root.querySelector('[data-cs-input="hazard"]');
  const modeBtns = root.querySelectorAll("button[data-ip-mode]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const ptEl = root.querySelector("[data-ip-point]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let mode = "qes_unitary";
  let knockout = false;

  const LN2 = Math.LN2;
  const MSG = {
    en: {
      qes_unitary: "Regime 1 (Unitary QES Saddle Switch, DERIVED model): S_gen(k) = min(k, 6−k) ln 2 nats crosses from the empty Hawking saddle to the interior Island saddle at k = 3 and returns to 0 nats at k = 6 with zero discarded runs (V_Doob = 0 nats).",
      blinder_cptp: "Regime 2 (Subalgebra Coarse-Graining / 'Blinders', PROPOSED arXiv:2602.06543): trace-preserving CPTP restriction omitting asymptotic gravitational dressing (0% discarded runs, V_Doob = 0 nats); global purity holds, but undressed radiation entropy climbs as k ln 2.",
      doob_postselect: "Regime 3 (Doob h-Transform Conditional Survival, DERIVED theorem): conditioning an absorbing barrier chain on survival tilts transitions with zero post-selected variance at the terminal boundary ONLY by discarding 1 − (1−γ)⁶ of trajectories (V_Doob = −6 ln(1−γ) nats).",
      ko: "Ensemble-conflation defect active: omits the interior Island saddle while falsely equating path-space KL post-selection discard cost with fine-grained von Neumann radiation entropy.",
    },
    es: {
      qes_unitary: "Régimen 1 (Cambio de Silla QES Unitario, modelo DERIVADO): S_gen(k) = mín(k, 6−k) ln 2 nats cruza de la silla de Hawking a la silla de Isla en k = 3 y vuelve a 0 nats en k = 6 sin descartar corridas (V_Doob = 0 nats).",
      blinder_cptp: "Régimen 2 (Grano Grueso de Subálgebra / 'Anteojeras', PROPUESTO arXiv:2602.06543): restricción CPTP que conserva la traza omitiendo el vestido gravitatorio (0 % descartado, V_Doob = 0 nats); la entropía restringida sube como k ln 2.",
      doob_postselect: "Régimen 3 (Transformada h de Doob, teorema DERIVADO): condicionar una cadena absorbente a sobrevivir alcanza el borde final solo descartando 1 − (1−γ)⁶ de las trayectorias con costo KL exacto V_Doob = −6 ln(1−γ) nats.",
      ko: "Defecto de confusión de ensambles activo: omite la silla interior de Isla e iguala falsamente el costo KL de postselección en espacio de trayectorias con la entropía fina de von Neumann.",
    },
  };

  function render() {
    const k = Number(stepInput ? stepInput.value : 3);
    const gamma = Number(hazInput ? hazInput.value : 0.25);
    const isEs = lang() === "es";

    let sNats = Math.min(k, 6 - k) * LN2;
    let vDoob = 0.0;
    let discardPct = 0.0;

    if (knockout) {
      sNats = k * LN2;
      vDoob = -6 * Math.log(1 - gamma);
      discardPct = (1 - ((1 - gamma) ** 6)) * 100;
    } else if (mode === "blinder_cptp") {
      sNats = k * LN2;
      vDoob = 0.0;
      discardPct = 0.0;
    } else if (mode === "doob_postselect") {
      sNats = Math.min(k, 6 - k) * LN2;
      vDoob = -6 * Math.log(1 - gamma);
      discardPct = (1 - ((1 - gamma) ** 6)) * 100;
    }

    if (reads.stepk) reads.stepk.textContent = `k = ${k} / 6`;
    if (reads.hazard) reads.hazard.textContent = `γ = ${gamma.toFixed(2)}`;
    if (reads.snats) reads.snats.textContent = `${sNats.toFixed(3)} nats`;
    if (reads.vdoob) reads.vdoob.textContent = `${vDoob.toFixed(3)} nats`;
    if (reads.discard) reads.discard.textContent = isEs ? `${discardPct.toFixed(1)} % descartado` : `${discardPct.toFixed(1)}% discarded`;

    if (ptEl) {
      // x maps k in [0..6] -> [64..496], y maps sNats in [0..6*ln2=4.159] -> [224..44]
      const cx = 64 + (k / 6) * 432;
      const cy = 224 - (sNats / (6 * LN2)) * 180;
      ptEl.setAttribute("cx", cx.toFixed(1));
      ptEl.setAttribute("cy", cy.toFixed(1));
    }

    if (statusEl) {
      const L = MSG[lang()];
      statusEl.textContent = knockout ? L.ko : L[mode];
      statusEl.setAttribute("data-state", knockout ? "defect" : "pass");
    }
  }

  [stepInput, hazInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  modeBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      mode = btn.getAttribute("data-ip-mode") || "qes_unitary";
      knockout = false;
      if (koBtn) koBtn.setAttribute("aria-pressed", "false");
      modeBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initWdwClock(root) {
  const tickInput = root.querySelector('[data-cs-input="tickn"]');
  const nddInput = root.querySelector('[data-cs-input="ndd"]');
  const echoBtns = root.querySelectorAll("button[data-wdw-echo]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const barVis = root.querySelector('[data-cs-bar="vis"]');
  const barNegQ = root.querySelector('[data-cs-bar="negq"]');
  const barNegH = root.querySelector('[data-cs-bar="negh"]');
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let echoMode = "bilateral";
  let knockout = false;

  const MSG = {
    en: {
      bilateral: "Timeless kernel ker(C) verified (||C|Ψ⟩⟩|| < 10⁻¹³): conditioning on |t_n⟩ yields Zych–Brukner proper-time beats (η = 0), while synchronous bilateral X_A ⊗ X_B pulses preserve (−Z_A)(−Z_B) = +Z_A Z_B gravitational entanglement under 1/f stray gradients and σ ≤ 33 µm excludes hybrid entanglement.",
      unilateral: "Unilateral X_A ⊗ I echo warning: flipping arm A alone sends Z_A Z_B → −Z_A Z_B midway through the hold, refocusing the gravitational cross-phase itself to zero (N_quantum = 0.000) alongside local gradient noise!",
      ko: "Retired-bound / Markovian-echo defect active: substitutes the superseded 44.07 µm single-gap edge match for the 33 µm recast and falsely applies 1/N_dd² CPMG suppression to memoryless white Lindblad noise.",
    },
    es: {
      bilateral: "Núcleo atemporal ker(C) verificado (||C|Ψ⟩⟩|| < 10⁻¹³): condicionar en |t_n⟩ extrae el batido de tiempo propio de Zych–Brukner (η = 0), mientras pulsos bilaterales síncronos X_A ⊗ X_B preservan (−Z_A)(−Z_B) = +Z_A Z_B ante gradientes 1/f y σ ≤ 33 µm excluye al canal híbrido.",
      unilateral: "Advertencia de eco unilateral X_A ⊗ I: invertir solo el brazo A envía Z_A Z_B → −Z_A Z_B a mitad de espera, cancelando la propia fase gravitatoria a cero (N_cuántico = 0.000) junto con el ruido local.",
      ko: "Defecto de cota retirada / ruido blanco activo: sustituye el recast de 33 µm por el antiguo ajuste de 44.07 µm y aplica falsamente supresión 1/N_dd² a ruido blanco markoviano sin memoria.",
    },
  };

  function render() {
    const nTick = Number(tickInput ? tickInput.value : 4);
    const nDd = Number(nddInput ? nddInput.value : 4);
    const isEs = lang() === "es";

    const tn = (2 * Math.PI * nTick) / 16.0;
    // Integer-mode bandwidth-scaled model [-3, -1, 1, 5] -> deltaOmega = (5 - 1) - (-1 - (-3)) = 2
    const deltaOmega = 2.0;
    const vis = Math.abs(Math.cos(0.5 * deltaOmega * tn));
    // Low-frequency gradient noise gamma_0 = 0.012 s^-1 vs Schut 2024 threshold 0.00983 s^-1
    const gammaEff = 0.012 / (nDd * nDd);
    let negQ = Math.max(0, 0.402 * Math.exp(-2.0 * gammaEff * 52.0) - 0.015);
    if (echoMode === "unilateral") negQ = 0.0;
    const negHyb = knockout ? 0.064 : 0.0;
    const sigmaBoundTxt = knockout
      ? (isEs ? "44.1 µm (DEFECTO)" : "44.1 µm (DEFECT)")
      : (isEs ? "33 µm (95 % NC)" : "33 µm (95% CL)");

    if (reads.tickn) reads.tickn.textContent = `n = ${nTick} (t_n = ${(tn / Math.PI).toFixed(2)}π)`;
    if (reads.ndd) reads.ndd.textContent = `N_dd = ${nDd} (γ_eff = ${gammaEff.toExponential(2)} s⁻¹)`;
    if (reads.vis) reads.vis.textContent = `V(t_n) = ${vis.toFixed(3)} · η = 0`;
    if (reads.negq) reads.negq.textContent = `N_Q = ${negQ.toFixed(3)}`;
    if (reads.negh) {
      reads.negh.textContent = knockout
        ? (isEs ? `N_hyb = ${negHyb.toFixed(3)} (${sigmaBoundTxt})` : `N_hyb = ${negHyb.toFixed(3)} (${sigmaBoundTxt})`)
        : (isEs ? "N_hyb = 0.000 (σ ≤ 33 µm excluido)" : "N_hyb = 0.000 (σ ≤ 33 µm excluded)");
    }

    if (barVis) barVis.setAttribute("width", Math.max(8, vis * 230).toFixed(1));
    if (barNegQ) barNegQ.setAttribute("width", Math.max(8, (negQ / 0.42) * 230).toFixed(1));
    if (barNegH) barNegH.setAttribute("width", Math.max(8, (negHyb / 0.42) * 230).toFixed(1));

    if (statusEl) {
      const L = MSG[lang()];
      statusEl.textContent = knockout ? L.ko : L[echoMode];
      statusEl.setAttribute("data-state", (knockout || echoMode === "unilateral") ? "defect" : "pass");
    }
  }

  [tickInput, nddInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  echoBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      echoMode = btn.getAttribute("data-wdw-echo") || "bilateral";
      knockout = false;
      if (koBtn) koBtn.setAttribute("aria-pressed", "false");
      echoBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function erfApprox(x) {
  const s = x < 0 ? -1 : 1;
  const ax = Math.abs(x);
  const t = 1.0 / (1.0 + 0.3275911 * ax);
  const poly = (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t;
  return s * (1.0 - poly * Math.exp(-ax * ax));
}

function smearedF(r, sigma) {
  if (r <= 1e-15) return 1.0 / (sigma * Math.sqrt(Math.PI));
  return erfApprox(r / (2.0 * sigma)) / r;
}

function parallelHybridNegClosed(splitM, gapM, massKg, sigmaM, tS, thetaRad) {
  const ct = Math.cos(thetaRad);
  if (Math.abs(ct) < 1e-14) return 0.0;
  const rSame = Math.sqrt(gapM * gapM + 0.5 * splitM * splitM * (1.0 - ct));
  const rDiff = Math.sqrt(gapM * gapM + 0.5 * splitM * splitM * (1.0 + ct));
  const a = smearedF(0.0, sigmaM) - smearedF(splitM, sigmaM);
  const b = Math.abs(smearedF(rSame, sigmaM) - smearedF(rDiff, sigmaM));
  const tau = (6.67430e-11 * massKg * massKg * tS) / (2.0 * HBAR);
  const eMinus = Math.exp(-Math.max(0.0, 4.0 * (a - b) * tau));
  const ePlus = Math.exp(-4.0 * (a + b) * tau);
  const uPlus = 0.5 * (eMinus + ePlus);
  const uMinus = 0.5 * (eMinus - ePlus);
  const s = Math.sin(2.0 * b * tau);
  const rad = Math.sqrt(uMinus * uMinus + 4.0 * Math.exp(-4.0 * a * tau) * s * s);
  return Math.max(0.0, 0.25 * (uPlus + rad - 1.0));
}

function parallelCriticalSigmaM(splitM, gapM, thetaRad) {
  const ct = Math.cos(thetaRad);
  if (Math.abs(ct) < 1e-14) return Infinity;
  let lo = 1e-8;
  let hi = 2e-2;
  for (let i = 0; i < 60; i += 1) {
    const mid = 0.5 * (lo + hi);
    const rSame = Math.sqrt(gapM * gapM + 0.5 * splitM * splitM * (1.0 - ct));
    const rDiff = Math.sqrt(gapM * gapM + 0.5 * splitM * splitM * (1.0 + ct));
    const a = smearedF(0.0, mid) - smearedF(splitM, mid);
    const b = Math.abs(smearedF(rSame, mid) - smearedF(rDiff, mid));
    if (Math.SQRT2 * b > a) hi = mid;
    else lo = mid;
  }
  return 0.5 * (lo + hi);
}

function initParallelHorizon(root) {
  const gapInput = root.querySelector('[data-cs-input="gap"]');
  const splitInput = root.querySelector('[data-cs-input="split"]');
  const tempInput = root.querySelector('[data-cs-input="temp"]');
  const thetaBtns = root.querySelectorAll("button[data-ph-theta]");
  const ensBtns = root.querySelectorAll("button[data-ph-ens]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const barSigma = root.querySelector('[data-cs-bar="sigmac"]');
  const barNegQ = root.querySelector('[data-cs-bar="negq"]');
  const barNegH = root.querySelector('[data-cs-bar="negh"]');
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let thetaDeg = 0;
  let ensMode = "isobaric";
  let knockout = false;

  const SIGMA_95_UM = 33.08;
  const MASS_KG = 1.0e-14;
  const HOLD_S = 2.5;
  // Exact 1 K benchmark prefactors from timegravity_kernel_decoherence at P = 2.7e-16 Pa, dx = 250 um, m = 10^-14 kg
  const A_GAS_1K = 0.0290064;
  const B_EM_1K = 2.32101e-5;
  const B_SC_1K = 2.14194e-8;

  const MSG = {
    en: {
      island: "Loophole-free quantum island verified: σ_c(D, Δx, θ) > 33.08 µm forces classical-hybrid negativity N_hyb(t) = 0 identically for all hold times t ≥ 0, while the unitary Newtonian channel retains strong macroscopic negativity N_Q.",
      leak: "Hybrid leakage warning: at this (D, Δx, θ) geometry, σ_c < 33.08 µm! Even when D > 51.18 µm (such as D = 60 µm at Δx = 250 µm), Diósi–Penrose smeared gravity still produces a positive classical negativity pulse before self-decohering.",
      null90: "Midpoint '+' orthogonal null control (θ = 90°): r_same = r_diff = √(D² + ½Δx²) exactly, cancelling Newtonian, Yukawa, and erf-smeared pair potentials to every multipole order while keeping apparatus, lasers, and screen unchanged.",
      ko: "Naive small-split / uncentred-corner defect active: falsely extrapolates the 51.18 µm small-split horizon to large splits (hiding the D = 60 µm leak) and rotates 90° about an endpoint ('L' corner), creating a spurious multipole phase!",
    },
    es: {
      island: "Isla cuántica sin resquicios verificada: σ_c(D, Δx, θ) > 33.08 µm fuerza N_hyb(t) = 0 idénticamente para todo t ≥ 0, mientras el canal newtoniano unitario preserva una fuerte negatividad macroscópica N_Q.",
      leak: "Advertencia de fuga híbrida: en esta geometría (D, Δx, θ) resulta σ_c < 33.08 µm. Aun con D > 51.18 µm (como D = 60 µm con Δx = 250 µm), la gravedad difuminada genera un pulso positivo de negatividad clásica.",
      null90: "Control nulo ortogonal centrado '+' (θ = 90°): r_same = r_diff = √(D² + ½Δx²) de forma exacta, anulando potenciales newtonianos, de Yukawa y erf en todo orden multipolar sin alterar láseres ni pantalla.",
      ko: "Defecto de extrapolación corta / esquina 'L' activo: extrapola falsamente el umbral de 51.18 µm a divisiones grandes (ocultando la fuga en D = 60 µm) y gira 90° sobre un extremo en 'L', induciendo una fase espuria.",
    },
  };

  function render() {
    const dUm = Number(gapInput ? gapInput.value : 75);
    const dxUm = Number(splitInput ? splitInput.value : 250);
    const tempK = Number(tempInput ? tempInput.value : 2.0);
    const isEs = lang() === "es";

    const dM = dUm * 1e-6;
    const dxM = dxUm * 1e-6;
    const thRad = (thetaDeg * Math.PI) / 180.0;

    let sigmaCUm = parallelCriticalSigmaM(dxM, dM, thRad) * 1e6;
    if (knockout && thetaDeg !== 90) {
      sigmaCUm = dUm / 1.547134;
    }

    const dxRatio = (dxUm / 250.0) * (dxUm / 250.0);
    const gammaPhot = (B_EM_1K * Math.pow(tempK, 6) + B_SC_1K * Math.pow(tempK, 9)) * dxRatio;
    const gammaGas = ensMode === "isobaric"
      ? A_GAS_1K * Math.pow(tempK, -0.5)
      : A_GAS_1K * Math.pow(tempK, 0.5);
    const gammaTot = gammaGas + gammaPhot;

    let dPhi = 0.0;
    if (thetaDeg === 90 && knockout) {
      const rLL = dM;
      const rLR = Math.hypot(dM, dxM);
      const rRR = Math.sqrt(dM * dM + 2.0 * dxM * dxM);
      dPhi = ((6.67430e-11 * MASS_KG * MASS_KG * HOLD_S) / HBAR) * Math.abs((2.0 / rLR) - (1.0 / rLL) - (1.0 / rRR));
    } else if (thetaDeg !== 90) {
      const ct = Math.cos(thRad);
      const rSame = Math.sqrt(dM * dM + 0.5 * dxM * dxM * (1.0 - ct));
      const rDiff = Math.sqrt(dM * dM + 0.5 * dxM * dxM * (1.0 + ct));
      dPhi = ((6.67430e-11 * MASS_KG * MASS_KG * HOLD_S) / HBAR) * 2.0 * Math.abs((1.0 / rSame) - (1.0 / rDiff));
    }

    const eta = Math.exp(-gammaTot * HOLD_S);
    const negQ = Math.max(0.0, 0.25 * (eta * eta + 2.0 * eta * Math.abs(Math.sin(0.5 * dPhi)) - 1.0));

    let negHybMax = 0.0;
    if (!knockout && Number.isFinite(sigmaCUm) && sigmaCUm < SIGMA_95_UM) {
      for (let k = -20; k <= 32; k += 1) {
        const tProbe = Math.pow(10.0, k / 16.0);
        const nh = parallelHybridNegClosed(dxM, dM, MASS_KG, SIGMA_95_UM * 1e-6, tProbe, thRad);
        if (nh > negHybMax) negHybMax = nh;
      }
    }

    if (reads.gap) {
      const tag = dUm >= 73.14
        ? (isEs ? "Isla ≥ 73.14 µm" : "Island ≥ 73.14 µm")
        : (isEs ? "Bajo techo 73.14 µm" : "Below 73.14 µm ceiling");
      reads.gap.textContent = `D = ${dUm} µm (${tag})`;
    }
    if (reads.split) reads.split.textContent = `Δx = ${dxUm} µm`;
    if (reads.temp) reads.temp.textContent = `T = ${tempK.toFixed(1)} K (γ = ${gammaTot.toExponential(2)} s⁻¹)`;

    if (reads.sigmac) {
      if (!Number.isFinite(sigmaCUm)) {
        reads.sigmac.textContent = isEs ? "σ_c = ∞ (Nulo exacto 90°)" : "σ_c = ∞ (Exact 90° Null)";
      } else {
        const cmp = sigmaCUm > SIGMA_95_UM ? ">" : "<";
        reads.sigmac.textContent = `σ_c = ${sigmaCUm.toFixed(2)} µm ${cmp} 33.08 µm`;
      }
    }
    if (reads.negq) reads.negq.textContent = `N_Q = ${negQ.toFixed(3)} · Δφ = ${dPhi.toFixed(2)} rad`;
    if (reads.negh) {
      reads.negh.textContent = negHybMax > 0
        ? (isEs ? `N_hyb = ${negHybMax.toFixed(4)} (Fuga Clásica)` : `N_hyb = ${negHybMax.toFixed(4)} (Classical Leak)`)
        : (isEs ? "N_hyb = 0.0000 (Clásicamente Oscuro)" : "N_hyb = 0.0000 (Classically Dark)");
    }

    const sigBarFrac = !Number.isFinite(sigmaCUm) ? 1.0 : Math.min(1.0, sigmaCUm / 60.0);
    if (barSigma) barSigma.setAttribute("width", Math.max(8, sigBarFrac * 230).toFixed(1));
    if (barNegQ) barNegQ.setAttribute("width", Math.max(8, (negQ / 0.50) * 230).toFixed(1));
    if (barNegH) barNegH.setAttribute("width", Math.max(8, Math.min(1.0, negHybMax * 18.0) * 230).toFixed(1));

    if (statusEl) {
      const L = MSG[lang()];
      if (knockout) {
        statusEl.textContent = L.ko;
        statusEl.setAttribute("data-state", "defect");
      } else if (thetaDeg === 90) {
        statusEl.textContent = L.null90;
        statusEl.setAttribute("data-state", "pass");
      } else if (sigmaCUm < SIGMA_95_UM) {
        statusEl.textContent = L.leak;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = L.island;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [gapInput, splitInput, tempInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  thetaBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      thetaDeg = Number(btn.getAttribute("data-ph-theta") || 0);
      thetaBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  ensBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      ensMode = btn.getAttribute("data-ph-ens") || "isobaric";
      ensBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function erfcScaled(x) {
  if (x >= 0) {
    const t = 1.0 / (1.0 + 0.3275911 * x);
    return (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t;
  }
  return 2.0 * Math.exp(x * x) - erfcScaled(-x);
}

function sheetSmearedRatio(q, s, sigma) {
  if (sigma <= 0) return 1.0;
  const a = q * sigma;
  const b = s / (2.0 * sigma);
  const d1 = a - b;
  const d2 = a + b;
  const term1 = d1 >= 0 ? Math.exp(-d1 * d1) * erfcScaled(d1) : 1.0 - erfApprox(d1);
  const term2 = Math.exp(-d1 * d1) * erfcScaled(d2);
  return 0.5 * (term1 + term2);
}

function initSchurRecast(root) {
  const sigmaInput = root.querySelector('[data-cs-input="sigma"]');
  const sminInput = root.querySelector('[data-cs-input="smin"]');
  const weightBtns = root.querySelectorAll("button[data-sr-weight]");
  const projBtns = root.querySelectorAll("button[data-sr-proj]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const barRet = root.querySelector('[data-cs-bar="ret"]');
  const barAlign = root.querySelector('[data-cs-bar="align"]');
  const barGain = root.querySelector('[data-cs-bar="gain"]');
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let weightMode = "equal";
  let projMode = "schur";
  let knockout = false;

  // Compact 3-mode radial + 3x3 Gauss-Legendre thick-foil surrogate (t1 = 54 um, t2 = 99 um) matching the 120-fold Eot-Wash kernel
  const K_MODES = [
    [6000.0, 0.25],
    [7600.0, 0.48],
    [9800.0, 0.27],
  ];
  const GL3_U = [0.11270166537925831, 0.5, 0.8872983346207417];
  const GL3_W = [5.0 / 18.0, 8.0 / 18.0, 5.0 / 18.0];
  const T_DET = 54e-6;
  const T_ATT = 99e-6;
  // Lee (2020) Table 11.4 rows (lambda_um, alpha95_minus)
  const TABLE_ROWS = [
    [10.0, -520.0], [11.0, -232.0], [13.0, -63.5], [14.0, -37.3],
    [16.0, -15.2], [18.0, -7.36], [20.0, -4.02], [22.0, -2.41],
    [25.0, -1.27], [28.0, -0.886], [32.0, -0.507], [35.0, -0.36],
  ];

  function foilTorque(s, kind, paramM) {
    let sum = 0.0;
    for (let m = 0; m < K_MODES.length; m += 1) {
      const k = K_MODES[m][0];
      const wk = K_MODES[m][1];
      const kap = kind === "yukawa" ? Math.sqrt(k * k + 1.0 / (paramM * paramM)) : k;
      let zSum = 0.0;
      for (let i1 = 0; i1 < 3; i1 += 1) {
        const z1 = GL3_U[i1] * T_DET;
        for (let i2 = 0; i2 < 3; i2 += 1) {
          const sz = s + z1 + GL3_U[i2] * T_ATT;
          const wt = GL3_W[i1] * GL3_W[i2];
          if (kind === "newton") {
            zSum += wt * (Math.exp(-k * sz) / k);
          } else if (kind === "smeared") {
            zSum += wt * (Math.exp(-k * sz) / k) * sheetSmearedRatio(k, sz, paramM);
          } else {
            zSum += wt * (Math.exp(-kap * sz) / kap);
          }
        }
      }
      sum += wk * zSum;
    }
    return sum;
  }

  function mgsProject(vec, q1, q2, w) {
    let c1 = 0.0;
    let c2 = 0.0;
    for (let i = 0; i < vec.length; i += 1) {
      c1 += w[i] * q1[i] * vec[i];
      c2 += w[i] * q2[i] * vec[i];
    }
    return vec.map((x, i) => x - c1 * q1[i] - c2 * q2[i]);
  }

  function det3(r0, r1, r2) {
    return (
      r0[0] * (r1[1] * r2[2] - r1[2] * r2[1])
      - r0[1] * (r1[0] * r2[2] - r1[2] * r2[0])
      + r0[2] * (r1[0] * r2[1] - r1[1] * r2[0])
    );
  }

  function dOptimalMidUm(sMinM, sigmaM) {
    const nG = 25;
    const sMaxM = 3.0e-3;
    const ds = 0.25e-6;
    const grid = [];
    const rows = [];
    for (let i = 0; i < nG; i += 1) {
      const s = sMinM * Math.pow(sMaxM / sMinM, i / (nG - 1));
      grid.push(s);
      const tn = foilTorque(s, "newton", 0);
      const v2 = (sMinM * (foilTorque(s + ds, "newton", 0) - foilTorque(s - ds, "newton", 0))) / (2.0 * ds * tn);
      const d = 1.0 - foilTorque(s, "smeared", sigmaM) / tn;
      rows.push([1.0, v2, d]);
    }
    let bestDet = -1.0;
    let bestMid = grid[7];
    for (let i1 = 1; i1 < nG - 1; i1 += 1) {
      const v = Math.abs(det3(rows[0], rows[i1], rows[nG - 1]));
      if (v > bestDet) {
        bestDet = v;
        bestMid = grid[i1];
      }
    }
    return Math.round(bestMid * 1e6);
  }

  function computeGrid(sMinM, sigmaM, wMode, useSchur) {
    const n = 12;
    const sMaxM = 3.0e-3;
    const seps = [];
    for (let i = 0; i < n; i += 1) {
      seps.push(sMinM * Math.pow(sMaxM / sMinM, i / (n - 1)));
    }
    const tN = seps.map((s) => foilTorque(s, "newton", 0));
    const w = wMode === "abs_torque" ? tN.map((t) => t * t) : seps.map(() => 1.0);
    const ds = 0.25e-6;
    const v1 = seps.map(() => 1.0);
    const v2 = seps.map((s, i) => (sMinM * (foilTorque(s + ds, "newton", 0) - foilTorque(s - ds, "newton", 0))) / (2.0 * ds * tN[i]));
    let n1 = 0.0;
    for (let i = 0; i < n; i += 1) n1 += w[i] * v1[i] * v1[i];
    n1 = Math.sqrt(Math.max(n1, 1e-300));
    const q1 = v1.map((x) => x / n1);
    let r12 = 0.0;
    for (let i = 0; i < n; i += 1) r12 += w[i] * q1[i] * v2[i];
    const u2 = v2.map((x, i) => x - r12 * q1[i]);
    let n2 = 0.0;
    for (let i = 0; i < n; i += 1) n2 += w[i] * u2[i] * u2[i];
    n2 = Math.sqrt(Math.max(n2, 1e-300));
    const q2 = u2.map((x) => x / n2);

    const dRaw = seps.map((s, i) => 1.0 - foilTorque(s, "smeared", sigmaM) / tN[i]);
    const dPerp = mgsProject(dRaw, q1, q2, w);
    let rawSq = 0.0;
    let perpSq = 0.0;
    for (let i = 0; i < n; i += 1) {
      rawSq += w[i] * dRaw[i] * dRaw[i];
      perpSq += w[i] * dPerp[i] * dPerp[i];
    }
    const dUse = useSchur ? dPerp : dRaw;
    let best = null;
    for (let r = 0; r < TABLE_ROWS.length; r += 1) {
      const lamUm = TABLE_ROWS[r][0];
      const a95Minus = TABLE_ROWS[r][1];
      const yRaw = seps.map((s, i) => foilTorque(s, "yukawa", lamUm * 1e-6) / tN[i]);
      const yUse = useSchur ? mgsProject(yRaw, q1, q2, w) : yRaw;
      let den = 0.0;
      let dot = 0.0;
      let dNorm = 0.0;
      for (let i = 0; i < n; i += 1) {
        den += w[i] * yUse[i] * yUse[i];
        dot += w[i] * dUse[i] * yUse[i];
        dNorm += w[i] * dUse[i] * dUse[i];
      }
      const aEff = -dot / Math.max(den, 1e-300);
      let errSq = 0.0;
      for (let i = 0; i < n; i += 1) {
        const diff = dUse[i] + aEff * yUse[i];
        errSq += w[i] * diff * diff;
      }
      const resid = Math.sqrt(errSq / Math.max(dNorm, 1e-300));
      if (!best || resid < best.resid) {
        best = { lamUm, a95Minus, aEff, resid, cosTheta: Math.sqrt(Math.max(0.0, 1.0 - resid * resid)) };
      }
    }
    return { fisherRet: perpSq / Math.max(rawSq, 1e-300), normRet: Math.sqrt(perpSq / Math.max(rawSq, 1e-300)), perpSq, best };
  }

  const MSG = {
    en: {
      excluded: "Schur-complement exclusion verified: after projecting out floating calibration scale γ and separation offset s₀ via Modified Gram–Schmidt (P_⊥), the orthogonal smeared residual still aligns with Yukawa y_λ (cos θ_⊥ > 0.999) and violates α_95,−!",
      allowed: "Inside 95% allowed region: at this smaller smearing width σ, even the Schur-projected short-range deficit stays milder than Lee et al. (2020) Table 11.4 α_95,−; pushing s_min below 50 µm boosts Schur Fisher leverage sharply.",
      ko: "Nuisance-washout fallacy active: falsely assumes floating (γ, s₀) absorbs 100% of the Gaussian-smeared deficit without projecting onto P_⊥, hiding an excluded smearing width behind a rank-deficient algebra mistake!",
    },
    es: {
      excluded: "Exclusión por complemento de Schur verificada: tras proyectar la escala flotante γ y el desplazamiento s₀ mediante Gram–Schmidt modificado (P_⊥), el residuo ortogonal se alinea con Yukawa y_λ (cos θ_⊥ > 0.999) y viola α_95,−.",
      allowed: "Dentro de la región permitida al 95 %: para este ancho menor σ, incluso el déficit proyectado por Schur es más suave que α_95,− de la Tabla 11.4; reducir s_min bajo 50 µm multiplica la información de Fisher.",
      ko: "Falacia de borrado parásito activa: supone falsamente que (γ, s₀) absorben el 100 % del déficit gaussiano sin calcular P_⊥, ocultando un ancho excluido tras un error algebraico.",
    },
  };

  function render() {
    const sigmaUm = Number(sigmaInput ? sigmaInput.value : 33.0);
    const sMinUm = Number(sminInput ? sminInput.value : 52);
    const isEs = lang() === "es";

    const base52 = computeGrid(52e-6, sigmaUm * 1e-6, weightMode, projMode === "schur");
    const curS = computeGrid(sMinUm * 1e-6, sigmaUm * 1e-6, weightMode, true);
    const baseSchur52 = computeGrid(52e-6, sigmaUm * 1e-6, weightMode, true);
    const gain = curS.perpSq / Math.max(baseSchur52.perpSq, 1e-300);

    const fisherPct = knockout ? 0.0 : base52.fisherRet * 100.0;
    const normFrac = knockout ? 0.0 : base52.normRet;
    const best = base52.best;
    const aEff = knockout ? 0.0 : best.aEff;
    const cosTh = knockout ? 0.0 : best.cosTheta;
    const excluded = !knockout && aEff < best.a95Minus;
    const midSupportUm = dOptimalMidUm(sMinUm * 1e-6, sigmaUm * 1e-6);

    if (reads.sigma) reads.sigma.textContent = `σ = ${sigmaUm.toFixed(1)} µm (λ_mimic = ${best.lamUm.toFixed(1)} µm)`;
    if (reads.smin) {
      reads.smin.textContent = isEs
        ? `s_min = ${sMinUm} µm (soporte 3-pt: ${sMinUm}, ${midSupportUm}, 3000 µm)`
        : `s_min = ${sMinUm} µm (3-pt support: ${sMinUm}, ${midSupportUm}, 3000 µm)`;
    }
    if (reads.ret) {
      reads.ret.textContent = knockout
        ? (isEs ? "0.0% Fisher (DEFECTO DE BORRADO)" : "0.0% Fisher (WASHOUT DEFECT)")
        : `${fisherPct.toFixed(1)}% Fisher (||P_⊥d||/||d|| = ${normFrac.toFixed(3)})`;
    }
    if (reads.align) {
      const cmp = aEff < best.a95Minus ? "<" : "≥";
      reads.align.textContent = `cos θ_⊥ = ${cosTh.toFixed(4)} · α_eff = ${aEff.toFixed(2)} ${cmp} ${best.a95Minus}`;
    }
    if (reads.gain) {
      reads.gain.textContent = `${gain.toFixed(2)}× (max_s d(s) = 3.000 D-opt)`;
    }

    if (barRet) barRet.setAttribute("width", Math.max(8, (fisherPct / 100.0) * 230).toFixed(1));
    if (barAlign) barAlign.setAttribute("width", Math.max(8, cosTh * 230).toFixed(1));
    if (barGain) barGain.setAttribute("width", Math.max(20, Math.min(1.0, Math.log10(Math.max(1.0, gain)) / 1.25 + 0.1) * 230).toFixed(1));

    if (statusEl) {
      const L = MSG[lang()];
      if (knockout) {
        statusEl.textContent = L.ko;
        statusEl.setAttribute("data-state", "defect");
      } else if (excluded) {
        statusEl.textContent = L.excluded;
        statusEl.setAttribute("data-state", "pass");
      } else {
        statusEl.textContent = L.allowed;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [sigmaInput, sminInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  weightBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      weightMode = btn.getAttribute("data-sr-weight") || "equal";
      weightBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  projBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      projMode = btn.getAttribute("data-sr-proj") || "schur";
      projBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initMultipartiteWitness(root) {
  const holdInput = root.querySelector('[data-cs-input="holdt"]');
  const tempInput = root.querySelector('[data-cs-input="temp"]');
  const chanBtns = root.querySelectorAll("button[data-mw-chan]");
  const compBtns = root.querySelectorAll("button[data-mw-comp]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const barMermin = root.querySelector('[data-cs-bar="mermin"]');
  const barComp = root.querySelector('[data-cs-bar="comp"]');
  const barClock = root.querySelector('[data-cs-bar="clock"]');
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let chanMode = "quantum";
  let compMode = "diamond";
  let knockout = false;

  const G = 6.67430e-11;
  const MASS_KG = 1.0e-14;
  const D_M = 75e-6;
  const DX_M = 250e-6;
  const SIGMA_95_M = 33.08e-6;
  const OMEGA_PAIR = ((2.0 * G * MASS_KG * MASS_KG) / HBAR) * ((1.0 / D_M) - (1.0 / Math.hypot(D_M, DX_M)));
  const A_GAS_1K = 0.0290064;
  const B_EM_1K = 2.32101e-5;
  const B_SC_1K = 2.14194e-8;
  const BISEP_BOUND = 2.0 * Math.SQRT2;

  const MSG = {
    en: {
      gte: "Genuine tripartite entanglement (GTE) verified: ⟨M₃(t)⟩ clears BOTH the local-hidden-variable ceiling (2.0) AND the Seevinck–Svetlichny biseparable ceiling (2√2 ≈ 2.828) without extra local rotation gates because cryogenic Z-pointer localization leaves Z_j undamped!",
      sub: "Below biseparable GTE ceiling (2√2 ≈ 2.828): adjust hold time toward t_π = 2.61 s or stay near the 2.04 K cryogenic valley so ⟨M₃(t)⟩ = η³ + (3/2)η(1 − cos Δφ) crosses 2.828.",
      hybrid: "3-body Diósi–Penrose hybrid channel at σ_95 = 33.08 µm: two-neighbour collective damping lowers the 1|23 critical width to σ_c^(1|23) = 34.93 µm > 33.08 µm, locking N_1|23^hyb = 0 identically and capping ⟨M₃⟩_hyb < 1.0!",
      ko: "Biseparable-conflation defect active: falsely claims genuine 3-body quantum gravity entanglement whenever ⟨M₃⟩ > 2.0, ignoring that a single 2-body Bell pair tensored with a separable third mass reaches ⟨M₃⟩ = 2√2 = 2.828!",
    },
    es: {
      gte: "Entrelazamiento genuino tripartito (GTE) verificado: ⟨M₃(t)⟩ supera TANTO el techo de variables ocultas locales (2.0) COMO el techo biseparable de Seevinck–Svetlichny (2√2 ≈ 2.828) porque la localización criogénica en Z deja a Z_j sin amortiguar.",
      sub: "Bajo el techo GTE biseparable (2√2 ≈ 2.828): acerca el tiempo de espera a t_π = 2.61 s o mantén el baño cerca del valle criogénico de 2.04 K para que ⟨M₃(t)⟩ = η³ + (3/2)η(1 − cos Δφ) supere 2.828.",
      hybrid: "Canal híbrido Diósi–Penrose de 3 cuerpos en σ_95 = 33.08 µm: el amortiguamiento colectivo de dos vecinos reduce el umbral crítico 1|23 a σ_c^(1|23) = 34.93 µm > 33.08 µm, fijando N_1|23^hyb = 0 y ⟨M₃⟩_hyb < 1.0.",
      ko: "Defecto de confusión biseparable activo: declara falsamente entrelazamiento genuino de 3 cuerpos apenas ⟨M₃⟩ > 2.0, ignorando que un solo par de Bell de 2 cuerpos alcanza ⟨M₃⟩ = 2√2 = 2.828.",
    },
  };

  function render() {
    const tHold = Number(holdInput ? holdInput.value : 2.61);
    const tempK = Number(tempInput ? tempInput.value : 2.0);
    const isEs = lang() === "es";

    // Density adjust for surface area R^2 when switching diamond (3500 kg/m^3) vs Yb (6900 kg/m^3) at fixed mass M
    const rhoScale = compMode === "yb173" ? Math.pow(3500.0 / 6900.0, 2.0 / 3.0) : 1.0;
    const gammaGas = A_GAS_1K * rhoScale * Math.pow(tempK, -0.5);
    const gammaPhot = (B_EM_1K * Math.pow(tempK, 6) + B_SC_1K * Math.pow(tempK, 9));
    const etaEnv = Math.exp(-(gammaGas + gammaPhot) * tHold);

    let dPhi = OMEGA_PAIR * tHold;
    let m3Val = 0.0;
    if (chanMode === "quantum") {
      m3Val = Math.pow(etaEnv, 3) + 1.5 * etaEnv * (1.0 - Math.cos(dPhi));
    } else {
      const a = smearedF(0.0, SIGMA_95_M) - smearedF(DX_M, SIGMA_95_M);
      const b = smearedF(D_M, SIGMA_95_M) - smearedF(Math.hypot(D_M, DX_M), SIGMA_95_M);
      const tau = (G * MASS_KG * MASS_KG * tHold) / (2.0 * HBAR);
      const phiHyb = 2.0 * b * tau;
      dPhi = phiHyb;
      const xxx = 0.25 * Math.pow(etaEnv, 3) * (
        Math.exp(-6.0 * (a + 2.0 * b) * tau) + 3.0 * Math.exp(-2.0 * (3.0 * a - 2.0 * b) * tau)
      );
      const xzzSum = 3.0 * etaEnv * Math.exp(-2.0 * a * tau) * Math.pow(Math.sin(phiHyb), 2);
      m3Val = xxx + xzzSum;
    }

    const ahAmpRatio = compMode === "yb173" ? Math.pow(173.04 / 12.0, 2) * Math.pow(3500.0 / 6900.0, 1.0 / 3.0) : 1.0;
    // Active optical Sr-like clock proper-time visibility benchmark (scaled coherent array parameter)
    const vClock = Math.abs(Math.cos(0.245 * tHold));

    if (reads.holdt) reads.holdt.textContent = `t = ${tHold.toFixed(2)} s (Δφ = ${dPhi.toFixed(2)} rad)`;
    if (reads.temp) reads.temp.textContent = `T = ${tempK.toFixed(1)} K (η = ${etaEnv.toFixed(3)})`;
    if (reads.mermin) {
      if (knockout) {
        reads.mermin.textContent = isEs ? `⟨M₃⟩ = ${m3Val.toFixed(3)} vs 2.0 (DEFECTO)` : `⟨M₃⟩ = ${m3Val.toFixed(3)} vs 2.0 (DEFECT)`;
      } else if (m3Val > BISEP_BOUND) {
        reads.mermin.textContent = `⟨M₃⟩ = ${m3Val.toFixed(3)} > 2√2 (GTE PASS)`;
      } else {
        reads.mermin.textContent = `⟨M₃⟩ = ${m3Val.toFixed(3)} ≤ 2.828`;
      }
    }
    if (reads.comp) {
      reads.comp.textContent = compMode === "yb173"
        ? `WEP 1.00× · √ϑ_AH ${ahAmpRatio.toFixed(1)}× (¹⁷³Yb)`
        : (isEs ? "WEP 1.00× · √ϑ_AH 1.00× (ref ¹²C)" : "WEP 1.00× · √ϑ_AH 1.00× (¹²C ref)");
    }
    if (reads.clock) {
      reads.clock.textContent = `V_clock = ${vClock.toFixed(3)} · 1|23 σ_c = 34.93 µm`;
    }

    if (barMermin) barMermin.setAttribute("width", Math.max(8, (Math.max(0, m3Val) / 4.0) * 230).toFixed(1));
    if (barComp) barComp.setAttribute("width", (compMode === "yb173" ? 226.0 : 28.0).toFixed(1));
    if (barClock) barClock.setAttribute("width", Math.max(8, vClock * 230).toFixed(1));

    if (statusEl) {
      const L = MSG[lang()];
      if (knockout) {
        statusEl.textContent = L.ko;
        statusEl.setAttribute("data-state", "defect");
      } else if (chanMode === "hybrid") {
        statusEl.textContent = L.hybrid;
        statusEl.setAttribute("data-state", "pass");
      } else if (m3Val > BISEP_BOUND) {
        statusEl.textContent = L.gte;
        statusEl.setAttribute("data-state", "pass");
      } else {
        statusEl.textContent = L.sub;
        statusEl.setAttribute("data-state", "defect");
      }
    }
  }

  [holdInput, tempInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  chanBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      chanMode = btn.getAttribute("data-mw-chan") || "quantum";
      chanBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  compBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      compMode = btn.getAttribute("data-mw-comp") || "diamond";
      compBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      render();
    });
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

const SVG_NS = "http://www.w3.org/2000/svg";
const EULER_GAMMA = 0.5772156649015329;

function svgEl(tag, attrs = {}, text = null) {
  const el = document.createElementNS(SVG_NS, tag);
  Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, String(v)));
  if (text !== null) el.textContent = text;
  return el;
}

function closedFormCombined(r, sigma, lb, knockout = false) {
  let first = 1.0;
  let second = 0.0;
  if (sigma <= 1e-9) {
    first = 1.0;
    second = lb > 1e-9 ? Math.exp(-r / lb) : 0.0;
  } else if (lb <= 1e-9) {
    first = erfApprox(r / (2.0 * sigma));
    second = 0.0;
  } else {
    first = erfApprox(r / (2.0 * sigma));
    const a = sigma / lb;
    const b = r / (2.0 * sigma);
    const d1 = a - b;
    const d2 = a + b;
    const termB = Math.exp(-b * b) * erfcScaled(d2);
    const termA = d1 >= 0.0
      ? Math.exp(-b * b) * erfcScaled(d1)
      : 2.0 * Math.exp(a * a - r / lb) - Math.exp(-b * b) * erfcScaled(-d1);
    second = 0.5 * (termA - termB);
  }
  return knockout ? (first + second) : (first - second);
}

function besselI0(x) {
  const ax = Math.abs(x);
  if (ax < 3.75) {
    const y = (x / 3.75) * (x / 3.75);
    return 1.0 + y * (3.5156229 + y * (3.0899424 + y * (1.2067492 + y * (0.2659732 + y * (0.0360768 + y * 0.0045813)))));
  }
  const y = 3.75 / ax;
  return (Math.exp(ax) / Math.sqrt(ax)) * (
    0.39894228 + y * (0.01328592 + y * (0.00225319 + y * (-0.00157565 + y * (
      0.00916281 + y * (-0.02057706 + y * (0.02635537 + y * (-0.01647633 + y * 0.00392377)))
    ))))
  );
}

function besselK0(x) {
  if (x <= 1e-12) return 0.0;
  if (x <= 2.0) {
    const y = (x * x) / 4.0;
    return -Math.log(x / 2.0) * besselI0(x) - 0.57721566 + y * (
      0.42278420 + y * (0.23069756 + y * (0.03488590 + y * (0.00262698 + y * (0.00010750 + y * 0.00000740))))
    );
  }
  const y = 2.0 / x;
  return (Math.exp(-x) / Math.sqrt(x)) * (
    1.25331414 + y * (-0.07832358 + y * (0.02189568 + y * (-0.01062446 + y * (
      0.00587872 + y * (-0.00251540 + y * 0.00053208)
    ))))
  );
}

function helfrichGreenReg(rNm, lbNm) {
  return Math.log(rNm / (2.0 * lbNm)) + EULER_GAMMA + besselK0(rNm / lbNm);
}

function initFourGateSieve(root) {
  const sigmaInput = root.querySelector('[data-cs-input="sigma"]');
  const lbInput = root.querySelector('[data-cs-input="lb"]');
  const valSigma = root.querySelector('[data-cs-val="sigma"]');
  const valLb = root.querySelector('[data-cs-val="lb"]');
  const scaleBtn = root.querySelector("[data-fgs-scale]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const leftG = root.querySelector("[data-fgs-left]");
  const rightG = root.querySelector("[data-fgs-right]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  const cells = {};
  root.querySelectorAll("[data-fgs-cell]").forEach((el) => { cells[el.getAttribute("data-fgs-cell")] = el; });

  let scale = "brane";
  let knockout = false;

  const SIGNED_CONTOUR = [
    [0.0, 27.22], [10.0, 25.47], [18.0, 23.34], [24.0, 20.01],
    [28.0, 16.22], [32.0, 7.83], [33.01, 0.0],
  ];
  const UNSIGNED_CONTOUR = [
    [0.0, 38.47], [18.0, 36.24], [32.0, 28.69], [40.4, 0.0],
  ];

  const G_NEWTON = 6.67430e-11;
  const MASS_KG = 1.0e-14;
  const D_M = 75.0e-6;
  const DX_M = 250.0e-6;
  const DIAG_M = Math.hypot(D_M, DX_M);
  const OMEGA_N = ((2.0 * G_NEWTON * MASS_KG * MASS_KG) / HBAR) * ((1.0 / D_M) - (1.0 / DIAG_M));
  const T_PI = Math.PI / OMEGA_N;
  const GAMMA_2K = 0.021965;
  const ETA_2K = Math.exp(-GAMMA_2K * T_PI);
  const BISEP_BOUND = 2.0 * Math.SQRT2;
  const DP_SIGMA_M = 33.08e-6;

  // Precompute classical 3-body DP Mermin benchmark at sigma_95 = 33.08 um (0.3227)
  const dpA = smearedF(0.0, DP_SIGMA_M) - smearedF(DX_M, DP_SIGMA_M);
  const dpB = smearedF(D_M, DP_SIGMA_M) - smearedF(DIAG_M, DP_SIGMA_M);
  const dpTau = (G_NEWTON * MASS_KG * MASS_KG * T_PI) / (2.0 * HBAR);
  const M3_DP_REF = 0.25 * Math.pow(ETA_2K, 3) * (
    Math.exp(-6.0 * (dpA + 2.0 * dpB) * dpTau) + 3.0 * Math.exp(-2.0 * (3.0 * dpA - 2.0 * dpB) * dpTau)
  ) + 3.0 * ETA_2K * Math.exp(-2.0 * dpA * dpTau) * Math.pow(Math.sin(2.0 * dpB * dpTau), 2);

  function contourLimit(pts, sig) {
    if (sig < 0.0) return pts[0][1];
    const last = pts[pts.length - 1];
    if (sig > last[0]) return -1.0;
    for (let i = 0; i < pts.length - 1; i += 1) {
      const [x0, y0] = pts[i];
      const [x1, y1] = pts[i + 1];
      if (sig >= x0 && sig <= x1) {
        const t = (sig - x0) / Math.max(x1 - x0, 1e-9);
        return y0 + t * (y1 - y0);
      }
    }
    return 0.0;
  }

  function renderLeftQuadrant(sigma, lb, insideSigned, insideUnsigned, isEs) {
    if (!leftG) return;
    leftG.replaceChildren();
    const x0 = 38;
    const y0 = 266;
    const w = 212;
    const h = 216;
    const maxS = 44.0;
    const maxL = 44.0;
    const sx = (s) => x0 + (s / maxS) * w;
    const sy = (l) => y0 - (l / maxL) * h;

    leftG.appendChild(svgEl("text", {
      x: x0 - 4,
      y: 30,
      fill: "var(--tp-ink)",
      "font-size": "11.2",
      "font-weight": "700",
    }, isEs ? "1 · Cuadrante 95 % (σ, ℓ_b)" : "1 · 95% Quadrant (σ, ℓ_b)"));

    leftG.appendChild(svgEl("rect", {
      x: x0,
      y: y0 - h,
      width: w,
      height: h,
      rx: 6,
      fill: "var(--tp-minium-soft)",
      stroke: "var(--tp-rule)",
    }));

    const uPoly = [[x0, y0], ...UNSIGNED_CONTOUR.map(([s, l]) => [sx(s), sy(l)]), [sx(40.4), y0]]
      .map(([px, py]) => `${px.toFixed(1)},${py.toFixed(1)}`).join(" ");
    leftG.appendChild(svgEl("polygon", { points: uPoly, fill: "var(--tp-vellum)", opacity: "0.92" }));

    const sPoly = [[x0, y0], ...SIGNED_CONTOUR.map(([s, l]) => [sx(s), sy(l)]), [sx(33.01), y0]]
      .map(([px, py]) => `${px.toFixed(1)},${py.toFixed(1)}`).join(" ");
    leftG.appendChild(svgEl("polygon", { points: sPoly, fill: "var(--tp-verdigris)", opacity: "0.18" }));

    const uLine = UNSIGNED_CONTOUR.map(([s, l]) => `${sx(s).toFixed(1)},${sy(l).toFixed(1)}`).join(" ");
    leftG.appendChild(svgEl("polyline", {
      points: uLine,
      fill: "none",
      stroke: "var(--tp-sienna)",
      "stroke-width": "2.2",
      "stroke-dasharray": "5 3",
    }));

    const sLine = SIGNED_CONTOUR.map(([s, l]) => `${sx(s).toFixed(1)},${sy(l).toFixed(1)}`).join(" ");
    leftG.appendChild(svgEl("polyline", {
      points: sLine,
      fill: "none",
      stroke: "var(--tp-minium)",
      "stroke-width": "2.8",
    }));

    leftG.appendChild(svgEl("line", { x1: x0, y1: y0, x2: x0 + w, y2: y0, stroke: "var(--tp-ink)", "stroke-width": "1.5" }));
    leftG.appendChild(svgEl("line", { x1: x0, y1: y0 - h, x2: x0, y2: y0, stroke: "var(--tp-ink)", "stroke-width": "1.5" }));

    [0, 18, 33, 40].forEach((tk) => {
      const tx = sx(tk);
      leftG.appendChild(svgEl("line", { x1: tx, y1: y0, x2: tx, y2: y0 + 4, stroke: "var(--tp-ink)" }));
      leftG.appendChild(svgEl("text", { x: tx - 6, y: y0 + 15, fill: "var(--tp-ink)", "font-size": "9.5" }, String(tk)));
    });
    [0, 18, 27, 38].forEach((tk) => {
      const ty = sy(tk);
      leftG.appendChild(svgEl("line", { x1: x0 - 4, y1: ty, x2: x0, y2: ty, stroke: "var(--tp-ink)" }));
      leftG.appendChild(svgEl("text", { x: 14, y: ty + 3.5, fill: "var(--tp-ink)", "font-size": "9.5" }, String(tk)));
    });
    leftG.appendChild(svgEl("text", { x: x0 + 74, y: 298, fill: "var(--tp-ink)", "font-size": "10.2", "font-weight": "700" }, "σ (µm)"));
    leftG.appendChild(svgEl("text", { x: x0 + 6, y: y0 - h + 14, fill: "var(--tp-minium)", "font-size": "9.4", "font-weight": "700" }, isEs ? "Sólida: con signo 27.2 µm" : "Solid: signed 27.2 µm"));
    leftG.appendChild(svgEl("text", { x: x0 + 6, y: y0 - h + 26, fill: "var(--tp-sienna)", "font-size": "9.2" }, isEs ? "Guiones: sin signo 38.5 µm" : "Dashed: unsigned 38.5 µm"));

    const cx = sx(Math.min(maxS, sigma));
    const cy = sy(Math.min(maxL, lb));
    const dotCol = knockout
      ? "var(--tp-minium)"
      : (insideSigned ? "var(--tp-verdigris)" : (insideUnsigned ? "var(--tp-sienna)" : "var(--tp-minium)"));
    leftG.appendChild(svgEl("line", { x1: x0, y1: cy, x2: cx, y2: cy, stroke: dotCol, "stroke-width": "1.2", "stroke-dasharray": "3 2" }));
    leftG.appendChild(svgEl("line", { x1: cx, y1: cy, x2: cx, y2: y0, stroke: dotCol, "stroke-width": "1.2", "stroke-dasharray": "3 2" }));
    leftG.appendChild(svgEl("circle", { cx: cx.toFixed(1), cy: cy.toFixed(1), r: "9.5", fill: "none", stroke: "var(--tp-prussian)", "stroke-width": "1.8" }));
    leftG.appendChild(svgEl("circle", { cx: cx.toFixed(1), cy: cy.toFixed(1), r: "5.8", fill: dotCol, stroke: "var(--tp-vellum)", "stroke-width": "1.6" }));
  }

  function renderRightPanel(sigma, lb, isEs) {
    if (!rightG) return;
    rightG.replaceChildren();
    const x0 = 294;
    const yTop = 50;
    const w = 248;
    const h = 216;
    const yBot = yTop + h;

    rightG.appendChild(svgEl("rect", {
      x: x0,
      y: yTop,
      width: w,
      height: h,
      rx: 6,
      fill: "var(--tp-vellum)",
      stroke: "var(--tp-rule)",
    }));

    if (scale === "brane") {
      rightG.appendChild(svgEl("text", {
        x: x0,
        y: 30,
        fill: "var(--tp-ink)",
        "font-size": "11.2",
        "font-weight": "700",
      }, isEs ? "2 · ΔV(r)/V_N (%) · Brana 2.0 K (d = 3)" : "2 · ΔV(r)/V_N (%) · 2.0 K Brane (d = 3)"));

      const rMin = 35.0;
      const rMax = 120.0;
      const vMin = -35.0;
      const vMax = 45.0;
      const rx = (r) => x0 + ((r - rMin) / (rMax - rMin)) * w;
      const ry = (pct) => {
        const cl = Math.max(vMin, Math.min(vMax, pct));
        return yBot - ((cl - vMin) / (vMax - vMin)) * h;
      };
      const yZero = ry(0.0);

      rightG.appendChild(svgEl("line", { x1: x0, y1: yZero, x2: x0 + w, y2: yZero, stroke: "var(--tp-ink)", "stroke-width": "1.4" }));
      [52, 75].forEach((rm) => {
        const xm = rx(rm);
        rightG.appendChild(svgEl("line", { x1: xm, y1: yTop, x2: xm, y2: yBot, stroke: "var(--tp-rule)", "stroke-dasharray": "3 3" }));
        rightG.appendChild(svgEl("text", { x: xm - 8, y: yBot + 15, fill: "var(--tp-ink)", "font-size": "9.5" }, `${rm}`));
      });
      rightG.appendChild(svgEl("text", { x: x0 + w - 26, y: yBot + 15, fill: "var(--tp-ink)", "font-size": "9.5" }, "120"));
      rightG.appendChild(svgEl("text", { x: x0 + 82, y: 298, fill: "var(--tp-ink)", "font-size": "10.2", "font-weight": "700" }, "r (µm)"));

      const rsPts = [];
      const branePts = [];
      for (let i = 0; i <= 48; i += 1) {
        const r = rMin + (i / 48.0) * (rMax - rMin);
        const pctRs = (2.0 / 3.0) * Math.pow(30.0 / r, 2) * 100.0;
        const pctBrane = (closedFormCombined(r, sigma, lb, knockout) - 1.0) * 100.0;
        rsPts.push(`${rx(r).toFixed(1)},${ry(pctRs).toFixed(1)}`);
        branePts.push(`${rx(r).toFixed(1)},${ry(pctBrane).toFixed(1)}`);
      }
      rightG.appendChild(svgEl("polyline", {
        points: rsPts.join(" "),
        fill: "none",
        stroke: "var(--tp-prussian)",
        "stroke-width": "2.5",
      }));
      rightG.appendChild(svgEl("polyline", {
        points: branePts.join(" "),
        fill: "none",
        stroke: knockout ? "var(--tp-sienna)" : "var(--tp-minium)",
        "stroke-width": "2.8",
        ...(knockout ? { "stroke-dasharray": "5 2" } : {}),
      }));

      const v52Rs = (2.0 / 3.0) * Math.pow(30.0 / 52.0, 2) * 100.0;
      const v52Br = (closedFormCombined(52.0, sigma, lb, knockout) - 1.0) * 100.0;
      rightG.appendChild(svgEl("circle", { cx: rx(52).toFixed(1), cy: ry(v52Rs).toFixed(1), r: "4.4", fill: "var(--tp-prussian)" }));
      rightG.appendChild(svgEl("circle", { cx: rx(52).toFixed(1), cy: ry(v52Br).toFixed(1), r: "4.8", fill: knockout ? "var(--tp-sienna)" : "var(--tp-minium)" }));

      rightG.appendChild(svgEl("text", {
        x: x0 + 36,
        y: yTop + 15,
        fill: "var(--tp-prussian)",
        "font-family": "monospace",
        "font-size": "9.0",
      }, `RS-II +(2/3)(30/r)²: +${v52Rs.toFixed(2)}% @52µm`));
      rightG.appendChild(svgEl("text", {
        x: x0 + 8,
        y: yBot - 8,
        fill: knockout ? "var(--tp-sienna)" : "var(--tp-minium)",
        "font-family": "monospace",
        "font-size": "9.4",
      }, `${knockout ? "DEFECT (+second)" : "Brane (−second)"}: ${v52Br >= 0 ? "+" : ""}${v52Br.toFixed(2)}% @52µm`));
    } else {
      rightG.appendChild(svgEl("text", {
        x: x0,
        y: 30,
        fill: "var(--tp-ink)",
        "font-size": "11.0",
        "font-weight": "700",
      }, isEs ? "2 · Bicapa 310.15 K (d = 2, ℓ_b = 65.44 nm)" : "2 · 310.15 K Bilayer (d = 2, ℓ_b = 65.44 nm)"));

      const lbNm = 65.44;
      const rMin = 2.0;
      const rMax = 150.0;
      const gMin = -3.4;
      const gMax = 0.8;
      const rx = (r) => x0 + ((r - rMin) / (rMax - rMin)) * w;
      const ry = (g) => {
        const cl = Math.max(gMin, Math.min(gMax, g));
        return yBot - ((cl - gMin) / (gMax - gMin)) * h;
      };
      const yZero = ry(0.0);
      rightG.appendChild(svgEl("line", { x1: x0, y1: yZero, x2: x0 + w, y2: yZero, stroke: "var(--tp-ink)", "stroke-width": "1.3" }));

      const barePts = [];
      const regPts = [];
      for (let i = 0; i <= 50; i += 1) {
        const r = rMin + (i / 50.0) * (rMax - rMin);
        const gBare = Math.log(r / (2.0 * lbNm)) + EULER_GAMMA;
        const gReg = helfrichGreenReg(r, lbNm);
        barePts.push(`${rx(r).toFixed(1)},${ry(gBare).toFixed(1)}`);
        regPts.push(`${rx(r).toFixed(1)},${ry(gReg).toFixed(1)}`);
      }
      rightG.appendChild(svgEl("polyline", {
        points: barePts.join(" "),
        fill: "none",
        stroke: "var(--tp-sienna)",
        "stroke-width": "2.0",
        "stroke-dasharray": "4 3",
      }));
      rightG.appendChild(svgEl("polyline", {
        points: regPts.join(" "),
        fill: "none",
        stroke: "var(--tp-verdigris)",
        "stroke-width": "2.8",
      }));

      const g75 = helfrichGreenReg(7.5, lbNm);
      rightG.appendChild(svgEl("circle", { cx: rx(7.5).toFixed(1), cy: ry(g75).toFixed(1), r: "5.2", fill: "var(--tp-verdigris)", stroke: "var(--tp-prussian)", "stroke-width": "1.5" }));
      rightG.appendChild(svgEl("text", { x: x0 + 68, y: 298, fill: "var(--tp-ink)", "font-size": "10.2", "font-weight": "700" }, "r (nm · Helfrich d = 2)"));
      rightG.appendChild(svgEl("text", {
        x: x0 + 8,
        y: yTop + 16,
        fill: "var(--tp-verdigris)",
        "font-family": "monospace",
        "font-size": "9.2",
      }, "ln(r/2ℓ_b)+γ_E+K₀(r/ℓ_b) · F = 1.31 pN"));
      rightG.appendChild(svgEl("text", {
        x: x0 + 8,
        y: yBot - 20,
        fill: "var(--tp-prussian)",
        "font-family": "monospace",
        "font-size": "9.1",
      }, "U_GBP(7.5 nm) = −0.0741 k_B T"));
      rightG.appendChild(svgEl("text", {
        x: x0 + 8,
        y: yBot - 7,
        fill: "var(--tp-ink)",
        "font-family": "monospace",
        "font-size": "9.1",
      }, "F_EH / F_lipid = 3.68e54"));
    }
  }

  function render() {
    const sigma = Number(sigmaInput ? sigmaInput.value : 18.0);
    const lb = Number(lbInput ? lbInput.value : 18.0);
    const isEs = lang() === "es";

    if (valSigma) valSigma.textContent = `${sigma.toFixed(1)} µm`;
    if (valLb) valLb.textContent = `${lb.toFixed(1)} µm`;

    if (scaleBtn) {
      scaleBtn.setAttribute("aria-pressed", String(scale === "bilayer"));
      scaleBtn.textContent = scale === "brane"
        ? (isEs
          ? "Escala activa: Brana Espaciotemporal 2.0 K (d = 3) → Cambiar a Bicapa 310.15 K"
          : "Active: 2.0 K Spacetime Brane (d = 3) → Switch to 310.15 K Lipid Bilayer")
        : (isEs
          ? "Escala activa: Bicapa Lipídica 310.15 K (d = 2, ℓ_b = 65.44 nm, F = 1.31 pN)"
          : "Active: 310.15 K Lipid Bilayer (d = 2, l_b = 65.44 nm, F = 1.31 pN)");
    }

    const insideSigned = sigma <= 33.01 && lb <= contourLimit(SIGNED_CONTOUR, sigma);
    const insideUnsigned = sigma <= 40.4 && lb <= contourLimit(UNSIGNED_CONTOUR, sigma);

    const dUm = 75.0;
    const dxUm = 250.0;
    const diagUm = Math.hypot(dUm, dxUm);
    const dPhiRatio = (
      (closedFormCombined(dUm, sigma, lb, knockout) / dUm)
      - (closedFormCombined(diagUm, sigma, lb, knockout) / diagUm)
    ) / ((1.0 / dUm) - (1.0 / diagUm));
    const phaseShiftPct = (dPhiRatio - 1.0) * 100.0;
    const m3Live = Math.pow(ETA_2K, 3) + 3.0 * ETA_2K * Math.pow(Math.sin(0.5 * Math.PI * dPhiRatio), 2);
    const gtePass = m3Live > BISEP_BOUND;

    renderLeftQuadrant(sigma, lb, insideSigned, insideUnsigned, isEs);
    renderRightPanel(sigma, lb, isEs);

    if (reads.mermin) {
      reads.mermin.textContent = knockout
        ? `PLANTED DEFECT ACTIVE · ⟨M₃⟩ = ${m3Live.toFixed(4)}`
        : `⟨M₃⟩ = ${m3Live.toFixed(4)} ${gtePass ? ">" : "≤"} ${BISEP_BOUND.toFixed(4)} (DP ${M3_DP_REF.toFixed(4)})`;
    }
    if (reads.edge) {
      if (knockout) {
        reads.edge.textContent = "PLANTED DEFECT ACTIVE (−second → +second)";
      } else if (scale === "bilayer") {
        reads.edge.textContent = "l_b = 65.44 nm · U_GBP = −0.0741 k_B T · F_EH/F_lip = 3.68e54";
      } else {
        const edgeTag = insideSigned
          ? (isEs ? "PERMITIDO" : "ALLOWED")
          : (insideUnsigned ? (isEs ? "TRAMPA SIN SIGNO" : "UNSIGNED TRAP") : (isEs ? "EXCLUIDO" : "EXCLUDED"));
        reads.edge.textContent = `${edgeTag} · Δφ/Δφ_N = ${phaseShiftPct >= 0 ? "+" : ""}${phaseShiftPct.toFixed(2)}% (D = 75 µm)`;
      }
    }

    const passTxt = isEs ? "PASA" : "PASS";
    const failTxt = isEs ? "FALLA" : "FAIL";
    const condTxt = "COND";
    const gateState = {
      scalar_sheet: [insideSigned ? passTxt : failTxt, failTxt, gtePass ? passTxt : failTxt, failTxt],
      stelle_box2: [lb <= 27.22 ? passTxt : failTxt, failTxt, failTxt, passTxt],
      classical_dp: [sigma <= 33.01 ? passTxt : failTxt, condTxt, failTxt, failTxt],
      horava_nabla4: [insideSigned ? passTxt : failTxt, condTxt, gtePass ? passTxt : failTxt, passTxt],
      warped_rs2: [passTxt, passTxt, passTxt, passTxt],
      canonical_qg: [passTxt, passTxt, passTxt, passTxt],
    };
    Object.entries(gateState).forEach(([modelKey, labels]) => {
      labels.forEach((lbl, idx) => {
        const cell = cells[`${modelKey}:${idx}`];
        if (!cell) return;
        if (knockout) {
          cell.textContent = idx === 0 ? "PLANTED DEFECT ACTIVE" : (isEs ? "DEFECTO" : "DEFECT");
        } else {
          cell.textContent = lbl;
        }
      });
    });

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? "PLANTED DEFECT ACTIVE — Defecto de signo activo: invierte el ablandamiento espacial (−second) a (+second), confundiendo la elasticidad biarmónica espacial con el refuerzo de Kaluza–Klein en RS-II."
          : "PLANTED DEFECT ACTIVE — Sign-conflation defect flips spatial bending softening (−second) to (+second), confusing spatial biharmonic elasticity with warped RS-II Kaluza–Klein gravitational enhancement!";
        statusEl.setAttribute("data-state", "defect");
      } else if (scale === "bilayer") {
        statusEl.textContent = isEs
          ? "Modo bicapa lipídica a 310.15 K (d = 2): el operador de Helfrich (−σ_ten Δ + κ Δ²) regulariza el logaritmo infrarrojo mediante K₀(r/ℓ_b) en ℓ_b = 65.44 nm (F = 1.31 pN, U_GBP = −0.0741 k_B T en 7.5 nm; razón de rigidez F_EH / F_lip = 3.68×10⁵⁴)."
          : "310.15 K Lipid Bilayer mode (d = 2): the Helfrich operator (−σ_ten Δ + κ Δ²) UV-regularizes the 2D logarithmic sheet via K₀(r/ℓ_b) at l_b = 65.44 nm (F = 1.31 pN, U_GBP = −0.0741 k_B T at 7.5 nm; stiffness ratio F_EH / F_lipid = 3.68×10⁵⁴).";
        statusEl.setAttribute("data-state", "pass");
      } else if (insideSigned) {
        statusEl.textContent = isEs
          ? `Dentro del contorno con signo al 95 %: (σ, ℓ_b) = (${sigma.toFixed(1)}, ${lb.toFixed(1)}) µm produce ablandamiento gravitatorio (${phaseShiftPct.toFixed(2)} % en D = 75 µm), preserva ⟨M₃⟩ = ${m3Live.toFixed(4)} > 2√2 y deja exactamente 2 sobrevivientes en las cuatro compuertas (RS-II Alabeada y TCE Cuántica Canónica).`
          : `Inside signed 95% contour: (σ, ℓ_b) = (${sigma.toFixed(1)}, ${lb.toFixed(1)}) µm yields genuine spatial softening (${phaseShiftPct.toFixed(2)}% phase shift at D = 75 µm), preserves ⟨M₃⟩ = ${m3Live.toFixed(4)} > 2√2, and leaves exact 2 four-gate survivors (Warped RS-II Brane & Canonical QG EFT).`;
        statusEl.setAttribute("data-state", "pass");
      } else if (insideUnsigned) {
        statusEl.textContent = isEs
          ? `Excluido por la cota con signo (pero dentro del arco ingenuo sin signo de 38.47 µm): ignorar el signo negativo de −exp(−r/ℓ_b) sobreestima ℓ_b; la Tabla 11.4 de Eöt-Wash descarta (${sigma.toFixed(1)}, ${lb.toFixed(1)}) µm en la Compuerta G1.`
          : `Excluded by signed Eöt-Wash bound (inside naive 38.47 µm unsigned arc): ignoring the negative sign of −exp(−r/ℓ_b) overestimates ℓ_b; signed Table 11.4 excludes (${sigma.toFixed(1)}, ${lb.toFixed(1)}) µm at Gate G1!`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Excluido tanto con signo como sin signo: (${sigma.toFixed(1)}, ${lb.toFixed(1)}) µm viola los límites de par submilimétrico de Eöt-Wash en r ≥ 52 µm (Compuerta G1).`
          : `Excluded under both signed and unsigned contours: (${sigma.toFixed(1)}, ${lb.toFixed(1)}) µm violates Eöt-Wash sub-millimetre torsion-balance bounds at r ≥ 52 µm (Gate G1).`;
        statusEl.setAttribute("data-state", "defect");
      }
    }
  }

  [sigmaInput, lbInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (scaleBtn) {
    scaleBtn.addEventListener("click", () => {
      scale = scale === "brane" ? "bilayer" : "brane";
      scaleBtn.setAttribute("data-fgs-scale", scale);
      render();
    });
  }
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initSevenGateCrown(root) {
  const lstarInput = root.querySelector("[data-crown-lstar]");
  const dqInput = root.querySelector("[data-crown-dq]");
  const gravSelect = root.querySelector("[data-crown-grav]");
  const valLstar = root.querySelector('[data-crown-val="lstar"]');
  const valDq = root.querySelector('[data-crown-val="dq"]');
  const curveEnt = root.querySelector('[data-crown-curve="entire"]');
  const curveSt = root.querySelector('[data-crown-curve="stelle"]');
  const curveFat = root.querySelector('[data-crown-curve="fat"]');
  const lstarLine = root.querySelector("[data-crown-lstar-line]");
  const lstarDot = root.querySelector("[data-crown-lstar-dot]");
  const m75Dot = root.querySelector("[data-crown-m75-dot]");
  const badgeBg = root.querySelector("[data-crown-badge-bg]");
  const statusEl = root.querySelector("[data-cs-status]");

  const reads = {};
  root.querySelectorAll("[data-crown-read]").forEach((el) => {
    reads[el.getAttribute("data-crown-read")] = el;
  });
  const bars = {};
  root.querySelectorAll("[data-crown-bar]").forEach((el) => {
    bars[el.getAttribute("data-crown-bar")] = el;
  });
  const cells = {};
  root.querySelectorAll("[data-crown-cell]").forEach((el) => {
    cells[el.getAttribute("data-crown-cell")] = el;
  });
  const scores = {};
  root.querySelectorAll("[data-crown-score]").forEach((el) => {
    scores[el.getAttribute("data-crown-score")] = el;
  });
  const rows = {};
  root.querySelectorAll("[data-crown-row]").forEach((el) => {
    rows[el.getAttribute("data-crown-row")] = el;
  });

  const L_SCHUR = 32.98;
  const L_VAC = 88.11;
  const L_KAPNER = 84.89;
  const X0_P = 56.0;
  const W_P = 396.0;
  const Y_BOT = 348.0;
  const H_P = 214.0;

  const G_NEWTON = 6.67430e-11;
  const MASS_KG = 1.0e-14;
  const D_M = 75.0e-6;
  const DX_M = 250.0e-6;
  const DIAG_M = Math.hypot(D_M, DX_M);
  const OMEGA_N = ((2.0 * G_NEWTON * MASS_KG * MASS_KG) / HBAR) * ((1.0 / D_M) - (1.0 / DIAG_M));
  const T_PI = Math.PI / OMEGA_N;
  const ETA_2K = Math.exp(-0.021965 * T_PI);

  const BASE_MATRIX = {
    scalarSheet: [true, false, true, false, false, false, false],
    stelleBox2: [true, false, false, true, false, true, false],
    classicalDPHybrid: [true, false, false, false, false, false, false],
    fatGraviton85um: [false, true, true, true, true, false, true],
    pureGaugeIrrationalSM: [true, true, true, true, false, true, false],
    flatCircleKK5D: [false, true, true, true, false, false, false],
    canonicalQuantumGREFT: [true, true, true, true, true, true, false],
    nonlocalChiralHorizonCrown: [true, true, true, true, true, true, true],
  };

  function cpx(rUm) {
    return X0_P + ((rUm - 5.0) / 105.0) * W_P;
  }

  function cpy(vRatio) {
    return Y_BOT - Math.max(0.0, Math.min(1.0, vRatio)) * H_P;
  }

  function fmtSigned(val, digits = 2) {
    const clean = Math.abs(val) < 1e-9 ? 0.0 : val;
    return `${clean >= 0.0 ? "+" : "−"}${Math.abs(clean).toFixed(digits)}`;
  }

  function updateSignedBar(barEl, val, maxScale) {
    if (!barEl) return;
    const xMid = 691.5;
    const halfW = 196.5;
    if (Math.abs(val) < 1e-5) {
      barEl.setAttribute("x", (xMid - 6.0).toFixed(1));
      barEl.setAttribute("width", "12.0");
      barEl.setAttribute("fill", "var(--tp-verdigris)");
      return;
    }
    const span = Math.max(5.0, Math.min(1.0, Math.abs(val) / maxScale) * halfW);
    barEl.setAttribute("x", (val >= 0.0 ? xMid : xMid - span).toFixed(1));
    barEl.setAttribute("width", span.toFixed(1));
    barEl.setAttribute("fill", "var(--tp-minium)");
  }

  function setRead(key, text, ok) {
    const el = reads[key];
    if (!el) return;
    el.textContent = text;
    el.setAttribute("fill", ok ? "var(--tp-verdigris)" : "var(--tp-minium)");
  }

  function render() {
    const lstar = Number(lstarInput ? lstarInput.value : 18);
    const dq = Number(dqInput ? dqInput.value : 0.0);
    const mode = gravSelect ? gravSelect.value : "with_grav";
    const isEs = lang() === "es";

    if (valLstar) valLstar.textContent = `${lstar.toFixed(0)} µm`;
    if (valDq) valDq.textContent = fmtSigned(dq, 2);

    // 1. Update Left Panel radial potential curves across r = 5..110 um
    const entPts = [];
    const stPts = [];
    const fatPts = [];
    for (let i = 0; i <= 70; i += 1) {
      const rUm = 5.0 + (i / 70.0) * 105.0;
      const rx = cpx(rUm).toFixed(1);
      entPts.push(`${rx},${cpy(erfApprox(rUm / (2.0 * lstar))).toFixed(1)}`);
      stPts.push(`${rx},${cpy(1.0 - Math.exp(-rUm / lstar)).toFixed(1)}`);
      fatPts.push(`${rx},${cpy(erfApprox(rUm / (2.0 * L_VAC))).toFixed(1)}`);
    }
    if (curveEnt) curveEnt.setAttribute("points", entPts.join(" "));
    if (curveSt) curveSt.setAttribute("points", stPts.join(" "));
    if (curveFat) curveFat.setAttribute("points", fatPts.join(" "));

    const g1Pass = lstar < L_SCHUR;
    if (curveEnt) {
      curveEnt.setAttribute("stroke", g1Pass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }
    const xls = cpx(lstar);
    const yls = cpy(erfApprox(0.5));
    if (lstarLine) {
      lstarLine.setAttribute("x1", xls.toFixed(1));
      lstarLine.setAttribute("x2", xls.toFixed(1));
      lstarLine.setAttribute("y1", yls.toFixed(1));
      lstarLine.setAttribute("stroke", g1Pass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }
    if (lstarDot) {
      lstarDot.setAttribute("cx", xls.toFixed(1));
      lstarDot.setAttribute("cy", yls.toFixed(1));
      lstarDot.setAttribute("fill", g1Pass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }
    const v52 = erfApprox(52.0 / (2.0 * lstar));
    const v75 = erfApprox(75.0 / (2.0 * lstar));
    const diagUm = Math.hypot(75.0, 250.0);
    const vDiag = erfApprox(diagUm / (2.0 * lstar));
    if (m75Dot) {
      m75Dot.setAttribute("cy", cpy(v75).toFixed(1));
    }
    if (reads.left_foot) {
      reads.left_foot.textContent = isEs
        ? `r (µm) · ℓ_* = ${lstar.toFixed(0)} µm · V(52 µm)/V_N = ${v52.toFixed(4)} (0 fantasmas)`
        : `r (µm) · ℓ_* = ${lstar.toFixed(0)} µm · V(52 µm)/V_N = ${v52.toFixed(4)} (0 ghosts)`;
    }

    const dPhiRatio = ((v75 / 75.0) - (vDiag / diagUm)) / ((1.0 / 75.0) - (1.0 / diagUm));
    const m3Live = Math.pow(ETA_2K, 3) + 3.0 * ETA_2K * Math.pow(Math.sin(0.5 * Math.PI * dPhiRatio), 2);
    const g3Pass = m3Live > 2.0;

    // 2. Chiral hypercharge & mixed gravitational anomaly equations (scaled by 6)
    let q;
    let u;
    let d;
    let l;
    let e;
    if (mode === "with_grav") {
      q = 1.0 + 2.0 * dq;
      u = -4.0 - 2.0 * dq;
      d = 2.0 - 2.0 * dq;
      l = -3.0;
      e = 6.0;
    } else {
      const tParam = 3.0 * dq;
      q = 1.0;
      l = -3.0;
      u = -1.0 - tParam;
      d = -1.0 + tParam;
      e = Math.cbrt(18.0 * (tParam * tParam + 3.0));
    }

    const resSu3 = 2.0 * q + u + d;
    const resSu2 = 3.0 * q + l;
    const resGrav = 6.0 * q + 3.0 * u + 3.0 * d + 2.0 * l + e;
    const resFermat = Math.pow(u + 4.0, 3) + Math.pow(d + 4.0, 3) - Math.pow(e, 3);
    const resHatom = (3.0 + 3.0 * q) - e;

    const okSu3 = Math.abs(resSu3) < 1e-5;
    const okSu2 = Math.abs(resSu2) < 1e-5;
    const okGrav = Math.abs(resGrav) < 1e-4;
    const okFermat = Math.abs(resFermat) < 1e-4;
    const okHatom = Math.abs(resHatom) < 1e-4;
    const g5Pass = okSu3 && okSu2 && okGrav && okFermat && okHatom;

    const passWord = isEs ? "PASA" : "PASS";
    const failWord = isEs ? "FALLA" : "FAIL";

    if (reads.tuple) {
      reads.tuple.textContent = `6Y = (q, u, d, ℓ, e) = (${fmtSigned(q)}, ${fmtSigned(u)}, ${fmtSigned(d)}, ${fmtSigned(l)}, ${fmtSigned(e)})`;
    }
    setRead("su3", `${resSu3.toFixed(3)} · ${okSu3 ? passWord : failWord}`, okSu3);
    setRead("su2", `${resSu2.toFixed(3)} · ${okSu2 ? passWord : failWord}`, okSu2);
    setRead("grav", `${resGrav.toFixed(3)} (e=${e.toFixed(2)}) · ${okGrav ? passWord : failWord}`, okGrav);
    setRead("fermat", `${resFermat.toFixed(3)} · ${okFermat ? passWord : failWord}`, okFermat);
    setRead(
      "hatom",
      `${resHatom.toFixed(3)} · ${okHatom ? (isEs ? "CUANTIZADO" : "QUANTIZED") : (isEs ? "DECUANTIZADO" : "DEQUANTIZED")}`,
      okHatom,
    );
    setRead("uv", `${lstar.toFixed(0)} µm ${g1Pass ? "<" : "≥"} ${L_SCHUR} · ${g1Pass ? passWord : failWord}`, g1Pass);

    updateSignedBar(bars.su3, resSu3, 6.0);
    updateSignedBar(bars.su2, resSu2, 6.0);
    updateSignedBar(bars.grav, resGrav, 6.0);
    updateSignedBar(bars.fermat, resFermat, 220.0);
    updateSignedBar(bars.hatom, resHatom, 6.0);

    if (bars.uv) {
      bars.uv.setAttribute("width", ((lstar / 95.0) * 393.0).toFixed(1));
      bars.uv.setAttribute("fill", g1Pass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }

    const crownAllPass = g1Pass && g3Pass && g5Pass;
    if (badgeBg) {
      badgeBg.setAttribute("stroke", crownAllPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }
    if (reads.crown_verdict) {
      reads.crown_verdict.setAttribute("fill", crownAllPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
      if (crownAllPass) {
        reads.crown_verdict.textContent = isEs
          ? "CORONA: 7/7 COMPUERTAS PASAN · ÚNICO SOBREVIVIENTE"
          : "CROWN STATUS: 7/7 GATES PASS · UNIQUE SURVIVOR";
      } else {
        const broken = [];
        if (!g1Pass) broken.push("G1");
        if (!g3Pass) broken.push("G3");
        if (!g5Pass) broken.push("G5");
        reads.crown_verdict.textContent = isEs
          ? `FUERA DE VENTANA CORONA · FALLA EN ${broken.join(", ")}`
          : `OUTSIDE CROWN WINDOW · FAILS ${broken.join(", ")}`;
      }
    }
    if (reads.crown_sub) {
      reads.crown_sub.textContent = isEs
        ? `G6 rayo nulo: ℓ_Λ = ${L_VAC} / ${L_KAPNER} µm · ⟨M₃(75µm)⟩ = ${m3Live.toFixed(3)} > 2`
        : `G6 null-ray: ℓ_Λ = ${L_VAC} / ${L_KAPNER} µm · ⟨M₃(75µm)⟩ = ${m3Live.toFixed(3)} > 2`;
    }

    // 3. Update 8x7 Elimination Table cells & row states
    const liveMatrix = {
      ...BASE_MATRIX,
      canonicalQuantumGREFT: [g1Pass, true, g3Pass, true, g5Pass, true, false],
      nonlocalChiralHorizonCrown: [g1Pass, true, g3Pass, true, g5Pass, true, true],
    };

    Object.entries(liveMatrix).forEach(([rowKey, vec]) => {
      let countPass = 0;
      vec.forEach((ok, idx) => {
        if (ok) countPass += 1;
        const cell = cells[`${rowKey}:${idx}`];
        if (cell) {
          cell.textContent = ok ? passWord : failWord;
        }
      });
      const scoreEl = scores[rowKey];
      if (scoreEl) {
        if (rowKey === "nonlocalChiralHorizonCrown") {
          scoreEl.textContent = countPass === 7
            ? (isEs ? "7/7 Corona" : "7/7 Crown")
            : `${countPass}/7`;
        } else if (rowKey === "canonicalQuantumGREFT") {
          scoreEl.textContent = countPass === 6
            ? (isEs ? "6/7 TCE" : "6/7 EFT")
            : `${countPass}/7`;
        } else {
          scoreEl.textContent = `${countPass}/7`;
        }
      }
      const rowEl = rows[rowKey];
      if (rowEl) {
        const isActive = (rowKey === "nonlocalChiralHorizonCrown" && crownAllPass)
          || (rowKey === "pureGaugeIrrationalSM" && mode === "omit_grav_sym" && !okGrav);
        rowEl.setAttribute("data-crown-highlight", isActive ? "true" : "false");
      }
    });

    if (statusEl) {
      if (crownAllPass) {
        statusEl.textContent = isEs
          ? `Ventana Corona 7/7 activa: ℓ_* = ${lstar.toFixed(0)} µm < 32.98 µm (muro con signo de Eöt-Wash) y ℓ_* ≪ ℓ_Λ = 88.11 µm (desacoplo en horizonte nulo G6), mientras [Grav]²U(1)_Y = 0 y la reducción cúbica de Fermat fijan e = 6, Q(p + e⁻) = 0 y dejan a UV Entera + Corona Quiral como único sobreviviente 7/7.`
          : `7/7 Crown window active: ℓ_* = ${lstar.toFixed(0)} µm < 32.98 µm (signed Eöt-Wash Schur wall) and ℓ_* ≪ ℓ_Λ = 88.11 µm (G6 null-horizon vacuum decoupling), while [Grav]²U(1)_Y = 0 plus the Fermat cubic reduction lock e = 6, Q(p + e⁻) = 0, leaving Entire UV + Chiral Crown as the unique 7/7 survivor.`;
        statusEl.setAttribute("data-state", "pass");
      } else if (mode === "omit_grav_sym" && !okGrav) {
        statusEl.textContent = isEs
          ? `Rama irracional pura de norma activa (omitiendo [Grav]²U(1)_Y): las anomalías puras de norma se anulan con e = (18(t²+3))^(1/3) = ${e.toFixed(4)}, pero la anomalía gravitatoria mixta deja residuo ${resGrav.toFixed(3)} ≠ 0 y decuantiza el átomo de hidrógeno (6 Q(p + e⁻) = ${resHatom.toFixed(3)}), eliminada en la Compuerta G5.`
          : `Pure-gauge irrational U(1) branch active (omitting [Grav]²U(1)_Y): pure-gauge anomalies vanish at irrational e = (18(t²+3))^(1/3) = ${e.toFixed(4)}, but the mixed gravitational anomaly leaves residual ${resGrav.toFixed(3)} ≠ 0 and dequantizes hydrogen (6 Q(p + e⁻) = ${resHatom.toFixed(3)})—eliminated at Gate G5.`;
        statusEl.setAttribute("data-state", "defect");
      } else if (!g5Pass) {
        statusEl.textContent = isEs
          ? `Perturbación quiral δ(3Y_Q) = ${fmtSigned(dq)} viola la cancelación de anomalías en la Compuerta G5: [SU(2)]²U(1)_Y = ${resSu2.toFixed(3)}, residuo cúbico de Fermat = ${resFermat.toFixed(3)} y carga de hidrógeno 6 Q(p + e⁻) = ${resHatom.toFixed(3)}.`
          : `Chiral quark shift δ(3Y_Q) = ${fmtSigned(dq)} breaks Gate G5 anomaly cancellation: [SU(2)]²U(1)_Y = ${resSu2.toFixed(3)}, Fermat cubic residual = ${resFermat.toFixed(3)}, and hydrogen charge 6 Q(p + e⁻) = ${resHatom.toFixed(3)}.`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Excluido en la Compuerta G1: ℓ_* = ${lstar.toFixed(0)} µm excede el muro de Schur con signo de Eöt-Wash (32.98 µm), suprimiendo V(52 µm)/V_N a ${v52.toFixed(4)} aunque ⟨M₃(75 µm)⟩ = ${m3Live.toFixed(4)} permanezca sobre 2.`
          : `Excluded at Gate G1: ℓ_* = ${lstar.toFixed(0)} µm exceeds the signed Eöt-Wash Schur wall (32.98 µm), suppressing V(52 µm)/V_N to ${v52.toFixed(4)} even though ⟨M₃(75 µm)⟩ = ${m3Live.toFixed(4)} remains above 2.`;
        statusEl.setAttribute("data-state", "defect");
      }
    }
  }

  [lstarInput, dqInput].forEach((el) => {
    if (el) {
      el.addEventListener("input", render);
      el.addEventListener("change", render);
    }
  });
  if (gravSelect) {
    gravSelect.addEventListener("change", render);
    gravSelect.addEventListener("input", render);
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initCycleAffinity(root) {
  const fluxInput = root.querySelector('[data-cs-input="flux"]');
  const k12Input = root.querySelector('[data-cs-input="k12"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const poBar = root.querySelector('[data-cs-bar="po"]');
  const affBar = root.querySelector('[data-cs-bar="aff"]');
  const eqCurve = root.querySelector('[data-ca-curve="eq"]');
  const drvCurve = root.querySelector('[data-ca-curve="drv"]');
  const peakDot = root.querySelector("[data-ca-peak]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => {
    reads[el.getAttribute("data-cs-read")] = el;
  });
  let knockout = false;

  const PI = [0.35, 0.25, 0.40];
  const W0 = [2.0, 1.5, 1.0];
  const E1 = 1.0;
  const E2 = 5.0;

  function openPdf(e1, e2, k12, k21, p1, p2, t) {
    const a = -(e1 + k12);
    const b = k12;
    const c = k21;
    const d = -(e2 + k21);
    const tr = a + d;
    const disc = Math.sqrt(Math.max(0.0, (a - d) * (a - d) + 4.0 * b * c));
    const l1 = 0.5 * (tr + disc);
    const l2 = 0.5 * (tr - disc);
    const el1 = Math.exp(l1 * t);
    const el2 = Math.exp(l2 * t);
    let m00; let m01; let m10; let m11;
    if (Math.abs(l1 - l2) > 1e-12) {
      m00 = ((a - l2) * el1 - (a - l1) * el2) / (l1 - l2);
      m01 = (b * el1 - b * el2) / (l1 - l2);
      m10 = (c * el1 - c * el2) / (l1 - l2);
      m11 = ((d - l2) * el1 - (d - l1) * el2) / (l1 - l2);
    } else {
      m00 = (1.0 + (a - l1) * t) * el1;
      m01 = b * t * el1;
      m10 = c * t * el1;
      m11 = (1.0 + (d - l1) * t) * el1;
    }
    return (p1 * m00 + p2 * m10) * e1 + (p1 * m01 + p2 * m11) * e2;
  }

  function render() {
    const J = Number(fluxInput ? fluxInput.value : 4.0);
    const k12 = Number(k12Input ? k12Input.value : 8.0);
    const k21 = k12;
    const isEs = lang() === "es";

    const f12p = W0[0] + J; const f12m = W0[0];
    const f23p = W0[1] + J; const f23m = W0[1];
    const f31p = W0[2] + J; const f31m = W0[2];
    const k12r = f12p / PI[0]; const k21r = f12m / PI[1];
    const k23r = f23p / PI[1]; const k32r = f23m / PI[2];
    const k31r = f31p / PI[2]; const k13r = f31m / PI[0];

    const c2 = (k12r + k13r) + (k21r + k23r) + (k31r + k32r);
    const c1 = ((k12r + k13r) * (k21r + k23r) - k12r * k21r)
      + ((k12r + k13r) * (k31r + k32r) - k13r * k31r)
      + ((k21r + k23r) * (k31r + k32r) - k23r * k32r);
    const pPlus = k12r * k23r * k31r;
    const pMinus = k13r * k32r * k21r;
    const lam1 = (pPlus - pMinus) / c1;
    const lam2 = ((pPlus + pMinus) - 2.0 * c2 * lam1 * lam1) / c1;
    const ratio = (f12p * f23p * f31p) / (f12m * f23m * f31m);
    const aff = J > 0 ? Math.log(ratio) : 0.0;
    const sigma = lam1 * aff;
    const qTur = J > 0 ? (sigma * lam2) / (lam1 * lam1) : 2.0;

    const pOpenShown = knockout && J > 0 ? Math.min(0.95, 0.40 + 0.04 * J) : 0.40;
    // At equilibrium (J === 0) without driving, stationary entry matches detailed-balance p_eq = (1/6, 5/6)
    const p1Drv = (knockout || J === 0) ? (1.0 / 6.0) : 1.0;
    const p2Drv = (knockout || J === 0) ? (5.0 / 6.0) : 0.0;
    const slopeEq = -(0.2 * E1 ** 3 + 0.2 * E2 ** 3 + 0.2 * k12 * (E1 - E2) ** 2) / (0.2 * E1 + 0.2 * E2);
    const slopeDrv = p1Drv * (k12 * E2 - E1 * (E1 + k12)) + p2Drv * (k21 * E1 - E2 * (E2 + k21));

    let tPeak = 0.0;
    let fPeak = -1.0;
    for (let ms = 0; ms <= 650; ms += 1) {
      const tm = ms * 0.001;
      const fdrMs = openPdf(E1, E2, k12, k21, p1Drv, p2Drv, tm);
      if (fdrMs > fPeak) {
        fPeak = fdrMs;
        tPeak = tm;
      }
    }

    const eqPts = [];
    const drvPts = [];
    for (let i = 0; i <= 65; i += 1) {
      const t = (i / 65.0) * 0.65;
      const x = 28.0 + (t / 0.65) * 500.0;
      const feq = openPdf(E1, E2, k12, k21, 1.0 / 6.0, 5.0 / 6.0, t);
      const fdr = openPdf(E1, E2, k12, k21, p1Drv, p2Drv, t);
      const yeq = 252.0 - Math.min(1.0, feq / 4.6) * 96.0;
      const ydr = 252.0 - Math.min(1.0, fdr / 4.6) * 96.0;
      eqPts.push(`${x.toFixed(1)},${yeq.toFixed(1)}`);
      drvPts.push(`${x.toFixed(1)},${ydr.toFixed(1)}`);
    }

    if (eqCurve) eqCurve.setAttribute("points", eqPts.join(" "));
    if (drvCurve) drvCurve.setAttribute("points", drvPts.join(" "));
    if (peakDot) {
      peakDot.setAttribute("cx", (28.0 + (tPeak / 0.65) * 500.0).toFixed(1));
      peakDot.setAttribute("cy", (252.0 - Math.min(1.0, fPeak / 4.6) * 96.0).toFixed(1));
    }

    if (reads.flux) reads.flux.textContent = `${J.toFixed(1)} s⁻¹`;
    if (reads.k12) reads.k12.textContent = `${k12.toFixed(1)} s⁻¹`;
    if (reads.po) {
      reads.po.textContent = knockout
        ? `P_o = ${pOpenShown.toFixed(4)} (${isEs ? "DEFECTO" : "DEFECT"})`
        : `P_o = 0.4000 (${isEs ? "plano" : "flat"})`;
    }
    if (reads.aff) {
      reads.aff.textContent = J > 0
        ? `A = ${aff.toFixed(3)} k_B T · Q_TUR = ${qTur.toFixed(3)}`
        : "A = 0.000 k_B T · Q_TUR → 2.000";
    }
    if (reads.ratio) reads.ratio.textContent = `${ratio.toFixed(1)}×`;
    if (reads.sigma) reads.sigma.textContent = `${sigma.toFixed(2)} s⁻¹`;
    if (reads.eqslope) reads.eqslope.textContent = `${slopeEq.toFixed(1)} s⁻²`;
    if (reads.burst) {
      reads.burst.textContent = `f'_drv(0) = ${slopeDrv >= 0 ? "+" : ""}${slopeDrv.toFixed(1)} s⁻² · t_peak = ${(tPeak * 1000).toFixed(0)} ms`;
    }

    if (poBar) poBar.setAttribute("width", Math.max(8.0, pOpenShown * 230.0).toFixed(1));
    if (affBar) affBar.setAttribute("width", Math.max(6.0, Math.min(230.0, (aff / 8.0) * 230.0)).toFixed(1));

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? "Defecto plantado activo: mezcla la entrada de equilibrio p_eq en la curva impulsada y permite que P_o derive con J, exactamente la confusión que rechaza el verificador."
          : "Planted defect active: conflates equilibrium-flux entry into the driven curve and lets P_o drift with J—the exact error rejected by the Python verifier.";
        statusEl.setAttribute("data-state", "defect");
      } else if (J === 0) {
        statusEl.textContent = isEs
          ? "Equilibrio detallado (J = 0, A = 0): Φ⁺/Φ⁻ = 1.0 y f'_eq(0) ≤ 0; el sistema no consume energía."
          : "Detailed balance (J = 0, A = 0): Φ⁺/Φ⁻ = 1.0 and f'_eq(0) ≤ 0; zero net cycle dissipation.";
        statusEl.setAttribute("data-state", "pass");
      } else {
        statusEl.textContent = isEs
          ? `Calibre iso-P_o activo: P_o = 0.4000 permanece plano mientras A = ${aff.toFixed(3)} k_B T, Q_TUR = ${qTur.toFixed(3)} ≥ 2 y f'_drv(0) = ${slopeDrv >= 0 ? "+" : ""}${slopeDrv.toFixed(1)} s⁻² separan los regímenes.`
          : `Iso-P_o gauge active: P_o = 0.4000 stays flat while A = ${aff.toFixed(3)} k_B T, Q_TUR = ${qTur.toFixed(3)} ≥ 2, and f'_drv(0) = ${slopeDrv >= 0 ? "+" : ""}${slopeDrv.toFixed(1)} s⁻² separate the regimes.`;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [fluxInput, k12Input].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

// Exact BigInt rational arithmetic & 3D triangle-mesh predicates mirroring
// tools/folios/essays/e13_embedding_steric_sieve.py (no hardcoded counts).
function qGcd(a, b) {
  let x = a < 0n ? -a : a;
  let y = b < 0n ? -b : b;
  while (y !== 0n) {
    const t = x % y;
    x = y;
    y = t;
  }
  return x === 0n ? 1n : x;
}

function qNorm(n, d = 1n) {
  if (d === 0n) throw new Error("Division by zero in rational predicate");
  if (n === 0n) return [0n, 1n];
  let nn = n;
  let dd = d;
  if (dd < 0n) {
    nn = -nn;
    dd = -dd;
  }
  const g = qGcd(nn, dd);
  return [nn / g, dd / g];
}

function qFrom(val) {
  if (Array.isArray(val)) return val;
  if (typeof val === "bigint") return [val, 1n];
  if (Number.isInteger(val)) return [BigInt(val), 1n];
  const s = String(val);
  const dot = s.indexOf(".");
  if (dot === -1) return [BigInt(s), 1n];
  const fracLen = s.length - dot - 1;
  const den = 10n ** BigInt(fracLen);
  const num = BigInt(s.replace(".", ""));
  return qNorm(num, den);
}

const Q0 = [0n, 1n];
const Q2 = [2n, 1n];
const qAdd = (a, b) => qNorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const qSub = (a, b) => qNorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);
const qMul = (a, b) => qNorm(a[0] * b[0], a[1] * b[1]);
const qDiv = (a, b) => qNorm(a[0] * b[1], a[1] * b[0]);
const qAbs = (a) => [a[0] < 0n ? -a[0] : a[0], a[1]];
const qCmp = (a, b) => {
  const diff = a[0] * b[1] - b[0] * a[1];
  return diff < 0n ? -1 : (diff > 0n ? 1 : 0);
};
const qIsZero = (a) => a[0] === 0n;
const qToNum = (a) => Number(a[0]) / Number(a[1]);

const vSub3 = (a, b) => [qSub(a[0], b[0]), qSub(a[1], b[1]), qSub(a[2], b[2])];
const vCross3 = (a, b) => [
  qSub(qMul(a[1], b[2]), qMul(a[2], b[1])),
  qSub(qMul(a[2], b[0]), qMul(a[0], b[2])),
  qSub(qMul(a[0], b[1]), qMul(a[1], b[0])),
];
const vDot3 = (a, b) => qAdd(qAdd(qMul(a[0], b[0]), qMul(a[1], b[1])), qMul(a[2], b[2]));
const vIsZero3 = (v) => qIsZero(v[0]) && qIsZero(v[1]) && qIsZero(v[2]);

function orient2dExactQ(a, b, c) {
  return qSub(qMul(qSub(b[0], a[0]), qSub(c[1], a[1])), qMul(qSub(b[1], a[1]), qSub(c[0], a[0])));
}

function proj2dQ(p, dropAxis) {
  if (dropAxis === 0) return [p[1], p[2]];
  if (dropAxis === 1) return [p[0], p[2]];
  return [p[0], p[1]];
}

function dominantAxisQ(n) {
  const ax = qAbs(n[0]);
  const ay = qAbs(n[1]);
  const az = qAbs(n[2]);
  if (qCmp(ax, ay) >= 0 && qCmp(ax, az) >= 0) return 0;
  if (qCmp(ay, az) >= 0) return 1;
  return 2;
}

function pointInTri2dQ(p, a, b, c) {
  const s1 = orient2dExactQ(a, b, p)[0];
  const s2 = orient2dExactQ(b, c, p)[0];
  const s3 = orient2dExactQ(c, a, p)[0];
  const hasNeg = s1 < 0n || s2 < 0n || s3 < 0n;
  const hasPos = s1 > 0n || s2 > 0n || s3 > 0n;
  return !(hasNeg && hasPos);
}

function onSeg2dQ(a, b, p) {
  const minX = qCmp(a[0], b[0]) <= 0 ? a[0] : b[0];
  const maxX = qCmp(a[0], b[0]) >= 0 ? a[0] : b[0];
  const minY = qCmp(a[1], b[1]) <= 0 ? a[1] : b[1];
  const maxY = qCmp(a[1], b[1]) >= 0 ? a[1] : b[1];
  return qCmp(minX, p[0]) <= 0 && qCmp(p[0], maxX) <= 0 && qCmp(minY, p[1]) <= 0 && qCmp(p[1], maxY) <= 0;
}

function segIntersect2dQ(p1, q1, p2, q2) {
  const o1 = orient2dExactQ(p1, q1, p2)[0];
  const o2 = orient2dExactQ(p1, q1, q2)[0];
  const o3 = orient2dExactQ(p2, q2, p1)[0];
  const o4 = orient2dExactQ(p2, q2, q1)[0];
  if (((o1 > 0n && o2 < 0n) || (o1 < 0n && o2 > 0n)) && ((o3 > 0n && o4 < 0n) || (o3 < 0n && o4 > 0n))) {
    return true;
  }
  if (o1 === 0n && onSeg2dQ(p1, q1, p2)) return true;
  if (o2 === 0n && onSeg2dQ(p1, q1, q2)) return true;
  if (o3 === 0n && onSeg2dQ(p2, q2, p1)) return true;
  if (o4 === 0n && onSeg2dQ(p2, q2, q1)) return true;
  return false;
}

function triOverlap2dQ(t1, t2) {
  for (const p of t1) {
    if (pointInTri2dQ(p, t2[0], t2[1], t2[2])) return true;
  }
  for (const q of t2) {
    if (pointInTri2dQ(q, t1[0], t1[1], t1[2])) return true;
  }
  const e1 = [[t1[0], t1[1]], [t1[1], t1[2]], [t1[2], t1[0]]];
  const e2 = [[t2[0], t2[1]], [t2[1], t2[2]], [t2[2], t2[0]]];
  for (const a of e1) {
    for (const b of e2) {
      if (segIntersect2dQ(a[0], a[1], b[0], b[1])) return true;
    }
  }
  return false;
}

function segHitsTri3dQ(p, q, a, b, c, n) {
  const dp = vDot3(n, vSub3(p, a));
  const dq = vDot3(n, vSub3(q, a));
  if ((dp[0] > 0n && dq[0] > 0n) || (dp[0] < 0n && dq[0] < 0n)) return false;
  const axis = dominantAxisQ(n);
  const a2 = proj2dQ(a, axis);
  const b2 = proj2dQ(b, axis);
  const c2 = proj2dQ(c, axis);
  if (dp[0] === 0n && dq[0] === 0n) {
    const p2 = proj2dQ(p, axis);
    const q2 = proj2dQ(q, axis);
    if (pointInTri2dQ(p2, a2, b2, c2) || pointInTri2dQ(q2, a2, b2, c2)) return true;
    for (const [e0, e1] of [[a2, b2], [b2, c2], [c2, a2]]) {
      if (segIntersect2dQ(p2, q2, e0, e1)) return true;
    }
    return false;
  }
  const tHit = qDiv(dp, qSub(dp, dq));
  const hit = [
    qAdd(p[0], qMul(tHit, qSub(q[0], p[0]))),
    qAdd(p[1], qMul(tHit, qSub(q[1], p[1]))),
    qAdd(p[2], qMul(tHit, qSub(q[2], p[2]))),
  ];
  return pointInTri2dQ(proj2dQ(hit, axis), a2, b2, c2);
}

export function closedTrianglesIntersectExact(t1, t2) {
  for (let k = 0; k < 3; k += 1) {
    let min1 = t1[0][k];
    let max1 = t1[0][k];
    let min2 = t2[0][k];
    let max2 = t2[0][k];
    for (let i = 1; i < 3; i += 1) {
      if (qCmp(t1[i][k], min1) < 0) min1 = t1[i][k];
      if (qCmp(t1[i][k], max1) > 0) max1 = t1[i][k];
      if (qCmp(t2[i][k], min2) < 0) min2 = t2[i][k];
      if (qCmp(t2[i][k], max2) > 0) max2 = t2[i][k];
    }
    if (qCmp(max1, min2) < 0 || qCmp(max2, min1) < 0) return false;
  }
  const n1 = vCross3(vSub3(t1[1], t1[0]), vSub3(t1[2], t1[0]));
  const n2 = vCross3(vSub3(t2[1], t2[0]), vSub3(t2[2], t2[0]));
  if (vIsZero3(n1) || vIsZero3(n2)) return false;
  const d2 = t2.map((q) => vDot3(n1, vSub3(q, t1[0]))[0]);
  if (d2.every((x) => x > 0n) || d2.every((x) => x < 0n)) return false;
  const d1 = t1.map((p) => vDot3(n2, vSub3(p, t2[0]))[0]);
  if (d1.every((x) => x > 0n) || d1.every((x) => x < 0n)) return false;
  if (d2[0] === 0n && d2[1] === 0n && d2[2] === 0n) {
    const axis = dominantAxisQ(n1);
    return triOverlap2dQ(
      t1.map((p) => proj2dQ(p, axis)),
      t2.map((q) => proj2dQ(q, axis)),
    );
  }
  for (const [p, q] of [[t1[0], t1[1]], [t1[1], t1[2]], [t1[2], t1[0]]]) {
    if (segHitsTri3dQ(p, q, t2[0], t2[1], t2[2], n2)) return true;
  }
  for (const [p, q] of [[t2[0], t2[1]], [t2[1], t2[2]], [t2[2], t2[0]]]) {
    if (segHitsTri3dQ(p, q, t1[0], t1[1], t1[2], n1)) return true;
  }
  return false;
}

export function buildUChannelPolyhedron(wIn = 24, { wOut = 40, depth = 30, height = 36, tFloor = 10 } = {}) {
  const fwOut = qFrom(wOut);
  const fDepth = qFrom(depth);
  const fHeight = qFrom(height);
  const fwIn = qFrom(wIn);
  const ftFloor = qFrom(tFloor);
  const xs = [Q0, qDiv(qSub(fwOut, fwIn), Q2), qDiv(qAdd(fwOut, fwIn), Q2), fwOut];
  const halfDepth = qDiv(fDepth, Q2);
  const ys = [[-halfDepth[0], halfDepth[1]], halfDepth];
  const zs = [Q0, ftFloor, fHeight];
  const verts = [];
  for (let ix = 0; ix < 4; ix += 1) {
    for (let iy = 0; iy < 2; iy += 1) {
      for (let iz = 0; iz < 3; iz += 1) {
        verts.push([xs[ix], ys[iy], zs[iz]]);
      }
    }
  }
  const vid = (ix, iy, iz) => ix * 6 + iy * 3 + iz;
  const cells = [[0, 0, 0], [1, 0, 0], [2, 0, 0], [0, 0, 1], [2, 0, 1]];
  const quadMap = new Map();
  for (const [cx, , cz] of cells) {
    const cellQuads = [
      [vid(cx, 0, cz), vid(cx, 0, cz + 1), vid(cx, 1, cz + 1), vid(cx, 1, cz)],
      [vid(cx + 1, 0, cz), vid(cx + 1, 1, cz), vid(cx + 1, 1, cz + 1), vid(cx + 1, 0, cz + 1)],
      [vid(cx, 0, cz), vid(cx + 1, 0, cz), vid(cx + 1, 0, cz + 1), vid(cx, 0, cz + 1)],
      [vid(cx, 1, cz), vid(cx, 1, cz + 1), vid(cx + 1, 1, cz + 1), vid(cx + 1, 1, cz)],
      [vid(cx, 0, cz), vid(cx, 1, cz), vid(cx + 1, 1, cz), vid(cx + 1, 0, cz)],
      [vid(cx, 0, cz + 1), vid(cx + 1, 0, cz + 1), vid(cx + 1, 1, cz + 1), vid(cx, 1, cz + 1)],
    ];
    for (const q of cellQuads) {
      const key = [...q].sort((a, b) => a - b).join(",");
      if (quadMap.has(key)) quadMap.delete(key);
      else quadMap.set(key, q);
    }
  }
  const faces = [];
  for (const key of Array.from(quadMap.keys()).sort()) {
    const q = quadMap.get(key);
    const minV = Math.min(...q);
    const idx = q.indexOf(minV);
    const r = [...q.slice(idx), ...q.slice(0, idx)];
    faces.push([r[0], r[1], r[2]]);
    faces.push([r[0], r[2], r[3]]);
  }
  return { verts, faces };
}

export function auditTriangleMesh(vertsRaw, faces) {
  const verts = vertsRaw.map((v) => v.map(qFrom));
  const vertsF = verts.map((v) => [qToNum(v[0]), qToNum(v[1]), qToNum(v[2])]);
  let vol6 = Q0;
  let zeroAreaFaces = 0;
  for (const [i0, i1, i2] of faces) {
    const a = verts[i0];
    const b = verts[i1];
    const c = verts[i2];
    if (vIsZero3(vCross3(vSub3(b, a), vSub3(c, a)))) zeroAreaFaces += 1;
    vol6 = qAdd(vol6, vDot3(a, vCross3(b, c)));
  }
  const signedVolumeMm3 = qToNum(qDiv(vol6, [6n, 1n]));

  let disjointIntersections = 0;
  for (let idxA = 0; idxA < faces.length; idxA += 1) {
    const fa = faces[idxA];
    const ta = [verts[fa[0]], verts[fa[1]], verts[fa[2]]];
    for (let idxB = idxA + 1; idxB < faces.length; idxB += 1) {
      const fb = faces[idxB];
      if (
        fa[0] === fb[0] || fa[0] === fb[1] || fa[0] === fb[2] ||
        fa[1] === fb[0] || fa[1] === fb[1] || fa[1] === fb[2] ||
        fa[2] === fb[0] || fa[2] === fb[1] || fa[2] === fb[2]
      ) {
        continue;
      }
      const tb = [verts[fb[0]], verts[fb[1]], verts[fb[2]]];
      if (closedTrianglesIntersectExact(ta, tb)) disjointIntersections += 1;
    }
  }

  const normalsF = [];
  const centroidsF = [];
  for (const [i0, i1, i2] of faces) {
    const a = vertsF[i0];
    const b = vertsF[i1];
    const c = vertsF[i2];
    centroidsF.push([(a[0] + b[0] + c[0]) / 3.0, (a[1] + b[1] + c[1]) / 3.0, (a[2] + b[2] + c[2]) / 3.0]);
    const e1 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
    const e2 = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
    const nx = e1[1] * e2[2] - e1[2] * e2[1];
    const ny = e1[2] * e2[0] - e1[0] * e2[2];
    const nz = e1[0] * e2[1] - e1[1] * e2[0];
    const ln = Math.hypot(nx, ny, nz);
    normalsF.push(ln > 1.0e-12 ? [nx / ln, ny / ln, nz / ln] : [0.0, 0.0, 0.0]);
  }

  const matchedDists = [];
  const anyPosDists = [];
  let unmatchedInwardRays = 0;
  for (let fi = 0; fi < faces.length; fi += 1) {
    const nf = normalsF[fi];
    if (nf[0] === 0.0 && nf[1] === 0.0 && nf[2] === 0.0) {
      unmatchedInwardRays += 1;
      continue;
    }
    const rd = [-nf[0], -nf[1], -nf[2]];
    const orig = centroidsF[fi];
    let bestT = null;
    let bestFj = null;
    for (let fj = 0; fj < faces.length; fj += 1) {
      if (fi === fj) continue;
      const nj = normalsF[fj];
      if (nj[0] === 0.0 && nj[1] === 0.0 && nj[2] === 0.0) continue;
      const [j0, j1, j2] = faces[fj];
      const a = vertsF[j0];
      const b = vertsF[j1];
      const c = vertsF[j2];
      const e1 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
      const e2 = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
      const hvec = [rd[1] * e2[2] - rd[2] * e2[1], rd[2] * e2[0] - rd[0] * e2[2], rd[0] * e2[1] - rd[1] * e2[0]];
      const det = e1[0] * hvec[0] + e1[1] * hvec[1] + e1[2] * hvec[2];
      if (Math.abs(det) < 1.0e-12) continue;
      const invDet = 1.0 / det;
      const svec = [orig[0] - a[0], orig[1] - a[1], orig[2] - a[2]];
      const uBary = invDet * (svec[0] * hvec[0] + svec[1] * hvec[1] + svec[2] * hvec[2]);
      if (uBary < -1.0e-9 || uBary > 1.0 + 1.0e-9) continue;
      const qvec = [svec[1] * e1[2] - svec[2] * e1[1], svec[2] * e1[0] - svec[0] * e1[2], svec[0] * e1[1] - svec[1] * e1[0]];
      const vBary = invDet * (rd[0] * qvec[0] + rd[1] * qvec[1] + rd[2] * qvec[2]);
      if (vBary < -1.0e-9 || uBary + vBary > 1.0 + 1.0e-9) continue;
      const tVal = invDet * (e2[0] * qvec[0] + e2[1] * qvec[1] + e2[2] * qvec[2]);
      if (tVal > 1.0e-7 && (bestT === null || tVal < bestT)) {
        bestT = tVal;
        bestFj = fj;
      }
    }
    if (bestT !== null && bestFj !== null) {
      anyPosDists.push(bestT);
      const nj = normalsF[bestFj];
      if (nf[0] * nj[0] + nf[1] * nj[1] + nf[2] * nj[2] < -1.0e-6) matchedDists.push(bestT);
      else unmatchedInwardRays += 1;
    } else {
      unmatchedInwardRays += 1;
    }
  }

  return {
    vertices: verts.length,
    faces: faces.length,
    zeroAreaFaces,
    signedVolumeMm3,
    disjointIntersections,
    unmatchedInwardRays,
    naiveHitMinMm: anyPosDists.length ? Math.min(...anyPosDists) : 0.0,
    completeRayMinMm: unmatchedInwardRays === 0 && matchedDists.length ? Math.min(...matchedDists) : null,
  };
}

export function auditUChannelMesh(wIn = 24, opts = {}) {
  const { verts, faces } = buildUChannelPolyhedron(wIn, opts);
  return auditTriangleMesh(verts, faces);
}

function initEmbeddingSieve(root) {
  const winInput = root.querySelector('[data-cs-input="win"]');
  const xiInput = root.querySelector('[data-cs-input="xi"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const volBar = root.querySelector('[data-cs-bar="vol"]');
  const wallBar = root.querySelector('[data-cs-bar="wall"]');
  const leftWall = root.querySelector('[data-es-wall="left"]');
  const rightWall = root.querySelector('[data-es-wall="right"]');
  const gelCurve = root.querySelector("[data-es-gel-curve]");
  const gelDot = root.querySelector("[data-es-gel-dot]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => {
    reads[el.getAttribute("data-cs-read")] = el;
  });
  let knockout = false;

  const W_OUT = 40.0;
  const DEPTH = 30.0;
  const HEIGHT = 36.0;
  const T_FLOOR = 10.0;
  const T_REQ = 4.0;
  const D_P_NM = 65.0;
  const R_F_NM = 3.5;

  function ogstonRatio(xiNm) {
    const r = (0.5 * D_P_NM + R_F_NM) / (xiNm + 2.0 * R_F_NM);
    return Math.exp(-Math.PI * r * r);
  }

  // Pre-build smooth curve across xi in [40, 220] nm once (y = 266 bottom, height 70)
  if (gelCurve) {
    const pts = [];
    for (let i = 0; i <= 60; i += 1) {
      const xv = 40.0 + (i / 60.0) * 180.0;
      const svgX = 28.0 + ((xv - 40.0) / 180.0) * 500.0;
      const svgY = 266.0 - ogstonRatio(xv) * 70.0;
      pts.push(`${svgX.toFixed(1)},${svgY.toFixed(1)}`);
    }
    gelCurve.setAttribute("points", pts.join(" "));
  }

  function render() {
    const wIn = Number(winInput ? winInput.value : 24.0);
    const xi = Number(xiInput ? xiInput.value : 200.0);
    const isEs = lang() === "es";

    const tWall = 0.5 * (W_OUT - wIn);
    const meshAudit = auditUChannelMesh(wIn, { wOut: W_OUT, depth: DEPTH, height: HEIGHT, tFloor: T_FLOOR });
    const vSigned = meshAudit.signedVolumeMm3;
    const isPinch = wIn === W_OUT;
    const isSelfInt = wIn > W_OUT;
    const disjointHits = meshAudit.disjointIntersections;
    const unmatchedRays = meshAudit.unmatchedInwardRays;
    const zeroAreaFaces = meshAudit.zeroAreaFaces;
    const tMinComplete = (disjointHits > 0 || unmatchedRays > 0 || zeroAreaFaces > 0) ? null : meshAudit.completeRayMinMm;
    const tMinNaive = meshAudit.naiveHitMinMm;

    const meshPass = knockout
      ? (vSigned > 0 && tMinNaive >= T_REQ)
      : (disjointHits === 0 && unmatchedRays === 0 && zeroAreaFaces === 0 && tMinComplete !== null && tMinComplete >= T_REQ);

    const cPore = xi - D_P_NM;
    const dRatio = ogstonRatio(xi);
    const porePass = knockout ? (dRatio > 0.05) : (cPore > 0.0);
    const xiLo = xi * 0.75;
    const xiHi = xi * 1.25;
    const poreFlips25 = (xiLo - D_P_NM <= 0.0) !== (xiHi - D_P_NM <= 0.0);

    // Update live 2D U-channel cross-section walls (outer frame x = 66..210, width = 144 -> 3.6 px/mm)
    const scale = 3.6;
    if (leftWall && rightWall) {
      if (tWall > 0) {
        const wPx = Math.max(1.8, tWall * scale);
        const col = tWall >= T_REQ ? "var(--tp-verdigris)" : "var(--tp-sienna)";
        leftWall.setAttribute("x", "66");
        leftWall.setAttribute("width", wPx.toFixed(1));
        leftWall.setAttribute("fill", col);
        rightWall.setAttribute("x", (210.0 - wPx).toFixed(1));
        rightWall.setAttribute("width", wPx.toFixed(1));
        rightWall.setAttribute("fill", col);
      } else if (tWall === 0) {
        leftWall.setAttribute("x", "65.0");
        leftWall.setAttribute("width", "2.0");
        leftWall.setAttribute("fill", "var(--tp-minium)");
        rightWall.setAttribute("x", "209.0");
        rightWall.setAttribute("width", "2.0");
        rightWall.setAttribute("fill", "var(--tp-minium)");
      } else {
        const invPx = Math.abs(tWall) * scale;
        leftWall.setAttribute("x", (66.0 - invPx).toFixed(1));
        leftWall.setAttribute("width", invPx.toFixed(1));
        leftWall.setAttribute("fill", "var(--tp-minium)");
        rightWall.setAttribute("x", "210.0");
        rightWall.setAttribute("width", invPx.toFixed(1));
        rightWall.setAttribute("fill", "var(--tp-minium)");
      }
    }

    if (reads.chamber_tag) {
      reads.chamber_tag.textContent = isSelfInt ? "w = +1 / 0 / −1" : "w = +1";
    }
    if (reads.win) {
      reads.win.textContent = `${wIn.toFixed(0)} mm`;
    }
    if (reads.twall) {
      reads.twall.textContent = `${tWall >= 0 ? "" : "−"}${Math.abs(tWall).toFixed(1)} mm`;
    }
    if (reads.xi) {
      reads.xi.textContent = `${xi.toFixed(0)} nm`;
    }
    if (reads.vol) {
      const sign = vSigned >= 0 ? "+" : "";
      const wTag = isSelfInt ? "w ∈ {−1,0,+1}" : "w ∈ {0,+1}";
      reads.vol.textContent = `V = ${sign}${vSigned.toLocaleString("en-US")} mm³ (${wTag})`;
    }
    if (reads.wall) {
      if (knockout && (disjointHits > 0 || unmatchedRays > 0 || zeroAreaFaces > 0)) {
        reads.wall.textContent = isEs
          ? `t_ray = ${tMinNaive.toFixed(1)} mm (omite ${unmatchedRays} sin par)`
          : `t_ray = ${tMinNaive.toFixed(1)} mm (ignores ${unmatchedRays} unmatched)`;
      } else if (zeroAreaFaces > 0) {
        reads.wall.textContent = isEs
          ? `${zeroAreaFaces} área nula · ${disjointHits} cruces · ${unmatchedRays} sin par`
          : `${zeroAreaFaces} zero-area · ${disjointHits} hits · ${unmatchedRays} unmatched`;
      } else if (disjointHits > 0 || unmatchedRays > 0) {
        reads.wall.textContent = isEs
          ? `${disjointHits} cruces · ${unmatchedRays} rayos sin par (FALLA)`
          : `${disjointHits} hits · ${unmatchedRays} unmatched rays (FAIL)`;
      } else {
        reads.wall.textContent = isEs
          ? `t_min = ${tMinComplete.toFixed(1)} mm · ${disjointHits} cruces`
          : `t_min = ${tMinComplete.toFixed(1)} mm · ${disjointHits} hits`;
      }
    }
    if (reads.gel) {
      const cSign = cPore >= 0 ? "+" : "";
      reads.gel.textContent = `c_pore = ${cSign}${cPore.toFixed(0)} nm · D/D₀ = ${dRatio.toFixed(3)}`;
    }
    if (reads.wspec) {
      reads.wspec.textContent = isSelfInt ? "w ∈ {−1, 0, +1}" : "w ∈ {0, +1}";
    }
    if (reads.cgate) {
      if (knockout && (isSelfInt || isPinch)) {
        reads.cgate.textContent = isEs ? "10.0 mm ≥ 4.0 mm (FALSO PASE)" : "10.0 mm ≥ 4.0 mm (FALSE-PASS)";
      } else if (isPinch || isSelfInt) {
        reads.cgate.textContent = isEs ? `Rechazado (${disjointHits} cruces)` : `Rejected (${disjointHits} hits)`;
      } else if (tMinComplete < T_REQ) {
        reads.cgate.textContent = isEs
          ? `${tMinComplete.toFixed(1)} mm < 4.0 mm (DELGADO)`
          : `${tMinComplete.toFixed(1)} mm < 4.0 mm (THIN)`;
      } else {
        reads.cgate.textContent = isEs
          ? `${tMinComplete.toFixed(1)} mm ≥ 4.0 mm (PASA)`
          : `${tMinComplete.toFixed(1)} mm ≥ 4.0 mm (PASS)`;
      }
    }
    if (reads.pgate) {
      const cSign = cPore >= 0 ? "+" : "";
      const sensNoteEs = poreFlips25 ? " · ±25% invierte" : "";
      const sensNoteEn = poreFlips25 ? " · ±25% flips" : "";
      if (knockout && cPore <= 0) {
        reads.pgate.textContent = isEs
          ? `D/D₀ = ${dRatio.toFixed(3)} (FALSO PASE)`
          : `D/D₀ = ${dRatio.toFixed(3)} (FALSE-PASS)`;
      } else if (cPore <= 0) {
        reads.pgate.textContent = isEs
          ? `${cSign}${cPore.toFixed(0)} nm ≤ 0 (ATRAPADO${sensNoteEs})`
          : `${cSign}${cPore.toFixed(0)} nm ≤ 0 (CAGED${sensNoteEn})`;
      } else {
        reads.pgate.textContent = isEs
          ? `${cSign}${cPore.toFixed(0)} nm > 0 (PASA${sensNoteEs})`
          : `${cSign}${cPore.toFixed(0)} nm > 0 (PASS${sensNoteEn})`;
      }
    }

    if (volBar) {
      const volFrac = Math.max(0.04, Math.min(1.0, vSigned / 36000.0));
      volBar.setAttribute("width", (volFrac * 256.0).toFixed(1));
      volBar.setAttribute("fill", vSigned > 0 ? "var(--tp-prussian)" : "var(--tp-minium)");
    }
    if (wallBar) {
      const wShown = knockout ? tMinNaive : (tMinComplete !== null ? tMinComplete : 0.5);
      const wallFrac = Math.max(0.04, Math.min(1.0, wShown / 12.0));
      wallBar.setAttribute("width", (wallFrac * 256.0).toFixed(1));
      wallBar.setAttribute("fill", meshPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }
    if (gelDot) {
      const gx = 28.0 + ((xi - 40.0) / 180.0) * 500.0;
      const gy = 266.0 - dRatio * 70.0;
      gelDot.setAttribute("cx", gx.toFixed(1));
      gelDot.setAttribute("cy", gy.toFixed(1));
      gelDot.setAttribute("fill", porePass ? "var(--tp-prussian)" : "var(--tp-minium)");
    }

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? "Defecto plantado activo: acepta V_signed > 0 junto con el mínimo positivo parcial de rayos (10.0 mm) y D/D₀ > 0 sin revisar autointersecciones ni holgura rígida c_pore."
          : "Planted defect active: trusts V_signed > 0 plus partial positive-hit rays (10.0 mm) and smooth D/D₀ > 0 without checking disjoint triangle intersections or rigid slack c_pore.";
        statusEl.setAttribute("data-state", "defect");
      } else if (disjointHits > 0 || unmatchedRays > 0 || zeroAreaFaces > 0) {
        statusEl.textContent = isEs
          ? `Autointersección o pellizco calculado en vivo sobre la malla de 44 caras: V_signed = +${vSigned.toLocaleString("en-US")} mm³ sigue positivo, pero los predicados racionales hallan ${disjointHits} cruces triangulares y ${unmatchedRays} rayos interiores sin par opuesto.`
          : `Live rational predicates on the 44-face mesh catch self-intersection or pinch: V_signed = +${vSigned.toLocaleString("en-US")} mm³ stays positive, yet exact evaluation finds ${disjointHits} disjoint triangle hits and ${unmatchedRays} unmatched inward rays.`;
        statusEl.setAttribute("data-state", "defect");
      } else if (!meshPass || !porePass) {
        statusEl.textContent = isEs
          ? `Falla de holgura local: t_min = ${tMinComplete.toFixed(1)} mm (umbral 4.0 mm) y c_pore = ${cPore >= 0 ? "+" : ""}${cPore.toFixed(0)} nm separan cuellos estrechos o poros cerrados pese a promedios positivos.`
          : `Local clearance failure: t_min = ${tMinComplete.toFixed(1)} mm (4.0 mm floor) and c_pore = ${cPore >= 0 ? "+" : ""}${cPore.toFixed(0)} nm catch narrow necks or rigid pore caging despite positive averages.`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Admisible en ambas escalas: 0 cruces triangulares, 0 rayos sin par, t_min = ${tMinComplete.toFixed(1)} mm ≥ 4.0 mm y holgura estérica c_pore = +${cPore.toFixed(0)} nm > 0 (D/D₀ = ${dRatio.toFixed(3)}).`
          : `Admissible across both scales: 0 disjoint triangle hits, 0 unmatched inward rays, t_min = ${tMinComplete.toFixed(1)} mm ≥ 4.0 mm, and steric pore slack c_pore = +${cPore.toFixed(0)} nm > 0 (D/D₀ = ${dRatio.toFixed(3)}).`;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [winInput, xiInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initConductanceSieve(root) {
  const ratioInput = root.querySelector('[data-cs-input="rratio"]');
  const g12Input = root.querySelector('[data-cs-input="g12"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const voidBar = root.querySelector('[data-cs-bar="void"]');
  const gparBar = root.querySelector('[data-cs-bar="gpar"]');
  const gserBar = root.querySelector('[data-cs-bar="gser"]');
  const neckPassage = root.querySelector('[data-cs-neck="passage"]');
  const neckTop = root.querySelector('[data-cs-neck="top"]');
  const neckBot = root.querySelector('[data-cs-neck="bot"]');
  const diagEdge = root.querySelector("[data-cs-diag]");
  const rayCurve = root.querySelector("[data-cs-rayleigh-curve]");
  const rayDot = root.querySelector("[data-cs-rayleigh-dot]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let knockout = false;

  const R1 = 2.0;
  const G1 = 16.0;
  const W1 = 9.0;
  const W2 = 1.0;
  const G_REQ = 8.0;
  const ASYM_0 = 32.0 / 17.0;

  function wheatstoneAsym(eVal) {
    const a = 16.0;
    const b = 1.0;
    const c = 1.0;
    const d = 16.0;
    const num = eVal * (a + b) * (c + d) + a * c * (b + d) + b * d * (a + c);
    const den = eVal * (a + b + c + d) + (a + c) * (b + d);
    return den > 0 ? (num / den) : 0.0;
  }

  if (rayCurve) {
    const pts = [];
    for (let i = 0; i <= 32; i += 1) {
      const ev = (i / 32.0) * 16.0;
      const gv = wheatstoneAsym(ev);
      const sx = 256.0 + (ev / 16.0) * 276.0;
      const sy = 278.0 - (gv / 7.5) * 84.0;
      pts.push(`${sx.toFixed(1)},${sy.toFixed(1)}`);
    }
    rayCurve.setAttribute("points", pts.join(" "));
  }

  function clampFinite(raw, lo, hi, fallback) {
    const v = Number(raw);
    if (!Number.isFinite(v)) return fallback;
    return Math.min(hi, Math.max(lo, v));
  }

  function render() {
    const rr = clampFinite(ratioInput ? ratioInput.value : 0.5, 0.0, 1.0, 0.5);
    const g12 = clampFinite(g12Input ? g12Input.value : 8.0, 0.0, 16.0, 8.0);
    const isEs = lang() === "es";

    const r2 = R1 * rr;
    const g2 = Math.pow(r2, 4.0);
    const voidFrac = (W1 * R1 * R1 + W2 * r2 * r2) / ((W1 + W2) * R1 * R1);
    const gPar = (W1 * G1 + W2 * g2) / (W1 + W2);
    const gSer = g2 <= 0.0 ? 0.0 : ((W1 + W2) * G1 * g2) / (W1 * g2 + W2 * G1);
    const overpred = gSer > 0.0 ? (gPar / gSer) : Infinity;
    const pctDrop = ((G1 - gSer) / G1) * 100.0;
    const tubePass = knockout ? (voidFrac > 0.5 && gPar >= G_REQ) : (g2 > 0.0 && gSer >= G_REQ);

    const gEff = wheatstoneAsym(g12);
    const gainVs0 = gEff / ASYM_0;

    // Update 10% neck SVG channel walls (y=48..122, height=74)
    const fullH = 74.0;
    const passH = Math.max(0.0, fullH * rr);
    const wallH = 0.5 * (fullH - passH);
    if (neckPassage) {
      neckPassage.setAttribute("y", (48.0 + wallH).toFixed(1));
      neckPassage.setAttribute("height", Math.max(1.5, passH).toFixed(1));
      neckPassage.setAttribute("fill", g2 <= 0.0 ? "var(--tp-minium)" : (gSer >= G_REQ ? "var(--tp-verdigris)" : "var(--tp-sienna)"));
    }
    if (neckTop) neckTop.setAttribute("height", wallH.toFixed(1));
    if (neckBot) {
      neckBot.setAttribute("y", (122.0 - wallH).toFixed(1));
      neckBot.setAttribute("height", wallH.toFixed(1));
    }

    if (diagEdge) {
      diagEdge.setAttribute("stroke-width", (1.2 + (g12 / 16.0) * 4.4).toFixed(1));
      diagEdge.setAttribute("stroke", g12 <= 0.0 ? "var(--tp-rule)" : "var(--tp-verdigris)");
    }

    if (voidBar) voidBar.setAttribute("width", Math.max(6.0, voidFrac * 276.0).toFixed(1));
    if (gparBar) gparBar.setAttribute("width", Math.max(6.0, (gPar / G1) * 276.0).toFixed(1));
    if (gserBar) {
      const shownG = knockout ? gPar : gSer;
      gserBar.setAttribute("width", Math.max(4.0, (shownG / G1) * 276.0).toFixed(1));
      gserBar.setAttribute("fill", tubePass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }

    if (rayDot) {
      const dx = 256.0 + (g12 / 16.0) * 276.0;
      const dy = 278.0 - (gEff / 7.5) * 84.0;
      rayDot.setAttribute("cx", dx.toFixed(1));
      rayDot.setAttribute("cy", dy.toFixed(1));
    }

    if (reads.rratio) reads.rratio.textContent = `${rr.toFixed(2)} (r₂ = ${r2.toFixed(2)})`;
    if (reads.g12) reads.g12.textContent = g12.toFixed(1);
    if (reads.voidbar) {
      reads.voidbar.textContent = isEs
        ? `Vacío = ${voidFrac.toFixed(3)} (${(voidFrac * 100.0).toFixed(1)}%)`
        : `Void = ${voidFrac.toFixed(3)} (${(voidFrac * 100.0).toFixed(1)}%)`;
    }
    if (reads.gparbar) {
      reads.gparbar.textContent = isEs
        ? `G_par = ${gPar.toFixed(2)} (media)`
        : `G_par = ${gPar.toFixed(2)} (mean)`;
    }
    if (reads.gserbar) {
      if (knockout) {
        if (gSer < G_REQ) {
          reads.gserbar.textContent = isEs
            ? `Usa G_par = ${gPar.toFixed(2)} (FALSO PASE)`
            : `Uses G_par = ${gPar.toFixed(2)} (FALSE-PASS)`;
        } else {
          reads.gserbar.textContent = isEs
            ? `Usa G_par = ${gPar.toFixed(2)} (indicador)`
            : `Uses G_par = ${gPar.toFixed(2)} (proxy)`;
        }
      } else if (g2 <= 0.0) {
        reads.gserbar.textContent = isEs ? "G_ser = 0.00 (CERRADO)" : "G_ser = 0.00 (CHOKED)";
      } else {
        reads.gserbar.textContent = `G_ser = ${gSer.toFixed(2)} (−${pctDrop.toFixed(1)}%)`;
      }
    }
    if (reads.overpred) {
      reads.overpred.textContent = Number.isFinite(overpred)
        ? `${overpred.toFixed(3)}×`
        : (isEs ? "∞ (cerrado)" : "∞ (blocked)");
    }
    if (reads.tgate) {
      if (knockout) {
        if (gSer < G_REQ) {
          reads.tgate.textContent = isEs
            ? `${gPar.toFixed(2)} ≥ 8.0 (FALSO PASE)`
            : `${gPar.toFixed(2)} ≥ 8.0 (FALSE-PASS)`;
        } else {
          reads.tgate.textContent = isEs
            ? `${gPar.toFixed(2)} ≥ 8.0 (media)`
            : `${gPar.toFixed(2)} ≥ 8.0 (proxy)`;
        }
      } else if (g2 <= 0.0) {
        reads.tgate.textContent = isEs ? "0.00 < 8.0 (CERRADO)" : "0.00 < 8.0 (CHOKED)";
      } else if (gSer < G_REQ) {
        reads.tgate.textContent = isEs
          ? `${gSer.toFixed(2)} < 8.0 (FALLA)`
          : `${gSer.toFixed(2)} < 8.0 (FAIL)`;
      } else {
        reads.tgate.textContent = isEs
          ? `${gSer.toFixed(2)} ≥ 8.0 (PASA)`
          : `${gSer.toFixed(2)} ≥ 8.0 (PASS)`;
      }
    }
    if (reads.geff) {
      reads.geff.textContent = isEs
        ? `${gEff.toFixed(3)} (${gainVs0.toFixed(2)}× frente a 0)`
        : `${gEff.toFixed(3)} (${gainVs0.toFixed(2)}× vs. 0)`;
    }
    if (reads.bridge_svg) {
      reads.bridge_svg.textContent = `G_eff = ${gEff.toFixed(2)} (e = ${g12.toFixed(1)})`;
    }
    if (reads.lam2) {
      reads.lam2.textContent = knockout
        ? (isEs ? "Omite λ₂ = 0 (FALSO PASE)" : "Skips λ₂ = 0 (FALSE-PASS)")
        : (isEs ? "λ₂(L) > 0 · s–t activo" : "λ₂(L) > 0 · s–t active");
    }
    if (reads.tshunt) {
      reads.tshunt.textContent = knockout
        ? (isEs ? "1.103 ≤ 1.50 (FALSO PASE)" : "1.103 ≤ 1.50 (FALSE-PASS)")
        : "2.50 vs. 1.103 (2.266×)";
    }

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? `Defecto plantado activo: sustituye G_ser (${gSer.toFixed(2)}) por G_par (${gPar.toFixed(2)}), omite el sumidero aislado (λ₂ = 0) y aplica media armónica (1.103) al puente térmico paralelo (2.50).`
          : `Planted defect active: substitutes G_par (${gPar.toFixed(2)}) for G_ser (${gSer.toFixed(2)}), skips the isolated-sink check (λ₂ = 0), and applies the harmonic average (1.103) to the parallel thermal bridge (2.50).`;
        statusEl.setAttribute("data-state", "defect");
      } else if (g2 <= 0.0) {
        statusEl.textContent = isEs
          ? `Garganta cerrada: el volumen vacío sigue en ${(voidFrac * 100.0).toFixed(1)}% y G_par = ${gPar.toFixed(2)}, pero G_ser cae a 0.00.`
          : `Pinched throat: open void stays at ${(voidFrac * 100.0).toFixed(1)}% and G_par = ${gPar.toFixed(2)}, yet series conductance G_ser collapses to 0.00.`;
        statusEl.setAttribute("data-state", "defect");
      } else if (!tubePass) {
        statusEl.textContent = isEs
          ? `Cuello restrictivo: el volumen abierto sigue en ${(voidFrac * 100.0).toFixed(1)}%, pero G_ser = ${gSer.toFixed(2)} cae ${pctDrop.toFixed(1)}% bajo el tubo uniforme (umbral 8.0); en el puente, g₁₂ = ${g12.toFixed(1)} eleva G_eff a ${gEff.toFixed(3)}.`
          : `Restrictive neck: open void stays at ${(voidFrac * 100.0).toFixed(1)}%, yet G_ser = ${gSer.toFixed(2)} drops ${pctDrop.toFixed(1)}% below uniform (8.0 floor); on the bridge, g₁₂ = ${g12.toFixed(1)} lifts G_eff to ${gEff.toFixed(3)}.`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Admisible: G_ser = ${gSer.toFixed(2)} ≥ 8.0 (vacío ${(voidFrac * 100.0).toFixed(1)}%), puente Wheatstone G_eff = ${gEff.toFixed(3)} (${gainVs0.toFixed(2)}× sobre e = 0) y alerta activa en puente térmico paralelo (2.50 > 1.50).`
          : `Admissible tube: G_ser = ${gSer.toFixed(2)} ≥ 8.0 (void ${(voidFrac * 100.0).toFixed(1)}%), Wheatstone bridge G_eff = ${gEff.toFixed(3)} (${gainVs0.toFixed(2)}× over e = 0), and parallel thermal-bridge alert active (2.50 > 1.50).`;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [ratioInput, g12Input].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initDiffusiveLagSieve(root) {
  const ratioInput = root.querySelector('[data-cs-input="lratio"]');
  const phiInput = root.querySelector('[data-cs-input="phi"]');
  const orderBtn = root.querySelector("[data-cs-order]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const svgEl = root.querySelector(".tp-essay-svg");
  const gapLine = root.querySelector("[data-dl-gap]");
  const linDot = root.querySelector("[data-dl-lin-dot]");
  const slabDot = root.querySelector("[data-dl-slab-dot]");
  const fillPoly = root.querySelector("[data-dl-fill]");
  const profPoly = root.querySelector("[data-dl-profile]");
  const intDot = root.querySelector("[data-dl-int-dot]");
  const thieleDot = root.querySelector("[data-dl-thiele-dot]");
  const statusEl = root.querySelector("[data-cs-status]");

  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => {
    reads[el.getAttribute("data-cs-read")] = el;
  });

  let order = orderBtn ? (orderBtn.getAttribute("data-cs-order") || "sponge_first") : "sponge_first";
  let knockout = false;

  const clamp = (val, lo, hi, fallback) => {
    const n = Number(val);
    return Number.isFinite(n) ? Math.min(hi, Math.max(lo, n)) : fallback;
  };

  function render() {
    const isEs = lang() === "es";
    const ratio = clamp(ratioInput ? ratioInput.value : 0.5, 0.25, 2.0, 0.5);
    const phi = clamp(phiInput ? phiInput.value : 2.0, 0.0, 5.0, 2.0);
    const L0 = 2.0;
    const L = L0 * ratio;
    const tRef = (L0 * L0) / 6.0;
    const tLag = (L * L) / 6.0;
    const tLin = ratio * tRef;
    const linOverLag = tLin / tLag;
    const T_REQ = 0.25;

    const r1 = order === "sponge_first" ? 1.0 : 9.0;
    const c1 = order === "sponge_first" ? 9.0 : 1.0;
    const r2 = order === "sponge_first" ? 9.0 : 1.0;
    const c2 = order === "sponge_first" ? 1.0 : 9.0;
    const rTot = r1 + r2;
    const tNaive = (r1 * c1 + r2 * c2) / 6.0;
    const tComp = (r1 * r1 * c1 + 3.0 * r1 * r2 * (c1 + c2) + r2 * r2 * c2) / (6.0 * rTot);
    const pInt = r2 / rTot;
    const mEq = (c1 * (r1 + 2.0 * r2) + c2 * r2) / (2.0 * rTot);

    const fWall = 1.0 / Math.cosh(phi);
    const eta = phi === 0.0 ? 1.0 : (phi < 1e-6 ? (1.0 - (phi * phi) / 3.0) : Math.tanh(phi) / phi);
    const p2 = phi * phi;
    const taylorUpper = 24.0 / (24.0 + 12.0 * p2 + p2 * p2);
    const F_FLOOR = 0.10;

    if (svgEl) {
      const aria = svgEl.getAttribute(isEs ? "data-aria-es" : "data-aria-en");
      if (aria) svgEl.setAttribute("aria-label", aria);
    }

    // Zone 1 SVG coordinates
    const sx = 32.0 + (ratio / 2.0) * 228.0;
    const syLag = 250.0 - (Math.min(2.8, tLag) / 2.8) * 202.0;
    const syLin = 250.0 - (Math.min(2.8, tLin) / 2.8) * 202.0;
    if (gapLine) {
      gapLine.setAttribute("x1", sx.toFixed(1));
      gapLine.setAttribute("x2", sx.toFixed(1));
      gapLine.setAttribute("y1", Math.min(syLag, syLin).toFixed(1));
      gapLine.setAttribute("y2", Math.max(syLag, syLin).toFixed(1));
    }
    if (linDot) {
      linDot.setAttribute("cx", sx.toFixed(1));
      linDot.setAttribute("cy", syLin.toFixed(1));
    }
    if (slabDot) {
      slabDot.setAttribute("cx", sx.toFixed(1));
      slabDot.setAttribute("cy", syLag.toFixed(1));
      slabDot.setAttribute("fill", (tLag < T_REQ || knockout) ? "var(--tp-minium)" : "var(--tp-prussian)");
    }

    // Zone 2 SVG coordinates (activity profile trapezoid in [304, 536], y in [50, 128])
    const yInt = 128.0 - pInt * 78.0;
    const profPts = `304,50 420,${yInt.toFixed(1)} 536,128`;
    const fillPts = `304,128 304,50 420,${yInt.toFixed(1)} 536,128`;
    if (profPoly) profPoly.setAttribute("points", profPts);
    if (fillPoly) {
      fillPoly.setAttribute("points", fillPts);
      fillPoly.setAttribute("fill", order === "sponge_first" ? "var(--tp-prussian)" : "var(--tp-sienna)");
    }
    if (intDot) {
      intDot.setAttribute("cy", yInt.toFixed(1));
      intDot.setAttribute("fill", order === "sponge_first" ? "var(--tp-verdigris)" : "var(--tp-sienna)");
    }

    // Zone 3 SVG coordinates (Thiele curve in [304, 536], y in [188, 276])
    const tx = 304.0 + (phi / 5.0) * 232.0;
    const ty = 276.0 - (knockout ? 1.0 : fWall) * 88.0;
    if (thieleDot) {
      thieleDot.setAttribute("cx", tx.toFixed(1));
      thieleDot.setAttribute("cy", ty.toFixed(1));
      thieleDot.setAttribute("fill", (fWall < F_FLOOR || knockout) ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    if (orderBtn) {
      orderBtn.setAttribute("aria-pressed", String(order === "barrier_first"));
      orderBtn.textContent = order === "sponge_first"
        ? (isEs ? "Orden: Esponja (1, 9) → Barrera (9, 1) ⇄ Invertir" : "Layer Order: Sponge (1, 9) → Barrier (9, 1) ⇄ Flip")
        : (isEs ? "Orden: Barrera (9, 1) → Esponja (1, 9) ⇄ Invertir" : "Layer Order: Barrier (9, 1) → Sponge (1, 9) ⇄ Flip");
    }

    if (reads.lratio) reads.lratio.textContent = `${ratio.toFixed(2)} (L = ${L.toFixed(2)})`;
    if (reads.phi) reads.phi.textContent = `${phi.toFixed(2)} (Da = ${p2.toFixed(2)})`;
    if (reads.slab_svg) {
      reads.slab_svg.textContent = knockout
        ? (isEs
          ? `DEFECTO: t_lin = ${tLin.toFixed(3)} (oculta ${tLag.toFixed(3)})`
          : `DEFECT: t_lin = ${tLin.toFixed(3)} (hides ${tLag.toFixed(3)})`)
        : `t_L = ${tLag.toFixed(3)} vs. lin ${tLin.toFixed(3)} (${linOverLag.toFixed(2)}×)`;
    }
    if (reads.lam_svg) {
      reads.lam_svg.textContent = knockout
        ? (isEs
          ? `DEFECTO: suma = ${tNaive.toFixed(2)} (omite +3.00)`
          : `DEFECT: sum = ${tNaive.toFixed(2)} (drops +3.00)`)
        : `M_eq = ${mEq.toFixed(2)} · t_L = ${tComp.toFixed(2)} (R = ${rTot.toFixed(0)})`;
    }
    if (reads.thiele_svg) {
      reads.thiele_svg.textContent = knockout
        ? (isEs
          ? "DEFECTO: f_wall = 1.0000 (omite φ)"
          : "DEFECT: f_wall = 1.0000 (skips φ)")
        : `f_wall = ${fWall.toFixed(4)} (≤ ${taylorUpper.toFixed(4)})`;
    }

    const slabPass = tLag >= T_REQ;
    if (reads.slab_lag) {
      if (knockout) {
        const tag = (!slabPass && tLin >= T_REQ)
          ? (isEs ? "FALSO PASE" : "FALSE-PASS")
          : (isEs ? "lineal" : "linear");
        reads.slab_lag.textContent = `${tLin.toFixed(3)} ${tLin >= T_REQ ? "≥" : "<"} 0.25 (${tag})`;
      } else {
        const pf = slabPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
        reads.slab_lag.textContent = `${tLag.toFixed(3)} ${slabPass ? "≥" : "<"} 0.25 (${pf} · ${linOverLag.toFixed(2)}× lin)`;
      }
    }
    if (reads.laminate) {
      if (knockout) {
        reads.laminate.textContent = isEs
          ? `t_sum = ${tNaive.toFixed(2)} (omite +3.00 · asume 1:1)`
          : `t_sum = ${tNaive.toFixed(2)} (drops +3.00 · assumes 1:1)`;
      } else {
        reads.laminate.textContent = isEs
          ? `t_L = ${tComp.toFixed(2)} (2× suma) · M_eq = ${mEq.toFixed(2)}`
          : `t_L = ${tComp.toFixed(2)} (2× sum) · M_eq = ${mEq.toFixed(2)}`;
      }
    }
    const thPass = fWall >= F_FLOOR;
    if (reads.thiele) {
      if (knockout) {
        const tag = !thPass ? (isEs ? "FALSO PASE" : "FALSE-PASS") : (isEs ? "sin reacción" : "no-rxn");
        reads.thiele.textContent = `1.0000 (η = 1.000 · ${tag})`;
      } else {
        const pf = thPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FRENADO" : "SCREENED");
        reads.thiele.textContent = `${fWall.toFixed(4)} (η = ${eta.toFixed(3)} · ${pf})`;
      }
    }

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? `Defecto plantado activo: sustituye t_L (${tLag.toFixed(3)}) por el proxy lineal (${tLin.toFixed(3)}), omite el exceso acoplado (+3.00) y la inversión 9:1 en el laminado, e ignora el cribado de Thiele en φ = ${phi.toFixed(2)}.`
          : `Planted defect active: substitutes the linear proxy (${tLin.toFixed(3)}) for parabolic t_L (${tLag.toFixed(3)}), drops the +3.00 coupling lag excess and 9:1 storage flip, and ignores Thiele screening at φ = ${phi.toFixed(2)}.`;
        statusEl.setAttribute("data-state", "defect");
      } else if (!thPass) {
        statusEl.textContent = isEs
          ? `Cribado por reacción en φ = ${phi.toFixed(2)}: la supervivencia en la pared trasera cae a ${fWall.toFixed(4)} (< 0.10, cota Taylor ≤ ${taylorUpper.toFixed(4)}); laminado M_eq = ${mEq.toFixed(2)} con t_L = ${tComp.toFixed(2)}.`
          : `Reaction-screened at φ = ${phi.toFixed(2)}: back-wall survival drops to ${fWall.toFixed(4)} (< 0.10, Taylor upper bound ≤ ${taylorUpper.toFixed(4)}); laminate M_eq = ${mEq.toFixed(2)} at t_L = ${tComp.toFixed(2)}.`;
        statusEl.setAttribute("data-state", "defect");
      } else if (!slabPass) {
        statusEl.textContent = isEs
          ? `Brecha por espesor delgado (L/L₀ = ${ratio.toFixed(2)}): t_L = ${tLag.toFixed(3)} cae bajo el piso 0.25 mientras el proxy lineal reporta ${tLin.toFixed(3)} (${linOverLag.toFixed(2)}×); laminado M_eq = ${mEq.toFixed(2)} (inversión 9:1).`
          : `Thin-cover lag breach (L/L₀ = ${ratio.toFixed(2)}): parabolic t_L = ${tLag.toFixed(3)} falls below the 0.25 floor while the linear proxy reports ${tLin.toFixed(3)} (${linOverLag.toFixed(2)}×); laminate M_eq = ${mEq.toFixed(2)} (9:1 flip).`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Placa admisible (t_L = ${tLag.toFixed(3)} ≥ 0.25), laminado con rezago acoplado t_L = ${tComp.toFixed(2)} y M_eq = ${mEq.toFixed(2)} (R = 10), y pared trasera Thiele ${fWall.toFixed(4)} ≥ 0.10.`
          : `Admissible slab (t_L = ${tLag.toFixed(3)} ≥ 0.25), laminate coupled lag t_L = ${tComp.toFixed(2)} with M_eq = ${mEq.toFixed(2)} (R = 10), and Thiele back-wall survival ${fWall.toFixed(4)} ≥ 0.10.`;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [ratioInput, phiInput].forEach((el) => { if (el) el.addEventListener("input", render); });
  if (orderBtn) {
    orderBtn.addEventListener("click", () => {
      order = order === "sponge_first" ? "barrier_first" : "sponge_first";
      orderBtn.setAttribute("data-cs-order", order);
      render();
    });
  }
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initDampingResonanceSieve(root) {
  const freqInput = root.querySelector('[data-cs-input="freq_r"]');
  const z1Input = root.querySelector('[data-cs-input="zeta1"]');
  const z2Input = root.querySelector('[data-cs-input="zeta2"]');
  const ccBtn = root.querySelector("[data-cs-ccmode]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const svgEl = root.querySelector(".tp-essay-svg");
  const kvCurve = root.querySelector("[data-dr-kv-curve]");
  const kvGap = root.querySelector("[data-dr-kv-gap]");
  const naiveDot = root.querySelector("[data-dr-naive-dot]");
  const kvDot = root.querySelector("[data-dr-kv-dot]");
  const ccDot = root.querySelector("[data-dr-cc-dot]");
  const dhCurve = root.querySelector("[data-dr-dh-curve]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => {
    reads[el.getAttribute("data-cs-read")] = el;
  });

  const CC_MODES = [
    { id: "undercoupled", gi: 9.0, gr: 1.0, labelEn: "9:1 (Undercoupled)", labelEs: "9:1 (Subacoplado)" },
    { id: "critical", gi: 1.0, gr: 1.0, labelEn: "1:1 (Critical Match)", labelEs: "1:1 (Acoplamiento Crítico)" },
    { id: "overcoupled", gi: 1.0, gr: 9.0, labelEn: "1:9 (Overcoupled)", labelEs: "1:9 (Sobreacoplado)" },
  ];
  let ccIdx = 0;
  let knockout = false;

  const MU = 0.1;
  const F_OPT = 1.0 / (1.0 + MU);
  const F2_OPT = F_OPT * F_OPT;
  const FP_AMP = Math.sqrt(1.0 + 2.0 / MU);
  const T_SQ_CEIL = 0.25;
  const A_FLOOR = 0.75;

  function clampFinite(raw, fallback, lo, hi) {
    const v = Number(raw);
    if (!Number.isFinite(v)) return fallback;
    return Math.min(hi, Math.max(lo, v));
  }

  function kvTrans(r, z) {
    const r2 = r * r;
    const d2 = (2.0 * z * r) * (2.0 * z * r);
    const den = (1.0 - r2) * (1.0 - r2) + d2;
    const tSq = (1.0 + d2) / Math.max(den, 1e-12);
    const tNaiveSq = 1.0 / Math.max(den, 1e-12);
    return { tSq, tAmp: Math.sqrt(tSq), tNaiveSq, tNaiveAmp: Math.sqrt(tNaiveSq) };
  }

  function dhAmp(r, z2) {
    const r2 = r * r;
    const zt = (2.0 * z2 * F_OPT * r) * (2.0 * z2 * F_OPT * r);
    const num = (F2_OPT - r2) * (F2_OPT - r2) + zt;
    const c = (1.0 - r2) * (F2_OPT - r2) - MU * F2_OPT * r2;
    const d = 1.0 - (1.0 + MU) * r2;
    const den = c * c + zt * d * d;
    return Math.sqrt(num / Math.max(den, 1e-12));
  }

  function render() {
    const isEs = lang() === "es";
    const r = clampFinite(freqInput ? freqInput.value : 3.0, 3.0, 0.4, 3.5);
    const z1 = clampFinite(z1Input ? z1Input.value : 1.0, 1.0, 0.1, 1.5);
    const z2 = clampFinite(z2Input ? z2Input.value : 0.2, 0.2, 0.02, 2.0);
    const cc = CC_MODES[ccIdx];

    if (svgEl) {
      const aria = svgEl.getAttribute(isEs ? "data-aria-es" : "data-aria-en");
      if (aria) svgEl.setAttribute("aria-label", aria);
    }

    const kv = kvTrans(r, z1);
    const kvLight = kvTrans(r, 0.1);
    const ampVsLight = kv.tAmp / Math.max(kvLight.tAmp, 1e-9);
    const kvPass = kv.tSq <= T_SQ_CEIL;

    const aVal = (4.0 * cc.gi * cc.gr) / ((cc.gi + cc.gr) * (cc.gi + cc.gr));
    const gammaVal = (cc.gr - cc.gi) / (cc.gr + cc.gi);
    const naiveA = cc.gi / (cc.gi + cc.gr);
    const ccPass = aVal >= A_FLOOR;

    // Zone 1 dynamic curve + markers
    if (kvCurve) {
      const pts = [];
      for (let i = 0; i <= 62; i += 1) {
        const rv = 0.4 + (i / 62.0) * 3.1;
        const tv = kvTrans(rv, z1).tAmp;
        const x = 32.0 + ((rv - 0.4) / 3.1) * 228.0;
        const y = 250.0 - (Math.min(3.0, tv) / 3.0) * 202.0;
        pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
      }
      kvCurve.setAttribute("points", pts.join(" "));
    }
    const sx = 32.0 + ((r - 0.4) / 3.1) * 228.0;
    const syKv = 250.0 - (Math.min(3.0, kv.tAmp) / 3.0) * 202.0;
    const syNaive = 250.0 - (Math.min(3.0, kv.tNaiveAmp) / 3.0) * 202.0;
    if (kvGap) {
      kvGap.setAttribute("x1", sx.toFixed(1));
      kvGap.setAttribute("x2", sx.toFixed(1));
      kvGap.setAttribute("y1", Math.min(syKv, syNaive).toFixed(1));
      kvGap.setAttribute("y2", Math.max(syKv, syNaive).toFixed(1));
    }
    if (naiveDot) {
      naiveDot.setAttribute("cx", sx.toFixed(1));
      naiveDot.setAttribute("cy", syNaive.toFixed(1));
    }
    if (kvDot) {
      kvDot.setAttribute("cx", sx.toFixed(1));
      kvDot.setAttribute("cy", syKv.toFixed(1));
      kvDot.setAttribute("fill", (!kvPass || knockout) ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    // Zone 2 critical-coupling dot
    const lg = Math.log10(cc.gi / cc.gr);
    const ccx = 304.0 + ((lg + 1.0) / 2.0) * 232.0;
    const ccy = 128.0 - (knockout ? naiveA : aVal) * 86.0;
    if (ccDot) {
      ccDot.setAttribute("cx", ccx.toFixed(1));
      ccDot.setAttribute("cy", ccy.toFixed(1));
      ccDot.setAttribute("fill", (!ccPass || knockout) ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    // Zone 3 Den Hartog curve & peak scan (400-point grid + seeded critical points + local refinement)
    let peakDh = 0.0;
    let bestR = Math.sqrt(F_OPT);
    const seedRs = [
      Math.sqrt(F_OPT),
      Math.sqrt((1.0 + 0.5 * MU - 0.5 * Math.sqrt(MU * (MU + 4.0))) / (1.0 + MU)),
      Math.sqrt((1.0 + 0.5 * MU + 0.5 * Math.sqrt(MU * (MU + 4.0))) / (1.0 + MU)),
    ];
    for (let j = 0; j < seedRs.length; j += 1) {
      const hv = dhAmp(seedRs[j], z2);
      if (hv > peakDh) { peakDh = hv; bestR = seedRs[j]; }
    }
    const dhPts = [];
    for (let i = 0; i <= 400; i += 1) {
      const rv = 0.55 + (i / 400.0) * 0.80;
      const hv = dhAmp(rv, z2);
      if (hv > peakDh) { peakDh = hv; bestR = rv; }
      if (i % 8 === 0) {
        const dx = 304.0 + ((rv - 0.55) / 0.80) * 232.0;
        const dy = 276.0 - (Math.min(10.0, hv) / 10.0) * 88.0;
        dhPts.push(`${dx.toFixed(1)},${dy.toFixed(1)}`);
      }
    }
    for (let k = -20; k <= 20; k += 1) {
      const rv = Math.min(1.35, Math.max(0.55, bestR + k * 0.000125));
      const hv = dhAmp(rv, z2);
      if (hv > peakDh) peakDh = hv;
    }
    if (dhCurve) {
      dhCurve.setAttribute("points", dhPts.join(" "));
      dhCurve.setAttribute("stroke", peakDh > 5.5 ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    if (ccBtn) {
      ccBtn.setAttribute("data-cs-ccmode", cc.id);
      ccBtn.setAttribute("aria-pressed", String(cc.id === "critical"));
      ccBtn.textContent = isEs
        ? `Razón de Un Puerto: γ_i/γ_r = ${cc.labelEs} ⇄ Cambiar`
        : `Single-Port Ratio: γ_i/γ_r = ${cc.labelEn} ⇄ Cycle`;
    }

    if (reads.freq_r) reads.freq_r.textContent = `${r.toFixed(2)} (r² = ${(r * r).toFixed(2)})`;
    if (reads.zeta1) reads.zeta1.textContent = z1.toFixed(2);
    if (reads.zeta2) reads.zeta2.textContent = z2.toFixed(2);

    if (reads.kv_svg) {
      reads.kv_svg.textContent = knockout
        ? (isEs
          ? `DEFECTO: T²_sky = ${kv.tNaiveSq.toFixed(4)} (oculta ${kv.tSq.toFixed(4)})`
          : `DEFECT: T²_sky = ${kv.tNaiveSq.toFixed(4)} (hides ${kv.tSq.toFixed(4)})`)
        : `T = ${kv.tAmp.toFixed(4)} · T² = ${kv.tSq.toFixed(4)} (r = ${r.toFixed(2)})`;
    }
    const gSign = gammaVal > 0 ? "+" : "";
    const ratioTag = cc.id === "critical" ? "1:1" : (cc.id === "undercoupled" ? "9:1" : "1:9");
    if (reads.cc_svg) {
      reads.cc_svg.textContent = knockout
        ? (isEs
          ? `DEFECTO: A_ingenuo = ${naiveA.toFixed(3)} (oculta ${aVal.toFixed(3)})`
          : `DEFECT: A_naive = ${naiveA.toFixed(3)} (hides ${aVal.toFixed(3)})`)
        : `A = ${aVal.toFixed(3)} · Γ = ${gSign}${gammaVal.toFixed(2)} (${ratioTag})`;
    }
    if (reads.dh_svg) {
      reads.dh_svg.textContent = knockout
        ? (isEs
          ? `DEFECTO: asume H₁ = 1.00 (pico ${peakDh.toFixed(2)})`
          : `DEFECT: assumes H₁ = 1.00 (peak ${peakDh.toFixed(2)})`)
        : (isEs
          ? `pico H₁ = ${peakDh.toFixed(2)} · PF = ${FP_AMP.toFixed(2)} (ζ₂ = ${z2.toFixed(2)})`
          : `peak H₁ = ${peakDh.toFixed(2)} · FP = ${FP_AMP.toFixed(2)} (ζ₂ = ${z2.toFixed(2)})`);
    }

    if (reads.kv_gate) {
      if (knockout) {
        const tag = (!kvPass && kv.tNaiveSq <= T_SQ_CEIL)
          ? (isEs ? "FALSO PASE" : "FALSE-PASS")
          : (isEs ? "skyhook" : "skyhook");
        reads.kv_gate.textContent = `T² = ${kv.tNaiveSq.toFixed(4)} ${kv.tNaiveSq <= T_SQ_CEIL ? "≤" : ">"} 0.25 (${tag})`;
      } else {
        const pf = kvPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
        reads.kv_gate.textContent = `T² = ${kv.tSq.toFixed(4)} ${kvPass ? "≤" : ">"} 0.25 (${pf} · ${ampVsLight.toFixed(2)}× vs ζ=0.1)`;
      }
    }
    if (reads.cc_gate) {
      if (knockout) {
        const tag = (!ccPass && naiveA >= A_FLOOR)
          ? (isEs ? "FALSO PASE" : "FALSE-PASS")
          : (isEs ? "monótono" : "monotone");
        reads.cc_gate.textContent = `A = ${naiveA.toFixed(3)} ${naiveA >= A_FLOOR ? "≥" : "<"} 0.75 (${tag})`;
      } else {
        const pf = ccPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
        reads.cc_gate.textContent = `A = ${aVal.toFixed(3)} ${ccPass ? "≥" : "<"} 0.75 (${pf} · Γ = ${gSign}${gammaVal.toFixed(2)})`;
      }
    }
    if (reads.dh_gate) {
      if (knockout) {
        reads.dh_gate.textContent = isEs
          ? `asume 1.00 (oculta pico ${peakDh.toFixed(2)} y cota √21)`
          : `assumes 1.00 (hides peak ${peakDh.toFixed(2)} & √21 floor)`;
      } else {
        const tag = peakDh <= 5.5
          ? (isEs ? "BALANCEADO" : "BALANCED")
          : (z2 < 0.18 ? (isEs ? "PICOS GEMELOS" : "TWIN SPIKES") : (isEs ? "PICO BLOQUEADO" : "LOCKED SPIKE"));
        reads.dh_gate.textContent = isEs
          ? `pico ${peakDh.toFixed(2)} · H₁(r_P,r_Q) = 4.58 (${tag})`
          : `peak ${peakDh.toFixed(2)} · H₁(r_P,r_Q) = 4.58 (${tag})`;
      }
    }

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? `Defecto plantado activo: sustituye T² (${kv.tSq.toFixed(4)}) por el proxy skyhook (${kv.tNaiveSq.toFixed(4)}), sustituye A (${aVal.toFixed(3)}) por el proxy monótono (${naiveA.toFixed(3)}), e ignora el pico Den Hartog (${peakDh.toFixed(2)}).`
          : `Planted defect active: substitutes skyhook proxy (${kv.tNaiveSq.toFixed(4)}) for Kelvin–Voigt T² (${kv.tSq.toFixed(4)}), replaces A (${aVal.toFixed(3)}) with monotone friction (${naiveA.toFixed(3)}), and ignores the Den Hartog peak (${peakDh.toFixed(2)}).`;
        statusEl.setAttribute("data-state", "defect");
      } else if (!kvPass || !ccPass || peakDh > 5.5) {
        statusEl.textContent = isEs
          ? `Alerta de paradoja: en r = ${r.toFixed(2)}, ζ = ${z1.toFixed(2)} da T² = ${kv.tSq.toFixed(4)}; un puerto ${ratioTag} da A = ${aVal.toFixed(3)} (Γ = ${gSign}${gammaVal.toFixed(2)}); absorbedor en ζ₂ = ${z2.toFixed(2)} alcanza pico ${peakDh.toFixed(2)} (cota √21 = 4.58).`
          : `Damping-paradox alert: at r = ${r.toFixed(2)}, ζ = ${z1.toFixed(2)} yields T² = ${kv.tSq.toFixed(4)}; single-port ${ratioTag} gives A = ${aVal.toFixed(3)} (Γ = ${gSign}${gammaVal.toFixed(2)}); absorber at ζ₂ = ${z2.toFixed(2)} hits peak ${peakDh.toFixed(2)} (√21 = 4.58 floor).`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Las tres compuertas en equilibrio: T² = ${kv.tSq.toFixed(4)} ≤ 0.25, acoplamiento crítico A = ${aVal.toFixed(3)} ≥ 0.75 (Γ = ${gSign}${gammaVal.toFixed(2)}), y pico Den Hartog ${peakDh.toFixed(2)} cerca de la cota √21 = 4.58.`
          : `All three gates balanced: T² = ${kv.tSq.toFixed(4)} ≤ 0.25, single-port coupling A = ${aVal.toFixed(3)} ≥ 0.75 (Γ = ${gSign}${gammaVal.toFixed(2)}), and Den Hartog peak ${peakDh.toFixed(2)} near the √21 = 4.58 floor.`;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [freqInput, z1Input, z2Input].forEach((el) => {
    if (el) el.addEventListener("input", render);
  });
  if (ccBtn) {
    ccBtn.addEventListener("click", () => {
      ccIdx = (ccIdx + 1) % CC_MODES.length;
      render();
    });
  }
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initImpedanceBraggSieve(root) {
  const zmInput = root.querySelector('[data-cs-input="slab_zm"]');
  const phInput = root.querySelector('[data-cs-input="phase_frac"]');
  const nInput = root.querySelector('[data-cs-input="bragg_n"]');
  const zbBtn = root.querySelector("[data-cs-zbmode]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const svgEl = root.querySelector(".tp-essay-svg");
  const statusEl = root.querySelector("[data-cs-status]");

  const qwCurve = root.querySelector("[data-ib-qw-curve]");
  const qwDot = root.querySelector("[data-ib-qw-dot]");
  const sbBand = root.querySelector("[data-ib-sb-band]");
  const tauCurve = root.querySelector("[data-ib-tau-curve]");
  const tauDot = root.querySelector("[data-ib-tau-dot]");
  const stokesLine = root.querySelector("[data-ib-stokes-line]");
  const braggCurve = root.querySelector("[data-ib-bragg-curve]");
  const braggDot = root.querySelector("[data-ib-bragg-dot]");

  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => {
    reads[el.getAttribute("data-cs-read")] = el;
  });

  const Z1 = 1.0;
  const Z2 = 9.0;
  const ZA = 1.0;
  const Z0 = 1.0;
  const T_FLOOR = 0.90;
  const T_CEIL = 0.05;
  const ZB_MODES = [
    { zb: 2.0, frac: "1/9" },
    { zb: 3.0, frac: "1/4" },
    { zb: 4.0, frac: "9/25" },
  ];
  let zbIdx = 0;
  let knockout = false;

  const clampNum = (raw, lo, hi, fb) => {
    if (raw === null || raw === undefined || String(raw).trim() === "") return fb;
    const v = Number(raw);
    if (!Number.isFinite(v)) return fb;
    return Math.min(hi, Math.max(lo, v));
  };

  const slabTrans = (zm, delta) => {
    const c = Math.cos(delta);
    const s = Math.sin(delta);
    const den = ((Z1 + Z2) * (Z1 + Z2)) * (c * c) + ((zm + (Z1 * Z2) / zm) ** 2) * (s * s);
    return (4.0 * Z1 * Z2) / den;
  };

  const floquetTau = (zb, delta) => {
    const s = Math.sin(delta);
    return 1.0 - (((ZA + zb) * (ZA + zb)) / (2.0 * ZA * zb)) * (s * s);
  };

  const braggTrans = (zb, nb, delta) => {
    const c = Math.cos(delta);
    const s = Math.sin(delta);
    const m00 = c * c - (ZA / zb) * (s * s);
    const m01i = (ZA + zb) * c * s;
    const m10i = (1.0 / ZA + 1.0 / zb) * c * s;
    const m11 = c * c - (zb / ZA) * (s * s);
    const tau = 0.5 * (m00 + m11);
    let uPrev = 0.0;
    let uCurr = 1.0;
    if (nb > 1) {
      for (let k = 1; k < nb; k += 1) {
        const uNext = 2.0 * tau * uCurr - uPrev;
        uPrev = uCurr;
        uCurr = uNext;
      }
    }
    const uN1 = nb === 1 ? 1.0 : uCurr;
    const uN2 = nb === 1 ? 0.0 : uPrev;
    const a00 = uN1 * m00 - uN2;
    const a11 = uN1 * m11 - uN2;
    const a01i = uN1 * m01i;
    const a10i = uN1 * m10i;
    const re = a00 + a11;
    const im = a01i / Z0 + a10i * Z0;
    return 4.0 / (re * re + im * im);
  };

  const stokesTrans = (zb, nb) => {
    const rS = ((zb - ZA) * (zb - ZA)) / ((ZA + zb) * (ZA + zb));
    return (1.0 - rS) / (1.0 + (2 * nb - 1) * rS);
  };

  function render() {
    const isEs = lang() === "es";
    if (svgEl) {
      const aria = svgEl.getAttribute(isEs ? "data-aria-es" : "data-aria-en");
      if (aria) svgEl.setAttribute("aria-label", aria);
    }
    const zm = clampNum(zmInput ? zmInput.value : 5.0, 0.5, 10.0, 5.0);
    const uPhase = clampNum(phInput ? phInput.value : 0.5, 0.0, 1.0, 0.5);
    const nb = Math.round(clampNum(nInput ? nInput.value : 4, 1, 8, 4));
    const zbCfg = ZB_MODES[zbIdx];
    const zb = zbCfg.zb;
    const delta = uPhase * Math.PI;

    // Zone 1: lossless slab T(delta)
    const tSlab = slabTrans(zm, delta);
    const rSlab = 1.0 - tSlab;
    const isArithQw = Math.abs(zm - 5.0) < 0.01 && Math.abs(uPhase - 0.5) < 0.01;
    const tShown = (knockout && isArithQw) ? 1.0 : tSlab;
    const qwPass = tSlab >= T_FLOOR;

    const qwPts = [];
    for (let i = 0; i <= 60; i += 1) {
      const u = i / 60.0;
      const qx = 32.0 + u * 228.0;
      const qy = 250.0 - slabTrans(zm, u * Math.PI) * 202.0;
      qwPts.push(`${qx.toFixed(1)},${qy.toFixed(1)}`);
    }
    if (qwCurve) {
      qwCurve.setAttribute("points", qwPts.join(" "));
      qwCurve.setAttribute("stroke", qwPass ? "var(--tp-verdigris)" : "var(--tp-prussian)");
    }
    if (qwDot) {
      qwDot.setAttribute("cx", (32.0 + uPhase * 228.0).toFixed(1));
      qwDot.setAttribute("cy", (250.0 - tShown * 202.0).toFixed(1));
      qwDot.setAttribute("fill", ((knockout && isArithQw) || !qwPass) ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    // Zone 2: Floquet half-trace tau(delta)
    const tauVal = floquetTau(zb, delta);
    const inStop = tauVal < -1.0;
    const hwU = Math.asin((zb - ZA) / (ZA + zb)) / Math.PI;
    if (sbBand) {
      sbBand.setAttribute("x", (304.0 + (0.5 - hwU) * 232.0).toFixed(1));
      sbBand.setAttribute("width", (2.0 * hwU * 232.0).toFixed(1));
    }
    const tauPts = [];
    for (let i = 0; i <= 48; i += 1) {
      const u = i / 48.0;
      const tv = Math.max(-2.2, floquetTau(zb, u * Math.PI));
      const tx = 304.0 + u * 232.0;
      const ty = 42.0 + ((1.2 - tv) / 3.4) * 86.0;
      tauPts.push(`${tx.toFixed(1)},${ty.toFixed(1)}`);
    }
    if (tauCurve) tauCurve.setAttribute("points", tauPts.join(" "));
    if (tauDot) {
      tauDot.setAttribute("cx", (304.0 + uPhase * 232.0).toFixed(1));
      tauDot.setAttribute("cy", (42.0 + ((1.2 - Math.max(-2.2, tauVal)) / 3.4) * 86.0).toFixed(1));
      tauDot.setAttribute("fill", inStop ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    // Zone 3: Bragg spectrum T_N(delta) vs incoherent Stokes
    const tBragg = braggTrans(zb, nb, delta);
    const tStokes = stokesTrans(zb, nb);
    const ratioSC = tBragg > 1e-12 ? (tStokes / tBragg) : 0.0;
    const braggPass = tBragg <= T_CEIL;

    const braggPts = [];
    for (let i = 0; i <= 60; i += 1) {
      const u = i / 60.0;
      const bx = 304.0 + u * 232.0;
      const by = 276.0 - Math.min(1.0, Math.max(0.0, braggTrans(zb, nb, u * Math.PI))) * 88.0;
      braggPts.push(`${bx.toFixed(1)},${by.toFixed(1)}`);
    }
    if (braggCurve) braggCurve.setAttribute("points", braggPts.join(" "));
    const ySt = 276.0 - tStokes * 88.0;
    if (stokesLine) {
      stokesLine.setAttribute("y1", ySt.toFixed(1));
      stokesLine.setAttribute("y2", ySt.toFixed(1));
    }
    if (braggDot) {
      const yDot = 276.0 - (knockout ? tStokes : tBragg) * 88.0;
      braggDot.setAttribute("cx", (304.0 + uPhase * 232.0).toFixed(1));
      braggDot.setAttribute("cy", yDot.toFixed(1));
      braggDot.setAttribute("fill", (knockout || !braggPass) ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    if (zbBtn) {
      zbBtn.setAttribute("data-cs-zbmode", String(zb));
      zbBtn.setAttribute("aria-pressed", String(zb > 2));
      zbBtn.textContent = isEs
        ? `Contraste Bragg: Z_B / Z_A = ${zb} (R_single = ${zbCfg.frac}) ⇄ Cambiar`
        : `Bragg Contrast: Z_B / Z_A = ${zb} (R_single = ${zbCfg.frac}) ⇄ Cycle`;
    }

    if (reads.slab_zm) {
      const tag = Math.abs(zm - 3.0) < 0.05
        ? (isEs ? " (media geom.)" : " (geom. mean)")
        : (Math.abs(zm - 5.0) < 0.05 ? (isEs ? " (media aritm.)" : " (arith. mean)") : "");
      reads.slab_zm.textContent = `${zm.toFixed(1)}${tag}`;
    }
    if (reads.phase_frac) {
      const pTag = Math.abs(uPhase - 0.5) < 0.01 ? " (λ/4)" : (Math.abs(uPhase - 1.0) < 0.01 ? " (λ/2)" : "");
      reads.phase_frac.textContent = `${uPhase.toFixed(2)} π${pTag}`;
    }
    if (reads.bragg_n) {
      reads.bragg_n.textContent = isEs ? `${nb} (${2 * nb} caras activas)` : `${nb} (${2 * nb} active faces)`;
    }

    if (reads.qw_svg) {
      reads.qw_svg.textContent = (knockout && isArithQw)
        ? (isEs ? `DEFECTO: asume T = 1.0000 (oculta ${tSlab.toFixed(4)})` : `DEFECT: assumes T = 1.0000 (hides ${tSlab.toFixed(4)})`)
        : `T = ${tSlab.toFixed(4)} · R = ${rSlab.toFixed(4)} (Z_m = ${zm.toFixed(1)})`;
    }
    if (reads.tau_svg) {
      const bTag = inStop ? (isEs ? "BANDA PROH." : "STOP BAND") : (isEs ? "BANDA PASO" : "PASS BAND");
      reads.tau_svg.textContent = `τ = ${tauVal.toFixed(3)} (${bTag} · Z_B/Z_A = ${zb})`;
    }
    if (reads.bragg_svg) {
      reads.bragg_svg.textContent = knockout
        ? (isEs ? `DEFECTO: Stokes = ${tStokes.toFixed(3)} (oculta ${tBragg.toFixed(4)})` : `DEFECT: Stokes = ${tStokes.toFixed(3)} (hides ${tBragg.toFixed(4)})`)
        : `T_${nb} = ${tBragg.toFixed(4)} · Stokes = ${tStokes.toFixed(3)} (${ratioSC.toFixed(2)}×)`;
    }

    if (reads.qw_gate) {
      if (knockout && isArithQw) {
        reads.qw_gate.textContent = isEs
          ? `T = 1.0000 ≥ 0.90 (FALSO PASE · real ${tSlab.toFixed(4)})`
          : `T = 1.0000 ≥ 0.90 (FALSE-PASS · true ${tSlab.toFixed(4)})`;
      } else {
        const pf = qwPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
        reads.qw_gate.textContent = `T = ${tSlab.toFixed(4)} ${qwPass ? "≥" : "<"} 0.90 (${pf} · R = ${(rSlab * 100).toFixed(2)}%)`;
      }
    }
    if (reads.tau_gate) {
      reads.tau_gate.textContent = inStop
        ? (isEs ? `τ = ${tauVal.toFixed(3)} < -1 (EN BANDA PROHIBIDA)` : `τ = ${tauVal.toFixed(3)} < -1 (IN STOP BAND)`)
        : (isEs ? `τ = ${tauVal.toFixed(3)} ≥ -1 (EN BANDA DE PASO)` : `τ = ${tauVal.toFixed(3)} ≥ -1 (IN PASS BAND)`);
    }
    if (reads.bragg_gate) {
      if (knockout) {
        reads.bragg_gate.textContent = isEs
          ? `Stokes = ${tStokes.toFixed(4)} (oculta coherente ${tBragg.toFixed(4)})`
          : `Stokes = ${tStokes.toFixed(4)} (hides coherent ${tBragg.toFixed(4)})`;
      } else {
        const pf = braggPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
        reads.bragg_gate.textContent = isEs
          ? `T_${nb} = ${tBragg.toFixed(4)} ${braggPass ? "≤" : ">"} 0.05 (${pf} · ${ratioSC.toFixed(2)}× frente a Stokes)`
          : `T_${nb} = ${tBragg.toFixed(4)} ${braggPass ? "≤" : ">"} 0.05 (${pf} · ${ratioSC.toFixed(2)}× vs Stokes)`;
      }
    }

    if (statusEl) {
      if (knockout) {
        if (isArithQw) {
          statusEl.textContent = isEs
            ? `Defecto plantado activo: la media aritmética Z_m = 5 finge ajuste perfecto en lugar de T = ${tSlab.toFixed(4)}, y el proxy incoherente de Stokes (${tStokes.toFixed(4)}) oculta la banda coherente T_${nb} = ${tBragg.toFixed(4)}.`
            : `Planted defect active: arithmetic-mean Z_m = 5 fakes zero reflection instead of T = ${tSlab.toFixed(4)}, and the incoherent Stokes proxy (${tStokes.toFixed(4)}) hides coherent Bragg T_${nb} = ${tBragg.toFixed(4)}.`;
        } else {
          statusEl.textContent = isEs
            ? `Defecto plantado activo (Compuerta 3): la lámina muestra su valor real T = ${tSlab.toFixed(4)} en Z_m = ${zm.toFixed(1)}, mientras el proxy incoherente de Stokes (${tStokes.toFixed(4)}) oculta la banda coherente T_${nb} = ${tBragg.toFixed(4)}.`
            : `Planted defect active (Gate 3): slab shows true T = ${tSlab.toFixed(4)} at Z_m = ${zm.toFixed(1)}, while the incoherent Stokes proxy (${tStokes.toFixed(4)}) hides coherent Bragg T_${nb} = ${tBragg.toFixed(4)}.`;
        }
        statusEl.setAttribute("data-state", "defect");
      } else if (!qwPass || !braggPass) {
        statusEl.textContent = isEs
          ? `Estado actual: lámina Z_m = ${zm.toFixed(1)} en ${uPhase.toFixed(2)}π da T = ${tSlab.toFixed(4)} (desnuda 0.3600); pila Bragg N = ${nb} (Z_B/Z_A = ${zb}) da T_${nb} = ${tBragg.toFixed(4)} frente a Stokes ${tStokes.toFixed(4)}.`
          : `Live readout: slab Z_m = ${zm.toFixed(1)} at ${uPhase.toFixed(2)}π yields T = ${tSlab.toFixed(4)} (bare 0.3600); Bragg stack N = ${nb} (Z_B/Z_A = ${zb}) yields T_${nb} = ${tBragg.toFixed(4)} vs. Stokes ${tStokes.toFixed(4)}.`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Ambas compuertas en régimen objetivo: lámina en T = ${tSlab.toFixed(4)} ≥ 0.90 y espejo Bragg en banda prohibida T_${nb} = ${tBragg.toFixed(4)} ≤ 0.05 (${ratioSC.toFixed(2)}× por debajo de Stokes).`
          : `Both gates in target regime: slab at T = ${tSlab.toFixed(4)} ≥ 0.90 and Bragg mirror in stop band T_${nb} = ${tBragg.toFixed(4)} ≤ 0.05 (${ratioSC.toFixed(2)}× below Stokes).`;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [zmInput, phInput, nInput].forEach((el) => {
    if (el) el.addEventListener("input", render);
  });
  if (zbBtn) {
    zbBtn.addEventListener("click", () => {
      zbIdx = (zbIdx + 1) % ZB_MODES.length;
      render();
    });
  }
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initTrustProvenanceDag(root) {
  const diaInput = root.querySelector('[data-cs-input="dia"]');
  const defectBtns = [...root.querySelectorAll("[data-cs-defect]")];
  const activeDefects = new Set();

  function render() {
    const isEs = document.documentElement.lang.toLowerCase().startsWith("es");
    const dia = Number(diaInput?.value || 120);
    const xi = 110;
    const cpore = xi - dia;
    const renkin = cpore > 0 ? Math.pow((xi - dia) / xi, 2) : 0;
    const amsden = Math.exp(-Math.PI * Math.pow((dia / 2 + 3.5) / (xi + 7.0), 2));

    const setText = (key, txt) => {
      const el = root.querySelector(`[data-cs-read="${key}"]`);
      if (el) el.textContent = txt;
    };
    setText("dia", `${dia} nm`);
    setText("renkin", `Renkin: ${renkin.toFixed(4)}`);
    setText("amsden", `Amsden: ${amsden.toFixed(4)}`);
    setText("cpore", `${cpore > 0 ? "+" : ""}${cpore} nm (${cpore > 0 ? (isEs ? "PASA" : "CLEARS") : (isEs ? "DETENIDO" : "STALLED")})`);

    const bRk = root.querySelector('[data-cs-bar="renkin"]');
    const bAm = root.querySelector('[data-cs-bar="amsden"]');
    if (bRk) bRk.setAttribute("width", (renkin * 260).toFixed(1));
    if (bAm) bAm.setAttribute("width", (amsden * 260).toFixed(1));

    const map = [
      ["grounding", "g1", "untagged_mesh"],
      ["negation", "g2", "dropped_negation"],
      ["coda", "g3", "omitted_coda_item"],
      ["chaina", "g4", "bovine_pka_leak"],
    ];
    let passCount = 0;
    for (const [gKey, rKey, defId] of map) {
      const ok = !activeDefects.has(defId);
      if (ok) passCount += 1;
      const box = root.querySelector(`[data-cs-gate="${gKey}"]`);
      const txt = root.querySelector(`[data-cs-read="${rKey}"]`);
      const color = ok ? "var(--tp-verdigris)" : "var(--tp-minium)";
      if (box) box.setAttribute("stroke", color);
      if (txt) {
        txt.setAttribute("fill", color);
        txt.textContent = ok ? "PASS" : "VETO";
      }
    }

    const allPass = passCount === 4;
    setText(
      "receipt",
      allPass
        ? (isEs ? "RECIBO COMPUESTO: PASS (4/4 compuertas)" : "COMPOSITE RECEIPT: PASS (4/4 gates)")
        : (isEs ? `RECIBO COMPUESTO: FAIL (${passCount}/4 compuertas — veto activo)` : `COMPOSITE RECEIPT: FAIL (${passCount}/4 gates — veto active)`)
    );
    const statusEl = root.querySelector("[data-cs-status]");
    if (statusEl) {
      statusEl.setAttribute("data-state", allPass ? "pass" : "defect");
      statusEl.textContent = allPass
        ? (isEs
          ? `4/4 compuertas limpias. Para d = ${dia} nm en ξ = 110 nm, Renkin = ${renkin.toFixed(4)} y Amsden = ${amsden.toFixed(4)} (c_poro = ${cpore} nm).`
          : `4/4 gates clean. At d = ${dia} nm in ξ = 110 nm, Renkin = ${renkin.toFixed(4)} vs. Amsden = ${amsden.toFixed(4)} (c_pore = ${cpore} nm).`)
        : (isEs
          ? `Veto determinista activo (${[...activeDefects].join(", ")}): el teorema provenance_gate_veto_monotone obliga a rechazar el cuadro hasta corregir cada falla.`
          : `Deterministic veto active (${[...activeDefects].join(", ")}): theorem provenance_gate_veto_monotone forces composite receipt failure until every fault is fixed.`);
    }
  }

  if (diaInput) diaInput.addEventListener("input", render);
  defectBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const d = btn.getAttribute("data-cs-defect");
      if (activeDefects.has(d)) activeDefects.delete(d);
      else activeDefects.add(d);
      btn.setAttribute("aria-pressed", String(activeDefects.has(d)));
      render();
    });
  });
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initBucklingSnapSieve(root) {
  const rlInput = root.querySelector('[data-cs-input="col_rl"]');
  const xiInput = root.querySelector('[data-cs-input="koiter_xi"]');
  const thInput = root.querySelector('[data-cs-input="arch_theta"]');
  const kBtn = root.querySelector("[data-cs-kmode]");
  const kmBtn = root.querySelector("[data-cs-koitermode]");
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const rgCurve = root.querySelector("[data-bs-rg-curve]");
  const rgDot = root.querySelector("[data-bs-rg-dot]");
  const kDot = root.querySelector("[data-bs-koiter-dot]");
  const archCurve = root.querySelector("[data-bs-arch-curve]");
  const archDot = root.querySelector("[data-bs-arch-dot]");
  const jumpLine = root.querySelector("[data-bs-jump-line]");

  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => {
    reads[el.getAttribute("data-cs-read")] = el;
  });

  const K_MODES = [
    { val: 0.5, labelEn: "Clamped–Clamped (K = 1/2)", labelEs: "Empotrada–Empotrada (K = 1/2)" },
    { val: 1.0, labelEn: "Pinned–Pinned (K = 1)", labelEs: "Articulada (K = 1)" },
    { val: 2.0, labelEn: "Free Cantilever (K = 2)", labelEs: "Voladizo Libre (K = 2)" },
  ];
  let kIdx = 1;
  let asymMode = false;
  let knockout = false;

  function clampNum(raw, lo, hi, fallback) {
    const s = raw == null ? "" : String(raw).trim();
    if (!s) return fallback;
    const v = Number(s);
    return Number.isFinite(v) ? Math.min(hi, Math.max(lo, v)) : fallback;
  }

  function solveKoiter(xi, isAsym) {
    if (xi <= 0) return 1.0;
    if (isAsym) {
      const b = 1.0 + 2.0 * xi;
      return b - Math.sqrt(b * b - 1.0);
    }
    let lo = 0.0;
    let hi = 1.0;
    for (let i = 0; i < 48; i += 1) {
      const mid = 0.5 * (lo + hi);
      if (4.0 * Math.pow(1.0 - mid, 3) > 27.0 * Math.pow(mid * xi, 2)) lo = mid;
      else hi = mid;
    }
    return 0.5 * (lo + hi);
  }

  function finiteArchLoad(u, th) {
    const qSh = u * (u - 1.0) * (u - 2.0);
    if (th <= 1e-6) return qSh;
    const s0 = Math.hypot(1.0, th);
    const su = Math.hypot(1.0, th * (1.0 - u));
    return (2.0 * qSh) / (su * s0 * (s0 + su));
  }

  function finiteArchPeak(th) {
    if (th <= 1e-6) {
      const uStar = 1.0 - 1.0 / Math.sqrt(3.0);
      return { uStar, qMax: 2.0 / (3.0 * Math.sqrt(3.0)), uLand: 1.0 + 2.0 / Math.sqrt(3.0) };
    }
    const logS0 = 0.5 * Math.log1p(th * th);
    const termPos = Math.expm1((2.0 / 3.0) * logS0);
    const termNeg = -Math.expm1(-(2.0 / 3.0) * logS0);
    const uStar = 1.0 - Math.sqrt(termPos) / th;
    const qMax = (2.0 / (th * th * th)) * Math.pow(termNeg, 1.5);
    let lo = 2.0;
    let hi = 2.5;
    for (let i = 0; i < 45; i += 1) {
      const mid = 0.5 * (lo + hi);
      if (finiteArchLoad(mid, th) < qMax) lo = mid;
      else hi = mid;
    }
    return { uStar, qMax, uLand: 0.5 * (lo + hi) };
  }

  function render() {
    const isEs = document.documentElement.lang.toLowerCase().startsWith("es");
    const rl = clampNum(rlInput?.value, 0.5, 2.2, 1.0);
    const xi = clampNum(xiInput?.value, 0.0, 0.2, 0.04);
    const th = clampNum(thInput?.value, 0.0, 0.4, 0.0);
    const kObj = K_MODES[kIdx];
    const kv = kObj.val;

    const pe = 1.0 / Math.pow(kv * rl, 2);
    const prg = pe / (1.0 + pe);
    const pNaiveMin = Math.min(1.0, 1.0 / (kv * rl));
    const pColShown = knockout ? pNaiveMin : prg;
    const colPass = pColShown >= 0.6;

    const lamExact = solveKoiter(xi, asymMode);
    const lamLin = Math.max(0.0, 1.0 - xi);
    const lamShown = knockout ? lamLin : lamExact;
    const koiterPass = lamShown >= 0.9;

    const pk = finiteArchPeak(th);
    const archSnaps = knockout ? false : (pk.qMax < 0.4);

    if (kBtn) {
      kBtn.textContent = isEs ? `Apoyo: ${kObj.labelEs} ⇄ Cambiar K` : `Support: ${kObj.labelEn} ⇄ Cycle K`;
      kBtn.setAttribute("data-cs-kmode", String(kv));
      kBtn.setAttribute("aria-pressed", String(kIdx !== 1));
    }
    if (kmBtn) {
      kmBtn.textContent = asymMode
        ? (isEs ? "Modo Koiter: Asimétrico 1/2 ⇄ Simétrico 2/3" : "Koiter Mode: Asymmetric 1/2-Power ⇄ Symmetric 2/3")
        : (isEs ? "Modo Koiter: Simétrico 2/3 ⇄ Asimétrico 1/2" : "Koiter Mode: Symmetric 2/3-Power ⇄ Asymmetric 1/2");
      kmBtn.setAttribute("data-cs-koitermode", asymMode ? "asym" : "sym");
      kmBtn.setAttribute("aria-pressed", String(asymMode));
    }

    // Update Zone 1 SVG curve & dot
    if (rgCurve) {
      const pts = [];
      for (let i = 0; i <= 54; i += 1) {
        const rv = 0.5 + (i / 54.0) * 1.7;
        const peV = 1.0 / Math.pow(kv * rv, 2);
        const yVal = knockout ? Math.min(1.0, 1.0 / (kv * rv)) : (peV / (1.0 + peV));
        const rx = 32.0 + ((rv - 0.5) / 1.7) * 228.0;
        const ry = 250.0 - (Math.min(1.1, yVal) / 1.1) * 202.0;
        pts.push(`${rx.toFixed(1)},${ry.toFixed(1)}`);
      }
      rgCurve.setAttribute("points", pts.join(" "));
    }
    if (rgDot) {
      const dx = 32.0 + ((rl - 0.5) / 1.7) * 228.0;
      const dy = 250.0 - (Math.min(1.1, pColShown) / 1.1) * 202.0;
      rgDot.setAttribute("cx", dx.toFixed(1));
      rgDot.setAttribute("cy", dy.toFixed(1));
      rgDot.setAttribute("fill", colPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }

    // Update Zone 2 Koiter dot
    if (kDot) {
      const kx = 304.0 + (xi / 0.2) * 232.0;
      const ky = 128.0 - lamShown * 86.0;
      kDot.setAttribute("cx", kx.toFixed(1));
      kDot.setAttribute("cy", ky.toFixed(1));
      kDot.setAttribute("fill", koiterPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }

    // Update Zone 3 Arch curve, jump line & peak dot (u in [0, 2.20] avoids flat-top clamping)
    const qToY = (qv) => 276.0 - ((Math.max(-0.45, Math.min(0.55, qv)) + 0.45) / 1.0) * 88.0;
    const uToX = (uv) => 304.0 + (Math.min(2.2, Math.max(0.0, uv)) / 2.2) * 232.0;
    if (archCurve) {
      const pts = [];
      for (let i = 0; i <= 60; i += 1) {
        const uv = (i / 60.0) * 2.2;
        const qv = finiteArchLoad(uv, th);
        pts.push(`${uToX(uv).toFixed(1)},${qToY(qv).toFixed(1)}`);
      }
      archCurve.setAttribute("points", pts.join(" "));
    }
    if (jumpLine) {
      const jy = qToY(pk.qMax).toFixed(1);
      jumpLine.setAttribute("x1", uToX(pk.uStar).toFixed(1));
      jumpLine.setAttribute("x2", uToX(pk.uLand).toFixed(1));
      jumpLine.setAttribute("y1", jy);
      jumpLine.setAttribute("y2", jy);
    }
    if (archDot) {
      archDot.setAttribute("cx", uToX(pk.uStar).toFixed(1));
      archDot.setAttribute("cy", qToY(pk.qMax).toFixed(1));
      archDot.setAttribute("fill", archSnaps ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    if (reads.col_rl) {
      const tag = Math.abs(rl - 1.0) < 0.01 ? (isEs ? " (cruce)" : " (crossover)") : (Math.abs(rl - 2.0) < 0.01 ? (isEs ? " (2L → 1/4)" : " (2L → 1/4)") : "");
      reads.col_rl.textContent = `${rl.toFixed(2)}${tag}`;
    }
    if (reads.koiter_xi) {
      reads.koiter_xi.textContent = `${xi.toFixed(4)} (${(xi * 100).toFixed(2)}%)`;
    }
    if (reads.arch_theta) {
      reads.arch_theta.textContent = th <= 1e-6
        ? (isEs ? "0.00 (límite somero)" : "0.00 (shallow limit)")
        : `${th.toFixed(2)} (${(Math.atan(th) * 180 / Math.PI).toFixed(1)}°)`;
    }

    if (reads.col_svg) {
      reads.col_svg.textContent = knockout
        ? (isEs ? `DEFECTO: lineal = ${pNaiveMin.toFixed(3)} (oculta ${prg.toFixed(3)})` : `DEFECT: naive = ${pNaiveMin.toFixed(3)} (hides ${prg.toFixed(3)})`)
        : `P_E = ${pe.toFixed(3)} · P_RG = ${prg.toFixed(3)} (K = ${kv}, r_L = ${rl.toFixed(1)})`;
    }
    if (reads.koiter_svg) {
      const mTag = asymMode ? (isEs ? "Asim 1/2" : "Asym 1/2") : (isEs ? "Sim 2/3" : "Sym 2/3");
      reads.koiter_svg.textContent = knockout
        ? (isEs ? `DEFECTO: 1 − ξ = ${lamLin.toFixed(4)} (oculta ${lamExact.toFixed(4)})` : `DEFECT: 1 − ξ = ${lamLin.toFixed(4)} (hides ${lamExact.toFixed(4)})`)
        : `λ_c = ${lamExact.toFixed(4)} (${mTag} · ξ = ${xi.toFixed(4)})`;
    }
    if (reads.arch_svg) {
      reads.arch_svg.textContent = knockout
        ? (isEs ? `DEFECTO: q_lin(1) = 2.000 (oculta ${pk.qMax.toFixed(4)})` : `DEFECT: q_lin(1) = 2.000 (hides ${pk.qMax.toFixed(4)})`)
        : `q_max = ${pk.qMax.toFixed(4)} · u_* = ${pk.uStar.toFixed(3)} (θ₀ = ${th.toFixed(2)})`;
    }

    if (reads.col_gate) {
      const pf = colPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
      reads.col_gate.textContent = knockout
        ? (isEs ? `Ingenuo = ${pNaiveMin.toFixed(3)} (${pf} · P_RG real ${prg.toFixed(3)})` : `Naive = ${pNaiveMin.toFixed(3)} (${pf} · true P_RG ${prg.toFixed(3)})`)
        : `P_RG = ${prg.toFixed(3)} ${colPass ? "≥" : "<"} 0.60 (${pf} · P_E = ${pe.toFixed(3)})`;
    }
    if (reads.koiter_gate) {
      const pf = koiterPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
      reads.koiter_gate.textContent = knockout
        ? (isEs ? `Lineal = ${lamLin.toFixed(4)} (${pf} · Koiter real ${lamExact.toFixed(4)})` : `Linear = ${lamLin.toFixed(4)} (${pf} · true Koiter ${lamExact.toFixed(4)})`)
        : `λ_c = ${lamExact.toFixed(4)} ${koiterPass ? "≥" : "<"} 0.90 (${pf} · ${isEs ? "lineal" : "linear"} ${lamLin.toFixed(4)})`;
    }
    if (reads.arch_gate) {
      reads.arch_gate.textContent = knockout
        ? (isEs ? `q_lin(1) = 2.000 > 0.40 (FALSO SEGURO · real ${pk.qMax.toFixed(4)})` : `q_lin(1) = 2.000 > 0.40 (FALSE SAFE · true ${pk.qMax.toFixed(4)})`)
        : (isEs ? `q_max = ${pk.qMax.toFixed(4)} < 0.40 (SALTA · u_land = ${pk.uLand.toFixed(3)})` : `q_max = ${pk.qMax.toFixed(4)} < 0.40 (SNAPS · u_land = ${pk.uLand.toFixed(3)})`);
    }

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? `Defecto lineal activo: las reglas ingenuas ocultan P_RG = ${prg.toFixed(3)}, Koiter λ_c = ${lamExact.toFixed(4)} y el precipicio real q_max = ${pk.qMax.toFixed(4)} < 0.40.`
          : `Planted linear defect active: naive rules hide true P_RG = ${prg.toFixed(3)}, Koiter λ_c = ${lamExact.toFixed(4)}, and the snap cliff q_max = ${pk.qMax.toFixed(4)} < 0.40.`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Lectura en vivo: columna K = ${kv}, r_L = ${rl.toFixed(2)} da P_RG = ${prg.toFixed(3)}; Koiter en ξ = ${(xi * 100).toFixed(2)}% da λ_c = ${lamExact.toFixed(4)}; arco en θ₀ = ${th.toFixed(2)} salta en q_max = ${pk.qMax.toFixed(4)}.`
          : `Live readout: column K = ${kv}, r_L = ${rl.toFixed(2)} yields P_RG = ${prg.toFixed(3)}; Koiter at ξ = ${(xi * 100).toFixed(2)}% yields λ_c = ${lamExact.toFixed(4)}; arch at θ₀ = ${th.toFixed(2)} snaps at q_max = ${pk.qMax.toFixed(4)}.`;
        statusEl.setAttribute("data-state", (colPass && koiterPass) ? "pass" : "defect");
      }
    }
  }

  [rlInput, xiInput, thInput].forEach((el) => {
    if (el) el.addEventListener("input", render);
  });
  if (kBtn) {
    kBtn.addEventListener("click", () => {
      kIdx = (kIdx + 1) % K_MODES.length;
      render();
    });
  }
  if (kmBtn) {
    kmBtn.addEventListener("click", () => {
      asymMode = !asymMode;
      render();
    });
  }
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

/** ES.20: solve four tube rows from the heat balance; also returns each row's tube temperatures. */
export function solveCoolerRows(ntu, r, steps = 400) {
  const k = -Math.expm1(-ntu / 4);
  const a = (r * k) / steps;
  let air = new Array(steps + 1).fill(0);
  let t = 1;
  const rows = [];
  for (let row = 0; row < 4; row += 1) {
    const tube = new Array(steps + 1).fill(0);
    let prev = -1;
    for (let j = 0; j <= steps; j += 1) {
      const i = row % 2 === 0 ? j : steps - j;
      if (prev >= 0) t = (t * (1 + a / 2) - (a * (air[prev] + air[i])) / 2) / (1 - a / 2);
      tube[i] = t;
      prev = i;
    }
    rows.push(tube);
    air = air.map((g, i) => (1 - k) * g + k * tube[i]);
  }
  const mean = (air.reduce((x, y) => x + y, 0) - (air[0] + air[steps]) / 2) / steps;
  return { share: mean / t, rows: rows.map((tube) => tube.map((v) => v / t)) };
}

export function coolerFormulaShare(ntu, r, packaged = false) {
  const k = -Math.expm1(-ntu / 4);
  const u = 1 - k / 2;
  const e = Math.exp(2 * k * r);
  const middle = packaged ? 1 - (r / 8) * k * u * e : (1 - 2 * r * k * u) * e;
  const xi = (k / 2) * (1 - k / 2 + (k * k) / 4) + k * u * middle + e * e * u * u * u;
  return (1 - 1 / xi) / r;
}

function initCoolerRows(root) {
  const ntuInput = root.querySelector('[data-cs-input="ntu"]');
  const ratioInput = root.querySelector('[data-cs-input="ratio"]');
  const read = (key, txt) => {
    const el = root.querySelector(`[data-cs-read="${key}"]`);
    if (el) el.textContent = txt;
  };
  const pct = (v) => `${(v * 100).toFixed(2)}%`;
  const yOf = (v) => 220 - 190 * v;

  function render() {
    const isEs = lang() === "es";
    const ntu = Number(ntuInput.value);
    const r = Number(ratioInput.value);
    const sol = solveCoolerRows(ntu, r);
    const right = coolerFormulaShare(ntu, r);
    const pack = coolerFormulaShare(ntu, r, true);
    read("ntu", ntu.toFixed(1));
    read("ratio", r.toFixed(2));
    read("solved", pct(sol.share));
    read("right", pct(right));
    read("package", pct(pack));
    // Labels sit at the right-hand end of each line, pushed apart when lines are close.
    const ends = sol.rows.map((tube, i) => ({ i: i + 1, y: yOf(tube[tube.length - 1]) + 4 })).sort((p, q) => p.y - q.y);
    for (let j = 1; j < ends.length; j += 1) ends[j].y = Math.max(ends[j].y, ends[j - 1].y + 14);
    const over = Math.max(0, ends[ends.length - 1].y - 224);
    ends.forEach(({ i, y }) => root.querySelector(`[data-cr-label="${i}"]`).setAttribute("y", (y - over).toFixed(1)));
    sol.rows.forEach((tube, i) => {
      const pts = tube.filter((_, j) => j % 10 === 0).map((v, j) => `${(54 + 9.4 * j).toFixed(1)},${yOf(v).toFixed(1)}`);
      root.querySelector(`[data-cr-row="${i + 1}"]`).setAttribute("points", pts.join(" "));
    });
    const airY = yOf(sol.share);
    const airLine = root.querySelector("[data-cr-air]");
    airLine.setAttribute("y1", airY.toFixed(1));
    airLine.setAttribute("y2", airY.toFixed(1));
    root.querySelector("[data-cr-airlabel]").setAttribute("y", (airY > 200 ? airY - 7 : airY + 16).toFixed(1));
    const status = root.querySelector("[data-cs-status]");
    const gap = Math.abs(pack - sol.share) * 100;
    status.setAttribute("data-state", gap < 1 ? "pass" : "defect");
    const matches = Math.abs(right - sol.share) < 5e-5;
    const tailEs = matches ? " La corregida coincide." : " La corregida no coincide.";
    const tailEn = matches ? " The corrected one matches." : " The corrected one does not match.";
    status.textContent = isEs
      ? `La fórmula del paquete se aparta ${gap.toFixed(1)} puntos del cálculo fila por fila.${tailEs}`
      : `The package formula is ${gap.toFixed(1)} points away from the row-by-row solution.${tailEn}`;
  }

  [ntuInput, ratioInput].forEach((el) => el.addEventListener("input", render));
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

/** ES.21: one half hour of the sky as [direction, height in tenths of a degree, received] triples. */
export function readSky(text) {
  return text.split("|").map((half) => {
    const v = half.split(",").map(Number);
    return Array.from({ length: v.length / 3 }, (_, i) => v.slice(3 * i, 3 * i + 3));
  });
}

function initGpsSky(root) {
  const sky = readSky(root.getAttribute("data-gs-sky"));
  const input = root.querySelector('[data-cs-input="time"]');
  const button = root.querySelector("[data-gs-old]");
  const layer = root.querySelector("[data-gs-dots]");
  const dots = sky[0].map(() => {
    const c = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    c.setAttribute("r", "6");
    c.setAttribute("stroke-width", "2.4");
    layer.appendChild(c);
    return c;
  });
  let old = false;
  const read = (key, txt) => {
    root.querySelector(`[data-cs-read="${key}"]`).textContent = txt;
  };

  function render() {
    const isEs = lang() === "es";
    const now = sky[Number(input.value)];
    const heard = now.filter((s) => s[2] === 1).length;
    const up = now.filter((s) => s[1] > 0).length;
    now.forEach(([az, tenths, got], i) => {
      const c = dots[i];
      const far = 120 * (1 - Math.abs(tenths) / 900);
      const turn = (az * Math.PI) / 180;
      c.setAttribute("cx", (170 + far * Math.sin(turn)).toFixed(1));
      c.setAttribute("cy", (150 - far * Math.cos(turn)).toFixed(1));
      c.setAttribute("visibility", tenths > 0 || old ? "visible" : "hidden");
      c.setAttribute("fill", got ? "var(--tp-verdigris)" : "var(--tp-vellum)");
      c.setAttribute("stroke", tenths > 0 ? "var(--tp-verdigris)" : "var(--tp-minium)");
      c.setAttribute("stroke-dasharray", tenths > 0 ? "none" : "3.2 3.1");
    });
    const mins = Number(input.value) * 30;
    const time = `${String(Math.floor(mins / 60)).padStart(2, "0")}:${mins % 60 ? "30" : "00"}`;
    read("time", time);
    input.setAttribute("aria-valuetext", time);
    read("heard", String(heard));
    read("right", String(up));
    read("package", String(now.length));
    button.setAttribute("aria-pressed", String(old));
    const status = root.querySelector("[data-cs-status]");
    status.setAttribute("data-state", old ? "defect" : "pass");
    if (old) {
      status.textContent = isEs
        ? `La fórmula del paquete pone ${now.length} satélites en el cielo. ${now.length - up} están en realidad bajo el horizonte y el receptor no escuchó ninguno de ellos.`
        : `The package's formula puts ${now.length} satellites in the sky. ${now.length - up} are really below the horizon, and the receiver heard none of them.`;
    } else {
      status.textContent = isEs
        ? `La fórmula corregida pone ${up} satélites en el cielo. El receptor escuchó ${heard} de ellos.`
        : `The corrected formula puts ${up} satellites in the sky. The receiver heard ${heard} of them.`;
    }
  }

  input.addEventListener("input", render);
  button.addEventListener("click", () => {
    old = !old;
    render();
  });
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

/** ES.22: air pressure in hPa at a height, by the formula or as coded in meteorology-conversion 1.0.3. */
export function airPressure(height, celsius, coded) {
  return 1013.25 * (1 - (0.0065 * height) / (celsius + (coded ? -273.15 : 273.15))) ** (9.807 / (0.0065 * 287));
}

function pressGroup(root, attr, onPick) {
  const all = [...root.querySelectorAll(`[${attr}]`)];
  all.forEach((b) => b.addEventListener("click", () => {
    all.forEach((o) => o.setAttribute("aria-pressed", String(o === b)));
    onPick(b.getAttribute(attr));
  }));
}

const SAFE_SWIPE_MAP_BASES = ["../../images/maps/", "../../../images/maps/"];
const SAFE_SWIPE_PLACES = { june: "june", mexico: "mexico" };
const SAFE_SWIPE_LAYERS = { pm: "pm", et: "et" };
const SWIPE_VERSION_HEX_RE = /^[0-9a-f]{1,12}$/;

export function sanitizeSwipeMapVersion(raw) {
  if (typeof raw !== "string") return "";
  const trimmed = raw.trim();
  if (!SWIPE_VERSION_HEX_RE.test(trimmed)) return "";
  const parsed = Number.parseInt(trimmed, 16);
  if (!Number.isSafeInteger(parsed) || parsed < 0) return "";
  const padLen = Math.min(12, Math.max(1, trimmed.length));
  return parsed.toString(16).padStart(padLen, "0");
}

export function buildSwipeMapImageHref(rawBase, rawPlace, rawLayer, index, rawVersion) {
  const cleanBase = typeof rawBase === "string" ? rawBase.replace(/[^/]*$/, "") : "";
  const safeBase = SAFE_SWIPE_MAP_BASES.find((p) => p === cleanBase);
  const safePlace = typeof rawPlace === "string" && Object.hasOwn(SAFE_SWIPE_PLACES, rawPlace)
    ? SAFE_SWIPE_PLACES[rawPlace]
    : "";
  const safeLayer = typeof rawLayer === "string" && Object.hasOwn(SAFE_SWIPE_LAYERS, rawLayer)
    ? SAFE_SWIPE_LAYERS[rawLayer]
    : "";
  const safeIndex = index === 0 ? "0" : index === 1 ? "1" : "";
  if (!safeBase || !safePlace || !safeLayer || !safeIndex) return "";
  const safeVersion = sanitizeSwipeMapVersion(rawVersion);
  return safeVersion
    ? `${safeBase}${safePlace}-${safeLayer}${safeIndex}.png?v=${safeVersion}`
    : `${safeBase}${safePlace}-${safeLayer}${safeIndex}.png`;
}

function initSwipeMap(root) {
  const svg = root.querySelector(".tp-swipe-svg");
  const range = root.querySelector("[data-sw-range]");
  const imgs = [0, 1].map((i) => root.querySelector(`[data-sw-img="${i}"]`));
  const pin = root.querySelector("[data-sw-pin]");
  const say = root.querySelector("[data-sw-read]");
  const rawBase = (imgs[0].getAttribute("href") || "").replace(/[^/]*$/, "");
  const base = SAFE_SWIPE_MAP_BASES.find((p) => p === rawBase) || "../../images/maps/";
  const version = sanitizeSwipeMapVersion(root.getAttribute("data-v"));
  const dates = { june: ["ECOSTRESS, June 11, 2026.", "ECOSTRESS, 11 de junio de 2026."], mexico: ["ECOSTRESS, November 27, 2019.", "ECOSTRESS, 27 de noviembre de 2019."] };
  const tops = { june: { pm: 8, et: 5 }, mexico: { pm: 6, et: 5 } };
  let place = "june";
  let layer = "pm";
  let spot = null;
  let grid = null;
  let asked = false;

  // Text the page's own language switch also reads, so it never goes stale.
  const put = (el, en, es) => {
    el.setAttribute("data-en", en);
    el.setAttribute("data-es", es);
    el.textContent = lang() === "es" ? es : en;
  };
  const cut = (percent) => {
    const p = Math.max(0, Math.min(100, percent));
    const x = p * 4.8;
    root.querySelector("[data-sw-clip]").setAttribute("x", x.toFixed(1));
    root.querySelector("[data-sw-clip]").setAttribute("width", (480 - x).toFixed(1));
    root.querySelector("[data-sw-seam]").setAttribute("transform", `translate(${x.toFixed(1)} 0)`);
    range.value = String(Math.round(p));
    const isEs = lang() === "es";
    range.setAttribute("aria-valuetext", isEs ? `${Math.round(p)} % como se publicó` : `${Math.round(p)}% as published`);
  };
  const load = () => {
    imgs.forEach((im, i) => {
      const href = buildSwipeMapImageHref(base, place, layer, i, version);
      if (href) im.setAttribute("href", href);
    });
    const top = tops[place][layer];
    put(root.querySelector("[data-sw-top]"), `${top} mm a day or more`, `${top} mm al día o más`);
    put(root.querySelector("[data-sw-date]"), ...dates[place]);
  };
  async function read() {
    if (!spot) return;
    const [c, r] = spot;
    pin.setAttribute("transform", `translate(${c * 12 + 6} ${r * 12 + 6})`);
    pin.setAttribute("visibility", "visible");
    if (!grid) {
      if (asked) return;
      asked = true;
      try {
        const gridUrl = version ? `${base}grid.json?v=${version}` : `${base}grid.json`;
        const res = await fetch(gridUrl);
        if (!res.ok) throw new Error(String(res.status));
        grid = await res.json();
      } catch {
        asked = false;
        put(say, "The numbers did not load. Tap again to retry.", "Los números no cargaron. Toca otra vez para reintentar.");
        return;
      }
    }
    const [h, pm0, pm1, et0, et1, ta] = grid[place].cells[spot[1] * 40 + spot[0]];
    if (pm0 === undefined) {
      put(say, `Height: about ${h} m.\nCloud, water or no data here.`, `Altura: unos ${h} m.\nAquí hay nube, agua o faltan datos.`);
      return;
    }
    const [was, now] = (layer === "pm" ? [pm0, pm1] : [et0, et1]).map((v) => (v / 100).toFixed(1));
    const [good, bad] = [false, true].map((coded) => Math.round(airPressure(h, ta / 10, coded)));
    put(say,
      `Height: about ${h} m.\nAir pressure: ${good} hPa by the formula, ${bad} in the code.\nWater: ${was} mm a day as published, ${now} with the code corrected.`,
      `Altura: unos ${h} m.\nPresión del aire: ${good} hPa según la fórmula, ${bad} en el código.\nAgua: ${was} mm al día como se publicó, ${now} con el código corregido.`);
  }

  const at = (ev) => {
    const b = svg.getBoundingClientRect();
    return [((ev.clientX - b.left) / b.width) * 480, ((ev.clientY - b.top) / b.height) * 480];
  };
  let dragging = false;
  let moved = false;
  let start = 0;
  svg.addEventListener("pointerdown", (ev) => {
    start = ev.clientX;
    moved = false;
    dragging = Math.abs(at(ev)[0] - Number(range.value) * 4.8) < 22;
    if (dragging) svg.setPointerCapture(ev.pointerId);
  });
  svg.addEventListener("pointermove", (ev) => {
    // A press on the seam that does not move is a tap on the map.
    if (Math.abs(ev.clientX - start) > 4) moved = true;
    if (dragging && moved) cut(at(ev)[0] / 4.8);
  });
  svg.addEventListener("pointercancel", () => { dragging = false; });
  svg.addEventListener("pointerup", (ev) => {
    if (!dragging || !moved) {
      spot = at(ev).map((v) => Math.max(0, Math.min(39, Math.floor(v / 12))));
      read();
    }
    dragging = false;
  });
  svg.addEventListener("keydown", (ev) => {
    const step = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[ev.key];
    if (!step) return;
    ev.preventDefault();
    spot = spot ? spot.map((v, i) => Math.max(0, Math.min(39, v + step[i]))) : [20, 20];
    read();
  });
  range.addEventListener("input", () => cut(Number(range.value)));
  pressGroup(root, "data-sw-place", (v) => {
    if (!Object.hasOwn(SAFE_SWIPE_PLACES, v)) return;
    place = SAFE_SWIPE_PLACES[v];
    load();
    read();
  });
  pressGroup(root, "data-sw-layer", (v) => {
    if (!Object.hasOwn(SAFE_SWIPE_LAYERS, v)) return;
    layer = SAFE_SWIPE_LAYERS[v];
    load();
    read();
  });
  window.addEventListener("tp-lang-change", () => cut(Number(range.value)));
  root.setAttribute("data-cs-ready", "true");
  cut(50);
}

function initWaterBands(root) {
  const rows = JSON.parse(root.getAttribute("data-wb"));
  const bars = root.querySelector("[data-wb-bars]");
  const status = root.querySelector("[data-cs-status]");
  const chart = root.querySelector("[data-wb-svg]");
  let scene = "june";
  let col = 1;
  const make = (tag, attrs, text) => {
    const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
    Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, String(v)));
    if (text) el.textContent = text;
    bars.appendChild(el);
  };

  function render() {
    const isEs = lang() === "es";
    const now = rows[scene];
    bars.replaceChildren();
    now.forEach((row, i) => {
      const y = 48 + i * 39;
      const drop = Math.abs(row[col]);
      const name = row[0] || (isEs ? "Nivel del mar" : "Sea level");
      make("text", { x: 140, y: y + 20, "text-anchor": "end", fill: "var(--tp-ink)", "font-size": 14 }, name);
      make("rect", { x: 150, y, width: (drop * 7).toFixed(1), height: 28, fill: col === 1 ? "var(--tp-minium)" : "var(--tp-prussian)" });
      make("text", { x: 158 + drop * 7, y: y + 20, fill: "var(--tp-ink)", "font-size": 14, "font-weight": 700 }, `${Math.round(drop)}%`);
    });
    const most = now.reduce((a, b) => (Math.abs(b[col]) > Math.abs(a[col]) ? b : a));
    const top = Math.round(Math.abs(most[col]));
    const each = now.map((row) => `${row[0] || (isEs ? "Nivel del mar" : "Sea level")}: ${Math.round(Math.abs(row[col]))}%`).join(", ");
    chart.setAttribute("aria-label", (isEs ? "Cuánta agua menos con el código corregido. " : "How much less water with the code corrected. ") + each);
    const less = most === now[now.length - 1] ? "" : isEs ? " Más arriba cambia menos." : " Higher up it changes less.";
    status.setAttribute("data-state", scene === "coast" ? "pass" : "defect");
    if (scene === "coast") {
      status.textContent = isEs
        ? `En la costa casi nada cambia: ${top} por ciento menos agua.`
        : `At the coast almost nothing changes: ${top} percent less water.`;
    } else {
      status.textContent = isEs
        ? `El mayor cambio está entre ${most[0].replace("–", " y ")}: ${top} por ciento menos agua con el código corregido.${less}`
        : `The biggest change is between ${most[0].replace("–", " and ")}: ${top} percent less water with the code corrected.${less}`;
    }
  }
  pressGroup(root, "data-wb-scene", (v) => { scene = v; render(); });
  pressGroup(root, "data-wb-layer", (v) => { col = Number(v); render(); });
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initFractureFatigueSieve(root) {
  const rInput = root.querySelector('[data-cs-input="notch_r"]');
  const betaInput = root.querySelector('[data-cs-input="size_beta"]');
  const sInput = root.querySelector('[data-cs-input="paris_s"]');
  const uInput = root.querySelector('[data-cs-input="fed_u"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const ktCurve = root.querySelector("[data-ff-kt-curve]");
  const ktDot = root.querySelector("[data-ff-kt-dot]");
  const bzDot = root.querySelector("[data-ff-bz-dot]");
  const parisCurve = root.querySelector("[data-ff-paris-curve]");
  const parisDot = root.querySelector("[data-ff-paris-dot]");

  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => {
    reads[el.getAttribute("data-cs-read")] = el;
  });

  let knockout = false;

  function clampNum(raw, lo, hi, fallback) {
    const s = raw == null ? "" : String(raw).trim();
    if (!s) return fallback;
    const v = Number(s);
    return Number.isFinite(v) ? Math.min(hi, Math.max(lo, v)) : fallback;
  }

  function feddersenY(u) {
    if (u <= 0) return 1.0;
    const c = Math.cos(0.5 * Math.PI * Math.min(0.70, u));
    return Math.sqrt(1.0 / c);
  }

  function integrateParisM4(uMax, sScale) {
    // Log-space composite Simpson over x = ln(a) from a_i = 0.10 to a_c = 1.00 (400 even steps)
    const ai = 0.10;
    const ac = 1.00;
    const n = 400;
    const x0 = Math.log(ai);
    const x1 = Math.log(ac);
    const h = (x1 - x0) / n;
    const f = (x) => {
      const a = Math.exp(x);
      const u = uMax > 0 ? uMax * (a / ac) : 0.0;
      const y = feddersenY(u);
      return Math.exp(-x) / Math.pow(y, 4);
    };
    let acc = f(x0) + f(x1);
    for (let k = 1; k < n; k += 1) {
      acc += (k % 2 === 1 ? 4.0 : 2.0) * f(x0 + k * h);
    }
    return ((acc * h) / 3.0) / Math.pow(sScale, 4);
  }

  function render() {
    const isEs = document.documentElement.lang.toLowerCase().startsWith("es");
    const r = clampNum(rInput?.value, 0.5, 8.0, 4.0);
    const beta = clampNum(betaInput?.value, 0.25, 15.0, 1.0);
    const s = clampNum(sInput?.value, 0.80, 2.00, 1.25);
    const uMax = clampNum(uInput?.value, 0.00, 0.70, 0.00);

    const ktExact = 1.0 + 2.0 * r;
    const ktShown = knockout ? 1.0 : ktExact;
    const peakExact = 0.20 * ktExact;
    const peakShown = 0.20 * ktShown;
    const ktPass = peakShown <= 1.0 + 1e-12;

    const bzExact = 1.0 / Math.sqrt(1.0 + beta);
    const bzNaive = Math.min(1.0, 1.0 / Math.sqrt(beta));
    const bzShown = knockout ? bzNaive : bzExact;
    const bzDropPct = (bzExact / bzNaive - 1.0) * 100.0;
    const bzPass = bzShown >= 0.80 - 1e-12;

    const nfExact = integrateParisM4(uMax, s);
    const relExact = nfExact / 9.0;
    const relLin = 1.0 / s;
    const relShown = knockout ? relLin : relExact;
    const parisPass = relShown >= 0.50 - 1e-12;

    // Zone 1 curve & dot
    if (ktCurve) {
      const pts = [];
      for (let i = 0; i <= 30; i += 1) {
        const rv = 0.5 + (i / 30.0) * 7.5;
        const kx = 32.0 + ((rv - 0.5) / 7.5) * 228.0;
        const ky = 250.0 - ((knockout ? 1.0 : (1.0 + 2.0 * rv)) / 18.0) * 202.0;
        pts.push(`${kx.toFixed(1)},${ky.toFixed(1)}`);
      }
      ktCurve.setAttribute("points", pts.join(" "));
    }
    if (ktDot) {
      const kx = 32.0 + ((r - 0.5) / 7.5) * 228.0;
      const ky = 250.0 - (ktShown / 18.0) * 202.0;
      ktDot.setAttribute("cx", kx.toFixed(1));
      ktDot.setAttribute("cy", ky.toFixed(1));
      ktDot.setAttribute("fill", ktPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }

    // Zone 2 Bažant dot (log10 beta in [-1, log10(16)])
    if (bzDot) {
      const logFrac = (Math.log10(beta) - (-1.0)) / (Math.log10(16.0) - (-1.0));
      const bx = 304.0 + Math.min(1.0, Math.max(0.0, logFrac)) * 232.0;
      const by = 128.0 - bzShown * 82.0;
      bzDot.setAttribute("cx", bx.toFixed(1));
      bzDot.setAttribute("cy", by.toFixed(1));
      bzDot.setAttribute("fill", bzPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }

    // Zone 3 Paris curve & dot
    const fedScale = integrateParisM4(uMax, 1.0) / 9.0;
    if (parisCurve) {
      const pts = [];
      for (let i = 0; i <= 48; i += 1) {
        const sv = 0.80 + (i / 48.0) * 1.20;
        const px = 304.0 + ((sv - 0.80) / 1.20) * 232.0;
        const lv = knockout ? Math.min(1.20, 1.0 / sv) : Math.min(1.20, fedScale / Math.pow(sv, 4));
        const py = 276.0 - (lv / 1.20) * 88.0;
        pts.push(`${px.toFixed(1)},${py.toFixed(1)}`);
      }
      parisCurve.setAttribute("points", pts.join(" "));
    }
    if (parisDot) {
      const px = 304.0 + ((s - 0.80) / 1.20) * 232.0;
      const py = 276.0 - (Math.min(1.20, relShown) / 1.20) * 88.0;
      parisDot.setAttribute("cx", px.toFixed(1));
      parisDot.setAttribute("cy", py.toFixed(1));
      parisDot.setAttribute("fill", parisPass ? "var(--tp-verdigris)" : "var(--tp-minium)");
    }

    if (reads.notch_r) {
      const tag = Math.abs(r - 1.0) < 0.01 ? (isEs ? " (círculo Kirsch)" : " (Kirsch circle)") : (Math.abs(r - 4.0) < 0.01 ? (isEs ? " (muesca 4:1)" : " (4:1 notch)") : "");
      reads.notch_r.textContent = `${r.toFixed(1)}${tag}`;
    }
    if (reads.size_beta) {
      const tag = Math.abs(beta - 1.0) < 0.01 ? (isEs ? " (cruce)" : " (crossover)") : "";
      reads.size_beta.textContent = `${beta.toFixed(2)}${tag}`;
    }
    if (reads.paris_s) {
      const pctLoad = Math.round((s - 1.0) * 100);
      const tag = pctLoad === 0 ? "" : (isEs ? ` (${pctLoad > 0 ? "+" : ""}${pctLoad}% carga)` : ` (${pctLoad > 0 ? "+" : ""}${pctLoad}% load)`);
      reads.paris_s.textContent = `${s.toFixed(2)}${tag}`;
    }
    if (reads.fed_u) {
      reads.fed_u.textContent = uMax <= 1e-6
        ? (isEs ? "0.00 (placa infinita)" : "0.00 (infinite plate)")
        : `${uMax.toFixed(2)} (Y = ${feddersenY(uMax).toFixed(3)})`;
    }

    if (reads.kt_svg) {
      reads.kt_svg.textContent = knockout
        ? (isEs ? `DEFECTO: K_t = 1.00 (oculta ${peakExact.toFixed(2)})` : `DEFECT: K_t = 1.00 (hides ${peakExact.toFixed(2)})`)
        : `K_t = ${ktExact.toFixed(2)} · σ_max/σ_u = ${peakExact.toFixed(2)} (r = ${r.toFixed(1)})`;
    }
    if (reads.bz_svg) {
      const bzDropStr = `${bzDropPct < 0 ? "−" : ""}${Math.abs(bzDropPct).toFixed(1)}%`;
      reads.bz_svg.textContent = knockout
        ? (isEs ? `DEFECTO: ingenua = ${bzNaive.toFixed(4)} (oculta ${bzExact.toFixed(4)})` : `DEFECT: naive = ${bzNaive.toFixed(4)} (hides ${bzExact.toFixed(4)})`)
        : `σ_N/f₀ = ${bzExact.toFixed(4)} (β = ${beta.toFixed(2)} · ${bzDropStr} vs min)`;
    }
    if (reads.paris_svg) {
      reads.paris_svg.textContent = knockout
        ? (isEs ? `DEFECTO: 1/s = ${(relLin * 100).toFixed(2)}% (oculta ${(relExact * 100).toFixed(2)}%)` : `DEFECT: 1/s = ${(relLin * 100).toFixed(2)}% (hides ${(relExact * 100).toFixed(2)}%)`)
        : `${isEs ? "Vida" : "Life"} = ${(relExact * 100).toFixed(2)}% (s = ${s.toFixed(2)} · 2a_c/W = ${uMax.toFixed(2)})`;
    }

    if (reads.kt_gate) {
      const pf = ktPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
      reads.kt_gate.textContent = knockout
        ? (isEs ? `Nominal 0.20 (${pf} · pico real ${peakExact.toFixed(2)})` : `Nominal 0.20 (${pf} · true peak ${peakExact.toFixed(2)})`)
        : `${peakExact.toFixed(2)} ${ktPass ? "≤" : ">"} 1.00 (${pf} · K_t = ${ktExact.toFixed(1)})`;
    }
    if (reads.bz_gate) {
      const pf = bzPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
      reads.bz_gate.textContent = knockout
        ? (isEs ? `Ingenua ${bzNaive.toFixed(4)} (${pf} · real ${bzExact.toFixed(4)})` : `Naive ${bzNaive.toFixed(4)} (${pf} · true ${bzExact.toFixed(4)})`)
        : `${bzExact.toFixed(4)} ${bzPass ? "≥" : "<"} 0.80 (${pf} · ${isEs ? "ingenua" : "naive"} ${bzNaive.toFixed(4)})`;
    }
    if (reads.paris_gate) {
      const pf = parisPass ? (isEs ? "PASA" : "PASS") : (isEs ? "FALLA" : "FAIL");
      reads.paris_gate.textContent = knockout
        ? (isEs ? `Lineal ${(relLin * 100).toFixed(2)}% (${pf} · real ${(relExact * 100).toFixed(2)}%)` : `Linear ${(relLin * 100).toFixed(2)}% (${pf} · true ${(relExact * 100).toFixed(2)}%)`)
        : `${(relExact * 100).toFixed(2)}% ${parisPass ? "≥" : "<"} 50% (${pf} · N_f = ${nfExact.toFixed(2)})`;
    }

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = isEs
          ? `Defecto ingenuo activo: oculta pico Inglis ${peakExact.toFixed(2)}, cruce Bažant ${bzExact.toFixed(4)} y vida Paris ${(relExact * 100).toFixed(2)}%.`
          : `Planted naive defect active: hides Inglis peak ${peakExact.toFixed(2)}, Bažant crossover ${bzExact.toFixed(4)}, and Paris life ${(relExact * 100).toFixed(2)}%.`;
        statusEl.setAttribute("data-state", "defect");
      } else {
        statusEl.textContent = isEs
          ? `Lectura en vivo: r = ${r.toFixed(1)} da K_t = ${ktExact.toFixed(1)}; β = ${beta.toFixed(2)} da σ_N/f₀ = ${bzExact.toFixed(4)}; s = ${s.toFixed(2)} con 2a_c/W = ${uMax.toFixed(2)} da vida ${(relExact * 100).toFixed(2)}%.`
          : `Live readout: r = ${r.toFixed(1)} gives K_t = ${ktExact.toFixed(1)}; β = ${beta.toFixed(2)} gives σ_N/f₀ = ${bzExact.toFixed(4)}; s = ${s.toFixed(2)} with 2a_c/W = ${uMax.toFixed(2)} gives ${(relExact * 100).toFixed(2)}% life.`;
        statusEl.setAttribute("data-state", (ktPass && bzPass && parisPass) ? "pass" : "defect");
      }
    }
  }

  [rInput, betaInput, sInput, uInput].forEach((el) => {
    if (el) el.addEventListener("input", render);
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function initCapillaryKelvinSieve(root) {
  const svgEl = root.querySelector(".tp-essay-svg");
  const poreInput = root.querySelector('[data-cs-input="pore_r"]');
  const cosInput = root.querySelector('[data-cs-input="cos_th"]');
  const logtInput = root.querySelector('[data-cs-input="log_t"]');
  const rhInput = root.querySelector('[data-cs-input="rh_cond"]');
  const koBtn = root.querySelector("[data-cs-knockout]");
  const statusEl = root.querySelector("[data-cs-status]");
  const wideCeil = root.querySelector("[data-ck-wide-ceiling]");
  const wideCurve = root.querySelector("[data-ck-wide-curve]");
  const timeLine = root.querySelector("[data-ck-time-line]");
  const narrowCurve = root.querySelector("[data-ck-narrow-curve]");
  const wideDot = root.querySelector("[data-ck-wide-dot]");
  const narrowDot = root.querySelector("[data-ck-narrow-dot]");
  const pullCurve = root.querySelector("[data-ck-pull-curve]");
  const spdCurve = root.querySelector("[data-ck-spd-curve]");
  const pullDot = root.querySelector("[data-ck-pull-dot]");
  const spdDot = root.querySelector("[data-ck-spd-dot]");
  const cohanCurve = root.querySelector("[data-ck-cohan-curve]");
  const gapLine = root.querySelector("[data-ck-gap-line]");
  const cohanDot = root.querySelector("[data-ck-cohan-dot]");
  const reads = {};
  root.querySelectorAll("[data-cs-read]").forEach((el) => { reads[el.getAttribute("data-cs-read")] = el; });
  let knockout = false;

  const RK_WATER_NM = 1.078238;

  function clampNum(raw, lo, hi, fallback) {
    const s = raw == null ? "" : String(raw).trim();
    if (!s) return fallback;
    const v = Number(s);
    return Number.isFinite(v) ? Math.min(hi, Math.max(lo, v)) : fallback;
  }

  function solveWashburnU(tau) {
    if (!(tau > 0.0)) return 0.0;
    let lo = tau;
    let hi = tau + 1.0;
    let z = tau < 0.2 ? Math.sqrt(2.0 * tau) : tau + (1.0 - Math.exp(-tau));
    if (!(lo < z && z < hi)) z = 0.5 * (lo + hi);
    for (let it = 0; it < 60; it += 1) {
      const f = z + Math.expm1(-z) - tau;
      if (Math.abs(f) < 1e-13 * Math.max(1.0, tau)) break;
      if (f < 0.0) lo = z;
      else hi = z;
      const fp = -Math.expm1(-z);
      const cand = fp > 1e-14 ? z - f / fp : 0.5 * (lo + hi);
      z = (lo < cand && cand < hi) ? cand : 0.5 * (lo + hi);
    }
    return -Math.expm1(-z);
  }

  function render() {
    const isEs = lang() === "es";
    if (svgEl) {
      const aria = svgEl.getAttribute(isEs ? "data-aria-es" : "data-aria-en");
      if (aria) svgEl.setAttribute("aria-label", aria);
    }
    const rhoR = clampNum(poreInput?.value, 0.25, 1.00, 0.25);
    const cosTh = clampNum(cosInput?.value, -0.50, 1.00, 1.00);
    const logT = clampNum(logtInput?.value, -1.50, 2.30, 0.34);
    const rhCond = clampNum(rhInput?.value, 0.20, 0.95, 0.80);
    const tTilde = Math.pow(10.0, logT);
    const unitPore = Math.abs(rhoR - 1.0) < 1e-6;

    // Gate 1: Young-Laplace pressure & Jurin height
    const dpExact = cosTh / rhoR;
    const dpShown = knockout ? cosTh : dpExact;
    const neutral = Math.abs(cosTh) < 1e-9;
    const hydrophobic = cosTh < -1e-9;
    const wetting = cosTh > 1e-9;

    // Gate 2: Wetting Lucas-Washburn speed & gravity race (strictly for cosTh > 0)
    const speedExact = wetting ? Math.sqrt(cosTh * rhoR) : 0.0;
    const speedNaive = wetting ? Math.sqrt(cosTh / rhoR) : 0.0;
    const speedShown = knockout ? speedNaive : speedExact;
    const hw = wetting ? cosTh * solveWashburnU(tTilde / Math.max(cosTh, 1e-9)) : 0.0;
    const rho3 = rhoR * rhoR * rhoR;
    const hn = wetting ? (cosTh / rhoR) * solveWashburnU((rho3 * tTilde) / Math.max(cosTh, 1e-9)) : 0.0;

    // Gate 3: Cohan open-cylinder hysteresis
    const rhEvapExact = rhCond * rhCond;
    const rhEvapShown = knockout ? rhCond : rhEvapExact;
    const gapShown = rhCond - rhEvapShown;
    const rNm = (-1.0 / (2.0 * Math.log(rhCond))) * RK_WATER_NM;

    // Zone 1 SVG updates (wide ceiling, wide curve, narrow curve, time cursor, both dots)
    const tx = 32.0 + ((logT - (-1.50)) / 3.85) * 228.0;
    if (wideCeil) {
      const yCeil = 250.0 - (Math.max(0.0, cosTh) / 4.25) * 202.0;
      wideCeil.setAttribute("y1", yCeil.toFixed(1));
      wideCeil.setAttribute("y2", yCeil.toFixed(1));
    }
    if (timeLine) {
      timeLine.setAttribute("x1", tx.toFixed(1));
      timeLine.setAttribute("x2", tx.toFixed(1));
    }
    if (wideCurve) {
      const wpts = [];
      for (let i = 0; i <= 48; i += 1) {
        const lt = -1.5 + (i / 48.0) * 3.85;
        const tv = Math.pow(10.0, lt);
        const rx = 32.0 + (i / 48.0) * 228.0;
        const hwv = wetting ? cosTh * solveWashburnU(tv / Math.max(cosTh, 1e-9)) : 0.0;
        const ry = 250.0 - (Math.min(4.25, Math.max(0.0, hwv)) / 4.25) * 202.0;
        wpts.push(`${rx.toFixed(1)},${ry.toFixed(1)}`);
      }
      wideCurve.setAttribute("points", wpts.join(" "));
    }
    if (narrowCurve) {
      const pts = [];
      for (let i = 0; i <= 48; i += 1) {
        const lt = -1.5 + (i / 48.0) * 3.85;
        const tv = Math.pow(10.0, lt);
        const rx = 32.0 + (i / 48.0) * 228.0;
        const hnv = wetting ? (cosTh / rhoR) * solveWashburnU((rho3 * tv) / Math.max(cosTh, 1e-9)) : 0.0;
        const ry = 250.0 - (Math.min(4.25, Math.max(0.0, hnv)) / 4.25) * 202.0;
        pts.push(`${rx.toFixed(1)},${ry.toFixed(1)}`);
      }
      narrowCurve.setAttribute("points", pts.join(" "));
    }
    if (wideDot) {
      wideDot.setAttribute("cx", tx.toFixed(1));
      wideDot.setAttribute("cy", (250.0 - (Math.min(4.25, Math.max(0.0, hw)) / 4.25) * 202.0).toFixed(1));
    }
    if (narrowDot) {
      narrowDot.setAttribute("cx", tx.toFixed(1));
      narrowDot.setAttribute("cy", (250.0 - (Math.min(4.25, Math.max(0.0, hn)) / 4.25) * 202.0).toFixed(1));
    }

    // Zone 2 SVG updates (both pullCurve and spdCurve react to cosTh, wetting, and knockout)
    if (pullCurve) {
      const ppts = [];
      for (let i = 0; i <= 36; i += 1) {
        const rv = 0.25 + (i / 36.0) * 1.25;
        const px = 304.0 + ((rv - 0.25) / 1.25) * 232.0;
        const pv = Math.min(4.5, Math.abs(knockout ? cosTh : cosTh / rv));
        const py = 128.0 - (pv / 4.5) * 82.0;
        ppts.push(`${px.toFixed(1)},${py.toFixed(1)}`);
      }
      pullCurve.setAttribute("points", ppts.join(" "));
    }
    if (spdCurve) {
      const pts = [];
      for (let i = 0; i <= 36; i += 1) {
        const rv = 0.25 + (i / 36.0) * 1.25;
        const px = 304.0 + ((rv - 0.25) / 1.25) * 232.0;
        const sv = wetting ? (knockout ? Math.min(4.5, Math.sqrt(cosTh / rv)) : Math.sqrt(cosTh * rv)) : 0.0;
        const py = 128.0 - (sv / 4.5) * 82.0;
        pts.push(`${px.toFixed(1)},${py.toFixed(1)}`);
      }
      spdCurve.setAttribute("points", pts.join(" "));
    }
    const px = 304.0 + ((rhoR - 0.25) / 1.25) * 232.0;
    if (pullDot) {
      pullDot.setAttribute("cx", px.toFixed(1));
      pullDot.setAttribute("cy", (128.0 - (Math.min(4.5, Math.abs(dpShown)) / 4.5) * 82.0).toFixed(1));
    }
    if (spdDot) {
      spdDot.setAttribute("cx", px.toFixed(1));
      spdDot.setAttribute("cy", (128.0 - (Math.min(4.5, speedShown) / 4.5) * 82.0).toFixed(1));
    }

    // Zone 3 SVG updates
    if (cohanCurve) {
      const pts = [];
      for (let i = 0; i <= 30; i += 1) {
        const xv = 0.20 + (i / 30.0) * 0.75;
        const hx = 304.0 + ((xv - 0.20) / 0.75) * 232.0;
        const yv = knockout ? xv : xv * xv;
        pts.push(`${hx.toFixed(1)},${(276.0 - yv * 86.0).toFixed(1)}`);
      }
      cohanCurve.setAttribute("points", pts.join(" "));
    }
    const hx = 304.0 + ((rhCond - 0.20) / 0.75) * 232.0;
    const hyRev = 276.0 - rhCond * 86.0;
    const hyEv = 276.0 - rhEvapShown * 86.0;
    if (gapLine) {
      gapLine.setAttribute("x1", hx.toFixed(1));
      gapLine.setAttribute("x2", hx.toFixed(1));
      gapLine.setAttribute("y1", hyRev.toFixed(1));
      gapLine.setAttribute("y2", hyEv.toFixed(1));
    }
    if (cohanDot) {
      cohanDot.setAttribute("cx", hx.toFixed(1));
      cohanDot.setAttribute("cy", hyEv.toFixed(1));
      cohanDot.setAttribute("fill", knockout ? "var(--tp-minium)" : "var(--tp-verdigris)");
    }

    if (reads.pore_r) {
      const tag = Math.abs(rhoR - 0.25) < 0.01 ? (isEs ? " (cuarto de radio)" : " (quarter radius)") : (Math.abs(rhoR - 0.50) < 0.01 ? (isEs ? " (mitad de radio)" : " (half radius)") : "");
      reads.pore_r.textContent = `${rhoR.toFixed(2)}${tag}`;
    }
    if (reads.cos_th) {
      const tag = hydrophobic ? (isEs ? " (barrera hidrofóbica)" : " (hydrophobic barrier)") : (neutral ? (isEs ? " (θ = 90° neutro)" : " (θ = 90° neutral)") : (isEs ? " (humectable)" : " (wetting)"));
      reads.cos_th.textContent = `${cosTh.toFixed(2)}${tag}`;
    }
    if (reads.log_t) {
      const nearCross = wetting && Math.abs(rhoR - 0.25) < 0.01 && Math.abs(tTilde - 2.1886 * cosTh) < 0.12 * cosTh;
      reads.log_t.textContent = nearCross
        ? (isEs ? `t̃ = ${tTilde.toFixed(2)} (cruce)` : `t̃ = ${tTilde.toFixed(2)} (crossover)`)
        : `t̃ = ${tTilde.toFixed(2)}`;
    }
    if (reads.rh_cond) {
      reads.rh_cond.textContent = `${Math.round(rhCond * 100)}% (r ≈ ${rNm.toFixed(2)} nm)`;
    }

    if (reads.race_svg) {
      if (neutral) {
        reads.race_svg.textContent = isEs ? "c=0 (θ=90°): menisco plano" : "c=0 (θ=90°): flat meniscus";
      } else if (hydrophobic) {
        reads.race_svg.textContent = isEs ? "c<0: barrera hidrofóbica" : "c<0: hydrophobic barrier";
      } else {
        const leader = unitPore
          ? (isEs ? "IGUAL" : "EQUAL")
          : (Math.abs(hn - hw) < 0.02 * cosTh ? (isEs ? "CRUCE" : "CROSS") : (hn > hw ? (isEs ? "FINO" : "NARROW") : (isEs ? "ANCHO" : "WIDE")));
        reads.race_svg.textContent = `h_w=${hw.toFixed(3)} h_n=${hn.toFixed(3)} (t̃=${tTilde.toFixed(2)} ${leader})`;
      }
    }
    if (reads.ps_svg) {
      if (knockout) {
        reads.ps_svg.textContent = wetting
          ? (isEs ? `DEF: ΔP=${dpShown.toFixed(2)} v=${speedNaive.toFixed(2)}×` : `DEF: ΔP=${dpShown.toFixed(2)} v=${speedNaive.toFixed(2)}×`)
          : (isEs ? `DEF: ΔP=${dpShown.toFixed(2)} (real ${dpExact.toFixed(2)})` : `DEF: ΔP=${dpShown.toFixed(2)} (true ${dpExact.toFixed(2)})`);
      } else {
        reads.ps_svg.textContent = `ΔP=${dpExact.toFixed(2)}× · v=${speedExact.toFixed(2)}× (ρ=${rhoR.toFixed(2)})`;
      }
    }
    if (reads.cohan_svg) {
      reads.cohan_svg.textContent = knockout
        ? (isEs ? `DEF: rev ${Math.round(rhCond * 100)}% (real ${Math.round(rhEvapExact * 100)}%)` : `DEF: rev ${Math.round(rhCond * 100)}% (true ${Math.round(rhEvapExact * 100)}%)`)
        : `${isEs ? "HR" : "RH"}: ${Math.round(rhCond * 100)}%→${Math.round(rhEvapExact * 100)}% (Δ=${Math.round(gapShown * 100)}%)`;
    }

    if (reads.g1_gate) {
      if (neutral) {
        reads.g1_gate.textContent = isEs ? "0.00× neutro (menisco plano, θ = 90°)" : "0.00× neutral (flat meniscus, θ = 90°)";
      } else if (knockout) {
        reads.g1_gate.textContent = unitPore
          ? (isEs ? `DEFECTO ${dpShown.toFixed(2)}× (coincide en ρ=1)` : `DEFECT ${dpShown.toFixed(2)}× (agrees at ρ=1)`)
          : (isEs ? `DEFECTO ${dpShown.toFixed(2)}× (oculta ${dpExact.toFixed(2)}×)` : `DEFECT ${dpShown.toFixed(2)}× (hides ${dpExact.toFixed(2)}×)`);
      } else if (hydrophobic) {
        reads.g1_gate.textContent = isEs ? `${dpExact.toFixed(2)}× barrera hidrofóbica` : `${dpExact.toFixed(2)}× hydrophobic barrier`;
      } else {
        reads.g1_gate.textContent = isEs ? `${dpExact.toFixed(2)}× succión (techo ${dpExact.toFixed(2)}×)` : `${dpExact.toFixed(2)}× suction (${dpExact.toFixed(2)}× ceiling)`;
      }
    }
    if (reads.g2_gate) {
      if (!wetting) {
        reads.g2_gate.textContent = isEs ? "Comp. 2 inactiva (requiere cos θ > 0)" : "Gate 2 inactive (requires cos θ > 0)";
      } else {
        const rat = hw > 1e-9 ? hn / hw : 0.0;
        reads.g2_gate.textContent = knockout
          ? (unitPore
              ? (isEs ? `DEFECTO ${speedShown.toFixed(2)}× (coincide en ρ=1)` : `DEFECT ${speedShown.toFixed(2)}× (agrees at ρ=1)`)
              : (isEs ? `DEFECTO ${speedShown.toFixed(2)}× (real ${speedExact.toFixed(2)}×)` : `DEFECT ${speedShown.toFixed(2)}× (true ${speedExact.toFixed(2)}×)`))
          : (isEs ? `${speedExact.toFixed(2)}× rapidez · h_n/h_w = ${rat.toFixed(2)}` : `${speedExact.toFixed(2)}× speed · h_n/h_w = ${rat.toFixed(2)}`);
      }
    }
    if (reads.g3_gate) {
      reads.g3_gate.textContent = knockout
        ? (isEs ? `DEFECTO rev. ${(rhEvapShown * 100).toFixed(1)}% (real ${(rhEvapExact * 100).toFixed(1)}%)` : `DEFECT rev. ${(rhEvapShown * 100).toFixed(1)}% (true ${(rhEvapExact * 100).toFixed(1)}%)`)
        : (isEs ? `${(rhEvapExact * 100).toFixed(1)}% (trampa ΔRH = ${(gapShown * 100).toFixed(1)}%)` : `${(rhEvapExact * 100).toFixed(1)}% (ΔRH = ${(gapShown * 100).toFixed(1)}% trap)`);
    }

    if (statusEl) {
      if (knockout) {
        statusEl.textContent = wetting
          ? (unitPore
              ? (isEs
                  ? `Defecto sembrado activo (ρ_r = 1.00): sin 1/r coincide aquí con el poro base (${dpExact.toFixed(2)}×, ${speedExact.toFixed(2)}×), pero borra la brecha de Cohan de ${((rhCond - rhEvapExact) * 100).toFixed(1)}%.`
                  : `Planted naive defect active (ρ_r = 1.00): flat pull and 1/r speed agree at unit radius (${dpExact.toFixed(2)}×, ${speedExact.toFixed(2)}×), while erasing the ${((rhCond - rhEvapExact) * 100).toFixed(1)}% Cohan gap.`)
              : (isEs
                  ? `Defecto sembrado activo: omite 1/r en ΔP (${dpShown.toFixed(2)}× vs. ${dpExact.toFixed(2)}×), afirma rapidez ${speedNaive.toFixed(2)}× vs. ${speedExact.toFixed(2)}× y borra la brecha de Cohan de ${((rhCond - rhEvapExact) * 100).toFixed(1)}%.`
                  : `Planted naive defect active: drops 1/r pull (${dpShown.toFixed(2)}× vs. ${dpExact.toFixed(2)}×), claims ${speedNaive.toFixed(2)}× speed vs. ${speedExact.toFixed(2)}×, and erases the ${((rhCond - rhEvapExact) * 100).toFixed(1)}% Cohan gap.`))
          : (isEs
              ? `Defecto sembrado activo (cos θ = ${cosTh.toFixed(2)} ≤ 0): omite 1/r en ΔP (${dpShown.toFixed(2)}× vs. ${dpExact.toFixed(2)}×) y borra la brecha de Cohan de ${((rhCond - rhEvapExact) * 100).toFixed(1)}%; Compuerta 2 inactiva.`
              : `Planted naive defect active (cos θ = ${cosTh.toFixed(2)} ≤ 0): drops 1/r in ΔP (${dpShown.toFixed(2)}× vs. ${dpExact.toFixed(2)}×) and erases the ${((rhCond - rhEvapExact) * 100).toFixed(1)}% Cohan gap; Gate 2 inactive.`);
        statusEl.setAttribute("data-state", "defect");
      } else if (neutral) {
        statusEl.textContent = isEs
          ? `Mojado neutro (cos θ = 0.00, θ = 90°): menisco plano con empuje capilar cero (ΔP = 0.00×); la imbibición de Washburn requiere cos θ > 0.`
          : `Neutral wetting (cos θ = 0.00, θ = 90°): flat meniscus with zero capillary drive (ΔP = 0.00×); Washburn imbibition strictly requires cos θ > 0.`;
        statusEl.setAttribute("data-state", "pass");
      } else if (hydrophobic) {
        statusEl.textContent = isEs
          ? `Régimen hidrofóbico (cos θ = ${cosTh.toFixed(2)} < 0): Young–Laplace produce barrera de entrada (${dpExact.toFixed(2)}×); la imbibición de Washburn requiere cos θ > 0.`
          : `Hydrophobic regime (cos θ = ${cosTh.toFixed(2)} < 0): Young–Laplace creates an entry barrier (${dpExact.toFixed(2)}×); Washburn imbibition strictly requires cos θ > 0.`;
        statusEl.setAttribute("data-state", "pass");
      } else {
        statusEl.textContent = isEs
          ? `Lectura en vivo: ρ_r = ${rhoR.toFixed(2)} da succión ${dpExact.toFixed(2)}× pero rapidez inicial ${speedExact.toFixed(2)}×; en t̃ = ${tTilde.toFixed(2)}, h_w = ${hw.toFixed(3)} frente a h_n = ${hn.toFixed(3)}; Cohan vacía en ${(rhEvapExact * 100).toFixed(1)}%.`
          : `Live readout: ρ_r = ${rhoR.toFixed(2)} gives ${dpExact.toFixed(2)}× pull yet ${speedExact.toFixed(2)}× early speed; at t̃ = ${tTilde.toFixed(2)}, h_w = ${hw.toFixed(3)} vs. h_n = ${hn.toFixed(3)}; Cohan empties at ${(rhEvapExact * 100).toFixed(1)}%.`;
        statusEl.setAttribute("data-state", "pass");
      }
    }
  }

  [poreInput, cosInput, logtInput, rhInput].forEach((el) => {
    if (el) el.addEventListener("input", render);
  });
  if (koBtn) {
    koBtn.addEventListener("click", () => {
      knockout = !knockout;
      koBtn.setAttribute("aria-pressed", String(knockout));
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

export function esWaterHpaLab(tempC) {
  const t = tempC + 273.15;
  const lnP =
    -5.8002206e3 / t
    + 1.3914993
    - 4.8640239e-2 * t
    + 4.1764768e-5 * t * t
    - 1.4452093e-8 * t * t * t
    + 6.5459673 * Math.log(t);
  return Math.exp(lnP) / 100.0;
}

export function esIceHpaLab(tempC) {
  const t = tempC + 273.15;
  const lnP =
    -5.6745359e3 / t
    + 6.3925247
    - 9.6778430e-3 * t
    + 6.2215701e-7 * t * t
    + 2.0747825e-9 * t * t * t
    - 9.4840240e-13 * t * t * t * t
    + 4.1635019 * Math.log(t);
  return Math.exp(lnP) / 100.0;
}

export function dewPointLab(tempC, rhPct) {
  assertLabWetBulbInputs(tempC, rhPct, 1013.25);
  if (rhPct <= 0) return -80.0;
  if (rhPct >= 100) return tempC;
  const e = (rhPct / 100.0) * esWaterHpaLab(tempC);
  let lo = -80.0;
  let hi = tempC;
  for (let i = 0; i < 70; i += 1) {
    const mid = 0.5 * (lo + hi);
    if (esWaterHpaLab(mid) < e) lo = mid; else hi = mid;
  }
  return 0.5 * (lo + hi);
}

function assertLabWetBulbInputs(tempC, rhPct, pressureHpa) {
  if (!Number.isFinite(tempC) || tempC < -50 || tempC > 60) throw new RangeError("tempC out of range");
  if (!Number.isFinite(rhPct) || rhPct < 0 || rhPct > 100) throw new RangeError("rhPct out of range");
  if (!Number.isFinite(pressureHpa) || pressureHpa < 500 || pressureHpa > 1100) throw new RangeError("pressureHpa out of range");
}

export function wetBulbLab(tempC, rhPct, pressureHpa = 1013.25, iceWick = false) {
  assertLabWetBulbInputs(tempC, rhPct, pressureHpa);
  const e = (rhPct / 100.0) * esWaterHpaLab(tempC);
  const w = (0.621945 * e) / (pressureHpa - e);
  let useIce = iceWick && tempC <= 0.0;
  if (iceWick && tempC > 0.0) {
    const liq = wetBulbLab(tempC, rhPct, pressureHpa, false);
    if (liq <= 0.0) useIce = true;
  }
  let lo = -80.0;
  let hi = useIce ? Math.min(0.0, tempC + 2.0) : tempC;
  for (let i = 0; i < 70; i += 1) {
    const mid = 0.5 * (lo + hi);
    const es = useIce && mid <= 0.0 ? esIceHpaLab(mid) : esWaterHpaLab(mid);
    if (es >= pressureHpa) {
      hi = mid;
      continue;
    }
    const ws = (0.621945 * es) / (pressureHpa - es);
    const lv = useIce ? (2834.0 + (1.86 - 2.11) * mid) : (2501.0 + (1.86 - 4.186) * mid);
    const res = (1.006 + 1.86 * w) * (tempC - mid) - lv * (ws - w);
    if (res > 0.0) lo = mid; else hi = mid;
  }
  return 0.5 * (lo + hi);
}

export function wetBulbStullLab(tempC, rhPct) {
  assertLabWetBulbInputs(tempC, rhPct, 1013.25);
  return (
    tempC * Math.atan(0.151977 * Math.sqrt(rhPct + 8.313659))
    + Math.atan(tempC + rhPct)
    - Math.atan(rhPct - 1.676331)
    + 0.00391838 * Math.pow(rhPct, 1.5) * Math.atan(0.023101 * rhPct)
    - 4.686035
  );
}

function initWetBulbCurves(root) {
  const tInput = root.querySelector('[data-cs-input="temp"]');
  const rhInput = root.querySelector('[data-cs-input="rh"]');
  const pInput = root.querySelector('[data-cs-input="pressure"]');
  const phaseBtn = root.querySelector("[data-wb-phase]");
  const balCurve = root.querySelector("[data-wb-bal-curve]");
  const iceCurve = root.querySelector("[data-wb-ice-curve]");
  const stuCurve = root.querySelector("[data-wb-stull-curve]");
  const airLine = root.querySelector("[data-wb-air-line]");
  const airLabel = root.querySelector("[data-wb-air-label]");
  const ymaxEl = root.querySelector("[data-wb-ymax]");
  const yminEl = root.querySelector("[data-wb-ymin]");
  const rhLine = root.querySelector("[data-wb-rh-line]");
  const balDot = root.querySelector("[data-wb-bal-dot]");
  const stuDot = root.querySelector("[data-wb-stull-dot]");
  const statusEl = root.querySelector("[data-cs-status]");
  const setRead = (k, v) => {
    const el = root.querySelector(`[data-cs-read="${k}"]`);
    if (el) el.textContent = v;
  };
  let iceMode = false;

  function render() {
    const isEs = document.documentElement.lang.toLowerCase().startsWith("es");
    const T = parseFloat(tInput?.value ?? "-10");
    const rh = parseFloat(rhInput?.value ?? "30");
    const P = parseFloat(pInput?.value ?? "1013");
    const activeIce = iceMode && (T <= 0.0 || wetBulbLab(T, rh, P, false) <= 0.0);

    const balPts = [];
    const icePts = [];
    const stuPts = [];
    let yMin = Infinity;
    let yMax = -Infinity;
    const rhSamples = [];
    for (let r = 5; r < 100; r += 2) rhSamples.push(r);
    rhSamples.push(100);
    for (const r of rhSamples) {
      const vb = wetBulbLab(T, r, P, iceMode);
      const vi = wetBulbLab(T, r, P, true);
      const vs = wetBulbStullLab(T, r);
      balPts.push([r, vb]);
      icePts.push([r, vi]);
      stuPts.push([r, vs]);
      yMin = Math.min(yMin, vb, vi, vs);
      yMax = Math.max(yMax, T, vb, vi, vs);
    }
    yMin -= 0.4;
    yMax += 0.4;
    const wx = (r) => 56.0 + ((r - 5.0) / 95.0) * 474.0;
    const wy = (v) => 222.0 - ((v - yMin) / (yMax - yMin)) * 184.0;
    const toPoly = (pts) => pts.map(([r, v]) => `${wx(r).toFixed(1)},${wy(v).toFixed(1)}`).join(" ");

    if (balCurve) balCurve.setAttribute("points", toPoly(balPts));
    if (iceCurve) iceCurve.setAttribute("points", toPoly(icePts));
    if (stuCurve) stuCurve.setAttribute("points", toPoly(stuPts));
    const ay = wy(T);
    if (airLine) {
      airLine.setAttribute("y1", ay.toFixed(1));
      airLine.setAttribute("y2", ay.toFixed(1));
    }
    if (airLabel) {
      airLabel.setAttribute("y", Math.max(48, ay - 6).toFixed(1));
      airLabel.textContent = `T = ${T.toFixed(1)} °C`;
    }
    if (ymaxEl) ymaxEl.textContent = `${yMax.toFixed(1)}°`;
    if (yminEl) yminEl.textContent = `${yMin.toFixed(1)}°`;

    const twBal = wetBulbLab(T, rh, P, activeIce);
    const twStu = wetBulbStullLab(T, rh);
    const td = dewPointLab(T, rh);
    const dx = wx(rh);
    if (rhLine) {
      rhLine.setAttribute("x1", dx.toFixed(1));
      rhLine.setAttribute("x2", dx.toFixed(1));
    }
    if (balDot) {
      balDot.setAttribute("cx", dx.toFixed(1));
      balDot.setAttribute("cy", wy(twBal).toFixed(1));
    }
    if (stuDot) {
      stuDot.setAttribute("cx", dx.toFixed(1));
      stuDot.setAttribute("cy", wy(twStu).toFixed(1));
    }

    setRead("temp", `${T.toFixed(1)} °C`);
    setRead("rh", `${Math.round(rh)}%`);
    setRead("pressure", `${Math.round(P)} hPa`);
    setRead("balance", `${twBal.toFixed(2)} °C`);
    setRead("stull", `${twStu.toFixed(2)} °C`);
    const diff = twStu - twBal;
    setRead("diff", `${diff >= 0 ? "+" : ""}${diff.toFixed(2)} °C`);
    setRead("dew", `${td.toFixed(2)} °C`);

    if (phaseBtn) {
      phaseBtn.setAttribute("aria-pressed", String(iceMode));
      phaseBtn.textContent = isEs
        ? (iceMode ? "Mecha Bajo 0 °C: Hielo (volver a Líquida)" : "Cambiar Mecha Bajo 0 °C: Líquida → Hielo")
        : (iceMode ? "Below-0 °C Wick: Frozen Ice (switch to Liquid)" : "Switch Below-0 °C Wick: Liquid → Frozen Ice");
    }

    if (statusEl) {
      const slopeStu = rh < 100 ? wetBulbStullLab(T, rh + 1) - twStu : twStu - wetBulbStullLab(T, rh - 1);
      let st = "pass";
      if (activeIce && twBal > T) {
        statusEl.textContent = isEs
          ? `Sobre mecha congelada a ${T.toFixed(1)} °C y ${Math.round(rh)}% HR, el aire supera la saturación sobre hielo y la escarcha calienta el bulbo a ${twBal.toFixed(2)} °C.`
          : `On a frozen ice wick at ${T.toFixed(1)} °C and ${Math.round(rh)}% RH, the air is supersaturated over ice and frost deposition warms the bulb to ${twBal.toFixed(2)} °C.`;
        st = "warn";
      } else if (twStu > T) {
        statusEl.textContent = isEs
          ? `Stull arroja ${twStu.toFixed(2)} °C, ${(twStu - T).toFixed(2)} °C arriba del aire seco (${T.toFixed(1)} °C); el balance líquido marca ${twBal.toFixed(2)} °C.`
          : `Stull outputs ${twStu.toFixed(2)} °C, ${(twStu - T).toFixed(2)} °C warmer than the air (${T.toFixed(1)} °C); the liquid heat balance reads ${twBal.toFixed(2)} °C.`;
        st = "warn";
      } else if (slopeStu < 0) {
        statusEl.textContent = isEs
          ? `Zona invertida de Stull: subir la humedad aquí hace bajar a Stull (${twStu.toFixed(2)} °C) mientras el balance de calor sube (${twBal.toFixed(2)} °C).`
          : `Stull inverted slope: raising humidity here lowers Stull (${twStu.toFixed(2)} °C) while the heat balance rises (${twBal.toFixed(2)} °C).`;
        st = "warn";
      } else {
        statusEl.textContent = isEs
          ? `Lectura en vivo: balance ${twBal.toFixed(2)} °C, Stull ${twStu.toFixed(2)} °C (diferencia ${diff >= 0 ? "+" : ""}${diff.toFixed(2)} °C a ${Math.round(P)} hPa).`
          : `Live readout: heat balance ${twBal.toFixed(2)} °C, Stull ${twStu.toFixed(2)} °C (difference ${diff >= 0 ? "+" : ""}${diff.toFixed(2)} °C at ${Math.round(P)} hPa).`;
      }
      statusEl.setAttribute("data-state", st);
    }
  }

  [tInput, rhInput, pInput].forEach((el) => {
    if (el) el.addEventListener("input", render);
  });
  if (phaseBtn) {
    phaseBtn.addEventListener("click", () => {
      iceMode = !iceMode;
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

function airPropsWcLab(tempC) {
  const tk = tempC + 273.15;
  const k = 0.0241 + 7.5e-5 * tempC;
  const mu = 1.716e-5 * Math.pow(tk / 273.15, 1.5) * (273.15 + 110.4) / (tk + 110.4);
  const rho = 101325.0 / (287.058 * tk);
  return { k, nu: mu / rho, pr: 0.71 };
}

function assertWcLabInputs(tempC, windMs) {
  if (!Number.isFinite(tempC) || tempC < -60 || tempC > 35) throw new RangeError("tempC out of range");
  if (!Number.isFinite(windMs) || windMs < 0 || windMs > 150) throw new RangeError("windMs out of range");
}

function skinTempCylinderLabRaw(tempC, v10Ms, rTissue = 0.091, tCore = 38.0, vWalk = 1.34) {
  const vFace = vWalk + (2.0 / 3.0) * v10Ms;
  const angleFactor = 1.0 - Math.pow(50.0 / 90.0, 3);
  const sigma = 5.670374419e-8;
  let ts = 0.5 * (tCore + tempC);
  for (let i = 0; i < 50; i += 1) {
    const tf = 0.5 * (ts + tempC);
    const { k, nu, pr } = airPropsWcLab(tf);
    const re = (Math.max(vFace, 1e-6) * 0.18) / nu;
    const hc = 1.14 * (k / 0.18) * Math.sqrt(re) * Math.pow(pr, 0.4) * angleFactor;
    const tsk = ts + 273.15;
    const tak = tempC + 273.15;
    const hr = 0.98 * sigma * (tsk * tsk + tak * tak) * (tsk + tak);
    const rExt = 1.0 / (hc + hr);
    ts = tCore - (rTissue / (rTissue + rExt)) * (tCore - tempC);
  }
  return ts;
}

export function wcetCylinderLab(tempC, v10Ms, rTissue = 0.091, tCore = 38.0, vWalk = 1.34) {
  assertWcLabInputs(tempC, v10Ms);
  if (v10Ms === 0.0) return tempC;
  const targetTs = skinTempCylinderLabRaw(tempC, v10Ms, rTissue, tCore, vWalk);
  let lo = -160.0;
  let hi = tCore;
  for (let i = 0; i < 70; i += 1) {
    const mid = 0.5 * (lo + hi);
    if (skinTempCylinderLabRaw(mid, 0.0, rTissue, tCore, vWalk) < targetTs) lo = mid; else hi = mid;
  }
  return 0.5 * (lo + hi);
}

const SIPLE_K0_LAB = 10.0 * Math.sqrt(1.78816) + 10.45 - 1.78816;

export function wcetSipleLab(tempC, windMs) {
  assertWcLabInputs(tempC, windMs);
  const k = 10.0 * Math.sqrt(windMs) + 10.45 - windMs;
  return 33.0 - (k / SIPLE_K0_LAB) * (33.0 - tempC);
}

export function wcetNwsLab(tempC, v10Ms, clamped = true) {
  assertWcLabInputs(tempC, v10Ms);
  const vKmh = v10Ms * 3.6;
  if (clamped && vKmh < 4.8) return tempC;
  const vp = Math.pow(vKmh, 0.16);
  return 13.12 + 0.6215 * tempC - 11.37 * vp + 0.3965 * tempC * vp;
}

function initWindChillCurves(root) {
  const tInput = root.querySelector('[data-cs-input="temp"]');
  const wInput = root.querySelector('[data-cs-input="wind"]');
  const clampBtn = root.querySelector("[data-wc-clamp]");
  const cylCurve = root.querySelector("[data-wc-cyl-curve]");
  const nwsCurve = root.querySelector("[data-wc-nws-curve]");
  const sipCurve = root.querySelector("[data-wc-siple-curve]");
  const airLine = root.querySelector("[data-wc-air-line]");
  const airLabel = root.querySelector("[data-wc-air-label]");
  const ymaxEl = root.querySelector("[data-wc-ymax]");
  const yminEl = root.querySelector("[data-wc-ymin]");
  const vLine = root.querySelector("[data-wc-v-line]");
  const cylDot = root.querySelector("[data-wc-cyl-dot]");
  const sipDot = root.querySelector("[data-wc-siple-dot]");
  const statusEl = root.querySelector("[data-cs-status]");
  const setRead = (k, v) => {
    const el = root.querySelector(`[data-cs-read="${k}"]`);
    if (el) el.textContent = v;
  };
  let clamped = true;

  function render() {
    const isEs = document.documentElement.lang.toLowerCase().startsWith("es");
    const T = parseFloat(tInput?.value ?? "-20");
    const v = parseFloat(wInput?.value ?? "36");
    const vSamples = [0.0, 0.5, 1.0, 1.33, 1.34, 2.0];
    for (let x = 3; x <= 55; x += 1) vSamples.push(x);

    const cylPts = [];
    const nwsPts = [];
    const sipPts = [];
    let yMin = Infinity;
    let yMax = -Infinity;
    for (const vv of vSamples) {
      const vc = wcetCylinderLab(T, vv);
      const vn = wcetNwsLab(T, vv, clamped);
      const vs = wcetSipleLab(T, vv);
      cylPts.push([vv, vc]);
      nwsPts.push([vv, vn]);
      sipPts.push([vv, vs]);
      yMin = Math.min(yMin, vc, vn, vs);
      yMax = Math.max(yMax, T, vc, vn, vs);
    }
    yMin -= 2.0;
    yMax += 2.0;
    const wx = (vv) => 56.0 + (vv / 55.0) * 474.0;
    const wy = (val) => 222.0 - ((val - yMin) / (yMax - yMin)) * 184.0;
    const toPoly = (pts) => pts.map(([vv, val]) => `${wx(vv).toFixed(1)},${wy(val).toFixed(1)}`).join(" ");

    if (cylCurve) cylCurve.setAttribute("points", toPoly(cylPts));
    if (nwsCurve) nwsCurve.setAttribute("points", toPoly(nwsPts));
    if (sipCurve) sipCurve.setAttribute("points", toPoly(sipPts));
    const ay = wy(T);
    if (airLine) {
      airLine.setAttribute("y1", ay.toFixed(1));
      airLine.setAttribute("y2", ay.toFixed(1));
    }
    if (airLabel) {
      airLabel.setAttribute("y", Math.max(48, ay - 6).toFixed(1));
      airLabel.textContent = `T = ${T.toFixed(1)} °C`;
    }
    if (ymaxEl) ymaxEl.textContent = `${yMax >= 0 ? "+" : ""}${yMax.toFixed(0)}°`;
    if (yminEl) yminEl.textContent = `${yMin.toFixed(0)}°`;

    const wCyl = wcetCylinderLab(T, v);
    const wNws = wcetNwsLab(T, v, clamped);
    const wSip = wcetSipleLab(T, v);
    const kVal = 10.0 * Math.sqrt(v) + 10.45 - v;
    const dx = wx(v);
    if (vLine) {
      vLine.setAttribute("x1", dx.toFixed(1));
      vLine.setAttribute("x2", dx.toFixed(1));
    }
    if (cylDot) {
      cylDot.setAttribute("cx", dx.toFixed(1));
      cylDot.setAttribute("cy", wy(wCyl).toFixed(1));
    }
    if (sipDot) {
      sipDot.setAttribute("cx", dx.toFixed(1));
      sipDot.setAttribute("cy", wy(wSip).toFixed(1));
    }

    setRead("temp", `${T.toFixed(1)} °C`);
    setRead("wind", `${v.toFixed(1)} m/s (${(v * 3.6).toFixed(1)} km/h)`);
    setRead("cylinder", `${wCyl.toFixed(2)} °C`);
    setRead("nws", `${wNws.toFixed(2)} °C`);
    setRead("siple", `${wSip.toFixed(2)} °C`);
    setRead("kfactor", kVal.toFixed(2));

    if (clampBtn) {
      clampBtn.setAttribute("aria-pressed", String(clamped));
      clampBtn.textContent = isEs
        ? (clamped ? "Modo NWS 2001: Acotada (<4.8 km/h → T)" : "Modo NWS 2001: Sin acotar (ver inversión en calma)")
        : (clamped ? "NWS 2001 Mode: Clamped (<4.8 km/h → T)" : "NWS 2001 Mode: Unclamped (show calm inversion)");
    }

    if (statusEl) {
      let st = "pass";
      if (!clamped && wNws > T) {
        statusEl.textContent = isEs
          ? `NWS 2001 sin acotar marca ${wNws.toFixed(2)} °C, ${(wNws - T).toFixed(2)} °C arriba del aire (${T.toFixed(1)} °C); el cilindro marca ${wCyl.toFixed(2)} °C.`
          : `Unclamped NWS 2001 outputs ${wNws.toFixed(2)} °C, ${(wNws - T).toFixed(2)} °C warmer than the air (${T.toFixed(1)} °C); the cylinder balance reads ${wCyl.toFixed(2)} °C.`;
        st = "warn";
      } else if (wSip > T) {
        statusEl.textContent = isEs
          ? `Inversión en calma de Siple y Passel: marca ${wSip.toFixed(2)} °C, ${(wSip - T).toFixed(2)} °C arriba del aire (${T.toFixed(1)} °C).`
          : `Siple & Passel calm inversion: outputs ${wSip.toFixed(2)} °C, ${(wSip - T).toFixed(2)} °C warmer than the air (${T.toFixed(1)} °C).`;
        st = "warn";
      } else if (v > 25.0) {
        statusEl.textContent = isEs
          ? `Zona invertida arriba de 25 m/s: Siple y Passel sube a ${wSip.toFixed(2)} °C (K = ${kVal.toFixed(2)}) mientras el cilindro sigue enfriando a ${wCyl.toFixed(2)} °C.`
          : `Turnaround zone above 25 m/s: Siple & Passel warms to ${wSip.toFixed(2)} °C (K = ${kVal.toFixed(2)}) while the cylinder balance keeps cooling to ${wCyl.toFixed(2)} °C.`;
        st = "warn";
      } else {
        statusEl.textContent = isEs
          ? `Lectura en vivo: cilindro ${wCyl.toFixed(2)} °C, NWS 2001 ${wNws.toFixed(2)} °C, Siple y Passel ${wSip.toFixed(2)} °C (K = ${kVal.toFixed(2)}).`
          : `Live readout: cylinder ${wCyl.toFixed(2)} °C, NWS 2001 ${wNws.toFixed(2)} °C, Siple & Passel ${wSip.toFixed(2)} °C (K = ${kVal.toFixed(2)}).`;
      }
      statusEl.setAttribute("data-state", st);
    }
  }

  [tInput, wInput].forEach((el) => {
    if (el) el.addEventListener("input", render);
  });
  if (clampBtn) {
    clampBtn.addEventListener("click", () => {
      clamped = !clamped;
      render();
    });
  }
  window.addEventListener("tp-lang-change", render);
  root.setAttribute("data-cs-ready", "true");
  render();
}

export function initCrossScaleEssays(scope = document) {
  const once = (sel, fn) => scope.querySelectorAll(sel).forEach((el) => {
    if (!el.hasAttribute("data-cs-ready")) fn(el);
  });
  once('[data-cs-instrument="mesoscopic"]', initMesoscopic);
  once('[data-cs-instrument="epistemic"]', initEpistemic);
  once('[data-cs-instrument="tur_pores"]', initTurPores);
  once('[data-cs-instrument="kinematic"]', initKinematic);
  once('[data-cs-instrument="island_page"]', initIslandPage);
  once('[data-cs-instrument="wdw_clock"]', initWdwClock);
  once('[data-cs-instrument="parallel_horizon"]', initParallelHorizon);
  once('[data-cs-instrument="schur_recast"]', initSchurRecast);
  once('[data-cs-instrument="multipartite_witness"]', initMultipartiteWitness);
  once('[data-cs-instrument="four_gate_sieve"]', initFourGateSieve);
  once('[data-cs-instrument="seven_gate_crown"]', initSevenGateCrown);
  once('[data-cs-instrument="cycle_affinity"]', initCycleAffinity);
  once('[data-cs-instrument="embedding_sieve"]', initEmbeddingSieve);
  once('[data-cs-instrument="conductance_sieve"]', initConductanceSieve);
  once('[data-cs-instrument="diffusive_lag_sieve"]', initDiffusiveLagSieve);
  once('[data-cs-instrument="damping_resonance_sieve"]', initDampingResonanceSieve);
  once('[data-cs-instrument="impedance_bragg_sieve"]', initImpedanceBraggSieve);
  once('[data-cs-instrument="trust_provenance_dag"]', initTrustProvenanceDag);
  once('[data-cs-instrument="buckling_snap_sieve"]', initBucklingSnapSieve);
  once('[data-cs-instrument="cooler_rows"]', initCoolerRows);
  once('[data-cs-instrument="gps_sky"]', initGpsSky);
  once('[data-cs-instrument="water_bands"]', initWaterBands);
  once("[data-cs-swipe]", initSwipeMap);
  once('[data-cs-instrument="fracture_fatigue_sieve"]', initFractureFatigueSieve);
  once('[data-cs-instrument="capillary_kelvin_sieve"]', initCapillaryKelvinSieve);
  once('[data-cs-instrument="wet_bulb_curves"]', initWetBulbCurves);
  once('[data-cs-instrument="wind_chill_curves"]', initWindChillCurves);
}

if (typeof document !== "undefined") {
  initCrossScaleEssays(document);
}
