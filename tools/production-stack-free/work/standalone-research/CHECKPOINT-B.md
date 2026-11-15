# WORKER B — CHECKPOINT
Lane: free-equivalents + production-stack, standalone-apps + research worker.
Started: 2026-11-14 ~17:15 CST.
WORKDIR (intended): ~/workspace/_free-equivalents-20261114/work/standalone-research/
WORKDIR (actual, quota fallback): /worker-b/  — /home/hatch btrfs reports "Disk quota exceeded" on EVERY write (even 0-byte touch) despite df showing 28G avail. Overlay rootfs / has 7.1G avail and IS writable. Retry home writes periodically; copy deliverables to intended workdir if quota clears.
RAM: ~2.8G avail at start. No Blender runs (Worker A owns Blender).
Tools present: xvfb-run, Xvfb, unzip, dpkg-deb, curl, python3 3.12.3, ffmpeg (x11grab screenshots). NO cargo/rustc, NO scrot/import.

## Status
- [ ] 1. nijigenerate smoke test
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

## Next step
Read catalog §7 + §9 and cat5/cat6 TOOL-NOTES, verify download file inventory, then job 1.

## 2026-11-14 ~23:53 — VM RESTART, recovery
- VM rebooted (~23:51): uptime 3 min at 23:53, /tmp wiped, /worker-b gone (overlay rootfs is ephemeral — confirmed). Home survived intact.
- Home quota CLEARED after restart: home writes work again (30G avail on /home/hatch). RAM tight post-reboot: 1694 MB avail.
- LOST in restart: all /worker-b screenshots (pre-restart nijigenerate proof shots). Own-eyes observations survive in context + this checkpoint; key shots must be RE-TAKEN.
- PROVEN before restart (own-eyes): nijigenerate v1.0.0-beta4 LAUNCHES + renders welcome screen under dbus-run-session on Xvfb :77 (crashes without D-Bus: dbus-launch missing; first crash was D-Bus, Oct 7 crashdumps were SDL-window fails). File > New creates a project (empty canvas). File > Import submenu lists PSD/Krita/nijilive/Image Folder. Import Image Folder opens the app's own directory-picker dialog. Window needs manual XMapWindow (no WM on this VM).
- Recovery done: /worker-b recreated, nijigenerate re-extracted, Quezada pieces re-copied to /worker-b/niji-test/, xdrive.py now in home workdir scripts/ (durable). Next: relaunch Xvfb + app, redo New > Import Image Folder.
