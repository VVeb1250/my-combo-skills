# Benchmark: compare performance or cost fairly

**Use when:** making measured performance, cost or throughput claims, diagnosing regressions, pursuing a performance target, or deciding between alternatives on speed or cost.

## 1. Define the claim and inspect the harness

- Before measuring, write down the intended claim, metric and unit, population, workload, end-to-end relevance, decision threshold and expected noise.
- Inspect the actual measurement script: what it times, what it counts, what it ignores, and whether the operation and its output are actually consumed inside the measured interval.

## 2. Establish a fair comparison

- Give baseline and candidate a realistic workload, the same inputs and seeds, relevant versions, matching hardware/resources, proper isolation, and matched warm/cold/cache conditions.
- Tune each side appropriately for its intended production use.
- Check for competing machine or load-generator work; interleave runs or isolate conditions whenever environmental drift matters.
- Compare equivalent accepted outcomes, not merely fast returns:
  - Count errors, rejections and timeouts.
  - Verify result correctness and side effects.
  - Rule out skipped work, no-ops and accidental caches.
- Treat any invalid comparison as `inconclusive`.

## 3. Explain the number and separate signal from noise

- For material differences, identify the limiter with an **independent profiling run** — never conflate profiled timing with reported benchmark timing.
- Trace cost to its source and explain the magnitude (or absence) of improvement.
- Sanity-check physical/resource limits and the changed portion's share of total time.
- Measure the end-to-end path whenever a microbenchmark is used to justify user impact.
- Repeat enough runs to separate effect from noise: alternate candidates, report median, range and run count, and use stronger statistics when close decisions warrant them.
- A requested rough estimate may use one honest run if actual work and error/correctness checks hold, but it cannot settle a close adoption decision.

## 4. Run an authorized sustained improvement loop

When optimizing toward an authorized target:

- Establish a representative workload, a noise-aware stopping condition and a sensitivity-tested measurement harness; pin the baseline, correctness gates and comparison conditions.
- Derive each causal hypothesis from measured limiters, considering in order as applicable: removing unused work, avoiding repetition, reducing or deferring work, safe concurrency, then cheaper execution.
- For each hypothesis, measure one bounded change under comparable conditions, check regression gates, keep only supported improvements (or a justified equivalent simplification), and revert refuted owned changes before testing the next.
- Retain concise decision evidence for accepted and rejected attempts when needed to avoid rework.
- If the metric stalls, reconsider the mechanism or workload rather than stacking unmeasured tweaks; report unmet targets or inconclusive results without relaxing the gate.
- If the measurement itself must change, establish a new comparable baseline.
- Do not impose a mandated iteration count, a new logging framework or worker fan-out.

## Done when

- Report the verdict — `faster`, `slower`, `no measurable difference` or `inconclusive` — with units, conditions, variation (median, range, run count), limiter, failure counts and scope.
- Disclose any quality or cost trade-off; never choose a winner unsupported by matched evidence.
- Preserve reproducible evidence and limits via claim-scoped evidence; for reusable runners, use the existing capability/tool owner.
- Return the finding to the decision owner.

## Open next at the point of need

- Comparator, metric or noise validity unclear → [evaluation validity](evaluation-validity.md): ground the evaluation design before making the claim.
- Reusable measurement runner needs actual validation or discoverability → [capability](../shared/capability.md): expose verified invocation, workload and limitations at the existing owner.
