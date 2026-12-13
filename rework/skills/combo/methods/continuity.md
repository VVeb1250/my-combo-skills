# Context lifecycle and recovery

Work lifecycle is independent of native context/session lifecycle. Use for meaningful context transitions, interruption, portable handoff, uncertain resumption or work that cannot be reconstructed cheaply. Do not create a routine handoff after each task. A hard stop takes precedence over every remaining action, including persistence and cleanup.

## Preserve while working

Context has different logical lifetimes: persistent project/policy, current work, phase/task, and action. Retain a compact working frame: current outcome/authority, binding constraints, active objective/question/task and parent return point, its unmet completion condition, applicable findings and open obligations. Keep only the detail needed for the current decision; reuse still-grounded facts and retrieve missing detail from canonical owners. When evidence or scope changes, mark affected assumptions and evidence stale before relying on them. Stop loading obsolete branches and discard superseded scratch when authorized. Logical release does not erase native context. Persist settled intent before dependent work at its canonical contract; preserve established knowledge via [wiki](wiki.md); use authorized [Git](git.md) checkpoints for owned meaningful progress. Do not rely on a transcript, native plan, final message, or future hook as the only copy of material intent.

Checkpoint when the cost of loss becomes meaningful: consequential decision, changed dependency/plan, established discovery, verified slice or honest WIP before risk, blocker with next action, or permitted focus/session transition. Reuse the existing work record/tracker from [ecosystem](ecosystem.md); record the relevant current work, authority/spec pointers, frontier, active task/return point, actual progress, evidence applicability, unresolved question or next action. Link rather than duplicate. Keep task state distinct from durable claims; no per-action log. Inspect ownership before local writes. Preserve important decisions outside disposable local scratch.

## Choose the transition, not a token ritual

At meaningful boundaries consider remaining uncertainty, original reasoning/value of the conversation, recoverability of current state, cost and actual host support:
- **Continue** when ongoing reasoning, negotiated nuance, local experiment or unsettled decision still benefits from original context. No forced reset mid-phase.
- **Fresh context** when the next task has a sufficient durable brief, prior detail is mostly disposable, and the host supports a safe transition. Establish recovery path first; do not assume a model can clear history by instruction.
- **Portable handoff** when another session, person, harness or checkout needs to continue, or a fork needs a different focus. Produce the smallest tailored bridge, not a transcript summary: intended next scope, authority and relevant artifacts, actual branch/worktree/revision and pending operation, remaining frontier, applicable evidence and limits, suggested method and next action. Mark volatile state as observed at handoff; the recipient rechecks it. Keep secrets out, link existing artifacts, choose a destination accessible to the recipient; temp only if it will remain reachable and no sole durable decision is lost.
- **Bounded delegation** when independently resolvable evidence/work justifies cost or risk. Give outcome, contract, scope, isolation and required result; parent retains acceptance/authority. No onward delegation by default.
- **Compact** when staying in the current session is useful but context pressure warrants it and the host actually provides compaction. Prefer reliable durable checkpoints; summaries are hints. No fixed token threshold, no claim of native control, no unsupported command.

Choose only what earns its cost. If context is lost abruptly, unsaved facts may be irrecoverable; do not promise lossless recovery.

## Recover: reconcile before resume

On detected interruption/compact/resume or uncertain operation state:
1. Recover latest user request, stopping point and current authority (including pause/cancel/stop). Locate the intended project/worktree and active work; resolve materially ambiguous work selection before acting.
2. Read binding spec/revision, living decisions/frontier and relevant wiki. Treat summary, saved next action, previous plan and handoff as hints; recover primary authority and identify changed requirements.
3. Inspect actual files, branch/HEAD, staged/unstaged/untracked changes, pending Git operations, relevant runtime and external operation state. Do not assume dirty work belongs to you. If the outcome of a side-effecting action is unknown, inspect the destination/state before retry; use target-state/idempotent operations where feasible, distinguish stale artifacts from completed actions, isolate mutable state. If the result cannot be established safely, block that retry rather than duplicate a side effect.
4. Compare recorded and actual progress. Reassess claim/evidence validity against current revision, inputs, environment and verifier. Identify changed dependencies and pending knowledge/checkpoints. Reconstruct only missing necessary detail. Use [work control](work.md) for selective invalidation; preserve valid completed work and evidence, do not restart wholesale.
5. Recover the active objective and its unmet completion condition; select the next valid unresolved action in scope. An unanswered human choice remains unanswered after recovery. Continue the appropriate process with its required context, not an unverified note. If material intent, ownership or evidence cannot be recovered, preserve uncertain work and resolve only the consequential gap; continue independent authorized work where possible.

## Interrupt semantics

A question is not cancellation; answer without silently abandoning work. Scope change supersedes affected intent only; deferral leaves the obligation intact. Pause permits a checkpoint only when authorized; cancel stops affected work and does not revoke unrelated valid requirements. Hard stop: stop immediately, no further edits, Git, persistence, retro, or cleanup; any outstanding effects are reported when appropriate without taking new actions. Resume only on current authority. No automatic writes from hooks.

Native compact/resume events may inject a short recovery cue when supported, trusted and explicitly enabled. This procedure must work without hooks on detected recovery. No recursion, stop-hook loops, unrelated transcript scanning or permission changes. Exit with a reconciled actual state and valid next action (or explicit blocker/stop), not merely a refreshed summary.
