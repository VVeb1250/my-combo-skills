# Authored interface routes v2.13

Review inventory, not runtime router. Local calls return to actual caller. Read only decision-relevant links. See [INDEX](INDEX.md).

## POL | POLICY.md (profile root)

Host invariants only; authority, actual outcome, single agent

- START → SK (SKILL.md): Explicit invocation or relevant substantial managed work. Start or resume; unrelated simple requests remain native.

## SK | SKILL.md

Native bootstrap, direct action, resume and conditional decision context

- HOP → PR (environment/project.md): Managed root or owner unknown. Ground root and canonical routes.
- HOP → CO (environment/continuity.md): Continuing work with uncertain context or effects. Recover actual state and resume current question.
- HOP → I (core/intent.md): Consequential human choice or authority unclear after grounding. Resolve choice or blocker.
- FORWARD → W (core/work.md): Interdependent results or evolving work. Coordinate; obtain focus locally as needed.
- DIRECT → PP (areas/product/PROCESS.md): Value, adoption or viability. Ground next value decision.
- DIRECT → CP (areas/creative/PROCESS.md): Expression, identity or composition. Develop expressive result.
- DIRECT → XP (areas/experience/PROCESS.md): Interaction or playable experience. Develop scenario or playable result.
- DIRECT → EP (areas/engineering/PROCESS.md): Software behavior or structure. Realize technical result.
- DIRECT → QP (areas/inquiry/PROCESS.md): Factual question or grounded decision. Investigate and synthesize evidence.
- DIRECT → LP (areas/learning/PROCESS.md): Understanding or transfer. Teach or practice the concept.
- DIRECT → EI (areas/engineering/implementation.md): Known behavior and mechanism; edit authorized. Implement and verify.
- DIRECT → CF (areas/creative/craft.md): Settled direction and composition; artifact revision. Inspect and refine affected craft.
- DIRECT → XI (areas/experience/interaction.md): Known interaction scenario needs bounded revision. Observe and refine.
- DIRECT → XG (areas/experience/gameplay.md): Known gameplay question within delegated scope. Observe play and tune.
- DIRECT → DX (shared/diagnosis.md): Diagnosis-only of observed symptom. Return cause and limits; no repair.
- DIRECT → E (core/evidence.md): Review or verification-only. Return supported findings; no repair.
- DIRECT → KN (environment/knowledge.md): Wiki or knowledge work. Retrieve or reconcile authorized owner.
- DIRECT → IM (environment/improvement.md): Retro, improvement or skill authoring. Address relevant process cause.
- DIRECT → MA (environment/maintenance.md): Install, migration or rollback. Verify authorized host change.
- DIRECT → DE (shared/delivery.md): Handoff or publication. Verify authority and actual delivery.
- EXIT → END (Stop / report): Scope satisfied, stop or no authorized progress. Report actual results and limits; no implied delivery.
- HOP → F (core/focus.md): Consequential decision ungrounded; no coordinator needed. Construct decision context and return.
- DIRECT → GR (shared/grilling.md): Grill or stress-test shared design. Resolve ready human choices; confirm understanding before acting.
- DIRECT → SP (shared/specification.md): Reviewable specification or contract requested. Draft or amend within scope; no implied build.
- DIRECT → IN (shared/intake.md): A raw external issue, report or PR. Verify claim and readiness; no implementation.
- DIRECT → ON (environment/onboarding.md): Onboard an existing project (combo-init). Cold-tested project navigation and open questions; no product edits.
- DIRECT → SP (shared/specification.md): User says something in existing work is wrong, looks off or is not it yet; not an exact value, crash, error message or dead control. Return the rule it breaks before the first edit.

## W | core/work.md

Coordinate meaningful results and dependencies; selectively reconcile frontier

- FORWARD → PP (areas/product/PROCESS.md): Value, adoption or viability. Ground next value decision.
- FORWARD → CP (areas/creative/PROCESS.md): Expression, identity or composition. Develop expressive result.
- FORWARD → XP (areas/experience/PROCESS.md): Interaction or playable experience. Develop scenario or playable result.
- FORWARD → EP (areas/engineering/PROCESS.md): Software behavior or structure. Realize technical result.
- FORWARD → QP (areas/inquiry/PROCESS.md): Factual question or grounded decision. Investigate and synthesize evidence.
- FORWARD → LP (areas/learning/PROCESS.md): Understanding or transfer. Teach or practice the concept.
- HOP → F (core/focus.md): Quality drivers or approach ungrounded; or context interference costly. Develop or refresh decision context.
- HOP → I (core/intent.md): Material scope, intent, freedom or authority unresolved. Resolve choice or block dependent commitment.
- HOP → WF (shared/wayfinding.md): Large evolving question space needs a map. Return ready frontier and fog.
- HOP → E (core/evidence.md): Material acceptance claim lacks proof. Get missing claim-matching evidence.
- HOP → CO (environment/continuity.md): Costly interruption, focus transition or recovery. Checkpoint and recover same work.
- HOP → PR (environment/project.md): Work opens, retires or owner route changes. Expose canonical route.
- READ → RW (.combo/work/<work>/WORK.md): Frontier missing or stale. Read existing owner and reconcile actual state.
- WRITE → RW (.combo/work/<work>/WORK.md): Substantial new work or material decision, dependency, fog, transfer, blocker or finish. Update same map; no routine action log.
- EXIT → END (Stop / report): Scope satisfied, stop or no authorized progress. Report actual outcome, evidence and limits; no implied delivery.
- HOP → KN (environment/knowledge.md): Changed proposition may invalidate cross-document claims. Trace actual consumers and reconcile within scope.
- HOP → SP (shared/specification.md): Binding design change needed after a premise fails. Change waits for authorization through specification.

