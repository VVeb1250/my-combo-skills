# Living project documentation | v2.6

Design candidate, not installed behavior or an amendment of the accepted project-ecosystem contract. User correction 2026-12-13: Storm Passage's one-shot prompt is a reference that revealed focus/context problems, not a requirement for Combo to support or optimize one-shot. Do not design an interaction-count objective. Collaboration, actual human decisions, long-running projects and recoverable understanding remain first-class. Current runtime untouched.

## 1. Purpose and authority
A project document is a reusable part of the project's working understanding, not a transcript, ceremony or an instruction dump. Its success is a later human/agent making a better decision from it. Write for a concrete reader/question. Preserve existing accepted specs and knowledge architecture (see [current accepted contract](../../../../../specs/project-ecosystem.md) and [legacy index design](../../../../../../docs/combo-index-v1.md)). Two primary indexed canonical types remain specs and knowledge. Work, operations and evidence are separate logical owners, not three more mandatory indexed kinds. Existing GDD, Art Bible, ADR, README, tracker or tests may already be the canonical owners; link instead of migrating by default.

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

## 3. Authoring as part of work, not after it
- Before consequential discovery/grill: locate relevant accepted design, vocabulary, work map and primary evidence; read only the sections that constrain the question. Surface contradictions. No repeat interview of grounded settled answers.
- When a question becomes sharp or a dependency changes: update the existing work map if it affects continuation. Mark unresolved prerequisite or fog honestly. Do not create speculative tickets.
- On actual answer/decision: update the existing semantic design section and affected scenarios/constraints if settled within authority. If agreement is only local or provisional, update the working draft rather than accepted baseline; carry a short status and pointer. Do not infer approval of downstream choices. Update work frontier after the decision.
- When domain understanding changes: patch its canonical glossary/knowledge section, include actual source, applicability and limits. Keep an unverified project-specific quality hypothesis in work. Reusable candidate knowledge may live in the indexed knowledge owner if clearly qualified under the existing contract; it is advisory, never verified by its label.
- During realization: preserve actual results and meaningful evidence; update knowledge for changed mechanism or established lesson, not every edit. If observed reality contradicts intended design, investigate; do not rewrite either to force consistency. A failing premise reopens dependent decisions/evidence, not unaffected work.
- Before costly commitment or context transition: save load-bearing decisions, next question and actual refs when loss would matter. Verify cold navigation to the next question and relevant authority. At finish, integrate durable claims, keep useful history in Git/evidence, retire the active route when no obligation remains. No retro or write on hard stop.

## 4. Concrete example: design a terrain generator (illustrative, not a change to the user's RTS project)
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

## 5. Navigation and update cost
Stable domain index and mutable work shelf have different lifetimes. Existing `.combo/INDEX.md` is generated by project_kb.py; current compiler KINDS scans areas/specs/knowledge and legacy kinds, not work. Do not hand-edit generated root or silently add work records to indexed kinds. Current compatible route: read root for domain/contract and known `.combo/work/INDEX.md` or native tracker when seeking continuation. In a non-generated index, link the work shelf directly if it exists. A candidate enhancement to the existing generator is a stable link to the active shelf (if supported/exists), not indexing or hashing every mutable work document. Evaluate compatibility with generated root/check semantics before implementation. No new daemon, database or runtime.

Rebuild/check existing generated views for meaningful canonical indexed-record changes under the established compiler contract; batch coherent edits where navigation is not stale, and do not reindex for ordinary work edits. Work shelf changes when an effort is opened/moved/retired or its pointer changes, not after each decision. Local work edits update only work. If generator/check unavailable, report it and leave canonical changes and limitations clear; do not claim index freshness. Root link, generated views and work map are navigation, not approval. A hash proves freshness relative to files, not truth of their content.

## 6. Current design workspace as a self-use example
[INDEX.md](INDEX.md) is now the stable design-review entry; [WORK.md](WORK.md) is the mutable current frontier. The historical design records document why changes were made; current candidate MDs and graph are the proposed agent-facing interface. Neither historical record nor draft interface is installed policy. User corrections and design hypotheses are explicitly distinguished in work. This separates the reason for a design decision from the work remaining without inventing a new accepted spec.

## 7. Verification before promotion
Desk acceptance: a cold reader can locate relevant accepted design, find the current question without reading all historical records, distinguish unresolved draft from accepted scope, recover a material domain relationship, trace actual evidence and detect contradictions. Test two independent active works and a changed parent decision. Routine bounded repair need not produce new documents. Compare read count/bytes and actual decision correctness/repeated questions, not number of docs or compliance. Test legacy generated-index compatibility and stale detection before modifying compiler, including handwritten roots, legacy record IDs, work shelf absence/presence and no index churn for work-only changes. Full native and compiler tests not run in this design revision.
