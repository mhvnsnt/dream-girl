# Dream Girl quality wave 1 — real 3D bedroom presence (2026-12-20)

Mars picked "Start the next quality wave". Wave 1 from
`spawn/quality/SPAWN_QUALITY_UPGRADE_POINTER.md`: real 3D bedroom presence —
diary on a real desk/room, real window light/shade patch, paper PBR,
supplied figures unchanged.

## Segment landed (finish line, provable)
One eye-checked picture proof of the diary in a real 3D bedroom corner,
scene code + pulled real assets + provenance manifest in this folder,
landed by PR with validate green and verified on main by size+SHA.
The Spawn game itself is unchanged this segment; wiring this room into
Spawn is wave 1b, still owed (named below, not faked).

## Proof (eye-checked)
- `proof/wave1_bedroom_v3.jpg` (1600x1000): pink bedroom corner, window
  left with cloud exterior, warm window light casting a real shade patch
  (window-frame cross shadow) across the wood floor, desk + chair centre,
  pink diary with supplied logo on the desk, paper sheets beside it,
  bookshelf, nightstand + mirror, wall clock.
- `proof/wave1_diary_crop_v3.jpg`: desk crop — diary cover, binder body
  and paper sheets readable.
- v1/v2 defects found by eye and fixed: black window exterior (cloud
  texture alpha), diary too small to read, large room triangles dropped
  by a rasterizer size cap (white diagonal wedge), missing ceiling.

## Defects still named (honest)
- Logo on the pink cover is low-contrast at this distance; no figure art
  was used or altered (logo lockup only, unchanged).
- Desk lamp reads thin and its base is barely visible; clock face and
  mirror are flat (held donor GLBs are texture-stripped by design).
- Bookshelf is empty; bed/pillows sit mostly out of frame right.
- Room shell, window frame, cover slab and paper sheets are authored
  planes (labelled); everything else is real pulled/held geometry.
- No held desk/bed GLB existed in-repo — that missing piece was pulled
  CC0 from Poly Haven this run (see WAVE1_MANIFEST.json), not faked.

## Real material wired in by use
Pulled CC0 Poly Haven (geometry + diffuse PBR): painted_wooden_table
(desk), binder_notebook (diary body), vintage_day_bed,
painted_wooden_chair_01, ClassicNightstand_01, wooden_bookshelf_worn.
Held repo donors: desk_lamp_arm_01, throw_pillows_01, wall_clock,
ornate_mirror_01. Held textures: wood_floor_diff_1k,
painted_plaster_wall_diff_1k, diary_paper_0, cloud_day_0.
Supplied art unchanged: designs/logo/logo-lockup-v1-pink.png.

## Score (moves only on proof)
Before 18/100 (World 1, Models 1, Materials 3, Lighting 2, Animation 2,
Physics 0, NPC 0, Interactivity 4, UI 3, Audio 2).
Proof-scene now 25/100 (World 3, Models 3, Materials 4, Lighting 4,
Animation 2, Physics 0, NPC 0, Interactivity 4, UI 3, Audio 2).
Shipped Spawn game stays 18/100 until wave 1b wires this room in —
the 25 is the proven wave-1 segment, not a claim about the live game.

## Still owed
- Wave 1b: wire the 3D bedroom into the Spawn diary hub (book.js/
  diary.js) or the chosen runtime; re-proof in-game.
- Wave 2: page physics. Wave 3: cast presence from supplied art.
- Dressing: books on shelf, clock face, mirror reflection, lamp base.

## Rebuild
`python3 wave1_bedroom.py proof/wave1_bedroom_v3.jpg` (numpy + Pillow;
held textures/donors/logo read from their repo paths, pulled furniture
from `assets/` in this folder). Render is a CPU rasterizer, ~3 min.