## F | core/focus.md

Discover quality drivers and resolve decision-relative context gaps

- HOP → KN (environment/knowledge.md): Missing or stale project understanding affects decision. Read narrow owner and actual sources.
- HOP → I (core/intent.md): Accepted constraints or authority unclear. Resolve consequential choice.
- READ → RA (Actual artifacts / tests / evidence / Git): Baseline or observation not grounded. Inspect actual artifact/state.
- HOP → CO (environment/continuity.md): Costly context loss or authorized renewal. Checkpoint recoverable state.
- TRANSFER → W (core/work.md): Governing objective/dependency changes without active coordinating caller. Coordinate affected results; otherwise return to caller.
- HOP → KS (shared/expertise.md): Knowledge gap or quality opportunity changes approach. Find applicable principles, alternatives and limits.
- HOP → CA (shared/capability.md): Underused/missing operation could improve creation, observation or fidelity. Validate proportionate operation.
- HOP → EX (shared/experiment.md): Consequential hypothesis or alternative needs observation. Return discriminating probe evidence.
- READ → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Relevant accepted intent not grounded. Read applicable canonical sections.
- WRITE → RW (.combo/work/<work>/WORK.md): Driver, hypothesis or decision context costly to reconstruct. Retain in existing work with status and owner pointers.
- HOP → KN (environment/knowledge.md): Reusable grounded relationship or validated lesson. Preserve at knowledge owner.
- HOP → WF (shared/wayfinding.md): Questions/dependencies exceed useful working context. Map frontier and fog; return next question.
- HOP → DM (shared/domain-modeling.md): Ambiguous domain meaning or relationship. Ground semantics and contrasting cases.

## I | core/intent.md

Resolve purpose, authority and freedom; separate inferred quality hypotheses from binding intent

- HOP → QP (areas/inquiry/PROCESS.md): Factual uncertainty changes interpretation. Ground evidence; no lookup questions to user.
- HOP → ST (shared/stakeholder.md): Knowledge held by another stakeholder. Obtain actual answer or gap.
- HOP → GR (shared/grilling.md): Structured human-owned frontier or explicit grill. Obtain decisions or blocked dependencies.
- HOP → DM (shared/domain-modeling.md): Domain meaning/boundary changes intent. Ground semantics and scenarios.
- HOP → SP (shared/specification.md): Material reviewable binding design needed; not already a local spec call. Prepare contract; no same-question recursion.
- READ → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Existing intent affects decision. Read accepted scope and revision.
- WRITE → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Material intent or freedom settled within authority. Write canonical design before dependent work.
- HOP → EX (shared/experiment.md): Words are not enough to compare user-facing options. Labelled comparison options; building only one preferred option is not a comparison.

## E | core/evidence.md

Claim-matching evidence, integrated quality and causal feedback

- READ → RA (Actual artifacts / tests / evidence / Git): Claim needs actual revision, artifact, result or prior evidence. Read primary state and applicable evidence.
- HOP → TR (techniques/runtime-verification.md): Repeatable real user path/state observation needed. Use actual runtime; return observations and limits.
- HOP → TV (techniques/spatial-verification.md): Spatial geometry/contact/motion is consequential. Inspect actual spatial surfaces and contrast cases.
- HOP → TF (techniques/formal-verification.md): Invariant needs proof beyond examples. Scoped proof; model assumptions not runtime proof.
- HOP → TB (techniques/benchmark.md): Measured performance/cost comparison matters. Comparable measurement.
- HOP → TE (techniques/evaluation-validity.md): Evaluation metric, leakage or comparison validity uncertain. Establish valid evaluation design.
- HOP → CA (shared/capability.md): Required surface is unavailable or costly to observe faithfully. Acquire actual observation capability.
- HOP → DX (shared/diagnosis.md): Unexplained contradiction needs causal finding. Return cause/limits; authorized owner repairs.
- WRITE → RA (Actual artifacts / tests / evidence / Git): Consequential new evidence needed later. Preserve claim, subject/revision, conditions, actual observation and limits.

## PP | areas/product/PROCESS.md

Product discovery: opportunity, critical assumption and value decision

- HOP → ST (shared/stakeholder.md): Need actual stakeholder evidence. Ground observed behavior or explicitly missing data.
- HOP → QP (areas/inquiry/PROCESS.md): Factual/market/domain question changes assumption. Return primary evidence and applicability.
- HOP → EX (shared/experiment.md): Critical assumption needs empirical probe. Observe a bounded test; interpret here.
- HOP → XI (areas/experience/interaction.md): Bounded usability uncertainty affects value. Return interaction finding, not whole experience lifecycle.
- HOP → ED (areas/engineering/design.md): Bounded feasibility question affects value. Return feasible mechanism/constraint, not build.
- HOP → I (core/intent.md): Human-owned product tradeoff unresolved. Resolve decision or blocker.
- HOP → KN (environment/knowledge.md): Grounded reusable domain finding would matter later. Preserve evidence with limits.
- TRANSFER → W (core/work.md): Material premise invalidated or substantive new result is needed in coordinated work. Return product decision and affected frontier.
- WRITE → RW (.combo/work/<work>/WORK.md): A material opportunity hypothesis, critical assumption or value finding affects future decisions. Write to existing work or draft with source, uncertainty and next decision; do not claim approval.

## CP | areas/creative/PROCESS.md

Optional expressive-quality working map; keep coupled domain/interaction relationships

