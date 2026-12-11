---
name: test-design
description: Write tests before the code (test-driven) and judge existing tests, covering every requirement and edge case at low CI cost by running the real code path, with no mocks and no duplicated logic. Use when starting a feature or fix, writing tests, or checking whether a function is properly tested.
metadata:
  invokes: project python-env
---

# Test design

## Invokes
- `project` (invoke skill `project`): first, for `$PKG`, `$OPTPKG`, `$TEST_DATA`, `$TEST_FILE`, `$RNG` and the profile's `test-design` section.
- `python-env` (invoke skill `python-env`): first, before any Python command; prefix every `python`, `pytest`, `pre-commit`, `ruff`, `mypy` and `codespell` command, including those in profile sections, with its RUN.

## Mode
`write` (from `develop`, before the code exists): tests must fail first. `assess` (from `review`, one function and its tests): never edit.

## Rules
1. Test file: $TEST_FILE; reuse its fixtures and helpers.
2. Real code only: call the public entry point (function, model `fit`/`predict`, workflow `run`, actor or UI constructor) and let it reach the changed code through its real callees. Never `unittest.mock`, `MagicMock`, `monkeypatch.setattr`, spies or capturing wrappers, stub or fake classes standing in for project code, or asserting that something was called. Inputs may be set with `tmp_path` and `monkeypatch.setenv`/`delenv`/`chdir`.
3. A path that needs a missing optional dependency, a GPU or a download: guard it with the module's existing `pytest.mark.skipif(not have_<pkg>, reason=...)` ($OPTPKG); never fake it.
4. No duplication:
   - expected values come from analytic results, hand-computed few-voxel cases, invariants (symmetry, round trip, known limit) or an independent reference (another project method, numpy, scipy); never from re-running the code under test or a copy of its formula;
   - never copy production code or helpers into tests: import them, or use the project's testing helpers and the existing fixtures;
   - one assertion lives in one test: merge cases that differ only in input with `pytest.mark.parametrize`, share setup through fixtures.
5. One test per requirement R<n>, plus each `Edge:` case from `clarify` (empty, None, NaN/inf, out of range, invalid input raising `ValueError`). Assert values, shapes, dtypes, errors and warnings (`pytest.warns(..., match=...)`); never subprocesses.
6. Unit tests (one function, helper or util): synthetic inputs of a few elements, under 1 s each. Feature tests (a model fit, pipeline or workflow end to end): one per feature path, smallest bundled data ($TEST_DATA), under 10 s each. Never download data.
7. Randomness: $RNG. Floats: `assert_allclose` from `numpy.testing` with explicit `rtol` or `atol`.
8. Warnings count as errors. Every pytest run is clean only when its warnings summary is empty apart from the `filterwarnings` ignores already in `pyproject.toml`. Fix the cause in the code or the test; assert a warning the code is meant to raise with `pytest.warns(..., match=...)`. Never add or edit an ignore (`filterwarnings` in `pyproject.toml`, `pytest.mark.filterwarnings`, `warnings.simplefilter`/`filterwarnings`, `-W`/`-p no:warnings`). A warning raised inside an upstream library that the project cannot fix: report it and suggest the `filterwarnings` line (with its `module`/message pattern) for the user to add.

## Steps
1. `write`: write the tests, run them (`python -m pytest -q <file>::<test>`) and confirm each fails for the expected reason (missing name or wrong value, not a typo or import error).
2. Budget: `python -m pytest -q --durations=0 <files>`. A test over its budget gets smaller data or merges into a parametrized test. Read the warnings summary of every run (rule 8).
3. `assess`: map each requirement, edge case and branch of the function to the test that asserts it. List gaps, mocks, duplicated logic, redundant tests, weak assertions and tests over budget.
4. Both modes: apply the profile's `test-design` section.

## Output
`write`: test names and their failing output. `assess`: `path:line: <test or function>: missing|mock|duplicate|redundant|weak|slow|warning: <fix>`. Both: each warning left in the summary with its origin (project or upstream) and, for upstream, the suggested ignore line.
