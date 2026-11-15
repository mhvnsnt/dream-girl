# PROVENANCE — CUT 103 (TERICO, THE SHOP)
Dream Girl EP01. Source repo (read-only): ~/workspace/dream-girl/ (branch main as of 2026-11-14).
Staging: ~/workspace/_panels-fill-20261114/repo, branch cuts/panels-fill, episodes/ep01/cut103-terico-shop/.

## Likeness references (repo paths, own-eyes checked 2026-11-14)
- designs/work/showcase-20261110/src/terico-v3.webp — LOCKED v3 design sheet (design base).
- designs/work/terico-face-ref.webp — face close-up v1, DEFAULT likeness (identity ref for all generations).
- designs/media-generation-terico-body-outfit-sheet-v1-0-6fd46f75-bac9-4eba-85b8-b640a884027f.webp — body+outfit v1 APPROVED.
- cast-refs/terico-vega-real-fullbody-plaid.png — real photo, plaid (pose ref).
- designs/cutout-terico-v2.png — clean cutout reference (NOT puppet pieces; puppet UNAPPROVED).
- Storyboard: episodes/ep01/storyboard-e-konte-v1.md § CUT 103 (manga p.07 panel 2, P-020 placeholder — no drawn panel to match; konte text is the board).

## Generation
- Route: built-in generation (media.generate_image), the CUT 101 v4 route. Horde attempted first
  and BLOCKED (403 KudosUpfront; 63.28 kudos needed vs 25.0 held). No purchase, no kudos buy.
- References passed as identity refs on every call: terico-v3 sheet + terico-face-ref, with the
  label " is the user's uploaded photo and supplies the identity of the person shown. "
- Genga keys (6): K1 f001 lift-start, K2 f120 vinyl-up, K3 f121 talk-start, K4 f313 laugh-start,
  K5 f432 laugh-settle, K6 laugh-peak-single (C5 v1 single, refiled). All eye-gated PASS (K4 pass-with-note: blank vinyl label).
- Douga grids (19 usable + 2 failed): A1–A6, B1–B8, C1-r2, C2-r2, C3, C4, C6. A2/A3 are 3x3 (9 panels);
  all other portrait grids 4x3 (12 panels); A6 + C3 landscape 4x3. FAILED, kept for record, NOT in
  the cut: C1 v1 (vinyl vanished + reverse shot), C2 v1 (panel numbers stamped on every cell).
- Max 2 rounds per grid (C1, C2). C5-r2 lost to a write failure; not repeated; C6 is the independent closure.
- BG plate: bg-record-shop-plate.png — painted empty record shop for this panel's own angle (no saved location view exists on main).

## Assembly
- Crop: per-grid true boundaries (detect_borders.py / fit_layouts.py + viewed grids), 6px trim.
  v1 crop (uniform 448px pitch) was WRONG — see NOTES.md §5.
- Stills: one 1920x1080 JPEG q95 per unique drawing (211). Keys center-cropped (3:2) or scaled (16:9).
  Cells fit within 1080x1080 preserving aspect, centered over a blurred copy of the same cell.
- Encode: ffmpeg image2, fixed -framerate 24, one frame file per output frame (432 symlinks),
  libx264 crf 18 preset veryfast, AAC crackle (synthesized, 8.0s @ 5.0417s = f121–312).
  v1 (concat demuxer) and v2 (mis-cropped cells) superseded; v3 is the cut.
- Audio: sfx/vinyl-crackle.wav — synthesized (brown-noise floor + random pops + clicks, numpy).
  VOX-TERICO: MISSING_CLIP (voice ref TBD; line is [PH]).

## Method lineage
- CUT 101 v4 method (~/workspace/_cut101-v4-20261113/.../cut101-v4/): genga keys + douga grids,
  eye-gated, ffmpeg 24fps 1920x1080, DIFF-REPORT + timesheet + GATE-REPORT + SHA256SUMS.
  Owner-approved (V3 tier). This cut adapts it: center-cropped keys (not squashed), JPEG stills
  (quota wall), image2 deterministic assembly (no fractional-duration jitter), true-boundary crops.
- Owner direction 2026-11-14 ~17:56 CT (recorded in CHECKPOINT.md): the AMV v4.1 round-2 clip method
  (2D anime true-motion clips, style named in every prompt, likeness locked to the reference) is
  APPROVED for episode use alongside the v4 generated and G1/G2 drawn methods, bar = accuracy +
  likeness. This cut stays on the v4 generated-drawings method (working, mid-flight); the clip
  method is recorded as an approved option, not used here.

## Verification (all measured from dreamgirl_ep01_cut103_v3.mp4)
- ffprobe: 1920x1080, 24fps, 432 frames, 18.000s, AAC audio.
- DIFF-REPORT.md: intra-exposure ~0% 216/216, boundary changes 210/210, holds 5/5 at boarded positions.
- Own-eyes gate frames (gate/check/): f1, f60, f120, f121, f200, f312, f313, f372, f432 + contact sheets.
- SHA256SUMS: hashes of the delivered mp4 + key docs.
