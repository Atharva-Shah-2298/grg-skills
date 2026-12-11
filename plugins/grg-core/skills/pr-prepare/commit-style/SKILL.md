---
name: commit-style
description: Commit message rules with the CODE prefix list, summary length and tone for the current project. Use when writing or checking a commit message or PR title.
metadata:
  invokes: project
---

# Commit style

Info only. Nothing to run besides `project`.

## Invokes
- `project` (invoke skill `project`): for `$COMMIT_LEN` and `$COMMIT_CODES`.

Format: `CODE: Summary` with CODE from $COMMIT_CODES (none: `Summary` alone). Imperative mood, capital letter after the colon, $COMMIT_LEN, no trailing period, never just an issue number.

The table:

| CODE | Use for |
| - | - |
| BF | bug fix |
| RF | refactoring |
| NF | new feature |
| BW | backward compatibility |
| OPT | optimization |
| CI | continuous integration |
| MNT | maintenance or release |
| DOC | documentation |
| TEST | tests |
| STYLE | formatting, whitespace |

Body is optional: at most 2 short lines saying why. No AI trailers, no emoji.

Example: `BF: Avoid NaN in CSD response when FA mask is empty`
