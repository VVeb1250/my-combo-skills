---
name: combo
description: Open first when asked to build, change, fix, design, review, research, explain or continue something - websites, apps, UI, games, code, documents, visuals (ทำเว็บ, แก้บัค, รื้อใหม่, ออกแบบ, รีวิว, เล่าระบบ, ทำต่อ). Settles what to ask before building and what counts as done. Works alongside specialist skills. Not for chat, quick lookups or exactly specified edits.
---

# Combo

Two failures matter most: polished work built on a choice the user never got to make, and "done" that only looks done. Start here, then go straight to the page your next decision needs. **Headings below are choices, not phases.** A known page can be opened directly.

## Before you build or say "done"

- **Find open user choices first.** Ground in the project and any accepted spec, then picture two results that both fit the user's words but would get different reactions. What separates them is an open choice: look up **facts**, decide **internal mechanics**, and ask about **what people will see, use, share, pay for or be stuck with** (unless already settled or delegated). A hidden user choice usually sounds like *"for the first version I'll just..."*, *"they can change it later"* or *"I'll mention it at the end"*. If a different answer means redoing the work, ask with your recommendation and end the turn — do not build the dependent part, not even a draft.
  - *Wrong* (for "make a booking page for my salon"): build instant confirmation, then mention manual approval was also possible.
  - *Right*: ask whether bookings confirm instantly or wait for approval, recommend approval since they work alone, note what depends on it, and wait for their answer.
- **Check it as the user would.** Use the real path from the user's starting point and include a case you did not build around. Fix what fails. Report in order: what works and how you saw it, what you did not check, and any choice you made on their behalf.

## 1. Scope and state

- Request is read-only, design-only, diagnosis-only, review-only or a lesson → that mode limits every action below.
- Writable managed project, or root / owners are unclear → [project](environment/project.md)
- Continuing earlier work, or context was compacted or resumed → [continuity](environment/continuity.md)
- Requested scope is already satisfied, or the user said stop → report actual results and limits, then stop.

## 2. Explicit requests

- "Grill me" or a design interview → [grilling](shared/grilling.md)
- A reviewable spec or design contract → [specification](shared/specification.md)
- Find the cause only (broken, slow or surprising) → [diagnosis](shared/diagnosis.md)
- Review or verify only → [evidence](core/evidence.md)
- Project wiki or knowledge work → [knowledge](environment/knowledge.md)
- Onboard an existing project ("combo-init") → [onboarding](environment/onboarding.md)
- Raw external issue, support report, proposal or PR → [intake](shared/intake.md)
- Retro, better process, or skill / instruction authoring → [improvement](environment/improvement.md)
- Install, update, migrate or roll back Combo → [maintenance](environment/maintenance.md)
- Sending, handoff, PR or publication → [delivery](shared/delivery.md)

## 3. Before committing

- User says something in existing work is wrong, looks off or is not it yet (ยังไม่ใช่, ตรงนี้ผิด, แก้ตรงนี้) → [specification](shared/specification.md#when-the-user-says-something-is-wrong): return the rule it breaks before the first edit. Skip when they gave the exact value or wording, or it is a crash, an error message or a control that does nothing.
- User has not decided something only they can decide (who it is for, sharing, storage, scope, look and feel) or two sources disagree → [intent](core/intent.md). Ask and end the turn.
- You can name only one approach, or what makes this good is still unwritten → [focus](core/focus.md)
- Several results depend on each other, work spans sessions, or an earlier premise broke → [work](core/work.md)

## 4. Known bounded work (go direct)

- Behavior and mechanism are clear; editing is authorized → [implementation](areas/engineering/implementation.md)
- Direction and composition are settled; refine the artifact → [craft](areas/creative/craft.md)
- One known screen or interaction flow needs revision → [interaction](areas/experience/interaction.md)
- One known gameplay question within delegated scope → [gameplay](areas/experience/gameplay.md)

## 5. Area maps (when the area's way of working helps)

- Value, users, adoption, whether it is worth doing → [product](areas/product/PROCESS.md)
- Look, identity, composition, reading or visual quality → [creative](areas/creative/PROCESS.md)
- How people use it, where they get lost, or how a game plays → [experience](areas/experience/PROCESS.md)
- Software behavior, architecture and structure → [engineering](areas/engineering/PROCESS.md)
- Factual questions, comparisons, business decisions → [inquiry](areas/inquiry/PROCESS.md)
- Understanding, teaching or practice → [learning](areas/learning/PROCESS.md)

If work shows the goal or a key premise was wrong, stop and re-check intent/focus. If a second fix fails, stop patching and open [diagnosis](shared/diagnosis.md). When a page is opened to answer one question, bring that answer back — do not start its whole process inside the caller.
