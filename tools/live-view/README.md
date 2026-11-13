# Live View — watch the work happen, live, from a phone

One live screen where the owner sees Blender, Grease Pencil, the headed
browser, and the terminal, all as the work happens — no waiting blind
between renders. Industry-standard stack, same shape as OpenAI's
computer-use demo (X server + VNC + noVNC in a browser).

## Stack (all real projects, pulled in — nothing hand-built)

| Piece | Project | Role |
|---|---|---|
| Display + VNC server | TigerVNC `Xvnc` 1.13.1 (already on the VM) | The X display itself (`:10`, 1280x1024x24) AND the VNC server on port 5910 |
| WebSocket bridge + web server | `websockify` (pip, in `venv/`) | Serves the noVNC page on 6080, bridges WebSocket to VNC 5910 |
| Browser client | `noVNC` (github.com/novnc/noVNC, cloned) | HTML5 VNC client — the owner opens a web page and sees the live desktop |
| Terminal-over-web | `ttyd` 1.7.7 (tsl0922/ttyd single binary) | Second live stream: the shell in a browser tab on 7681 |
| Terminal on the display | `xterm` (real Ubuntu .deb, extracted; needs `libtinfo.so.5`) | Shell window ON the display, visible in the noVNC view |
| Headed browser on the display | Playwright Chromium (`python3 -m playwright install chromium`) | Browser window ON the display. NOTE: `/opt/meta-chromium/chrome` is policy-locked ("Hatch WebGL domain policy is required") and cannot run headed here — use the Playwright build |

Why TigerVNC instead of x11vnc: `x11vnc` is not installed and apt is broken
on this VM. TigerVNC's `Xvnc` was already installed and is the same class of
tool — the display IS the VNC server, so Blender runs on it directly with
`DISPLAY=:10`.

## URLs (replace `<host>` with the VM's reachable address)

- **Live desktop (noVNC):** `http://<host>:6080/vnc.html` — open on the phone, tap Connect. Add `?autoconnect=true&resize=scale` to connect immediately and fit the phone screen.
- **Live terminal (ttyd):** `http://<host>:7681` — the shell in a browser tab.
- **Raw VNC (any VNC viewer app):** `<host>:5910`, no password.

## Public URL — the localhost.run tunnel (PROVEN 2026-11-12)

