# Design: decide how it will work

**You are here because** you cannot yet trace a real case from input to result.
**Bring back** the mechanism, who owns what, the option you rejected and why, or the gap that stops you.

If the user's answer would change the mechanism, get that answer first. Sketches that help them choose are fine.

## 1. Model what is there

What are the things, and what identifies each one? What states can they be in, who may change them, and how long do they live? What order must events happen in? What must never be true? Read the real system; an existing pattern may exist for a reason that is gone.

## 2. Trace real cases

Follow one ordinary case and one that fails through every part: what comes in, what decides, what comes out, who uses it. Go deeper wherever two reasonable builders would produce different results. Stop where the difference no longer matters to anyone.

## 3. Compare

Look for a different approach when correctness, experience, speed, cost or upkeep depends on it. Consider, in this order: keep it, reuse something, remove something, repair it, reshape it, replace it. Fix the part that causes the problem. Adding a layer to make up for a wrong assumption makes two problems.

Prefer parts that hide a lot behind a small interface, so a change stays in one place. Test a wrapper by imagining it gone: if nothing gets harder, remove it. Do not add a layer only so that a test can replace it.

Make the wrong state impossible through types, structure or a check, when that is practical. Use comments for reasons, not as the only protection.

## 4. Attack it

Try the shortcut someone will be tempted by. Try two users at once, a failure halfway, old data and old callers. Do not quietly make the agreed experience smaller because it is easier to code.

A design is ready when the remaining choices are yours and would give people the same result.

## Open next if

- A word or relationship decides how it works: [domain modeling](../../shared/domain-modeling.md). Return with one meaning and an example.
- You do not know how this is normally done well: [expertise](../../shared/expertise.md). Return with the practice that changes the design.
- You are not sure that it can work: [experiment](../../shared/experiment.md). Return with what happened.
- People must agree on it in writing: [specification](../../shared/specification.md). Return with the agreed contract.
- You cannot say what the person does at some step: [interaction](../experience/interaction.md). Return with that step decided.
- It depends on how play should go: [gameplay](../experience/gameplay.md). Return with a decision or something to playtest.
- The look or voice limits the mechanism: [direction](../creative/direction.md). Return with that limit.
- Saved data or other people's software must survive the change: [contract migration](../../techniques/contract-migration.md). Return with the safe order.
- It is ready, and building it is your task: [implementation](implementation.md). If someone else called you, return the design to them.
- It will stay a draft for a while: keep the draft and its next question in `.combo/work/<work>/WORK.md`.
