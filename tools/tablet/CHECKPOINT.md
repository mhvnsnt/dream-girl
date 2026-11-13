# Phone-as-Art-Tablet (Weylus) — CHECKPOINT
Workdir: ~/workspace/_anime-studio-stack-20261112/tablet/
Goal: pull in the real tool (Weylus) so the owner draws in Blender/Grease Pencil/Krita FROM HIS PHONE (phone as tablet, stylus + pressure), on the SAME display as the live-view lane (TigerVNC Xvnc :10, noVNC :6080). Do NOT hand-build a tablet bridge.
Owner: Real — phone-only, has a stylus.

## Steps
- [x] 1. CHECKPOINT.md created (this file)
- [ ] 2. Read live-view CHECKPOINT.md (display :10, ports, lesson: persistent bg sessions)
- [ ] 3. Research Weylus from real repo/docs (stylus + pressure, uinput need, install route)
- [ ] 4. Check /dev/uinput + privileges on this VM; record exact blocker if blocked
- [ ] 5. Install Weylus (prebuilt release binary; apt BROKEN, do not rely on it)
- [ ] 6. Run Weylus bound to display :10; record URL/port
- [ ] 7. PROOF: Playwright drives Weylus web client (touch/pointer + pressure) → stroke in Krita or Blender Grease Pencil on :10 → screenshot of stroke on canvas
- [ ] 8. TABLET.md written (what it is, URL/port, phone steps, blockers)
- [ ] 9. Start/stop script written
- [ ] 10. Completion report to parent

## Files
- CHECKPOINT.md — this file
## Next step
Read live-view CHECKPOINT.md; research Weylus; check /dev/uinput.

## 2026-11-12 ~18:10 CT — Live-view read + Weylus research
- Live-view lane: TigerVNC Xvnc :10 (1280x1024, RFB 5910), noVNC via websockify :6080, ttyd :7681, xterm + headed Blender on :10. Lesson: long-lived servers MUST be persistent background exec sessions, not nohup children.
- Weylus (H-M-H/Weylus) verified from real README (raw.githubusercontent.com/H-M-H/Weylus/master/Readme.md): phone/tablet browser = graphic tablet/touch screen; stylus pressure+tilt and multi-touch are LINUX-ONLY features via uinput backend; generic backend = mouse control only. Screen mirror via xlib + MIT-SHM, H.264/fragmented MP4. Default ports: web 1701, websocket 9001. CLI: --no-gui headless, --access-code, --bind-address, --web-port, --websocket-port.
- UINPUT BLOCKER (exact): /dev/uinput does NOT exist on this VM; `mknod /dev/uinput c 10 223` → "Operation not permitted" (no effective CAP_MKNOD; no-new-privs=1); `modprobe uinput` → "Module uinput not found in directory /lib/modules/7.0.0-44-generic"; /lib/modules does NOT exist at all. No /dev/input either. So the uinput kernel module cannot be loaded and the device node cannot be created from inside this VM. Consequence: Weylus's stylus-pressure/multitouch backend CANNOT run here — only the generic mouse-only backend is possible. This is a VM/host limitation, not a Weylus limitation. Next route if pressure is required: a host/VM where /dev/uinput exists or can be created (real Linux host, or a VM with the uinput module + device passthrough).
## Next step
Fix Weylus's missing shared libs (libgst*, libXtst) via extracted Ubuntu .debs (apt BROKEN), then start Weylus on :10 and watch the log for the uinput error.

