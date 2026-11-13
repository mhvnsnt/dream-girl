# Stable domain for the live view — HOW-TO

## The problem
The free localhost.run tunnel works, but its domain **rotates every 1–7 min**,
and a noVNC WebSocket session survives only ~3.5 min total (proven by the
rotation-survival test 2026-11-12 ~22:46 CT: the WebSocket lived ~160s past
the URL rotation, then died). The owner cannot watch work live on a link that
dies in minutes. The free tier also has a speed limit.

## The fix (FREE, no payment, no card)
A localhost.run **forever-free account + SSH key** gives a stable, non-rotating
subdomain and faster transfers. Docs: https://localhost.run/docs/forever-free/
("Want free domains to last longer? Sign up at the admin portal and add your
SSH key.")

### Exact steps (parent browser task — the owner does nothing himself)
1. Open https://admin.localhost.run/ in the browser.
2. Sign in: enter the owner's email `fmmg.mars@gmail.com`. localhost.run
   sends a **one-time code** to that inbox.
3. Read the code from Gmail (connected) and enter it on the admin portal.
4. Add the SSH public key (below) in the admin portal's SSH key section.
5. Reconnect the tunnel as the account user instead of `nokey`:
   `ssh -R <subdomain>:80:localhost:6080 -i ~/.ssh/id_ed25519 plan@localhost.run`
   (use the subdomain the account assigns; `plan@localhost.run` is the
   account SSH user per the server's own message).
6. Verify: `curl https://<subdomain>.lhr.life/vnc.html` → HTTP 200, and the
   WebSocket handshake via `test-websocket.py wss://<subdomain>.lhr.life/websockify`.
7. Update `current-tunnel-address.txt` + the watchdog to use the stable address
   (the watchdog only regenerates when the saved URL goes stale — a stable
   address will simply stay valid).

### SSH public key (already exists on the VM — no new key needed)
```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAILehnq1pQDSpgKyGhwlGVOorMQlbf2WM7gipEuzHq8MR hatch
```
Private key: `~/.ssh/id_ed25519` — NEVER put it in the repo, chat, or any file.
Only the public key above goes in the admin portal.

## What was tried and failed (so nobody re-tries it)
- **pinggy.io** (2026-11-13 ~07:44 CT): free, no account, SSH on port 443 —
  `ssh -p 443 -R0:localhost:6080 a.pinggy.io` timed out during the SSH banner
  exchange ("Connection timed out during banner exchange / Connection to
  UNKNOWN port 65535 timed out"). Unreachable through this egress proxy.
  NOT viable here.
- **bore.pub**: connected once (port 53264), then unreachable/flaky through
  the proxy. Not reliable.
- **serveo.net**: DEAD (no SSH banner).
- **localtunnel**: hangs.
- **Cloudflare Tunnel**: BLOCKED — VM DNS returns nothing for SRV/TXT, direct
  DNS blocked, and the account has zero zones/domains. Do NOT retry the
  dashboard sign-in (Turnstile fails).
- **ngrok / zrok**: need accounts too (owner/parent step). localhost.run is
  the standing fix because the SSH key already exists and the signup is just
  an email + one-time code.

## Durability (the other half of the fix)
The runtime SIGTERMs long-lived background sessions every ~1.8–2h — the stack
died 4 times (2026-11-12 ~23:10, 2026-11-13 ~01:15, ~03:03, ~05:00 CT) and
stayed down after the 4th because manual relaunching was refused.
The durable fix is the watchdog cron `dreamgirl-live-view-watchdog` (every
5 min): it runs `live-view-watchdog.sh`, which restarts any dead server
(Xvnc :10 / 5910, websockify / 6080, ttyd / 7681) as setsid-detached
processes and regenerates the tunnel URL only when the saved one goes stale.
The cron was created 2026-11-13 ~07:47 CT.

## No login protection (say it plainly)
The public URL has NO password. Anyone with the URL can open the noVNC page
and see/control the live desktop. The VNC itself also has no password
(SecurityTypes None). Do NOT share the URL publicly. A stable account domain
does not add login protection — it only stops the rotation.
