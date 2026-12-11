---
name: python-env
description: Choose the Python environment a repo's commands run in (a conda env when conda is installed, else a venv) by asking the user once per repo, and give the prefix RUN that every python, pytest, pre-commit, ruff, mypy and codespell command uses. Use when a skill is about to run Python tools, or when asked which environment is used or to change it.
metadata:
  invokes: ""
---

# Python env

## Steps
1. ROOT = `git rev-parse --show-toplevel`; CACHE = `ROOT/.agent-cache/python-env.md`. If `git check-ignore -q .agent-cache/python-env.md` fails, append `.agent-cache/` to `ROOT/.git/info/exclude`; never edit `.gitignore`.
2. Chosen earlier in this run: reuse RUN. Else CACHE exists, the user did not ask to change it, and `RUN python -c "import sys; print(sys.prefix)"` succeeds with its RUN: use it and stop. A failing check means the env is gone: continue.
3. `command -v conda` succeeds: ENVS = names and paths from `conda env list --json`. Ask the user which env to use, one option per env; recommend the active `$CONDA_DEFAULT_ENV` unless it is `base`, else an env whose name contains ROOT's folder name, else `base`. RUN = `conda run -n <env> --no-capture-output`.
4. No conda: CANDIDATES = `$VIRTUAL_ENV` when set, then `ROOT/.venv` and `ROOT/venv` when they hold `bin/python` (Windows: `Scripts\python.exe`). Ask whether to use a venv, with options: each candidate, `create ROOT/.venv`, `system Python`. Recommend the first candidate, else `create ROOT/.venv`. Venv RUN = `env PATH="<venv>/bin:$PATH"` (Windows: call `<venv>\Scripts\<tool>.exe`); system RUN = empty.
5. `create`: `python3 -m venv ROOT/.venv` (Windows: `py -m venv ROOT\.venv`). EXTRAS = whichever of `dev`, `test`, `tests` exist in `[project.optional-dependencies]` of `ROOT/pyproject.toml`. Show `RUN pip install -e ".[<EXTRAS comma-joined>]"` (plain `.` when EXTRAS is empty) and run it only after the user confirms. A failure: quote its last 20 lines and stop.
6. Write CACHE as four lines: `kind: conda|venv|system`, `env: <name or path>`, `RUN: <prefix>`, `date: <YYYY-MM-DD>`.
7. Never install into an env except in step 5, after the user confirms.

## Output
`Python: <kind> <env> (RUN: <prefix>)`.
