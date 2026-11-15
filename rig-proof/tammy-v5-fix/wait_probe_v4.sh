#!/bin/bash
# wait_probe_v4.sh — Tammy base-fix v4 probe waiter (workdir, NOT /tmp).
# On gap (0 other Blenders + MemAvailable >= 3.5GB, 180-min window):
#   run probe_v4.py on the v3 blend (inspect-only, no save), log to work/.
# NEVER run Blender into a pressured machine.
set -u
WORK="/home/hatch/workspace/_tammy-base-fix-v5-20261114/work"
BLENDER="/home/hatch/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender"
LOG="$WORK/wait_probe_v4.log"
MAX_WAIT_MIN=180

log() {
    local line="[$(date '+%H:%M:%S')] $*"
    echo "$line"
    echo "$line" >> "$LOG" 2>/dev/null || echo "$line" >> /tmp/wait_probe_v4.log
}

gap_ok() {
    local others avail
    others=$(pgrep -x blender | wc -l)
    avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
    [ "$others" -eq 0 ] && [ "$avail" -ge 3500000 ]
}

log "START wait_probe_v4.sh (max ${MAX_WAIT_MIN} min)"
i=0
while [ "$i" -lt "$MAX_WAIT_MIN" ]; do
    if gap_ok; then
        others=$(pgrep -x blender | wc -l)
        avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
        log "GAP: others=$others avail=${avail}KB"
        break
    fi
    i=$((i + 1))
    if [ $((i % 10)) -eq 0 ]; then
        others=$(pgrep -x blender | wc -l)
        avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
        log "waiting: check $i/$MAX_WAIT_MIN others=$others avail=${avail}KB"
    fi
    sleep 60
done
if [ "$i" -ge "$MAX_WAIT_MIN" ]; then
    log "TIMEOUT: no gap in $MAX_WAIT_MIN min — exiting (resume: rerun this script)"
    exit 2
fi

log "PROBE: running probe_v4.py on v3 blend..."
xvfb-run -a env -u PYTHONPATH "$BLENDER" -b --factory-startup \
    "$WORK/tammy_v5_fix_v3.blend" --python "$WORK/scripts/probe_v4.py" \
    > /tmp/probe_v4_run.log 2>&1
rc=$?
cp /tmp/probe_v4_run.log "$WORK/probe_v4_run.log" 2>/dev/null || true
if [ $rc -ne 0 ]; then
    log "FATAL: probe failed (rc=$rc) — see probe_v4_run.log"
    exit 1
fi
grep "^\[PROBE\]" /tmp/probe_v4_run.log >> "$LOG" 2>/dev/null || true
log "PROBE DONE: probe_v4_run.log in work/ — design reshape_v4.py from these numbers"
exit 0
