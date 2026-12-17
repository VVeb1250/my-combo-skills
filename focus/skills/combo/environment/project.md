# Project: find your bearings and keep signposts true

**Use when:** entering a writable managed project, root or owners are unclear, a route is stale, or work opens, moves, or retires.
**Skip when:** a read-only request, foreign repo, or unrelated chat — never bootstrap `.combo/` there.

## Do

1. **Orient.** Confirm root, checkout, branch, and write scope (if several projects could be meant, ask before writing). Read `.combo/INDEX.md`, plus the active-work shelf or existing tracker only when locating or resuming work. Native conventions win: link existing specs, GDDs, Art Bibles, wikis, trackers, or tool docs instead of copying into `.combo/`.
2. **Bootstrap or update routes.** Update `.combo/INDEX.md` + active-work shelf or existing tracker only on authorized bootstrap, stable route changes, or work lifecycle changes — never on routine edits:
   - **First index (writable user project only):** write one minimal `.combo/INDEX.md` (purpose, fixed constraints, owner routes, active-work pointer). Create `.combo/work/` and a shelf (e.g. `.combo/work/INDEX.md`) only when state must survive turns; never pre-create empty folders.
   - **Separate lifetimes:** keep mutable work on the active-work shelf, not inside `.combo/INDEX.md`.
   - **Hand-written by default:** edit `.combo/INDEX.md` directly. If the project already generates an index with its own tool, edit the sources and rerun that tool instead; keep its metadata, IDs, and links. A fresh index is not proof that its content is true.
   - **Retiring or moving records:** follow [knowledge](knowledge.md) so IDs and history stay reachable and active links point to replacements.
   - **Choose-ready signposts:** state each area's purpose and cross-domain boundaries, not a bare link list. Check cold: can a newcomer reach the next open question and one settled decision from `.combo/INDEX.md`?

## Owners at a glance

| Owner | Holds | Never |
|---|---|---|
| Spec (`.combo/specs/`, GDD, Art Bible) | Accepted intent, constraints, settled choices, freedom | Code passed off as approval |
| Knowledge (`.combo/knowledge/`, wiki) | Grounded mechanisms, relationships, limits | Spec copies, ungrounded claims |
| Work (`.combo/work/<work>/WORK.md`) | Destination, open questions, frontier, fog, evidence pointers | Second design, chat logs |
| Capabilities (`.combo/capabilities/`, tool docs) | Proven commands, prerequisites, limits | Untested tools |
| Artifacts & evidence | Code, renders, tests, observations with conditions | Acceptance without authority |

## Full brownfield onboarding

A minimal index is not onboarding. For "combo-init" / "onboard an existing project", open [onboarding](onboarding.md) (fact gaps → [inquiry](../areas/inquiry/PROCESS.md) or [experiment](../shared/experiment.md); user-owned gaps → [intent](../core/intent.md) or [grilling](../shared/grilling.md); tangled spaces → [wayfinding](../shared/wayfinding.md)).

- **Wrong:** copy `docs/spec.md` into `.combo/specs/`, pre-create empty folders, and list bare file links in `.combo/INDEX.md`.
- **Right:** link `docs/spec.md` from `.combo/INDEX.md` with its boundary noted, and create a folder only when it has something to hold.

## Done when

Return verified root, write permission, and pointers to canonical owners; the caller decides next steps.
