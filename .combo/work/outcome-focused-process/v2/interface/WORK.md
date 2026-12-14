# Active work: Combo Adaptive Focus redesign

Status: active design review, not accepted runtime. Current candidate v2.11 (v2.10 graph with instruction wording renovated). This is the mutable continuation owner for this effort; [INDEX.md](INDEX.md) provides stable design navigation. Check actual branch and latest user request before writing. Main/runtime/installer unchanged by this effort.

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
| How should .combo documents be authored and revised during discovery? | v2.8 documentation design retained; v2.9 reduces common prompt overlap, keeps point-of-use gardening and preservation contrasts; consolidated historical review into current documentation, retained immutable source | Review DOCUMENTATION.md and agent-facing knowledge/specification; reconcile user decisions |
| How does existing generated index expose active work without churn? | Source review complete; proposed safe conditional root link to existing shelf; current direct route remains usable | Implement only within authorized packaging/compatibility work; test absent/present shelf, no content churn, schema-3 and handwritten protection; compiler unchanged |
| What document structure makes humans and cold agents understand design without redundant reads? | Mental-model and semantic-link cues authored; source-level contrast questions in DOCUMENTATION.md, native evidence missing | Compare cold-reader navigation and decision accuracy with matched source content |
| Are old method guarantees preserved and agent prompts concise? | v2.9 targeted audit and v2.10 decision-local compaction complete. Seven common-path owners shortened, same 263 edges; specialist depth retained. Full semantic parity and native behavior not established | Review remaining old method guarantees and activation/route behavior; use native tests rather than further speculative instructions |
| Do agent-facing instructions trigger the intended behavior? | v2.11 rewrote POLICY and all core/environment/shared/area pages as observable trigger → action → done-when with project examples; POLICY gained a "When you see → read" trigger list; rework-only depth ported (intake, onboarding, git table, capture forensics, visual parity, cross-boundary risk, inquiry business, learning modes). All 263 v2.10 edges preserved; 14 new edges and node IN (shared/intake.md) added to graph. Prompt footprint grew (~16.6k → ~19.4k words; POLICY 213 → ~600). Native activation not tested | Run one real project task on the candidate and observe which pages the agent opens before committing |
| Native packaging/activation and actual outcome tests | Blocked on reviewed design and appropriate authority/environment | Isolated matched trials; no runtime install/merge implied |

Fog: actual native prompt behavior, human creative quality assessment, project-specific document growth, compatibility across host profiles. No claim of closure.
Next: complete remaining legacy semantic parity and prepare an isolated packaging/behavior validation plan with actual authority. Do not add new concepts without a demonstrated problem. Review current candidate and user decisions; no install/merge or compiler change implied.
Evidence: source-level comparison, verified existing inactive states and kind-specific differences, source-level compiler/navigation review, document consolidation, targeted gardening contrast audit, v2.9 complete source link/wording check and v2.10 changed-owner link/wording recheck, prompt footprint and source desk comparison only; prior test plans in [EVAL-PLAN.md](EVAL-PLAN.md). v2.11: scripted check of all 277 graph edges against source links, relative links/anchors, reachability from SKILL.md, 166-point mechanism checklist; no live Agent/installer/compiler tests.
