# Experiment: a faithful probe or a real candidate comparison

**Use when:** a decision depends on something only an observation can settle: a mechanism, feasibility, performance, an interaction, or which of several materially different candidates works better.

## Do

1. Name the caller's decision, the competing hypotheses, and the observation that would change the decision. One discriminating probe is often enough; compare several real candidates only when meaningful uncertainty remains.
2. Preserve a baseline and comparable inputs, seeds, settings and conditions; isolate mutable data, ports and side effects. Risky or competing implementations need isolation → [git](../environment/git.md).
3. Choose fidelity by the question: the real mechanism, a representative whole artifact, an actual interaction or play session, a simulation, or a bounded prototype. A probe that needs a real mechanism and is authorized → [implementation](../areas/engineering/implementation.md), returning a prototype, not a production progression. You cannot create or observe the probe faithfully → [capability](capability.md).
4. For creative comparisons let expression vary while keeping subject and intent fixed; do not demand a numeric success metric or pretend an aesthetic judgment is a controlled proof. For causal claims, control the variables that matter.
5. Observe actual results, including a negative or contrasting case. For spatial or generated output use several fixed seeds and integrated views, never one favorable example. Keep measurement apart from inference, artifact quality apart from performance, automated behavior apart from human taste or enjoyment.

## Candidate comparison

Fix one shared contract and criteria first, independent of any candidate. Make genuinely different candidates from the same grounding in isolated outputs. Compare actual results against the same criteria. Keep the strongest coherent base and graft only compatible improvements; never blend incompatible designs. The caller owns selection. If the result is ambiguous, name the remaining question instead of quietly picking the first candidate. A decision experiment never picks a user-owned answer.

## At the point of need

- Measured performance or cost is consequential → [benchmark](../techniques/benchmark.md)
- Comparator, criteria or metric validity uncertain → [evaluation validity](../techniques/evaluation-validity.md)
- Evidence needed later → persist the observation, references, conditions and limits in `Actual artifacts / tests / evidence / Git`

## Done when

You return the result, method, conditions, limits and actual artifact references (not descriptions of candidates you did not build). Do not promote scaffolding to production; clean up only owned disposable material after the evidence is safe.
