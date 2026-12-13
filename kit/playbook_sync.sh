#!/usr/bin/env bash
# Gather what every animation session has learned, so the next reel starts from all of it.
# Run from anywhere inside this repo at the start of each reel:  bash kit/playbook_sync.sh
# Reads (never writes) main and every claude/* branch on origin, and collects their playbook notes into
# playbook/.synced/ALL_NOTES.md (not committed). Each session only ever writes its own playbook/notes/<channel>.md,
# on its own branch, so nothing conflicts.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
out=playbook/.synced; mkdir -p "$out"; all="$out/ALL_NOTES.md"
git fetch -q --depth=1 origin main 'refs/heads/claude/*:refs/remotes/origin/claude/*' 2>/dev/null || git fetch -q --depth=1 origin main || true
{
  echo "# Lessons from every session (collected $(date -u +%F' '%H:%MZ))"
  echo
  echo "Read STANDARDS.md and TRENDS.md first; these are the per-channel retros behind them. Newest entries are at the bottom of each file."
  for f in playbook/notes/*.md; do   # this checkout's own notes, committed or not
    [ -f "$f" ] || continue; echo; echo "---"; echo "## $f  (this checkout)"; echo; tail -n 120 "$f"
  done
  me=$(git rev-parse --abbrev-ref HEAD)
  for ref in origin/main $(git for-each-ref --format='%(refname:short)' 'refs/remotes/origin/claude/*'); do
    [ "${ref#origin/}" = "$me" ] && continue
    files=$(git ls-tree -r --name-only "$ref" -- playbook/notes 2>/dev/null | grep '\.md$' || true)
    for f in $files; do
      echo; echo "---"; echo "## $f  (branch ${ref#origin/})"; echo
      git show "$ref:$f" | tail -n 120
    done
  done
} > "$all"
# the newest standards/trends on any branch: list where they differ from this checkout so you can merge them in
for f in playbook/STANDARDS.md playbook/TRENDS.md; do
  for ref in origin/main $(git for-each-ref --format='%(refname:short)' 'refs/remotes/origin/claude/*'); do
    if git cat-file -e "$ref:$f" 2>/dev/null && ! git diff --quiet "$ref" -- "$f" 2>/dev/null; then echo "note: $f differs on ${ref#origin/} (git diff $ref -- $f)"; fi
  done
done
echo "collected: $all ($(grep -c '^## ' "$all") notes files)"
