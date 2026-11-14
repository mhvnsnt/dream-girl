# Category 1 — 2D Anime Rigging / Animation in Blender — MANIFEST

**Worker:** cat-1 research+download lane, Dream Girl anime rig tool pull-in
**Date:** 2026-11-14 (verified live this day)
**Dir:** `~/workspace/_anime-rig-pullin-20261114/downloads/cat1-2d-rig/`
**Blender of record:** 5.2.0 LTS (repo `setup_toolchain.sh`, `BLENDER_VER=5.2.0`)
**Total pulled by this lane:** 107,923,819 bytes (~103 MiB) — well under the 1 GB cap.
All files below were downloaded, hash-checked and inspected by this lane.
Nothing here was bought, subscribed to, or put on any card. All free.

## Pulled tools

### 1. COA Tools 2 — 2D cutout animation suite for Blender

| Field | Value |
|---|---|
| What it does | 2D cutout animation in Blender: import sprites as mesh objects, build armatures, weight-paint pieces, animate like Spine/Spriter. The core rigging add-on for the Dream Girl puppet method. |
| Version | **2.3.0** (release 2026-06-23), maintained fork **Aodaruma/coa_tools2** |
| Source URL | https://github.com/Aodaruma/coa_tools2/releases/tag/v2.3.0 |
| Licence | **GPL-3.0-or-later** (per `blender_manifest.toml` + repo LICENSE; no LICENSE file is bundled inside the release zip itself) |
| Files | `coa_tools2-v2.3.0.zip` (213,171 B) + `coa_tools2-v2.3.0-Krita.zip` (3,516 B, Krita exporter docker) |
| sha256 | `5719aa99d7257ddd931979371459a6221cb9e651dc434f7863b833a31deae66d` (add-on zip); `c986850d596f78fa176ee75e815f8ef6e53a5687a231f12f32797de442712cb2` (Krita zip) |
| Verified | Unzipped + listed; `bl_info`: name "COA Tools2", version (2,3,0), blender (5,0,0); `blender_manifest.toml`: `blender_version_min = "4.2.0"`, id `coa_tools2`; `python3 -m py_compile` on all .py files: **OK** |
| Install (Blender 4.2+/5.x) | `Edit > Preferences > Add-ons > Install from Disk` → pick `coa_tools2-v2.3.0.zip` → enable "COA Tools2". It appears at `View 3D > Tools > Cutout Animation Tools`. In Krita: unzip the Krita zip into Krita's `pykrita` folder and enable the `coa_tools2_exporter` docker for one-click sprite export to Blender. |
| Rig lanes | **All three** — `guys-rigs-recut`, `tammy-rig-v4-fix`, `cast-basebodies` (primary cutout rigging tool) |

**Why this fork, not the original:** the brief named `ndee85/coa_tools` or the
`iapetos45` fork. Checked live: `ndee85/coa_tools` last release is v2.0.0
(2019-08-15, Blender 2.8 era); last commit 2024-05-02; `iapetos45/coa_tools`
last push 2022-11-16. The live maintained fork is **`Aodaruma/coa_tools2`**
(88 stars, pushed 2026-09-08, releases v2.1.0 → v2.3.0 through 2026, Blender
5.0 in `bl_info`). The original was **not** pulled — it is superseded.

### 2. Rigby2D — free open-source 2D skeletal animation editor

| Field | Value |
|---|---|
| What it does | Standalone 2D skeletal animation editor (Spine alternative): auto-rig layered PSDs, animate with meshes, IK and physics, lip-sync from audio, render video, export to Godot/Unity/Cocos/Phaser/Pixi/Defold. Reference + standalone puppet testing; NOT a Blender add-on. |
| Version | **0.5.1** (release 2026-11-11) — far newer than the v0.1.0 in the brief; project is moving fast (v0.4.1 2026-10-29 → v0.5.1 2026-11-11) |
| Source URL | https://github.com/jaisurya-dev-art/rigby2d/releases/tag/v0.5.1 |
| Licence | **Apache-2.0** (GitHub repo licence field) |
| Files | `Rigby2D_0.5.1_amd64.AppImage` (96,979,448 B) + `rigby2d-0.5.1-SHA256SUMS.txt` (2,541 B) |
| sha256 | `27afa7de71a43e2fe45f27e605176a62b9a559db4b7f5f00f3a105870bdbd6ee` — **matches the publisher's SHA256SUMS.txt exactly** |
| Verified | `file` → ELF 64-bit x86-64 AppImage; sha256 verified against publisher digest. Not executed (no GUI on this VM). |
| Install | `chmod +x Rigby2D_0.5.1_amd64.AppImage` and run. No install step; self-contained. |
| Rig lanes | Reference/standalone use for any of the three lanes; useful for quick puppet-motion tests outside Blender. Not part of the Blender pipeline. |

