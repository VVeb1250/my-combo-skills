# Adaptive planning and task preparation

Use when dependencies, consequential uncertainty or multiple meaningful outcomes need coordination. For a clear bounded change act directly; no mandatory plan file, RTCC form or task tracker. Use [work control](work.md) only when a material change or blocker affects the existing work, not to manage each task.

## Establish target and delta

Recover requested stopping point, current authority, binding design revision, required acceptance and actual baseline. Compare desired with actual: preserve, reuse, remove, repair, extend or create. Inspect affected owners and actual callers; do not plan against a guessed baseline or discard valid prior work.

Separate design exploration (resolve decisions/feasibility) from implementation (realize established behavior). A long uncertain design uses [wayfinding](wayfinding.md); an implementation plan must not silently turn an unresolved design into assumed requirements. A bounded decision experiment may be ready while production is blocked; its objective is evidence for a named decision, not construction of an assumed answer. A human-owned prerequisite is not ready until answered or delegated.

## Derive outcomes and dependencies

Decompose by meaningful observable results, not activities or file count. Prefer vertical tracer bullets through real behavior when possible; use genuine foundations, risk probes, integration, migration, verification and production slices as required. Each near task should resolve a defined outcome whose result/acceptance enables a next decision or dependent task. Merge tiny related work; split when risk, evidence or dependencies require. Do not invent dependencies just to order a list.

For a wide interface/schema change that cannot land as independently green vertical slices, consider expand–contract: introduce a compatible new form, migrate actual consumers in verifiable batches, and retire the old form only after all required consumers have moved. If temporary coexistence is infeasible, isolate the dependent work and make the integration check an explicit blocking obligation; do not claim each batch is independently releasable. Preserve required compatibility, not permanent duplicate paths.

Map actual prerequisites (decision, design, data/environment, capability, evidence or implementation/integration). For an unresolved intent or mechanism, resolve it through [alignment](alignment.md) or [design](design.md); use [specification](specification.md) for missing binding contract/authority, [experiment](experiment.md) for uncertain feasibility and [assurance](assurance.md) for missing proof. Make a prerequisite task when an action/resource is needed; use [human-assisted execution](human-assisted.md) for human-only prerequisites. Keep far work coarse, near work verifiable, active work precise. Start with a task whose prerequisites are satisfied; prioritize risk reduction, user priority, cost/value and useful sequence, not earliest list index. If blocked, do independent authorized tasks unless paused/stopped.

## Prepare next task just in time

Prepare the delta from the already established work context. Use [wiki](wiki.md), actual source and evidence to fill missing or stale decision-relevant context; preserve governing cross-domain constraints even when outside the immediate files. Do not reconstruct the entire plan or spec for each task. Establish:
- outcome and intended observable result; requested authority and stopping point;
- relevant binding design, mechanism, constraints/valid behavior and owner/callers;
- actual baseline/ownership, dependency readiness, outside-scope work;
- independent expectations, verification surface, evidence needed and known limits.

This is a logical task contract, not a required new file; RTCC may organize it but cannot ensure correctness. Readiness is task-specific: an experiment needs a meaningful uncertainty and faithful probe; discovery needs the question/owner; an implementation slice needs settled consequential behavior, available prerequisites and viable route; verification needs claim, subject and observable evidence. If a material prerequisite is unresolved, choose the task that resolves it instead of pretending dependent execution is ready.

## Hand off the next task and keep the plan current

For planning-only requests, deliver the plan and stop. For authorized execution, provide the next ready task and its prepared context to the current work (e.g. [implementation](implementation.md) for construction or [experiment](experiment.md) for a probe). After its result, update the plan and prepare the next ready task. When planned tasks are exhausted, identify remaining integrated acceptance obligations for [assurance](assurance.md). Do not run a second execution loop or require another plan review at each task.

Track meaningful work state as needed: pending (dependencies not established), ready (can act), active (being resolved), verified (required local evidence available), accepted (scope obligations satisfied), blocked/paused/canceled/superseded. A verified task may still require integration or human validation at work level. When proof fails reopen the affected task; when a contract or dependency changes identify affected tasks and evidence, preserve unaffected work, supersede obsolete goals and replan only what depends on the change. Do not use status labels instead of observing actual results. Update strategy, plan and tasks together. Exit with an executable next task or a precise blocker/owner, or established completion if no obligations remain. After a slice, use its findings and applicable evidence to choose the next ready task. If a material earlier premise changes, reconcile affected work through [work control](work.md) instead of restarting the plan.

Persist a recoverable plan/frontier at meaningful changes when reconstruction is costly and writes authorized; follow the [work record](ecosystem.md) and [checkpoint](continuity.md) contracts. Reuse existing trackers, not duplicate them. After interruption use [continuity](continuity.md) to inspect actual state before trusting task status. Never continue after hard stop.
