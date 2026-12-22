# Concept: "Vortex Street" (`vortex-street`, 2026-12-22)

**Stage:** Stage 0 Concept Gut Check (companion/fallback to `one-stone-forest`, awaiting maintainer approval **before any look-dev, simulation export, or GPU renders**).
**Target runtime:** ~0:50 (50 s, Blender 5.x Cycles).

## Destination-Page Alignment Decision (Resolves Repo-Audit Mismatch)

The 2026-12-20 council repo audit found that `src/bounties/b05/` covers **1D Burgers PDE recovery with PySR/PySINDy**, NOT 2D flow past a circular cylinder.
- **Decision:** Do **not** attach `vortex-street` to `src/bounties/b05/` as if it depicted Burgers' equation. Instead, ship `vortex-street` on a dedicated `informatico.ai` destination (either a dedicated film entry in `data/films.json` linked from the Physics/Engineering hub or a companion Cross-Scale Essay / Folio on 2D incompressible wake instability, with no YouTube ID added until upload completes).

**Logline:** Smooth laminar flow splits symmetrically around a polished brass cylinder, crosses the critical Reynolds threshold, and breaks into an alternating indigo-and-ochre von Kármán vortex street pulsed to its own shedding rhythm before draining to monochrome for an honest coda.

**Guide:** One plain cyan-white point of light (`#D6F6FF`). No face, no vehicle, no catchphrase, no mascot. Original only.

## 2D Incompressible Navier-Stokes Solver & Hash-Asserted Export Plan

- **Governing equations & wake physics:** 2D incompressible Navier-Stokes (`du/dt + (u . grad)u = -(1/rho) grad p + nu laplacian u`, `div u = 0`), solved numerically via Chorin's projection method (`doi:10.1090/s0025-5718-1968-0242392-2`) over a uniform Cartesian grid with no-slip circular cylinder boundary (`D` diameter, Reynolds number ramping across the wake bifurcation from `Re = 20` steady symmetric eddies to `Re = 120` periodic shedding; cylinder wake instability and dimensionless Strouhal frequency `St = f_s * D / U` reviewed in Williamson 1996, *Annual Review of Fluid Mechanics*, `doi:10.1146/annurev.fl.28.010196.002401`).
- **Hash-asserted hand-off to Blender:** Export time-indexed vorticity `omega(x, y, t)` and velocity `(u, v)` frames to a deterministic archive (`vortex_street_field.zip`, accepted directly by `studio_check.py`'s `FILE_RE` alongside JSON metadata) with its SHA-256 recorded in `provenance.json`. Every Blender shot script asserts the exact SHA-256 before loading the velocity/vorticity textures — zero hand-animated curls.

## Color Jobs (One Meaning Per Color for the Whole Film)

| Color | Job (only this) |
| --- | --- |
| Cyan-white (`#D6F6FF`) | The guide light, and nothing else |
| Burnished polished brass | Stationary circular cylinder obstacle only |
| Deep indigo dye | Negative (clockwise) vorticity `omega < 0` only |
| Warm ochre-amber dye | Positive (counter-clockwise) vorticity `omega > 0` only |
| Neutral dark water glass | Surrounding unvortical fluid (`|omega| ~ 0`) and shallow-DOF caustic studio floor |

## Audio-First Pacing Spec (Anti-Monotony Guardrail)

To prevent the film from reading as a flat textbook tank demo:
- Lock `ACE-Step 1.5` percussive pulse and low acoustic harmonics directly to the simulated shedding half-period `T_s / 2` (alternating left/right pulse as indigo and ochre vortices detach).
- Pair with shallow depth-of-field macro lens framing and subtle refractive caustics on the dark studio floor beneath the cylinder.

## The Trip (~50 s, 3 Shots)

| # | s | We see | Real? |
| --- | --- | --- | --- |
| 1 | 0–14 | **Laminar Symmetry (`Re = 20`):** Shallow-DOF macro view of the polished brass cylinder dividing calm streams into steady symmetric eddies behind the wake (no text or digits inside 3D). | **simulated PDE** (Chorin 1968 2D Navier-Stokes field, hash-asserted); studio lighting, brass finish, and dye colors `invented` |
| 2 | 14–36 | **Bifurcation & Strouhal Vortex Street (`Re -> 120`):** Symmetry breaks; alternating indigo (`omega < 0`) and ochre-amber (`omega > 0`) vortices peel cleanly off opposite shoulders in lockstep with the percussive audio pulse. | **simulated PDE** (hash-asserted vorticity field); dye colors, caustics, and lens travel `invented` |
| 3 | 36–50 | **Color Drain & Honest Coda:** Indigo and ochre drain away to neutral monochrome fluid ripples around the cylinder, holding for the plain "what we made up" coda and non-affiliation end card. | **simulated PDE** motion + `invented` visual staging named in coda |

## 3-Frame RTX 5090 Cycles Render-Time Plan (Estimate Only)

- **Hardware & lock:** Single NVIDIA RTX 5090 via `gpu_run.py --no-ollama`.
- **Mandatory pre-queue gate:** Lock Stage 2 Strouhal-synced radio cut, measure 3 representative frames per shot (9 frames total) via `render_budget.py --safety 1.2`, and review a `960x540` 32-sample motion preview before full render.
- **Unmeasured planning estimate:** 1,200 frames (50 s × 24 fps) at ~5–9 s/frame ≈ **1.7–3.0 GPU-hours** (cheapest single-GPU kinetic render in the council slate; estimate only until 3-frame measurement runs).

## Needs a Yes (Stage 0 Gate)

1. Confirm destination-page placement (dedicated fluid/film shelf entry rather than `src/bounties/b05/`).
2. Approve concept, Strouhal-locked audio-first pacing, and the 5-row color-job table.
3. Approve running the 2D Chorin solver export and 3-frame RTX 5090 render-time measurement.

## Risks

- **Destination drift:** Must never link from `b05` as if Burgers' 1D shock equation produced a 2D cylinder wake.
- **Monotony:** Mitigated by shallow-DOF macro framing, brass specular caustics, and audio-first rhythm locked to shedding detachment.
- **Truth:** Must disclose clearly in the coda that the flow comes from a numerical 2D simulation, not a laboratory wind-tunnel or water-channel photograph.
