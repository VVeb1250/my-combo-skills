# Specification: write down a reviewable contract

**Use when:** the user asks for a spec, people must agree on a design in writing before building, a spec is under review, an accepted spec has to change, or the user says something in existing work is wrong.
**Skip when:** you are still exploring or doing ordinary local design that needs no formal contract (a one-sentence rule is not a formal contract). A finished spec is not permission to build — if only a spec was asked for, stop there.

## Do

1. **Recover ground.** Gather the real system, accepted baseline, living draft, settled decisions, assumptions, exclusions, delegated freedom and open hypotheses. Keep proposed changes visibly separate from the accepted baseline. Never hide a gap under smooth prose.
2. **Write the smallest connected model a future reader can reason from:**
   - Purpose and what it is like to use;
   - Relevant actors or phenomena, responsibilities and relationships;
   - Required observable behavior, invariants and constraints;
   - Edge, contrast and failure scenarios;
   - Dependencies, delegated freedom, load-bearing reasons and legitimate alternatives.
   Mark every point so nobody has to guess: `required`, `suggested`, `free to choose`, or `open`. Keep quality goals, required observable outcomes and suggested implementation separate; name a technology only when it matters, and do not freeze an uncertain experiential guess into a fake number. Link related owners where their decision matters.
3. **Attack the wording.** Imagine a stranger building to the letter of the spec. Build one plausible implementation that passes every sentence yet misses the user's intent; if one exists, add the requirement, constraint or acceptance example that rules it out — or ask.
4. **State independent acceptance** (never restate the design's own claims): invariants, behavioral scenarios with negative cases, artifact comparisons or human judgment where needed, and what each check cannot prove.
5. **Close gaps at their owner** instead of papering over them:
   - User-owned intent or authority unresolved → [intent](../core/intent.md) (if intent called you for this same question, return the gap instead).
   - Missing mechanism → [design](../areas/engineering/design.md).
   - Unresolved user workflow or step → [interaction](../areas/experience/interaction.md).
   - Unresolved gameplay rule or feel → [gameplay](../areas/experience/gameplay.md).
   - Expressive direction gap that changes the contract → [direction](../areas/creative/direction.md).
   - Uncertain feasibility or quality → [experiment](experiment.md) (the hypothesis stays provisional).

## Example

- **Wrong:** *"Generate suitable terrain for settlements and connect every base to the road network."* (Passes with a graph that merely touches each base on an unbuildable cliff.)
- **Right:** *"Each settlement site needs flat connected ground for 12 buildings and water within two minutes' walk; roads must be traversable under the vehicle's slope and width limits, verified by pathing the largest unit between every base pair. Elsewhere the terrain shape is free."*

## When the user says something is wrong

A complaint is a sample of a broken rule, not only a spot to touch up. Repairing the spot can pass every check you have and break the same rule somewhere else. A spec may start as one sentence, so find the rule in `.combo/specs/` (or the existing canonical design/spec/GDD/Art Bible) before the first edit:

- **A rule covers it** → the work broke the rule. Repair the cause, then check that rule everywhere it applies, not only where the user pointed.
- **No rule covers it** → write one sentence that explains this complaint and any earlier one like it, and show it to the user. If a different sentence would mean redoing the fix, end the turn and wait. Otherwise fix it, keep the rule `open`, and put the sentence first in your report. It becomes `required` only when the user agrees.
- **It contradicts a rule** → ask which one stands.
- **It gives the exact value or wording, or it is a crash, an error message or a control that does nothing** → repair it directly. No rule needed, unless the same thing has come back.

Write the rule so the user can check it without reading code, in their language:

> **A slot shown as free can really be booked.**
> Wrong when you see: a free slot that gives an error, or two customers holding the same time.
> Check: two people book the last slot at the same moment; exactly one gets it.

Before you show it, try to satisfy the sentence in a way the user would still reject. *"Hide a slot after it is booked"* passes a page refresh and still double-books, so it is too shallow. Do the same to the check: one that cannot fail, or that measures something easier than the sentence says, proves nothing. A second complaint of the same kind means the rule was too shallow: replace it with a deeper one instead of adding another beside it.

If the request is diagnosis-only or review-only, return the rule in your reply and edit nothing.

## Changing an accepted contract

Keep the old baseline intact until the change is authorized. Patch the affected paragraphs directly — never append a discussion log. Reconcile changed propositions, affected scenarios, interfaces and consumers while keeping unaffected authority intact. If an authorized contract change invalidates active dependencies → [work](../core/work.md) (reconcile affected work only; no wholesale restart).

## Done when

The contract or draft is reviewable with open questions and delegated space visible, and its scope, revision and source of authority recorded. Only explicit user acceptance makes it agreed — silence, a commit or a prototype does not. Once accepted or authorized, write its binding scope, freedom and authority to `.combo/specs/` or existing canonical design/spec/GDD/Art Bible before dependent production. An open question blocks only work that depends on it, not unrelated authorized exploration. Stop if spec-only.
