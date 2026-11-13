#!/usr/bin/env bash
# Live-view watchdog — keeps the noVNC stack + tunnel alive.
# Run every 5 min from cron. Restarts anything that died, regenerates the
# tunnel URL only when the saved one goes stale. Uses setsid-detached
# processes so the servers survive the cron run (background exec sessions
# get SIGTERM'd every ~2h by the runtime; setsid processes survive until
# a runtime restart, and the next cron run brings them back).
# NEVER touches the guardian Blender render or any other lane's work.
# Ports: VNC 5910 (display :10) | noVNC 6080 | ttyd 7681
LIVE="$HOME/workspace/_live-view-novnc-20261112"
LOG="$LIVE/logs/watchdog.log"
mkdir -p "$LIVE/logs"
stamp() { date '+%F %T CT'; }

is_listening() { ss -ltn 2>/dev/null | grep -q ":$1 "; }

# 1. Xvnc :10
if ! is_listening 5910; then
  echo "$(stamp) Xvnc DOWN — restarting :10" >> "$LOG"
  setsid /usr/bin/Xvnc :10 -geometry 1280x1024 -depth 24 -rfbport 5910 \
    -SecurityTypes None -localhost no -nolisten tcp \
    > "$LIVE/logs/xvnc.log" 2>&1 < /dev/null &
  sleep 2
  # New display = desktop apps are gone; relaunch the live terminal.
  LD_LIBRARY_PATH=$LIVE/libtinfo5-root/lib/x86_64-linux-gnu DISPLAY=:10 \
    setsid $LIVE/xterm-root/usr/bin/xterm -geometry 128x16+0+700 \
    -title "LIVE-GUARDIAN-WATCH" -e $LIVE/guardian-watch.sh \
    > "$LIVE/logs/xterm.log" 2>&1 < /dev/null &
fi

# 2. websockify (noVNC on 6080)
if ! is_listening 6080; then
  echo "$(stamp) websockify DOWN — restarting" >> "$LOG"
  setsid "$LIVE/venv/bin/websockify" --web "$LIVE/novnc" 6080 localhost:5910 \
    > "$LIVE/logs/websockify.log" 2>&1 < /dev/null &
  sleep 2
fi

# 3. ttyd (terminal on 7681)
if ! is_listening 7681; then
  echo "$(stamp) ttyd DOWN — restarting" >> "$LOG"
  setsid "$LIVE/ttyd" -p 7681 -i 0.0.0.0 bash \
    > "$LIVE/logs/ttyd.log" 2>&1 < /dev/null &
fi

# 4. Tunnel: regenerate ONLY if the saved URL is stale (not HTTP 200).
# The free localhost.run domain rotates every 1-7 min; a fresh URL is the
# mitigation until the forever-free account (stable subdomain) is set up.
ADDR_FILE="$LIVE/current-tunnel-address.txt"
NEED_TUNNEL=0
if ! pgrep -f "ssh.*nokey@localhost.run" >/dev/null 2>&1; then
  NEED_TUNNEL=1
elif [ -s "$ADDR_FILE" ]; then
  SAVED="$(cat "$ADDR_FILE")"
  if ! curl -s --max-time 12 -o /dev/null -w "%{http_code}" "https://$SAVED/vnc.html" 2>/dev/null | grep -q "^200$"; then
    NEED_TUNNEL=1
  fi
else
  NEED_TUNNEL=1
fi
if [ "$NEED_TUNNEL" = "1" ]; then
  echo "$(stamp) tunnel stale/down — regenerating" >> "$LOG"
  bash "$LIVE/tunnel-start.sh" >> "$LOG" 2>&1 || echo "$(stamp) tunnel-start FAILED" >> "$LOG"
fi

echo "$(stamp) watchdog pass done (5910:$(is_listening 5910 && echo up || echo DOWN) 6080:$(is_listening 6080 && echo up || echo DOWN) 7681:$(is_listening 7681 && echo up || echo DOWN))" >> "$LOG"
