# tiny-agent-examples

**A reference implementation of tiny-agent's upper layer. It is a reference, not a product —
fork it, copy from it, don't depend on it.**

tiny-agent keeps its core small on purpose: it ships no domain tooling and no skills. Everything
that is *not* the agent loop lives outside the core, reached through three stable contracts:

| Contract | What it gives you |
|---|---|
| `~/.agents/skills/<name>/SKILL.md` | skills — on-demand instructions, loaded by `load_skill` |
| `bash` | the universal tool interface — anything that is a CLI is a capability |
| `tiny-agent -p` | one-shot mode: stdout is the answer, the exit code is the signal, so scripts can orchestrate it |

This repository shows what that upper layer looks like in practice, starting with the part that
matters most: a way to measure whether the agent is actually getting better.

## Layout

```
tasks/           the baseline task set: ten small tasks with machine-checkable verdicts
run_baseline.py  runs the baselines: copy fixture -> tiny-agent -p -> check.sh
```

Planned, not here yet: `skills/` (reusable procedures), `bin/` (CLI tools paired with skills),
`workflows/` (orchestration as code).

## Running the baseline

Requires `python3`, `pytest`, and a `tiny-agent` on `PATH`.

```sh
python3 run_baseline.py                      # all tasks, agent = `tiny-agent -p`
python3 run_baseline.py --task 01-fix-failing-test
python3 run_baseline.py --agent "python3 /path/to/tiny-agent/agent.py -p"
```

Each task is copied to a throwaway directory, the agent gets one shot at it, then `check.sh`
decides pass or fail. Nothing is shared between tasks.

## Adding a task

A task is a directory under `tasks/` with three things:

```
TASK.md      the prompt the agent receives, verbatim
fixture/     the starting repository (small, offline, deterministic)
check.sh     the verdict: exit 0 means pass, anything else means fail
```

Rules that make a baseline worth something:

- **The verdict is machine-checkable** — a test run, a file comparison, an exit code. Never a
  judgement call, never an LLM scoring its own work.
- **Offline and deterministic** — no network, no clock, no randomness; same fixture, same verdict.
- **The check must be able to fail** — run it against the untouched fixture first: it has to
  fail, otherwise it is not measuring anything.
- **Reading the task is enough** — the definition of done is stated in `TASK.md`.

## License

Apache-2.0, same as tiny-agent. Copy anything you find useful.
