# Architecture: ownership, locality and seams across modules

**Use when:** an architecture survey is requested, or a specific change or maintenance question runs into cross-module friction. Always for a specific question, never a general tour.

## Do

1. Inspect the actual ownership, dependencies, real call, data and state flows, boundaries, configuration, lifecycle and recurring change hotspots.
2. Separate observed friction (the same three files change together for every feature; a bug fix needed edits in two owners) from preference.
3. Trace affected consumers, contracts and evidence, including indirect and persisted dependencies when material. Independent deployed callers or persistent data create migration risk → [contract migration](../../techniques/contract-migration.md). A structural safety claim needs discriminating proof → [evidence](../../core/evidence.md).
4. Propose a bounded structural intervention only when it improves the requested outcome or reduces credible risk or recurring cost. Prefer existing seams and staged migration; no fashionable architecture by default.

## Done when

You return findings or a design question; review-only stops at findings. Evidence supports a scoped intervention and further design is assigned here within authority → [design](design.md).
