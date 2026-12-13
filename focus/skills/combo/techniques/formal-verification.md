# Formal verification: check every case, not a few

**You are here because** a rule must hold in every order or input, and examples cannot cover them: money, safety, concurrent changes, retries, parsers.
**Bring back** the rule, whether it holds, the limits of the check, and a concrete sequence if it fails.

## 1. Choose the rule

Say it in the language of the project, with the harm if it breaks: "No payment is taken twice, even if the network drops and the app retries." Find the code that is responsible. Choose the rule that matters most, not the one that is easiest to prove.

## 2. Choose the cheapest honest check

- Orders of events: try them all in a small model, or use a model checker.
- The code itself: a verifier, solver or proof.
- If neither is available: many generated inputs run against the real code.

State the limits: how many users, steps and retries, and what is assumed. A limited check is not a proof for everything. A model that passes says nothing about code that does something else.

## 3. Make it match reality

Link each step in the model to real code. If the model does something in one step, the real system must do so too, or you must write down the difference.

Then break the rule on purpose in a copy, for example by removing a guard. The check must fail. If it still passes, it was checking nothing. Run the real tool and keep the command, version, limits and result.

Tell a failure as a story of real events. Decide whether the model or the product is wrong. Never weaken the rule to make it pass.

## 4. Keeping an existing check true

1. Run it as it is, before editing. A pass shows only that the old model agrees with itself.
2. See what changed in the code since it was last matched, including new places that change the same state.
3. Decide for each change: no effect, the model is out of date, the promise was changed with approval, or the product may be wrong.
4. Update the model from the code and the agreed rule, not from what makes it pass.
5. Replay each failure against the real code. An impossible step means that the model is wrong. A possible one means that you found a product bug, and it stays a finding even if the model was also outdated.
6. Check again that the broken version fails. Only then record the new matching version.

Report each rule as still matching, updated, product bug or blocked. If only an audit was asked for, do not repair the product.

To explain the result, show the states in project words and the shortest failing sequence. Say what a diagram leaves out; it explains the check and is not a proof by itself.

## Open next if

- The check will be used again: [capability](../shared/capability.md). Return with the command, coverage and limits recorded.
