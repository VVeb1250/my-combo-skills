# Project records: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## RI

**Path:** `.combo/INDEX.md`

**Owns:** Project purpose, canonical owners, active work routes

**Input:** Project owners and meaningful route changes

**Result / exit:** Discoverable intent/work/knowledge/capabilities

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [PR `environment/project.md`](environment.md#pr) (read): Managed entry, new work, unknown/stale owner or project mismatch.
- [PR `environment/project.md`](environment.md#pr) (write): Authorized bootstrap or material route/active work link changes.

## RW

**Path:** `.combo/work/<work>/WORK.md`

**Owns:** Mutable work frontier and active focus

**Input:** Outcome, scope, focus, hypotheses, next action, refs

**Result / exit:** Recoverable next decision; not design authority

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [W `core/work.md`](core.md#w) (write): New work, changed frontier/scope, dependency invalidation, meaningful focus transfer or finish.
- [CO `environment/continuity.md`](environment.md#co) (read): Resume or reconcile uncertain work frontier.
- [CO `environment/continuity.md`](environment.md#co) (write): Meaningful focus transfer, costly interruption or recoverable WIP and authorized.
- [W `core/work.md`](core.md#w) (read): Existing coordinated work not yet recovered or frontier materially stale.

## RS

**Path:** `.combo/intent/ or existing spec/GDD/Art Bible`

**Owns:** Canonical accepted purpose, direction, binding constraints and freedom

**Input:** Authorized material decision

**Result / exit:** Binding scope and revision; proposals separate

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [I `core/intent.md`](core.md#i) (write): Material intent accepted or delegated freedom settled within authority.
- [I `core/intent.md`](core.md#i) (read): Existing accepted intent affects decision.
- [SP `shared/specification.md`](shared.md#sp) (write): Binding decision actually approved/authorized.
- [KN `environment/knowledge.md`](environment.md#kn) (read): Need binding constraint or intent owner.
- [CO `environment/continuity.md`](environment.md#co) (read): Accepted intent/authority matters for resume.

## RK

**Path:** `.combo/knowledge/ or existing wiki`

**Owns:** Grounded reusable project knowledge

**Input:** Verified discovery, applicability and source

**Result / exit:** Advisory knowledge with limits

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [KN `environment/knowledge.md`](environment.md#kn) (read): Decision requires relevant reusable knowledge.
- [KN `environment/knowledge.md`](environment.md#kn) (write): Material grounded discovery/changed mechanism/reusable lesson matters later.

## RC

**Path:** `.combo/capabilities/ or existing tool docs`

**Owns:** Demonstrated reusable creation/observation operation

**Input:** Operation, invocation, evidence, limits

**Result / exit:** Reusable capability route

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [CA `shared/capability.md`](shared.md#ca) (read): Existing project operation may satisfy need.
- [CA `shared/capability.md`](shared.md#ca) (write): Reusable operation proven valuable and faithful.

## RA

**Path:** `Actual artifacts / tests / evidence / Git`

**Owns:** Primary actual state and scoped observation

**Input:** Real output, revision, conditions, evidence

**Result / exit:** Actual behavior/artifact; not automatic approval

### Outgoing routes

Return to actual caller, or stop at requested scope for direct invocation.

### Incoming routes

- [E `core/evidence.md`](core.md#e) (read): Verify actual claim at its real surface.
- [E `core/evidence.md`](core.md#e) (write): New consequential evidence must remain recoverable.
- [EX `shared/experiment.md`](shared.md#ex) (write): Consequential probe/candidate evidence needed later.
- [DE `shared/delivery.md`](shared.md#de) (read): Verify actual artifact and destination state before delivery/retry.
- [KN `environment/knowledge.md`](environment.md#kn) (read): Ground actual mechanism or observation.
- [CO `environment/continuity.md`](environment.md#co) (read): Resume, uncertain effects, changed baseline.
- [GI `environment/git.md`](environment.md#gi) (read): Before Git write or uncertain operation.
- [GI `environment/git.md`](environment.md#gi) (write): Authorized coherent owned checkpoint or isolated candidate.
- [F `core/focus.md`](core.md#f) (read): New focus needs actual baseline, candidate or evidence not yet grounded.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
