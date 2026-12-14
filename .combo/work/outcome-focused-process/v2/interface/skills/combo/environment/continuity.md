# Continuity: checkpoint, recover, interrupt, renew context

Work outlives the session. Nothing here may run after a hard stop.

## Checkpoint while working

**Use when:** losing state would now be costly: a material decision settled, the frontier or a dependency changed, a real discovery or evidence, an important candidate, honest WIP before a risky step, or a costly interruption ahead.

Meaningful transition or interruption, and writing is authorized → write the same `.combo/work/<work>/WORK.md`, not a second ledger:
- the current question and method, actual state and references, applicable constraints;
- load-bearing quality drivers, domain relationships and decision reasons, so the next session does not rebuild a generic feature list;
- provisional hypotheses, the best candidate and useful rejected reasons;
- for mapped discovery: settled-decision pointers, sharp and blocked questions, fog, exclusions, next ready question;
- next action and return point.

Link accepted intent and knowledge at their owners; no transcript or per-action log. Owned coherent checkpoint that is valuable and authorized → [git](git.md). Before a handoff, check the next question can be followed from stable navigation without this chat.

## Recover before resuming

**Use when:** fresh or uncertain resumption, after compaction, or when an operation's outcome is unknown.

1. Latest request and authority first, including any pause, cancel or stop. Check the request really continues this work.
2. Resume or uncertain work state → read the selected `.combo/work/<work>/WORK.md`. Accepted scope matters → read `.combo/specs/ or existing canonical design/spec/GDD/Art Bible`. A stale index, a speculative note or a ticked box does not prove current state or authority.
3. Resume or uncertain side effects → inspect `Actual artifacts / tests / evidence / Git`: root, branch, revision, staged, unstaged and untracked changes, pending operations; separate your changes from others'. Inspect the destination before retrying an uncertain side effect; prefer idempotent target-state operations; block an unsafe retry.
4. If the saved claims still apply, resume the ready question or known method directly, reading only its prerequisites. Interrupted grilling: recover the settled answers, current round and pending questions; an unanswered question stays unanswered.
5. Recovered question lacks its decision context, or old context is in the way → [focus](../core/focus.md): refresh only what is missing.
6. Scope, dependency or frontier changed materially → [work](../core/work.md): reconcile only what is affected.

## Choose the transition

Continue while the current reasoning is still valuable. Compact or start fresh only if the host supports it and the state is recoverable; you cannot erase history by instruction, so if unsupported keep a short refreshed focus. A portable handoff is the smallest recoverable bridge, and the recipient rechecks volatile state. Sudden context loss may be unrecoverable; never promise lossless recovery or rely on hooks.

## Interrupts

A question is not a cancellation: answer it and keep the work. Deferral keeps the obligation. Scope change supersedes only affected work. Pause allows a checkpoint only if authorized. Cancel stops the affected work. Hard stop: nothing further.
