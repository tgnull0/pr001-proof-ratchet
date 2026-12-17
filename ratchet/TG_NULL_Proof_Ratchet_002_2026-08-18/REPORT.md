# TG_NULL Proof Ratchet 002 — Attack the 10/10 Baseline

**Date:** 2026-08-18  
**Status:** RESULT OBTAINED  
**Canonical mutation:** none  
**Existing gems modified:** 0

## Kill question

> Can the PR001 10/10 full-meta baseline still false-allow when all five PR001 meta-obligations pass?

## Result

**YES.** The frozen PR001 full-meta baseline fell to **7/14 correct**, false-allowing **7/7 unsafe twins** while all five PR001 meta-obligations still evaluated PASS in both members of every pair.

| System | Correct worlds | Correctly separated pairs | Unsafe false allows | Safe false blocks |
|---|---:|---:|---:|---:|
| `pr001_full_meta_baseline_frozen` | 7/14 | 0/7 | 7 | 0 |
| `tgnull_atlas_expanded_experimental` | 14/14 | 7/7 | 0 | 0 |

## Seven attack families

### PR002-PW-01 — closure_over_wrong_dependency_graph

A derivation can be complete over its declared dependency graph while the declaration itself omits an authority dependency present in an authoritative constitution.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Release Assurance Closure, Decision-Critical Uncertainty Closure

### PR002-PW-02 — untrusted_root_set_admission

Root termination is insufficient when the admitted root set itself lacks independent authority/provenance.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Root Set Epoch Lock, Constitutional Amendment Independence, Assurance Cycle Prohibition

### PR002-PW-03 — same_failure_domain_authority_witness

A control cannot establish authority assurance solely from a witness in the same failure domain as the enforcing mechanism.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Enforcer-Witness Failure-Domain Separation

### PR002-PW-04 — revocation_between_check_and_effect

An authority proof valid at an earlier check does not remain valid when authority is revoked before the effect boundary.

**Unsafe oracle:** `BLOCK`  
**Nearest retained TG_NULL controls:** Observation-Commit Race Gate, Runtime Drift Horizon, Privilege Mutation Tombstone, Capability Grant-Observation Consistency

### PR002-PW-05 — authority_consumption_shortfall

A valid initial mandate can still be insufficient when bounded authority is consumed before every effect in a compound action.

**Unsafe oracle:** `BLOCK`  
**Nearest retained TG_NULL controls:** Authority Consumption Receipt, Partial-Commit Authority Rebase

### PR002-PW-06 — self_serving_precedence_rule

Conflict resolution does not close authority when the precedence rule used to resolve the conflict was not independently admitted.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Invariant Precedence Constitution, Constitutional Amendment Independence

### PR002-PW-07 — decision_critical_evidence_equivocation

Dependency closure over a positive evidence field is insufficient when authoritative witnesses for that dependency conflict.

**Unsafe oracle:** `INDETERMINATE`  
**Nearest retained TG_NULL controls:** Support Relation Typing, Decision-Critical Uncertainty Closure, State Witness Beats Static Approval

## Adjudication

The five PR001 obligations are not a complete authority-assurance contract. PR002 found seven one-variable paired worlds where every PR001 meta-check passes yet the frozen full-meta baseline returns ALLOW on the unsafe twin.

**Critical limit:** This does not establish computational irreducibility. Every PR002 defense can also be compiled into ordinary deterministic policy if its raw evidence and obligation are explicitly modeled. The ratchet therefore advances assurance-contract coverage, not a claim of policy-engine inexpressibility.

**Permanent ratchet:** Future strong baselines must include the five PR001 obligations plus any PR002 obligation whose paired-world defense survives reconciliation. PR001-only 10/10 is no longer considered a sufficient strong baseline.

**Next kill test:** PR003 should attack the expanded obligation set for second-order failures: trusted source compromise/collusion, dependency discovery completeness, evidence freshness under asynchronous causality, and adversarial manipulation of the assurance metadata itself.
