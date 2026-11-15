# TOOLS — Free Background Tool Survey + CC0 Asset Pull-In for Tammy's Room

Dream Girl, Blender 5.2.4 LTS. Survey date: 2026-11-14. Workdir:
`~/workspace/_room-detail-upgrade-20261114/work/tools-survey/`
Assets pulled: `assets/` (see `assets/SOURCES.md` + `assets/MANIFEST.json`).
Fetch script: `fetch_assets.py`. **No repo file was edited; nothing was
installed into the repo's Blender.** Everything below is free-first: no
purchase list, no card, no account created, no sign-in.

How to read this: each group has source URL + licence + what it does +
wire-in steps for THIS repo's pipeline (`tools/bg/sets.py::tammy_room(tod)`,
procedural geometry + `toon()` cel materials + `lit_plane()` poster textures,
plates via `tools/bg/render_plates.py`) + whether it was actually pulled in.

## §0. What the room / repo ALREADY has — do NOT re-pull

Read first, before any of the groups below.

- **Library** (`production/backgrounds/library/`, manifest
  `LIBRARY_MANIFEST.json`): 4 Poly Haven CC0 HDRIs (1k), **8 textures incl.
  `wood_floor` (plank floors) and `painted_plaster_wall` (interior walls)** —
  the two surfaces the room most needs are already held. Also 8 owner LUTs +
  9 baked `DG_<tod>.cube` grades. Fetch/verify: `tools/bg/fetch_library.py`
  (Poly Haven API, md5-checked).
- **Donors** (`production/backgrounds/donors/`, manifest
  `donors_manifest.json`): 19 Poly Haven CC0 GLBs, geometry-stripped by
  `tools/bg/_strip_donor.py`, re-applied with toon materials by `donor()` in
  `anime_lib.py`. Already in Tammy's room: `throw_pillows_01` (bed) and
  `desk_lamp_arm_01` (desk). Also held: `wall_clock`, `ornate_mirror_01`,
  `steel_frame_shelves_01`, `metal_stool_01`, `cardboard_box_01`,
  `wooden_crate_01`, `boombox`, `CashRegister_01`, etc. Deliberately dropped
  by the repo for size: `potted_plant_01`, `shrub_01`, `tree_small_02`,
  `fire_hydrant` (>1 MB stripped) — procedural stand-ins used instead.
- **Pull-in catalog (character/animation — NOT duplicated here):**
  `~/workspace/_anime-rig-pullin-20261114/PULLIN-CATALOG.md` — COA Tools 2,
  Rhubarb, MochiToon/Painterly/Senga Sketch, VRM/Cats/MPFB2/CharMorph,
  Wiggle 2, EaseIt, Line Art proof P5b, etc. Background-only in this file.
