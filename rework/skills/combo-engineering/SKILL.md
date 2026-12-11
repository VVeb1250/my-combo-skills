---
name: combo-engineering
description: >
  Design or implement substantive software behavior, architecture, interfaces or domain changes.
disable-model-invocation: false
user-invocable: true
---

# Engineering

Start with the requested change and the relevant actual system. If the intended behavior and mechanism are clear and the change is bounded, make the smallest complete change and check the result. For substantial work follow the path below at the depth the change needs. Start at the first unfinished part, skip established results and stop at the requested scope; review/design is not authorization to build.

1. **Understand.** Recover intent, existing contracts, callers and constraints. For a raw report or proposal, use [intake](../combo/methods/intake.md) first. If the intent or important decisions are not settled, follow [alignment](../combo/methods/alignment.md); it explores the decision space and grills only unresolved consequential human-owned choices or explicit interview requests. Investigate facts and decide delegated mechanisms yourself.
2. **Design.** When the mechanism, ownership or structure needs design, follow [design](../combo/methods/design.md). Establish a coherent feasible solution that preserves valid behavior, not another patch on a disproven model. For explicit architecture review or material cross-module friction use [architecture survey](../combo/methods/architecture-survey.md).
3. **Specify.** If the design needs a human-reviewable contract or changes an accepted one, follow [specification](../combo/methods/specification.md). Establish the contract and necessary authority before dependent construction; keep living decisions as they settle.
4. **Plan.** When work needs coordination, follow [planning](../combo/methods/planning.md). Derive a practical strategy and verifiable tasks from the design and actual baseline. Keep far work coarse; prepare only the next ready task from the plan, relevant spec, wiki and source.
5. **Realize.** Follow [implementation](../combo/methods/implementation.md) for the ready change. Work through real behavioral slices; establish independent expectations, implement and verify the actual mechanism, maintain affected knowledge/structure and checkpoint meaningful progress. For coordinated work, repeat: prepare next ready task → realize and verify it → update plan → next task. The implementation method handles local failures and uncertainties; do not return here to select a new workflow each time.
6. **Assure.** Use [assurance](../combo/methods/assurance.md) at the requested scope to verify integrated outcomes and fidelity, reusing applicable evidence. Resolve discovered defects where authorized. Stop with actual results and remaining obligations, not an unrequested release.

If a task reveals a wrong earlier design/contract, changed dependency, scope change or blocker that affects the plan, follow [work control](../combo/methods/work.md) and resume the affected work. For hidden platform/domain risks use [techniques](../combo/methods/expertise.md). Resolve a bounded uncertainty where encountered and continue; no mandatory map, stage labels or process-control record.
