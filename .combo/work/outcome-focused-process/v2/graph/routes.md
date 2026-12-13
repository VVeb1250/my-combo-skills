# Exact MD process graph v2.1

Design-only candidate v2.1; not installed or accepted. Graph is a review surface, not an executable workflow or runtime registry.

Paths are relative to `focus/skills/combo/ unless marked`. Record nodes represent project owners, not installed skill files. Arrows are conditional choices, not a mandatory state machine. The [graph source](graph.json) is the canonical design-review inventory; generated views are not independent policy. See [decision and persistence contract](decision-contract.md) for the precise boundary between work, focus, method, and durable state.

## Node inventory

| ID | Proposed MD / owner | Area | Responsibility | Inputs | Exit/result |
|---|---|---|---|---|---|
| POL | `POLICY.md (profile root)` | Entry | Host invariants only; authority, actual outcome, single agent | Request, host constraints | Guardrails; not a work process |
| SK | `SKILL.md` | Entry | Bootstrap or resume; bounded direct path | Latest request, actual project, authority | Current process/method or finish |
| W | `core/work.md` | Core | Work framing, dependency frontier, scheduling, invalidation | Outcome, baseline, settled decisions, unresolved results | Next ready focus, revised frontier, or finish |
| F | `core/focus.md` | Core | Prepare focus, retain constraints, integrate and transfer | Ready question, artifact, relevant context, authority | Focused result and next decision; not per-action router |
| I | `core/intent.md` | Core | Resolve and preserve purpose, direction, authority, delegated freedom | Current request, existing contract, unresolved choices | Settled intent or explicit open issue |
| E | `core/evidence.md` | Core | Claim-matching evidence, review, local/integrated acceptance | Claim, actual revision, applicable evidence, limits | Supported finding or missing obligation; no automatic repair |
| PP | `areas/product/PROCESS.md` | Product | Value discovery progression | Desired outcome and observed current practice | Grounded opportunity/decision |
| PD | `areas/product/discovery.md` | Product | Critical assumption, solution hypotheses, value/viability evidence | Stakeholder behavior, opportunities, constraints | Decision, risk or discriminating probe |
| CP | `areas/creative/PROCESS.md` | Creative | Expressive artifact progression; choose current unresolved quality | Subject, purpose, audience, fidelity, actual artifact | Coherent expression and artifact, unresolved limits |
| CD | `areas/creative/direction.md` | Creative | Subject-grounded identity and expressive thesis | Intent, references, medium, freedom | Direction and consequences; not a styling adjective list |
| CS | `areas/creative/search.md` | Creative | Explore distinct organizing principles; escape fixation | Question, constraints, prior candidates | Promising alternative directions and rationale |
| CC | `areas/creative/composition.md` | Creative | Whole-first structure, hierarchy, relationships | Direction, actual content, candidate/render | Coherent whole composition before needless detail |
| CF | `areas/creative/craft.md` | Creative | Realize and refine medium-specific quality; grounded critique | Direction, composition, actual artifact, observation surface | Improved actual artifact; comparison and limits |
| XP | `areas/experience/PROCESS.md` | Experience | Human/player experience progression | Goals, actual scenario or playable state | Interaction/playable decision or experience result |
| XI | `areas/experience/interaction.md` | Experience | Mental model, scenario, action/feedback/recovery | User goal, current state, visible controls, context | Interaction decision and actual walkthrough evidence |
| XG | `areas/experience/gameplay.md` | Experience | Player fantasy, dynamics, choices, game feel | Experience pillars, playable loop, observed play | Playable hypothesis or settled behavior and limits |
| EP | `areas/engineering/PROCESS.md` | Engineering | Actual software behavior progression | Accepted intent, baseline, owners, constraints | Real mechanism and verified scoped behavior |
| ED | `areas/engineering/design.md` | Engineering | Mechanisms, responsibilities, interfaces, invariants | Actual callers, domain semantics, intended behavior | Coherent feasible mechanism and open risks |
| EI | `areas/engineering/implementation.md` | Engineering | Implement and check real behavioral slices | Ready contract, actual owner, independent expectation | Working behavior, integration and evidence |
| EG | `areas/engineering/gardening.md` | Engineering | Remove disproven/obsolete owned complexity, preserve behavior | Actual mechanism, contract, evidence, structural friction | Justified cleaner structure and equivalence evidence |
| EA | `areas/engineering/architecture.md` | Engineering | Survey ownership/locality/seams across modules | Actual dependencies and change hotspots | Bounded structural opportunity or evidence of no change |
| QP | `areas/inquiry/PROCESS.md` | Inquiry | Question, evidence, competing explanations, synthesis | Question, decision, sources, uncertainty | Grounded conclusion and limitations |
| LP | `areas/learning/PROCESS.md` | Learning | Teach, practice, transfer; adapt to learner | Learner goal, current model, topic | Understanding and observed practice when requested |
| EX | `shared/experiment.md` | Shared | Faithful bounded probe or candidate comparison | Caller question, alternatives, criteria, baseline, authority | Actual observation, comparability and limits; caller selects |
| DX | `shared/diagnosis.md` | Shared | Causal explanation of observed failure/deficit | Actual symptom, expectation, evidence, hypotheses | Supported cause and confidence/limits |
| SP | `shared/specification.md` | Shared | Reviewable material design/contract and authority | Settled intent, design, freedom, evidence | Accepted contract or reviewable draft/open gaps |
| KS | `shared/expertise.md` | Shared | Acquire domain knowledge/practice for a specific gap | Decision, current gap, applicability | Grounded knowledge/technique and limitations |
| CA | `shared/capability.md` | Shared | Find or establish faithful operation/observation | Missing or costly creation/observation, native tools | Usable operation, evidence and limits |
| DM | `shared/domain-modeling.md` | Shared | Ground meanings and relationships | Domain evidence, terms, conflicts | Semantics, constraints, ownership, open ambiguity |
| WF | `shared/wayfinding.md` | Shared | Navigate a large unresolved decision space | Goal, unknowns, constraints, alternatives | Viable next question/strategy; not another lifecycle |
| IN | `shared/intake.md` | Shared | Raw report/request disposition and readiness | Issue, proposal, report and actual state | Grounded scope, owner, next action |
| ST | `shared/stakeholder.md` | Shared | Acquire knowledge held by others | Question, relevant person/evidence, authority | Answer or explicit gap; no invented evidence |
| GR | `shared/grilling.md` | Shared | Resolve consequential human-owned decision | Concrete options, consequences, missing choice | User decision or blocked dependent work |
| HA | `shared/human-assisted.md` | Shared | Human-only prerequisite | Actual blocked operation and authority | Result or precise unresolved prerequisite |
| DE | `shared/delivery.md` | Shared | Authorized external handoff | Accepted scope, actual artifact, destination, permissions | Confirmed delivery or reported limitation |
| CW | `shared/custom-workflow.md` | Shared | Compose bounded unmatched or recurring work | Outcome, prerequisites, authority, available tools | Fitting trajectory/operation; no new permanent skill |
| PR | `environment/project.md` | Environment | Orient/bootstrap and maintain semantic routes | Actual root, index, owners, authority | Usable project navigation; no forced migration |
| KN | `environment/knowledge.md` | Environment | Read, ground, admit and reconcile project knowledge | Decision need or material reusable discovery | Applicable context or durable grounded record |
| CO | `environment/continuity.md` | Environment | Checkpoint, recover, interrupt, renew context | Latest authority, work record, actual state | Reconciled current focus and next action |
| GI | `environment/git.md` | Environment | Recoverable owned checkpoints and isolation | Actual branch, dirty state, ownership, authority | Coherent checkpoint or safe blocker |
| IM | `environment/improvement.md` | Environment | Causal recurrence prevention, selective retro, authoring | Material process weakness or explicit request | Validated improvement proposal or no change |
| MA | `environment/maintenance.md` | Environment | Authorized install/migrate/rollback | Profile, host, manifests, permissions | Verified migration/rollback or limits |
| TI | `techniques/INDEX.md` | Techniques | Problem-first shelf; read only when route unknown | Specific technical/practice gap | One relevant leaf or no match |
| TS | `techniques/state-lifetime.md` | Techniques | Stale state, concurrency, lifetime, cancellation | Actual state/lifetime failure | Discriminating check and guidance |
| TQ | `techniques/query-diagnosis.md` | Techniques | Slow data access, row count, query-plan change | Actual query, plan, data conditions | Cause/probe and limits |
| TM | `techniques/contract-migration.md` | Techniques | Versioned caller/data migration | Existing and target contracts, consumers | Migration checks and constraints |
| TV | `techniques/spatial-verification.md` | Techniques | Geometry, motion, contact and spatial output | Actual geometry/artifact, relevant views | Spatial checks and counterexamples |
| TE | `techniques/evaluation-validity.md` | Techniques | Evaluation validity, noise, leakage, proxy metrics | Claim, comparator, inputs, measurement | Valid comparison design and limits |
| TF | `techniques/formal-verification.md` | Techniques | Consequential invariant beyond examples | Model, invariants, assumptions | Scoped proof or limitation |
| TB | `techniques/benchmark.md` | Techniques | Comparable performance/cost measurement | Baseline, inputs, environment, claim | Measured comparison and limitations |
| TR | `techniques/runtime-verification.md` | Techniques | Faithful actual user path and state observation | Scenario, runtime, expected behavior | Observed real path and failure evidence |
| RI | `.combo/INDEX.md` | Project records | Project purpose, canonical owners, active work routes | Project owners and meaningful route changes | Discoverable intent/work/knowledge/capabilities |
| RW | `.combo/work/<work>/WORK.md` | Project records | Mutable work frontier and active focus | Outcome, scope, focus, hypotheses, next action, refs | Recoverable next decision; not design authority |
| RS | `.combo/intent/ or existing spec/GDD/Art Bible` | Project records | Canonical accepted purpose, direction, binding constraints and freedom | Authorized material decision | Binding scope and revision; proposals separate |
| RK | `.combo/knowledge/ or existing wiki` | Project records | Grounded reusable project knowledge | Verified discovery, applicability and source | Advisory knowledge with limits |
| RC | `.combo/capabilities/ or existing tool docs` | Project records | Demonstrated reusable creation/observation operation | Operation, invocation, evidence, limits | Reusable capability route |
| RA | `Actual artifacts / tests / evidence / Git` | Project records | Primary actual state and scoped observation | Real output, revision, conditions, evidence | Actual behavior/artifact; not automatic approval |
| END | `Stop / report` | Exit | Respect requested stopping point and authority | Actual result, claims and remaining obligations | Accepted / partial / blocked / read-only findings |

