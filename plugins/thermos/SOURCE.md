# Source

These files are vendored unchanged from the `thermos` plugin in Cursor's plugins repository, under Cursor's MIT licence (`LICENSE`, Copyright (c) 2026 Cursor). Do not edit them: to update, replace them with newer upstream copies and update this table.

- Upstream: <https://github.com/cursor/plugins/tree/dc415439eebed0cd8fddb11e896dee43bce9d8b0/thermos>
- Commit: `dc415439eebed0cd8fddb11e896dee43bce9d8b0`

| File | Git blob |
| --- | --- |
| `LICENSE` | `ca2bba771cd39dbef6acf96b52481133983451f3` |
| `agents/thermo-nuclear-code-quality-review-subagent.md` | `08ccbaa97324cd0185b37315ab8cdcc380097c1a` |
| `agents/thermo-nuclear-review-subagent.md` | `0253a283a4917122bb2f4888354558c348bf4d85` |
| `skills/thermo-nuclear-code-quality-review/SKILL.md` | `ac76a2bc88bb2d895e83ab1788aa584a82346cfc` |
| `skills/thermo-nuclear-review/SKILL.md` | `1aa5dfd03bc75bc9d0b250fa9a31826cb2a32cb4` |
| `skills/thermos/SKILL.md` | `e7aeeafd1ed4200f4f6481136d3c3a92dc993011` |

Everything else in this plugin is ours: the manifests (`plugin.json`, `.claude-plugin/plugin.json`), this file and each skill's `agents/openai.yaml`. Cursor's README and logo are left out because they describe installing in Cursor.

The skills set `disable-model-invocation: true`, which Claude Code enforces. Each `agents/openai.yaml` sets the Codex equivalent, `allow_implicit_invocation: false`. Run them by name.
