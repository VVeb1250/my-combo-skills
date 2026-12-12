# Remove disproven/obsolete owned complexity, preserve behavior

Use for a justified owned structural intervention, not cosmetic churn. Pin valid behavior, actual ownership, affected callers and evidence. Identify causal complexity: duplicate owners, dead path, obsolete abstraction, hidden coupling, repeated special cases or invalid assumptions. Prefer simplifying at the responsible mechanism; no arbitrary line-count goal or repo-wide cleanup. Compare preservation vs replacement, migration and cost. Remove only superseded owned paths after required consumers and compatibility obligations are covered. Preserve legitimate user changes and intentional exceptions. Verify relevant equivalence and real behavior; report limitations.

## At the point of need

- Cross-module ownership/dependency friction not yet understood: [areas/engineering/architecture.md](architecture.md). Survey only the affected seam
- Structural change needs consequential design decision: [areas/engineering/design.md](design.md). Ground mechanism/transition
- Equivalence or affected behavior not established: [core/evidence.md](../../core/evidence.md). Independent proof and actual caller checks
