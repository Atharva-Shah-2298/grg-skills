---
name: check-tutorials
description: Find a project's tutorials, examples and CLI doc pages whose code, printed values, rendered figures, saved files or prose change because of a code change, then update or flag them. Use when a change touches a public function, class, parameter, default, output or CLI option, or when asked which tutorials a change affects.
metadata:
  invokes: project python-env
---

# Check tutorials

## Invokes
- `project` (invoke skill `project`): first, for `$TUTORIALS` and the profile's `check-tutorials` section, which says whether tutorials may be run and what else to check.
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`update` (from `develop`): edit affected tutorials. `report` (from `review`, or asked to check): never edit.

## Steps
1. DIFF = what the caller named, else `git diff HEAD` plus untracked files. SYMBOLS = public names (and their parameters) whose signature, default, return type, shape, dtype, values, warnings or CLI options DIFF changes, renames or removes.
2. For each symbol: `git grep -n -w <name> -- $TUTORIALS`. For a parameter, search only files that call its function.
3. Read each hit with the cells around it until the result is printed, plotted, saved or described. Classify:
   - `breaks`: the call errors or now warns (removed or renamed name, argument now keyword-only passed positionally);
   - `outcome`: printed values, shapes, figures and rendered images, saved files, or prose and quoted numbers describing them change;
   - `unchanged`: drop it.
4. `update`: fix the call (pass by name, new name) and rewrite prose to the new behavior. A quoted number you cannot derive without running: list it as `needs run` and ask the user.
5. `report`: each hit is a finding for the PR author.
6. Apply the profile's `check-tutorials` section.

## Output
`<path>:<line>: <symbol>: breaks|outcome: <what changes>: updated|needs run|<suggested edit>`. None: `No tutorials affected`.