## Exact directed links

- **start**: host/bootstrap
- **direct**: bounded/explicit route
- **forward**: local progression; skip settled work
- **hop**: conditional bounded question; return to actual caller
- **return**: representative normal result return; direct bounded work can exit
- **revisit**: evidence-driven correction; not unconditional recursion
- **transfer**: new focus or material invalidation via work frontier
- **read**: retrieve canonical context
- **write**: durable change only under authority
- **exit**: stop/report at requested scope

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.

### Entry

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| POL | start | Substantial relevant request or explicit invocation; host loads policy | SK | Apply invariants throughout |
| SK | exit | Unrelated/simple request or hard stop | END | Native direct answer or stop; no Combo paperwork |
| SK | hop | Managed project first entry or owner/index unclear | PR | Orient actual project and return to bootstrap |
| SK | hop | Resuming active work after fresh context, interruption or uncertain side effect | CO | Return reconciled active method and next action |
| SK | hop | Material intent/authority unclear and relevant to next decision | I | Return settled scope or blocker |
| SK | hop | Raw issue/report/proposal needs disposition | IN | Return grounded scope |
| SK | forward | Substantial work needs coordinated results or current frontier changes | W | Work owns coarse trajectory and next focus |
| SK | forward | Substantial single coherent focus; coordination unnecessary | F | Prepare focused work without separate plan |
| SK | direct | Known bounded value question | PP | Direct process; stop at requested decision |
| SK | direct | Known bounded expressive creation/revision | CP | Direct process or known leaf |
| SK | direct | Known bounded interaction/game design | XP | Direct process or known leaf |
| SK | direct | Known bounded software change | EP | Direct process or known leaf |
| SK | direct | Known bounded research question | QP | Direct inquiry |
| SK | direct | Known teaching goal | LP | Direct learning |
| SK | direct | Explicit diagnosis-only | DX | Return causal findings; no repair unless authorized |
| SK | direct | Explicit review/verify-only | E | Return evidence/findings; no repair |
| SK | direct | Explicit retro or skill authoring | IM | Return scoped improvement |
| SK | direct | Explicit install/migrate/rollback | MA | Return actual status |
| SK | direct | Explicit wiki/knowledge task | KN | Return grounded retrieval or authorized update |
| SK | direct | Explicit authorized handoff only | DE | Return delivery status |
| SK | direct | No fitting process or requested recurring workflow | CW | Return bounded route |
| SK | direct | Bounded implementation; exact actual mechanism and contract known | EI | Inspect baseline, make smallest complete change, verify; no full lifecycle |
| SK | direct | Bounded expressive revision; direction and whole already established | CF | Inspect actual artifact and refine only affected quality |
| SK | direct | Bounded interaction refinement; scenario and constraints known | XI | Observe actual interaction, refine and check |
| SK | direct | Bounded gameplay/feel tuning within delegated design freedom | XG | Observe playable result, preserve binding pillars |
| SK | direct | Bounded value assumption is already the requested question | PD | Ground that assumption; stop at decision |

