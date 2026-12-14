# Delivery: authorized handoff or publication

**Use when:** the user asks for a handoff, PR, publication, release or deployment. Accepting the artifact and authority over the destination are separate; never infer permission from an accepted design, a commit or a build.

## Do

1. Recover the agreed artifact and revision, recipients or target, required format, gates, evidence and permissions. Before delivery or any retry → inspect the actual artifact, target and side-effect state in `Actual artifacts / tests / evidence / Git`.
2. Delivery claim or artifact fidelity not established → [evidence](../core/evidence.md).
3. For a human reviewer or PR, give the smallest useful visual (diff sketch, call tree, state diagram or real screenshot), the outcome in plain words, real before and after, limits, reversibility and blast radius. Never fabricate a before state.
4. Deliver in dependency order with native tools and project gates. Do not auto-push, merge, publish, deploy or force-update shared refs from a "ready" or review request. For an uncertain earlier side effect, inspect the destination; never duplicate sends or irreversible actions.

## Done when

You report the actual state reached (queued, uploaded, merged, deployed and usable are different), the evidence, rollback limits and what remains. Ready is not delivered; delivered is not operationally verified.
