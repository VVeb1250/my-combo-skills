# Specification: write down what was agreed

**You are here because** the user wants a spec, the design is big enough that people must agree on it in writing, or an agreed spec has to change.
**Bring back** a document the user can review, and the questions it still leaves open.

If the request was only for a spec, stop there. A finished spec is not permission to build.

## 1. Gather

Collect what was decided, what is only assumed, what was ruled out and what is free to choose. Read the current spec and the real system. Do not hide a gap under smooth writing.

## 2. Write for the person who has to agree

Start with the picture: what this is for and what it is like to use. Then explain how the parts work together, what must always hold, what happens when things go wrong, and why the important choices were made. Examples and diagrams are welcome.

Mark each point so nobody has to guess which it is: required, suggested, free to choose, or open. Describe the result people get, and name a technology only if it matters. If something can only be judged by trying it, say so instead of fixing a number. Say how someone will know that it was met, including where a person has to judge.

## 3. Attack it

Imagine a stranger building exactly what this says. Could two of them both follow it, and one produce something the user would reject? Find the sentence that allows it, then fix it or ask.

Wrong: "Generate suitable terrain for settlements."
Right: "A settlement site needs flat connected ground for 12 buildings, water within two minutes' walk and a road that can reach it. Elsewhere the shape is free."

## 4. Keep it current

Change the affected paragraph; do not add a log of the discussion. Keep proposals visibly apart from what is agreed. Only the user's acceptance makes it agreed; note who accepted which version. Silence, a commit or a prototype does not. When an agreed point changes, follow it to everything that relied on it and leave the rest alone.

An open question stops the work that depends on it, not all work. Put the agreed spec in `.combo/specs/` or the project's own place before building on it.

## Open next if

- A decision belongs to the user, and that is not where you came from: [intent](../core/intent.md). Return with the answer or the question.
- You cannot say how it would work: [design](../areas/engineering/design.md). Return with a mechanism.
- You cannot say what a person does at some step: [interaction](../areas/experience/interaction.md). Return with that step decided.
- A game rule or feel is unsettled: [gameplay](../areas/experience/gameplay.md). Return with a decision or something to playtest.
- The look or voice would change the agreement: [direction](../areas/creative/direction.md). Return with the direction.
- Nobody knows whether it is possible or good: [experiment](experiment.md). Return with what happened.
- An agreed change affects work already under way: [work](../core/work.md). Return with the affected parts revised.
