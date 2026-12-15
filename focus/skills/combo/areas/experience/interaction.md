# Interaction: can they reach their goal and recover?

**Use when:** a screen, flow or interface must be clear, discoverable or recoverable — new workflows, confusing steps, error states or interrupted tasks.
**Skip when:** the interaction flow is already clear and only visual polish or underlying code behavior needs work.

## Do

1. **Set the scenario.** Recover a real user goal, context, starting state, abilities and constraints.
2. **Run a cognitive walkthrough without inside knowledge.** Start from the user's real entry point. At each step, look only at what is visible and predict what they will do before checking the code or intended route — knowing where you put the button is not evidence that they can find it. Ask four questions:
   - Do they have a reason to aim for this step now?
   - Can they find the control?
   - Can they tell it produces the effect they want?
   - Can they see that it worked?
3. **Tell each failure as a causal story.** Name the cue that is present or missing, what the user believes because of it, and what it costs — never just a click count. Decide whether the friction is accidental, protective or deliberate. Test an error, an alternate path, an interruption and returning later to verify recovery.
4. **Fix the cause, not the symptoms.** Repair information architecture, affordance, wording, feedback, state or the underlying interaction model. If two actions imply the same outcome, change the discriminating cue or model instead of scattering helper text. Define what the user must be able to do before picking a UI component, and preserve expressive identity.
   - Visual hierarchy or feedback hides the cue → [craft](../creative/craft.md), keeping the scenario intact.
   - Mechanism or feasibility limits the flow → [design](../engineering/design.md): return constraints or options.
   - The problem may be that nobody needs this flow, not the interface → [product](../product/PROCESS.md): check the value premise.
   - Specialist interaction or accessibility practice is missing → [expertise](../../shared/expertise.md).
5. **Re-walk on a real surface.** Verify the confusion is gone and has not simply moved to the next step; check empty/error states, small viewports, keyboard and screen reader paths where relevant.
   - Uncertain between interaction models → [experiment](../../shared/experiment.md): walk through comparable prototypes.
   - Need a repeatable check of actual paths, state persistence and recovery → [runtime verification](../../techniques/runtime-verification.md).

## Example

- **Wrong:** "Saving takes too many clicks."
- **Right:** "The editor shows `Save` and `Export` side by side; both cues imply 'keep my work', so users press `Export` and lose edits. Autosaving and renaming `Export` to `Download image` removes the ambiguity."

## Done when

You return the scenario decision, what changed, what you observed, and what remains unverified. An agent walkthrough is provisional evidence, never a human study.
- Accessibility, runtime behavior or human claims need more proof → [evidence](../../core/evidence.md).
- An interaction hypothesis, walkthrough finding or pending human validation affects later work → record the scenario, observations and provisional status in `.combo/work/<work>/WORK.md`.