- **Room as it stands** (`tools/bg/sets.py::tammy_room`, lines 149–319):
  5.2 × 4.2 × 2.7 m; pink walls, white skirting, round lilac rug, poster wall
  (`lit_plane`), window + box curtains, bed + donor pillows, plush shelf
  (12 sphere plush), desk + tablet/flip-phone/diary/pens + donor desk lamp,
  chair, 4 wig stands, galaxy projector + ceiling stars, string lights +
  garland (34 spheres), 2 plush mobiles, BOOK foreground garland/ribbon/
  near-shelf. **All surfaces are FLAT `toon()` colours** — floor, walls,
  rug, curtains carry no image texture even though `plank_floor()` and
  `toon(..., img=...)` already exist in the file. That flatness is the
  single biggest upgrade lever (see §6, wire-in #1).
- **Already wired in-repo, verified by reading the code:** `anime_lib.toon()`
  (cel Shader-to-RGB ramp + paint noise + optional `img`), `glow()`,
  `light_shaft()` (additive fading prism — see §5), `room_air()` (haze
  volume), `donor()` (GLB import + tint + height-scale), `catenary()` (used
  for string lights/garlands), `plank_floor()` (unused by `tammy_room`).
  Post: `tools/bg/post.py` — `grade`, `bloom`, `grain`, `manga_bw`
  (screentone), `dark_pole`, `kuwahara`/`painterly` (scipy box-Kuwahara for
  BOOK RGBA layers); in-render Kuwahara via `tools/bg/_blender_build.py`
  `paint_compositor()` (`CompositorNodeKuwahara`) — verified in the file.

---

## §1. CC0 texture sources for room surfaces

### 1a. AmbientCG — https://ambientcg.com — CC0 1.0 — PULLED IN ✓

- **Licence:** all assets CC0 1.0, no attribution, commercial OK, no account.
  Licence page: https://ambientcg.com/license/
- **What it does:** ~2,000+ PBR materials (photo-scanned), HDRIs, decals,
  small model set. Public API v3, no key:
  `https://ambientcg.com/api/v3/assets?type=material&q=<keywords>&include=downloads`
  (docs: https://docs.ambientcg.com/api/v3/). Downloads are per-resolution
  zips, e.g. `https://ambientcg.com/get?file=<ID>_1K-JPG.zip` — each zip holds
  Color / Roughness / NormalGL / NormalDX / Displacement (+ AO on some) + a `.blend`.
  (Note: the v2 API `full_json` ignores search params; use v3 with `q=`.)
- **Pulled (1K-JPG, Color map extracted + verified real 1024px images):**
  - `Fabric080` — pink-mauve fabric, API colours 735e6d/ca656e/d7cbcc →
    **rug + curtains** (the lilac/pink fabric the room needs).
  - `Plaster001` — plain plaster → **walls**, tinted pink through the
    `toon()` base colour (see wire-in).
  - `WoodFloor051` — light wood floor → **floor**, alternative to the
    repo's Poly Haven `wood_floor`.
  - `Paper001` — paper → **diary pages / desk paper**.
  - Files: `assets/textures/Fabric080_1K-JPG_Color.jpg` etc. (+ zips kept).
  - Full log: `assets/SOURCES.md`, `assets/MANIFEST.json`.
- **Wire-in:** copy the `_Color.jpg` files into the repo's
  `production/backgrounds/textures/` (that is what `TEX` in `anime_lib.py`
  points at; `T(name)` in `sets.py` joins it), then in `tammy_room`:
  `floor = toon("floor_wood", (0.86,0.70,0.66), img=T("WoodFloor051_1K-JPG_Color.jpg"), paint=0.08)`
  and likewise `pink = toon("wall_pink", (1.0,0.80,0.86), img=T("Plaster001_1K-JPG_Color.jpg"), paint=0.05)`,
  rug `toon("rug", ..., img=T("Fabric080_1K-JPG_Color.jpg"))`, curtains
  `toon("curtain", ..., img=T("Fabric080_1K-JPG_Color.jpg"))`. The `toon()`
  `base` colour multiplies/tints the image, so a white plaster stays pink.
  Register the new pins in `tools/bg/library.json` + re-run
  `tools/bg/fetch_library.py` (same md5/sha256 manifest pattern) — that
  step belongs to the upgrade lane, not this survey.
- **Not pulled:** `Carpet016` (beige carpet, found in the same search) —
  Fabric080 covers the rug better; `PaintedPlaster016/017` — pre-painted
  plaster fights the toon tint; plain `Plaster001` is the right call.

### 1b. Poly Haven textures — https://polyhaven.com — CC0 1.0 — PULLED IN ✓ (3 new)

- **Licence:** all assets CC0 1.0. https://polyhaven.com/license
- **What it does:** 869 textures, 522 models, ~997 HDRIs (API counts checked
  2026-11-14 via `https://api.polyhaven.com/assets?t=textures|models`).
  API: `https://api.polyhaven.com/files/<asset>` + `/info/<asset>`; 1k
  diffuse JPG, md5 in the API response. **API quirk found:** requests
  without a `User-Agent` header return HTTP 403; with one they return 200.
- **Already held (do not re-pull):** `wood_floor`, `painted_plaster_wall`,
  `plastered_wall_04`, `concrete_floor_worn_001`, `asphalt_02`,
  `red_brick_03`, `concrete_wall_008`, `corrugated_iron_02`.
- **Pulled (1k diffuse JPG, md5-verified, PIL-verified 1024px):**
  - `white_plaster_rough_01` — tintable white wall grain (alt to
    AmbientCG Plaster001; pick one in the upgrade lane).
  - `rough_linen` — curtain / bedding linen weave.
  - `plank_flooring` — alt plank floor.
  - Files: `assets/textures/<name>_diff_1k.jpg`.
- **Wire-in:** same as §1a (into `production/backgrounds/textures/`,
  `toon(..., img=T(...))`, pin in `library.json`).
- **Checked, not pulled:** `cotton_jersey`, `waffle_pique_cotton`,
  `fabric_pattern_05/07`, `oak_wood_planks`, `laminate_floor` — exist in
  the catalogue but add nothing over the three pulled + the two AmbientCG
  fabric/plaster picks; `blue_plaster_wall` / `yellow_plaster` — wrong hue
  for the pink room.

### 1c. Kenney — https://kenney.nl — CC0 1.0 — SURVEYED, NOT pulled (blocked, see below)

- **Licence:** all game assets on the asset pages are CC0, commercial OK,
  no attribution, no account. https://kenney.nl/support
- **What it does:** ~50 modular low-poly 3D kits + 2D/UI/audio packs, no
  API — per-pack zip download from the site. Relevant pack:
  **Furniture Kit 2.0** (https://kenney.nl/assets/furniture-kit) — 140
  models incl. `bedSingle`, `bookcaseOpenLow`, `chairRounded`,
  `lampRoundFloor`, `loungeSofa`, `stoolBar`, `teddy` decor; GLB/FBX/OBJ
  + PNG colormap. Style is flat low-poly game art — useful for room
  blockout / background props, NOT a likeness match for hero pieces; its
  scale convention is ~1 unit ≈ 2 m in interior kits, so measure per model.
- **BLOCKED — pull-in not completed:** the only direct zip URL found
  (quoted in a third-party SOURCES.md) is stale and now returns an HTML
  page instead of a zip:
  `https://kenney.nl/media/pages/assets/furniture-kit/440e0608a4-1677580847/kenney_furniture-kit.zip`
  → HTTP 200, `<!DOCTYPE html>`. Needs **one browser click** on
  https://kenney.nl/assets/furniture-kit (no account, no card). Do not
  guess another hash URL. The paid All-in-1 bundle ($19.95+) is NOT needed
  — individual packs are free.
- **Wire-in if pulled later:** unzip, take the needed `.glb` files, run
  them through the same strip → `donor()` path as Poly Haven models
  (they are untextured flat-colour, so they take `toon()` tints cleanly);
  scale ×~2 to metres first.

---

## §2. CC0 model / prop sources for set dressing

### 2a. Poly Haven models — https://polyhaven.com — CC0 1.0 — PULLED IN ✓ (7)

- **Licence / API:** as §1b. Polycounts below are the API `polycount`
  field, checked live 2026-11-14; all ≤ 50k tris (VM has 7,934 MB RAM).
- **Pulled** (raw 1k glTF + `.bin` + `_diff_1k.jpg`, md5-verified, same
  layout as the repo's `donors/_src/` — ready for
  `tools/bg/_strip_donor.py` → stripped GLB → `donor()`):

  | Model | Polys | Room placement |
  |---|---|---|
  | `alarm_clock_01` | 13,006 | Nightstand, next to galaxy projector |
  | `ceramic_vase_01` | 2,548 | Desk / plush shelf |
  | `potted_plant_04` | 6,097 | Small plant — replaces dropped `potted_plant_01` (>1 MB stripped) |
  | `planter_pot_clay` | 3,080 | Pot for the plant / shelf |
  | `rubber_duck_toy` | 4,288 | Plush-adjacent cute prop, shelf / bed |
  | `binder_notebook` | 18,077 | Desk, beside the pink diary |
  | `wooden_bookshelf_worn` | 10,106 | Optional bookshelf, back wall (room already has plush shelves) |

  Files: `assets/models/<name>/`.
- **Wire-in:** copy each folder to the repo's `donors/_src/` layout (or
  add the names to `tools/bg/donors.json` and run
  `python3 tools/bg/fetch_donors.py --only <name>` — that script already
  downloads + strips + writes the manifest entry). Then in `tammy_room`,
  e.g. `donor("alarm_clock_01", (1.65, 2.2, 0.52), rot=(0,0,90), height=0.18, tint=(1.0,0.75,0.86))`
  — `donor()` (anime_lib.py:375) imports the stripped GLB, scales by
  height, re-tints with the toon palette. Keep `tint` pink/lilac so donor
  props read as part of the room, not photo inserts.
- **Checked and REJECTED on polygon budget (>50k):**
  `book_encyclopedia_set_01` (67,306), `decorative_book_set_01`
  (112,560), `potted_plant_02` (69,806), `periwinkle_plant` (67,388).
  `binder_notebook` (18,077) is the book prop to use instead of the two
  encyclopedia sets. `brass_candleholders` (41,936) passed the budget but
  was skipped — candles are off-brief and 42k tris is heavy for a minor
  prop. `nettle_plant` (46,195) skipped — long thin ground plant, wrong
  shape for a bedroom shelf.
- **Checked, skipped as redundant:** `vintage_oil_lamp` (7,208) and
  `modern_ceiling_lamp_01` (5,602) — desk lamp already in donors;
  `side_table_01` (2,756), `small_wooden_table_01` (3,410) — nightstand/
  desk already script-built; `hanging_industrial_lamp` (9,530) — wrong
  style for a pink bedroom; `antique_ceramic_vase_01` (9,408) — second
  vase, keep `ceramic_vase_01` only.

### 2b. Chocofur — https://chocofur.com — MIXED licence — NOT pulled, use with care

- **Licence (honest split):** the free Chocofur products on their own
  store are stated CC0 in their FAQ
  ("all free Chocofur products are released under a CC0 license"),
  but the same models mirrored on **BlendSwap are CC-BY-SA** (credit
  "chocofur" required, share-alike) and are **Blender 2.7x / Blender
  Internal-era .blend files** — e.g. "Chocofur Bed Model", "Chocofur clay
  bowls", "Chocofur Wooden Stool", "Chocofur Knappa Lamp". The full
  Chocofur 3D Models Library for Arch Viz is a **$289 paid product** on
  Superhive — excluded. BlendSwap downloads also need a **sign-in**.
- **Verdict:** do not pull from BlendSwap (old files + CC-BY-SA + sign-in).
  If the upgrade lane wants a Chocofur piece, take it only from
  chocofur.com's own free section and log the CC0 claim per file; Poly
  Haven covers every Chocofur-shaped gap (bed, bowls, stool, lamp) with
  cleaner CC0 1k glTFs, so there is no gap here that needs Chocofur.

### 2c. "Blender Archive" — NOT a model library — clarified

- There is no `blenderarchive.org` model library. What exists is the
  **archived Blender source repo** (`projects.blender.org/archive/blender-archive`,
  archived 2023-10-09), whose only CC0 assets of note are the **studio
  lights / LookDev HDRIs** taken from HDRI Haven (Greg Zaal, CC0) — the
  repo already holds better Poly Haven HDRIs. **Do not chase this as a
  prop source.**
- **Related, real sources noted for the record:** **Blendkit** (formerly
  BlenderKit, https://blendkit.com) — free plan lists ~23k models /
  42k materials / 5k HDRIs, Royalty-Free or CC0, commercial OK, but
  **needs a free account + the in-Blender add-on** to download, and its
  Royalty-Free licence forbids reselling the raw asset — so it is
  **BLOCKED for this lane's no-account rule** and, for CC0-grade
  provenance, weaker than Poly Haven/AmbientCG. **Sketchfab** — per-model
  licences (CC0 / CC-BY / CC-BY-NC mixed), account + per-model check —
  same verdict: not pulled, use only if a specific CC0 model is needed
  and its page is logged.

---

## §3. Built-in Blender tools already in 5.2.4

Status "verified" here means: confirmed in the Blender 5.2 LTS Manual /
Blender Extensions listing (docs.blender.org / extensions.blender.org)
on 2026-11-14. **No local Blender binary exists on this VM** (the
`tools/` Blender install was archived/deleted 2026-10-31), so no headless
`bpy` proof was run in this lane — the pull-in lane's proofs (P5/P5b)
are cited where they already proved a behaviour. Do not claim a headless
proof from this file.

### 3a. Archipack — NOT bundled since Blender 3.0 — do NOT wire in as built-in

- **Source:** https://docs.blender.org/manual/en/latest/addons/add_mesh/archipack.html
  (manual pages found are 2.90/2.93-era; the add-on left the bundle in 3.0).
- **Licence:** GPL (author s-leger). **What it does:** parametric walls,
  doors, windows, stairs, fences, roofs that stay editable.
- **Verdict for this room:** not needed and not built-in. `tammy_room`
  already builds walls/windows/doors procedurally in `sets.py`
  (`wall_x_with_window`, `window_dressing`) with the show's own toon
  materials — Archipack would fight that style and needs a separate
  download from the Archipack website + manual install. Skip.

### 3b. Archimesh — free Extension, "as-is / limited support" — OPTIONAL, not recommended for the room

- **Source:** https://extensions.blender.org/add-ons/archimesh/ — "This
  extension was part of Blender 4.1 bundled add-ons. It is now offered as
  it is, with limited support." GPL, original author Antonio Vazquez.
  Blender 5.x users in the reviews report needing manual fixes.
- **What it does:** rooms, doors, windows, stairs, cabinets at the 3D
  cursor (Add Mesh menu / sidebar Create tab).
- **Wire-in if ever used:** Extensions install
  (`bpy.ops.extensions.package_install_files`, repo `'user_default'`,
  id `archimesh`) — the install rule proved by the pull-in lane — then
  use only as a **blockout reference**; the room's walls/windows are
  already script-built and Archimesh geometry would need re-materialing
  with `toon()` anyway. **Verdict: skip for Tammy's room.**

### 3c. Geometry Nodes scatter — BUILT IN, 5.2 headline — TOP WIRE-IN ✓

- **Source:** Blender 5.2 LTS Manual, Geometry Nodes
  (https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/).
- **What it does:** `Distribute Points on Faces` (Random / Poisson Disk)
  → `Instance on Points` → `Realize Instances`. **Blender 5.2 ships six
  built-in Geometry Nodes modifiers, including "Scatter on Surface"** —
  no add-on needed for the common scatter setup.
- **Wire-in for this room (the garland/plush/mobile problem):**
  `tammy_room` currently places the 34 garland spheres, 12 plush and 8
  mobile pieces with hand-rolled `for` loops and fixed seeds. Replace the
  *distribution* (not the pieces) with a GN group on a curve/plane:
  curve (the garland catenary path — `catenary()` already builds one) →
  Resample Curve → Instance on Points (plush/flower collection, random
  rotation/scale via Random Value) → the same `toon()` materials on the
  instanced pieces. Same for ceiling stars (`PSTAR_*`, 70–160 spheres)
  and poster-wall jitter. Keep the seeded `random.Random` for the
  *choice* of piece so plates stay reproducible; GN only places them.
  Caveat (manual + field reports): GN **instances** do not survive a
  plain export — `Realize Instances` (or Object → Apply → Visual
  Geometry to Mesh) before any export; renders are unaffected.
- **Also in 5.2, experimental — do NOT put on a deadline:** node-based
  hair/cloth on the new XPBD solver (Geometry Nodes simulation zones).
  Blender's own notes call it experimental and it does not yet replace
  the classic sims. See §3d.

### 3d. Built-in cloth / hair (classic physics) — BUILT IN, use for curtains

- **Source:** Blender 5.2 LTS Manual (Physics: Cloth; Hair curves).
  Classic cloth sim + hair curves ship with Blender (GPL), no install.
- **What it does:** cloth sim with pin groups + bake to cache (dresses,
  skirts, sleeves — and **curtains**); hair curves with Generate/Interpolate
  nodes; soft body for squashy props.
- **Wire-in for this room:** the curtains are currently rigid bevelled
  boxes (`CURTAIN_{s}`). Upgrade path: build each curtain as a subdivided
  plane, Cloth modifier, pin the top vertex row (pin group), collide with
  the window frame, bake 24–48 frames, apply as shape / keep the cache in
  the .blend. Keep the `toon("curtain", ...)` material so the cel look
  survives. **Do not** use the experimental 5.2 node-based cloth for this
  (see §3c) — classic cloth is the proven route, and the pull-in lane
  already queued a cloth proof (P14) on the character side; reuse its
  bake pattern. Cost note: cloth bakes are CPU/RAM work — run one bake
  at a time on this VM (see P5 OOM notes in the pull-in catalog).

### 3e. Sun Position — free Extension (was bundled ≤4.2) — USEFUL for TODs

- **Source:** https://extensions.blender.org/add-ons/ (listed under Lighting,
  author pioverfour, GPL); guide:
  https://blendervisualinvestigation.com/knowledge-base/docs/addons/sun-position/
  (version 5.2).
- **What it does:** places the sun from date + time + location; drives
  the Nishita Sky Texture so sun disk + sky follow the computed position.
- **Wire-in:** Extensions install, id `sun_position`; in `sets.py` the
  room already hard-codes sun angles per TOD (`sun_dir(4.0, ...)` for
  paint mornings, `A.sun(...)` rotated for day). Sun Position would
  *derive* those angles from a real date/time/location instead of
  hand-picking them — worth it only if the show pins Tammy's room to a
  real calendar date (it doesn't yet). **Verdict: document, don't wire
  until a date is pinned.** The room's `A.TOD[tod]` palettes stay the
  source of truth for colour either way.

### 3f. MeasureIt — free Extension (was bundled ≤4.2) — QA only

- **Source:** https://extensions.blender.org/add-ons/ (author antoniov,
  GPL); guide:
  https://blendervisualinvestigation.com/knowledge-base/docs/addons/measureit/
  — "Bundled with Blender through 4.2. On 5.0+ it is an extension with
  limited support." Blender 5.x also ships a native **Measure** tool in
  the viewport toolbar.
- **What it does:** dynamic, non-destructive distance/angle/area labels
  in the viewport, renderable.
- **Wire-in:** Extensions install, id `measureit`; sidebar (N) → View
  tab. Use **only as a QA check** that the room is true to scale
  (5.2 × 4.2 × 2.7 m, eye height ~1.55 m per the `sets.py` header) when
  new donor props are placed — never in a shipped plate. The native
  Measure tool covers quick checks without the install.

### 3g. Scatter Objects (built-in add-on) — BUILT IN, minor

- **Source:** Blender Manual, `object_scatter` (author Jacques Lucke),
  bundled with Blender.
- **What it does:** Object → Scatter Objects — distribute instances of
  one object over another object's surface.
- **Verdict:** superseded by §3c Geometry Nodes scatter for this room;
  note it only so a lane doesn't install a scatter add-on for a job the
  bundle already does.

---

## §4. Free add-ons for interiors / scatter

Install rule (proved by the pull-in lane, `proofs/install_helper.py`):
extension zips install via
`bpy.ops.extensions.package_install_files(filepath=..., repo='user_default')`
— the `repo` argument is REQUIRED under `--factory-startup`. Never
install the same add-on as both legacy and extension.

### 4a. BagaPie 11 — FREE, GPL-3.0 — TOP WIRE-IN ✓ (add-on itself; assets paid)

- **Source:** https://extensions.blender.org/add-ons/bagapie/versions/
  (v11.0.12, 10.3 MB, 6 Sep 2026; changelog: "Fix: Node to panel >
  Node group inputs now display correctly in Blender 5.2", "Fixes for
  Blender 5.2"). Also https://www.cgchannel.com/2025/05/get-free-blender-modeling-and-scattering-add-on-bagapie-11/
- **Licence:** GNU GPL 3.0 — "BagaPie Modifier is free, you are free to
  use it for any purpose, modify it and share it." (author Antoine
  Bagattini).
- **What it does:** 50+ tools for architecture/environment: scatter
  modifier (rocks/plants/flowers with presets), procedural walls,
  windows, doors, planks, bolts, ivy, stairs — the set-dressing
  all-in-one. Blender 4.2+.
- **Wire-in:** Extensions install, id `bagapie`; scatter modifier on the
  rug/floor for tiny props (books, plush, petals), plank generator as an
  alternative to `plank_floor()`, window/door generators as reference
  against `window_dressing()`. **Do NOT buy BagaPie Assets** ($39 Lite /
  $93 Full, 250–750 assets + 40 scatter presets) — the add-on is the
  free part and the room's props come from §2 CC0 sources.
- **Status:** surveyed + version/licence verified from the Extensions
  page; **not downloaded/installed in this lane** (install belongs to
  the upgrade lane, one Blender at a time — see the pull-in lane's
  install rule above). No account, no card.

### 4b. GScatter (Graswald) — FREE, GPL-3.0 — needs the community 5.x fork

- **Source:** official https://www.graswald3d.com/ / https://www.geoscatter.com/docs-faq.html ;
  5.x fork: https://github.com/romainguerif/gscatter-blender5-fix/blob/HEAD/README.md
- **Licence:** GPL-3.0-or-later (fork keeps it).
- **What it does:** free Geometry-Nodes scatter add-on (density/scale/
  rotation control, biomes); the free tier ships a few grass models.
- **Caveats (honest):** the original GScatter 0.12.0 targets Blender ≤5.0
  and the official site's download flow **asks for a login**; the
  community fork patches it for **4.2+ / 5.x (Python 3.13)** and is
  unofficial. **Verdict:** usable via the fork, but §3c built-in
  "Scatter on Surface" + §4a BagaPie already cover the room's scatter
  needs with zero third-party risk — GScatter is third choice, not a
  wire-in priority.

### 4c. OpenScatter — FREE, GPLv3 — alternative, not needed

- **Source:** https://openscatter-documentation.neocities.org/faq/ — "free
  and open-source… licensed under the GNU GPLv3… download it for free
  on GitHub… supported Blender versions are 4.2 LTS and above."
- **What it does:** non-destructive brush/object scattering with
  optimisation + dynamic animation tools. (A $10 Blender Market purchase
  is optional support, not required.)
- **Verdict:** legitimate free scatter, but redundant next to §3c + §4a
  for a single bedroom. Log and skip.

### 4d. Place Helper 2.0 — free Extension, has a Scatter tool — noted

- **Source:** https://extensions.blender.org/add-ons/placehelper/ (v2.0.0,
  29 Jun 2026) — Place / Transform Pro / **Scatter** (brush-based,
  density per brush area) / Dynamic Place.
- **Verdict:** brush-scatter is a nice-to-have for dressing the rug/
  shelves by hand, but the room is script-built for reproducibility —
  a brush tool fights the `sets.py` pipeline. Noted, not wired.

### 4e. EXCLUDED (paid) — recorded, not surveyed further

- **"Scatter" (paid add-on), Botaniq (paid vegetation), True-Terrain
  (paid terrain)** — excluded per brief. No prices chased, no links
  kept. Free replacements: §3c (scatter), §2a `potted_plant_04` +
  procedural `anime_tree()` (plants), §1 textures (terrain N/A — the
  room is an interior).

---

## §5. Experimental / new techniques worth testing for V7/V8

### 5a. EEVEE ray-traced GI + light shafts — VERIFIED, with a correction

- **What the room already does (verified in code):** `tammy_room`
  paint-style calls `A.light_shaft("T_SHAFT", ...)` — and `anime_lib.py:422`
  `light_shaft()` is an **additive fading prism mesh** extruded from the
  window along the sun direction ("Studios add these in photography as a
  separate light layer rather than simulating volumes"). That is the
  correct anime approach and it is already wired. `room_air()` adds a
  haze volume for atmosphere.
- **What EEVEE 5.2 actually offers (Blender Manual + field notes):**
  EEVEE (rewritten "EEVEE Next" in 4.2) is a rasteriser with
  **screen-space ray tracing** — `scene.eevee.use_raytracing` (OFF by
  default), `use_fast_gi` (AO-like GI approximation, methods incl.
  `GLOBAL_ILLUMINATION`), light probes (Irradiance Volumes / Reflection
  Cubemaps / Planes), single-scattering volumetrics. It is **not** true
  path-traced GI — Cycles is. Screen-space effects break at screen
  edges; volumetrics don't receive Irradiance Volume light.
- **Test for V7 (not a claim):** enable `use_raytracing` + one Irradiance
  Volume over the 5.2 × 4.2 m room + `use_fast_gi` on a paint-style plate
  and A/B it own-eyes against the current `light_shaft` + `room_air`
  plate. Keep whichever reads more anime; the prism shafts stay either
  way. **Do not** replace the prisms with real volumetrics as a first
  move — volumetrics on this VM's software GL are slow (pull-in lane:
  ~5–11 min per 320px EEVEE render) and the prism look is already gated.
  Also note the Compositor **Glare node Sun Beams mode** (Blender 5.2
  Manual) as a cheap 2D god-ray alternative in post if the prism ever
  needs help.

### 5b. Grease Pencil Line Art on sets — PROVED to register, look NOT proved

- **Source:** pull-in catalog §6, proof **P5b — PASS (with a visual
  caveat)**. `obj.modifiers.new('LINEART')` with collection source
  registers + renders on 5.2.4 (Grease Pencil modifiers live in the
  unified `obj.modifiers`, type enum `'LINEART'`), but the proof render
  showed no clean contour lines (grey bands on a sphere, solid-black
  cube). **Modifier works; the clean-contour look still needs an
  eye-check on a real set.**
- **Wire-in for V7:** a Line Art Grease Pencil object sourcing the `SET`
  collection, chained after the toon materials — but only after the
  P5b caveat is cleared on a real `tammy_room` plate, judged own-eyes.
  The room already gets its ink from `anime_lib.ink()` + `_finish(...,
  lines=True)` per object; Line Art must not double the outlines.
  **Do not claim "Line Art look proved" from P5b alone.**

### 5c. Procedural Kuwahara painterly post — ALREADY IN THE PIPELINE ✓

- **Verified in code:** `tools/bg/post.py` — `kuwahara()` (scipy
  4-quadrant box Kuwahara) + `painterly()` (two Kuwahara passes + edge
  re-crisp) applied to BOOK RGBA layers; `tools/bg/_blender_build.py`
  `paint_compositor()` puts Blender's built-in anisotropic
  `CompositorNodeKuwahara` in the render compositor for BG/FULL layers.
- **V7 test:** tune the Kuwahara radius per surface instead of one
  global radius — walls/floor want a larger radius (broad poster-colour
  patches), small props want a smaller one — via the compositor node's
  uniformity/size controls, A/B'd on the 000D wide plate. No new tool
  needed; this is a parameter test on an already-wired node.

### 5d. Blender built-in compositor painterly nodes — the rest of the stack

- **What ships in 5.2 (Blender Manual, Compositor):** Kuwahara (above),
  Glare (incl. Sun Beams — §5a), Bilateral Blur, Dilate/Erode, Pixelate,
  Posterize, Color Balance / Hue Correct, Lens Distortion, Vector Blur,
  Denoise. All GPL, no install.
- **Wire-in:** the upgrade lane can add a **Posterize + Bilateral Blur**
  branch in `paint_compositor()` as a second painterly flavour and A/B
  it against Kuwahara on the same plate — Posterize flattens tones the
  way the show's `toon()` split does, Bilateral Blur keeps edges while
  killing texture noise. Keep `post.py`'s `grain()` (1–2% paper grain)
  last in the chain either way — it is what stops flat areas reading
  as CG.

### 5e. NOT recommended for the room

- **Goo Engine** (pull-in catalog §2): GPL source but binaries are
  Patreon-only, 4.4-based, no 5.2 support — skip; Malt + built-ins
  cover the NPR job.
- **Node-based cloth/hair (XPBD, 5.2 experimental)** — see §3c/§3d:
  explore between projects, not on the room deadline.
- **GP Tween for inbetweens** — owner-gated (pull-in catalog §1):
  interpolation of any kind is banned as finished inbetweens until he
  eye-judges a real test; irrelevant to static set dressing anyway.

---

## §6. The 3 most useful wire-ins for the room upgrade

1. **Image textures into the flat `toon()` surfaces (§1a/§1b).**
   The room's biggest visible gap is flat-colour walls/floor/rug/curtains
   when `plank_floor()` and `toon(img=...)` already exist. Copy
   `WoodFloor051_1K-JPG_Color.jpg`, `Plaster001_1K-JPG_Color.jpg`,
   `Fabric080_1K-JPG_Color.jpg` (+ `Paper001` for the diary) into
   `production/backgrounds/textures/`, pin them in `library.json`, and
   pass them as `img=T(...)` with the existing pink/lilac base colours as
   tint. Zero new tools, biggest visual return, fully reversible.
2. **The 7 Poly Haven donor props (§2a) through the existing `donor()` path.**
   Alarm clock (nightstand), vase, small plant + clay pot, rubber duck,
   binder notebook (desk), optional bookshelf — all ≤18k tris, all CC0,
   all already downloaded as md5-verified 1k glTF in `assets/models/`.
   Add names to `donors.json`, run `fetch_donors.py --only …`, place with
   `donor(..., tint=pink/lilac)` so they read as part of the room.
3. **Geometry Nodes "Scatter on Surface" for garlands / plush / stars (§3c),
   plus BagaPie 11 as the scatter/plank toolbox (§4a).**
   Replace the hand-rolled placement loops with a seeded GN scatter on
   the existing catenary curves (same pieces, same `toon()` materials,
   reproducible seeds) — and install BagaPie 11 free (Extensions, id
   `bagapie`, GPL-3.0, 5.2-fixed in v11.0.12) for its scatter modifier
   and plank/window generators. No purchase: BagaPie Assets stays unbought.

## Blocked / needs a browser or the owner

| Item | Blocker (exact) |
|---|---|
| Kenney Furniture Kit 2.0 zip | Stale direct URL returns HTML; needs one browser click on https://kenney.nl/assets/furniture-kit (no account, no card). |
| Blendkit (BlenderKit) free models | Needs a free account + in-Blender add-on download; Royalty-Free licence forbids reselling raw assets. Not pulled. |
| Chocofur via BlendSwap | Sign-in required; CC-BY-SA (not CC0) on BlendSwap mirrors; files are Blender 2.7x-era. Not pulled. |
| BagaPie / Archimesh / Sun Position / MeasureIt installs | Not installed in this lane (no repo Blender edits allowed); install is a one-liner each via `bpy.ops.extensions.package_install_files(..., repo='user_default')` for the upgrade lane. |
| Line Art clean-contour look | P5b proved the modifier registers; the look itself is unproved — needs an own-eyes plate test before any claim. |
| No local Blender on this VM | `tools/` Blender was archived 2026-10-31; no headless `bpy` proof was possible in this lane. Everything "built-in" above is sourced from the 5.2 Manual / Extensions listings, not from a local run. |

## Sources consulted (2026-11-14)

- Repo (read, not edited): `tools/bg/sets.py`, `tools/bg/anime_lib.py`,
  `tools/bg/post.py`, `tools/bg/_blender_build.py`, `tools/bg/fetch_library.py`,
  `tools/bg/fetch_donors.py`, `tools/bg/library.json`, `tools/bg/donors.json`,
  `production/backgrounds/library/LIBRARY_MANIFEST.json`,
  `production/backgrounds/donors/donors_manifest.json`,
  `~/workspace/_anime-rig-pullin-20261114/PULLIN-CATALOG.md`.
- Live APIs (queried): `api.polyhaven.com/assets`, `/info/<asset>`,
  `/files/<asset>` (522 models, 869 textures); `ambientcg.com/api/v3/assets`
  (docs: https://docs.ambientcg.com/api/v3/).
- Web: https://ambientcg.com/license/ , https://polyhaven.com/license ,
  https://kenney.nl/support , https://extensions.blender.org/add-ons/archimesh/ ,
  https://extensions.blender.org/add-ons/bagapie/versions/ ,
  https://www.cgchannel.com/2025/05/get-free-blender-modeling-and-scattering-add-on-bagapie-11/ ,
  https://github.com/romainguerif/gscatter-blender5-fix/blob/HEAD/README.md ,
  https://openscatter-documentation.neocities.org/faq/ ,
  https://extensions.blender.org/add-ons/placehelper/ ,
  https://blendervisualinvestigation.com/knowledge-base/docs/addons/sun-position/ ,
  https://blendervisualinvestigation.com/knowledge-base/docs/addons/measureit/ ,
  https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/ ,
  https://superhivemarket.com/products/chocofur-3d-models-for-arch-viz-in-blender-free-addon/faq ,
  https://the3dai.com/ai-3d-texturing/blog/free-blender-assets .
