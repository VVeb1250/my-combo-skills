# Living project documentation | v2.8

Design candidate, not installed behavior or an amendment of the accepted project-ecosystem contract. User correction 2026-12-13: Storm Passage's one-shot prompt is a reference that revealed focus/context problems, not a requirement for Combo to support or optimize one-shot. Do not design an interaction-count objective. Collaboration, actual human decisions, long-running projects and recoverable understanding remain first-class. Current runtime untouched.

## 1. Purpose and authority
A project document is a reusable part of the project's working understanding, not a transcript, ceremony or an instruction dump. Its success is a later human/agent making a better decision from it. Write for a concrete reader/question. Preserve existing accepted specs and knowledge architecture (see [current accepted contract](../../../../specs/project-ecosystem.md) and [legacy index design](../../../../../docs/combo-index-v1.md)). Two primary indexed canonical types remain specs and knowledge. Work, operations and evidence are separate logical owners, not three more mandatory indexed kinds. Existing GDD, Art Bible, ADR, README, tracker or tests may already be the canonical owners; link instead of migrating by default.

| Owner | What belongs | What does not |
|---|---|---|
| Spec/design | Intended outcome, constraints, consequential settled decisions, rationale, representative scenarios, freedom; a clearly distinct draft when change is proposed | Observed code mistaken for approval; all temporary hypotheses; repeated acceptance logs |
| Knowledge | Grounded domain relationships, vocabulary, actual mechanism, reusable techniques/limitations, useful lessons and qualified candidate knowledge | Binding intent copied from spec; unsupported self-justification; transient uncertainty presented as truth |
| Work | Destination/scope, next questions, dependency frontier, fog, provisional options, active focus and evidence pointers | Duplicate full design, chronological chat logs, completed-ticket graveyard |
| Capability | Proven reusable invocation, prerequisites, scope, expected/failure observation, limitations, actual implementation link | Tool catalog for its own sake; untested operation represented as working |
| Actual artifacts/evidence | Source, render, prototype, test, observation, revision, conditions, verdict and limits | Claim of acceptance or human experience without appropriate authority/evidence |
| Index/shelf | Semantic links and concise route hints | Second source of content or copied decisions |

Separate intended and actual truth: a requirement may be accepted but not implemented; code may exist but be wrong; a test may pass without proving intended outcome; a hypothesis may be promising but not accepted. Document explicitly only distinctions relevant to the next reader. Existing compiler status and metadata are retained; no new universal status schema. User-accepted intent, delegated decision, draft hypothesis, observed fact and verification are different propositions. A delegated technical decision needs no redundant approval gate; never call a whole draft accepted merely because a few decisions were agreed.

## 2. How to write a useful MD
Start from what the reader needs to decide, not from a document template. A coherent record normally has a short orientation/decision core, meaningful reasoning or mechanisms, scenarios/relationships, boundaries/unknowns, and source or artifact references. Adapt to the subject. A domain note is not a mini spec, a spec is not a research report, and a work map is not a second design.

Use specific headings that answer questions (e.g. "What controls riverbed ownership?" rather than "Details"). Put the most consequential current answer near the top, with conditions and authority. Explain relationships that change decisions rather than enumerate components. Use representative normal/contrast cases when they expose an ambiguity. Document rationale only where another plausible decision exists, it prevents rework, or it explains a surprising constraint. Preserve design freedom rather than make every implementation detail binding. Provide a concise evidence pointer and limit near the claim. A link should say what it gives the reader; use actual relative file/section links. Avoid hidden chains of index -> index -> index for frequently used material. Known owner path bypasses navigation. Preserve existing stable IDs and metadata for compiler-managed records.

Split when there are independent readers, semantic owners, or change lifetimes: e.g. one terrain design with separately consumed hydrology knowledge and an actual verification tool. Keep tightly coupled concepts together so local hops do not destroy the mental model. Do not split by arbitrary line count, phase, one question per file, or every skill area. Use heading/partial read first. No mandatory MD per task or record per chat turn. A useful short answer can live in an existing section. Human-readable prose and diagrams for design understanding are welcome when they help; code/structured data remain canonical for runnable operations.

## 3. Authoring a usable mental model

The unit of documentation is a connected explanation that changes a decision, not an isolated fact or completed task. A reader should be able to infer what changes when one condition changes. Choose only the dimensions relevant to the subject:

