# Effect AF sources

[withakay wrote these skills](https://github.com/withakay/agent-skills/pull/2) (originally added in [PR #1](https://github.com/withakay/agent-skills/pull/1)) and authorised their distribution here under the [MIT licence](LICENSE).

The base revision is [`bbfb134e0e62fe7ce40ba8482075ef78acebac00`](https://github.com/withakay/agent-skills/tree/bbfb134e0e62fe7ce40ba8482075ef78acebac00/skills). Compare all three skill directories against that revision before updating. These files match upstream byte for byte.

| File | Git blob |
| --- | --- |
| `skills/effect-af/SKILL.md` | `a6700761eecd51690f9dde35b9843ee5177bd189` |
| `skills/effect-af/agents/openai.yaml` | `d7c5000b53ac7e3b4b852051360b0c03af26bd02` |
| `skills/effect-af/references/effect-v4-patterns.md` | `8d1c12d544b666c832a4fa087e60b989aa2869c1` |
| `skills/effect-af-code-quality-review/agents/openai.yaml` | `682f3bc16eb349d21da8e1a187812362834fc68a` |
| `skills/effect-af-code-quality-review/references/alchemy-toolchain-rules.md` | `6e368fca977ee392788bef87408e04ff1d7e0fc5` |
| `skills/effect-project-template/agents/openai.yaml` | `03bd2cea242c37980916a37327f5953bb1eb19c0` |
| `skills/effect-project-template/assets/AGENTS.md.template` | `0b6ad2898139ba3043cc34e0ca2c41e2f13428a6` |
| `skills/effect-project-template/assets/Makefile.template` | `0ed4f9d953b44557222ed18ef42b55812ca0a25a` |
| `skills/effect-project-template/assets/architecture-overrides.ts.template` | `ae4ba5e79fb74042356e8c752d0aa41b3df71e1d` |
| `skills/effect-project-template/assets/architecture-policy.json.template` | `5e3bc9cd38439e4ffa5b1926edfdbfc710e7a8c2` |
| `skills/effect-project-template/assets/architecture.test.ts.template` | `94508c048c4fa3a67c1e897e7c3a14cbd1dfca0d` |
| `skills/effect-project-template/assets/bunfig.toml.template` | `abfff45369656cfbfa0a83d1df3c974cabf4dc5c` |
| `skills/effect-project-template/assets/effect-af-oxlint-plugin.ts.template` | `f7fa8591e11028c0470698996c70082b5957dbf1` |
| `skills/effect-project-template/assets/effect-fence.test.ts.template` | `bc2d5fda1ad317afc185b2276beca24befe1805f` |
| `skills/effect-project-template/assets/effect-source.ts.template` | `66f698d167ac542d4e9c195c706c74cead942993` |
| `skills/effect-project-template/assets/github-arbitre.yaml.template` | `73ae902ed83ccf1019abe64f708205345e27dc4d` |
| `skills/effect-project-template/assets/github-check.yml.template` | `ff41936f178c832ad183b4e83e31592d264401ec` |
| `skills/effect-project-template/assets/github-dependabot.yml.template` | `b0020a0bcf42c76c50d0573265d07b9a88a0a4db` |
| `skills/effect-project-template/assets/gitignore.template` | `3730271268e29ac43b30e24241ee9c7e80f84660` |
| `skills/effect-project-template/assets/gitleaks.toml.template` | `5474857313550fc4833978cc61bcf25990440a3d` |
| `skills/effect-project-template/assets/mise.toml.template` | `35a35b83e53ce06244204834538e0fb2e99b8497` |
| `skills/effect-project-template/assets/oxfmt.config.ts.template` | `4c504f013b0268587d256187b3267d899ac97115` |
| `skills/effect-project-template/assets/oxlint.config.ts.template` | `3a64011fd30e01ca200976c545cf46261397308f` |
| `skills/effect-project-template/assets/package.json.template` | `e5614f7eee6dd26bfbbefab85c1a123fe5cd3c91` |
| `skills/effect-project-template/assets/pre-push-main.sh.template` | `bf01974e9a933cdc9d34a05cc839501a77d5e6cd` |
| `skills/effect-project-template/assets/prek.toml.template` | `cae660d5a6ae1e82ed3cfc484d3f4b5ccdadef44` |
| `skills/effect-project-template/assets/tsconfig.json.template` | `cf0796eb777ac464ae13ae9d9b3f1bb92aa70a0e` |
| `skills/effect-project-template/assets/tsconfig.tools.json.template` | `2c7310d71b0ad68969a41c9db4d609b9214ff4be` |
| `skills/effect-project-template/references/effect-architecture.md` | `60917b4b9ae489ec68f16c8de623045cae67329f` |
| `skills/effect-project-template/references/project-contract.md` | `8a4e6b56104cc71b28051de1fc257377e9132f7e` |
| `skills/effect-project-template/references/toolchain-and-gates.md` | `70e3a0925082fc46cc63861ea9abde3a56ee3091` |

## AICD changes

- [Review instructions](skills/effect-af-code-quality-review/SKILL.md) keep review-only requests read-only and instruct agents to use the repository's existing check scripts.
- [Project template instructions](skills/effect-project-template/SKILL.md) omit the reference to an internal non-public template skill from the trigger description.

Preserve these changes when updating until upstream covers them. The marketplace manifests and licence file belong to this distribution.
