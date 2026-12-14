# Design: mechanisms, responsibilities, interfaces, invariants

**Use when:** two plausible implementations would produce different required results, ownership is unclear, or a change crosses several owners. Not for irrelevant internals.

## Do

1. Establish the intended outcome, affected boundary, actual system and what must stay valid.
2. Model what matters: entities and identity, state and lifetimes, ownership, interfaces, ordering, data and access patterns, invariants. Trace a representative and a failure scenario from input, state and constraints through the decision to the actual output and consumer.
   - domain meaning determines the mechanism → [domain modeling](../../shared/domain-modeling.md): grounded semantics, not invented fields
   - technical or domain knowledge gap → [expertise](../../shared/expertise.md)
   - feasibility or actual mechanism uncertain → [experiment](../../shared/experiment.md): a discriminating probe
   - a bounded interaction, gameplay or expressive requirement changes the mechanism → [interaction](../experience/interaction.md), [gameplay](../experience/gameplay.md), [direction](../creative/direction.md); each returns a constraint or decision
   - versioned callers or persistent state need migration → [contract migration](../../techniques/contract-migration.md)
3. Choose depth: concept, system responsibilities, causal mechanism, or technical detail that affects behavior. Explore materially different approaches only when correctness, experience, performance, cost or lifecycle changes the decision.
4. Before adding code, choose keep, reuse, remove, repair, refactor or rework at the causal owner. Verify inherited patterns against actual constraints; do not stack compensating layers on a disproven mechanism. Challenge a plausible shortcut with a contradictory scenario. Never quietly reduce accepted experience for coding convenience.
5. Prefer deep interfaces that hide knowledge from callers, localize change and expose real behavior; a seam must earn its cost, not exist only to mock internals. For recurrence prevention, prefer existing structural, API, type or behavioral checks at the causal seam, keeping legitimate exceptions and actionable failure messages. Use prose for rationale, not in place of an enforceable invariant.
6. Check failure, migration, compatibility, lifecycle and integration across affected owners.

## Example

A procedural map connects every base to the road graph, but trucks get stuck. Tracing generation → road geometry → pathfinding shows the graph is connected while the geometry exceeds slope limits. The invariant to design for is traversable geometry, owned by the road generator, not a pathfinding workaround.

## Done when

You return the mechanism or the gap to the caller.
- Consequential binding contract or authorized change needed before dependent production → [specification](../../shared/specification.md). Not for every reversible experiment.
- The design is still a draft or has material open gaps → keep the draft decision and next question in `.combo/work/<work>/WORK.md`.
- Only if authorized realization is assigned here, not to the caller → continue to [implementation](implementation.md).