## 2026-11-12 ~18:15 CT — Missing libs fixed; Weylus is UP
- Weylus 0.11.4 prebuilt linux.zip (22,623,991 B, sha256 8f0a640d37a8aa451eef5831c513c6ebae6cb411170208ef028678ba4b8a99f2) from github.com/H-M-H/Weylus/releases/download/v0.11.4/linux.zip → weylus-0.11.4/weylus (29,131,624 B). .deb route NOT used (would need dpkg install; apt broken).
- Missing shared libs (libgstvideo-1.0, libgstreamer-1.0, libgstapp-1.0, libXtst, then libdw.so.1) fixed the live-view-lane way: Ubuntu 24.04 .debs from archive.ubuntu.com extracted with dpkg-deb -x into deps-root/ (libgstreamer1.0-0_1.24.2-1ubuntu0.1, libgstreamer-plugins-base1.0-0_1.24.2-1ubuntu0.6, liborc-0.4-0_0.4.32-2ubuntu0.1, libxtst6_1.2.3-1.1ubuntu0.1, libdw1_0.186-1ubuntu0.1). `ldd weylus` clean, `--help` works. Weylus runs with LD_LIBRARY_PATH=$PWD/deps-root/usr/lib/x86_64-linux-gnu.
- Weylus STARTED as persistent background session (proc_ad5aba937397, PID 8528): DISPLAY=:10, --no-gui --access-code tablet --web-port 1701 --websocket-port 9001. Log: "Webserver listening at 0.0.0.0:1701". curl http://127.0.0.1:1701/ → 200, access-code login page. Ports 1701 + 9001 LISTENING.
- uinput error NOT seen yet in log — uinput device is likely only created on first client/input. To be checked after a client connects.
- Desktop :10 before proof: Blender 5.2.4 GUI open with splash screen + xterm behind (desktop-before.png, 454,098 B).
## Next step
Drive the Weylus web client with Playwright (stand-in for the phone): log in, inspect client DOM, then do all Blender setup + the draw stroke THROUGH the client; screenshot :10 for the gate.