### 3. Bluik — Krita → Blender OCA pipeline (Blender add-on)

| Field | Value |
|---|---|
| What it does | Blender add-on from the OCA project: imports Krita `.OCA` layered files into Blender as separate objects/layers, plus rigging/animation helper tools (autorig, tex anim, layers, selection sets). This is how Krita-drawn character pieces land in Blender as the separate puppet pieces the show method needs. |
| Version | **0.7.1**, main branch commit `eac2faed3f5faf270044640c8810affa7012bb41` (2025-12-15; repo last pushed 2026-01-08). No releases published — source archive only. |
| Source URL | https://codeberg.org/OCA/Bluik_Krita-2-Blender-2-GameEngine (archive: `.../archive/main.tar.gz`) |
| Licence | **GPL-3.0** (LICENSE file in archive, GNU GPL v3 full text) |
| File | `bluik-main.tar.gz` (10,725,143 B; Content-Length matched exactly on download) |
| sha256 | `68a591d402c123c83857b7ece9cb5d142f126794aeffc2a942b48edbcb1ee1d6` |
| Verified | Extracted + listed; `bl_info`: name "Bluik", version (0,7,1), blender (3,0,0) minimum, author Nicolas 'Duduf' Dufresne; `readme.md` states **"Requires Blender 4.2+"**; `python3 -m py_compile` on all .py files in `bluik/`: **OK**. Krita-side plugin present in archive under `Krita/` (`OCA`, `OCA.desktop`). |
| Install (Blender 4.2+/5.x) | Extract the archive; in Blender `Edit > Preferences > Add-ons > Install from Disk` → pick the **`bluik`** folder's `__init__.py` (or zip the `bluik/` folder first and install the zip) → enable "Bluik". Krita side: copy the archive's `Krita/OCA` folder to Krita's `pykrita` folder and enable it in Krita's Python plugin manager. Docs: https://bluik.rxlab.guide/ |
| Rig lanes | **All three** — `guys-rigs-recut`, `tammy-rig-v4-fix`, `cast-basebodies` (Krita→Blender piece import) |

### 4. Grease Pencil — built into Blender (no download)

