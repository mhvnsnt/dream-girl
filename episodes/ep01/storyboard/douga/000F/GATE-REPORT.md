# CUT 000F — GATE REPORT (v1)

**Clip:** `cut000f-v1.mp4` — 1280x1280, 24fps, 288f, 12.00s, 3,586,442 B, sha256 `9e502bb05a69e521fecf265549456157f781b86240847de4fb9c402f5c000bed`.
**Tier:** V2 (intro). **Verdict: PASS — meets the brief, stage it (no merge).**

## 1. Safety — PASS (checked FIRST, before showing)
`cut000f-v1-safety.json` (check_flash.py): **WCAG 2.3.1 PASS, Japan broadcast PASS.** 0 general flashes, 0 red flashes, peak saturated red 0.03%. Mean luminance 0.7117, peak luminance swing 0.091. The light sweep (f200–288) moves many pixels per frame but is a smooth gradient move, not a flash (0 opposing reversals).

## 2. DPS — PASS (measured from the files)
- Final clip: **19.00 drawings/s** (228 changed frames of 287). Per-second changed counts 11–24, min 11. Floor is 12 — PASS.
- Base douga: 11.83 dps (142 of 287) — 2 transitions fall below the change threshold because a few sparkle panels are sparse (beatb-g4 panels 11–12, beatc-g4 panel 2). Disclosed, not hidden. The 144 drawings are real; the delivered clip measures 19.00 because the sticker drift + sweep add per-frame motion.

## 3. Likeness — PASS (own-eyes, zoomed, vs the approved sources)
- **Logo:** the REAL lockup, keyed clean (no box, no halo — verified on pink AND dark backgrounds). Circled bunny + heart on cheek, "DREAM GÏRL" with two dots over the I, big Japanese ドリームガール. Never generated in-video.
- **Stickers:** the REAL sticker PNGs (Tammy's hair-study portraits in blue/pink/red + the Hello Kitty flip-phone). No generated lookalikes.
- **Manga strip:** gated PASS on its own — Quezada pointing (dreads, branch mark, septum ring, full neck tattoo w/ eye symbol), Ozzie grinning (durag, piercings, Cuban chain), Montray landing the ollie (cap, dreads, beard, board under feet). B&W manga, no text.
- **No slimming:** no full bodies in this cut (title card only — logo, stickers, strip faces). Nothing slimmed, nothing watered down.

## 4. Movement — PASS (own-eyes, 9 frames read: f1, f24, f48, f96, f144, f192, f200, f240, f288)
- f1: logo + strip + sparkles, stickers off-frame (drift starts clean).
- f24–f96: stickers slide in from the edges (ease-out), each frame a different position.
- f144–f192: stickers settle to rest (blue top-left, pink top-right, phone left, red bottom-right above the strip).
- f200–f288: hold + light sweep crosses left→right (subtle, never obscures the logo).
- Sparkle layer is a different drawing every 2 frames (144 drawings on twos). No holds, no slideshow, no teleporting.

## 5. Defects disclosed (not hidden)
1. **Manga strip flush with the bottom edge:** the strip sits at y 1024–1280, its bottom edge IS the frame edge — the panels' bottom content (torsos, boards) sits right at the frame edge. Reads fine as a strip at the bottom, but it is not inset.
2. **Base douga 11.83 dps** (see §2) — 2 transitions below threshold from sparse sparkle panels. Final clip is 19.00 dps.
3. **Sticker drift ease-out:** the stickers are ~75% in by f96 and settle slowly for the last quarter — a gentle settle by design, not a defect, but the first ~1s has no stickers visible (logo + strip + sparkles only).
4. **Light sweep is subtle** (max alpha 90) — it gently washes the logo as it passes (visible as a slight lightening of the bunny mark in f240). It never obscures anything.
5. **Grid-1 landscape cells:** beata-g1's cells are 480x426 (landscape), so the cover-crop trims ~80px off the left/right at 1280 scale — a few edge sparkles clip. Centre unaffected.

## 6. What was NOT done / open
- The konte's single soft chime (f1–24) is a sound cue, not baked in — no audio in this clip (silent, as briefed).
- The poster finale (characters animating into place + logo sparkle/spin) is a separate coordinator lane, not this cut.
