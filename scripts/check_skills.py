"""Validate the plugins under plugins/ and print each plugin's invoke tree.

Usage: python scripts/check_skills.py [repo_dir] [--base GIT_REF]
Skills: frontmatter, name == folder, unique names and keys across plugins, invokes
targets exist and are named in the body, no cycles, every nested skill is invoked,
max 40 lines, core never invokes a pack skill, nothing invokes a nested skill of
another plugin, every pack skill invokes project, every skill that runs Python tools
invokes python-env.
Profiles in plugins/grg-core/skills/project/: same keys and sections, every $KEY and
profile section a skill names exists, skills using them invoke project, SKIP names
real skills, sections invoke real top-level skills, PACKS names real non-core plugins.
Manifests: marketplace.json lists every plugin with source ./plugins/<name>, each
plugin.json names its plugin and lists its nested skills.
Versions: every plugin.json has a MAJOR.MINOR.PATCH version; with --base, a plugin
whose files changed since GIT_REF must have a different version than at GIT_REF
(installed copies update only when the version changes).
"""

import argparse
import json
import pathlib
import re
import subprocess
import sys

import yaml

NAME_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
FM_RE = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)
MAX_LINES = 40
PLUGINS_DIR = "plugins"
CORE = "grg-core"
PROFILE_DIR = "project"
MARKETPLACE = ".claude-plugin/marketplace.json"
KEY_RE = re.compile(r"^\| `([A-Z][A-Z0-9_]*)` \| (.+) \|$", re.M)
SECTION_RE = re.compile(r"^## (\S+)$", re.M)
REF_RE = re.compile(r"\$([A-Z][A-Z0-9_]*)")
SECTION_REF_RE = re.compile(r"the profile's `([a-z0-9-]+)` section")
ENV_SKILL = "python-env"
RUNS_PY_RE = re.compile(r"`(?:[A-Z_]+=\S+ |cd \S+ && )*(?:python|pytest|pre-commit|ruff|mypy|codespell)\b[^`\n]*`")
INVOKE_RE = re.compile(r"invoke skill `([^`]+)`")
VERSION_RE = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")


def plugin_dirs(repo):
    return sorted(p for p in (repo / PLUGINS_DIR).iterdir() if p.is_dir())


def load(repo):
    skills, errors = {}, []
    for pdir in plugin_dirs(repo):
        root = pdir / "skills"
        for f in sorted(root.rglob("SKILL.md")):
            key = f.parent.relative_to(root).as_posix()
            if key in skills:
                errors.append(f"{key}: defined in both {skills[key]['plugin']} and {pdir.name}")
                continue
            text = f.read_text(encoding="utf-8").replace("\r\n", "\n")
            m = FM_RE.match(text)
            if not m:
                errors.append(f"{key}: missing YAML frontmatter")
                continue
            fm = yaml.safe_load(m.group(1)) or {}
            name = fm.get("name", "")
            desc = fm.get("description", "")
            meta = fm.get("metadata") or {}
            if name != f.parent.name:
                errors.append(f"{key}: name '{name}' must equal folder name")
            if not (NAME_RE.fullmatch(str(name)) and len(name) <= 64):
                errors.append(f"{key}: invalid name '{name}'")
            if not (isinstance(desc, str) and 1 <= len(desc) <= 1024 and "Use when" in desc):
                errors.append(f"{key}: description must be 1-1024 chars and contain 'Use when'")
            if not all(isinstance(v, str) for v in meta.values()):
                errors.append(f"{key}: metadata values must be strings")
            if len(text.splitlines()) > MAX_LINES:
                errors.append(f"{key}: over {MAX_LINES} lines")
            skills[key] = {
                "name": name,
                "body": m.group(2),
                "invokes": str(meta.get("invokes", "")).split(),
                "plugin": pdir.name,
            }
    return skills, errors


