# Gameplay: test whether the rules create real play

**Use when:** the question is about player choices, balance, challenge, economy, encounter dynamics or how play feels.
**Skip when:** the game rules and feel are settled and only an engineering bug or art asset remains.

Technical correctness does not make a game worth playing. Keep game-feel tuning, feedback clarity and intention support distinct from whether the underlying rules actually create a choice.

## Do

1. **Anchor in the player fantasy and scale.** Name who the player gets to be, what moment they came for, and the scale of the question: session, core loop, encounter or moment-to-moment control.
2. **State a falsifiable playable hypothesis.** Write what situation the player meets, what they perceive and decide, which rules change, and why that dynamic should produce the intended moment (*"when ammo is low, the player must choose between holding the bridge and saving the squad"*). Trace one cycle from intention through action to state and feedback.
3. **Check where play goes flat:**
   - One dominant option always wins, erasing the choice.
   - The alternative carries no real cost, making the choice hollow.
   - Failure teaches nothing actionable for the next attempt.
   - Early advantage snowballs until later decisions stop mattering.
4. **Probe the smallest faithful version with two contrasting cases.** Pick two opposing playstyles or situations before tuning (such as rushing vs turtling, or fast vs slow enemies). Balance can start in numbers or simulation; embodied feel requires real controls with the motion and sound that carry it.
   - Rule, economy, balance or feel hypothesis needs a real trial → [experiment](../../shared/experiment.md): return what play or simulation showed.
   - Mechanism feasibility blocks the probe → [design](../engineering/design.md): return what is possible.
   - A minimal playable slice is needed and authorized → [implementation](../engineering/implementation.md): build a probe, not production.
   - Responsiveness, weight, feedback timing or intention support is the issue → [game feel](../../techniques/game-feel.md): tune the specific cause.
   - Visuals, audio or motion hide readability or feel → [craft](../creative/craft.md), then return.
   - Specialist game design practice is missing → [expertise](../../shared/expertise.md) (not a generic list of mechanics).
5. **Tune one cause against a saved baseline.** Watch actual decisions, timing and feedback — not just whether the build runs. If controls respond and feedback is clear yet the intended choice still does not emerge, change the rule, reward or encounter; effects cannot rescue a missing decision.
   - Changing a binding game pillar or user-owned trade-off → [intent](../../core/intent.md): return the user's decision.

## Example

- **Wrong:** Turtling always wins in an RTS, so you add heavier projectile impacts and screen shake to make attacking feel punchier.
- **Right:** Run a fixed-seed attacker vs turtler probe across several sessions and test resource incentives for map expansion so attacking carries real upside.

## Done when

You return the playable finding, what it means for the rules, and what still requires a human player. Automated runs show reachability and dynamics, never enjoyment — never claim fun without human playtesting.
- Play or behavior claims need scoped proof → [evidence](../../core/evidence.md), keeping simulation, agent playthrough and human playtesting strictly separate.
- A playable hypothesis, tuning observation or candidate affects future decisions → record the build, pillars pointer, conditions and pending human judgment in `.combo/work/<work>/WORK.md`.
