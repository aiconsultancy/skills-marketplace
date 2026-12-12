# Consult Sol through the Codex CLI

## Check Codex first

Before the first consultation in a session, run `codex login status` and `codex doctor`. Continue only when Codex reports that it is logged in. `codex doctor` also reports the installed version, the install method and whether an update is available.

- If `codex` is missing, tell the user and offer to help install it: Homebrew's `codex` cask on macOS, or `npm install -g @openai/codex`.
- If Codex is not logged in, ask the user to run `codex login` themselves. It opens a browser sign-in that you cannot complete for them, and you must never handle their credentials.
- If the model is rejected (see [Read the result](#read-the-result)), a newer Codex release is usually needed for a newly released model. Tell the user the installed version and the update `codex doctor` reports, then offer to run `codex update`, or the matching package-manager command: `brew upgrade --cask codex` for Homebrew or `npm install -g @openai/codex@latest` for npm. Run an install or update command only after the user explicitly agrees. After updating, choose the model again before retrying.

## Choose the model

Codex has no alias for the newest model, so choose it each session. Run `codex debug models` and set `MODEL` to the newest Sol model it lists: among the model slugs ending in `-sol` whose visibility is `list`, the one with the highest version number, such as `gpt-6.2-sol` rather than `gpt-6.1-sol` or `gpt-6-sol`. Do not use a model hidden from the list. If Codex lists no Sol model, help the user update Codex, as described above.

## Invoke Codex

Run `codex exec` from an empty temporary directory, so no repository instructions, project configuration or files are in scope. Use the model you chose, and the effort the skill chose: `EFFORT` is `high`, or `xhigh` for a very complicated question.

```bash
work="$(mktemp -d)"
mkdir "$work/cwd"
codex exec \
  --model "$MODEL" \
  -c "model_reasoning_effort=\"$EFFORT\"" \
  -c approval_policy='"never"' \
  -c web_search='"disabled"' \
  -c 'mcp_servers={}' \
  --sandbox read-only \
  --ephemeral \
  --ignore-user-config \
  --ignore-rules \
  --skip-git-repo-check \
  --cd "$work/cwd" \
  --disable plugins --disable remote_plugin --disable apps \
  --disable shell_tool --disable browser_use --disable browser_use_external \
  --disable in_app_browser --disable computer_use --disable image_generation \
  --disable multi_agent --disable memories --disable hooks \
  --json \
  --output-last-message "$work/answer.md" \
  "$PROMPT" < /dev/null > "$work/events.jsonl"
```

`PROMPT` is a safely constructed variable containing the evidence and question. Do not interpolate untrusted text into shell source. Redirecting stdin from `/dev/null` stops Codex waiting for piped input.

These options keep the consultation advice-only. The read-only sandbox with no approvals prevents writes, and the empty working directory keeps repository content out of scope. Ignoring user configuration and rules, disabling plugins, apps, MCP servers, web search, the shell, browser and computer use, memories and hooks removes the ambient tools and customisations. Codex has no single switch that removes every built-in tool, which is why the prompt must also tell Sol not to use any. `--ephemeral` stops the session being saved. Supply all relevant constraints explicitly.

Run the nested Codex CLI only in a host context permitted to access its sign-in file and the network. Its own read-only sandbox keeps the consultation read-only. Never bypass execution restrictions. If flags are rejected, inspect `codex exec --help`. Do not silently substitute another model or effort level.

## Read the result

Treat the consultation as successful only when `codex exec` exits with status 0, `events.jsonl` contains a `turn.completed` event and no `error` or `turn.failed` event, and `answer.md` is non-empty. Otherwise, read the error message in `events.jsonl`:

- **Model rejected**, for example `The '<model>' model is not supported when using Codex with a ChatGPT account`: stop and help the user update Codex, as described above. If the newest Sol model is still rejected after an update, or the user declines to update, you may retry once with the next newest Sol model that Codex lists; tell the user which model you consulted.
- **Not signed in**: ask the user to run `codex login`.
- **Usage or rate limit**: report that the Sol limit has been reached, then follow the skill's fallback.
- **Missing or otherwise unavailable**: report that Sol could not be consulted and continue useful authorised investigation.

Do not loop on the same failure or imply that a second opinion was obtained. Remove the temporary directory with `rm -rf "$work"` once you have read the answer.
