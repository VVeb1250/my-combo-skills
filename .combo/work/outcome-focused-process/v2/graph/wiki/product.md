# Product: exact proposed MD nodes

Generated review view from [graph.json](../graph.json). This is not runtime policy. Each heading corresponds to one proposed MD or project owner; links follow actual conditional routes. Return to the actual caller after bounded hops. A direct local call does not authorize the destination's full forward progression. [Decision contract](../decision-contract.md) governs transfer and persistence.

## PP

**Path:** `areas/product/PROCESS.md`

**Owns:** Value discovery progression

**Input:** Desired outcome and observed current practice

**Result / exit:** Grounded opportunity/decision

### Outgoing routes

- **FORWARD** [PD `areas/product/discovery.md`](#pd): Value/opportunity or solution premise materially unresolved. Return/result: Ground critical assumption and evidence.
- **RETURN** [F `core/focus.md`](core.md#f): Product result ready, unresolved risk or material next objective. Return/result: Integrate/transfer; direct path may finish.

### Incoming routes

- [SK `SKILL.md`](entry.md#sk) (direct): Known bounded value question.
- [F `core/focus.md`](core.md#f) (forward): Dominant unresolved result concerns value/opportunity.
- [PD `areas/product/discovery.md`](#pd) (return): Decision or explicit risk grounded enough.

## PD

**Path:** `areas/product/discovery.md`

**Owns:** Critical assumption, solution hypotheses, value/viability evidence

**Input:** Stakeholder behavior, opportunities, constraints

**Result / exit:** Decision, risk or discriminating probe

### Outgoing routes

- **HOP** [ST `shared/stakeholder.md`](shared.md#st): Need actual stakeholder knowledge/behavior. Return/result: Grounded answer or gap.
- **HOP** [QP `areas/inquiry/PROCESS.md`](inquiry.md#qp): Factual/market/domain uncertainty changes decision. Return/result: Evidence and limits.
- **HOP** [EX `shared/experiment.md`](shared.md#ex): Critical assumption needs an empirical probe. Return/result: Observed result; product owns interpretation.
- **HOP** [XI `areas/experience/interaction.md`](experience.md#xi): Bounded usability question needed to test value hypothesis. Return/result: Scenario/prototype evidence; product resumes.
- **HOP** [ED `areas/engineering/design.md`](engineering.md#ed): Bounded feasibility question needed. Return/result: Mechanism/feasibility limits; no unauthorized production.
- **HOP** [I `core/intent.md`](core.md#i): Material product tradeoff requires human decision. Return/result: Settled intent or blocker.
- **RETURN** [PP `areas/product/PROCESS.md`](#pp): Decision or explicit risk grounded enough. Return/result: Resume product outcome.

### Incoming routes

- [PP `areas/product/PROCESS.md`](#pp) (forward): Value/opportunity or solution premise materially unresolved.
- [XI `areas/experience/interaction.md`](experience.md#xi) (hop): Bounded value premise needs evidence.
- [SK `SKILL.md`](entry.md#sk) (direct): Bounded value assumption is already the requested question.

## Shared guards

All active methods may directly use KS for material expertise gap, CA for missing faithful operation, I for material intent/authority gap, DX for unexplained observed failure, E for missing claim evidence, CO for costly interruption, and F/W for meaningful transfer/invalidation. These are conditional inherited links, never compulsory routing through F or an all-to-all graph. Each callee returns to its actual caller unless a material work-level transfer is required. Hard stop overrides every write. A local call cannot inherit the callee's forward progression: e.g. ED called for feasibility returns a design finding, not EI; CD called for direction returns direction, not whole composition. Follow forward edges only when the caller's authorized question actually requires the next result. On re-entry of an active method for the same question, return the unresolved gap or transfer once rather than recurse. PR returns active work pointers to SK; SK owns the decision to resume through CO. I writes accepted intent; SP writes consequential contract at its existing owner; CO and W update the same work record. Direct entry paths bypass coordination, not authority/evidence.
