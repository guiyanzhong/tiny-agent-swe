---
name: code-review
description: Review a change on two passes — correctness (bugs, breaking changes, security) and maintainability (structure, size, duplication). Use when asked to review, or before handing a change over.
---

# Code review — two passes, evidence, no softening

Review the diff, not the whole repo: `git diff` (or `git diff main...HEAD`). Read enough context
around each change to judge it.

## Pass 1 — correctness

Flag anything that:
- is wrong at an edge: empty, None/null, 0, negative, unicode, ordering, off-by-one;
- breaks a caller or a public contract: signature, return shape, error type, config key;
- swallows errors (bare `except`, empty catch, `|| true`) or fails silently;
- changes state without cleanup, or leaks keys, tokens, paths or user data;
- has no test showing it works — name the missing case.

## Pass 2 — maintainability

- A file pushing ~1000 lines, or a diff that grows one toward that, asks for decomposition.
- Spaghetti conditions: nested if/else chains, boolean flags threaded through, branches that
  repeat each other. Name the simpler shape — lookup table, early return, enum.
- Thin wrappers and identity abstractions that add indirection without clarity: propose deleting.
- Prefer the simplification that removes moving parts over the refactor that merely spreads the
  same complexity around.
- Duplicated logic that already has a canonical helper: point at the helper.

## Output

- Findings ordered by severity: **blocker**, **should-fix**, **nit**. Each one carries
  `file:line` and the smallest concrete fix — not advice in the abstract.
- One line on what looks fine. Do not pad.
