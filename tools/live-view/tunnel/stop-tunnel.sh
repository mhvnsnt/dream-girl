#!/usr/bin/env bash
# Stop the localhost.run public tunnel for the live view.
# Kills the ssh tunnel process (matched by its exact ProxyCommand line).
# The local live-view servers (Xvnc/websockify/ttyd) are NOT touched —
# use tools/live-view/stop-live-view.sh for those.
# Usage: bash tools/live-view/tunnel/stop-tunnel.sh
set -e
pkill -f "ssh -o ProxyCommand=.*nokey@localhost.run" 2>/dev/null || true
sleep 1
if pgrep -f "ssh.*nokey@localhost.run" >/dev/null 2>&1; then
    echo "Tunnel ssh still running (try again or kill by pid)."
    pgrep -af "ssh.*nokey@localhost.run" || true
    exit 1
fi
echo "Tunnel stopped."
