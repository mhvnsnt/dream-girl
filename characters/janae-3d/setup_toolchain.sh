#!/usr/bin/env bash
# Stand up the Janae 3D toolchain from scratch (idempotent).
# Verifies: Blender 5.2.4, MPFB 2.0.18 extension, GNM v3 weights (hash gate).
set -u
BLENDER52="$HOME/workspace/_models-ship-20261109/intake/blender52/blender"
BLENDER42="$HOME/workspace/_cd2-tools/blender-4.2.23-linux-x64/blender"
GNM_DIR="$HOME/.cache/wh-gnm/v3_0"
GNM="$GNM_DIR/gnm_head.npz"
GNM_URL="https://huggingface.co/google/gnm-v3/resolve/main/v3_0/gnm_head.npz"
GNM_SIZE=53328601
GNM_SHA=61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb

echo "== Blender =="
[ -x "$BLENDER52" ] && echo "OK  Blender 5.2.4: $BLENDER52" || echo "MISSING Blender 5.2.4 at $BLENDER52"
[ -x "$BLENDER42" ] && echo "OK  Blender 4.2.23 (fallback): $BLENDER42" || echo "note: 4.2.23 fallback not present"

echo "== MPFB extension =="
SRC="$HOME/.config/blender/4.2/extensions/user_default/mpfb"
DST="$HOME/.config/blender/5.2/extensions/user_default/mpfb"
if [ -d "$DST/data/targets" ]; then
  echo "OK  MPFB present for Blender 5.2: $DST"
elif [ -d "$SRC/data/targets" ]; then
  mkdir -p "$(dirname "$DST")" && cp -r "$SRC" "$DST" && echo "OK  MPFB copied 4.2 -> 5.2 config: $DST"
else
  echo "MISSING MPFB extension. Install MPFB 2.0.18 (makehumancommunity/mpfb2 release)"
  echo "into a Blender extensions/user_default folder, then re-run this script."
fi

echo "== GNM weights (hard gate: size + SHA-256, WH #1684) =="
if [ ! -f "$GNM" ]; then
  mkdir -p "$GNM_DIR"
  echo "downloading $GNM_URL"
  curl -L --fail -o "$GNM.part" "$GNM_URL" && mv "$GNM.part" "$GNM"
fi
SZ=$(stat -c%s "$GNM" 2>/dev/null || echo 0)
SH=$(sha256sum "$GNM" 2>/dev/null | cut -d' ' -f1)
if [ "$SZ" = "$GNM_SIZE" ] && [ "$SH" = "$GNM_SHA" ]; then
  echo "OK  GNM weights verified: $GNM ($SZ B)"
else
  echo "REFUSED: weights mismatch (size=$SZ sha=$SH). Do not use this file."
  exit 1
fi
echo "== toolchain ready =="
