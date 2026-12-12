# Shared: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## EX

**Path:** `shared/experiment.md`

**Owns:** Faithful bounded probe or candidate comparison

**Input:** Caller question, alternatives, criteria, baseline, authority

**Result / exit:** Actual observation, comparability and limits; caller selects

### Outgoing routes

- **HOP** [CA `shared/capability.md`](#ca): Probe cannot be faithfully created/observed. Return/result: Faithful operation.
- **HOP** [GI `environment/git.md`](environment.md#gi): Risky competing candidate requires isolation or baseline. Return/result: Recoverable owned baseline.
- **HOP** [TB `techniques/benchmark.md`](techniques.md#tb): Measured comparison materially relevant. Return/result: Comparable measurements.
- **HOP** [EI `areas/engineering/implementation.md`](engineering.md#ei): Probe requires bounded real mechanism and authority. Return/result: Actual prototype, not production proof.
- **WRITE** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): Consequential probe/candidate evidence needed later. Return/result: Actual artifact pointer + inputs, conditions, observation, limitations.

### Incoming routes

- [PD `areas/product/discovery.md`](product.md#pd) (hop): Critical assumption needs an empirical probe.
- [CS `areas/creative/search.md`](creative.md#cs) (hop): Reasoning cannot distinguish concepts; actual candidates needed.
- [CC `areas/creative/composition.md`](creative.md#cc) (hop): Structural arrangements materially differ or uncertain.
- [XI `areas/experience/interaction.md`](experience.md#xi) (hop): Interaction model uncertain; faithful prototype/walkthrough needed.
- [XG `areas/experience/gameplay.md`](experience.md#xg) (hop): Dynamics, balance, gameplay or feel hypothesis requires playable probe.
- [ED `areas/engineering/design.md`](engineering.md#ed) (hop): Feasibility/behavior uncertainty needs real probe.
- [EI `areas/engineering/implementation.md`](engineering.md#ei) (hop): Implementation hypothesis needs discriminating probe.
- [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp) (hop): Evidence cannot settle empirical decision.
- [DX `shared/diagnosis.md`](#dx) (hop): Competing causal explanations require discriminating probe.
- [SP `shared/specification.md`](#sp) (hop): Feasibility or quality uncertain.
- [WF `shared/wayfinding.md`](#wf) (hop): Large decision space narrowed to discriminating question.
- [IM `environment/improvement.md`](environment.md#im) (hop): Proposed skill/process improvement needs scoped test.

## DX

**Path:** `shared/diagnosis.md`

**Owns:** Causal explanation of observed failure/deficit

**Input:** Actual symptom, expectation, evidence, hypotheses

**Result / exit:** Supported cause and confidence/limits

### Outgoing routes

- **HOP** [EX `shared/experiment.md`](#ex): Competing causal explanations require discriminating probe. Return/result: Observation, not assumed cause.
- **HOP** [CA `shared/capability.md`](#ca): Actual symptom cannot be observed faithfully. Return/result: Observation operation.
- **HOP** [KS `shared/expertise.md`](#ks): Specialist causal gap. Return/result: Applicable technique and limits.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Explicit diagnosis-only.
- [E `core/evidence.md`](core.md#e) (hop): Observed contradiction requires causal finding.
- [EI `areas/engineering/implementation.md`](engineering.md#ei) (hop): Unexplained actual failure/regression or plausible shortcut.
- [IN `shared/intake.md`](#in) (hop): Report contains observed failure requiring diagnosis.
- [IM `environment/improvement.md`](environment.md#im) (hop): Material process failure needs causal evidence.

## SP

**Path:** `shared/specification.md`

**Owns:** Reviewable material design/contract and authority

**Input:** Settled intent, design, freedom, evidence

**Result / exit:** Accepted contract or reviewable draft/open gaps

### Outgoing routes

- **HOP** [I `core/intent.md`](core.md#i): Material intent/approval unresolved. Return/result: Authority or blocker; draft remains draft.
- **HOP** [ED `areas/engineering/design.md`](engineering.md#ed): Consequential technical mechanism missing. Return/result: Mechanism design or gap.
- **HOP** [CD `areas/creative/direction.md`](creative.md#cd): Unsettled direction materially changes binding contract. Return/result: Bounded direction or work-level transfer.
- **HOP** [EX `shared/experiment.md`](#ex): Feasibility or quality uncertain. Return/result: Evidence; hypothesis stays provisional.
- **WRITE** [RS `.combo/intent/ or existing spec/GDD/Art Bible`](project-records.md#rs): Binding decision actually approved/authorized. Return/result: Canonical intent/contract with authority and revision.
- **TRANSFER** [W `core/work.md`](core.md#w): Accepted contract change invalidates dependent work. Return/result: Selective replan; do not silently overwrite contract.
- **HOP** [XI `areas/experience/interaction.md`](experience.md#xi): Unsettled interaction behavior materially affects binding design. Return/result: Bounded scenario decision or unresolved issue; no independent full lifecycle.
- **HOP** [XG `areas/experience/gameplay.md`](experience.md#xg): Unsettled gameplay behavior materially affects binding design. Return/result: Bounded playable decision or hypothesis; no premature contract.

### Incoming routes

- [I `core/intent.md`](core.md#i) (hop): Settled material intent/design needs reviewable binding contract.
- [ED `areas/engineering/design.md`](engineering.md#ed) (hop): Consequential binding design or accepted contract change.

## KS

**Path:** `shared/expertise.md`

**Owns:** Acquire domain knowledge/practice for a specific gap

**Input:** Decision, current gap, applicability

**Result / exit:** Grounded knowledge/technique and limitations

### Outgoing routes

- **HOP** [KN `environment/knowledge.md`](environment.md#kn): Project already has relevant grounded knowledge. Return/result: Applicable known practice.
- **HOP** [TI `techniques/INDEX.md`](techniques.md#ti): Technique route unknown and problem-specific guidance likely exists. Return/result: One targeted leaf, not shelf bulk load.
- **HOP** [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp): External domain/primary evidence needed. Return/result: Grounded knowledge and applicability.
- **HOP** [CA `shared/capability.md`](#ca): Gap is actual operation, not reasoning guidance. Return/result: Usable capability.

### Incoming routes

- [CS `areas/creative/search.md`](creative.md#cs) (hop): Need unfamiliar organizing principles or medium knowledge.
- [CF `areas/creative/craft.md`](creative.md#cf) (hop): Medium-specific craft gap materially limits quality.
- [XG `areas/experience/gameplay.md`](experience.md#xg) (hop): Specialist game design/domain knowledge gap.
- [ED `areas/engineering/design.md`](engineering.md#ed) (hop): Technical/domain gap changes mechanism decision.
- [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp) (hop): Specialized knowledge/practice or version-sensitive gap.
- [LP `areas/learning/PROCESS.md`](learning.md#lp) (hop): Missing topic or pedagogical expertise.
- [DX `shared/diagnosis.md`](#dx) (hop): Specialist causal gap.

## CA

**Path:** `shared/capability.md`

**Owns:** Find or establish faithful operation/observation

**Input:** Missing or costly creation/observation, native tools

**Result / exit:** Usable operation, evidence and limits

### Outgoing routes

- **READ** [RC `.combo/capabilities/ or existing tool docs`](project-records.md#rc): Existing project operation may satisfy need. Return/result: Applicable invocation and limits.
- **WRITE** [RC `.combo/capabilities/ or existing tool docs`](project-records.md#rc): Reusable operation proven valuable and faithful. Return/result: Durable capability; not every tool trial.
- **HOP** [E `core/evidence.md`](core.md#e): Faithfulness of shortcut/observation needs verification. Return/result: Claim-specific validation.
- **HOP** [PR `environment/project.md`](environment.md#pr): New reusable capability needs discoverable route. Return/result: Expose canonical capability; return to operation.

### Incoming routes

- [E `core/evidence.md`](core.md#e) (hop): Required observation unavailable or too costly.
- [CF `areas/creative/craft.md`](creative.md#cf) (hop): Cannot create or perceive real artifact faithfully.
- [EX `shared/experiment.md`](#ex) (hop): Probe cannot be faithfully created/observed.
- [DX `shared/diagnosis.md`](#dx) (hop): Actual symptom cannot be observed faithfully.
- [KS `shared/expertise.md`](#ks) (hop): Gap is actual operation, not reasoning guidance.
- [TR `techniques/runtime-verification.md`](techniques.md#tr) (hop): Runtime observation/control unavailable.

## DM

**Path:** `shared/domain-modeling.md`

**Owns:** Ground meanings and relationships

**Input:** Domain evidence, terms, conflicts

**Result / exit:** Semantics, constraints, ownership, open ambiguity

### Outgoing routes

- **HOP** [ST `shared/stakeholder.md`](#st): Domain semantics depend on expert knowledge. Return/result: Grounded answer or gap.
- **HOP** [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp): External domain facts needed. Return/result: Evidence.

### Incoming routes

- [ED `areas/engineering/design.md`](engineering.md#ed) (hop): Domain meanings/relationships determine mechanism.
- [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp) (hop): Domain ambiguity undermines interpretation.

## WF

**Path:** `shared/wayfinding.md`

**Owns:** Navigate a large unresolved decision space

**Input:** Goal, unknowns, constraints, alternatives

**Result / exit:** Viable next question/strategy; not another lifecycle

### Outgoing routes

- **HOP** [EX `shared/experiment.md`](#ex): Large decision space narrowed to discriminating question. Return/result: Probe result.
- **HOP** [I `core/intent.md`](core.md#i): Decision space includes consequential human-owned choice. Return/result: Authority.

### Incoming routes

- [W `core/work.md`](core.md#w) (hop): Cannot choose next meaningful result due to unresolved large decision space.

## IN

**Path:** `shared/intake.md`

**Owns:** Raw report/request disposition and readiness

**Input:** Issue, proposal, report and actual state

**Result / exit:** Grounded scope, owner, next action

### Outgoing routes

- **HOP** [I `core/intent.md`](core.md#i): Raw request requires consequential intent clarification. Return/result: Scope and authority.
- **HOP** [DX `shared/diagnosis.md`](#dx): Report contains observed failure requiring diagnosis. Return/result: Causal evidence or limits.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (hop): Raw issue/report/proposal needs disposition.

## ST

**Path:** `shared/stakeholder.md`

**Owns:** Acquire knowledge held by others

**Input:** Question, relevant person/evidence, authority

**Result / exit:** Answer or explicit gap; no invented evidence

### Outgoing routes

- **HOP** [HA `shared/human-assisted.md`](#ha): Human-only action genuinely needed to obtain knowledge. Return/result: Actual answer or blocker.

### Incoming routes

- [I `core/intent.md`](core.md#i) (hop): Required knowledge is held by stakeholder.
- [PD `areas/product/discovery.md`](product.md#pd) (hop): Need actual stakeholder knowledge/behavior.
- [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp) (hop): Material knowledge held by other person.
- [DM `shared/domain-modeling.md`](#dm) (hop): Domain semantics depend on expert knowledge.

## GR

**Path:** `shared/grilling.md`

**Owns:** Resolve consequential human-owned decision

**Input:** Concrete options, consequences, missing choice

**Result / exit:** User decision or blocked dependent work

### Outgoing routes

- **EXIT** [END `Stop / report`](exit.md#end): User stops or no independent authorized work remains. Return/result: Stop dependent work; do not invent approval.

### Incoming routes

- [I `core/intent.md`](core.md#i) (hop): Consequential human-owned choice unresolved.

## HA

**Path:** `shared/human-assisted.md`

**Owns:** Human-only prerequisite

**Input:** Actual blocked operation and authority

**Result / exit:** Result or precise unresolved prerequisite

### Outgoing routes

- **EXIT** [END `Stop / report`](exit.md#end): No independent authorized work and prerequisite unavailable. Return/result: Report precise blocker.

### Incoming routes

- [ST `shared/stakeholder.md`](#st) (hop): Human-only action genuinely needed to obtain knowledge.

## DE

**Path:** `shared/delivery.md`

**Owns:** Authorized external handoff

**Input:** Accepted scope, actual artifact, destination, permissions

**Result / exit:** Confirmed delivery or reported limitation

### Outgoing routes

- **HOP** [E `core/evidence.md`](core.md#e): Requested delivery needs scoped final evidence. Return/result: Applicable proof or blocker.
- **READ** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): Verify actual artifact and destination state before delivery/retry. Return/result: Actual revision and outcome.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Explicit authorized handoff only.

## CW

**Path:** `shared/custom-workflow.md`

**Owns:** Compose bounded unmatched or recurring work

**Input:** Outcome, prerequisites, authority, available tools

**Result / exit:** Fitting trajectory/operation; no new permanent skill

### Outgoing routes

- **RETURN** [W `core/work.md`](core.md#w): Unmatched work has meaningful coordinated trajectory. Return/result: Work takes frontier; bounded operation returns to caller.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): No fitting process or requested recurring workflow.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
