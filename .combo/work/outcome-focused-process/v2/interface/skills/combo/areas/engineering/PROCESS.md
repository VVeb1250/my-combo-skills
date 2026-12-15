# Engineering: make software really behave that way

**Use when:** code must build, change, fix, restructure or survey real software behavior.
**Skip when:** the open question is what people should experience, feel or see — settle that first rather than guessing from the codebase.

## Do

1. **Recover ground.** Check accepted intent or experience, the actual codebase, affected callers, invariants, valid behavior and prior evidence. Having code in front of you does not tell you what people want from it.
2. **Start where the open question actually lives** (skip finished steps):
   - Mechanism, responsibilities, interface or structure is unclear → [design](design.md): return the real mechanism.
   - Contract and mechanism are clear and edits are authorized → [implementation](implementation.md): build and observe directly without redoing design.
   - A structural review was requested, or one change keeps hitting several modules → [architecture](architecture.md): return ownership and observed friction.
   - Obsolete or duplicated owned code blocks the work, with valid behavior pinned → [gardening](gardening.md): remove it and keep behavior equivalent.
3. **Keep design and build right-sized.** Design only as deep as different mechanisms would change required behavior. Build in small behavioral slices checked against independent expectations on the real system. When this page coordinates design and build, each returns its scoped result here — never schedule the same progression twice.
4. **Protect what already works.** Preserve security, accessibility, compatibility, saved data, existing callers and performance. Never accept a shortcut that passes examples without real input or state dependence (returning `100` for input `10` instead of squaring passes one test and fails the behavior).

## Done when

You have watched the intended behavior and relevant integrated effects work — including error and contrasting cases — and return what you observed, what could still break, and what changed.
- Acceptance or integrated behavior proof is missing → [evidence](../../core/evidence.md).
- Intended experience is still open, a new governing question emerged, or a relied-on premise broke → [work](../../core/work.md): reopen only the affected parts rather than treating it as a coding detail.