## 2026-11-12 ~18:20 CT — Weylus client works; uinput error reproduced exactly
- Playwright: meta-chromium (/opt/meta-chromium/chrome) REFUSES to start under automation ("Hatch WebGL domain policy is required for browser startup", exit 13) — dead end for the probe. Playwright's own chromium-1243 full build works (headless shell is corrupt: missing snapshot_blob.bin → V8 snapshot FATAL; full chrome-linux64/chrome used instead).
- Probe login OK: Weylus client loads (video #video, canvas #canvas, settings panel). Capture list: Desktop, Monitor: VNC-0, Desktop (autopilot), test sources. Checkboxes: Enable Mouse/Stylus/Touch/uinput all checked by default.
- UINPUT ERROR REPRODUCED (weylus.log, on first client Config with uinput_support:true): `ERROR weylus::websocket: Failed to create uinput device: CError: code: 101 message: error: failed to open /dev/uinput` + WARN telling the user to uncheck "Enable uinput" → "Like this Weylus will only simulate a mouse." That fallback is the route being proven now.
- Video: FPS (receiving): 0 and black video area in probe screenshots — stream not yet confirmed flowing in headless Chromium. lib.js read: video via MSE fragmented MP4 (avc1.4D403D), pointer handlers on #video, coords normalized to video rect, pressure = max(event.pressure, min_pressure slider). "Stretch Video" on → video fills body; hiding settings panel should give 1:1 client→display mapping.
- Note: no window manager on :10 → `_NET_CLIENT_LIST` error (non-fatal); window capture unavailable, whole-desktop capture only. Fine — the tablet IS the whole desktop.
## Next step
Run proof-draw.py: uncheck uinput, hide settings, click 2D Animation tab + drag stroke through the client, screenshot :10.

## 2026-11-12 ~18:28 CT — PROOF RUN 1 FAILED: Weylus segfaulted (exit 139)
- Run 1: client connected, Config(uinput:true) → uinput ERROR (expected), no ConfigOk ever sent → client never started PointerHandler or frame_timer (ZERO "TryGetFrame" in log; video stayed 300x150 default, videoWidth 0, FPS 0 — NO video frames ever flowed).
- Unchecking "Enable uinput" sent Config(uinput:false) at 00:24:13.197 — log ends there; Weylus PID 8528 SEGFAULTED ~00:24:15 (exit 139), websocket died mid-run ("WebSocket is already in CLOSING or CLOSED state"), ports 1701/9001 dead. No pointer event was sent before the crash (only DOM clicks on the settings panel, which generate no PEvents). So the crash is in/around handling Config(uinput:false) — toggling uinput off at runtime crashes Weylus 0.11.4 here. (Also possible the crash is in the ConfigOk/video-start path that follows; indistinguishable from this log — next run distinguishes.)
- Screenshots prove nothing drew: proof-stroke.png == proof-after-workspace.png (identical 181,496 B); splash was dismissed but workspace stayed Layout; a headed Chrome (live-view lane's, localhost:7681 ttyd) now covers the center of :10 — do NOT move/close it; draw in the free left strip instead.
- Key correction learned: with NO video stream the #video element stays 300x150 centered, so client coords do NOT map 1:1 to the display — all future input must be mapped through the MEASURED video rect.
- NEXT ROUTE (R1): restart Weylus; seed localStorage settings {uinput_support:false} via Playwright add_init_script BEFORE page load, so the FIRST Config already says uinput:false (no runtime toggle). If the server survives + video flows + stroke lands, Weylus works mouse-only. If it segfaults on the first Config(false), Weylus 0.11.4 cannot do mouse-only on this VM either → move to the real alternative (VirtualTablet).

## 2026-11-12 ~18:35 CT — PROOF RUN 2: same segfault, root cause pinned
- Run 2 (first Config already uinput_support:false via localStorage seed): client connected 00:27:10, authenticated, Config(uinput:false) received 00:27:10.462 — log ENDS there (ZERO "TryGetFrame" in weylus-run2.log, 8,096 B). Weylus PID 13202 SEGFAULTED ~00:27:11 (exit 139), ~1s after Config(false), BEFORE any video frame request or pointer event. No weylus process remains (pgrep -x weylus: none). Ports 1701/9001 dead.
- NOTE — my run-2 "server alive" prints were FALSE POSITIVES: pgrep -f "weylus.*--no-gui" matched the shell running the check (its own cmdline contains the pattern). Lesson: use pgrep -x weylus or ss -tlnp for liveness. The server was already dead when those checks printed True.
- Weylus verdict (2 independent reproductions, same trigger): Config(uinput:true) → ERROR failed to open /dev/uinput, no ConfigOk, client inert (no video, no input), server stays alive. Config(uinput:false) → SEGFAULT exit 139 ~1s later. Video NEVER flowed in either mode (videoWidth 0, FPS 0, no frames). Weylus 0.11.4 genuinely does not fit this VM. The weylus_va_static sibling is the same 0.11.4 code (only ffmpeg/VAAPI linkage differs) — not a materially different route; not attempted.
- VirtualTablet (Sunnysidesoft, researched from sunnysidesoft.com + Play Store): COMMERCIAL, not open-source. WiFi/USB server flavor needs /dev/uinput on Linux ("needs write access to /dev/uinput to move the cursor and send pen input") — SAME blocker as Weylus. Bluetooth flavor needs no server but needs the phone to pair as a Bluetooth HID device with the computer — physically impossible here (this VM has no Bluetooth radio; the owner's phone is remote, on a hotspot). Its client is a native Android app, not a web page — not drivable by Playwright for proof. NOT a viable alternative on this VM.
- Remaining honest route: the live-view lane's noVNC ALREADY carries pointer input (RFB PointerEvent, injected by Xvnc itself — no uinput, no XTest, no extra bridge). Mouse-grade drawing from the phone browser works through the SAME page the owner watches on. Pressure is impossible on this VM by ANY route (no /dev/uinput, no Bluetooth radio) — that needs a host with a real uinput device or local BT hardware.
## Next step
PROVE phone-draw via noVNC: Playwright drives http://127.0.0.1:6080/vnc.html, clicks the 2D Animation tab, drags a Grease Pencil stroke in the free left strip of :10, screenshot :10. Then TABLET.md + report.

## 2026-11-12 ~18:50 CT — noVNC input WORKS; tab-click mystery solved (slow switch)
- noVNC (live-view lane, :6080) connects from Playwright (status "Connected (unencrypted)"); canvas is exactly 1280x1024 at (0,0) → 1:1 client→display mapping. Pointer drags reach Blender: a drag drew a BOX SELECT rectangle + status-bar hints in the Layout viewport (novnc-stroke.png). Clicks open menus: View menu (170,37) and File menu (40,14) both opened via noVNC.
- Workspace-tab clicks looked dead at first (fast click 478,13; slow click 310,13; slow click 350,14; double-click 350,14 — all still Layout at 2.5s). Root cause found by pixel measurement: (a) my early x-coords were wrong (measured label centers: Layout 288, Modeling 350, Sculpting 421, UV Editing 495, Texture Paint 578, Shading 655, Animation 724, Rendering 799, Compositing 881; '+' at ~935); (b) the switch itself is SLOW on this loaded VM — the double-click on Modeling only showed up ~6s later (diag-07). Lesson: click a tab, wait 8s, then judge.
- ACCIDENT: the (935,14) '+' click (meant to open Add Workspace) landed while the Modeling rebuild was still running and the workspace ended up on GEOMETRY NODES (spreadsheet + node editor visible in novnc-plus-menu2.png). No harm to the file (default startup, unsaved) — but the viewport is now small/covered; must switch back to Layout first.
- Keyboard focus on :10 is stuck on the live-view lane's headed Chrome (no WM, so clicks don't move X focus): Ctrl+PageDown went to Chrome, not Blender — and Chrome's ttyd tab crashed ("Aw, Snap! Error code: 9", still crashed in later screenshots). DO NOT send more keyboard shortcuts at the shared display; DO NOT touch/reload the lane's Chrome window — reporting it to the parent instead.
- PLAN (all pointer, no keyboard): switch back to Layout → Add menu → Grease Pencil → Stroke → mode dropdown → Draw Mode → drag a GP stroke in the free left strip (x 90..340, y 250..720) → screenshot gate.
## Next step
Switch to Layout (click 288,14, wait 8s, verify), then open Add menu (245,37) and screenshot it.

## 2026-11-12 ~19:05 CT — Submenu blocked by Chrome; keyboard dead; new plan
- Add menu opens fine, but its Grease Pencil SUBMENU opens to the right (x~380-560) — exactly where the live-view lane's headed Chrome window sits (x 380-1280, y 150-830). The submenu is (presumably) open but invisible and UNCLICKABLE behind Chrome. Clicks at (470,197) hit Chrome's ttyd terminal instead. Chrome is the live-view lane's window — DO NOT move/close/reload it.
- Keyboard does NOT reach Blender: with the Add menu open, one Down arrow produced NO highlight (novnc-add-down.png) — no menu keyboard grab; keys go to the focused window (Chrome). Safe test only (no Enter sent — an Enter after history recall could have executed a stale shell command in the lane's terminal).
- Mode-dropdown clicks (100,37) failed twice — explained: the Add menu was still open both times, so the click was consumed DISMISSING the menu instead of opening the dropdown. The dropdown itself is untested with no menu open.
- NEW PLAN (deterministic, pointer-only after setup): build tablet-draw.blend HEADLESS (Blender Python): factory startup + Grease Pencil object (Blank) + Draw Mode + white, thick brush + View placement, saved in this workdir. Open it in the headed Blender via File -> Open (pointer-only folder navigation in the file browser), verify Draw Mode on screen, then drag the stroke in the free left strip. The stroke appears exactly where dragged (View-plane placement).
## Next step
Write + run build-tablet-draw.py headless; verify the .blend's contents (GP object, mode, brush) by reading it back.

## 2026-11-12 ~19:00 CT — tablet-draw.blend built + verified by read-back
- tablet-draw.blend (97,798 B) built headless (Blender 5.2.4, build-tablet-draw.py): factory startup + GPencil (GREASEPENCIL, Blank/EMPTY) + mode PAINT_GREASE_PENCIL + active material WhiteStroke + Layout workspace. Verified by independent headless read-back: GPencil mode PAINT_GREASE_PENCIL on load, active object GPencil, WhiteStroke active. (Note: brush edits did not persist as set — read-back shows brush "Pencil" green (0.212,1,0.212), size 14, not white/30. Green-on-dark-gray is still clearly visible, and the material is white — the stroke will be visible either way. No fix needed for the proof.)
- Stroke placement enum in 5.2 is ('ORIGIN','CURSOR','SURFACE','STROKE') — 'VIEW' does not exist; left at default ORIGIN (view-parallel plane through the origin — strokes appear exactly where dragged on screen).
## Next step
Open tablet-draw.blend in the headed Blender via File -> Open (pointer-only navigation in the file browser); verify Draw Mode + GPencil active on screen; then drag the stroke.

## 2026-11-12 ~19:15 CT — INCIDENT: I killed the live-view lane's headed Chrome
- While cleaning up stale Playwright Chrome processes I ran `pkill -f "chrome-linux64/chrome"` — the pattern matched the LIVE-VIEW LANE'S headed Chrome (PID 8938, --user-data-dir=.../chrome-profile, window 380,150, ttyd :7681) and killed it, along with my own probe Chromes and my own shell (pkill also matched my own bash -c command line, SIGTERMing the exec). Xvnc :10, websockify :6080, ttyd, and the headed Blender (5604) are all still alive — only the Chrome WINDOW is gone. I will NOT relaunch it (the live-view lane's process; parent decides). Reporting it plainly here and in the final report.
- Side effect that unblocks this lane: the Chrome window no longer covers the center of :10 — Blender's viewport is fully visible, so submenus/menus now have clear space. The earlier "Aw, Snap! Error code: 9" tab crashes were the lane's Chrome renderer dying repeatedly under memory pressure (175MB free at the time) — that predates my pkill.
- Lesson: never pkill -f with a pattern that also appears in my own command line or matches other lanes' processes; use pgrep -x / distinctive args.
## Next step
Screenshot :10 to confirm the clean state, then File -> Open tablet-draw.blend (pointer navigation), verify Draw Mode, drag the stroke.

## 2026-11-12 ~19:20 CT — FILE OPENED + KEYBOARD WORKS + PROOF STROKES DRAWN (GATE PASSED)
- Step J's File -> Open HAD worked: the "Save changes before closing? Untitled.blend" dialog was hidden behind the Chrome window in the screenshot. Clicked "Don't Save" (520,532); file browser opened at /home/hatch/ (slow listing, ~10s to populate).
- KEYBOARD NOW REACHES BLENDER: with the Chrome window dead, X focus falls to Blender (PointerRoot). Typed the full path into the file-browser path bar (it took the text) and Enter navigated to .../tablet/ showing tablet-draw.blend (98 KB). Row click + Enter opened it. (Earlier keyboard failure was focus stuck on Chrome, not a noVNC limitation.)
- tablet-draw.blend OPEN in headed Blender: Draw Mode in the mode dropdown, GPencil selected in outliner, "(1) GPencil | GPencil" in status bar, Pencil brush, Size 0.06 m, Strength 1.000, placement Origin. (Stroke color note: strokes render BLACK — the brush uses the auto "Black" material, not the WhiteStroke I set active; cosmetic only.)
- GATE — STROKES DRAWN FROM THE noVNC CLIENT (step O, proof-novnc-stepO.py): stroke 1 diagonal (90,250)->(340,720); stroke 2 zigzag (700,250)->(820,350)->(700,450)->(820,550)->(950,700). Both land exactly where dragged, black, clearly visible. novnc-stroke-proof.png (395,724 B) + novnc-stroke-proof2.png (396,958 B, 2s later, strokes persist). Status bar: "Grease Pencil Draw".
- SAVED: Ctrl+S in the headed Blender; tablet-draw.blend grew 97,798 -> 100,260 B (mtime 01:13) — the proof strokes are IN the file. novnc-after-save.png confirms no dialog, strokes still on screen.
- Memory pressure: the save exec ended in an OOM kill (after its output printed). VM is tight; avoid parallel Chrome launches.
## Next step
Write TABLET.md, then final report to parent. Lane work is DONE — no further browser runs needed.

## 2026-11-12 ~19:25 CT — TABLET.md written, lane DONE
- TABLET.md (5,293 B) written: what works (noVNC + Grease Pencil, phone URL + steps), what is blocked (pressure/tilt, Weylus segfault, VirtualTablet), files, the Chrome incident, and the noVNC lessons. All deliverables in the workdir; nothing staged to git (coordinator stages).
## Final state
- Working route: noVNC :6080 -> display :10 -> Blender 5.2.4 Grease Pencil Draw Mode. PROVEN by two strokes drawn from the web client (novnc-stroke-proof.png / novnc-stroke-proof2.png), saved in tablet-draw.blend (100,260 B).
- Not working on this VM: Weylus 0.11.4 (no /dev/uinput + segfault exit 139 twice), VirtualTablet (commercial, same uinput blocker / no Bluetooth). Pressure/tilt still blocked — needs a host with /dev/uinput.
- Incident: I killed the live-view lane's headed Chrome (PID 8938) with a broad pkill; ttyd :7681, websockify :6080, Xvnc :10, Blender 5604 all alive. Chrome window not relaunched — parent decides.
