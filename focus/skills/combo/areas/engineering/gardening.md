# Gardening: remove owned complexity that blocks the work

**Use when:** authorized cleanup is driven by actual friction in code this work touches — duplicate owners, a dead path, an abstraction that hides nothing, hidden coupling, repeated special cases, or a disproven assumption.
**Skip when:** the code is merely unfamiliar, unrelated to current work, or the goal is cosmetic churn or fewer lines.

## Do

1. **Pin what must stay.** Record and check the real behavior people and callers rely on before changing anything — including indirect users such as config, scripts and saved data.
   - Cross-module ownership or dependency friction is unclear → [architecture](architecture.md) for the affected seam only.
   - The new shape requires a real structural decision → [design](design.md): return the mechanism and migration order.
2. **Simplify at the causal owner.** Name the exact friction and fix it in small, checkable steps. Compare simplifying against leaving it alone, including the cost of migrating callers.
3. **Retire the old path last.** Remove superseded owned paths only after every required consumer and compatibility obligation is covered. Keep intentional exceptions and other people's uncommitted changes untouched.
4. **Verify real equivalence.** Run the real behavior checks again — compiling is not proof. If the result is not clearer for the next reader, undo it.

## Done when

Complexity is reduced, real behavior matches the pinned baseline, and you return what changed, how equivalence was checked, and any remaining limits.
- Equivalence or affected caller behavior is not yet established → [evidence](../../core/evidence.md): independent proof and actual caller checks.
