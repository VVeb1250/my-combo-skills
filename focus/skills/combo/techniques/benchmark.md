# Benchmark: compare speed or cost fairly

**You are here because** someone wants to say "faster" or "cheaper", or a number has to improve.
**Bring back** faster, slower, no real difference or cannot tell, with the conditions and the spread.

## 1. Before measuring

Write down what you want to claim, the unit, the workload, how big a difference would matter, and how much noise you expect. Read the measuring script: what does it time, what does it skip, and is the result actually used?

## 2. Make it fair

Both sides get the same inputs, seeds, versions, hardware and warm or cold start. Tune both the way they would really be run. Alternate them, so that drift hits both, and check that nothing else is loading the machine.

Check that both did the same work. The classic false win is the version that failed early, skipped work or answered from a cache. Count errors and timeouts and check the results.

## 3. Explain the number

Find what limits the speed with a separate profiling run. Does the size of the gain make sense? If a step takes 5% of the time, speeding it up cannot make the whole twice as fast. If you measured a small part, check the whole path too.

Repeat until the difference stands clear of the noise. Report the median, the range and the number of runs. One honest run is enough for a rough estimate, but not for a close decision.

## 4. Improving step by step

When the goal is to reach a number:

1. Fix the workload, the correctness checks and the stopping point. Make sure that the measurement notices a real change.
2. Find the current limit and form one idea about it. Remove work first, then avoid repeating it, do less of it or do it later, run it in parallel safely, and only then make it cheaper.
3. Change one thing, then measure and check correctness.
4. Keep it if it helped. Undo it if it did not, before trying the next one. Note what failed, so nobody tries it again.

If progress stops, question the idea or the workload instead of stacking up small tweaks. If the measurement has to change, take a new baseline. If you miss the target, say so; do not move it.

Report the trade-offs, such as quality, memory or cost. The choice goes back to whoever has to make it.

## Open next if

- You are not sure that the comparison measures the right thing: [evaluation validity](evaluation-validity.md). Return with the flaw fixed.
- The measuring tool will be used again: [capability](../shared/capability.md). Return with it checked and recorded.
