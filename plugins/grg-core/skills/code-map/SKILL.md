---
name: code-map
description: Build or refresh a compact map of a repository's code structure (packages, key modules, public functions and classes with their tunable parameters) in .agent-cache/code-map.md, kept out of git. Use when about to explore a codebase, when another skill needs the code map, or when asked to summarize code structure.
metadata:
  invokes: ""
---

# Code map

Other skills read the map instead of re-exploring the repo.

## Steps
1. ROOT = `git rev-parse --show-toplevel`; MAP = `ROOT/.agent-cache/code-map.md`. If `git check-ignore -q .agent-cache/code-map.md` fails, append `.agent-cache/` to `ROOT/.git/info/exclude`; never edit `.gitignore`.
2. MAP missing, or git does not know the sha on its first line `<!-- code-map commit=<sha> ... -->`: create MAP.
3. Otherwise run `git diff --name-only <sha> HEAD`. No output: use MAP as is. Files listed: rewrite only their top-level packages' sections, then update sha and date.
4. Use the format below, at most 300 lines. Skip tests, build output, generated and vendored code.

## Format
```
<!-- code-map commit=<HEAD sha> date=<YYYY-MM-DD> -->
# Code map: <repo name>

## <package path>
Purpose: <one line>
- `<module file>`: <one line>
  - `func(arg, key=default)`: <what it does>; knobs: `key`
```
"knobs" are parameters whose value changes behavior; `reuse` depends on them.

## Output
MAP path and whether it was created, updated or reused.
