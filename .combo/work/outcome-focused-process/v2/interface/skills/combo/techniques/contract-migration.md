# Contract migration: evolve schemas and interfaces safely

**Use when:** independently deployed callers or persisted data must survive an interface or schema change.

## 1. Ground callers, schema and boundaries

- Inspect the authoritative schema or interface, actual callers, deployment order, data size, lock behavior and rollback compatibility.
- Avoid creating a second contract artifact if a shared type already suffices.
- Never edit migrations that have already been applied to shared environments.

## 2. Sequence for mixed-version compatibility

- Use a phased transition such as `expand -> migrate/backfill -> switch readers/writers -> contract`.
- Confirm each phase tolerates old/new version combinations before advancing or removing the old contract.
- Preserve valid compatibility until actual consumers are confirmed migrated.

## 3. Prove backfill safety

- Prove bounded work, restartability/idempotence and completeness.
- Explicitly check partial failures and concurrent writes arriving during the backfill.

## 4. Test locks and runtime on representative data

- Measure lock duration, transaction size and representative runtime on authorized isolated data — not a tiny empty schema.
- Verify the installed engine's actual DDL and transaction semantics rather than assuming online operations are lock-free.

## 5. Plan recovery and respect rollout authority

- Recognize that recovery may require a forward migration or retained data, not merely reverting code.
- Perform no production rollout or irreversible data changes without applicable authorization.

## Done when

- The safe phase order, mixed-version compatibility checks, backfill guarantees, measured lock/runtime profile on representative isolated data, and recovery plan are established and returned to the caller.
- Accepted constraints and the transition plan are recorded in the existing wiki owner.
