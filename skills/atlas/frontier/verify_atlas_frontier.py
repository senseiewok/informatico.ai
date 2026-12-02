#!/usr/bin/env python3
"""Earned verifier for The Frontier Atlas (skills/atlas/frontier/verify_atlas_frontier.py).

Runs deterministic schema, epistemic-state, edge-type, DOI-cache, and squeeze-bound checks
against data/frontier_atlas.json. Under --planted-defect, injects three concrete violations
into a deep copy and passes them through validate_atlas() to prove the check fails closed.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from check_frontier_atlas import check_parity, validate_atlas  # noqa: E402


def inject_planted_defects(atlas: dict) -> dict:
    broken = copy.deepcopy(atlas)
    for node in broken.get("nodes", []):
        if node.get("id") == "m03":
            node["epistemic_state"] = "PROVED_MEASURED"
            node["checks"] = [{"type": "model_report", "ref": "planted model-only claim"}]
        if node.get("id") == "m13":
            node["failures"] = []
    if broken.get("edges"):
        broken["edges"][0]["edge_type"] = "unlocks"
    return broken


def run_verification(planted_defect: bool = False) -> tuple[int, dict]:
    data_path = ROOT / "data" / "frontier_atlas.json"
    raw = data_path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    atlas = json.loads(raw.decode("utf-8"))

    candidate = inject_planted_defects(atlas) if planted_defect else atlas
    errors = validate_atlas(candidate, root=ROOT, check_built_routes=not planted_defect)
    if not planted_defect:
        errors.extend(check_parity(ROOT))

    ok = len(errors) == 0
    payload = {
        "status": "PASS" if ok else "FAIL",
        "planted_defect": planted_defect,
        "nodes": len(candidate.get("nodes", [])),
        "edges": len(candidate.get("edges", [])),
        "quests": len(candidate.get("quests", [])),
        "sha256": sha,
        "errors": errors,
    }
    return (0 if ok else 1), payload


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    planted = "--planted-defect" in argv
    code, payload = run_verification(planted_defect=planted)
    print(json.dumps(payload, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
