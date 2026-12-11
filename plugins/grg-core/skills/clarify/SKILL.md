---
name: clarify
description: Turn a vague or underspecified task into numbered, testable requirements by answering what code, docs and the issue can answer and asking the user the rest before any code is written. Use when a request is vague or misses scope, inputs, expected behavior or acceptance criteria, or before starting development.
metadata:
  invokes: project code-map
---

# Clarify

## Invokes
- `project` (invoke skill `project`): first, for `$UPSTREAM`, `$TRIAGE_LABEL` and the profile's `clarify` section.
- `code-map` (invoke skill `code-map`): before step 3, to locate the code the task names.

## Steps
1. Task cites a GitHub issue: `gh issue view <n> --repo $UPSTREAM --comments`. If labelled `$TRIAGE_LABEL`, warn that a PR against it is closed without review and ask whether to continue.
2. Write numbered one-line requirements R1..Rn, each with an observable result (return value, error, file, figure, rendered image).
3. Fill gaps from code, docs, tests and the issue: where (module, function, CLI); inputs and outputs (units, shapes, dtypes); edge cases (empty, None, NaN/inf, out of range); whether public signatures, defaults or outputs may change; scope (fix only, or refactor, docs, tutorial); which test proves it; plus the profile's `clarify` section.
4. Ask only gaps whose answer changes the code and that step 3 cannot settle: one message, at most 5 questions, each with options and a recommended default. No code before answers.
5. No answer or "your call": take the defaults and list them under Assumptions. Nothing open: do not ask.

## Output
```
Task: <one line>
R1: <requirement>: done when <observable result>
Edge: <case>: <expected behavior>
Assumptions: <default taken> (or none)
Open: <question> [<options>; default <x>] (or none)
```
