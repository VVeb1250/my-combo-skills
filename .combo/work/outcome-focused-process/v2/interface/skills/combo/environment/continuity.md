# Checkpoint, recover, interrupt, renew context

Work lifecycle is independent of session lifecycle. Use for fresh/uncertain resumption, interruption, costly recovery or intentional context renewal. Respect latest authority; hard stop forbids checkpoint, cleanup and retro. A question is not cancellation; answer without silently abandoning work. Deferral retains the obligation; changed scope supersedes affected work only; pause permits a checkpoint only if authorized; cancel stops affected work; hard stop forbids all further actions. Recover actual root/branch/revision and uncertain effects before retry. Inspect staged, unstaged, untracked and pending operations; distinguish owned changes from others. Inspect uncertain side effects at destination; prefer idempotent target-state operations and block unsafe retry. Sudden context loss may be irrecoverable; no promise of lossless recovery or reliance on hooks. Read selected work, relevant accepted intent, current artifacts/evidence. Check that request really continues the work and that saved claims still apply. If valid, resume known method directly; if actual premise/authority changed, reconcile affected frontier only.

Checkpoint meaningful loss: settled material decision, changed frontier/dependency, real discovery/evidence, important candidate, honest WIP before risk or costly interruption. Use the same work owner; preserve current question/method, actual state and refs, applicable constraints, provisional hypotheses, next action and optional caller return. Link accepted intent/knowledge at owners, no transcript or per-action log. Preserve best candidate and load-bearing rejected rationale where useful. Choose continue, compact or fresh context by actual reasoning value, recoverability, cost and host support. Do not assume ability to erase history; if unsupported keep concise refreshed focus. Portable handoff gives smallest recoverable bridge and recipient rechecks volatile state.

## At the point of need

- Resume or uncertain work state: `.combo/work/<work>/WORK.md`. Read selected active record
- Accepted scope matters to continuation: `.combo/intent/ or existing spec/GDD/Art Bible`. Read actual authority and relevant binding intent
- Resume or uncertain side effects: `Actual artifacts / tests / evidence / Git`. Inspect actual checkout/artifacts/runtime before retry
- Meaningful transition/interruption and writing authorized: `.combo/work/<work>/WORK.md`. Write same recoverable work record, not second ledger
- Owned coherent checkpoint valuable and authorized: [environment/git.md](git.md). Actual revision and recovery
- Known next question but old context or missing grounding blocks continuation: [core/focus.md](../core/focus.md). Prepare refreshed context and resume method
- Scope, dependency or actual frontier changed materially: [core/work.md](../core/work.md). Selective reconciliation
