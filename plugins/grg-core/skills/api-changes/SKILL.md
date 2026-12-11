---
name: api-changes
description: Decide whether a change alters a DIPY or FURY public API as last released (signature, default, return type, shape, dtype, values, warnings, CLI options) and write or check its entry in the project's API-change notes (DIPY doc/api_changes.rst, FURY migration guide). Use when a change touches a public function, class, parameter or CLI, or when asked whether an API-change entry is needed.
metadata:
  invokes: project
---

# API changes

## Invokes
- `project` (invoke skill `project`): first, for `$RELEASE_TAG`, `$CLI_DIR`, `$API_NOTES` and the profile's `api-changes` section.

## Mode
`write` (from `develop`): add or fix entries. `check` (from `review`, or asked to check): never edit.

## Steps
1. `git fetch upstream --tags` (on failure use local tags and say so). RELEASE = first tag of `git tag --list --sort=-v:refname` matching `$RELEASE_TAG`.
2. CANDIDATES = changed names not starting with `_` and outside `tests/`, plus `run` options in $CLI_DIR. Drop those that `git show RELEASE:<path>` lacks: unreleased code needs no entry, even if it changed since.
3. Compare each candidate with RELEASE. An entry is needed for any signature change (parameter added, removed, renamed, reordered, made keyword-only, default changed), any change in return type, shape, dtype or values, raised errors or warnings, CLI options, and deprecations or removals. Identical results from a faster or refactored body need none.
4. `write`: add the entry to $API_NOTES as the profile's `api-changes` section says; if an entry for the same symbol exists, edit it.
5. `check`: report each candidate that needs an entry and has none, and each entry that misstates the change.

## Output
`Release: <tag>`, then one line per candidate: `<symbol>: <change>: entry needed|added at $API_NOTES:<line>|none (<reason>)`.
