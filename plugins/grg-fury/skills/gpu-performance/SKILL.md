---
name: gpu-performance
description: Keep FURY's per-frame and GPU-side cost low (no allocation or rebuild in render, animation and event callbacks, in-place buffer updates, float32 data, one actor for many elements, no GPU readback) and back every speedup claim with timings. Use when writing or reviewing FURY code that runs every frame, builds geometry, updates buffers, or claims a speedup.
metadata:
  invokes: project python-env
---

# GPU performance

## Invokes
- `project` (invoke skill `project`): first; stop with `gpu-performance: not for $NAME` unless `$PACKS` lists `grg-fury`.
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`write` (from `graphics` in `develop`): follow while writing. `check` (from `graphics` in `review`, or asked): report only.

## Rules
1. Per-frame code = callbacks passed to `ShowManager.register_callback` or `ShowManager.add_animation`, `Animation.add_update_callback`, timeline updates, pointer, key and wheel event handlers, and everything they call. It never creates numpy arrays, `Buffer`s, geometries, materials, textures or actors, and never calls `window.snapshot`.
2. Update in place: write into `buffer.data[...]`, then call `buffer.update_range(offset, size)` for a slice or `buffer.update_full()` when most of it changed. Preallocate for the largest size and limit drawing with `buffer.draw_range` instead of resizing.
3. Build geometry vectorized with numpy, with no Python loop per vertex, glyph, voxel or streamline. Many similar items are one actor (instanced primitive, billboard or compute shader), not one actor each.
4. Convert GPU data once, at creation: positions, normals, colors and scalars `float32`, indices `int32` or `uint32`, image textures `uint8` unless the values need more range. Never let `float64` reach a `Buffer`.
5. Changing a material class, a shader template value (`self[...]`, see `shaders`), or a buffer's size or dtype rebuilds the pipeline; never do it per frame.
6. No GPU-to-CPU readback (snapshots, reading compute output into numpy) outside tests, picking and explicit export calls.
7. A speedup claim (`OPT:` commit, docstring or PR) gives before and after timings from one script: build the scene (timed separately), create `ShowManager(scene=scene, window_type="offscreen")`, then time 100 iterations of `show_m.render(); show_m.window.draw()` with `time.perf_counter`.

## Steps
1. Run `project`. CODE = functions in the diff that are per-frame (rule 1) or that build geometry, buffers, materials or textures.
2. Check each against rules 1-6, reading the callers that make it per-frame; check each speedup claim against rule 7.
3. `write`: fix. For an `OPT:` change, run the rule 7 script before and after the change (before: from a `git worktree` of BASE with `PYTHONPATH` set to it, as `visual-check` step 4 does) and keep both numbers. `check`: report.

## Output
`path:line: rule <n>: <cost>: <fix>`, plus `Timing: <before> -> <after>` for speedups. None: `GPU cost clean`.
