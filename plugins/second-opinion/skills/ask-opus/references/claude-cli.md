# Consult Opus through the Claude Code CLI

## Check Claude Code first

This route uses the `opus` alias, which resolves to the newest Opus model the installed Claude Code knows. A newly released Opus model needs a recent Claude Code, so an older installation consults an older Opus, or is rejected: it reports `[claude-code:unrecognized_model]` on stderr, or the API returns a message such as `Claude Code 2.1.273 does not support this model; version 2.1.280 or newer is required`. When a rejection names a minimum version, that figure applies.

Before the first consultation in a session, run `claude --version` and `claude auth status`. Continue only when `loggedIn` is `true` and the version meets any minimum a previous rejection named. Otherwise, stop and help the user fix it as described below before consulting.

### Help the user upgrade or install

Tell the user plainly what you found: the installed version, or that `claude` is missing; any minimum a rejection named; and the install method. Then offer the matching command and ask whether they want you to run it. Run an install or upgrade command only after the user explicitly agrees. Never run a downloaded installer script without that agreement.

Identify the install method from `claude doctor` and the resolved path of `command -v claude`:

| Install method | Sign | Upgrade command |
| --- | --- | --- |
| Homebrew, stable cask | path under `Caskroom/claude-code/` | `brew upgrade --cask claude-code` |
| Homebrew, latest cask | path under `Caskroom/claude-code@latest/` | `brew upgrade --cask claude-code@latest` |
| Native installer | path under `~/.local/share/claude/` or `~/.local/bin/claude` | `claude update` |
| npm | path under a global `node_modules` | `npm install -g @anthropic-ai/claude-code@latest` |
| WinGet | Windows, installed with WinGet | `winget upgrade Anthropic.ClaudeCode` |
| apt, dnf or apk | Linux system package | the package manager's upgrade command for `claude-code` |

The stable Homebrew cask can lag a week or more behind the latest release. If upgrading it still leaves the version below the minimum, offer to switch to the latest cask. Both casks install the same `claude` binary, so remove the stable cask first:

```bash
brew uninstall --cask claude-code
brew install --cask claude-code@latest
```

If Claude Code is not installed, recommend Homebrew's `claude-code@latest` cask on macOS or the native installer documented at <https://code.claude.com/docs/en/setup>. Do not use the copy bundled inside the Claude desktop app as a workaround: it is not on `PATH`, and it does not share the desktop app's sign-in when run directly.

If `claude auth status` reports `loggedIn: false`, ask the user to run `claude auth login` themselves. It opens a browser sign-in that you cannot complete for them, and you must never handle their credentials.

After the user has upgraded or signed in, check `claude --version` and `claude auth status` again, then continue. If the version still falls short, report that and stop instead of retrying the consultation.

## Invoke Claude Code

Run non-bare `claude -p` from the active repository root, or the active working directory for a question without a repository. Use the `opus` alias, and the effort the skill chose: `EFFORT` is `high`, or `xhigh` for a very complicated question.

```bash
claude -p "$PROMPT" \
  --model opus \
  --effort "$EFFORT" \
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

## Read the result

Read the JSON result rather than treating process completion as success: `claude -p` can exit with status 0 while reporting `"is_error": true`. Check `is_error`, `api_error_status` and `result`, and note the Opus model that `modelUsage` names, so you can say which model you consulted.

- **Version too old** (`unrecognized_model`, or a message that a newer version is required): stop and help the user upgrade, as described above.
- **Not signed in** (`Failed to authenticate`, or `loggedIn: false`): ask the user to run `claude auth login`.
- **Usage-limited** (HTTP 429): report that the Opus limit has been reached, then follow the skill's fallback.
- **Missing or otherwise unavailable**: report that Opus could not be consulted and continue useful authorised investigation.

Do not loop on the same failure or imply that a second opinion was obtained.