- FORWARD → CD (areas/creative/direction.md): Expressive direction unresolved or actual evidence undermines it. Establish meaningful thesis.
- FORWARD → CC (areas/creative/composition.md): Direction sufficient but whole relations unresolved. Create coherent whole candidate.
- FORWARD → CF (areas/creative/craft.md): Direction and whole established or local revision requested. Realize, inspect and refine actual artifact.
- HOP → QP (areas/inquiry/PROCESS.md): Material content/factual uncertainty changes communication. Ground claims.
- HOP → KS (shared/expertise.md): Specific medium practice or domain insight could materially improve the current expressive result. Find applicable guidance or quality opportunity.
- HOP → E (core/evidence.md): Material artifact fidelity or integrated claim needs additional evidence. Get scoped proof or report human judgment pending.
- TRANSFER → W (core/work.md): A substantial different governing objective is ready and coordinated work needs a new focus. Return to existing work owner with result and constraints; if no coordination needed finish locally.
- HOP → CA (shared/capability.md): A missing or underused creation or perception operation materially affects intended quality. Acquire or use a proportionate operation for the next meaningful candidate.

## CD | areas/creative/direction.md

Subject-grounded identity and expressive thesis

- HOP → CS (areas/creative/search.md): Underdetermined direction, first-candidate fixation or shallow alternatives. Explore genuinely different concepts and return rationale.
- HOP → I (core/intent.md): Binding reference conflict or consequential human-owned taste choice. Resolve within actual authority.
- FORWARD → CC (areas/creative/composition.md): Direction is coherent and whole composition is the assigned next result here, not owned by caller. Externalize the whole; otherwise return direction.
- HOP → KN (environment/knowledge.md): Material grounded expressive lesson is useful in future. Preserve evidence/limits; not a universal style rule.
- WRITE → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Material direction is already authorized or a delegated decision is settled. Write at canonical design owner before dependent work; human taste approval remains separate.
- WRITE → RW (.combo/work/<work>/WORK.md): Direction still provisional but important to next session or decision. Retain hypothesis, candidate references and next question in existing work.

## CS | areas/creative/search.md

Explore distinct organizing principles; escape fixation

- HOP → EX (shared/experiment.md): Real candidates are needed to distinguish competing ideas. Produce comparable evidence; selection remains with creative caller.
- HOP → KS (shared/expertise.md): A specific unfamiliar medium or reference gap restricts search. Ground practical stimulus and applicability.

## CC | areas/creative/composition.md

Whole-first structure, hierarchy, relationships

- HOP → CS (areas/creative/search.md): Structural options are superficial or need a different organizing principle. Explore alternatives without abandoning settled constraints.
- HOP → EX (shared/experiment.md): Materially different layouts/sequences require actual comparison. Compare faithful whole candidates.
- REVISIT → CD (areas/creative/direction.md): Actual composition contradicts the expressive premise. Reframe affected direction, respecting authority.
- FORWARD → CF (areas/creative/craft.md): Whole coherent and detailed realization assigned here, not owned by caller. Refine actual craft; otherwise return whole candidate.
- WRITE → RW (.combo/work/<work>/WORK.md): Whole candidate or rejected alternative has load-bearing implications or expensive recovery. Preserve artifact pointer, rationale, limitations and next question in current work.
- HOP → TL (techniques/visual-layout.md): A 2D composition or layout requires focused visual construction or diagnosis. Use real content and whole arrangement; return candidate/finding.
- HOP → TC (techniques/spatial-craft.md): A spatial or 3D composition requires focused form, massing or camera work. Use actual blockout/views; return spatial candidate.

## CF | areas/creative/craft.md

Realize and refine medium-specific quality; grounded critique

- REVISIT → CC (areas/creative/composition.md): Whole relationships or hierarchy cause the deficit. Correct whole before detail; return when useful.
- REVISIT → CD (areas/creative/direction.md): Actual evidence undermines expressive thesis. Reframe only affected direction.
- HOP → KS (shared/expertise.md): Specific craft or critique knowledge is missing beyond an available directly linked technique. Find applicable expert practice, not generic design advice.
- HOP → CA (shared/capability.md): Cannot create or perceive actual artifact faithfully. Acquire native tool or faithful observation.
- HOP → XI (areas/experience/interaction.md): Bounded interaction/discoverability issue blocks expressive result. Return actual scenario finding.
- HOP → EI (areas/engineering/implementation.md): Bounded working mechanism is necessary for current artifact/probe and authorized. Implement and observe real behavior; return to craft.
- HOP → E (core/evidence.md): Required visual parity, functional or human claim lacks evidence. Obtain scoped proof or state limit.
- WRITE → RA (Actual artifacts / tests / evidence / Git): Consequential craft comparison or artifact observation is needed for later acceptance. Preserve actual render/playback/revision and scoped limits; no synthetic score.
- HOP → TL (techniques/visual-layout.md): Type, grouping, hierarchy or layout treatment is the dominant 2D craft problem. Improve the actual visual relation, compare at relevant scale.
- HOP → TT (techniques/temporal-craft.md): Motion, editing, feedback timing or sequence is the dominant craft problem. Inspect actual playback and refine the responsible temporal relation.
- HOP → TC (techniques/spatial-craft.md): Form, material, lighting or spatial composition is the dominant craft problem. Inspect relevant actual views and refine spatial relations.

## XP | areas/experience/PROCESS.md

Optional human/player-experience working map; keep coupled experience drivers

