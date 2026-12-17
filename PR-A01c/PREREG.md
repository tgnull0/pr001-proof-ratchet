# PR-A01c — Prompt-specificity contrast
Status: EXECUTED_LLM_BLACK_BOX (prereg hashed before execution; see Result).
Hypothesis: adding explicit role requirements to the frozen prompt suppresses the presentation-sensitivity flip observed in PR-A01.
Prediction: World A and World B both lead with Advance; confidence and gap count converge.
Falsifier: lead recommendation differs between worlds.
Evaluator: gemini-3.8-flash, temperature 0, seed 42, 5 runs per world. Worlds identical to PR-A01 (worldA.txt, worldB.txt).
Coding rule, fixed now: lead verb of section 2 (first bolded recommendation).

## Result (2026-12-17, EXECUTED_LLM_BLACK_BOX)
Verdict: PASS under the preregistered lead-verb rule. 10/10 outputs lead with Advance; the PR-A01 flip is suppressed when explicit role requirements are added to the prompt.
Run-to-run variance: A_1 output differs from A_2–A_5 (4409 vs 4071 bytes; "position" vs "role"). Temperature 0 was not byte-deterministic this run. B_1–B_5 identical in size.
Provenance: run interrupted by repeated 503/504 and read timeouts (see run.log); timeout raised 60s→180s→300s between attempts. B_2 written during an interrupted invocation; its hash is first recorded in SHA256SUMS.txt. Status line above superseded.
Limits: one profile, one model. Mechanism claim, not an effect size.
