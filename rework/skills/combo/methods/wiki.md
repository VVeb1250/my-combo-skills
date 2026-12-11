# Knowledge I/O: living project wiki

Wiki is synthesized working knowledge for a cold agent, not a diary, contract approval mechanism or copy of source. For absent/ambiguous project index, ownership or work-state placement, use [ecosystem](ecosystem.md). For a human design contract use [specification](specification.md). Respect read-only and hard-stop boundaries.

## Read: need → locate → expand → ground → use

Identify the decision, information need and consequence of being wrong. Choose the narrowest appropriate route:

- **Direct:** known owner/symbol or authoritative document → read it directly. Do not hop through an index for ceremony.
- **Navigate:** unfamiliar domain → `.combo/INDEX.md` → relevant domain/feature → relevant owner. On fresh managed-project entry orient to the index; skip already established context when still applicable.
- **Ground:** material claim or apparent contradiction → relevant contract, actual source/callers/runtime and evidence according to claim type.
- **Explore:** unclear ownership/relationship → domain terms, symptom, file/symbol search and actual behavior; follow only dependencies that can change the decision.
- **Recover:** interrupted work → [continuity](continuity.md), then only the knowledge needed for the next valid action.
- **Validate:** changed mechanism, stale claim or questionable capability → inspect actual revision, assumptions and primary observation; correct at the owner within authority.

Reuse a grounded claim already in the active context when its authority, subject and applicable conditions still hold. For large sources locate the relevant symbol/section first; expand to surrounding definitions, exceptions and cross-boundary constraints that can change the decision. Batch independent lookups when practical; do not substitute a clipped excerpt for the source when the omitted portion matters. Refresh claims at changed owners or uncertain external state, not on every hop.

A pointer tells the reader what question it answers and when it matters. Navigation pointers are options; conditional requirements name the branch that requires reading; authority pointers locate the binding source; evidence pointers locate a scoped observation. Do not follow every link, prescribe a hop count or bulk-read every domain. Search actual code/docs if a route fails; missing links or matches do not prove absence of constraints. Expand cross-domain consumers, inputs and invariants only while they can change the decision. Stop when the needed claim is grounded enough for its consequence; expose any material uncertainty instead of pretending completeness. Refresh affected sections when focus, revision or dependencies change.

## Write: consumer → admission → owner → encode → expose → reconcile

**Consumer.** Retain information only when a future decision, implementation, diagnosis, verification or resumption benefits. Prefer non-obvious mechanisms, domain relationships, ownership, invariants, load-bearing rationale, failure modes and validated operations. Cheap source lookups, routine session actions, duplicate code/signatures/generated counts and transcripts do not belong by default.

**Knowledge admission.** Classify before compressing:
- Accepted intent/contract: link the authorized decision; update its canonical spec before dependent work, distinguish proposed or unimplemented behavior.
- Actual mechanism: trace source and callers; identify observed implementation without implying correctness or approval.
- Verified observation: preserve the evidence pointer, subject/conditions and limits needed to interpret it; a test does not prove a broader claim.
- Hypothesis or proposal: keep unresolved material in the active work/design draft, explicitly uncertain; admit to established wiki knowledge only after grounding.

Comments, commit messages and wiki prose cannot authorize their own rationale. E.g. a fallback returning a previous map is an observed mechanism, not proof of valid performance optimization; inspect input dependence, intended behavior and applicable measurements before retaining that explanation. If contradictory, diagnose at the actual owner (intent, design, implementation or verifier). Do not launder an unsupported claim by rewriting it more confidently. Useful grounded local comments remain; move durable design rationale to its owner where useful, enforce mechanical constraints structurally where justified. No exhaustive sentence audit on every edit.

**Owner and lifetime.** Select the existing canonical semantic section rather than a new note. Use [ecosystem](ecosystem.md) to distinguish human spec, derived domain knowledge, mutable work state and project capability. Organize around domain/feature and consumers, not arbitrary file lengths or task history. Keep definitions, conditions, exceptions and caveats together. Split only when independent reading or maintenance pays back; compact local context may repeat a necessary condition without creating a second independently editable owner.

**Encode for agent decisions.** Use stable domain terminology and short meaningful headings/leading words; semantic Markdown by default, tables or structured state when they improve comparison/recovery. Preserve qualifiers, provenance, epistemic status, causal relations and exceptions. Remove irrelevant/redundant content before abbreviating syntax. Distinguish steps from reference; inline information every branch requires, expose branch-only detail behind a conditional pointer. Do not hide a necessary rule behind 'see also' or impose a universal shorthand. No compulsory timestamps; identify revisions/conditions when applicability depends on them. Human specs keep their human-readable explanation, not this compression target.

**Expose.** A useful index gives purpose, scope and descriptive routes; a useful domain/feature page gives the mental model, actual owner/symbols, relationships, constraints and meaningful verification route/limits. Link source, accepted spec and evidence at the claim that needs them. Add or update a route only if necessary to find the owner. For example: 'Road geometry — when checking vehicle traversability after route conversion, read mobility constraints [owner]; actual conversion [symbol]; verified slope probe [evidence].' A generic 'see physics' does not name the decision or trigger. Do not generate a catalog merely to satisfy the example.

**Reconcile.** On settled material decision, established discovery or actual mechanism change, patch affected semantic claims while evidence is available; reconcile dependent pages and capability pointers within the meaningful slice. Retire superseded or redundant claims without erasing useful historical evidence. Git/native artifacts own routine history. Preserve valid constraints and rationale, not obsolete explanations. Check actual affected relationships, not merely changed file paths. If no reusable knowledge changed, no wiki write is needed. Do not rewrite because a file is old; test the claim's applicability. If a source-of-truth lookup fails, report drift rather than add a conflicting note. For durable capability invocation/validation use [capability engineering](capability.md); for knowledge or instruction gardening use [gardening](gardening.md) and [improvement](improvement.md) when structural correction is warranted.

For an explicitly requested wiki/AX audit, use representative actual questions a cold agent must answer (e.g. owner, invariant, cross-domain dependency, verification or resume). Trace each from the entrypoint to its primary evidence; identify missing routes, redundant reads, misleading summaries or unsupported claims, and repair only the causal owner if authorized. Check the revised route with the same question and a contrasting one. No compulsory repository-wide scan or separate report for ordinary updates.

Exit when the current reader has grounded decision-relevant context, or the retained claim has a usable owner, scope, retrieval path and truthful status. Audit-only work reports findings without mutation; structural link checks are not proof of semantic correctness.