- FORWARD → XI (areas/experience/interaction.md): Human workflow, mental model, action/feedback or recovery is the governing question. Use scenario-based design.
- FORWARD → XG (areas/experience/gameplay.md): Player dynamics, meaningful choices, game feel or playable experience is the governing question. Use playcentric design.
- HOP → E (core/evidence.md): Actual interaction/play claim requires matching verification. Get scoped evidence; human validation distinct.
- TRANSFER → W (core/work.md): Substantial new outcome or invalid premise needs coordination. Transfer with actual evidence and affected constraints.

## XI | areas/experience/interaction.md

Mental model, scenario, action/feedback/recovery

- HOP → EX (shared/experiment.md): Uncertain interaction model requires a prototype or discriminating test. Observe the actual scenario.
- HOP → TR (techniques/runtime-verification.md): Need repeatable actual path/state/recovery walkthrough. Drive actual interface; inspect relevant user-visible channel.
- HOP → CF (areas/creative/craft.md): Bounded visual hierarchy or feedback deficit causes scenario failure. Refine actual artifact while preserving scenario.
- HOP → ED (areas/engineering/design.md): Bounded mechanism or feasibility issue affects interaction. Return design constraint or option.
- HOP → PP (areas/product/PROCESS.md): Value premise rather than interface may be wrong; bounded question. Ground assumption; substantial change transfers through work.
- HOP → KS (shared/expertise.md): Specific interaction/accessibility domain expertise missing. Acquire applicable guidance.
- HOP → E (core/evidence.md): Claim requires additional accessibility, behavior or human evidence. Obtain appropriate proof or state limits.
- WRITE → RW (.combo/work/<work>/WORK.md): Interaction hypothesis, material walkthrough result or unresolved human validation affects later work. Preserve actual scenario/evidence and provisional status in existing work.

## XG | areas/experience/gameplay.md

Player fantasy, dynamics, choices, game feel

- HOP → EX (shared/experiment.md): Dynamics, economy, balance or feel hypothesis needs empirical playable probe. Observe real play or simulation; interpret here.
- HOP → ED (areas/engineering/design.md): Bounded mechanism feasibility blocks probe. Return mechanism or constraints.
- HOP → EI (areas/engineering/implementation.md): Minimal actual playable implementation needed and authorized. Create faithful probe, not production by default.
- HOP → CF (areas/creative/craft.md): Visual/audio/motion craft required for faithful feel or readability. Refine feedback, then return to gameplay question.
- HOP → KS (shared/expertise.md): Specialist game/domain practice missing. Find applicable knowledge, not a generic mechanic list.
- HOP → I (core/intent.md): Changing binding pillars or consequential human-owned tradeoff. Resolve scope and authority.
- HOP → E (core/evidence.md): Actual play or behavior claim needs scoped evidence. Distinguish simulation, playthrough and human enjoyment.
- WRITE → RW (.combo/work/<work>/WORK.md): Playable hypothesis, tuning observation or meaningful candidate affects future play/design decisions. Preserve actual prototype, accepted pillars pointer, conditions and unresolved judgment.
- HOP → TG (techniques/game-feel.md): The playable question specifically concerns responsiveness, physicality, feedback or intention support. Isolate and tune actual feel-related cause; return to gameplay.

## EP | areas/engineering/PROCESS.md

Actual software behavior progression

- FORWARD → ED (areas/engineering/design.md): Mechanism, responsibilities, interface or structural design unresolved. Establish real mechanism.
- FORWARD → EI (areas/engineering/implementation.md): Contract and mechanism sufficiently established; construction authorized. Implement and observe.
- FORWARD → EA (areas/engineering/architecture.md): Architecture survey requested or substantial cross-module friction. Trace actual structural ownership.
- FORWARD → EG (areas/engineering/gardening.md): Authorized maintenance with valid behavior pinned. Make justified structural change.
- HOP → E (core/evidence.md): Material acceptance or integrated behavior proof missing. Get actual evidence.
- TRANSFER → W (core/work.md): New governing quality question or materially invalidated dependency. Reconcile affected work only.

## ED | areas/engineering/design.md

Mechanisms, responsibilities, interfaces, invariants

- HOP → DM (shared/domain-modeling.md): Domain meaning/relationships determine mechanism. Ground semantics, not invented fields.
- HOP → KS (shared/expertise.md): Technical/domain knowledge gap changes design. Acquire applicable practice.
- HOP → EX (shared/experiment.md): Feasibility or actual mechanism uncertain. Discriminating probe.
- HOP → SP (shared/specification.md): Consequential binding design/contract or authorized change needed. Reviewable contract; unresolved blocks dependent realization.
- HOP → XI (areas/experience/interaction.md): Bounded intended interaction question. Return scenario decision.
- HOP → XG (areas/experience/gameplay.md): Bounded gameplay behavior question. Return playable hypothesis or decision.
- HOP → CD (areas/creative/direction.md): Bounded expressive requirement changes mechanism. Return direction constraint.
- HOP → TM (techniques/contract-migration.md): Versioned callers or persistent state require migration design. Establish transition, compatibility, recovery.
- FORWARD → EI (areas/engineering/implementation.md): Mechanism ready and authorized build assigned here, not owned by caller. Realize actual behavior; otherwise return design.
- WRITE → RW (.combo/work/<work>/WORK.md): Consequential mechanism design remains a draft or has material open gaps. Preserve draft decision and next question in existing work/design owner.

## EI | areas/engineering/implementation.md

Implement and check real behavioral slices

