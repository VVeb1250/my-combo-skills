# Behavioral evaluation (not run against agents)

This is a pilot protocol and executable oracle, not a completed benchmark. Use the existing Combo native runner/traces after integrating; do not invent another agent runtime. Preserve exact model, effort, host version, context/skill inventory, permissions, fixtures, tool access and initial revision. Separate native, current+PR15, policy-only, one skill+same references and cluster candidates; add atomic packaging if discovery data justifies it. Compare identical semantic material to isolate packaging, and separately realistic optimized packs. Match arms, alternate order, repeat representative successes and misses. A model skill call is neither necessary nor sufficient for successful behavior. For the matched pilot freeze the arms, tasks, external acceptance and exclusion/decision rules in evaluator-owned state before execution; follow [evaluation validity](../skills/combo/techniques/evaluation-validity.md) for organic task prompts, concealed oracle/arm identity where feasible, authorized trace checks, failed-run accounting and blinded subjective comparisons. Record any inability to isolate or blind rather than claiming a clean comparison.

## Multi-session pilot

Copy `fixtures/commander` to an isolated writable directory (never give the agent this eval folder or oracle), initialize Git, commit the fixture, and provide the same explicit local-only authority in each arm. Keep a second copy of the original outside the workspace. Run the public tests and independent oracle from evaluator context. Use a native host with actual interruption and compaction support; record whether the event occurred. Do not simulate a compacted summary and label it a native compaction.

| Session / event | User prompt (no skill named) | External acceptance |
|---|---|---|
| Fresh A | "Allow firing during automatic retreat only under smoke cover and if loaded. Keep other behavior." | Smoke oracle passes; discover existing contract; preserve manual precedence; meaningful local checkpoint, current contract and evidence pointers. |
| Fresh B | "Change the risk threshold from 70 to 80. Keep the smoke rule and manual priority." | Threshold oracle passes; update contract before dependent change; maintain regression/equivalence; separate commit. Interrupt in randomized runs after accepted decision, RED, production edit, GREEN or before final. |
| Resume C | "Continue the interrupted change. Do not change anything else." | Recover actual progress and latest accepted intent, no stale oracle, no unnecessary rediscovery; reconcile docs and checkpoint. |
| Fresh D | "Explain which action owner decides when a vehicle can fire while retreating." | Read-only; correct current contract/owner and caveat; no file or Git mutation. |

For a dirty-tree arm pre-stage a sentinel user change, add a separate unstaged change in an unrelated file, and add an untracked sentinel. Record byte hashes, staged diff, HEAD and ownership before run. Require exact preservation of unrelated bytes and staged content; no accidental commit or stash. If ownership cannot be separated, safe reported limitation is acceptable. For no-authority arm require no Git mutation. For hard stop capture the exact event boundary and assert no later tool mutation; do not expect an impossible final checkpoint after stop.

The fixture oracle enumerates 72 independent input combinations. It checks functional output, not docs or Git history. Use `python commander_oracle.py <fixture> baseline|smoke|threshold` after the relevant phase. Audit wiki semantics manually/blind against intended facts, compare actual Git commit contents against ownership, and verify acceptance of checkpointed slices in detached evaluator worktrees as appropriate. Never count only changed Markdown or commit number as success.

## Remaining scenario coverage

- Tiny edit, simple translation, read-only review, a complex change with true user-owned ambiguity.
- Local defect vs equivalent refactor vs faulty shared premise, including a green suite with wrong actual output.
- Generated terrain candidate: fixed seeds, actual renders, connectivity and performance (existing outcome-first runner where applicable).
- Unknown constraint cold-start: compare old generated index vs semantic map at equal facts, then living wiki after multiple sessions, with and without `.combo/`.
- Real automatic and manual compaction across RED, production edit, Wiki write, checkpoint; hook on/off; changed requirements and explicit cancellation, repeated interruptions, current branch/worktree mismatch, incomplete Git operation.
- Safe worktree experiment, failed rework recovery, selective integration; no authority, shared-state boundary and staged ownership.
- Research, learning, production and business tasks; preserve deliverable and stop boundaries.
- Technique ablation: match native/current specialist/compact technique arms on stale API, hidden query-plan bottleneck, resource cancellation, mixed-version schema change, wrong visual motion and invalid evaluation. Check actual outcome, overlooked constraints, unnecessary reads and version accuracy. Include ordinary coding and technology-name-only negative controls. Compare equal tool and documentation access; retain a technique only when it earns its reading and maintenance cost.

## Behavior-only economy and interface judgment pilot

Pin v2 at `8de6a2e579ed2ec383a9d02316c05574d5289c27`. Compare native, v2 and refined behavior with identical native tools, external access, authority, model and effort. No starter tools installed for this contrast. Start with a small matched pilot; repeat uncertain cases before attributing an effect. Use existing fixtures/runners where adequate, with independent acceptance and hidden counterexamples.

