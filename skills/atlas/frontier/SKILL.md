---
name: atlas-frontier
description: Epistemic grammar, typed dependency schema, squeeze bounds, and --planted-defect verifier for Informatico.ai's Frontier Atlas (/atlas/ and /es-mx/atlas/).
license: MIT
compatibility: Python 3.10+, Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# The Frontier Atlas · Grounded Math & Physics Map

- **Canonical URL**: https://informatico.ai/atlas/ (Spanish: https://informatico.ai/es-mx/atlas/)
- **Single Source of Truth**: `data/frontier_atlas.json` (mirrored byte-identically to `src/data/frontier_atlas.json`)
- **Validator & Verifier**: `python tools/check_frontier_atlas.py` and `python skills/atlas/frontier/verify_atlas_frontier.py`

## Epistemic Grammar

Every node in The Frontier Atlas carries:
1. **Origin**: `ai_verifier_frontier`, `human_landmark`, or `open_quest`.
2. **Epistemic State**: `PROVED_MEASURED`, `BOUND_CONSTRUCTED`, `SINGLE_RESULT_LEAD`, `CONJECTURE_PROPOSED`, or `OPEN_FRONTIER`.
3. **Checkable Representation**: `R1`–`R6` (math discovery forms) and `P-MEAS` / `P-DERIV` / `P-SIM` (physics forms).
4. **Typed Edges (no raw "unlocks")**: `FORMALIZES`, `REDUCES_TO`, `BOUNDS`, or `TRANSFERS_METHOD`.
5. **Squeeze Bounds**: for open optimization or asymptotic frontiers (`squeeze != null`), brackets the best constructive or experimental floor (`floor_value`) against the tightest certifying upper bound (`ceiling_value`), strictly requiring `closed = false` on non-proved nodes.
6. **Failure Drawer & Boundary Poke**: every open frontier and proposed conjecture records its active barrier, at least one failure or regime limit, and a falsifiable planted-defect toggle.

## Check it yourself

Run all commands from the repository root (`informatico.ai/`):

```bash
python tools/check_frontier_atlas.py
python skills/atlas/frontier/verify_atlas_frontier.py
python skills/atlas/frontier/verify_atlas_frontier.py --planted-defect
```
