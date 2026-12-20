# Dream Girl quality wave 1b — bedroom wired into the diary hub (2026-12-20)

Mars: "Good start, keep working" on the wave 1 bedroom proof.
Wave 1b wires that real 3D bedroom into the diary hub
(`spawn/diary-hub/spawn-world/book.js`) so the shipped hub carries the
room/light, not just a proof scene.

## Finish line (provable) and what landed
- `bedroom_plate_wave1b_20261220.jpg` (1600x1000): the wave 1 scene
  re-rendered with the diary removed — desk left empty because the hub
  book itself sits there in-game. Same camera/light/assets/values as
  wave 1 (`spawn/quality/wave1-bedroom/`), real window shade patch.
  sha256 `49b8c7030c573ab8fd3ef45faa9a98bd9c8d303f57cc7f8ebe95a12bf012f84e`.
- `spawn-world/book.js`: the one named wiring line-change — bedroom
  texture source now `cdn/value.49b8c703….jpg` (Spawn CDN names are the
  file's sha256), old bedroom hash kept in a comment as rollback.
  `node --check` passes. No other hub code touched; supplied figures,
  pages, tabs and diary.js navigation unchanged.
- Proof (eye-checked): `proof/wave1b_hub_cover_v2.jpg`,
  `proof/wave1b_hub_contents_v2.jpg`, `proof/wave1b_hub_tammy_v2.jpg`
  (1600x900). Backdrop sampled exactly as book.js instance 0 samples it
  (`bedroom(vec2(.5)+at.xy*vec2(.05625,-.1))`, 16:9); diary foregrounds
  are cutouts of the shipped round-1 hub captures, figures/art
  unchanged, only the backdrop replaced. v1 edge strips of the old
  backdrop found by eye and fixed in v2.

## The one remaining live step (named, not faked)
Spawn serves textures from its CDN by content hash. The plate must be
uploaded to Spawn in a Savi round **before** this book.js is synced to
Spawn; until that upload, live Spawn still shows the old bedroom.
Upload brief for Savi: upload `bedroom_plate_wave1b_20261220.jpg`
exactly as-is (do not recompress — the hash must stay `49b8c703…`),
set the book bedroom texture to it, keep everything else, take clean
cover/contents/Tammy pictures, paste book.js back for the repo copy.
This run had no Spawn browser/sign-in route, so that step is owed,
not claimed done.

## Defects named
- Diary floats over the floor in proof framing: the desk is hidden
  behind the diary at hub scale, so contact reads weak.
- Clock is a flat disc, mirror flat, bookshelf empty, lamp thin
  (carried from wave 1, recorded as later dressing segments).
- Composite proof tab 1 is slightly clipped by the cutout polygon;
  in-game tabs are untouched code.
- Backdrop is a rendered plate of the real 3D room, not live 3D
  geometry in Spawn — that is the hub's existing backdrop slot.

## Score (moves only on proof of the shipped hub)
Shipped hub stays **18/100** until the Spawn upload + in-game pictures
prove it live. Repo-copy wiring + hub-layout proof support
**22/100** once live (World 1→3, Lighting 2→4; Models 1, Materials 3,
Animation 2, Physics 0, NPC 0, Interactivity 4, UI 3, Audio 2) — not
claimed until then.

## Still owed
- Savi upload round + in-game proof pictures (above), then score move.
- Wave 2: page physics. Wave 3: cast presence from supplied art.
- Dressing: books on shelf, clock face, mirror, lamp base, desk contact.

## Rebuild
`python3 wave1b_plate.py proof/wave1b_bedroom_plate_v1.jpg` then
`python3 composite_proof.py` (numpy + Pillow; wave 1 assets read from
`spawn/quality/wave1-bedroom/assets/`).
