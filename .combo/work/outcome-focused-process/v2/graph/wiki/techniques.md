# Techniques: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## TI

**Path:** `techniques/INDEX.md`

**Owns:** Problem-first shelf; read only when route unknown

**Input:** Specific technical/practice gap

**Result / exit:** One relevant leaf or no match

### Outgoing routes

- **HOP** [TS `techniques/state-lifetime.md`](#ts): Stale state/race/lifetime/cancellation. Return/result: Targeted check.
- **HOP** [TQ `techniques/query-diagnosis.md`](#tq): Slow query/unexpected row count. Return/result: Targeted check.
- **HOP** [TM `techniques/contract-migration.md`](#tm): Versioned callers or persistent data migration. Return/result: Targeted check.
- **HOP** [TV `techniques/spatial-verification.md`](#tv): Spatial geometry/motion/contact validity. Return/result: Targeted check.
- **HOP** [TE `techniques/evaluation-validity.md`](#te): Evaluation/noise/leakage/proxy validity. Return/result: Targeted check.
- **HOP** [TF `techniques/formal-verification.md`](#tf): Consequential invariant beyond examples. Return/result: Scoped proof.
- **HOP** [TB `techniques/benchmark.md`](#tb): Measured performance/cost. Return/result: Comparable evidence.
- **HOP** [TR `techniques/runtime-verification.md`](#tr): Repeatable actual user path/state. Return/result: Runtime evidence.

### Incoming routes

- [KS `shared/expertise.md`](shared.md#ks) (hop): Technique route unknown and problem-specific guidance likely exists.

## TS

**Path:** `techniques/state-lifetime.md`

**Owns:** Stale state, concurrency, lifetime, cancellation

**Input:** Actual state/lifetime failure

**Result / exit:** Discriminating check and guidance

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [TI `techniques/INDEX.md`](#ti) (hop): Stale state/race/lifetime/cancellation.

## TQ

**Path:** `techniques/query-diagnosis.md`

**Owns:** Slow data access, row count, query-plan change

**Input:** Actual query, plan, data conditions

**Result / exit:** Cause/probe and limits

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [TI `techniques/INDEX.md`](#ti) (hop): Slow query/unexpected row count.

## TM

**Path:** `techniques/contract-migration.md`

**Owns:** Versioned caller/data migration

**Input:** Existing and target contracts, consumers

**Result / exit:** Migration checks and constraints

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [TI `techniques/INDEX.md`](#ti) (hop): Versioned callers or persistent data migration.

## TV

**Path:** `techniques/spatial-verification.md`

**Owns:** Geometry, motion, contact and spatial output

**Input:** Actual geometry/artifact, relevant views

**Result / exit:** Spatial checks and counterexamples

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [TI `techniques/INDEX.md`](#ti) (hop): Spatial geometry/motion/contact validity.

## TE

**Path:** `techniques/evaluation-validity.md`

**Owns:** Evaluation validity, noise, leakage, proxy metrics

**Input:** Claim, comparator, inputs, measurement

**Result / exit:** Valid comparison design and limits

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [TI `techniques/INDEX.md`](#ti) (hop): Evaluation/noise/leakage/proxy validity.
- [TB `techniques/benchmark.md`](#tb) (hop): Comparator or metric validity uncertain.

## TF

**Path:** `techniques/formal-verification.md`

**Owns:** Consequential invariant beyond examples

**Input:** Model, invariants, assumptions

**Result / exit:** Scoped proof or limitation

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [E `core/evidence.md`](core.md#e) (hop): Consequential invariant beyond examples.
- [TI `techniques/INDEX.md`](#ti) (hop): Consequential invariant beyond examples.

## TB

**Path:** `techniques/benchmark.md`

**Owns:** Comparable performance/cost measurement

**Input:** Baseline, inputs, environment, claim

**Result / exit:** Measured comparison and limitations

### Outgoing routes

- **HOP** [TE `techniques/evaluation-validity.md`](#te): Comparator or metric validity uncertain. Return/result: Evaluation design.

### Incoming routes

- [E `core/evidence.md`](core.md#e) (hop): Claim depends on comparable performance/cost.
- [EX `shared/experiment.md`](shared.md#ex) (hop): Measured comparison materially relevant.
- [TI `techniques/INDEX.md`](#ti) (hop): Measured performance/cost.

## TR

**Path:** `techniques/runtime-verification.md`

**Owns:** Faithful actual user path and state observation

**Input:** Scenario, runtime, expected behavior

**Result / exit:** Observed real path and failure evidence

### Outgoing routes

- **HOP** [CA `shared/capability.md`](shared.md#ca): Runtime observation/control unavailable. Return/result: Faithful operation.

### Incoming routes

- [E `core/evidence.md`](core.md#e) (hop): Need repeatable actual user path/state observation.
- [XI `areas/experience/interaction.md`](experience.md#xi) (hop): Need actual path/state/recovery walkthrough.
- [TI `techniques/INDEX.md`](#ti) (hop): Repeatable actual user path/state.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
