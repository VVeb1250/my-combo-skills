# Improvement: change how the work is done

**Use when:** the user asks for a retro, a better process, or skill/instruction authoring — or you have concrete evidence that the same agent or process failure keeps repeating, or failed even when the process was followed.
**Skip when:** a task just finished, a single product bug occurred, or a project note is outdated (fix stale project notes directly in [knowledge](knowledge.md)).

## Do

### 1. Find where it broke

Inspect only sessions, traces, and artifacts you are allowed to read. Separate a process weakness from a one-off error or changed intent. If the actual process cause is still unclear → [diagnosis](../shared/diagnosis.md).

Locate the first failure point (activation, discovery, unclear intent, judgment, missing tool, implementation, interruption, or misleading evaluation):

1. **Never seen** (discovery/activation) → fix how the instruction is found; do not duplicate the text elsewhere.
2. **Seen, but the moment was not recognized** (unclear trigger/intent) → rewrite the sign so the agent can spot it.
3. **Recognized, but another action won** (judgment) → name the tempting wrong action and explain why it fails.
4. **Followed, and the result was still bad** (wrong rule/implementation) → fix or retire the instruction itself.
5. **Missing tool, interruption, or misleading evaluation** → fix the tool, recovery path, or check instead.

If observed behavior was already right, add no rule — **"no change" is a valid result.**

Choose the smallest causal intervention that requires the least remembering: an interface cue that prevents misuse → a tool or automatic check → a single sentence at the decision point → retiring an obsolete pattern → or no change. Remove what the new rule replaces. Never edit global policies or add extra agents on your own initiative.

### 2. Authoring for an agent (skills and instructions)

1. **Ground in actual owners and sources.** Re-read existing owners and original references; keep provenance and licenses for anything adapted.
2. **Start from observable behavior.** For each rule, define: the observable trigger, what the agent perceives and decides, the action, the produced result, and the exit condition — plus a positive case (must act), a negative case (must stay out of the way), and a case unlike the examples.
3. **Use signs an agent can actually notice.** *"Before the first edit"* and *"you are about to write 'done'"* work; *"when substantial"*, *"if consequential"*, and *"as appropriate"* let an agent excuse itself. Say **why** so it handles unlisted cases.
4. **Put links at the point of need** as `condition → page or record → expected result`. One owner per rule: inline what every branch needs, link branch-only detail. Say each rule once; emphasis everywhere is emphasis nowhere.
5. **Show one Wrong / Right example** where the mistake is tempting (never use the evaluation test case as the example).
6. **Shorten by deleting duplicate, obsolete, or irrelevant text** before compressing wording — never cut the reasoning that changes behavior.

### 3. Test before claiming improvement

Write evaluation cases before looking at results (positive, negative, and unseen). Candidate improvement needs comparison → [experiment](../shared/experiment.md): run baseline and candidate under the same conditions and compare what the agent actually did, in what order, at what cost, and with what outcome quality — not what it claims it did.

Desk review catches contradictions and broken links; it never proves activation or behavioral change. State clearly which kind of evidence you have.

### 4. Keep learning and installation separate

- Validated reusable lesson that helps future work → [knowledge](knowledge.md): record it with scope and limits.
- Editing source files does not install them. Explicit authorized installation or migration of a validated change → [maintenance](maintenance.md).

## Example

- **Wrong:** an agent forgot to check `git status` once, so you paste a bold ALL-CAPS warning into three files and declare the skill improved after reading it yourself.
- **Right:** inspect the trace, see the agent never opened `git.md` before committing because the implementation page lacked a link at the commit step, add one decision-local link there, and compare baseline vs. candidate on a commit task and a read-only task.

## Done when

You report the causal failure point, the smallest change made (or an honest "no change"), what was actually tested versus only desk-reviewed, any reusable lesson saved to [knowledge](knowledge.md), and leave installation to explicit authorization via [maintenance](maintenance.md).
