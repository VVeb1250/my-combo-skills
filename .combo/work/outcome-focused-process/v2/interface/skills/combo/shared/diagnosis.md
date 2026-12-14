# Diagnosis: find the cause before changing anything

**Use when:** an observed failure, regression, slowness, wrong result or quality deficit has no supported explanation.

## Do

1. State the symptom against the expected behavior or intended quality. If a trace, profile, dump or log already exists, read it before paying to reproduce ([capture forensics](#capture-forensics)).
2. Reproduce or inspect the failure on the relevant surface with the tightest loop: an existing test, a direct call, a real journey, a seeded replay, targeted instrumentation. For flaky failures, measure the rate and pin time, inputs and state. Mark what is confirmed, inferred and unknown.
3. Trace input → state → decisions → output to the first violated invariant and its owner.
4. List the plausible causes and run the observation that would refute one of them. Competing causes need a discriminating probe → [experiment](experiment.md).
5. Decide whether this is a legitimate failure state that needs handling or an impossible state that must be prevented at its producer. Do not add guards that hide a broken model.
6. Avoid symptom patches, after-the-fact justification, and accepting a cause because the story sounds plausible. For subjective deficits, ground the perception first and treat causes as hypotheses until a comparison supports them.

## Reset the premise

If two fixes left the same symptom, stop patching: find what both assumed and test that directly. If evidence already shows a structural contradiction, test it now. A bisected first bad commit is a lead, not the mechanism.

## At the point of need

- The failure cannot be observed faithfully → [capability](capability.md): acquire the observation
- Specialist causal knowledge needed → [expertise](expertise.md)
- The failure may be in the verifier or the claim → [evidence](../core/evidence.md): compare an independent expectation on the real surface
- Conflicting state, races, cancellation, resource lifetime or invalid transitions → [state and lifetime](../techniques/state-lifetime.md): trace the actual writer and an adversarial ordering
- Slow operation from round trips, query execution or data distribution → [query diagnosis](../techniques/query-diagnosis.md): trace real callers, compare faithful plans and measurements

## Done when

You return the supported cause or the narrowed possibilities, the evidence, confidence and limits, the affected owner and a proportionate next step. Diagnosis-only stops here. The authorized caller repairs at the causal owner, removes changes made for refuted hypotheses, and reruns the original symptom on the original surface plus adjacent behavior; a passing unit test does not prove a UI bug is gone. If a premise is invalidated, the caller updates work; do not silently change the contract.

## Capture forensics

Establish the capture's format, origin, revision, conditions and what it measures. Use a faithful parser or query; reduce a large capture to a queryable shape (stacks, events, samples, retainers, waits) without losing ordering, counts, units, rare failures or raw references. Narrow by symptom: hot stacks to the limiter, retention chains to roots, blocked threads to wait dependencies, event sequences to the violated invariant. Map findings to source. Missing symbols or a partial capture limit the claim.