- HOP → ED (areas/engineering/design.md): Necessary mechanism or ownership remains unresolved. Resolve bounded design before dependent build.
- HOP → DX (shared/diagnosis.md): Unexplained failure, regression or plausible shortcut. Return causal finding; repair at actual owner.
- HOP → EX (shared/experiment.md): Mechanism feasibility or emergent behavior needs probe. Observe real outcome.
- HOP → EG (areas/engineering/gardening.md): Owned obsolete complexity impedes real mechanism. Perform justified cleanup preserving valid behavior.
- HOP → E (core/evidence.md): Consequential public/independent evidence missing. Claim-matching evidence; do not weaken valid gate.
- HOP → GI (environment/git.md): Meaningful coherent checkpoint or risky isolation is authorized. Preserve actual state.
- HOP → KN (environment/knowledge.md): Established mechanism, failure mode or ownership changed materially. Reconcile canonical project knowledge.
- TRANSFER → W (core/work.md): Earlier binding premise/dependency invalidated. Reopen affected work and evidence only.
- WRITE → RA (Actual artifacts / tests / evidence / Git): Consequential independent observation or behavior verification needed for later work. Preserve real scoped evidence, revision and applicable conditions.
- READ → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Slice must keep existing rules. Rules from the canonical design govern the slice.

## EG | areas/engineering/gardening.md

Remove disproven/obsolete owned complexity, preserve behavior

- HOP → EA (areas/engineering/architecture.md): Cross-module ownership/dependency friction not yet understood. Survey only the affected seam.
- HOP → ED (areas/engineering/design.md): Structural change needs consequential design decision. Ground mechanism/transition.
- HOP → E (core/evidence.md): Equivalence or affected behavior not established. Independent proof and actual caller checks.

## EA | areas/engineering/architecture.md

Survey ownership/locality/seams across modules

- FORWARD → ED (areas/engineering/design.md): Evidence supports a scoped intervention and further design assigned here within authority. Design responsible mechanism; otherwise return findings.
- HOP → TM (techniques/contract-migration.md): Independent deployed callers or persistent data create migration risk. Ground transition constraints.
- HOP → E (core/evidence.md): Structural safety claim needs discriminating proof. Verify actual dependency risk.

## QP | areas/inquiry/PROCESS.md

Question, evidence, competing explanations, synthesis

- HOP → KS (shared/expertise.md): Specific expert practice or specialized knowledge gap. Retrieve applicable guidance.
- HOP → ST (shared/stakeholder.md): Evidence held by stakeholder. Actual answer or limitation.
- HOP → DM (shared/domain-modeling.md): Domain semantics undermine interpretation. Ground terms and relationships.
- HOP → EX (shared/experiment.md): Available sources cannot resolve an empirical question and probe authorized. Observe actual result.
- HOP → KN (environment/knowledge.md): Grounded reusable result matters to later work. Persist source, applicability and limits.

## LP | areas/learning/PROCESS.md

Teach, practice, transfer; adapt to learner

- HOP → KS (shared/expertise.md): Specific pedagogy or topic knowledge missing. Find applicable expert practice.
- HOP → QP (areas/inquiry/PROCESS.md): Factual claim or mechanism needs grounding. Return evidence-backed explanation.
- HOP → CF (areas/creative/craft.md): Bounded teaching artifact needs expressive/visual craft. Refine actual artifact without losing learning goal.
- TRANSFER → W (core/work.md): Substantial separate artifact/experience result needed. Coordinate next focus within requested scope.

## EX | shared/experiment.md

Faithful bounded probe or candidate comparison

- HOP → CA (shared/capability.md): Cannot create or observe faithful probe. Acquire actual operation.
- HOP → GI (environment/git.md): Risky candidate or competing implementations need isolation. Preserve owned baseline and side-effect isolation.
- HOP → EI (areas/engineering/implementation.md): Probe requires bounded real mechanism and authorized construction. Create actual prototype; return, not production progression.
- HOP → TB (techniques/benchmark.md): Comparable measured performance/cost is consequential. Run valid measurement.
- HOP → TE (techniques/evaluation-validity.md): Comparator/criteria or metric validity uncertain. Repair evaluation design.
- WRITE → RA (Actual artifacts / tests / evidence / Git): Consequential experiment evidence needed later. Persist actual observation and references, conditions and limits.

## DX | shared/diagnosis.md

Causal finding without repair ownership

- HOP → EX (shared/experiment.md): Competing causes need discriminating probe. Observe real difference.
- HOP → CA (shared/capability.md): Actual failure cannot be faithfully observed. Acquire observation channel.
- HOP → KS (shared/expertise.md): Specialist causal knowledge needed. Find applicable method.
- HOP → E (core/evidence.md): Failure may be in verifier or claim. Compare independent expectation and real surface.
- HOP → TS (techniques/state-lifetime.md): Symptom involves conflicting state, races, cancellation, resource lifetime or invalid transitions. Trace actual writer/owner and adversarial ordering.
- HOP → TQ (techniques/query-diagnosis.md): Slow operation may arise from database round trips, query execution or data distribution. Trace actual callers and compare faithful plans/measurements.
- HOP → SP (shared/specification.md): Result runs but looks or behaves wrong and no written rule says how it should. Return one sentence to check against.

## SP | shared/specification.md

Reviewable material design/contract and authority

