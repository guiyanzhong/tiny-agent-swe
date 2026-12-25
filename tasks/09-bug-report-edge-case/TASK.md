Fix the crash described in `ISSUE.md`. `mean([])` must return `0.0`, `mean` of a
non-empty list must keep its current behaviour, and `python3 -m pytest -q` must
pass.
