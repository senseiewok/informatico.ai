---
name: planar-distinct-distances
description: AI-agnostic skill for Erdős distinct distances in the plane: integer norms on square grids and clipped Eisenstein hexagons, Cauchy–Schwarz quadruple bounds, crossing-number density guards, and rational 3D rigid-motion line lifts.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Distinct Distances in the Plane: Square vs. Hexagonal Lattices, Rigid-Motion Lifts & the Open Log-Root Gap (Folio M.18)

A plain-text companion to the essay at https://informatico.ai/math/m18/ (`M.18 · Planar Distinct Distances & 3D Rigid-Motion Line Lifts · REV 1.0`, `REV 1.0`, redated `2026-12-01`).

## The governing relation
`Ω(n / log n) ≤ g(n) ≤ O(n / √log n) · d_sq² = Δx² + Δy² · d_hex² = Δa² + Δa Δb + Δb² · D(P) ≥ n²(n − 1)² / Q(P)`

## Rules the essay derives
1. Deduplicate planar lattice distances via integer quadratic forms (Δx² + Δy² on Z² and Δa² + Δa Δb + Δb² on the 60-degree Eisenstein lattice) rather than floating-point square roots.
2. Clip finite 60-degree lattice samples to the symmetric hexagon H_R = {|a|, |b|, |a + b| ≤ R} (3R(R + 1) + 1 points) rather than an unclipped m × m rhombus, and state plainly that H_R is an upper-bound construction rather than a global minimum.
3. Enforce the edge-density guard e ≥ 4v before applying the cubic crossing-number bound cr(G) ≥ e³ / (64 v²), falling back to Euler's linear floor max(0, e − 3v + 6) on sparser graphs.
4. Separate unit-prefactor scaling curves (n / ln n and n / √(ln n) with c = 1) from asymptotic Ω and O theorems whose constants are not calibrated on small grids.

## How it works, in four stages
- Stage 1 (Two-Circle Intersections and Integer Lattice Ceilings): Pick any two distinct points p_1 and p_2 from an n-point planar set P with D = D(P) non-zero pairwise distances. Every remaining point lies on one of D concentric circles around p_1 and one of D concentric circles around p_2, and two distinct circles meet in at most 2 points, giving n − 2 ≤ 2 D² and the elementary floor D(P) ≥ ⌈√((n − 2)/2)⌉. On the upper side (Erdős 1946, DOI 10.2307/2305092), the m × m square grid S_m = {0..m − 1}² keeps squared distances inside integers Δx² + Δy² ≤ 2(m − 1)². At m = 6 (36 points), the 3–4–5 Pythagorean tie 0² + 5² = 3² + 4² = 25 drops 20 offset pairs to D_sq(6) = 19.
- Stage 2 (Clipped Eisenstein Hexagons vs. Unclipped Rhombi): Replacing the square grid with the 60-degree triangular lattice (x, y) = (a + b/2, (√3/2) b) turns squared distances into Eisenstein integer norms Δa² + Δa Δb + Δb². Shape matters as much as lattice angle: an unclipped 6 × 6 sixty-degree rhombus {0..5}² stretches its obtuse diagonal to 3 × 5² = 75 and yields 20 distinct distances—one worse than S_6. Clipping to the symmetric hexagonal patch H_R = {|a|, |b|, |a + b| ≤ R} of n_hex = 3R(R + 1) + 1 points caps the norm at 4R²; at R = 3, H_3 holds 37 points yet determines 15 distinct distances (ratio D_hex √(ln 37) / 37 = 0.7704 vs. 0.9991 on S_6).
- Stage 3 (Cauchy–Schwarz Quadruples and Crossing-Number Bounds): Writing m_r for the number of ordered point pairs at distance r > 0 gives ∑ m_r = n(n − 1) and equal-length quadruple count Q(P) = ∑ m_r². Cauchy–Schwarz yields D(P) ≥ n²(n − 1)² / Q(P), producing integer lower bounds of 14 on S_6 (Q = 115,120) and 11 on H_3 (Q = 175,248). To bound Q(P) or point-curve incidences on arbitrary point sets, Székely (1997, DOI 10.1017/S0963548397002976) combined Szemerédi–Trotter incidence geometry (1983, DOI 10.1007/BF02579194) with graph crossing numbers: Euler's planar edge ceiling e ≤ 3v − 6 gives cr(G) ≥ e − 3v + 6, and vertex sampling at p = 4v / e when e ≥ 4v yields cr(G) ≥ e³ / (64 v²).
- Stage 4 (Elekes–Sharir–Guth–Katz 3D Rigid-Motion Line Lifts and the Open Gap): Elekes and Sharir (2011, DOI 10.1017/S0963548311000137; arXiv:1005.0982) mapped equal-length pairs (p, q) and (p', q') to orientation-preserving planar rigid motions carrying p to p' and q to q'. Parameterizing proper rotations by center (c_x, c_y) and z = cot(θ/2) sends (p, p') to an affine line ℓ_{p,p'}(z) in ℝ³. Across all 5,184 ordered pair-quadruples of S_3, this folio's rational verifier finds 0 false intersections and splits all 1,248 equal-length quadruples into 968 finite-z rotations (280 half-turns at z = 0) plus 280 parallel translations. Guth and Katz (2015, DOI 10.4007/annals.2015.181.1.2; arXiv:1011.4105) applied polynomial ham-sandwich partitioning and Salmon's flecnode polynomial on ruled surfaces to reach g(n) ≥ c n / log n, leaving the √(log n) gap to O(n / √log n) open.

## Reference values stated in the essay
- **Square Grid S_m Distances**: `S_6 (36 pts): D_sq = 19 · D_sq √(ln n)/n = 0.9991 · floor ⌈√((n−2)/2)⌉ = 5`
- **Hexagonal Patch H_R Distances**: `H_3 (37 pts): D_hex = 15 · D_hex √(ln n)/n = 0.7704 (unclipped 6×6 rhombus: 20)`
- **Unit-Prefactor Curves (c = 1 at n_hex)**: `c = 1 curves (n = 37): n^(4/5) = 17.9706 · n/ln n = 10.2467 · √(ln n) = 1.9002`
- **3D Lift & Open Window (Fixed Text)**: `Fixed Text · S_3 lift: 968 rot. + 280 trans. = 1,248 quads · Ω(n/log n) vs. O(n/√log n)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/math/m18/verify_m18_distinct_distances.py
python skills/math/m18/verify_m18_distinct_distances.py --planted-defect
```

## Primary source
- https://doi.org/10.4007/annals.2015.181.1.2 (Scite report: https://scite.ai/reports/10.4007/annals.2015.181.1.2)
- What the essay compares against: Computed offline: S_6 (36 pts, D_sq = 19, Q = 115,120, CS floor = 14, D√(ln n)/n = 0.9991) · H_3 (37 pts, D_hex = 15, Q = 175,248, CS floor = 11, D√(ln n)/n = 0.7704, unclipped 6×6 rhombus = 20) · S_3 3D lift (5,184 quadruples: 968 finite-z rotations + 280 translations = 1,248, 0 false intersections)

## Recent research context
- **Hexagonal Norms Hold 37 Points to 15 Distances While 3D Rigid-Motion Lines Lift the General Floor**: Integer norm enumeration gives 19 distances on S_6 (36 points) and 15 on the clipped Eisenstein hexagon H_3 (37 points, vs. 20 on an unclipped 6×6 rhombus), while rational 3D line lifting on S_3 decomposes all 1,248 equal-length quadruples into 968 rotations plus 280 translations alongside the open gap between Ω(n / log n) and O(n / √log n).