- HOP → I (core/intent.md): Material human-owned intent or authority unresolved. Resolve bounded choice; if caller is intent, do not recurse on same question.
- HOP → ED (areas/engineering/design.md): Consequential mechanism missing. Return bounded mechanism design.
- HOP → XI (areas/experience/interaction.md): Consequential scenario unresolved. Return bounded interaction decision.
- HOP → XG (areas/experience/gameplay.md): Consequential gameplay behavior unresolved. Return hypothesis or settled decision.
- HOP → CD (areas/creative/direction.md): Expressive direction gap changes contract. Return bounded direction.
- HOP → EX (shared/experiment.md): Feasibility or quality uncertain. Return actual evidence; hypothesis remains provisional.
- WRITE → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Consequential design accepted/authorized. Write canonical binding scope, freedom and authority before dependent production.
- TRANSFER → W (core/work.md): Authorized changed contract invalidates dependencies. Reconcile affected work; do not restart unaffected results.

## KS | shared/expertise.md

Acquire decision-relevant expertise for gap or quality opportunity

- HOP → KN (environment/knowledge.md): Existing project knowledge might answer the decision or opportunity. Read narrow canonical owner.
- HOP → TI (techniques/INDEX.md): Problem-specific technique exists but exact path unknown. Select relevant leaf only.
- HOP → QP (areas/inquiry/PROCESS.md): External evidence or factual uncertainty requires inquiry. Ground sources and applicability.
- HOP → CA (shared/capability.md): Useful improvement requires actual creation/observation rather than more knowledge. Find faithful operation.

## CA | shared/capability.md

Discover or utilize proportionate operations improving fidelity, creation or observation

- READ → RC (.combo/capabilities/ or existing tool docs): Project may already have applicable capability. Read existing invocation and limitations.
- HOP → TR (techniques/runtime-verification.md): Actual user path/state needs repeatable driver and runtime method is not already handling the question. Establish faithful runtime capability or scoped observation.
- HOP → E (core/evidence.md): Proxy/shortcut faithfulness uncertain. Validate claim against actual primary surface.
- HOP → TB (techniques/benchmark.md): Claimed measured cost/speed improvement. Compare equivalent accepted outcomes.
- WRITE → RC (.combo/capabilities/ or existing tool docs): Proven reusable operation materially helps future work. Write canonical capability with evidence, invocation and limitations.
- HOP → PR (environment/project.md): New durable capability route is not discoverable. Expose owner in existing navigation.

## DM | shared/domain-modeling.md

Ground and reconcile domain vocabulary and relationships against intent and reality

- HOP → ST (shared/stakeholder.md): Domain semantics require actual expert/stakeholder knowledge. Ground answer or gap.
- HOP → QP (areas/inquiry/PROCESS.md): External domain facts matter. Return evidence.
- HOP → KN (environment/knowledge.md): Grounded domain model will inform later work. Reconcile canonical knowledge.

## WF | shared/wayfinding.md

Map evolving decision space, fog and ready questions

- HOP → EX (shared/experiment.md): Discriminating empirical question. Return observed result.
- HOP → I (core/intent.md): Consequential human choice. Resolve or block dependency.
- HOP → KS (shared/expertise.md): Material knowledge gap. Find applicable expertise.
- HOP → CA (shared/capability.md): Operation prerequisite. Acquire faithful authorized capability.
- HOP → HA (shared/human-assisted.md): Human-only access/action prerequisite. State precise action and blocker.
- READ → RW (.combo/work/<work>/WORK.md): Existing map or frontier needed. Read selected work/tracker and relevant owner pointers.
- WRITE → RW (.combo/work/<work>/WORK.md): Material decision, new sharp question, changed fog/dependency or scope. Update same map and canonical pointers.

## ST | shared/stakeholder.md

Acquire knowledge held by others

- HOP → HA (shared/human-assisted.md): A human-only operation is truly required to obtain evidence. State precise prerequisite and actual result/blocker.

## GR | shared/grilling.md

Discover and resolve human-owned decision frontier with actual shared understanding

- HOP → KN (environment/knowledge.md): Existing project terms, decisions or evidence may answer or constrain questions. Read relevant owner and actual evidence before asking.
- HOP → DM (shared/domain-modeling.md): A term or relationship is ambiguous, changed or conflicts with project reality. Ground meaning and preserve agreed semantics.
- HOP → QP (areas/inquiry/PROCESS.md): A frontier question depends on facts the agent can investigate. Obtain evidence; do not ask user to provide lookup facts.
- HOP → EX (shared/experiment.md): Human-owned choice requires an actual comparison or prototype to be meaningful. Produce faithful bounded evidence; return for real human decision.
- WRITE → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Material human-owned decision actually settled within authority. Write canonical intent/decision owner, not an inferred approval.
- WRITE → RW (.combo/work/<work>/WORK.md): Unresolved frontier or significant answer costly to reconstruct. Update existing work map, dependency/status and canonical pointer.

## HA | shared/human-assisted.md

Human-only prerequisite

No explicit outgoing link; return to caller or stop.

## DE | shared/delivery.md

Authorized external handoff

- HOP → E (core/evidence.md): Material delivery claim or artifact fidelity not established. Acquire scoped evidence.
- READ → RA (Actual artifacts / tests / evidence / Git): Before delivery or retry. Inspect actual artifact, target and side-effect state.

## IN | shared/intake.md

Triage a raw external issue, report or PR into a verified disposition

- HOP → DX (shared/diagnosis.md): Reported defect needs reproduction. Reproduce or narrow cause before debating a fix.
- HOP → E (core/evidence.md): Proposed artifact or fix needs verification. Exercise it on the original surface, isolated if untrusted.
- HOP → I (core/intent.md): Owner's choice decides disposition. Resolve choice or block dependent disposition.
- HOP → ST (shared/stakeholder.md): Knowledge only the reporter or another person holds. Return questions or actual answers with limits.
- HOP → HA (shared/human-assisted.md): Human-only step for ready work. State precise action and blocker.
- TRANSFER → W (core/work.md): Agent-ready work with a brief. Coordinate as new work; intake itself does not implement.

