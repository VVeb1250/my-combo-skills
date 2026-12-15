# Delivery: hand it over for real

**Use when:** the user explicitly asks to hand off, send, publish, release, deploy or open a pull request.
**Skip when:** you are only finishing local work or reviewing — accepting an artifact and authority over the destination are separate. Never infer permission to deliver from an approved design, a commit or a passing build.

## Do

1. **Confirm what goes where:** exact artifact and revision, destination or recipients, format, project gates, required evidence and permissions.
2. **Inspect the real thing before sending or retrying.** Check the actual artifact, destination and side-effect state in `Actual artifacts / tests / evidence / Git` — not the folder you think it came from. Look for secrets, drafts and other people's changes. If a delivery claim or artifact fidelity is not yet verified → [evidence](../core/evidence.md).
3. **Prepare clear handoff context.** For a human reviewer or PR, include the smallest useful visual (diff sketch, call tree, state diagram or real screenshot), what changes for people in plain words, real before and after (never fabricate a before state), how you checked it, limits, blast radius and how to undo it. Confirm first before any step that cannot be undone.
4. **Deliver once, in order.** Run in dependency order using native tools and project gates. Never auto-push, merge, publish, deploy or force-update shared refs from a "ready" or review request. If an earlier attempt may have gone through, inspect the destination first — never duplicate sends or irreversible actions.
5. **Verify at the destination afterwards.** Queued, sent/uploaded, merged, live/deployed and working for people are distinct claims; check and report only the ones you observed.

## Done when

You report the actual state reached at the destination, the evidence supporting it, rollback limits and anything still open. Ready is not delivered; delivered is not operationally verified.
