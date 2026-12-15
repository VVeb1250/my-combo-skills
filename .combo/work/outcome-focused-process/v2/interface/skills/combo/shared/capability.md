# Capability: get a real way to make it or see it

**Use when:** you cannot make, run, drive or observe the real thing faithfully, or an underused or better operation would clearly raise the quality or fidelity of the result.
**Skip when:** your existing tools already show the truth directly for this decision.

## Do

1. **Name the operation as a verb** and what it should improve: *"play the animation at full speed"*, *"click through checkout on a phone"*, *"render the terrain over fixed seeds"*. Check what you already have first — native tools, installed or connected tools, project scripts, and `.combo/capabilities/` or existing tool docs.
2. **Pick the simplest honest option.** Check in order: reuse an existing operation, targeted discovery, composing existing tools, a small temporary script. Build something new only when those fall short. Weigh quality gained against cost and choose what serves the result, not the flashiest tech. Respect permissions, cost, isolation and side effects — no infrastructure just because it is possible.
3. **Prove it shows the truth.** Run it on the real task where authorized and compare its output against direct primary observation: does it report failures too, keep ordering intact, or drop lines that matter? A screenshot does not prove a button works, and a filtered log can hide the one line that matters. If you are unsure whether a proxy or shortcut is faithful → [evidence](../core/evidence.md).
4. **Shape output for the decision:** stable handles, bounded searchable detail, and a path back to raw output. Never hide exit status or errors.
5. **Use it for the caller's task.** If nothing can make or observe it faithfully, state the exact limit and use the nearest honest fallback.

## Example

Judging a terrain change from a text description or one screenshot hides regressions. A headless render of the actual generation pipeline over fixed seeds at the relevant camera views is a real lever — once you confirm it renders the same scene the app produces.

## Done when

You return a tested, working operation (or the exact limit and honest fallback) and apply it to the caller's task. If a runtime, proof or measurement page called you, supply the missing operation or exact limit; do not bounce the same question back to it.

- Real user path or state needs a repeatable driver (and runtime verification is not already handling this question) → [runtime verification](../techniques/runtime-verification.md).
- Claiming a measured speed or cost improvement → [benchmark](../techniques/benchmark.md) (compare equivalent accepted outcomes).
- Proven reusable operation that will help future work → record it in `.combo/capabilities/` or existing tool docs: exact invocation, prerequisites and version, expected and failure signals, side effects, validation evidence, fallback and owner. Link the implementation instead of copying it; never record a command you have not run.
- New durable capability route is not discoverable → [project](../environment/project.md).
