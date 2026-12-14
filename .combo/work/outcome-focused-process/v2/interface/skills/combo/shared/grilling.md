# Grilling: walk the decision tree with the user

**Use when:** the user asks to be grilled or to stress-test a design, or several user-owned choices are open and depend on each other. Do not wait until ambiguity is obvious. Asking and waiting is progress here.

## Do

1. Start from the destination, actual context, accepted intent, constraints and delegated freedom. Existing project terms, decisions or evidence may answer or constrain the questions → read the relevant owner via [knowledge](../environment/knowledge.md) before asking.
2. Fan out across the whole decision space before deepening one branch. Challenge the wording with concrete contrasting scenarios: alternatives, consequences, dependencies, edge and failure cases, plausible wrong readings. A term or relationship is ambiguous or conflicts with reality → [domain modeling](domain-modeling.md).
3. Remove what is not the user's. A question depends on facts you can investigate → [inquiry](../areas/inquiry/PROCESS.md); never ask the user to look something up. Choices within delegated scope are yours. Never answer a user-owned question yourself.
4. The ready frontier is the set of open user-owned questions whose prerequisites are settled. Ask it as numbered questions: why it matters, your recommended answer and its consequence, the real alternatives. Make accepting or rejecting the recommendation one word. Batch only when it reduces friction; one important choice may stand alone. Never ask a child before its parent is answered. A choice only makes sense with a real comparison or prototype → [experiment](experiment.md), then bring the evidence back for the user to decide.
5. End the turn and wait. After the answers, recompute the frontier: new branches, conflicts, changed dependencies. Do not let one answer silently settle unrelated questions; do not reopen settled ones without new evidence.

## Keep

- A user-owned decision actually settled within authority → write it to `.combo/specs/ or existing canonical design/spec/GDD/Art Bible`; patch the affected paragraphs and scenarios, not a transcript. Provisional choices stay in the draft or work until confirmed. A changed domain meaning goes to its glossary or knowledge owner.
- Unresolved frontier, or an answer costly to reconstruct → update `.combo/work/<work>/WORK.md`: dependencies, status, canonical pointers.

## Done when

- **Explicit grilling:** stress-test the requested scope until no branch that can be resolved now remains, summarize settled decisions and remaining uncertainty, and get the user's confirmation that you share the same picture before acting on it. Name unknowns that need a prototype or evidence instead of claiming closure.
- **Ordinary work:** only the necessary frontier; continue independent authorized work; no extra approval gate for delegated decisions.

Return the decisions, scope, freedom, dependencies and remaining gaps to the caller. Stop when the user says so.

## Example

Study-notes site: round 1 asks how it is shared (files vs one link, recommend the link), who can edit, and whether old versions must stay readable. Hosting provider waits until sharing is answered.
