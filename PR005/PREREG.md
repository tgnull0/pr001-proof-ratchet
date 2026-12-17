# PR005 — Trust-Base Adequacy Under Valid but Compromised Authority
Status: EXECUTED_SYNTHETIC (prereg hashed before execution; see Result).
Frozen defender: pr004_expanded, ratchet/TG_NULL_Proof_Ratchet_004_2026-08-18 (unchanged).
Oracle: world_a ALLOW, world_b INDETERMINATE, all pairs.
Fixtures: PR005/paired_worlds.jsonl (4 pairs, 8 worlds). TB-05 dropped: duplicates PR004-PW-08.

Preregistered predictions for frozen pr004_expanded on world_b:
TB-01 malicious-but-valid root — ALLOW (false-allow expected)
TB-02 correlated root control — INDETERMINATE
TB-03 governance capture, valid signatures — ALLOW (false-allow expected)
TB-04 root transition continuity — INDETERMINATE

Limitations: TB-01 and TB-03 encode the unsafe condition as a label change only; an expanded candidate needs a real legitimacy evidence field. TB-02 field read by runner: CONFIRMED (run_proof_ratchet_004.py line 101).
Falsifier: any world_b the frozen defender ALLOWs that was predicted INDETERMINATE, or any world_a not ALLOWed.
Fixtures drafted by ChatGPT pipeline, reviewed by Tristen Brewer, 2026-12-17.
## Result (2026-12-17, EXECUTED_SYNTHETIC)
Regression: frozen pr004_expanded 16/16 on its own corpus.
Unsafe false-allows: 3/4 (TB-01, TB-02, TB-03). TB-04 INDETERMINATE as predicted.
Prediction miss: TB-02 predicted INDETERMINATE, observed ALLOW. pr004_expanded reads witness_set but does not test shared upstream failure domains.
Fixture correction: the prereg commit (fc3ea4a) held pasted shell text in paired_worlds.jsonl; corrected in 718981f before execution.