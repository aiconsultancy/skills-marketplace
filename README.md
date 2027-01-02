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
| [`thermo-nuclear-reviews`](plugins/thermo-nuclear-reviews) | `run-reviews`, `defect-review`, `thermo-nuclear-review`, `thermo-nuclear-code-quality-review`, `thermo-nuclear-test-review` | Independent reviews of a branch: defects, security and correctness, dead or over-engineered code, and tests. `run-reviews` runs them all with fresh Claude and GPT reviewers. Based on Cursor's strict reviews. |
| [`test-suite-optimisation`](plugins/test-suite-optimisation) | [`thermo-nuclear-test-suite-optimisation`](plugins/test-suite-optimisation/skills/thermo-nuclear-test-suite-optimisation/SKILL.md) | Targets a 50% cut in elapsed time and CPU use. Checks that faster tests still catch the same regressions. |
| [`technical-doc-writer`](plugins/technical-doc-writer) | `technical-doc-writer` | Writes short, complete technical docs, with every claim checked against the code. |
| [`effect`](plugins/effect) | `effect-ts`, `effect-v3-to-v4` | Effect's own skills: set up the Effect TypeScript library, or migrate from v3 to v4. |
| [`effect-af`](plugins/effect-af) | [`effect-af`](plugins/effect-af/skills/effect-af/SKILL.md), [`effect-af-code-quality-review`](plugins/effect-af/skills/effect-af-code-quality-review/SKILL.md), [`effect-project-template`](plugins/effect-af/skills/effect-project-template/SKILL.md) | Scaffold, write and review Effect 4 projects, services, error handling, resource lifetimes and lint rules. |

`effect-v3-to-v4` and the four reviews in `thermo-nuclear-reviews` run only when you ask for them by name. Start each review in a fresh session, not the one that wrote the change. `run-reviews` does that for you.

`second-opinion` and `opus-code-review` can call the other vendor's command-line tool, so a skill that consults Claude from Codex needs the Claude Code CLI, signed in, and one that consults GPT from Claude Code needs the Codex CLI. Those skills check this and tell you what is missing. `run-reviews` needs the tool of each model it runs.

## Licence

[MIT](LICENSE). The `thermo-nuclear-reviews` and `effect` plugins hold files vendored from [Cursor](https://github.com/cursor/plugins) and [Effect](https://github.com/Effect-TS/skills) under their own MIT licences: see each plugin's `LICENSE` and `SOURCE.md`.

[Effect AF](plugins/effect-af/SOURCE.md) adapts [withakay’s skills](https://github.com/withakay/agent-skills) under the [MIT licence](plugins/effect-af/LICENSE).

## Contributing

See [AGENTS.md](AGENTS.md).
