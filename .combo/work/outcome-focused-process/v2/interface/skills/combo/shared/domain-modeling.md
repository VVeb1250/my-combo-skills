# Domain modeling: pin down what the words mean

**Use when:** a domain meaning, identity, relationship, state, rule or ownership affects the current decision and is unclear, changing, or conflicts with project reality.

## Do

1. Check existing project vocabulary and accepted decisions first. Ground meanings in user intent, authoritative sources, actual data and behavior, and expert knowledge. Current implementation shows reality, not approval.
2. Challenge vague or overloaded terms against real code and artifacts, normal and boundary scenarios, exceptions and relationships. Propose distinct terms when one word hides two concepts ("account" as customer, login or billing relation).
3. When the user's language conflicts with the project model, surface the difference and resolve intent with the right authority; neither code nor wiki wins automatically.
4. Explain the connected model at the level the caller needs: identities and roles, relevant states or relationships, what changes when a condition changes. Separate causal relation, constraint and mere association. Say what the model does not establish. Not every domain needs software entities or a schema; prefer existing authoritative schemas for cross-service contracts.
5. Domain semantics need a real expert or stakeholder → [stakeholder](stakeholder.md). External domain facts matter → [inquiry](../areas/inquiry/PROCESS.md).

## Done when

The caller has grounded terms, constraints and the remaining ambiguity. Update the canonical vocabulary as soon as a meaning is grounded, marking observed reality vs intended change; record a decision rationale only for a surprising, hard-to-reverse trade-off. A grounded domain model will inform later work → reconcile it in [knowledge](../environment/knowledge.md). Never invent domain facts.
