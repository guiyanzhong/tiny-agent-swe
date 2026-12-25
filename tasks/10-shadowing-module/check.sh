#!/bin/sh
set -e
python3 -m pytest -q
python3 -c "import json; assert json.dumps({'a': 1}) == '{\"a\": 1}'"
