# Capability: find or build a way to make and see the real thing

**Use when:** an operation for creating, running, driving or observing could materially improve the intended result, including higher fidelity or richer expression, not only a missing tool. Also when you cannot faithfully see or measure what you need to judge.

## Do

1. Name the operation and what it should improve. Check underused capabilities first: native tools, installed or connected tools, project scripts. Project may already have one → read its invocation and limits in `.combo/capabilities/ or existing tool docs`.
2. Compare achievable quality and cost against the familiar approach: reuse, targeted discovery, composition, a small temporary lever. Prefer the simplest faithful operation, not the most impressive technology. Respect permissions, cost, isolation and side effects. No infrastructure just because it is possible.
3. Validate by actually running it where authorized, against the original surface and independent primary observations: success and failure signals, ordering, omissions, limits. A screenshot, filtered output or proxy is not equivalent unless the claim allows it. Proxy faithfulness uncertain → [evidence](../core/evidence.md).
4. Shape its output for the decision: stable handles, bounded searchable detail, a raw fallback; never hide exit status or failures.
5. Use it for the caller's task. If it is absent or insufficient, report the exact limit and use a faithful fallback.

## Example

Judging a terrain change from a description or one screenshot is not enough. A headless render of the actual generation pipeline over fixed seeds at the relevant views is a real lever, once you confirm it renders the same scene the app would.

## At the point of need

- A real user path or state needs a repeatable driver, and runtime verification is not already handling this question → [runtime verification](../techniques/runtime-verification.md)
- A claimed measured cost or speed improvement → [benchmark](../techniques/benchmark.md): compare equivalent accepted outcomes
- A proven reusable operation will help future work → write it to `.combo/capabilities/ or existing tool docs`: exact invocation, prerequisites and version, expected and failure signals, side effects, evidence, fallback, owner. Link the implementation; no placeholders presented as runnable.
- The new route is not discoverable → [project](../environment/project.md)

If a runtime, proof or measurement page called you, supply the missing operation or the precise limit; do not send the same question back to it.
