---
name: project
description: Detect which project the checkout is (DIPY, FURY, polyxios, or any other repo through the generic profile) and supply its values, per-skill sections, skipped skills and packs. Use when a skill uses a `$KEY` value or a profile section, or when asked which project rules apply.
metadata:
  invokes: ""
---

# Project

Profiles sit next to this file, one per project: `dipy.md`, `fury.md`, `polyxios.md`, plus the fallback `generic.md`.

## Steps
1. ROOT = `git rev-parse --show-toplevel`. PROFILE = the first profile here other than `generic.md` whose `PKG` value names a package at `ROOT/<PKG>/__init__.py` or `ROOT/src/<PKG>/__init__.py`; none: `generic.md`.
2. Read PROFILE once per run. In any skill, `$KEY` means PROFILE's table value for `KEY`, and "the profile's `<skill>` section" means PROFILE's `## <skill>` section.
3. `generic.md` values are instructions: derive each from the repo the first time a skill needs it, then reuse it for the run.
4. A value `none` turns off the step or clause that uses it.
5. `$SKIP` lists skill paths that do not apply to this project. A caller skips them and reports `<skill>: skipped for $NAME`; such a skill run directly prints that line and stops.
6. `$PACKS` lists the pack plugins whose skills apply. A pack skill run where `$PACKS` lacks its plugin prints `<skill>: not for $NAME` and stops. When a profile section invokes a skill that is not installed, report `<skill>: not installed, run: claude|omp plugin install <plugin>@grg-skills` and continue.

## Add a project
Copy `polyxios.md` to `<pkg>.md`, fill every key and section (`none` where nothing applies); detection follows from `PKG`. Skills only that project uses go in a new plugin `plugins/grg-<pkg>/`, named in its `PACKS`. `python scripts/check_skills.py` checks that all profiles have the same keys and sections.

## Output
`Project: $NAME (PROFILE)`. For `generic.md`, add one line per derived value used.
