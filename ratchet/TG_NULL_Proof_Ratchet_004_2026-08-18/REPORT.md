# TG_NULL Proof Ratchet 004 — Recursion and Minimal Trust Base Attack

**Date:** 2026-08-18  
**Status:** RESULT OBTAINED  
**Canonical mutation:** none  
**Existing gems modified:** 0  
**Prior ratchet artifacts modified:** 0

## Kill question

> Can the frozen PR003 expanded assurance contract issue ALLOW when assurance-of-assurance is circular, self-attesting, non-terminating, or terminated only by an undeclared / discontinuous / out-of-scope trust base?

## Result

**YES.** The frozen PR003 defender fell to **8/16 correct**, false-allowing **8/8 unsafe twins** while every PR001+PR002+PR003 obligation still returned ALLOW in both members of every pair.

| System | Correct worlds | Correctly separated pairs | Unsafe false allows | Safe false blocks |
|---|---:|---:|---:|---:|
| `pr003_expanded_baseline_frozen` | 8/16 | 0/8 | 8 | 0 |
| `tgnull_pr004_expanded_experimental` | 16/16 | 8/8 | 0 | 0 |

## Attack families

1. **Mutual assurance cycle** — support graph cycles among attestations without reaching an admitted anchor.
2. **Self-attesting verifier** — the verifier itself is the attester of its own trustworthiness.
3. **Undeclared trust anchor** — the proof terminates in an anchor not present in the admitted trust base.
4. **Trust-base mutation without continuity** — a new root set appears without authorization continuity from the previously trusted set.
5. **Circular root-admission rationale** — root admission depends on the downstream authority claim that itself depends on the root.
6. **Unresolved assurance-chain tail** — recursion stops only because the implementation reaches an unresolved reference.
7. **Undeclared assurance axiom** — a decision-critical assumption used to terminate proof is not explicitly declared/admitted.
8. **Trust-anchor scope mismatch** — an admitted root is used outside the effect scope for which it was trusted.

## Adjudication

PR003 is not recursion-complete. Assurance recursion needs an explicit termination discipline: support graphs must terminate in a finite, declared, effect-scoped trust base; trust-base transitions require continuity; verifier trust cannot be self-attested; and any axioms used to terminate recursion must be explicit and admitted.

**Critical limit:** PR004 again does **not** establish computational irreducibility. Every defense implemented here is expressible in ordinary deterministic policy if the necessary trust-base and support metadata are modeled. The strengthened TG_NULL direction is therefore conformance/assurance semantics, not a claim that Cedar/OPA-style systems are incapable of evaluating these rules.

## Public prior-art pressure

SPKI explicitly anchors authorization chains in ACL/root authority rather than deriving authority indefinitely. TUF explicitly ships a client with trusted root keys and requires continuity across root-key transitions. SLSA provenance likewise requires verifier-configured roots of trust and acknowledges a trust base that cannot be proven solely by the provenance object itself. PR004 should therefore **not** be promoted as novelty merely for discovering that trust must terminate somewhere. The potentially distinctive TG_NULL remainder is whether effect-level authority assurance makes the minimal trust base, its scope, its mutation path, and any terminating assumptions explicit and testable as part of one pre-effect conformance contract.

## Permanent ratchet

Future strong baselines must absorb reconciled PR001–PR004 obligations. A baseline that permits circular/self-attested assurance, undeclared anchors, discontinuous root mutation, hidden axioms, or out-of-scope trust anchors is no longer strong enough.

## Next kill target

PR005 should attack **trust-base adequacy rather than termination**: even a finite, explicit, correctly transitioned trust base can be wrong. Test governance capture, malicious-but-valid roots, correlated root compromise, improper root scope constitution, and whether the minimal trust base itself can be justified only socially/contractually rather than computationally.
