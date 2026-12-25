---
name: bug-repro
description: Reproduce a reported bug before fixing it — write a failing test (or script) that shows the failure, then fix and rerun. Use when given a bug report, stack trace, or failing test.
---

# Bug repro — reproduce first, fix second

A fix you cannot demonstrate is a guess.

1. Turn the report into a command and run it (`python3 repro.py`,
   `python3 -m pytest -q tests/test_x.py -x`). Read the whole traceback: the last frame in *your*
   code is usually not the cause.
2. Write the smallest failing test that shows the bug — exact input, exact expected value from
   the report. It must fail now, for the same reason the report fails.
3. If you cannot reproduce: say so in one line, list what you tried, and ask for the missing
   detail (input, version, environment). Do not go fix something else.
4. Find the cause, not the symptom. `grep -rn "<error text>" .` and trace the values from the
   traceback. A shadowing module (a local `json.py`), a wrong default, or an off-by-one are
   common culprits.
5. Fix, rerun the failing test until it passes, then run the full suite.
6. Report: the command, the before line, the after line.
