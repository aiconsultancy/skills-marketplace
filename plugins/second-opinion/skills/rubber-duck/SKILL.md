---
name: rubber-duck
description: Talk a plan, problem or set of possible solutions through with a second model at a meaningful decision point, before committing to an approach. Use proactively when a plan is uncertain, approaches compete or an assumption carries too much weight; skip trivial questions and mechanical edits. For a fix shown to be wrong or a failed deployment, use ask-opus or ask-sol instead.
---

# Rubber Duck

Explain your thinking to a second model and let the duck talk back. Use it to clarify a fuzzy problem, walk through a plan before committing to it, compare candidate solutions or find a missing assumption. The goal is a clearer understanding and a useful next step, not another model's approval.

## When to use it

Reach for the duck without waiting to be asked when:

- a plan is uncertain or approaches compete;
- an assumption is carrying too much weight;
- a problem is hard to explain clearly.

Handle trivial questions and mechanical edits yourself. It is not a mandatory step in every plan or a review after each edit. Keep to one consultation per question, with a follow-up only when new evidence justifies it. One or two in a session is usual; never ask repeatedly until the duck agrees.

For recovery from a disproven fix or a failed deployment, use `ask-opus` or `ask-sol`. For the hardest architectural decisions, use `ask-fable` or `ask-astra`. Do not chain the duck and a second opinion on the same question.

## Explain the problem

Tell the user briefly what you want to think through. Then build a self-contained prompt with:

- what the user wants, and the constraints that matter;
- the problem in plain language, with observations kept apart from assumptions;
- your plan or candidate solutions, why they seem reasonable and where you are unsure;
- only the code, documentation or sanitised output needed to follow the reasoning.

End it with this instruction:

> Be my rubber duck that talks back. Help me think this through rather than endorse my plan. Reflect the core problem briefly, point out the most important gaps or assumptions, and discuss plausible alternatives and their trade-offs. Ask a few focused questions only if the answers would change the approach; otherwise reason with explicit assumptions. Suggest a practical next step or small experiment. Keep the answer proportionate to the question. You have only the evidence supplied: do not claim to have inspected, run or verified anything beyond it. Give advice only; do not change anything.

Send only what the task needs. Exclude secrets, credentials, personal data and unrelated files, and state any repository rules that matter, because the duck does not see them.

## Ask the duck

Use the everyday second-opinion route at high effort, with the prompt above as the whole task:

- **Claude Code:** the Opus route in `ask-opus` (the `opus-consultant` sub-agent).
- **Codex:** the Sol route in `ask-sol` (a Sol sub-agent).
- **Either, for a view from the other provider:** the other skill's CLI route.

Follow that skill's checks and failure handling. If the duck cannot be reached, say so briefly and carry on; never present a failed call as a consultation.

## Return to the work

Weigh the reply, verify its material claims, and say briefly what became clearer or changed. Answer the duck's questions from the evidence yourself. A follow-up starts fresh, so include the earlier exchange in it.

Then act on the supported next step, within the user's scope. You remain responsible for the answer, the implementation, the tests and any external action. The duck's advice neither widens what you are authorised to do nor replaces required reviews.
