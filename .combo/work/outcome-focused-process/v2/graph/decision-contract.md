# Decision, attention and persistence contract v2.1

Design-only review candidate. The exact node/edge inventory is [graph.json](graph.json), rendered in [routes.md](routes.md). Runtime files are proposed paths; this workspace is not installed.

## One work owner, one governing question
Work owns the authorized outcome, outstanding results and dependencies. Focus owns a coherent current quality question, its relevant context and observation surface. Area PROCESS owns domain-specific progression. Leaf MD owns its local decision/action. Shared method returns a bounded answer; it never inherits the entire work. Environment methods own retrieval, persistence and recovery, not the creative or technical decision. No scheduler software, all-node runtime registry, mandatory status record, per-action phase classification or parallel agents.

## Exact bootstrap and control sequence
1. SKILL.md checks latest request and authority. Unrelated/simple work stays native; hard stop stops immediately. Managed first entry or unknown/stale project owner: environment/project.md reads .combo/INDEX.md, actual root/worktree and relevant canonical owners. It returns to SKILL, not to a new lifecycle.
2. SKILL sees whether the request actually continues existing work. If so and recovery is needed, continuity.md reads the selected work record, relevant accepted intent and actual artifacts/revision, rechecks current authority, reconciles unknown side effects before retry. If actual frontier still valid, resume known method directly (focus.md only when preparation needed); if stale, work.md revises affected frontier. If the request is new, do not blindly resume another active project.
3. Clear bounded request: direct known leaf or area PROCESS.md, using only needed context and evidence. Example exact approved implementation -> engineering/implementation.md. No work.md/focus.md just to satisfy diagrams. Otherwise work.md frames meaningful results and chooses the first ready question. intent.md only for consequential unresolved scope/intent, not facts.
4. work.md schedules, then focus.md prepares the active episode. focus.md selects the matching area PROCESS.md, obtains relevant actual baseline and missing knowledge; accepted cross-area constraints stay visible. If no coordination needed, SKILL can call focus directly. The area starts at its first unsettled result, not always at its first file.
5. During an episode, leaf methods directly follow conditional links. A hop retains parent question; result, evidence, limits and affected constraints return to the actual caller. No compulsory call to core/focus for each hop. If called locally, stop at caller's requested result; do not follow the leaf's forward progression into unauthorized new work. Keep current question and actual observation channel until a reason to transfer.
6. At a meaningful result or blocking finding, area PROCESS returns to focus.md if used. Focus reconciles changed result against whole work, dependent decisions and retained constraints. If same question still benefits from local refinement, continue in the current method. If missing material evidence, evidence.md acquires only what is missing. If different governing question is now needed, material dependency changed or premise invalidated, transfer to work.md. Direct bounded paths can finish at their local verified result without a synthetic focus-return ritual.
7. work.md updates the affected frontier, reopens only decisions/results/evidence whose dependencies lost support, selects next ready focus or finishes. When no independent authorized work remains, record precise blocker and report; no forced all-area pass. User pause/cancel/hard stop obey latest authority; hard stop forbids checkpoint, cleanup and retro. Delivery only if actually requested and authorized.

## Focus scheduling: decision order, not score formula
At a real planning boundary, compare outstanding results:
- Must honor requested scope, settled intent, binding safety/security/accessibility, dependency and authority constraints.
- Prefer resolving the prerequisite with highest consequence for dependent work. A cheap uncertainty probe can precede a major build.
- Among ready results, choose the one with material upside for the requested quality, risk of expensive rework if deferred, user priority and feasible cost. Preserve creative whole composition and playable loop as valid units; do not split into files to maximize apparent progress.
- If one quality question spans multiple areas inseparably, keep one focus and hop to supporting methods; transfer only when the governing question changes substantially.
- No fixed product -> UX -> creative -> engineering sequence, no numeric focus weights, no compulsory per-area quota. E.g. broad expressive portfolio: direction/whole before many components; unfamiliar game: playable dynamics before content scale; locked design: mechanism first; research-only: inquiry only.

| Observation | Decision / next MD |
|---|---|
| Same question, useful next local action | Stay in current leaf; no core reread |
| Bounded missing knowledge, tool, cause or empirical evidence | Direct shared/expertise, capability, diagnosis or experiment; return to actual caller |
| Actual artifact lacks local craft, direction and whole are sound | creative/craft.md, keep direction |
| Whole structure weak, local polish cannot help | creative/composition.md; if thesis contradicted, creative/direction.md |
| Current prototype exposes failure of intended dynamics | experience/gameplay.md, revise hypothesis; do not mask with effects |
| Current result sufficiently good and another meaningful result is ready | core/focus -> core/work -> next focus -> appropriate area PROCESS |
| Major prerequisite demands a coherent separate episode | Same transfer path; retain previous unresolved question as frontier, resume later |
| Accepted scope/contract changed or a dependency falsified | core/work + core/intent/shared/specification as needed; invalidate affected evidence only |
| Material human-owned tradeoff unresolved | core/intent -> shared/grilling; continue independent authorized work if possible |
| Actual result satisfies scope, evidence sufficient | Finish; do not chase generic quality perfection |
| Repeated attempts without new evidence, improved artifact or changed question | Stop repeating; diagnose cause, reframe, transfer or report limits |

