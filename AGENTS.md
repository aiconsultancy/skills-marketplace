# Working in this repository

This is a public marketplace of agent skills for Claude Code and Codex. Each folder in `plugins/` is one plugin.

## This repository is public

Never commit secrets, private hostnames or addresses, cloud or identity-provider IDs, personal e-mail addresses or home-directory paths, or the names of clients or their systems. Use placeholders such as `example.com`. Write skills for anyone: no team's private tools, trackers or processes.

## Layout

```text
.claude-plugin/marketplace.json   the Claude Code marketplace
.agents/plugins/marketplace.json  the Codex marketplace
plugins/<plugin>/
  .claude-plugin/plugin.json      the Claude Code manifest
  plugin.json                     the Codex manifest
  skills/<skill>/SKILL.md         the skill; its name is its folder's
  skills/<skill>/agents/openai.yaml   the skill's Codex metadata
  agents/<agent>.md               Claude Code subagents, if any
```

A skill can add `references/` for detail it reads when needed and `scripts/` for helpers. Keep each skill self-contained: it can be installed without the others. `run-reviews` is the exception, because it runs the other reviews in its plugin.

## Add or change a plugin

1. Name a plugin for what it does. Claude Code reserves names that start with `claude-` or `anthropic-`.
2. Give it both manifests, with the same name, version, description, author and licence, and list it in both marketplaces with the same version and description.
3. When you change a plugin, raise its version in both manifests and the Claude Code marketplace entry. Claude Code updates installed plugins only when the version changes.
4. Write skills to the `technical-doc-writer` standard: everything the agent needs, in as few words as possible.

## Vendored plugins

`thermo-nuclear-reviews` (Cursor) and `effect` (Effect) hold files copied unchanged from upstream under their MIT licences. Never edit a file in a plugin's `SOURCE.md` table. To update one, copy the newer upstream file and update its commit and hash in `SOURCE.md`. Everything else in those plugins is ours.

## Checks

`prek.toml` is the one list of checks. Install the hooks once with `prek install`. Before a push they:

- parse every JSON, YAML and TOML file, and run shellcheck on shell scripts;
- run `python3 scripts/check-marketplace.py`: the marketplaces, manifests, skills and vendored files agree;
- run the link checker from `technical-doc-writer` on every Markdown file;
- run `scripts/check-private-terms.py`, for whoever holds a private-terms list.

CI runs the same hooks on every pull request with `prek run --all-files --hook-stage pre-push`. A separate workflow checks each pull request's commits, title and description for private terms, using the repository's secrets. With Claude Code installed, `claude plugin validate .` also checks the manifests against Claude Code's rules.

Use conventional commit messages, and change `main` only through a pull request.
