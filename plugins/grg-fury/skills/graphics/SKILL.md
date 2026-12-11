---
name: graphics
description: Run FURY's graphics checks on a change that alters what is drawn (shader and material binding sync, per-frame GPU cost, and before/after offscreen snapshots the agent looks at). Use when a FURY change touches actors, materials, shaders, WGSL, UI drawing, cameras, animation or anything else that changes the rendered image.
metadata:
  invokes: project shaders gpu-performance visual-check
---

# Graphics

## Invokes
- `project` (invoke skill `project`): first; stop with `graphics: not for $NAME` unless `$PACKS` lists `grg-fury`.
- `shaders` (invoke skill `shaders`): same mode when DRAW has a `.wgsl` file, `fury/shader.py`, or a material's `uniform_type`.
- `gpu-performance` (invoke skill `gpu-performance`): same mode on DRAW.
- `visual-check` (invoke skill `visual-check`): `before` mode in `before`, `after` mode at the end of `write`, `compare` mode in `check`.

## Mode
`before` (from `develop`, before any code): baseline snapshots. `write` (from `develop`): rules while coding, then snapshots after. `check` (from `review`): report only; never edit outside `.agent-cache/`.

## Steps
1. Run `project`.
2. DRAW = changed files under `fury/actor/`, `fury/ui/`, `fury/wgsl/`, `fury/motion/`, `docs/examples/`, and `fury/material.py`, `fury/shader.py`, `fury/window.py`, `fury/geometry.py`, `fury/primitive.py`, `fury/colormap.py`, `fury/transform.py`. In `before`: the files from that list the `clarify` requirements will change. Empty: output `No rendering change` and stop.
3. `before`: run `visual-check` in `before` mode on the requirements' scenes; stop.
4. `write`: follow `shaders` and `gpu-performance` rules while coding. After the tests pass, run both in `write` mode on DRAW, then `visual-check` in `after` mode, and fix every `regression` before continuing.
5. `check`: run `shaders` (when it applies) and `gpu-performance` in `check` mode, then `visual-check` in `compare` mode.

## Output
The `shaders`, `gpu-performance` and `visual-check` outputs in that order, or `No rendering change`.
