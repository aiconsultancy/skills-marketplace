---
name: ask-astra
description: Consult GPT Astra at xhigh effort for a second opinion on the most difficult questions and complex architectural decisions, or when a consequential problem is still unresolved after a Sol or Opus second opinion. For ordinary difficult questions, fixes shown to be incorrect and failed deployments, use ask-sol or ask-opus instead. In Codex it uses an Astra sub-agent; in Claude Code, the Codex CLI.
---

# Ask Astra

GPT Astra is the heavier of the two OpenAI models this plugin consults. Reserve it for the most difficult questions: complex architectural or design decisions with lasting consequences, and consequential problems that are still unresolved after careful investigation and a second opinion from `ask-sol` or `ask-opus`. For an ordinary difficult question, a fix shown to be incorrect, or a failed deployment, use `ask-sol` or `ask-opus` first. Honour explicit requests to ask Astra. Never use it for trivial questions, mechanical edits or routine successful work. Always consult Astra at xhigh effort.

Astra always means the newest Astra model available. Codex has no alias for it, so choose it when you consult: the `-astra` model with the highest version number that Codex offers. No model version is written down here. A newly released model may need a newer Codex CLI.

The active agent owns the answer, implementation, verification and any deployment. This consultation does not replace required repository reviews or authorise additional changes or external actions.

## Choose the route

- **Codex:** consult Astra through a sub-agent, as described in [Consult through a sub-agent](#consult-through-a-sub-agent). This works even when your own session runs on Astra: the sub-agent starts with only the evidence you give it, so it takes a second look without your conversation's assumptions.
- **Claude Code:** consult Astra through the Codex CLI. Read [references/codex-cli.md](references/codex-cli.md) before the first consultation in a session, and follow it. If repository guidance forbids calling another vendor's CLI, do not use this route; report why instead.

A model from the other provider gives the most independent view. A sub-agent from your own provider is quicker to reach and needs no second CLI. Choose by what the question needs, and honour the user's choice.

## Prepare the consultation

Gather enough current evidence to let Astra challenge the diagnosis rather than endorse it:

- The user's objective, constraints and precise question or decision.
- Relevant code or documentation excerpts and their repo-relative paths.
- Observed behaviour, exact sanitised errors and relevant test or deployment output.
- Previous attempts, expected versus actual results, and what disproved the earlier solution.
- Your current hypothesis, clearly labelled, alternatives considered and remaining uncertainty.

Send only necessary task-scoped content covered by the user's authorisation. Exclude credentials, secrets, personal data and unrelated files; respect repository restrictions on untracked content. The consultant does not see your conversation. On the CLI route it cannot read files or run commands either, so put inspected excerpts in the prompt. A sub-agent can read the repository, so also give it the repo-relative paths to start from, but still include the errors, output and history that only you have seen.

Ask Astra to identify unsupported assumptions, weigh competing explanations, explain its recommendation, and propose the smallest useful checks that would distinguish them. For a failed deployment, request the likely failure mechanism, preflight checks and a revised retry plan, including conditions under which another attempt should stop. For a design or architectural decision, ask it to weigh the options against the stated constraints and name the trade-offs and the risks that would be hardest to reverse. State that it is advising only, must not change anything, and must identify missing evidence instead of claiming to have inspected or tested anything it has not.

## Consult through a sub-agent

Call `spawn_agent` once, with:

- `model` set to the newest Astra model that `spawn_agent` offers: among the model overrides whose slug ends in `-astra`, the one with the highest version number, such as `gpt-6.2-astra` rather than `gpt-6-astra`;
- `reasoning_effort` set to `"xhigh"`;
- `fork_turns` set to `"none"`, because Codex rejects model and effort overrides on a sub-agent that forks the whole conversation, and the consultant should work from your evidence rather than your conversation;
- the prepared consultation as its task.

This skill explicitly asks for one sub-agent on that model and effort, which is what Codex requires before you set `model` or `reasoning_effort`. Tell the sub-agent in its task that it is a consultant giving advice only. It may read files and run read-only inspection commands, but must not create, edit or delete files, run commands that change anything, use skills, or spawn agents. Wait for its final answer, and say which model you consulted when you report the advice.

If `spawn_agent` is not available in this session, or it offers no `-astra` model as an override, consult through the Codex CLI instead, as described in [references/codex-cli.md](references/codex-cli.md). That route runs a separate, read-only Codex process.

## If the consultation fails

Report that Astra could not be consulted and why, for example that it is unavailable, not signed in, usage-limited or rejected the model. Do not loop on the same failure or imply that a second opinion was obtained.

If Astra is unavailable or usage-limited, consult Sol with `ask-sol` at xhigh effort; the two models have separate limits. Otherwise continue useful authorised investigation.

## Use the advice

Treat Astra's conclusions as hypotheses. Verify material claims against current evidence and run the discriminating checks before accepting a changed diagnosis. Explain briefly which advice you adopted or rejected and why.

Before retrying a failed deployment, establish what changed in the diagnosis, configuration or external state and check the relevant preconditions. Advice alone does not justify repeating an unchanged failed attempt or expand deployment authorisation. If the same failure recurs without new evidence, stop deployment retries and investigate; a focused follow-up consultation can include the new evidence. Each consultation starts fresh, so give a follow-up the relevant previous advice explicitly.
