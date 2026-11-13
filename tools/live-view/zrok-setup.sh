#!/usr/bin/env bash
# zrok-setup.sh — enable the zrok2 environment and start the RESERVED public
# share for the Dream Girl live desktop (noVNC on 6080).
#
# Usage:  ZROK_ENABLE_TOKEN='<token>' bash zrok-setup.sh
#         (token comes from the myzrok.io console after signup — NEVER commit
#          it to a file, chat, or the repo; it is consumed once by `zrok2 enable`
#          and stored by zrok itself in ~/.zrok2)
#
# Flow (zrok 2.0.9, namespaces replace the old `zrok reserve` / `zrok share reserved`):
#   1. zrok2 enable <token>            (once — creates ~/.zrok2 environment)
#   2. zrok2 create name -n public fmmg-live   (reserves the stable name)
#   3. zrok2 share public http://127.0.0.1:6080 -n public:fmmg-live --open --headless
#      (foreground share; URL https://fmmg-live.share.zrok.io — stable, never rotates)
#
# The share is long-running. For persistence the live-view watchdog
# (dreamgirl-live-view-watchdog, 5 min) calls zrok-share.sh, which restarts
# this share if it dies. Do NOT run the share as a nohup child of a one-shot
# exec — the runtime tears those down; use setsid-detached background sessions
# or the watchdog.
set -euo pipefail
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ZROK="$WORKDIR/zrok-bin/zrok2"
NAME="${ZROK_RESERVED_NAME:-fmmg-live}"
NAMESPACE="${ZROK_NAMESPACE:-public}"
TARGET="${ZROK_TARGET:-http://127.0.0.1:6080}"
URL_FILE="$WORKDIR/zrok-url.txt"

log() { echo "[zrok-setup] $*"; }

# --- 0. binary (download + sha256-verify if not present) --------------------
if [ ! -x "$ZROK" ]; then
  log "zrok2 binary not found — downloading v2.0.9 (Linux amd64)..."
  mkdir -p "$WORKDIR/zrok-bin"
  cd "$WORKDIR/zrok-bin"
  curl -sL -o zrok_2.0.9_linux_amd64.tar.gz "https://github.com/openziti/zrok/releases/download/v2.0.9/zrok_2.0.9_linux_amd64.tar.gz"
  echo "cce814e1f0036ea9bd6fc58363bd2b52468db903781d44defcf755349fca333f  zrok_2.0.9_linux_amd64.tar.gz" | sha256sum -c -
  tar -xzf zrok_2.0.9_linux_amd64.tar.gz
  log "zrok2 downloaded + verified."
  cd "$WORKDIR"
fi
"$ZROK" version | head -1

# --- 1. enable (once) -------------------------------------------------------
if "$ZROK" status >/dev/null 2>&1; then
  log "environment already enabled — skipping zrok2 enable"
else
  TOKEN="${ZROK_ENABLE_TOKEN:-${1:-}}"
  if [ -z "$TOKEN" ]; then
    echo "ERROR: no enable token. Set ZROK_ENABLE_TOKEN='<token from myzrok.io console>'" >&2
    echo "The token is shown in the myzrok.io console after signup (Account/Environments)." >&2
    exit 1
  fi
  log "enabling environment..."
  "$ZROK" enable "$TOKEN" --headless
  log "enabled."
fi

# --- 2. reserve the stable name (once; harmless if it already exists) -------
if "$ZROK" list names --json 2>/dev/null | grep -q "\"${NAME}\""; then
  log "reserved name ${NAMESPACE}:${NAME} already exists — skipping create"
else
  log "reserving name ${NAMESPACE}:${NAME}..."
  if ! "$ZROK" create name -n "$NAMESPACE" "$NAME"; then
    log "create name failed — name may be taken. Try another name:"
    log "  ZROK_RESERVED_NAME=fmmg-live-view (or dreamgirl-live) bash zrok-setup.sh"
    exit 1
  fi
  log "name reserved."
fi

# --- 3. start the reserved public share (foreground; watchdog restarts it) ---
echo "https://${NAME}.share.zrok.io" > "$URL_FILE"
log "starting reserved public share: https://${NAME}.share.zrok.io -> ${TARGET}"
log "(--open: anyone with the URL can open it — same no-login exposure as the old localhost.run link. Say so plainly.)"
exec "$ZROK" share public "$TARGET" -n "${NAMESPACE}:${NAME}" --open --headless
