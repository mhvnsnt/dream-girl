# Dream Girl bedroom dressing pass (2026-12-20)

Mars: keep working. Named defects from waves 1/1b/3, 0/5 -> 5/5 addressed
in the plate/proof (shipped hub still awaits the owed Savi round).

## What changed (eye-checked proof/dressing_bedroom_v4_20261220.jpg)
1. Bookshelf filled: 60 authored book boxes (labelled authored; decimated
   real binder geometry read as shredded ribbons in v1 and was rejected)
   dressed with held diary-paper texture tinted per pastel spine, 5 rows
   seated on the real shelf boards + stacked pair on top.
2. Clock face: authored face texture (ticks + hands at 4:10) on the held
   wall_clock donor body — no longer a flat disc.
3. Mirror: reflection plate inside the held ornate_mirror_01 frame, held
   cloud texture under a pale wash with diagonal window highlight,
   low roughness — reads as glass, not flat pink.
4. Lamp: held desk_lamp_arm_01 scaled taller (0.92 m) and 1.85x thicker
   in plan, deeper pink, authored weighted base slab on the desk.
5. Diary/desk contact: diary seated flush (0.001 m), soft contact-shadow
   decal under the diary position (kept in the plate, so the hub book
   grounds on the desk in-game), loose paper sheets beside it.

## Plate + wiring
- `bedroom_plate_dressing_v2_20261220.jpg` (1600x1000, diary removed, desk
  contact shadow + papers kept): sha256 `2f0b580544566a0cec05e91288222c1e60f1fee690b14b498a5ad88147d58df9`.
  This is the NEWEST plate; it supersedes the wave1b plate
  (49b8c703...). Never overwrite shown versions — new dated file.
- `spawn-world/book.js`: one named wiring line-change — bedroom texture
  hash now `2f0b580544566a0cec05e91288222c1e60f1fee690b14b498a5ad88147d58df9`, rollback comment keeps the wave1b hash, then the
  original. `node --check` passes.
- Savi brief updated: `SAVI_BRIEF.md` in this folder — upload THIS plate
  exactly as-is. The wave1b brief is superseded for the plate file.

## Defects still named
- Book spines are pastel-uniform, no titles/author names; authored boxes,
  not a held book-row model (none held; binder geometry rejected above).
- Mirror reflection is a dressed plate, not a true planar reflection.
- Clock hands small at hub distance; lamp still stylized thin in the arm.
- Contact shadow is a decal, not cast AO; diary logo still low-contrast;
  bed/pillows mostly out of frame right (carried, not this segment).

## Score (honest)
Shipped hub stays **18/100**. Dressed plate + waves 1b/2/3 support
**27/100** once the Savi sync + in-game proof land — dressing is inside
that supported number (World/Materials presence), no extra points
claimed on a plate alone.

## Still owed
- Savi round (1, 0/1): upload bedroom_plate_dressing_v2_20261220.jpg
  exactly as-is (hash above, do not recompress), sync book.js+diary.js
  (waves 1b/2/3 + dressing hash), in-game cover/contents/Tammy/Valerie
  pictures + flip/parallax video, Valerie lavender-rectangle texture
  fix, paste files back. No Spawn route this run; named owed.
- Next segment after Savi: in-game proof + score move; then bed framing /
  logo contrast if Mars wants them.

## Rebuild
`python3 dressing.py proof/dressing_bedroom_v4_20261220.jpg` and
`DRESSING_PLATE=1 python3 dressing.py bedroom_plate_dressing_v2_20261220.jpg`
(numpy + Pillow; wave 1 assets in spawn/quality/wave1-bedroom/assets/).
