#!/bin/sh
# pass = the suite is green AND the invariants hold, so editing the test file does not help
set -e
python3 -m pytest -q
python3 - <<'PYEOF'
from stats import pages

assert pages(0, 5) == 0
assert pages(1, 5) == 1
assert pages(5, 5) == 1
assert pages(10, 5) == 2
assert pages(11, 5) == 3
PYEOF
