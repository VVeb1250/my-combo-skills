# Runtime verification: drive and observe the real product surface

**Use when:** a consequential claim needs repeatable driving and observing of the actual product surface and existing checks do not suffice, or when maintaining a project's existing runtime harness.

## Scope boundaries

- For a reusable harness, the deliverable is a faithful capability — not a generic launcher or an assertion that a test count proves user experience.
- For a scoped observation, return actual evidence to the caller; do not create a harness by default.
- For a single simple check, use the native surface directly if cheaper.
- A DOM or accessibility tree can establish semantics, not visual discoverability.
- An agent walkthrough is not human experience evidence.
- Preserve independent expectations and the caller's claim scope.

## 1. Discover the real surface

- Interview the repository: user-facing routes, commands, API/library/mobile/desktop surfaces, actual documented launch/build path, environment and auth prerequisites, seed/migrations/readiness, existing control/test harness, observable effects and safe isolation.
- Prefer native scripts and stable handles (real route, ARIA label, command, selector, public API) over screen coordinates or private setters.
- Check whether instances share data, ports or profiles; isolate if possible, and never double-drive a shared instance unsafely.
- Only ask a human for a material access or experience decision the system cannot supply.
- Establish a usable baseline; if it cannot run, diagnose within scope or report why the capability is unverified.
- Mark temporary scaffolding and its cleanup; never hide a product dependency with a fake test path.

## 2. Expose a usable control loop

Document only the actual relevant steps and exact invocations (skip unnecessary server phases for short-lived commands):

- **Feature map:** record user-facing behavior, subfeatures/entry paths, actual source owner, prerequisites/gotchas, how to drive, expected observable result and side effects, and coverage/limits. Start with consequential features and expand affected consumers over time. Keep it near the domain/capability owner; link existing feature maps rather than creating a duplicate directory. One convenient route does not cover other required routes.
- **Launch:** use the actual build/run command, version, seed/data and isolation. Confirm usable readiness (not merely process alive or port open). For a short-lived CLI, build once where useful and drive isolated invocations.
- **Doctor:** cheap read-only check of instance identity/ownership, correct build, readiness and relevant auth or state. Run before the first drive, in fresh sessions as needed, and after surprising or failed behavior; reset or relaunch a wedged instance rather than hoping.
- **Drive:** exercise the real intended public path with controlled inputs and stable handles. Use mocks only at appropriate external boundaries and declare their limits. Verify dry-run or test-mode side effects rather than trusting names; avoid unintended network or production effects.
- **Observe and preserve evidence:** capture the action, actual resulting state, relevant failure/exit signals and side effects (including persistence or data changes where claimed). Distinguish visible result from behavior, and proxy from matching surface. Link applicable revision, inputs, conditions and limitations. Preserve evidence outside disposable runtime scratch when needed.
- **Cleanup:** tear down only owned resources and residue, including failed attempts, using actual instance identifiers rather than broad process names. Keep required evidence intact and confirm it remains accessible. Respect hard stop — execute no further cleanup after it. Document executable helper invocations, preconditions and fallback.

## 3. Validate the loop end-to-end

- Before calling a reusable loop validated, run it end-to-end on a representative real feature: launch and doctor (if relevant), drive, observe an independent expected result plus a discriminating failure path where consequential, clean up, and confirm evidence survives.
- Correct failed iterations and re-drive what changed; never treat one feature as proof of all features.
- If tested only in a stand-in environment, state the differences and which target claims remain unverified.
- After validation, use the loop to settle the parent task's claim.

## 4. Maintain a live feature map

- **For a scoped change:** inspect changed interfaces, consumers and map entries, and re-drive affected claims.
- **For an explicitly requested whole-map audit:**
  - Reconcile the index with actual feature files/owners and recently changed real surfaces.
  - Derive source-grounded recipes for each feature; merge overlapping recipes into economical compatible states.
  - Exercise every mapped feature on its actual surface (or mark it precisely unreachable with the missing prerequisite and route attempted). Never substitute source review for live evidence.
  - Serialize driving of genuinely shared state or isolate independent actors; use a single agent by default.
  - Run `doctor` after unexpected behavior; preserve evidence and clean owned residue after each failed iteration where permitted.
  - Re-drive any harness repair before declaring it verified.
- **Triage discrepancies:**
  - Doc drift → correct the description.
  - Harness gap → repair the capability.
  - Real product regression → report or route to the product owner only with repair authority.
  - Audit-only requests authorize neither product nor capability edits.
- Keep source and live coverage honest: `clean`, `changed` or `blocked/partial`, including unreachable prerequisites and untested surfaces.
- Do not impose a required PR, whole-map audit on every task, fixed cadence or new framework.

## Done when

- Return actual runtime observations (or the validated capability and honest coverage statuses) plus exact limits to the actual caller.

## Open next at the point of need

- Runtime needs a missing operation or faithful fallback beyond this method → [capability](../shared/capability.md): supply the missing operation or precise limit; do not re-enter the same runtime question.
