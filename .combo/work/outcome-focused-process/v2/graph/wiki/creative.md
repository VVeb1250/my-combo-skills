# Creative: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## CP

**Path:** `areas/creative/PROCESS.md`

**Owns:** Expressive artifact progression; choose current unresolved quality

**Input:** Subject, purpose, audience, fidelity, actual artifact

**Result / exit:** Coherent expression and artifact, unresolved limits

### Outgoing routes

- **FORWARD** [CD `areas/creative/direction.md`](#cd): Expressive identity/direction unresolved or disproven. Return/result: Meaningful direction.
- **FORWARD** [CC `areas/creative/composition.md`](#cc): Direction sufficient but whole composition unresolved. Return/result: Actual whole candidate / composition.
- **FORWARD** [CF `areas/creative/craft.md`](#cf): Direction/whole established or revision targets local craft. Return/result: Actual artifact and refinement.
- **RETURN** [F `core/focus.md`](core.md#f): Creative focus result or constraint conflict ready for integration. Return/result: Transfer only if next governing objective differs.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Known bounded expressive creation/revision.
- [F `core/focus.md`](core.md#f) (forward): Dominant unresolved result concerns expression/composition/craft.
- [CF `areas/creative/craft.md`](#cf) (return): Actual artifact improved, limits known, next quality question or stop.

## CD

**Path:** `areas/creative/direction.md`

**Owns:** Subject-grounded identity and expressive thesis

**Input:** Intent, references, medium, freedom

**Result / exit:** Direction and consequences; not a styling adjective list

### Outgoing routes

- **HOP** [CS `areas/creative/search.md`](#cs): Direction underdetermined, options superficial or fixation. Return/result: Distinct concepts and rationale; direction chooses.
- **HOP** [I `core/intent.md`](core.md#i): Binding reference/identity conflict or consequential taste choice. Return/result: Authorized direction or blocker.
- **FORWARD** [CC `areas/creative/composition.md`](#cc): Direction coherent enough to externalize whole; within scope. Return/result: Composition candidate; no component-first by default.

### Incoming routes

- [CP `areas/creative/PROCESS.md`](#cp) (forward): Expressive identity/direction unresolved or disproven.
- [CS `areas/creative/search.md`](#cs) (return): Meaningfully different alternatives found or uncertainty bounded.
- [CC `areas/creative/composition.md`](#cc) (revisit): Actual composition exposes weak expressive thesis; change allowed.
- [CF `areas/creative/craft.md`](#cf) (revisit): Evidence undermines expressive premise itself.
- [ED `areas/engineering/design.md`](engineering.md#ed) (hop): Bounded expressive requirement affects mechanism.
- [SP `shared/specification.md`](shared.md#sp) (hop): Unsettled direction materially changes binding contract.

## CS

**Path:** `areas/creative/search.md`

**Owns:** Explore distinct organizing principles; escape fixation

**Input:** Question, constraints, prior candidates

**Result / exit:** Promising alternative directions and rationale

### Outgoing routes

- **HOP** [EX `shared/experiment.md`](shared.md#ex): Reasoning cannot distinguish concepts; actual candidates needed. Return/result: Comparable artifacts and observations; search/direction select.
- **HOP** [KS `shared/expertise.md`](shared.md#ks): Need unfamiliar organizing principles or medium knowledge. Return/result: Grounded stimulus/practice.
- **RETURN** [CD `areas/creative/direction.md`](#cd): Meaningfully different alternatives found or uncertainty bounded. Return/result: Direction decides; not mandatory candidate count.

### Incoming routes

- [CD `areas/creative/direction.md`](#cd) (hop): Direction underdetermined, options superficial or fixation.

## CC

**Path:** `areas/creative/composition.md`

**Owns:** Whole-first structure, hierarchy, relationships

**Input:** Direction, actual content, candidate/render

**Result / exit:** Coherent whole composition before needless detail

### Outgoing routes

- **HOP** [EX `shared/experiment.md`](shared.md#ex): Structural arrangements materially differ or uncertain. Return/result: Actual whole alternatives, not superficial variants.
- **FORWARD** [CF `areas/creative/craft.md`](#cf): Whole coherent enough to realize and refine detail. Return/result: Craft at responsible scale.
- **REVISIT** [CD `areas/creative/direction.md`](#cd): Actual composition exposes weak expressive thesis; change allowed. Return/result: Reframe only affected direction; binding change uses work/intent.

### Incoming routes

- [CP `areas/creative/PROCESS.md`](#cp) (forward): Direction sufficient but whole composition unresolved.
- [CD `areas/creative/direction.md`](#cd) (forward): Direction coherent enough to externalize whole; within scope.
- [CF `areas/creative/craft.md`](#cf) (revisit): Dominant deficit is whole hierarchy/relationships, not detail.

## CF

**Path:** `areas/creative/craft.md`

**Owns:** Realize and refine medium-specific quality; grounded critique

**Input:** Direction, composition, actual artifact, observation surface

**Result / exit:** Improved actual artifact; comparison and limits

### Outgoing routes

- **REVISIT** [CC `areas/creative/composition.md`](#cc): Dominant deficit is whole hierarchy/relationships, not detail. Return/result: Composition correction then craft.
- **REVISIT** [CD `areas/creative/direction.md`](#cd): Evidence undermines expressive premise itself. Return/result: Reframe; not endless polish.
- **HOP** [KS `shared/expertise.md`](shared.md#ks): Medium-specific craft gap materially limits quality. Return/result: Applicable specialist practice.
- **HOP** [CA `shared/capability.md`](shared.md#ca): Cannot create or perceive real artifact faithfully. Return/result: Actual rendering/playback/native operation.
- **HOP** [XI `areas/experience/interaction.md`](experience.md#xi): Bounded discoverability/interaction problem affects expressive artifact. Return/result: Scenario finding; retain direction.
- **HOP** [EI `areas/engineering/implementation.md`](engineering.md#ei): Bounded real software mechanism required for current creative probe/artifact. Return/result: Actual authorized implementation or blocker; creative retains objective.
- **RETURN** [CP `areas/creative/PROCESS.md`](#cp): Actual artifact improved, limits known, next quality question or stop. Return/result: Return composition/craft result.

### Incoming routes

- [CP `areas/creative/PROCESS.md`](#cp) (forward): Direction/whole established or revision targets local craft.
- [CC `areas/creative/composition.md`](#cc) (forward): Whole coherent enough to realize and refine detail.
- [XI `areas/experience/interaction.md`](experience.md#xi) (hop): Bounded visual hierarchy/feedback defect blocks scenario.
- [XG `areas/experience/gameplay.md`](experience.md#xg) (hop): Visual/audio/motion feedback needed for faithful feel/readability.
- [LP `areas/learning/PROCESS.md`](learning.md#lp) (hop): Bounded teaching artifact expression/craft needed.
- [SK `SKILL.md`](entry.md#sk) (direct): Bounded expressive revision; direction and whole already established.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
