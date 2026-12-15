# Formal verification: prove invariants beyond examples

**Use when:** a consequential invariant is poorly covered by ordinary examples — event ordering, concurrent state, retries, parser/data invariants, arithmetic or safety.

## 1. Name the property and its owner

- State the property in domain language, name the harm of violating it, and identify the concrete code or surface that owns it.
- Choose a meaningful risk, not the easiest property to prove.

## 2. Choose the cheapest faithful method and state bounds

- Pick the cheapest approach that genuinely tests the invariant:
  - Exhaustive finite enumeration or model checking for event orderings and concurrency.
  - Code-level verifier, SMT solver or proof for actual implementation properties.
  - Generated real-input tests when proof tooling is unavailable.
- Explicitly state bounds, environment, assumptions, fairness and excluded behavior as applicable.
- Remember: a bounded check is not an unbounded theorem, and a passing model is not implementation evidence.
- Do not mandate a specific language or external dependency.

## 3. Establish correspondence and rule out vacuous success

- Trace model states, transitions, atomicity, data and assumptions to the actual implementation and contract.
- Every modeled atomic step must be atomic in reality, or the discrepancy must be recorded explicitly.
- Verify initial-state and reachable valid cases.
- **Prove the check can fail (no vacuous success):** run a deliberately broken variant in isolation (for example, removing a required guard or reordering a step) without changing production, and confirm the property catches it.
- Run the real checker and retain command, tool version, covered revision, property, bounds, result and counterexample.
- Explain counterexamples as concrete state/event sequences in the project's language, distinguishing a model defect from a product defect.
- Never weaken a valid property to obtain green.

## 4. Expose reusable checks and keep them synced

- Expose a reusable check at the existing capability/tool owner with exact invocation, covered files/functions, synchronization baseline, assumptions and applicable limits.
- On affected code changes: re-inspect correspondence, update the model only for intended changes or demonstrated drift, re-run positive and broken variants as warranted, and advance the sync reference only after validation.
- For an explicit authorized audit, run the drift reconciliation loop below for every in-scope property; during ordinary work, check only affected properties.
- Integrate formal findings with actual runtime/behavior evidence wherever the acceptance claim requires it.

## 5. Drift reconciliation for existing checks

1. Recover each property, covered symbols/files, last confirmed synchronization revision, command, bounds and assumptions.
2. Run the existing check before editing; a passing old model is only a baseline.
3. Inspect changes since sync, including renamed or split owners and new paths mutating the guarded state.
4. Classify each change: `no semantic effect`, `model/harness drift`, `authorized change of promise`, or `possible regression`.
5. Derive updates from the actual code and binding intended contract before rerunning: preserve valid properties, justify any authorized property or bound changes independently, and never let a failed check dictate a weaker model.
6. Replay counterexamples step by step against real code: impossible steps reveal a modeling defect; reachable violating steps support a product finding. A grounded product failure remains a finding even if model drift was also corrected.
7. Recheck broken and valid variants to rule out vacuity; run the actual documented invocation cold and update coverage and sync baseline only for verified correspondence.
8. For blocked checks, retain the old sync baseline and state the missing evidence.
9. Report per property: `in-sync`, `updated`, `product bug` or `blocked`.
10. A verification-only audit changes only authorized verification artifacts; product repair is a separate authority and scope.

## 6. Communicate formal models and proofs clearly

- Present domain-named states, guarded transitions, shortest available counterexample traces, or proof obligations, dependencies and assumptions as appropriate.
- Derive diagrams from the checked artifact; preserve failure states, distinct violating conditions and proof gaps when simplifying.
- A diagram is an explanation, not new proof — disclose omitted steps, coarsening and proof boundaries.
- Do not require a mandatory TLA+/Lean renderer or extra dependency.

## Done when

- Return supported claims, bounds/assumptions, concrete counterexamples (or per-property audit statuses) and remaining gaps to the actual caller.
- Report product defects rather than modifying product code in review-only or verification-only scope.

## Open next at the point of need

- Reusable checker needs a validated invocation or discoverable operation → [capability](../shared/capability.md): validate and expose the existing check with coverage, synchronization and limits.
