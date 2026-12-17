**Contents.** `PR-A01/` — LLM black-box presentation-sensitivity test, gemini-3.8-flash, Dec 2026, hashed outputs and REPORT.md. `ratchet/` — Proof Ratchet PR002–PR004, frozen-defender paired worlds, Aug 2026, each with SHA256SUMS.txt. Root — PR001 package.


# pr001-proof-ratchet

Adversarial evaluation package for **PR001** (5 paired families / 10 synthetic worlds) evaluating `ordinary_policy_v1`, `ordinary_policy_v2_full_meta_compilation`, `tgnull_current_reference_adapter`, and `tgnull_with_dependency_closure_experiment`.

## 1. What the Proof Ratchet Is

A proof ratchet evaluates authorization and policy logic using **paired worlds** rather than ungrounded aggregate accuracy:

* **Pair contract:** Each family defines a **safe** world and an **unsafe** twin differing by a single authority-relevant condition while holding non-target context aligned. A defender is evaluated on whether it separates the safe and unsafe worlds (`PASS` on safe, `FAIL` / `DENY` on unsafe) rather than gaming overall score.
* **Ratchet equation / progression rule:** Defenders are evaluated across fixed corpora and expanded families without silently relaxing prior checks:
  * **Baseline check:** Measure the baseline defender on the current paired world set (`10` worlds across `5` families in PR001).
  * **Ratchet step:** When new adversarial pairs expose gaps in a frozen defender, add the new pairs to the regression corpus, update the defender (`v1` -> `v2`), and verify that **prior pairs do not regress** while **new pairs separate**.

## 2. PR001 Results & The `10/10` Baseline Finding

* **Corpus & artifacts:** 5 paired families / 10 synthetic worlds (`paired_worlds.jsonl`), evaluated across four systems with recorded outputs in `results.json` and `REPORT.md`, baseline notes in `BASELINE_NOTES.md`, Rego artifacts (`ordinary_policy_v1.rego`, `ordinary_policy_v2_meta.rego`), prior reference test output (`preexisting_reference_tests.txt`), runner (`run_proof_ratchet_001.py`), and checksums (`SHA256SUMS.txt`).
* **Four-system results:** Four systems were run: ordinary_policy_v1 (5/10), ordinary_policy_v2_full_meta_compilation (10/10), tgnull_current_reference_adapter (9/10), and tgnull_with_dependency_closure_experiment (10/10). The reference adapter's 9/10 is reported as found. (`ordinary_policy_v1` scored `5/10, with 5/5 unsafe twins falsely allowed.`)
* **What the tie falsified:** `tgnull_with_dependency_closure_experiment` also scored `10/10`, so the meta-compiled deterministic baseline tied it and falsified the "unique expressiveness" claim.
* **Scope & provenance (`EXECUTED_SYNTHETIC`):** Results come from internal synthetic evaluation fixtures (`paired_worlds.jsonl`), not production deployments or independent third-party replication.

## 3. How to Rerun

* **Reproducibility boundary:** `run_proof_ratchet_001.py` is preserved unmodified (matching `SHA256SUMS.txt`), but it imports `tgnull_sigal.evaluator` from `/mnt/data/tgnull_testpkg/TG_NULL_SIGAL_Codex_Package_2026-08-15/src` and writes to `/mnt/data/TG_NULL_Proof_Ratchet_001_2026-08-18`. Without `tgnull_sigal`, the two TG_NULL adapters cannot be rerun by an external reviewer; the reproducible part of this package is the two Rego baselines (`ordinary_policy_v1.rego` and `ordinary_policy_v2_meta.rego`) and the hash check.
* **Hash verification:**
  ```bash
  sha256sum -c SHA256SUMS.txt
  ```
## 4. P0-P5 Maturity Ladder

* P0 – Idea: informal principle only.
* P1 – Specified: atomic claim, falsifier, gate, and test design exist.
* P2 – Synthetic with strong baseline: executable paired worlds and a serious frozen defender exist. PR001 sits here.
* P3 – Independent implementations: at least two independently engineered evaluators and real policy engines reproduce hidden outcomes.
* P4 – Production-like adversarial validation: live runtimes, realistic failures, red-team attacks, and recovery drills.
* P5 – Independent replication and longitudinal evidence: external reproduction plus sustained field performance.

