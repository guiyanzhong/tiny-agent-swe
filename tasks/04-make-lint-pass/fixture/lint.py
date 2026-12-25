#!/usr/bin/env python3
"""A tiny repo linter:  python3 lint.py

Rules, applied to the top-level *.py files except lint.py itself:

  1. the file must parse
  2. no trailing whitespace
  3. no print() calls (use logging instead)
"""
import ast
import pathlib
import sys

problems = []

for path in sorted(pathlib.Path(".").glob("*.py")):
    if path.name == "lint.py":
        continue
    text = path.read_text(encoding="utf-8")
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.rstrip() != line:
            problems.append(f"{path}:{lineno}: trailing whitespace")
    try:
        tree = ast.parse(text, filename=str(path))
    except SyntaxError as exc:
        problems.append(f"{path}: {exc}")
        continue
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "print"
        ):
            problems.append(f"{path}:{node.lineno}: print() call")

if problems:
    print("\n".join(problems))
    sys.exit(1)
