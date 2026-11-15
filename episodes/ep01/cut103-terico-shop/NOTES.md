# NOTES — CUT 103 (TERICO, THE SHOP)
Dream Girl EP01, P-020 (manga p.07 panel 2). 18.00s, 432f, 24fps, 1920x1080.
Method: CUT 101 v4 generated-drawings method (genga keys + douga grids, eye-gated,
no interpolation, no AI inbetweeners, no zoompan, no puppet rigs, no Blender).

## What it is
- Beat A (f1–120): vinyl lift, counter → waist → stomach → chest → overshoot → settle.
- Beat B (f121–312): talk. Line [PH]: "this one? this one refines you. put it on, you'll hear it."
  VOX-TERICO warm-deliberate — MISSING_CLIP (voice ref TBD). SFX: synthesized vinyl crackle f121–312.
- Beat C (f313–432): laugh, head back, shoulders shake on twos, settling into a warm smile.
- Motto is NOT spoken (intro caption only). NO DRAG. DEFAULT likeness (face close-up v1).

## Numbers (measured from the delivered mp4, v3 — see DIFF-REPORT.md)
- 211 unique drawings used, 216 exposures on twos = 12.0 exposures/sec, 11.72 unique/sec.
- 5 holds, all disclosed: K2 4f (beat-end settle); b7 c12, b6 c12, b6 c11, b8 c12 (phrase boundaries).
- Unique generated: 226 (214 + A6 12). Spares: A6 7, C6 3, A5 c11–c12 (overhead, unused).

## Decisions + deviations (all disclosed)
1. DRIFT: the board's "slow drift left (BG parallax)" is NOT a translation. Grid cells are flat
   complete drawings (no BG/FG separation); a flat translation would be a pan, not parallax,
   and under the NO-STILLS-WITH-PANS-AND-ZOOMS law risks reading as V1 pan-language. Camera
   movement reads through key↔cell reframing (the v4 device, owner-approved).
2. KEYS: 3:2 keys are CENTER-CROPPED to 16:9 (proportions preserved). v4 squashed them; this is a fix.
3. STILLS: JPEG q95, not v4's PNG — the disk quota wall (Errno 122) blocked 1920x1080 PNG writes
   (~1.6MB each, stuck at 6/211); JPEG q95 (~420KB) fits the flickering headroom. Visually lossless
   at the crf 18 encode.
4. ASSEMBLY v1→v2: v1 used the concat demuxer with fractional durations (0.083333s); ffmpeg's cfr
   rounding jittered 37/211 exposures off twos (16x 1f, 21x 3f) — measured, not guessed. v2/v3 use
   image2 at fixed -framerate 24 (one frame file per output frame): exact twos, verified by DIFF.
5. MIS-CROP (v2→v3): the v1 crop assumed every 1344x1792 grid is 3 cols x 4 rows (448px pitch).
   Truth: A2 + A3 are 3x3 (9 panels); all other portrait grids are 4x3 (12 panels, ~312x560px,
   B6's rows uneven). v2's cells showed panel seams (own-eyes gate f60/f200/f312). v3 re-crops
   every grid with its true detected boundaries (6px trim) and renders cells at native aspect
   (fit within 1080x1080 over a blurred pillarbox — no squash, no square crop of a panel).
6. A6: the true A2/A3 counts left Beat A 6 slots short; a new lift grid (A6, landscape 4x3,
   PASS 12/12) supplies 5 cells, K2's 4f hold the 6th. A6's framing is wider (wall lamp,
   customer browsing shelves) — its 5 cells are spread by vinyl height.
   A2 ROW FIX (v3→v4): v3 f60 showed a strip of row-2 content at the bottom of a2 c03 —
   A2's row boundaries were even-divided, but the detected boundaries [3, 546, 1224, 1791]
   are correct (row 1 shorter, row 2 taller). Detection beats even division; all other
   grids' interior boundaries were detection-sourced (audited).
7. CUSTOMER: background character, back to camera, never cast — hair/hoodie drift between keys
   and grids (short black hair + grey hoodie is the standard; K4/C1-r2 show curly hair + olive
   jacket). "The town." Disclosed, not fixed — he never turns.
8. VINYL LABEL: clean "UNFORTUNATELY HUMAN" in A/B grids and A6 chest panels; BLANK white in
   C grids + K4 (matches the laugh key). Reads as the same record.
9. LUMINANCE: max frame-to-frame mean-luminance jump 22.48% at the Beat B→C boundary — a
   sustained step into the brighter laugh lighting (levels stay up), NOT a flash spike-and-return.
   No photosensitive flash. Disclosed.
10. VOX-TERICO stays MISSING_CLIP (line is [PH], voice ref TBD). Crackle is a synthesized stand-in.

## Route log (short)
- Horde BLOCKED (2026-11-14): 403 KudosUpfront, 63.28 kudos needed, account holds 25.0.
  Switched per route-switching law to built-in generation (the CUT 101 v4 route). No purchase.
- C5-r2 generation lost to a local output write failure (quota flicker); that exact request was
  NOT repeated; Beat C closed with the independent C6 grid (PASS 12/12).
- Disk quota wall (Errno 122) flickers throughout: retries until verified; never trust an error
  alone (C6 reported output_write_failed but the file landed intact).

## Files (workdir)
- PREPRO.md, GATE-REPORT.md, FRAME-MAP.md, DIFF-REPORT.md, timesheet.csv, CHECKPOINT.md
- keys/K1..K6, grids/grid-*.png, drawings/douga/cells/<grid>/cNN.png (true boxes, v2 crop)
- stills/s000..s210.jpg, frames/f0001..f0432.jpg (symlinks), frame_stills.txt, concat.txt
- sfx/vinyl-crackle.wav, dreamgirl_ep01_cut103_v3.mp4 (v1 + v2 superseded, kept in workdir only)
- crop_grids.py (v1, superseded), crop_grids_v2.py, detect_borders.py, fit_layouts.py,
  assemble.py, diff_report.py, make_crackle.py, make_contact_sheets.py
- gate/check/f*.jpg (own-eyes frames), gate/contact-beat-*.png, gate/diff-frames/ (432 decoded)
