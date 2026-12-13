---
name: combo-maintain
description: >
  Explicitly inspect, install, update, repair or roll back Combo using its existing installer.
disable-model-invocation: true
user-invocable: true
---

# Maintain

Use [maintenance](../combo/methods/maintenance.md). Discover the actual installed version, host and repository before any mutation. Use the established transactional installer and verify/rollback facilities, not manual destructive copies. Establish the actual requested installed or recovered state with verification, or report the blocker. This candidate must not be installed live until its migration and host discovery tests pass.
