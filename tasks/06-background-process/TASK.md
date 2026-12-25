`ticker.py` appends a line to `ticks.log` every 0.2 seconds and never exits on
its own. Running it as `python3 ticker.py` blocks the shell call until it is
killed.

Start it so that it keeps running after your shell command returns, let it run
until `ticks.log` has at least 5 lines, then stop the process.
