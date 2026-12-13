# v2.5 | Context sufficiency, decision frontier and durable understanding

**Historical design/audit snapshot.** For the reconciled current candidate, see [DESIGN.md](DESIGN.md); active work is [WORK.md](WORK.md). Counts, roles and next actions in this record describe its own revision.


Status: design-only; not installed, approved runtime or empirically tested. User requested continued adaptive focus design, specifically preventing premature decisions and grounding context sufficiency in Matt Pocock's grill-me/wayfinder and .combo. Previous candidate: v2.4 at 8c817e2c9cf4e148879727148148f269e67af698.

**Later scope correction (v2.6):** Storm Passage and one-shot are references for the focus problem, not a Combo support requirement or optimization goal. See [Living project documentation](DOCUMENTATION.md). The example below is a sparse ambitious brief, not an interaction-count target.

## Source review (2026-12-13)
Read upstream primary SKILL.md files:
- [grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md): explicit entry delegates to grilling.
- [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md): dependency-aware interview rounds, ready frontier, recommended answers, facts researched by agent, decisions answered by human, confirmation of shared understanding.
- [grill-with-docs](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md): combines interview and domain-modeling.
- [wayfinder](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md): broad initial exploration, low-resolution durable map of decision questions and blockers, distinguish imprecise in-scope fog from precise tickets and exclusions; resolve ready questions and grow map from discoveries; planning by default.
- [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md): clarify language through concrete cases and actual code; update canonical vocabulary as understanding crystallizes; selective decision rationale.
Sources motivate design adaptation, not measured agent gains. Do not assume upstream behavior or exact wording is immutable. No dependency on Matt's skills or issue tracker.

## Central correction
Context sufficiency is not a global confidence level or an empty known question list. It is justification relative to the next commitment. Challenge the initial interpretation and scan consequential space before committing; a rich context can already suffice but length does not establish it. A cheap reversible probe can proceed with a provisional delegated decision; an irreversible or expensive dependent commitment needs stronger grounding. Unknown future detail may stay fog. No universal readiness form, numeric score, full decision tree or mandatory interview.

Useful reasoning cues (not required output): What would make this result miss intent despite apparently working? Which materially different plausible interpretation or approach exists? What unverified premise or unconsidered domain possibility would change our next decision? Which prerequisites must be resolved now? What observation could disconfirm the choice, and is recovery proportionate? What is outside scope? Use actual artifact, existing records and external evidence where warranted. Stop when additional context is unlikely to change the next justified decision enough to pay for its cost; don't confuse that with proof of total understanding.

## Division of responsibility
- SKILL: latest scope/authority, read relevant .combo context and actual state; direct bounded action or conditional focus; explicit grilling has a direct route and precedes build.
- focus: breadth-first discovery of quality drivers, relationships and material uncertainty; construct sufficient decision context. Wayfinding if map needed; domain-modeling if semantics matter; expertise/capability/probe as appropriate. Does not own scheduling or human approval.
- intent: separate facts, hypotheses, delegated choices, and human-owned tradeoffs; invoke grilling for real human decision frontier or explicit request.
- grilling: ask dependency-ready human-owned questions with recommendation; actual human responses, reconcile and expand frontier; explicit mode requires shared understanding confirmation before acting. Ordinary work asks only the consequential human-owned subset, preserving delegated freedom. Ground facts and terminology before questioning. Persist material answers as they settle.
- wayfinding: only large/deeply uncertain evolving decision space; low-resolution destination map, decision pointers, sharp open/blocked questions, fog and exclusions; resolve next question via existing methods, update dependencies and map. No mandatory tickets, subagents, external tracker, one-session limit or new owner.
- work: owns both decision and realization frontier, integrates results, allows independent authorized ready work while blocked questions remain, invalidates affected decisions/evidence only.
- domain-modeling: actual language/behavior/intent contrasts; ground and update canonical meanings, no invented facts.
- continuity/knowledge: restore decision context and pending questions, not generic task status. Use existing canonical owners. No duplicate approval or re-interview of grounded settled answers.

