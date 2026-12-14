# Gameplay: fantasy, dynamics, choices, feel

**Use when:** the question is about what playing is like: a loop, encounter, balance, economy, a mechanic that "isn't fun", or game feel. Technical correctness alone is not fun.

## Do

1. Start from the intended player fantasy and actual play, at the scale of the question: session, core loop, encounter or moment.
2. Write a playable hypothesis: the situation the player meets, what they perceive and decide, which rules change, and why the resulting dynamics could produce the intended experience. Trace one real cycle from intention through action to state and feedback.
3. Ask only the relevant questions: does a trivial or dominant strategy erase the choice? does the alternative have a meaningful cost? does failure teach something actionable? what counterplay, incentives, learning or emergent interactions exist?
4. Set a specific contrasting situation before tuning (commit to an attack vs hold position; a fast vs a slow enemy). Build the smallest probe with enough fidelity:
   - a simulated trace can answer balance; embodied feel needs a real controllable moment → [experiment](../../shared/experiment.md)
   - minimal actual playable implementation needed and authorized → [implementation](../engineering/implementation.md): a faithful probe, not production
   - mechanism feasibility blocks the probe → [design](../engineering/design.md)
   - responsiveness, physicality, feedback or intention support is the question → [game feel](../../techniques/game-feel.md)
   - visual, audio or motion craft needed for feel or readability → [craft](../creative/craft.md), then return
   - specialist game or domain practice missing → [expertise](../../shared/expertise.md), not a generic mechanic list
5. Tune one identifiable cause; observe timing, decisions and feedback, not just that it runs. Keep a baseline and compare real play instead of stacking changes. Look for runaway feedback and shallow choices across contrasting cases and sessions.
6. If input and feedback work but the intended behavior still does not appear, change the rule, incentive or encounter, not the effects. Tune inside delegated ranges; changing binding pillars or a consequential trade-off → [intent](../../core/intent.md).

## Example

RTS base defense where turtling always wins: the dominant strategy erases the attack choice. Probe: a fixed-seed map with an attacker and a turtler over several sessions. Changing projectile effects will not help; changing resource incentives for expansion might.

## Done when

You return a playable finding, settled decision or hypothesis with limits. Automated play shows behavior and reachability, not enjoyment; human playtest stays pending when absent. Play or behavior claims needing proof → [evidence](../../core/evidence.md), keeping simulation, playthrough and human enjoyment apart. A hypothesis, tuning observation or candidate that affects later decisions → keep the prototype, pillars pointer, conditions and open judgment in `.combo/work/<work>/WORK.md`.
