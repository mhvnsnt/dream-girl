# WORKER B — CHECKPOINT
Lane: free-equivalents + production-stack, standalone-apps + research worker.
Started: 2026-11-14 ~17:15 CST.
WORKDIR (intended): ~/workspace/_free-equivalents-20261114/work/standalone-research/
WORKDIR (actual, quota fallback): /worker-b/  — /home/hatch btrfs reports "Disk quota exceeded" on EVERY write (even 0-byte touch) despite df showing 28G avail. Overlay rootfs / has 7.1G avail and IS writable. Retry home writes periodically; copy deliverables to intended workdir if quota clears.
RAM: ~2.8G avail at start. No Blender runs (Worker A owns Blender).
Tools present: xvfb-run, Xvfb, unzip, dpkg-deb, curl, python3 3.12.3, ffmpeg (x11grab screenshots). NO cargo/rustc, NO scrot/import.

## Status
- [ ] 1. nijigenerate smoke test — LAUNCH + IMPORT PROVEN (shot 16, 03:49 UTC): welcome renders, File > New creates empty project, File > Import > Image Folder opens dir picker, 4 Quezada PNGs (head base, hair, eyes-open, mouth-rest) imported and RENDERED on canvas (eye + dreads + head base visible, stacked). Driving notes: XTest clicks need 2nd click to activate on links/dialog buttons; double-click needs fast pairs (~100ms); OK button center ~(1000,582), not the field edge. STILL OWED in job 1: mesh + one parameter on one piece.
- [ ] 2. Inochi Creator + Session smoke tests
- [ ] 2. Inochi Creator + Session smoke tests
- [ ] 3. Synfig smoke test
- [ ] 4. Umamo install test (dpkg-deb -x, NO apt)
- [ ] 5. Ayatsuri2D build-or-hold (timebox ~60 min)
- [ ] 6. Material Maker pull + smoke test
- [ ] 7. PD Toon Kit Lite direct-download attempt
- [ ] 8. CEB SAM 3D Body Loader attempt + model licence research + Linux worker path
- [ ] 9. KinemIQ (TIME-SENSITIVE, free exports end 18 Nov 2026)
- [ ] 10. HY-Motion runbook
- [ ] 11. COVERAGE-MAP.md
- [ ] WORKER-B-REPORT.md + copy to intended workdir if quota clears

## 2026-11-14 ~21:27 CST — SUCCESSOR RESUME (Worker B, 2nd successor)
- Parent re-tasked Worker B as successor (predecessor 7de354a6 died on transport/sqlx pool timeout). NOTE: parent CHECKPOINT.md records a runtime refusal of Worker B scope at ~17:11 CT ("CLOSED, do not retry") — the parent has now explicitly re-authorized this resume; flagging the conflict in the final report rather than blocking on it.
- ANOTHER VM restart ~20:00 CST (uptime 1:27 at 21:27 CST): /worker-b wiped AGAIN. Home survived; screenshots 01–08 intact (last 00:03 UTC = 18:03 CST).
- Screenshot 08 (last frame) = SAME ImgLoadError dialog as 05 — predecessor died with the error dialog still open. Real cut-piece import NOT proven. Job 1 still open.
- INVENTORY VERIFIED this run (sha256): nijigenerate 0616c430… ✓ publisher digest; inochi-creator 799b989d… ✓; inochi-session 195e23a4… ✓; umamo 8c2e5ab6… ✓ publisher SHA256SUMS; synfig b85aabc2… ✓ publisher checksum; retarget 521ec8ff… ✓ Extensions API; motion-gen 928e14c0…; livelink zip db1ef774…; blender-mcp mcpb d6fe04dd…, mcp zip a7a9da81…. Cat totals match: cat1 255M, cat2 42M, cat3 5M, cat4 1.1G, cat5 974M, cat6 414M. Disk 121G/150G (81%), RAM 3.3G avail.
- CHANGE OF PLAN: extract + test files go in HOME workdir extract/ + niji-test/ (durable across restarts), NOT /worker-b. Home quota cleared (29G avail).
- Next step: job 1 — extract nijigenerate into home extract/, copy Quezada pieces to niji-test/, relaunch Xvfb :77 + app under dbus-run-session, New > Import Image Folder pointed at the PIECES folder (not the extract dir), screenshot, then mesh + one parameter.

## Next step
Job 1 — nijigenerate smoke test (relaunch + real Quezada piece import).

## 2026-11-14 ~23:53 — VM RESTART, recovery
- VM rebooted (~23:51): uptime 3 min at 23:53, /tmp wiped, /worker-b gone (overlay rootfs is ephemeral — confirmed). Home survived intact.
- Home quota CLEARED after restart: home writes work again (30G avail on /home/hatch). RAM tight post-reboot: 1694 MB avail.
- LOST in restart: all /worker-b screenshots (pre-restart nijigenerate proof shots). Own-eyes observations survive in context + this checkpoint; key shots must be RE-TAKEN.
- PROVEN before restart (own-eyes): nijigenerate v1.0.0-beta4 LAUNCHES + renders welcome screen under dbus-run-session on Xvfb :77 (crashes without D-Bus: dbus-launch missing; first crash was D-Bus, Oct 7 crashdumps were SDL-window fails). File > New creates a project (empty canvas). File > Import submenu lists PSD/Krita/nijilive/Image Folder. Import Image Folder opens the app's own directory-picker dialog. Window needs manual XMapWindow (no WM on this VM).
- Recovery done: /worker-b recreated, nijigenerate re-extracted, Quezada pieces re-copied to /worker-b/niji-test/, xdrive.py now in home workdir scripts/ (durable). Next: relaunch Xvfb + app, redo New > Import Image Folder.
