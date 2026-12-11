---
name: placement
description: Check that each function a diff adds or moves sits in the module where its domain and sibling functions already live, using the code map to find candidate modules and their source to confirm, and name the better module when one exists. Use when reviewing whether a new or moved function is in the right place.
metadata:
  invokes: project code-map
---

# Placement

## Invokes
- `project` (invoke skill `project`): first, for `$CORE_DIRS`.
- `code-map` (invoke skill `code-map`): first, then read `.agent-cache/code-map.md`.

## Rules
1. Home = the module whose map Purpose covers the function's domain and that already holds functions taking the same inputs or returning the same kind of result (siblings).
2. Used, or plainly usable, by more than one subpackage: the lowest shared layer, $CORE_DIRS, not one of the subpackages.
3. A private helper (`_name`) belongs in the module of its only caller.
4. A move must not create an import cycle: the target module must not import, directly or through its package `__init__`, the function's current module or its callers' modules.
5. A module the diff creates is misplaced when an existing module in the map already covers its domain; its functions go there.
6. Report a move only when the target wins on rule 1, 2, 3 or 5 and passes rule 4; a tie keeps the current place.

## Steps
1. FUNCS = module-level `def`s the diff adds, including ones moved from another module or out of a class. Skip test files.
2. Per FUNC, state in one line what it computes in data terms (inputs -> output) and list its callers with `git grep -nw <name>`.
3. From the map, list up to 3 candidate modules other than the current one. Where the map gives a package only a Purpose line, run `git grep -n "^def " <package>/` to find the modules holding siblings.
4. Open the current module and each candidate in this run; name the siblings found (`module.func`) and read the candidate's imports for rule 4.
5. Apply rules 1-6. Report only; never edit.

## Output
`path:line: <name>: move to <module>: rule <n>; siblings <module.func, ...>`. None: `Placement clean`.
