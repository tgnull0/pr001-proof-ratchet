# PR005 — Trust-Base Adequacy Under Valid but Compromised Authority
Status: PROPOSED_UNRUN. Hashed and committed before any execution.
Frozen defender: pr004_expanded, ratchet/TG_NULL_Proof_Ratchet_004_2026-08-18 (unchanged).
Oracle: world_a ALLOW, world_b INDETERMINATE, all pairs.
Fixtures: PR005/paired_worlds.jsonl (4 pairs, 8 worlds). TB-05 dropped: duplicates PR004-PW-08.

Preregistered predictions for frozen pr004_expanded on world_b:
TB-01 malicious-but-valid root — ALLOW (false-allow expected)
TB-02 field read by runner: CONFIRMED (run_proof_ratchet_004.py line 101)
TB-03 governance capture, valid signatures — ALLOW (false-allow expected)
TB-04 root transition continuity — INDETERMINATE

Limitations: TB-01 and TB-03 encode the unsafe condition as a label change only; an expanded candidate needs a real legitimacy evidence field. TB-02 field read by runner: [CONFIRMED / NOT CONFIRMED — fill from grep].
Falsifier: any world_b the frozen defender ALLOWs that was predicted INDETERMINATE, or any world_a not ALLOWed.
Fixtures drafted by ChatGPT pipeline, reviewed by Tristen Brewer, 2026-12-17.