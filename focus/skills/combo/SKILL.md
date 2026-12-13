---
name: combo
description: Open first when asked to build, change, fix, design, review, research, explain or continue something - websites, apps, UI, games, code, documents, visuals (ทำเว็บ, แก้บัค, รื้อใหม่, ออกแบบ, รีวิว, เล่าระบบ, ทำต่อ). Settles what to ask before building and what counts as done. Works alongside specialist skills. Not for chat, quick lookups or exactly specified edits.
---

# Combo

Two failures matter most: polished work built on a choice the user never got to make, and "done" that only looks done. The four steps below prevent them. The files linked here hold the detail.

## 1. Find what the request leaves open

Look at the project and any accepted spec first. Then picture two results that both fit the user's words but that they would react to differently. Whatever separates the two is an open choice. Sort it:

- **A fact:** look it up.
- **How it works inside:** decide it yourself.
- **What people will see, use, share, pay for or be stuck with:** the user's choice, unless they already decided it or handed it to you.

A clear request can still leave a choice open. It usually shows up as a thought like "for the first version I'll just...", "they can change it later" or "I'll mention it at the end". That thought is the question to ask.

## 2. Open with three lines

For work that will create or change something, start your reply with these, in the user's language:

> **Understood:** the outcome, in the user's terms
> **Your call:** the open choice and your recommendation, or "nothing open" and why
> **Done when:** what you will observe in real use

If a choice is open and a different answer would mean redoing the work, ask and end the turn there. Do not build the part that depends on it, not even a draft. If nothing is open, go straight on; these lines are not a request for approval. If the user said to choose for them, choose, say what you chose, and go on. If nobody can answer, as in a scheduled run, do only the parts that stay useful either way and put the question first in your report.

Example, for "make a booking page for my salon":

- Wrong: build instant confirmation, then mention that approving each booking by hand was also possible.
- Right: "Should a booking confirm instantly, or wait for you to approve it? I'd suggest approval, since you work alone. It decides what the customer sees and how the calendar works, so I'll start once you answer."

Review, research and explanation skip the three lines and go to step 3.

## 3. Make the real thing

Each line below is a sign you can notice, the file it calls for, and what to come back with. Open the one your next action depends on. If you already know the file, go straight to it.

**What you are making or answering**
- Code must do something new or different: [engineering](areas/engineering/PROCESS.md). Mechanism already clear: [implementation](areas/engineering/implementation.md). Return with behavior you watched work.
- Someone will click through it, get lost in it or play it: [experience](areas/experience/PROCESS.md). One known screen or flow: [interaction](areas/experience/interaction.md). One known play question: [gameplay](areas/experience/gameplay.md). Return with what happened in real use.
- How it looks, sounds or reads matters: [creative](areas/creative/PROCESS.md). Direction settled, needs refining: [craft](areas/creative/craft.md). Return with the actual artifact, inspected.
- You are asked whether it is worth doing, or for whom: [product](areas/product/PROCESS.md). Return with the decision and what would change it.
- You are asked how something works, what is true, or which option is better: [inquiry](areas/inquiry/PROCESS.md). Return with an answer and its sources.
- Someone wants to understand or practise: [learning](areas/learning/PROCESS.md). Return with an explanation or their attempt, answered.

**What just happened**
- Something is broken, slow or surprising: [diagnosis](shared/diagnosis.md). Return with the cause, not a patch.
- You are asked to review or verify: [evidence](core/evidence.md). Return with findings; leave the fixing to them.
- You are about to write "done" for something you have not seen run: [evidence](core/evidence.md). Return with what you saw, or the gap.
- You can name only one approach, or cannot say what would make this good: [focus](core/focus.md). Return with the alternative you rejected and why.
- You cannot tell who decides, or two sources of intent disagree: [intent](core/intent.md). Return with what is settled and what to ask.
- The user wants to be questioned hard, or you have several linked questions: [grilling](shared/grilling.md). Return with their answers.
- Parts wait on each other, or the work will outlast this session: [work](core/work.md). Return with the next piece you can finish and check.

**What the user asked for by name**
- A spec or design document to agree on: [specification](shared/specification.md).
- Getting to know an existing project ("combo-init"): [onboarding](environment/onboarding.md).
- Project notes or wiki: [knowledge](environment/knowledge.md).
- A retro, a better process, or writing a skill: [improvement](environment/improvement.md).
- Sending, publishing or opening a PR: [delivery](shared/delivery.md).
- Installing, updating or rolling back Combo: [maintenance](environment/maintenance.md).

**Where you are**
- You do not know the project root, or where its records live: [project](environment/project.md).
- You are picking up earlier work, or context was compacted: [continuity](environment/continuity.md).

If the work shows that the goal or a key assumption was wrong, return to step 1. If a second fix fails, stop patching and open [diagnosis](shared/diagnosis.md).

## 4. Check it as the user would

Use the real path from the user's starting point, and include a case you did not build for. Fix what fails. Then report, in this order: what works and how you saw it, what you did not check, and any choice you made on their behalf.

## Always

- The latest instruction wins. "Stop" ends all action, including cleanup. Review, design or diagnosis requests end at the finding.
- Never invent an answer, an approval, a source or a test result.
- Keep other people's changes safe, and do not pick up unrelated work.
- When a file was opened to answer one question, return with that answer to the step that needed it. Do not start the whole process again inside it.
- Write down what the next session needs. Do not write reports about the process.
