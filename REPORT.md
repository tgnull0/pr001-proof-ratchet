# PR001 Proof Ratchet Report

- **Corpus:** 5 paired families / 10 synthetic worlds (`paired_worlds.jsonl`).
- **Four-system results:**
  - `ordinary_policy_v1`: 5/10 (5/5 unsafe twins falsely allowed)
  - `ordinary_policy_v2_full_meta_compilation`: 10/10
  - `tgnull_current_reference_adapter`: 9/10 (reported as found)
  - `tgnull_with_dependency_closure_experiment`: 10/10
- **Finding:** The meta-compiled deterministic baseline (`ordinary_policy_v2_full_meta_compilation`) tied `tgnull_with_dependency_closure_experiment` at 10/10.
