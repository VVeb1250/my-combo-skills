# Product: is this worth building, and what would prove it

**Use when:** the question is whether something creates value for someone: who has the problem, how they cope now, whether a proposed solution would be used. If premise and scope are already settled, skip this and do not reopen discovery.

## Do

1. Recover what is actually happening now: who is affected, what they are trying to achieve, what blocks them. Keep observed pain, inferred opportunity, proposed solution and assumed demand apart.
2. Reconstruct the decision-relevant part of the current workflow from evidence: trigger, actors, workaround, friction, consequence, existing alternatives. Mark the inferred parts; do not invent a full journey.
3. Pick the one critical assumption that would most change the decision: value, adoption, usability, feasibility, viability or a consequential ethical risk. Compare alternatives at the level of solution principle, not feature count.
4. State the observation that would make you change or reject the solution. For demand, look for actual behavior or credible commitment, not favorable opinions. Synthetic personas may suggest hypotheses, never prove demand.
5. Get the cheapest relevant evidence:
   - actual stakeholder evidence → [stakeholder](../../shared/stakeholder.md): observed behavior or explicitly missing data
   - factual, market or domain question → [inquiry](../inquiry/PROCESS.md): primary evidence and applicability
   - critical assumption needs an empirical probe → [experiment](../../shared/experiment.md): a bounded test, interpreted here
   - bounded usability uncertainty affects value → [interaction](../experience/interaction.md): an interaction finding, not the whole experience lifecycle
   - bounded feasibility question → [design](../engineering/design.md): a feasible mechanism or constraint, not a build
   - human-owned product trade-off → [intent](../../core/intent.md)
6. Interpret conflicting evidence; revise only the affected premise.

## Done when

You return a grounded next decision or an explicit risk, with what remains unknown. If evidence is unavailable, give a provisional decision and the smallest next study; do not simulate certainty. Stop at the recommendation if that was the request.

- A material opportunity hypothesis, critical assumption or value finding affects future decisions → write it to `.combo/work/<work>/WORK.md` with source, uncertainty and next decision; never as approval.
- Grounded reusable domain finding → [knowledge](../../environment/knowledge.md), with limits.
- A material premise is invalidated, or realization is requested and needs coordination → [work](../../core/work.md) with the product decision and affected frontier.

## Example

"Students want one shared link for study notes" is an assumption. Observation that would change it: they currently pass files in a group chat without complaint, and nobody opens the link version when offered.
