#!/usr/bin/env bash
# Stop the live-view stack.
pkill -f "Xvnc :10" || true
pkill -f "websockify.*6080" || true
pkill -f "ttyd.*7681" || true
pkill -f "xterm.*DISPLAY" || true
echo "live-view servers stopped (Blender/Chrome must be closed separately from the desktop or killed by pid)"
