---
name: force-density-cable-net
description: AI-agnostic skill for the force density method, fixing force-to-length ratios in a tension-only cable net so its equilibrium shape solves as a linear system, with a worked square net and its continuous membrane limit. An explanation, not a design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Cable Nets and the Force Density Method: Turning a Hanging Shape into a Linear System (Folio A.15)

A plain-text companion to the essay at https://informatico.ai/architecture/a15/ (`A.15 · Cable Nets & the Force Density Method · REV 1.0`, `REV 1.0`, redated `2026-11-28`).

## The governing relation
`q_j = s_j / l_j · D x = p − D_f x_f · D = Cᵀ Q C · s_j = q_j l_j · ∇²z = −w / q (z = sag measured downward, continuous limit)`

## Rules the essay derives
1. This is an explanation of a shape-finding method, not a design method; none of its numbers may be used on a real structure.
2. Set a force density q_j = s_j / l_j for every bar; node equilibrium Σ q_j (x_k − x_i) + p_i = 0 is then linear in the coordinates.
3. Assemble D = Cᵀ Q C from the branch–node matrix C and solve D x = p − D_f x_f separately for x, y and z; recover bar forces as s_j = q_j l_j.
4. Check equilibrium residuals at every free node, check that all q_j > 0 gives an all-tension net, and compare a uniform-q net with the continuous limit ∇²z = −w / q.

## How it works, in four stages
- Stage 1 (Shape Finding vs. Analysis): Cables carry only tension, so a net has no shape until its forces are chosen. Linkwitz and Schek (1971, DOI 10.1007/BF00532146) examined prestressed cable-net calculation; Schek (1974, DOI 10.1016/0045-7825(74)90045-0) published The force density method for form finding and computation of general networks; Veenendaal and Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) compared network form-finding methods.
- Stage 2 (The Force Density Ratio): Write each bar force s_j as q_j times its length l_j. Node equilibrium Σ s_j (x_k − x_i) / l_j + p_i = 0 becomes Σ q_j (x_k − x_i) + p_i = 0, where the unknown lengths have canceled. With every q_j fixed, free-node coordinates solve the linear system D x = p − D_f x_f, with D = Cᵀ Q C built from the branch–node matrix C.
- Stage 3 (A Worked Net): A 30.0 m square net of 10 × 10 bays (a = 3.0 m) with 40 fixed edge nodes, q = 10 kN/m across 220 bars and w = 0.30 kN/m² (2.7 kN on each of 81 free nodes) solves to a center sag of 1.974 m (1/15.2 of span). Plan drift is zero, every bar stays in tension (30.00 kN to 30.99 kN), and the verifier's equilibrium residual vanishes to machine precision.
- Stage 4 (Membrane Limit & Model Bounds): Under uniform q, the discrete Poisson sag approaches ∇²z = −w / q with center sag z_c = 0.07367 w L² / q = 1.989 m. The 10-bay net reaches 0.992 of z_c, and halving spacing cuts the gap about fourfold (0.99222, 0.99804, 0.99951 at 10, 20 and 40 bays). The model omits cable stretch, wind, snow drift, ponding, connections, masts and edge cables.

## Reference values stated in the essay
- **Center Sag (z_max)**: `1.974 m (Sag / Span 1/15.2)`
- **Largest Bar Force (s_max)**: `30.99 kN (Edge Bar · All Bars in Tension)`
- **Continuous Membrane Sag (z_c)**: `1.989 m (z_c = 0.07367 w L² / q)`
- **Net / Membrane Ratio (Fixed Text)**: `0.992 (10 × 10 Bays · Same for Every q and w)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a15/verify_a15_force_density_net.py
python skills/architecture/a15/verify_a15_force_density_net.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/0045-7825(74)90045-0 (Scite report: https://scite.ai/reports/10.1016/0045-7825(74)90045-0)
- What the essay compares against: Model values (not measurements): L = 30.0 m · 10 × 10 bays (a = 3.0 m) · q = 10 kN/m · w = 0.30 kN/m² · center sag 1.974 m (1/15.2 of span) · largest bar force 30.99 kN · continuous membrane sag 1.989 m · ratio 0.992

## Recent research context
- **Fix the Force per Meter, and the Hanging Shape Becomes Linear**: A 30 m square model net with one force density (q = 10 kN/m) and a uniform roof load (w = 0.30 kN/m²) solves to a center sag of 1.974 m with every bar in tension, 0.992 of the continuous membrane value 1.989 m. Model values only, not measurements, and not a design method.
