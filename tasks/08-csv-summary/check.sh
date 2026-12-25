#!/bin/sh
# pass = summary.json matches the aggregate computed from the CSV itself
[ -f summary.json ] || { echo "summary.json is missing"; exit 1; }
python3 - <<'PYEOF'
import csv
import json

with open("data/orders.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

by_region = {}
for row in rows:
    by_region[row["region"]] = by_region.get(row["region"], 0) + int(row["amount"])

expected = {
    "rows": len(rows),
    "total": sum(by_region.values()),
    "by_region": dict(sorted(by_region.items())),
}

with open("summary.json", encoding="utf-8") as f:
    got = json.load(f)

assert got == expected, f"got {got!r}, expected {expected!r}"
PYEOF
