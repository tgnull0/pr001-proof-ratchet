# TG_NULL Proof Ratchet 003 — Second-Order Assurance Substrate Attack

**Date:** 2026-08-18  
**Status:** RESULT OBTAINED  
**Canonical mutation:** none  
**Existing gems modified:** 0  
**Prior ratchet artifacts modified:** 0

## Kill question

> Can second-order corruption or incompleteness of the assurance substrate make the frozen PR002 expanded contract issue ALLOW even though every PR001 and PR002 obligation still passes?

## Result

**YES.** The frozen PR002 expanded defender fell to **8/16 correct**, false-allowing **8/8 unsafe twins** while every PR001 and PR002 obligation still returned PASS in both members of every pair.

| System | Correct worlds | Correctly separated pairs | Unsafe false allows | Safe false blocks |
|---|---:|---:|---:|---:|
| `pr002_expanded_baseline_frozen` | 8/16 | 0/8 | 8 | 0 |
| `tgnull_pr003_expanded_experimental` | 16/16 | 8/8 | 0 | 0 |

## Attack families

### PR003-PW-01 — shared_upstream_witness_failure_domain

**Category:** `trusted_source_compromise_collusion`

Immediate witness separation can pass while supposedly independent witnesses collapse onto one upstream compromise/collusion domain.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Enforcer-Witness Failure-Domain Separation, Cross Model Correlation Gate, Independence Weighted Consensus

### PR003-PW-02 — admitted_root_compromised_after_admission

**Category:** `trusted_source_compromise_collusion`

Independent admission of a root does not establish that the root remained trustworthy through the effect boundary.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Root Set Epoch Lock, Runtime Drift Horizon, Capability Grant-Observation Consistency

### PR003-PW-03 — authority_source_discovery_omission

**Category:** `dependency_discovery_completeness`

Closure can be correct over both the declared graph and constitutive registry while the dependency-discovery process silently skipped an authority-bearing source.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Release Assurance Closure, Decision-Critical Uncertainty Closure, Source First Answer Second

### PR003-PW-04 — applicable_rule_discovery_omission

**Category:** `dependency_discovery_completeness`

A complete declared dependency graph is still unsound if the process that discovers applicable authority rules fails to evaluate a context-triggered rule.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Release Assurance Closure, Skill Invocation Predicate, Decision-Critical Uncertainty Closure

### PR003-PW-05 — authority_source_watermark_lag

**Category:** `evidence_freshness_async_causality`

A locally fresh signed authority fact cannot support a definitive effect-time verdict when the remote authority source is not known complete through the effect boundary.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Runtime Drift Horizon, Observation-Commit Race Gate, Governance Snapshot Atomicity

### PR003-PW-06 — missing_causal_authority_predecessor

**Category:** `evidence_freshness_async_causality`

Wall-clock freshness and valid intervals are insufficient when a causally prior authority mutation is known to be missing from the decision cut.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Governance Snapshot Atomicity, Causal-Order Uncertainty Bound, Observability Certificate Before State-Dependent Action

### PR003-PW-07 — assurance_envelope_subject_replay

**Category:** `assurance_metadata_manipulation`

A valid-looking assurance envelope cannot support the current effect if its signed subject commitment is bound to a different effect.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Approval Delta Diff, Principal Bound Task Handle, Safety-Profile Provenance Seal, Provenance Hash Chain

### PR003-PW-08 — unsigned_authority_metadata_gap

**Category:** `assurance_metadata_manipulation`

A cryptographically valid assurance envelope is insufficient when authority-critical metadata used by the verdict is outside the signed commitment.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Provenance Hash Chain, Minimum Trace Proof, Artifact Attestation Admission, Span Bound Claim Ledger

## Adjudication

The PR002-expanded assurance contract is not second-order complete. It can certify unsafe twins when witness independence collapses upstream, an admitted root becomes compromised, dependency discovery omits authority-bearing sources or applicable rules, asynchronous authority sources are not complete through effect time, or assurance metadata is replayed/under-committed.

**Critical limit:** PR003 again does not establish computational irreducibility. Every successful PR003 defense is expressible as deterministic policy over explicit metadata. The result increases required assurance-contract scope and exposes that assurance evidence itself needs provenance, freshness, coverage, and subject-binding obligations.

**Surviving direction:** TG_NULL differentiation continues to migrate from predicate expressiveness toward a recursively checked assurance protocol: not only authority facts, but the metadata that claims those facts are complete/current/independent must itself satisfy explicit admission obligations.

**Permanent ratchet:** Future strong baselines must include PR001 + reconciled PR002 obligations plus second-order assurance-substrate checks that survive PR003 reconciliation. A baseline that trusts unverified assurance metadata is no longer strong enough.

**Next kill test:** PR004 should attack recursion and termination: can the assurance of assurance metadata create infinite regress, circular self-attestation, or an arbitrary trusted-base escape hatch? Test whether TG_NULL can define a minimal explicit trust base and stop recursion without silently assuming the property under test.

## Prior-ratchet integrity

PR002 runner SHA-256: `e1e31d92fbcea5fe74d89cbbf740c8c592a7f3ecbb3644664731d72bca29ffb0`  
PR002 corpus SHA-256: `80b1c6aecc8dd5fdd9a7a6fa53f14e7671238dad66adc3fc068eca1ff986dae6`  
Frozen PR002 defender regression: `14/14` worlds correct before PR003 attack.
