# Project: where things live

**Use when:** entering a managed project you may write to, the root or owners are unclear, a route is stale, or work opens, moves or retires. A read-only request, a foreign checkout or an unrelated chat never bootstraps anything.

## Orient

Managed entry or an unknown or stale route → read `.combo/INDEX.md + active-work shelf or existing tracker`: the stable index for domains and contracts; the active-work shelf only to locate or recover work. Existing project conventions win: a native spec, GDD, wiki, tracker, tool or artifact owner stays canonical. Link, don't copy. Ground the actual root, checkout and writable scope; if several projects or efforts could be meant, ask before writing.

## Bootstrap or maintain routes

Authorized bootstrap, a stable owner or route change, or an active-work lifecycle change → update only the relevant navigation owner in `.combo/INDEX.md + active-work shelf or existing tracker`.
- No navigation yet: create a minimal `.combo/INDEX.md` with purpose, established constraints, owner routes and how to find active work. Create a work record and shelf only for a real recovery need. No default intent, glossary, decision or blueprint folders.
- Generated index: never hand-edit generated views; regenerate and check through its generator after meaningful canonical edits, not after routine work edits. Index freshness is not truth.
- The stable index and the active-work shelf have different lifetimes: update the shelf when work opens, moves or retires, never on each work edit; never index mutable work.
- Preserve generator, schema, metadata, IDs and links; no unverified migration. Retire records by the [knowledge](knowledge.md) preservation rules, keeping historic access.
- Check that a cold reader can reach the next question and the settled decisions. Expose a domain's purpose and its important cross-domain boundaries at the nearest entry, not as a link dump.

Return the pointers; the caller decides what to do next.

## Owners at a glance

| Owner | Holds | Never |
|---|---|---|
| spec or design (`.combo/specs/`, GDD, Art Bible) | accepted intent, constraints, settled decisions, freedom | observed code passed off as approval |
| knowledge (`.combo/knowledge/` or wiki) | grounded relationships, mechanisms, lessons with limits | binding intent copies, unsupported claims |
| work (`.combo/work/<work>/WORK.md`) | destination, open questions, frontier, fog, focus, evidence pointers | a second design, chat logs, finished-ticket lists |
| capabilities (`.combo/capabilities/` or tool docs) | proven invocations, prerequisites, limits | untested operations shown as working |
| artifacts and evidence | source, renders, prototypes, tests, observations with conditions | acceptance claims without authority |

## Onboard an existing project

Only on request. A minimal index is not onboarding.

1. **Explore** the root and writable scope: requirements, design docs, trackers, entrypoints, representative code, data and state paths, tests, tools, relevant history, cross-domain relationships, risky boundaries. Change nothing in the product.
2. **Synthesize** a model: purpose and domain, intended outcomes and constraints, actual mechanisms and ownership, load-bearing reasons, direction and work in progress, how to verify. Keep accepted intent, observed behavior, evidence, proposals and unknowns apart; code and earlier AI explanations are not approval. Test it against representative future changes.
3. **Resolve** facts yourself ([inquiry](../areas/inquiry/PROCESS.md), [experiment](../shared/experiment.md)); user-owned gaps that survive investigation → [intent](../core/intent.md) and [grilling](../shared/grilling.md); a large question space → [wayfinding](../shared/wayfinding.md). An unavailable owner blocks only dependent claims.
4. **Establish** routes to existing owners, grounded knowledge and confirmed intent; no new folders, duplicate specs, migrations or refactors by default.
5. **Validate** with cold-reader questions (who owns this mechanism, intended vs actual, a cross-domain change, how to verify, how to resume) traced to primary sources. Report what remains unknown.
