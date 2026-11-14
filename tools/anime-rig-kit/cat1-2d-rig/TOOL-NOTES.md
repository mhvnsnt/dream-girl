# Category 1 — 2D Anime Rigging / Animation in Blender — TOOL NOTES

Pulled: **2026-11-14** · Target: **Blender 5.2.4 LTS** (verified real: 5.2 LTS, released 14 Jul 2026; 5.2.4 maintenance release 09 Nov 2026, 37 fixes; Blender 5.3 released 10 Nov 2026 — 5.2.4 is the pinned target, not the newest)
Download dir: `~/workspace/_anime-rig-pullin-20261114/downloads/cat1-2d-rig/`
Rule followed: FREE only, no card, no payment, no card-gated sign-up. Licence never gates use — source URL + licence logged honestly per item.
No Blender was run for this pull (RAM-tight VM; parent does all Blender proofs sequentially). Nothing was written into the dream-girl repo clone.

## Already covered in the dream-girl repo — VERIFIED, not re-derived

- **Tahoma2D (OpenToonz fork)** — branch `tools/tahoma2d` exists in `~/workspace/dream-girl` (local + `origin/tools/tahoma2d`). Verified contents: `tools/tahoma2d/README.md`, `HOW-TO-FOR-LANES.md`, `PIPELINE-RESEARCH.md`, `PIPELINE-ROUTING.md`, `PIPELINE-DURABILITY.md`, `WORKFLOW.md`, `FORMAT_NOTES-opentoonz-mcp.md`, `build_scene.py`, `dreamgirl-project/` with drawings (e.g. `ozzie_a.0001.png`). Already wired; nothing downloaded for it here.
- **Harmony cutout method** — branch `method/harmony-cutout` exists (`origin/method/harmony-cutout`). Verified contents: cutout designs under `designs/` (`cutout-tammy`, `cutout-janae`, `cutout-quezada`, `cutout-ozzie`, `cutout-terico`, `cutout-montray`, `cutout-boochie`, incl. v2 variants) + showcase builders. NOTE, precisely: no file on that branch is named "harmony" — the Harmony Linux toolchain docs live on the `industry-pullin` branch (`docs/production/HARMONY-LINUX.md`, `toolchain/harmony/` with `fetch_harmony.sh`, `install_harmony_linux.sh`, `harmony_doctor.sh`, `SHA256SUMS`). Harmony itself is PAID (Toon Boom) — the repo holds the method/toolchain docs, not the software. Nothing downloaded for it here.

## Downloaded tools

### 1. COA Tools 2 — v2.3.0 (the cutout-puppet rigger; TOP PICK for this category)
- **What it does:** 2D cutout animation suite for Blender — import layered PSD/Krita/GIMP art as separate pieces, auto-generate meshes, build bone rigs with IK, sprite swapping (mouth/eye libraries via sprite actions), weight painting, JSON export (incl. Godot). This is the free equivalent of Spine/Spriter inside Blender, and the direct wire-in for the Dream Girl FLA-piece workflow (cut pieces → bones → puppet). Directly serves the bar: Quezada point + head tilt, Ozzie mouth opening — bones on real character pieces, not orbs/cubes.
- **Source:** https://github.com/Aodaruma/coa_tools2 (maintained fork of the original https://github.com/ndee85/coa_tools by Andreas Esau)
- **Version downloaded:** v2.3.0, released 2026-06-23. Release notes: "Blender 5.x compatibility" fixes (edit mesh/weights, IK tools, automesh, sprite action switching stabilised, JSON export restored). README: "tested with Blender 5.1".
- **Licence:** GPL-3.0-or-later (verified in `coa_tools2/blender_manifest.toml` inside the zip).
- **Blender compatibility:** manifest `blender_version_min = 4.2.0`; `bl_info` blender `(5, 0, 0)`. **Blender 5.2 is NOT explicitly stated anywhere** — 5.1-tested is the newest claim. Needs a Blender proof on 5.2.4 before it is trusted for production (see Proof decisions).
- **Files:** `coa-tools2/coa_tools2.zip` (213,171 bytes; sha256 `5719aa99d7257ddd931979371459a6221cb9e651dc434f7863b833a31deae66d`) + exporters `coa-tools2/GIMP.zip`, `coa-tools2/Krita.zip`, `coa-tools2/Photoshop.zip`, `coa-tools2/Godot.zip`. (Krita exporter matters most: the lanes already cut pieces in Krita.)
- **Install:** Blender 5.2.4 → Edit → Preferences → Extensions → Install from Disk → pick `coa_tools2.zip` (do NOT unzip) → enable "COA Tools2" → panel appears in 3D Viewport Tools sidebar ("Cutout Animation Tools"). Exporter zips go into Krita/GIMP/Photoshop/Godot per their own READMEs (Krita: install as a Krita docker/plugin; Photoshop: JSX script).
- **Why this fork, not the original:** original `ndee85/coa_tools` last release v2.0.0 (2019-08-15, no assets), last commit 2024-05-02, `bl_info` version 3.0.0 / Blender 4.0.0 only. The Aodaruma fork (`coa_tools2`) is the actively maintained line (pushed 2026-09-08; releases v2.2.0 → v2.3.0 across Mar–Jun 2026) and the one the 2026 guides mean by "COA Tools 2". The iapetos45 fork is dead (last push 2022-11-16, no releases).

