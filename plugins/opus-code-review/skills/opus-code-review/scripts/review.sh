#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "Usage: review.sh [--base <git-ref> | --pr <positive-integer>]" >&2
  exit 2
}

for tool in git claude; do
  command -v "$tool" >/dev/null 2>&1 || {
    echo "$tool is required" >&2
    exit 1
  }
done

repo_root="$(git rev-parse --show-toplevel 2>/dev/null)" || {
  echo "Run this command inside a Git repository" >&2
  exit 1
}

mode="base"
base_ref="origin/main"
case "$#:${1:-}" in
  0:) ;;
  2:--base) base_ref="$2" ;;
  2:--pr) mode="pr" pr_number="$2" ;;
  *) usage ;;
esac

if [[ "$mode" == "pr" ]]; then
  [[ "$pr_number" =~ ^[1-9][0-9]*$ ]] || {
    echo "PR number must be a positive integer" >&2
    exit 1
  }
  # Claude Code falls back to the checked-out branch if it cannot read the
  # pull request, so check that GitHub serves its diff first.
  gh pr diff "$pr_number" >/dev/null || {
    echo "Cannot read pull request ${pr_number} with gh; check gh auth status and the repository" >&2
    exit 1
  }
  review_prompt="/review ${pr_number}"
else
  if [[ "$base_ref" == -* ]] || ! git -C "$repo_root" rev-parse --verify --quiet "${base_ref}^{commit}" >/dev/null; then
    echo "Base ref does not exist locally: ${base_ref}" >&2
    exit 1
  fi
  review_prompt="/review ${base_ref}...HEAD"
fi

allowed_tools="Read,Glob,Grep,Agent,Bash(git status *),Bash(git diff *),Bash(git log *),Bash(git show *),Bash(git rev-parse *),Bash(git merge-base *),Bash(git branch *),Bash(git remote *),Bash(git ls-files *),Bash(git ls-tree *),Bash(git cat-file *),Bash(git diff-tree *),Bash(git rev-list *),Bash(git for-each-ref *),Bash(git name-rev *),Bash(git symbolic-ref *),Bash(gh pr view *),Bash(gh pr diff *)"

cd "$repo_root"
exec claude \
  -p \
  --model opus \
  --permission-mode dontAsk \
  --tools "Read,Glob,Grep,Agent,Bash" \
  --allowedTools "$allowed_tools" \
  --no-session-persistence \
  "$review_prompt"
