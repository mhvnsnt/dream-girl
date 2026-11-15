#!/bin/bash
# relaunch-watch.sh — poll for the quiet gap, launch the live studio when it arrives.
# Gap (standing waiter rule): 0 other Blenders AND MemAvailable >= 4500MB
# on 3 CONSECUTIVE checks. Cap 180 min, then stop.
# Owner decision 2026-11-14 ~14:32 CT: WAIT FOR THE GAP. Never kill/pause the
# proof driver or any in-progress render. Never lower the 4500MB bar.
# NOTE: the room v003 waiter is DEAD (pid 76508 gone, log stops check 62 at
# 19:56 UTC, v003 never rendered) — so v003 will NOT race us for the gap.
WORK=/home/hatch/workspace/_live-studio-20261114/work
LOG=$WORK/relaunch-watch.log
PIDFILE=$WORK/studio.pid
# bracket trick: the pattern matches the blender binary path but not this script's own cmdline
BLENDER_PAT='blender-5.2.4-linux-x64/blende[r]'
CAP_MIN=180

log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') $*" >> "$LOG"; }

log "WATCHER STARTED: gap = 0 other Blenders + MemAvailable >= 4500MB x3 consecutive, cap ${CAP_MIN} min"
CONSEC=0
START=$(date +%s)
while true; do
  NOW=$(date +%s)
  ELAPSED_MIN=$(( (NOW - START) / 60 ))
  if [ "$ELAPSED_MIN" -ge "$CAP_MIN" ]; then
    AVAIL_KB=$(grep MemAvailable /proc/meminfo | awk '{print $2}')
    NB=$(pgrep -f "$BLENDER_PAT" | wc -l)
    log "CAP REACHED (${CAP_MIN} min): other_blenders~$NB avail_kb=$AVAIL_KB — stopping, no launch"
    exit 1
  fi
  STUDIO_PID=""
  [ -f "$PIDFILE" ] && STUDIO_PID=$(cat "$PIDFILE")
  COUNT=0
  for P in $(pgrep -f "$BLENDER_PAT"); do
    if [ -n "$STUDIO_PID" ] && [ "$P" = "$STUDIO_PID" ]; then continue; fi
    COUNT=$((COUNT+1))
  done
  AVAIL_KB=$(grep MemAvailable /proc/meminfo | awk '{print $2}')
  AVAIL_MB=$((AVAIL_KB / 1024))
  if [ "$COUNT" -eq 0 ] && [ "$AVAIL_MB" -ge 4500 ]; then
    CONSEC=$((CONSEC+1))
    log "check: GAP candidate $CONSEC/3 (other_blenders=0 avail=${AVAIL_MB}MB)"
  else
    [ "$CONSEC" -gt 0 ] && log "check: gap broken (other_blenders=$COUNT avail=${AVAIL_MB}MB) — consecutive reset to 0"
    CONSEC=0
    log "check: other_blenders=$COUNT avail=${AVAIL_MB}MB"
  fi
  if [ "$CONSEC" -ge 3 ]; then
    log "GAP CONFIRMED x3 — launching studio via launch_studio.sh"
    "$WORK/launch_studio.sh" >> "$LOG" 2>&1
    sleep 5
    NEWPID=$(cat "$PIDFILE" 2>/dev/null)
    if kill -0 "$NEWPID" 2>/dev/null; then
      log "LAUNCHED: studio pid $NEWPID alive"
    else
      log "LAUNCH FAILED: pid $NEWPID not alive — see studio.log"
    fi
    exit 0
  fi
  sleep 120
done
