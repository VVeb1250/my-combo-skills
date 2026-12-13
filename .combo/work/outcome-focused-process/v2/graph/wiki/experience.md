# Experience: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## XP

**Path:** `areas/experience/PROCESS.md`

**Owns:** Human/player experience progression

**Input:** Goals, actual scenario or playable state

**Result / exit:** Interaction/playable decision or experience result

### Outgoing routes

- **FORWARD** [XI `areas/experience/interaction.md`](#xi): Human scenario/action/feedback is primary question. Return/result: Interaction candidate and evidence.
- **FORWARD** [XG `areas/experience/gameplay.md`](#xg): Playable experience/dynamics/game feel is primary question. Return/result: Playable hypothesis or settled decision.
- **RETURN** [F `core/focus.md`](core.md#f): Experience focus result or next governing objective. Return/result: Transfer to creative/engineering etc only when needed.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Known bounded interaction/game design.
- [F `core/focus.md`](core.md#f) (forward): Dominant unresolved result concerns interaction or gameplay.
- [XI `areas/experience/interaction.md`](#xi) (return): Scenario decision or unresolved human validation identified.
- [XG `areas/experience/gameplay.md`](#xg) (return): Playable result/hypothesis settled enough or evidence limit clear.

## XI

**Path:** `areas/experience/interaction.md`

**Owns:** Mental model, scenario, action/feedback/recovery

**Input:** User goal, current state, visible controls, context

**Result / exit:** Interaction decision and actual walkthrough evidence

### Outgoing routes

- **HOP** [EX `shared/experiment.md`](shared.md#ex): Interaction model uncertain; faithful prototype/walkthrough needed. Return/result: Observed interaction, not synthetic user proof.
- **HOP** [CF `areas/creative/craft.md`](creative.md#cf): Bounded visual hierarchy/feedback defect blocks scenario. Return/result: Actual expressive intervention; scenario resumes.
- **HOP** [ED `areas/engineering/design.md`](engineering.md#ed): Bounded interaction feasibility/behavior mechanism unresolved. Return/result: Mechanism constraint/option.
- **HOP** [PD `areas/product/discovery.md`](product.md#pd): Bounded value premise needs evidence. Return/result: Decision/limit; material invalidation transfers through work.
- **HOP** [TR `techniques/runtime-verification.md`](techniques.md#tr): Need actual path/state/recovery walkthrough. Return/result: Runtime evidence from relevant observation channel.
- **RETURN** [XP `areas/experience/PROCESS.md`](#xp): Scenario decision or unresolved human validation identified. Return/result: Experience process integrates.

### Incoming routes

- [PD `areas/product/discovery.md`](product.md#pd) (hop): Bounded usability question needed to test value hypothesis.
- [CF `areas/creative/craft.md`](creative.md#cf) (hop): Bounded discoverability/interaction problem affects expressive artifact.
- [XP `areas/experience/PROCESS.md`](#xp) (forward): Human scenario/action/feedback is primary question.
- [ED `areas/engineering/design.md`](engineering.md#ed) (hop): Bounded intended interaction gap.
- [SK `SKILL.md`](entry.md#sk) (direct): Bounded interaction refinement; scenario and constraints known.
- [SP `shared/specification.md`](shared.md#sp) (hop): Unsettled interaction behavior materially affects binding design.

## XG

**Path:** `areas/experience/gameplay.md`

**Owns:** Player fantasy, dynamics, choices, game feel

**Input:** Experience pillars, playable loop, observed play

**Result / exit:** Playable hypothesis or settled behavior and limits

### Outgoing routes

- **HOP** [EX `shared/experiment.md`](shared.md#ex): Dynamics, balance, gameplay or feel hypothesis requires playable probe. Return/result: Real play observations; not human fun proof.
- **HOP** [ED `areas/engineering/design.md`](engineering.md#ed): Bounded mechanism/feasibility blocks gameplay probe. Return/result: Design or constraints.
- **HOP** [EI `areas/engineering/implementation.md`](engineering.md#ei): Minimal playable behavior needed and authorized. Return/result: Working probe; gameplay owns interpretation.
- **HOP** [CF `areas/creative/craft.md`](creative.md#cf): Visual/audio/motion feedback needed for faithful feel/readability. Return/result: Craft result; return to playable question.
- **HOP** [KS `shared/expertise.md`](shared.md#ks): Specialist game design/domain knowledge gap. Return/result: Applicable practice or evidence.
- **RETURN** [XP `areas/experience/PROCESS.md`](#xp): Playable result/hypothesis settled enough or evidence limit clear. Return/result: Experience process integrates.

### Incoming routes

- [XP `areas/experience/PROCESS.md`](#xp) (forward): Playable experience/dynamics/game feel is primary question.
- [ED `areas/engineering/design.md`](engineering.md#ed) (hop): Bounded gameplay behavior question.
- [SK `SKILL.md`](entry.md#sk) (direct): Bounded gameplay/feel tuning within delegated design freedom.
- [SP `shared/specification.md`](shared.md#sp) (hop): Unsettled gameplay behavior materially affects binding design.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
