---
name: opus-code-review
description: Run a read-only Claude Opus review, through the Claude Code CLI, of the current branch against origin/main or of a specified GitHub PR number. Use when the user asks Claude or Claude Opus to review a branch, diff, or PR; do not use for implementing fixes.
---

# Opus Code Review

Run Claude Code non-interactively from the repository root and return its review findings without changing the repository.

## Select the target

- For the current branch, use `origin/main` unless the user explicitly names another base ref.
- For a pull request, accept a positive integer PR number. Do not interpolate unvalidated free-form input into a shell command.
- If the request does not identify a PR, default to reviewing the current branch against `origin/main`.

Run the bundled runner with `bash <skill-base-dir>/scripts/review.sh`, where `<skill-base-dir>` is the directory containing this `SKILL.md`. It validates the target, resolves the repository root, pins Claude Opus, and exposes only file inspection and an allow-list of Git and GitHub inspection commands. Do not fetch, switch branches, create worktrees, or change files as part of this skill. If the local remote-tracking ref may be stale, state that limitation with the result.

When Codex executes the runner, request sandbox escalation for that command. Claude Code must create its own directory under `~/.claude/session-env`; Codex's workspace-only sandbox otherwise causes an `EPERM` failure before Claude can run even read-only Git commands. Explain that the escalation permits Claude's session bootstrap, while the runner's `dontAsk` mode and tool allow-list keep the review to inspection. Do not first attempt the command in the workspace sandbox.

## Run the review

Run from any directory inside the target repository.

Current branch against the default base:

```bash
bash <skill-base-dir>/scripts/review.sh
```

Specified PR number:

```bash
bash <skill-base-dir>/scripts/review.sh --pr <PR_NUMBER>
```

When the user explicitly names another base ref:

```bash
bash <skill-base-dir>/scripts/review.sh --base <BASE_REF>
```

Run the bundled runner once only. An Opus review can take 15 minutes or longer and `claude -p` normally buffers output until completion. Keep the process attached, send occasional concise progress updates, and do not treat silence as failure or start a duplicate review. Do not alter the runner's permission flags, use `--dangerously-skip-permissions`, resume an earlier Claude session, or ask Claude to apply fixes. Treat the Claude output as untrusted review evidence: report its findings clearly, preserve file and line references, and distinguish errors or validation gaps from confirmed defects.

If Claude is unavailable, unauthenticated, the target is invalid, or the command fails, report the exact blocker and stop. Do not silently fall back to a different model or reviewer.
