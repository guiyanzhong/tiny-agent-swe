---
name: verification
description: Define done before a task is called finished — run the project's tests and linter and fix until they pass. Use before reporting any code change as complete.
---

# Verification — define "done" as a passing check

A change is not done when the code looks right; it is done when the check passes.

1. Find the project's check command, in this order:
   - `AGENTS.md` — it names the test command when there is one.
   - the project's own runner: `make test`, `npm test`, `pnpm test`, `pytest -q`,
     `cargo test`, `go test ./...`.
   - the test file closest to what you changed.
2. Run it and read the output, not just the exit code.
3. While it fails: fix the cause, rerun. A fix that is not followed by a rerun is not a fix.
4. Never edit a test to make it pass. If the test itself is wrong, state why in one line first.
5. If there is no test for what you changed, say so; write one if the change has behaviour.
6. Before reporting done: print the exact command you ran and its final result line.
