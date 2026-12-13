# Reviewable material design and contract

Use when intended design needs a human-readable binding agreement or consequential amendment, not every exploration. Recover actual domain, accepted baseline, living draft, decisions, constraints, freedom and open hypotheses. Identify what would satisfy wording while missing purpose.

Write the smallest connected intended model a future reader can reason from: purpose/experience, relevant actors or phenomena, responsibilities and relationships, required observable behavior, constraints, meaningful contrast/failure scenarios, dependencies and delegated freedom. Keep quality goals distinct from required observable consequences and suggested implementation. Explain load-bearing rationale and legitimate alternatives. Do not freeze an uncertain experiential hypothesis or prescribe mechanisms without need. Link related owners at the point their decision matters. State independent acceptance evidence or testing seams, including qualitative artifact/human judgment when appropriate; don't treat the design's own claims as proof.

Develop the document as decisions crystallize. Patch canonical design rather than append a transcript. Keep binding requirements, guidance/examples, delegated choices and open assumptions distinguishable; draft changes separately from accepted baseline. Record actual scope/revision/authority; silence, commit and prototype do not constitute approval. Upon authorized supersession, reconcile changed binding propositions, affected scenarios/interfaces/consumers and unresolved impact; preserve unaffected authority. A critical gap blocks dependent build, not authorized exploration. Return reviewable contract/draft and limits; stop if spec-only.

## At the point of need

- Material human-owned intent or authority unresolved: [core/intent.md](../core/intent.md). Resolve bounded choice; if caller is intent, do not recurse on same question
- Consequential mechanism missing: [areas/engineering/design.md](../areas/engineering/design.md). Return bounded mechanism design
- Consequential scenario unresolved: [areas/experience/interaction.md](../areas/experience/interaction.md). Return bounded interaction decision
- Consequential gameplay behavior unresolved: [areas/experience/gameplay.md](../areas/experience/gameplay.md). Return hypothesis or settled decision
- Expressive direction gap changes contract: [areas/creative/direction.md](../areas/creative/direction.md). Return bounded direction
- Feasibility or quality uncertain: [shared/experiment.md](experiment.md). Return actual evidence; hypothesis remains provisional
- Consequential design accepted/authorized: `.combo/specs/ or existing canonical design/spec/GDD/Art Bible`. Write canonical binding scope, freedom and authority before dependent production
- Authorized changed contract invalidates dependencies: [core/work.md](../core/work.md). Reconcile affected work; do not restart unaffected results
