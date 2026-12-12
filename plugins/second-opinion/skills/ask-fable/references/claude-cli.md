# Consult Fable through the Claude Code CLI

## Invoke Claude Code

Run non-bare `claude -p` from the active repository root, or the active working directory for a question without a repository. Use the `fable` alias, which resolves to the newest Fable model the installed Claude Code knows, and xhigh effort:

```bash
claude -p "$PROMPT" \
  --model fable \
  --effort xhigh \
  --safe-mode \
  --tools "" \
  --strict-mcp-config \
  --mcp-config '{"mcpServers":{}}' \
  --no-session-persistence \
  --output-format json \
  < /dev/null
```

`PROMPT` is a safely constructed variable containing the evidence and question. Redirecting stdin from `/dev/null` stops Claude Code waiting for piped input. Alternatively, pipe a prompt file to `claude -p` instead of passing `"$PROMPT"`. Do not interpolate untrusted text into shell source. Safe mode excludes ambient customisations and hooks; the empty tool set and MCP configuration keep this an advice-only consultation. Supply all relevant constraints explicitly.

When Codex runs `claude` for this route, request sandbox escalation for each `claude` command rather than trying it in the sandbox first: Claude Code needs the network and its own `~/.claude` directory, which Codex's workspace sandbox blocks, so the command fails there with `EPERM` or an authentication error. Requesting escalation is not a bypass; the empty tool set, empty MCP configuration and safe mode keep the consultation advice-only.

Do not use `--bare`: bare print mode can fail authentication even when interactive sign-in works. If authentication appears unavailable only inside a sandbox, check `claude auth status` in an already permitted host context before concluding credentials are missing; never bypass execution restrictions. If flags are rejected, inspect `claude --help`. Do not silently substitute another model or effort level.

Read the JSON result rather than treating process completion as success: `claude -p` can exit with status 0 while reporting `"is_error": true`. Check `is_error`, `api_error_status` and `result`. If Claude is missing, unavailable, unauthenticated or usage-limited, report that Fable could not be consulted and continue useful authorised investigation. A usage limit returns HTTP 429 with a message such as `You've reached your Fable limit`; Fable and Opus have separate limits, so follow the skill's fallback.

If `claude` is missing, or the result says this Claude Code version does not support the model, tell the user and help them install or update it. Identify the install method with `claude doctor`, offer the matching command from <https://code.claude.com/docs/en/setup>, and run it only after they explicitly agree. If `claude auth status` reports `loggedIn: false`, ask the user to run `claude auth login` themselves; it is a browser sign-in you cannot complete for them. Do not loop on the same failure or imply that a second opinion was obtained. Request a model identifier correction only if needed after the CLI rejects `fable`.
