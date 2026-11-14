#!/usr/bin/env bash
# zrok-share-proxied.sh — self-guarding wrapper for the PROXIED zrok share.
# Drop-in replacement for zrok-share.sh (same contract), for the watchdog:
#   - If the public URL answers 200, do nothing.
#   - If it is down and a (proxied) share process is already running, leave it.
#   - Otherwise restart the share via run-zrok-share-proxied.sh, detached.
# The plain zrok-share.sh is kept as-is for the localhost.run fallback path;
# the watchdog switches to THIS script once the proxied share is proven.
set -u
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIVE="$HOME/workspace/_live-view-novnc-20261112"
NAME="${ZROK_RESERVED_NAME:-fmmg-live}"
NAMESPACE="${ZROK_NAMESPACE:-public}"
URL="https://${NAME}.shares.zrok.io"
URL_FILE="$LIVE/zrok-url.txt"
LOG="$LIVE/zrok-share.log"

log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') [zrok-share-proxied] $*" >> "$LOG"; }

if curl -s -o /dev/null -w "%{http_code}" --max-time 15 "${URL}/vnc.html" 2>/dev/null | grep -q "^200$"; then
  exit 0
fi

if pgrep -f "zrok2 share public" >/dev/null 2>&1; then
  log "URL down but a share process is running — leaving it alone"
  exit 0
fi

log "URL down and no share process — restarting PROXIED share ${NAMESPACE}:${NAME}"
setsid bash "$WORKDIR/run-zrok-share-proxied.sh" >> "$LOG" 2>&1 < /dev/null &
echo "https://${NAME}.shares.zrok.io" > "$URL_FILE"
log "proxied share restarted (pid $!)"
