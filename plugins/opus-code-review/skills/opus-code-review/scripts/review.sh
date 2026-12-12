#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "Usage: review.sh [--base <git-ref> | --pr <positive-integer>]" >&2
  exit 2
}

command -v git >/dev/null 2>&1 || {
  echo "git is required" >&2
  exit 1
}

command -v claude >/dev/null 2>&1 || {
  echo "claude is required" >&2
  exit 1
}

repo_root="$(git rev-parse --show-toplevel 2>/dev/null)" || {
  echo "Run this command inside a Git repository" >&2
  exit 1
}

case "$#" in
  0)
    base_ref="origin/main"
    git -C "$repo_root" rev-parse --verify --quiet "${base_ref}^{commit}" >/dev/null || {
      echo "Base ref does not exist locally: ${base_ref}" >&2
      exit 1
    }
    review_prompt="/review ${base_ref}...HEAD"
    ;;
  2)
    case "$1" in
      --base)
        base_ref="$2"
        git -C "$repo_root" check-ref-format --branch "$base_ref" >/dev/null 2>&1 || {
          echo "Invalid Git ref: ${base_ref}" >&2
          exit 1
        }
        git -C "$repo_root" rev-parse --verify --quiet "${base_ref}^{commit}" >/dev/null || {
          echo "Base ref does not exist locally: ${base_ref}" >&2
          exit 1
        }
        review_prompt="/review ${base_ref}...HEAD"
        ;;
      --pr)
        pr_number="$2"
        [[ "$pr_number" =~ ^[1-9][0-9]*$ ]] || {
          echo "PR number must be a positive integer" >&2
          exit 1
        }
        review_prompt="/review ${pr_number}"
        ;;
      *)
        usage
        ;;
    esac
    ;;
  *)
    usage
    ;;
esac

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
