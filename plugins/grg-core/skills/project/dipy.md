# DIPY

| Key | Value |
| - | - |
| `NAME` | DIPY |
| `PKG` | `dipy` |
| `UPSTREAM` | `dipy/dipy` |
| `BRANCH` | `master` |
| `TRIAGE_LABEL` | `type:needs triage` |
| `DOCS` | `doc/` |
| `TUTORIALS` | `doc/examples doc/interfaces` |
| `RELEASE_TAG` | `^[0-9]+\.[0-9]+\.[0-9]+$` |
| `API_NOTES` | `doc/api_changes.rst` |
| `CLI_DIR` | `dipy/workflows/` |
| `PEP3102_EXEMPT` | `doc/`, `dipy/workflows/`, tests |
| `PEP3102_CHECK` | `python tools/check_pep3102.py` |
| `KWONLY` | enforced by the `enforce-pep3102-defaults` pre-commit hook |
| `PARAM_ENTRY` | `name : type` for required parameters, `name : type, optional` for defaulted ones |
| `KW_DECORATOR` | `@warning_for_keywords()` from `dipy.utils.deprecator` |
| `ALIASES` | `np`, `nib`, `npt`, `sp` |
| `REUSABLE_INPUTS` | arrays, affines, gtabs, spheres, streamlines, paths |
| `EXPORTS` | the module's `__all__`, if it has one |
| `PUBLIC_HOMES` | the module for its domain in its subpackage (`dipy/reconst/utils.py`, `dipy/tracking/utils.py`, `dipy/core/`), or `dipy/utils/` when domain-free (arrays, I/O, parallelism) |
| `CORE_DIRS` | `dipy/core/` for math and geometry, `dipy/utils/` when domain-free (arrays, I/O, parallelism) |
| `OPTPKG` | `optional_package` from `dipy.utils.optpkg` |
| `TEST_DATA` | `get_fnames` names whose files ship in `dipy/data/files`, e.g. `small_101D` |
| `TEST_FILE` | `dipy/<subpackage>/tests/test_<module>.py` |
| `RNG` | `@set_random_number_generator()` from `dipy.testing.decorators` and its injected `rng` |
| `COMMIT_LEN` | at most 72 chars |
| `COMMIT_CODES` | the table |
| `COMMENT_FILES` | `*.py`, `*.pyx`, `*.pxd` (`#` comments) |
| `SKIP` | none |
| `PACKS` | none |

## api-changes
1. SECTION = `DIPY <v> changes`, where `<v>` = `version` in `pyproject.toml` without the `.devN` suffix. If it is missing, add it above the newest section, underlined with `-` to its length.
2. Under SECTION, use the bold subpackage header already there (`**Align**`, `**Core**`, `**Reconstruction**`, `**Workflows**` ...), else add `**<Subpackage>**`.
3. Bullet: double-backtick names, what changed, who is affected, how to migrate. When the call spelling changes, show old and new calls in `::` literal blocks. Wrap at 88 columns like the rest of the file.

## check-tutorials
1. Tutorials download data and CI does not run them; judge from source. Run one only when the user asks.
2. For a workflow class, also search its CLI name (`dipy_<x>`) in `doc/interfaces`.

## clarify
none

## code-style
none

## develop
none

## pr-submit
none

## review
none

## test-design
none
