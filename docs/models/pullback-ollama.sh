#!/bin/bash
# Pull back the MGuide Ollama model store from the store release, restore the
# Ollama layout (blobs/ + manifests/ + metadata/), verify every blob.
# Usage: docs/models/pullback-ollama.sh [dest-dir]
#   (default: ~/workspace/mguide/.runtime/models)
# Source of truth:
# https://github.com/mhvnsnt/clouddog-storage/releases/tag/ollama-mguide-models-20261111
# Each blob file is named by its own sha256 — verification is self-checking:
# sha256sum of the restored file must equal the hex in its filename.
set -e
TAG="ollama-mguide-models-20261111"
REPO="mhvnsnt/clouddog-storage"
DEST="${1:-$HOME/workspace/mguide/.runtime/models}"
mkdir -p "$DEST/blobs" "$DEST/manifests/registry.ollama.ai/library/qwen2.5" \
  "$DEST/manifests/registry.ollama.ai/library/nomic-embed-text" "$DEST/metadata"
cd "$DEST"
gh release download "$TAG" --repo "$REPO" --pattern 'blobs-*' --pattern 'manifests-*' \
  --pattern 'metadata-*' --clobber
# restore layout: blobs-sha256-<hex>[.segNN] -> blobs/sha256-<hex>
for f in blobs-sha256-*; do
  [ -e "$f" ] || continue
  case "$f" in
    *.seg*) base="${f%.seg*}"; cat "$f" >> "blobs/${base#blobs-}.part" ;;
    *) cp -f "$f" "blobs/${f#blobs-}" ;;
  esac
  rm -f "$f"
done
# reassemble split blobs (parts were appended in glob order: seg01..segNN)
for p in blobs/*.part; do
  [ -e "$p" ] || continue
  mv -f "$p" "${p%.part}"
done
# restore manifests + metadata
mv -f manifests-qwen2.5-1.5b manifests/registry.ollama.ai/library/qwen2.5/1.5b
mv -f manifests-nomic-embed-text-latest manifests/registry.ollama.ai/library/nomic-embed-text/latest
for m in metadata-*.json; do
  [ -e "$m" ] || continue
  mv -f "$m" "metadata/${m#metadata-}"
done
# verify: every blob's sha256 must equal the hex in its filename
fail=0
for b in blobs/sha256-*; do
  want="${b#blobs/sha256-}"
  got=$(sha256sum "$b" | cut -d' ' -f1)
  if [ "$got" != "$want" ]; then echo "HASH-FAIL $b"; fail=1; fi
done
[ "$fail" = 0 ] || { echo "PULLBACK-FAILED"; exit 1; }
echo "PULLBACK-OK ollama models -> $DEST"
