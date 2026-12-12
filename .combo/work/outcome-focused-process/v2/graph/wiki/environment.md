# Environment: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## PR

**Path:** `environment/project.md`

**Owns:** Orient/bootstrap and maintain semantic routes

**Input:** Actual root, index, owners, authority

**Result / exit:** Usable project navigation; no forced migration

### Outgoing routes

- **READ** [RI `.combo/INDEX.md`](project-records.md#ri): Managed entry, new work, unknown/stale owner or project mismatch. Return/result: Read root once; follow only relevant routes.
- **WRITE** [RI `.combo/INDEX.md`](project-records.md#ri): Authorized bootstrap or material route/active work link changes. Return/result: Update canonical root or generator; not every task.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (hop): Managed project first entry or owner/index unclear.
- [W `core/work.md`](core.md#w) (hop): Create/retire work or changed route needs root discoverability.
- [KN `environment/knowledge.md`](#kn) (hop): A new durable owner or changed route is not discoverable.
- [CA `shared/capability.md`](shared.md#ca) (hop): New reusable capability needs discoverable route.

## KN

**Path:** `environment/knowledge.md`

**Owns:** Read, ground, admit and reconcile project knowledge

**Input:** Decision need or material reusable discovery

**Result / exit:** Applicable context or durable grounded record

### Outgoing routes

- **READ** [RK `.combo/knowledge/ or existing wiki`](project-records.md#rk): Decision requires relevant reusable knowledge. Return/result: Ground claim against source/actual evidence when material.
- **READ** [RS `.combo/intent/ or existing spec/GDD/Art Bible`](project-records.md#rs): Need binding constraint or intent owner. Return/result: Use accepted scope, not wiki authority.
- **READ** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): Ground actual mechanism or observation. Return/result: Primary evidence and applicability.
- **WRITE** [RK `.combo/knowledge/ or existing wiki`](project-records.md#rk): Material grounded discovery/changed mechanism/reusable lesson matters later. Return/result: Patch canonical knowledge; no routine logs or unsupported claims.
- **HOP** [PR `environment/project.md`](#pr): A new durable owner or changed route is not discoverable. Return/result: Update canonical navigation; no index churn for routine content.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Explicit wiki/knowledge task.
- [F `core/focus.md`](core.md#f) (hop): Current question needs missing/stale project knowledge.
- [KS `shared/expertise.md`](shared.md#ks) (hop): Project already has relevant grounded knowledge.
- [IM `environment/improvement.md`](#im) (hop): Validated reusable lesson affects future work.

## CO

**Path:** `environment/continuity.md`

**Owns:** Checkpoint, recover, interrupt, renew context

**Input:** Latest authority, work record, actual state

**Result / exit:** Reconciled current focus and next action

### Outgoing routes

- **READ** [RW `.combo/work/<work>/WORK.md`](project-records.md#rw): Resume or reconcile uncertain work frontier. Return/result: Recover scope, active focus, method, hypothesis, next action.
- **READ** [RS `.combo/intent/ or existing spec/GDD/Art Bible`](project-records.md#rs): Accepted intent/authority matters for resume. Return/result: Verify current authority, not saved approval assumption.
- **READ** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): Resume, uncertain effects, changed baseline. Return/result: Inspect actual checkout/artifacts/runtime before retry.
- **WRITE** [RW `.combo/work/<work>/WORK.md`](project-records.md#rw): Meaningful focus transfer, costly interruption or recoverable WIP and authorized. Return/result: Save current question, return point, next action and pointers.
- **HOP** [GI `environment/git.md`](#gi): Owned coherent checkpoint useful for recovery and authorized. Return/result: Actual revision/dirty state.
- **RETURN** [F `core/focus.md`](core.md#f): Current focus recoverable and still within latest scope. Return/result: Resume known local method directly if sufficient.
- **TRANSFER** [W `core/work.md`](core.md#w): Actual scope/contract/frontier changed or stale. Return/result: Reconcile only affected work; no wholesale restart.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (hop): Resuming active work after fresh context, interruption or uncertain side effect.
- [W `core/work.md`](core.md#w) (hop): Meaningful checkpoint/renewal or interruption allowed.
- [F `core/focus.md`](core.md#f) (hop): Costly context transition or interruption, and checkpoint authorized.

## GI

**Path:** `environment/git.md`

**Owns:** Recoverable owned checkpoints and isolation

**Input:** Actual branch, dirty state, ownership, authority

**Result / exit:** Coherent checkpoint or safe blocker

### Outgoing routes

- **READ** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): Before Git write or uncertain operation. Return/result: Inspect actual branch/HEAD/dirty ownership and effects.
- **WRITE** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): Authorized coherent owned checkpoint or isolated candidate. Return/result: Preserve revision; no implicit remote publication.

### Incoming routes

- [EI `areas/engineering/implementation.md`](engineering.md#ei) (hop): Meaningful owned checkpoint or risky transition, authorized.
- [EX `shared/experiment.md`](shared.md#ex) (hop): Risky competing candidate requires isolation or baseline.
- [CO `environment/continuity.md`](#co) (hop): Owned coherent checkpoint useful for recovery and authorized.
- [MA `environment/maintenance.md`](#ma) (hop): Migration/rollback needs safe baseline.

## IM

**Path:** `environment/improvement.md`

**Owns:** Causal recurrence prevention, selective retro, authoring

**Input:** Material process weakness or explicit request

**Result / exit:** Validated improvement proposal or no change

### Outgoing routes

- **HOP** [DX `shared/diagnosis.md`](shared.md#dx): Material process failure needs causal evidence. Return/result: Supported process cause.
- **HOP** [EX `shared/experiment.md`](shared.md#ex): Proposed skill/process improvement needs scoped test. Return/result: Evidence/limits; no automatic global activation.
- **HOP** [KN `environment/knowledge.md`](#kn): Validated reusable lesson affects future work. Return/result: Grounded canonical record.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Explicit retro or skill authoring.

## MA

**Path:** `environment/maintenance.md`

**Owns:** Authorized install/migrate/rollback

**Input:** Profile, host, manifests, permissions

**Result / exit:** Verified migration/rollback or limits

### Outgoing routes

- **HOP** [GI `environment/git.md`](#gi): Migration/rollback needs safe baseline. Return/result: Actual revision and recovery.
- **HOP** [E `core/evidence.md`](core.md#e): Installer/profile compatibility needs actual verification. Return/result: Scoped proof or limits.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Explicit install/migrate/rollback.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
