#!/usr/bin/env bash
# Start the localhost.run public tunnel for the live view (noVNC on 6080).
# Gives the live desktop a PUBLIC https URL that opens in any browser
# (including the chat's browser) — the VM has no public address of its own.
#
# How it works (all free, no account, no credential stored anywhere):
#   ssh -R 80:localhost:6080 nokey@localhost.run --output json
#   - localhost.run is a free SSH reverse tunnel (open source service,
#     no signup). The `nokey` user needs no SSH key.
#   - The SSH connection goes THROUGH the egress HTTP proxy via
#     proxy-command.py (reads the proxy URL from the https_proxy env var
#     at runtime — no secret in any file).
#   - `--output json` makes the server print a CloudEvent with the assigned
#     public address, e.g. {"address": "abc123.lhr.life", ...}.
#   - This script waits for that address, writes it to
#     current-tunnel-address.txt, and prints the public URL.
#
# ROTATION (honest limitation): the free/nokey domain ROTATES periodically
# (measured lifetimes: ~1 min, ~2-4 min, ~5 min, ~7 min). The URL is
# ephemeral. If the link stops working, re-run this script — it kills the
# old tunnel and starts a fresh one, then prints the NEW URL. Open the URL
# IMMEDIATELY (within a minute or two) — a URL handed over minutes ago is
# likely already dead. A stable, non-rotating domain needs a localhost.run
# account + SSH key (see README.md).
#
# NO LOGIN PROTECTION: the public URL has NO password. Anyone with the
# URL can open the noVNC page and see/control the live desktop. The VNC
# itself also has no password (SecurityTypes None). Do NOT share the URL
# publicly. This is the same tradeoff as a trycloudflare quick tunnel.
#
# Usage:
#   bash tools/live-view/tunnel/start-tunnel.sh
#   # prints: LIVE VIEW URL: https://<subdomain>.lhr.life/vnc.html
#   # also: tools/live-view/tunnel/current-tunnel-address.txt
# To stop: bash tools/live-view/tunnel/stop-tunnel.sh
set -e
TUNNEL_DIR="$(cd "$(dirname "$0")" && pwd)"
LIVE_DIR="$(cd "$TUNNEL_DIR/.." && pwd)"
# The live-view workdir holds the runtime logs + current address.
# Default to the lane workdir; override with LIVE_VIEW_WORKDIR.
WORKDIR="${LIVE_VIEW_WORKDIR:-$HOME/workspace/_live-view-novnc-20261112}"
mkdir -p "$WORKDIR"
LOG="$WORKDIR/localhost-run-json.log"
ADDR_FILE="$WORKDIR/current-tunnel-address.txt"

# If a tunnel is already running AND its saved URL still loads the noVNC
# page, report it instead of starting a duplicate. The free domain rotates,
# so a saved URL can go stale while the tunnel is up — verify it live.
if pgrep -f "ssh.*nokey@localhost.run" >/dev/null 2>&1 && [ -s "$ADDR_FILE" ]; then
    SAVED="$(cat "$ADDR_FILE")"
    if curl -s --max-time 15 -o /dev/null -w "%{http_code}" "https://$SAVED/vnc.html" 2>/dev/null | grep -q "^200$"; then
        echo "Tunnel already running. Current URL:"
        echo "LIVE VIEW URL: https://$SAVED/vnc.html"
        exit 0
    fi
    echo "Saved URL https://$SAVED/vnc.html is stale (rotated) — restarting the tunnel."
fi

# Kill any stale tunnel ssh (by exact match — not pkill -f on our own cmdline).
pkill -f "ssh -o ProxyCommand=.*nokey@localhost.run" 2>/dev/null || true
sleep 1

# Start the tunnel detached (nohup + disown so it survives this shell).
# The remote command `--output json` makes the server print the address JSON.
nohup ssh -o "ProxyCommand=python3 $TUNNEL_DIR/proxy-command.py %h %p" \
  -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null \
  -o ConnectTimeout=20 -o ServerAliveInterval=30 -o ServerAliveCountMax=3 \
  -R 80:localhost:6080 -- nokey@localhost.run --output json \
  > "$LOG" 2>&1 &
echo "Tunnel starting (ssh pid $!), waiting for the public address..."

# Wait up to 40s for the server to print the address JSON.
ADDR=""
for i in $(seq 1 40); do
    ADDR=$(grep -o '"address":"[^"]*"' "$LOG" 2>/dev/null | head -1 | cut -d'"' -f4 || true)
    if [ -n "$ADDR" ]; then break; fi
    sleep 1
done
if [ -z "$ADDR" ]; then
    echo "ERROR: no address in $LOG after 40s. Last log lines:"
    tail -5 "$LOG" 2>/dev/null || true
    echo "Troubleshooting: see tools/live-view/README.md (tunnel section)."
    exit 1
fi
echo "$ADDR" > "$ADDR_FILE"
echo "LIVE VIEW URL: https://$ADDR/vnc.html"
echo "Tip: open it immediately (it rotates in 1-7 min) with the tuned params:"
echo "  https://$ADDR/vnc.html?autoconnect=true&resize=scale&quality=4&compression=2"
echo "  (autoconnect + fit the screen + lower Tight quality so it updates faster on a phone)"
echo "Address also saved to $ADDR_FILE"