### 2. Rhubarb Lip Sync — v1.14.0, Linux (the phoneme engine)
- **What it does:** Command-line tool: audio (WAV) + optional dialogue text → timed mouth-shape cues (9 visemes A–H + X). The engine underneath every free Blender lip-sync add-on. For Dream Girl talking scenes: run on dialogue audio, get mouth-cue timing, drive the COA Tools sprite mouth library or Grease Pencil mouth layers.
- **Source:** https://github.com/DanielSWolf/rhubarb-lip-sync (releases)
- **Version downloaded:** v1.14.0, published 2025-04-03 (latest release).
- **Licence:** MIT (verified in `LICENSE.md` in the repo: "Rhubarb Lip Sync is released under the MIT license… you can use Rhubarb Lip Sync in almost any way you want, including… commercial software"; lip-sync data produced from your audio belongs to you).
- **Blender compatibility:** N/A — standalone CLI binary, no Blender dependency. Works with any Blender version; the Blender add-ons below call it.
- **Files:** `rhubarb-lip-sync/Rhubarb-Lip-Sync-1.14.0-Linux.zip` (87,225,003 bytes; sha256 `a9a9074862cff47b2d59b8bf399a678a3b0b74f9452ad6ad94cb292913dd8667`). Contains the `rhubarb` binary + PocketSphinx acoustic model (`res/sphinx/`).
- **Install:** unzip anywhere, run `./rhubarb --help`. No Blender install step; point the Blender add-on (below) at this binary in its preferences if you want the newest engine instead of the bundled one.

