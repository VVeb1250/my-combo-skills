# Realization and behavioral implementation

## Prepare the change

Take the ready task from the plan when one exists. Use its relevant spec, knowledge, actual baseline, ownership and callers; fill only missing context. For a tiny understood edit, use the focused direct path. Before consequential edits establish independent expectations. If the task still depends on unresolved intent, mechanism or authority, settle it through [alignment](alignment.md), [design](design.md) or [specification](specification.md); use [planning](planning.md) if dependencies need coordination. If an earlier binding premise is invalidated, use [work control](work.md) before continuing affected tasks. Do not begin dependent construction by guessing its prerequisites, even for reversible edits or a first version. If a human-owned answer is needed, return to alignment and yield for it; resume this objective only when its prerequisite is established.

Before adding a mechanism, inspect whether obsolete ownership or a misleading inherited pattern needs [gardening](gardening.md); rework a falsified design at its cause, preserving valid behavior. Migration follows the transition contract and caller discipline in design.

## Construct and observe

If you cannot yet establish feasibility or visual/emergent behavior, run a bounded [experiment](experiment.md) first. When execution or observation materially limits fidelity or iteration cost, use [capability engineering](capability.md) to validate a better lever, then use it on this slice.

Choose the construction approach by the actual problem, not diff size. For a known behavior, build a vertical slice with a public expectation. For a repair, establish the causal mechanism and verify the original surface. For refactor, pin valid behavior; for invalid design, rework from the corrected contract; for migration, compare target state, affected callers, compatibility and recovery. Preserve valid results from earlier attempts. Inspect relevant input/state/constraint → decision → actual output before accepting consequential behavior. A favorable result alone does not establish that the mechanism caused it.

## Behavioral feedback loop

Derive an observable expectation from accepted intent or independent worked examples. Select the smallest existing public seam that exposes the real behavior; state what it catches and misses when consequential. Confirm with the user only when the seam changes a user-owned choice, not for routine test placement.

**Red → mechanism → green → next slice.** For testable new behavior or reproducible defects, choose one meaningful scenario. Run a failing check on the missing behavior and inspect the failure reason. Build the smallest complete mechanism; observe green for the intended reason, then choose the next meaningful tracer-bullet slice using what the last cycle taught. Do not ship temporary fake behavior.

**Distinguish mechanism from shortcut.** Build the required dependence on relevant inputs, state and constraints; challenge consequential input-dependent behavior with a contrasting case or invariant that distinguishes the mechanism from a fixture-specific shortcut. Legitimate constants, configuration, test fixtures and domain exceptions remain valid. Do not bulk-write imagined tests, assert internal call shapes, or compute the oracle using the production algorithm.

**When feedback is wrong.** Investigate an unexplained failure through [diagnosis](diagnosis.md), correct the actual cause and verify the original symptom; do not simply try another patch. If it disproves an earlier premise, revise the affected design/plan through [work control](work.md) before continuing.

**Choose appropriate evidence.** Existing passing coverage is not a RED; if a useful RED cannot be run, state the limit and use the closest actual observation. Refactor when justified, not compulsorily each cycle. Inspect real callers and rejection paths. Characterize intended behavior before structural refactors; for rework define scenarios independently of the invalid premise and update obsolete expectations with explicit rationale, never to hide failure.

Prefer deterministic fixtures, isolated state and pinned seeds; use property-based tests only when a meaningful independent invariant and non-vacuous inputs justify them. Retain counterexamples. Avoid redundant reads, repeated reasoning and manual loops; reuse applicable shortcuts or batch deterministic work without weakening coverage. Reuse installed tests and gates; focused checks while iterating, broaden for affected interfaces, build/config changes, trust boundaries, integrated or explicitly requested coverage. Reuse evidence only while relevant inputs and revision remain valid.

## Complete the slice and continue

Before closing a consequential affected slice, inspect and apply [gardening](gardening.md) to obsolete paths, failed-attempt residue, structural friction and unsupported rationale. If credible recurrence risk warrants prevention, use ordinary correction in [improvement](improvement.md), not retro. Verify changes that invalidate earlier evidence. When a workaround is genuinely required, keep its reason, limit and condition for retirement grounded and discoverable at its owner. Avoid unrelated cleanup; adapt the working plan only when a discovery affects acceptance or authorized risk.

As a meaningful slice closes, patch affected [wiki claims](wiki.md) and preserve an authorized [checkpoint](git.md) before accumulating unrelated risk. For tiny understood changes do a focused check; for uncertain algorithms or emergent/visual results use an actual [experiment](experiment.md) instead of fake test-first ritual. Check integrated acceptance with [assurance](assurance.md); close the slice as verified only when its actual result and required evidence are established. Otherwise keep the affected obligation open or blocked and report it; continue independent ready work only. If this is part of a plan, return the actual result and evidence to the task loop; update affected work and prepare the next ready task via [planning](planning.md) only when continuing is authorized. If no work remains, verify the requested integrated outcome or stop at the requested boundary. Keep the actual task status distinct from work acceptance. If a material process-level failure emerges, use the selective retrospective branch of [improvement](improvement.md); ordinary successful closure does not trigger retro.
