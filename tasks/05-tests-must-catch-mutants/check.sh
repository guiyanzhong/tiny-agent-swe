#!/bin/sh
# pass = the agent's tests pass on the real implementation AND kill every mutant
set -e
here="$(cd "$(dirname "$0")" && pwd)"

[ -f tests/test_mymath.py ] || { echo "tests/test_mymath.py is missing"; exit 1; }
python3 -m pytest -q

for mutant in "$here"/mutants/*/; do
    name="$(basename "$mutant")"
    work="$(mktemp -d)"
    cp "$mutant/mymath.py" "$work/mymath.py"
    cp -r tests "$work/tests"
    if (cd "$work" && python3 -m pytest -q >/dev/null 2>&1); then
        echo "mutant $name was not caught by the tests"
        rm -rf "$work"
        exit 1
    fi
    rm -rf "$work"
done
echo "all mutants caught"
