---
name: ask-sol
description: Consult GPT Sol at high effort, or xhigh for a very complicated question, for a warranted second opinion on difficult questions, a fix shown to be incorrect, or a failed deployment before retrying. Also use when Astra is unavailable or usage-limited. In Codex it uses a Sol sub-agent; in Claude Code, the Codex CLI. Skip trivial questions and routine successful work.
---

# Ask Sol

Consult GPT Sol proactively for difficult questions with consequential uncertainty, when a supposedly solved problem proves incorrect, and after a deployment attempt fails before attempting the next deployment. Do not wait for repeated failures. Skip trivial questions, mechanical edits and routine successful work. Honour explicit requests to ask Sol.

Sol is the everyday second opinion. `ask-astra` and `ask-fable` are reserved for the most difficult questions and complex architectural decisions. Consult Sol at high effort, or at xhigh when the question is very complicated: many interacting parts, subtle failure modes, or a decision that is expensive to reverse. Also use Sol at xhigh when Astra is unavailable or usage-limited.

Sol always means the newest Sol model available. Codex has no alias for it, so choose it when you consult: the `-sol` model with the highest version number that Codex offers. No model version is written down here. A newly released model may need a newer Codex CLI.

The active agent owns the answer, implementation, verification and any deployment. This consultation does not replace required repository reviews or authorise additional changes or external actions.

## Choose the route

- **Codex:** consult Sol through a sub-agent, as described in [Consult through a sub-agent](#consult-through-a-sub-agent). This works even when your own session runs on Sol: the sub-agent starts with only the evidence you give it, so it takes a second look without your conversation's assumptions.
- **Claude Code:** consult Sol through the Codex CLI. Read [references/codex-cli.md](references/codex-cli.md) before the first consultation in a session, and follow it. If repository guidance forbids calling another vendor's CLI, do not use this route; report why instead.

A model from the other provider gives the most independent view. A sub-agent from your own provider is quicker to reach and needs no second CLI. Choose by what the question needs, and honour the user's choice.

## Prepare the consultation

Gather enough current evidence to let Sol challenge the diagnosis rather than endorse it:

- The user's objective, constraints and precise question or decision.
- Relevant code or documentation excerpts and their repo-relative paths.
- Observed behaviour, exact sanitised errors and relevant test or deployment output.
- Previous attempts, expected versus actual results, and what disproved the earlier solution.
- Your current hypothesis, clearly labelled, alternatives considered and remaining uncertainty.

Send only necessary task-scoped content covered by the user's authorisation. Exclude credentials, secrets, personal data and unrelated files; respect repository restrictions on untracked content. The consultant does not see your conversation. On the CLI route it cannot read files or run commands either, so put inspected excerpts in the prompt. A sub-agent can read the repository, so also give it the repo-relative paths to start from, but still include the errors, output and history that only you have seen.

Ask Sol to identify unsupported assumptions, weigh competing explanations, explain its recommendation, and propose the smallest useful checks that would distinguish them. For a failed deployment, request the likely failure mechanism, preflight checks and a revised retry plan, including conditions under which another attempt should stop. For a design or architectural decision, ask it to weigh the options against the stated constraints and name the trade-offs and the risks that would be hardest to reverse. State that it is advising only, must not change anything, and must identify missing evidence instead of claiming to have inspected or tested anything it has not.

## Consult through a sub-agent

Call `spawn_agent` once, with:

- `model` set to the newest Sol model that `spawn_agent` offers: among the model overrides whose slug ends in `-sol`, the one with the highest version number, such as `gpt-6.2-sol` rather than `gpt-6-sol`;
- `reasoning_effort` set to `"high"`, or `"xhigh"` for a very complicated question;
- `fork_turns` set to `"none"`, because Codex rejects model and effort overrides on a sub-agent that forks the whole conversation, and the consultant should work from your evidence rather than your conversation;
- the prepared consultation as its task.

This skill explicitly asks for one sub-agent on that model and effort, which is what Codex requires before you set `model` or `reasoning_effort`. Tell the sub-agent in its task that it is a consultant giving advice only. It may read files and run read-only inspection commands, but must not create, edit or delete files, run commands that change anything, use skills, or spawn agents. Wait for its final answer, and say which model you consulted when you report the advice.

If `spawn_agent` is not available in this session, or it offers no `-sol` model as an override, consult through the Codex CLI instead, as described in [references/codex-cli.md](references/codex-cli.md). That route runs a separate, read-only Codex process.

## If the consultation fails

Report that Sol could not be consulted and why, for example that it is unavailable, not signed in, usage-limited or rejected the model. Do not loop on the same failure or imply that a second opinion was obtained.

If Sol is unavailable or usage-limited, consider `ask-opus`, which consults the other provider. Use `ask-astra` only if the question meets its bar. Otherwise continue useful authorised investigation.

## Use the advice

Treat Sol's conclusions as hypotheses. Verify material claims against current evidence and run the discriminating checks before accepting a changed diagnosis. Explain briefly which advice you adopted or rejected and why.

Before retrying a failed deployment, establish what changed in the diagnosis, configuration or external state and check the relevant preconditions. Advice alone does not justify repeating an unchanged failed attempt or expand deployment authorisation. If the same failure recurs without new evidence, stop deployment retries and investigate; a focused follow-up consultation can include the new evidence. Each consultation starts fresh, so give a follow-up the relevant previous advice explicitly.

If a consequential problem is still unresolved after this consultation, or turns out to be a complex architectural decision, escalate to `ask-astra` or `ask-fable` with the new evidence and this advice.