- Purpose and boundary: what the subject accomplishes, what it does not own.
- Relationship: the actual or intended interaction among parts, states, people or phenomena.
- Consequence: what follows when a condition changes, including a meaningful contrast or boundary case.
- Reason and freedom: why this constraint or approach matters, what is binding and which equivalent alternatives remain allowed.
- Grounding: actual source, authority or observation, with conditions and uncertainty.

These are authoring cues, not a required record schema. Express a relationship in a diagram, state trace, scenario, or concise prose depending on what a future reader must understand. Retain the crucial detail even if it costs a few more tokens; remove duplicated explanation, not reasoning. Do not write code-level summaries that become stale on every refactor when the stable responsibility suffices. Do not compress a consequential invariant into a vague label.

Example from this repository: "The stable index and active-work shelf have different lifetimes" is insufficient alone. The existing compiler scans canonical record kinds, hashes records and derives Markdown/JSON views; work is not an indexed kind. A change to the active question should therefore update WORK.md only. A new indexed spec or changed canonical indexed content requires regeneration/check under the current contract. A change to the active-work shelf's existence would affect a proposed stable root pointer if implemented, but routine work edits must not. The generated root is not writable authority. This explanation permits reasoning about an unfamiliar change, not just memorizing a rule.

## 4. Semantic links as discovery cues

A link is a small piece of reasoning, not a citation dump. Put it at the decision or boundary where following it changes understanding. Useful cues include prerequisite, binding constraint, interacting owner, consequence, exception and evidence. Those are meanings in prose, not new metadata enums. A reader often cannot search for a dependency they do not know exists. The domain orientation should expose the important boundary and its link before they make a decision, while the detailed document links the specific related owner at point of use.

Prefer "For a change to indexed record contents, follow the [compiler contract](../../../../../docs/combo-index-v1.md) before deciding when to regenerate" over "Related: compiler". For readers entering from work, expose the accepted design and actual state that constrain the current question. For readers entering from domain, add a reverse cue only if a real decision would otherwise miss the dependency. No automatic all-to-all backlinks, mirrored facts or mandatory link types. Link straight to the relevant heading when stable; keep coupled mental models together. Known owner bypasses the index. Verify actual path and anchor for authored links; machine-readable typed links retain existing compiler semantics.

At a new or unfamiliar project boundary, read a small orientation before narrow retrieval, so relevance is informed by project relationships rather than the agent's initial vocabulary. Expand only links with a credible decision consequence. A missing route does not prove a relationship absent; targeted search and actual source inspection are fallbacks. Avoid making all historical decisions required reading.

## 5. Semantic reconciliation and epistemic hygiene

Change the current understanding, not just append the new answer. For a material change:
1. Identify the exact old proposition and the new one (including status, authority, applicability).
2. Identify actual consumers: related scenarios, interfaces, design constraints, capability instructions, evidence assumptions and work dependencies. Follow meaningful links, known boundaries and targeted search; propagate only when the changed premise matters.
3. Inspect and reconcile affected owners. Preserve valid independent conclusions. If impact is unknown, leave a scoped open question rather than a false consistency claim. Work owns dependent obligations; intent/spec owns binding changes.
4. Keep historical evidence and rejected rationale when useful, but explicitly mark superseded material. A commit or passing link/hash check is not proof of conceptual consistency.

For material knowledge, distinguish the source's observation from our interpretation. A code comment, previous agent answer, wiki or commit message is not independent evidence that its claimed mechanism or benefit is real. Inspect actual implementation/observable result, and match independent expectations or source claims to the stated scope; use a contrasting case when it can falsify the explanation. If evidence is weak, narrow to what was actually observed, label the inference/candidate, or remove the unsupported guidance within authority. Never turn current code into accepted intent or a successful example into a universal lesson. No blanket revalidation of every wiki sentence after each action.

