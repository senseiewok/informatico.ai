# Concept: "One Stone Forest" (`one-stone-forest`, 2026-12-22)

**Stage:** Stage 0 Concept Gut Check (for maintainer approval **before any look-dev, voice synthesis, or GPU renders**).
**Target runtime:** ~1:15 (75 s, Blender 5.x Cycles).
**Site anchor:** `src/architecture/sagrada-familia/index.html` (`informatico.ai` cover CTA and spotlight essay #1). Delivery will embed via `data/films.json` and click-to-play `src/modules/film-facade.mjs` **only after** maintainer YouTube upload completes (no YouTube ID is added in Stage 0).

**Logline:** Hanging brass chains tracing an exact catenary invert cleanly into pale compression stone, sweeping along oblique straight ruling lines into a doubly-ruled hyperboloid vault before draining to monochrome stone for an honest coda.

**Guide:** One plain cyan-white point of light (`#D6F6FF`). No face, no vehicle, no catchphrase, no mascot. Original only — nothing from any existing show or franchise.

**Exact mathematical anchor (never parabolic):**
- Unloaded uniform-arc-weight hanging catenary: `y(x) = a * [cosh(L / (2a)) - cosh(x / a)]`
- Crown-loaded variant (as printed in `src/architecture/sagrada-familia/index.html`): `y(x) = a * [cosh(L / (2a) + alpha_0) - cosh(|x| / a + alpha_0)]`, with `alpha_0 = arcsinh(W_top / (2H))` and column thrust angle `theta = arctan(H / V)`
- **Accuracy rule:** Never describe the hanging-chain geometry as parabolic. A uniform horizontal load gives a parabola; uniform self-weight per meter of curved arc gives a catenary (Huerta, 2006, `doi:10.3763/asre.2006.4943`; Heyman, 1966, `doi:10.1016/0020-7683(66)90018-7` for general masonry limit analysis).
- **Span honesty rule:** No cited paper states one single uniform nave span for the Basílica; any illustrative model span `L` used to draw the catenary is explicitly tagged `invented(...)` in `grounding.json`.

## Color Jobs (One Meaning Per Color for the Whole Film)

| Color | Job (only this) |
| --- | --- |
| Cyan-white (`#D6F6FF`) | The guide light, and nothing else |
| Warm burnished brass | Hanging tension chains and cables only |
| Pale limestone ivory | Inverted masonry arches, branching columns, and vaults under compression only |
| Sunlit amber ruling lines | Straight-line generators sweeping the doubly-ruled one-sheet hyperboloid only |
| Deep charcoal backdrop | Neutral dark studio void (no semantic meaning) |

## The Trip (~75 s, 3 Core Shots + Transitions)

| # | s | We see | Real? |
| --- | --- | --- | --- |
| 1 | 0–8 | **Gravity Flip:** Suspended brass chains hang along exact `y(x) = a * [cosh(L/(2a)) - cosh(x/a)]` under tension, then invert 180 degrees smoothly as brass transitions into pale limestone ivory under compression. | **equation** (`doi:10.3763/asre.2006.4943`); uniform span `L` and studio staging `invented` |
| 1b | 8–26 | Branching pale-limestone columns rise obliquely along the thrust angle `theta = arctan(H/V)` toward the vault springing zone (no text or digits inside 3D). | drawn (`invented` schematic proportions guided by `doi:10.3763/asre.2006.4943`) |
| 2 | 26–44 | **Oblique Doubly-Ruled Hyperboloid:** Camera orbits at a strict oblique three-quarter angle as straight sunlit amber ruling rods sweep both families of generators of a one-sheet hyperboloid vault (**mandatory framing rule:** never shoot a straight-on circular/star vault oculus — banned eye/face-like shape). | **equation** (doubly-ruled hyperboloid `doi:10.1017/s1359135500003092`, `doi:10.1080/15583050802226470`); model dimensions `invented` |
| 2b | 44–58 | Stone vault ribs assemble silently in clean grazing light as the guide light pulls back along the exterior buttress line. | drawn (`invented` architectural study) |
| 3 | 58–75 | **18-Spire Skyline & Honest Coda:** Schematic distant silhouette of the eighteen-spire composition drains all imagined colors to neutral monochrome stone, holding for the plain "what we made up" coda and non-affiliation end card. | drawn (`invented` schematic skyline; no measured photogrammetry mesh claimed) |

## Narration

Drafted in `docs/films/one-stone-forest/narration.json` and machine-checked with `python .claude/skills/science-film-studio/scripts/studio_check.py narration docs/films/one-stone-forest/narration.json`. Zero digits, zero contractions of negation, exact catenary wording (zero parabolic wording).

## 3-Frame RTX 5090 Cycles Render-Time Plan (Estimate Only)

- **Hardware & lock:** Single NVIDIA RTX 5090 (32 GB GDDR7), strictly serialized through `gpu_run.py --no-ollama`. Never co-load Ollama with Blender.
- **Volume-cost guardrail (from council Seat 2):** Cap Cycles world/scatter volume density at `<= 0.008` with `volume_bounces <= 2` and Cycles adaptive sampling enabled so volumetric stone dust does not inflate frame time.
- **Mandatory pre-queue gate:**
  1. Lock Stage 2 audio-first radio cut (`VoxCPM2` + Whisper word gate + `ACE-Step 1.5`).
  2. Measure **3 representative frames per shot** (9 frames total across Shots 1, 2, 3) at final resolution (`1920x1080` or `3840x2160` per maintainer choice) using `render_budget.py --safety 1.2`.
  3. Render a `960x540` 32-sample audio-locked motion preview for maintainer sign-off before launching the full render queue.
- **Unmeasured planning estimate:** 1,800 frames (75 s × 24 fps) at ~7–11 s/frame ≈ **3.5–5.5 GPU-hours** (estimate only until the 3-frame benchmark runs).

## Needs a Yes (Stage 0 Gate)

1. The concept, 3-shot arc (`0:00–0:08`, `0:26–0:44`, `0:58–1:15`), color-job table, and ~1:15 runtime.
2. The draft narration in `narration.json` (before any Stage 2 voicing).
3. Final delivery resolution (`1920x1080` vs `3840x2160`) and approval of the 3-frame RTX 5090 measurement step.

## Risks

- **Face/eye reading:** A straight-on shot of a star-shaped vault oculus reads as an eye. Mitigated by locking Shot 2 camera elevation to an oblique three-quarter angle (`35–55 deg` off axis) and inspecting every style frame.
- **Truth:** Never call the hanging chains parabolic; never claim a uniform nave span from literature; never present schematic skyline geometry as a laser scan of the Basílica.
- **Render budget:** Stone displacement + volumetric shafts can blow past one night if uncapped; mitigated by capped volume density and mandatory 3-frame measurement.
