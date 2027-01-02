#!/usr/bin/env bash
# Review the last commit on this branch with fresh, read-only reviewers.
# Usage: review.sh <issue> [base] [review:model ...]
#   issue   a Subspace key, or the full link of an issue in any other tracker
#   review  a review skill in this plugin, or the full path of a file with your own text
#   model   opus, sol, or provider/model for a model that OpenCode runs
# With no reviews named, a Subspace issue gets those its project turned on, and any other issue gets five.
set -euo pipefail

[[ -z ${RUN_REVIEWS:-} ]] || { echo "A reviewer cannot start more reviewers." >&2; exit 2; }
export RUN_REVIEWS=1
issue=${1:?Usage: review.sh <issue> [base] [review:model ...]}
shift
base=origin/main
[[ $# -eq 0 || $1 == *:* ]] || { base=$1; shift; }
base=$(git merge-base "$base" HEAD)
head=$(git rev-parse HEAD)
runs=("$@")
subspace=${SUBSPACE_HOME:-$HOME/.subspace}/bin
if [[ $# -eq 0 && $issue =~ ^[A-Z][A-Z0-9]*-[0-9]+$ && -d $subspace ]]; then
  [[ -f $subspace/subspace_reviews.mjs ]] || { echo "Set up Subspace's helpers again to get subspace_reviews.mjs, or name the reviews." >&2; exit 2; }
  chosen=$(node "$subspace/subspace_reviews.mjs" "$issue")
  while IFS= read -r run; do runs+=("$run"); done <<< "$chosen"
elif [[ $# -eq 0 ]]; then
  runs=(defect-review:opus defect-review:sol thermo-nuclear-review:opus
    thermo-nuclear-code-quality-review:opus thermo-nuclear-test-review:sol)
fi
skills=$(cd "$(dirname "$0")/../.." && pwd)
sol=$(codex debug models | grep -oE 'gpt-[0-9.]+-sol' | sort -V | tail -1 || true)
out=$(mktemp -d)
echo "Reviewing $head against $base. Reports: $out"

# A checkout of their own, so the author can carry on working.
git worktree add --quiet --detach "$out/tree" "$head"
trap 'git worktree remove --force "$out/tree"' EXIT

# Reviewers read the request and the change at the source. Nobody writes them a brief.
review() {
  local text=$skills/$1/SKILL.md prompt
  # Only a full path names a file, so a review's name can never read one by accident.
  [[ $1 != /* ]] || text=$1
  prompt="$(cat "$text")

Review commit $head against $base. The request is issue $issue. Read it first.
Look up anything else you need in the code, its history, GitHub or the tracker. Change nothing.
Follow the project's AGENTS.md as it is on $base. Give the whole review as your answer.
Finish with approved, approved-with-observations or changes-requested."
  cd "$out/tree"
  case $2 in
    opus) CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 claude -p --model opus --effort xhigh \
      --permission-mode plan --setting-sources user --no-session-persistence <<< "$prompt" ;;
    sol) codex exec --model "$sol" -c 'model_reasoning_effort="xhigh"' \
      -c project_doc_max_bytes=0 \
      --sandbox read-only --ignore-rules --ephemeral - <<< "$prompt" ;;
    */*) OPENCODE_DISABLE_PROJECT_CONFIG=1 opencode run --standalone --archived --agent plan -m "$2" <<< "$prompt" ;;
    *) echo "Unknown model: $2. Use opus, sol or provider/model." ;;
  esac
}
for i in "${!runs[@]}"; do
  review "${runs[i]%%:*}" "${runs[i]#*:}" > "$out/$i.md" 2> "$out/$i.log" &
done
wait

status=0
for i in "${!runs[@]}"; do
  printf '\n# %s\n\n' "${runs[i]}"
  cat "$out/$i.md"
  tail -5 "$out/$i.md" | grep -qiE 'approved|changes.requested' || { echo "No verdict at the end of this review. See $out/$i.log"; status=1; }
done
exit $status