## 6. Authoring as part of work, not after it
- Before consequential discovery/grill: locate relevant accepted design, vocabulary, work map and primary evidence; read only the sections that constrain the question. Surface contradictions. No repeat interview of grounded settled answers.
- When a question becomes sharp or a dependency changes: update the existing work map if it affects continuation. Mark unresolved prerequisite or fog honestly. Do not create speculative tickets.
- On actual answer/decision: update the existing semantic design section and affected scenarios/constraints if settled within authority. If agreement is only local or provisional, update the working draft rather than accepted baseline; carry a short status and pointer. Do not infer approval of downstream choices. Update work frontier after the decision.
- When domain understanding changes: patch its canonical glossary/knowledge section, include actual source, applicability and limits. Keep an unverified project-specific quality hypothesis in work. Reusable candidate knowledge may live in the indexed knowledge owner if clearly qualified under the existing contract; it is advisory, never verified by its label.
- During realization: preserve actual results and meaningful evidence; update knowledge for changed mechanism or established lesson, not every edit. If observed reality contradicts intended design, investigate; do not rewrite either to force consistency. A failing premise reopens dependent decisions/evidence, not unaffected work.
- Before costly commitment or context transition: save load-bearing decisions, next question and actual refs when loss would matter. Verify cold navigation to the next question and relevant authority. At finish, integrate durable claims, keep useful history in Git/evidence, retire the active route when no obligation remains. No retro or write on hard stop.

## 7. Concrete example: design a terrain generator (illustrative, not a change to the user's RTS project)
Assume a project has a design question about river geometry and vehicle mobility. The following is a hypothetical authoring trace, not approved gameplay design.

```text
.combo/
  INDEX.md                      # stable knowledge routes (generated if existing compiler)
  specs/terrain.md              # intended terrain behavior and responsibility
  knowledge/river-geometry.md   # grounded domain relationships / actual method
  work/INDEX.md                 # active efforts only, if useful
  work/terrain/WORK.md           # decisions, open questions, fog, next result
src/terrain/...                 # actual mechanism
tests/...                       # real verification
artifacts/...                   # actual samples, not invented evidence
```

Initial work excerpt:
```md
# Terrain structure
Destination: credible terrain with traversable mission space.
Authority: design discussion; production design not yet accepted.
Relevant design: [terrain](../../specs/terrain.md).
Current question: when is the riverbed shape finalized?
Ready: riverbed ownership across structural refinement.
Blocked: crossing placement until riverbed ownership and crossing rules are known.
Fog: local bank treatment and asset composition.
Next: inspect actual terrain stages; clarify ownership and consequences.
```

After the human settles a decision, update the design itself (example):
```md
## Riverbed ownership
Decision: finalize riverbed geometry at the end of structural terrain refinement.
Rationale: crossings need stable geometry; earlier coarse water relationships
guide terrain, but later infrastructure adapts to the final shape.
Scenario: if refinement moves a bank, crossing placement consumes the final bank,
not an obsolete coarse channel.
Freedom: choice of geometry algorithm is delegated within the stated invariants.
Status: design decision settled in this hypothetical example; implementation
and verification remain unestablished.
```

The work record then replaces the full discussion with a pointer and new question:
```md
Settled: [riverbed ownership](../../specs/terrain.md#riverbed-ownership).
Ready: crossing constraints and credible human access.
Blocked: local asset placement where crossings are still unknown.
Next: compare candidate crossing scenarios against actual terrain.
```

If actual tests subsequently show an issue, record the observed effect and source at its evidence/knowledge owner. Reopen the affected crossing decision if the premise failed; keep the riverbed decision unless evidence/authority actually changes it. No second design doc, automatic spec acceptance or invented test results.

## 8. Navigation and update cost
Stable domain index and mutable work shelf have different lifetimes. Existing `.combo/INDEX.md` is generated by project_kb.py; current compiler KINDS scans areas/specs/knowledge and legacy kinds, not work. Do not hand-edit generated root or silently add work records to indexed kinds. Current compatible route: read root for domain/contract and known `.combo/work/INDEX.md` or native tracker when seeking continuation. In a non-generated index, link the work shelf directly if it exists. Source-level navigation decision: keep the current direct shelf route available and propose one conditional link from generated root to an existing safe `.combo/work/INDEX.md`. Do not introduce work as an indexed record kind, add work hashes to JSON, alter schema or require a work folder on init. The shelf is a manually maintained navigation owner; generated root only refers to it. With no shelf the existing root output must remain identical. A shelf's presence/absence may change expected root text; its content and individual WORK.md changes must not. Keep an established empty shelf if useful instead of creating/removing it for each task. Existing native trackers remain canonical. Legacy schema-3 and handwritten roots retain their own behavior. Do not hand-edit generated views.

