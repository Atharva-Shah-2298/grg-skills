---
name: shaders
description: Keep FURY WGSL shaders and their Python side in sync (bindings, material uniforms, template variables, compute dispatch, dtypes) and reuse the shared WGSL helpers. Use when writing or reviewing a .wgsl file, a shader class in fury/shader.py, a material uniform_type, or a render function registered with register_wgpu_render_function.
metadata:
  invokes: project python-env
---

# Shaders

WGSL compiles only when the actor is first drawn, so a mismatch fails at render time, not at import.

## Invokes
- `project` (invoke skill `project`): first; stop with `shaders: not for $NAME` unless `$PACKS` lists `grg-fury`.
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`write` (from `graphics` in `develop`): fix while writing. `check` (from `graphics` in `review`, or asked): report only.

## Rules
1. Bindings: every `Binding("<name>", ...)` a shader's `get_bindings` defines is read in its WGSL (`<name>[i]` or `load_<name>(i)`), and every buffer the WGSL reads is bound. Slots are unique within the group; the visibility (`"COMPUTE"`, `"VERTEX"`, `"FRAGMENT"`) covers every stage that reads the buffer.
2. Uniforms: each `u_material.<field>` in WGSL is a key of the material's `uniform_type` with the matching type (`f4` f32, `i4` i32, `u4` u32, `3xf4` vec3<f32>, `4xf4` vec4<f32>, `4x4xf4` mat4x4<f32>). A property setter validates, writes `self.uniform_buffer.data["<field>"]`, then calls `self.uniform_buffer.update_full()`, as `SphGlyphMaterial.n_coeffs` does.
3. Templates: each `{{ key }}` and `$$ if key` in WGSL is set as `self["key"]` in the shader class. Values that change while the scene runs go in uniforms, because changing a template value recompiles the pipeline.
4. Compute: `get_render_info` dispatches `ceil(n / self["workgroup_size"])` workgroups, `@workgroup_size({{ workgroup_size }})` uses the same value, and the entry point returns when `global_id.x >= n`, since the last workgroup overruns.
5. Types: WGSL has no implicit conversion and no f64; cast with `f32()`, `i32()`, `u32()`. Arrays bound as buffers are C-contiguous `float32`, `int32` or `uint32`.
6. Reuse before writing: helpers in `fury/wgsl/utils.wgsl` (`{$ include 'fury.utils.wgsl' $}`), `fury/wgsl/billboard_common.wgsl` and `pygfx.std.wgsl`. Load a new file with `load_wgsl("<file>.wgsl", package_name="fury.wgsl")`.
7. Spaces: name positions by space (`local_pos`, `world_pos`, `clip_pos`) and transform with `u_wobject.world_transform`, `u_stdinfo.cam_transform` and `u_stdinfo.projection_transform`.

## Steps
1. Run `project`. PAIRS = each changed `.wgsl` file with the class that loads it (`git grep -n "<file>.wgsl" fury`) and that class's material, and each changed shader class or `uniform_type` with its WGSL.
2. Check every pair against rules 1-7, reading both sides in this run.
3. `write`: fix, then run the tests that render the affected actor (`python -m pytest -q <test file> -k <actor>`); a shader compile error there is a failure. `check`: report.

## Output
`path:line: rule <n>: <mismatch>: <fix>`. None: `Shaders in sync`.
