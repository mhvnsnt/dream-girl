# CUT 101 v4 character WIP — NOT show quality, NOT a finished cut

## Checkpoint 2 (2026-11-11 ~18:35 CT) — `q_char_v4b.blend`
Built from `q_char_hair.blend` by `scripts/pass_v4b.py` (+ `scripts/dreads2.py`).
Changes vs checkpoint 1 (`q_char_hair.blend`):
- Skin re-paletted from flat peach to the sheet's pale ink-paper tone, with diagonal hatching in the toon shadow band.
- Dreads rebuilt: 150 thinner locks (was 84 chunky), centre part, front locks pushed out to frame the face, longer to the chest, rounded bead cuffs instead of square blocks; hair no longer casts shadow over the face.
- Before/after: `look/cmp_face_l_vs_n_vs_sheet.jpg` (old | new | official head study), `look/cmp_full_l_vs_n.jpg` (old front | new front | new back).

## Honest read (looked at t_face_n / t_full_n / t_back_n)
Still FAILS the quality gate:
- FACE: the skin texture is still the official head-study drawing projected onto the MPFB head. That drawing has dreads drawn across both eyes, so dark lock strokes and a ring are baked onto the forehead/eyes. This is the root of the "face artifacts". An OpenCV inpaint to remove them was tried and rejected (smeared, destroyed the eyes; `scripts/clean_face_REJECTED.py`). Fix needed: hand-redraw clean face line art (eyes, brows, nose, septum, mouth, cheek crack, neck ink) in UV space as new linework, not a projection of the sheet.
- BODY: still the MPFB mannequin base with toon ramp — reads as a smooth generic figure at full body. Arms/hands lack the sheet's tattoos and ink line weight.
- OUTFIT: strap pants are plain bands; no buckles, chains, hanging straps, or knee sigils. Boots are blocks without straps/buckles/lug soles. Shirt is an MPFB tee with the graphic projected (reads as a card at distance).
- HAIR: better shape, but locks are still uniform smooth tubes; need taper, twist texture, and lighter grey/teal tips like the sheet.
- No Stand drawings, no animation, no show-cut video exist for v4 yet.

Textures in the blend point at absolute `/workspace/cut101v4/tex/` paths (copies are in `tex/` here).
