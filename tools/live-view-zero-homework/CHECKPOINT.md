# CHECKPOINT — Zero-Homework Live View (owner order 2026-11-14 ~11:32 CT)

Owner order: "pull in and wire up an open source or full stack way to get that handled on your own because I don't want me trying to create a workflow and pipeline for this to create you giving me manual homework I shouldn't have to type in a fucking address I shouldn't have to type in the URL."

MISSION: live desktop view with ZERO manual steps from the owner — no typing an address/URL, no workflow setup, no pipeline homework. He taps one link (or it appears in chat) and watches. System handles tunnel setup, rotation, delivery.

## Standing state (from parent brief, to verify live)
- Local stack up: TigerVNC 5910, noVNC/websockify 6080, ttyd 7681; localhost:6080 = 200.
- zrok enabled, name fmmg-live reserved, https://fmmg-live.share.zrok.io = 404. Share proc runs but all 9 NetFoundry edge-router dials fail "tls: first record does not look like a TLS handshake"; dials do NOT raise approval cards (pending empty while dialing; direct curl to router host = 000, no card).
- localhost.run free tunnel WORKS (latest https://229fa027fa5669.app.lhr.life/vnc.html verified 200 + noVNC ~11:24 CT) but free address rotates in ~1-7 min.
- Cloudflare quick tunnel failed 2026-11-13 on DNS (argotunnel SRV lookup "server misbehaving"); cloudflared not on PATH.
- bore timed out. localtunnel untested (npx available).
- In-chat browser CANNOT load localhost/loopback/private addresses and CANNOT type in the omnibox (verified 11:17-11:24 CT). User tapping a localhost link on his phone opened his phone's localhost (nothing there).

## Routes (in order, one real attempt each, actual error recorded)
1. ZROK STABLE URL — find why router dials never surface approval cards; get fmmg-live serving.
2. CLOUDFLARE QUICK TUNNEL RETRY — DNS failure may be stale; get cloudflared free, tunnel 6080, verify.
3. LOCALTUNNEL via npx — tunnel 6080, verify.
4. BORE RETRY.
5. LOCALHOST.RUN WITH AUTOMATED ROTATION — watcher detects stale URL, restarts tunnel, delivers fresh link (parent delivers in chat; never ask owner to type anything).
ALSO: in-chat embed viability (HTML widget iframing public URL) — prove or say exactly why not.

## Rules
- Free only, no card, no payment, no signups needing owner action (standing sign-in approval covers Google/GitHub only).
- Licence never gates use (log honestly).
- Stage to branch tools/live-view-zero-homework, NO MERGE. Wire winning route into dreamgirl-live-view-watchdog (5 min).

## Progress log
- 2026-11-14 ~11:35 CT: Lane started. CHECKPOINT.md created. Verifying live state next.

- 2026-11-14 ~11:36 CT: LIVE STATE VERIFIED. localhost:6080 = 200; stack listening 5910/6080/7681. zrok URL = 404. NO zrok share running (last one died 11:32:52Z, "0 listeners"). NO lhr tunnel running; 11:24 tunnel URL now 502 (rotated). Pending approvals: only an unrelated Trippedd Facebook draft — nothing for zrok routers.
- ROUTE 1 (zrok) DIAGNOSIS: curl -v to a router host: CONNECT through the egress proxy returns HTTP 200 Connection Established and the TLS handshake proceeds normally (Server hello + Certificate received). api-v2.zrok.io root = 200 in 1.8s. So the network path to the routers is FINE from curl — the SDK's "first record does not look like a TLS handshake" is specific to the zrok2 SDK's own dials, not the network. Active grants pages 1-2 show no zrok/netfoundry entries. Proxy env vars ARE present in exec sessions. NEXT: foreground share test with ss sampling to see where the SDK's connections actually go (proxy vs direct).

- 2026-11-14 ~11:42 CT: ROUTE 1 (zrok) — FOREGROUND SHARE RETEST: 75s run, same error on ALL routers, repeated: "tls: first record does not look like a TLS handshake" (sdk-golang v1.2.8 connectEdgeRouter). No change.
- ~11:44 CT: STRINGS SCAN of zrok2 binary: NO standalone HTTPS_PROXY/HTTP_PROXY/ALL_PROXY/NO_PROXY env strings found (anchored grep; inconclusive — Go strings may be embedded). Found "forward_proxy_url is deprecated; use network_proxy instead" (Caddy-related, not ziti). strace IS available (/usr/bin/strace).
- ~11:47 CT: STRACE #1 (connect-only, 20s): share failed fast — name 'fmmg-live' in use by share 'hxmqx9zwag8g' (stale server-side record). Only 2 connects seen: DNS 198.19.0.1:53 + ONE connect to egress proxy 198.19.0.1:3128 (the API call). Router dials never reached — name block came first.
- ~11:50 CT: STRACE #2: SIGTERM did not stop old share PID 62667; kill -9 did. Still "name in use" — the block is the server-side share RECORD, not the local process. `zrok2 delete share hxmqx9zwag8g` started to release it (may prompt — running in background proc_9950c3ac0c04 with strace #3 chained behind it).
- ROUTE 2 (Cloudflare) PREP DONE ~11:48 CT: cloudflared 2026.11.0 (built 2026-11-12) downloaded free from github.com/cloudflare/cloudflared releases, at workdir/cloudflared, --version verified. Quick-tunnel attempt next once zrok strace #3 resolves.

- ~11:52 CT: ROUTE 2 (Cloudflare) VERDICT — BLOCKED, same root cause as zrok, PROVEN by strace: cloudflared dialed api.trycloudflare.com DIRECT (198.18.102.148:443), never touched the egress proxy 198.19.0.1:3128. Error: `Post "https://api.trycloudflare.com/tunnel": tls: first record does not look like a TLS handshake`. cloudflared 2026.11.0 is STATICALLY linked (ldd: "not a dynamic executable") so LD_PRELOAD/proxychains cannot fix it. No --proxy flag for its own outbound (the --proxy-* flags are for origin proxying). curl/Python through the proxy reach api.trycloudflare.com fine (Python GET = 403 — endpoint is POST-only, so 403 on GET is inconclusive; TLS itself works via proxy).
- ~11:52 CT: ROOT CAUSE (all Go/Rust/Node direct-dial tools): egress gateway intercepts ALL direct outbound :443 and answers the TLS ClientHello with 5 bytes of non-TLS (proven: curl --noproxy + openssl s_client direct both fail "wrong version number"). curl/Python work because they honor https_proxy. Go's crypto/tls tools (zrok2 SDK router dials, cloudflared) and Rust/Node tools dial direct and die on the gateway's garbage bytes. iptables REDIRECT fix NOT possible: iptables present but "Permission denied (you must be root)" — no NET_ADMIN in this container. zrok2 is dynamically linked but Go dials use raw syscalls, not libc connect(), so LD_PRELOAD would not catch them either.
- ~11:55 CT: ROUTE 4 (bore) VERDICT — BLOCKED. bore v0.5.2 musl binary downloaded from GitHub releases; one attempt: `Error: could not connect to bore.pub:7835 — timed out`. Same direct-dial disease.
- ~11:53-11:58 CT: ROUTE 3 (localtunnel) VERDICT — BLOCKED. npx localtunnel installed and ran (node .../.bin/lt --port 6080, PID 3594) but printed NOTHING for 5+ min while localtunnel.me itself answers 302 via curl (proxy). Node's control connection dials direct and hangs on the gateway. Process killed; no URL ever issued.
- ROUTE 5 (localhost.run + rotation) — WINNER, fully verified ~12:01 CT: fresh tunnel https://64112b4ca4e540.app.lhr.life/vnc.html = HTTP 200, 18,586 bytes, noVNC page (113 matches), WebSocket upgrade to /websockify = 101 Switching Protocols. ssh proc PID 7255 alive. Works BECAUSE ssh uses ProxyCommand (proxy-command.py reads https_proxy at runtime) — the only tool that routes through the egress proxy.
- ROTATION REALITY: the previous fresh URL (64911506452a4c, verified 200 at ~11:58 CT) went 502 "no tunnel" ~2 min later and its ssh (PID 6103) was GONE. Free-tier tunnels live ~1-7 min and the ssh session itself can die. The URL in this file is a snapshot — ALWAYS re-mint + verify immediately before sending to the owner.
- AUTOMATION CONFIRMED: cron `dreamgirl-live-view-watchdog` EXISTS, enabled, interval 5m (verified via cron.list). Its script already regenerates the localhost.run tunnel when the saved URL is stale AND keeps the zrok share attempt alive. No new wiring needed — winning route was already wired.
- IN-CHAT EMBED — NOT VIABLE as the zero-homework path: (1) the only working public URL rotates in minutes, while chat widgets are stored permanently in history and replayed — an embedded iframe would show a dead tunnel minutes after creation; (2) the stable URL (zrok fmmg-live) does not serve; (3) iframe + wss inside the widget shell is unverified (needs a parent-side test with a stable URL). Delivery stays: fresh link minted at send time.
- ZROK LOOSE END: stale share record hxmqx9zwag8g was DELETED (2026-11-14 ~11:45 CT) to free the name; no share proc is running now; the watchdog's zrok-share.sh step will re-create a share on its next pass and it will fail the same way until the direct-dial root cause is fixed. Name fmmg-live still reserved to the account; https://fmmg-live.share.zrok.io = 404.
- LOCAL FILES: cloudflared binary (40MB, static) at workdir/cloudflared — LOCAL ONLY, never commit. bore binary at /tmp/bore (+/tmp/bore.tar.gz) — disposable.
