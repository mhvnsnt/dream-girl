#!/usr/bin/env bash
# Start the live-view stack. Run from a persistent background session
# (agent exec background:true) — NOT as nohup children of a one-shot shell:
# the runtime tears the process group down when a one-shot session ends.
# Ports: VNC 5910 (display :10) | noVNC 6080 | ttyd 7681
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
LIVE="$HOME/workspace/_live-view-novnc-20261112"
mkdir -p "$LIVE/logs"
# 1. TigerVNC X server = the display itself (also the VNC server)
/usr/bin/Xvnc :10 -geometry 1280x1024 -depth 24 -rfbport 5910 \
  -SecurityTypes None -localhost no -nolisten tcp \
  > "$LIVE/logs/xvnc.log" 2>&1 &
echo "Xvnc :10 pid $! (VNC 5910)"
# 2. websockify serves real noVNC and bridges WebSocket -> VNC
"$LIVE/venv/bin/websockify" --web "$LIVE/novnc" 6080 localhost:5910 \
  > "$LIVE/logs/websockify.log" 2>&1 &
echo "websockify pid $! (noVNC http://<host>:6080/vnc.html)"
# 3. ttyd = terminal-over-web (second live stream of the shell)
"$LIVE/ttyd" -p 7681 -i 0.0.0.0 bash \
  > "$LIVE/logs/ttyd.log" 2>&1 &
echo "ttyd pid $! (http://<host>:7681)"
echo "Desktop apps (run after the servers are up):"
echo "  Blender GUI:  env -u PYTHONPATH DISPLAY=:10 <blender-5.2.4>/blender"
echo "  Terminal:     LD_LIBRARY_PATH=$LIVE/libtinfo5-root/lib/x86_64-linux-gnu DISPLAY=:10 $LIVE/xterm-root/usr/bin/xterm"
echo "  Browser:      DISPLAY=:10 chromium --no-sandbox --disable-gpu (Playwright build; /opt/meta-chromium is policy-locked)"
