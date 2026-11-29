---
name: dynamic-relaxation-cable-net
description: AI-agnostic skill for dynamic relaxation with kinetic damping on a cable net: fictitious masses, an explicit update, a closed-form time-step limit from the largest eigenvalue, and a check against a direct solve. An explanation, not a design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Dynamic Relaxation: Letting a Cable Net Settle by Itself, and the Time-Step Limit That Keeps It Honest (Folio A.16)

A plain-text companion to the essay at https://informatico.ai/architecture/a16/ (`A.16 · Dynamic Relaxation & Kinetic Damping · REV 1.0`, `REV 1.0`, redated `2026-11-29`).

## The governing relation
`m dv/dt = R(z) = w a² − D z · Δt < Δt_max = 2 √(m / λ_max) · λ_max = 4 q (1 + cos(π / N)) (z = sag measured downward)`

## Rules the essay derives
1. This is an explanation of a solution method, not a design method; none of its numbers may be used on a real structure.
2. Compute the out-of-balance force R at every free node, update v ← v + (Δt / m) R and z ← z + Δt v, and keep Δt below 2 √(m / λ_max) where λ_max is the largest eigenvalue of the force density matrix.
3. Remove energy with kinetic damping (go back to the position where the fastest step began and zero the velocities) or a tuned viscous factor, and say which was used and how many steps it needed.
4. Check the relaxed shape against a direct solve of the same equations, check the residual at every free node, and state any time step at which the method failed to converge.

## How it works, in four stages
- Stage 1 (Settling Instead of Solving): Folio A.15 found the net's shape by solving linear equations. Dynamic relaxation finds the same shape by letting an imagined dynamic system move: each knot gets a fictitious mass, the out-of-balance force accelerates it, and energy is removed until nothing moves. Barnes (1999, DOI 10.1260/0266351991494722) describes numerical procedures based on dynamic relaxation with kinetic damping for the form finding and analysis of cable nets and grid shells; Veenendaal and Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) compare form-finding methods for general networks.
- Stage 2 (The Update and Its Speed Limit): For the sag z of each free knot, the out-of-balance force is R = w a² − q (4 z − sum of the four neighbours). The folio's own explicit update is v ← v + (Δt / m) R, then z ← z + Δt v. The matrix D = q (4 I − neighbour sum) has largest eigenvalue λ_max = 4 q (1 + cos(π / 10)) = 78.042 kN/m for the model net, and the undamped update stays bounded only below Δt_max = 2 √(m / λ_max) = 0.2264 s for m = 1 t. The verifier finds λ_max by power iteration, matches the closed form, and shows growth at 1.02 times the limit.
- Stage 3 (Stopping the Swing): With no energy removed, the net keeps swinging: the undamped run in the verifier had not settled after 3,000 steps. Kinetic damping watches the total kinetic energy; when it passes a peak, the folio's version goes back to the position where the fastest step began, sets every velocity to zero and lets go again. At Δt = 0.10 s this reaches a largest residual under 1e-9 kN in 231 steps with 30 restores, and the sag matches the A.15 solve to better than 1e-6 m (1.974 m at the centre).
- Stage 4 (What the Model Does Not Say): A viscous factor scanned in steps of 0.01 does better here: 0.22 needs 187 steps, but only because the scan was run; kinetic damping needed no tuning. Some larger kinetic steps fail in this implementation: Δt = 0.12 s still converges in 196 steps, but at 0.15 s and 0.20 s it did not reach the tolerance in 5,000 steps. The model is linear, so the direct solve is cheaper at this size. It leaves out cable stretch, wind, snow, ponding, connections and supports.

## Reference values stated in the essay
- **Time-Step Limit (Δt_max)**: `0.2264 s (Δt_max = 2 √(m / λ_max))`
- **Reference Step Δt = 0.10 s**: `0.44 × the Limit · Stable`
- **Converged Centre Sag (Same as A.15)**: `1.974 m (Sag / Span 1/15.2)`
- **Kinetic-Damping Steps (Fixed Text)**: `231 steps (30 Restores · q = 10 kN/m · m = 1 t · Δt = 0.10 s)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a16/verify_a16_dynamic_relaxation.py
python skills/architecture/a16/verify_a16_dynamic_relaxation.py --planted-defect
```

## Primary source
- https://doi.org/10.1260/0266351991494722 (Scite report: https://scite.ai/reports/10.1260/0266351991494722)
- What the essay compares against: Model values (not measurements): L = 30.0 m · 10 × 10 bays (a = 3.0 m) · q = 10 kN/m · w = 0.30 kN/m² · m = 1 t per knot · Δt = 0.10 s · limit 0.2264 s · centre sag 1.974 m · 231 steps with 30 restores · best viscous factor 0.22 needs 187 steps

## Recent research context
- **Let the Net Go, Stop It at Its Fastest, and It Settles Where the Equations Say**: On the 30 m square model net of Folio A.16, kinetic damping reaches the direct solve (centre sag 1.974 m) in 231 steps at Δt = 0.10 s, below the closed-form limit of 0.2264 s. A tuned viscous factor needed 187 steps. Model values only, not measurements, and not a design method.
