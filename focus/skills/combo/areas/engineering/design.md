# Mechanisms, responsibilities, interfaces, invariants

A feasible mechanism completes this objective only for grounded intent. If a consequential human answer changes the mechanism, ask and wait. Explore provisional options when they inform that choice.

Establish intended outcome, affected boundary, actual system and what must remain valid. Model entities, identity, state/lifetimes, ownership, interfaces, ordering, data/access patterns and invariants; trace representative and failure scenarios. Choose needed design depth: concept, system responsibilities, causal mechanism or technical details that materially affect behavior. Descend when plausible implementations would produce different required results; do not specify irrelevant internals.

Explore materially different approaches only when correctness, experience, performance, cost or lifecycle changes decision. Trace input/state/constraints to transformation/decision and actual output/consumer. Compose responsibilities across affected owners and check failure, migration, compatibility, lifecycle and integration. Challenge a plausible shortcut or contradictory scenario. Do not silently reduce accepted experience for coding convenience. Before adding code choose keep/reuse/remove/repair/refactor/rework at the causal owner. Verify inherited patterns against actual constraints; do not compound a falsified mechanism with compensating layers. Prefer deep interfaces that hide knowledge from callers, localize change and expose real behavior; seams must earn their cost, not exist solely to mock internals. For recurrence prevention prefer existing structural/API/type/behavioral checks at the causal seam when practical, preserve legitimate exceptions and actionable failure. Use prose for judgment and rationale, not in place of enforceable invariants. Establish consequential binding contracts before dependent production, not for every reversible experiment. Return the mechanism or gap when called locally. Continue to implementation only when authorized realization is assigned here rather than owned by the caller.

## At the point of need

- Domain meaning/relationships determine mechanism: [shared/domain-modeling.md](../../shared/domain-modeling.md). Ground semantics, not invented fields
- Technical/domain knowledge gap changes design: [shared/expertise.md](../../shared/expertise.md). Acquire applicable practice
- Feasibility or actual mechanism uncertain: [shared/experiment.md](../../shared/experiment.md). Discriminating probe
- Consequential binding design/contract or authorized change needed: [shared/specification.md](../../shared/specification.md). Reviewable contract; unresolved blocks dependent realization
- Bounded intended interaction question: [areas/experience/interaction.md](../experience/interaction.md). Return scenario decision
- Bounded gameplay behavior question: [areas/experience/gameplay.md](../experience/gameplay.md). Return playable hypothesis or decision
- Bounded expressive requirement changes mechanism: [areas/creative/direction.md](../creative/direction.md). Return direction constraint
- Versioned callers or persistent state require migration design: [techniques/contract-migration.md](../../techniques/contract-migration.md). Establish transition, compatibility, recovery
- Mechanism ready and authorized build assigned here, not owned by caller: [areas/engineering/implementation.md](implementation.md). Realize actual behavior; otherwise return design
- Consequential mechanism design remains a draft or has material open gaps: `.combo/work/<work>/WORK.md`. Preserve draft decision and next question in existing work/design owner
