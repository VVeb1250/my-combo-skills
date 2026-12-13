# Engineering: make software really behave that way

**You are here because** code must do something new or different.
**Bring back** behavior you watched work, what could still break, and the records that changed.

If the goal and the mechanism are already clear, skip the steps: look at the code, change it, run a focused check.

Otherwise start at the first step that is not finished yet. Something already settled by a spec or by evidence counts as finished.

1. **Understand.** Finished when you can say what people will get, what must keep working, and which choices belong to the user. If an answer is missing, ask now; code written on a guess gets thrown away. [Intent](../../core/intent.md)
2. **Design.** Finished when you can trace one real case from input to result through named parts, including one that fails. If two builders could follow your design and produce different behavior, it is not finished. [Design](design.md)
3. **Specify**, only when people must agree in writing or an agreed contract changes. Finished when it has been accepted. [Specification](../../shared/specification.md)
4. **Plan**, only when parts wait on each other. Finished when the next piece is ready and you know how to check it. [Work](../../core/work.md)
5. **Build** one piece at a time. Each is finished when you have seen it work. [Implementation](implementation.md)
6. **Check the whole** the way a user would reach it. Finished when each thing that was asked for is supported, or its gap is named. [Evidence](../../core/evidence.md)

Having code in front of you does not tell you what people want from it. If the open question is really how something should feel or look, settle that first with [experience](../experience/PROCESS.md) or [creative](../creative/PROCESS.md).

Keep security, accessibility, speed, saved data and existing callers intact throughout. When you call another file for one part, take its result and continue from the step you were on.

## Open next if

- You were asked to review the structure, or one change keeps touching many modules: [architecture](architecture.md). Return with what owns what, and the friction.
- Old or duplicated code is in the way: [gardening](gardening.md). Return with it removed and the behavior unchanged.
- The goal changed, or something you relied on was wrong: [work](../../core/work.md). Return with only the affected parts reopened.
