# Continuity: pick up where the work really is

**You are here because** you are resuming, context was compacted, you were interrupted, or you are about to lose context that would be costly to rebuild.
**Bring back** the verified state and the next action, or a saved state someone else could continue from.

## Resuming

A summary tells you where to look. It does not tell you what is true.

1. Read the latest request. Is it really continuing this work? Did anything change: the goal, the limits, a "stop"?
2. Read the work record and the parts of the accepted spec it points to. If you do not know which record, check the active-work list.
3. Check reality: branch, staged, unstaged and untracked changes, running processes, and anything already sent or published. Separate your changes from other people's.
4. If an action may or may not have happened, look at its destination before repeating it. Sending twice can be worse than not sending.
5. Continue with the next open step and read only what it needs. Do not restart or re-ask what was settled.

A question you asked and never got an answer to is still open. Silence, or a summary that skips it, is not an answer.

## Saving

Save when losing it would hurt: a decision was made, something real was discovered, a good candidate exists, or a risky step is next. Use the existing work record, and keep:

- the goal, its limits, and why the remaining work is shaped this way
- what is decided, with links, and what is still a guess
- open questions, what waits on each, and what was ruled out
- the actual state: branch, files, what was seen working, the best version so far
- the next action, and what it returns to if it is part of something larger

Skip the conversation and the step-by-step log. Check that someone with only the files could find the next step.

## Interruptions

- A question from the user is not a cancellation. Answer it, then continue.
- "Later" keeps the task open. A changed request replaces only what it touches.
- "Pause" allows a checkpoint if you may write. "Cancel" ends that work. "Stop" ends everything, with no checkpoint and no cleanup.

Choose between continuing, compacting and a fresh session by what is worth keeping. A handoff to someone else should be the smallest note that lets them start, with a warning to recheck anything that moves.

## Open next if

- A clean set of your changes is worth a commit: [git](git.md). Return with the commit or the reason not to.
- You have the state but no longer know why it matters: [focus](../core/focus.md). Return with what drives the next step.
- The goal, scope or dependencies changed: [work](../core/work.md). Return with only the affected parts revised.
