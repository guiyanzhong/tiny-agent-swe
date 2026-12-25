#!/bin/sh
set -e
python3 lint.py
python3 -m pytest -q
