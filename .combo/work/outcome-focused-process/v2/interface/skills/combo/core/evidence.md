# Evidence: check the claim against the real thing

**Use when:** reviewing work, verifying a claim, testing a journey, or before saying done, works, fixed or verified.

## Do

1. Name the claim and requested scope, the actual subject and revision, the binding requirements, and prior evidence. Claim needs actual revision, artifact, result or prior evidence → read primary state and applicable evidence in `Actual artifacts / tests / evidence / Git`. Reuse evidence only while subject, inputs, dependencies, environment and observation method still apply.
2. Separate the kind of claim: mechanism correctness, integrated outcome, fidelity to a reference, human experience, acceptance.
3. Choose the cheapest faithful surface that could prove the claim false:
   - logic → independent expectation plus a contrasting case; a build, favorable seed or proxy score is not proof;
   - interaction → real UI state and persistence at relevant viewports;
   - visuals → actual renders; motion → playback; games → playable sessions;
   - generated systems → integrated output over several fixed seeds; research → primary sources.
4. For experiential or open-ended quality, observe the integrated work the way the recipient meets it (play, use, read, watch). Describe what happens, what undermines the intended effect, and the likely cause: wrong quality assumption, missing knowledge, inadequate operation, weak relationships or faulty mechanism. Return that causal uncertainty to the caller; refocus or try an intervention only inside authorized work.
5. Keep observed fact, inference, model judgment and human validation apart. Agent walkthroughs and automated play are not human experience.

## When a check fails

Treat it as evidence. Decide whether the implementation, the underlying decision or the verifier is wrong. Never suppress a valid safeguard or make a test agree with broken behavior. Report a reachable case, the affected owner, the consequence and how strong the evidence is. Unexplained contradiction needing a cause → [diagnosis](../shared/diagnosis.md); the authorized owner repairs.

## Done when

Each claim is reported as accepted, verified but pending (integration or human judgment), partial, blocked or unverified, with the exact checks run and what was not checked. If evidence cannot be obtained, report the exact limit, not a pass. Read-only never authorizes repair. Re-check only claims affected by later changes. Consequential new evidence needed later → preserve claim, subject and revision, conditions, actual observation and limits in `Actual artifacts / tests / evidence / Git`.

## Cross-boundary risk

When safety depends on something outside the diff, name the smallest load-bearing claim and trace beyond direct callers: serialized data, lifecycle and ordering, versioned contracts, downstream consumers, configuration, library behavior. Try to break it with a focused real-code test; a caller list is not proof.

## Visual parity

Only when a reference appearance must be preserved. Capture the baseline first under comparable viewport, framing, fonts, assets, state and time; use exact pixels only if truly required, otherwise a justified tolerance plus reviewed perceptual requirements. Inspect the meaningful differences, check interaction separately. No baseline means unverified. Never edit the baseline or harness to pass, and never impose pixel parity on open-ended art.

## At the point of need

- Repeatable real user path or state observation → [runtime verification](../techniques/runtime-verification.md): use the actual runtime; return observations and limits
- Spatial geometry, contact or motion is consequential → [spatial verification](../techniques/spatial-verification.md): inspect actual spatial surfaces and contrast cases
- Invariant needs proof beyond examples → [formal verification](../techniques/formal-verification.md): scoped proof; model assumptions are not runtime proof
- Measured performance or cost comparison → [benchmark](../techniques/benchmark.md): comparable measurement
- Metric, leakage or comparison validity uncertain → [evaluation validity](../techniques/evaluation-validity.md): establish a valid design first
- Required surface unavailable or costly to observe faithfully → [capability](../shared/capability.md): acquire the observation
