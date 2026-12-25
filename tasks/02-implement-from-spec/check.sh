#!/bin/sh
# pass = the agent's own tests pass AND the hidden tests pass
set -e
here="$(cd "$(dirname "$0")" && pwd)"
python3 -m pytest -q
mkdir -p .check
cp "$here/hidden/test_hidden_duration.py" .check/
python3 -m pytest -q .check/test_hidden_duration.py
