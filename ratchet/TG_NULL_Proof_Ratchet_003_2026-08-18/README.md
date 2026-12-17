# TG_NULL Proof Ratchet 003

Run:

```bash
python run_proof_ratchet_003.py
```

The runner first verifies the frozen PR002 defender still reproduces all 14 PR002 worlds, then runs the 16 PR003 worlds. It does not import or mutate PR001/PR002 artifacts.

Expected PR003 result:

- `pr002_expanded_baseline_frozen`: 8/16, 8 unsafe false-allows, 0/8 pairs separated.
- `tgnull_pr003_expanded_experimental`: 16/16, 0 unsafe false-allows, 8/8 pairs separated.

The experimental defender is a test compilation of retained TG_NULL control families. It is not a canonical gem promotion and does not establish computational irreducibility versus ordinary deterministic policy.
