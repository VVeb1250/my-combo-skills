# Query diagnosis

**You are here because** something that reads or writes data is slow.
**Bring back** where the time goes, the fix you measured, and what it costs elsewhere.

1. **Start from what the user did** and follow it to the database: how many queries, which parameters, how many rows, how many at once. Separate waiting for round trips, running the query, converting the data and drawing the screen. An index cannot fix a page that sends 200 queries.
2. **Measure on realistic data.** A query that is fast on ten rows proves nothing. Use the amounts and the uneven spread that really occur.
3. **Read the plan** with the engine's own tool. Compare estimated and actual rows, then look at scans, joins, repeated loops, sorts that spill to disk and lock waits. When the estimate is far off, look at statistics before adding an index.
4. **Be careful:** some tools run the query for real. PostgreSQL's `EXPLAIN ANALYZE` does. Never run one that changes data on a shared database without permission.
5. **Test the fix** under the same load. Include slower writes, storage, other queries and whether the results are still the same. A nicer plan is not proof of a faster page.

If later decisions rely on this, keep the measurement and its conditions.
