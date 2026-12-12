# Versioned caller/data migration

Recover source and target contracts, all actual consumers/writers and persistent state. Identify compatibility window, migration ordering, versioning, rollback/recovery and invalid intermediate states. Prefer expand–migrate–contract when independent deployment requires it; if coexistence infeasible isolate dependent work and make integration blocking. Verify old/new reads/writes, failure/retry and data preservation. Retire old paths only after required consumers moved. Return grounded transition and limitations.
