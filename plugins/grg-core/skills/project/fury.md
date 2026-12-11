# FURY

| Key | Value |
| - | - |
| `NAME` | FURY |
| `PKG` | `fury` |
| `UPSTREAM` | `fury-gl/fury` |
| `BRANCH` | `master` |
| `TRIAGE_LABEL` | `state: needs triage` |
| `DOCS` | `docs/` |
| `TUTORIALS` | `docs/examples` |
| `RELEASE_TAG` | `^v[0-9]+\.[0-9]+\.[0-9]+$` |
| `API_NOTES` | the last of `git ls-files 'docs/source/migration_guide_v*.rst'` sorted with `sort -V` |
| `CLI_DIR` | none |
| `PEP3102_EXEMPT` | `docs/`, `fury/**/tests/` |
| `PEP3102_CHECK` | `python tools/check_pep3102.py` |
| `KWONLY` | enforced by the `enforce-pep3102-defaults` pre-commit hook |
| `PARAM_ENTRY` | `name : type` for required parameters, `name : type, optional` for defaulted ones |
| `KW_DECORATOR` | none |
| `ALIASES` | `np`; pygfx, wgpu, rendercanvas and jinja2 names come from `fury.lib`, never imported directly |
| `REUSABLE_INPUTS` | arrays, colors, vertices and faces, affines, actors, scenes, paths |
| `EXPORTS` | the subpackage's `__init__.pyi` stub (its `__all__` and its `from .<module> import` line; lazy_loader reads only the stub) for modules in `fury/actor/`, `fury/ui/`, `fury/motion/`, `fury/network/`, `fury/data/`; top-level modules such as `fury/geometry.py` need no entry |
| `PUBLIC_HOMES` | the module for its domain (`fury/geometry.py`, `fury/transform.py`, `fury/colormap.py`, `fury/primitive.py`, `fury/actor/utils.py`, `fury/ui/helpers.py`, `fury/motion/helpers.py`), or `fury/utils.py` when domain-free |
| `CORE_DIRS` | `fury/geometry.py` and `fury/transform.py` for math and geometry, `fury/colormap.py` for colors, `fury/utils.py` when domain-free |
| `OPTPKG` | `optional_package` from `fury.optpkg` |
| `TEST_DATA` | synthetic arrays, or files shipped in `fury/data/files` (`fury.data.DATA_DIR`, e.g. `repulsion100.npz`); never `fetch_*` or `read_viz_*` |
| `TEST_FILE` | `fury/<subpackage>/tests/test_<module>.py`, or `fury/tests/test_<module>.py` for top-level modules |
| `RNG` | `np.random.default_rng(<fixed seed>)` created inside the test |
| `COMMIT_LEN` | 15 to 78 chars |
| `COMMIT_CODES` | the table plus `WIP` (work in progress, not ready for merge) |
| `COMMENT_FILES` | `*.py` (`#` comments), `*.wgsl` (`//` comments) |
| `SKIP` | `develop/module-functions` |
| `PACKS` | `grg-fury` |

## api-changes
1. Parameters made keyword-only: add a row to the `list-table` under `Keyword-Only Optional Arguments`, indented like its rows (`* - ``fury.<module>.<name>``` then `  - ``<param>``, ...`); extend the symbol's existing row when there is one.
2. Removed public names: a row in the table under `Removed / Commented-Out APIs`. A dependency added, removed or re-pinned: a row under `Dependency Changes`.
3. Any other change: edit the numbered section that already covers the symbol (`grep -n <name>` in the file); else add a section after the last numbered one and before `Dependency Changes`, titled `<N+1>. <Title>` and underlined with `~` to the title's length.
4. A section holds `**Summary** (Ref: :ghpull:`<PR>`)` (drop the Ref when there is no PR yet), at most 3 sentences on what changed and who is affected, a `.. code-block:: python` with the old call under `# FURY <RELEASE without the v>` and the new call under `# FURY master`, then `**Action**: <how to migrate>`.
5. Wrap prose at 75 columns like the rest of the file.

## check-tutorials
1. An example builds into the gallery only when a section's `files` list in `docs/examples/_valid_examples.toml` names it. `update`: add each new example there, and rename or remove renamed or deleted ones. `report`: flag a missing entry.
2. An affected example that calls no `fetch_*` or `read_viz_*` may be run headless: `cd "$(mktemp -d)" && FURY_OFFSCREEN=1 python <ROOT>/docs/examples/<file>`. `ShowManager.start()` then writes `<title>.png` there instead of opening a window. Look at the image to classify `outcome`; a traceback is `breaks`.
3. A change to the colors, size, placement, camera or lighting of a rendered scene is `outcome`.

## clarify
For each visual requirement, state what a snapshot shows (which objects, colors, position in frame, visible or hidden) and, for interaction, which event changes which state. Edge cases add: empty input (zero centers), one element, many elements (performance), transparency, and both flat and lit materials when the actor supports them.

## code-style
1. Multi-line docstrings start the summary on the line after the opening `"""` (ruff D213) and put the closing `"""` on its own line (D209).
2. numpydoc-validation runs all checks except EX01, SA01 and ES01, on everything but tests, `docs/` and `fury/conftest.py` (`__init__` and `__repr__` excluded). Every function, class and method needs a summary ending with a period, plus Parameters and Returns entries, each with a description.
3. Checks, both modes, neither edits: `pre-commit run numpydoc-validation --files PY` and `pre-commit run mypy --files PY`. Without pre-commit: `python -m numpydoc lint PY` and `mypy fury`.

## develop
1. Step 2, before `reuse`: invoke skill `graphics` (plugin `grg-fury`) in `before` mode.
2. Step 4: write to the `graphics` rules (`shaders`, `gpu-performance`).
3. Step 6, after `api-changes`: run `graphics` in `write` mode on the diff and fix every `regression`.

## pr-submit
End the PR body, after the last template section, with this note verbatim (required by FURY's `AGENTS.md` until a human has reviewed the change):

> This pull request includes code written with the assistance of AI.
> The code has **not yet been reviewed** by a human.

## review
After `api-changes`: invoke skill `graphics` (plugin `grg-fury`) in `check` mode on the diff.

## test-design
When the code under test draws (actors, UI, materials, shaders, cameras): invoke skill `render-tests` (plugin `grg-fury`) in the same mode; its rules add to these and its findings join this output.
