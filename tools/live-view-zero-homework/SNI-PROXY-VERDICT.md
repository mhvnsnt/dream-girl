# SNI-Proxy Fix — Stable Live-View Link VERIFIED (2026-11-14)

Owner order 2026-11-14 ~12:03 CT: "Yeah, run the fix for the stable link."

## The stable link (give the owner this — one tap, no rotation)

**https://fmmg-live.shares.zrok.io/vnc.html?autoconnect=true&resize=scale&quality=4&compression=2**

Verified live from this machine 2026-11-14 ~18:14 CT:
- `https://fmmg-live.shares.zrok.io/vnc.html` → **HTTP 200, 18,586 bytes, real noVNC page**
- WebSocket upgrade to `/websockify` → **HTTP 101 Switching Protocols** (WebSockify Python/3.12.3), and the RFB handshake (`RFB 003.008`) came back — VNC flows end to end.
- Tuned link (autoconnect + resize + lower Tight quality) → 200.

## Two things were broken, not one

### 1. The egress wall (proven by the zero-homework lane)
The egress gateway intercepts ALL direct outbound :443 and answers the TLS
ClientHello with 5 bytes of non-TLS. curl/Python work because they honor
`https_proxy`. Go/Rust/Node tools that dial direct die with
"tls: first record does not look like a TLS handshake": zrok2's ziti SDK
router dials, cloudflared, localtunnel, bore. Dead ends: iptables REDIRECT
(no NET_ADMIN), LD_PRELOAD/proxychains (Go uses raw syscalls; cloudflared
is static), proxy env vars (ignored for data-plane dials).

### 2. The wrong domain (found by this lane)
Every prior check used `https://fmmg-live.share.zrok.io` (no 's'). The
controller's own `zrok2 list shares` output says the frontend endpoint is
**`fmmg-live.shares.zrok.io`** (with 's'). The no-'s' domain serves the
zrok UI page and 404s for the share. Even a healthy share would have read
"404" on the wrong domain. All share scripts and `zrok-url.txt` are now
fixed to `shares.zrok.io`.

## The fix: userspace SNI proxy + /etc/hosts override

- **UDP DNS stub: impossible here.** UDP `sendto()` fails with
  `[Errno 1] Operation not permitted` even as root, even on loopback
  (confirmed live 2026-11-14; the Nov-12 dns-stub.py finding still holds).
  A UDP DNS stub can bind and receive but can never reply. Do not retry.
- **Instead: /etc/hosts.** Go's resolver checks `/etc/hosts` before DNS.
  `hosts.override` points the 10 known NetFoundry edge-router hostnames
  (`<uuid>.production.netfoundry.io`) at 127.0.0.1.
- **Mount namespace:** `/etc/hosts` is bind-mounted read-only (squashfs),
  but `mount --bind` of the override works inside `unshare -m`. The zrok
  share runs inside that namespace; loopback is shared, so it reaches the
  SNI proxy on 127.0.0.1:443.
- **SNI proxy (`sni-proxy.py`, stdlib only):** listens on 127.0.0.1:443,
  reads the ClientHello, extracts the SNI hostname, CONNECTs to it through
  the egress proxy (auth taken from the `https_proxy` environment at
  runtime — never logged, never written anywhere), and splices the TLS
  stream untouched. The router sees a normal TLS handshake with the
  correct SNI.

## Proof (live, this machine)
- `openssl s_client` via the proxy to two routers returned their real
  NetFoundry certs (TLSv1.3, CONNECTION ESTABLISHED).
- The proxied share (pid 23451, started 18:11:10 UTC) shows **zero**
  connectEdgeRouter errors since start, 9–18 ESTABLISHED connections to
  127.0.0.1:443, 10 upstream CONNECT tunnels to the egress proxy, and has
  stayed alive — vs. the plain share, which logged the TLS error on every
  router and died with "0 listeners".
- The stable URL serves 200 + noVNC + WS 101 + RFB (above).

## Wiring (watchdog, every 5 min)
- `live-view-watchdog.sh` step 5 now calls `zrok-share-proxied.sh`
  (falls back to plain `zrok-share.sh` if missing); new step 4b ensures
  the SNI proxy is up. Manual watchdog run after wiring: rc=0, stack all
  up, share + proxy untouched, stable URL still 200, localhost.run
  fallback tunnel regenerated as usual — the rotating tunnel stays as the
  fallback and was not broken.
- Operational copies live in `~/workspace/_live-view-sni-proxy-20261114/`;
  the watchdog references them by path.

## Operator notes
- zrok2 ignores SIGTERM — use `kill -9` (by PID) to stop a share.
- `pkill -f` with a pattern that appears in your own command line
  self-matches and kills your own shell — use the bracket trick
  (e.g. `"zrok2 shar[e]"`) or kill by PID.
- Stale server-side share records hold the name: `zrok2 list shares` to
  see them, `zrok2 delete share <token>` to free it (rc=0, no prompt).
- If the controller returns a router hostname NOT in `hosts.override`,
  that dial goes direct and fails — the share needs only 1 listener, so
  partial coverage still works. Refresh the list from `zrok-share.log`
  if new router UUIDs appear (grep for `production.netfoundry.io`).
- If the SNI proxy dies, the watchdog restarts it (step 4b). If the
  share dies, the watchdog restarts the proxied share. If the stable URL
  ever 404s again, check the domain first (`shares`, with 's'), then
  `zrok2 list shares`, then the SNI proxy log.

## Files in this directory (staged to tools/live-view-zero-homework)
- `sni-proxy.py` — the SNI proxy (stdlib only, no credentials in file/logs)
- `sni-proxy-start.sh` — idempotent ensure-running (polls up to ~6s)
- `hosts.override` — /etc/hosts + 10 router hostnames → 127.0.0.1
- `run-zrok-share-proxied.sh` — launch the share in the mount namespace
- `zrok-share-proxied.sh` — self-guarding wrapper for the watchdog
- `CHECKPOINT.md` — lane log
- `SNI-PROXY-VERDICT.md` — this file
- `sni-proxy.log` — runtime log (local only, never committed)
