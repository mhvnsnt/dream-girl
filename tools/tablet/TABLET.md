# Phone as Art Tablet — Dream Girl anime studio stack

## What works NOW (proven 2026-11-12)

**The owner's phone works as a drawing tablet through the live-view display's
noVNC client.** Open the noVNC page in the phone browser and the desktop on
display `:10` appears; finger/stylus drags draw in Blender Grease Pencil Draw
Mode exactly where dragged — proven with two strokes drawn from the web client
into the headed Blender (see proof screenshots below). No app to install, no
purchase, no card.

- **URL (phone browser):** `http://<this VM's address>:6080/vnc.html?autoconnect=true`
  (port **6080**, the live-view lane's noVNC; display `:10`, RFB 5910. Use the
  reachable address the live-view lane publishes for this VM — the VM's
  internal `198.19.0.2` is NOT the phone-reachable address.)
- **Phone steps:** open the URL → the desktop appears → Blender is already
  open in Draw Mode with the `GPencil` object → drag on the canvas to draw.
  The file `tablet-draw.blend` is the ready-made draw file (Grease Pencil,
  Draw Mode, white "WhiteStroke" material set — strokes currently render
  black because the Pencil brush uses the auto "Black" material; cosmetic).
- **Proof:** `novnc-stroke-proof.png` (395,724 B) and
  `novnc-stroke-proof2.png` (396,958 B) — a diagonal stroke (90,250)→(340,720)
  and a zigzag (700,250)→(950,700) drawn from the noVNC client, landing
  exactly where dragged. The strokes are saved inside `tablet-draw.blend`
  (100,260 B). `novnc-opened2.png` shows Draw Mode + GPencil active before
  drawing.

## What is still blocked

- **Stylus PRESSURE and TILT do not work on this VM.** Pressure needs the
  Linux `uinput` kernel interface (`/dev/uinput`), which does not exist here
  and cannot be created (no `CAP_MKNOD`, no `/lib/modules`, no `/dev/input`).
  Drawing through noVNC is mouse-grade: position only, constant pressure.
  Pressure would need a host/VM where `/dev/uinput` exists or can be created.
- **Weylus does NOT fit this VM (proven, twice).** Weylus 0.11.4
  (github.com/H-M-H/Weylus, open-source, Rust) was researched from its real
  README, installed from its GitHub release (`weylus-linux.zip`, sha256
  `8f0a64…b8a99f`), missing libs fixed from Ubuntu 24.04 `.deb`s, and run
  headless on display `:10` (web 1701, websocket 9001). With uinput on it
  errors `failed to open /dev/uinput` and the client never starts; with
  uinput off it **segfaults (exit 139) ~1 s after the client config** — twice,
  before any frame or pointer event. Video never flowed. `weylus_va_static`
  is the same 0.11.4 code (only ffmpeg/VAAPI linkage differs) — not a
  different route. `start-weylus.sh` / `stop-weylus.sh` are kept in this
  folder for a host where `/dev/uinput` exists.
- **VirtualTablet does NOT fit this VM either.** It is commercial (not
  open-source); its WiFi/USB server needs write access to `/dev/uinput` (same
  blocker); its Bluetooth flavor needs the phone to pair as a Bluetooth HID
  device, and this VM has no Bluetooth radio.

## Files in this folder

- `CHECKPOINT.md` — append-only log of every step, including the Weylus
  segfault reproductions and the incident below.
- `tablet-draw.blend` (100,260 B) — Grease Pencil draw file, Draw Mode,
  with the two proof strokes saved in it. Built headless by
  `build-tablet-draw.py` (Blender 5.2.4 LTS).
- `novnc-stroke-proof.png`, `novnc-stroke-proof2.png` — the gate screenshots.
- `novnc-opened2.png` — Draw Mode + GPencil active, before drawing.
- `proof-novnc-step*.py`, `diag-*.py` — the Playwright/noVNC probe scripts
  (Chromium at `~/.cache/ms-playwright/chromium-1243/chrome-linux64/chrome`,
  `--no-sandbox --disable-gpu --disable-dev-shm-usage`).
- `weylus-0.11.4/`, `weylus-linux.zip`, `debs/`, `deps-root/`,
  `weylus-run1.log`, `weylus-run2.log`, `start-weylus.sh`, `stop-weylus.sh`.

## Notes for the next lane

- Keyboard reaches Blender through noVNC now that the headed Chrome window
  is gone (focus was stuck on Chrome while it lived). Typing a path into
  Blender's file browser works; Enter opens the file.
- noVNC pointer lessons: a click on an open menu dismisses the menu instead
  of acting (click once to close, then act); workspace-tab switches take
  ~6 s on this loaded VM (click, wait 8 s, then judge); the first pointer
  action of a fresh session is sometimes eaten — warm up with a harmless
  move/click first. Menus open under the pointer; the old Chrome window used
  to cover the centre of the screen and hide dialogs behind it.
- **Incident (2026-11-12 ~19:15 CT):** while cleaning up stale Playwright
  Chrome processes I ran `pkill -f "chrome-linux64/chrome"`, which matched
  and killed the live-view lane's headed Chrome window (PID 8938, ttyd
  `:7681`) — Xvnc, websockify, ttyd (PID 5448, still listening on 7681) and
  the headed Blender are unharmed; only the Chrome window is gone, and it
  was not relaunched (the live-view lane's process — parent decides). The
  Chrome tab had also been crashing on its own ("Aw, Snap! Error code: 9")
  under memory pressure before that. Lesson: never `pkill -f` with a pattern
  that matches other lanes' processes or your own command line.
- Memory on this VM is tight (OOM kill seen during the save step) — avoid
  parallel Chrome launches.
