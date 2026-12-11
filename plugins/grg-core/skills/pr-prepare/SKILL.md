---
name: pr-prepare
description: Prepare the current branch for a pull request by reviewing it, running tests for changed modules, and drafting the commit message and PR description. Use when asked to prepare, check or write up a PR.
metadata:
  invokes: python-env review pr-prepare/commit-style
---

# PR prepare

## Invokes
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.
- `review` (invoke skill `review`): on the branch diff, before anything else.
- `commit-style` (read `commit-style/SKILL.md`): when drafting the commit summary and PR title.

## Steps
1. Run `review` on the branch and keep its findings and action items.
2. Run tests for changed modules only; a warning outside the `pyproject.toml` ignores is a failure (`test-design` rule 8: never add an ignore, suggest one only for an upstream library).
3. Draft the commit summary following `commit-style`, and a PR body covering what, why and how it was tested, at most 2 sentences each.
4. Do not commit, push or open a PR; `pr-submit` does that.

## Output
Review findings and action items, the test command and its result, the commit summary, and the PR body in a markdown code block.
