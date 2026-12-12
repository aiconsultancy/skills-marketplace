---
name: ask-opus
description: Consult Claude Opus at high effort, or xhigh for a very complicated question, for a warranted second opinion on difficult questions, a fix shown to be incorrect, or a failed deployment before retrying. Also use when Fable is unavailable or usage-limited. In Claude Code it uses an Opus sub-agent; in Codex, the Claude Code CLI. Skip trivial questions and routine successful work.
---

# Ask Opus

Consult Claude Opus proactively for difficult questions with consequential uncertainty, when a supposedly solved problem proves incorrect, and after a deployment attempt fails before attempting the next deployment. Do not wait for repeated failures. Skip trivial questions, mechanical edits and routine successful work. Honour explicit requests to ask Opus.

Opus is the everyday second opinion. `ask-fable` and `ask-astra` are reserved for the most difficult questions and complex architectural decisions. Consult Opus at high effort, or at xhigh when the question is very complicated: many interacting parts, subtle failure modes, or a decision that is expensive to reverse. Also use Opus at xhigh when Fable is unavailable or usage-limited.

Opus always means the newest Opus model available: Claude Code's `opus` alias resolves to the newest one it knows, so no model version is written down here. A newly released model may need a newer Claude Code.

The active agent owns the answer, implementation, verification and any deployment. This consultation does not replace required repository reviews or authorise additional changes or external actions.

## Choose the route

- **Claude Code:** consult Opus through a sub-agent, as described in [Consult through a sub-agent](#consult-through-a-sub-agent). This works even when your own session runs on Opus: the sub-agent starts with only the evidence you give it, so it takes a second look without your conversation's assumptions.
- **Codex:** consult Opus through the Claude Code CLI. Read [references/claude-cli.md](references/claude-cli.md) before the first consultation in a session, and follow it. If repository guidance forbids calling another vendor's CLI, do not use this route; report why instead.

A model from the other provider gives the most independent view. A sub-agent from your own provider is quicker to reach and needs no second CLI. Choose by what the question needs, and honour the user's choice.

## Prepare the consultation

Gather enough current evidence to let Opus challenge the diagnosis rather than endorse it:

- The user's objective, constraints and precise question or decision.
- Relevant code or documentation excerpts and their repo-relative paths.
- Observed behaviour, exact sanitised errors and relevant test or deployment output.
- Previous attempts, expected versus actual results, and what disproved the earlier solution.
- Your current hypothesis, clearly labelled, alternatives considered and remaining uncertainty.

Send only necessary task-scoped content covered by the user's authorisation. Exclude credentials, secrets, personal data and unrelated files; respect repository restrictions on untracked content. The consultant does not see your conversation. On the CLI route it cannot read files or run commands either, so put inspected excerpts in the prompt. A sub-agent can read the repository, so also give it the repo-relative paths to start from, but still include the errors, output and history that only you have seen.

Ask Opus to identify unsupported assumptions, weigh competing explanations, explain its recommendation, and propose the smallest useful checks that would distinguish them. For a failed deployment, request the likely failure mechanism, preflight checks and a revised retry plan, including conditions under which another attempt should stop. For a design or architectural decision, ask it to weigh the options against the stated constraints and name the trade-offs and the risks that would be hardest to reverse. State that it is advising only, must not change anything, and must identify missing evidence instead of claiming to have inspected or tested anything it has not.

## Consult through a sub-agent

Spawn exactly one `opus-consultant` sub-agent, which this plugin provides; Claude Code may list it as `second-opinion:opus-consultant`. It runs on the `opus` alias, so Claude Code uses the newest Opus model it knows, and it can only read: it has `Read`, `Grep` and `Glob`, and no tool to edit files, run commands, invoke skills or delegate. Set the spawn's effort to `high`, or `xhigh` for a very complicated question. Give it the prepared consultation as its whole task, and wait for its answer.

If `opus-consultant` is not available in this session, spawn one general-purpose sub-agent instead, with model `opus` and the same effort. Tell it in the task that it is a consultant giving advice only and must not edit files, run commands that change anything, invoke skills or spawn agents.

If this session cannot spawn sub-agents at all, for example because it is itself a sub-agent, consult through the Claude Code CLI instead, as described in [references/claude-cli.md](references/claude-cli.md).

## If the consultation fails

Report that Opus could not be consulted and why, for example that it is unavailable, not signed in, usage-limited or rejected the model. Do not loop on the same failure or imply that a second opinion was obtained.

If Opus is unavailable or usage-limited, consider `ask-sol`, which consults the other provider. Use `ask-fable` only if the question meets its bar. Otherwise continue useful authorised investigation.

## Use the advice

Treat Opus's conclusions as hypotheses. Verify material claims against current evidence and run the discriminating checks before accepting a changed diagnosis. Explain briefly which advice you adopted or rejected and why.

Before retrying a failed deployment, establish what changed in the diagnosis, configuration or external state and check the relevant preconditions. Advice alone does not justify repeating an unchanged failed attempt or expand deployment authorisation. If the same failure recurs without new evidence, stop deployment retries and investigate; a focused follow-up consultation can include the new evidence. Each consultation starts fresh, so give a follow-up the relevant previous advice explicitly.

If a consequential problem is still unresolved after this consultation, or turns out to be a complex architectural decision, escalate to `ask-fable` or `ask-astra` with the new evidence and this advice.