### 3. Rhubarb Lipsync NG — v1.8.2, Linux (Blender add-on wrapping Rhubarb; TOP PICK for lip-sync)
- **What it does:** Blender add-on that runs Rhubarb on a sound strip and bakes mouth-shape keyframes onto a pose library / shape keys / Grease Pencil Time Offset modifier. Explicitly supports 2D characters: "Use this addon to directly animate a time offset modifier" on a Grease Pencil mouth object, or animate a custom property on an object/bone. This is the piece that turns Ozzie's mouth-opening + ooze talking scene from manual keyframing into audio-driven keys.
- **Source:** https://github.com/Premik/blender_rhubarb_lipsync_ng
- **Version downloaded:** v1.8.2, published 2026-11-11 (3 days before this pull; tag `support-1.8.2`). Latest release; actively maintained.
- **Licence:** MIT (verified in `blender_manifest.toml`: `license = ["SPDX:MIT"]`; repo API also MIT).
- **Blender compatibility:** manifest `blender_version_min = 3.3.0`; install as a Blender 4.2+ **extension** (drag-and-drop the zip into Blender). The repo's own test table lists **Blender 5.2.0 LTS: 71 tests, 67 passed, 0 failed** (plus 5.1.0, 5.0.1, 4.5.5, 4.4.3, 4.3.2, 4.2.16 all passing) — the only tool in this pull with an explicit 5.2 pass. **5.2.4 itself is untested by the author; proof still owed, but this is the lowest-risk item here.**
- **Files:** `rhubarb-lipsync-ng/rhubarb_lipsync_ng-Linux-1.8.2.zip` (71,247,160 bytes; sha256 `c9fa7b0509912e243e84e5f3d47f919bc3747b880fb8377d2323da6077cf0b31`). **Bundles its own Rhubarb binary** (`rhubarb_lipsync/bin/rhubarb`, 7.3 MB, dated 2022-12-30) + acoustic models — so the add-on works out of the box with no separate Rhubarb install. NOTE: the bundled binary is old (2022); the standalone 1.14.0 binary above is newer — the add-on preferences let you point at a different Rhubarb executable, so prefer 1.14.0 for new work and keep the bundled one as fallback.
- **Install:** Blender 5.2.4 → Edit → Preferences → Extensions → Install from Disk → pick the zip → enable "Rhubarb Lipsync NG" → panel in 3D Viewport sidebar. Then: build a mouth pose library (one Grease Pencil layer or shape key per viseme A–H/X), select the sound strip, run Capture. Docs: `rhubarb-lipsync-docs-1.8.zip` is a separate asset on the v1.8.1 release (not downloaded; README + Superhive docs page cover install: https://superhivemarket.com/products/rhubarb-lipsync-ng/docs).
- **Also noted:** the same author sells "Rhubarb Lipsync NG" on Superhive/Blender Market for $12 — the GitHub release is the same add-on, free. Do not buy it; the GitHub zip is the free source.

### 4. SakugaGP — 7 add-ons, Blender 5.0 builds (Grease Pencil workflow kit)
- **What it does:** Collection of free Grease Pencil add-ons by 2D animator Sadewoo/Spikysaurus, made for anime-style 2D work in Blender. Relevant pieces: **Manager** (object manager, layer order front/back, quick opacity, freeze frames — the Shift-&-Trace / tap-wari hold workflow), **Camera** (camera mirror/rotation without leaving Draw Mode, import animation template + overscan), **Exporter** (render keyframes/cels only, export `.xdts` timesheet data, copy commands for Auto-Sheet), **ExtraTools** (GP object/material helpers), **Extras** (text into GP, camera outline), **BrushSizes** (Krita/CSP-style brush-size palette), **Stamps** (stamp/pose library helpers). Requirement stated on the project page: **Blender v5.x**.
- **Source:** https://github.com/spikysaurus/SakugaGP (project page https://spikysaurus.github.io/pages/SakugaGP/index.html)
- **Versions downloaded** (from `_releases/latest` on master, pushed 2026-07-21): `SakugaGP_BrushSizes_5.0-v2.zip`, `SakugaGP_Camera_5.0-v1.1.zip`, `SakugaGP_Exporter_5.0-v2.1.zip`, `SakugaGP_ExtraTools_5.0-v1.zip`, `SakugaGP_Extras_5.0-v1.2.zip`, `SakugaGP_Manager_5.0-v1.1.zip`, `SakugaGP_Stamps_5.0-v2.1.zip` — all in `sakugagp/`, all verified real Zip archives. SHA-256s: BrushSizes `88f44ed5…`, Camera `35649803…`, Exporter `83aa6062…`, ExtraTools `0329173d…`, Extras `309e0e10…`, Manager `c94aa057…`, Stamps `27dfd566…` (full hashes in the shell record; recompute with `sha256sum sakugagp/*`).
- **Licence:** GPL-3.0 (repo `LICENSE`, API confirms GPL-3.0).
- **Blender compatibility:** site says Blender v5.x; spot-checked `SakugaGP_Manager` `bl_info` blender `(5, 0, 0)`. **5.2 not explicitly stated per-addon** — proof needed, but these are small pure-Python add-ons on the 5.x line, lowest risk after Rhubarb NG.
- **Install:** Blender → Edit → Preferences → Extensions → Install from Disk → one zip at a time (or drag-and-drop each zip into Blender). The author says: uninstall old versions first before installing new ones; Gumroad download is the same files but gives email update notifications — no account needed for the GitHub zips used here.

### 5. GP Tween — v2.4.0 (Grease Pencil inbetweening via Geometry Nodes)
- **What it does:** Generates interpolated frames between two Grease Pencil keyframes, per layer, using Geometry Nodes; non-destructive (creates a separate stroke for the inbetween), with a bake command to commit inbetweens as keyframes. Built for exactly the "fill in ALL inbetween frames" work the show needs.
- **Source:** https://extensions.blender.org/add-ons/gp-tween/ (Blender Extensions platform; author cosmosmythos, https://cosmosmythos.gumroad.com/)
- **Version downloaded:** v2.4.0. File `gp-tween/add-on-gp-tween-v2.4.0.zip` (169,988 bytes; sha256 `c5990e9a2ae583535ea2179e225effa84ea7e11a8870cd3c390dc75773116e25` — **matches the sha256 in the official extensions download URL**, integrity confirmed).
- **Licence:** SPDX GPL-3.0-or-later (verified in `blender_manifest.toml` inside the zip).
- **Blender compatibility:** manifest `blender_version_min = 4.3.0` (Grease Pencil v3 era). **5.2 not explicitly stated** — proof needed.
- **Install:** Blender → Edit → Preferences → Extensions → Install from Disk → pick the zip → enable "GP Tween (c)".
- **⚠️ OWNER-RULE FLAG — READ BEFORE USING:** this tool **interpolates** between keyframes. The owner's standing rule (2026-11-11) bans ghostly AI frame interpolation — no warping, smearing, melting, double images — and orders TikTok tweening-trend style instead: clean solid drawings moving on a tween curve with squash/stretch and overshoot, each inbetween a clean solid drawing at a point on the curve, never a blend of two keys. GP Tween interpolates **vector Grease Pencil strokes** (not pixels), so its output is geometrically clean rather than a smeared pixel blend — but it is still interpolation between two keys, not hand-placed solid drawings. **Do not treat it as compliant by default.** Proof decision for the parent: run it on a real cut (e.g. Quezada head tilt), own-eyes check every generated inbetween for warp/smear, and let the owner judge whether the output reads as clean tween drawings or as banned interpolation. If it fails the eye test, it stays a pre-viz/blocking aid only and the inbetweens get drawn clean. Downloaded because it is free, directly relevant, and the only way to settle the question is to test it — not as an endorsement.

### 6. Grease Pencil Tools — v2.3.1 (the essential GP drawing toolkit)
- **What it does:** Box Deform (`Ctrl+T` lattice deform of strokes, can apply across all keyframes), Rotate Canvas, Timeline Scrub, straight-stroke and layer tools. Formerly a bundled Blender add-on (Blender 4.1), now on Extensions. This is the drawing-side companion to SakugaGP: rotating the canvas and box-deforming strokes is how hand-drawn mouth/eye/expression variants get shaped to match the approved likeness.
- **Source:** https://extensions.blender.org/add-ons/grease-pencil-tools/ (author Samuel Bernou; code https://github.com/Pullusb/greasepencil_tools)
- **Version downloaded:** v2.3.1, 24 Oct 2026. File `grease-pencil-tools/add-on-grease-pencil-tools-v2.3.1.zip` (52,610 bytes; sha256 `25a5f385fa123ecf0b85129232f051c2f8a7b4030169f111c01f363e0ed0c08b` — **matches the sha256 in the official extensions download URL**, integrity confirmed).
- **Licence:** SPDX GPL-3.0-or-later (verified in `blender_manifest.toml`).
- **Blender compatibility:** manifest `blender_version_min = 4.3.0`. **5.2 not explicitly stated** — proof needed. (Note: Blender 5.3 release notes add native canvas roll/flip in Draw Mode — on 5.2.4 this add-on is still the way to get it.)
- **Install:** Blender → Edit → Preferences → Extensions → Install from Disk → pick the zip → enable "Grease Pencil Tools".

## Built-in (no download) — Blender 5.2.4 itself

- **Grease Pencil (v3, rewritten in Blender 4.3):** the 2D drawing/animation surface. 2D Animation template on the splash screen; layers, onion skinning, Time Offset modifier (the mouth-swap mechanism Rhubarb NG drives — set it to Fixed Frame and keyframe the frame number per viseme), modifiers, and full 2D-in-3D layering. This is what the Dream Girl cutout/GP hybrid rigs draw on. Free, GPL, ships with Blender — no download, no install.
- **Rigify (bundled add-on, ships with Blender):** humanoid auto-rig generator (metarig → generated control rig with IK/FK). **Honest scope note:** Rigify is a 3D character rigger, NOT a 2D puppet rigger — it does not build cutout-puppet rigs and is not a substitute for COA Tools. Its value here is narrow: the armature/IK/constraint/bone-shape system it exercises is the same system COA Tools builds on, and its generated rigs are a reference for clean control-rig structure. Enable in Preferences → Add-ons → "Rigify". Do not present it as the 2D rigging solution.
- **Import Images as Planes (bundled add-on, ships with Blender):** imports image files as textured planes — the quick path for bringing cut FLA pieces into Blender as puppet parts before COA Tools meshes them. Enable in Preferences → Add-ons → "Import Images as Planes".

## NOT pulled in (evaluated, with reason)

- **Original COA Tools (`ndee85/coa_tools`)** — superseded by the Aodaruma fork above (2019 release, Blender 4.0 only). Not downloaded.
- **scaredyfish `blender-rhubarb-lipsync` v3.0.2 (2021)** — the old Rhubarb Blender add-on; superseded by Premik's NG fork (1.8.2, 2026-11-11). Not downloaded.
- **Papagayo-NG (`morevnaproject/papagayo-ng`)** — free lip-sync (type words, drag phonemes onto waveform). Last release v1.4.0 (2017-01-16), Windows-only binaries, no Linux release, last push 2023-04-25. Rhubarb NG covers the same job automatically from audio and is actively maintained. Not downloaded.
- **Paid references — NOT pulled, noted only as what the free tools replace:** Spine 2D (paid; replaced by COA Tools 2), Toon Boom Harmony (paid; method docs already in repo, software not pulled), ToonSquid (paid iPad app), Cartoon Animator 5 / Reallusion (paid), Moho (paid), LipKit (paid Gumroad add-on wrapping Rhubarb), LipSync Studio (paid $9.99, wraps Rhubarb), Rhubarb Lipsync NG on Superhive ($12 — same add-on as the free GitHub release above, do not buy), Puppet Studio ($21, 3D-focused, beta), Grease Pencil Into Mesh Animations ($2, Superhive).

## Blender 5.2.4 compatibility summary (what is / is not stated)

| Tool | Version | Stated Blender support | 5.2.4? |
|---|---|---|---|
| COA Tools 2 (Aodaruma) | 2.3.0 | min 4.2.0; tested 5.1 | NOT explicitly stated — proof needed |
| Rhubarb Lip Sync (CLI) | 1.14.0 | N/A (standalone) | Yes — no Blender dependency |
| Rhubarb Lipsync NG | 1.8.2 | min 3.3.0; author tests pass on 5.2.0 LTS | Almost — 5.2.0 tested, 5.2.4 untested; proof still owed |
| SakugaGP (7 add-ons) | 5.0 builds | Blender v5.x | NOT explicitly stated per-addon — proof needed |
| GP Tween | 2.4.0 | min 4.3.0 | NOT explicitly stated — proof needed |
| Grease Pencil Tools | 2.3.1 | min 4.3.0 | NOT explicitly stated — proof needed |
| Built-in Grease Pencil / Rigify / Import Images as Planes | Blender 5.2.4 | Ships with 5.2.4 | Yes |

## Proof decisions needed (for the parent — Blender proofs are the parent's, sequential)

1. **COA Tools 2 on 5.2.4** — install `coa_tools2.zip`, build a minimal puppet from two real cut pieces, confirm the add-on registers, automesh + bones + sprite swap work, no Python errors on 5.2.4. If it fails, fall back to Blender 5.1 for the COA step or patch per the fork's issue tracker — do not silently hand-tool a replacement rigger.
2. **Rhubarb NG 1.8.2 on 5.2.4** — install, run on a real dialogue clip with a GP mouth Time Offset setup; confirm the bundled binary runs on this Linux and keys bake. Prefer pointing it at the standalone Rhubarb 1.14.0 binary (newer engine) and compare outputs.
3. **GP Tween vs the no-interpolation rule** — generate inbetweens for a real head-tilt / point move, own-eyes check every frame for warp/smear; owner judges. Do not ship its output as finished inbetweens until that gate passes.
4. **SakugaGP + Grease Pencil Tools on 5.2.4** — install all, confirm each registers on 5.2.4 (small pure-Python add-ons; expect pass, verify anyway).
5. **Version note:** Blender 5.3 is out (10 Nov 2026). Nothing here requires it; stay on the pinned 5.2.4 LTS unless the parent moves the target.

## Workspace note

The download dir is shared with sibling lanes: at pull time it already contained other lanes' files (`Rigby2D_0.5.1_amd64.AppImage`, `bluik-main.tar.gz`, `_verify/`, and top-level `coa_tools2-v2.3.0.zip` / `coa_tools2-v2.3.0-Krita.zip` duplicates). Those were left untouched. This lane's files are the six subfolders above (`coa-tools2/`, `rhubarb-lip-sync/`, `rhubarb-lipsync-ng/`, `sakugagp/`, `gp-tween/`, `grease-pencil-tools/`) plus this notes file. Total of this lane's downloads: ~152 MB (mostly the two Rhubarb zips: 87 MB + 71 MB, which are acoustic models, not code).
