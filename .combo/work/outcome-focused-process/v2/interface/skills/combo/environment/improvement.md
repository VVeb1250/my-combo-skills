# Improvement: recurrence prevention, retro, authoring

**Use when:** the user asks for a retro or skill authoring, or there is material evidence of a recurring agent or process failure. Not for every product defect or finished task; stale project knowledge is handled in [knowledge](knowledge.md) at use.

## Shared rules

- Inspect the actual authorized trace and artifacts. Name the failure type: activation, discovery, unclear intent, judgment, missing tool, implementation, interruption, misleading evaluation. Actual process cause unexplained → [diagnosis](../shared/diagnosis.md).
- If the instruction was never seen, fix discovery before duplicating text. If the observed behavior was already correct, add no rule.
- Choose the smallest causal intervention: an interface cue, a method change, a tool, a structural check, retiring an obsolete pattern, or no change. No automatic global policy edits, no default extra agents.

## Selective retro

Only on request or material evidence: repeated process-level failures, a significant failure despite following the process, or a clearly better way of working. Separate a process weakness from an isolated error or changed intent; keep only durable learning. Validated reusable lesson → [knowledge](knowledge.md). Concluding "no change" is valid.

## Skill authoring

1. Read the actual owners and intended behavior; re-read original sources; keep provenance.
2. For each behavior define an observable trigger, what the agent perceives and decides, the action, the produced result and the exit, with a positive case and a negative case that must not activate.
3. Put the trigger at the point of need as "condition → page or record → expected result". One owner per rule; inline steps every branch needs; link branch-only detail.
4. Write instructions as trigger → action → produced result with a concrete example. Shorten by removing duplicate, obsolete or irrelevant text before compressing wording; never cut the reasoning that changes behavior.
5. Candidate improvement needs comparison → [experiment](../shared/experiment.md): compare native baseline and candidate where feasible, including negative cases, cost and outcome quality. Desk review catches contradictions but cannot prove activation.
6. Keep authority and installation separate. Explicit authorized installation of a validated change → [maintenance](maintenance.md). Report untested hypotheses and no-change outcomes honestly.
