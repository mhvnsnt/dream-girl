# CUT 105 — OZZIE, DAYLIGHT (Dream Girl EP01)

20s | 480f | 24fps | 1920×1080 | twos throughout.
Manga p.08 panel 2 (P-023).

Ozzie leans against a wall on a bright daytime street, one foot up,
scrolling his phone — then looks up, grins, and the grin arrives before
he does. Behind him, a #BEAUWAY poster (rainbow wig + cowboy hat) pinned
to the wall: an object, not a transformation.

## Deliverable
- `dreamgirl_ep01_cut105_v1.mp4` — 480f / 20.000s / 1920×1080 / 24fps /
  h264 + aac (phone blip f193–216). ffprobe-verified.
- 240 unique drawings, 12.00 unique/sec, 0 holds.
- DIFF (measured from the mp4): intra 240/240 ~0%, boundary 239/239 real
  drawing changes, 0 near-zero boundaries, max luminance jump 17.20% at
  f197 (K2 key arrival) — FLASH PASS (<20%).

## Method
GENERATED WAY (CUT 101 v4 / CUT 103 v4 / CUT 104 v1): separately generated
2D drawings, likeness-only reference (Ozzie v1 sheet + body/outfit sheet +
real photo dion-blackhart-1.jpg), eye-gated, no interpolation, no AI
inbetweeners, no Blender renders, no PIL composites. True-boundary re-crop
per grid (never assume uniform pitch — B3/C4/C9 are 4×2 = 8 panels).
JPEG-q95 stills, image2 fixed -framerate 24 encode, NO -shortest.
Keys K1–K3 are fresh single-panel generations (1920×1280, center-cropped
to 16:9); A10 is a fresh 12-panel scroll grid that closes Beat A.

## Known gaps (disclosed, not hidden)
- VOX-OZZIE: MISSING_CLIP — no held voice reference; line is [PH].
- SFX phone blip: synthesized stand-in (make_blip.py).
- K4 (laugh-end key): fresh request failed on output write; per runtime
  instruction it is NOT repeated. B4 c12 (wide lean laugh) is the cut end.
- Drift: poster drift (one combined wig+hat vs split posters vs
  rainbow-hair-face posters — always an object on the wall, never a
  transformation); tiny illegible marks on some posters (never readable
  words); skin reads grey in the grids (B&W-manga treatment, intro
  language) vs K2's warmer brown (sun-warmed Beat B); framing jumps
  between grids (drift-right + push-in reframing, CUT 103 v4 device).
- Rejected cells retained and listed in FRAME-MAP.md + DIFF-REPORT.md
  (A5 v1 smoke, A6 screen content, B3 sitting break, C2 black-liquid drip).
