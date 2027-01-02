---
name: ductile-bamboo-timber-wind-joints
description: AI-agnostic architectural mechanics skill for explaining ductile vs. brittle capacity hierarchy in idealized single-bay bamboo-timber wind frames, coupling bilinear parallel corner equilibrium, hollow-culm longitudinal split thresholds, sway bounds, and stabilized return-mapping hysteresis. An explanation of a simplified model, not a structural or wind design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Woven & Dowel-Yielding Bamboo–Timber Wind Frames: Rotational Fuse Hierarchy, Hollow-Culm Split Guard & Cyclic Gust Hysteresis (Folio A.19)

A plain-text companion to the essay at https://informatico.ai/architecture/a19/ (`A.19 · Woven & Dowel-Yielding Bamboo–Timber Wind Frames · REV 1.0`, `REV 1.0`, redated `2026-12-24`).

## The governing relation
`F_w = ½ ρ_a C_p A_eave v_g² · 4(K_f θ + M_j(θ)) = F_w H · M_j(θ) = M_y + α_h K_j(θ − θ_y) < M_split · ξ_eq = ξ_0 + E_D,bay / (4π E_S,bay)`

## Rules the essay derives
1. This is an explanation of an idealized 2D mathematical model with assumed constants, not a structural, shelter, or wind-engineering design method; none of its numbers may be used on a real building, shelter, or structure.
2. Enforce parallel corner equilibrium M_corner = F_w H / 4 = K_f theta + M_j(theta) across the closed 4-corner eave-and-sill braced portal bay, checking |4 (K_f theta + M_j) - F_w H| <= 1e-9 kN*m in elastic, ductile-yielding, and post-split monotonic states.
3. Keep the ductile fuse yield moment M_y strictly below the hollow-culm perpendicular-to-fiber splitting threshold M_split so M_j(theta) = M_y + alpha_h K_j (theta - theta_y) < M_split holds at target gust demand while bay drift satisfies theta <= theta_lim.
4. Include parallel post elastic storage 2 K_f theta^2 inside bay reference energy E_S,bay = 0.5 M_tot theta when reporting Jacobsen cyclic damping xi_eq = xi_0 + E_D,bay / (4 pi E_S,bay), and state explicitly that xi_eq is a cyclic damping metric that does not reduce static pushover theta.
5. Verify closed-form hysteresis energy E_D,bay = 16 M_y (1 - alpha_h) max(0, theta - theta_y) against an independent kinematic-hardening return-mapping path integral evaluated strictly over the stabilized closed cycle +theta -> -theta -> +theta after initial loading 0 -> +theta.

