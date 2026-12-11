---
name: render-tests
description: Test FURY code that draws by asserting on real offscreen renders (object counts, flat colors, visibility, regions) and on uploaded geometry buffers, never on stored images or mocks. Use when writing or assessing tests for FURY actors, UI elements, materials, shaders or anything that changes the rendered image.
metadata:
  invokes: project python-env
---

# Render tests

Adds to the `test-design` rules; every rule there still holds.

## Invokes
- `project` (invoke skill `project`): first; stop with `render-tests: not for $NAME` unless `$PACKS` lists `grg-fury`.
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Rules
1. Buffers first: unit tests assert what the actor uploads, without rendering: `actor.geometry.positions.data` shape and `float32` dtype, `indices`, `colors` in [0, 1], and material uniforms through their properties.
2. Then one render test per feature path, through the real offscreen renderer: `fury.testing.snapshot_report(scene, colors=...)` for `.objects` and `.colors_found`, `fury.testing.assert_visibility(obj, toggle=...)` for show and hide, and `window.snapshot(scene=scene, fname=None, return_array=True)` for region checks (left half has foreground, a corner is background).
3. Never compare against stored images, hashes or exact pixel values: drivers differ (Mesa in CI, Metal or Vulkan locally) and antialiasing moves edges. Assert counts, presence or absence, regions, and relations (scale 2 covers more pixels than scale 1).
4. Exact colors only with flat (`"basic"`) materials; lit (Phong, PBR) materials get presence and count checks only.
5. A new actor gets an entry in `ACTOR_FACTORIES` in `fury/actor/tests/_helpers.py`, so `test_actor_visibility` covers it. Reuse the `sphere_actor` and `sphere_prim` fixtures and the `_helpers.py` validators.
6. Interaction: dispatch real events from `fury.lib` (`PointerEvent`, key events) to the element, or use `VisualTest`, `record_events` and `play_events` from `fury.testing`; assert the state change and, when it is visible, the render.
7. Test a WGSL change by rendering the actor that uses it; parametrize over each `$$ if` branch the change touches (for example colors with 1, 3 and 4 channels).
8. Keep scenes tiny: at most 10 elements and small volumes, one render per group of assertions.
9. Render and GPU warnings (wgpu, driver, shader) follow `test-design` rule 8: fix those the project causes; only an upstream one gets a suggested ignore for the user.

## Steps
1. `write`: add buffer tests (rule 1), then render tests (rules 2-8); each must fail for the expected reason before the code exists.
2. `assess`: map the draw paths to render tests and flag `golden-image`, `exact-color-on-lit`, `no-render` (draw path never rendered), `missing-factory` and `mock`.

## Output
Feeds `test-design`'s output: `path:line: <test or function>: <label>: <fix>`.
