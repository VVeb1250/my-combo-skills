# Align intent and domain

**Objective: establish shared intent for the dependent work.** This is the active work during substantive new or changed intent, not a check for whether the agent feels confused. Read relevant accepted contracts and source; use contrasting scenarios to expose consequential choices before selecting a solution. Separate facts (investigate), routine mechanisms (decide), and human-owned preferences/trade-offs (ask). When human choices remain, load [grilling](grilling.md), resolve the ready frontier and wait for answers. Do not implement an interpretation or present it as settled to obtain retrospective agreement. Independent discovery and explicitly bounded decision experiments may inform the choice, not replace it. Existing accepted intent or delegated decisions need no repeat interview or approval.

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
