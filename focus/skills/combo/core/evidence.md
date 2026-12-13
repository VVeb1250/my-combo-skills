# Evidence: know that it is true before saying so

**You are here because** you are about to say something works, or you were asked to review or verify.
**Bring back** what you saw, under what conditions, and what is still unverified.

## 1. Write the claim down

"It works" is too vague to check. "A customer who books on a phone gets a confirmation, and the slot disappears for others" can be checked. Note which version of the files you are judging and what the user required.

These are different claims, and one does not prove another: the code path is right, the whole thing works together, it matches what was asked, people find it good, the user accepts it.

## 2. Try to prove it wrong

Pick the cheapest check that could actually fail if the claim is false.

- Look at the thing itself, not at a report that says it is finished.
- Use the real thing: the page in a browser, the saved data after a restart, the rendered document, the played-back motion, the game being played. A build, a screenshot or a passing score only proves itself.
- Include a case the work was not built around: another input, an empty state, a second user, a small screen, an error.
- Decide what you expect from the requirement, not from the code you are testing.
- For quality you can only experience, go through it as its audience would. Describe what happened at a specific moment, what weakened it and the likely cause.

Earlier evidence still counts if nothing it depends on has changed.

For a visual match, capture the original first, then compare under the same framing, fonts, state and time, with a sensible tolerance. Check interaction separately. Do not demand a pixel match from open-ended art.

## 3. When a check fails

Work out which is wrong: the result, the decision behind it, or the check. Never loosen a valid check or rewrite a test to agree with broken behavior. If you cannot see why it fails, use [diagnosis](../shared/diagnosis.md).

## 4. Report

Sort every claim into supported, partly supported, blocked or not checked. Separate what you saw from what you infer. If only a person can judge it, say it is waiting for them.

For a review, give each finding a case that really happens, where it is, what it causes and how sure you are. Do not fix anything in a review unless asked.

Wrong: "All features implemented and tested."
Right: "Booking and cancelling work; I did both in the browser, including two people picking the same slot. I have not tried it on a phone, and the reminder email is untested because it needs your account."

## Open next if

- You need to drive the real app again and again: [runtime verification](../techniques/runtime-verification.md). Return with what it did.
- Shape, contact or motion matters: [spatial verification](../techniques/spatial-verification.md). Return with measurements and views.
- A few examples cannot cover every case, such as ordering, money or safety: [formal verification](../techniques/formal-verification.md). Return with the property, its limits and the result.
- The claim is "faster" or "cheaper": [benchmark](../techniques/benchmark.md). Return with a fair comparison.
- You are comparing models, prompts or noisy results: [evaluation validity](../techniques/evaluation-validity.md). Return with a test that can tell them apart.
- You have no way to see the result: [capability](../shared/capability.md). Return with a way to look, or the exact gap.
- A later decision will rely on this: keep the claim, version, conditions and result beside the project's existing evidence.
