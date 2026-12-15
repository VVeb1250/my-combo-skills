# Domain modeling: agree on what the words mean

**Use when:** one word means two things, the code and the user describe something differently, or a rule depends on an unstated identity, state, relationship or ownership.

## Do

1. **Start from existing words.** Read the project's glossary, accepted specs and real code or data first. Current code shows how the system behaves today, not what was intended or approved.
2. **Test the word with real cases.** Push vague or overloaded terms against an ordinary case, a boundary case and an exception (*"Is a cancelled booking still a booking? Does it still hold the slot?"*). Propose distinct terms when one word hides two concepts (such as `account` meaning customer, login or billing relation).
3. **Surface conflicts side by side.** When the user's language disagrees with the project model, put both in front of the right authority and resolve what is intended. Neither the code nor the wiki wins automatically.
4. **Explain the connected model at the level the caller needs:** what identifies each thing, its roles and states, who may change it, and what else changes when a condition changes. Keep causal relation, constraint ("must") and mere association ("usually goes with") separate. State what the model does not cover. Not every subject needs software entities or a schema; prefer authoritative schemas for cross-service contracts.
5. **Resolve outside gaps at their owner:**
   - Meaning held only by a domain expert or external person → [stakeholder](stakeholder.md).
   - External domain facts matter → [inquiry](../areas/inquiry/PROCESS.md).
   Never invent domain facts.

## Done when

You return grounded meanings with concrete examples, relationships, constraints and remaining ambiguity. Update the canonical vocabulary as soon as a meaning is grounded, marking observed reality vs intended change; record rationale only for a surprising or hard-to-reverse trade-off. When later work will rely on this model → reconcile it in [knowledge](../environment/knowledge.md).
