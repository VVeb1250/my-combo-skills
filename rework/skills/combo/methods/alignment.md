# Align intent and domain

Read the relevant accepted contract and source before asking about an apparent ambiguity. Separate facts (investigate), routine mechanisms (decide), and consequential preferences/trade-offs (ask). Do not ask for permission to make ordinary technical decisions already delegated. When consequential human-owned choices are unresolved, load [grilling](grilling.md): explore the decision tree, resolve the ready frontier and reconcile each round. Substantial discovery explores proactively before deciding which owner resolves each question; it does not require a human interview for facts or delegated mechanisms alone. Explicit requests for grilling use the same process. Do not reduce it to a few clarification questions. Do not require another approval when the user has already authorized implementation and the frontier is resolved.

For long, uncertain multi-session work without an active decision map, load [wayfinding](wayfinding.md) to chart one (not implementation tasks). If already resolving a mapped question, update that map rather than start another. For changing domain semantics, use active [domain modeling](domain-modeling.md), not merely a vocabulary lookup.

## Discovery loop

1. Recover settled intent, exclusions, existing decisions and actual domain; separate current reality from intended behavior.
2. Explore what must be true for the outcome: representative and contrasting scenarios, relationships, dependencies, boundaries, failure modes, quality and acceptance. Find interpretations that could satisfy the wording but miss intent. Keep unformed areas coarse.
3. Map consequential decisions with prerequisites and owners. Investigate facts via [research](research.md); test feasibility via [experiment](experiment.md); decide delegated mechanisms; grill human-owned choices. If another stakeholder holds information, use [external knowledge acquisition](stakeholder.md) instead of inventing facts or repeatedly asking the current user.
4. Reconcile material decisions and their rationale into the living human-facing draft; update the unresolved frontier. Preserve a discoverable decision map in work state when reconstruction would be costly. Distinguish change of intent from correction of a misunderstanding.
5. Continue until the intended behavior and consequential decisions needed for the requested scope are settled. Stop for a discovery-only request. Otherwise use the established understanding to design the still-unresolved mechanism with [design](design.md), or continue the existing step if the question was local. Do not treat discovery permission as production authority.

## Domain model

Use the project's terminology. Expose overloaded words with a concrete scenario, identify domain identities, states and transitions, and trace who owns each decision. Challenge a contradiction between stated behavior and current code; code is evidence of reality, not proof of intent. Define observable examples and meaningful exceptions before selecting implementation. Persist settled material intent in the existing contract within authority; avoid a separate spec/glossary if its owner already exists. Separate proposed, accepted, implemented and verified claims.

For cross-service contracts, use an existing machine-checkable schema/type if it is authoritative; one boundary artifact, consumer jobs, compatibility and error cases. Do not add schema infrastructure to a simple atomic module. When a durable decision is surprising, difficult to reverse and trades real alternatives, record the rationale at its existing owner. Continue at the authorized stopping point.
