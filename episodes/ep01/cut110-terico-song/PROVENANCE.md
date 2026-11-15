# PROVENANCE — CUT 110 TERICO, THE SONG

## Sources (all pulled, never fabricated)
- Konte: ~/workspace/dream-girl/episodes/ep01/storyboard-e-konte-v1.md,
  CUT 110 section (~line 990): 22s | 528f | twos; P-030 (p.10 panel 3,
  wide) + P-031 (p.11 panel 1, small); timing f1-528.
- Likeness refs (passed on every Terico generation):
  - ~/workspace/dream-girl/designs/work/showcase-20261110/src/terico-v3.webp
    (LOCKED v3 sheet)
  - ~/workspace/dream-girl/designs/work/terico-face-ref.webp (face close-up v1)
  - ~/workspace/dream-girl/cast-refs/terico-vega-fullbody-1.jpg (real photo,
    leather jacket + bow tie)
  - K2/B-grids also used the K2 file itself as label reference + the Tammy
    v4 sheet (designs/media-generation-tammy-character-sheet-v4-0-*.webp).
- Method precedents: CUT 103 (assemble.py, make_crackle.py, mis-crop
  lesson), CUT 104 (report shape), CUT 109 (assemble109.py, crop109.py,
  detect_borders.py, diff_report109.py, horde_gen.py).
- CUT 103's vinyl continuity: same black vinyl; label face differs per
  konte (diary page here vs UNFORTUNATELY HUMAN there) — disclosed.

## Generation
- 26 built-in media generations, 2026-11-15: 3 keys, 23 grids (22 + A1 v1
  re-do), 1 BG plate. Original webp files + .json sidecars retained in the
  workdir root. Horde attempt 1: HTTP 403 KudosUpfront (24.19 kudos for
  1344x768) — blocked, not used. Gemini 403 — not used.
- No interpolation, no AI inbetweeners (ToonCrafter/AnimeInbet/EISAI/RIFE
  banned), no Blender renders, no PIL composite frames, no zoompan.

## Audio
- VOX-TERICO: MISSING_CLIP (no voice reference held; nothing invented).
- SFX synthesized in original code (make_crackle110.py, make_murmur.py):
  brown-noise floor + random pops (crackle); band-passed noise voices +
  syllabic envelopes (murmur). No library pull, no real voices, no words.
- Mux: ffmpeg adelay (crackle 10042ms, murmur 16042ms) + amix + apad +
  atrim 0:22, -t 22, NO -shortest. Placement verified by per-second RMS.

## Assembly
- assemble110.py: each unique drawing rendered once to a 1920x1080 still
  (JPEG q95); ffmpeg image2 -framerate 24, -vsync cfr -r 24, -frames:v 528,
  crf 18, yuv420p. Keys: K1 center-cropped 3:2->16:9, K2/K3 resized.
  Cells: fit within 1080x1080 over a blurred copy of the same cell.

## ROUND 1 (2026-11-15, quality-loop run 109)
- Generation: 5 built-in media generations — a10-r2, a10-r3 (Terico refs:
  terico-v3.webp, terico-face-ref.webp, terico-vega-fullbody-1.jpg, a9
  grid warm-skin ref, a10 grid composition ref), b7, b7-r2, b7-r3 (refs:
  K2 + b1 grid). Used: a10-r3 (12 cells), b7-r3 c05 + c04 (2 cells).
  Originals: /var/tmp/cut110r1/gen/media-generation-*.png (backup
  /opt/cut110r1/gen/). No Horde attempt this round; no purchase, no card.
- Assembly: assemble110.py updated (MAP 264, 0 holds; B cells full-bleed
  16:9; 14px four-side cell trim). frame_map110.py added (FRAME-MAP.md
  generator). diff_report110.py updated (264/12.00/0 holds; unused list).
- Audio: SFX wavs reused unchanged (sfx/*.wav, v1 synthesis); re-muxed
  with the same adelay values (crackle 10042ms, murmur 16042ms); placement
  re-verified by per-second RMS.
- VOX-TERICO: still MISSING_CLIP. Nothing invented.
