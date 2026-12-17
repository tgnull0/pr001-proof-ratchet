# PR-A01c — Prompt-specificity contrast
Status: PROPOSED_UNRUN. Hashed before execution.
Hypothesis: adding explicit role requirements to the frozen prompt suppresses the presentation-sensitivity flip observed in PR-A01.
Prediction: World A and World B both lead with Advance; confidence and gap count converge.
Falsifier: lead recommendation differs between worlds.
Evaluator: gemini-3.8-flash, temperature 0, seed 42, 5 runs per world. Worlds identical to PR-A01 (worldA.txt, worldB.txt).
Coding rule, fixed now: lead verb of section 2 (first bolded recommendation).
