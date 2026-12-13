# Wayfinding: map a large, uncertain design

Use when the way to the destination is not yet visible and discovery spans many decisions or sessions. This is decision exploration, not a production ticket backlog. For a small already clear journey use [alignment](alignment.md) directly.

## Chart

1. Establish the destination and exclusions first: what deliverable, decision or authorized change would end this effort? Use active [domain modeling](domain-modeling.md) for changing semantics; resolve facts and delegated mechanisms yourself, and use bounded [grilling](grilling.md) only for unresolved consequential human-owned choices or explicit interview. Keep the parent map/destination active even while charting it. Do not drift into building the destination just because one question is answerable.
2. Explore breadth-first across the decision space. Distinguish sharp questions from **fog** (in-scope areas whose question is not yet formulable) and out-of-scope work. A sharp question may still be blocked. Do not pre-slice fog into speculative tasks.
3. Maintain one recoverable low-resolution map at the current work owner: destination, standing constraints/preferences, settled decisions with semantic names and pointers to canonical detail, sharp unresolved questions with prerequisites/owners, fog, explicit exclusions and reason. Reuse authorized native tracker dependencies or a local markdown work record. Do not duplicate the human spec or create a new tracker. For concurrent work, establish ownership before acting; a single agent is default.
4. Classify sharp questions by resolution: facts → [research](research.md); mechanism/experience → [experiment](experiment.md) (human judgment where appropriate); human decision → [grilling](grilling.md); delegated design → [design](design.md); prerequisite action → authorized task or precise human-only instructions. Dependencies define the ready frontier, not the order in which questions were listed.

## Navigate and reconcile

Recover the map and destination on resumption, not every question body. Select the user-named ready question or the next useful unblocked one; open only related decisions, domain constraints and source. Resolve the question through its owner. Never answer a human-owned choice for the human. Record the resolution and rationale at its canonical owner (living spec/decision record, evidence or reusable knowledge); update the map's gist/pointer rather than repeat the answer.

Recompute dependencies after each meaningful resolution: promote newly sharp fog into questions; retire fog that is now resolved or excluded; revise or reopen questions invalidated by new evidence, preserving unaffected decisions. Record why a branch is out of scope separately from decisions on the route. Persist active question and return point when useful across sessions. No fixed session quota, research worker fan-out or remote pushes.

Exit when the destination is reachable without unresolved consequential decisions in scope. Hand off the settled design, remaining bounded uncertainty and authority to [specification](specification.md) or the requested next work; do not turn an exploration request into production implementation. If a ready decision needs human input, ask and yield; if another stakeholder owns it, expose the question and dependency. Continue only independent authorized exploration where useful; do not mark the destination reachable by assuming an answer.
