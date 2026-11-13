#!/usr/bin/env bash
# zrok-share.sh — keep the RESERVED public zrok share alive.
# Called by the live-view watchdog (dreamgirl-live-view-watchdog, 5 min).
# If the zrok share is down (URL not answering 200), restart it detached.
# If it is up, do nothing.
#
# The share must be RESERVED (name fmmg-live in the public namespace) so the
# URL never rotates: https://fmmg-live.share.zrok.io
set -u
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ZROK="$WORKDIR/zrok-bin/zrok2"
NAME="${ZROK_RESERVED_NAME:-fmmg-live}"
NAMESPACE="${ZROK_NAMESPACE:-public}"
TARGET="${ZROK_TARGET:-http://127.0.0.1:6080}"
URL="https://${NAME}.share.zrok.io"
URL_FILE="$WORKDIR/zrok-url.txt"
LOG="$WORKDIR/zrok-share.log"

log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') [zrok-share] $*" >> "$LOG"; }

# Is the public URL answering? (zrok shows an anti-phishing interstitial on
# first visit for unverified free accounts — that still returns HTTP 200.)
if curl -s -o /dev/null -w "%{http_code}" --max-time 15 "${URL}/vnc.html" 2>/dev/null | grep -q "^200$"; then
  exit 0
fi

# URL is down — is a share process already running (maybe still starting)?
if pgrep -f "zrok2 share public" >/dev/null 2>&1; then
  log "URL down but a share process is running — leaving it alone"
  exit 0
fi

# No share running — restart it detached (setsid survives the exec session).
log "URL down and no share process — restarting reserved share ${NAMESPACE}:${NAME} -> ${TARGET}"
setsid "$ZROK" share public "$TARGET" -n "${NAMESPACE}:${NAME}" --open --headless >> "$LOG" 2>&1 < /dev/null &
echo "https://${NAME}.share.zrok.io" > "$URL_FILE"
log "share restarted (pid $!)"