### Core

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| W | hop | Outcome, constraints or delegated freedom materially unsettled | I | Settled intent / blocker |
| W | forward | Next meaningful result ready by dependency, risk, quality value and user priority | F | Focus preparation; work keeps remaining frontier |
| W | hop | Cannot choose next meaningful result due to unresolved large decision space | WF | Next question or viable trajectory |
| W | hop | Requested outcome appears complete but material acceptance evidence missing | E | Scoped evidence or unresolved claim |
| W | hop | Meaningful checkpoint/renewal or interruption allowed | CO | Recoverable state; no routine reset |
| W | write | New work, changed frontier/scope, dependency invalidation, meaningful focus transfer or finish | RW | Update existing work owner; no action log |
| W | exit | Authorized result supported, no independent authorized progress, cancel or stop | END | Report actual state and limits |
| F | hop | Current question needs missing/stale project knowledge | KN | Narrow applicable context, not bulk reload |
| F | hop | Focus is blocked by unsettled intent or authority | I | Decision or blocker; preserve work scope |
| F | forward | Dominant unresolved result concerns value/opportunity | PP | Open product process, return meaningful result |
| F | forward | Dominant unresolved result concerns expression/composition/craft | CP | Open creative process |
| F | forward | Dominant unresolved result concerns interaction or gameplay | XP | Open experience process |
| F | forward | Dominant unresolved result concerns real mechanism/behavior | EP | Open engineering process |
| F | forward | Dominant unresolved result concerns knowledge or factual decision | QP | Open inquiry process |
| F | forward | Dominant unresolved result concerns understanding/transfer | LP | Open learning process |
| F | hop | Meaningful local or whole claim lacks matching evidence | E | Evidence or explicit limit; integrate only affected claims |
| F | transfer | Coherent result achieved and next objective differs, prior premise invalidated, or blocked dependency requires replan | W | Reconcile affected frontier; choose next focus |
| F | hop | Costly context transition or interruption, and checkpoint authorized | CO | Persist enough to resume; renew only if host supports |
| F | exit | Single focus or bounded task satisfies requested scope with evidence | END | Report actual result, limits, no implicit delivery |
| I | hop | Required knowledge is held by stakeholder | ST | Grounded answer, not decision unless stakeholder owns it |
| I | hop | Consequential human-owned choice unresolved | GR | Actual authority/decision or blocker |
| I | hop | Settled material intent/design needs reviewable binding contract | SP | Contract or explicit proposal |
| I | write | Material intent accepted or delegated freedom settled within authority | RS | Update canonical owner before dependent work |
| I | read | Existing accepted intent affects decision | RS | Recover binding scope and revision |
| E | read | Verify actual claim at its real surface | RA | Reuse only applicable evidence, inspect actual revision |
| E | hop | Need repeatable actual user path/state observation | TR | Runtime evidence and limits |
| E | hop | Consequential invariant beyond examples | TF | Scoped model proof/limits |
| E | hop | Claim depends on comparable performance/cost | TB | Measurement and comparability |
| E | hop | Required observation unavailable or too costly | CA | Faithful observation operation |
| E | hop | Observed contradiction requires causal finding | DX | Cause; repair only when separately authorized |
| E | return | Focus-level evidence gathered or gap established | F | Return claim, result and limits to requesting focus; standalone review returns to entry/stop |
| E | write | New consequential evidence must remain recoverable | RA | Store real evidence or pointer with subject, revision, conditions, limits |
| W | read | Existing coordinated work not yet recovered or frontier materially stale | RW | Use existing work owner, verify actual state before trusting statuses |
| W | hop | Create/retire work or changed route needs root discoverability | PR | Expose existing work owner in root or generator; return to work |
| F | read | New focus needs actual baseline, candidate or evidence not yet grounded | RA | Inspect relevant artifact/state and applicable observation only |