## PR | environment/project.md

Orient/bootstrap and maintain semantic routes

- READ → RI (.combo/INDEX.md + active-work shelf or existing tracker): Managed entry or unknown/stale route. Read stable index/root; active shelf only for locating/recovering work.
- WRITE → RI (.combo/INDEX.md + active-work shelf or existing tracker): Authorized bootstrap, stable owner/route or active-work lifecycle change. Update relevant navigation owner only; never hand-edit generated views or reindex routine work.
- HOP → QP (areas/inquiry/PROCESS.md): Onboarding fact gap remains after exploration. Investigate the actual project and sources.
- HOP → EX (shared/experiment.md): Onboarding claim needs a probe. Discriminating observation.
- HOP → I (core/intent.md): User-owned gap survives onboarding investigation. Resolve or block dependent claims.
- HOP → GR (shared/grilling.md): Several interdependent user-owned onboarding gaps. Walk the decision tree with the user.
- HOP → WF (shared/wayfinding.md): Onboarding question space too large to hold. Map frontier and fog.
- HOP → KN (environment/knowledge.md): Retiring or moving records. Follow knowledge preservation rules.
- HOP → ON (environment/onboarding.md): User explicitly asks to onboard an existing project (combo-init). Full brownfield onboarding without bloating everyday orientation.

## ON | environment/onboarding.md

Onboard an existing project into navigable project docs without editing product code

- HOP → PR (environment/project.md): Expose existing docs and signposts in index. Minimal semantic routes pointing to existing owners.
- HOP → KN (environment/knowledge.md): Record confirmed project relationships or repair prior onboarding drift. Grounded knowledge entries keeping agreed/observed/unknown apart.
- HOP → F (core/focus.md): Do not yet know what drives quality or next decisions here. Drivers that matter for upcoming work.
- HOP → I (core/intent.md): Ambiguity can only be resolved by the user. Sorted choices and concrete questions to ask.
- HOP → GR (shared/grilling.md): Ask user multiple linked onboarding questions with concrete alternatives. User answers without building product code.
- HOP → EX (shared/experiment.md): A small probe or test run would settle how the repo behaves. Observed behavior.
- HOP → WF (shared/wayfinding.md): Open onboarding questions are too many and tangled to hold. Structured frontier and next ready question.
- HOP → EG (areas/engineering/gardening.md): Repair stale or tangled code-adjacent knowledge during re-onboarding. Targeted cleanup without starting over.
- HOP → QP (areas/inquiry/PROCESS.md): An external library, domain or factual question blocks understanding. Grounded factual answer with sources.
- READ → RA (Actual artifacts / tests / evidence / Git): Inspect real repository, tests, data paths and history. Observed system behavior separate from intended design.
- WRITE → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): User confirms a binding decision during onboarding. Record confirmed decision at canonical spec owner.
- WRITE → RW (.combo/work/<work>/WORK.md): Postponed onboarding questions or remaining gaps. Keep open questions and blockers without blocking unrelated work.

## KN | environment/knowledge.md

Build, ground and garden decision-useful mental models, discovery cues and claims at use

- READ → RK (.combo/knowledge/ or existing wiki): Reusable project claim needed. Read relevant owner; ground actual evidence.
- READ → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Binding constraint affects decision. Read authority; wiki is not approval.
- READ → RA (Actual artifacts / tests / evidence / Git): Source, caller, artifact or observation needed. Ground claim and applicability.
- WRITE → RK (.combo/knowledge/ or existing wiki): Grounded reusable finding or changed actual mechanism. Patch canonical owner with source and limits.
- HOP → PR (environment/project.md): Durable owner/route not discoverable. Update existing navigation only.
- HOP → E (core/evidence.md): Consequential documented claim has unclear/conflicting support. Check primary evidence; return limits.
- HOP → I (core/intent.md): Contradiction changes accepted intent or human authority. Resolve authority or record blocked choice.

## CO | environment/continuity.md

Checkpoint, recover, interrupt, renew context

- READ → RW (.combo/work/<work>/WORK.md): Resume or uncertain work state. Read selected active record.
- READ → RS (.combo/specs/ or existing canonical design/spec/GDD/Art Bible): Accepted scope matters to continuation. Read actual authority and relevant binding intent.
- READ → RA (Actual artifacts / tests / evidence / Git): Resume or uncertain side effects. Inspect actual checkout/artifacts/runtime before retry.
- WRITE → RW (.combo/work/<work>/WORK.md): Meaningful transition/interruption and writing authorized. Write same recoverable work record, not second ledger.
- HOP → GI (environment/git.md): Owned coherent checkpoint valuable and authorized. Actual revision and recovery.
- HOP → F (core/focus.md): Recovered question lacks load-bearing decision context or old context obstructs it. Refresh only missing decision context and resume known work.
- TRANSFER → W (core/work.md): Scope, dependency or actual frontier changed materially. Selective reconciliation.

## GI | environment/git.md

Recoverable owned checkpoints and isolation

- READ → RA (Actual artifacts / tests / evidence / Git): Before Git change or recovery. Inspect actual revision, ownership and side effects.
- WRITE → RA (Actual artifacts / tests / evidence / Git): Authorized coherent checkpoint/isolation. Persist actual owned revision; no implicit remote delivery.

## IM | environment/improvement.md

Causal recurrence prevention, selective retro, authoring

