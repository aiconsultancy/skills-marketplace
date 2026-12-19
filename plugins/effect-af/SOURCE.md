# Effect AF sources

[withakay wrote both skills](https://github.com/withakay/agent-skills/pull/1) and authorised their distribution here under the [MIT licence](LICENSE).

The base revision is [`a67ea34c2478403aa837b15e51388f0362a18293`](https://github.com/withakay/agent-skills/tree/a67ea34c2478403aa837b15e51388f0362a18293/skills). Compare both skill directories against that revision before updating. These files match upstream byte for byte.

| File | Git blob |
| --- | --- |
| `skills/effect-af-code-quality-review/agents/openai.yaml` | `682f3bc16eb349d21da8e1a187812362834fc68a` |
| `skills/effect-af/SKILL.md` | `09feb4bf6f1cda59ed6b01c31e6c86125f9e3940` |
| `skills/effect-af/agents/openai.yaml` | `d7c5000b53ac7e3b4b852051360b0c03af26bd02` |

## AICD changes

- [Review instructions](skills/effect-af-code-quality-review/SKILL.md) keep review-only requests read-only and use the secure UUID service.
- [Toolchain guide](skills/effect-af-code-quality-review/references/alchemy-toolchain-rules.md) records the tested tool versions and distinguishes UUID generation from ordinary randomness.
- [Effect patterns](skills/effect-af/references/effect-v4-patterns.md) bound the retry examples to four retries.

Preserve these changes when updating until upstream covers them. The marketplace manifests and licence file belong to this distribution.
