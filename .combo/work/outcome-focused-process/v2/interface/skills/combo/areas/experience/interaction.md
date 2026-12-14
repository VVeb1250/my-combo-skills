# Interaction: goal, cue, action, feedback, recovery

**Use when:** whether a person can reach their goal through the interface is the question: confusing flows, discoverability, errors, interrupted tasks, a new workflow.

## Do

1. Recover a meaningful user goal, context, starting state, abilities and constraints.
2. Walk the scenario end to end from the user's real starting point. Before looking at the intended action or the internal route, predict the next action from only what is visible. Private implementation knowledge is not evidence of discoverability.
3. At each consequential step check: does the user have a reason to form the right goal, can they find the action, will they connect it to the intended effect, will they recognize progress? A failure story names the cue that is present or missing, the likely wrong interpretation and the consequence, not a click count.
4. Decide whether a difficulty is accidental, protective or deliberately meaningful. Include an error, an alternative path, an interruption or a contrasting starting state when it could expose a hidden dependency; check the person can recover where they were.
5. Fix at the cause: information architecture, affordance, feedback, workflow, language, state or interaction model. If two actions imply the same result, fix the discriminating cue or model instead of adding explanatory text everywhere. State what users must be able to do rather than reaching for a familiar component. Keep expressive identity and legitimate constraints.
   - visual hierarchy or feedback is the cause → [craft](../creative/craft.md), keeping the scenario
   - a mechanism or feasibility issue → [design](../engineering/design.md): a constraint or option
   - the value premise may be wrong, not the interface → [product](../product/PROCESS.md); a substantial change goes through work
   - interaction or accessibility expertise missing → [expertise](../../shared/expertise.md)
6. Test on a faithful interaction or prototype. Uncertain model needs a prototype or discriminating test → [experiment](../../shared/experiment.md). Need a repeatable walkthrough of an actual path, state or recovery → [runtime verification](../../techniques/runtime-verification.md). Compare the affected path before and after; check the confusion is gone, not moved. Inspect relevant states and accessibility surfaces.

## Example

A map editor has "Save" and "Export" side by side; users press Export expecting their work to be kept and lose edits. The cause is that both cues imply "keep my work". Fix the cue or the model (autosave, rename Export to "Download image"), then rerun the same path.

## Done when

You return the scenario decision with actual observations and limits. An agent walkthrough is provisional evidence, not a human study; accessibility, behavior or human claims needing more → [evidence](../../core/evidence.md). A hypothesis, walkthrough result or pending human validation that affects later work → keep the scenario, evidence and provisional status in `.combo/work/<work>/WORK.md`.
