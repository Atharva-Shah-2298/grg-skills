# grg-skills

Agent skills for GRG projects, as two plugins that Claude Code and omp discover the same way. `grg-core` holds the generic skills (clarify, reuse, test-first develop, style, prune, review, tutorials, API notes, PRs) and the project profiles: DIPY, FURY, polyxios, and `generic` for any other repo. `grg-fury` holds the FURY-only skills (shaders, GPU cost, render tests, before/after snapshots). Each skill declares which other skills it invokes; some invoke nothing and only provide information.

## Layout

```
.claude-plugin/marketplace.json            lists both plugins
plugins/
  grg-core/
    .claude-plugin/plugin.json             names the nested skills
    skills/
      api-changes/SKILL.md               top-level, invokes project
      check-tutorials/SKILL.md           top-level, invokes project python-env
      clarify/SKILL.md                   top-level, invokes project code-map
      code-map/SKILL.md                  top-level, invokes nothing (does work, no deps)
      code-style/SKILL.md                top-level, invokes project python-env
      develop/SKILL.md                   top-level, invokes project python-env clarify develop/reuse develop/module-functions develop/public-api test-design code-style prune laconic-docstrings no-obvious-comments check-tutorials api-changes code-map
      develop/reuse/SKILL.md             nested in develop, invokes code-map
      develop/module-functions/SKILL.md  nested in develop, invokes develop/public-api
      develop/public-api/SKILL.md        nested in develop, invokes project
      laconic-docstrings/SKILL.md        top-level, invokes python-env
      no-obvious-comments/SKILL.md       top-level, invokes project
      pr-prepare/SKILL.md                top-level, invokes python-env review pr-prepare/commit-style
      pr-prepare/commit-style/SKILL.md   nested in pr-prepare, invokes project (info-only)
      pr-submit/SKILL.md                 top-level, invokes project pr-prepare pr-prepare/commit-style
      project/SKILL.md                   top-level, info-only; dipy.md, fury.md, polyxios.md and generic.md hold per-project values
      prune/SKILL.md                     top-level, invokes python-env
      python-env/SKILL.md                top-level, invokes nothing; asks which conda env or venv runs Python
      review/SKILL.md                    top-level, invokes project develop/reuse develop/module-functions develop/public-api review/placement test-design code-style laconic-docstrings no-obvious-comments prune check-tutorials api-changes
      review/placement/SKILL.md          nested in review, invokes project code-map
      test-design/SKILL.md               top-level, invokes project python-env
  grg-fury/
    .claude-plugin/plugin.json
    skills/
      graphics/SKILL.md                  top-level, invokes project shaders gpu-performance visual-check
      gpu-performance/SKILL.md           top-level, invokes project python-env
      render-tests/SKILL.md              top-level, invokes project python-env
      shaders/SKILL.md                   top-level, invokes project python-env
      visual-check/SKILL.md              top-level, invokes project python-env
templates/SKILL.md
scripts/check_skills.py
README.md
```

## Invoke graph

```mermaid
graph TD
  develop --> project
  develop --> python-env
  develop --> clarify
  develop --> reuse["develop/reuse"]
  develop --> modfn["develop/module-functions"]
  develop --> pubapi["develop/public-api"]
  develop --> test-design
  develop --> code-style
  develop --> prune
  develop --> laconic-docstrings
  develop --> no-obvious-comments
  develop --> check-tutorials
  develop --> api-changes
  develop --> code-map
  clarify --> project
  clarify --> code-map
  reuse --> code-map
  modfn --> pubapi
  placement --> code-map
  review --> reuse
  review --> modfn
  review --> pubapi
  review --> placement["review/placement"]
  review --> test-design
  review --> code-style
  review --> laconic-docstrings
  review --> no-obvious-comments
  review --> prune
  review --> check-tutorials
  review --> api-changes
  review --> project
  test-design --> project
  test-design --> python-env
  code-style --> python-env
  laconic-docstrings --> python-env
  check-tutorials --> python-env
  prune --> python-env
  pr-prepare --> python-env
  subgraph grg-fury
    graphics --> project
    graphics --> shaders
    graphics --> gpu-performance
    graphics --> visual-check
    shaders --> python-env
    gpu-performance --> python-env
    visual-check --> python-env
    render-tests --> python-env
  end
  develop -.->|fury profile| graphics
  review -.->|fury profile| graphics
  test-design -.->|fury profile| render-tests
  api-changes --> project
  check-tutorials --> project
  code-style --> project
  no-obvious-comments --> project
  pubapi --> project
  placement --> project
  commit-style --> project
  pr-submit --> project
  pr-prepare --> review
  pr-prepare --> commit-style["pr-prepare/commit-style (info)"]
  pr-submit --> pr-prepare
  pr-submit --> commit-style
```

