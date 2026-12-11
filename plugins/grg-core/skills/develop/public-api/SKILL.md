---
name: public-api
description: Write reusable DIPY or FURY code as public, importable functions (no leading underscore, numpy docstring, placed in the module other developers search) and keep a leading underscore only for helpers that are meaningless or unsafe outside their caller. Use when writing or reviewing a DIPY or FURY function, helper or nested def, or when new code imports a private name from another module.
metadata:
  invokes: project
---

# Public API

## Invokes
- `project` (invoke skill `project`): first, for `$NAME`, `$PKG`, `$REUSABLE_INPUTS`, `$EXPORTS`, `$PUBLIC_HOMES` and `$CLI_DIR`.

$NAME is a library: a helper someone else could call is API. Public is the default; private needs a rule 3 reason.

## Mode
`write` (from `develop`): name and place each new function by these rules. `check` (from `review`): report only, never edit.

## Rules
1. Reusable = takes plain inputs ($REUSABLE_INPUTS) and returns a result that is correct for any valid input. Reusable code is public: no leading underscore, a numpy docstring, and exported in $EXPORTS.
2. Place it where others look: $PUBLIC_HOMES. Never in $CLI_DIR (workflows call library code), never as a nested `def` inside another function, never in a test file when library code needs it.
3. Private (`_name`) only when the helper:
   - relies on inputs its caller already validated or normalized and silently returns wrong results otherwise, or
   - is one step of one algorithm (loop body, per-voxel kernel handed to multiprocessing, dispatch branch) whose result means nothing on its own.
4. A name defined with a leading underscore and imported from another module (`from $PKG.<module> import _helper`) fails rule 3 by definition: promote it. Rename it public in its defining module, write or complete its numpy docstring, and update every importer and caller from `git grep -nw _<name>` in the same change. No alias or deprecation: private names are not API. If the public name is taken in that module, pick a more specific one. Exempt: `import name as _name` aliases of public names, and `cdef` functions.
5. Public means callable, not general: no parameters for imagined callers (`prune` still applies). Raise `ValueError` on invalid public input the way the module's other public functions do. Give each new public function at least one direct unit test, following `test-design`.
6. Never rename existing public names. Never make an existing private helper public unless rule 4 applies.

## Steps
1. DIFF = your changes (`write`) or the diff `review` gives (`check`). FUNCS = module-level `def`s it adds, nested `def`s it adds inside functions, and functions `module-functions` moves out of classes. IMPORTS = underscored names in its added `import` lines, parenthesized continuation lines included.
2. Each underscored FUNC: name the rule 3 bullet that holds; if none does, it must be public. Each public or nested FUNC: check its placement against rule 2, and its validation and test against rule 5.
3. Each IMPORTS name that another module defines with a leading underscore: apply rule 4.
4. `write`: fix each finding before moving on. `check`: report it.

## Output
`write`: per new function `<module.name>: public|private (<rule 3 bullet>)`, plus each promoted `<old> -> <new>` with the files updated. `check`: `path:line: <name>: private but reusable|nested def|misplaced, move to <module>|imports private <module._name>, promote|public untested: <fix>`. None: `Public API clean`.
