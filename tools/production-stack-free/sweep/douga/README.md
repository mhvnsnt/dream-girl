# Douga — free-equivalents sweep, 2026-11-20

## Verdict
VERIFIED REAL, but BROWSER-GATED — download not pulled in this lane.
Queued for the browser lane (see `../../BROWSER-QUEUE.md` in the
workdir; the parent runs browser checks).

## Facts (verified via live page fetch, 2026-11-20)
- Page: https://keihoag.itch.io/douga (author: keihoag)
- Price: **free · no installer · no account**
- Tagline: "Pen-first cel animation with a real dope sheet."
- Platform: **Windows 10 / 11, 64-bit ONLY** — `douga.exe`, Direct3D 11;
  Wacom / XP-Pen / Huion / Surface Pen. No Linux build, no macOS build.
- Features: pressure-sensitive brush engine (ink, pencil, splatter,
  marker, airbrush; custom `.dbrush` files), stabilizer, perspective/
  grid/symmetry guides, drop a GLB/GLTF/OBJ to trace over, real dope
  sheet (keys, holds, loops, exposure on ones/twos, warm/cool onion
  skin), scenes > cuts > layers, managed palettes (`.dpal`), one `.dga`
  file per project.
- Export: PNG sequence, GIF, APNG, H.264 MP4 with sound, built in.
- Watermark nuance: **exports from an unlicensed copy carry a small
  "made with douga.app" line in the bottom-right corner**; a licence
  key from douga.app/buy removes it. The tool itself is free; the
  watermark-free export is paid. Log it honestly, do not present Douga
  as watermark-free.
- Status: beta, one person's program. "It draws, it times, it saves, it
  exports." Vector layers + more of the shooting stage (glow, focus,
  motion blur) are next, not shipped.
- Official site: https://douga.app

## Why not pulled
- itch.io download files sit behind itch download buttons. `curl` to
  itch.io from this VM returns a 0-byte body (attempted 2026-11-20,
  twice, with and without a browser user-agent). No direct file URL is
  exposed in the page text. This needs the live browser (or the
  `douga.app` site, same gate).
- Windows-only is a hard limit on this Linux VM in any case: even
  pulled, it could not be run or probed here — only staged for Windows.

## Stage it serves
Pen-first cel animation with a real dope sheet — the TVPaint-adjacent
slot for hand-drawn timing work. Complements Pencil2D (Linux, pulled)
and Tahoma2D (in stack).

## Honest limits
- Windows-only. Beta, single author. Watermark on free exports.
- Grease Pencil stays the rig/animation core.
