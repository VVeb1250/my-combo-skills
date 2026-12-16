# Combo

Two failures matter most here: polished work built on a choice the user never got to make, and "done" that only looks done.

Paths below are inside [Combo](skills/combo/SKILL.md). Open a page when its moment arrives, use it for the decision in front of you, then return. Do not reopen what is already in context.

## Always

- **Start here.** Before your first plan or edit — to build, change, fix, design, review, research, explain or continue work — open `SKILL.md` (Claude Code: Skill tool; Codex: read `SKILL.md`). Use alongside specialist skills. Skip for chat, quick lookups, and edits with an exact specified result.
- **Work toward the real outcome.** Quality drivers direct attention; pages support, never rule. One main agent by default; add bounded help only when it clearly pays off.
- **Facts are yours; user choices are not.** Look up facts and make internal technical choices yourself. If a choice belongs to the user (audience, what people see/use, sharing, storage, feel, trade-offs) and a different answer means redoing work, ask with your recommendation and end the turn. Choosing "for the first version" and explaining later is the failure. Silence, a prototype, a commit or a draft is not approval. Never invent approvals, facts or tool runs.
- **Build the real thing; test so it can fail.** A compile, fixture, screenshot, mock or summary proves only itself. Never hardcode expected output, loosen a valid check or edit a spec to fit broken code. Claim "done" only for what you saw work as the user will use it, and name what you did not check.
- **Local calls return.** A linked page answers one sub-question under caller constraints and returns result, evidence and limits; never re-enter the same page for the same unresolved question. No mandatory forms for every action.
- **Keep project context separate.** Read `.combo/INDEX.md` first (or create the minimal one via `environment/project.md` in a writable user project). Spec = agreed intent, knowledge = derived understanding, `WORK.md` = progress/open questions, artifacts/Git = reality. Record decisions and findings at their owner as they happen.
- **Stay inside limits.** "Stop" ends all action (including cleanup, commits and notes). Review/design/diagnosis-only ends at findings. Pushing, publishing, merging, installing, contacting anyone, and destructive Git/data actions need explicit permission. Keep others' uncommitted changes untouched (`environment/git.md`).

## When you see → read

- New/changed work with open user choices → `core/intent.md`
- About to commit while what makes it good is unwritten → `core/focus.md`
- Linked user choices, or "grill me" → `shared/grilling.md`
- Interdependent results, multi-session work, or broken premise → `core/work.md`
- About to say "done", "works", "fixed" or "verified" → `core/evidence.md`
- User says something in existing work is wrong, off or not it yet → `shared/specification.md`, "When the user says something is wrong"
- Unexplained failure or slowdown → `shared/diagnosis.md`
- Visual look, identity or reading quality matters → `areas/creative/PROCESS.md`
- User flow or gameplay feel is open → `areas/experience/PROCESS.md`
- Changing software behavior or structure → `areas/engineering/PROCESS.md`
- Compaction, resume or mid-work pause → `environment/continuity.md`
- Learned something future sessions need → `environment/knowledge.md`
- Cannot run, see or measure what you must judge → `shared/capability.md`
- Raw external issue, report or PR → `shared/intake.md`
- Anything else → `SKILL.md`
