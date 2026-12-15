# Evaluation validity: ensure the test can tell candidates apart

**Use when:** comparing agents, models, algorithms or noisy outputs, or when a metric, benchmark or comparison may be misleading.

## 1. Define the decision and control confounders

- Name the decision to be made, the independent acceptance oracle, the population/inputs and major confounders.
- Use a common baseline, comparable versions, settings and budgets, representative positive and negative cases, and repeated runs when variance matters.
- Isolate mutable state between runs; remember that Git worktrees isolate files, not necessarily databases or running runtime services.
- Alternate run order when environment drift could favor one arm.

## 2. Validate the judge and prevent leakage

- Separate judge validity from candidate quality: demonstrate that the check accepts a known valid result and rejects a plausible invalid one.
- Never give the subject hidden answers or tune the oracle to fit the winning implementation.
- For data-driven models, check split integrity, duplicated samples, and leakage from features or preprocessing.
- Compare quality across the relevant distribution and disclose failed or incomplete runs; never collapse distinct acceptance dimensions into a flattering average.

## 3. Keep agent and prompt comparisons unbiased

For consequential agent or prompt comparisons:

- **Preregister before collecting results:** fix the arms, task inputs, independent checks, exclusions and decision rule up front.
- **Keep tasks realistic and uncontaminated:** make task environments and prompts resemble ordinary work; withhold hidden checks, treatment labels, competing outputs and hints about desired tool or skill usage.
- **Audit real traces:** inspect actual traces where authorized for treatment exposure and contamination; distinguish assigned-arm outcomes from adherent-run analysis, and retain failures and dropouts.
- **Guard subjective grading:** anonymize arm identity, apply the same criteria, counterbalance presentation order when order could bias judgments, check whether answer length substitutes for quality, and inspect decisive disagreements.
- **Escalate judgment only when needed:** use deterministic checks first; add blinded judgment, ablations or repeats only when needed to resolve a material uncertainty.
- **Respect harness boundaries:** never access unrelated sessions and never claim blinding that the harness cannot actually provide.

## Done when

- Use existing native runners and measurements wherever available.
- Preserve revision, inputs, settings and decisive artifacts for reproducibility, and explicitly record limits.
- Treat a small pilot as evidence about its tested conditions only — never as proof of general superiority.
- Return the validated evaluation design or findings and their limits to the caller.
