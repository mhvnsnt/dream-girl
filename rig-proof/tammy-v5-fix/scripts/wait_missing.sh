#!/bin/bash
# wait_missing.sh — RAM-gated waiter for the 2 missing before-stills.
# Polls every 60s for: 0 other Blender processes AND MemAvailable >= 3.5GB.
# Then runs render_missing.py once. Max 90 min. Logs to work/renders/wait_missing.log.
# Never kills anything; only waits for a quiet window.
LOG=/home/hatch/workspace/_tammy-base-fix-v5-20261114/work/renders/wait_missing.log
WORK=/home/hatch/workspace/_tammy-base-fix-v5-20261114/work
BLENDER=/home/hatch/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender
echo "$(date -u +%FT%TZ) waiter started (pid $$)" >> "$LOG"
for i in $(seq 1 90); do
  OTHERS=$(pgrep -x blender | grep -v "^$$$" | wc -l)
  AVAIL=$(grep MemAvailable /proc/meminfo | awk '{print $2}')
  echo "$(date -u +%FT%TZ) check $i: others=$OTHERS avail=${AVAIL}KB" >> "$LOG"
  if [ "$OTHERS" -eq 0 ] && [ "$AVAIL" -ge 3500000 ]; then
    echo "$(date -u +%FT%TZ) GAP FOUND — rendering missing stills" >> "$LOG"
    cd "$WORK" && timeout 600 xvfb-run -a env -u PYTHONPATH "$BLENDER" -b --factory-startup tammy_v5_fix.blend --python scripts/render_missing.py >> "$LOG" 2>&1
    echo "$(date -u +%FT%TZ) render exit=$? — stills: $(ls renders/before_face_34.png renders/before_hand_R.png 2>/dev/null | wc -l)/2 present" >> "$LOG"
    exit 0
  fi
  sleep 60
done
echo "$(date -u +%FT%TZ) waiter EXPIRED after 90 min — no gap" >> "$LOG"
exit 1
