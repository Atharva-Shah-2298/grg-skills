---
name: reuse
description: Find existing code that already does or nearly does a task and reuse it by changing a parameter, adding an optional parameter, or composing it, instead of writing new code. Use when about to implement anything or when checking a new function for duplicated logic.
metadata:
  invokes: code-map
---

# Reuse

## Invokes
- `code-map` (invoke skill `code-map`): first, then read `.agent-cache/code-map.md`.

## Steps
1. State the behavior needed in one line: inputs, expected output and side effects, in data terms. Never name the function or API you plan to call.
2. From the map's purposes and knobs, list up to 5 candidate functions or classes. Open each candidate's source in this run, confirm its behavior, and `grep` its existing callers (`path:line`) for every near-match.
3. Pick the first option that works, in this order:
   1. Call it as is with different argument values.
   2. Widen it: add an optional keyword argument or branch whose default keeps every current caller unchanged. Mandatory attempt for every near-match before option 4; a different signature shape is never a reason to skip it.
   3. Compose or subclass existing pieces.
   4. Write new code, only if 1-3 fail; say why each failed.
4. Never copy a function just to change one value.
5. Write the output only after steps 1-3, from the source you read. Never pre-write it.

## Output
```
Reuse: <module.symbol> via option <1-4>
Change: <the call or signature change, one line>
Rejected: <candidate> (callers: <path:line, ...>): widening ruled out because <behavioral reason: which current caller breaks, or what behavior conflicts; never signature shape>
```
