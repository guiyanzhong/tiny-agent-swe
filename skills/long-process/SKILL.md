---
name: long-process
description: Start and talk to a long-running process (server, watcher, worker) without blocking the shell call — detach it, redirect its log, poll it, stop it when done. Use when a command is expected to keep running.
---

# Long-running processes — detach, log, poll, stop

A command that never returns blocks the shell call until the timeout, and then the whole process
tree is killed.

1. Start it detached with output on a file — never attached to the terminal:
       setsid nohup <cmd> > /tmp/<name>.log 2>&1 &
   (on macOS there is no `setsid`: `nohup <cmd> > /tmp/<name>.log 2>&1 &`)
   A bare `&` without the redirect keeps the output pipe open and the call still hangs.
2. Confirm it is up — do not assume: `sleep 1; tail -n 20 /tmp/<name>.log`,
   `curl -s http://127.0.0.1:<port>/... | head -c 200`.
3. Talk to it with ordinary commands. Each bash call is a fresh shell, so pass the URL/port
   explicitly every time.
4. When done, stop it and prove it stopped:
       pkill -f "<cmd>"      # or `kill` the pid you wrote to a pid file on start
       pgrep -f "<cmd>"      # must print nothing
5. Never leave it running.
