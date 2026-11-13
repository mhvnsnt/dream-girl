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
- **Phone reachability is not proven from this VM.** Tailscale is installed
  but NOT connected. The VM's addresses are `198.19.0.2` /
  `fd8b:4f84:7d32:99::2`. How the phone reaches `:6080` depends on the
  parent agent's exposure route — the servers listen on `0.0.0.0`.
- **Memory is tight** (7.9 GB total, ~1.8 GB free with other lanes' Blenders
  running). One GUI Blender + one headed Chrome at a time.
- **Blender GUI is slow to first draw** under software GL (~1–2 min) — the
  desktop looks black until it finishes loading; that is normal, not a failure.
- **Long-lived servers must run as persistent background sessions.**
  `nohup … &` inside a one-shot shell dies when the shell's session ends —
  the runtime tears the process group down.
