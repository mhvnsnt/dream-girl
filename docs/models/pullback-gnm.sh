#!/bin/bash
# Pull back GNM Head v3 weights from the store release.
# Usage: docs/models/pullback-gnm.sh [dest-dir]   (default: ~/.cache/wh-gnm/v3_0)
# Verifies sha256 after download. Source of truth:
# https://github.com/mhvnsnt/clouddog-storage/releases/tag/gnm-head-v3-20261111
set -e
TAG="gnm-head-v3-20261111"
REPO="mhvnsnt/clouddog-storage"
DEST="${1:-$HOME/.cache/wh-gnm/v3_0}"
SHA="61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb"
mkdir -p "$DEST"
gh release download "$TAG" --repo "$REPO" --pattern 'gnm_head.npz' --dir "$DEST" --clobber
echo "$SHA  $DEST/gnm_head.npz" | sha256sum -c -
echo "PULLBACK-OK gnm_head.npz -> $DEST"
