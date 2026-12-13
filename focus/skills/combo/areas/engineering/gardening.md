# Gardening: remove what no longer earns its place

**You are here because** code that is obsolete, duplicated or built on a wrong assumption is in the way of the work.
**Bring back** less to understand, the same behavior, and how you know it is the same.

Clean up what this work touches. Tidying unrelated code, or aiming for fewer lines, is not the goal.

1. **Pin down what must stay.** List the behavior people rely on and check it before changing anything. Code that nobody calls may still be used by settings, scripts or saved data.
2. **Name the real cause:** two owners of the same thing, a dead path, a layer that hides nothing, the same special case in many places, an assumption that is no longer true.
3. **Fix it at that cause,** in small steps that can each be checked. Compare with leaving it alone, including the cost of moving everything that uses it.
4. **Remove the old path last,** after everything has moved. Keep deliberate exceptions and other people's changes.
5. **Check the same behavior again** on the real thing. Compiling is not enough.

If the result is not simpler for the next reader, undo it.

## Open next if

- You do not know who depends on it: [architecture](architecture.md). Return with the map of this one part.
- The new shape needs a real decision: [design](design.md). Return with the mechanism and the order of the move.
- You are about to say "nothing changed for users": [evidence](../../core/evidence.md). Return with what you compared.