### Product

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| PP | forward | Value/opportunity or solution premise materially unresolved | PD | Ground critical assumption and evidence |
| PD | hop | Need actual stakeholder knowledge/behavior | ST | Grounded answer or gap |
| PD | hop | Factual/market/domain uncertainty changes decision | QP | Evidence and limits |
| PD | hop | Critical assumption needs an empirical probe | EX | Observed result; product owns interpretation |
| PD | hop | Bounded usability question needed to test value hypothesis | XI | Scenario/prototype evidence; product resumes |
| PD | hop | Bounded feasibility question needed | ED | Mechanism/feasibility limits; no unauthorized production |
| PD | hop | Material product tradeoff requires human decision | I | Settled intent or blocker |
| PD | return | Decision or explicit risk grounded enough | PP | Resume product outcome |
| PP | return | Product result ready, unresolved risk or material next objective | F | Integrate/transfer; direct path may finish |

### Creative

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| CP | forward | Expressive identity/direction unresolved or disproven | CD | Meaningful direction |
| CP | forward | Direction sufficient but whole composition unresolved | CC | Actual whole candidate / composition |
| CP | forward | Direction/whole established or revision targets local craft | CF | Actual artifact and refinement |
| CD | hop | Direction underdetermined, options superficial or fixation | CS | Distinct concepts and rationale; direction chooses |
| CD | hop | Binding reference/identity conflict or consequential taste choice | I | Authorized direction or blocker |
| CD | forward | Direction coherent enough to externalize whole; within scope | CC | Composition candidate; no component-first by default |
| CS | hop | Reasoning cannot distinguish concepts; actual candidates needed | EX | Comparable artifacts and observations; search/direction select |
| CS | hop | Need unfamiliar organizing principles or medium knowledge | KS | Grounded stimulus/practice |
| CS | return | Meaningfully different alternatives found or uncertainty bounded | CD | Direction decides; not mandatory candidate count |
| CC | hop | Structural arrangements materially differ or uncertain | EX | Actual whole alternatives, not superficial variants |
| CC | forward | Whole coherent enough to realize and refine detail | CF | Craft at responsible scale |
| CC | revisit | Actual composition exposes weak expressive thesis; change allowed | CD | Reframe only affected direction; binding change uses work/intent |
| CF | revisit | Dominant deficit is whole hierarchy/relationships, not detail | CC | Composition correction then craft |
| CF | revisit | Evidence undermines expressive premise itself | CD | Reframe; not endless polish |
| CF | hop | Medium-specific craft gap materially limits quality | KS | Applicable specialist practice |
| CF | hop | Cannot create or perceive real artifact faithfully | CA | Actual rendering/playback/native operation |
| CF | hop | Bounded discoverability/interaction problem affects expressive artifact | XI | Scenario finding; retain direction |
| CF | hop | Bounded real software mechanism required for current creative probe/artifact | EI | Actual authorized implementation or blocker; creative retains objective |
| CF | return | Actual artifact improved, limits known, next quality question or stop | CP | Return composition/craft result |
| CP | return | Creative focus result or constraint conflict ready for integration | F | Transfer only if next governing objective differs |

