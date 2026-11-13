# Live view — all work visible on display :10

The live desktop on display `:10` is the single live window for everything.
Every kind of work happens on `:10` so the owner sees it in the noVNC page.
Nothing runs headless-invisible while he is watching.

## What is on :10 (verified 2026-11-12 ~22:32 CT)

| Work | How it appears on :10 | Status |
|---|---|---|
| Blender (GUI, Grease Pencil) | Blender 5.2.4 LTS GUI, full screen (Layout workspace, default cube) | LIVE — relaunched 22:30 CT (pid 131715, ~670MB). Splash dismissed. |
| FFmpeg / terminal work | Large white xterm at the bottom-left (`LIVE-TERMINAL-FFMPEG`, 128x15) + the small original xterm (top-left) | LIVE — large xterm launched 22:32 CT. Run FFmpeg in it and the owner watches the encode live. |
| Browser work | Headed Playwright Chromium on :10 | ON DEMAND — not running now. See below. |
| Terminal-over-web | ttyd on port 7681 (a second live stream of the shell) | LIVE — ttyd pid 4403. |

Screenshot proof (lane workdir): `desktop-full.png` — Blender GUI full
screen + the large terminal at the bottom-left.

## Blender

```bash
env -u PYTHONPATH DISPLAY=:10 <blender-5.2.4>/blender --factory-startup
```

Run it as a persistent background session (agent exec `background:true`) —
not as a nohup child of a one-shot shell, or the runtime tears it down.
Blender takes ~1–2 min to first draw (software GL). The splash screen
dismisses with Escape (or a click on "General"). Do NOT launch a second
Blender GUI while one is running — Blender renders OOM-kill each other.
Memory: a light GUI is ~670MB; check `free -m` before launching and do NOT
starve a running render (the 000B satsuei render is the priority).

## FFmpeg / terminal work

Run FFmpeg (and any terminal work) in the large xterm on :10
(`LIVE-TERMINAL-FFMPEG`), not in a hidden exec session. The owner watches
the encode progress live (frame count, fps, time). The ttyd terminal
(port 7681) is a second live stream of the shell for the same purpose.

```bash
LIVE=~/workspace/_live-view-novnc-20261112
LD_LIBRARY_PATH=$LIVE/libtinfo5-root/lib/x86_64-linux-gnu DISPLAY=:10 \
  $LIVE/xterm-root/usr/bin/xterm -geometry 128x15+0+724 -title "LIVE-TERMINAL-FFMPEG"
```

## Browser work

A headed browser on :10 is available on demand (Playwright Chromium —
`/opt/meta-chromium/chrome` is policy-locked, do not use it):

```bash
DISPLAY=:10 <playwright-chromium>/chrome --no-sandbox --disable-gpu
```

It is NOT running now, on purpose: memory is tight while the 000B render
runs, and a headed Chromium (~500MB–1GB) risks OOM-killing the render (the
largest process). The checkpoint's standing rule applies — do not relaunch
the headed browser while memory is tight. Launch it when memory frees up or
the render finishes. No browser work is currently running on :10, so there
is no browser work to show right now. (The chat's cloud browser is a
separate thing — it opens the noVNC page; it is not a headed browser on
:10.)

## The headed browser window in the chat

The noVNC page opens in the chat's browser at the public tunnel URL (see
tunnel/README.md). The URL must be regenerated immediately before opening
(it rotates in 1–7 minutes). The recommended form:

```
https://<subdomain>.lhr.life/vnc.html?autoconnect=true&resize=scale&quality=4&compression=2
```

## How to bring the whole desktop up from the repo alone

```bash
bash tools/live-view/start-live-view.sh   # servers: Xvnc :10, websockify, ttyd
# (then the desktop apps, as above: Blender GUI + large xterm)
bash tools/live-view/tunnel/start-tunnel.sh  # public URL, print + open immediately
```

`start-live-view.sh` now launches the desktop apps too (Blender GUI +
large xterm) when the servers are up. See that script for the exact
commands.