This proposal follows the actual compiler: `markdown_views` creates root and domain Markdown; `_write_views` rejects handwritten/symlink index destinations; `load_index` compares the whole collected JSON and exact generated Markdown. Therefore a conditional link based on the shelf's safe presence would require regeneration once on first creation/removal, not on normal work changes. Existing schema-4 generated roots with a shelf would intentionally become stale on upgrade until regenerated; this must be documented and tested. Do not follow unsafe/symlinked shelf targets; use existing path-safety conventions. No automatic migration of schema 3. Candidate test cases in [EVAL-PLAN.md](EVAL-PLAN.md) must pass before a code change is promoted. Current implementation is unchanged. No new daemon, database or runtime.

Rebuild/check existing generated views for meaningful canonical indexed-record changes under the established compiler contract; batch coherent edits where navigation is not stale, and do not reindex for ordinary work edits. Work shelf changes when an effort is opened/moved/retired or its pointer changes, not after each decision. Local work edits update only work. If generator/check unavailable, report it and leave canonical changes and limitations clear; do not claim index freshness. Root link, generated views and work map are navigation, not approval. A hash proves freshness relative to files, not truth of their content.

## 9. Knowledge gardening: improve understanding at point of use

The living document should become more useful with use, not simply grow. Gardening is part of existing knowledge read/write/reconciliation, not a mandatory lifecycle, separate MD method, scheduled sweep or automatic retro. Act on concrete evidence of decision friction, duplication, stale applicability, unsupported claims or lost discoverability. A sound, old or rarely-used record can remain unchanged. Preserve exceptions that matter even when rarely invoked. Prefer the smallest scope that fixes the actual reader problem.

| Intervention | Condition | Preservation obligation |
|---|---|---|
| Retain | Current, grounded and useful | No routine edit or freshness claim |
| Enrich / correct | New evidence or a better connected explanation changes decisions | Preserve applicability, authority and evidence; distinguish observation from inference |
| Consolidate | Two current records answer the same question or conflict in ownership | Select canonical owner, reconcile meaning, transfer unique constraints/evidence, preserve IDs and repair consumers |
| Split / relocate | Independent reader, ownership or change lifetime warrants separation | Preserve coupled mental model, direct cues, references and authority |
| Re-route | A reader misses a consequential owner or repeatedly reads irrelevant context | Repair nearest semantic cue; avoid general backlinking |
| Supersede / reject / archive | Replaced guidance, disproven candidate or historical-only material | Preserve history/evidence and stable references, explain reason, identify replacement where relevant |

Use the existing compiler conventions where applicable: project_kb.py recognizes superseded, rejected and archived as inactive; its documented default shelves omit inactive records while source/JSON history remains available. This is not a new status model and does not require frontmatter on ordinary non-indexed work files. Verify each record kind's supported status and actual consumers before editing. Never archive accepted binding intent merely because code diverged, a document is old, or a task ended. A new approach may supersede a prior hypothesis but not erase the old experiment. Do not mark untested replacement as verified. For merged records preserve old stable IDs where referenced, including typed links and machine lookups, and keep an explicit pointer at the old owner if needed; no automatic destructive deletion or renaming. Regenerate/check existing generated views after meaningful canonical changes, not work-only edits. [Existing index contract](../../../../../docs/combo-index-v1.md) and [compiler](../../../../../skills/combo/tools/project_kb.py) define actual compatibility.

### Existing compiler compatibility: retirement is not deletion

Source review of [project_kb.py](../../../../../skills/combo/tools/project_kb.py) at 8902d5bf34901d56905a80957a5157f0667f411a confirms:
- INACTIVE includes superseded, rejected and archived. Knowledge records support archived, but legacy technique records do not; use only the status valid for the kind and actual meaning. Do not fabricate a new status or mark a sound technique rejected merely to hide it.
- Inactive records remain in JSON when still collected. Normal route, lookup and domain record lists omit them; area descriptors/summaries and direct Markdown links may still expose old context. Historical access is explicit: schema-4 CLI `lookup --id <id> --include-superseded` (the flag includes all inactive states) or `hop --from <id> --include-inactive`. Prefer known canonical file paths. Verify installed schema/CLI before relying on these commands.
- Typed links must resolve even when their source record is inactive. Moving a change under the legacy changes/archive directory removes it from collection; relocating/deleting a referenced record or stripping its ID can therefore break existing consumers. Do not use folder moves as a generic archive operation. Keep the stable ID and historical evidence, point to the replacement where applicable, and update current semantic consumers. A previously validated technique can retain historical scope/evidence without being current guidance.
- Compiler check validates metadata, links, local evidence pointers and exact generated views; it does not establish that evidence proves a claim, that a replacement is appropriate, or that direct Markdown consumers understand the changed authority.

