# AICD skills marketplace

Open-source agent skills for Claude Code and Codex, packaged as plugins.

## Install

Add the marketplace once, then install the plugins you want.

Claude Code:

```bash
claude plugin marketplace add aiconsultancy/skills-marketplace
claude plugin install second-opinion@aicd-skills
```

Codex:

```bash
codex plugin marketplace add aiconsultancy/skills-marketplace
codex plugin add second-opinion@aicd-skills
```

Replace `second-opinion` with any plugin below. In Claude Code, `/plugin` also lists them.

## Plugins

| Plugin | Skills | What it does |
| --- | --- | --- |
| [`second-opinion`](plugins/second-opinion) | `ask-opus`, `ask-sol`, `ask-fable`, `ask-astra`, `rubber-duck` | Gets a second opinion from the newest Claude Opus or GPT Sol model, or from Claude Fable or GPT Astra for the hardest questions. `rubber-duck` talks a plan through before you commit to it. |
| [`opus-code-review`](plugins/opus-code-review) | `opus-code-review` | Runs a read-only Claude Opus review of a branch or pull request. |
| [`thermo-nuclear-skills`](plugins/thermo-nuclear-skills) | [`thermo-nuclear-review`](plugins/thermo-nuclear-skills/skills/thermo-nuclear-review/SKILL.md) and three specialists | Reviews security, correctness and maintainability. Optimises test suites only on request. |
| [`technical-doc-writer`](plugins/technical-doc-writer) | `technical-doc-writer` | Writes short, complete technical docs, with every claim checked against the code. |
| [`effect`](plugins/effect) | `effect-ts`, `effect-v3-to-v4` | Effect's own skills: set up the Effect TypeScript library, or migrate from v3 to v4. |
| [`effect-af`](plugins/effect-af) | [`effect-af`](plugins/effect-af/skills/effect-af/SKILL.md), [`effect-af-code-quality-review`](plugins/effect-af/skills/effect-af-code-quality-review/SKILL.md), [`effect-project-template`](plugins/effect-af/skills/effect-project-template/SKILL.md) | Scaffold, write and review Effect 4 projects, services, error handling, resource lifetimes and lint rules. |

`effect-v3-to-v4` runs only when you ask for it by name.

### Thermo-nuclear skills

If you installed `thermo-nuclear-reviews` or `test-suite-optimisation`, remove
those plugins and install `thermo-nuclear-skills`. Update any automation that
used `thermo-nuclear-review` for security alone to use the first specialist below.

Ask for a thermo-nuclear review to run both reviews. Only the router can
start automatically. You can also select a specialist by name:

- `thermo-nuclear-security-and-correctness-review` checks for bugs, regressions and security defects.
- `thermo-nuclear-code-quality-review` checks structure and maintainability.
- `thermo-nuclear-test-suite-optimisation` targets a 50% reduction in elapsed time and CPU use while preserving fault detection.

`second-opinion` and `opus-code-review` can call the other vendor's command-line tool, so a skill that consults Claude from Codex needs the Claude Code CLI, signed in, and one that consults GPT from Claude Code needs the Codex CLI. The skills check this and tell you what is missing.

## Licence

[MIT](LICENSE). The [Cursor review instructions](plugins/thermo-nuclear-skills/SOURCE.md) and [Effect skills](plugins/effect/SOURCE.md) retain their upstream MIT licences.

[Effect AF](plugins/effect-af/SOURCE.md) adapts [withakay’s skills](https://github.com/withakay/agent-skills) under the [MIT licence](plugins/effect-af/LICENSE).

## Contributing

See [AGENTS.md](AGENTS.md).
