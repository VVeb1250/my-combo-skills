# Active work: Combo Adaptive Focus redesign

Status: v2.12 hybrid candidate synced with `focus/` (merges PR #27 observable-trigger voice with PR #28 Choice Map, decision-local routing and specialist depth; authorized by user to merge into `main` and update local Claude/Codex/Antigravity installs). v2.13 (rules from complaints, state per part) is a source-level candidate on top of it, not installed. This is the mutable continuation owner for this effort; [INDEX.md](INDEX.md) provides stable design navigation.

## Destination and scope
Improve Combo so an agent develops the right understanding, discovers important uncertainties, uses relevant capabilities and retains material decisions across sessions with low AX overhead. Focus on shared understanding and project documents, not a fixed workflow for all projects.

User-established direction: Storm Passage is a reference for solving focus issues, NOT a one-shot support or interaction-count requirement. Process model, ownership and graph may change as useful; persist material design work.

## Current decisions and supporting owners
- [Current architecture](DESIGN.md): quality-driver-first, decision-relative sufficiency and dependency-aware grilling/wayfinding; historical rationale linked there.
- [Living documentation](DOCUMENTATION.md): proposed mental-model authoring, semantic navigation, reconciliation, gardening and authority contract building on existing accepted project ecosystem. Use existing specs/knowledge/native owners; work map holds open questions and pointers.
- [Current agent-facing instructions](skills/combo/SKILL.md) and [graph](graph.json): v2.13 candidate, byte-identical to `focus/`.

## Current frontier
| Question | Status / prerequisite | Resolution |
|---|---|---|
| How should .combo documents be authored and revised during discovery? | v2.8 documentation design retained; v2.9 reduces common prompt overlap, keeps point-of-use gardening and preservation contrasts; consolidated historical review into current documentation, retained immutable source | Review DOCUMENTATION.md and agent-facing knowledge/specification; reconcile user decisions |
| How does existing generated index expose active work without churn? | Source review complete; proposed safe conditional root link to existing shelf; current direct route remains usable | Implement only within authorized packaging/compatibility work; test absent/present shelf, no content churn, schema-3 and handwritten protection; compiler unchanged |
| What document structure makes humans and cold agents understand design without redundant reads? | Mental-model and semantic-link cues authored; source-level contrast questions in DOCUMENTATION.md, native evidence missing | Compare cold-reader navigation and decision accuracy with matched source content |
| Are old method guarantees preserved and agent prompts concise? | v2.12 hybrid combines PR #27 observable triggers, compact POLICY, zero-hop SKILL guardrails, Thai trigger cues and Wrong/Right contrasts with PR #28 Choice Map (no forced 3-line form), decision-local links, ownership separation, `shared/intake.md`, dedicated `environment/onboarding.md`, and 100% specialist depth in `techniques/` (reformatted for scannability). Graph updated to 61 nodes / 292 edges | Validate actual native behavior on real tasks instead of speculative prompt edits |
| Do agent-facing instructions trigger the intended behavior? | Source-level checks complete (54/54 parity, 258 links, 0 broken, 53/53 reachability, 247/247 file edges). Live agent behavioral comparison (old vs hybrid) still pending | Run matched real project tasks across Claude, Codex and Antigravity and observe opened pages and outcomes |
| Can the user see which parts are draft, safe to build on or final, and does a complaint fix the rule instead of the spot? | v2.13 written in `shared/specification.md`, `core/work.md`, `core/evidence.md` and their callers. [RTS map draft](examples/rts-map-rules.md) applies it on paper; the user has not confirmed its new rules | User reads the draft and checks a map against it; then run the [complaint cases](EVAL-PLAN.md#complaints-and-visible-state) |
| Native packaging/activation and actual outcome tests | Local install updated for Claude, Codex and Antigravity with rollback backup; matched behavioral eval still pending | Isolated matched trials measuring actual activation, user-choice handling and verification quality |

Fog: actual native prompt behavior across models, human creative quality assessment, project-specific document growth. No claim of behavioral proof until measured.
Next: run real project tasks on the installed v2.12 hybrid and observe whether agents open the intended pages before committing and verify as users would.
Evidence: v2.12 scripted validation of all 54 markdown files (byte-for-byte parity between `focus/` and `v2/interface/`), all 258 relative links and anchors, 53/53 reachability from `SKILL.md`, 61 nodes / 292 edges (`graph.json` == embedded `explorer.html`), and local host install verification with disposable rollback rehearsal. Live behavioral improvement remains unverified.
