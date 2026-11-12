#!/usr/bin/env bash
# Reassemble the MiniMax H3 Image w4a8 set from GitHub release pieces.
# Usage (from repo root or this directory):
#   models/REASSEMBLE.sh [--download] [--dir DIR]
# --download uses `gh release download models-minimax-h3-w4a8-v1 -R mhvnsnt/dream-girl`
# Then concatenates part00–part06 into minimax_h3_image_pruned_w4a8.safetensors
# and sha256-verifies every piece against models/MANIFEST.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
DIR="$HERE"
DOWNLOAD=0
while [ $# -gt 0 ]; do
  case "$1" in
    --download) DOWNLOAD=1; shift;;
    --dir) DIR="$2"; shift 2;;
    *) echo "usage: $0 [--download] [--dir DIR]" >&2; exit 2;;
  esac
done
mkdir -p "$DIR"
MANIFEST="$HERE/MANIFEST"
if [ "$DOWNLOAD" -eq 1 ]; then
  gh release download models-minimax-h3-w4a8-v1 -R mhvnsnt/dream-girl --dir "$DIR" --clobber
fi

verify_one() {
  local name="$1" size="$2" sha="$3" f="$DIR/$name"
  [ -f "$f" ] || { echo "MISSING $f"; return 1; }
  local got_size got_sha
  got_size="$(stat -c%s "$f")"
  [ "$got_size" = "$size" ] || { echo "SIZE-FAIL $name want=$size got=$got_size"; return 1; }
  got_sha="$(sha256sum "$f" | awk '{print $1}')"
  [ "$got_sha" = "$sha" ] || { echo "SHA-FAIL $name want=$sha got=$got_sha"; return 1; }
  echo "OK $name"
}

fail=0
while read -r name size sha; do
  [ -n "${name:-}" ] || continue
  case "$name" in \#*) continue;; esac
  verify_one "$name" "$size" "$sha" || fail=1
done < <(awk 'NF==3 && $1 !~ /^#/' "$MANIFEST")
[ "$fail" -eq 0 ] || { echo "MANIFEST verify failed — not concatenating." >&2; exit 1; }

out="$DIR/minimax_h3_image_pruned_w4a8.safetensors"
if [ -s "$out" ]; then
  echo "already have $out ($(stat -c%s "$out") B) — not overwriting"
else
  cat "$DIR"/minimax_h3_image_pruned_w4a8.safetensors.part0{0,1,2,3,4,5,6} > "$out"
  echo "wrote $out ($(stat -c%s "$out") B)"
  echo "NOTE: no combined sha256 was published on the release; pieces were verified individually."
fi
echo "VAE: $DIR/minimax_h3_image_vae_fp16.safetensors"
echo "REASSEMBLE-OK"
