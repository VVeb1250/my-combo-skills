# Implementation: build one real piece and watch it work

**You are here because** the goal and the mechanism are clear and it is time to change code.
**Bring back** the piece working, how you saw it, and anything you could not check.

Still missing a decision from the user? Ask now and stop here, even for a first version. Code built on a guessed answer looks finished, which makes the guess harder to undo.

## 1. Before the first edit

Read the code you will change and whatever calls it. Write down what you will observe when it works, taken from the requirement and not from the code you are about to write.

Choose a piece that someone could use or see, small enough to check on its own.

## 2. Build it

When a test is practical, see it fail for the right reason first. Then write the smallest complete version of the real mechanism and see it pass.

Then try an input you did not have in mind while writing. This catches the most tempting shortcut: code that produces the right answer for the example and nothing else.

Wrong: `square(10)` returns 100 because the test asks for 100.
Right: the result depends on the input, and -3 and 0 work too.

Real constants, settings and exceptions are fine. Placeholder behavior that looks finished is not. If no failing test is possible, choose another honest check and say what it misses.

Use the project's own tests and checks, and extend them where the change reaches further. Do not write a pile of tests for behavior you only imagine. Keep tests repeatable: fixed seeds, separate data, expected values worked out independently. Before reshaping code, capture what it does now.

## 3. When it does not work

Find out why before changing more. If a second attempt fails, stop and use diagnosis. Remove what your failed attempts left behind. If an assumption behind the design was wrong, repair the design first.

A workaround is sometimes right. Write down why it is needed, where it stops working and when it can go. Do not describe it as an optimization or a design choice if it is not one.

## 4. Before calling the piece finished

- The original problem is gone, seen where the user would see it.
- Existing callers still work, and so do errors and empty states.
- The old path is removed once nothing needs it. Other people's changes are untouched.

A prototype is finished when it has answered its question. It is not permission to build the product.

## Open next if

- You cannot say which part should do this: [design](design.md). Return with the mechanism.
- Something fails and you cannot explain it: [diagnosis](../../shared/diagnosis.md). Return with the cause.
- You are not sure that the mechanism can work: [experiment](../../shared/experiment.md). Return with what happened.
- Old code is in the way of the real fix: [gardening](gardening.md). Return with it cleaned and the behavior unchanged.
- You are about to write "done": [evidence](../../core/evidence.md). Return with what you saw, and keep what later work will rely on.
- A finished piece is worth saving, or the next step is risky: [git](../../environment/git.md). Return with the commit.
- You changed how something works, or learned a surprising reason: [knowledge](../../environment/knowledge.md). Return with the page corrected.
- An agreed assumption turned out wrong: [work](../../core/work.md). Return with only the affected parts reopened.
