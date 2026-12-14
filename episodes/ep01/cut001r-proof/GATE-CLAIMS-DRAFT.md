# CUT 001R PROOF — DELIVERY-GATE CLAIMS (DRAFT — finalise after composite + encode)

## Self-judgment

The 001R proof is the FIRST REAL SCENE built the layered way (Studio Orange:
BG plate / character drawings / effects as separate layers, composited at
satsuei) — and it fixes the v2 cut's known defect instead of inheriting it.
The v2 open-eyes-at-f80 defect is FIXED at the root: the v2 HEAD_CLOSED art
was a partial paint-over (iris remnant above the lid line, reading half-open
at full-frame scale); the keys were never broken. New HEAD_CLOSED_TRUE art
(median cheek skin, closed lid line + lash ticks) was painted from the
approved HEAD_OPEN and verified in render: f73 HALF (closing), f80 CLOSED
(genuinely shut, no iris), f85 HALF (opening). The blink is real.
Honest tier: 24fps proof, 48 puppet exposures on twos = 12 unique drawings
per second body + transform-driven FX. It is V4 ACTING (likeness, skin tone,
blink, gaze arrival) but NOT 48 drawings/sec: 144 additional unique drawings
+ a 48fps master decision + a douga lane are still owed for 48dps, and the
proof must never be labelled V4 on dps grounds. Hair sway is baked into the
puppet planes, not a separate drawn secondary layer; drawn secondary douga
remains the named missing V4 piece. No voice exists (TEMP BED only, labelled
TEMP). No merge without owner say.

## Measurements

- Blink test renders (fixed copy .blend, EEVEE): f73 HALF / f80 CLOSED (TRUE
  art) / f85 HALF — all own-eyes verified; evidence in
  cut001r-proof/evidence/ (blinkfix_f073/f080/f085.png + orig f080 + nohead).
- Deletion test: all 3 head meshes deleted -> faceless body (render path live).
  Depsgraph probe: only HEAD_CLOSED present under the forced state (scale 1.0,
  image HEAD_CLOSED.png) — render follows the keys; the art was the defect.
- Character pass: 96f, BG hidden, film transparent, .blend compositor OFF
  (clean layers; template grades). FX pass: petals + sparkle (transform-driven,
  NOT 32 drawings — the layout's 32 is the konte plan). Stars: static light
  layer (130 dots + 14 sparkles, 1 state held 96f, NOT drawings).
- Gates owed after composite: own-eyes f61 (gaze arrival) / f80 (CLOSED) /
  f96 (end pose, skin-tone + likeness check); check_flash.py PASS on the
  encode; timing checker; delivery_gate; stage episodes/ep01/cut001r-proof/.
