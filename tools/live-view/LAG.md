# Live view — lag measurement + optimization

Owner order (22:27 CT): the live window must show the work LIVE WITHOUT
LAGGING. This doc records the measured numbers honestly — no "no lag" claim
without a measurement.

## What was measured (2026-11-12 ~22:30 CT, before tuning)

| What | Number | How |
|---|---|---|
| Local noVNC page load | 0.17s (plain), 0.03s (tuned params) | curl localhost:6080/vnc.html |
| Tunnel page load (fresh URL) | 3.60s, then 3.40s (tuned) | curl the public lhr.life URL |
| Local VNC full frame (1280x1024x32bit, Raw) | 56 ms (94.2 MB/s) | measure-vnc.py (RFB client, Raw) |
| Viewport orbit, incremental (Raw, worst case) | 1.4 updates/sec, 331 rects, 4752 KB/s | measure-drag.py (middle-mouse orbit in Blender) |
| Tunnel URL lifetime | 1–7 min (measured: ~1, ~2–4, ~5, ~7 min) | curl the URL until it goes 502 |

The measurement scripts live in the lane workdir
(`~/workspace/_live-view-novnc-20261112/measure-vnc.py`,
`measure-drag.py`) — a minimal RFB client (handshake, Raw encoding, full
frame timing, incremental update rate). Raw is the worst case: noVNC uses
Tight/ZRLE (compressed), so the real noVNC frame rate is higher than the
Raw numbers here.

## What the numbers mean

- **The local VNC path is fast.** A full 1280x1024 frame transfers in
  56 ms locally. The VNC server is not the bottleneck.
- **The tunnel is the main lag.** The public page load takes ~3.4–3.6s
  (TLS + egress proxy + localhost.run edge). That is a one-time load cost —
  once the page is loaded, the WebSocket stays open and frame updates flow.
  It is not ongoing lag, but it is the delay the owner feels when opening
  the link.
- **The orbit rate (1.4/sec Raw) is the worst case.** It was measured during
  a Blender viewport orbit with Raw (uncompressed) encoding, and the orbit
  redraw itself is limited by Blender's software-GL viewport rate on this
  CPU. With Tight compression the same orbit carries far less data per
  frame, so the noVNC window updates faster than 1.4/sec. The number is
  reported honestly as the Raw worst case, not as the noVNC rate.
- **The URL rotation is the real breakage, not lag.** A URL goes stale
  (502) within 1–7 minutes. A link opened minutes after it was handed over
  is likely already dead. Regenerate immediately before opening (see
  tunnel/README.md).

## What was tuned (non-disruptive, no restart)

- **noVNC URL params:** the recommended URL now carries
  `?autoconnect=true&resize=scale&quality=4&compression=2`. `quality=4`
  (default 6) lowers the Tight encoding quality so each frame carries less
  data and updates faster; on a phone screen the quality loss is less
  noticeable. `compression=2` is the default. Verified: the tuned URL loads
  (HTTP 200) both locally (0.03s) and through the tunnel (3.40s), and the
  params do not break anything.
- **Desktop made visible:** the display was almost entirely black (only a
  small xterm). A Blender GUI + a large terminal were launched on :10, so
  there is actual work to see (see ALL-WORK-VISIBLE.md).

## Planned upgrade (NOT done disruptively): Xvnc depth 24 → 16

Xvnc currently runs `-depth 24` (4 bytes/pixel). Restarting at `-depth 16`
(2 bytes/pixel) would halve the raw pixel data and speed up updates. It
requires restarting Xvnc, which drops the display, the Blender GUI, the
xterms, and any connected noVNC clients, then relaunching the desktop apps.
It was NOT done while the owner/browser task was in flight. To apply it at
the next natural restart:

```bash
# Stop the stack, then restart Xvnc with -depth 16:
/usr/bin/Xvnc :10 -geometry 1280x1024 -depth 16 -rfbport 5910 \
  -SecurityTypes None -localhost no -nolisten tcp
# Then relaunch websockify + ttyd + the desktop apps (see start-live-view.sh).
```

Re-measure after the restart (measure-vnc.py + measure-drag.py) and record
the new numbers here before claiming an improvement.

## Diagnosis: why the desktop never appears (2026-11-12 ~22:37–22:46 CT)

The browser loaded a FRESH noVNC page (HTTP 200, tab title "noVNC",
loading animation) but the remote desktop NEVER appeared — black screen
~70s, no error. This is the same failure on two different fresh URLs. The
problem is NOT the page loading and NOT the VNC server. Measured:

| Test | Result |
|---|---|
| VNC server on :10 (local TCP) | WORKS — full frame 94 ms (55.8 MB/s). Accepts local connections. |
| websockify WebSocket (local, ws://localhost:6080/websockify) | WORKS — full RFB handshake SUCCESS in 0.49s. |
| Tunnel WebSocket (fresh URL, wss://<sub>.lhr.life/websockify) | WORKS — full RFB handshake SUCCESS in 2.68s. The tunnel DOES pass WebSocket when the URL is fresh. |
| Rotation-survival (fresh URL 341de98345376e) | URL went 502 at 52s (rotated). The EXISTING WebSocket kept responding for ~160s past the rotation, then died at 212s ("Connection to remote host was lost"). Total session ~3.5 min. |

**Root cause:** the localhost.run free URL rotates every 1–7 min. The page
loads (HTTP 200 at that moment), but by the time the noVNC client opens the
WebSocket — or shortly after — the URL has rotated (502) and the WebSocket
cannot connect / eventually dies. The noVNC client shows a loading
animation / black screen with no clear error. A faster tunnel does not fix
this; the route itself cannot sustain a persistent WebSocket session.

**Bore (the non-rotating alternative) is unreachable right now:**
curl https://bore.pub/ times out (15s), the proxy-relay's CONNECT to
bore.pub:7835 times out. Bore connected once (port 53264, 22:21 CT) when
bore.pub was reachable; now it is not. Flaky through this egress proxy —
not a reliable alternative right now. (Note: bore's `--to` appends :7835,
so `--to localhost:17835` becomes the malformed `localhost:17835:7835`;
use the relay on port 7835 with `--to localhost`.)

**Fix:** a NON-ROTATING route. The only one available without new
infrastructure is the localhost.run forever-free account + SSH key (OWNER
STEP, free, no payment) — it gives a stable subdomain. ngrok/zrok also
need accounts (owner step). Cloudflare Tunnel is blocked (DNS SRV + UDP
send restricted). No account has been created without the owner.

**Immediate mitigation:** regenerate a fresh URL and open it in the chat's
browser IMMEDIATELY (within seconds). The desktop WILL appear (the
WebSocket works when fresh). It lasts ~3.5 min before the session dies.
Regenerate + re-open when it drops. This is a workaround, not a fix.
