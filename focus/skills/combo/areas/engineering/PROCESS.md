# Actual software behavior progression

For substantial work, begin at the first unfinished objective. Established evidence satisfies objectives without repeating their process.

1. **Understand** until intended behavior, constraints and consequential human choices for the next dependent work are grounded. Use [intent](../../core/intent.md) for substantial new or changed human-owned intent.
2. **Design** until a feasible mechanism and responsibilities account for the behavior and remaining choices are delegated or equivalent. Open intent returns to Understand.
3. **Specify** when needed, until the consequential contract, acceptance and authority govern construction.
4. **Plan** when coordination matters, until the next useful task has grounded prerequisites and an observable check. Use [work](../../core/work.md).
5. **Realize** until the intended behavior and required per-slice evidence hold. Keep blocked work open and return to the caller.
6. **Assure** until the requested acceptance claims are supported or remaining gaps are clearly reported within scope.

For a bounded change with understood intent and mechanism, inspect, change and run a focused check immediately.

Focus on real requested behavior and technical ownership. Recover accepted intent/experience, actual system, affected callers, invariants, requirements, valid behavior and evidence. If behavior/mechanism is already clear, implement directly; do not redo design or spec. If unresolved, design at the level where different mechanisms would materially change required behavior. Do not guess experiential or domain intent just because code is available.

Realize meaningful behavioral slices with independent expectations, actual mechanisms and feedback. If this map coordinates design and build, assign a scoped result to each and receive it back; do not schedule the same progression twice. Preserve valid behavior, security, accessibility, compatibility and performance. Use technical gardening where structural intervention earns its cost; not a repository-wide cleanup. Avoid shortcuts that satisfy examples without the intended input/state dependence. Verify actual behavior and relevant integrated effects, including negative/contrast cases when consequential. If intended experience is substantially unresolved, return to work for a deliberate focus on it rather than treating it as a coding detail.

## At the point of need

- Mechanism, responsibilities, interface or structural design unresolved: [areas/engineering/design.md](design.md). Establish real mechanism
- Contract and mechanism sufficiently established; construction authorized: [areas/engineering/implementation.md](implementation.md). Implement and observe
- Architecture survey requested or substantial cross-module friction: [areas/engineering/architecture.md](architecture.md). Trace actual structural ownership
- Authorized maintenance with valid behavior pinned: [areas/engineering/gardening.md](gardening.md). Make justified structural change
- Material acceptance or integrated behavior proof missing: [core/evidence.md](../../core/evidence.md). Get actual evidence
- New governing quality question or materially invalidated dependency: [core/work.md](../../core/work.md). Reconcile affected work only