### Experience

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| XP | forward | Human scenario/action/feedback is primary question | XI | Interaction candidate and evidence |
| XP | forward | Playable experience/dynamics/game feel is primary question | XG | Playable hypothesis or settled decision |
| XI | hop | Interaction model uncertain; faithful prototype/walkthrough needed | EX | Observed interaction, not synthetic user proof |
| XI | hop | Bounded visual hierarchy/feedback defect blocks scenario | CF | Actual expressive intervention; scenario resumes |
| XI | hop | Bounded interaction feasibility/behavior mechanism unresolved | ED | Mechanism constraint/option |
| XI | hop | Bounded value premise needs evidence | PD | Decision/limit; material invalidation transfers through work |
| XI | hop | Need actual path/state/recovery walkthrough | TR | Runtime evidence from relevant observation channel |
| XI | return | Scenario decision or unresolved human validation identified | XP | Experience process integrates |
| XG | hop | Dynamics, balance, gameplay or feel hypothesis requires playable probe | EX | Real play observations; not human fun proof |
| XG | hop | Bounded mechanism/feasibility blocks gameplay probe | ED | Design or constraints |
| XG | hop | Minimal playable behavior needed and authorized | EI | Working probe; gameplay owns interpretation |
| XG | hop | Visual/audio/motion feedback needed for faithful feel/readability | CF | Craft result; return to playable question |
| XG | hop | Specialist game design/domain knowledge gap | KS | Applicable practice or evidence |
| XG | return | Playable result/hypothesis settled enough or evidence limit clear | XP | Experience process integrates |
| XP | return | Experience focus result or next governing objective | F | Transfer to creative/engineering etc only when needed |

