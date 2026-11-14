#!/usr/bin/env bash
# run-zrok-share-proxied.sh — run the zrok reserved public share with its
# router dials forced through the egress proxy via the local SNI proxy.
#
# How it works:
#   1. Ensures the SNI proxy is listening on 127.0.0.1:443 (see sni-proxy.py).
#   2. Runs zrok2 share inside a NEW MOUNT NAMESPACE (unshare -m) where
#      /etc/hosts is bind-mounted to hosts.override — the 10 known NetFoundry
#      edge-router hostnames resolve to 127.0.0.1, so the ziti SDK's router
#      dials hit the SNI proxy instead of dialing direct (direct dials die
#      on the egress gateway's non-TLS bytes).
#   3. The SNI proxy reads the ClientHello SNI, CONNECTs to the router
#      through the egress proxy, and splices the TLS stream untouched.
#
# The mount namespace lives as long as this process tree — run it detached
# (setsid) exactly like the plain share, or let zrok-share-proxied.sh do it.
# The share is FOREGROUND here (zrok2 share blocks); the caller backgrounds it.
#
# No credentials in this file. Proxy auth is read from the environment by
# sni-proxy.py at runtime and never logged or written anywhere.
set -u
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIVE="$HOME/workspace/_live-view-novnc-20261112"
ZROK="$LIVE/zrok-bin/zrok2"
NAME="${ZROK_RESERVED_NAME:-fmmg-live}"
NAMESPACE="${ZROK_NAMESPACE:-public}"
TARGET="${ZROK_TARGET:-http://127.0.0.1:6080}"
HOSTS_OVERRIDE="$WORKDIR/hosts.override"
LOG="$LIVE/zrok-share.log"

# 1. SNI proxy up?
bash "$WORKDIR/sni-proxy-start.sh" || {
  echo "[run-zrok-share-proxied] SNI proxy is not running — aborting" >> "$LOG"
  exit 1
}

# 2. Sanity: hosts override must exist and contain router entries.
if ! grep -q "production.netfoundry.io" "$HOSTS_OVERRIDE"; then
  echo "[run-zrok-share-proxied] hosts.override has no router entries — aborting" >> "$LOG"
  exit 1
fi

# 3. Run the share in a mount namespace with the overridden /etc/hosts.
#    unshare -m: new mount namespace; the bind mount is visible only inside
#    it and dies with the namespace. Loopback networking is shared, so the
#    namespaced process reaches the SNI proxy on 127.0.0.1:443.
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') [run-zrok-share-proxied] starting proxied share ${NAMESPACE}:${NAME} -> ${TARGET}" >> "$LOG"
exec unshare -m bash -c '
  mount --bind "$1" /etc/hosts || exit 1
  exec "$2" share public "$3" -n "$4:$5" --open --headless >> "$6" 2>&1
' _ "$HOSTS_OVERRIDE" "$ZROK" "$TARGET" "$NAMESPACE" "$NAME" "$LOG"