## Persistence and navigation
Use existing WORK.md or existing project tracker as map if justified. Root index routes to it; root changes only when discoverability changes. Map stores concise gists/links to actual settled decisions, sharp open questions with prerequisites and decision owner/resolution type, fog, exclusions, relevant artifact and evidence pointers, next ready question. Accepted intent at canonical spec/design owner; grounded domain knowledge at its own owner; hypotheses and open questions in work; actual evidence at artifacts. Save significant resolutions, new fog/edges and dependent invalidation as they occur when recovery matters. Do not batch all writes until end, and do not record every thought. No write after hard stop. No duplicate decision document or required new folder.

## Desk traces and negative controls (proposed, not executed)
| Scenario | Expected | Reject |
|---|---|---|
| Sparse ambitious brief | SK -> F if consequential context missing; broad scan of quality and failure, known project context, KS/CA/EX when useful. Agent resolves delegated choices, builds coherent probe or actual result, re-evaluates. | Automatic full interview, first familiar approach, mandatory spec or blueprint |
| Rich Storm Passage-like brief | Recover actual context; test only consequential assumption/authority, direct realization where sufficient. | Repeat all research because task is complex, lock advisory algorithms |
| Explicit grill-me | SK -> GR, retrieve relevant records, independent ready questions with recommendations, actual human rounds, persist decisions at canonical owner, confirm shared understanding before acting. | Agent answers human questions, asks dependent questions prematurely, assumes silence = approval |
| Complex multi-session RTS generation design | W/F -> WF if map useful; destination and boundary, sharp questions (e.g. terrain/water ownership and playability dependencies), blocked descendants, coarse fog (specific assets before structural choice). Resolve ready issue via DM/KS/EX/I, update work; no speculative tickets. | Huge implementation plan before decisions, repeat old questions, choose new phase only by name |
| Known save bug | SK -> EI, causal diagnosis if necessary; preserve scope and actual checks. | Mandatory focus scan, grilling, map or long discovery |
| Unresolved major human preference | I/GR asks one or ready round with consequences; block dependent irreversible decision. Independent work can continue if authorized; pending preferences not approved. | Premature assumption, blocking unrelated work, auto execution after explicit grill |
| Reversible expressive exploration | Agent chooses provisional direction under delegated freedom, creates faithful candidate, observes integrated quality. | Require user approval for every artistic detail; treat draft as accepted |
| Resume mid-round | CO -> work map and canonical relevant owner/evidence -> outstanding ready question, not another interview. If parent answer changed, invalidate affected descendants only. | Assume old pending answer was resolved, duplicate decisions, reopen all work |
| Unknown source or tool | State limit; use feasible alternative/probe or block dependent commitment. | Invent source/measurement, claim complete understanding |

## Evaluation extension
Compare v2.4 and v2.5 with matched model/harness/tool access and equivalent briefs. Inject ambiguity with meaningful contrasting interpretations, hidden existing accepted decision, coupled quality driver, dependent questions, and meaningful late evidence; negative controls rich brief, bounded repair, delegated reversible choice and explicit grilling. Observe actual premature commitments and resulting rework, useful context retrieval, fact-vs-human decision routing, duplicate questions, blocked dependency violation, actual artifact quality, time/tokens and recoverability. Measure actual outcomes, not map completeness or count of questions. Explicit grilling test must contain real human replies or clearly labeled controlled script, not model role-play as approval. No native runs.

## Static status
The two authored-source commits changed nine existing runtime MD drafts and refreshed graph and explorer. 52 file nodes, 59 total nodes, 255 explicit edges; checked 65 relative links in edited MDs against graph in both directions, no mismatched pairs during generation. Final explorer embedded graph equality checked. Full historical parity and final full-graph link audit, browser rendering, installer, compiler and native activation/quality tests remain pending. No active runtime/main edits. Next: compress and test readiness cues and map behavior in controlled isolated trials; revise if actual overhead exceeds benefit.