### Engineering

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| EP | forward | Mechanism, ownership, structure or contract unclear | ED | Design responsible mechanism |
| EP | forward | Behavior and mechanism sufficiently established, bounded build authorized | EI | Realize/check without compulsory spec/plan |
| EP | forward | Explicit architecture survey or material cross-module friction | EA | Ground structural opportunity |
| EP | forward | Authorized structural maintenance with valid behavior pinned | EG | Justified reshape |
| ED | hop | Domain meanings/relationships determine mechanism | DM | Ground semantics |
| ED | hop | Technical/domain gap changes mechanism decision | KS | Applicable knowledge |
| ED | hop | Feasibility/behavior uncertainty needs real probe | EX | Evidence and limits |
| ED | hop | Consequential binding design or accepted contract change | SP | Reviewable contract/authority; unresolved blocks dependent build |
| ED | hop | Bounded intended interaction gap | XI | Interaction decision; substantial uncertainty transfers via F/W |
| ED | hop | Bounded gameplay behavior question | XG | Playable design/limits; substantial uncertainty transfers via F/W |
| ED | hop | Bounded expressive requirement affects mechanism | CD | Direction constraint; substantial unresolved work transfers |
| ED | forward | Mechanism ready and authority to realize | EI | Implement actual behavior |
| EI | hop | Unexplained actual failure/regression or plausible shortcut | DX | Causal finding |
| EI | hop | Implementation hypothesis needs discriminating probe | EX | Actual result and limits |
| EI | hop | Justified owned complexity/obsolete attempt impedes slice | EG | Verified cleanup; preserve valid behavior |
| EI | hop | Independent/public evidence missing for consequential claim | E | Scoped proof and adjacent regressions |
| EI | hop | Meaningful owned checkpoint or risky transition, authorized | GI | Coherent checkpoint or safe blocker |
| EI | return | Real behavioral slice done/verified or blocker identified | EP | Next local slice or focus result |
| EA | forward | Survey finds a justified design intervention | ED | Design it within authorized scope |
| EA | return | Review-only or no supported structural change | EP | Return findings |
| EG | hop | Equivalence/affected behavior not yet established | E | Independent evidence/limits |
| EG | return | Structure improved and evidence adequate, or justified no-op | EP | Engineering continues |
| EP | return | Engineering focus result, changed premise or next governing objective | F | Integrate actual behavior |

