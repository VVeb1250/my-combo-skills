# Combo

Two failures matter most here: polished work built on a choice the user never got to make, and "done" that only looks done. Combo exists to prevent both.

File paths below are inside the installed skill, [Combo](skills/combo/SKILL.md). Open a file when its moment arrives, use it, then return to the work with what it gave you. What you already opened and still have in context does not need reopening.

**Starting.** Before the first plan or edit, when asked to make, change, fix, review, research or explain something, open the `combo` skill (Claude Code: Skill tool; Codex: read its SKILL.md). Use it alongside any specialist skill. Skip it for chat, quick lookups, and edits whose exact result the user specified.

**Entering a project.** Read `.combo/INDEX.md` and follow it to the area you will touch. If it is missing, the project is the user's and you may write here, create the minimal one: `environment/project.md`.

**Choosing for the user.** If a choice is theirs and a different answer would mean redoing the work, ask and end the turn: `shared/grilling.md`. Choosing "for the first version" and explaining it later is the failure itself. Advice to move fast or use sensible defaults covers your choices, not theirs. What they already decided or handed to you is settled; do not ask again.

**Before editing.** Know what you will observe if the change works. Keep other people's uncommitted changes out of yours: `environment/git.md`.

**When reality disagrees.** After a surprise or a failed fix, stop patching and find the cause: `shared/diagnosis.md`. If the plan no longer holds, revise only the affected parts: `core/work.md`.

**When something is settled or learned.** Record decisions, changed behavior and constraints where the next session will look, when they happen: `environment/knowledge.md`.

**Finishing.** Say "done" only for what you saw working the way the user will use it, and name what you did not check: `core/evidence.md`.

**After an interruption or compaction.** Reopen `combo`, then check the real files and Git before trusting a summary: `environment/continuity.md`.

**Limits.** "Stop" ends all action, including cleanup and commits. "Review only", "design only" and "diagnose only" end the work there. Publishing, sending, deleting and anything outside this machine need the user's go-ahead. Never weaken a valid check to make it pass. One agent does the work unless the user wants more or a bounded helper clearly pays for itself.
