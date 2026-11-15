# Akafuyu v1 — notes (2026-11-15)

New character from Jay's screenshots of the Facebook profile 赤冬.
Real name **Akafuyu**. Stage name **Cherry Frost** — some call her
Cherry (Jay, 2026-11-15). Thick body + small head is the defining
proportion (Jay's words: "always thick in those skirts with her
lil head").

## What v1 is

- **MAIN** — full-body cutout, hallway night shot. Black zip top,
  "I ❤ NY" heart tee, black buckled mini skirt, huge tan furry
  boots. 618x1055, opaque 32.0%, semi 3.3%.
- **HEAD STUDY** — Sep 28 straight-on face. Freckles, butterfly
  septum, winged liner, full glossy lips, red star sticker.
  750x710, isnet-general-use, opaque 85.1%.
- **ALT HAIR PINK** — May 25 2023 plush-shelf shot. Bright pink/red
  wavy hair in buns, clown doll in her arms. 731x907, u2net,
  opaque 24.0%, semi 3.8%.
- **Sheet** — `designs/media-generation-akafuyu-character-sheet-v1.png`
  (1920x1280, show pink). Title, MAIN, HEAD STUDY, ALT HAIR, NOTES.
- **CAST.md entry** — added after the Tammy design-sheet section.

## Method (same proven rembg pilot method as the other cutouts)

Panel-crop the photo first, then rembg at full panel resolution,
`OMP_NUM_THREADS=1`, venv Python API (`from rembg import remove,
new_session`). Model picked PER FIGURE by measurement, never by habit.
Trim to alpha bbox, pad 20px. Dark (#111111) AND light pink (#FFD6E8)
check composites, viewed before landing. All pixels from the source
— restoration, not invention. No square crops anywhere: every figure
and prop is cut around its edges and lines (Jay's standing rule).

## The man — cropped out (Jay corrected me)

The hallway photo has a man leaning toward her at the top-right.
I first claimed he couldn't be cropped out without cutting her hair
— WRONG, and Jay said so ("He's not in the way of her hair at all
he can be cropped out"). The narrow panel (0,540,650,1750) excludes
him from the start; isnet-general-use cut her clean with him fully
gone. The wide panel (0,540,942,1750) was tried too — BOTH models
keep him there (he is a full person, the models keep him), so the
wide panel is unusable as a base. The REFS-README flaw note that
said he couldn't be cropped out is corrected in this landing.

## Hand + bag recovery

- Narrow-panel isnet dropped her left hand (dark on dark) and her
  black bag. The hand was recovered from the wide-panel isnet in
  the tight box (550,630,615,705) — 729 pixels, alpha forced to 255
  where donor alpha > 100. A coordinate bug in the first attempt
  (final-image coords applied to the panel-coords donor) was caught
  by counting donor pixels in both frames and fixed.
- The BAG stays a separate detail piece, not in the MAIN cutout:
  it hangs against the man's leg in the wide panel, so no clean
  composite box exists for it. Owed, recorded here, not faked.
- Known defect: her left hand is a composite (wide-panel pixels),
  not a single-model pass.

## Rejected, measured

- **u2net on the narrow full-body panel**: kept the man as a big
  semi-transparent ghost top-right (opaque 28.1%, semi 19.2%).
- **isnet on the wide full-body panel**: kept the man solid.
- **Pink face, Dec 26 2022** (`pinkface`): u2net cut the face but
  dropped the pink hair (bright pink hair vs pink/red room); isnet
  was a 68% semi ghost; the u2net+isnet composite pulled in a black
  room blob. The Dec 2022 pink look is recorded in NOTES only — the
  ALT HAIR panel uses the May 2023 plush-shelf shot instead, where
  the pink hair cuts clean against the white shelf.
- **Skirt + chain belt detail** (`skirt-full`, _17 shot): u2net cut
  it (opaque 46.3%) but the bed behind her legs survives as a ghost
  that three cleanups (rectangle zero, 1D feather, 2D feather)
  could not remove without leaving a visible seam. DROPPED from v1
  — the skirt, buckles and thighs are already in the MAIN cutout;
  the chain belt is listed in the sheet NOTES. Not faked.
- **Platform boots + leg warmers detail** (`boots`, _16 shot): left
  boot reads, right boot is a faint ghost on pink, both boots are
  cut at the bottom by the photo's own frame. DROPPED from v1 —
  listed in the sheet NOTES as alt footwear. Not faked.

## Reproducibility

`rebuild_akafuyu_v1.py` reproduces all three cutouts byte-identical
(SHA-256 verified 2026-11-15 in a scratch dir). The MAIN on disk is
the script's version: an earlier live-run file differed by 64
hand-region pixels (a mis-coordinated intermediate composite, caught
by counting donor pixels in both coordinate frames) and was replaced
by the clean script output. The sheet is built from the script's
MAIN.

Screenshots in `~/workspace/user/files/`: full body
`1000184987_0_ps0k.jpg`; face `1000184992_2_i805.png`; pink room
`1000185009_11_4gyw.png`; pink face Dec 26 `1000185011_13_8t4q.png`;
legs/skirt `1000185014_16_ummd.png`, `1000185015_17_z7k1.png`.
Full people page: `~/memory/people/akafuyu.md`.
