# Focus: know what makes this good before committing

**Use when:** you can name only one approach, you are about to commit to something expensive (building, architecture, visual direction, game mechanic or a plan) while what makes it good is still unwritten, feedback breaks your earlier reasoning, or stale context is crowding the current question.
**Skip when:** the next action is already justified — a bounded fix, a rich brief that already names the quality drivers, or a known leaf for a known question. It produces understanding, not a mandatory document.

## Do

1. **Recover ground.** Read the relevant accepted intent (`.combo/specs/` or existing canonical design/spec/GDD/Art Bible), inspect the actual subject (`Actual artifacts / tests / evidence / Git`), and check project understanding when missing or stale → [knowledge](../environment/knowledge.md).
2. **Look wide before narrowing.** Answer briefly before choosing an approach:
   - What should a person experience or be able to do when this works?
   - How could it be "done" on paper and still disappoint?
   - Which qualities are coupled and must be solved together?
   - What would someone who does this for a living notice that you have not?
   - What is a genuinely different alternative approach, and why might someone prefer it? (If you cannot name one, you have not looked far enough.)
3. **Turn vague quality words into observable consequences.** Take them from this work, not a generic checklist. Keep facts, guesses, requirements and your chosen plan apart.
4. **Resolve only what blocks the next commitment:**
   - Goal, authority or user-owned choice unclear → [intent](intent.md)
   - Domain term or relationship unclear → [domain modeling](../shared/domain-modeling.md)
   - Knowledge gap, or a craft/technique that raises quality beyond merely working → [expertise](../shared/expertise.md)
   - Cannot make, run or see the thing faithfully → [capability](../shared/capability.md)
   - Two plausible approaches need real comparison → [experiment](../shared/experiment.md)
   - Too many linked questions and dependencies to hold → [wayfinding](../shared/wayfinding.md)

## Example

*"A boat crossing a storm."* Storm power is not the waves alone: water motion, how the boat responds, light and sound must tell the same story. A boat bobbing gently on huge animated waves passes every component check and still fails. Write that coupling down before building any part.

## When the result disappoints

Go back to what drives quality before adding more polish. Find which failed: the quality driver, a missed coupling, missing knowledge, an inadequate operation, or a faulty mechanism. Keep valid work. If old context is interfering, restate the current question from actual observations, keep binding constraints, and drop competing tasks (use [continuity](../environment/continuity.md) before any authorized context reset).

## Done when

The goal and authority are clear, the main premises hold up, a real alternative was weighed, and you know how you would notice if the result went wrong. Feeling confident or having a short brief is not readiness. Stop when more understanding would not change the next step:
- Expensive step resting on a guess → investigate, probe small, or ask first.
- Cheap reversible internal choice → decide and watch the result.
- User-owned choice → ask ("cheap to undo" does not make it yours).

Return the governing quality, concrete drivers and couplings, useful alternatives, remaining uncertainty and next justified action. Save only what would be costly to rebuild:
- Drivers, hypotheses and decision context → `.combo/work/<work>/WORK.md` (with status and owner pointers; a brief is a view, not a second contract).
- Reusable grounded lesson → [knowledge](../environment/knowledge.md).
- Before context loss or reset → [continuity](../environment/continuity.md).
- Governing goal or dependency changed with no active coordinator → [work](work.md); otherwise return to caller (scheduling belongs to work).
