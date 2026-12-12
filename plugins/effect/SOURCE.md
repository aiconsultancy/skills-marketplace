# Source

These files are vendored unchanged from Effect's skills repository, under its MIT licence (`LICENSE`). Do not edit them: to update, replace them with newer upstream copies and update this table.

- Upstream: <https://github.com/Effect-TS/skills/tree/155c50c911f9c99c294ef8a4461981c5bbe6453e>
- Commit: `155c50c911f9c99c294ef8a4461981c5bbe6453e`

| File | Git blob |
| --- | --- |
| `LICENSE` | `be1f5c14c7b3bc63d9ae786dca566728999d3808` |
| `skills/effect-ts/SKILL.md` | `7380560a17f0eedd83e1cf1e93d31bffb15a0f43` |
| `skills/effect-v3-to-v4/SKILL.md` | `dc3016d9d9795aa3ccfaae7371076cf53c2e71fb` |

Everything else in this plugin is ours: the manifests (`plugin.json`, `.claude-plugin/plugin.json`), this file and each skill's `agents/openai.yaml`.

`effect-v3-to-v4` sets `disable-model-invocation: true`, which Claude Code enforces; its `agents/openai.yaml` sets the Codex equivalent. Run it by name.