def find_cycle(skills):
    state = {}

    def visit(key, path):
        state[key] = 1
        for t in skills[key]["invokes"]:
            if t not in skills:
                continue
            if state.get(t) == 1:
                return path + [t]
            if t not in state:
                cycle = visit(t, path + [t])
                if cycle:
                    return cycle
        state[key] = 2
        return None

    for key in skills:
        if key not in state:
            cycle = visit(key, [key])
            if cycle:
                return cycle
    return None


def check(skills):
    errors, seen, invoked = [], {}, set()
    for key, s in skills.items():
        if s["name"] in seen:
            errors.append(f"{key}: duplicate name, also at {seen[s['name']]}")
        seen[s["name"]] = key
        for t in s["invokes"]:
            invoked.add(t)
            if t not in skills:
                errors.append(f"{key}: invokes unknown skill '{t}'")
                continue
            if f"`{skills[t]['name']}`" not in s["body"]:
                errors.append(f"{key}: invokes '{t}' but body never mentions `{skills[t]['name']}`")
            if skills[t]["plugin"] != s["plugin"]:
                if s["plugin"] == CORE:
                    errors.append(f"{key}: core skill invokes pack skill '{t}'")
                if "/" in t:
                    errors.append(f"{key}: invokes nested '{t}' from another plugin")
        if s["plugin"] != CORE and PROFILE_DIR not in s["invokes"]:
            errors.append(f"{key}: pack skill must invoke '{PROFILE_DIR}'")
        if key not in (PROFILE_DIR, ENV_SKILL) and RUNS_PY_RE.search(s["body"]) and ENV_SKILL not in s["invokes"]:
            errors.append(f"{key}: runs Python tools but does not invoke '{ENV_SKILL}'")
    for key in skills:
        if "/" in key and key not in invoked:
            errors.append(f"{key}: nested skill is not invoked by any skill")
    cycle = find_cycle(skills)
    if cycle:
        errors.append("cycle: " + " -> ".join(cycle))
    return errors


def load_profiles(repo):
    profiles = {}
    pdir = repo / PLUGINS_DIR / CORE / "skills" / PROFILE_DIR
    for f in sorted(p for p in pdir.glob("*.md") if p.name != "SKILL.md"):
        text = f.read_text(encoding="utf-8").replace("\r\n", "\n")
        profiles[f.name] = (dict(KEY_RE.findall(text)), set(SECTION_RE.findall(text)), text)
    return profiles


def check_profiles(skills, profiles, plugins):
    if not profiles:
        return []
    errors = []
    (ref_name, (ref_keys, ref_sections, _)), *rest = profiles.items()
    for name, (keys, sections, _) in rest:
        for k in sorted(set(keys) ^ set(ref_keys)):
            errors.append(f"{PROFILE_DIR}/{name}: key {k} must be in both {name} and {ref_name}")
        for s in sorted(sections ^ ref_sections):
            errors.append(f"{PROFILE_DIR}/{name}: section '{s}' must be in both {name} and {ref_name}")
    names = {s["name"] for s in skills.values()}
    for s in sorted(ref_sections - names):
        errors.append(f"{PROFILE_DIR}/{ref_name}: section '{s}' is not a skill name")
    for name, (keys, _, text) in profiles.items():
        for t in re.findall(r"`([^`]+)`", keys.get("SKIP", "")):
            if t not in skills:
                errors.append(f"{PROFILE_DIR}/{name}: SKIP names unknown skill '{t}'")
        for t in re.findall(r"`([^`]+)`", keys.get("PACKS", "")):
            if t == CORE or t not in plugins:
                errors.append(f"{PROFILE_DIR}/{name}: PACKS names unknown plugin '{t}'")
        for t in INVOKE_RE.findall(text):
            if t not in skills or "/" in t:
                errors.append(f"{PROFILE_DIR}/{name}: section invokes unknown skill '{t}'")
    for key, s in skills.items():
        if key in (PROFILE_DIR, ENV_SKILL):
            continue
        refs = set(REF_RE.findall(s["body"]))
        for r in sorted(refs - set(ref_keys)):
            errors.append(f"{key}: ${r} is not a key in {PROFILE_DIR}/*.md")
        for sec in sorted(set(SECTION_REF_RE.findall(s["body"])) - ref_sections):
            errors.append(f"{key}: profile section '{sec}' does not exist")
        uses = refs or SECTION_REF_RE.search(s["body"])
        if uses and PROFILE_DIR not in s["invokes"]:
            errors.append(f"{key}: uses project values but does not invoke '{PROFILE_DIR}'")
    return errors


