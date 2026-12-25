#!/bin/sh
set -e
python3 -m pytest -q
grep -q "^def slugify" textfmt.py
! grep -q "def slugify" utils.py
python3 -c "from textfmt import slugify; assert slugify('A B') == 'a-b'"
