#!/bin/bash
# Pull back the WAI checkpoint from the store release, reassemble, verify.
# Usage: docs/models/pullback-wai.sh [dest-dir]
#   (default: ~/workspace/_dreamgirl-wardrobe-redo-20261111/models)
# Source of truth:
# https://github.com/mhvnsnt/clouddog-storage/releases/tag/wai-nsfw-illustrious-v150-20261111
set -e
TAG="wai-nsfw-illustrious-v150-20261111"
REPO="mhvnsnt/clouddog-storage"
DEST="${1:-$HOME/workspace/_dreamgirl-wardrobe-redo-20261111/models}"
FILE="waiNSFWIllustrious_v150.safetensors"
SHA="befc694a296f75e996488ebf9f9db8a1493bd059b6e704b975829e87d5aeb4fa"
mkdir -p "$DEST"
cd "$DEST"
gh release download "$TAG" --repo "$REPO" --pattern "$FILE.seg*" --clobber
cat "$FILE".seg* > "$FILE"
echo "$SHA  $FILE" | sha256sum -c -
rm -f "$FILE".seg*
echo "PULLBACK-OK $FILE -> $DEST"
