# Project ecosystem

Use on first authorized managed-project entry when `.combo/INDEX.md` is absent, unclear or inconsistent with its owners; also for ecosystem restructuring and integration. A managed project is a project Combo is authorized to create, develop or maintain. A read-only request, foreign checkout or unrelated conversation does not authorize bootstrap. The index is mandatory for managed writable projects; its contents grow with actual needs. Existing valid indexes need no reconstruction.

## Bootstrap or reconcile

1. Resolve the intended project root, repository/worktree if any, writable scope and existing project conventions. Inspect existing entrypoints, `.combo` records, canonical requirements and relevant tools; avoid a full inventory. If several projects or active efforts could materially change the work, resolve the ambiguity before writes.
2. Identify owners of intent, knowledge, work state, capabilities and actual artifacts. In a brownfield project describe current reality as observed, not as approved design. Preserve existing authoritative documents and trackers. Link them from the index rather than copy or relocate them.
3. Create or reconcile `.combo/INDEX.md`: purpose, boundaries/cross-cutting constraints where established, and semantic routes to the relevant existing owners. A minimal index may point outside `.combo`. Create further content only when a consumer needs it. If an existing index is generated, update through its established owner; migrate only with verified consumer compatibility and authorization. Never overwrite generated content or delete legacy records merely to match this layout.
4. Make the smallest useful record for the current work if needed, expose it from the index or an existing work tracker, and return to the requesting process. Check that a cold agent can locate the intended owner and next relevant action. On repeated entry reuse the same owners; reconcile a missing or stale route rather than duplicate it. If read-only or blocked, use available sources and report material recovery limitations.

## Ownership and lifecycle

| Artifact (example path, not required folders) | Producer / write trigger | Consumer / authority |
| --- | --- | --- |
| `.combo/INDEX.md` | Bootstrap; meaningful route or boundary change | All agents; navigation, not a duplicate policy or contract |
| `specs/` or existing canonical contract | Alignment/design records settled draft decisions; specification establishes review/approval scope | Human review, design, planning, implementation, assurance; binding only within accepted scope |
| `wiki/` or existing domain docs | Established discovery or changed mechanism/ownership, via [knowledge I/O](wiki.md) | Cold agent mental model, constraints and navigation; derived claims |
| `work/` or existing change/tracker | Planning/control updates meaningful frontier, blockers and next action | Active/resuming agents; mutable working state, not permanent intent |
| `capabilities/` or existing tool docs | [Capability engineering](capability.md) proves reusable leverage or repairs drift | Processes needing a real operation or verification; invocation, conditions, evidence, limits |
| `local/` or existing ignored scratch | Current session/worktree creates disposable output, temporary probes or machine-specific state | Current operation only; not canonical authority |
| Actual code/assets/tests/tools/Git | Authorized construction and checkpoints | Actual mechanism and ownership, not automatic approval |
| Evidence artifacts or native test/run references | Observations from any process | Assurance/recovery; scope, subject, conditions, result and limitations |

The four logical authorities are intended design, derived knowledge, mutable work management, and actual artifacts/evidence. Distinguish their claims when they disagree; investigate with the relevant owner, not a silent overwrite. No additional approval is needed for a delegated equivalent technical choice, but an implementation cannot amend a binding contract by itself.

Keep shared accepted contracts, relevant draft decisions, reusable knowledge/capabilities and cross-context recovery information durable (tracked where project policy permits). Keep temporary logs, render files, local ports and machine-specific paths out of shared records; use existing ignore conventions, scoped ignore entries if authorized, and never track secrets. Do not leave the sole copy of a consequential decision or evidence reference in disposable scratch. Use references instead of duplicating native task state, source, or logs. No required database, manifest, schema, generated index or folder per skill.

## Work record and integration

For work costly to reconstruct, keep one discoverable record at the existing owner: requested outcome/stopping point and authority; applicable spec revision or decision pointers; coarse remaining plan and ready/blocked frontier; active task and meaningful completed work; applicable evidence/limits; blockers, local return point and next unresolved action when needed. Record only fields that affect continuation. Split by independent consumption or lifetime when the record becomes unwieldy; never create competing authorities. Update at meaningful changes, retire resolved temporary state once reusable decisions/evidence are safe. See [continuity](continuity.md) for checkpoint and recovery; [work control](work.md) for invalidation.

Multiple sessions/worktrees may share Git refs, configuration, runtime ports or data even when files differ. Keep mutable working records and runtime state isolated where practical; identify ownership before writes. Coordinate genuinely shared writes using native mechanisms when necessary, not a new locking system by default. At integration compare accepted decisions, semantic knowledge, changed interfaces, work claims and evidence applicability, even if Git merges text without conflict. Preserve valid independent progress; reconcile changed owners and routes, reverify affected claims. Do not claim shared live memory or infer authorization from a record. Finish when the required owners/routes are usable and the requested work can continue, not when every directory exists.
