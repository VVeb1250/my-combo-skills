# Wayfinding: map a question space too large to hold

**Use when:** open questions and their dependencies no longer fit in working context or span multiple sessions.
**Skip when:** a handful of clear questions fits in your head, or you are planning ordinary construction tasks. This maps questions, not tickets.

## Do

1. **Read the existing map first.** Open the selected `.combo/work/<work>/WORK.md` (or tracker) and its canonical owner pointers. Ground the destination, scope and exclusions, constraints, delegated freedom and settled decisions, then scan broadly before going deep on one branch.
2. **Keep five clean buckets in that same work record:**
   - **Settled:** one-line gist and a pointer to the canonical owner.
   - **Ready:** a sharp question answerable now, who owns it, and what resolves it.
   - **Waiting:** a question blocked on another answer first.
   - **Fog:** in-scope uncertainty you cannot phrase as a sharp question yet (leave it rough; keep distant fog coarse).
   - **Out:** what this work will not cover, with reasons.
   Never turn fog into tasks, open a duplicate tracker, set session quotas or spawn parallel agents. Store each detail once; split only for independent readers or recovery.
3. **Pick the next ready question** by what it changes, what it unblocks, information gain and cost. Decide delegated choices and verify facts yourself; route the rest:
   - Discriminating empirical question → [experiment](experiment.md): return the observed result.
   - User-owned choice → [intent](../core/intent.md): resolve it or block dependents.
   - Missing practice or domain knowledge → [expertise](expertise.md).
   - Missing or underused operation → [capability](capability.md).
   - Human-only access or action → [human-assisted](human-assisted.md): state the exact action and blocker.
4. **Update the map after each answer.** Patch the semantic owner first, then update `.combo/work/<work>/WORK.md` whenever a decision settles, a new sharp question appears, fog or dependencies shift, or scope changes: replace resolved detail with a gist and link, move newly sharp questions out of fog, and drop stale obligations.

## Example

Multi-session RTS terrain design: **Ready** — *"When is riverbed geometry final?"*; **Waiting** — *"Crossing placement"* (blocked on riverbed); **Fog** — *"Local bank treatment and assets."* No implementation plan until the ready question settles.

## Done when

You return the ready frontier, next recommended question and limits to the caller; work owns scheduling. Having no ready questions left does not mean the fog is gone — focus judges expensive commitments before building. Reversible authorized work may proceed despite unrelated uncertainty; design-only ends with grounded design and remaining uncertainty, not an implied build.
