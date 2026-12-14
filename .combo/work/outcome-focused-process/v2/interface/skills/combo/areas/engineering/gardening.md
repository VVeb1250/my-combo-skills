# Gardening: remove disproven or obsolete owned complexity

**Use when:** an authorized structural change is justified by actual friction: duplicate owners, a dead path, an obsolete abstraction, hidden coupling, repeated special cases, an invalid assumption. Not cosmetic churn, line-count goals or a repo-wide cleanup.

## Do

1. Pin valid behavior, actual ownership, affected callers and evidence first. Cross-module ownership or dependency friction not understood yet → [architecture](architecture.md), only the affected seam. The change needs a consequential design decision → [design](design.md).
2. Simplify at the responsible mechanism. Compare preserving vs replacing, the migration, and the cost.
3. Remove only superseded owned paths, after required consumers and compatibility obligations are covered. Keep the user's legitimate changes and intentional exceptions.

## Done when

Equivalence and real behavior are verified, with limits reported. Equivalence or affected behavior not established → [evidence](../../core/evidence.md): independent proof and actual caller checks.
