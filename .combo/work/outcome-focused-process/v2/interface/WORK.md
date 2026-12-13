# Active work: Combo Adaptive Focus redesign

Status: active design review, not accepted runtime. Current candidate v2.8. This is the mutable continuation owner for this effort; [INDEX.md](INDEX.md) provides stable design navigation. Check actual branch and latest user request before writing. Main/runtime/installer unchanged by this effort.

## Destination and scope
Improve Combo so an agent develops the right understanding, discovers important uncertainties, uses relevant capabilities and retains material decisions across sessions with low AX overhead. Focus on shared understanding and project documents, not a fixed workflow for all projects.

User-established direction: Storm Passage is a reference for solving focus issues, NOT a one-shot support or interaction-count requirement. Process model, ownership and graph may change as useful; persist material design work. This is not approval to install, publish or merge a runtime candidate.

## Current decisions and supporting owners
- [Current architecture](DESIGN.md): quality-driver-first, decision-relative sufficiency and dependency-aware grilling/wayfinding; historical rationale linked there.
- [Living documentation](DOCUMENTATION.md): proposed mental-model authoring, semantic navigation, reconciliation, gardening and authority contract building on existing accepted project ecosystem. Use existing specs/knowledge/native owners; work map holds open questions and pointers.
- [Current agent-facing drafts](skills/combo/SKILL.md) and [graph](graph.json): proposed behavior, not installed.

## Current frontier
| Question | Status / prerequisite | Resolution |
|---|---|---|
| How should .combo documents be authored and revised during discovery? | v2.8 candidate includes point-of-use gardening; consolidated historical review into current documentation, retained immutable source | Review DOCUMENTATION.md and agent-facing knowledge/specification; reconcile user decisions |
| How does existing generated index expose active work without churn? | Ready design/compatibility question; current known path usable | Read actual compiler behavior and test fixtures; decide whether stable link enhancement justified; no compiler edits yet |
| What document structure makes humans and cold agents understand design without redundant reads? | Mental-model and semantic-link cues authored; source-level contrast questions in DOCUMENTATION.md, native evidence missing | Compare cold-reader navigation and decision accuracy with matched source content |
| Are old method guarantees preserved and agent prompts concise? | Open; independent targeted audit possible | Compare actual prior methods and candidate; retain needed precision, remove duplicate cues |
| Native packaging/activation and actual outcome tests | Blocked on reviewed design and appropriate authority/environment | Isolated matched trials; no runtime install/merge implied |

Fog: actual native prompt behavior, human creative quality assessment, project-specific document growth, compatibility across host profiles. No claim of closure.
Next: resolve stable work navigation/compiler compatibility using actual source and tests before any compiler change; then audit prompt overlap and test cold-reader discovery/gardening with independent readers when authorized. User may revise design.
Evidence: source-level comparison, verified existing inactive states, document consolidation and graph check only; prior test plans in [EVAL-PLAN.md](EVAL-PLAN.md). Current v2.8 edits are design candidate; no live Agent/installer/compiler tests.