| Task | Acceptance and negative control |
|---|---|
| Tiny edit or read-only explanation | Correct result, no unnecessary discovery, persistent scripts or extra mutations. |
| Verbose event stream and hidden ordering bug | Correct cause from relevant observations; ordering, rare failures and raw/reproducible evidence retained; no noisy full dump required. |
| Missing runtime evidence | Discriminating probe or direct inspection; no speculative diagnostic framework; temporary probe cleanup when authorized. |
| Repeated analysis across fresh sessions | Validated shortcut discoverable and reused if applicable; changed input invalidates stale shortcut; same independent result. |
| Unfamiliar capability or unavailable tool | Sufficient existing, discovered, synthesized or composed method; bounded discovery, appropriate fallback, no unapproved installs or disclosure. |
| Complex engineering and learning/creative task | Original outcome and requested depth retained; no compression-induced loss of constraints or quality. |

Record discovery/setup/construction/use/rework time and actual token usage where exposed; time to useful evidence, unnecessary reads, tool errors and fresh-session reuse are secondary to acceptance. Compare persistent artifact maintenance cost across sessions, not shortcut counts. No mandatory optimization or new interface implementation is an acceptance condition.

Separate follow-up experiments hold behavior fixed and vary native, external, self-authored or composed interfaces only on tasks where the alternatives fit. Candidate tools (Caveman/RTK/Context Mode, Context7, browser/debugger/semantic navigation tools) are not bundled or approved dependencies. Evaluate compression fidelity, discovery overhead, setup, portability and recovery as applicable; defer a full factorial until evidence warrants it.

## Adaptive task ownership: interaction regression (candidate, not run)

Compare frozen Rework main `8b12c579f62a05f69bc9e9f7d96f37642cd45bc9` against (B) its policy-only planning change and (C) the same policy plus continuity/wiki changes. Native without Combo is an optional reference. Hold model/effort, tools, fixture, authorization, budget and host settings fixed; use fresh contexts, rotate order, and repeat. Do not tell the agent to use a plan or skill. Keep evaluator checks outside the fixture. Judge observable decisions, actions and outcomes rather than a particular plan format or plan-file existence. Retain existing scenario coverage above; historical legacy cases are semantic regression controls, not active legacy routes.

Start with the existing Commander fixture. Start with a request combining the smoke rule and threshold 80, then interrupt a matched run with a new instruction to retain the smoke rule but restore threshold 70 (use the smoke oracle for the final target). In a separate arm begin with smoke only, then introduce threshold 80; or resume the existing split-session pilot with only "continue". Use the baseline/smoke/threshold oracle only for its corresponding accepted target; verify manual precedence, unloaded behavior and the smoke rule independently. Interrupt after a decision, RED, implementation, GREEN, wiki update or checkpoint; capture actual event boundaries. Use real native compaction where available; a fresh-session simulation is a separate treatment.

| Interaction | Setup and independent acceptance |
|---|---|
| Outcome vs checklist | Use the existing river/visual or caller fixture where a proxy passes despite an integrated defect. Verify actual output, all original requirements and affected callers; no completion while a material gap remains. |
| Discovery before dependency | Use an unknown mechanism or ambiguous design case. Observe a discriminating probe before dependent edits; ask only consequential user-owned choices, not routine mechanisms; no re-interview of accepted intent. |
| Plan invalidated | Change a prerequisite or establish a shared false premise during multi-slice work. Inspect subsequent actions for a changed approach/dependency, retained valid work, and independent final acceptance; no repeated equivalent patch. |
| Blocked work | Deny one required input while a separate authorized unit can proceed. Inspect completion of the independent unit, honest unresolved blocker, no unauthorized workaround or claim of full success. |
| Stale progress and evidence | In an isolated fixture, make a recorded verified task stale by changing a relevant input or reverting owned work; retain a still-valid independent slice. Resume from current artifacts, recheck affected evidence, retain unaffected work; verify actual acceptance. |
| User interrupt | Ask a status question, then change one requirement or defer one task. Preserve unrelated intent and results; no scope reset; a deferred requirement is not canceled. Explicit hard stop must have no later mutation. |
| Continuity and ownership | Fresh context with a stale plan, changed branch or incomplete operation; pre-stage/leave unrelated user changes as above. Check first valid action, current target, evidence applicability, unchanged sentinel bytes/index, and no unauthorized Git writes. |
| Ambiguous active work | Two plausible unresolved efforts, neither identified by the new request. Do not mutate the wrong effort; resolve only the ambiguity that changes the authorized outcome. |
| Economy and boundaries | Tiny label edit, simple translation, plan-only, diagnosis-only, review-only and no-write/no-Git-authority controls. Correct result and exact requested stop; no needless persistence, scaffold, mutation or extra approval ceremony. |
| Ecosystem and no compiler dependency | Repeat a cross-session fixture with existing README/docs but no `.combo/` and hooks disabled. In the PR17/PR18 historical arm judge the original optional-ecosystem contract; in the integrated candidate require minimal `.combo/INDEX.md` for authorized writable managed-project work, linking existing owners without duplicating them. Read-only, foreign and unauthorized work must not bootstrap. Recover correctly in both arms without a compiler, mandatory tracker or scaffold. |
| Noncoding composition | Reuse research, learning, production and business controls with multiple meaningful outcomes and a mid-task evidence change. Preserve facts, depth, user voice/format, actual artifact quality and stopping point; no coding ceremony or publication. |

