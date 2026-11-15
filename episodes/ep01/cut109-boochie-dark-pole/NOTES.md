# NOTES — CUT 109 (BOOCHIE, THE DARK POLE)

## What this cut is
First DARK-POLE cut of EP01. Boochie's day pitch from CUT 104, now at night: same scheme, but the lighting is the pole — Tokyo Ghoul / Psycho-Pass-style 2D darkness, colours swallowed by shadow, hard dramatic light on his glasses and grin. Street black except a single lit window. His shadow stretches long and wrong (too many fingers — deliberate Junji Ito drawing choice, flagged in the konte, §9 F-05 / A-07). Camera: MS, low angle, slow push-in; BG darkens 10% across the cut as a satsuei GRADE move, never a re-light of the character.

## How it was made (GENERATED WAY)
4 keys + 20 grids + 1 BG plate, each its own built-in generation, conditioned on Boochie's official spec/sheet as likeness-only reference, eye-gated at full size. Horde tried once and blocked (queue 394→282, 180s timeout); Gemini 403. No interpolation, no AI inbetweeners, no Blender, no pans/zooms — the push-in reads through key↔cell reframing.

## The numbers
- 249 drawings generated (4 keys + 244 grid cells + 1 plate)
- 216 slotted, 12.00 drawings/sec measured, 0 holds, 0 ones
- Diff: intra 216/216 ~0%, boundary 215/215 real changes (min 4.805%), flash 16.44% PASS

## Things a future lane should know
1. **C1's gutters are ~35px wide** — the 30px pair-merge gap in crop109.py missed them and produced a 5×3 crop. Fixed with pre-merged centers ([54, 633, 1265, 1860]). If you re-crop, use the BORDERS table in crop109.py as-is.
2. **A8 has soft pink gutters** (no black borders). Its lines were measured from its own pixels at a lowered edge threshold + overlay-proved. Don't re-detect with the default threshold.
3. **Mixed layouts are the norm**: A5/A7/A11 are 4×3, A10/B2 are 4×4, C1 is 3×3. Detect every grid's true boundaries; never assume uniform pitch.
4. **/tmp tmpfs is 512M** and filled at still 206/216. Assemble in the workspace workdir, not /tmp. Stills are q95 there.
5. **The A9 pause cells** (near-identical closed-eye smiles) still diff ≥4.8% at the boundary — they read as real drawings, not holds. CUT 104's B9/B11 precedent holds.
6. **The f205 luminance jump (16.44%)** is the A9→A10 transition — A10's pink-bright treatment. Under the 20% bar, but if the owner flags a flash, A10 is the grid to re-grade.
7. **Lit-window side drifts by grid** (K1 right, K2 left, K3/K4 none). It reads as the push-in reframing the street, but a strict continuity pass would re-key K3/K4 with the window.
8. **VOX-BOOCHIE is MISSING_CLIP** — no voice reference exists. When one lands, the line ("night's when the story sells itself. you just gotta be standing there when it does.") goes in f1–288.
9. **B2 c06–c15 (claw hand)** is the one the owner may actually want: the generator merged the shadow-hand onto his real hand as a clawed many-fingered hand reaching at camera. Not slotted (not the konte image), retained for him to see.
10. **Konte §7 says 176 drawings** (9.78/sec). The brief's 216 was followed instead (house floor is 12/sec). If a future konte revision re-asserts 176, the cut still works — drop the A9 pause subset + A13 spares first.
