#!/usr/bin/env bash
# Used by the daily VirusTotal check: saves new results, rebuilds the pages on top of the newest version, and pushes.
set -euo pipefail
cd "$(dirname "$0")/.."
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add inventory/virustotal.json reports/16-virustotal.md 2>/dev/null || true
if git diff --cached --quiet; then echo "No new results."; exit 0; fi
git commit -q -m "VirusTotal results for $(date -u +%F)"
results=$(git rev-parse HEAD)
for try in 1 2 3; do
  git fetch -q origin "$BRANCH"
  git reset -q --hard "$results"
  git rebase -q "origin/$BRANCH"
  (cd tools && python -m modarchive build)
  git add -A site/preview
  git diff --cached --quiet || git commit -q --amend --no-edit
  if git push -q origin "HEAD:$BRANCH"; then
    # A push made by a workflow does not refresh a site published from a branch, so ask for it.
    gh api -X POST "repos/$GITHUB_REPOSITORY/pages/builds" --silent || echo "::warning::The results are saved, but the website rebuild could not be requested. It will update with the next change."
    exit 0
  fi
  echo "Someone else pushed first. Trying again."
done
echo "::error::Could not save the results after three tries."; exit 1
