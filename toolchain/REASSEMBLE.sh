#!/usr/bin/env bash
# Restore pinned studio DCC binaries from the mhvnsnt/dream-girl GitHub
# release (tag toolchain-dcc-v1), falling back to the official upstream
# URLs, then sha256-verify every file against toolchain/MANIFEST.
#
# Usage (from repo root or this directory):
#   toolchain/REASSEMBLE.sh --download [--dir DIR] [--install]
#   toolchain/REASSEMBLE.sh --dir DIR          # verify files already in DIR
#
# --install extracts Blender into $DEST (default: repo .toolchain/) and
# leaves Krita / Tahoma2D / Rhubarb archives there for setup_toolchain.sh
# to unpack. It does not change account settings or repo visibility.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/.." && pwd)"
DIR="${DIR:-$HERE/dist}"
DEST="${DEST:-$REPO/.toolchain}"
DOWNLOAD=0
INSTALL=0
RELEASE_TAG=toolchain-dcc-v1
RELEASE_REPO=mhvnsnt/dream-girl
while [ $# -gt 0 ]; do
  case "$1" in
    --download) DOWNLOAD=1; shift;;
    --install) INSTALL=1; shift;;
    --dir) DIR="$2"; shift 2;;
    --dest) DEST="$2"; shift 2;;
    -h|--help) sed -n '2,16p' "$0"; exit 0;;
    *) echo "usage: $0 [--download] [--install] [--dir DIR] [--dest DEST]" >&2; exit 2;;
  esac
done
mkdir -p "$DIR"
MANIFEST="$HERE/MANIFEST"

# Official upstream fallbacks (used only when the GitHub release asset is missing).
upstream_url() {
  case "$1" in
    blender-5.2.0-linux-x64.tar.xz)
      echo "https://download.blender.org/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz";;
    Tahoma2D-linux-clang.tar.gz)
      echo "https://github.com/tahoma2d/tahoma2d/releases/download/v1.6.3/Tahoma2D-linux-clang.tar.gz";;
    krita-6.0.4-x86_64.AppImage)
      echo "https://download.kde.org/stable/krita/6.0.4/krita-6.0.4-x86_64.AppImage";;
    Rhubarb-Lip-Sync-1.14.0-Linux.zip)
      echo "https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip";;
    *) return 1;;
  esac
}

if [ "$DOWNLOAD" -eq 1 ]; then
  if command -v gh >/dev/null 2>&1; then
    echo "--- trying GitHub release $RELEASE_REPO / $RELEASE_TAG ---"
    gh release download "$RELEASE_TAG" -R "$RELEASE_REPO" --dir "$DIR" --clobber \
      || echo "WARN: gh release download failed; will try official upstream URLs"
  else
    echo "WARN: gh not on PATH; will try official upstream URLs"
  fi
fi

verify_one() {
  local name="$1" size="$2" sha="$3" f="$DIR/$name"
  if [ ! -f "$f" ] && [ "$DOWNLOAD" -eq 1 ]; then
    local url
    url="$(upstream_url "$name" || true)"
    if [ -n "$url" ]; then
      echo "fetching $name from official URL"
      curl -fL --retry 3 -o "$f" "$url"
    fi
  fi
  [ -f "$f" ] || { echo "MISSING $f"; return 1; }
  local got_size got_sha
  got_size="$(stat -c%s "$f")"
  if [ "$size" != "0" ] && [ "$got_size" != "$size" ]; then
    echo "SIZE-FAIL $name want=$size got=$got_size"; return 1
  fi
  got_sha="$(sha256sum "$f" | awk '{print $1}')"
  [ "$got_sha" = "$sha" ] || { echo "SHA-FAIL $name want=$sha got=$got_sha"; return 1; }
  echo "OK $name ($got_size B)"
}

fail=0
while read -r name size sha; do
  [ -n "${name:-}" ] || continue
  case "$name" in \#*) continue;; esac
  verify_one "$name" "$size" "$sha" || fail=1
done < <(awk 'NF==3 && $1 !~ /^#/' "$MANIFEST")
[ "$fail" -eq 0 ] || { echo "MANIFEST verify failed." >&2; exit 1; }

if [ "$INSTALL" -eq 1 ]; then
  mkdir -p "$DEST"
  if [ ! -x "$DEST/blender-5.2.0-linux-x64/blender" ]; then
    echo "extracting Blender 5.2.0 into $DEST"
    tar -xJf "$DIR/blender-5.2.0-linux-x64.tar.xz" -C "$DEST"
  fi
  echo "archives left in $DIR — run ./setup_toolchain.sh --download-dcc to unpack Krita/Tahoma/Rhubarb, or unpack from $DIR yourself."
  echo "BLENDER=$DEST/blender-5.2.0-linux-x64/blender"
fi
echo "REASSEMBLE-OK"
