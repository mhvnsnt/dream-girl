# SHOT PLAN — MONTRAY SKATE v3 (V4 target, stretch V5)
Owner bar (21:37 CT): "Really smooth that out so it doesn't look so jumpy everywhere with the background and stuff. Get it smooth where it looks like a V4 V5, even if you can get it to V5 or V6, so it looks like an actual anime, like an actual video motion anime, like post production anime, and not like the manga V2 V3 stuff the whole way through. Get the actual transition into some real V5 because you've struggled to hit V5."

## MEASURED FACTS (all from files, 21:34–21:38 CT)
- v2 mean frame diff 54.08 (median 60.2, max 105.33); v1 mean 38.54 (median 51.30, max 110.14). v1's max jump is as big as v2's — the difference is CALM: v1 has 38.3% of boundaries <10 diff (holds), v2 only 11.3%. The fix is restoring calm, not eliminating jumps.
- Key→key diffs (v1 spine, 179 keys): mean 61.0, median 58.9, smallest 20.6 — NO near-identical consecutive keys. The keys are all different shots/poses.
- Inbetween classification (ratio = (d1+d2)/d_direct, TRUE if <1.6): TRUE=68, FLIP=268 of 336. Beat A 10/84, Beat B 29/84, Beat C 4/72, Beat D 25/96. The 268 FLIP cells are detours (different shot) — EXCLUDED from v3, recorded UNUSED.
- Background classes (border color): Beat A 35 WHITE + 1 GREY (LOCKED white B&W). Beat B `WWWWWCWWSWCCWWWWCSSSSSSSWWWCSSCSSCWS` — flip-flops, NOT a monotonic ramp. Beat C `WWWWWWWWWCWWWWWCSCWCWWCWCWCWWWWWCWCCCCCCSCWSSWCWCCWCCCCCCSGSCSCCCCCSGGS` — mostly white/B&W until the last ~15 panels go color. Beat D 21 WARM + 10 PINK + 4 WHITE (mostly full-color anime). The whole 12s IS a B&W→color ramp in the large, but flippy in the small. The owner's "jumpy background" is measured and confirmed.
- Cells contain panel borders + slivers of adjacent panels (crops straddle panel boundaries) — in BOTH v1 and v2. Not a v2-only defect.

## BACKGROUND LOCKING (what is actually possible — no regeneration, no alpha)
The backgrounds are baked into each drawing; there is no character/background separation, so no compositing can replace them. Locking comes from SELECTION + HOLDS + GRADE:
1. Beat A: background already locked (white B&W). Use all 36 keys.
2. Beat B/C: the background flips white↔color on most panel transitions. Do NOT hide the flips — PUNCTUATE them: every background-class change gets a 2–4f hold before it, so it reads as a deliberate CUT, not a glitch (research §1.8: fix the pop as a decision).
3. Satsuei grade unifies the palette (warm tint pulls B&W panels toward the sunset palette, reducing white↔warm contrast).
4. Holds reduce flip frequency: twos + ≥12f holds = background changes ≤12×/s, with rests.

## TIMING CHART (288f @ 24fps, 12.00s — the v1 spine, restructured)
- BEAT A [f0–71] MANGA V1, B&W, white bg locked. 36 keys. Fast start (ones on the push-off, keys 1–12 = 12f), decelerate into the wall-ride arrival (keys 13–30 twos = 36f), eased arrival (keys 31–36 holds 2,2,3,3,4,12 = 26f... retime to fit 72f: keys 1–12 ones 12f + keys 13–24 twos 24f + keys 25–30 twos 12f + keys 31–36 eased 2,2,3,3,4,10 = 24f → 12+24+12+24 = 72f). Final key (beata-g3-12, wall-ride arrival) held 10f (≥12f target met by the 4f+10f settle+hold... see script).
- BEAT B [f72–143] THE TRANSITION. 36 keys + TRUE inbetweens at the biggest jumps (B has 29 TRUE). Anticipation holds: B-g2 row 1 (6f) + B-g3 row 1 (6f) — the crouch/ollie-setup wind-up. Color bleed lands as a deliberate cut (hold before the first warm panel). Twos base, ones only at the ollie takeoff peak.
- BEAT C [f144–215] ACTION PEAK — must land as real anime. 71 keys (beatc-g5-10 excluded). Anticipation 2–3f before the ollie, ones ONLY at the grab peak (~12f), twos elsewhere, settle 4–6f after the landing, hold ≥12f on the touchdown/grin. Only 4 TRUE inbetweens in C — Beat C is mostly keys, restructured with holds. Background: mostly white until the last 15 panels go color — the color landing IS the peak; hold the first full-color panel (the grab) so the landing reads.
- BEAT D [f216–287] PAYOFF, full color. 36 keys (beatd-g3-09 = parent redraw) + TRUE inbetweens (D has 25 TRUE) to smooth the roll. Hero grin (beatd-g3-08) held ≥12f. Final very-wide close held to the end. Background mostly warm/pink — the stable anime look.

## EASING (in assembly, per run)
Hold lengths increase toward the end of a run (decelerate into the stop): early drawings 1f, mid 2f, late 2–3f, final 4f + ≥12f hold. Never linear (all-twos) on a run that ends in a stop. The 1,2,3,3,2,1 easy-ease shape adapted to hold lengths.

## SATSUEI (Natron, proven studio stack — REQUIRED for V4)
Graph (adapted from the 000B v1/v2 graphs, same wrappers/quirks): Read v3 frames → unified Grade (warm tint, saturation, lift) → Glow (CImgBlur + MergeScreen, mix 0.25) → FX speed-lines accent at Beat C peak only (SL stills, ChromaKeyer, mix peak 0.75, fade 6f) → SeGrain 0.06 → Write PNG 1280×1280. Render one frame per NatronRenderer invocation (the range-format quirk). ~288 invocations, ~8.5s/frame ≈ 40 min.
Note: the 000B graphs composite panels over a plate; Montray frames are full-frame, so the graph is a grade+light+FX pass over the frames (real compositing — multiple layers merged), not a background replacement.

## TIER HONESTY (stated up front)
- Target: V4. v3 can reach V4 (polished, composited, smooth, real holds, eased motion, locked framing per beat, satsuei post).
- V5 needs continuous-motion drawings with a stable background (a real shot, not manga panels) — which do not exist in this material and cannot be regenerated per the brief. If v3 lands at V4, the report will say V4 and name exactly what V5 needs (new continuous-shot drawings for Beats C/D, or a puppet/Blender pass).
- v1 stays approved until the owner approves v3.
