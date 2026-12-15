# Query diagnosis: isolate database and data-access bottlenecks

**Use when:** a slow operation may come from database round trips, query execution or data distribution.

## 1. Trace the slow operation end-to-end

- Follow the slow user operation through actual callers to query count, parameters, data distribution, concurrency and returned rows.
- Separate round trips, query execution, serialization and rendering before changing indexes or adding caching.

## 2. Compare plans and latency on representative data

- Measure plans and latency on representative data volumes, skew and parameters.
- Inspect estimated vs actual cardinality, scans and joins, repeated loops, sorts/spills and I/O or lock waits when available.
- Treat large cardinality estimation errors as a different probe from a missing index.
- Use engine-specific plan tooling and verify whether it executes the query (for example, PostgreSQL `EXPLAIN ANALYZE` executes it).
- Never run a mutating probe against shared data without authority and isolation.

## 3. Validate the fix under the same workload

- Evaluate the candidate change under the same workload, checking write and storage cost, changed result semantics and affected queries.
- Never infer real-world improvement from plan shape alone.

## Done when

- Return the measured bottleneck, causal evidence, verified fix behavior and trade-offs (write/storage cost, semantics, other queries) to the caller.
- Preserve the actual reproducible bottleneck and measurement limits whenever future decisions depend on them.
