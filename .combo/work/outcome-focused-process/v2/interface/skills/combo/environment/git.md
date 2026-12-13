# Recoverable owned checkpoints and isolation

Inspect actual root, branch/worktree, HEAD, dirty changes, ownership and intended scope before Git actions. Preserve unrelated edits and user work. Commit meaningful coherent owned state when authorized and useful for recovery; distinguish honest WIP from verified change. Isolate risky alternatives where appropriate, including shared mutable services, data and side effects beyond Git. Never reset, discard, force push, merge or publish merely for convenience or because work is committed. Verify actual state and commit result; uncertain write must be inspected before retry. Return reference, relevant dirty inputs, limits and recovery path.

## At the point of need

- Before Git change or recovery: `Actual artifacts / tests / evidence / Git`. Inspect actual revision, ownership and side effects
- Authorized coherent checkpoint/isolation: `Actual artifacts / tests / evidence / Git`. Persist actual owned revision; no implicit remote delivery
