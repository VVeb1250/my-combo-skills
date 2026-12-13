# Project: find your bearings and keep the signposts right

**You are here because** you do not know the project root or where its records live, or a signpost is missing or wrong.
**Bring back** the real root, what you may write, and links to the files that matter for this work.

## Find your bearings

Confirm the actual root, checkout and branch, and whether the project is the user's to change. Read `.combo/INDEX.md` if it exists. Look at the list of active work only when you need to find or resume some.

The project's own conventions win. If it already has a spec, design document, wiki or tracker, link to that instead of copying it into `.combo/`.

## Create the first index

Do this only in a project the user owns, when you may write and no index exists. Never do it for a read-only request, someone else's repository or an unrelated chat.

Make one small `.combo/INDEX.md`: what the project is for, its fixed constraints, where its spec, knowledge and tests live, and where active work is listed. Add a work record only when there is something to recover. Do not create empty folders for later.

## Keep it true

- Change the index when an owner or a lasting route changes. Change the active-work list when work starts, moves or finishes. Neither needs an update for every edit.
- Keep changing work out of the index itself; link to the list of active work, such as `.combo/work/INDEX.md`.
- If the index says it is generated, never edit it by hand. Change its source and run its generator, and keep its IDs, metadata and links. Do not migrate it without checking what reads it.
- When retiring a record, follow [knowledge](knowledge.md): point active links to the replacement and keep the history reachable.
- Next to an area, name what it is for and which other areas it affects. A bare list of links does not help anyone choose.

Check it as a stranger would: starting from the index, can you reach the next open question and one settled decision?