### Inquiry

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| QP | hop | Specialized knowledge/practice or version-sensitive gap | KS | Applicable source and limits |
| QP | hop | Material knowledge held by other person | ST | Answer or limitation |
| QP | hop | Evidence cannot settle empirical decision | EX | Observed result |
| QP | hop | Domain ambiguity undermines interpretation | DM | Grounded model |
| QP | return | Supported answer/decision with uncertainty | F | Integrate or direct finish |

### Learning

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| LP | hop | Missing topic or pedagogical expertise | KS | Applicable knowledge/practice |
| LP | hop | Material factual question needs grounding | QP | Supported explanation |
| LP | hop | Bounded teaching artifact expression/craft needed | CF | Actual artifact; learning retains learner objective |
| LP | return | Understanding/practice objective reached or limits | F | Integrate or direct finish |

### Shared

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| EX | hop | Probe cannot be faithfully created/observed | CA | Faithful operation |
| EX | hop | Risky competing candidate requires isolation or baseline | GI | Recoverable owned baseline |
| EX | hop | Measured comparison materially relevant | TB | Comparable measurements |
| EX | hop | Probe requires bounded real mechanism and authority | EI | Actual prototype, not production proof |
| EX | write | Consequential probe/candidate evidence needed later | RA | Actual artifact pointer + inputs, conditions, observation, limitations |
| DX | hop | Competing causal explanations require discriminating probe | EX | Observation, not assumed cause |
| DX | hop | Actual symptom cannot be observed faithfully | CA | Observation operation |
| DX | hop | Specialist causal gap | KS | Applicable technique and limits |
| SP | hop | Material intent/approval unresolved | I | Authority or blocker; draft remains draft |
| SP | hop | Consequential technical mechanism missing | ED | Mechanism design or gap |
| SP | hop | Unsettled direction materially changes binding contract | CD | Bounded direction or work-level transfer |
| SP | hop | Feasibility or quality uncertain | EX | Evidence; hypothesis stays provisional |
| SP | write | Binding decision actually approved/authorized | RS | Canonical intent/contract with authority and revision |
| SP | transfer | Accepted contract change invalidates dependent work | W | Selective replan; do not silently overwrite contract |
| KS | hop | Project already has relevant grounded knowledge | KN | Applicable known practice |
| KS | hop | Technique route unknown and problem-specific guidance likely exists | TI | One targeted leaf, not shelf bulk load |
| KS | hop | External domain/primary evidence needed | QP | Grounded knowledge and applicability |
| KS | hop | Gap is actual operation, not reasoning guidance | CA | Usable capability |
| CA | read | Existing project operation may satisfy need | RC | Applicable invocation and limits |
| CA | write | Reusable operation proven valuable and faithful | RC | Durable capability; not every tool trial |
| CA | hop | Faithfulness of shortcut/observation needs verification | E | Claim-specific validation |
| DM | hop | Domain semantics depend on expert knowledge | ST | Grounded answer or gap |
| DM | hop | External domain facts needed | QP | Evidence |
| WF | hop | Large decision space narrowed to discriminating question | EX | Probe result |
| WF | hop | Decision space includes consequential human-owned choice | I | Authority |
| IN | hop | Raw request requires consequential intent clarification | I | Scope and authority |
| IN | hop | Report contains observed failure requiring diagnosis | DX | Causal evidence or limits |
| ST | hop | Human-only action genuinely needed to obtain knowledge | HA | Actual answer or blocker |
| GR | exit | User stops or no independent authorized work remains | END | Stop dependent work; do not invent approval |
| HA | exit | No independent authorized work and prerequisite unavailable | END | Report precise blocker |
| DE | hop | Requested delivery needs scoped final evidence | E | Applicable proof or blocker |
| DE | read | Verify actual artifact and destination state before delivery/retry | RA | Actual revision and outcome |
| CW | return | Unmatched work has meaningful coordinated trajectory | W | Work takes frontier; bounded operation returns to caller |
| SP | hop | Unsettled interaction behavior materially affects binding design | XI | Bounded scenario decision or unresolved issue; no independent full lifecycle |
| SP | hop | Unsettled gameplay behavior materially affects binding design | XG | Bounded playable decision or hypothesis; no premature contract |
| CA | hop | New reusable capability needs discoverable route | PR | Expose canonical capability; return to operation |

