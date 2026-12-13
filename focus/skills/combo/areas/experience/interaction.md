# Interaction: can they do what they came to do?

**You are here because** a screen or flow has to be clear, or someone gets stuck in it.
**Bring back** the step where it fails, why, and what happened after the change.

## 1. Walk it without your inside knowledge

Choose a real goal, a person and a starting point. At each step look only at what is on the screen, and predict what they would do before you look at how it works. Ask:

- Would they know that they need to do this now?
- Can they find the control?
- Can they tell that it does what they want?
- Can they see that it worked?

You know where the button is. They do not. Knowing the code is not evidence that something is easy to find.

## 2. Tell the failure as a story

Wrong: "The flow takes too many clicks."
Right: "After saving, the page looks the same as before, so she presses Save again and gets two bookings."

Name what they saw or did not see, what they believed, and what it cost. Ask whether the difficulty is an accident, a protection or part of the point.

Also try an error, an interruption, coming back later, and starting from somewhere else.

## 3. Fix the cause

It may be the order of things, the words, the feedback, the state or the whole idea of how it works. If two actions look alike, make them different instead of explaining them. Say what people must be able to do before choosing a component. Keep the character of the design.

Then walk the same path again. Check that the confusion is gone and has not moved to the next step. Look at the other states, small screens, keyboard and screen reader use where they matter.

Your walkthrough is a good guess, not a user study.

## Open next if

- You cannot tell which version is clearer: [experiment](../../shared/experiment.md). Return with both walked through.
- You need to repeat the path on the running app: [runtime verification](../../techniques/runtime-verification.md). Return with what it showed.
- They miss it because of how it looks: [craft](../creative/craft.md). Return with the screen fixed and the flow intact.
- The system cannot support the flow: [design](../engineering/design.md). Return with what is possible.
- Maybe nobody needs this at all: [product](../product/PROCESS.md). Return with that assumption checked.
- You need specialist knowledge, such as accessibility: [expertise](../../shared/expertise.md). Return with the practice that applies.
- You are about to say "users can do this": [evidence](../../core/evidence.md). Return with proof or the gap.
- A person still has to judge it, or later work depends on it: keep the scenario and what you saw in `.combo/work/<work>/WORK.md`.
