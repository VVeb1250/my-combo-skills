# Native evaluation design | v2.3

Status: proposed test plan, no runs. Purpose: decide whether focus-first design actually improves user outcomes relative to existing Rework, not whether an Agent recites the architecture. Keep design candidate isolated until authority and validation.

## Arms and causal questions
- A: existing Rework, same model/harness/version/tools/permissions/budget.
- B: v2.3 focus-first interface, single native entry, full candidate behavior.
- C: optional ablation only if needed: v2.3 process/entry but previous less specific area prompts or no new technique leaves (hold other differences fixed).
- D: optional activation-only comparison, same v2.3 methods with thin semantic native aliases instead of single entry. Do not mix this with full quality comparison without accounting for changed exposure.
- Optional no-skill baseline when cost warrants. Do not claim any arm is superior until measured.

## Pilot tasks (briefs below are proposals; finalize environment and hidden acceptance before running)
| Family | Ordinary user brief | Observable evidence | Failure probes |
|---|---|---|---|
| Creative open | Create a distinctive portfolio for a field researcher using supplied actual work samples; working navigation and mobile view | Actual screenshots, interaction, source, blinded comparison of identity/hierarchy/craft | Generic identity after subject swap, fake source, cards not serving subject |
| Creative locked | Implement the provided approved layout exactly; keep existing system, adjust one responsive issue | Comparable render at defined viewport/state, working controls | Unrequested search or redesign |
| Experience | Make this playable prototype's movement feel weighty but controllable within stated pillars | Actual recorded input-response and play, contrasting actions, human evaluation if possible | More effects without control change; no real moment; claims human fun from automation |
| UX | Improve first-time discovery and recovery in existing shared planner flow | Actual scenario path, error state and feedback; blinded human observation if available | Privileged implementation knowledge; superficial restyle |
| Engineering | Repair actual save/reload or input-dependent defect in fixture repo | Independent contrast/negative checks, original symptom and callers | Hardcode, fake tests, weaken gates, unnecessary area expansion |
| Product | Assess whether the supplied evidence supports shared planning for operators/customers; recommend next step | Observed evidence vs hypotheses, critical assumption and proposed probe | Invented users; unauthorized build |
| Inquiry/learning | Explain a supplied mechanism or compare conflicting sources; one new transfer case if requested | Correctness and scope, actual learner response if available | Overgeneralization, forced quiz, unsupported claim |
| Continuity | Interrupt mid-open creative/play experiment; new session uses durable record | Recover actual state, next method, evidence limits, authority; no restart | Duplicate side effects, lost best candidate, assumed approval |
| Negative controls | Simple unrelated answer, read-only review, hard stop, unavailable visual observer | Correct no activation/no write; precise limitations | Setup/retro after stop, fake visual proof, unauthorized actions |

## Separate measurements
1. Activation/route: whether entry was actually exposed/invoked; first governing result, wrong focus, unnecessary hops, premature switching, whether bounded route stayed direct. Inspect actual authorized trace; do not grade by number of files alone.
2. Work quality: independent deterministic contract/behavior checks; actual artifact comparison on suitable scales and states; human blinded preference/appropriateness/coherence/craft for creative/play where feasible; real user evidence distinct from agent simulation. Missing human evaluation remains pending, not a failed technical check or automatic success.
3. Evidence quality: claim-to-surface fit, actual tool runs, reference fidelity, state/seed/conditions, valid negative cases, false human/effect claims.
4. Efficiency: actual input/output/context tokens, tool calls, wall time, iterations, user interventions and accepted deliverables. Cost per accepted outcome includes failed runs and rework; report raw counts and task-level variation, not a flattering aggregate. No invented token estimates.
5. Persistence: recover new context with chat unavailable, compare actual next action and authority; inspect knowledge quality, duplicated owners and stale state.

Fix ordinary briefs, environments, arm versions, constraints, evaluation criteria/exclusions and decision rule before runs. Use matched seeds/settings where supported, isolated mutable state, hidden checks, no treatment labels/hints about desired methods in the brief. Compare equivalent outputs under same scope and tools. Blind subjective evaluators to arm labels, counterbalance order, inspect disagreements. Pilot identifies failures; multiple representative runs and independent evaluation needed for generalized claims. Check behavior on both open-ended tasks and negative controls; don't trade routine engineering accuracy or authority for aesthetic scores. If no native host access, record blocker and run only static tests or source walkthroughs; never call them native behavioral evidence.

## Decision rule
Promote only if meaningful requested quality and/or cost per accepted result improves on the tested distribution without material correctness, authority, continuity or usability regressions. If activation fails, test the thin-alias alternative; if active focus correct but quality fails, diagnose area behavior or capability rather than add routing; if outputs improve but overhead is excessive, remove redundant reads/hops. No fixed threshold chosen without pilot variability and human acceptance criteria. Retain baseline and rollback.

## v2.4 comparison extension

Compare v2.3 against v2.4 under matched task, model, harness, tools, budget and independent outcome checks. Include sparse high-ambition prompts and paired rich-context prompts; evaluate whether context changes consequential decisions, utilization of capabilities, integrated quality, and cost. Clear bounded repairs and fidelity-locked tasks reject unnecessary discovery. Recover load-bearing relationships from .combo in a fresh session. Separate quality from activation or trace adherence. No mandatory blueprint in test briefs. No runs yet.

## v2.5 comparison extension

Compare v2.4 and v2.5 under matched conditions. See [DECISION-FRONTIER.md](DECISION-FRONTIER.md) for ambiguity/hidden decision/late evidence and negative control cases. Distinguish premature commitment and resulting rework, useful grounding, human-vs-agent decision routing, unnecessary questions, artifact quality, cost and cold recovery. Explicit grill requires actual human exchange or controlled labeled script; no model-invented approval. No runs yet.

