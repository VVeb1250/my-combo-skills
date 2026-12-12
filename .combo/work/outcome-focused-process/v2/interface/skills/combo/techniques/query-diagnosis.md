# Slow data access, row count, query-plan change

Identify actual query, parameters, data shape/cardinality, schema/indexes, execution plan and runtime conditions. Compare intended semantics, row counts and actual path; distinguish bad estimates, scans, joins, N+1, sorting, locking and network overhead where relevant. Measure representative inputs under comparable conditions; preserve correctness, security and write costs. Return supported cause and appropriate probe/change; avoid index changes based on intuition alone.
