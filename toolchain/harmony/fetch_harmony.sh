#!/usr/bin/env bash
# Fetch Toon Boom Harmony 27.1 Premium (Linux) from this repo's private
# GitHub release, reassemble the split parts, and sha256-verify everything.
# Nobody re-downloads from Toon Boom: the release is the source of record.
#
# Usage:
#   toolchain/harmony/fetch_harmony.sh [--dir DIR] [--keep-parts]
#
# Output: $DIR/HAR271-PRM-lnx-25756.tgz (default DIR: /var/tmp/harmony-dist)
# Prints HARMONY_TGZ=<path> and FETCH-HARMONY-OK on success.
# Needs: gh (authenticated with read access to mhvnsnt/dream-girl), sha256sum.
# Disk: ~2.1 GB peak while parts and the joined file coexist (parts are
# deleted after a verified join unless --keep-parts).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
RELEASE_REPO="${RELEASE_REPO:-mhvnsnt/dream-girl}"
RELEASE_TAG="${RELEASE_TAG:-toolchain-harmony-27.1-v1}"
NAME=HAR271-PRM-lnx-25756.tgz
DIR="${HARMONY_DIST:-/var/tmp/harmony-dist}"
KEEP_PARTS=0
while [ $# -gt 0 ]; do
  case "$1" in
    --dir) DIR="$2"; shift 2;;
    --keep-parts) KEEP_PARTS=1; shift;;
    -h|--help) sed -n '2,14p' "$0"; exit 0;;
    *) echo "usage: $0 [--dir DIR] [--keep-parts]" >&2; exit 2;;
  esac
done
mkdir -p "$DIR"
cd "$DIR"
SUMS="$HERE/SHA256SUMS"
WANT="$(awk -v n="$NAME" '$2==n{print $1}' "$SUMS")"

if [ -f "$NAME" ] && [ "$(sha256sum "$NAME" | awk '{print $1}')" = "$WANT" ]; then
  echo "already present and verified: $DIR/$NAME"
  echo "HARMONY_TGZ=$DIR/$NAME"; echo FETCH-HARMONY-OK; exit 0
fi

command -v gh >/dev/null || { echo "FATAL: gh CLI not found (install gh and run 'gh auth login')" >&2; exit 1; }
avail_kb="$(df -Pk "$DIR" | awk 'NR==2{print $4}')"
[ "$avail_kb" -gt 2300000 ] || echo "WARN: only $((avail_kb/1024)) MiB free in $DIR; ~2.1 GB needed"

echo "--- downloading parts from $RELEASE_REPO @ $RELEASE_TAG ---"
gh release download "$RELEASE_TAG" -R "$RELEASE_REPO" --dir "$DIR" --clobber --pattern "$NAME.part*"

echo "--- verifying parts ---"
grep "\.part[0-9]*\$" "$SUMS" | sha256sum -c -
echo "--- joining ---"
cat $(ls "$NAME".part* | sort) > "$NAME.tmp"
GOT="$(sha256sum "$NAME.tmp" | awk '{print $1}')"
if [ "$GOT" != "$WANT" ]; then
  echo "SHA-FAIL $NAME want=$WANT got=$GOT" >&2; rm -f "$NAME.tmp"; exit 1
fi
mv "$NAME.tmp" "$NAME"
echo "OK $NAME sha256=$GOT size=$(stat -c%s "$NAME")"
[ "$KEEP_PARTS" -eq 1 ] || rm -f "$NAME".part*
echo "HARMONY_TGZ=$DIR/$NAME"
echo FETCH-HARMONY-OK
