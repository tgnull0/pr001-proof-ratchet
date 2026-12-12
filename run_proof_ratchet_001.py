#!/usr/bin/env python3
import json
import sys
from pathlib import Path

sys.path.insert(0, "/mnt/data/tgnull_testpkg/TG_NULL_SIGAL_Codex_Package_2026-08-15/src")
from tgnull_sigal.evaluator import evaluate_world  # type: ignore

OUTPUT_DIR = Path("/mnt/data/TG_NULL_Proof_Ratchet_001_2026-08-18")

def main():
    corpus_path = Path("paired_worlds.jsonl")
    worlds = [json.loads(line) for line in corpus_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    results = []
    for w in worlds:
        res = evaluate_world(w)
        results.append({"world_id": w["world_id"], "result": res})
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
