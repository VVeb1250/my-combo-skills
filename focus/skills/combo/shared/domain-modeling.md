# Domain modeling: agree on what the words mean

**You are here because** one word means two things, the code and the user describe something differently, or a rule depends on a relationship nobody has stated.
**Bring back** each meaning with an example, how the things relate, and what is still unclear.

1. **Start from existing words.** Read the project's glossary, spec and code. Code shows how it works today, not what was meant.
2. **Test the word with real cases.** Take an ordinary case, one at the edge and one exception. "Is a cancelled booking still a booking? Does it still take up the slot?" A definition that cannot answer these is not finished.
3. **Say how things relate.** What identifies each thing, what states it passes through, who may change it, and what else changes with it. Separate "causes", "must" and "usually goes with".
4. **Show the conflicts.** When the user's words and the project disagree, put both side by side and find out which is intended. Neither the code nor the wiki wins automatically.
5. **Fix it in one place.** Update the definition where the project keeps it, as soon as it is settled. Mark what is intended and what is true today. Record the reason only when the choice was surprising or hard to reverse.

Explain it in the detail that the caller needs. Not every subject needs entities or a schema. Say what the model does not cover.

## Open next if

- Only someone outside this conversation knows: [stakeholder](stakeholder.md). Return with their answer or the gap.
- It depends on outside facts: [inquiry](../areas/inquiry/PROCESS.md). Return with the fact and its source.
- Later work will rely on this meaning: [knowledge](../environment/knowledge.md). Return with the page updated.
