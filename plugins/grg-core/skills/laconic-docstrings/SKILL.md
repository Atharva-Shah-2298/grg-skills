---
name: laconic-docstrings
description: Keep numpy docstrings laconic, with a one-line summary and one-line parameter and return entries that state only what the signature does not, and no padding, restated types or implementation narration. Use when writing or editing a docstring, when a docstring reads long or wordy, or when asked to shorten, tighten or review docstrings.
metadata:
  invokes: python-env
---

# Laconic docstrings

Every docstring line must tell the caller something the signature, type and name do not. `code-style` owns the section layout; this skill owns the wording.

## Invokes
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`apply` (from `develop`, or asked to shorten): rewrite. `check` (from `review`): report only, never edit.

## Rules
1. Summary: one imperative line saying what the function returns or does, never how. Good: `Compute the FA map.` Bad: `This function is used in order to compute the fractional anisotropy (FA) map from the tensor.`
2. Extended description: only behavior a caller would otherwise get wrong (units, coordinate frame, files written, in-place changes, environment variables read). At most 3 lines; leave it out when there is nothing to add.
3. Entries under Parameters, Returns, Raises: one line, two only to list allowed values. Give meaning, units, shape or allowed values; never restate the type, the name or the default. Good: `gtab1 : GradientTable` / `First DDE diffusion epoch.` Bad: `A GradientTable class instance for first DDE diffusion epoch`. Booleans: `True if <condition>.`
4. Cut openers (`This function`, `This parameter`, `Note that`), filler (`simply`, `basically`, `in order to`, `actually`), implementation narration (`loops over`, `uses numpy to`), mentions of callers, history and change notes (`Previously`, `Now`, `New:`), Notes over 2 lines that are not math or citations, and Examples on private functions.
5. Keep math (`.. math::`), References and citations, `.. versionadded::` and deprecation directives, warnings about invalid input, and every entry `code-style` rule 2 requires. Brevity never drops a section or an entry.
6. Scope: docstrings the diff adds or changes, or files the user names. Never reword untouched docstrings.

## Steps
1. DOCS = docstrings with added or changed lines in DIFF (the caller's diff, else `git diff HEAD` plus untracked files), or every docstring in the files the user names.
2. Go through each line of each docstring against rules 1-5. Delete a line that adds nothing; shorten a line that says its point in more words than it needs.
3. `apply`: edit, then run `ruff check --isolated --select D417 --config "lint.pydocstyle.convention='numpy'" <files>` to confirm no parameter entry was lost. `check`: report.

## Output
`apply`: per docstring `path:line: <function>: <lines before> -> <lines after>`. `check`: `path:line: <function>: rule <n>: <wordy text>: <shorter text>`. None: `Docstrings laconic`.
