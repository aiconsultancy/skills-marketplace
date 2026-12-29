---
name: thermo-nuclear-test-suite-optimisation
disable-model-invocation: true
description: Use when asked to speed up an existing test suite, reduce test compute or repeated setup, improve isolation and determinism across tests, or evaluate a Fin-style test rewrite. Excludes pruning redundant tests alone, diagnosing a single failure, tuning production performance and changing CI infrastructure alone.
---

# Thermonuclear test suite optimisation

<!-- toc -->
## Contents

- [Challenge the design of the whole suite](#challenge-the-design-of-the-whole-suite)
- [Establish the baseline](#establish-the-baseline)
- [Map behaviour before editing](#map-behaviour-before-editing)
- [Choose the cheapest test that can detect the fault](#choose-the-cheapest-test-that-can-detect-the-fault)
- [Prove the change](#prove-the-change)
- [Keep going after the first win](#keep-going-after-the-first-win)
<!-- tocstop -->

Set two targets on the same hardware with the same number of workers:

- Cut both elapsed time and total CPU time by **at least 50%** for the full suite.
- Make the most expensive test groups **10× faster**.

Preserve every behaviour the original suite checks. Aim to catch more faults.
If a speed target conflicts with fault detection, keep the stronger test.

## Challenge the design of the whole suite

- Assess every file in scope. Look for repeated work even in fast tests.
  A 20 ms fixture used 10,000 times takes 200 seconds across all workers.
  Remove repeated work in the fixture before editing individual tests.
- Identify which cases need each expensive dependency. If 500 browser tests
  check pricing rules, test every price directly through the pricing interface.
  Keep browser checks for each distinct interaction and integration risk.
- If the test design causes most of the delay, use the behaviour map to
  redesign entire test groups, fixtures and helpers. Replace them in small,
  reversible batches once the new tests catch the same faults at lower cost.
- Never skip cases, reduce stress loads, weaken assertions or hide retries
  to meet a target.

## Establish the baseline

1. Read the project rules, test commands, fixtures and CI configuration.
   Identify the runner, test levels, available diagnostics and skip conditions.
   For an audit, stop after reporting findings and proposed experiments.
2. Record the revision, command, environment, worker count and cache state.
   Run the suite. Record failures, skips, retries, elapsed time and, where
   available, CPU time, leaks and slow files. Exclude cached pass results.
3. Repeat noisy measurements. Report the median, range and sample size.
   Separate cold starts from warm runs. Measure elapsed time from start to
   finish. Sum CPU time across workers and their child processes. If CPU
   data is unavailable, report that gap. File durations include waits and
   can overlap, so their sum cannot establish either result.
4. Inventory the requested scope. Pick a pilot where repeated setup, waits,
   resource leaks or flaky retries cost the most. Identify which tests delay
   the last worker and which consume compute across many workers.

## Map behaviour before editing

For each distinct case, record:

`Given state | action | observable result or forbidden effect | required boundary | old test → replacement`

Include failure paths, past bugs, stress sizes, ordering and cleanup. Record
what must be real for each assertion to mean anything. Read the original
tests and relevant implementation before choosing a cheaper approach.
For a rewrite, design from this map in a separate checkout. Keep the original
suite runnable for comparison. Replace cases only when the map is complete.

## Choose the cheapest test that can detect the fault

- Exercise rules directly. Test wiring through the public interface. Keep
  real browser, database, process or transport checks where their behaviour
  matters. For UI tests, prefer what users see or can access.
- Reuse existing fixtures. Share immutable setup and give each test its own
  mutable state, files, ports and credentials. Release resources on failure
  too. Parallelise only independent cases.
- Keep fresh processes for startup, module reloads, exit codes, signals and
  standard input when those are under test. Guard blocking or unbounded work
  with an external deadline that can terminate and reap the child.
- Control application time. Wait until a timer is registered before advancing
  a virtual clock. Check the required delay and retry count. Fail the wait if
  the operation ends early. Keep realistic margins for real I/O.
- Replace sleeps with a signal that proves readiness. Subscribe before
  checking current state, bound the wait and remove listeners on every exit.
  A log line written before a handler is ready can introduce a race.
- Batch repeated setup only if every input still has a distinct, diagnostic
  assertion. Preserve boundary values and stress loads. Never convert an
  unexpected exception into an expected refusal or fabricate an exit code.

Example: a plugin must not run after its source changes. A cached import can
leave the marker absent even when the loader accepts the change. First prove
a trusted run creates the marker. Remove it, change the source, then run in
a fresh process. Assert both the refusal and the absence of the marker.

## Prove the change

1. Run both suites against the same unchanged product. Compare the behaviour
   map and explain changes in skips, cases and assertions. Equal counts or
   line coverage alone cannot establish equivalence.
2. Use the same mutation set on both versions. Without mutation tooling,
   plant a representative fault per changed behaviour group in a disposable
   copy, such as dropping a retry or returning the wrong page. Confirm the
   intended assertion fails in each suite. A build failure or unrelated
   timeout does not count. Restore each fault and verify a clean product diff.
   If a previously caught fault survives, repair or retain the original test.
3. Repeat sensitive cases alone, shuffled and under normal parallel load.
   Check for leaked state, workers and handles. For calendar logic, vary the
   timezone, leap day and clock transitions. Record any checks you cannot run.
4. Rerun the combined suite under baseline conditions. Review the final diff
   for weaker assertions and lost integration boundaries. Keep a change only
   for a measured saving or demonstrated isolation or reliability gain.
5. When a problem recurs, prefer one shared fixture, diagnostic or focused
   lint rule that points to the replacement. Verify it catches the original
   problem before applying it to more batches.

## Keep going after the first win

After each batch, measure the suite again. Apply proven changes wherever
the same problem occurs. Address the next largest cost even if the suite
already meets both targets.

Stop when you have assessed every file in scope and found no further
material savings. If you must stop earlier, identify the blocker.
For each missed target, report the gap, the largest remaining cost and
the experiment most likely to reduce it.

Report files assessed, changed, retained with reasons, and still unassessed.
Give comparable before/after timings, faults caught or missed, failures and
remaining risks. Distinguish local results, branch CI and the merged revision.
After an authorised merge, check CI on the actual target commit before
calling it green.

Adapted from John McDowell's [Fin experiment](https://fin.ai/blog/should-you-rewrite-your-whole-test-suite)
and the [Suco test changes](https://github.com/aiconsultancy/suco/compare/6018fdd...aa88ad9).
