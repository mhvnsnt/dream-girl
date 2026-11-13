# Live view — public tunnel (localhost.run)

The live desktop (noVNC on port 6080) gets a **public https URL** through a
free localhost.run SSH reverse tunnel, so it opens in any browser — including
the chat's browser on the owner's phone. The VM has no public address of its
own.

## The URL (regenerate it — it rotates)

```bash
bash tools/live-view/tunnel/start-tunnel.sh
# prints: LIVE VIEW URL: https://<subdomain>.lhr.life/vnc.html
```

Open the URL **immediately** (within a minute or two). The recommended form
connects at once, fits the screen, and uses a lower Tight quality so the
window updates faster on a phone:

```
https://<subdomain>.lhr.life/vnc.html?autoconnect=true&resize=scale&quality=4&compression=2
```

The current address is also saved to
`~/workspace/_live-view-novnc-20261112/current-tunnel-address.txt`.

## ROTATION — the honest limitation (and why the desktop goes black)

The free/nokey localhost.run domain **rotates every 1–5 minutes** (measured
lifetimes: ~1 min, ~2–4 min, ~5 min, ~7 min). When it goes stale the edge
answers `502 "no tunnel"` even though the tunnel is still up. A URL handed
over minutes ago is likely already dead. `start-tunnel.sh` checks the saved
URL live and restarts the tunnel automatically when it is stale, then prints
a fresh URL. **Always regenerate right before opening.**

**Why the desktop goes black (diagnosed 22:37–22:46 CT):** the page loads
(HTTP 200), but the WebSocket — which must stay open for the ENTIRE viewing
session — dies when the URL rotates. Measured: a fresh URL went 502 at 52s;
the existing WebSocket kept responding for ~160s past the rotation, then
died at 212s ("Connection to remote host was lost"). Total session ~3.5
min. The local VNC + websockify + WebSocket path all work (proven), and
the tunnel passes WebSocket when fresh (proven, 2.68s handshake). The
problem is purely the rotation. The noVNC client shows a loading animation
/ black screen with no clear error. See LAG.md for the full measurement.

**Bore (the non-rotating alternative) is unreachable right now:**
bore.pub times out through the egress proxy (curl 15s, relay CONNECT
times out). It connected once (port 53264) and is flaky — not reliable.

## Stable domain (owner step, FREE, no payment)

A localhost.run "forever-free" account + SSH key gives a longer-lasting
domain. Custom subdomains need the account (`plan@localhost.run`). That is
the only route to a link that stays live. See
https://localhost.run/docs/forever-free/ . No account has been created —
creating one is the owner's call (it needs his localhost.run account, not a
payment).

## NO LOGIN PROTECTION

The public URL has **no password**. Anyone with the URL can open the noVNC
page and see/control the live desktop. The VNC itself also has no password
(`SecurityTypes None`). **Do not share the URL publicly.** This is the same
tradeoff as a trycloudflare quick tunnel.

## How it works (all free, no account, no credential stored anywhere)

```
ssh -R 80:localhost:6080 nokey@localhost.run --output json
```

- localhost.run is a free SSH reverse tunnel (open source service, no
  signup). The `nokey` user needs no SSH key.
- The SSH connection goes THROUGH the egress HTTP proxy via
  `proxy-command.py` (reads the proxy URL from the `https_proxy` env var at
  runtime — **no secret in any file**).
- `--output json` makes the server print a CloudEvent with the assigned
  public address, e.g. `{"address": "abc123.lhr.life", ...}`.
- `start-tunnel.sh` waits for that address, writes it to
  `current-tunnel-address.txt`, and prints the public URL.
- `stop-tunnel.sh` kills the tunnel ssh.

## Files

- `proxy-command.py` — SSH ProxyCommand through the egress proxy (reads
  proxy auth from env at runtime).
- `proxy-relay.py` — TCP relay through the egress proxy (for tools with no
  proxy support).
- `start-tunnel.sh` / `stop-tunnel.sh` — start/stop the public tunnel, print
  the URL.
- `dns-stub.py` — local DNS stub, **BLOCKED** (UDP send restricted on this
  VM), kept as a documented dead end.
- `cloudflared-config.yml` — existing Cloudflare tunnel config. The
  credential file lives in `~/.cloudflared/`, NOT in the repo.

## Routes tried (each with the actual error)

- **Cloudflare Tunnel — BLOCKED.** VM resolver returns "server
  misbehaving" for SRV; direct DNS blocked; `/etc/resolv.conf` read-only.
  DoH via proxy works, but the DNS stub can't send UDP (`sendto()` →
  `[Errno 1] Operation not permitted`). cloudflared has no edge-override
  flag; `proxy-dns` is "no longer supported".
- **serveo.net — DEAD.** Proxy allows CONNECT to :22, but the SSH server
  sends no banner (0 bytes); ssh fails "Connection timed out during banner
  exchange".
- **localtunnel (npx) — hangs silently** (killed after ~4 min).
- **bore — CONNECTED ONCE, then FLAKY.** Via the relay it connected and got
  remote port 53264; two later runs failed (relay CONNECT to bore.pub:7835
  timed out; bore timed out waiting for the initial message). Not reliable
  through this egress proxy.
- **localhost.run — WORKS, rotates.** Free, no account, no credential. SSH
  through the proxy via `proxy-command.py`; `--output json` gives the
  assigned address. Verified serving the noVNC page 5+ separate times
  (HTTP 200 each time).
- ngrok / zrok — not attempted (both need an account + token; no account
  created without the owner).

## Lag (see LAG.md for the full measurement)

- Local noVNC page load: ~0.03–0.17s. Through localhost.run: ~3.4–3.6s
  (TLS + egress proxy + localhost.run edge) — a one-time load cost, not
  ongoing lag.
- Local VNC full frame (1280x1024x32bit, Raw): 56 ms (94.2 MB/s).
- Viewport orbit (Raw, worst case): 1.4 updates/sec — noVNC uses
  Tight/ZRLE (compressed), so the real noVNC rate is higher.
- The tuned URL (`quality=4&compression=2`) lowers the Tight quality so
  frames carry less data and update faster on a phone.
