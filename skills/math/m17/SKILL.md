---
name: plane-chromatic-number
description: AI-agnostic skill for Hadwiger–Nelson unit-distance bounds: Moser spindle and Golomb graph backtracking, 7-color hexagonal tiling boundary gaps, and separating ordinary χ(ℝ²) from measurable density bounds.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# The Chromatic Number of the Plane: Moser Spindles, Hexagonal Tilings & the Open {5, 6, 7} Window (Folio M.17)

A plain-text companion to the essay at https://informatico.ai/math/m17/ (`M.17 · Chromatic Number of the Plane & Hadwiger–Nelson Bounds · REV 1.0`, `REV 1.0`, redated `2026-11-29`).

## The governing relation
`5 ≤ χ(ℝ²) ≤ 7 · d_in = d < 1 < d_same = (√7 / 2) d  ⇔  d ∈ (2 / √7, 1) · L_tip(θ) = 2 √3 sin(θ / 2) = 1 at θ* = 2 arcsin(1 / (2 √3))`

## Rules the essay derives
1. Keep the ordinary chromatic number χ(ℝ²) ∈ {5, 6, 7} separate from measurable chromatic bounds and density linear programs such as de Oliveira Filho & Vallentin (2010).
2. When constructing the 7-color periodic hexagonal tiling on the 60-degree dual lattice e_1 = r(3/2, √3/2), e_2 = r(0, √3), use (i − 2j) mod 7 (not (i + 2j) mod 7, which collides at offset (2, −1)).
3. Compute polygon-to-polygon distance d_same = (√7 / 2) d for regular hexagons of diameter d so the valid open window is d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), and note half-open boundary assignment.
4. Verify every finite unit-distance graph by checking all edge lengths to machine precision and running exhaustive backtracking before claiming χ ≥ 4, and state plainly which larger 5-chromatic counts come from cited abstracts rather than local computation.

## How it works, in four stages
- Stage 1 (Compactness and the Four-Color Floor, 1951–1961): Coloring every point of the infinite Euclidean plane without a monochromatic pair at distance one reduces to finite subgraphs through the compactness theorem of de Bruijn and Erdős (1951, DOI 10.1016/S1385-7258(51)50053-7). In this folio's verifier, the seven-vertex, eleven-edge Moser spindle (Moser & Moser 1961, DOI 10.1017/S0008439500025765) is built from two 60-degree unit rhombi rotated apart by θ* = 2 arcsin(1 / (2√3)) ≈ 33.5573°. Exhaustive backtracking finds 0 proper 3-colorings and 384 proper 4-colorings, whereas dropping the eleventh tip-to-tip edge immediately allows 12 proper 3-colorings.
- Stage 2 (Comparing Moser and Golomb Four-Chromatic Obstructions): The folio's verifier also builds the ten-vertex, eighteen-edge Golomb unit-distance graph from a center, a regular unit hexagon on the unit circle, and an inner unit equilateral triangle of circumradius 1/√3 rotated by ψ = arccos(1 / (2√3)) ≈ 73.2213°. Exhaustive search counts 0 proper 3-colorings and 2,280 proper 4-colorings. Yet the two graphs differ sharply in packing ratio: the Moser spindle has independence number α = 2 (ratio |V|/α = 7/2 = 3.5), while the Golomb graph has α = 4 (ratio 10/4 = 2.5 < 3) and still forces four colors through structural coupling.
- Stage 3 (The Seven-Color Hexagonal Ceiling and Its Open Diameter Window): Tiling the plane with half-open flat-top regular hexagons of diameter d = 2r on the dual triangular lattice and coloring cell (i, j) by (i − 2j) mod 7 puts the nearest matching centers at distance √21 r. Measuring the minimum polygon-to-polygon distance between matching hexagons gives d_same(d) = (√7 / 2) d ≈ 1.3229 d, wider than the circumcircle lower bound ((√21 − 2) / 2) d ≈ 1.2913 d. Requiring d_in = d < 1 < d_same opens the interval d ∈ (2/√7, 1) ≈ (0.7559, 1.0000), balanced at d_bal = 4 / (2 + √7) ≈ 0.8610. Exhaustive search over all periodic linear lattice k-colorings of regular hexagons shows d_same / d_in ≤ 0.5000 for k = 4 or 5 and √3 / 2 ≈ 0.8660 for k = 6.
- Stage 4 (Five-Chromatic Finite Graphs and the Open {5, 6, 7} Window, 2018–2020): Aubrey de Grey (2018, arXiv:1804.02385) announced a family of finite unit-distance graphs in the plane that are not 4-colorable, with the smallest reported graph having 1,581 vertices, lifting the lower bound to five. Exoo and Ismailescu (2020, DOI 10.1007/s00454-019-00058-1; preprint arXiv:1805.00157) published an alternate construction showing any 4-coloring of the plane contains a monochromatic unit pair. Using clausal proof minimization, Heule (2018, arXiv:1805.12181) reported 553-vertex 5-chromatic graphs, and Parts (2020, arXiv:2010.12665) reported a 509-vertex, 2,442-edge graph. Separately, de Oliveira Filho and Vallentin (2010, DOI 10.4171/JEMS/236) used Fourier analysis and linear programming to bound the upper density of measurable distance-avoiding sets in ℝ^n, a distinct measurable-coloring setting. Whether χ(ℝ²) equals 5, 6, or 7 remains open.

## Reference values stated in the essay
- **Same-Color Hexagon Gap (d_same)**: `d_same = 1.1641 (d_in = 0.8800 · ratio √7/2 = 1.3229)`
- **7-Color Tiling Margin & Regime**: `Margin +0.1200 · Valid 7-Coloring (window 0.7559 < d < 1.0000)`
- **Spindle Tip-to-Tip Chord L_tip(θ)**: `L_tip(33.56°) = 1.0001 (unit edge closed · θ* = 33.5573°)`
- **Finite Obstructions & Open Window (Fixed Text)**: `Fixed Text · Moser (7v, 11e, 384 4-col.) · Golomb (10v, 18e, 2,280 4-col.) · Open χ(ℝ²) ∈ {5, 6, 7}`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/math/m17/verify_m17_plane_chromatic.py
python skills/math/m17/verify_m17_plane_chromatic.py --planted-defect
```

## Primary source
- https://doi.org/10.1007/s00454-019-00058-1 (Scite report: https://scite.ai/reports/10.1007/s00454-019-00058-1)
- What the essay compares against: Computed offline: Moser (7v, 11e, 0 three-colorings, 384 four-colorings, α = 2, 7/α = 3.5) · Golomb (10v, 18e, 0 three-colorings, 2,280 four-colorings, α = 4) · Hex tiling d_min = 0.7559, d_bal = 0.8610, d_same(0.88) = 1.1641 · θ* = 33.5573°

## Recent research context
- **Finite Unit-Distance Webs Push the Plane Coloring Floor to Five While Seven Hexagons Hold the Ceiling**: Offline backtracking on the 7-vertex Moser spindle (384 four-colorings) and 10-vertex Golomb graph (2,280 four-colorings) establishes χ ≥ 4, while polygon-to-polygon distance on the (i − 2j) mod 7 hexagonal tiling opens d ∈ (0.7559, 1.0000) for χ ≤ 7. Cited 2018–2020 abstracts (down to 509 vertices and 2,442 edges) place the open window at χ(ℝ²) ∈ {5, 6, 7}.
