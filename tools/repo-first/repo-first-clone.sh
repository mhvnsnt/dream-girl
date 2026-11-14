#!/usr/bin/env bash
# repo-first-clone.sh — blobless + single-branch + cone sparse checkout.
# Usage:
#   repo-first-clone.sh <repo-url-or-slug> <target-dir> <branch> <dir1> [dir2 ...]
# Example:
#   repo-first-clone.sh mhvnsnt/dream-girl ~/work/dg main docs/production tools/posters
#   repo-first-clone.sh https://github.com/mhvnsnt/dream-girl.git ~/work/dg main docs/production
#
# What it does:
#   - clones with --filter=blob:none (no file contents downloaded up front)
#   - --single-branch (one branch's commits/trees only; dream-girl has 300+ branches)
#   - --no-checkout, then cone sparse-checkout of ONLY the dirs you name
#   - on-demand blob fetch happens automatically the first time git needs a file
#     outside the sparse set (e.g. `git show main:docs/BIBLE.md`)
#   - to widen the checkout later:  git sparse-checkout add <dir>
#   - to list what's checked out:   git sparse-checkout list
#
# Measured on this VM (2026-11-14): dream-girl main, blobless+single-branch
# clone = 6 s, 800 KB; + sparse checkout of docs/production = 2.6 MB total,
# versus the 5.5 GB full clone. Edit/commit/push from the sparse clone verified
# on origin (demo branch, commit 5630d96bbb477963b3bf1cc4b80379734c714ac3).
set -euo pipefail

if [ "$#" -lt 4 ]; then
  echo "usage: $0 <repo> <target-dir> <branch> <dir1> [dir2 ...]" >&2
  exit 2
fi

REPO="$1"; TARGET="$2"; BRANCH="$3"; shift 3
DIRS=("$@")

case "$REPO" in
  *://*|git@*) URL="$REPO" ;;
  */*)          URL="https://github.com/${REPO}.git" ;;
  *)            echo "repo must be a URL or owner/name slug" >&2; exit 2 ;;
esac

if [ -e "$TARGET" ]; then
  echo "target already exists: $TARGET" >&2; exit 3
fi

git clone --filter=blob:none --single-branch --branch "$BRANCH" --no-checkout "$URL" "$TARGET"
cd "$TARGET"
git sparse-checkout init --cone
git sparse-checkout set "${DIRS[@]}"
git checkout "$BRANCH"

echo "---"
echo "sparse clone ready: $TARGET"
du -sh . .git
echo "checked-out dirs:"
git sparse-checkout list