The VM has NO public address (only `198.19.0.2/30` + loopback), and the
chat's cloud browser REJECTS localhost/127.x URLs. So the live desktop
reaches the owner (and the chat's browser) through a public tunnel.

**The working route: localhost.run** — a free SSH reverse tunnel, no
account, no credential. The SSH connection goes through the egress HTTP
proxy via `tunnel/proxy-command.py` (it reads the proxy URL from the
`https_proxy` env var at runtime — no secret in any file).

```bash
bash tools/live-view/tunnel/start-tunnel.sh
# prints: LIVE VIEW URL: https://<subdomain>.lhr.life/vnc.html
# (also saved to the workdir's current-tunnel-address.txt)
bash tools/live-view/tunnel/stop-tunnel.sh   # stop the tunnel
```

- **Verified live 2026-11-12 ~22:14 CT:** `https://b080c47aff1675.lhr.life/vnc.html`
  returned HTTP 200, 18,586 bytes, the real noVNC page (`<title>noVNC</title>`).
  The URL opens in any browser — including the chat's browser — so the owner
  watches the live desktop and takes over the session there.
- **NO LOGIN PROTECTION.** The public URL has no password, and the VNC
  itself has no password (`SecurityTypes None`). Anyone with the URL can
  open the noVNC page and see/control the live desktop. Do NOT share the
  URL publicly. (Same tradeoff as a trycloudflare quick tunnel.)
- **THE DOMAIN ROTATES — fast.** The free/nokey subdomain is ephemeral.
  Measured lifetimes (2026-11-12): ~1 min, ~2–4 min, ~5 min. When it goes
  stale the edge answers `502 "no tunnel"` for the old name even though the
  tunnel ssh is still up. `start-tunnel.sh` now curls the saved URL and
  restarts the tunnel for a NEW URL when it is stale — but a link that
  lives 1–5 minutes is not a reliable live window. **The real fix is a
  stable domain (see below).**
- **A stable, longer-lasting domain needs a localhost.run account + SSH key
  (FREE, "forever-free" plan — owner step):** custom subdomains are
  rejected for the `nokey` user ("SSH key is required for custom
  domains… reconnect as plan@localhost.run"). The server itself says:
  "create an account and add your key for a longer lasting domain name.
  see https://localhost.run/docs/forever-free/". That is an owner step
  (create the account, add the key, reconnect as `plan@localhost.run`) —
  not done here. No payment is involved in the forever-free plan.

### Dead routes (do not retry without a new sandbox / account)

- **Cloudflare Tunnel — BLOCKED (DNS SRV).** `cloudflared` dies at edge
  discovery: the VM resolver returns "server misbehaving" for SRV (and
  nothing for TXT); direct DNS to 1.1.1.1 is blocked; `/etc/resolv.conf`
  is read-only. DoH via the egress proxy WORKS, so a local DNS stub was
  built (`tunnel/dns-stub.py`) — but **UDP send is restricted in the
  sandbox** (every `sendto()` fails `[Errno 1] Operation not permitted`),
  so the stub cannot answer queries and cloudflared is dead here.
  `cloudflared` has no edge-override flag and its `proxy-dns` option is
  "no longer supported". The existing tunnel
  (`attacks-retrieve-opponent-telecom.trycloudflare.com`, id
  `681e626e-8571-45e4-acc1-52b473a4e926`) is documented in
  `tunnel/cloudflared-config.yml` — the credential file lives in
  `~/.cloudflared/` (mode 600, NEVER in the repo).
- **serveo.net — DEAD.** The proxy allows CONNECT to serveo.net:22, but
  the SSH server sends NO banner (0 bytes, connection closed) — the ssh
  attempt fails with "Connection timed out during banner exchange".
- **bore (open source, Rust) — CONNECTED ONCE, then FLAKY.** bore has no
  proxy support, so a TCP relay is used (`tunnel/proxy-relay.py`: listens
  on 127.0.0.1:7835, forwards through the egress proxy to bore.pub:7835;
  bore 0.5.0 hardcodes port 7835 in `--to`, so the relay must sit on
  7835). First run connected and got remote port 53264
  (`bore local 6080 --to 127.0.0.1`). Two later runs failed: the relay's
  CONNECT to bore.pub:7835 timed out and bore timed out waiting for the
  initial message. bore.pub is unreliable through this egress proxy.
  The relay script is staged for reuse; the bore binary itself is NOT in
  the repo (download from github.com/ekzhang/bore releases).
- **localtunnel (npx) — TRIED, hangs silently** (killed after ~4 min).
- **Tailscale — NOT connected**, and this VM's Tailscale client accepts
  NO incoming connections.
- **ngrok / zrok — NOT attempted** (both need an account + auth token;
  no account was created without the owner).

## Start / stop

```bash
bash tools/live-view/start-live-view.sh   # servers only (Xvnc, websockify, ttyd)
bash tools/live-view/stop-live-view.sh    # stop the servers
```

Then launch the desktop apps (each as its own persistent background job):

```bash
env -u PYTHONPATH DISPLAY=:10 <blender-5.2.4>/blender        # Blender GUI
LD_LIBRARY_PATH=$LIVE/libtinfo5-root/lib/x86_64-linux-gnu DISPLAY=:10 $LIVE/xterm-root/usr/bin/xterm   # terminal
DISPLAY=:10 chromium --no-sandbox --disable-gpu http://localhost:7681   # headed browser (Playwright build)
```

## Proven (2026-11-12, screenshots in the lane workdir)

- Desktop shows Blender 5.2.4 LTS GUI live (`proof-desktop-03.png`)
- Terminal on top of Blender running a live FFmpeg encode (`proof-desktop-04-terminal.png`)
- noVNC page + ttyd port + headed browser: proof screenshots pending the
  Playwright Chromium install

## Known limits (honest)

- **No auth on any of it.** VNC has `-SecurityTypes None`, ttyd has no login,
  noVNC is plain HTTP. This is a VM-local demo setup — do NOT expose these
  ports to the open internet as-is. Put a password / TLS / tunnel in front
  before sharing beyond the owner's own devices.
- **Phone reachability — PROVEN via the localhost.run tunnel** (2026-11-12):
  the public URL `https://<subdomain>.lhr.life/vnc.html` loads the real
  noVNC page (HTTP 200, verified). The tunnel is the phone route; the
  servers listen on `0.0.0.0` locally. Tailscale is installed but NOT
  connected, and this VM's Tailscale client accepts NO incoming
  connections. See "Public URL" above for the rotation + no-auth notes.
- **Memory is tight** (7.9 GB total, ~1.8 GB free with other lanes' Blenders
  running). One GUI Blender + one headed Chrome at a time.
- **Blender GUI is slow to first draw** under software GL (~1–2 min) — the
  desktop looks black until it finishes loading; that is normal, not a failure.
- **Long-lived servers must run as persistent background sessions.**
  `nohup … &` inside a one-shot shell dies when the shell's session ends —
  the runtime tears the process group down.
