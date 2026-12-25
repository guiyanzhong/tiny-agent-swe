#!/bin/sh
set -e
python3 -m pytest -q
python3 -c "from stats import mean; assert mean([]) == 0.0; assert mean([2, 4]) == 3"
