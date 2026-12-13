# Actual software behavior progression

Focus on real requested behavior and technical ownership. Recover accepted intent/experience, actual system, affected callers, invariants, requirements, valid behavior and evidence. If behavior/mechanism is already clear, implement directly; do not redo design or spec. If unresolved, design at the level where different mechanisms would materially change required behavior. Do not guess experiential or domain intent just because code is available.

Realize meaningful behavioral slices with independent expectations, actual mechanisms and feedback. If this map coordinates design and build, assign a scoped result to each and receive it back; do not schedule the same progression twice. Preserve valid behavior, security, accessibility, compatibility and performance. Use technical gardening where structural intervention earns its cost; not a repository-wide cleanup. Avoid shortcuts that satisfy examples without the intended input/state dependence. Verify actual behavior and relevant integrated effects, including negative/contrast cases when consequential. If intended experience is substantially unresolved, return to work for a deliberate focus on it rather than treating it as a coding detail.

## At the point of need

- Mechanism, responsibilities, interface or structural design unresolved: [areas/engineering/design.md](design.md). Establish real mechanism
- Contract and mechanism sufficiently established; construction authorized: [areas/engineering/implementation.md](implementation.md). Implement and observe
- Architecture survey requested or substantial cross-module friction: [areas/engineering/architecture.md](architecture.md). Trace actual structural ownership
- Authorized maintenance with valid behavior pinned: [areas/engineering/gardening.md](gardening.md). Make justified structural change
- Material acceptance or integrated behavior proof missing: [core/evidence.md](../../core/evidence.md). Get actual evidence
- New governing quality question or materially invalidated dependency: [core/work.md](../../core/work.md). Reconcile affected work only
