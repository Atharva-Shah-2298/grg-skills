---
name: pr-submit
description: Commit pending changes with the project's commit codes, push the branch to the user's fork, fill the repository's pull request template with checkboxes ticked only where this run proves them, then open a draft PR with gh or print the body in chat. Use when asked to submit, open, finalize or write up a PR.
metadata:
  invokes: project pr-prepare pr-prepare/commit-style
---

# PR submit

## Invokes
- `project` (invoke skill `project`): first, for `$UPSTREAM`, `$BRANCH`, `$DOCS`, `$TRIAGE_LABEL` and the profile's `pr-submit` section.
- `pr-prepare` (invoke skill `pr-prepare`): first; keep its review findings, test command and result, and its what, why and tested sentences.
- `commit-style` (read `../pr-prepare/commit-style/SKILL.md`): for every commit summary and the PR title.

## Steps
1. Run `project`. ROOT = `git rev-parse --show-toplevel`. UP = remote whose URL ends in `$UPSTREAM` (`.git` optional); FORK = `origin` if it is not UP, else the first other remote that is not. `git fetch UP $BRANCH`, BASE = `UP/$BRANCH` (no UP: `origin/$BRANCH`).
2. Run `pr-prepare`. Its tests fail, or its review has a `blocking` action item: stop before committing and report them.
3. Nothing pending and no commits in `BASE..HEAD`: stop with `No changes to submit`. On `master`, `main` or a detached HEAD: `git switch -c <kebab-case summary, at most 40 chars>`.
4. Commit pending changes only; never amend, rebase, squash or rewrite commits already on the branch. One commit per concern, at most 3, tests with the code they cover. `git add -- <explicit paths>`, never `-A` or `.`; skip `build/`, `__pycache__/`, `*.pyc`, `*.so`, `*.pyd`, and `.c`/`.cpp` files next to a same-named `.pyx`.
5. Stacked: a `BASE..HEAD` commit that `git branch -r --contains <sha>` shows on another remote branch is not this PR's work. Never rewrite it, never describe it, and end Description with `Depends on #<its open PR>` (else the branch name); warn.
6. `git push -u FORK <branch>`; never UP, never force. Rejected: stop and quote the git error. No FORK: skip and warn.
7. When the template has an `Introduce Yourself` heading: INTRO = contents of `~/.agent-cache/pr-submit-intro.md`. Missing, or the user asks to change it: ask the user how to fill "Introduce Yourself", write the answer verbatim to that file, and use it.
8. Template = `ROOT/.github/PULL_REQUEST_TEMPLATE.md`, else `https://raw.githubusercontent.com/$UPSTREAM/$BRANCH/.github/PULL_REQUEST_TEMPLATE.md`, else the headings `## Description`, `## Motivation and Context`, `## How Has This Been Tested?`. Keep headings and order, drop every `<!-- -->` comment, keep sections not named here as written.
   - What, why and testing headings (`Description`/`What this changes`, `Motivation and Context`, `How Has This Been Tested?`/`How it was tested`): at most 2 sentences each from `pr-prepare`; testing names the exact command and its observed result. A known issue: `Closes #<n>` on the template's `Closes #` line, else under the why heading.
   - (when present) Introduce Yourself: INTRO.
   - (when present) AI Usage Disclosure: drop the "did not use" line. Under "I used AI assistance for" keep "Writing this pull request description or the commit messages", plus "Code generation" if non-test `.py`/`.pyx` changed, "Test/benchmark generation" if tests or benchmarks changed, "Documentation" if `$DOCS` changed. `AI tool(s) used: <your harness and model>`.
   - Checklist: tick a box only when this run proved it: coding style only if `review`'s `code-style` said `Style clean`; tests added only if the diff changes tests covering changed source, or no source changed; tests pass only if this run's pytest passed with no warning outside the `pyproject.toml` ignores; documentation only if `check-tutorials` and `api-changes` report nothing missing. Never tick a box about the author (CONTRIBUTING read, personally reviewed or understood, license); list them for the user.
   - (when present) Type of Change: BF Bug fix, NF New feature, BW Breaking change, DOC Documentation update, any other code Maintenance / CI / Infrastructure.
   - Style: plain and specific, at most 25 words per sentence, real symbols in backticks; no em dashes, bold, emoji, "This PR", "ensure", "comprehensive", "robust", "leverage", "enhance".
   - Then apply the profile's `pr-submit` section.
9. GH = `gh`, else on Windows `& 'C:\Program Files\GitHub CLI\gh.exe'` via PowerShell; usable only if `GH --version` and `GH auth status` pass. Usable and pushed: `GH pr list --repo $UPSTREAM --head <owner>:<branch> --state open` lists a PR: report it. Else write the body to a temp file outside ROOT, `GH pr create --repo $UPSTREAM --base $BRANCH --head <owner>:<branch> --draft --title "<title>" --body-file <file>`, delete the file. Otherwise print the body and `https://github.com/$UPSTREAM/compare/$BRANCH...<owner>:<branch>?expand=1`.

## Output
Branch and push result, `git log --oneline BASE..HEAD`, test command and result, PR URL or the body in a markdown code block, the unticked checklist boxes the user must tick, warnings (failed gh check named exactly, no fork, stacked commits, `$TRIAGE_LABEL` issue).
