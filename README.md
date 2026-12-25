# tiny-agent-swe

**A coding pack for tiny-agent — the working habits of a senior engineer, written down so the agent
follows them every time.**

A pack is just files: `skills/` (procedures the agent loads on demand), `bin/` (the CLIs those
skills call), and `tasks/` — this pack's own benchmark, which is also the definition of "done".

The repository also doubles as a worked example of tiny-agent's upper layer: nothing in it imports
tiny-agent or patches its core. It reaches the agent through three contracts the core already has:

| Contract | What it gives you |
|---|---|
| `~/.agents/skills/<name>/SKILL.md` or `<project>/.tiny-agent/skills/<name>/SKILL.md` | skills — loaded by `load_skill` when relevant |
| `bash` | the universal tool interface — anything that is a CLI is a capability |
| `tiny-agent -p` | one-shot mode: stdout is the answer, the exit code is the signal, so scripts can drive it |

## What's here now

```
skills/           the pack proper: SKILL.md procedures the agent loads on demand
tasks/            the benchmark: ten small tasks with machine-checkable verdicts
run_baseline.py   runs it: copy fixture -> tiny-agent -p -> check.sh
install.sh        links skills/ into ~/.agents/skills (or <project>/.tiny-agent/skills)
```

Skills so far: `verification`. Planned: `code-quality-review`, `correctness-review`,
`test-coverage`, `migration`, `bug-repro`, `long-process`; and `bin/` — the CLIs those skills call.

Install the skills:

```sh
./install.sh              # every project: ~/.agents/skills/
./install.sh ~/some-repo  # one project:  ~/some-repo/.tiny-agent/skills/
```

## Running the benchmark

Requires `python3`, `pytest`, and a `tiny-agent` on `PATH`.

```sh
python3 run_baseline.py                      # all tasks, agent = `tiny-agent -p`
python3 run_baseline.py --task 01-fix-failing-test
python3 run_baseline.py --agent "python3 /path/to/tiny-agent/agent.py -p"
```

To measure a **local** model instead of the configured endpoint, override the environment for the
run (env vars beat `~/.config/tiny-agent/.env`):

```sh
TINY_AGENT_BASE_URL=http://localhost:8080/v1 TINY_AGENT_MODEL=local TINY_AGENT_CTX=49152 \
  python3 run_baseline.py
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
