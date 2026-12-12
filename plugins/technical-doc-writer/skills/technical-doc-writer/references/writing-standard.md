# Writing standard

Read this before you write or review a doc. It blends two published standards and puts one rule above both.

| Source | What we take from it |
| --- | --- |
| [Microsoft Writing Style Guide](https://learn.microsoft.com/style-guide/welcome/) | Voice and tone, structure, global-ready and inclusive language |
| [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) | Sentence length, controlled terms, procedure style |

Both standards are copyrighted. This page describes their principles in our own words. It is not a copy and does not claim compliance with either. Consult the sources for their full rules.

## Contents

- [The rule that wins](#the-rule-that-wins)
- [Voice and tone](#voice-and-tone)
- [Sentences and words](#sentences-and-words)
- [Procedures](#procedures)
- [Structure and formatting](#structure-and-formatting)
- [Global-ready and inclusive language](#global-ready-and-inclusive-language)
- [Spelling](#spelling)
- [Document shapes](#document-shapes)

## The rule that wins

Cover everything the reader needs, clearly, in as few words as possible. When any guidance on this page conflicts with that rule, the rule wins.

Short does not mean incomplete. Keep every prerequisite, constraint, failure mode, security implication and recovery step the reader needs. Cut everything else:

| Cut | Example | Instead |
| --- | --- | --- |
| Preamble | "This document describes how to..." | Start with the first useful fact or step. |
| Restated context | Repeating the page title in the first sentence | Trust the heading. |
| Hedging | "You may possibly want to consider..." | "Run..." or "If X, run...". |
| Filler | "Basically", "simply", "in order to", "it should be noted that" | Delete the words. |
| Repetition | The same caveat in three sections | State it once, where it applies. |
| Copies of other sources | A pasted API table or config file | Link to the source of truth. |
| History | How the design evolved | Keep it only if the reader needs it to decide something. |

Prefer a table or a list to prose when it is shorter. Prefer one complete page to several partial ones.

## Voice and tone

From the Microsoft guide, in short:

- Sound like a knowledgeable colleague: direct, friendly and respectful. Warmth comes from being clear and useful, not from chat or praise.
- Get to the point. Put the most important information first.
- Address the reader as "you". Use "we" only for the project or team, and only if the repository already does.
- Use everyday words. Choose "use" over "utilise" and "start" over "initiate".
- Use common contractions ("don't", "it's") in explanations. Write "do not" in warnings and requirements, where a missed "not" would cause harm.
- Avoid marketing language, jokes and exclamation marks.

## Sentences and words

From Simplified Technical English, in short:

- Keep sentences short: about 20 words in a procedure and 25 in a description. Split a longer sentence unless splitting it loses meaning.
- Put one topic in each sentence and one topic in each paragraph. Keep paragraphs to a few sentences.
- Use active voice: name who or what does the action. Use passive voice only when the actor is unknown or does not matter.
- Give each word one meaning, and each concept one word. If you call it a "node", do not also call it a "host" or a "machine".
- Use the project's approved terms: the names in the code, the UI and the configuration. Define a term or abbreviation the first time you use it.
- Keep articles and small words ("the", "a", "that") when they remove ambiguity.
- Break up long noun clusters. Write "the timeout for the connection pool", not "the connection pool timeout setting value".
- Use simple verb forms. Write "the service restarts", not "the service will be restarted".
- Use "must" for a requirement, "should" for a recommendation and "can" for an option.

## Procedures

- Number the steps. Write each step as one instruction that starts with a verb: "Run", "Open", "Set".
- Put two actions in one step only if the reader must do them together.
- Put a condition before the action: "If the build fails, delete the cache."
- Put a warning before the step it applies to, not after.
- State the result the reader should see when it helps them confirm success.
- Give the recovery or rollback when a step can fail or cause harm.
- List prerequisites before the first step.

## Structure and formatting

- Use sentence case for headings: capitalise only the first word and proper nouns.
- Make headings and the first sentence under each heading tell the reader what the section gives them. Readers scan.
- Use a numbered list when order matters and a bulleted list when it does not.
- Introduce a table with a heading or a short sentence. Keep cells short and parallel.
- Use code formatting for commands, paths, file names, environment variables, keys and identifiers.
- Put commands the reader copies in fenced code blocks, with the language named. Explain each placeholder.
- Use bold only for exact UI labels, not for emphasis.
- Use a note for helpful extra information and a warning only when the reader can lose data, break something or expose a secret. Never hide a required action in a note.
- Give each link text that says where it goes. Never use "click here" or a bare URL in prose.
- Give each image alt text that states what it shows. Use a diagram only when it is clearer than words.

## Global-ready and inclusive language

Many readers use English as a second language or read through a translation tool. Some readers are agents.

- Avoid idioms, slang, cultural references and humour that depend on one culture.
- Do not rely on position or colour alone: write "the following table", not "the table on the right".
- Write dates unambiguously, such as `2026-03-01` or "1 March 2026".
- Use gender-neutral language. Use "they" for one person of unknown gender.
- Write about people and roles, not stereotypes. Do not assume ability, age, culture or experience.
- Prefer neutral technical terms: "allowlist" and "denylist", "primary" and "replica". Keep an exact identifier from the code, such as a flag name, even if it uses an old term.
- Avoid "simply", "just", "easy" and "obviously". They add words and blame readers who find a step hard.

## Spelling

Follow the variety of English the repository already uses, British or American, and use it consistently.

1. Look for signals in the existing docs and README, such as "-ise" or "-ize" and "colour" or "color".
2. If the docs give no signal, use the variety in code comments and commit messages.
3. Keep identifiers, quoted UI labels and product names exactly as they are, whatever the variety.

## Document shapes

Use only the sections the reader needs. Omit a section rather than fill it with "none" or "N/A".

| Shape | Answers | Typical sections |
| --- | --- | --- |
| README | What is this and how do I start? | Purpose, quick start, links to docs |
| Guide | How do I complete a task? | Outcome, prerequisites, steps, result, recovery |
| Runbook | What do I do when this happens? | Trigger, impact, safety checks, steps, verification, rollback, escalation |
| Reference | What exactly does this accept or return? | Generated or concise tables of options, defaults and limits |
| Architecture | How does it fit together and why? | Context, components, data flow, boundaries, security, decisions and trade-offs |
| Index | What is in this section? | One sentence of purpose, then descriptive links |
