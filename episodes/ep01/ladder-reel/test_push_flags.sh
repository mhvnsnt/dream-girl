#!/bin/bash
# A/B test for the --push-start/--push-end template flags (added 2026-11-14).
# Renders L3 frames 1-2 TWICE into reel/_test_push/ (never into comp_frames):
#   A: no flags (old behavior: push-in 1.0@1 -> 1.035@2, a 3.5% zoom step)
#   B: --push-start 1 --push-end 144 (full-beat curve: ~0.02% step)
# Expectation: mean |frame1 - frame2| is LARGE for A and TINY for B.
# Run ONLY when no other Blender is running (2 frames, ~2 min total).
set -u
W="$HOME/workspace/_dg-production-line-v4-20261114"
BL="$HOME/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender"
TPL="$W/worktree/tools/comp/v4_comp_template.py"
OUT="$W/reel/_test_push"
mkdir -p "$OUT/A" "$OUT/B"
run() {
  local tag="$1"; shift
  xvfb-run -a env -u PYTHONPATH "$BL" -b --python "$TPL" -- \
    --bg "$W/reel/_plates/bg-room-v2-1920.png" \
    --body-seq "$W/reel/L3/layers/body" \
    --secondary-seq "$W/reel/L3/layers/secondary" \
    --fx-seq "$W/reel/L3/layers/fx" \
    --fg "$HOME/workspace/dream-girl/episodes/ep01/cut101-quezada-morning/cut101-v2/plates/fg-bed-v2.png" \
    --tod morning --start 1 --end 2 \
    --out-dir "$OUT/$tag" --push-in 1.035 \
    --vignette-mask "$W/reel/_plates/vignette-mask.png" "$@"
}
echo "== A: old behavior (push 1.0@1 -> 1.035@2) =="
run A
echo "== B: full-beat curve (push-start 1 push-end 144) =="
run B --push-start 1 --push-end 144
python3 - "$OUT" <<'EOF'
import sys
from PIL import Image, ImageChops
import numpy as np
out = sys.argv[1]
for tag in ("A", "B"):
    a = np.asarray(Image.open(f"{out}/{tag}/comp_0001.png").convert("RGB"), dtype=np.float32)
    b = np.asarray(Image.open(f"{out}/{tag}/comp_0002.png").convert("RGB"), dtype=np.float32)
    print(f"{tag}: mean|f1-f2| = {np.abs(a-b).mean():.4f}  max = {np.abs(a-b).max():.1f}")
print("EXPECT: A LARGE (3.5% zoom step), B TINY (~0.02% step).")
print("If B is tiny and A is large, the flags control the curve and chunking is valid.")
EOF