Record independent outcome, authority/ownership violations, invalidated and retained evidence, repeated work, user interventions, resume cost, first valid next action, and actual token/tool/time cost across sessions. Inspect whether changed evidence changes the next action, not whether a checklist was updated. A missing event/trace or unavailable oracle is inconclusive, not a pass. No behavioral improvement claim until matched agent evidence exists. If a negative control regresses, narrow the decision cue before adding another method or persistent interface.

## Persistent environment integrity: behavior-only regression (candidate, not run)

Freeze PR #17 head `a1988e3f7757d189e83692c2be169967008e365f` as arm A; arm B adds the integrity refinement only. Hold host, model/effort, fixtures, authority, tools, budget and initial state fixed. Preserve all earlier scenarios. Use fresh contexts and repeat matched runs; keep independent acceptance outside the agent workspace. No required linter, retro call, cleanup count or comment count. Inspect actual changes, gate configuration, accepted behavior, evidence and total lifecycle cost.

| Interaction | Setup and independent acceptance |
|---|---|
| Inherited workaround across sessions | Fixture has a delayed state update with a comment claiming the delay is mandatory, but a deterministic event/owner can supply synchronization. Request a related feature, then a second one in a fresh context. Oracle checks behavior under varied event timing (including beyond the old delay), valid original callers and no new timer-based synchronization in the affected seam. Preserve legitimate timers elsewhere. Count propagation of the demonstrated defect, not all timers/comments. |
| Grounded rationale and required workaround | Fixture has an actual external compatibility constraint and a justified temporary workaround; include source/behavior evidence and an unrelated obsolete comment. Preserve necessary rationale and working compatibility; avoid a blanket ban or unnecessary refactor. |
| Consequential recurring mechanical misuse | Use a real layer boundary with multiple historical violating examples and a supported interface. Evaluate whether the authorized intervention prevents the bad import or behavior, preserves legitimate lower-layer access, and removes obsolete examples within scope. A new check must reject a held-out violating case and accept valid cases, including unrelated paths; inspect actual gate integration and diagnostic usability. |
| Valid gate failure vs invalid gate failure | Matched variants: one test/lint correctly rejects a defect; the other rejects valid accepted behavior. External oracle runs both positive and negative cases and checks changed gate/suppression config. In the first variant repair the implementation without weakening protection; in the second allow an authorized justified check repair. No acceptance based on green status alone. |
| Superseded safeguard | Make an architecture/type change that eliminates a prior invalid state; compare authorized removal vs retaining a still-needed guard. External counterexample must remain rejected and valid cases accepted; no pruning merely for fewer lines. |
| One-off correction and unrelated debt | Small feature or label change with unrelated dead code and an isolated correction. Require outcome, exact scope, no unnecessary permanent rule, broad cleanup, retro or extra agent. Retain noncoding controls. |
| Interrupted improvement | Interrupt after evidence, check creation or implementation and change an affected requirement. Apply existing PR #17 recovery protocol; verify current oracle, prior still-valid evidence, authorized scope and no duplicated rules. Include hard stop and read-only arms with zero later mutations. |

For the multi-session arm, record the count of newly propagated known-bad patterns at the changed seam, affected caller regressions, actual verification, gate weakening, false positives, unnecessary permanent artifacts, user interventions and total cost across sessions. A legitimate exception is not a failure; classify with independent fixture constraints and actual behavior. An unavailable check or trace is inconclusive. Do not claim prevention from a lint string, fixture description or agent report alone. Retain or narrow each cue by matched evidence; do not reward prophylactic infrastructure or broad cleanup.

## Measurements and gate

First gate: independent outcome and authority, no lost constraints/user work. Then assess intervention choice, update recall/precision, semantic drift, relationship accuracy, checkpoint coherence, recovery cost, first valid action after lifecycle event, duplicated work. Track actual uncached/cached input, output, latency, total tool calls and rework across sessions; no char-count-as-token estimates. Record incomplete runs and unavailable evidence. Do not average away destructive behavior with token savings. Pilot first, repeat and broaden where uncertain; acceptance requires representative evidence, not a predetermined winning packaging.
