# Docs layout and lifecycle

Read this when you decide whether to write, update, consolidate or delete a doc, or where content belongs. The repository's own rules win over this page.

## Contents

- [Write, update, consolidate or delete](#write-update-consolidate-or-delete)
- [Where content belongs](#where-content-belongs)
- [The docs tree](#the-docs-tree)
- [Links](#links)

## Write, update, consolidate or delete

| Action | When |
| --- | --- |
| Update | A page covers the subject but is wrong, out of date or incomplete. This is the usual case. |
| Write | No page covers the subject, and a reader needs it to use, run or change the system. |
| Consolidate | Two or more pages cover the same subject, or one page repeats another. Merge them into one page and link to it from where the others were. |
| Delete | A page describes something removed, or repeats what the code or another page already says. Version control keeps the history. |

- Update docs in the same change as the code they describe.
- Do not write a page for something the reader can learn faster from the code, a `--help` output or a generated reference. Link to it instead.
- When you consolidate, re-verify every claim you keep. Merged text from an old page is unverified until you check it.
- Do not move, rename or delete pages as a side effect of other work. Others may link to them. Before you move or delete a page, list the pages and links it affects and get agreement.
- Do not keep dead pages in an `archive/` or `old/` folder. Delete them, or mark them clearly as deprecated, with what replaces them.

## Where content belongs

| Content | Place |
| --- | --- |
| What the project is, how to install it and run it for the first time, where to read more | `README.md` |
| Guides, runbooks, architecture, design decisions, operations and reference that outlive one change | `docs/` |
| Why a piece of code is written this way: an invariant, a non-obvious constraint, a workaround and its cause | A code comment, next to the code |
| What a function, type or option does for its callers | The language's doc comments, so tools can generate reference from them |
| Rules for people and agents who change the repository | `AGENTS.md`, `CONTRIBUTING.md` or the repository's equivalent |
| What changed in a release | The changelog or release notes |
| Plans, tasks and discussion | The issue tracker or pull request, not `docs/` |

- Keep the README short. Link to `docs/` for anything more than a quick start.
- A code comment explains why, not what. If a comment restates the code, delete it.
- Keep one source of truth for each fact. Generate reference from the code where the repository supports it, and link to it from `docs/`.

## The docs tree

- Keep repository documentation in a `docs/` folder at the repository root, unless the repository already uses another location.
- Give `docs/` an `index.md` (or `README.md`) that says what the docs cover and links to each top-level page or section.
- Group pages by subject, such as `docs/operations/backup.md`. Keep the tree shallow: two or three levels is enough.
- Give each section folder an index page, and link every page from its nearest index. A page that no index links to is hard to find.
- Name files in lower case with hyphens, such as `rotate-keys.md`, unless the repository uses another convention.
- Write each page so that it makes sense on its own. Do not assume the reader came from another page.

## Links

- Use relative links between docs, such as `[Backups](../operations/backup.md)`. They work in the repository and in most site generators.
- Prefer a link to a page over a link to a heading. Heading links break when someone renames a heading.
- If you link to a heading, use the anchor that the repository's renderer generates. The bundled link checker uses GitHub's rules.
- Link to a file, not a folder, unless the folder has an index page.
- Keep images and other assets inside `docs/` and link to them with relative paths.
- Do not comment out a link as a placeholder. Remove it, or create the page it points to.
- Run the link checker after any change to links, headings or file names.
