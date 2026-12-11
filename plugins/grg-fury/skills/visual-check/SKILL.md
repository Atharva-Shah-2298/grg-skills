---
name: visual-check
description: Render the FURY scenes a change affects offscreen before and after it, save the PNGs under .agent-cache/visual-check/, look at each pair, and report what visibly changed and whether it was intended. Use when a change alters what FURY draws, when reviewing a rendering change, or when asked to show or compare how something looks.
metadata:
  invokes: project python-env
---

# Visual check

## Invokes
- `project` (invoke skill `project`): first; stop with `visual-check: not for $NAME` unless `$PACKS` lists `grg-fury`.
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`before` (before code changes): baseline only. `after`: render again and compare with `before`. `compare` (from `review`, or asked): merge base vs working tree. Never edits outside DIR.

## Steps
1. Run `project`. DIR = `ROOT/.agent-cache/visual-check`. If `git check-ignore -q .agent-cache/x` fails, append `.agent-cache/` to `ROOT/.git/info/exclude`; never edit `.gitignore`.
2. SCENES, at most 5, written in `before` or `compare` and reused by `after`. For each changed or requested public actor, UI element or rendering function, write `DIR/scene_<name>.py`: it prints `fury.__file__` to stderr, builds the smallest real scene that shows the change (a few centers, an 8x8x8 volume, flat colors), and ends with `window.snapshot(scene=scene, fname=sys.argv[1])`. Add each affected `docs/examples/` file that calls no `fetch_*` or `read_viz_*`.
3. Render PHASE (`before` or `after`): `python DIR/scene_<name>.py DIR/<name>_<PHASE>.png`. Examples: `cd DIR && FURY_OFFSCREEN=1 python ROOT/docs/examples/<file>` writes `<ShowManager title>.png` without opening a window; rename it to `<file stem>_<PHASE>.png`.
4. `compare`: BASE = first of `upstream/main`, `upstream/master`, `origin/main`, `origin/master` that `git rev-parse --verify` accepts. Run `git worktree add --detach DIR/base $(git merge-base BASE HEAD)`, render `before` with `PYTHONPATH=DIR/base` (each script's stderr must show a `fury.__file__` under DIR/base; otherwise report `before not rendered: installed fury shadows the worktree`), and render `after` normally. Finish with `git worktree remove --force DIR/base`. A scene that fails on BASE because its API is new is `new`.
5. Look at every PNG by opening it as an image. For each pair, also print the mean absolute pixel difference (or `size changed`) and `fury.window.analyze_snapshot(img, find_objects=True).objects` per image, loading images with `fury.io.load_image`.
6. Classify each pair: `same` (no visible change and none expected), `intended` (the visible change a requirement asks for), or `regression` (blank or black image, missing or extra objects, wrong colors, lighting or normals, wrong scale, orientation or position, clipping, z-fighting, wrong transparency order, or a render error).
7. Never edit source to make an image look right; report what you see.

## Output
`<name>: DIR/<name>_before.png -> DIR/<name>_after.png: same|intended|regression|new: <what is visible>`, one line per scene.