### Environment

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| PR | read | Managed entry, new work, unknown/stale owner or project mismatch | RI | Read root once; follow only relevant routes |
| PR | write | Authorized bootstrap or material route/active work link changes | RI | Update canonical root or generator; not every task |
| KN | read | Decision requires relevant reusable knowledge | RK | Ground claim against source/actual evidence when material |
| KN | read | Need binding constraint or intent owner | RS | Use accepted scope, not wiki authority |
| KN | read | Ground actual mechanism or observation | RA | Primary evidence and applicability |
| KN | write | Material grounded discovery/changed mechanism/reusable lesson matters later | RK | Patch canonical knowledge; no routine logs or unsupported claims |
| CO | read | Resume or reconcile uncertain work frontier | RW | Recover scope, active focus, method, hypothesis, next action |
| CO | read | Accepted intent/authority matters for resume | RS | Verify current authority, not saved approval assumption |
| CO | read | Resume, uncertain effects, changed baseline | RA | Inspect actual checkout/artifacts/runtime before retry |
| CO | write | Meaningful focus transfer, costly interruption or recoverable WIP and authorized | RW | Save current question, return point, next action and pointers |
| CO | hop | Owned coherent checkpoint useful for recovery and authorized | GI | Actual revision/dirty state |
| CO | return | Current focus recoverable and still within latest scope | F | Resume known local method directly if sufficient |
| CO | transfer | Actual scope/contract/frontier changed or stale | W | Reconcile only affected work; no wholesale restart |
| GI | read | Before Git write or uncertain operation | RA | Inspect actual branch/HEAD/dirty ownership and effects |
| GI | write | Authorized coherent owned checkpoint or isolated candidate | RA | Preserve revision; no implicit remote publication |
| IM | hop | Material process failure needs causal evidence | DX | Supported process cause |
| IM | hop | Proposed skill/process improvement needs scoped test | EX | Evidence/limits; no automatic global activation |
| IM | hop | Validated reusable lesson affects future work | KN | Grounded canonical record |
| MA | hop | Migration/rollback needs safe baseline | GI | Actual revision and recovery |
| MA | hop | Installer/profile compatibility needs actual verification | E | Scoped proof or limits |
| KN | hop | A new durable owner or changed route is not discoverable | PR | Update canonical navigation; no index churn for routine content |

### Techniques

| From | Type | When | To | Result / return |
|---|---|---|---|---|
| TI | hop | Stale state/race/lifetime/cancellation | TS | Targeted check |
| TI | hop | Slow query/unexpected row count | TQ | Targeted check |
| TI | hop | Versioned callers or persistent data migration | TM | Targeted check |
| TI | hop | Spatial geometry/motion/contact validity | TV | Targeted check |
| TI | hop | Evaluation/noise/leakage/proxy validity | TE | Targeted check |
| TI | hop | Consequential invariant beyond examples | TF | Scoped proof |
| TI | hop | Measured performance/cost | TB | Comparable evidence |
| TI | hop | Repeatable actual user path/state | TR | Runtime evidence |
| TB | hop | Comparator or metric validity uncertain | TE | Evaluation design |
| TR | hop | Runtime observation/control unavailable | CA | Faithful operation |

### Project records

| From | Type | When | To | Result / return |
|---|---|---|---|---|


### Exit

| From | Type | When | To | Result / return |
|---|---|---|---|---|

