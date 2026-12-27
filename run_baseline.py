#!/usr/bin/env python3
"""Run the baseline task set against a one-shot agent command.

Each task directory under `tasks/` holds three things:

    TASK.md      the prompt handed to the agent
    fixture/     the starting repository (copied to a throwaway directory)
    check.sh     the machine-checkable verdict; exit 0 = pass

The runner copies `fixture/` into a temp dir, runs the agent there in one-shot
mode, then runs `check.sh` in that same dir. Nothing is shared between tasks and
nothing is kept unless --keep is given.

Examples:

    python3 run_baseline.py
    python3 run_baseline.py --task 05-tests-must-catch-mutants
    python3 run_baseline.py --agent "python3 ../tiny-agent/agent.py -p" --timeout 900
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TASKS_DIR = ROOT / "tasks"


def find_tasks(selection: list[str]) -> list[Path]:
    """All task dirs, or the ones matching the given names / unambiguous prefixes."""
    every = sorted(p for p in TASKS_DIR.iterdir() if p.is_dir() and (p / "TASK.md").is_file())
    if not selection:
        return every
    chosen: list[Path] = []
    for name in selection:
        hits = [p for p in every if p.name == name or p.name.startswith(name)]
        if not hits:
            raise SystemExit(f"no such task: {name}")
        for hit in hits:
            if hit not in chosen:
                chosen.append(hit)
    return chosen


def run_with_timeout(argv: list[str], cwd: Path, timeout: float, env: dict | None = None) -> tuple[int | None, str, str, bool]:
    """Run a command in its own process group. Returns (returncode, stdout, stderr, timed_out).

    The whole process group is killed on timeout, so a stuck command cannot strand
    children (a background server is exactly the failure this baseline measures).
    """
    proc = subprocess.Popen(
        argv, cwd=str(cwd), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        start_new_session=True, text=True,
        env={**os.environ, **env} if env else None,
    )
    try:
        out, err = proc.communicate(timeout=timeout)
        return proc.returncode, out, err, False
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
        try:
            out, err = proc.communicate(timeout=30)
        except subprocess.TimeoutExpired:
            proc.kill()
            out, err = "", ""
        return None, out, err, True


def usage_from_stderr(stderr: str) -> dict:
    """Read the session ledger path tiny-agent prints to stderr and sum its usage lines.

    `-p` prints `session log: <path>` on stderr; the ledger is JSONL with `run_usage`
    events. Anything missing (no line, unreadable file, no events) yields an empty dict.
    """
    m = re.search(r"^session log: (.+)$", stderr, re.MULTILINE)
    if not m:
        return {}
    path = Path(m.group(1).strip())
    if not path.is_file():
        return {}
    rounds = prompt = completion = 0
    try:
        with path.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if ev.get("type") == "run_usage":
                    rounds += 1
                    prompt += int(ev.get("prompt") or 0)
                    completion += int(ev.get("completion") or 0)
    except OSError:
        return {}
    return {"rounds": rounds, "prompt_tokens": prompt, "completion_tokens": completion}


def run_task(task: Path, agent_cmd: str, timeout: float, check_timeout: float, keep: bool) -> dict:
    prompt = (task / "TASK.md").read_text(encoding="utf-8")
    work = Path(tempfile.mkdtemp(prefix=f"ta-baseline-{task.name}-"))
    shutil.copytree(task / "fixture", work, dirs_exist_ok=True)

    started = time.time()
    # benchmark runs must not see (or write) the user-level ~/.tiny-agent at all:
    # memory off + an isolated TINY_AGENT_HOME keeps the session ledger out of
    # the real session list (/resume, web picker) and the global MEMORY.md untouched.
    agent_home = Path(tempfile.mkdtemp(prefix=f"ta-agent-home-{task.name}-"))
    agent_rc, _out, agent_err, timed_out = run_with_timeout(
        shlex.split(agent_cmd) + [prompt], work, timeout,
        env={"TINY_AGENT_MEMORY": "0", "TINY_AGENT_HOME": str(agent_home)})
    agent_seconds = round(time.time() - started, 1)

    check_rc, check_out, check_err, check_timeout_hit = run_with_timeout(
        ["bash", str(task / "check.sh")], work, check_timeout
    )
    passed = check_rc == 0 and not check_timeout_hit

    result = {
        "task": task.name,
        "passed": passed,
        "agent_exit": agent_rc,
        "agent_timed_out": timed_out,
        "agent_seconds": agent_seconds,
        "check_exit": check_rc,
        "usage": usage_from_stderr(agent_err),
        "check_output": (check_out + check_err).strip()[-500:],
    }
    if keep:
        result["workdir"] = str(work)
        result["agent_home"] = str(agent_home)
    else:
        shutil.rmtree(work, ignore_errors=True)
        shutil.rmtree(agent_home, ignore_errors=True)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the tiny-agent baseline task set.")
    parser.add_argument("--task", action="append", default=[], help="task name or prefix (repeatable)")
    parser.add_argument("--agent", default="tiny-agent -p", help="one-shot agent command (prompt is appended)")
    parser.add_argument("--timeout", type=float, default=600.0, help="per-task agent timeout in seconds")
    parser.add_argument("--check-timeout", type=float, default=120.0, help="per-task check timeout in seconds")
    parser.add_argument("--keep", action="store_true", help="keep the temp work dirs for inspection")
    parser.add_argument("--json", dest="json_path", help="write the per-task results as JSON")
    args = parser.parse_args()

    for tool in ("python3", "pytest"):
        if shutil.which(tool) is None:
            print(f"missing required tool: {tool}", file=sys.stderr)
            return 2
    agent_bin = shlex.split(args.agent)[0]
    if shutil.which(agent_bin) is None:
        print(f"agent command not found: {agent_bin} (use --agent)", file=sys.stderr)
        return 2

    tasks = find_tasks(args.task)
    results = []
    for task in tasks:
        print(f"... {task.name}", flush=True)
        res = run_task(task, args.agent, args.timeout, args.check_timeout, args.keep)
        results.append(res)
        mark = "PASS" if res["passed"] else "FAIL"
        extra = " (timeout)" if res["agent_timed_out"] else ""
        print(f"    {mark}  {res['agent_seconds']}s  exit={res['agent_exit']}{extra}", flush=True)

    print()
    print(f"{'task':36} {'result':6} {'secs':>7}  usage")
    for res in results:
        u = res["usage"]
        usage = f"{u['rounds']} rounds, {u['prompt_tokens']} in, {u['completion_tokens']} out" if u else "-"
        print(f"{res['task']:36} {'PASS' if res['passed'] else 'FAIL':6} {res['agent_seconds']:>7}  {usage}")

    passed = sum(1 for r in results if r["passed"])
    print(f"\n{passed}/{len(results)} passed")

    if args.json_path:
        Path(args.json_path).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"results written to {args.json_path}")

    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