| Field | Value |
|---|---|
| What it does | Blender's native 2D animation object: strokes in 3D space; traditional 2D, cut-out, motion graphics, storyboarding. The show's slight-movement animation layer. |
| Version | Blender **5.2.0 LTS** built-in (manual: https://docs.blender.org/manual/en/5.2/grease_pencil/index.html) |
| Source URL | — (ships with Blender; see `setup_toolchain.sh` for the Blender 5.2.0 pin) |
| Licence | GPL (part of Blender) |
| File | `GREASE-PENCIL-SETUP.md` in this dir (written by this lane) |
| Verified | Manual pages fetched 2026-11-14 (Grease Pencil index, Introduction, Animation introduction — Blender 5.2 LTS Manual). Setup doc grounded in those pages. |
| Install | None. `File > New > 2D Animation` template; full steps in `GREASE-PENCIL-SETUP.md`. |
| Rig lanes | **All three** — slight-movement/idle animation, mouth/eye swap layers, onion skin + auto-key workflow. |

## Already covered — NOT re-downloaded (pinned in the repo toolchain)

| Tool | Pinned version | Pin location / pull-back path |
|---|---|---|
| **Tahoma2D** | **1.6.3** (latest release, published 2026-09-01 — the pin is current) | `~/workspace/dream-girl/setup_toolchain.sh`: `TAHOMA_URL=https://github.com/tahoma2d/tahoma2d/releases/download/v1.6.3/Tahoma2D-linux-clang.tar.gz`, sha256 `6ca474922bfb86cf601b5c0e484461a5b7122000ced96a107a413abbb9cf1561`. Also `tools/setup_toolchain.sh` (`--tools tahoma2d`). Restore with `./setup_toolchain.sh --download-dcc` or `gh release download` per that script. |
| **Krita** | **6.0.4** AppImage | `~/workspace/dream-girl/setup_toolchain.sh`: `KRITA_URL=https://download.kde.org/stable/krita/6.0.4/krita-6.0.4-x86_64.AppImage`, sha256 `4ec9a45892308134b0ff5410f30aa9e68ae58d0dae5fb122666cfd27dfd6de9f`. Also `tools/setup_toolchain.sh` (`--tools krita`). |

## NOT PULLED

### OpenToonz — recorded, not vendored (no Linux binary; Tahoma2D already covers it)

- **What it is:** free 2D animation app, Ghibli lineage (the upstream of Tahoma2D).
- **Status checked live 2026-11-14:** repo `opentoonz/opentoonz` active (pushed 2026-11-12); latest stable **v1.8.0** (2026-06-19).
- **Why not pulled:** the v1.8.0 release ships **only macOS (.pkg, ~110 MB) and Windows (.exe, ~60 MB)** assets — **no Linux binary** is published. There is nothing to vendor for this Linux pipeline. The Linux-carrying fork, **Tahoma2D 1.6.3, is already pinned** in the repo toolchain (see above) and is the correct install for this box.
- **Pull-back path (exact):** release page https://github.com/opentoonz/opentoonz/releases/tag/v1.8.0 — Linux users build from source from that tag, or use Tahoma2D.
- **Licence:** BSD-3-Clause (OpenToonz is BSD-licensed; GitHub API returns NOASSERTION for the repo licence field, but the project licence is BSD-3-Clause).
- **Price:** free. No paid component involved.

### DragonBones — evaluated, NOT applicable to a Blender 2D pipeline

- **What it is:** free open-source 2D skeletal animation system by Egret Technology — an editor (DragonBones Pro) plus runtimes for JavaScript/TypeScript/C++/Unity/Cocos/Egret. Verified live: `DragonBones/DragonBonesCPP` (MIT, pushed 2025-07-04).
- **Why not pulled (one line):** it is a **game-engine runtime** with no Blender add-on and no Blender import/export — its animations play in game engines, not in the Blender puppet pipeline, so it adds nothing the COA Tools 2 + Grease Pencil + Rigby2D set does not already cover.
- **Pull-back path if a game-engine export is ever wanted:** https://github.com/dragonbones/DragonBones (MIT).
- **Price:** free. No paid component involved.

### Nothing paid was encountered

No tool in this category asked for payment, an account, or a subscription.
There is no paid item to list a free equivalent for. (For reference: the
commercial tool this category replaces is Spine — COA Tools 2 + Rigby2D are
the free equivalents already pulled above.)

## File inventory (this lane's files only)

| File | Size | sha256 |
|---|---|---|
| `coa_tools2-v2.3.0.zip` | 213,171 | `5719aa99d7257ddd931979371459a6221cb9e651dc434f7863b833a31deae66d` |
| `coa_tools2-v2.3.0-Krita.zip` | 3,516 | `c986850d596f78fa176ee75e815f8ef6e53a5687a231f12f32797de442712cb2` |
| `Rigby2D_0.5.1_amd64.AppImage` | 96,979,448 | `27afa7de71a43e2fe45f27e605176a62b9a559db4b7f5f00f3a105870bdbd6ee` |
| `rigby2d-0.5.1-SHA256SUMS.txt` | 2,541 | `82cc020927571e06ade69330a76f2942bda1f73ed5946609cc801685fdd667ab` |
| `bluik-main.tar.gz` | 10,725,143 | `68a591d402c123c83857b7ece9cb5d142f126794aeffc2a942b48edbcb1ee1d6` |
| `GREASE-PENCIL-SETUP.md` | ~9.7 KB | (doc, written by this lane) |
| `MANIFEST.md` | (this file) | — |
| **Total** | **107,923,819 (~103 MiB)** | |

## Notes / caveats for the parent

1. **Unexpected directories in this category dir, NOT created by this lane:**
   `coa-tools2/`, `gp-tween/`, `grease-pencil-tools/`, `rhubarb-lip-sync/`,
   `rhubarb-lipsync-ng/`, `sakugagp/` appeared in
   `cat1-2d-rig/` between 17:11–17:19 while this lane was working (this
   lane's own downloads landed 17:12–17:17). This lane did **not** create,
   modify, verify, or delete them, and they are **not** covered by this
   manifest. They look like another lane's work landing in the wrong
   category dir — worth checking with the parent before anyone deletes or
   claims them. Total dir size is ~255 MB; this lane's files are ~103 MiB
   of that.
2. **COA Tools 2 release zip ships without a LICENSE file inside** — licence
   recorded as GPL-3.0-or-later from `blender_manifest.toml` + the repo
   LICENSE. If the rig lanes re-package it, copy the repo LICENSE in.
3. **Bluik `bl_info` says blender (3,0,0)** but that is its minimum-version
   field; the readme requires **Blender 4.2+**, which matches the 5.2.0
   install of record. No Blender 5.x incompatibility was found in the
   source, but the rig lanes should smoke-test install on 5.2.0 before
   relying on it (no Blender binary exists on this VM, so this lane could
   not run that test).
4. **Rigby2D AppImage was hash-verified but not executed** (no GUI on this
   VM). First run should be on a machine with a display.
5. No Blender binary exists on this VM, so no add-on was installed or
   loaded here — verification is static only (`bl_info`, manifest,
   `py_compile`, archive listing, publisher digests).
