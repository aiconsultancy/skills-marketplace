---
name: run-reviews
description: Run independent reviews of the current branch with fresh Claude Opus and GPT Sol reviewers. Use when a change is ready for review, or when asked to review a branch or pull request independently.
---

# Run Reviews

Commit the change, then run this from its branch:

```bash
bash <skill-base-dir>/scripts/review.sh <issue> [base] [review:model ... | -]
```

`<skill-base-dir>` is the folder that holds this file. `<issue>` is the issue that asked for the change. `base` is `origin/main` unless you name another.

It starts five reviewers at once, each in a new session: defects by Opus and by Sol, security and correctness, code quality, and tests. To run others instead, name them, such as `defect-review:sol`. A project can also have reviews in its own words: give the full path of the text file, such as `/path/to/plain-english.md:opus`. The author of the change does not write that text.

The model is `opus`, `sol`, or `provider/model` for any model that OpenCode can run.

If the issue is in Subspace, run the reviews its project turned on:

```bash
node ~/.subspace/bin/subspace_reviews.mjs <issue> | bash <skill-base-dir>/scripts/review.sh <issue> [base] -
```

Reviewers read the issue and the change themselves, can look up anything, and change nothing. They work on the last commit in a checkout of their own, so you can carry on working. Sol reads GitHub through the GitHub app in Codex, because its shell has no network. Connect that app first if your issues are on GitHub.

- **Run it in the background, with a timeout of 30 minutes.** It prints the reviews at the end. Its first line says where the reports are. Do not start a second run while one is going.
- **Do not brief the reviewers.** If they need to know something, put it in the issue.
- **Report every verdict as written**, including a review that gave none.
- **If the change is yours**, fix the blockers and run it again. If blockers remain after that, hand the change to a fresh agent that can simplify, rewrite or delete it.

It needs the command-line tool of each model it runs, signed in: Claude Code for `opus`, Codex for `sol` and OpenCode for the rest. In Codex, ask for sandbox escalation for this command: the tools need the network and their own sign-in files.
