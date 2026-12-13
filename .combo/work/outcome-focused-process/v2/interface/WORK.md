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
| How should .combo documents be authored and revised during discovery? | v2.8 candidate includes point-of-use gardening and preservation contrasts; consolidated historical review into current documentation, retained immutable source | Review DOCUMENTATION.md and agent-facing knowledge/specification; reconcile user decisions |
| How does existing generated index expose active work without churn? | Source review complete; proposed safe conditional root link to existing shelf; current direct route remains usable | Implement only within authorized packaging/compatibility work; test absent/present shelf, no content churn, schema-3 and handwritten protection; compiler unchanged |
| What document structure makes humans and cold agents understand design without redundant reads? | Mental-model and semantic-link cues authored; source-level contrast questions in DOCUMENTATION.md, native evidence missing | Compare cold-reader navigation and decision accuracy with matched source content |
| Are old method guarantees preserved and agent prompts concise? | Open; independent targeted audit possible | Compare actual prior methods and candidate; retain needed precision, remove duplicate cues |
| Native packaging/activation and actual outcome tests | Blocked on reviewed design and appropriate authority/environment | Isolated matched trials; no runtime install/merge implied |

Fog: actual native prompt behavior, human creative quality assessment, project-specific document growth, compatibility across host profiles. No claim of closure.
Next: audit prompt overlap and AX across current candidate, retaining exact old guarantees; then test cold-reader discovery/gardening with independent readers when authorized. Active-work root link has a scoped design proposal and test cases; no compiler change until compatible implementation is authorized. User may revise design.
Evidence: source-level comparison, verified existing inactive states and kind-specific differences, source-level compiler/navigation review, document consolidation, targeted gardening contrast audit and graph check only; prior test plans in [EVAL-PLAN.md](EVAL-PLAN.md). Current v2.8 edits are design candidate; no live Agent/installer/compiler tests.
