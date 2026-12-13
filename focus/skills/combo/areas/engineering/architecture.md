# Architecture survey: see who owns what

**You are here because** you were asked to review the structure, or one change keeps touching many places.
**Bring back** where the friction is, with real examples, and one improvement worth considering, or the finding that none is needed.

1. **Narrow it.** Start from a specific change or a place that keeps causing trouble. Recent history shows which files change together. Do not scan everything.
2. **Follow the real paths.** Trace calls, data, state, settings and lifetimes, including indirect users such as saved files, jobs and other programs.
3. **Ask of each part:** what does it hide, who depends on it, and what would get harder if it were gone? Separate friction you saw from style you dislike.
4. **Suggest only what pays.** Show before and after, who is affected, the benefit, the risk and how sure you are. Prefer existing boundaries and gradual moves over a fashionable structure.

A survey ends with findings. Changing the code is a separate step that needs its own go-ahead.

## Open next if

- One improvement is worth making, and designing it is your task: [design](design.md). Return with the mechanism.
- Other programs or saved data depend on the part: [contract migration](../../techniques/contract-migration.md). Return with the safe order.
- You are about to say "this is safe to change": [evidence](../../core/evidence.md). Return with what you checked.
