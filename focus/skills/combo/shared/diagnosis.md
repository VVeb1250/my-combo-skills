# Diagnosis: find the cause before changing anything

**Use when:** something is broken, slow, flaky or wrong, a fix failed to clear the symptom, or a result disappoints without a supported cause.

## Do

1. **State expected vs observed.** Name what should have happened and what happened instead. Take "should" from the written rule, not from the code; when the result runs but looks or behaves wrong and no rule says how it should → [specification](specification.md#when-the-user-says-something-is-wrong): return one sentence to check against. If a trace, profile, dump or log already exists, inspect it before paying to reproduce ([capture forensics](#capture-forensics)).
2. **See it happen on the real surface.** Reproduce or inspect with the tightest faithful loop: an existing test, a direct call, a real user journey, a seeded replay or targeted instrumentation. For intermittent failures, measure the rate and pin order, timing, inputs and state. Mark what is confirmed, inferred and unknown. If you cannot reproduce it, say so — never invent a cause.
3. **Trace backward to the owner.** Follow `input → state → decisions → output` to the first broken invariant and the component that owns it.
4. **Suspect more than one cause.** Write down at least two explanations that would produce this symptom, and run the observation that rules one out. When competing causes both fit → [experiment](experiment.md).
5. **Distinguish valid failures from impossible states.** Decide whether this is a legitimate failure state that needs handling or an impossible state that must be prevented at its producer. Never add guards that hide a broken model.
6. **Stop patching when reality disagrees.** If two fixes left the same symptom, or evidence already shows a structural contradiction, stop: name the assumption both fixes shared and test it directly. A recent change or bisected first bad commit is a lead, not proof of mechanism. For subjective or experiential deficits, ground the exact moment and effect first and treat causes as hypotheses until a comparison supports them.

## Example

- **Wrong:** add a null guard at the UI crash site after an earlier fix failed, then report "fixed" because the error stopped throwing.
- **Right:** list two causes (stale client cache vs dropped field from the API), inspect the live response to rule one out, fix the producer that dropped the field, and rerun the original UI flow.

## Open next at the point of need

- Actual failure cannot be observed faithfully → [capability](capability.md): acquire the observation.
- Specialist causal knowledge needed → [expertise](expertise.md).
- Failure may be in the verifier or the claim → [evidence](../core/evidence.md): check an independent expectation on the real surface.
- Conflicting state, races, cancellation, resource lifetime or invalid transitions → [state and lifetime](../techniques/state-lifetime.md): trace the actual writer and an adversarial ordering.
- Slow operation from database round trips, query execution or data distribution → [query diagnosis](../techniques/query-diagnosis.md): trace real callers and compare faithful plans and timings.

## Capture forensics

Establish the capture's format, origin, revision, conditions and what it measures. Use a faithful parser or query to reduce large captures into a queryable shape (stacks, events, samples, retainers, waits) without losing ordering, counts, units, rare failures or raw references. Narrow by symptom: hot stacks to the limiter, retention chains to roots, blocked threads to wait dependencies, event sequences to the violated invariant. Map findings to source. Missing symbols or a partial capture limit the claim.

## Done when

You return the supported cause (or the narrowed suspects and what separates them), the evidence, confidence and limits, the affected owner and a proportionate next step. Diagnosis-only stops here. An authorized caller repairs at the causal owner, removes changes made for refuted theories, and reruns the original symptom on the original surface plus adjacent behavior — a passing unit test does not prove a UI bug is gone. If the cause breaks an assumption the plan rests on, the caller updates work; never silently change the contract.
