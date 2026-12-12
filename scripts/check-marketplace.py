"""Check that the marketplaces, plugin manifests and skills agree.

Every folder in plugins/ is a plugin, listed in both marketplaces:
.claude-plugin/marketplace.json for Claude Code and
.agents/plugins/marketplace.json for Codex. Each plugin has a Claude Code
manifest (.claude-plugin/plugin.json) and a Codex manifest (plugin.json)
that agree on its name, version, description, author and licence, and its
own LICENSE file, because each plugin is installed on its own. Each skill
has a SKILL.md whose name is its folder's and an agents/openai.yaml for
Codex; a skill that Claude Code runs only by name (disable-model-invocation)
is also run only by name in Codex. Skill names are unique across the
marketplace. A plugin's SOURCE.md,
if it has one, lists vendored files with their Git blob hashes, and each file
must still match.

Prints every problem found and exits 1 if there is any, otherwise 0.
"""

import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SHARED = ("name", "version", "description", "author", "license")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
SOURCE_ROW = re.compile(r"^\| `([^`]+)` \| `([0-9a-f]{40})` \|$")
EXPLICIT_ONLY = re.compile(
    r"^policy:[ \t]*\n(?:[ \t]*(?:#.*)?\n|[ \t]+.*\n)*?[ \t]+allow_implicit_invocation:[ \t]*false[ \t]*(?:#.*)?$", re.M
)
TABLE_RULE = re.compile(r"\|[\s:|-]+\|")


def load(path, problems):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        problems.append(f"{path.relative_to(ROOT)}: {error}")
        return {}


def frontmatter(path):
    """Return the top-level `key: value` pairs of a Markdown file's front matter."""
    match = FRONTMATTER.match(path.read_text(encoding="utf-8"))
    if not match:
        return {}
    pairs = (line.split(":", 1) for line in match.group(1).splitlines() if re.match(r"^[a-z-]+:", line))
    return {key: value.strip().strip("\"'") for key, value in pairs}


def blob_hash(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def check_marketplaces(plugins, problems):
    claude = load(ROOT / ".claude-plugin/marketplace.json", problems)
    codex = load(ROOT / ".agents/plugins/marketplace.json", problems)
    if claude.get("name") != codex.get("name"):
        problems.append(f"the marketplaces have different names: {claude.get('name')!r} and {codex.get('name')!r}")
    listed = {}
    for client, marketplace in (("Claude Code", claude), ("Codex", codex)):
        names = [entry.get("name") for entry in marketplace.get("plugins", [])]
        if len(names) != len(set(names)):
            problems.append(f"{client} marketplace lists a plugin more than once")
        entries = listed[client] = {entry.get("name"): entry for entry in marketplace.get("plugins", [])}
        if set(entries) != set(plugins):
            problems.append(f"{client} marketplace lists {sorted(entries)}, but plugins/ holds {sorted(plugins)}")
    for name, entry in listed["Claude Code"].items():
        manifest = plugins.get(name, {})
        if entry.get("source") != f"./plugins/{name}":
            problems.append(f"Claude Code marketplace: {name} has source {entry.get('source')!r}")
        for key in ("version", "description"):
            if entry.get(key) != manifest.get(key):
                problems.append(f"Claude Code marketplace: {name}'s {key} differs from its plugin.json")
    for name, entry in listed["Codex"].items():
        if entry.get("source") != {"source": "local", "path": f"./plugins/{name}"}:
            problems.append(f"Codex marketplace: {name} has source {entry.get('source')!r}")
        if entry.get("category") != codex_interface(name).get("category"):
            problems.append(f"Codex marketplace: {name}'s category differs from its plugin.json")


def codex_interface(name):
    """Return the Codex interface block of a plugin's plugin.json, or {}."""
    try:
        manifest = json.loads((ROOT / "plugins" / name / "plugin.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(manifest, dict):
        return {}
    interface = ((manifest.get("extensions") or {}).get("com.openai") or {}).get("interface")
    return interface if isinstance(interface, dict) else {}


def check_plugin(folder, problems):
    """Check one plugin; return its Claude Code manifest and its skill names."""
    name = folder.name
    claude = load(folder / ".claude-plugin/plugin.json", problems)
    codex = load(folder / "plugin.json", problems)
    if claude.get("name") != name:
        problems.append(f"{name}: .claude-plugin/plugin.json names it {claude.get('name')!r}")
    if not claude.get("license"):
        problems.append(f"{name}: no licence in .claude-plugin/plugin.json")
    if not (folder / "LICENSE").is_file():
        problems.append(f"{name}: no LICENSE file, which an installed plugin needs")
    for key in SHARED:
        if claude.get(key) != codex.get(key):
            problems.append(f"{name}: the two manifests differ on {key}")
    if codex_interface(name).get("longDescription") != claude.get("description"):
        problems.append(f"{name}: plugin.json's longDescription differs from its description")

    skills = sorted(path for path in folder.glob("skills/*") if path.is_dir())
    if not skills:
        problems.append(f"{name}: no skills")
    for skill in skills:
        if not (skill / "SKILL.md").is_file():
            problems.append(f"{name}: skills/{skill.name} has no SKILL.md")
            continue
        meta = frontmatter(skill / "SKILL.md")
        if meta.get("name") != skill.name:
            problems.append(f"{name}: skills/{skill.name}/SKILL.md names it {meta.get('name')!r}")
        if not meta.get("description"):
            problems.append(f"{name}: skills/{skill.name}/SKILL.md has no description")
        codex_meta = skill / "agents/openai.yaml"
        if not codex_meta.is_file():
            problems.append(f"{name}: skills/{skill.name} has no agents/openai.yaml")
        elif meta.get("disable-model-invocation") == "true" and not EXPLICIT_ONLY.search(codex_meta.read_text(encoding="utf-8")):
            problems.append(f"{name}: skills/{skill.name} runs only by name in Claude Code but not in Codex")
    for agent in sorted(folder.glob("agents/*.md")):
        agent_name = frontmatter(agent).get("name")
        if agent_name != agent.stem:
            problems.append(f"{name}: agents/{agent.name} names it {agent_name!r}")

    source = folder / "SOURCE.md"
    if source.is_file():
        rows, in_table = [], False
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            if not line.startswith("|"):
                in_table = False
            elif TABLE_RULE.fullmatch(line):
                in_table = True
            elif in_table:
                row = SOURCE_ROW.match(line)
                if row:
                    rows.append(row.groups())
                else:
                    problems.append(f"{name}: SOURCE.md line {number} is not | `file` | `40-character blob hash` |")
        if not rows:
            problems.append(f"{name}: SOURCE.md lists no vendored files")
        for relative, expected in rows:
            vendored = folder / relative
            if not vendored.is_file():
                problems.append(f"{name}: SOURCE.md lists {relative}, which is missing")
            elif blob_hash(vendored) != expected:
                problems.append(f"{name}: {relative} no longer matches upstream; replace it rather than edit it")
    return claude, [skill.name for skill in skills]


def main():
    problems = []
    plugins, owners = {}, {}
    for folder in sorted(path for path in (ROOT / "plugins").iterdir() if path.is_dir()):
        plugins[folder.name], skills = check_plugin(folder, problems)
        for skill in skills:
            if skill in owners:
                problems.append(f"skill {skill} is in both {owners[skill]} and {folder.name}")
            owners[skill] = folder.name
    check_marketplaces(plugins, problems)
    for problem in problems:
        print(problem)
    print(f"{len(plugins)} plugins, {len(owners)} skills, {len(problems)} problems.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
