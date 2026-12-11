---
name: project
description: Detect whether the current checkout is DIPY or FURY and supply that project's values, per-skill sections and skipped skills from its profile. Use when a skill uses a `$KEY` value or a profile section, or when asked which project rules apply.
metadata:
  invokes: ""
---

# Project

Profiles sit next to this file, one per project: `dipy.md`, `fury.md`.

## Steps
1. ROOT = `git rev-parse --show-toplevel`. PROFILE = `dipy.md` when `ROOT/dipy/__init__.py` exists, else `fury.md` when `ROOT/fury/__init__.py` exists. Neither: stop with `Unknown project: add skills/project/<pkg>.md`.
2. Read PROFILE once per run. In any skill, `$KEY` means PROFILE's table value for `KEY`, and "the profile's `<skill>` section" means PROFILE's `## <skill>` section.
3. A value `none` turns off the step or clause that uses it.
4. `$SKIP` lists skill paths that do not apply to this project. A caller skips them and reports `<skill>: skipped for $NAME`; such a skill run directly prints that line and stops.
5. `$PACKS` lists the pack plugins whose skills apply. A pack skill run where `$PACKS` lacks its plugin prints `<skill>: not for $NAME` and stops. When a profile section invokes a skill that is not installed, report `<skill>: not installed, run: claude|omp plugin install <plugin>@grg-skills` and continue.

## Add a project
Copy `fury.md` to `<pkg>.md`, fill every key and section (`none` where nothing applies), and add its detection to step 1. `python scripts/check_skills.py` checks that all profiles have the same keys and sections.

## Output
`Project: $NAME (PROFILE)`.
