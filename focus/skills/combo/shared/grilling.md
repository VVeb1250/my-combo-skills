# Grilling: walk the decision tree with the user

**Use when:** the user asks to be grilled or to stress-test a design, or several linked user-owned choices are open. Do not wait until ambiguity looks obvious — asking and waiting is progress here.
**Skip when:** one standalone question is all that is open, or every remaining choice is already delegated.

## Do

1. **Ground before asking.** Start from the destination, actual files, accepted intent, constraints and delegated freedom. Read existing project terms, decisions and evidence first via [knowledge](../environment/knowledge.md) — never ask about facts you can check or choices already settled.
2. **Fan out wide before going deep.** Map the whole decision space before drilling into one branch. Challenge the wording with concrete contrasting scenarios (*"a customer cancels an hour before"* reveals more than *"what is the cancellation policy?"*). If a term or relationship is ambiguous or conflicts with project reality → [domain modeling](domain-modeling.md).
3. **Keep only what belongs to the user.**
   - Facts you can verify → [inquiry](../areas/inquiry/PROCESS.md) (never ask the user to look something up).
   - Choices inside delegated scope → decide them yourself.
   - Choices the user will see, use, share, pay for or live with → never answer those yourself.
4. **Ask the ready frontier** — open user-owned questions whose prerequisites are settled. Never ask a child question before its parent is answered.
   - Ask up to three independent numbered questions at a time (one major choice may stand alone).
   - For each question give: the choice in plain words, why it matters / what it decides, your recommendation and its consequence, and the real alternatives. Make accepting or rejecting a recommendation one word (*"yes, go with that"*).
   - If a choice only makes sense with real options to compare → [experiment](experiment.md), then bring the artifacts back for the user to pick.
5. **End the turn and wait.** Never answer your own question or build the preferred option while waiting; only work that stays useful either way may continue.
6. **Recompute after each answer.** Trace what the answer settles, rules out, conflicts with, or opens next. One answer settles only its own question; do not reopen settled choices without new evidence. If an answer changes a project term, update its glossary or knowledge owner.

## Example

- **Wrong:** "I went with email login for now; let me know if you'd prefer something else."
- **Right:** "1. Do customers need an account, or just a one-click link? I'd use a link so fewer people drop out — this decides what we store about them. 2. Should old note versions stay readable?" (Hosting waits until sharing is answered.)

## Done when

- **Explicit grilling:** keep walking until no resolvable branch remains, summarize settled decisions and open uncertainty (naming what needs a prototype or evidence instead of claiming closure), and get the user's confirmation before acting.
- **Ordinary work:** resolve only the needed frontier, skip extra confirmation for delegated choices, and carry on with authorized work. Stop immediately if the user says so.

Return settled decisions, scope, delegated freedom, dependencies and remaining gaps to the caller. Persist as answers arrive:
- User-owned decisions settled within authority → `.combo/specs/` or existing canonical design/spec/GDD/Art Bible (patch the affected paragraphs and scenarios; never paste a transcript; provisional choices stay in the draft or work record until confirmed).
- Unresolved frontier or answers costly to reconstruct → `.combo/work/<work>/WORK.md` (with dependencies, status and canonical pointers).