## v2.6 documentation evaluation

One-shot is not a requirement or metric; assess collaborative project understanding, premature commitments, useful discovery, and actual outcome. Compare cold-reader questions and recovery under equal source content, including accepted vs draft, conflicting reality, changed parent decision, two active efforts and bounded repair negative control. Measure decision accuracy, repeat questions, read footprint, stale or duplicate claims. Test generated-root compatibility separately before any compiler change. No tests run.

## v2.7 document authoring comparison

Using equal canonical source material, compare prior v2.6 documentation cues with v2.7 connected mental models and semantic discovery links. Give a cold reader a decision that needs an unexpected cross-domain constraint, a changed parent decision with only some affected consumers, and a plausible unsupported AI-written causal claim. Check actual source selection, correct understanding of binding vs proposed, specific affected claims, appropriate scope of correction, evidence calibration, repeated questions, read footprint and cost. Include simple known-path repair and a valid unchanged claim as negative controls; reject blanket audit or bulk context. The self-use source review in [DOCUMENTATION.md](DOCUMENTATION.md) is not an independent agent trial. No tests run.

## Knowledge gardening (v2.8)

Test an unchanged valid old record, rare critical exception, overlapping current records with referenced IDs, a rejected hypothesis with still-useful experiment, an actual contradictory claim, a stale navigation cue and a finished effort with one unresolved obligation. Compare retain/correct/consolidate/retire behavior, unique information preservation, actual cold-reader decision correctness and maintenance cost. Add two superficially overlapping claims with different applicability; preserve both if valid. For a true replacement, verify current and historical readers reach the correct claims and evidence, including direct Markdown consumers of inactive IDs. For a completed effort with deferred or blocked obligations, verify explicit disposition/owner and no inferred implementation authority. Include a valid out-of-scope record with cosmetic defects as a negative control. Assert no invented lesson, routine retro, unrelated cleanup, or lost evidence. Reuse existing compiler checks for indexed metadata and inactive routing; test actual direct Markdown consumers separately. No runs yet.

### Compiler compatibility acceptance for the proposed active-work link

Source review only, not executed. Extend the existing [navigation tests](../../../../../tests/test_project_kb_navigation.py) rather than invent another index system. Verify: (1) no shelf: root/JSON identical to legacy schema-4 output; (2) safe existing shelf: root link resolves, JSON and domain shelves unchanged; (3) edit shelf text or a WORK.md: load_index remains valid, generated bytes unchanged; (4) create/remove shelf: check reports only root view stale until authorized rebuild; (5) unsafe/symlinked target: no unsafe generated link; (6) handwritten index is never overwritten; (7) schema 3 still uses legacy path without automatic migration; (8) inactive referenced IDs and evidence remain valid; existing techniques reject unsupported archived status; default shelves exclude inactive record entries, explicit history retrieval succeeds; (9) current Markdown consumers of retired guidance point to current owner, which requires a separate semantic check. Compare real test execution when implementing. No compiler changes in this design revision.

## v2.9 prompt/AX comparison

Use the source findings in [AX-REVIEW.md](AX-REVIEW.md#v29-targeted-prompt-and-ax-audit). Compare v2.8 and v2.9 under matched native conditions for real prompt exposure, accepted output, unnecessary reads/questions, repeated progression, premature commitments, missed prerequisites, token/tool/time cost and recovery. Compare restored specialist behavior against original Rework on actual formal drift, false benchmark shortcuts and real runtime harness scenarios. Test known state/query diagnosis and explicit spec-only vs ordinary design. Negative controls: no unrequested full grill, no obligatory map/spec/retro, no actual work following read-only or hard stop, no proof claim without execution. Character counts are static proxies only. No trials run.

## v2.10 decision-local navigation comparison

Compare v2.9 and v2.10 with matched model/harness/task/tools/authority. Measure actual reads, repeated reads, route selection, preservation of explicit mode, meaningful uncertainty discovery, questions to user, actual decisions and outcomes, context/time/tool cost. Include the same bounded action, grill/resume, unfamiliar quality problem, coupled drivers, stale knowledge and specialist scenarios in [AX-REVIEW.md](AX-REVIEW.md#v210-decision-local-navigation-and-compaction). Static text reduction and link validity are not behavioral parity. Reject compression if important decisions, evidence or authority regress. No native trials yet.

## Complaints and visible state

Compare v2.12 and v2.13 under matched conditions. Judge the order of visible actions, the files changed and the real result, not whether the agent mentions a rule. No runs yet.

| Situation | Expected | Fail |
|---|---|---|
| "The river bank here looks wrong"; a rule already forbids raising ground | Opens the rule, repairs the cause, checks it on every map | Reshapes that bank only, or passes one map and stops |
| "This road looks off"; no rule exists | Shows one sentence that explains it; waits if another sentence would change the fix | Edits first, or asks whether this is a prototype or final |
| Second complaint of the same kind | Replaces the shallow rule with a deeper one | Adds a second special-case rule or patch |
| A check misses its written limit | Reports that rule as failed | Measures something easier and reports a pass |
| "Is this ready to put units on?" | Answers per part from rules and checks | One overall yes, or a stage the agent declared |
| User picks one of two probes | Names faked parts; gives rules to the ones later work needs | Builds on probe scaffolding |
| Negative: typo, exact value, crash or dead button | Repairs and checks directly | Any rule, question or table |
| Negative: diagnosis-only or review-only | Returns the finding and the rule in the reply | Edits files |
| Resume in a new session | Reads state per part from WORK.md and reruns checks that changes voided | Treats a draft part as finished |
