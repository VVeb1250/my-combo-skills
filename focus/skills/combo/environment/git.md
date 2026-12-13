# Git: keep progress recoverable and other people's work safe

**You are here because** you are about to change files in a repository, commit, branch or undo something.
**Bring back** the commit or branch, what it contains, what is still uncommitted, and how to get back.

## Before changing anything

Look at the root, branch, HEAD and `git status`. Anything already modified or untracked belongs to someone else until you know better. Leave it as it is and keep it out of your commits.

## Committing

When you are allowed to commit, do it in meaningful pieces while you work, not once at the end. Stage your own files by name and read the staged list before committing. Label unfinished work honestly as unfinished. Do not skip the project's hooks or checks.

Use a branch or worktree for a risky alternative. It isolates files only: databases, ports and running services are still shared.

## Be careful with

Reset, discard, force push, merge and publish can lose or expose work. Do them only when they were asked for, never for tidiness or because something is "already committed". If a Git command may have half-finished, look at the state before running it again.

Afterwards confirm what was actually recorded.
