# Learning: build understanding the learner can use

**Use when:** explaining a concept, guiding practice, contrasting tricky cases, preparing for an exam, authoring teaching material, or running a continuing learning program.
**Skip when:** the user only wants a direct factual lookup with no teaching goal.

## Choose the mode first

- **Explain (read-only lesson):** teach the full scope clearly in one response — do not force a quiz or demand a reply.
- **Contrast or direct answer:** answer the exact question or distinguish the confusing cases directly, with no forced test.
- **Guided practice or transfer:** pose one exercise and end the turn to wait for their attempt; assess what they actually wrote before revealing the solution or moving on.

## Do

1. **Start from the learner's current model.** Recover what they want to understand or do, their background, time and requested depth. Separate what they have actually demonstrated from what they feel confident about. If they made a mistake, diagnose the reasoning behind it before correcting it — wrong answers usually follow from a sensible rule applied outside its boundary.
2. **Teach the unlocking distinction.** Find the smallest distinction that makes the rest fall into place, then sequence:
   1. A worked example showing why each step follows.
   2. A nearby contrasting case that behaves differently, highlighting what changed.
   3. The usable rule or mental model, stating where any analogy breaks down.
   Match the learner's language and medium, and sequence at the natural unit without stripping out essential distinctions.
3. **Keep content accurate and well-crafted:**
   - Fact or mechanism needs grounding → [inquiry](../inquiry/PROCESS.md): verify claims, mark illustrative examples, and run code examples to confirm they work.
   - Missing pedagogy or specialist topic knowledge → [expertise](../../shared/expertise.md).
4. **Build real transfer in practice.** Vary surface details while keeping the underlying structure intact, use contrasting cases and retrieval, and fade scaffolding gradually — repeating the identical example teaches only that example. Respond to their actual attempt; never infer mastery from a clear explanation or *"I understand"*, and never fabricate a learner's answer.

## Example

- **Wrong:** A student says Dijkstra fails on their graph; you re-explain the full algorithm and append a five-question quiz.
- **Right:** Ask what output they expected; once you see they assume it handles negative weights, contrast a three-node graph where a later negative edge shortens an already-settled path, then state the invariant it breaks.

## Done when

The learner has a usable model, honest feedback on what they actually demonstrated (or a self-contained explanation in read-only mode), and a clear next step. Immediate fluency is not durable mastery: in a continuing program use spacing, retrieval and interleaving, keeping only mission, trusted resources and learning records (demonstrated skill, misconception, evidence, next target) at existing owners rather than chat logs.
- A bounded teaching artifact needs visual or expressive refinement without losing accuracy or accessibility → [craft](../creative/craft.md).
- The effort grows into a separate course, site or tool → [work](../../core/work.md) (never build a production project just because it is the teaching example).
