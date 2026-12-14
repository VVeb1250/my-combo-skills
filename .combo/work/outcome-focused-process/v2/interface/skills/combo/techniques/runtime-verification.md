# Runtime verification capability

**Use when:** a consequential claim needs repeatable driving and observing of the actual product surface and existing checks do not suffice, or when maintaining a project's existing runtime harness. For a reusable harness, the deliverable is a faithful capability, not a generic launcher or an assertion that a test count proves the user experience. For a scoped observation, return actual evidence to the caller; do not create a harness by default. For a single simple check use the native surface directly if cheaper. A DOM or accessibility tree can establish semantics, not visual discoverability. An agent walkthrough is not human experience evidence. Preserve independent expectations and the caller's claim scope.

## Discover the real surface

Interview the repository: user-facing routes/commands/API/library/mobile/desktop surfaces, actual documented launch/build path, environment and auth prerequisites, seed/migrations/readiness, existing control/test harness, observable effects and safe isolation. Prefer native scripts and stable handles (real route, ARIA label, command, selector, public API) to coordinates or private setters. Determine whether instances share data, ports or profiles; isolate if possible, never double-drive a shared instance unsafely. Only ask human for a material access/experience decision the system cannot supply. Establish a usable baseline; if it cannot run, diagnose within scope or report why the capability is unverified. Mark temporary scaffolding and its cleanup; never hide a product dependency with a fake test path.

## Expose a usable control loop

A reusable capability documents only the actual relevant steps and exact invocations; skip unnecessary server phases for short-lived commands. Each section has an observable purpose:
- **Feature map:** identify user-facing behavior, subfeatures/entry paths, actual source owner, prerequisites/gotchas, how to drive, expected observable result and side effects, coverage/limits. Start with consequential features; expand affected consumers over time. Keep it near the domain/capability owner; link existing feature maps rather than create a duplicate directory. One convenient route does not cover other required routes.
- **Launch:** use actual build/run command, version, seed/data and isolation. Confirm usable readiness (not just process alive or port open). For a short-lived CLI build once where useful and drive isolated invocations.
- **Doctor:** cheap read-only check of instance identity/ownership, correct build, readiness and relevant auth or state. Use before first drive, fresh sessions as needed, and after surprising or failed behavior; reset/relaunch a wedged instance rather than hope.
- **Drive:** exercise the real intended public path with controlled inputs and stable handles. Mocks only at appropriate external boundaries and declare their limits. Verify dry-run/test-mode side effects rather than trusting names; avoid unintended network or production effects.
- **Observe/evidence:** capture action, actual resulting state, relevant failure/exit signals and side effects (including persistence or data changes where claimed). Distinguish visible result from behavior, proxy from matching surface. Link applicable revision, inputs, conditions and limitations. Preserve evidence outside disposable runtime scratch when needed.
- **Cleanup:** tear down only owned resources and residue, including failed attempts; use actual instance identifiers not broad process names. Keep required evidence intact and confirm it remains accessible. Respect hard stop; do not execute further cleanup after it. Document executable helper invocations, preconditions and fallback.

Run the generated loop end-to-end on a representative real feature before calling it validated: launch/doctor if relevant, drive, observe independent expected result (and discriminating failure path where consequential), cleanup, check evidence survival. Correct failed iterations and re-drive what changed; do not treat one feature as proof of all features. If tested only in a stand-in environment, state differences and target claims that remain unverified. Use it for the parent task after validation.

## Maintain a live feature map

For scoped change, inspect changed interfaces/consumers and map entries; re-drive affected claims. For an explicitly requested whole-map audit: reconcile index with actual feature files/owners and recently changed real surfaces; derive source-grounded recipes for each feature; merge overlapping recipes into economical compatible states; exercise each mapped feature on its actual surface (or mark precisely unreachable with missing prerequisite and route attempted). Do not substitute source review for live evidence. Serialize driving of genuinely shared state or isolate independent actors; single agent by default. Doctor after unexpected behavior; preserve evidence and clean owned residue after each failed iteration where permitted. Re-drive any harness repair before declaring it verified.

Triage discrepancies: doc drift → correct description; harness gap → repair capability; real product regression → report or route to product owner only with repair authority. Audit-only requests do not authorize product or capability edits. Keep source and live coverage honest: clean, changed or blocked/partial, including unreachable prerequisites and untested surfaces. No required PR, whole-map audit every task, fixed cadence or new framework. Return result and limitations to the actual caller.

## At the point of need

- Runtime needs a missing operation or faithful fallback beyond this method: [shared/capability.md](../shared/capability.md). Supply the missing operation or precise limit; do not re-enter same runtime question
