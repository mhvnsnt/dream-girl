#!/bin/bash
# Waiter: launch the LIVE STUDIO headed Blender ONLY when the machine is
# quiet — a GUI Blender needs ~1.1-1.9GB and gets OOM-killed if launched
# while another lane's headless render is running (proven 2026-11-14 ~13:00
# CT: two launches died right after "Read blend", no crash file = OOM kill).
# GO when: 0 other Blender processes AND MemAvailable >= 4500MB.
# Max 120 min, poll every 60 s. Never kills anything.
WORK=/home/hatch/workspace/_live-studio-20261114/work
LOG=$WORK/wait_launch.log
echo "$(date -u) studio launch waiter started (needs: 0 other Blenders + MemAvailable>=4500MB)" | tee -a "$LOG"
for i in $(seq 1 120); do
  MEM=$(awk '/MemAvailable/ {print $2/1024}' /proc/meminfo | cut -d. -f1)
  NB=$(pgrep -f "blender-5.2.4-linux-x64/blender" | wc -l)
  echo "$(date -u) check $i: MemAvailable=${MEM}MB other_blenders=$NB" | tee -a "$LOG"
  if [ "$NB" -eq 0 ] && [ "$MEM" -ge 4500 ]; then
    echo "$(date -u) GO: launching studio" | tee -a "$LOG"
    bash "$WORK/launch_studio.sh" >> "$LOG" 2>&1
    sleep 45
    if kill -0 "$(cat $WORK/studio.pid 2>/dev/null)" 2>/dev/null && grep -a -q "STUDIO-READY" "$WORK/studio.log"; then
      echo "$(date -u) STUDIO UP: pid $(cat $WORK/studio.pid), STUDIO-READY in log" | tee -a "$LOG"
      exit 0
    else
      echo "$(date -u) STUDIO LAUNCH UNVERIFIED (no STUDIO-READY yet); leaving waiter outcome to the log" | tee -a "$LOG"
      exit 0
    fi
  fi
  sleep 60
done
echo "$(date -u) studio launch waiter EXPIRED after 120 min without a quiet window" | tee -a "$LOG"
exit 2
