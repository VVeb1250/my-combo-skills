# Wayfinding: map an evolving decision space

Use when consequential questions or dependencies cannot yet be held coherently in the current context. Not ordinary implementation planning; a small clear frontier needs no map.

Ground destination, scope/exclusions, constraints, freedom and existing decisions. Scan breadth-first at low resolution before deepening one branch. Keep a map in the existing work owner/tracker: settled decision pointers, sharp open questions, prerequisites/blocked questions, in-scope fog (not yet sharp), and explicit exclusions. Distinguish questions from build tasks; don't invent tickets from fog. For each material question give a meaningful name, decision owner and what would resolve it. Store details once; split only for independent consumption or recoverability. No new tracker, fixed session/ticket rule or parallel agent.

Expose the ready frontier and recommend a question by consequence, dependency, information gain and cost. Ground facts/domain possibilities, resolve human choices through intent/grilling, compare delegated choices, use empirical probes or actual capability for prerequisites. After material resolution, patch the semantic owner, replace resolved work detail with a gist/pointer, promote newly sharp questions, reconcile affected dependencies and remove stale obligations. Keep far fog coarse. Return ready question, map and uncertainty to caller; work owns coordination when active. An empty known frontier is not proof of no fog; focus assesses readiness for a costly commitment. Reversible authorized work may proceed while unrelated questions remain open. Design-only ends with sufficiently grounded design and explicit residual uncertainty, not implied implementation.

## At the point of need

- Question narrowed to a discriminating empirical probe: [shared/experiment.md](experiment.md). Return observed result
- Consequential human-owned choice determines route: [core/intent.md](../core/intent.md). Resolve decision or blocker
- Missing expertise materially obstructs route: [shared/expertise.md](expertise.md). Find specific knowledge
- Actual operation is a prerequisite for resolving a question: [shared/capability.md](capability.md). Acquire faithful authorized capability
- Prerequisite genuinely requires human access or action: [shared/human-assisted.md](human-assisted.md). State precise prerequisite and blocker
- Existing map or decision frontier needed: `.combo/work/<work>/WORK.md`. Read selected work or tracker and relevant owner pointers
- Material decision, newly sharp question, changed fog/dependency or scope boundary: `.combo/work/<work>/WORK.md`. Update existing map and canonical pointers; no separate ledger
