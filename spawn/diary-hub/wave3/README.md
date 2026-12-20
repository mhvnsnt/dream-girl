# Dream Girl quality wave 3 — cast presence (2026-12-20)

Mars: "keep working." Ranked wave 3: locked Valerie silhouette treatment,
spread depth/parallax layers from supplied art, clean alphas, no redraw.

## Finish line (provable) and what landed
- `spawn-world/diary.js`: smoothed pointer parallax px/py (-1..1, ease
  dt*5) fed to the book every step. Navigation/flip/crackle unchanged.
- `spawn-world/book.js`: schema gains px/py. Three depth layers now move
  at different rates — bedroom far layer uv offset px*.006/py*.004, page
  static, supplied figure near layer uv offset px*.02/py*.012 (on top of
  the existing sway) with a soft alpha shadow of the figure darkening the
  page beneath it (.35, offset +.012/-.014 uv). Locked Valerie pages
  (faces 18/19) get a slow lavender light sweep only; silhouette, lock
  and no-likeness-art hold unchanged. Supplied figures themselves are
  not redrawn, slimmed, lightened or altered in any way.
- Clean-alpha audit of all 7 supplied cast cutouts in
  `WAVE3_MANIFEST.json` (sizes, sha256, alpha fractions/bboxes): every
  cutout is RGBA with a real transparent surround; semi-alpha is the
  near-opaque anti-aliased edge band. No alpha repair was needed, so no
  figure file was re-cut or duplicated.
- Proof (eye-checked): `proof/wave3_cast_presence_v3.mp4` (3 s, 24 fps,
  px sweeps -1..1) + stills at px=-1/0/+1 and
  `proof/wave3_valerie_locked_sweep_v3.jpg`. `cast_presence_proof.py`
  simulates the exact shader offsets; figure is the supplied
  cutout-tammy-v4b.png exactly as-is over a cleaned left-page plate
  (proof only — in-game the art is already its own layer over the page).
  `node --check` passes on book.js + diary.js.

## Defects named
- Proof clean-plate circle edge is hard on the right and covers the
  page star; that plate exists only in the proof, not in-game.
- Figure shadow is an alpha silhouette, not a cast shadow; parallax is
  pointer-driven only (no device tilt route in the hub yet).
- Valerie sweep is subtle in a still (it reads in motion), and the
  pre-existing protruding lavender rectangle under her lock is in the
  Spawn page texture — fixing it needs the Savi round / page re-upload,
  per design.md round 2. Not faked here.
- Parallax/shadow/sweep are proven by simulation, not yet live in
  Spawn: book.js + diary.js sync in the same owed Savi round as the
  wave 1b bedroom plate, then in-game proof.

## Score (moves only on in-game proof)
Shipped hub stays **18/100**. Waves 1b+2 support **26/100** once live;
wave 3 presence (Models 1→2, Animation 2→3 already counted in wave 2)
supports **27/100** once the Savi sync + in-game proof land — not
claimed until then.

## Still owed
- Savi round (1): upload wave 1b bedroom plate exactly as-is, sync
  book.js + diary.js (waves 1b/2/3), in-game cover/contents/Tammy/
  Valerie pictures + flip/parallax video, paste files back. No Spawn
  route this run; named owed, not claimed.
- Dressing: books on shelf, clock face, mirror, lamp base, desk contact.
- Valerie page texture: lavender rectangle fix in that same round.

## Rebuild
`python3 cast_presence_proof.py` (numpy + Pillow + ffmpeg; reads wave 1b
plate/capture and the supplied Tammy cutout — local run used sibling
scratch folders; in-repo layout is spawn/diary-hub/wave1b/ + designs/).
