# Evidence: check the claim against the real thing

**Use when:** reviewing work, verifying a claim, testing a user journey, or about to say "done", "works", "fixed" or "verified".

## Do

1. **Name the exact claim.** "It works" is too vague to fail; *"a customer who books on a phone gets confirmation and the slot disappears for others"* can be tested. Pin the scope, actual subject/revision, binding requirements and prior evidence by inspecting `Actual artifacts / tests / evidence / Git`. Earlier evidence still counts only while subject, inputs, dependencies, environment and check method remain unchanged.
2. **Separate the kinds of claim** (one does not prove another): mechanism correctness, integrated outcome, fidelity to a reference, human experience, user acceptance.
3. **Try to prove it wrong** using the cheapest faithful surface that would fail if the claim is false:
   - Logic → independent expectation (from the requirement, not from the code) plus a contrasting case you did not build around (empty state, error, second user, small screen). A build, favorable seed or proxy score proves only itself.
   - Interaction → real UI state and persistence across restarts at relevant viewports.
   - Visuals → actual renders; motion → real playback; games → playable sessions; generated systems → integrated output over several fixed seeds; research → primary sources.
4. **For experiential or open-ended quality**, go through the integrated work as its audience would. Describe what happened at a specific moment, what weakened the intended effect, and the likely cause (wrong quality driver, missing knowledge, inadequate operation, weak coupling or faulty mechanism). Return that causal diagnosis to the caller; refocus or edit only if authorized.
5. **Keep observed fact, inference, model judgment and human validation apart.** Agent walkthroughs and automated play are not human experience.

## When a check fails

Treat failure as evidence. Work out which is wrong: the result, the decision behind it, or the verifier. Never weaken a valid check or edit a test to match broken behavior. Swapping in an easier measure than the rule states is weakening too: the rule stays failed until it passes as written or the user changes it. Report a reachable failing case, the owner, the consequence and how strong the evidence is. Unexplained contradiction needing a cause → [diagnosis](../shared/diagnosis.md); only the authorized owner repairs.

## Cross-boundary risk

When safety depends on something outside the diff, name the smallest load-bearing claim and trace beyond direct callers: serialized data, lifecycle/ordering, versioned contracts, downstream consumers, config and library behavior. Try to break it with a focused real-code test; a caller list is not proof.

## Visual parity

Use only when a reference appearance must be preserved. Capture the baseline first under matching viewport, framing, fonts, assets, state and time; use exact pixels only when truly required, otherwise a justified tolerance plus reviewed perceptual checks. Inspect meaningful differences and check interaction separately. No baseline means unverified. Never edit the baseline or harness to pass, and never demand pixel parity from open-ended art.

## Done when

Every claim is sorted into `accepted`, `verified (pending integration or human judgment)`, `partial`, `blocked` or `unverified` — with exact checks run and what was not checked. If evidence cannot be obtained, report the exact limit, never a pass. When the work has written rules, report by rule: passed and how, failed, or waiting for the user's eyes. Read-only review never authorizes repair. Re-check only claims affected by later changes.

- **Wrong:** "All features implemented and tested."
- **Right:** "Booking and cancelling work; I ran both in the browser, including two users picking the same slot. Not checked on a phone, and reminder email is untested because it needs your account."

Preserve consequential new evidence (claim, subject/revision, conditions, observation, limits) in `Actual artifacts / tests / evidence / Git`.

## Open next at the point of need

- Repeatable real user path or state driving → [runtime verification](../techniques/runtime-verification.md): return actual runtime observations and limits.
- Geometry, contact or motion claim → [spatial verification](../techniques/spatial-verification.md): return measurements, views and contrast cases.
- Rule must hold across all orders/inputs (money, concurrency, retries, safety) → [formal verification](../techniques/formal-verification.md): return scoped proof, bounds and limits.
- "Faster" or "cheaper" claim → [benchmark](../techniques/benchmark.md): return comparable measurement, spread and limiter.
- Metric, leakage or comparison validity uncertain → [evaluation validity](../techniques/evaluation-validity.md): return a valid evaluation design first.
- Cannot observe the real surface faithfully → [capability](../shared/capability.md): return a working observation path or the exact gap.