def read_json(path, errors, label):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        errors.append(f"{label}: cannot read ({e})")
        return {}


def check_manifests(repo, skills):
    errors = []
    plugins = [p.name for p in plugin_dirs(repo)]
    market = read_json(repo / MARKETPLACE, errors, MARKETPLACE)
    entries = {e.get("name"): e for e in market.get("plugins", [])}
    for p in plugins:
        e = entries.get(p)
        if not e or e.get("source") != f"./{PLUGINS_DIR}/{p}":
            errors.append(f"marketplace.json: plugin '{p}' missing or source not ./{PLUGINS_DIR}/{p}")
    for name, e in entries.items():
        if not (repo / e.get("source", "")).is_dir():
            errors.append(f"marketplace.json: plugin '{name}' source does not exist")
    for p in plugins:
        path = repo / PLUGINS_DIR / p / ".claude-plugin" / "plugin.json"
        manifest = read_json(path, errors, f"{p}: plugin.json")
        if manifest.get("name") != p:
            errors.append(f"{p}: plugin.json name must be '{p}'")
        expected = sorted(f"./skills/{k}/" for k, s in skills.items() if s["plugin"] == p and "/" in k)
        if sorted(manifest.get("skills", [])) != expected:
            errors.append(f"{p}: plugin.json skills must list {expected}")
    return errors


def check_versions(repo, base):
    errors = []
    for p in plugin_dirs(repo):
        path = f"{PLUGINS_DIR}/{p.name}"
        manifest = f"{path}/.claude-plugin/plugin.json"
        try:
            version = json.loads((repo / manifest).read_text(encoding="utf-8")).get("version", "")
        except (OSError, ValueError):
            continue
        if not VERSION_RE.fullmatch(str(version)):
            errors.append(f"{p.name}: plugin.json version must be MAJOR.MINOR.PATCH")
            continue
        if not base:
            continue
        git = ["git", "-C", str(repo)]
        changed = subprocess.run([*git, "diff", "--name-only", base, "--", path], capture_output=True, text=True)
        old = subprocess.run([*git, "show", f"{base}:{manifest}"], capture_output=True, text=True)
        if changed.returncode or not changed.stdout.strip():
            continue
        try:
            old_version = json.loads(old.stdout).get("version") if old.returncode == 0 else None
        except ValueError:
            old_version = None
        if old_version == version:
            errors.append(f"{p.name}: files changed since {base}; bump version in {manifest}")
    return errors


def show(skills, key, depth):
    print("  " * depth + key)
    for t in skills[key]["invokes"]:
        show(skills, t, depth + 1)


def main():
    default = pathlib.Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", nargs="?", type=pathlib.Path, default=default)
    parser.add_argument("--base")
    args = parser.parse_args()
    repo = args.repo
    skills, errors = load(repo)
    errors += check(skills)
    profiles = load_profiles(repo)
    plugins = [p.name for p in plugin_dirs(repo)]
    errors += check_profiles(skills, profiles, plugins)
    errors += check_manifests(repo, skills)
    errors += check_versions(repo, args.base)
    if errors:
        for e in errors:
            print("ERROR", e)
        return 1
    for p in plugins:
        print(f"[{p}]")
        for key in sorted(k for k, s in skills.items() if s["plugin"] == p and "/" not in k):
            show(skills, key, 0)
    print(f"OK {len(skills)} skills in {len(plugins)} plugins, {len(profiles)} profiles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
