#!/bin/bash
# wait_render.sh — render the 001R plate at a given version when the machine is quiet.
# Usage: bash wait_render.sh v003 [samples]   (default samples 16)
# Fires only when: all 52 poster_m files + MIX-MANIFEST-v003.md staged (the v003
# APPROVED poster mix) AND 0 other Blender processes AND MemAvailable >= 4500 MB.
# Max wait 180 min. Log: work/render-<ver>.log
# FIX 2026-11-14: BLENDER must be EXPORTED — bgcommon.py reads $BLENDER from the
# environment. The previous waiter fired 14:52:55 CT and failed with
# "Blender 5.x not found" because BLENDER was only a shell variable.
set -u
VER="${1:-v003}"; SAMPLES="${2:-16}"
ROOT="$HOME/workspace/dream-girl"
WORK="$HOME/workspace/_room-detail-upgrade-20261114/work"
LOG="$WORK/render-$VER.log"
mkdir -p "$WORK"
echo "[$(date '+%F %T %Z')] waiter started for $VER (samples $SAMPLES)" | tee -a "$LOG"
echo "gate: 52 poster_m files + MIX-MANIFEST-v003.md in $ROOT/production/backgrounds/textures" | tee -a "$LOG"

missing=0
for i in $(seq -w 0 51); do
  [ -f "$ROOT/production/backgrounds/textures/poster_m$i.png" ] || { echo "MISSING poster_m$i.png" | tee -a "$LOG"; missing=1; }
done
[ -f "$ROOT/production/backgrounds/textures/MIX-MANIFEST-v003.md" ] || { echo "MISSING MIX-MANIFEST-v003.md" | tee -a "$LOG"; missing=1; }
if [ "$missing" = 1 ]; then echo "ABORT: approved mix not staged yet (run stage_posters.sh first)" | tee -a "$LOG"; exit 2; fi
echo "gate PASS: approved mix staged (52 poster_m + manifest)" | tee -a "$LOG"

BLENDER="$HOME/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender"
[ -x "$BLENDER" ] || BLENDER="blender"
export BLENDER
echo "BLENDER=$BLENDER" | tee -a "$LOG"
deadline=$(( $(date +%s) + 180*60 ))
n=0
while true; do
  n=$((n+1))
  avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
  others=$(pgrep -x blender | wc -l)
  # count blender processes other than any child of this script (none running yet, so all count)
  echo "[$(date '+%T')] check $n: avail=${avail}KB others=$others" >> "$LOG"
  if [ "$avail" -ge 4500000 ] && [ "$others" -eq 0 ]; then
    echo "[$(date '+%F %T %Z')] QUIET WINDOW — firing render $VER" | tee -a "$LOG"
    break
  fi
  [ "$(date +%s)" -ge "$deadline" ] && { echo "TIMEOUT 180min without a quiet window" | tee -a "$LOG"; exit 3; }
  sleep 60
done

cd "$ROOT" || exit 1
xvfb-run -a env -u PYTHONPATH python3 tools/bg/render_plates.py 001R --ver "$VER" --samples "$SAMPLES" >> "$LOG" 2>&1
rc=$?
echo "[$(date '+%F %T %Z')] render_plates exit=$rc" | tee -a "$LOG"
ls -la "$ROOT/production/backgrounds/plates/ep01/001R/" | tee -a "$LOG"
exit $rc
