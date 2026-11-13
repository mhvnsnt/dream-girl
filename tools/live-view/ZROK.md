# zrok — FREE, STABLE, permanent public URL for the live desktop

## Status (2026-11-13 ~09:50 CT)
- **Step 1 DONE:** zrok2 v2.0.9 installed + verified (`zrok-bin/zrok2`, sha256-verified download).
- **Step 2 BLOCKED on browser:** myzrok.io account signup needs a live browser task.
  This subagent cannot launch browser tasks — the parent must run it.
  **Exact browser task needed:** sign up at https://myzrok.io with
  fmmg.mars@gmail.com (free tier, NO card), verify email via the Gmail code,
  then copy the environment enablement token from the console
  (`zrok2 enable <token>`). Report the token back to the lane (it is consumed
  once by `zrok2 enable` and stored by zrok in `~/.zrok2` — never write it to
  a file, chat, or the repo).
- Steps 3–7 (enable, reserve name, share, verify, persist, stage) are READY
  to run the moment the token arrives — see `zrok-setup.sh` + commands below.

## Why zrok (and not the others)
- localhost.run free tunnels ROTATE every 1–7 min; a live noVNC session dies
  in ~3.5 min (proven by the rotation-survival test, 2026-11-12 22:46 CT).
  localhost.run stable domain is PAID ($108/year) — not used.
- Cloudflare Tunnel BLOCKED (account has zero zones/domains).
- Tailscale client-only (cannot host).
- serveo / localtunnel / bore / ngrok-free / pinggy: all dead, flaky, or rotating.
- **zrok 2.0** is free, open source (Apache 2.0), hosted by NetFoundry at
  myzrok.io. Free plan: $0/month, NO credit card, 5 GB/day bandwidth,
  25 environments, 50 share backends. Reserved names give a stable address.
- Public shares from unverified free accounts show an anti-phishing
  interstitial on first visit — acceptable; do NOT add a payment method to
  remove it.

## The v2 reserved-name model (replaces v1 `zrok reserve` / `zrok share reserved`)
- `zrok2 create name -n public fmmg-live` — reserves the stable name.
- `zrok2 share public http://127.0.0.1:6080 -n public:fmmg-live --open --headless`
  — starts the share bound to that name.
- Result: **https://fmmg-live.share.zrok.io** — stable, never rotates.
- `zrok2 share public` defaults to CLOSED permission mode — `--open` is
  required so anyone with the URL can open it (same no-login exposure as the
  old localhost.run link — say so plainly; do not share publicly).
- Name fallbacks if `fmmg-live` is taken: `fmmg-live-view`, `dreamgirl-live`.

## Commands (run in ~/workspace/_live-view-novnc-20261112/)
```bash
# 1. Enable the environment (once; token from myzrok.io console)
ZROK_ENABLE_TOKEN='<token>' bash zrok-setup.sh

# The setup script does, in order:
#   zrok2 enable <token> --headless
#   zrok2 create name -n public fmmg-live
#   zrok2 share public http://127.0.0.1:6080 -n public:fmmg-live --open --headless
# It writes the URL to zrok-url.txt. The share runs in the foreground;
# for persistence, the watchdog uses zrok-share.sh (below).

# 2. Verify the URL (twice, minutes apart)
curl -s -o /dev/null -w "%{http_code}\n" https://fmmg-live.share.zrok.io/vnc.html
# + WebSocket handshake: python3 test-websocket.py pointed at
#   wss://fmmg-live.share.zrok.io/websockify (adapt the existing script)

# 3. Useful checks
./zrok-bin/zrok2 status
./zrok-bin/zrok2 list names
./zrok-bin/zrok2 list shares
./zrok-bin/zrok2 overview
```

## Persistence
- The runtime SIGTERMs long-lived background sessions every ~1.8–2h (5 kills
  so far). The share must be restarted when it dies.
- `zrok-share.sh` — checks the public URL (HTTP 200 on /vnc.html); if down
  and no share process is running, restarts it detached with setsid.
- Integration (do AFTER the share is proven working — do not break the
  currently-working localhost.run path first): add a call to `zrok-share.sh`
  in `live-view-watchdog.sh` (the 5-min cron watchdog), and retire the
  localhost.run tunnel regen once the zrok URL is the one handed to the owner.
- The zrok Agent (`zrok2 agent`) also auto-restarts shares with reserved
  names, but the watchdog script is the simpler, already-proven path here.

## Files
- `zrok-bin/zrok2` — zrok 2.0.9 binary (101 MB, from GitHub releases, sha256-verified)
- `zrok-bin/zrok_2.0.9_linux_amd64.tar.gz` + `checksums.sha256.txt` — the download
- `zrok-setup.sh` — enable + reserve + share (takes ZROK_ENABLE_TOKEN)
- `zrok-share.sh` — watchdog helper: restart the share if the URL is down
- `zrok-url.txt` — the stable URL (written by zrok-setup.sh)
- `ZROK.md` — this file
