#!/bin/bash
# L3 chunked finish — renders ONLY the missing L3 ranges via direct template
# calls with --push-start 1 --push-end 144 (full-beat push-in curve, so
# chunk frames are identical to a single full-run invocation).
# Ranges: 82-108, 109-144 (frames 1-81 already on disk from full runs).
# Skips a chunk whose frames all exist non-empty. Logs to l3_chunks.log.
# Run ONLY when no other Blender is running. After this, encode with:
#   python3 tools/comp/reel_build.py --only L3 --skip-blender
set -u
W="$HOME/workspace/_dg-production-line-v4-20261114"
BL="$HOME/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender"
TPL="$W/worktree/tools/comp/v4_comp_template.py"
OUT="$W/reel/L3/comp_frames"
LOG="$W/reel/l3_chunks.log"
exec >>"$LOG" 2>&1
echo "CHUNKS START $(date -u +%FT%TZ)"
for range in "82 108" "109 144"; do
  set -- $range; S=$1; E=$2
  missing=0
  for f in $(seq "$S" "$E"); do
    p=$(printf "%s/comp_%04d.png" "$OUT" "$f")
    [ -s "$p" ] || missing=$((missing+1))
  done
  if [ "$missing" -eq 0 ]; then echo "chunk $S-$E: all frames present, skipping"; continue; fi
  echo "chunk $S-$E: rendering ($missing missing) $(date -u +%T)"
  xvfb-run -a env -u PYTHONPATH "$BL" -b --python "$TPL" -- \
    --bg "$W/reel/_plates/bg-room-v2-1920.png" \
    --body-seq "$W/reel/L3/layers/body" \
    --secondary-seq "$W/reel/L3/layers/secondary" \
    --fx-seq "$W/reel/L3/layers/fx" \
    --fg "$HOME/workspace/dream-girl/episodes/ep01/cut101-quezada-morning/cut101-v2/plates/fg-bed-v2.png" \
    --tod morning --start "$S" --end "$E" \
    --out-dir "$OUT" --push-in 1.035 --push-start 1 --push-end 144 \
    --vignette-mask "$W/reel/_plates/vignette-mask.png"
  rc=$?
  echo "chunk $S-$E: blender rc=$rc $(date -u +%T)"
  [ "$rc" -ne 0 ] && { echo "CHUNK FAILED rc=$rc — stop, do not continue"; exit 1; }
done
n=$(ls "$OUT"/comp_*.png 2>/dev/null | wc -l)
echo "CHUNKS DONE $(date -u +%FT%TZ) frames on disk: $n/144"
[ "$n" -eq 144 ] && echo "L3 COMPLETE 144/144" || echo "L3 INCOMPLETE: $n/144 — re-run this script for missing ranges"
