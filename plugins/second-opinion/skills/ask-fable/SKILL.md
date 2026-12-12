---
name: ask-fable
description: Consult Claude Fable at xhigh effort for a second opinion on the most difficult questions and complex architectural decisions, or when a consequential problem is still unresolved after an Opus or Sol second opinion. For ordinary difficult questions, fixes shown to be incorrect and failed deployments, use ask-opus or ask-sol instead. In Claude Code it uses a Fable sub-agent; in Codex, the Claude Code CLI.
---

# Ask Fable

Claude Fable is the heaviest Claude model. Reserve it for the most difficult questions: complex architectural or design decisions with lasting consequences, and consequential problems that are still unresolved after careful investigation and a second opinion from `ask-opus` or `ask-sol`. For an ordinary difficult question, a fix shown to be incorrect, or a failed deployment, use `ask-opus` or `ask-sol` first. Honour explicit requests to ask Fable. Never use it for trivial questions, mechanical edits or routine successful work. Always consult Fable at xhigh effort.

Fable always means the newest Fable model available: Claude Code's `fable` alias resolves to the newest one it knows, so no model version is written down here. A newly released model may need a newer Claude Code.

The active agent owns the answer, implementation, verification and any deployment. This consultation does not replace required repository reviews or authorise additional changes or external actions.

## Choose the route

- **Claude Code:** consult Fable through a sub-agent, as described in [Consult through a sub-agent](#consult-through-a-sub-agent). This works even when your own session runs on Fable: the sub-agent starts with only the evidence you give it, so it takes a second look without your conversation's assumptions.
- **Codex:** consult Fable through the Claude Code CLI. Read [references/claude-cli.md](references/claude-cli.md) before the first consultation in a session, and follow it. If repository guidance forbids calling another vendor's CLI, do not use this route; report why instead.

A model from the other provider gives the most independent view. A sub-agent from your own provider is quicker to reach and needs no second CLI. Choose by what the question needs, and honour the user's choice.

## Prepare the consultation

Gather enough current evidence to let Fable challenge the diagnosis rather than endorse it:

- The user's objective, constraints and precise question or decision.
- Relevant code or documentation excerpts and their repo-relative paths.
- Observed behaviour, exact sanitised errors and relevant test or deployment output.
- Previous attempts, expected versus actual results, and what disproved the earlier solution.
- Your current hypothesis, clearly labelled, alternatives considered and remaining uncertainty.

Send only necessary task-scoped content covered by the user's authorisation. Exclude credentials, secrets, personal data and unrelated files; respect repository restrictions on untracked content. The consultant does not see your conversation. On the CLI route it cannot read files or run commands either, so put inspected excerpts in the prompt. A sub-agent can read the repository, so also give it the repo-relative paths to start from, but still include the errors, output and history that only you have seen.

Ask Fable to identify unsupported assumptions, weigh competing explanations, explain its recommendation, and propose the smallest useful checks that would distinguish them. For a failed deployment, request the likely failure mechanism, preflight checks and a revised retry plan, including conditions under which another attempt should stop. For a design or architectural decision, ask it to weigh the options against the stated constraints and name the trade-offs and the risks that would be hardest to reverse. State that it is advising only, must not change anything, and must identify missing evidence instead of claiming to have inspected or tested anything it has not.

## Consult through a sub-agent

Spawn exactly one `fable-consultant` sub-agent, which this plugin provides; Claude Code may list it as `second-opinion:fable-consultant`. It runs on the `fable` alias, so Claude Code uses the newest Fable model it knows, and it can only read: it has `Read`, `Grep` and `Glob`, and no tool to edit files, run commands, invoke skills or delegate. Set the spawn's effort to `xhigh`. Give it the prepared consultation as its whole task, and wait for its answer.

If `fable-consultant` is not available in this session, spawn one general-purpose sub-agent instead, with model `fable` and the same effort. Tell it in the task that it is a consultant giving advice only and must not edit files, run commands that change anything, invoke skills or spawn agents.

If this session cannot spawn sub-agents at all, for example because it is itself a sub-agent, consult through the Claude Code CLI instead, as described in [references/claude-cli.md](references/claude-cli.md).

## If the consultation fails

Report that Fable could not be consulted and why, for example that it is unavailable, not signed in, usage-limited or rejected the model. Do not loop on the same failure or imply that a second opinion was obtained.

If Fable is unavailable or usage-limited, consult Opus with `ask-opus` at xhigh effort; the two models have separate limits. Otherwise continue useful authorised investigation.

## Use the advice

Treat Fable's conclusions as hypotheses. Verify material claims against current evidence and run the discriminating checks before accepting a changed diagnosis. Explain briefly which advice you adopted or rejected and why.

Before retrying a failed deployment, establish what changed in the diagnosis, configuration or external state and check the relevant preconditions. Advice alone does not justify repeating an unchanged failed attempt or expand deployment authorisation. If the same failure recurs without new evidence, stop deployment retries and investigate; a focused follow-up consultation can include the new evidence. Each consultation starts fresh, so give a follow-up the relevant previous advice explicitly.
