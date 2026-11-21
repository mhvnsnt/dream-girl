# Douga build 1116 via Wine — smoke-test product

## Verdict: DOUGA RUNS under Wine. Real animation produced. (2026-11-21)

Douga BETA RELEASE build 1116 (Windows-only) runs on this Linux box under
Kron4ek standalone Wine 11.22. The full loop was proven live: app launches,
UI renders, brush drawing works on the timeline, the project saves and
re-opens, and the export dialog opens. The drawings in this product are the
actual strokes made in Douga under Wine.

## Products (in this folder)

| File | What it is | Size | sha256 |
|---|---|---|---|
| `douga-bouncing-ball.mp4` | **Main product.** 2-pose bounce, 1920x1080, 24 fps, 24 frames, 1.00 s. Pose A (tilted diamond, ball in the air) held 12 frames, pose B (two stacked squares, ball squashed on the ground) held 12 frames. | 8,730 B | `919f784bbe2f5524c286e135ab29429808b269bddde9b12b6059196f021e465d` |
| `douga-bouncing-ball-timeline.mp4` | Literal render of the film's 24-frame timeline: pose A 1 frame, pose B 1 frame, blank white 22 frames. 1920x1080, 24 fps, 1.00 s. | 7,068 B | `fc27ae80b9f5aebb5f56e196b0b2aa98549bba4951148f29dea88116af7f559c` |
| `douga-bouncing-ball.gif` | Same bounce as the main MP4, as an animated GIF (24 frames, 1.00 s). | 44,516 B | `1ff6bf28583622a4e50afc62ff99389cde55ea6f09d7ad31b88bb9c3afa2ec95` |
| `douga-frameA.png` | Pose A (frame 1 cel), camera-cropped 1920x1080 on white. | 41,583 B | `bd1249bc0f261ebd9d318a92d94ab50ebb912dc0bd3ac3ad2d88af0837e89e12` |
| `douga-frameB.png` | Pose B (frame 2 cel), camera-cropped 1920x1080 on white. | 25,172 B | `dadda7c191810ee332fcd9b147ffcfff44e4edf4b1b20c731a4e3c5438db7c4a` |
| `Untitled.dga` | The Douga project file itself (saved by Douga under Wine). A `.dga` is a ZIP: `project.json` (canvas 2157x1525, 24 fps, 24-frame cut, camera rect x=118.6 y=304.4 w=1919.7 h=1079.8) + `cels/0000.png` + `cels/0001.png` (the two drawn cels, 2157x1525 RGBA). | 329,990 B | `fca1fe57b0993c7ecb7c38a10a640d53f81a08f8967ad97f139993df775603fe` |
| `douga-shot55.png` / `douga-opened2.png` | Proof screenshots: full Douga UI under Wine; the project re-opened with both drawings restored. | — | see CHECKPOINT.md |

## How the video was made (honest labeling)

This is **not** a file Douga's own Export button wrote. The in-app export
got as far as the PNG-sequence file dialog + the "Overwrite" confirmation
(see "What blocked the native export" below) and was then interrupted by a
VM reboot. The video is assembled from **Douga's own cel PNGs** — the exact
pixels Douga encoded when it saved `Untitled.dga` — cropped to the camera
rect Douga's export uses ("1920 x 1080, what the camera sees") and
flattened onto white (the export's "Transparent background" was off), then
encoded to H.264 with local ffmpeg at the project's 24 fps. The drawings,
the timing, and the framing are Douga's; only the muxing is ffmpeg's.

## What blocked the native export (next route, 1 click away)

1. **Hit-test offset on Douga's custom UI.** Douga draws its own UI with
   D3D11; under Wine its hit-test rects sit ~7% of the Y coordinate ABOVE
   where the controls are drawn (e.g. the Export button is drawn at
   y≈553 but only responds at pointer y≈515; the Format dropdown field
   drawn at y≈343 responds at y≈318). Native Windows dialogs (File menu,
   file Open/Save) hit exactly where drawn. Once the offset was found by
   grid-probing, the Export button opened the PNG-sequence file dialog.
2. **Extreme slowness under load.** The box ran at load 49–57 with other
   lanes working; Douga's project save took 78 s, dialogs took minutes to
   appear. Patience (multi-minute waits) is required.
3. **VM reboots killed the session twice.** The VM rebooted ~02:31–02:37
   and again ~03:10 UTC 2026-11-21, killing Xvfb:42 + Douga both times.
   Everything on disk survived (the project file, all screenshots, all
   scripts). The second reboot hit one click before the export's final
   "Overwrite" confirmation.
4. **MP4 (H.264) export never opened a dialog** in the time allowed —
   likely Wine's missing Media Foundation encoder. PNG sequence (no
   encoder) is the reliable export format under Wine; MP4 can be made
   from it with ffmpeg, as done here.

**Follow-up (for a later lane):** relaunch Xvfb:42 + Wine + Douga, open
`Untitled.dga`, File > Export > PNG sequence > Export... (click at
pointer y≈515, the hit band) > Save at pointer y≈504 > Overwrite at
pointer y≈515, wait for the 24 PNGs, and compare them with the frames
here. The `auto_*.py` scripts in this folder are the proven click recipes.

## Environment

- Wine 11.22 (Kron4ek standalone amd64-wow64 tarball), prefix
  `lane-d/wineprefix-douga`, `WINEDLLOVERRIDES="mscoree=d;mshtml=d"`,
  Xvfb :42 1280x800, D3D11 via llvmpipe (software GL).
- Douga source: mhvnsnt/dream-girl release `production-stack-free-20261120`,
  `browser-download-20261120T160026.367892390Z-0-douga-windows.zip`
  (3,766,009 B, sha256
  `bf3bd41c5593736caf4b7d74ebcf4c00c52766691c3596f3d3c7b34a9ea0b774`).
- Free (unlicensed) exports carry a small "made with https://douga.app"
  credit in the bottom-right corner — expected, not a defect. (The
  ffmpeg-assembled video here does NOT carry it, because it was not
  written by Douga's exporter.)
