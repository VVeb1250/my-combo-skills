# Architecture: see who owns what across seams

**Use when:** a structural survey was requested, or a specific change or bug keeps forcing edits across several modules.
**Skip when:** a change stays cleanly inside one owner — never run a general tour of the whole codebase.

## Do

1. **Scope to real friction.** Start from a concrete change, defect or hotspot. Check recent Git history to see which files change together instead of scanning everything.
2. **Trace actual paths.** Follow real calls, data flows, state ownership, configuration and lifetimes — including indirect consumers such as saved files, scheduled jobs, scripts and external callers.
3. **Separate observed friction from preference.** Ask of each part: what does it hide, who depends on it, and what gets harder if it were gone? Distinguish evidence (*"the same three files change for every feature; one bug fix touched two owners"*) from stylistic dislike.
   - Independent deployed callers or persisted data create migration risk → [contract migration](../../techniques/contract-migration.md): return the safe sequence.
   - A structural safety claim needs discriminating proof → [evidence](../../core/evidence.md): return what you checked and its limits.
4. **Recommend only what pays.** Propose a bounded intervention only when it improves the requested outcome or cuts recurring cost or risk. Show before and after, affected callers, benefit, risk and confidence. Prefer existing seams and staged moves over fashionable rewrites.

## Done when

You return the ownership map, observed friction with real examples, and one bounded recommendation (or the finding that no change is warranted). A review-only survey stops here; changing code requires separate authorization.
- Only if evidence justifies a scoped intervention and further design is assigned here within authority → continue to [design](design.md).
