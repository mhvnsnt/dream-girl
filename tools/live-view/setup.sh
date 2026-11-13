#!/usr/bin/env bash
# Reproduce the live-view workdir from scratch (run once).
# Pulls the real projects in; installs nothing system-wide (apt is broken).
# Expects: TigerVNC Xvnc already on the VM (/usr/bin/Xvnc), python3, git, curl.
set -e
LIVE="$HOME/workspace/_live-view-novnc-20261112"
mkdir -p "$LIVE" && cd "$LIVE"

# 1. noVNC (real project) — HTML5 VNC client
if [ ! -d novnc ]; then
  git clone --depth 1 https://github.com/novnc/noVNC.git novnc
fi

# 2. websockify (real project) — WebSocket -> VNC bridge + web server
if [ ! -x venv/bin/websockify ]; then
  python3 -m venv venv
  ./venv/bin/pip install --quiet websockify
fi

# 3. ttyd (real project) — single-binary terminal-over-web
if [ ! -x ttyd ]; then
  curl -sL -o ttyd https://github.com/tsl0922/ttyd/releases/download/1.7.7/ttyd.x86_64
  chmod +x ttyd
fi

# 4. xterm (real Ubuntu .deb, extracted — no apt, no root install)
#    Needs libtinfo.so.5, which noble does not ship: pull the old libtinfo5 .deb too.
if [ ! -x xterm-root/usr/bin/xterm ]; then
  curl -s -o xterm.deb http://archive.ubuntu.com/ubuntu/pool/main/x/xterm/xterm_330-1ubuntu2_amd64.deb
  mkdir -p xterm-root && dpkg-deb -x xterm.deb xterm-root
fi
if [ ! -e libtinfo5-root/lib/x86_64-linux-gnu/libtinfo.so.5 ]; then
  curl -s -o libtinfo5.deb http://archive.ubuntu.com/ubuntu/pool/main/n/ncurses/libtinfo5_6.1-1ubuntu1_amd64.deb
  mkdir -p libtinfo5-root && dpkg-deb -x libtinfo5.deb libtinfo5-root
fi

# 5. Headed browser: Playwright Chromium (NOT /opt/meta-chromium — policy-locked)
if [ ! -x "$HOME/.cache/ms-playwright/chromium-1243/chrome-linux64/chrome" ]; then
  python3 -m playwright install chromium
fi

echo "setup done. Start with: bash tools/live-view/start-live-view.sh"
echo "(run the servers as persistent background sessions, not nohup children of a one-shot shell)"
