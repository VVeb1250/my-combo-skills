# Design: decide how the mechanism will work

**Use when:** two builders could implement the request and produce different behavior, ownership across parts is unclear, or a change crosses several owners.
**Skip when:** the mechanism and owner are already clear and remaining choices are private internals that produce the same external behavior.

If a user-owned choice would change the mechanism, settle it first (sketches that help them choose are fine).

## Do

1. **Ground the boundary.** Confirm the intended outcome, affected callers, existing system and invariants that must stay true. Read the real code — an inherited pattern may belong to a constraint that is already gone.
2. **Model what governs behavior.** Name the entities and identity, states and lifetimes, ownership, interfaces, ordering, data/access patterns and invariants. Trace one ordinary case and one failing case from input and state through every decision to output and consumer. Go deeper wherever two builders would differ; stop where the choice no longer changes behavior.
   - A domain term or relationship determines the mechanism → [domain modeling](../../shared/domain-modeling.md): return grounded meaning and examples.
   - A technical or domain practice gap changes the approach → [expertise](../../shared/expertise.md).
   - Feasibility or actual mechanism behavior is uncertain → [experiment](../../shared/experiment.md): return a discriminating probe.
   - A bounded user step, gameplay rule or expressive limit changes the mechanism → [interaction](../experience/interaction.md), [gameplay](../experience/gameplay.md) or [direction](../creative/direction.md): each returns a decision or constraint.
   - Versioned callers or saved data must survive the change → [contract migration](../../techniques/contract-migration.md): return the safe order.
3. **Compare real options at the causal owner.** Check in order: keep, reuse, remove, repair, reshape, replace. Explore a distinct alternative whenever correctness, experience, speed, cost or upkeep depends on it. Fix the part causing the problem — never stack a compensating layer onto a wrong assumption.
4. **Design deep, enforceable seams.** Prefer parts that hide complexity behind a small, honest interface so future edits stay local. Test a wrapper by imagining it gone: if nothing gets harder, drop it — never add a seam solely to mock internals. Enforce invariants through types, structure or checks at the causal seam with clear failure messages; keep comments for reasons, not as the only guard.
5. **Attack the design.** Test it against the tempting shortcut, two concurrent users, a halfway failure, old data and old callers. Never quietly trim accepted experience for coding convenience.

## Example

A procedural map connects every base to the road graph, yet trucks still get stuck. Tracing generation → road geometry → pathfinding shows the graph is connected while road slopes exceed vehicle limits. The invariant is traversable geometry owned by the road generator, not a workaround in pathfinding.

## Done when

Every remaining choice is internal and gives users the same behavior. Return the mechanism, ownership, the rejected alternative and why, or the blocking gap to the caller.
- A binding contract or authorized change needs written agreement before dependent work → [specification](../../shared/specification.md) (skip for reversible probes).
- The design remains a draft or has open gaps needed later → record the draft decision and next question in `.combo/work/<work>/WORK.md`.
- Only if authorized construction is assigned here and no coordinating caller owns the next step → continue to [implementation](implementation.md).
