---
name: code-style
description: Code style that pre-commit and review enforce in GRG Python projects (keyword-only defaults, numpy docstrings, ruff, codespell, plus each project's extra hooks), and the commands to check or fix it. Use when writing or editing Python in a project checkout, when a pre-commit hook fails, or when asked to check or fix code style.
metadata:
  invokes: project python-env
---

# Code style

The repo's `.pre-commit-config.yaml` and `ruff.toml` win over this file. Hooks auto-fix formatting, import order, quotes, line length and line endings; the rules below are what they miss or cannot fix.

## Invokes
- `project` (invoke skill `project`): first, for the `$` values and the profile's `code-style` section.
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`fix` (from `develop`, or asked to fix): edit until clean. `check` (from `review`, or asked to check): report only.

## Rules
1. Keyword-only defaults ($KWONLY): required parameters, bare `*`, then every defaulted parameter. Nothing after `*` lacks a default; no `*` when nothing has a default. Good: `def fit(data, mask, *, axis=-1):`. Bad: `def fit(data, axis=-1):`, `def fit(data, *, axis):`.
   - Exempt: parameters before `/`, lambdas, dunders other than `__init__`, `__new__`, `__call__`, and files in $PEP3102_EXEMPT.
   - `# pep3102: ignore` only when a protocol or third-party callback passes arguments positionally; name it in the output.
   - Existing public parameter made keyword-only: add $KW_DECORATOR.
2. Docstrings ($PARAM_ENTRY): a numpy docstring on every function, private included; parameters in signature order as $PARAM_ENTRY; required ones never `optional`; no default values written in the text.
3. No mutable defaults; default to `None`. Imports at module top only. Aliases: $ALIASES.
4. The profile's `code-style` section rules.

## Steps
1. FILES = files the caller named, else `git diff --name-only HEAD` plus `git ls-files --others --exclude-standard`, minus deleted files. PY = their `.py` files. PEP = PY minus paths in $PEP3102_EXEMPT.
2. `fix`: `pre-commit run --files FILES` until it passes, fixing by hand what it cannot. Without pre-commit: `ruff check --fix PY`, `ruff format PY`, `$PEP3102_CHECK PEP`, `codespell FILES`, plus the profile's `code-style` checks. Never install packages.
3. `check`: `ruff check --no-fix PY`, `ruff format --check PY`, `$PEP3102_CHECK PEP`, `codespell FILES`, plus the profile's `code-style` checks.
4. Unless $PARAM_ENTRY is none, both modes: `ruff check --isolated --select D417 --config "lint.pydocstyle.convention='numpy'" PY`, then read changed signatures and docstrings against rules 1, 2 and 4 (hooks miss required keyword-only parameters and `optional`).
5. A missing tool is `not run: <tool> missing`, never passed.

## Output
Each command with pass/fail, then `path:line: rule <n>: problem: fix` per problem; `fix` also lists changed files. Clean: `Style clean`.
