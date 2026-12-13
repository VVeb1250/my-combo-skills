# Survey ownership/locality/seams across modules

Survey actual architecture for a specific change or maintenance question. Inspect ownership, dependencies, real call/data/state flows, boundaries, configuration, lifecycle and recurring change hotspots. Distinguish observed friction from preference. Trace affected consumers, contracts and evidence, including indirect/persisted dependencies when material. Identify a bounded structural intervention only when it improves requested outcome, reduces credible risk or recurring cost. Prefer existing seams and staged migration where required; do not prescribe a fashionable architecture by default. Return findings or a design question; review-only stops at findings.

## At the point of need

- Evidence supports a scoped intervention and further design assigned here within authority: [areas/engineering/design.md](design.md). Design responsible mechanism; otherwise return findings
- Independent deployed callers or persistent data create migration risk: [techniques/contract-migration.md](../../techniques/contract-migration.md). Ground transition constraints
- Structural safety claim needs discriminating proof: [core/evidence.md](../../core/evidence.md). Verify actual dependency risk
