# Work: coordinate results that depend on each other

**Use when:** several results depend on each other, the work spans sessions, you are shifting to a different governing question, or an earlier decision no longer holds.
**Skip when:** it is a single bounded task you can finish and check directly.

Terms: **project** = durable environment; **work** = the requested outcome; **result** = a coherent artifact, scenario, playable moment, grounded decision or behavioral slice; **action** = a local operation.

## Keep one work record

Before expensive commitment, or when losing state would hurt, maintain one compact `.combo/work/<work>/WORK.md` (read it on entry, update it as state changes):
- Destination, scope and authority, with pointers to accepted intent;
- Quality drivers and hypotheses from [focus](focus.md);
- Ready question, coarse remaining results and dependencies;
- Actual state, evidence and limits;
- Next action and return point.

Move settled decisions into their canonical owners and replace resolved detail with a link — no design copies, wiki copies or transcripts. New or moved work → expose via [project](../environment/project.md). Interruption or compaction → [continuity](../environment/continuity.md).

## Choose the next result

Pick by dependency, user priority, cost of being wrong, quality/information gain, and effort. Ask: *which assumption would waste downstream work if wrong? Which quality promise has no real result yet?* A coherent end-to-end slice or playable moment beats the easiest ticket. Never split coupled quality drivers by file or area.

- Drivers or approach ungrounded, or stale context interferes → [focus](focus.md)
- Scope, intent, freedom or authority unclear → [intent](intent.md)
- Too many open questions to hold → [wayfinding](../shared/wayfinding.md)
- A known page fits → assign it that result directly and get it back before scheduling the next.

## Plan only as far as needed

- Compare target against actual state (preserve, reuse, remove, repair, extend, create). Never plan against a guessed baseline.
- Separate deciding from building: a decision probe can run while production waits; a user-owned choice is blocked until answered or delegated.
- Slice by observable outcome, not activity — prefer thin vertical slices. When a wide interface or schema change cannot stay green slice by slice: **expand → migrate consumers in batches → contract** (if coexistence is impossible, make integration verification an explicit blocker).
- Keep distant results coarse and the next one exact: observable outcome, binding constraints (including cross-domain), baseline/owners, and how it will be checked.
- Track state clearly: `pending`, `ready`, `active`, `verified` (local evidence), `accepted` (scope met), `blocked`, `superseded`. A verified slice may still need integration or human judgment.
- Show state per part, because one piece of work is rarely all draft or all final. When the user will look at the result or other work will build on it, keep one table in `WORK.md` (part, state, because) and show only the rows that changed. Read each state from evidence; never declare it:
  - `active` (say "draft"): a rule is missing, still `open`, or failing. A rule only eyes can judge has not passed until the user looks, so write "waiting for you".
  - `verified` (say "safe to build on"): every `required` rule for that part passed its check on the current version.
  - `accepted` (say "final"): the user looked at that part and said so. Only the user moves a part here.
  - A complaint, or a change to a verified part, returns it to `active` until its checks pass again.

## Area maps (when the area's practice helps)

[product](../areas/product/PROCESS.md) · [creative](../areas/creative/PROCESS.md) · [experience](../areas/experience/PROCESS.md) · [engineering](../areas/engineering/PROCESS.md) · [inquiry](../areas/inquiry/PROCESS.md) · [learning](../areas/learning/PROCESS.md)

## When reality disagrees

1. Identify what broke and why: implementation bug, invalid design, changed intent/dependency, weak verifier, or ordinary new knowledge. Fix local bugs locally.
2. Correct the premise at its owner — never rewrite intent to match broken code. Changing a binding design waits for authorization ([specification](../shared/specification.md)).
3. Reopen only the results and evidence that depended on the broken premise; keep valid work. No wholesale restart.
4. If blocked: record exact blocker, owner and next step, then continue independent authorized work.
5. After repeated attempts with no new evidence or gain: diagnose, reframe or stop.

Check each result's contribution to the whole with integrated evidence ([evidence](evidence.md)). Reconcile affected cross-document claims via [knowledge](../environment/knowledge.md).

## Recurring or unattended work (only when requested)

Specify the loop first: repeated outcome, trusted trigger/schedule, inputs, authoritative state, allowed reads/writes, completion predicate, and user-owned decisions. Prefer existing schedulers. Every run needs stable identity, deduplication/overlap rules, effect checks before retry, bounded attempts, and fail-closed behavior on missing authority. A run blocked on a human ends with a resumable obligation. Start narrow; widen only with evidence and authority. Do not turn unusual one-off work into a permanent workflow.

## Done when

Scope is satisfied, stopped, or has no authorized way forward. Report satisfied, deferred, blocked and excluded obligations; retire the work route only once findings and remaining obligations have owners. A deferred pointer is not permission to execute. No automatic gardening or retro.