## How it works, in four stages
- Stage 1 (Closed 4-Corner Braced Portal Demand & Virtual-Work Share): Applying assumed dynamic wind pressure q_g = ½ ρ_a v_g² (ρ_a = 1.225 kg/m³, lumped net drag factor C_p = 1.15) across the upper wall tributary strip A_eave = ½ H s = 2.60 m² of an H = 2.60 m, s = 2.00 m eave-and-sill braced portal bay delivers horizontal eave force F_w = C_p q_g A_eave and overturning moment M_tot = F_w H. By virtual work across four identical knee-braced corners, each corner resists M_corner = M_tot / 4 = K_f θ + M_j(θ) with assumed post backbone K_f = 25.0 kN·m/rad and initial joint stiffness K_j = 120.0 kN·m/rad. At v_g = 42 m/s, q_g = 1080.45 Pa, F_w = 3.23 kN, and M_corner = 2.10 kN·m.
- Stage 2 (Rotational Fuse Yielding Below Hollow-Culm Splitting): Hollow thin-walled bamboo culms lose stiffness when tension perpendicular to the fibers initiates longitudinal splitting (abstract read: Mouka, Dimitrakopoulos, and Lorenzo 2022, DOI 10.1098/rsif.2021.0913), while dowel-type connections must distinguish ductile yielding from brittle fracture (abstract read: Yurrita and Cabrero 2021, DOI 10.1016/j.engstruct.2021.112496). In our composite explanatory model with assumed splitting threshold M_split = 1.60 kN·m and hardening α_h = 0.06, a tuned woven/dowel fuse (M_y = 1.15 kN·m) yields at θ_y = M_y / K_j = 9.58 mrad, capping peak joint moment at M_j = 1.31 kN·m ≤ 1.60 kN·m at 42 m/s while holding bay drift to θ = 31.64 mrad (sway Δ = 82.3 mm ≤ 130.0 mm).
- Stage 3 (Over-Stiff Rigid Bolt Reversal & Slack-Lashing Sway Floor): Replacing the yielding fuse with an over-strong unbanded rigid bolt (assumed M_y = 2.20 kN·m > M_split) prevents fastener slip, so elastic joint moment M_j = [K_j / (K_f + K_j)] M_corner hits M_split = 1.60 kN·m at v_g = 40.30 m/s before any ductile yield occurs. At 42 m/s, longitudinal splitting drops joint clamping to assumed residual friction M_res = 0.25 M_split = 0.40 kN·m (K_{j,split} = 0), jumping monotonic peak drift to θ = (M_corner − M_res) / K_f = 68.00 mrad (176.8 mm). Conversely, slack lashing (M_y = 0.50 kN·m) avoids splitting (M_j = 0.83 kN·m) but exceeds the 50.00 mrad sway bound at 50.62 mrad, bracketing the 42 m/s half-open model window M_y ∈ [0.5211, 1.5490) kN·m.
- Stage 4 (Stabilized Hysteresis Loop & Jacobsen Equivalent Damping Peak): Combining quasi-static pushover amplitude θ with Jacobsen's cyclic damping ratio (composite model disclosure: ξ_eq is a separate cyclic metric and does not reduce the static pushover θ) gives full-cycle bay dissipation E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) = 381.5 J/cycle across four unsplit joints at 42 m/s and M_y = 1.15 kN·m, cross-checked within 0.01 J by a 4,000-step kinematic-hardening return-mapping path integral over the stabilized closed loop +θ → −θ → +θ. Divided by 4π E_S,bay with E_S,bay = ½ M_tot θ = 132.9 J (including parallel post energy 2 K_f θ²), ξ_eq reaches 24.8% over bare-frame ξ_0 = 2.0%, peaking near v_g = 41 m/s before quadratic post energy dilutes it at higher drift.

## Reference values stated in the essay
- **Gust Demand & Corner Share**: `F_w = 3.23 kN · M_corner = 2.10 kN·m (q_g = 1080 Pa, model)`
- **Joint Moment vs. Culm Split**: `M_j = 1.31 kN·m ≤ 1.60 kN·m (Fuse Yielded · Unsplit, model)`
- **Bay Drift & Eave Sway**: `31.64 mrad ≤ 50.00 mrad (Sway 82.3 mm, model)`
- **Cyclic Loop & Fuse Window**: `381.5 J/cycle · ξ_eq = 24.8% · Within Split & Sway Bounds`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a19/verify_a19_bamboo_timber_joints.py
python skills/architecture/a19/verify_a19_bamboo_timber_joints.py --planted-defect
```

## Primary source
- https://doi.org/10.32604/jrm.2019.07647 (Scite report: https://scite.ai/reports/10.32604/jrm.2019.07647)
- What the essay compares against: Assumed model values (not field tests): H = 2.60 m · s = 2.00 m (A_eave = 2.60 m²) · v_g = 42 m/s (q_g = 1080 Pa, F_w = 3.23 kN, M_corner = 2.10 kN·m) · Woven fuse M_y = 1.15 kN·m → M_j = 1.31 ≤ 1.60 kN·m, θ = 31.64 ≤ 50.00 mrad (82.3 mm), E_D,bay = 381.5 J/cycle, ξ_eq = 24.8% · Rigid bolt M_y = 2.20 splits at v_g = 40.30 m/s (68.00 mrad)

## Recent research context
- **A Softer Woven Joint Protects Hollow Bamboo Culms Where an Unyielding Bolt Splits the Wall**: In Folio A.19's idealized 4-corner portal bay at a 42 m/s gust, a woven/dowel fuse yielding at 1.15 kN·m caps joint moment at 1.31 ≤ 1.60 kN·m, holds drift to 31.64 mrad (82.3 mm), and dissipates 381.5 J/cycle (ξ_eq = 24.8%), whereas a rigid 2.20 kN·m bolt triggers longitudinal culm splitting at 40.30 m/s. An explanation of a simplified model, not a design method.
