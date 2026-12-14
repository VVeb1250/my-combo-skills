# Intent: settle what the user owns before building on it

**Use when:** the work is new or changes what something is for, and an accepted spec, design doc, GDD, Art Bible or earlier answer does not already settle it. Do this even when the request sounds clear; the failure is assuming the answer, not feeling confused.

## Do

1. Read what is already settled: the spec or design owner (`.combo/specs/` or the project's GDD, Art Bible, design doc), accepted decisions, exclusions, the actual system. Separate what exists today from what is intended.
2. Write two or three concrete scenarios the wording allows but that lead to different results, including one that satisfies the words and still misses the point.
3. Sort every open question:
   - a fact → find it yourself ([inquiry](../areas/inquiry/PROCESS.md)); never ask the user to look something up;
   - knowledge held by a third party → [stakeholder](../shared/stakeholder.md);
   - a domain term or relationship that is unclear → [domain modeling](../shared/domain-modeling.md);
   - a routine technical or delegated creative choice → decide it and say what you chose;
   - something the user owns (who it is for, how it is shared or stored, scope, look and feel, trade-offs they care about) → ask.
4. For a few user-owned choices, ask each directly: alternatives, your recommendation, the consequence. For a larger tree of choices, or when the user asks to be grilled → [grilling](../shared/grilling.md). Then end the turn. Independent research and a clearly labelled decision probe may continue; building on a guessed answer may not, even if it is reversible.

## Done when

Every choice the next step depends on is answered or delegated. Write settled intent and delegated freedom to the canonical design owner before dependent work. Keep open choices, prerequisites and useful rejected reasons in `WORK.md`. An unresolved choice blocks only work that depends on it. Stop if discovery or design was the request.

## Example

"Build a nice website to share my study notes with friends." Local files you send around and one shared link with current content are different products. Wrong: build the file version, then mention the link option afterwards. Right: ask which one, recommend one, before any file is written.

## Keep authority straight

- Separate binding outcomes from inferred drivers, optional approaches and hypotheses. Describe intended behavior and perception without locking technology unnecessarily.
- A delegated creative choice is not the user's taste approval. Code, notes, prototypes and silence cannot establish approval. Agreement on a few points is not approval of the whole draft.
- A conflict between the request and the record is a question, not permission to overwrite either.
- A reviewable binding design is needed → [specification](../shared/specification.md) (unless specification called you for this same question).
