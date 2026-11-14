#!/usr/bin/env bash
# sni-proxy-start.sh — make sure the SNI proxy is running on 127.0.0.1:443.
# Idempotent: does nothing if the listener is already up.
# Started setsid-detached so it survives the exec session (same pattern as
# the rest of the live-view stack). Logs to sni-proxy.log in this workdir.
set -u
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG="$WORKDIR/sni-proxy.log"

if ss -ltn 2>/dev/null | grep -q "127.0.0.1:443 "; then
  exit 0
fi
setsid python3 "$WORKDIR/sni-proxy.py" >> "$LOG" 2>&1 < /dev/null &
# Poll up to ~6s for the listener (python startup can take a moment).
for _ in 1 2 3 4 5 6 7 8 9 10 11 12; do
  sleep 0.5
  if ss -ltn 2>/dev/null | grep -q "127.0.0.1:443 "; then
    echo "sni-proxy started"
    exit 0
  fi
done
echo "sni-proxy FAILED to start — see $LOG" >&2
exit 1
