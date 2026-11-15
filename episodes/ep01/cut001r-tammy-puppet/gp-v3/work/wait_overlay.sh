#!/bin/bash
# Wait for a RAM gap, then build the GP overlay + v3 skeleton in Blender (headless).
# Gap rule (same as the studio watcher / v003 waiter): 0 other Blenders +
# MemAvailable >= 4500 MB, 3 consecutive checks, max 180 min.
# NEVER run Blender into a pressured machine — OOM kills running lanes' Blenders.
set -u
WORK=~/workspace/_tammy-puppet-rebuild-gp-20261114/work
LOG="$WORK/wait_overlay.log"
BLENDER=~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender
export BLENDER
MAX_MIN=${1:-180}
echo "[$(date -u +%H:%M:%S)] wait_overlay start, max ${MAX_MIN} min" | tee -a "$LOG"
consec=0
start=$(date +%s)
while true; do
  others=$(pgrep -x blender | grep -v $$ | wc -l)
  avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
  echo "[$(date -u +%H:%M:%S)] check: avail=${avail}KB others=${others} consec=${consec}" >> "$LOG"
  if [ "$others" -eq 0 ] && [ "$avail" -ge 4500000 ]; then
    consec=$((consec+1))
  else
    consec=0
  fi
  if [ "$consec" -ge 3 ]; then
    echo "[$(date -u +%H:%M:%S)] GAP HELD x3 — building overlay" | tee -a "$LOG"
    break
  fi
  elapsed=$(( ($(date +%s) - start) / 60 ))
  if [ "$elapsed" -ge "$MAX_MIN" ]; then
    echo "[$(date -u +%H:%M:%S)] NO-GAP after ${MAX_MIN} min — exiting, retry later" | tee -a "$LOG"
    exit 2
  fi
  sleep 120
done
xvfb-run -a env -u PYTHONPATH "$BLENDER" -b --python "$WORK/build_overlay.py" >> "$LOG" 2>&1
code=$?
echo "[$(date -u +%H:%M:%S)] blender exit ${code}" | tee -a "$LOG"
if [ "$code" -eq 0 ] && [ -f "$WORK/cut001r_v3.blend" ]; then
  echo "[$(date -u +%H:%M:%S)] DONE — cut001r_v3.blend built" | tee -a "$LOG"
  exit 0
else
  echo "[$(date -u +%H:%M:%S)] FAILED — see log" | tee -a "$LOG"
  exit 1
fi
