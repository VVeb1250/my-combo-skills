# State and lifetime: isolate races, leaks and broken transitions

**Use when:** conflicting state, races, cancellation, leaks, resource lifetime or invalid transitions explain a symptom.

## 1. Map ownership and full resource lifetime

- Identify the authoritative writer, resource owner, lifetime and readers.
- Trace `acquisition -> use -> release` across success, error, cancellation and restart.
- Look specifically for duplicate ownership, derived state synchronized by side effects, check-then-act gaps and callbacks that outlive their owner.

## 2. Pin an observable invariant and force adversarial orderings

- Write the invariant as an observable outcome.
- Construct an adversarial ordering that violates it: duplicate request, cancellation between acquisition and registration, stale response arriving last, or concurrent writer.
- Pin scheduling or use synchronization barriers when possible, and verify the resulting resource or state after the operation — not only its return value.
- For transactions, identify the actual isolation and locking semantics, retries and external side effects; never retry a non-idempotent effect blindly.

## 3. Fix the failed invariant at one responsible boundary

- Prefer one responsible owner and native lifecycle or transaction primitives.
- Choose the fix from the failed invariant rather than adding a blanket lock or new wrapper.
- Verify version-specific APIs in the installed runtime.
- Preserve valid caller ordering and error contracts.

## Done when

- Return the violated observable invariant, responsible owner, adversarial reproduction (and minimal fix if authorized) and remaining limits to the caller.
