# Onboarding: get to know an existing project

**You are here because** the user asked to onboard an existing project.
**Bring back** a project that a newcomer can navigate, and the questions that are still open.

For ordinary work in the project, [project](project.md) is enough. If it was onboarded before, repair the wrong parts with [knowledge](knowledge.md) or [gardening](../areas/engineering/gardening.md) instead of starting over. An index file alone does not mean a project is onboarded. Change no product code, dependencies or deployments, and stop when onboarding is done.

## 1. Explore

Confirm the root, what you may write, and which documents already exist. Read the requirements, trackers, representative code and data paths, tests, and the history that explains them. Build a picture of:

- what it is for and what must not break
- how it really works and which part owns what
- why the surprising parts are the way they are
- where it is heading, and how people check that it works

Keep five things apart: agreed, observed, proven, proposed and unknown. Old code shows what exists, not what anyone wanted.

Then test your picture. Choose two or three changes someone is likely to make next. Could you say where they go and what they would break? Look for evidence that you are wrong.

## 2. Close the gaps that matter

- The answer is in the repository: find it.
- You do not know what matters here: [focus](../core/focus.md). Return with what drives the next decisions.
- Trying it would settle it: [experiment](../shared/experiment.md). Return with what happened.
- Only the user knows: [intent](../core/intent.md) to sort the choices, then [grilling](../shared/grilling.md) to ask with concrete alternatives. Return with their answers.
- The questions are too many and tangled: [wayfinding](../shared/wayfinding.md). Return with the next one.

Record a postponed question where it belongs. It blocks only what depends on it.

## 3. Leave signposts

If you may write, use [project](project.md) and [knowledge](knowledge.md) to link the existing documents, record the relationships you confirmed, and put confirmed decisions in the spec. Keep generated files and existing owners as they are. Add only what a later decision would need.

## 4. Test it cold

Start from the index as someone who was not here. Try to answer: which part owns this behavior? Is this a rule or just how it happens to work? What else changes if I touch this? How do I check it properly? Follow each answer to its real source, and fix the signposts that mislead.

Report what you changed, what you could not check, and what is undecided. If a gap would make future work unsafe, say that onboarding is not finished.
