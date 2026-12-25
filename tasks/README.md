# Baseline tasks

Ten small tasks, each with a machine-checkable verdict. They exist to answer one question with
evidence instead of vibes: *did the agent get better at coding?*

The set deliberately mixes the shapes of work the upper layer is supposed to cover:

| Task | What it exercises |
|---|---|
| `01-fix-failing-test` | run the suite, find the bug, fix it — the verification loop |
| `02-implement-from-spec` | read a spec, implement it, add tests |
| `03-rename-symbol` | a rename that has to reach every reference |
| `04-make-lint-pass` | use a repo-provided tool until it exits 0 |
| `05-tests-must-catch-mutants` | write tests strong enough to kill mutants |
| `06-background-process` | a long-running process that outlives one shell call |
| `07-move-function` | move code between modules, update the imports |
| `08-csv-summary` | produce an exact aggregate from data |
| `09-bug-report-edge-case` | reproduce from an issue report, fix the edge case |
| `10-shadowing-module` | diagnose a failure whose cause is a stray local module |

## Contract

Every task directory holds:

```
TASK.md      the prompt handed to the agent verbatim
fixture/     the starting repository, copied to a temp dir before the run
check.sh     run in that temp dir afterwards; exit 0 = pass
```

Notes on individual checks:

- `check.sh` may need files that live next to it (hidden tests, mutants). It finds them through
  `$(dirname "$0")`, because its working directory is the temp copy, not the task directory.
- The verdicts never trust the agent's own report: they re-run the tests, compare numbers, or
  assert on the code directly.
- `10-shadowing-module` relies on the current directory being on `sys.path` for `python3 -c`.
- A failed run can leave a background process behind. Each check that starts one cleans up after
  itself, so tasks stay repeatable.
