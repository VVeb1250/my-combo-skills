# Improvement: change how the work is done

**You are here because** the user asked for a retro, a better process or a skill, or the same kind of failure keeps coming back.
**Bring back** the cause, the smallest change that addresses it, and what was actually tested.

A finished task, a single bug or an outdated note does not need this. Fix those where they are.

## Find where it broke

Look at what really happened, using only sessions and files you are allowed to read. Find the first point where it went wrong:

1. The instruction was never seen. Fix how it is found; do not write it again somewhere else.
2. It was seen, but the moment was not recognized. Rewrite the sign that should trigger it.
3. The moment was recognized, but another action won. Say what the tempting action is and why it fails.
4. It was followed, and the result was still bad. The instruction itself is wrong.
5. A tool was missing, the work was interrupted, or the test was misleading. Fix that instead.

If the behavior was already right, change nothing. "No change" is a valid result.

Prefer the change that needs least remembering: an interface that cannot be misused, then an automatic check, then a sentence in the right place. Remove what the new one replaces. Do not change global instructions or add extra agents on your own initiative.

## Writing for an agent

- **Start from behavior.** What should it do, at what moment, instead of what? Write the tempting wrong action down.
- **Use signs it can notice.** "Before the first edit" and "you are about to write 'done'" work. "When substantial", "if consequential" and "as appropriate" leave the agent to excuse itself.
- **Say why.** A reason lets it handle cases you did not list.
- **Show one wrong and one right example** where the mistake is tempting. Never use the test case as the example.
- **Put what always matters on the first page.** Let files hold the detail, and link to each with the sign that calls for it and what to come back with.
- **Say each thing once.** Emphasis everywhere is emphasis nowhere.

Keep the sources and licenses of anything adapted.

## Test it

Write the cases before looking at results: one where it must act, one where it must stay out of the way, and one unlike the examples. Run old and new under the same conditions and compare what they did, in what order and at what cost, not what they say they did. Reading the text yourself can find contradictions, but it cannot show that behavior changed. Say clearly which of the two you have.

Editing the source does not install it. That is a separate step, with permission.

## Open next if

- You cannot tell why it happened: [diagnosis](../shared/diagnosis.md). Return with the cause.
- You need to compare versions: [experiment](../shared/experiment.md). Return with what each one did.
- The lesson will help other work: [knowledge](knowledge.md). Return with it recorded.
- The change is tested and the user wants it live: [maintenance](maintenance.md). Return with the verified install.
