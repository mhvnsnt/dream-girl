#!/bin/bash
# Wait for the machine to be free of ANY Blender render, then report READY.
# Gate (ALL required): zero real Blender processes (ps + grep '[b]lender -b'
# — bracket trick so the check never matches its own cmdline) for 10
# consecutive 60s checks AND MemAvailable >= 3,000,000 kB.
# Timeout 6h. Logs to l3_wait2.log. Launches NO render itself.
LOG="$HOME/workspace/_dg-production-line-v4-20261114/reel/l3_wait2.log"
exec >>"$LOG" 2>&1
echo "WAIT2 START $(date -u +%FT%TZ) — gate: 10 quiet min (no blender -b at all) + MemAvailable>=3000000 kB"
quiet=0
for i in $(seq 1 360); do
  mem=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
  nblend=$(ps -eo args | grep '[b]lender -b' | wc -l)
  if [ "$nblend" -gt 0 ]; then
    quiet=0
    echo "$(date -u +%T) blender RUNNING n=$nblend mem=${mem}kB quiet=0/10"
  else
    quiet=$((quiet+1))
    echo "$(date -u +%T) blender ABSENT mem=${mem}kB quiet=$quiet/10"
    if [ "$quiet" -ge 10 ] && [ "$mem" -ge 3000000 ]; then
      echo "READY $(date -u +%FT%TZ) mem=${mem}kB"
      exit 0
    fi
  fi
  sleep 60
done
echo "TIMEOUT after 6h — machine never freed"
exit 2
