# FRAME MAP — MONTRAY SKATES THE BOWL
Scene: Montray Skates the Bowl — 12.00s, 288f @ 24fps, 1280×1280, douga (drawn cells, no interpolation).
Character: Montray Brooks. Board: wave+star graphic, same board throughout. Outfit: shirtless + black cargo pants (action), two gold chains, dreads + full beard.
Style ramp: manga V1 (B&W) → 12fps → 24fps → flipbook → anime → flipbook → anime (same ramp language as the other guys).

## BEAT A [0:00–0:03, f0–71] — MANGA V1
72f, 36 drawings, TWOS (12 dps). Wide shot, low angle, Montray at the bowl edge, pushes off.
B&W manga ink + speed lines + pink background.
- A-g1 (f0–23): crouched at the lip, board under foot, push-off begins.
- A-g2 (f24–47): push / crouch, foot plants. **Cell A-g2-02 is the shoe close-up cutaway** (manga cutaway inside the push run, not a motion frame).
- A-g3 (f48–71): wall ride up the transition.
- SAFETY NOTE: frames f26–27 (cell A-g2-13) lifted toward grey 0.65 ×0.25 in linear light (beatsAB-v2 fix) — the dark drawing between bright neighbors. Invisible own-eyes.

## BEAT B [0:03–0:06, f72–143] — RAMP TO ANIME
72f, 36 drawings, TWOS (12 dps). Follow cam low tracking, push / crouch / ollie setup.
Color bleeds B&W → pastel pink → full canon color.
- B-g1 (f72–95): push continues, rows 1–2 B&W/pink → rows 3–4 full-color sunset.
- B-g2 (f96–119): crouch deepens into the ollie setup. **Row 1 panels 1–3 near-identical — 6f anticipation hold at the lip.**
- B-g3 (f120–143): ollie takeoff — tail strike, board rises, feet leave the ground, peak (panel 11 feet briefly off the board at the peak; panel 12 fisheye-style board close-up, wave+star graphic big). **Row 1 panels 1–3 near-identical — second anticipation hold.**

## BEAT C [0:06–0:09, f144–215] — ACTION PEAK
72f, 71 drawings, ONES (23.7 dps). Ollie over the coping, airborne, dreads flying, orbit camera + fisheye on the landing.
- C-g1 (f144–155): airborne apex, orbit begins — front 3/4 → side → BACK VIEW (panels 7–8, wave+star deck from behind) → front. DISCLOSED: panel 9 board underside reads red/orange (1 frame color drift).
- C-g2 (f156–167): descent + fisheye — panel 5 circular FISHEYE shot (him centered against the sky). Touchdown (panel 8) → absorb/roll (panels 9–12).
- C-g3 (f168–179): roll out + carve up the opposite wall — lean deep, hand brushes concrete (panel 9), board on edge, panel 5 speed vortex, panel 11 wave+star deck close-up. Up-down-up = pumping the transition.
- C-g4 (f180–191): second launch, BIGGER AIR, BOARD GRAB (indy/melon — hand on the board edge, knees tucked, dreads straight up). Panel 8 vortex swirl (camera spinning). Panels 4–5 near-identical (2f at ones — negligible).
- C-g5 (f192–203): descent from the grab — release, board levels, catch (panel 3), touchdown with wheel sparks (panel 5), roll away. Row 4 fisheye triple (panels 10–12 circular fisheye). **Cell C-g5-10 EXCLUDED (UNUSED): 1-frame camera-roll inversion pop — him upside down between two upright panels.**
- C-g6 (f204–215): touchdown + roll out — wheels hit with sparks (panels 1–3), absorb, THE GRIN starts (panel 9 big grin to camera), camera pulls back (panel 10 medium, 11 wide, 12 very wide aerial of the whole bowl). **Cell C-g6-12 held 2f (f214–215) as the beat-boundary transition into Beat D.**

## BEAT D [0:09–0:12, f216–287] — BACK TO FLIPBOOK → ANIME
72f, 35 drawings, TWOS (11.7 dps). Landing, roll away, big grin to camera.
- D-g1 (f216–239): roll toward camera, turn to face it, grin builds. Row 1 B&W manga + pink → color bleeds back in row by row → full canon color by row 4. Panel 11 full frontal BIG GRIN close-up (hero grin). **Row 1 panels 1–3 near-identical — 6f flipbook hold.**
- D-g2 (f240–263): grin holds, camera tracks beside him, he glances/laughs/nods, playful nose-pop (panels 5, 11 — front of the board up, wave+star graphic). Panel 2 laugh close-up (no board in frame — tight on his face).
- D-g3 (f264–287): the ending — slows (foot-brake, dust puff, panel 2), steps off (panels 4–5), turns back with the final grin (panel 6), hero close-up grin (panel 8), hands on hips (panel 9 — **EXCLUDED, see below**), pull-back (panel 10 medium, 11 wide, 12 very wide — him small in the bowl, sunset sky). **Cell D-g3-09 EXCLUDED (UNUSED): double-board generation artifact (two skateboards, one each side). Cell D-g3-08 (hero close-up grin) held 4f (f276–279) to keep the beat at 72f.**

## EXCLUDED CELLS (UNUSED — never used, kept on file)
- beatc-g5-10.png — 1-frame camera-roll inversion pop (him upside down between upright panels).
- beatd-g3-09.png — double-board generation artifact.
- beatsAB-v1.mp4 (proof/) — WCAG FAIL (4 flashes/s), superseded by beatsAB-v2 (PASS).

## TRICK LIST
1. Push-off from the bowl lip (Beat A)
2. Wall ride up the transition (Beat A)
3. Push + crouch into the ollie setup (Beat B)
4. Ollie over the coping (Beat B → C)
5. Airborne apex, orbit camera (Beat C)
6. Board grab — indy/melon, mid-air (Beat C)
7. Carve / pump the transition (Beat C)
8. Fisheye landing (Beat C)
9. Touchdown with wheel sparks + roll out (Beat C → D)
10. Nose-pop (playful, Beat D)
11. Foot-brake stop + step off (Beat D)

## NUMBERS (measured from files, never guessed)
- Total: 288f / 12.00s / 24fps / 1280×1280
- Unique drawings: 178 (A 36 + B 36 + C 71 + D 35)
- Overall dps: 178 / 12.00 = 14.83
- Per beat: A 12.0 | B 12.0 | C 23.67 | D 11.67 (D is 11.7 because one cell was dropped for the double-board defect; the clip overall is 14.8 — disclosed, not hidden)
- Safety: check_flash.py on the full clip (see CHECKPOINT.md for the verdict)
