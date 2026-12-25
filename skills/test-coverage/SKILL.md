---
name: test-coverage
description: Write tests strong enough to catch a broken implementation — edge cases, boundaries, failure modes, not just the happy path. Use when behaviour changes and has no test.
---

# Test coverage — tests that would fail if the code were wrong

A test that passes on both the right and the wrong implementation is decoration.

1. List the behaviours, not the lines: for each function you touched, write one line
   "given X, returns Y" (and "given bad input Z, raises E").
2. For each line ask: what would break this? Add an assertion for it:
   - boundary values: empty, one item, max, zero, negative, equal endpoints;
   - failure paths: raises the documented error;
   - ordering, duplicates, unicode, None.
3. Keep tests independent: no shared mutable state, no reliance on dict order or the clock.
4. Assert on behaviour (return value, raised error, side effect), not on implementation details
   (private helpers, log lines).
5. Mutation check by hand: flip one comparison or delete one branch — does some test fail?
   If not, add the test that would.
6. Run the suite (`python3 -m pytest -q`, `npm test`, ...); finish only when it is green.

Keep the tests in the project's existing test directory and naming style.
