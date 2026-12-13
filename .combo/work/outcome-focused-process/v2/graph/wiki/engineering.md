# Engineering: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## EP

**Path:** `areas/engineering/PROCESS.md`

**Owns:** Actual software behavior progression

**Input:** Accepted intent, baseline, owners, constraints

**Result / exit:** Real mechanism and verified scoped behavior

### Outgoing routes

- **FORWARD** [ED `areas/engineering/design.md`](#ed): Mechanism, ownership, structure or contract unclear. Return/result: Design responsible mechanism.
- **FORWARD** [EI `areas/engineering/implementation.md`](#ei): Behavior and mechanism sufficiently established, bounded build authorized. Return/result: Realize/check without compulsory spec/plan.
- **FORWARD** [EA `areas/engineering/architecture.md`](#ea): Explicit architecture survey or material cross-module friction. Return/result: Ground structural opportunity.
- **FORWARD** [EG `areas/engineering/gardening.md`](#eg): Authorized structural maintenance with valid behavior pinned. Return/result: Justified reshape.
- **RETURN** [F `core/focus.md`](core.md#f): Engineering focus result, changed premise or next governing objective. Return/result: Integrate actual behavior.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Known bounded software change.
- [F `core/focus.md`](core.md#f) (forward): Dominant unresolved result concerns real mechanism/behavior.
- [EI `areas/engineering/implementation.md`](#ei) (return): Real behavioral slice done/verified or blocker identified.
- [EA `areas/engineering/architecture.md`](#ea) (return): Review-only or no supported structural change.
- [EG `areas/engineering/gardening.md`](#eg) (return): Structure improved and evidence adequate, or justified no-op.

## ED

**Path:** `areas/engineering/design.md`

**Owns:** Mechanisms, responsibilities, interfaces, invariants

**Input:** Actual callers, domain semantics, intended behavior

**Result / exit:** Coherent feasible mechanism and open risks

### Outgoing routes

- **HOP** [DM `shared/domain-modeling.md`](shared.md#dm): Domain meanings/relationships determine mechanism. Return/result: Ground semantics.
- **HOP** [KS `shared/expertise.md`](shared.md#ks): Technical/domain gap changes mechanism decision. Return/result: Applicable knowledge.
- **HOP** [EX `shared/experiment.md`](shared.md#ex): Feasibility/behavior uncertainty needs real probe. Return/result: Evidence and limits.
- **HOP** [SP `shared/specification.md`](shared.md#sp): Consequential binding design or accepted contract change. Return/result: Reviewable contract/authority; unresolved blocks dependent build.
- **HOP** [XI `areas/experience/interaction.md`](experience.md#xi): Bounded intended interaction gap. Return/result: Interaction decision; substantial uncertainty transfers via F/W.
- **HOP** [XG `areas/experience/gameplay.md`](experience.md#xg): Bounded gameplay behavior question. Return/result: Playable design/limits; substantial uncertainty transfers via F/W.
- **HOP** [CD `areas/creative/direction.md`](creative.md#cd): Bounded expressive requirement affects mechanism. Return/result: Direction constraint; substantial unresolved work transfers.
- **FORWARD** [EI `areas/engineering/implementation.md`](#ei): Mechanism ready and authority to realize. Return/result: Implement actual behavior.

### Incoming routes

- [PD `areas/product/discovery.md`](product.md#pd) (hop): Bounded feasibility question needed.
- [XI `areas/experience/interaction.md`](experience.md#xi) (hop): Bounded interaction feasibility/behavior mechanism unresolved.
- [XG `areas/experience/gameplay.md`](experience.md#xg) (hop): Bounded mechanism/feasibility blocks gameplay probe.
- [EP `areas/engineering/PROCESS.md`](#ep) (forward): Mechanism, ownership, structure or contract unclear.
- [EA `areas/engineering/architecture.md`](#ea) (forward): Survey finds a justified design intervention.
- [SP `shared/specification.md`](shared.md#sp) (hop): Consequential technical mechanism missing.

## EI

**Path:** `areas/engineering/implementation.md`

**Owns:** Implement and check real behavioral slices

**Input:** Ready contract, actual owner, independent expectation

**Result / exit:** Working behavior, integration and evidence

### Outgoing routes

- **HOP** [DX `shared/diagnosis.md`](shared.md#dx): Unexplained actual failure/regression or plausible shortcut. Return/result: Causal finding.
- **HOP** [EX `shared/experiment.md`](shared.md#ex): Implementation hypothesis needs discriminating probe. Return/result: Actual result and limits.
- **HOP** [EG `areas/engineering/gardening.md`](#eg): Justified owned complexity/obsolete attempt impedes slice. Return/result: Verified cleanup; preserve valid behavior.
- **HOP** [E `core/evidence.md`](core.md#e): Independent/public evidence missing for consequential claim. Return/result: Scoped proof and adjacent regressions.
- **HOP** [GI `environment/git.md`](environment.md#gi): Meaningful owned checkpoint or risky transition, authorized. Return/result: Coherent checkpoint or safe blocker.
- **RETURN** [EP `areas/engineering/PROCESS.md`](#ep): Real behavioral slice done/verified or blocker identified. Return/result: Next local slice or focus result.

### Incoming routes

- [CF `areas/creative/craft.md`](creative.md#cf) (hop): Bounded real software mechanism required for current creative probe/artifact.
- [XG `areas/experience/gameplay.md`](experience.md#xg) (hop): Minimal playable behavior needed and authorized.
- [EP `areas/engineering/PROCESS.md`](#ep) (forward): Behavior and mechanism sufficiently established, bounded build authorized.
- [ED `areas/engineering/design.md`](#ed) (forward): Mechanism ready and authority to realize.
- [EX `shared/experiment.md`](shared.md#ex) (hop): Probe requires bounded real mechanism and authority.
- [SK `SKILL.md`](entry.md#sk) (direct): Bounded implementation; exact actual mechanism and contract known.

## EG

**Path:** `areas/engineering/gardening.md`

**Owns:** Remove disproven/obsolete owned complexity, preserve behavior

**Input:** Actual mechanism, contract, evidence, structural friction

**Result / exit:** Justified cleaner structure and equivalence evidence

### Outgoing routes

- **HOP** [E `core/evidence.md`](core.md#e): Equivalence/affected behavior not yet established. Return/result: Independent evidence/limits.
- **RETURN** [EP `areas/engineering/PROCESS.md`](#ep): Structure improved and evidence adequate, or justified no-op. Return/result: Engineering continues.

### Incoming routes

- [EP `areas/engineering/PROCESS.md`](#ep) (forward): Authorized structural maintenance with valid behavior pinned.
- [EI `areas/engineering/implementation.md`](#ei) (hop): Justified owned complexity/obsolete attempt impedes slice.

## EA

**Path:** `areas/engineering/architecture.md`

**Owns:** Survey ownership/locality/seams across modules

**Input:** Actual dependencies and change hotspots

**Result / exit:** Bounded structural opportunity or evidence of no change

### Outgoing routes

- **FORWARD** [ED `areas/engineering/design.md`](#ed): Survey finds a justified design intervention. Return/result: Design it within authorized scope.
- **RETURN** [EP `areas/engineering/PROCESS.md`](#ep): Review-only or no supported structural change. Return/result: Return findings.

### Incoming routes

- [EP `areas/engineering/PROCESS.md`](#ep) (forward): Explicit architecture survey or material cross-module friction.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
