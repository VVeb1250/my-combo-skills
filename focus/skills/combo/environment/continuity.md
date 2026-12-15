# Continuity: pick up where the work really is

**Use when:** resuming earlier work, context was compacted or interrupted, an operation's outcome is uncertain, or you are about to lose state that would cost time to rebuild.
**Skip when:** you are in one continuous session with full live state and no risky transition ahead. **Nothing here runs after a hard stop.**

## Do

### When resuming or recovering

A summary tells you where to look; it does not tell you what is true.

1. **Check the latest request and authority first.** Confirm whether the user is continuing this work, pausing, cancelling, changing scope, or saying stop.
2. **Read the canonical records.** Read `.combo/work/<work>/WORK.md` for work state (if you do not know which work record, check the active-work shelf in `.combo/INDEX.md` or the project's tracker). When accepted scope matters, read `.combo/specs/` or the project's canonical design/spec/GDD/Art Bible. A stale index, speculative note, or ticked box does not prove current state or authority.
3. **Check reality before acting.** Inspect `Actual artifacts / tests / evidence / Git`: root, branch, revision, staged/unstaged/untracked changes, running or pending operations, and anything already sent or published. Separate your changes from other people's.
   - If a side effect (send, deploy, write, API call) may or may not have happened, inspect its destination before retrying. Prefer idempotent target-state checks; block an unsafe retry. Sending twice is often worse than not sending.
4. **Resume from the next open step.** Read only its prerequisites; do not restart or re-ask settled choices. For interrupted grilling, recover settled answers, the current round, and pending questions — an unanswered question stays unanswered (silence or a summary that skips it is not an answer).
5. **Re-orient only what broke:**
   - You have the state but lack why the next step matters, or old context is crowding it → [focus](../core/focus.md): refresh only what is missing.
   - Goal, scope, dependency, or the actual frontier changed → [work](../core/work.md): reconcile only affected parts.

### When saving a checkpoint

Save when losing state would hurt: a decision settled, something real was discovered, a strong candidate exists, a dependency shifted, a risky step is next, or an interruption is ahead.

- When writing is authorized, update the same `.combo/work/<work>/WORK.md` (never a second ledger) with:
  - current question, method, actual state (branch, files, what was seen working), references, and active constraints;
  - load-bearing quality drivers, domain relationships, and why the remaining work is shaped this way (so the next session does not rebuild a generic checklist);
  - provisional hypotheses, best candidate so far, and useful rejected reasons;
  - for mapped discovery: pointers to settled decisions, sharp and blocked questions, fog, exclusions, and the next ready question;
  - next action and what it returns to.
- Link accepted intent and knowledge at their owners; skip conversation transcripts and per-action logs.
- Clean set of your own changes worth pinning → [git](git.md): return the commit reference or the reason not to commit.
- Before handing off, verify someone with only the files can reach the next question from stable navigation without this chat.

### Interrupts and context transitions

- **Question from user:** not a cancellation — answer it and keep the work.
- **Deferral ("later"):** keeps the obligation open. **Scope change:** supersedes only what it touches.
- **Pause:** checkpoint only if writing is authorized. **Cancel:** stop the affected work. **Hard stop ("stop"):** stop everything immediately — no checkpoint, no cleanup, no commit.
- **Continue vs. compact vs. fresh session:** stay in session while live reasoning helps. Compact or start fresh only when the host supports it and state is recoverable on disk. You cannot erase history by instruction; when unsupported, restate a short refreshed focus. A portable handoff is the smallest recoverable bridge and warns the recipient to recheck moving state. Never promise lossless recovery or rely on hooks.

## Example

- **Wrong:** trust a compaction summary that says "design approved, email sent", re-run the send script, and build the next screen.
- **Right:** check `.combo/work/<work>/WORK.md`, `.combo/specs/`, `git status`, and the outbound log first — see the user's approval question was never answered and the email was already sent once — skip resending and surface the open question.

## Done when

- **Resuming:** you return the verified real state, any open questions or conflicts found, and the single next justified action.
- **Checkpointing:** `.combo/work/<work>/WORK.md` (and an owned commit via [git](git.md), if authorized) holds enough for a cold reader to continue without this chat.
