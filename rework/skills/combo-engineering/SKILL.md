---
name: combo-engineering
description: >
  Design or implement substantive software behavior, architecture, interfaces or domain changes.
disable-model-invocation: false
user-invocable: true
---

# Engineering

The requested outcome determines the stopping point; the current objective determines the work now. Clear bounded changes with grounded intent and mechanism: inspect → change → focused check. Otherwise use the objectives below. Start at the first unfinished objective; a result already established by applicable evidence counts. Do not advance dependent work on a guess. No stage reports, mandatory artifacts or extra approval for delegated decisions.

1. **Understand — establish shared intent.** For new or changed substantive intent, do [alignment](../combo/methods/alignment.md) now; for a raw report/proposal first use [intake](../combo/methods/intake.md). Recover contracts, callers and constraints; explore contrasting interpretations, domain and user scenarios. **Done when** the intended outcome, relevant constraints and consequential human choices for the dependent scope are grounded. If an answer is needed, ask and end the turn rather than build on an assumption. Accepted intent can satisfy this objective without an interview.
2. **Design — establish a feasible mechanism.** Use [design](../combo/methods/design.md) when structure, ownership or behavior needs design. Compare consequential alternatives; challenge feasibility, failure modes and relevant callers. **Done when** the mechanism and responsibilities account for the intended behavior and remaining choices are equivalent or explicitly delegated. For architectural review/material cross-module friction use [architecture survey](../combo/methods/architecture-survey.md). Unresolved intent returns to Understand.
3. **Specify — make consequential design govern construction.** Use [specification](../combo/methods/specification.md) when a reviewable contract is needed or an accepted contract changes. **Done when** the necessary contract, boundaries, acceptance and authority for dependent construction are established. A draft is not approval; do not demand a new approval for an already authorized, settled choice.
4. **Plan — establish the next ready work.** Use [planning](../combo/methods/planning.md) when dependencies need coordination. Derive verifiable outcomes from design and actual baseline. **Done when** a useful next task has grounded prerequisites and a way to check its result. Far work stays coarse; a ready task is sufficient, not a fully elaborated plan.
5. **Realize — make the intended behavior real.** Use [implementation](../combo/methods/implementation.md) for the ready change. Prepare from relevant spec, wiki, plan and source; establish independent expectations, build the real mechanism, verify and maintain knowledge/structure/checkpoints. **Done per slice when** actual behavior and required evidence hold. A blocker leaves the objective unfinished; record it and continue only independent ready work. Update the plan and take the next ready task; no rerouting ceremony.
6. **Assure — establish the requested outcome.** Use [assurance](../combo/methods/assurance.md) at the requested scope, reusing applicable evidence. **Done when** the requested acceptance claims are supported. A review may end with findings or a precise blocker; missing proof leaves affected acceptance unfinished. Repair within authority, not an unrequested release.

For local questions load the needed method and resume the calling objective. For an invalidated premise, changed dependency/scope or blocker affecting the work, use [work control](../combo/methods/work.md) and reopen only affected objectives. For hidden platform/domain risks use [techniques](../combo/methods/expertise.md). Stop at the requested scope, including review/design-only.