## Context contract
Current governing question and desired result; actual artifact/baseline and observation channel; relevant accepted intent/constraints and freedom; local method and only required expertise; evidence/exit and optional parent return. This is a working mental frame, not an obligatory form. Reuse still-grounded context, refresh stale evidence and inspect actual state. Logical release of old method does not delete transcript. Use host-supported compaction/new session only if valuable and recoverable; never claim unavailable context control. For creative/game/UX work actual artifact or play evidence must be the right surface; no DOM/test/proxy substitution for human judgment. Independent advisor/evaluator only if materially justified.

## .combo I/O matrix
Proposed next profile root INDEX.md is a small semantic map including active work. Existing compiler-owned root cannot be edited by hand; migration must preserve existing source records, hashes, consumers and rollback. Reuse project-native canonical owners and work tracker. Paths below are examples, not mandated folders.

| Event | Reader / writer | Record or source | Read/write rule |
|---|---|---|---|
| First managed entry or unknown/stale project owner | environment/project.md | .combo/INDEX.md, actual root/worktree | Read once, follow narrow routes; read-only no bootstrap |
| New/retired active work or changed route | work.md -> environment/project.md | INDEX.md or current index generator | Write only under authority to expose existing work/owner; not every task |
| Resume, interruption, uncertain effect | continuity.md | selected WORK.md, accepted intent, actual revision/artifacts | Read, reconcile current authority, actual effects, stale claims; never retry blindly |
| Need decision-relevant accepted constraint | intent.md or knowledge.md | canonical spec/GDD/Art Bible/contract | Read applicable sections; no duplicate authority |
| New focus, existing context insufficient | focus.md -> knowledge.md; active method inspects actual artifact | relevant wiki, contract, capability/evidence/source | Read only missing or materially changed information |
| Settled material user/delegated direction | intent.md | canonical accepted intent/design owner | Write before dependent work; draft/hypothesis not accepted |
| Consequential contract reviewed/authorized | specification.md | existing binding spec owner | Write approved scope/revision/authority; keep previous baseline until superseded |
| Material hypothesis, candidate comparison, open result | active method / work.md | active work record; actual artifact/evidence refs | Persist only if needed for next decision or costly recovery; proposals remain provisional |
| Grounded reusable discovery/changed mechanism | active method -> knowledge.md | canonical project wiki/knowledge | Admit only future-useful grounded claim, source, applicability and limits; reconcile stale claims |
| Demonstrated reusable operation | capability.md | capability/tool docs; project index if route new | Write invocation, conditions, actual evidence and limits; not every tool trial |
| Meaningful local or integrated evidence | evidence.md / actual probe owner | actual artifact/test/run or scoped pointer | Preserve claim, revision/dirty input, conditions, observation and limits as useful |
| Focus transfer or material frontier/contract change | work.md | one existing work record | Update active question, method, remaining results/dependencies, evidence pointers, next action; mark affected stale only |
| Costly interruption, approved renewal, coherent Git checkpoint | continuity.md / git.md | same work record and actual Git/artifacts | Preserve only recoverable material state; no secret or routine logs; hard stop forbids writes |
| Finish/partial/blocker | work.md or direct current owner | work record, root route if lifecycle changes, relevant canonical owners | Record actual obligations and scope; retire transient state when durable claims safe |

### Work record example (not compulsory schema)
Outcome and scope; accepted-intent links; actual branch/revision and artifact pointers; current focus question and method; settled result and relevant evidence/limits; coarse frontier; provisional hypotheses and next decision; optional local caller return point when loss costly. Status and authority are distinct. Candidate A rejected for a reason only if that rationale will change future decisions. Store actual renders/playable prototypes in their legitimate artifact owner, not massive base64 or chat transcripts in .combo.

## Loop and ownership guards
- Local caller scope narrows the callee: engineering/design called from gameplay for feasibility returns mechanism finding, not a whole implementation progression; direction called from engineering returns direction, not craft. Re-entering an active method on the same unresolved question cannot invoke itself again via another file; return the gap, use evidence, or transfer once.
- Search generates concepts, experiment produces comparable observations, direction decides, composition owns whole relations, craft owns actual refinement. Evidence owns claim validation, not endless redesign. Diagnosis returns causal finding; repair belongs to authorized causal owner.
- Work owns scheduling/invalidation, focus owns preparation/episode integration. Area methods own local progress. Neither core file is a recurring dispatcher. Core work and continuity write the same record, not competing ledgers.
- Intent and specification share canonical authority without duplicates: intent records settled purpose/direction/freedom; specification handles material reviewable contracts. A local specification hop needing intent asks the bounded choice and returns; no spec->intent->spec recursion.
- Knowledge is advisory unless the source contract establishes authority. Git commit, test pass, model critique, candidate or saved note do not grant approval. No hidden profile installation, publishing, permission changes or multi-agent default.
