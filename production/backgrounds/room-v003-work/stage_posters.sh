#!/bin/bash
# stage_posters.sh — stage the v003 APPROVED poster mix (52 files) from the
# room-poster-mix lane into the repo's texture pool (production/backgrounds/textures/).
# Verifies count + PNG validity + manifest before copying. Removes the old
# poster_u staging from textures/ (the V1 pack source is preserved in the room
# lane workdir work/posters/ + generator make_posters.py).
# Never overwrites poster_0..11.png (Quezada room pool).
set -eu
SRC="$HOME/workspace/_room-poster-mix-20261114/work/mix"
MANIFEST="$HOME/workspace/_room-poster-mix-20261114/work/MIX-MANIFEST.md"
DST="$HOME/workspace/dream-girl/production/backgrounds/textures"
[ -f "$MANIFEST" ] || { echo "ABORT: $MANIFEST missing (mix lane not done)"; exit 2; }
n=$(ls "$SRC"/poster_m*.png 2>/dev/null | wc -l)
[ "$n" -eq 52 ] || { echo "ABORT: found $n poster_m files, need 52"; exit 2; }
python3 - "$SRC" << 'EOF'
import sys, glob
from PIL import Image
for p in sorted(glob.glob(sys.argv[1] + "/poster_m*.png")):
    im = Image.open(p); im.verify()
    im2 = Image.open(p)
    assert im2.size == (600, 850), f"{p} size {im2.size} != 600x850"
print("all 52 PNGs valid, 600x850")
EOF
cp "$SRC"/poster_m*.png "$DST"/
cp "$MANIFEST" "$DST"/MIX-MANIFEST-v003.md
rm -f "$DST"/poster_u*.png
echo "removed old poster_u staging from $DST (V1 source preserved in room lane workdir)"
ls "$DST"/poster_m*.png | wc -l
echo "staged 52 poster_m files + MIX-MANIFEST-v003.md into $DST"
