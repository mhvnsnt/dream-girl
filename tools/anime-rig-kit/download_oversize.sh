#!/usr/bin/env bash
# download_oversize.sh — fetch the oversize Anime Rig Kit assets from the
# GitHub Release anime-rig-kit-20261114 (mhvnsnt/dream-girl), verify SHA-256,
# and unpack them into the kit dirs. Run from tools/anime-rig-kit/.
# The Release does not exist yet at the time this script was written —
# create it first: gh release create anime-rig-kit-20261114 \
#   release-staging/*.zip <mpfb zip> <rhubarb zip> --repo mhvnsnt/dream-girl
set -euo pipefail
KIT="$(cd "$(dirname "$0")" && pwd)"
REL="anime-rig-kit-20261114"
REPO="mhvnsnt/dream-girl"
TMP="$KIT/.oversize-tmp"
mkdir -p "$TMP"
cd "$TMP"

# file | bytes | sha256 | unpack-to (relative to KIT; "-" = keep as file in place)
ASSETS=(
"cat5-spine2d-20261114.zip|641837636|7f51c1bfb90ca8fbfadbdebab2b4b8f04ecbd83cf9ab9cdb2461f3cbb77503cf|cat5-spine2d"
"cat6-andy-stack-20261114.zip|251203484|32287a0726228bea6e40c1dde633c4724e270d8f8eb043dde64610a4c9c98edc|cat6-andy-stack"
"makehuman_system_assets_cc0.zip|280737770|b542127a8e25547c7c29c19f2d1d2adb9a664c80396ecd694095dbc8028a0107|cat4-character-creation/mpfb2"
"Rhubarb-Lip-Sync-1.14.0-Linux.zip|87225003|a9a9074862cff47b2d59b8bf399a678a3b0b74f9452ad6ad94cb292913dd8667|cat1-2d-rig/rhubarb-lip-sync"
)

if command -v gh >/dev/null 2>&1; then
  echo "downloading via gh release download ..."
  gh release download "$REL" --repo "$REPO" --dir "$TMP"
else
  echo "gh not found — download the 4 files by hand from:"
  echo "https://github.com/$REPO/releases/tag/$REL"
  echo "into $TMP, then re-run this script."
  exit 1
fi

for row in "${ASSETS[@]}"; do
  IFS='|' read -r file bytes sha dest <<< "$row"
  echo "== $file"
  [ -f "$file" ] || { echo "MISSING: $file"; exit 1; }
  got_size=$(stat -c%s "$file")
  [ "$got_size" = "$bytes" ] || { echo "SIZE MISMATCH: $file ($got_size != $bytes)"; exit 1; }
  echo "$sha  $file" | sha256sum -c - || exit 1
  mkdir -p "$KIT/$dest"
  unzip -q -o "$file" -d "$KIT/$dest"
  echo "unpacked -> $dest"
done

echo "All oversize assets verified + unpacked. Cleaning tmp."
rm -rf "$TMP"
