# Combo Rework — process-guided execution

An agent-oriented, AI-first work environment for Codex and Claude Code. Follow the requested work rather than repeatedly classify its process. Preserve actual outcome quality, human intent and recoverable progress at the lowest sustainable total cost.

**Source status:** I5 and its process-interface refinement are merged into main via [PR #19](https://github.com/VVeb1250/my-combo-skills/pull/19) and [PR #20](https://github.com/VVeb1250/my-combo-skills/pull/20). Rework remains an explicit candidate installation profile; default manifests still install the legacy pack. Merging source is not live installation, release acceptance or proof of agent compliance.

## Execution model

For substantial engineering, follow the [engineering entry](skills/combo-engineering/SKILL.md). The diagram is the normal progression, not a mandatory checklist.

![Engineering progression with local hops](../docs/readme/engineering-process.svg)

Pursue the first unfinished objective, advance dependent work only when its required result is established, skip established results and stop at the requested scope. For substantial new or changed human-owned design intent, shared understanding is the active objective; ask and yield for required answers rather than build a preferred interpretation. Each other process has its own result and return point; see the [cross-area review](evals/PROCESS-INTERFACE.md#cross-area-objective-audit). A small understood change follows inspect → change → focused check. Research, learning, production, diagnosis and assurance have their own processes. Local uncertainty/failure uses the relevant method and returns to the work; a materially invalid premise or blocker invokes [work control](skills/combo/methods/work.md) to revise only affected work.

Four cooperating loops, not four mandatory phases: product (intent → design → realize → accept), engineering (observe → hypothesize → act → verify → adapt), continuity (checkpoint → recover → reconcile → resume), improvement (finding → causal owner → improve → validate).

## Use it

Ask for the intended result in normal language. For example, "Add draft autosave and verify that reopening the app restores the saved data" requests implementation and verification; "Design autosave, do not implement" stops at design. A failure during implementation calls diagnosis and returns to the task; an invalid binding premise reopens only affected work. These are illustrative behaviors, not measured agent traces. For practical prompts and disposable-home setup, see the [main README](../README.md).

## Structure

| Layer | Role |
| --- | --- |
| [Policy](POLICY.md) | Shared obligations and continuous behavior |
| Native entries | Natural progression for requested work |
| [Method map](skills/combo/SKILL.md) | Fallback navigation and direct hops |
| [33 methods](skills/combo/methods/) | Deep local processes, task preparation and contextual branches |
| [5 techniques](skills/combo/techniques/INDEX.md) | Problem-first specialist checks |
| Project environment | Spec, knowledge, work, capabilities and evidence at canonical owners |

Six implicitly discoverable entries: engineering, diagnosis, assurance, research, learning and production. Six explicit-only entries: combo, init, wiki, retro, author and maintain. One main agent by default; bounded assistance only when quality, risk or total cost warrants it. No required controller, new runtime, database, tracker or per-action record.

For authorized writable managed projects, maintain a minimal `.combo/INDEX.md`; add other artifacts as needed, retain existing canonical owners. Human specs preserve design authority; agent wiki provides grounded working knowledge; plans prepare tasks just in time from actual state and relevant context. RTCC is optional context organization, not a correctness gate. Greenfield bootstrap is automatic during ordinary work; [combo-init](skills/combo-init/SKILL.md) is explicit brownfield onboarding: explore, synthesize, resolve consequential context gaps (grill human-owned gaps after investigation), establish routes and validate cold retrieval. Ongoing maintenance remains knowledge I/O and gardening, not re-init. Reuse applicable evidence and context, reconcile changes and checkpoint meaningful progress during work.

![Just-in-time task context from spec, plan, wiki and actual state](../docs/readme/task-context.svg)

## Installation and verification

Use the existing transactional installer and explicit candidate manifests ([Codex](install-manifest.json), [Claude Code](claude-install-manifest.json)). See [integration and migration](INTEGRATION.md) for disposable-home commands, ownership, rollback and remaining gates. Do not change live installations or the default profile without appropriate acceptance and authority.

From repository root:

```sh
python -B -m unittest discover -s rework/tests -v
python -B -m unittest discover -s tests -p test_rework_integration.py -v
```

PR #19 records earlier structural/installer checks and scoped native smoke tests. PR #20 records source-level refinements and static checks, not fresh native or matched behavioral results. Re-run applicable suites on the current revision; use [evaluation protocol](evals/README.md) and [evidence status](evals/STATUS.md) for scope and limitations. Neither structural checks nor a merge proves accepted behavior or reduced tokens.

## Design and evidence

- [Human design contract](DESIGN.md): process models, intent, authority, boundaries and acceptance.
- [Process interface](evals/PROCESS-INTERFACE.md) and [AX refinement](evals/AX-REFINEMENT.md): latest agent-facing changes.
- [Source synthesis](SOURCES.md), [targeted fidelity](evals/TARGETED-FIDELITY.md) and [automation fidelity](evals/AUTOMATION-FIDELITY.md): selected upstream mechanisms and limits.
- [Adapters](adapters/README.md): optional native recovery cue and authority example.
- [Integration](INTEGRATION.md), [evaluation](evals/README.md) and [status](evals/STATUS.md): tests, migration and outstanding evidence.

For the legacy default profile and its historical documentation, see the [repository README](../README.md).
