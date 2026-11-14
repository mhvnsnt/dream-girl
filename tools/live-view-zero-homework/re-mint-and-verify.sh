#!/usr/bin/env bash
# Re-mint a FRESH localhost.run URL and verify it serves noVNC — run this
# immediately before sending the link to the owner. Free-tier URLs live
# ~1-7 min, so never send a URL minted more than a minute or two ago.
# Usage: bash tools/live-view-zero-homework/re-mint-and-verify.sh
# Prints: LIVE VIEW URL: https://<subdomain>.app.lhr.life/vnc.html
#         (verified 200 + noVNC + WebSocket 101) — or exits non-zero.
set -u
LIVE="$HOME/workspace/_live-view-novnc-20261112"
bash "$LIVE/tunnel-start.sh" > /tmp/remint.log 2>&1 || { echo "tunnel-start FAILED"; tail -5 /tmp/remint.log; exit 1; }
A="$(cat "$LIVE/current-tunnel-address.txt")"
sleep 3
PAGE="$(curl -s --max-time 12 -o /tmp/remint-page.html -w "%{http_code}" "https://$A/vnc.html")"
WS="$(curl -s --max-time 12 -o /dev/null -w "%{http_code}" -H "Connection: Upgrade" -H "Upgrade: websocket" -H "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==" -H "Sec-WebSocket-Version: 13" "https://$A/websockify")"
if [ "$PAGE" = "200" ] && grep -q "noVNC" /tmp/remint-page.html && [ "$WS" = "101" ]; then
  echo "LIVE VIEW URL: https://$A/vnc.html?autoconnect=true&resize=scale&quality=4&compression=2"
  echo "verified: page=$PAGE noVNC=yes websocket=$WS"
else
  echo "VERIFY FAILED: page=$PAGE websocket=$WS addr=$A"
  exit 1
fi
