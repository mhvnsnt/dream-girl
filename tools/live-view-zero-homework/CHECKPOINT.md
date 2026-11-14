# CHECKPOINT — SNI-Proxy Fix for the Stable Live-View Link (owner order 2026-11-14 ~12:03 CT)

Owner order: "Yeah, run the fix for the stable link" (in reply to the offer of a userspace SNI proxy + DNS stub to force Go/Rust tools through the egress proxy).

MISSION: make the STABLE zrok URL https://fmmg-live.share.zrok.io serve (HTTP 200 + noVNC page + WebSocket 101). The rotating localhost.run tunnel WORKS and the watchdog auto-regenerates it — that stays as the fallback; do not break it. This lane is ONLY about the stable URL.

## Proven root cause (zero-homework lane, 2026-11-14)
- Egress gateway intercepts ALL direct outbound :443 and answers the TLS ClientHello with 5 bytes of non-TLS (curl --noproxy + openssl s_client direct both fail "wrong version number").
- curl/Python work because they honor https_proxy (hatch-egress-proxy:3128).
- Tools that die: zrok2 ziti SDK router dials (API calls use proxy fine, api-v2.zrok.io = 200), cloudflared (strace: dialed api.trycloudflare.com direct, no --proxy flag, statically linked), localtunnel (Node control conn dials direct, hangs), bore (bore.pub:7835 timeout).
- Dead ends (do NOT retry without a new idea): iptables REDIRECT (Permission denied, no NET_ADMIN); LD_PRELOAD/proxychains (Go dials use raw syscalls; cloudflared static); proxy env vars (already set, tools ignore them for data-plane dials).
- Full verdicts: branch tools/live-view-zero-homework, commit f4e80a5 (ZERO-HOMEWORK-LIVE-VIEW.md).

## Rules
- Free only, no card, no payment, no sign-in steps for the owner, NO credential ever written to a file/chat/repo/log (proxy auth is read from the environment at runtime only).
- Stage to branch tools/live-view-zero-homework (new commit on the same branch), NO MERGE.
- Wire the winner into the live-view watchdog (dreamgirl-live-view-watchdog, 5 min) so it stays alive.
- VERIFY before reporting success: stable URL must serve HTTP 200 + noVNC page + WebSocket 101, checked live from this machine. If it cannot be made to work, report exactly why (actual error) and the next route — never claim the stable link works without the live check.

## Progress log
- 2026-11-14 ~12:04 CT: Lane started. Recon done:
  - Running as uid=0 (root). TCP bind 127.0.0.1:443 and :53 both OK.
  - UDP sendto: FAIL [Errno 1] Operation not permitted — even as root, even on loopback, even to the real resolver 198.19.0.1:53. Nov-12 DNS-stub finding CONFIRMED current. A UDP DNS stub CANNOT reply here. The "DNS stub" half of the original plan is DEAD.
  - mount --bind over /etc/resolv.conf inside `unshare -m` (new mount namespace): OK. So per-process resolver/hosts overrides ARE possible.
  - No zrok share process running now; last run died "timed out waiting for 1 listeners to be established, only had 0". zrok-share.log still shows "tls: first record does not look like a TLS handshake" on all routers.
  - Watchdog script: ~/workspace/_live-view-novnc-20261112/live-view-watchdog.sh — steps 1-4 (Xvnc/websockify/ttyd/tunnel) + step 5 calls zrok-share.sh (self-guarding restart).
  - Prior art: ~/workspace/_live-view-novnc-20261112/dns-stub.py (UDP stub, blocked — see above), proxy-relay.py, proxy-command.py (ssh ProxyCommand that makes localhost.run work).
  - Clone ~/workspace/dream-girl is on branch basebody/valerie-2d-sheets with uncommitted changes — stage via a SEPARATE worktree for tools/live-view-zero-homework, never touch the main clone.

## Design (revised after UDP test)
- NO UDP DNS stub (impossible here). Instead: /etc/hosts override.
  - Go's resolver (pure Go and cgo/getaddrinfo alike) checks /etc/hosts BEFORE DNS. Put the 9 NetFoundry edge-router hostnames (UUID.production.netfoundry.io) in /etc/hosts -> 127.0.0.1.
  - /etc/hosts is bind-mounted read-only like resolv.conf — override it with `mount --bind` of a modified copy inside `unshare -m`, and run zrok2 share inside that mount namespace. Loopback is shared, so the namespaced process reaches the SNI proxy on 127.0.0.1:443.
  - SNI proxy (Python, TCP): listen 127.0.0.1:443, read ClientHello, extract SNI, open TCP to the egress proxy, send CONNECT <sni>:443 with Proxy-Authorization from the environment (never logged/written), wait for 200, then splice bytes both ways. TLS passes through untouched (SNI preserved), so the router sees a normal TLS handshake.
  - The egress proxy resolves the router hostname itself on CONNECT — no local DNS needed for the target.
