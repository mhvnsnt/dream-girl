# Dream Girl — Studio Handbook

The index of how this show is actually built. Pipelines, where they
live, one command per step, and how to start a new episode. Owner law
in `docs/BIBLE.md`, `docs/CAST.md`, and
`docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md` still governs
every cut.

## 0. Stand up a machine

```bash
./setup_toolchain.sh                 # discover tools + Python venv
./setup_toolchain.sh --download-dcc  # also fetch Tahoma2D / Krita / Rhubarb / Blender if missing
# If blender.org (or kde.org) has moved the file, restore the exact pinned
# builds from this repo's own GitHub release:
./toolchain/REASSEMBLE.sh --download --install
./setup_toolchain.sh
```

Pinned builds (version, official URL, sha256) are in
`setup_toolchain.sh` and `toolchain/MANIFEST`. The install of record
on this box is Blender **5.2.0 LTS** (commit `fbe6228777e7`, build
date 2026-07-14) at `/workspace/dcc/blender-5.2.0-linux-x64/blender`.
Details: `toolchain/README.md`, `docs/production/STUDIO-TOOLCHAIN.md`.

## 1. Pipelines — which one, and where

| Pipeline | Use it when | Lives here | One command |
|---|---|---|---|
| **V1 — cutout puppet / still-style** | Simple held acting or a first layout pass, counted honestly as **CUTOUT_PUPPET**. Existing CUT 001R v1/v2 and CUT 101 v1/v2 are filed as **V1 still-style**: intro / outro / secondary / tertiary only, never official show clips. Even the intro will need better movement than these. | [docs/production/PIPELINE-V1-PUPPET.md](production/PIPELINE-V1-PUPPET.md) · [episodes/ep01/_v1-stills-library/README.md](../episodes/ep01/_v1-stills-library/README.md) | `python3 tools/cuts/build_cut.py cut001r` (or `cut001r-v2`) — rebuilds the filed stills, does not make them official |
| **V2 — drawn genga / douga** | Official episode animation. **New drawings** per pose (changing silhouettes, head angles, arm arcs, follow-through), usually from a 3D toon rig posed and rendered as line art + cel, cleaned to the owner's sheet. Not a transform of one raster. | [docs/production/PIPELINE-V2-DRAWN.md](production/PIPELINE-V2-DRAWN.md) · `tools/cuts/pipeline_v2/` · `tools/cuts/cut101_v3_blender.py` | `python3 tools/cuts/build_cut.py cut101-v3` |
| **3D-anime rig** | A character built as 3D that must **read as 2D** (MPFB + toon + Grease Pencil Line Art), or the show's Blender cutout-puppet *rig* template. | [docs/production/3D-CHARACTER-PIPELINE.md](production/3D-CHARACTER-PIPELINE.md) · [docs/RIG-SYSTEM.md](RIG-SYSTEM.md) · `rig/build_puppet_template.py` · `rig/DG_PUPPET_TEMPLATE.blend` | See those docs. Active work also lives on branch **`rig/tammy-3d-anime`** — pull or read that branch before assuming `main` has the latest rig. |
| **BG / sets** | Episode locations, reusable plates, multiplane layers. **Do not invent a second BG tree per cut.** | [production/backgrounds/INDEX.md](../production/backgrounds/INDEX.md) | Paint or deposit plates under `production/backgrounds/epNN/<location>/` and register them in the INDEX. Active work also lives on branch **`bg/ep01-locations`**. |
| **Hybrid comp** | A V2 (or V1) character cel / GP pass over a library BG, with a real camera move, cel shadow, rim, diffusion, grain, and SFX. | The cut's `*_blender.py` + `tools/cuts/build_cut.py` mux / media-proof | `python3 tools/cuts/build_cut.py <cut>` then look at the check frames (see `media-proof-standard`) |

V1 is permitted for simple scenes and for filed still-style packaging
(owner, 2026-11-11, tightened the same day). It is not a license to
count a transformed raster as a new drawing, and it is not official
show animation. Official CUT 101 is `cut101-v3`.

## 2. Start a new episode

```bash
python3 tools/new_episode.py 2    # scaffolds episodes/ep02/
```

That writes the standard folder layout (series composition, production
plan, script draft, e-konte, README) without touching an existing
`episodes/epNN/`. Then:

1. Lock script + e-konte (camera, lens, timing, drawing rates).
2. Register locations in `production/backgrounds/INDEX.md` (coordinate
   with `bg/ep01-locations` if that branch is ahead).
3. Build cuts in episode order under `episodes/epNN/cut…/…-v1/`. Never
   overwrite a version folder; add `v2/`.
4. Rebuild with `python3 tools/cuts/build_cut.py <cut>`.
5. Land via a branch + PR. Do not rewrite history. Do not merge over
   red or un-run CI.

## 3. A single cut, end to end

1. **Board** — `episodes/epNN/storyboard-e-konte-v1.md` (layout, angle,
   lens, timing, genga/douga rates, line, SFX).
2. **Model** — owner's approved sheets / turnarounds / cutouts in
   `designs/` and `docs/CAST.md`. Never AI-generate a locked face.
3. **Drawings** — V2: pose the toon rig / draw new genga and douga so
   each unique exposure is a new silhouette and new line art
   (`tools/cuts/pipeline_v2/`, `cut101-v3`). V1 still-style only for
   intro/outro/secondary as filed in `_v1-stills-library/`.
4. **BG** — plates from `production/backgrounds/`, not a one-off
   competing folder.
5. **Comp** — Blender scene (camera, multiplane, cel, rim, diffusion,
   grain). SFX with provenance (prefer real CC0 recordings).
6. **Proof** — ffprobe, full decode, 4–6 check frames looked at,
   SHA256SUMS, PROVENANCE.md, honest labels (`MISSING_CLIP`,
   `SYNTHESIZED_STAND-IN`, `CUTOUT_PUPPET`, genga vs douga counts).
7. **Rebuild** — one script: `python3 tools/cuts/build_cut.py <cut>`.

## 4. Sister branches (read them, do not fork their systems)

- **`rig/tammy-3d-anime`** — 3D-to-2D Tammy / character rig work. Docs
  to read on that branch (also present on `main` when merged):
  `docs/RIG-SYSTEM.md`, `docs/production/3D-CHARACTER-PIPELINE.md`,
  `rig/`.
- **`bg/ep01-locations`** — episode locations and the background
  library. Docs to read / extend: `production/backgrounds/INDEX.md`.
  Cuts deposit plates there so the library can adopt them.

If those branches have moved past `main`, read the branch, don't
re-implement a parallel rig or BG system on a cut branch.

## 5. Other house docs

- `docs/production/STUDIO-TOOLCHAIN.md` — box inventory, versions
- `docs/production/COLOR-AND-BACKGROUND-STANDARDS.md`
- `docs/production/AGENT-STUDIO.md`
- `docs/production/EPISODE-PRODUCTION-CHECKLIST.md`
- `episodes/ep01/PRODUCTION-PLAN.md` — EP1 cut order
