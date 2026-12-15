# Intent: settle what the user owns before building on it

**Use when:** the work is new or changes what something is for, two sources disagree, or it is unclear who decides — even when the request sounds clear. The failure is assuming the answer, not feeling confused.
**Skip when:** an accepted spec, design doc, GDD, Art Bible or earlier user answer already settles the choice for the next step.

## Do

1. **Recover what is already settled.** Read the latest request, the accepted design owner (`.combo/specs/` or the project's canonical design/spec/GDD/Art Bible), prior exclusions, and the actual system. Separate what exists today from what anyone intended.
   - Settled means the user said it, accepted it in a spec, or explicitly handed it to you ("you choose").
   - Not settled: silence, a request to build, an uncommented prototype, existing code, or an AI-written note. Agreeing to one part is not agreeing to the whole.
   - If two authoritative sources disagree, treat that as a question — never silently overwrite one.
2. **Walk through concrete scenarios.** Picture two or three real uses that fit the user's words but lead to different outcomes — including one that satisfies the words yet misses the point (who opens it, what they see first, who else sees it, what happens next week or on failure). Wherever sensible stories split, you have found an open choice.
3. **Sort every open question:**
   - A fact you can verify → look it up yourself ([inquiry](../areas/inquiry/PROCESS.md)); never ask the user to look up facts.
   - Knowledge held only by a third party → [stakeholder](../shared/stakeholder.md); return with their answer or the gap.
   - A domain term or relationship used in two senses → [domain modeling](../shared/domain-modeling.md); return with one meaning and an example.
   - How it works inside (with the same result for people) or a delegated choice → decide it and report what you chose.
   - What people see, use, share, pay for, store, feel, or are stuck with → the user's choice.
4. **Ask, or decide and proceed.** If a different user answer would mean redoing the work:
   - For a few choices: ask directly with concrete options, your recommendation and what depends on it, then end the turn.
   - For several linked choices, or when the user asks to be grilled → [grilling](../shared/grilling.md), then end the turn.
   - While waiting, do only independent research or work that stays useful either way. Never build on a guessed answer, even as a "first version" or "reversible draft". When words are not enough to compare options, make a clearly labelled comparison via [experiment](../shared/experiment.md) — building only the option you prefer is not a comparison.

## Example

Request: *"Build a nice website to share my study notes with friends."*

- **Wrong:** build a static site from local files and note at the end that a hosted link with live edits is also possible.
- **Right:** ask whether friends should open one live link with current notes or download an exported copy, and whether notes are public or login-gated — recommend one option, explain what depends on it, and wait before building.

## Done when

Every choice the next step depends on is answered or delegated.
- Write settled intent and delegated freedom to `.combo/specs/` (or the existing canonical design/spec/GDD/Art Bible) before building on it; if the decision needs formal review as a document → [specification](../shared/specification.md). State outcomes, leaving implementation open unless it matters.
- Keep open choices, prerequisites and useful rejected reasons in `WORK.md`, not in the spec. An old decision stands until replaced with authority.
- An unresolved choice blocks only work that depends on it. Handing you a creative choice does not guarantee they will like the result — show it to them. Stop here if discovery or design was the whole request.
