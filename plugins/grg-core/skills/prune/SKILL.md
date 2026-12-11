---
name: prune
description: Cut code a change does not need (unrequested features, speculative parameters, impossible-state checks, dead code, surplus tests) by tying every added unit to a requirement. Use when a diff looks larger than the task needs, after writing code, or when asked to trim, simplify or prune a change.
metadata:
  invokes: python-env
---

# Prune

Duplicated logic belongs to `reuse`, docstring wording to `laconic-docstrings` and obvious comments to `no-obvious-comments`, not here.

## Invokes
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`apply` (from `develop`, or asked to prune): delete, then rerun the changed modules' tests unless the caller does next. `report` (from `review`, or asked to assess): never edit.

## Steps
1. REQS = the R1..Rn from `clarify`; otherwise split the request, PR description or issue into numbered one-line requirements.
2. DIFF = what the caller named, else `git diff HEAD` plus untracked files. BEFORE = `git diff --stat`.
3. Split added lines into units (function, class, parameter, branch, try/except, import, test, docstring section, comment, edit outside REQS) and name the requirement each serves.
4. Remove a unit no requirement needs, or one that is:
   - a parameter or code path no caller or requirement uses, or a once-called helper that only forwards;
   - validation or try/except for a state callers cannot produce (public `ValueError` checks stay);
   - an unused import, variable or branch, commented-out code;
   - a test repeating another's assertion or asserting wiring;
   - reformatting or refactoring outside REQS.
5. Keep tutorial edits from `check-tutorials` and entries from `api-changes`; they serve the requirement they document.
6. Unsure: keep it and list it under `Ask`. `apply`: delete removed units, then AFTER = `git diff --stat`.

## Output
`Kept: <path:line> <unit>: R<n>`, `Removed: <path:line> <unit>: <reason>`, `Ask: <path:line> <unit>: <question>`, `Size: <BEFORE> -> <AFTER>` (apply). `report` writes removals as `path:line: unnecessary <unit>: <reason>: delete it`.
