# Source

These files are vendored unchanged from the `thermos` plugin in Cursor's plugins repository, under Cursor's MIT licence (`LICENSE`, Copyright (c) 2026 Cursor). Do not edit them: to update, replace them with newer upstream copies and update this table.

- Upstream: <https://github.com/cursor/plugins/tree/dc415439eebed0cd8fddb11e896dee43bce9d8b0/thermos>
- Commit: `dc415439eebed0cd8fddb11e896dee43bce9d8b0`

| File | Git blob |
| --- | --- |
| `LICENSE` | `ca2bba771cd39dbef6acf96b52481133983451f3` |
| `skills/thermo-nuclear-code-quality-review/SKILL.md` | `ac76a2bc88bb2d895e83ab1788aa584a82346cfc` |
| `skills/thermo-nuclear-review/SKILL.md` | `1aa5dfd03bc75bc9d0b250fa9a31826cb2a32cb4` |

Everything else in this plugin is ours: the manifests (`plugin.json`, `.claude-plugin/plugin.json`), this file and each skill's `agents/openai.yaml`.

Left out: Cursor's README and logo, which describe installing in Cursor, and the plugin's `thermos` skill with its two subagents. `thermos` runs both reviews by having each subagent load its review skill, but the review skills run only by name, so Claude Code refuses to load them that way, and Codex does not load a plugin's subagents.

The review skills set `disable-model-invocation: true`, which Claude Code enforces. Each `agents/openai.yaml` sets the Codex equivalent, `allow_implicit_invocation: false`. Run them by name.
