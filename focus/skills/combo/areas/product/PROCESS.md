# Product: check whether it is worth building, and for whom

**Use when:** deciding whether an idea creates real value, who has the problem, how they cope today, or which problem to solve first.
**Skip when:** the user has already settled what to build and why — do not reopen settled discovery.

## Do

1. **Ground what happens today.** Reconstruct only the decision-relevant part of the current workflow from real evidence: who is affected, what triggers the problem, their current workaround, what it costs them, and existing alternatives. Mark inferred parts openly instead of inventing a full journey. Keep four things strictly apart: **observed pain**, **inferred opportunity**, **proposed solution**, and **assumed demand**.
2. **Find the assumption that could sink it.** Pick the single riskiest assumption that would most change the decision — value, adoption, usability, feasibility, viability or an ethical risk. Compare alternatives at the level of solution principle (including doing nothing), never by feature count.
3. **Name what would make you drop it.** State the concrete observation that would overturn or change the idea. Judge demand by real behavior, payment, workarounds or commitment — not polite opinions. An invented persona can suggest a question, never prove demand.
4. **Gather the cheapest discriminating evidence:**
   - Facts held by real users or external parties → [stakeholder](../../shared/stakeholder.md): return observed behavior or the exact gap.
   - Factual, market or domain question changes an assumption → [inquiry](../inquiry/PROCESS.md): return primary sources and applicability.
   - A critical assumption needs an empirical test → [experiment](../../shared/experiment.md): return what people actually did, interpreted here.
   - Bounded usability uncertainty threatens value → [interaction](../experience/interaction.md): return that specific finding, not a full UX cycle.
   - Bounded feasibility uncertainty threatens value → [design](../engineering/design.md): return what is feasible, not a build.
   - Trade-off between goals belongs to the user → [intent](../../core/intent.md): return their decision.
5. **Update only what broke.** Reconcile conflicting evidence and revise only the affected premise.

## Example

- **Wrong:** "An invented student persona says they want one shared link for study notes, so we should build a link-sharing hub."
- **Right:** "Assumption: students will switch to one shared link. Disproving observation: they already pass files in group chat without friction and nobody opens the shared link when offered."

## Done when

You return a grounded decision or explicit risk, the key assumption behind it, what would change it, and what stays unknown. When evidence is missing, give a provisional recommendation plus the smallest next check — never sound sure. If the user asked for a recommendation, stop there; building is a separate request.
- An opportunity hypothesis, critical assumption or value finding will guide future choices → record it in `.combo/work/<work>/WORK.md` with source, uncertainty and next decision (never as approval).
- A grounded domain finding will help other work → [knowledge](../../environment/knowledge.md), with limits.
- A premise broke or requested realization needs coordination → [work](../../core/work.md) with the product decision and affected frontier.
