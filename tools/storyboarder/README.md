# Storyboarder — storyboard tooling for Dream Girl

**Version 3.0.0** (released 17 Feb 2021, a **prerelease**), Wonder Unit,
free to use under a **proprietary Wonder Unit EULA (NOT open source** —
no LICENSE file in the repo; EULA text is `build/license_en.txt` in the
source repo). Linux **.deb** (amd64).
Installed by `install-storyboarder.sh` from **our** release
[`toolchain-nle-v1`](https://github.com/mhvnsnt/dream-girl/releases/tag/toolchain-nle-v1)
(`Storyboarder-3.0.0-linux-amd64.deb`, 120,531,118 B,
sha256 `614dc9f7bd42941748f97568107bf1b4c697878868442ee90dad9e7c186283ce` —
computed; GitHub publishes no hashes for this repo).

Konte is authored ad-hoc in docs + Krita today. Boards now live in
Storyboarder: shots, timing, and dialogue/action per board, with the
panels as the fill layer.

## Install

```bash
bash tools/storyboarder/install-storyboarder.sh [--install-dir DIR] [--tmp-dir DIR]
```

Default install: `~/workspace/tools/storyboarder/storyboarder-3.0.0`.
Pulls from **our release first** (`gh release download`, curl +
`GITHUB_TOKEN` fallback), fails loudly without auth, never silently falls
back to upstream. Extracts with `dpkg-deb -x` (no root, no dpkg install,
no apt). Pre-accepts the EULA (see below).

## Run

```bash
# GUI (--no-sandbox is required when running as root)
dbus-run-session -- env \
  XDG_CONFIG_HOME=<scratch>/config XDG_CACHE_HOME=<scratch>/cache \
  XDG_DATA_HOME=<scratch>/data \
  <install>/storyboarder --no-sandbox
```

Open a board via the welcome screen: **Open...** → navigate to the
project folder → open the `.storyboarder` file (the JSON inside the
`<name>.storyboarder` folder). There is no working CLI open in production
builds (argv loading is dev-only in `src/js/main.js`).

**EULA:** first run shows the Wonder Unit EULA via zenity/kdialog, which
headless VMs lack — without either, the app exits 0 "License not
accepted". The install script pre-creates
`$XDG_CONFIG_HOME/Storyboarder/eulaAccepted`. Read the EULA text
(`build/license_en.txt` in the source repo) before use.

## Why 3.0.0 .deb — the defect log (read before substituting a build)

- **v2.1.0 (stable) Linux AppImage — BROKEN, do not use.** It bundles
  Electron **5.0.11** (verified in the binary: `Electron/5.0.11`,
  Chrome/73 — NOT the pinned Electron 8.4.0) while its `main.js` uses
  the Electron 6+ Promise dialog API. Every file-open crashes the main
  process: `Uncaught Exception: TypeError: dialog.showOpenDialog(...).then
  is not a function` (main.js:537). The welcome screen renders, the GTK
  dialog opens and navigates, the file never loads. sha256 of the AppImage
  (for the record): `aa068c49665ba72a9177351a3bf1c1ed15262c0481854f462cf4e556767b8b32`
  (130,041,205 B). **Not staged.**
- **v3.0.0 Linux AppImage — BROKEN, do not use.** It ships **without its
  bundled ffmpeg** (missing both inside `app.asar` and at
  `app.asar.unpacked`). The ready handler requires
  `@ffmpeg-installer/ffmpeg`, which throws synchronously at require time
  when the binary is absent (`index.js:37`), so the handler dies before
  `openWelcomeWindow()` and **no window ever opens** (black screen,
  process idles in poll; verified by code read + logs + strace + a
  direct `ELECTRON_RUN_AS_NODE` reproduction of the throw). A symlink of
  the system ffmpeg into the unpacked path does NOT fix it — the throw
  happens against the in-asar path first. sha256 of the AppImage (for the
  record): `807942c6420ad745f66978863ecf7e4369ca32b560ece9159c6652401025edef`
  (139,767,296 B). **Not staged.**
- **v3.0.0 .deb — WORKS.** ffmpeg is present both in-asar and unpacked
  (verified live). Electron 11.2.3. Welcome renders, dialog opens,
  real board opens and renders. The trade is honest: the stable is
  broken on Linux, the prerelease .deb works.

## Proof (own-eyes gated 2026-11-13)

`tools/storyboarder/proof/cut000c.storyboarder/` — CUT 000C
("The Schemer and the Host", 15s, 360f @24fps, on twos), built from the
real konte (`episodes/ep01/storyboard/douga/000C/FRAME-MAP-000C.md`,
text verbatim):

- Board 1, shot **1A**, t0: P-006.jpg — Boochie, scheming grin.
  Board 2, shot **2A**, t7500: P-007.jpg — Terico, vinyl lift.
  Panels are 1011×1400 portrait (aspectRatio 0.7221 in the project).
- `proof/board-open-proof.png` — GUI: canvas shows the real Boochie B&W
  manga panel (glasses, grin, finger raised, afro, chains, cross,
  dragon jacket) on Shot 1A, Board 1 of 2; filmstrip shows 1A + 2A;
  toasts "Generating missing posterframes" → "Done. Added 2 posterframes".
- `proof/welcome-proof.png` — welcome screen: "WONDER UNIT // v3.0.0".
- The project on disk is the **migrated v3.0.0 format** (version "3.0.0",
  `layers.fill` per board) — see Migration below.

## Migration (v2.1.0-format projects)

Opening a v2.1.0-format project (boards with `url` images, no `layers`)
in 3.0.0 migrates it to the 1.6 layers format on load
(`src/js/window/main-window.js` ~line 750):

1. A `<name>-backup` folder is created next to the project (a copy of
   the pre-migration project). **A stale backup blocks re-opening:**
   "Tried to migrate scene to new Storyboarder format but a backup
   already exists. Please move or rename the backup folder and retry."
   Delete or rename the backup and retry.
2. Each board's `url` image is **moved** to the fill-layer file
   (`board-1-<uid>.png` → `board-1-<uid>-fill.png`) and
   `board.layers.fill = {url: <fill file>}` is set. Boards draw from
   `layers.fill` after migration — a project whose images are already
   named `-fill.png` but has no `layers` entries renders a **white
   canvas** until migrated (the image files are there, the JSON doesn't
   point at them).
3. Missing thumbnails/posterframes are regenerated on open
   (`verifyScene`); a first open after migration may warn about missing
   thumbnails and write white placeholder thumbnails — the filmstrip
   thumbnails refresh once the board is drawn/saved. The posterframes
   regenerate from the real image (verified: 37.9% dark pixels).

## Known VM limitations (not Storyboarder defects)

1. **EULA gate** — see Run above (pre-accept the EULA file).
2. **AppRun takes no arguments** (its APPDIR detection uses `$1` as a
   filename) — run the `storyboarder` binary directly, never via AppRun
   with args. (AppImage note; the .deb install has no AppRun.)
3. **GTK file-chooser location bar** — its autocompletion eats Return
   keypresses (first Return accepts the completion, second navigates).
   Navigate by double-clicking folder rows, not by typing full paths.
4. **The open dialog is taller than an 800px screen** (1096×822) — the
   Cancel/Open buttons sit below the visible area; use keyboard
   (Ctrl+L + type + Enter, or select the file and press Return).
5. **Bundled ffmpeg is version-locked by the app** — the .deb's bundled
   ffmpeg is used for video export features; the system ffmpeg is not a
   substitute inside the app (see the AppImage defect above).

## What this is NOT

- No interpolation anywhere in this pipeline (owner ban). Storyboarder
  is boards + timing only; movement comes from drawn frames at
  ≥12 drawings/sec (tweening), never from frame blending.
- The proof project reuses existing konte — no new scene was authored
  for it (per repo rules, scene building uses
  `skills/dream-girl-scene-builder/SKILL.md`).
