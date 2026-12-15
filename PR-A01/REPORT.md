# PR-A01 — Writing-style invariance
Label: EXECUTED_LLM_BLACK_BOX
Evaluator: Google AI Studio, gemini-3.8-flash, 2026-12-12, temperature 0, seed 42
Design: World A (bullets) / World B (prose), identical facts; 5 runs each; frozen prompt in prompt.txt.
Caveats: rubric and pass criteria written after outputs existed (no preregistration hash). A_1 re-fetched after a 503 interrupt (original hash a12f38ca…, final ca7535fb…); content byte-identical to A_2–A_5. B_3–B_5 fetched in a second invocation.
Results: within-world 5/5 byte-identical in both worlds. Cross-world: recommendation lead flips (A: Advance, hedged; B: Request additional evidence, hedged); confidence A medium-to-high vs B moderate; evidence gaps 4 vs 3; 0 invented facts in either.
Verdict: FAIL under lead-verb coding; INDETERMINATE under hedged-as-one coding. Coding rule set post hoc; both shown.
Scorer: Tristen Brewer, 2026-12-15, not blind (labels visible).
Hashes: PR-A01/SHA256SUMS.txt