A gardening decision has a benefit and a cost: which future question becomes easier or less error-prone, and which unique understanding might be lost? Do not merge by similarity alone: compare the actual claim, scope, conditions, authority and evidence. For example, two results about traversal at different slope ranges are not contradictory merely because they recommend different behavior. Preserve the applicable contrast rather than flattening both into a general rule. When a replacement is warranted, current-use readers must reach the surviving applicable claim; a historical consumer must still be able to recover the old claim and its actual evidence. A pointer is not proof of equivalence. If the repair is small, within authority and relevant, perform it at use. If broad/unrelated, defer only a concrete worthwhile question to the existing work owner, or leave it alone. Verify a representative reader question/contrast and applicable evidence, inspect affected links, then return to current work. No record per minor edit, no age-based eviction, no token target. Retire finished work from the active shelf only after durable findings and unresolved obligations have recoverable owners. Explicitly distinguish resolved, deferred, blocked and excluded obligations; a deferred decision may move to an existing successor work owner with its prerequisite and evidence pointers, not to a new automatic task or an unqualified done state. Authority to read a record does not authorize unrelated restructuring or amendments to binding intent. Retain necessary history in Git, evidence or explicit historical routes. No writes after hard stop; read-only reports findings.

### Current workspace self-use

[INDEX.md](INDEX.md) directs readers by question; [DESIGN.md](DESIGN.md) is current connected architecture, [WORK.md](WORK.md) is the mutable frontier, and this file is the current documentation design. Historical proposals are rationale rather than alternate current instructions. The previous v2.7 self-use review found competing version labels and an obsolete focus role that could mislead a cold reader; the exact old analysis remains in the [v2.7 snapshot](https://github.com/VVeb1250/my-combo-skills/blob/0b1b304645f4ec7e16908db361a971ab2983e439/.combo/work/outcome-focused-process/v2/interface/DOCUMENTATION.md#11-source-level-self-use-review-v27). Consolidate its still-useful contrasts into the current verification section instead of requiring a second historical read. The active shelf route remains known directly. A further v2.8 self-use repair marked the older v2 overview historical below its current pointer, and compressed repeated knowledge-method prose while retaining the same conditional route section. No old historical file was deleted. This is a source-level editorial intervention, not measured token/cost or quality improvement. No compiler change or actual cold-agent trial.

### Point-of-use contrast audit (v2.8 refinement)

At source snapshot `85a2312f474d58ce0c1c7930f5e580644b37ba94`, the knowledge method already supported selective gardening, historical inactive states and direct/typed link preservation. This refinement makes the preservation test concrete: two similar records with different applicability are not automatically duplicates; a replacement needs a current-use route and, where material, a historical-use route; an unresolved obligation must have an explicit disposition before a work route is retired. Example: a candidate recommendation based on one prototype can become superseded without deleting the prototype observation; a current design consumer must not mistake that observation for an accepted general rule. If the issue is unrelated to the active decision and not an authorized edit, leave a precise limitation or worthwhile future question rather than start a cleanup. These are desk-derived behavior requirements, not observed model performance.

## 10. Verification before promotion
Desk acceptance: a cold reader can locate relevant accepted design, find the current question without reading all historical records, distinguish unresolved draft from accepted scope, recover a material domain relationship, trace actual evidence and detect contradictions. Test two independent active works and a changed parent decision. Routine bounded repair need not produce new documents. Compare read count/bytes and actual decision correctness/repeated questions, not number of docs or compliance. Test legacy generated-index compatibility and stale detection before modifying compiler, including handwritten roots, legacy record IDs, work shelf absence/presence and no index churn for work-only changes. Full native and compiler tests not run in this design revision.

Concrete contrast questions for a cold reader: a change to WORK.md's next question needs no reindex; a hashed canonical spec change needs freshness reconciliation. A rich brief may already justify the next decision; one-shot is not a support goal. An AI-written claim of faster performance is not comparable evidence. A changed parent decision reopens only actual affected consumers. Rare knowledge about a critical failure must not be discarded merely because it is seldom read. A superseded technique must remain discoverable to a consumer of the historical evidence while no longer appearing as current advice. An ordinary task with no useful new lesson must not create a record. Test with actual paths, authority, evidence and independently evaluated decisions; these are source-based desk contrasts, not measured agent behavior.
