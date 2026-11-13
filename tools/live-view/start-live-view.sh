#!/usr/bin/env bash
# Start the live-view stack. Run from a persistent background session
# (agent exec background:true) — NOT as nohup children of a one-shot shell:
# the runtime tears the process group down when a one-shot session ends.
# Ports: VNC 5910 (display :10) | noVNC 6080 | ttyd 7681
#
# LAG NOTE (see LAG.md): Xvnc runs -depth 24. Restarting at -depth 16 would
# halve the raw pixel data and speed up updates, but it requires restarting
# Xvnc (drops the display, the desktop apps, and any connected noVNC
# clients) and relaunching the apps. Apply it at the next natural restart,
# not while the owner is watching. To apply: change -depth 24 to -depth 16
# below, restart the stack, relaunch the desktop apps, re-measure.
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
# 4. Desktop apps — ALL work happens on :10 so the owner sees it live.
#    Run these AFTER the servers are up, each as its own persistent
#    background session (agent exec background:true).
#    Blender GUI (~670MB): check `free -m` first; do NOT starve a running
#    render, and do NOT launch a second Blender GUI while one is running.
#    It takes ~1-2 min to first draw (software GL); dismiss the splash
#    with Escape.
echo "Desktop apps (each as its own persistent background session):"
echo "  Blender GUI:  env -u PYTHONPATH DISPLAY=:10 <blender-5.2.4>/blender --factory-startup"
echo "  Terminal:     LD_LIBRARY_PATH=$LIVE/libtinfo5-root/lib/x86_64-linux-gnu DISPLAY=:10 $LIVE/xterm-root/usr/bin/xterm -geometry 128x15+0+724 -title LIVE-TERMINAL-FFMPEG"
echo "  Browser:      DISPLAY=:10 chromium --no-sandbox --disable-gpu (Playwright build; /opt/meta-chromium is policy-locked). ON DEMAND ONLY — do not launch while memory is tight or a render is running (OOM risk)."
echo "Public URL: bash tools/live-view/tunnel/start-tunnel.sh (open it immediately — it rotates in 1-7 min)."
