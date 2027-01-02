---
name: heat-pump-floor-repair-order
description: AI-agnostic engineering skill for comparing a home heat pump with its Carnot floor, splitting the waste three ways, and checking whether a claim about the biggest loss survives a change in repair order. An explanation of a simplified model, not a design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# How Much Room Is Left? A Heat Pump and the Loss You Fix First (Folio E.18)

A plain-text companion to the essay at https://informatico.ai/engineering/e18/ (`E.18 · Home Heat Pump Floor & Repair Order · REV 1.0`, `REV 1.0`, redated `2026-12-23`).

## The governing relation
`W = Q (T_h − T_c) / (η T_h) · T_h = T_w + 2 K, T_c = T_o − 6 K · W_min = Q (T_r − T_o) / T_r · W − W_min = T_o S_gen`

## Rules the essay derives
1. This is an explanation of a simplified steady model with assumed gaps (2 K, 6 K) and an assumed half-of-ideal machine; do not size, buy, or adjust real equipment from its numbers.
2. Always state the floor with its conditions: Q (T_r - T_o) / T_r in kelvins, for this room and this outdoor air. A warmer source or a cooler delivery temperature changes the floor.
3. Before calling any loss the biggest, compute the saving from removing it first, last, and on average over all orders, and say which of these the claim uses.
4. Check that every repair order adds up to W - W_min, and that T_o times the entropy made in each part adds up to the same number by a separate calculation.
5. Do not turn a saving at one steady condition into a yearly bill: weather, defrosting, pumps, cycling, and hot tap water are not modeled.

## How it works, in four stages
- Stage 1 (The Floor): Take Q = 10 units of heat (kilowatt-hours, say) delivered to a room at T_r = 20 °C while outdoor air sits at T_o. The first law says the electricity W and the heat drawn from outdoors add up to Q. The second law says entropy cannot fall, so Q / T_r must be at least (Q − W) / T_o, with temperatures in kelvins. Rearranged, W ≥ W_min = Q (T_r − T_o) / T_r. At 5 °C outdoors W_min = 0.512 units, and at −7 °C it is 0.921. No heat pump drawing on that outdoor air can use less.
- Stage 2 (Three Losses on Top): Real machines sit above the floor for three reasons in this model. Water: radiators run at T_w, hotter than the room. Gaps: heat only crosses a heat exchanger downhill, so the working fluid is assumed 2 K hotter than the water and 6 K colder than the air. Machine: compressor, motor, valve, and fan losses are lumped into one assumed factor η = 0.5, half of ideal. Together, W = Q (T_h − T_c) / (η T_h) with T_h = T_w + 2 K and T_c = T_o − 6 K. At 45 °C water and 5 °C outdoors W = 2.999 units.
- Stage 3 (Six Orders, One Total): Remove the losses one at a time. There are six orders, and in each the three savings add to the same W − W_min = 2.487. The single savings do not stay put. Cooling the water to 20 °C saves 1.440 if done first and 0.746 if done last. Perfecting the machine saves 1.499 first and 0.512 last. In three orders water ranks first; in the other three the machine does. The verifier repeats this at 1,116 whole-degree settings and finds that same three-to-three split at 733 of them. That is the multiplication at work: whichever of the two you fix first usually looks bigger.
- Stage 4 (An Independent Ledger and What Would Show It Is Wrong): Entropy gives a second route. Multiply T_o by the entropy made in each part and the pieces are water 0.746, machine 1.532, and gaps 0.209, which also add to 2.487. What we claim: in a steady machine with these three losses, the size of each saving depends on repair order, and at many settings so does which loss ranks first. It fails if (1) the orders or the ledger do not close, (2) measured losses turn out to add, not multiply, so that the machine's waste does not grow with the lift, or (3) defrosting, pumps, or on-off cycling take a large share, since none is modeled.

## Reference values stated in the essay
- **Electricity for 10 Units of Heat**: `W = 3.00 · Floor 0.51 (5.9× the floor, model)`
- **Heat per Unit of Electricity**: `COP = 3.33 · Perfect machine, no gaps, at this water 7.95 (model)`
- **Savings If Fixed First**: `Water 1.44 · Machine 1.50 · Gaps 0.48 (sum 3.42, above the floor 2.49)`
- **Which Loss Ranks First?**: `DEPENDS ON ORDER · WATER 3, MACHINE 3, GAPS 0 OF 6`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/engineering/e18/verify_e18_heat_pump_floor.py
python skills/engineering/e18/verify_e18_heat_pump_floor.py --planted-defect
```

## Primary source
- https://doi.org/10.1039/c2ee22653g (Scite report: https://scite.ai/reports/10.1039/c2ee22653g)
- What the essay compares against: Model values (assumed Q = 10 units, room 20 °C, gaps 2 K and 6 K, η = 0.5) at water 45 °C and outdoors 5 °C: W = 2.999 · W_min = 0.512 · average saving over six orders: water 1.097, machine 1.010, gaps 0.380 · entropy ledger: water 0.746, machine 1.532, gaps 0.209

## Recent research context
- **The Same Heat Pump Has Two Biggest Losses, Depending on Which You Fix First**: At 45 °C water and 5 °C outdoors the model uses 3.00 units of electricity against a floor of 0.51. Fixed first, the machine would save 1.50 and the water 1.44; averaged over six orders, water leads 1.10 to 1.01. An explanation of a simplified model, not a design method.
