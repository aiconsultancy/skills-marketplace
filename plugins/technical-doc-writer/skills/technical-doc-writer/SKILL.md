---
name: technical-doc-writer
description: Write, revise, consolidate or prune technical documentation (guides, runbooks, references, architecture notes, READMEs) so that it is accurate, plain and short, with every claim checked against the code. Use when you create or change files in a repository's docs/ tree or its README, or review them.
---

# Technical doc writer

## The rule that wins

Cover everything the reader needs, clearly, in as few words as possible. People cannot take in reams of text, and agents pay tokens to read it. A doc is finished when nothing can be removed without losing something the reader needs. This rule wins over any other guidance in this skill.

## Before you write

1. Read the repository's `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md` and `README.md` if they exist. Their rules win over this skill.
2. Read the existing `docs/` tree and its indexes. Find the pages that already cover the subject.
3. Name the reader, the task they must complete or the thing they must understand, and what they already know.
4. Decide whether to write, update, consolidate or delete. Prefer to update or consolidate an existing page over adding a new one. For the rules and for where content belongs, read [references/docs-layout.md](references/docs-layout.md).

## Check every claim

- Check each claim against the code, the configuration or the output of a command you ran. Do not trust existing docs: they drift.
- Run only read-only commands. Do not change a system to document it.
- If you cannot verify a claim, do not state it as fact. Mark it in the doc (for example, "Not verified: the retry limit") or remove it, and list it in your hand-off.
- Never put secrets, tokens, private keys, real credentials or personal data in a doc. Use placeholders such as `example.com`.

## Write

Read [references/writing-standard.md](references/writing-standard.md) before you write or review more than a short paragraph. In brief:

- Start with what the reader gets or must do. Cut preamble, history, hedging and filler.
- Address the reader as "you". Use active voice and plain, direct words.
- Keep sentences short: about 20 words in a procedure, 25 in a description. One topic in each sentence.
- Write each step as one imperative instruction. Put a condition or a warning before the action.
- Use one term for one concept, and keep it the same everywhere.
- Use sentence-case headings, short paragraphs, and a list or table when it is shorter than prose.
- Link to the source of truth instead of copying it.
- Follow the spelling variety (British or American) the repository already uses, and do not mix them.

## Finish

1. Run the repository's own docs checks, if it has any.
2. Run the link checker on the docs tree. It uses only the Python 3 standard library and reads files only:

   ```bash
   python3 <skill-dir>/scripts/check_docs_links.py docs
   ```

   `<skill-dir>` is the directory that contains this file. The script prints each broken link with its file and line, skips external links, and exits with status 1 if any are broken.
3. Go through the checklist:
   - Every claim is verified, or marked as not verified.
   - Every new page is linked from an index or the README.
   - No secret, credential or personal data appears.
   - No sentence, section or page repeats another or can be cut.
   - Terms, headings and spelling are consistent.
4. Report what you changed, which evidence and commands you used, and what you could not verify.

Writing docs does not authorise a commit, a push, a pull request or a change to code. Follow the repository's rules for those.
