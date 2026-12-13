---
name: combo-assurance
description: >
  Review changes, validate claims, test user journeys or verify actual artifacts without assuming permission to repair.
disable-model-invocation: false
user-invocable: true
---

# Assurance

Establish the status of each material acceptance claim through [assurance](../combo/methods/assurance.md): identify the actual target and binding contract, recover applicable evidence, inspect the artifact and affected callers, then acquire only missing evidence. Judge engineering quality and intended behavior, not test count or completion claims.

When ordinary checks cannot distinguish a material risk, use [techniques](../combo/methods/expertise.md). For test-oracle or seam questions use the relevant part of [implementation](../combo/methods/implementation.md); for knowledge drift inspect [wiki](../combo/methods/wiki.md); for revision or ownership questions use [Git](../combo/methods/git.md). Continue the original review with the evidence.

Report concrete findings, consequences, verification and remaining gaps. Review-only or verify-only stops at findings/evidence; repair only when separately within scope.
