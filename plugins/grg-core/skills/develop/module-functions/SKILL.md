---
name: module-functions
description: Write a helper that uses neither self nor cls as a module-level function instead of a staticmethod, because DIPY is a function library and the class adds nothing. Use when writing or reviewing a DIPY method that does not touch instance or class state.
metadata:
  invokes: develop/public-api
---

# Module functions

## Invokes
- `public-api` (read `../public-api/SKILL.md`): names and exposes each function rule 1 creates.

## Mode
`write` (from `develop`): place each new helper by these rules. `check` (from `review`): report only, never edit.

## Rules
1. New code never adds `@staticmethod`, and never adds a method whose body does not read `self`. Either one is a module-level function in the same module, defined above the class that calls it.
2. Name and expose it per `public-api` rules 1-4: public by default, private only for a rule 3 reason.
3. Callers call the function directly: `get_voxel_size(affine)`, never `self._get_voxel_size(affine)`, `Class._get_voxel_size(affine)` or a class attribute alias such as `get_voxel_size = staticmethod(get_voxel_size)`.
4. Allowed as methods: `@classmethod`s that use `cls` (alternate constructors, workflow `get_short_name`); methods a subclass overrides; methods a protocol or base class requires (`__call__`, abstract methods).
5. Existing `@staticmethod`s and self-free methods stay as they are: never move, rename or wrap them. Public ones are API, for example `StatefulTractogram.are_compatible`.

## Steps
1. Methods = `def`s inside a `class` that the diff adds (`write`: your changes; `check`: the diff `review` gives). Find the decorated ones with `git diff -U0 <base> -- <files> | grep -n "^+.*@staticmethod"`.
2. For each method, read its body: it uses neither `self` nor `cls` and rule 4 does not apply, so it breaks rule 1.
3. `write`: write it as a module-level function per rules 1-3 before moving on. `check`: report it.

## Output
`check`: `path:line: <Class.method>: staticmethod|unused self: move to module-level <name>`. None: `No class-level helpers`.
