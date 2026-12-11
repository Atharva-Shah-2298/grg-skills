# polyxios

| Key | Value |
| - | - |
| `NAME` | polyxios |
| `PKG` | `polyxios` |
| `UPSTREAM` | `fury-gl/polyxios` |
| `BRANCH` | `master` |
| `TRIAGE_LABEL` | none |
| `DOCS` | `docs/` |
| `TUTORIALS` | `examples docs` |
| `RELEASE_TAG` | `^v[0-9]+\.[0-9]+\.[0-9]+$` |
| `API_NOTES` | `CHANGES.rst` |
| `CLI_DIR` | `polyxios/cli.py` |
| `PEP3102_EXEMPT` | `docs/`, `examples/`, `tests/`, `tools/` |
| `PEP3102_CHECK` | none |
| `KWONLY` | followed by convention, no hook |
| `PARAM_ENTRY` | `name` alone; the signature annotation carries the type |
| `KW_DECORATOR` | none |
| `ALIASES` | `np` |
| `REUSABLE_INPUTS` | arrays, `PolyData`, paths and open binary file objects (`Source`), codec option dicts |
| `EXPORTS` | the imports in `polyxios/__init__.py`, which re-export public names from private modules (`polyxios._io`, `polyxios._types`, ...) |
| `PUBLIC_HOMES` | the private module for its domain (`polyxios/_io.py` path and buffer I/O, `polyxios/_types.py` mesh data, `polyxios/_faces.py` face lists, `polyxios/_scene.py` scenes), `polyxios/transforms.py` for transforms, `polyxios/helper.py` for readers, time series and image or array conversion, or the codec's `polyxios/codecs/_<format>.py` for one format; re-export from `polyxios/__init__.py` only what users call |
| `CORE_DIRS` | `polyxios/_io.py` for I/O shared by codecs, `polyxios/_types.py` for mesh data |
| `OPTPKG` | `optional_package` from `polyxios._optpkg` |
| `TEST_DATA` | synthetic meshes from `polyxios.make_polydata` and small arrays, written to `tmp_path`; never `polyxios.fetch` |
| `TEST_FILE` | `tests/test_<module without leading _>.py`; codecs: `tests/codecs/test_<format>.py` |
| `RNG` | `np.random.default_rng(<fixed seed>)` created inside the test |
| `COMMIT_LEN` | 15 to 78 chars |
| `COMMIT_CODES` | the table plus `WIP` (work in progress, not ready to merge) |
| `COMMENT_FILES` | `*.py`, `*.pyx`, `*.pxd` (`#` comments) |
| `SKIP` | none |
| `PACKS` | none |

## api-changes
1. SECTION = the top `<version> (upcoming)` section of `CHANGES.rst`.
2. Signature, default, return or behavior changes to released names go under its `Behaviour changes` subsection, else add one after `New features` and before `Bug fixes`, underlined with `~` to its length.
3. Bullet: ``:func:`~polyxios.<name>` `` and `:class:` roles for public names, double backticks for literals, what changed, who is affected, how to migrate; wrap like the neighbouring bullets.

## check-tutorials
1. `examples/` scripts are not built into the docs; judge from source, and never run one that calls `fetch`.
2. `docs/usage.rst`, `docs/cli.rst` and `docs/formats/*.rst` show calls and output in code blocks; treat each block as a tutorial cell.

## clarify
Every PR must close an issue assigned to its author (the `pr_policy` workflow closes it otherwise). With an issue: when `gh api user --jq .login` is not among `gh issue view <n> --repo $UPSTREAM --json assignees`, warn and ask whether to continue. No issue: ask for one.

## code-style
1. Annotate every parameter and the return type, as the package does (`[tool.mypy] strict = true` in `pyproject.toml`).
2. Both modes also run `mypy <changed .py files>` and report only errors on changed lines; it is not a CI gate.

## develop
none

## pr-submit
The template's first line `Closes #` names the issue from `clarify`. No assigned issue known: stop before pushing and ask for its number.

## review
none

## test-design
none
