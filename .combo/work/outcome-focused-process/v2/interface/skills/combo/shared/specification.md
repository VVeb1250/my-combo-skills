# Reviewable material design/contract and authority

Use for human-readable material binding design, review or consequential contract change, not every exploration. Recover accepted intent, living draft, actual domain, decisions, constraints, freedom, rejected alternatives and unresolved hypotheses. Trace purpose and intended experience to actual responsibilities, mechanisms and observable behavior where relevant. Challenge contrasting interpretations that could satisfy wording while missing intent. Include representative and failure scenarios, cross-owner dependencies and legitimate equivalent choices. Avoid freezing uncertain experiential hypotheses or forcing a universal engineering spec.

Develop the document as decisions crystallize, not as a retrospective transcript or a blank form filled before reasoning. Use project vocabulary, meaningful scenarios, load-bearing quality drivers and their relationships, consequences of decisions, and the freedom left to implementation. Keep an existing accepted baseline distinct from a candidate amendment: a substantial draft must not silently modify the accepted section or turn provisional choices into binding requirements. When accepted, reconcile the canonical design itself, not only an appended decision log. Write a coherent reviewable design in a structure appropriate to scope; separate binding requirements, guidance, examples, delegated decisions, assumptions and open issues. State meaningful rationale and evidence/acceptance including qualitative artifact/human judgment where applicable. Preserve prior accepted baseline until actual authorized supersession. Approval is not inferred from silence, commit or prototype; record scope/revision/authority. Unresolved critical gaps block dependent build, not authorized exploration. Return draft/contract and limits to caller; stop if spec-only.

## At the point of need

- Material human-owned intent or authority unresolved: [core/intent.md](../core/intent.md). Resolve bounded choice; if caller is intent, do not recurse on same question
- Consequential mechanism missing: [areas/engineering/design.md](../areas/engineering/design.md). Return bounded mechanism design
- Consequential scenario unresolved: [areas/experience/interaction.md](../areas/experience/interaction.md). Return bounded interaction decision
- Consequential gameplay behavior unresolved: [areas/experience/gameplay.md](../areas/experience/gameplay.md). Return hypothesis or settled decision
- Expressive direction gap changes contract: [areas/creative/direction.md](../areas/creative/direction.md). Return bounded direction
- Feasibility or quality uncertain: [shared/experiment.md](experiment.md). Return actual evidence; hypothesis remains provisional
- Consequential design accepted/authorized: `.combo/specs/ or existing canonical design/spec/GDD/Art Bible`. Write canonical binding scope, freedom and authority before dependent production
- Authorized changed contract invalidates dependencies: [core/work.md](../core/work.md). Reconcile affected work; do not restart unaffected results
