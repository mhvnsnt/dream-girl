# CUT 001R — douga order

**Status Dec 18 2026: drawn by the repo's own tools.** Every frame 2–96 now carries a new drawing of her hair
(`tools/douga/douga_redraw.py`, proven by `tools/douga/douga_gate.py`, method `docs/production/DOUGA-METHOD.md`):
96 drawing changes in 96 frames = 24/s by the frame-map count. Eyes drawn at each gaze position f1–f61
(`tools/douga/gaze_redraw.py`, v7). Body and shoulder breath drawn (`tools/douga/breath_redraw.py`, v8). Mouth: neutral to the script's soft smile
from f61 (`tools/douga/mouth_redraw.py`, v9). Every beat on the order is now drawn. The list below is the
original order, kept as the record.


Corrected Dec 14 2026. Counted from the cut's own frame map (`drawings.json` "exposures", authoritative):
the puppet in `cut001r_v2_blinkfix.blend` is six fixed drawings (body, back hair, front hair, head open /
half / closed) that only move and turn on twos; the only drawing changes are the blink (v4 redraw).
That is 7 drawing changes in 96 frames = 1.75 real drawings a second.

The DRAWING-RATE LAW target is on ones = a new drawing on every one of the 96 frames.
**89 new drawings are needed**, one per frame below. Moving or turning the existing pieces does not
count (REAL DRAWINGS + LIKENESS LAW). Each is a real drawing on the cut's spacing (tweening: a clean solid
drawing on the tween curve, never a blend, never a warp or slide of the same pixels, never AI on Tammy's
face). Likeness anchors hold on every drawing (warm brown skin, soft oval face, makeup system, cross
tattoo, nose piercing, thick build). Blink frames must pass `tools/blink/gate.py`.

What the drawings have to carry (so each one is a different drawing, not a moved piece): body and
shoulders settling with breath, hair redrawn with follow-through, the head turning toward camera with
the eyes drawn at each gaze position, the lid positions of the blink, and the settle into the end pose.

| frame | beat |
|---|---|
| 2 | tablet hold, body and head settle |
| 3 | tablet hold, body and head settle |
| 4 | tablet hold, body and head settle |
| 5 | tablet hold, body and head settle |
| 6 | tablet hold, body and head settle |
| 7 | tablet hold, body and head settle |
| 8 | tablet hold, body and head settle |
| 9 | tablet hold, body and head settle |
| 10 | tablet hold, body and head settle |
| 11 | tablet hold, body and head settle |
| 12 | tablet hold, body and head settle |
| 13 | tablet hold, body and head settle |
| 14 | tablet hold, body and head settle |
| 15 | tablet hold, body and head settle |
| 16 | tablet hold, body and head settle |
| 17 | tablet hold, body and head settle |
| 18 | tablet hold, body and head settle |
| 19 | tablet hold, body and head settle |
| 20 | tablet hold, body and head settle |
| 21 | tablet hold, body and head settle |
| 22 | tablet hold, body and head settle |
| 23 | tablet hold, body and head settle |
| 24 | tablet hold, body and head settle |
| 25 | tablet hold, body and head settle |
| 26 | tablet hold, body and head settle |
| 27 | tablet hold, body and head settle |
| 28 | tablet hold, body and head settle |
| 29 | tablet hold, body and head settle |
| 30 | tablet hold, body and head settle |
| 31 | tablet hold, body and head settle |
| 32 | tablet hold, body and head settle |
| 33 | tablet hold, body and head settle |
| 34 | tablet hold, body and head settle |
| 35 | tablet hold, body and head settle |
| 36 | tablet hold, body and head settle |
| 37 | tablet hold, body and head settle |
| 38 | tablet hold, body and head settle |
| 39 | tablet hold, body and head settle |
| 40 | tablet hold, body and head settle |
| 41 | tablet hold, body and head settle |
| 42 | tablet hold, body and head settle |
| 43 | tablet hold, body and head settle |
| 44 | tablet hold, body and head settle |
| 45 | tablet hold, body and head settle |
| 46 | tablet hold, body and head settle |
| 47 | tablet hold, body and head settle |
| 48 | tablet hold, body and head settle |
| 49 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 50 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 51 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 52 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 53 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 54 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 55 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 56 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 57 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 58 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 59 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 60 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 61 | eyes travel to camera (gaze arrives f61): needs drawn gaze positions |
| 62 | eyes on camera, settle |
| 63 | eyes on camera, settle |
| 64 | eyes on camera, settle |
| 65 | eyes on camera, settle |
| 66 | eyes on camera, settle |
| 67 | eyes on camera, settle |
| 68 | eyes on camera, settle |
| 69 | eyes on camera, settle |
| 70 | eyes on camera, settle |
| 71 | eyes on camera, settle |
| 72 | eyes on camera, settle |
| 74 | blink (blink gate on every frame) |
| 76 | blink (blink gate on every frame) |
| 78 | blink (blink gate on every frame) |
| 79 | blink (blink gate on every frame) |
| 80 | blink (blink gate on every frame) |
| 81 | blink (blink gate on every frame) |
| 82 | blink (blink gate on every frame) |
| 83 | blink (blink gate on every frame) |
| 84 | blink (blink gate on every frame) |
| 86 | blink (blink gate on every frame) |
| 88 | blink (blink gate on every frame) |
| 90 | end pose hold |
| 91 | end pose hold |
| 92 | end pose hold |
| 93 | end pose hold |
| 94 | end pose hold |
| 95 | end pose hold |
| 96 | end pose hold |
