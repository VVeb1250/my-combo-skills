# Work: coordinate results that depend on each other

**Use when:** several results depend on each other, the work spans sessions, you are switching to a different governing question, or an earlier decision no longer holds. Not for a single bounded task.

Terms: project = durable environment; work = the requested outcome; a result = a coherent artifact, scenario, playable moment, grounded decision or behavioral slice; action = a local operation.

## Keep one work record

Before costly commitment, or when losing state would hurt, keep one compact `.combo/work/<work>/WORK.md`:
- destination, scope and authority, with pointers to accepted intent;
- quality drivers and hypotheses from [focus](focus.md);
- the ready question, coarse remaining results, dependencies;
- actual state, evidence and limits;
- next action and return point.

Patch settled decisions into their owners and replace resolved detail with a link. No design copy, wiki copy or transcript. New or moved work → expose it via [project](../environment/project.md). Interruption → [continuity](../environment/continuity.md).

## Choose the next result

Pick by dependency, user priority, risk of being wrong, quality and information gain, and cost. Ask: which premise would waste downstream work if wrong? Which quality promise has no real result yet? A coherent artifact or playable moment beats the easiest ticket. Do not split coupled quality drivers by area or file.

- Drivers or approach not grounded, or old context is interfering → [focus](focus.md)
- Scope, intent, freedom or authority unresolved → [intent](intent.md)
- Too many open questions to hold → [wayfinding](../shared/wayfinding.md)
- A known page fits → assign it the result directly and receive it back before choosing another.

## Plan only as far as needed

- Compare target with actual: preserve, reuse, remove, repair, extend or create. Never plan against a guessed baseline.
- Separate deciding from building. A decision probe can be ready while production is blocked; a question the user owns is not ready until answered or delegated.
- Cut by observable outcome, not activity. Prefer thin vertical slices. When a wide interface or schema change cannot stay green slice by slice: expand → migrate consumers in batches → contract; if coexistence is impossible, make the integration check an explicit blocking item.
- Keep far results coarse and the next one precise: its observable result, binding constraints (including cross-domain ones), baseline and owners, how it will be checked.
- Track pending, ready, active, verified (local evidence), accepted (scope met), blocked, superseded. A verified slice may still need integration or human validation.

## Area maps (when an area's practice adds leverage)

[product](../areas/product/PROCESS.md) · [creative](../areas/creative/PROCESS.md) · [experience](../areas/experience/PROCESS.md) · [engineering](../areas/engineering/PROCESS.md) · [inquiry](../areas/inquiry/PROCESS.md) · [learning](../areas/learning/PROCESS.md)

## When something changes

1. Find what changed and why: an implementation defect, an invalid design, changed intent or dependency, a weak verifier, or ordinary new knowledge. A local defect is fixed locally.
2. Correct the premise at its owner; never rewrite intent to fit what was built. A binding design change waits for authorization ([specification](../shared/specification.md)).
3. Reopen only the results and evidence that depended on it; keep the rest. No wholesale restart.
4. Blocked: record the exact blocker, its owner and next action, and continue independent authorized work.
5. Repeated attempts with no new evidence or improvement: diagnose, reframe or stop.

Check each result's contribution to the whole with integrated evidence ([evidence](evidence.md)). Reconcile cross-document claims via [knowledge](../environment/knowledge.md).

## Recurring or unattended work (only when requested)

Specify the loop first: repeated outcome, trusted trigger or schedule, inputs, authoritative state, allowed reads and writes, completion predicate, user-owned decisions. Prefer existing schedulers. Each run: stable identity, deduplication and overlap behavior, inspect effects before retry, bounded attempts, fail closed on missing authority. A run blocked on a human ends with a resumable obligation. Start narrow; widen only with evidence and authority. Unusual one-off work is composed here, not turned into a permanent workflow.

## Done when

The scope is satisfied, stopped, or has no authorized way forward. Report satisfied, deferred, blocked and excluded obligations; retire the work route only when findings and remaining obligations have owners. A deferred pointer is not permission to execute. No automatic gardening or retro.
