# Zero-homework live view — route verdicts (2026-11-14)

Owner order (~11:32 CT): a live desktop view with ZERO manual steps from him —
no typing an address/URL, no workflow setup. He taps one link and watches.
The system handles tunnel setup, rotation, and delivery.

## WINNER: localhost.run + rotation (route 5)

- Verified 2026-11-14 ~12:01 CT: `https://64112b4ca4e540.app.lhr.life/vnc.html`
  = HTTP 200, 18,586 bytes, noVNC page, **WebSocket upgrade to /websockify = 101**.
  Tuned link: same URL + `?autoconnect=true&resize=scale&quality=4&compression=2`.
- Why it works when everything else fails: `ssh -R 80:localhost:6080
  nokey@localhost.run` goes through the egress proxy via `proxy-command.py`
  (reads `https_proxy` at runtime). SSH is the only tool in the set that
  routes through the proxy.
- **Rotation reality — read before sending:** free-tier tunnels live ~1–7 min
  and the ssh session itself can die (the URL verified 200 at ~11:58 CT was
  502 "no tunnel" ~2 min later, ssh gone). The URL above is PROOF the route
  works, not a link to send later. **Always re-mint + verify immediately
  before sending** — see `re-mint-and-verify.sh`. The watchdog also
  re-mints automatically (below).

## Automation (already wired — nothing new needed)

- Cron `dreamgirl-live-view-watchdog`, enabled, every 5 min (verified via
  cron.list 2026-11-14). Its script (`_live-view-novnc-20261112/
  live-view-watchdog.sh`) restarts the noVNC stack if down and regenerates
  the localhost.run tunnel whenever the saved URL goes stale. It also keeps
  retrying the zrok share (still failing, see below).
- Current address always in `_live-view-novnc-20261112/
  current-tunnel-address.txt` — read it at send time, verify 200, send.

## Why the other routes lost — one root cause

The egress gateway intercepts ALL direct outbound :443 and answers the TLS
ClientHello with 5 bytes of non-TLS (proven: `curl --noproxy` and
`openssl s_client` direct both fail "wrong version number"). curl/Python
work because they honor `https_proxy`. These tools dial DIRECT and die on
the gateway's garbage bytes with `tls: first record does not look like a
TLS handshake` (or a hang/timeout):

1. **zrok stable URL — BLOCKED.** Share proc runs, all 9 NetFoundry edge
   routers fail the TLS error. The ziti SDK's router dialer bypasses the
   proxy (its API calls use the proxy fine — api-v2.zrok.io = 200).
   `https://fmmg-live.share.zrok.io` = 404. Stale share record
   `hxmqx9zwag8g` deleted 2026-11-14 ~11:45 CT to free the name; the
   watchdog will re-create a share and it will fail the same way.
2. **Cloudflare quick tunnel — BLOCKED.** cloudflared 2026.11.0 (free,
   `workdir/cloudflared`, local only — never commit the 40 MB binary).
   strace PROVES it dialed api.trycloudflare.com direct
   (198.18.102.148:443), never touching the proxy. No `--proxy` flag for
   its own outbound. Statically linked, so LD_PRELOAD can't fix it.
3. **localtunnel — BLOCKED.** npx client installed and ran but printed
   NOTHING for 5+ min while localtunnel.me answers 302 via curl (proxy).
   Node's control connection dials direct and hangs.
4. **bore — BLOCKED.** bore v0.5.2: `could not connect to bore.pub:7835 —
   timed out`. Same direct-dial disease.

Fixes that do NOT work here: iptables REDIRECT (present but "Permission
denied", no NET_ADMIN); LD_PRELOAD/proxychains (Go dials use raw syscalls,
not libc connect(); cloudflared is static anyway); proxy env vars (already
set — the tools ignore them for their data-plane dials).

## In-chat embed — NOT viable as the zero-homework path

An HTML widget iframing the public URL fails the mission on its own terms:
the only working URL rotates in minutes while widgets are stored
permanently in chat history and replayed — the embed would show a dead
tunnel minutes after creation. The stable URL (zrok) doesn't serve.
iframe + wss inside the widget shell is additionally unverified. Delivery
stays: a fresh link minted at send time. (Parent-side test only becomes
meaningful once a stable URL exists.)

## Follow-up (not blocking delivery)

A userspace SNI proxy + DNS stub (or socat + /etc/hosts for fixed hosts)
could force the Go/Rust tools through the egress proxy and revive the
stable zrok URL — real work, untested, not needed for today's delivery.
Local noVNC stack (TigerVNC 5910, websockify 6080, ttyd 7681) is healthy;
localhost:6080 = 200.

## Sources / licences (logged honestly)

- localhost.run — free SSH reverse tunnel, no account (nokey), no signup.
- cloudflared 2026.11.0 — free download from github.com/cloudflare/
  cloudflared (Apache-2.0). Local only.
- bore v0.5.2 — free from github.com/ekzhang/bore (MIT). Local only.
- localtunnel — free npm package (MIT). zrok2 v2.0.9 — free, account
  created 2026-11-14, name fmmg-live reserved.
- Licence never gated use; no card, no payment, no owner sign-in anywhere.
