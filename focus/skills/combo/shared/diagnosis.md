# Diagnosis: find the cause before changing anything

**You are here because** something is broken, slow or surprising, a fix did not work, or a result disappoints and you do not know why.
**Bring back** the cause and how you know, or the remaining suspects and what would separate them.

## 1. See it happen

State what was expected and what happened instead. Reproduce it where the user met it: the same page, the same steps, the same data. If you cannot reproduce it, say so. Do not invent a cause.

If it happens only sometimes, keep the order, timing and environment, and note how often.

## 2. Suspect more than one thing

Write down at least two explanations that would produce this symptom. For each, find something you could observe that would rule it out. Make that observation first.

Trace from the symptom back to the first place where something became wrong, and to whatever made it wrong. "It stopped after I changed X" is a clue, not proof. A recent change is a lead, not a verdict.

The tempting mistake is to patch the first plausible cause. If the symptom then disappears, you know less than before: you cannot tell whether it is fixed or hidden.

If several fixes have failed, they probably share a wrong assumption. Test that assumption directly.

When the problem is that something feels wrong, describe the moment and its effect. Treat the cause as a guess until a comparison supports it.

## 3. Report or repair

If only a diagnosis was asked for, stop here: the cause, the evidence, how sure you are, who owns the broken part, and the fix you would suggest.

If you may repair, fix the part that caused it. Then repeat the original steps and check what sits next to it. Remove your own changes that were based on rejected theories. If the cause breaks an assumption the plan rests on, take that to [work](../core/work.md).

## Open next if

- Two causes both fit: [experiment](experiment.md). Return with the observation that separates them.
- You cannot see what is going on: [capability](capability.md). Return with a way to look.
- You lack knowledge of this system or subject: [expertise](expertise.md). Return with how it normally fails.
- The check itself may be wrong: [evidence](../core/evidence.md). Return with what the requirement really says.
- It involves stale state, races, cancellation or leaks: [state and lifetime](../techniques/state-lifetime.md). Return with the broken rule and who broke it.
- Data loads slowly: [query diagnosis](../techniques/query-diagnosis.md). Return with where the time goes.
