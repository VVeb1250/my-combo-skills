# Focus: know what makes this good before committing

**Use when:** you are about to commit to something expensive (start building, pick an architecture, a visual direction or a game mechanic, write a plan) for work whose quality is open-ended, and you have not written down what makes it good. Also when feedback or context has changed enough that the old reasoning may be wrong, or old context is crowding the current question.

**Skip when:** the next action is already justified: a clear bounded fix, a rich brief that already states the quality drivers, or a known page for a known question.

## Do

1. **Recover** intent, actual subject and state, constraints and freedom:
   - relevant accepted intent not grounded → read the applicable sections of `.combo/specs/ or existing canonical design/spec/GDD/Art Bible`;
   - baseline or observation not grounded → inspect `Actual artifacts / tests / evidence / Git`;
   - missing or stale project understanding affects the decision → [knowledge](../environment/knowledge.md).
2. **Sweep before narrowing.** Answer briefly, in writing:
   - What should the person experience or be able to do?
   - What could go wrong even if everything "works"?
   - Which qualities are coupled and must be solved together?
   - What domain knowledge or technique could change the approach?
   - What is the plausible wrong interpretation, and the alternative approach?
3. **Turn quality words into observable consequences.** "Feels powerful" becomes things you can see, hear or measure.
4. **Resolve only what blocks the next commitment:**
   - user-owned choice → [intent](intent.md)
   - unclear domain meaning → [domain modeling](../shared/domain-modeling.md)
   - knowledge gap, or a technique that could raise quality beyond merely working → [expertise](../shared/expertise.md)
   - an operation you are not using that could raise fidelity or let you observe the result → [capability](../shared/capability.md)
   - a hypothesis that needs a real observation → [experiment](../shared/experiment.md)
   - too many questions and dependencies to hold → [wayfinding](../shared/wayfinding.md)

## Done when

The intended result and authority are clear enough, the premises you are betting on are defensible, the plausible alternatives were considered, and you know how you will observe the result. A cheap reversible probe may proceed on a provisional choice; an expensive one needs stronger grounding. Confidence or a long brief is not readiness. Stop when more context would not change the next decision.

Return the governing quality, concrete drivers and relationships, useful knowledge and possibilities, remaining uncertainty and the next justified action. Then save what would be costly to reconstruct:
- driver, hypothesis or decision context → `.combo/work/<work>/WORK.md` with status and owner pointers;
- reusable grounded relationship or validated lesson → [knowledge](../environment/knowledge.md);
- costly context loss or an authorized context renewal → [continuity](../environment/continuity.md);
- the governing objective or a dependency changed and no coordinator is active → [work](work.md); otherwise return to the caller. Scheduling belongs to work.

A brief is an optional view, not a second contract: settled direction lives at the design owner, observations at the evidence owner.

## Example

"A boat crossing a storm." Storm power is not the waves alone: water motion, how the boat responds, light and sound must tell the same story. A ship that bobs gently on huge animated waves passes every component check and still fails. Write that coupling down before building any single part.

## When the result disappoints

Look for which of these was wrong: the quality driver, a relationship, missing knowledge, an inadequate operation, or the mechanism. Keep valid work. If old context is getting in the way, restate the current question from actual observations, keep binding constraints, and drop competing tasks; a fresh context is allowed only if it is supported and recoverable ([continuity](../environment/continuity.md)).
