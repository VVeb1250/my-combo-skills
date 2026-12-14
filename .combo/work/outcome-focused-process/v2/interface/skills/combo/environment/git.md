# Git: keep work recoverable

Native Git is the tool. User and host permissions both apply; local operations can still trigger hooks, filters or shared runtime effects. Never write to a remote automatically.

## Before any Git change or recovery

Inspect `Actual artifacts / tests / evidence / Git`: root, branch or worktree, HEAD, `git status --short --branch`, staged and unstaged diffs, relevant untracked files, in-progress operations, and who owns which change. Existing changes are not yours. Never silently stash or move the user's changes.

## Checkpoints and isolation (when authorized)

Persist an owned coherent revision in `Actual artifacts / tests / evidence / Git`; it is not remote delivery.
- Commit meaningful separable progress, especially before a risky step or a focus switch. Honest WIP is a checkpoint, not a verified claim.
- Stage explicit owned paths or hunks. Never `git add -A` over other people's changes. Inspect the whole staged set with `git diff --cached`. If ownership cannot be separated, isolate the work or leave it uncommitted and report the gap.
- Isolate risky alternatives in an owned branch or worktree; a worktree does not carry dirty changes, and worktrees can still share services, data and ports.
- Verify the commit result; inspect an uncertain write before retrying. Return the reference, relevant dirty inputs, limits and how to recover.

## Pick the operation

| Need | Use |
|---|---|
| Why does this code exist | `log -- path`, `show`, `blame`, `log -S/-G/-L`; history is evidence, not intent |
| Regression | `bisect` in an isolated tree with a deterministic probe, then find the mechanism |
| Take part of a candidate | `cherry-pick` or local merge of compatible owned commits; re-verify |
| Compare revisions | `range-diff` for patch series, `diff` for state; neither proves behavior |
| Recover | inspect first; scoped revert or restore of proven owned hunks; keep a recovery ref |
| Lost commit | reflog, then pin with a branch; untracked files are not in reflog |
| Backup before high-risk history work | `bundle`; uncommitted and ignored files are excluded |

## Never

`reset --hard`, cleaning unknown files, discarding unique work, force pushing, merging or publishing for convenience or because work is committed. A hard stop overrides checkpointing. After recovery, re-verify affected behavior; reverting code does not revoke accepted intent.
