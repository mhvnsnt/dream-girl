#!/bin/bash
# Pull back Chatterbox Nano TTS weights from the store release, reassemble, verify.
# Usage: docs/models/pullback-chatterbox.sh [dest-dir]
#   (default: ~/workspace/_dreamgirl-voiceweights-20261111/weights/chatterbox-nano)
# Source of truth:
# https://github.com/mhvnsnt/clouddog-storage/releases/tag/chatterbox-nano-20261111
# NOTE: the .gitattributes asset is stored as `default.gitattributes`
# (the upload API strips the leading dot) — this script renames it back.
set -e
TAG="chatterbox-nano-20261111"
REPO="mhvnsnt/clouddog-storage"
DEST="${1:-$HOME/workspace/_dreamgirl-voiceweights-20261111/weights/chatterbox-nano}"
mkdir -p "$DEST"
cd "$DEST"
gh release download "$TAG" --repo "$REPO" --clobber
# reassemble the three large files from their 256MiB pieces
for f in s3gen.safetensors t3_nano_v1.safetensors s3gen_meanflow.safetensors; do
  cat "$f".seg* > "$f"
  rm -f "$f".seg*
done
# the upload API stored .gitattributes as default.gitattributes
if [ -f default.gitattributes ]; then mv -f default.gitattributes .gitattributes; fi
# verify whole-file hashes
echo "b1852099306fd6a7814eb9d0bd10186caba7249596cc23868f78a0eefbfa5033  conds.pt" | sha256sum -c -
echo "f0921cab452fa278bc25cd23ffd59d36f816d7dc5181dd1bef9751a7fb61f63c  ve.safetensors" | sha256sum -c -
echo "2b78103c654207393955e4900aac14a12de8ef25f4b09424f1ef91941f161d4e  s3gen.safetensors" | sha256sum -c -
echo "72b110185087d945dbdf54dee4e333848e1811bdd5fd6cb16ceb8da50006f0c9  t3_nano_v1.safetensors" | sha256sum -c -
echo "d65cb687a2ed581ee6cc297e919ffefa63386944f42364ae13b78a594945514f  s3gen_meanflow.safetensors" | sha256sum -c -
echo "PULLBACK-OK chatterbox-nano -> $DEST"