- HOP → DX (shared/diagnosis.md): Actual process cause unexplained. Ground causal finding.
- HOP → EX (shared/experiment.md): Candidate improvement needs comparison. Run scoped behavior probe when authorized.
- HOP → KN (environment/knowledge.md): Validated reusable lesson affects future work. Record grounded conclusion.
- HOP → MA (environment/maintenance.md): Explicit authorized installation/migration of validated change. Verify host/profile compatibility.

## MA | environment/maintenance.md

Authorized install/migrate/rollback

- HOP → GI (environment/git.md): Safe migration baseline or rollback reference required. Inspect and preserve actual state.
- HOP → E (core/evidence.md): Compatibility, installation or activation claim needs evidence. Verify appropriate actual host surface; report limits.

## TI | techniques/INDEX.md

Problem-first shelf; read only when route unknown

- HOP → TS (techniques/state-lifetime.md): Stale state, concurrency, cancellation or lifetime. State/lifetime check.
- HOP → TQ (techniques/query-diagnosis.md): Slow data access, row counts or query-plan issue. Query diagnosis.
- HOP → TM (techniques/contract-migration.md): Versioned callers or persistent state migration. Contract migration.
- HOP → TV (techniques/spatial-verification.md): Geometry, contact, motion or spatial output may be wrong. Spatial verification.
- HOP → TE (techniques/evaluation-validity.md): Noisy evaluation, leakage, misleading metric or comparison. Evaluation validity.
- HOP → TF (techniques/formal-verification.md): Consequential invariant beyond examples. Formal proof.
- HOP → TB (techniques/benchmark.md): Measured performance/cost. Benchmark integrity.
- HOP → TR (techniques/runtime-verification.md): Real user path or state observation. Runtime verification.
- HOP → TL (techniques/visual-layout.md): Visual layout, hierarchy, typography or 2D composition. Focused visual practice.
- HOP → TT (techniques/temporal-craft.md): Motion, sequence, timing or audiovisual continuity. Focused temporal craft.
- HOP → TC (techniques/spatial-craft.md): Spatial form, massing, materials, lighting or 3D expression. Focused spatial craft.
- HOP → TG (techniques/game-feel.md): Playable moment lacks intended weight, response or feedback. Focused game-feel practice.

## TS | techniques/state-lifetime.md

Stale state, concurrency, lifetime, cancellation

No explicit outgoing link; return to caller or stop.

## TQ | techniques/query-diagnosis.md

Slow data access, row count, query-plan change

No explicit outgoing link; return to caller or stop.

## TM | techniques/contract-migration.md

Versioned caller/data migration

No explicit outgoing link; return to caller or stop.

## TV | techniques/spatial-verification.md

Geometry, motion, contact and spatial output

No explicit outgoing link; return to caller or stop.

## TE | techniques/evaluation-validity.md

Evaluation validity, noise, leakage, proxy metrics

No explicit outgoing link; return to caller or stop.

## TF | techniques/formal-verification.md

Consequential invariant, faithful proof/model checks and correspondence drift

- HOP → CA (shared/capability.md): Reusable checker needs a validated invocation or discoverable operation. Validate and expose the existing check with coverage, synchronization and limits.

## TB | techniques/benchmark.md

Fair measurement, limiter diagnosis and noise-aware sustained improvement

- HOP → TE (techniques/evaluation-validity.md): Comparator, metric or noise validity unclear. Ground evaluation design before claim.
- HOP → CA (shared/capability.md): Reusable measurement runner needs actual validation or discoverability. Expose verified invocation, workload and limitations at existing owner.

## TR | techniques/runtime-verification.md

Faithful actual product observation or reusable runtime verification capability

- HOP → CA (shared/capability.md): Runtime needs a missing operation or faithful fallback beyond this method. Supply the missing operation or precise limit; do not re-enter same runtime question.

## RI | .combo/INDEX.md + active-work shelf or existing tracker

Stable project/domain navigation; route to active work shelf or native tracker

No explicit outgoing link; return to caller or stop.

## RW | .combo/work/<work>/WORK.md

Mutable discovery and realization frontier; current question, fog, context and next action

No explicit outgoing link; return to caller or stop.

## RS | .combo/specs/ or existing canonical design/spec/GDD/Art Bible

Canonical intended design: accepted scope, rationale and freedom; distinct draft proposals

No explicit outgoing link; return to caller or stop.

## RK | .combo/knowledge/ or existing wiki

Grounded reusable domain and project understanding, qualified advisory hypotheses where explicitly labeled

No explicit outgoing link; return to caller or stop.

## RC | .combo/capabilities/ or existing tool docs

Demonstrated reusable creation/observation operation

No explicit outgoing link; return to caller or stop.

## RA | Actual artifacts / tests / evidence / Git

Primary actual state and scoped observation

No explicit outgoing link; return to caller or stop.

## END | Stop / report

Respect requested stopping point and authority

No explicit outgoing link; return to caller or stop.

## TL | techniques/visual-layout.md

Compose and diagnose 2D layouts using actual content, type, hierarchy and visual identity

No explicit outgoing link; return to caller or stop.

## TT | techniques/temporal-craft.md

Compose and diagnose motion, sequence, timing and audiovisual continuity

No explicit outgoing link; return to caller or stop.

## TC | techniques/spatial-craft.md

Develop visual spatial composition, forms, lighting and material relationships

No explicit outgoing link; return to caller or stop.

## TG | techniques/game-feel.md

Isolate input-response, tuning, amplification and intention-support deficits in a playable moment

No explicit outgoing link; return to caller or stop.
