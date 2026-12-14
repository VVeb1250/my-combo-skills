# Specification: a reviewable design contract

**Use when:** an intended design needs a human-readable binding agreement, a spec is being reviewed, or an accepted design changes materially. Not for every exploration; ordinary design does not require a contract.

## Do

1. **Recover** the actual domain, accepted baseline, living draft, decisions, constraints, freedom and open hypotheses. Keep proposed changes separate from the accepted baseline.
2. **Find what could satisfy the wording but miss the purpose.** Build one plausible implementation that passes the text and violates the intent; if it exists, add the requirement, constraint or acceptance example that rules it out.
3. **Write the smallest connected model a future reader can reason from:** purpose and experience, the relevant actors or phenomena, responsibilities and relationships, required observable behavior, constraints, contrast and failure scenarios, dependencies, delegated freedom. Keep quality goals, required observable consequences and suggested implementation distinct. Explain load-bearing reasons and legitimate alternatives. Do not freeze an uncertain experiential hypothesis or prescribe mechanisms without need. Link related owners where their decision matters.
4. **State acceptance** that is independent of the design's own claims: invariants, behavioral scenarios with negative cases, artifact comparison or human judgment where appropriate, and what each check cannot establish.
5. **Close gaps at their owner** instead of with plausible prose:
   - user-owned intent or authority unresolved → [intent](../core/intent.md) (if intent called you for this same question, return the gap instead);
   - a consequential mechanism is missing → [design](../areas/engineering/design.md);
   - a consequential scenario is unresolved → [interaction](../areas/experience/interaction.md);
   - consequential gameplay behavior is unresolved → [gameplay](../areas/experience/gameplay.md);
   - an expressive direction gap changes the contract → [direction](../areas/creative/direction.md);
   - feasibility or quality is uncertain → [experiment](experiment.md); the hypothesis stays provisional.

## Done when

The contract or draft is reviewable, with open questions and delegated space visible, and its scope, revision and source of authority recorded. Silence, a commit or a prototype is not approval. Patch the canonical design as decisions settle; do not append a transcript. A consequential design accepted or authorized → write its binding scope, freedom and authority to `.combo/specs/ or existing canonical design/spec/GDD/Art Bible` before dependent production. A critical gap blocks dependent build, not authorized exploration. Stop if spec-only.

## Example

"Connect every base to the road network" passes with a graph that merely touches each base. If vehicles must actually reach it, require traversable route geometry under the vehicle's slope and width limits, and say how that is checked.

## Changing an accepted contract

Keep the old baseline until the change is authorized; reconcile the changed propositions, affected scenarios, interfaces and consumers; keep unaffected authority. An authorized changed contract invalidates dependencies → [work](../core/work.md): reconcile affected work only, no restart.
