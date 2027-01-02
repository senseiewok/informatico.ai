---
name: archigram-hightech-exoskeleton
description: Untested explanatory statics caveat (not a structural design method, not verified for construction) estimating gerberette lever balance under stated assumptions, 3D bay matrix rank, and about 7-15 yr shearing layers; no number may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# From Archigram's Plug-In Megastructures to British High-Tech Exoskeletons: Gerberette Cantilevers, Maxwell Space Frames & Shearing-Layer Pods (Folio A.04)

A plain-text companion to the essay at https://informatico.ai/architecture/a04/ (`A.04 · Archigram to High-Tech Exoskeletons · Teaching Model`, `REV 1.3`, redated `2026-11-14`).

## The governing relation
`T_tie = V_p · (a / c) · b − 3j + 6 = s − m · τ_pod ≪ τ_frame`

## Rules the essay derives
1. Explanatory, untested model only, not a structural design method (no number here may be used on a real structure): under stated assumptions (V_p = 4,800 kN), estimate T_tie = V_p * (a / c) and C_col = V_p * (1 + a / c), with surrogate SF = 3.12 * (1,280 / max(100, T_tie)) flagging SF < 1.50 above 2,662.4 kN.
2. Check 3D pin-jointed bay rigidity by equilibrium matrix rank, not b - 3j + 6 = s - m by itself (Pellegrino & Calladine 1986, DOI 10.1016/0020-7683(86)90014-4): in an untested 8-joint, 18-bar bay, one diagonal per face gives rank 18 (s = 0, m = 0) while 3-face X-bracing gives rank 15 (s = 3, m = 3); about 48 m clear span and 15 yr / 100 yr lifetimes remain fixed reference text, not verified on the building.
3. Treat separating shorter-lived services (about 7-15 yr in Brand 1994) from long-lived structure (about 30-300 yr in Brand 1994; Habraken 2021, DOI 10.4324/9781003014713) as an untested concept caveat that might not fit real codes.

## How it works, in four stages
- Stage 1 (Archigram Plug-In Matrix, 1961–1964): Cook's Plug-In City and Herron's Walking City picture frames that could carry capsules (Beslioglu 2014, DOI 10.4995/vlc.2014.1829; about 15 yr and 100 yr remain untested illustrative caveats).
- Stage 2 (Pompidou Gerberette Lever, 1971–1977): Under stated assumptions (V_p = 4,800 kN, a = 1.60 m, c = 6.00 m), estimated T_tie = V_p·(a/c) = 1,280.0 kN and C_col = 6,080.0 kN (untested model estimates, not real loads).
- Stage 3 (3D Bay Matrix & Perimeter Masts, 1978–1986): In an untested 8-joint, 18-bar bay, one diagonal per face gives rank 18 (s = 0, m = 0); X-bracing 3 faces gives rank 15 (s = 3, m = 3; DOI 10.1016/0020-7683(86)90014-4).
- Stage 4 (Brand's Shearing Layers, 1994): Brand separates structure (about 30–300 yr) from faster-aging services (about 7–15 yr); outside risers could remain an untested proposal, not verified on buildings.

## Reference values stated in the essay
- **Exoskeleton Clear Span (Reported)**: `About 48 m (fixed reference text)`
- **Gerberette Tie-Rod Tension (Model)**: `1,280.0 kN (SF = 3.12, illustrative)`
- **Shearing-Layer Ratio (Illustrative)**: `τ_pod = 15 yr / τ_frame = 100 yr (fixed text)`
- **3D Bay Matrix & Surrogate Tie Check**: `m = 0 (8-joint bay model) · SF ≥ 1.50 (illustrative)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a04/verify_a04_gerberette_exoskeleton.py
python skills/architecture/a04/verify_a04_gerberette_exoskeleton.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/0020-7683(86)90014-4 (Scite report: https://scite.ai/reports/10.1016/0020-7683(86)90014-4)
- What the essay compares against: Assumed & illustrative estimates: T_tie = 4,800 × 1.60 / 6.00 = 1,280.0 kN (V_p assumed) · SF = 3.12 illustrative · about 48 m fixed · 8-joint bay m = 0

## Recent research context
- **From Archigram's 1964 Plug-In Capsules to High-Tech Exoskeletons: A Lever Model of the Gerberette**: Connecting Cook & Herron's Plug-In drawings (Beslioglu 2014, DOI 10.4995/vlc.2014.1829) with Centre Pompidou gerberettes (Hamzeian 2018, DOI 10.1201/9780429506208-91) and Pellegrino–Calladine matrix rank (DOI 10.1016/0020-7683(86)90014-4), this untested model estimates T_tie = 1,280.0 kN under stated assumptions; no figure may be used on a real structure.