## Rules

1. Every `plugins/<plugin>/skills/<name>/` is a top-level skill and an entry point. `grg-core` holds skills any project can use. A pack `grg-<project>` holds skills that only make sense for one project.
2. A nested `skills/<owner>/<name>/` belongs to its owner's vertical, which loads it by relative path. It is also listed in its plugin's `plugin.json` `skills` array, so users can start from it directly.
3. Default to flat. Nest only when a skill is meaningless outside its owner.
4. Core never depends on a pack. Core `invokes` name core skills only. A pack skill reaches core by top-level name. Core reaches a pack skill only through a profile section: ``invoke skill `x` (plugin `grg-<p>`)``.
5. `metadata.invokes` is a space-separated list of skill paths relative to the plugin's `skills/`, e.g. `code-map` or `develop/reuse`. Use `""` when the skill invokes nothing (info-only or self-contained).
6. The body has a `## Invokes` section with one bullet per entry: the `` `name` `` in backticks, then how to load it.
   - Top-level target: "invoke skill `<name>`".
   - Nested target: "read `<path>/SKILL.md`", where the path is relative to this skill's folder.
   - Skills with empty `invokes` leave the section out.
7. Folder name equals `name`. Names are unique across all plugins.
8. Each `SKILL.md` is at most 40 lines. There are no invoke cycles, every nested skill is invoked and listed in `plugin.json`, and every skill that runs Python tools invokes `python-env`. Every pack skill invokes `project` first and stops unless `$PACKS` lists its plugin.
9. Profiles live in `plugins/grg-core/skills/project/<pkg>.md`.
   - Same keys and sections everywhere, with `none` when nothing applies. A key table is referenced in skills as `$KEY`, and `## <skill>` sections as "the profile's `<skill>` section". A skill using either invokes `project`.
   - Detection comes from `PKG`. `generic.md` is the fallback, and its values are derivation instructions.
   - `SKIP` turns off core skills. `PACKS` turns on pack plugins.
   - `scripts/check_skills.py` enforces rules 5 to 9 and the manifests.

## Install

Claude Code:

```
claude plugin marketplace add GRG-Projects/grg-skills
claude plugin install grg-core@grg-skills
claude plugin install grg-fury@grg-skills --scope project   # inside a FURY checkout
```

omp: the same commands with `omp plugin ...`.

Claude Code shows skills as `grg-core:<name>`; omp keeps bare names unless two names collide.

## Develop the skills locally

- omp: list these in `skills.customDirectories` of `~/.omp/agent/config.yml`:

  ```yaml
  skills:
    customDirectories:
      - <repo>/plugins/grg-core/skills
      - <repo>/plugins/grg-core/skills/develop
      - <repo>/plugins/grg-core/skills/review
      - <repo>/plugins/grg-core/skills/pr-prepare
      - <repo>/plugins/grg-fury/skills
  ```

- Claude Code: `claude --plugin-dir plugins/grg-core --plugin-dir plugins/grg-fury`. If the flag does not repeat in your version (`claude --help`), use `claude plugin marketplace add ./`.

## Add a skill

1. Pick the plugin: core unless only one project can use the skill.
2. Copy `templates/SKILL.md` to `plugins/<plugin>/skills/<name>/SKILL.md` (or `skills/<owner>/<name>/SKILL.md` when nested).
3. If the skill is nested, add `./skills/<owner>/<name>/` to that plugin's `plugin.json`.
4. Run `python scripts/check_skills.py`.

## Add a project or a pack

- Project: follow "Add a project" in `plugins/grg-core/skills/project/SKILL.md`.
- Pack: create `plugins/grg-<p>/.claude-plugin/plugin.json` and `plugins/grg-<p>/skills/`, add a `marketplace.json` entry, and set `PACKS` in that project's profile.

## Moving from dipy-skills

The repo moved from `maharshi-gor/dipy-skills`, and the old URL redirects. Point a clone at the org with `git remote set-url origin git@github.com:GRG-Projects/grg-skills.git` (HTTPS: `https://github.com/GRG-Projects/grg-skills.git`), then `git pull`. The `skills/` folder is now `plugins/grg-core/skills` and `plugins/grg-fury/skills`, so replace old omp `customDirectories` entries with the list under "Develop the skills locally", or switch to the install above. Remove old `~/.claude/skills/<name>` links that point into the clone, then install the plugins.

## Python environment

Skills ask once per repo for a conda env (when conda is installed) or a venv, and save the answer in `.agent-cache/python-env.md`. To choose again, delete that file or ask to change the environment.
