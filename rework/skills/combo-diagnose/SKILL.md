---
name: combo-diagnose
description: >
  Find causes of observed failures, regressions, slowness or wrong behavior, including failures discovered mid-implementation.
disable-model-invocation: false
user-invocable: true
---

# Diagnose

Establish the supported cause and limits through [diagnosis](../combo/methods/diagnosis.md): reproduce or observe the symptom, discriminate plausible causes and trace the first violated invariant. A plausible explanation or a disappearing symptom alone does not establish cause. Test a supported architectural contradiction immediately rather than accumulate patches.

When a historical regression can be isolated, use [Git techniques](../combo/methods/git.md). For hidden resource, concurrency, data or platform risk, use [techniques](../combo/methods/expertise.md); for an unresolved empirical hypothesis use [experiment](../combo/methods/experiment.md). Continue the diagnosis with what you learned.

Correct false project understanding as established within authority. For diagnosis-only, stop at the causal finding. For an authorized repair, choose the justified intervention through [design](../combo/methods/design.md) when needed, verify the original symptom, and return to the work that was interrupted.
