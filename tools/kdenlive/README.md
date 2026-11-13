# Kdenlive — the NLE for Dream Girl

**Version 26.08.3** (released 7 Nov 2026), GPL-3.0-only, Linux AppImage.
Installed by `install-kdenlive.sh` from **our** release
[`toolchain-nle-v1`](https://github.com/mhvnsnt/dream-girl/releases/tag/toolchain-nle-v1)
(`kdenlive-26.08.3-x86_64.AppImage`, 214,346,232 B,
sha256 `2c8322edfc86605e4c98a78a019310d9b4fc46bb8e94e6fe313dc7dd987e7671` —
official KDE `.sha256` value, fetched live 2026-11-12).

This is the timeline the pipeline was missing: assembly ended at ffmpeg
stitching. Intro + AMV assembly now happens on a real Kdenlive timeline,
then renders through the bundled MLT/melt.

## Install

```bash
bash tools/kdenlive/install-kdenlive.sh [--install-dir DIR] [--tmp-dir DIR]
```

Default install: `~/workspace/tools/kdenlive/kdenlive-26.08.3`.
Pulls from **our release first** (`gh release download`, curl +
`GITHUB_TOKEN` fallback), fails loudly without auth, never silently falls
back to upstream. No FUSE needed (AppImage-extract).

## Run

```bash
# GUI (D-Bus session REQUIRED — silent rc=1 without one; GL shim REQUIRED)
dbus-run-session -- env \
  XDG_CONFIG_HOME=<scratch>/config XDG_CACHE_HOME=<scratch>/cache \
  XDG_DATA_HOME=<scratch>/data \
  LD_LIBRARY_PATH=<install>/lib \
  <install>/usr/bin/kdenlive

# Headless render — the pipeline path (bundled melt 7.43.0 renders the
# .kdenlive project directly; kdenlive_render is a GUI-driven worker, NOT
# a standalone CLI renderer)
<install>/usr/bin/melt -profile dreamgirl_1280 project.kdenlive \
  -consumer avformat:OUT.mp4 vcodec=libx264 crf=18 preset=veryfast an=1
```

Project profile: **dreamgirl_1280** (1280×1280, 24 fps) — installed by the
script into `<install>/usr/share/mlt-7/profiles/` from
`tools/kdenlive/dreamgirl_1280.profile`. Use it for every Dream Girl
timeline so the canvas matches the show's square 1280×1280 / 24 fps.

## Proof (own-eyes gated 2026-11-12)

`tools/kdenlive/proof/dreamgirl-proof-v3.kdenlive` — Gen-5 project
(grounded in KDE's own `tests/dataset/test-mix.kdenlive` +
`dev-docs/fileformat.md`, not from memory): CUT 000C f0–95 +
Boochie-sword f0–71, 1280×1280 / 24 fps.

- Render (bundled melt 7.43.0): `kdenlive-proof-v3.mp4`, 168f, 7.000s,
  1280×1280, 24fps, h264, 4,970,456 B,
  sha256 `dfcab5cf72378d4df04b5603dde92fe14f20d871f9f76258d1b4780da1f200a0`.
  Reproduce with the melt command above (v1/v2/v3 renders were
  byte-identical).
- `proof/gate-f048.png` — frame 48: CUT 000C B&W manga portrait
  (correct clip 1). `proof/gate-f132.png` — frame 132: Boochie with
  sword (correct clip 2, cut at 4s works). The pink bars in the frames
  are baked into the source clips' own framing, not a render defect.
- `proof/gui-proof.png` — GUI: bin shows both clips with thumbnails and
  correct durations (cut000c-v3.mp4 00:00:11:11, boochie-sword-v1.mp4
  00:00:03:22); V1 timeline shows both clips; status bar "3 clips".
- Source clips (in-repo): `episodes/ep01/storyboard/douga/000C/cut000c-v3.mp4`
  (1280×1280, 24fps, 275f, md5 df4403219af226b3246f88a3075400a6) +
  `episodes/ep01/boochie-sword/boochie-sword-v1.mp4` (1280×1280, 24fps,
  94f, md5 9b74ee4808220600b2a2c823a22ca454). The proof `.kdenlive`
  stores their absolute paths under `/home/hatch/workspace/dream-girl/…`
  — relink the clips if you open it on another machine.

## Known VM limitations (not Kdenlive defects)

1. **Missing libOpenGL.so.0 + libEGL.so.1** — Qt6 needs both; the AppImage
   bundles neither. The install script fetches the two Ubuntu noble
   libglvnd `.debs` (`libopengl0_1.7.0-1build1`, `libegl1_1.7.0-1build1`)
   and `dpkg-deb -x`'s them into `<install>/lib`. No root, no apt.
2. **HOME disk-quota wall** — first-run config writes under `~/.config`
   fail (flock error 3, then SIGBUS). Redirect `XDG_CONFIG_HOME` /
   `XDG_CACHE_HOME` / `XDG_DATA_HOME` to writable scratch (as in the Run
   command above) and launch under `dbus-run-session`.
3. **This VM's Xvfb has no GLX extension** — the GUI shows "Could not
   create the video preview window" and the monitors stay grey. Timeline
   editing + melt render are unaffected; on a GL-capable display the
   monitor works.
4. **First open shows a "Clip Problems / Reload" dialog** for both clips
   (paths correct); OK loads them fine. Cause undetermined (hash-check
   quirk) — noted, not blocking. The "Profile '' not found" log line is
   a first-run empty `default_profile` setting, harmless — the document's
   1280×1280/24fps profile IS honored (timeline 00:00:06:23 = 167f @24fps;
   melt render 1280×1280).
5. `melt file.kdenlive tractor2` fails ('Failed to load "tractor2"') —
   melt renders the document's root producer/main_bin playlist, not a
   named timeline tractor. Timeline-tractor rendering is the GUI /
   `kdenlive_render` path.

## What this is NOT

- No interpolation anywhere in this pipeline (owner ban). Kdenlive is
  used for assembly/cuts only; movement comes from drawn frames at
  ≥12 drawings/sec (tweening), never from frame blending.
- DaVinci Resolve Free was evaluated and rejected (Rocky 8.6 target,
  32 GB RAM floor, ~3 GB download, registration, free Linux build can't
  decode H.264 without Studio). Shotcut 26.9.27 is the documented
  fallback if Kdenlive ever fails.
