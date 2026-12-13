# Outcome-focused Combo upgrade | design workspace

Status: v0.1 is historical comparison, superseded as the review candidate by [Focus-first redesign v2](v2/INDEX.md). Neither is binding, installed, or behaviorally verified.

**Resume current work at [v2/INDEX.md](v2/INDEX.md).** The content below preserves the earlier design for comparison.
Baseline: [7611a7f](https://github.com/VVeb1250/my-combo-skills/commit/7611a7f99bd440f277da471bbed2ccf16a4690f9), Rework after PR #22. Legacy remains installer default.
Authority: design/research and durable design records only; no runtime skill modifications, installation, merge, or release. Recheck current user authority and branch before continuation.

## Read by question
- [Process model](process.md): native entries, main progressions, local hops, conflict/return rules, target layout.
- [Workflow canvas](workflow.svg): visual review aid; process.md is canonical.
- [Product](areas/product.md): value, discovery, critical assumptions.
- [Experience](areas/experience.md): human interaction, playable experience and game design.
- [Creative](areas/creative.md): direction, composition, craft, perception.
- [Engineering](areas/engineering.md): real mechanisms and existing guarantees.
- [Conditional method hops](hops.md): exact caller, condition, callee, return and cycle guards.
- [Desk traces](scenarios.md): mixed-area and bounded work routes; open activation risk.
- [Shared methods](shared.md): file ownership, cross-area contracts, activation and no duplicate loops.
- [Persistence](persistence.md): .combo roles, session recovery and example records.
- [Research and validation](validation.md): sources, limitations, evaluation, next steps.

## Current work frontier
P0.1–P0.6 research synthesis and P0.7 architecture candidate drafted; none is measured Agent behavior. No runtime skill, policy, manifest, tests, or generated knowledge index changed. Discoverable through .combo/work/INDEX.md, rework/DESIGN.md, or .combo/INDEX.md -> Combo domain shelf -> Combo project ecosystem -> compiler contract (docs/combo-index-v1.md) -> this work record. The route is indirect to preserve the existing generated index and indexed record hashes; no compiler run was available in the connected environment.
Historical v0.1 next step (superseded by v2): review the entry boundary (especially proposed combo-experience vs production and engineering) and conditional hops with the user. Initial desk traces are saved; expand them against the full actual method graph and compare new-entry vs no-new-entry candidates before final packaging. Only after scope approval write a human-reviewable contract and implementation plan, then change runtime prompts on an isolated branch and run checks. Retain original Rework as comparison. If interrupted, use this page plus actual branch and current authority, not chat alone.
