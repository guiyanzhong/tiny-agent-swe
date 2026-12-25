---
name: migration
description: Change an API, name, or shape across the whole codebase in one coherent pass — rename, move, upgrade — keeping the suite green and mixing no behaviour changes. Use for renames, moves, or dependency upgrades.
---

# Migration — rename, move, upgrade in one coherent pass

1. Write the target state in one line (e.g. "old_total is gone; compute_total is the only name").
   Everything below is measured against that line.
2. Find every occurrence before editing: `grep -rn "<old name>" .`, plus the type checker /
   compiler. Definition, callers, tests, docs, config strings.
3. Do the mechanical change with a tool, not by hand: `sed -i`, `perl -pi -e` for an exact-text
   rename; the language's rename tooling when available. One pass over all sites beats repeated
   partial edits.
4. Do not mix behaviour changes into a migration. New behaviour goes in a separate step *after*
   the suite is green.
5. Run the check (tests, type check, `python3 -m pytest -q`, `tsc --noEmit`, ...) after the pass.
   The leftovers it names are your checklist.
6. Grep the old name again. A hit in a doc or a comment means the pass is incomplete.
