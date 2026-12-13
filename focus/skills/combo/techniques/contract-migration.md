# Contract migration

**You are here because** other programs or saved data must keep working while something they depend on changes.
**Bring back** the safe order, what must be true before each step, and how to recover.

1. **Find who depends on it.** Read the real schema or interface, then look for actual users: other services, old app versions, jobs, saved files. Note the deployment order and the amount of data. An unchecked user means the old form cannot be removed yet.
2. **Use the safe order:** add the new form beside the old, copy the data, move readers and writers, and remove the old form last. At each step both old and new versions must work together.
3. **Make the copy restartable.** Limit its size, let it run twice without harm, prove that it is complete, and allow for writes that arrive while it runs.
4. **Try it on realistic data** that you are allowed to use. Measure locks, transaction size and duration. "Online" operations may still lock; check this engine and version.
5. **Plan recovery.** Going back to the old code may not bring the data back. You may need a forward fix or a kept copy.

Never edit a migration that has already run somewhere shared. If a shared type already defines the contract, do not create a second one. Running this in production, or deleting data, needs the user's go-ahead. Record the agreed steps where the project keeps them.
