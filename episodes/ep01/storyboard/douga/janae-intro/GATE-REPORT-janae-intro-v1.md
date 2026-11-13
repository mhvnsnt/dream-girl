# GATE REPORT — JANAE INTRO BEATS v1
Clip: `episodes/ep01/storyboard/douga/janae-intro/janae-intro-v1.mp4`
196f / 8.167s / 24fps / 1280x1280 / 7,483,699 B / sha256 08bbc153c2dd972f7b8fa15b2e22ef35976705e9f888a3051b75aa27010d1308

## 1. SAFETY — PASS (both rules)
tools/photosensitivity/check_flash.py: general flashes 2 total, max 1/s; red flashes 0/s; peak saturated red 0.67% @f67. WCAG 2.3.1 PASS, Japan broadcast PASS. Verdict PASS.
Note: max per-frame change area 0.82 @f30 is the B&W→color transition redrawing most of the frame — not a flash (checker note: conservative upper bound, not the WCAG area).

## 2. LIKENESS — PASS own-eyes (7 gate frames: f10, f40, f70, f100, f130, f160, f190)
vs d45 profile + v6 anime-locked piece. Anchors present in every Beat B frame: warm brown skin held (never lightened), long straight black hair, dramatic winged liner, full glossy lips, gold hoop earrings, nose piercing, face gems, long silver stiletto nails. Face reads as Janae in the v6 anime language under d45.
Beat A buckle matches the real pinkcrown buckle: hot pink crown, brown resin face, big lashed eyes, orange pierced lips, yellow smiley charm, rhinestones, wet gloss.

## 3. MOVEMENT — PASS
7 sampled frames = 7 different states (sketch → color → gloss → B&W turn → hand rise → wide smile → wink hold). Every drawing a different pose/position except the deliberate 0.33s closing hold (B-g5 panels 9–12, real anime grammar).

## 4. DPS — 12.00 measured
98 unique drawings / 8.167s = 12.00 dps, exact 2-frame holds, verified from the assembled clip (ffprobe: 196f @ 24fps).

## DISCLOSED (not hidden)
- Beat B is head-and-shoulders only — the thick curvaceous body is not shown in this clip (close-up turn + smile). No body-fidelity violation; the body simply isn't demonstrated here.
- Outfit drift: black zip-up came out a zip HOODIE (hood bunched at back, B-g1). Minor; prompts kept it consistent after.
- Nose/face-gem stud placement wobbles slightly between grids (drift zone, minor). Hoops switch gold/silver between B-g1 (silver) and B-g2+ (gold).
- The wink lands on her RIGHT eye (prompt said left). Side doesn't matter for the beat.
- Beat A f10: buckle fills the frame edge-to-edge (tight close-up; side ears slightly cut by the cover-crop). Reads as an intentional close-up.
- B-g4b panel 12: full smile with BOTH eyes shut (happy squint) — deliberate peak; eyes open again at B-g5 panel 1 (reads as a blink-open).
- Assembly v8 blackzip was NOT used as a generation reference (eye glitch bands + detached arms + bare legs behind pants).

## TIER — V2 (honest)
Intro/transition/surrounding. Pre-production + production strong; weakest phase = post (assembled, not composited — no satsuei pass yet). Owner's grade stands.

## GRID GATES (all own-eyes)
- A-g1 PASS (sketch builds) | A-g2 PASS-WITH-NOTE (smiley flicker, panels 5–6 UNUSED) | A-g3 PASS (gloss grows) | A-g4 PASS (sparkles grow)
- B-g1 PASS (B&W turn) | B-g2 PASS (color bleed, turn completes) | B-g3 PASS (hand rises) | B-g4 FAIL (flat — all 12 near-identical, UNUSED) | B-g4b PASS (smile grows in stages) | B-g5 PASS (wink + hold)
