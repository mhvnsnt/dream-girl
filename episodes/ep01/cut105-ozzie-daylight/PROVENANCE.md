# PROVENANCE — CUT 105 (OZZIE, DAYLIGHT)

## Sources
- Konte: episodes/ep01/storyboard-e-konte-v1.md § CUT 105 (P-023).
- Likeness refs (dream-girl repo): designs/media-generation-dion-character-sheet-v1-0-17e65836-d4e4-4041-ba7e-057d708143c1.webp (LOCKED v1 sheet, owner-approved 2026-11-10), designs/work/dion-body-ref.webp (body/outfit sheet v1), cast-refs/dion-blackhart-1.jpg (real photo, face reference of record), cast-refs/dion-blackhart-form-wigged.jpg (poster subject).
- Method precedent: CUT 101 v4 / CUT 103 v4 / CUT 104 v1 (GENERATED WAY).

## Generation routes (in order, per route-switching law)
1. Horde (stablehorde.net, horde_gen.py): submitted id=deac80f9-dd76-4cfb-a9ff-97179709cfdc, 512x512, kudos 6.0, queue 270+, timed out at 90s. One attempt, recorded, route switched.
2. Built-in generation (media.generate_image): BG plate probe LANDED first (media-generation-bg-street-plate, 2048x1152), then all 25 grids (A1–A9 + A5-r2, B1–B6, C1–C9) + fresh keys K1–K3 + fresh grid A10. Gemini 403 — DO NOT USE (standing gap).
3. The 4 ORIGINAL key requests (prior lane) ALL FAILED on disk-quota spool error (Errno 122) and, per runtime instruction, those exact requests were NOT repeated. The 3 fresh keys use new prompts + v1-sheet/photo refs + workdir-root output. K4's fresh request failed on output write (output_write_failed); per runtime instruction it is NOT repeated.

## What was generated
- 26 grids (300 panels), true-boundary cropped to drawings/douga/cells/ (crop105.py + detect_borders105.py; A10 borders vx [12,448,894,1342,1776], hy [11,445,892,1331]).
- 3 keys (K1 f001, K2 f197, K3 f289) in keys/ as PNG (converted from webp).
- BG plate (media-generation-bg-street-plate, workdir root): continuity record; cells carry their own BG.
- SFX phone blip: synthesized in-lane (make_blip.py, numpy two-tone 880/1318Hz + onset tick), sfx/phone-blip.wav, muxed at 8.0s offset.
- VOX-OZZIE: MISSING_CLIP (no voice reference held; line is [PH]).

## Assembly
- assemble105.py (v2 map) → 240 JPEG-q95 stills → ffmpeg image2 fixed -framerate 24 → dreamgirl_ep01_cut105_v1.mp4 (h264 crf 18, 480f, 20.000s) + AAC blip mux (-itsoffset 8.0, -t 20, NO -shortest).
- ffprobe: 1920x1080, 24fps, 480 frames, 20.000s. DIFF (diff_report105.py, decoded to /tmp during a quota-wall outage, frames completed in gate/diff-frames/ after the wall cleared): intra 240/240 ~0%, boundary 239/239 real changes, 0 near-zero, max lum jump 17.20% at f197 — PASS.

## Gaps logged (standing, do not block)
- docs/production/PREPRODUCTION-PIPELINE.md does not exist in the repo.
- Gemini 403 — do not use. Horde 403s on >854px / kudos upfront.
- Ozzie body sheet prints 6'1" (superseded — canon 5'6", his own word). Never cited.
