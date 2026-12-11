---
name: no-obvious-comments
description: Delete comments in DIPY or FURY code (`#` in Python, `//` in FURY WGSL) that restate what the code already says (`# Return solution`, `# Initialize F1`, `# Loop over voxels`) and keep a comment only when the code alone leaves its reason, source or constraint unclear. Use when writing or reviewing DIPY or FURY code with comments, or when asked to remove redundant, noisy or obvious comments.
metadata:
  invokes: project
---

# No obvious comments

A comment earns its line only by telling the reader something the code, names and docstring do not. Docstring wording belongs to `laconic-docstrings`; commented-out code belongs to `prune`.

## Invokes
- `project` (invoke skill `project`): first, for `$COMMENT_FILES` and `$TUTORIALS`.

## Mode
`apply` (from `develop`, or asked to clean comments): delete or shorten. `check` (from `review`): report only, never edit.

## Rules
1. Obvious = the reader loses nothing when it is deleted. Delete comments that:
   - name what the next statement does: `# Return solution` above `return ...`, `# Initialize F1` above `F1 = np.zeros(...)`, `# Initialize the parent class:` above `SphHarmModel.__init__(self, gtab)`, `# Loop over b-tensor(s)` above `for ...`;
   - repeat a name, type or value: `x = 0  # set x to 0`, `mask = mask.astype(bool)  # convert to bool`;
   - label a section the code already shows (`# Imports`, `# Main loop`, `# Helpers`);
   - narrate history or the change (`# Fixed bug`, `# New`, `# Changed to numpy`) or speak to the reviewer.
2. Keep a comment that says what the code cannot:
   - why: a non-obvious reason, constraint or workaround (`# Set to native byte order to avoid errors in compiled routines for big-endian platforms`);
   - a source: paper, equation, issue or URL (`# The gradient is (Kay 2008 supplemental page 27):`);
   - a unit, coordinate space (world, clip, NDC), axis order, shape or GPU buffer layout the code does not show;
   - a warning about order, numerical stability, thread safety or a value a reader would be tempted to change;
   - directives and headers: `# noqa`, `# type:`, `# pragma`, `# pep3102: ignore`, `# fmt:`, `# cython:`, license, shebang, encoding.
3. Code unclear without its obvious comment: make the code clear first (rename, or extract a named function per `develop/public-api`); add a rule 2 comment only if it still needs one.
4. A kept comment is one line where it fits, without filler (`Note that`, `basically`, `simply`, `Here we`). Over 2 lines only for math, a citation or a rule 2 warning.
5. Scope: own-line and trailing comments on lines the diff adds or changes in $COMMENT_FILES, or every comment in files the user names. Never touch other comments. Exempt: $TUTORIALS (tutorials narrate on purpose).

## Steps
1. COMMENTS = comments on added lines of DIFF (the caller's diff, else `git diff -U0 HEAD` limited to $COMMENT_FILES, keeping added lines with a comment marker, plus every comment in untracked files), or every comment in the files the user names. Skip markers inside strings.
2. For each, read what it annotates (the next statement for an own-line comment, its own line for a trailing one) and classify it by rules 1-2; apply rules 3-4 to the rest.
3. `apply`: delete each rule 1 comment (the whole line if it stands alone, the trailing `  # ...` or `  // ...` tail) and shorten per rule 4. `check`: report.

## Output
`apply`: `path:line: removed: <comment>` or `path:line: shortened: <before> -> <after>`, then `Kept: <n>`. `check`: `path:line: obvious comment: <comment>: delete it|<shorter>|rename <old> -> <new>`. None: `Comments clean`.
