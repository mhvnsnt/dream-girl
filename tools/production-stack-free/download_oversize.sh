#!/usr/bin/env bash
# Download the oversize asset for the production-stack-free kit from the
# GitHub Release and verify size + SHA-256. Run from the kit directory.
set -euo pipefail
REPO="mhvnsnt/dream-girl"
TAG="production-stack-free-20261114"
FILE="charmorph-vitruvian.zip"
EXPECT_SIZE=1122993038
EXPECT_SHA="ac855071d57270318fa35367772af28d7125b3ed26f7eb1b4059ba840e4fa9ca"
OUT="${1:-$FILE}"
if [ -f "$OUT" ]; then
  echo "[skip] $OUT already exists — verifying"
else
  echo "[download] $TAG/$FILE"
  gh release download "$TAG" --repo "$REPO" --pattern "$FILE" --dir "$(dirname "$OUT")" --clobber
fi
SIZE=$(stat -c%s "$OUT")
if [ "$SIZE" != "$EXPECT_SIZE" ]; then
  echo "[FAIL] size $SIZE != expected $EXPECT_SIZE" >&2; exit 1
fi
SHA=$(sha256sum "$OUT" | awk '{print $1}')
if [ "$SHA" != "$EXPECT_SHA" ]; then
  echo "[FAIL] sha256 $SHA != expected $EXPECT_SHA" >&2; exit 1
fi
echo "[OK] $OUT size=$SIZE sha256=$SHA"
