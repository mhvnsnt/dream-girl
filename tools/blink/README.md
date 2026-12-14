# Blink tool (any character, any cut)

Built from the CUT 001R blink fix (Dec 14 2026). In v3 Tammy's eye "closed" underneath top lashes
that never came down, so the top of her eye still showed. Marq caught it by eye. This tool makes
sure that never needs his eye or his measuring again: an agent finds the eye lines, redraws the
blink from the cut's own pixels, and a numbers check refuses any blink where the lid doesn't come
down from the top lashes and cover the whole eye.

## The four steps

1. **Spec** — put a `blink.json` next to the cut's frames (copy
   `episodes/ep01/cut001r-proof/blink.json`): frame pattern, source frame folders, the open-eye
   frame, the closed-eye frame, the frames to check, and the lid schedule (0 open .. 1 closed,
   on twos: e.g. 0.35, 0.35, 0.7, 0.7, closed …, 0.7, 0.7, 0.35, 0.35).
2. **Find the eyes** — `python3 tools/blink/measure.py path/to/blink.json`
   Finds both eyes by itself (where eye shows open and is gone closed), then per column the
   top of the upper lash band (T, where the lid starts), its bottom (U) and the lower lash line
   (L, where the closed lid lands), fits smooth curves, picks the skin-plate method, and finds
   marks to keep (piercings, tattoos). It writes them into `blink.json` and draws them on a
   zoomed sheet in the cut's `evidence/`. The agent looks at the sheet (own eyes, not the
   owner's) and fixes any line that's off before rendering. If it prints LOOK AT THE SHEET, an
   eye is crowded by hair or turned, so check that eye closely. `--eyes x0,y0,x1,y1 x0,y0,x1,y1`
   gives rough boxes when it can't find the eyes itself.
3. **Redraw** — `python3 tools/blink/render.py path/to/blink.json blink_vN`
   The open eye's own lash band travels down onto the closed-lid line, lid skin made from her own
   closed-frame skin fills in behind it, the band tapers at the corners, kept marks stay
   untouched, and each frame follows the camera move. No generated pixels.
4. **Check** — `python3 tools/blink/check.py path/to/blink.json`
   For every frame and eye: how much of the open eye still shows, and how far the top lash line
   has come down. FAILS if the eye changes but the lash line doesn't move, if any eye shows while
   the lid is down, if the lid doesn't go down then up in order, or if it never reaches the
   closed line.

## The standing gate

`python3 tools/blink/gate.py` checks every `episodes/**/blink.json`: the current frames must
PASS, and every known-bad version under `must_fail` (CUT 001R v3) must still FAIL, so the check
can never be loosened until a bad blink gets through. It runs in the M Spawn still-works list
(`.mspawn/still_works.txt`) and in CI. No blink goes to the owner without it passing.

## Proof (CUT 001R)

- v3: FAIL, 24–25% of the left eye showing while "closed", top lash line moved 0–4%.
- v4: PASS, closed frames 0% (left) and 1.4–2.1% (right) showing, lid down 79% / 86%.
- `render.py` with the approved lines reproduces the v4 frames (largest difference 34/255 on
  under 600 of 2 million pixels, from the alignment mask).
- `measure.py` on its own finds her left eye's lines within about 2–6 px of the approved lines;
  the right eye (hair on top, turned) needs the sheet check.

Needs: python3, numpy, opencv-python-headless.
