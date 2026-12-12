# Conditional method hops and entry boundaries

Status: design-only candidate. Not executable policy. Existing method paths are relative to rework/skills/combo/. Proposed area paths are marked *. The table is a human design review surface; do not load it as a runtime router. Runtime links belong beside the condition in the source method or native entry. Avoid reciprocal unconditional links.

## Entry boundary (native discovery design)
| Request and unresolved outcome | Candidate primary entry | Why not the others |
|---|---|---|
| Build or repair specified software behavior | combo-engineering | Mechanism is the primary problem; UX/creative only if implicated |
| Create an expressive artifact or creative-led website | combo-production | Artifact direction/craft is the primary problem even if code is used |
| Design/refine substantive human interaction or gameplay | combo-experience* | Scenario/playable experience is the primary problem, not just rendering or coding |
| Find whether a problem, value proposition or solution is justified | combo-research | Evidence and decision are the deliverable |
| Diagnose a known symptom or verify a claim | combo-diagnose / combo-assurance | Requested scope determines diagnosis vs proof, no automatic repair |
| Teach/learn | combo-learning | Understanding is the requested result |
For mixed requests with no established direction, begin with the first consequential uncertainty that blocks meaningful realization, not the largest file count. Choose the progression once; local hops do not reactivate native entries. A request to build a game can begin experience if gameplay is unresolved, engineering if the gameplay contract is ready, production if the request is to produce a visual/audio artifact. Explicit entry invocation does not override authority or settled intent. Host may load multiple matching skills; evaluate descriptions and disambiguation in native trials. Compare new experience entry with a no-new-entry variant before accepting.

## Directed conditional links
| Caller (parent retains objective) | Condition | Callee | Return/result |
|---|---|---|---|
| combo-engineering Understand/Design | intended workflow or human control unresolved | areas/experience/interaction-design.md* | scenario and interaction decision/limits; resume mechanism design |
| combo-engineering Understand/Design | intended gameplay dynamics unresolved | areas/experience/game-design.md* | playable hypothesis or settled design; resume mechanism design or bounded prototype |
| combo-engineering Understand/Design | expressive direction affects implementation | areas/creative/art-direction.md* | coherent direction + relevant constraints |
| methods/design.md | domain meaning materially uncertain | methods/domain-modeling.md | grounded semantics/invariants |
| methods/design.md | consequential mechanism/experience hypothesis cannot be settled by reasoning | methods/experiment.md | empirical result, candidate and limits; resume design |
| methods/production.md | expressive direction open | areas/creative/art-direction.md* | direction/candidate; resume production |
| methods/production.md | actual artifact quality below intent | areas/creative/craft.md* | refined artifact/evidence; resume production |
| methods/production.md | scenario/interaction uncertain | areas/experience/interaction-design.md* | scenario/interaction decisions; resume production |
| methods/production.md | working software behavior required | methods/design.md or implementation.md | actual behavior, not screenshot proxy |
| areas/creative/art-direction.md* | uncertain competing directions or fixation | methods/experiment.md (candidate comparison) | structurally different externalized options; choose/reframe direction |
| areas/creative/craft.md* | concept/direction contradicted | areas/creative/art-direction.md* | revised direction if authorized; return to craft, or work.md if material dependent work changes |
| areas/creative/craft.md* | gap is specialist craft or ability to inspect | methods/expertise.md or capability.md respectively | applicable technique or faithful observation; return to craft |
| areas/experience/interaction-design.md* | problem is visual hierarchy/expressive conflict | areas/creative/craft.md* or art-direction.md* | coherent visual alternative; return to scenario |
| areas/experience/interaction-design.md* | value premise unsupported | areas/product/discovery.md* | evidence/decision, or work.md if premise fails |
| areas/experience/game-design.md* | gameplay dynamics or feel uncertain | methods/experiment.md | playable probe, observed behavior, limits; return to game design |
| areas/experience/game-design.md* | rendering/feedback craft or implementation mechanism needs work | areas/creative/craft.md* or methods/design.md / implementation.md | bounded candidate or real behavior; return to playable experience |
| areas/product/discovery.md* | missing factual / stakeholder evidence | methods/research.md / stakeholder.md | grounded evidence or limitation; return to assumption |
| areas/product/discovery.md* | solution viability / feasibility / usability materially uncertain | methods/experiment.md; relevant experience/engineering method if design needed | discriminating result; decision |
| methods/planning.md | next task not ready | responsible area method / alignment / specification / experiment | resolved prerequisite or blocked frontier; prepare next valid task |
| methods/implementation.md | observed technical failure | methods/diagnosis.md | supported causal finding; repair within scope |
| methods/implementation.md | qualitative deficit after actual realization | corresponding experience or creative method | bounded improvement or hypothesis; if material design change use work.md |
| methods/diagnosis.md | causal evidence missing | methods/experiment.md / capability.md / expertise.md | discriminating observation, faithful operation or applicable knowledge |
| methods/assurance.md | claim lacks matching evidence | relevant verification, capability or specialist method | claim-scoped evidence or explicit limit; no repair outside authority |
| Any meaningful work | expertise gap changes decision | methods/expertise.md | usable knowledge/practice with applicability, not all skills |
| Any meaningful work | observation/creation operation missing | methods/capability.md | faithful operation; parent resumes |
| Any meaningful work | consequential human-owned choice or change of scope | methods/alignment.md, grilling.md if needed; work.md for affected frontier | authority/decision or blocker; preserve valid work |
| Any meaningful work | meaningful session transition or interruption | methods/continuity.md -> wiki/git/ecosystem when needed | recoverable checkpoint, reconciled next action; hard stop forbids writes |

## No loop ownership conflicts
- experiment.md owns empirical probe and candidate comparison; caller owns interpretation/selection in its quality context. It does not autonomously restart design.
- craft.md owns perception and expressive quality refinement, not global acceptance; assurance.md owns verification/claim reporting, not repeated creative production.
- planning.md owns ready frontier and coordination; a local method owns its own work loop. Do not create a second plan for every hop.
- diagnosis.md owns causal finding when failure is unexplained; area method may recognize a simple quality deficit directly without invoking diagnosis.
- work.md only when earlier premise/dependency/authority changes materially, not on ordinary refinement.
- spec is accepted intent and material design contracts, not a lock on unresolved experiments. Record provisional hypotheses in active work; preserve decision on settlement.
- A method return should carry the result, observed evidence/limits and material changed constraints. No separate artifact required if current context suffices. Parent resumes; do not continue a callee's entire lifecycle just because it has more links.
- Cycles are legal only as evidence-driven refinement, unresolved hypothesis or material invalidation. Repeating the same action with no new evidence, changed question or improvement is a signal to stop/refocus. Preserve the best candidate and honest remaining obligation instead of unbounded polish.
