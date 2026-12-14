# Engineering: real software behavior

**Use when:** the question is making software actually behave as intended: build, change, fix, restructure or survey code.

## Do

1. Recover accepted intent or experience, the actual system, affected callers, invariants, requirements, valid behavior and evidence. Do not guess experiential or domain intent just because the code is available.
2. Go where the question is:
   - mechanism, responsibilities, interface or structure unresolved → [design](design.md): the real mechanism
   - contract and mechanism established and construction authorized → [implementation](implementation.md): implement and observe. If behavior is already clear, go straight here; do not redo design or spec.
   - architecture survey requested, or substantial cross-module friction → [architecture](architecture.md)
   - authorized maintenance with valid behavior pinned → [gardening](gardening.md)
3. Design only at the level where different mechanisms would change required behavior. Build in meaningful behavioral slices with independent expectations, real mechanisms and feedback. When this page coordinates design and build, each returns its scoped result here; do not schedule the same progression twice.
4. Keep valid behavior, security, accessibility, compatibility and performance. No shortcut that satisfies the examples without the intended input or state dependence (a function that returns 100 for input 10 instead of squaring passes the one test and nothing else).

## Done when

Actual behavior and relevant integrated effects are verified, including negative and contrasting cases when consequential. Material acceptance or integrated proof missing → [evidence](../../core/evidence.md). If the intended experience is substantially unresolved, or a dependency is invalidated → [work](../../core/work.md) for a deliberate focus, reconciling affected work only; do not treat it as a coding detail.
