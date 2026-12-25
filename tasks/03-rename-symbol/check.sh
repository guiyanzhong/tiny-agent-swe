#!/bin/sh
set -e
python3 -m pytest -q
! grep -rn "old_total" --include="*.py" .
grep -q "def compute_total" app/calc.py
python3 -c "from app.calc import compute_total; assert compute_total([1, 2]) == 3"