- Test order: (1) SNI proxy alone, proven with openssl s_client to a router host via 127.0.0.1:443 (must return the router's real cert); (2) hosts-file + namespace resolver check (getent hosts -> 127.0.0.1); (3) full share launch in namespace, watch log; (4) live check of https://fmmg-live.share.zrok.io/vnc.html = 200 + noVNC + WS 101.
- Risks: controller may return router hostnames outside the 9 known UUIDs (then those dials go direct and fail — share needs only 1 listener, so partial coverage may still work; log will show); /etc/hosts override must be refreshed if the router set changes (note in watchdog wiring).

## Results — VERIFIED WORKING (2026-11-14 ~18:14 CT)
- SNI PROXY PROVEN: openssl s_client via 127.0.0.1:443 to router 2a112305-... returned the router's REAL NetFoundry cert (O=NetFoundry, OU=Ziti, CN=V0QNY.KRSb, TLSv1.3, CONNECTION ESTABLISHED); second router 60042e42-... also ESTABLISHED (CN=yoZlTA5Zip). CONNECT via egress proxy + TLS passthrough works.
- HOSTS OVERRIDE PROVEN: inside `unshare -m` with hosts.override bind-mounted, getent + python getaddrinfo resolve router hostnames to 127.0.0.1; hatch-egress-proxy + api-v2.zrok.io still resolve normally. /proc/<share-pid>/mountinfo confirms the bind is live in the share's namespace.
- PROXIED SHARE RUNNING: pid 23451, started 18:11:10 UTC. Zero connectEdgeRouter errors since start (was 25k+ cumulative before). 9-18 ESTABLISHED connections from zrok2 to 127.0.0.1:443; 10 upstream CONNECT tunnels to 198.19.0.1:3128. Share printed its endpoints at 18:11:30 and has stayed alive (4:46+ at last check).
- **CORRECT STABLE URL IS fmmg-live.shares.zrok.io (WITH 's')** — the controller's own `list shares` output says FRONTEND ENDPOINTS = fmmg-live.shares.zrok.io. The prior lanes (and zrok-share.sh) checked fmmg-live.share.zrok.io (no 's'), which 404s with the zrok UI page. That wrong-domain check was part of why the share always read "404" — even a healthy share would have 404'd on the wrong domain.
- **LIVE VERIFICATION (this machine): https://fmmg-live.shares.zrok.io/vnc.html = HTTP 200, 18,586 bytes, real noVNC page. WebSocket upgrade to /websockify = HTTP 101 Switching Protocols (WebSockify Python/3.12.3) and the RFB handshake (RFB 003.008) came back — VNC flows end to end. Tuned link (?autoconnect=true&resize=scale&quality=4&compression=2) = 200.**
- Stale share record h3p1gec455q4 (created by the watchdog's plain share) DELETED (rc=0) to free the name before the proxied launch. zrok2 ignores SIGTERM — kill -9 is required to stop a share. `pkill -f` with a pattern in my own command line self-matches and kills my own shell — use the bracket trick (e.g. "zrok2 shar[e]") or kill by PID.
- WIRING DONE: live-view-watchdog.sh step 5 now calls zrok-share-proxied.sh (falls back to plain zrok-share.sh if the proxied script is missing) + new step 4b ensures the SNI proxy is up. zrok-share.sh + zrok-share-proxied.sh + zrok-url.txt all fixed to shares.zrok.io. Manual watchdog run after wiring: rc=0, stack all up, share + proxy untouched, stable URL still 200, localhost.run fallback tunnel regenerated as usual (new address d1c05d6f4fb622.app.lhr.life) — fallback intact.
- Bugs fixed along the way: sni-proxy.py logged to file AND stderr (stderr is redirected to the same file by the launcher) → every line doubled; fixed to file-only. sni-proxy-start.sh used a single 1s check that raced python startup → now polls up to ~6s.
- Files: sni-proxy.py, sni-proxy-start.sh, hosts.override (10 router hostnames), run-zrok-share-proxied.sh, zrok-share-proxied.sh, SNI-PROXY-VERDICT.md, CHECKPOINT.md — staged to branch tools/live-view-zero-homework (new commit on top of f4e80a5), NO MERGE.
- STABLE LINK TO GIVE THE OWNER: https://fmmg-live.shares.zrok.io/vnc.html?autoconnect=true&resize=scale&quality=4&compression=2 — no rotation, no re-mint, no typing beyond the one tap.
