# Capability: get a real way to make it or see it

**You are here because** you cannot make, run, control or observe something well enough, or a better tool would clearly raise the quality.
**Bring back** a way that works, tried on the actual task, and then use it.

## 1. Name the missing action

Say it as a verb: "play the animation at full speed", "click through checkout on a phone", "read the live game state". The gap may also be something you could already do and are not using.

## 2. Take the simplest honest option

Look in this order: the tools you already have, the project's scripts and `.combo/capabilities/`, something installed that does this, a combination of those, a small temporary script. Build something new only when those fall short, and pick what serves the result, not what is most impressive. Respect permissions, cost and side effects.

## 3. Prove that it shows the truth

Run it on the real task. Compare what it reports with what you can see directly. Does it show failures too? Does it leave things out or change their order? A screenshot does not prove that a button works, and a filtered log can hide the one line that matters. Keep a way back to the raw output.

If nothing can show it properly, say exactly what cannot be seen and use the nearest honest substitute.

## 4. Use it, and keep it only if it will be used again

Go back to the task that needed it. If it will clearly help later, record it in the project's tool notes or `.combo/capabilities/`: the exact command, what it needs, what success and failure look like, side effects and limits. Link to the code instead of copying it. Never record a command you have not run.

## Open next if

- You need to drive a real app repeatedly, and that is not where you came from: [runtime verification](../techniques/runtime-verification.md). Return with a loop that works.
- You are not sure that the substitute is honest: [evidence](../core/evidence.md). Return with it compared to the real thing.
- You are about to claim that it is faster or cheaper: [benchmark](../techniques/benchmark.md). Return with a fair comparison.
- Nobody will find the new tool: [project](../environment/project.md). Return with the link added.
