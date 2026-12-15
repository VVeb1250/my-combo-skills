# Git: keep progress recoverable and other people's work safe

**Use when:** inspecting repository history, creating a checkpoint commit, isolating a risky branch or worktree, or recovering from a bad change.
**Skip when:** no repository change or Git inspection is needed. **A hard stop overrides checkpointing.**

Native Git is the tool. Both user and host permissions apply; even local commands can trigger hooks, filters, or shared runtime effects. Never write to a remote automatically.

## Do

1. **Inspect before any Git change or recovery.** Read `Actual artifacts / tests / evidence / Git`: repo root, branch or worktree, `HEAD`, `git status --short --branch`, staged and unstaged diffs, relevant untracked files, and any in-progress merge/rebase/cherry-pick/bisect.
2. **Protect other people's uncommitted work.** Anything already modified or untracked when you arrive belongs to someone else until you know better. Leave it untouched, keep it out of your commits, and never silently `git stash` or move the user's changes.
3. **Stay inside the right safety tier:**

| Tier | Operations | Rule |
|---|---|---|
| Read-only | `status`, `diff`, `log`, `show`, `blame`, `range-diff`, `reflog` | Safe to inspect; history is evidence, not intent. |
| Isolated local | New owned branch or worktree, staging owned paths, local checkpoint commit, `bundle` backup | Allowed when writing/checkpointing is authorized; verify staged set and result. |
| Shared local | Local merge, `cherry-pick`, `bisect`, touching a shared branch, scoped `revert`/`restore` of proven owned hunks | Inspect first, keep a recovery ref, never disturb others' dirty files, re-verify affected behavior. |
| Remote | `push`, creating/updating remote branches or tags, publishing PRs | Never automatic; requires explicit user go-ahead. |
| Destructive | `reset --hard`, `git clean` on unknown files, discarding unique work, force push, rewriting shared history | Never for tidiness or because work "is committed"; only when explicitly asked, with a recovery ref or `bundle` first. |

4. **Commit and isolate cleanly (when authorized).** Persist an owned coherent revision in `Actual artifacts / tests / evidence / Git` (a local checkpoint, not remote delivery):
   - Commit separable progress while working, especially before a risky step or focus switch. Label unfinished work honestly as WIP — a checkpoint is not a verified claim.
   - Stage explicit owned paths or hunks by name; never run `git add -A` over other people's changes. Read the full staged set with `git diff --cached` before committing. Do not skip project hooks or checks.
   - If your changes cannot be separated from someone else's edits, isolate in a new branch/worktree or leave them uncommitted and report the gap.
   - Use an owned branch or worktree for risky alternatives. A worktree does not carry dirty changes, and worktrees still share databases, ports, and running services.
5. **Pick the right operation when investigating or recovering:**

| Need | Use |
|---|---|
| Why this code exists | `log -- path`, `show`, `blame`, `log -S/-G/-L`; history is evidence, not intent |
| Find a regression | `bisect` in an isolated tree with a deterministic probe, then find the mechanism |
| Take part of a candidate | `cherry-pick` or local merge of compatible owned commits; re-verify |
| Compare revisions | `range-diff` for patch series, `diff` for state; neither proves behavior |
| Recover a bad change | Inspect first; scoped `revert` or `restore` of proven owned hunks; keep a recovery ref |
| Recover a lost commit | `reflog`, then pin with a branch; untracked files are not in reflog |
| Backup before high-risk history work | `bundle`; uncommitted and ignored files are excluded |

6. **Verify what was recorded.** If a Git command may have half-finished, inspect repository state before retrying. After any recovery or revert, re-verify affected behavior — reverting code does not revoke accepted intent.

## Example

- **Wrong:** run `git add -A && git commit -m "wip"` in a working tree where the user already has half-edited `billing.py`, or run `git reset --hard` to tidy up an experiment.
- **Right:** check `git status --short --branch`, leave `billing.py` untouched, run `git add src/retry.py tests/test_retry.py`, inspect `git diff --cached`, commit the owned slice, and report that `billing.py` remains unstaged.

## Done when

You have verified the resulting ref in `Actual artifacts / tests / evidence / Git` and returned: the commit or branch reference, what it contains, relevant uncommitted or untouched files, limits, and how to roll back or recover.
