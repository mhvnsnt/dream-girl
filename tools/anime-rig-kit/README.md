# Anime Rig Kit — Dream Girl

Free, industry-standard tools for building anime character rigs in Blender —
2D cutout puppets, 3D rigs that read as 2D, slight-movement animation, and
anime character creation. Pulled 2026-11-14 on the owner's order
("pull in all the top stuff... industry standard stuff... for anime character
rigs in Blender 2D and 3D").

- **Target:** Blender **5.2.4 LTS** (the pinned version; 5.2 LTS released
  14 Jul 2026, 5.2.4 maintenance release 09 Nov 2026). Every compatibility claim
  in here was read from the file actually downloaded (manifest / `bl_info`),
  not from a web page.
- **Status: STAGED, NOT PROVEN.** Every file was hash-verified and statically
  checked (`bl_info`, manifest, LICENSE, `py_compile`, zip integrity). **No
  Blender was run on the pull-in VM** (no Blender binary there; RAM-tight).
  Live install + proof on Blender 5.2.4 is the parent's job — see
  `PULLIN-CATALOG.md` § Proof queue. Nothing here is production-trusted until
  its proof passes on a real character.
- **Cost: $0.** No purchase list, no card, no paid account. Paid tools are
  logged in the catalog with their free equivalent, never bought.
- **Branch:** `tools/anime-rig-pullin` (no merge — owner judges first).
- **Oversize files** (>50 MB) live on the GitHub Release
  `anime-rig-kit-20261114` (see catalog § Release contents), not in git.

## What's in here

| Folder | Job | Top picks |
|---|---|---|
| `cat1-2d-rig/` | 2D cutout puppet rigging + Grease Pencil animation + lip sync | **COA Tools 2 v2.3.0** (the cutout rigger), **Rhubarb Lipsync NG v1.8.2** (audio → mouth keys), **SakugaGP** (7 GP workflow add-ons) |
| `cat2-3d-anime-look/` | 3D rigs that read as 2D: cel shading, outlines, line art | **Paper Anime Render Helper v2.5.0**, **Malt 1.0.0**, **MochiToon / Painterly 2.5D** (one-click looks), **EL4CTEO toon_setup.py** (scripted, repeatable look) |
| `cat3-slight-movement/` | Secondary motion + easing: hair moving last, breathing ease | **Wiggle 2 RTX Edition v2.4.0** (spring bones), **EaseIt v2.0.3**, **Animation Auto Offset v1.5.0** |
| `cat4-character-creation/` | Anime character bases + VRM import/cleanup | **VRM Add-on v4.10.5**, **Cats 5.3.1.0**, **MPFB2 2.0.18** (in Release), **CharMorph v0.4.0-3** |

Full per-tool tables (version, source URL, licence, size, sha256, install
steps, which rig lane uses it): **`PULLIN-CATALOG.md`**.
Per-file sha256: **`SHA256SUMS`**. Licences: **`LICENSES.md`**.
Per-category manifests + the sibling lane's detailed notes:
each `cat*/MANIFEST.md` and `cat*/TOOL-NOTES.md`.

## Install

1. **From inside Blender 5.2.4** (preferred): run `install_anime_rig_kit.py`
   from the Scripting workspace or
   `blender -b --python install_anime_rig_kit.py -- <path-to-this-folder>`.
   It installs every add-on zip in the kit and enables Rigify.
   **UNTESTED — no Blender was available where this was written.** If it
   fails, install from disk manually (steps below); do not hand-patch it,
   report the failure.
2. **Manual:** Blender → Edit → Preferences → Extensions → Install from Disk →
   pick a zip → enable it. One zip at a time. Do NOT unzip the zips first.
   Built-in tools (Grease Pencil, Rigify, Line Art, NLA, cloth/soft body)
   need no install — see the `*-SETUP.md`, `TOON-SETUP.md`,
   `BUILT-IN-WIRE-IN.md` and `SECONDARY-MOTION-GUIDE.md` guides in the
   category folders.
3. **Release assets:** download from the `anime-rig-kit-20261114` release
   (Rigby2D AppImage, Rhubarb CLI + NG, MB-Lab source zip, MPFB2 + assets,
   Rain rig). Install per the catalog.

## Read before using — flags that change decisions

- **GP Tween vs the no-interpolation rule.** `cat1-2d-rig/gp-tween/` generates
  inbetweens by interpolating Grease Pencil strokes. The owner's standing
  rule bans ghostly AI frame interpolation and orders clean solid drawings
  on a tween curve instead. GP Tween output is vector interpolation, not a
  pixel smear — but it is still interpolation, not hand-placed drawings.
  **Do not ship its output as finished inbetweens.** Proof: run it on a real
  head-tilt, own-eyes check every generated frame for warp/smear, owner
  judges. Until then it is a pre-viz/blocking aid only.
- **Malt is NOT capped at Blender 5.0.** An early note in this pull-in said
  so; it is wrong. The downloaded zip's `bl_info` reads Blender **(5, 1, 0)**,
  declared minimum 5.1.0. Last release 2026-03-29 (quiet, not dead). 5.2.4
  is unproven — proof needed — but it is in range.
- **Cats: use 5.3.1.0, not 0.19.0.** The old GitHub Cats line is dead at
  0.19.0 (2021) and does not support modern Blender. The staged
  `cats_blender_plugin-5.3.1.0.zip` is the NeoNeko fork (final release,
  Blender 5.2–5.4). The 0.19.0 copy was deliberately NOT staged.
- **MB-Lab is Blender 4.0/4.1 ONLY and discontinued.** Do not install it on
  5.2.4. Use CharMorph or MPFB2 instead. Its source zip is in the Release
  as an archive, not as a working 5.2 tool.
- **CharMorph 0.4.0-3 declares Blender 4.4 only.** 5.x support is unverified —
  try enabling it on 5.2.4; if it errors, fall back to MPFB2, do not
  hand-patch it.
- **AnimAide v1.0.39 is at-risk.** `bl_info` targets Blender 2.93, no licence
  declared, no verified 5.2 build. One attempt on 5.2.4; if it fails, drop
  it — EaseIt + Animation Auto Offset cover the easing job.
- **Dynamic Skinning v0.1.2 has no bake yet.** Preview-only until a bake path
  exists; do not build a deliverable on it.
- **Spring Bones (free) DOES exist** (`artellblender/springbones`). An early
  note in this pull-in claimed it doesn't; that is wrong. It is alpha-grade
  and not a primary pick, but it exists and is staged as a single file.
- **PD Toon Kit Lite was NOT downloaded.** itch.io serves it behind a
  JS-driven $0 "purchase" flow that curl can't complete — it needs one real
  browser click. Steps are in
  `cat2-3d-anime-look/pd-toon-kit-lite/README-NOT-DOWNLOADED.md`. It is the
  only tool here explicitly tested on Blender 5.2, so it is worth the click.
- **Pick ONE spring solver per rig.** Wiggle 2 RTX / Wiggle Bones / Jiggle
  Physics / EXea Jiggle feel different. Proof order: RTX first. Never run
  two spring solvers on the same bones.
- **Mixamo uploads go to Adobe's servers.** Owner clears each mesh upload;
  never a hero character or likeness sheet.

## How the rig lanes use this

- **2D puppet lanes** (`_guys-rigs-recut-20261111`, `_tammy-rig-v4-fix-20261112`,
  `_cast-basebodies-20261112`): COA Tools 2 for the cutout rig, Rhubarb NG for
  talking mouths, SakugaGP + Grease Pencil Tools for drawing, GP Tween only
  as a flagged pre-viz aid, Bluik for Krita→Blender piece flow.
- **3D rig lanes** (`_quezada-rig-blender-20261112`,
  `_quezada-stand-blender-v2-20261112`, `_tammy-rig-v4-fix-20261112`):
  built-in Shader-to-RGB + Line Art recipe first (zero install, baseline
  look), then Paper Anime Helper / MochiToon / Painterly for the one-click
  look, EL4CTEO script for the repeatable pipeline, Malt if the look needs
  a full custom NPR engine.
- **All animation lanes:** Wiggle 2 RTX on hair/dread/wig bone chains,
  EaseIt + Animation Auto Offset for breathing ease, NLA layers for the
  V3→V4 movement bar (see `cat3-slight-movement/SECONDARY-MOTION-GUIDE.md`).
- **Character bases:** VRM add-on + Cats to import and clean VRoid/VRM
  models; MPFB2 / CharMorph for parametric human bases (bases only —
  likeness always comes from our approved refs, never from a generator).

## Provenance

Two lanes pulled in parallel into the same workdir (owner order 2026-11-14
~10:30 CT; predecessor lane died in a daemon restart, successor resumed at
the checkpoint). Both lanes' files are staged here as one union. Every file
was independently hash-verified by this lane (see `SHA256SUMS`); where the
two lanes disagreed, this lane re-checked the downloaded file and the
correction is logged in `PULLIN-CATALOG.md` § Corrections. Per-category
`MANIFEST.md` files are the first lane's record; `TOOL-NOTES.md` files are
the second lane's record. Both are kept so the owner can see the full trail.
