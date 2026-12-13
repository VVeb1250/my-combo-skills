# Core: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## W

**Path:** `core/work.md`

**Owns:** Work framing, dependency frontier, scheduling, invalidation

**Input:** Outcome, baseline, settled decisions, unresolved results

**Result / exit:** Next ready focus, revised frontier, or finish

### Outgoing routes

- **HOP** [I `core/intent.md`](#i): Outcome, constraints or delegated freedom materially unsettled. Return/result: Settled intent / blocker.
- **FORWARD** [F `core/focus.md`](#f): Next meaningful result ready by dependency, risk, quality value and user priority. Return/result: Focus preparation; work keeps remaining frontier.
- **HOP** [WF `shared/wayfinding.md`](shared.md#wf): Cannot choose next meaningful result due to unresolved large decision space. Return/result: Next question or viable trajectory.
- **HOP** [E `core/evidence.md`](#e): Requested outcome appears complete but material acceptance evidence missing. Return/result: Scoped evidence or unresolved claim.
- **HOP** [CO `environment/continuity.md`](environment.md#co): Meaningful checkpoint/renewal or interruption allowed. Return/result: Recoverable state; no routine reset.
- **WRITE** [RW `.combo/work/<work>/WORK.md`](project-records.md#rw): New work, changed frontier/scope, dependency invalidation, meaningful focus transfer or finish. Return/result: Update existing work owner; no action log.
- **EXIT** [END `Stop / report`](exit.md#end): Authorized result supported, no independent authorized progress, cancel or stop. Return/result: Report actual state and limits.
- **READ** [RW `.combo/work/<work>/WORK.md`](project-records.md#rw): Existing coordinated work not yet recovered or frontier materially stale. Return/result: Use existing work owner, verify actual state before trusting statuses.
- **HOP** [PR `environment/project.md`](environment.md#pr): Create/retire work or changed route needs root discoverability. Return/result: Expose existing work owner in root or generator; return to work.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (forward): Substantial work needs coordinated results or current frontier changes.
- [F `core/focus.md`](#f) (transfer): Coherent result achieved and next objective differs, prior premise invalidated, or blocked dependency requires replan.
- [SP `shared/specification.md`](shared.md#sp) (transfer): Accepted contract change invalidates dependent work.
- [CW `shared/custom-workflow.md`](shared.md#cw) (return): Unmatched work has meaningful coordinated trajectory.
- [CO `environment/continuity.md`](environment.md#co) (transfer): Actual scope/contract/frontier changed or stale.

## F

**Path:** `core/focus.md`

**Owns:** Prepare focus, retain constraints, integrate and transfer

**Input:** Ready question, artifact, relevant context, authority

**Result / exit:** Focused result and next decision; not per-action router

### Outgoing routes

- **HOP** [KN `environment/knowledge.md`](environment.md#kn): Current question needs missing/stale project knowledge. Return/result: Narrow applicable context, not bulk reload.
- **HOP** [I `core/intent.md`](#i): Focus is blocked by unsettled intent or authority. Return/result: Decision or blocker; preserve work scope.
- **FORWARD** [PP `areas/product/PROCESS.md`](product.md#pp): Dominant unresolved result concerns value/opportunity. Return/result: Open product process, return meaningful result.
- **FORWARD** [CP `areas/creative/PROCESS.md`](creative.md#cp): Dominant unresolved result concerns expression/composition/craft. Return/result: Open creative process.
- **FORWARD** [XP `areas/experience/PROCESS.md`](experience.md#xp): Dominant unresolved result concerns interaction or gameplay. Return/result: Open experience process.
- **FORWARD** [EP `areas/engineering/PROCESS.md`](engineering.md#ep): Dominant unresolved result concerns real mechanism/behavior. Return/result: Open engineering process.
- **FORWARD** [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp): Dominant unresolved result concerns knowledge or factual decision. Return/result: Open inquiry process.
- **FORWARD** [LP `areas/learning/PROCESS.md`](learning.md#lp): Dominant unresolved result concerns understanding/transfer. Return/result: Open learning process.
- **HOP** [E `core/evidence.md`](#e): Meaningful local or whole claim lacks matching evidence. Return/result: Evidence or explicit limit; integrate only affected claims.
- **TRANSFER** [W `core/work.md`](#w): Coherent result achieved and next objective differs, prior premise invalidated, or blocked dependency requires replan. Return/result: Reconcile affected frontier; choose next focus.
- **HOP** [CO `environment/continuity.md`](environment.md#co): Costly context transition or interruption, and checkpoint authorized. Return/result: Persist enough to resume; renew only if host supports.
- **EXIT** [END `Stop / report`](exit.md#end): Single focus or bounded task satisfies requested scope with evidence. Return/result: Report actual result, limits, no implicit delivery.
- **READ** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): New focus needs actual baseline, candidate or evidence not yet grounded. Return/result: Inspect relevant artifact/state and applicable observation only.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (forward): Substantial single coherent focus; coordination unnecessary.
- [W `core/work.md`](#w) (forward): Next meaningful result ready by dependency, risk, quality value and user priority.
- [E `core/evidence.md`](#e) (return): Focus-level evidence gathered or gap established.
- [PP `areas/product/PROCESS.md`](product.md#pp) (return): Product result ready, unresolved risk or material next objective.
- [CP `areas/creative/PROCESS.md`](creative.md#cp) (return): Creative focus result or constraint conflict ready for integration.
- [XP `areas/experience/PROCESS.md`](experience.md#xp) (return): Experience focus result or next governing objective.
- [EP `areas/engineering/PROCESS.md`](engineering.md#ep) (return): Engineering focus result, changed premise or next governing objective.
- [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp) (return): Supported answer/decision with uncertainty.
- [LP `areas/learning/PROCESS.md`](learning.md#lp) (return): Understanding/practice objective reached or limits.
- [CO `environment/continuity.md`](environment.md#co) (return): Current focus recoverable and still within latest scope.

## I

**Path:** `core/intent.md`

**Owns:** Resolve and preserve purpose, direction, authority, delegated freedom

**Input:** Current request, existing contract, unresolved choices

**Result / exit:** Settled intent or explicit open issue

### Outgoing routes

- **HOP** [ST `shared/stakeholder.md`](shared.md#st): Required knowledge is held by stakeholder. Return/result: Grounded answer, not decision unless stakeholder owns it.
- **HOP** [GR `shared/grilling.md`](shared.md#gr): Consequential human-owned choice unresolved. Return/result: Actual authority/decision or blocker.
- **HOP** [SP `shared/specification.md`](shared.md#sp): Settled material intent/design needs reviewable binding contract. Return/result: Contract or explicit proposal.
- **WRITE** [RS `.combo/intent/ or existing spec/GDD/Art Bible`](project-records.md#rs): Material intent accepted or delegated freedom settled within authority. Return/result: Update canonical owner before dependent work.
- **READ** [RS `.combo/intent/ or existing spec/GDD/Art Bible`](project-records.md#rs): Existing accepted intent affects decision. Return/result: Recover binding scope and revision.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (hop): Material intent/authority unclear and relevant to next decision.
- [W `core/work.md`](#w) (hop): Outcome, constraints or delegated freedom materially unsettled.
- [F `core/focus.md`](#f) (hop): Focus is blocked by unsettled intent or authority.
- [PD `areas/product/discovery.md`](product.md#pd) (hop): Material product tradeoff requires human decision.
- [CD `areas/creative/direction.md`](creative.md#cd) (hop): Binding reference/identity conflict or consequential taste choice.
- [SP `shared/specification.md`](shared.md#sp) (hop): Material intent/approval unresolved.
- [WF `shared/wayfinding.md`](shared.md#wf) (hop): Decision space includes consequential human-owned choice.
- [IN `shared/intake.md`](shared.md#in) (hop): Raw request requires consequential intent clarification.

## E

**Path:** `core/evidence.md`

**Owns:** Claim-matching evidence, review, local/integrated acceptance

**Input:** Claim, actual revision, applicable evidence, limits

**Result / exit:** Supported finding or missing obligation; no automatic repair

### Outgoing routes

- **READ** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): Verify actual claim at its real surface. Return/result: Reuse only applicable evidence, inspect actual revision.
- **HOP** [TR `techniques/runtime-verification.md`](techniques.md#tr): Need repeatable actual user path/state observation. Return/result: Runtime evidence and limits.
- **HOP** [TF `techniques/formal-verification.md`](techniques.md#tf): Consequential invariant beyond examples. Return/result: Scoped model proof/limits.
- **HOP** [TB `techniques/benchmark.md`](techniques.md#tb): Claim depends on comparable performance/cost. Return/result: Measurement and comparability.
- **HOP** [CA `shared/capability.md`](shared.md#ca): Required observation unavailable or too costly. Return/result: Faithful observation operation.
- **HOP** [DX `shared/diagnosis.md`](shared.md#dx): Observed contradiction requires causal finding. Return/result: Cause; repair only when separately authorized.
- **RETURN** [F `core/focus.md`](#f): Focus-level evidence gathered or gap established. Return/result: Return claim, result and limits to requesting focus; standalone review returns to entry/stop.
- **WRITE** [RA `Actual artifacts / tests / evidence / Git`](project-records.md#ra): New consequential evidence must remain recoverable. Return/result: Store real evidence or pointer with subject, revision, conditions, limits.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Explicit review/verify-only.
- [W `core/work.md`](#w) (hop): Requested outcome appears complete but material acceptance evidence missing.
- [F `core/focus.md`](#f) (hop): Meaningful local or whole claim lacks matching evidence.
- [EI `areas/engineering/implementation.md`](engineering.md#ei) (hop): Independent/public evidence missing for consequential claim.
- [EG `areas/engineering/gardening.md`](engineering.md#eg) (hop): Equivalence/affected behavior not yet established.
- [CA `shared/capability.md`](shared.md#ca) (hop): Faithfulness of shortcut/observation needs verification.
- [DE `shared/delivery.md`](shared.md#de) (hop): Requested delivery needs scoped final evidence.
- [MA `environment/maintenance.md`](environment.md#ma) (hop): Installer/profile compatibility needs actual verification.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
