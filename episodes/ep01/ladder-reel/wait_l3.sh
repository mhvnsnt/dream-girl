#!/bin/bash
# Wait for the quality-bar lane's tammy_proof_clip render to FULLY finish, then report READY.
# Gate (ALL required): NO Blender process rendering tammy_proof_clip for 10
# consecutive 60s checks AND MemAvailable >= 3,000,000 kB AND 168 frame PNGs
# (f*.png) present in their frames dir.
# Pattern is 'blender.*tammy_proof_clip' (NOT bare 'tammy_proof_clip'): bare
# matches any shell whose cmdline merely mentions the name — including the
# polling shells of this very lane — and false-fires RUNNING forever.
# Timeout 6h. Logs to l3_wait.log. Launches NO render itself.
LOG="$HOME/workspace/_dg-production-line-v4-20261114/reel/l3_wait.log"
FRAMES="$HOME/workspace/_blender-quality-bar-proof-20261114/frames"
exec >>"$LOG" 2>&1
echo "WAIT START $(date -u +%FT%TZ) — gate v3: 10 quiet min (blender.*tammy_proof_clip) + MemAvailable>=3000000 kB + f*.png==168"
quiet=0
for i in $(seq 1 360); do
  mem=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
  nframes=$(ls "$FRAMES"/f*.png 2>/dev/null | wc -l)
  if pgrep -f 'blender.*tammy_proof_clip' >/dev/null 2>&1; then
    quiet=0
    echo "$(date -u +%T) blocker RUNNING mem=${mem}kB frames=$nframes quiet=0/10"
  else
    quiet=$((quiet+1))
    echo "$(date -u +%T) blocker ABSENT mem=${mem}kB frames=$nframes quiet=$quiet/10"
    if [ "$quiet" -ge 10 ] && [ "$mem" -ge 3000000 ] && [ "$nframes" -ge 168 ]; then
      echo "READY $(date -u +%FT%TZ) mem=${mem}kB frames=$nframes"
      exit 0
    fi
  fi
  sleep 60
done
echo "TIMEOUT after 6h — blocker never cleared"
exit 2
