# Experiment: try it to find out

**Use when:** reasoning alone cannot settle a question, two genuinely different options both look viable, or the user needs real examples before choosing.
**Skip when:** no result would change the decision.

## Do

1. **Name the decision and what would change it.** Write the caller's decision, the competing hypotheses, and the observation that would swing it. One discriminating probe is often enough; build multiple candidates only when genuine uncertainty remains.
2. **Isolate and keep conditions fair.** Preserve a baseline and comparable inputs, seeds, settings and conditions; isolate mutable data, ports, shared services and side effects. Risky or competing code needs isolation → [git](../environment/git.md).
3. **Match fidelity to the question:** real mechanism for feasibility, real content for layout, controllable moment for feel, representative whole artifact for integrated behavior.
   - Probe needs a bounded real mechanism and is authorized → [implementation](../areas/engineering/implementation.md) (return a prototype, not production work).
   - Cannot create or observe a faithful probe → [capability](capability.md).
4. **Match method to claim.** For cause and effect, change one variable and hold the rest constant. For creative comparisons, keep subject and intent fixed while letting expression vary — never pretend aesthetic judgment is a controlled numeric proof.
5. **Observe honestly.** Include a negative or contrasting case. For spatial or generated outputs, test several fixed seeds and whole views, never one favorable example. Keep observation apart from inference, artifact quality apart from speed, and automated runs apart from human enjoyment.

## Candidate comparison

Fix one shared contract and criteria first, independent of any candidate. Build genuinely different candidates from the same grounding in isolated outputs — two slight variants of the same idea teach nothing. Compare actual outputs against the same criteria. Keep the strongest coherent base and graft only compatible improvements; never blend incompatible designs. The caller owns selection. If the result stays ambiguous, name the remaining question instead of defaulting to the first candidate. An experiment never picks a user-owned choice.

## Example

- **Wrong:** build only your preferred onboarding layout, describe an alternative in prose, and call the choice validated.
- **Right:** build two genuinely different layouts using real copy under the same brief in isolated previews, note what each sacrifices, and hand both to the user to choose.

## Done when

You return actual artifact references (never descriptions of unbuilt candidates), method, conditions, limits, and what is and is not settled. When the user picks a probe, or other work is about to build on it, it stops being disposable: tell the caller which parts are faked or unchecked, so the ones that work needs get a rule and are made real first. Do not promote experiment scaffolding to production; clean up only your own disposable material once the evidence is safe.

- Comparable measured speed or cost matters → [benchmark](../techniques/benchmark.md).
- Comparator, criteria or metric validity is uncertain → [evaluation validity](../techniques/evaluation-validity.md).
- Evidence that later decisions will depend on → record observations, references, conditions and limits in `Actual artifacts / tests / evidence / Git`.
