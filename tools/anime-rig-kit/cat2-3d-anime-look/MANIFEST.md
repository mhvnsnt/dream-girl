# Category 2 — 3D Anime Look: MANIFEST

**Category:** 3D anime look — rigs that look 2D (toon/cel shading, outlines/line art,
anime face rendering) in Blender.
**Pulled:** 2026-11-14. **Checked against:** GitHub API + extensions.blender.org API,
both live on 2026-11-14.
**My downloads total:** 6,747,171 bytes (~6.4 MiB) — well under the 1 GB cap.
**Verification (all items):** zips extracted and listed; LICENSE files read;
`bl_info` / `blender_manifest.toml` checked; `python3 -m py_compile` passed on
**every** Python file (VRM 143 + 143, Paper 11, Mixamo 21, MMD 81, EL4CTEO 2).
The three extensions-platform zips' sha256 **exactly match** the platform's published
`archive_hash`. VRM zips' sizes exactly match the GitHub release asset sizes.

> **NOTE — sibling directories in this folder are NOT mine.** While I worked, another
> agent wrote `malt/`, `kirapaint/`, `mochitoon/`, `painterly-25d/`, `senga-sketch/`,
> `blender-stylized-npr-skill/`, `goo-engine/`, `built-in-lineart-shader-rgb-rigify/`,
> `pd-toon-kit-lite/` into this same category dir (timestamps 17:11–17:22, overlapping
> my run). I did NOT create, verify, or touch them, and they are NOT part of my
> delivery below. In particular the `malt/` zips there were pulled by that other agent,
> not by me — my Malt decision (stalled, NOT-PULLED) stands in the NOT-PULLED section.
> Parent: please sort out the directory collision; I left the sibling files alone.

## PULLED

### 1. Paper Anime Render Helper — v2.5.0

| Field | Value |
|---|---|
| What it does | One-click anime shading: toon/cel materials, outlines, highlights, glow (compositor), cartoon skybox (new in 2.5.0). Built for 2D-cartoon / MMD rendering. |
| Version | **2.5.0** (2026-08-06) |
| Source URL | https://extensions.blender.org/add-ons/paperzhu-animehelper-extension/ |
| Licence | **GPL-3.0-or-later** (LICENSE file inside zip; manifest `SPDX:GPL-3.0-or-later`, copyright 2026 Paper Zhu) |
| File | `add-on-paperzhu-animehelper-extension-v2.5.0.zip` |
| Size | 2,459,367 bytes (2.4 MB) |
| SHA-256 | `3af62b72e6afdccfef150eff3b591d40cbb0d3b11e4c99beeb697dde9db59377` (= extensions platform `archive_hash`) |
| Blender | 4.2.0+ (manifest `blender_version_min` 4.2.0; v2.4.0 notes say one package supports 4.2 LTS and later, incl. 5.x) |
| Contents verified | 16 files, 11 .py, all compile; manifest v2.5.0, maintainer `paperzhu` |
| Install (4.2+/5.x) | Edit → Preferences → Get Extensions → ⋮ menu → Install from Disk → pick the zip. Panel in the 3D Viewport sidebar. Tutorial: Bilibili BV1YaPYz5EDX. |
| Dream Girl lanes | **All three** — primary one-click anime look for `quezada-rig-blender`, `quezada-stand-blender-v2`, `tammy-rig-v4-fix` (face + body cel shading, outlines, glow). |

### 2. VRM Add-on for Blender — v4.10.5 (two zips, same release)

| Field | Value |
|---|---|
| What it does | VRM import / export / editing for Blender, incl. VRM Humanoid bone mapping, MToon shader setup, spring bones, expressions. The bridge between VRoid/VRM anime models and Blender rigs. |
| Version | **v4.10.5** (released 2026-11-11) |
| Source URL | https://github.com/saturday06/VRM-Addon-for-Blender (note the repo name: `VRM-Addon-for-Blender`, NOT `VRM-Add-on-for-Blender` — the hyphenated name 404s) |
| Licence | **MIT OR GPL-3.0-or-later** (dual; LICENSE files for both options inside the zip; manifest lists both SPDX ids) |
| Files | `VRM_Addon_for_Blender-4_10_5.zip` (legacy add-on) + `VRM_Addon_for_Blender-Extension-4_10_5.zip` (extension) |
| Size | Legacy 1,652,505 bytes; Extension 1,649,936 bytes |
| SHA-256 | Legacy `f305700eac4d48340c2845cdcad18964335760e4df4171a8f734daa4502a9479`; Extension `5f0dd6a277f33961cc453ca401d36ae99272f6bcd06994e8c375d2b922b44bf1` (= extensions platform `archive_hash` for id `vrm` v4.10.5) |
| Blender | Legacy: `bl_info` blender (2,93,0), no version gate — works 2.93–5.x. Extension: manifest min 4.2.0, max **5.4.0** (exclusive bound — covers 5.3, stops before 5.4). v4.10.5 changelog: "support blender 5.3". |
| Contents verified | 180 / 177 files, 143 .py each, all compile; `bl_info` name "VRM format", version (4,10,5), author saturday06, iCyP |
| Install | Extension zip (4.2+): Get Extensions → Install from Disk. Legacy zip (any 4.x/5.x, incl. 5.3 alpha edge cases): Preferences → Add-ons → Install… → enable "VRM format" (File → Import-Export). Use the legacy zip if the extension manifest ever refuses a new Blender version. |
| Dream Girl lanes | `tammy-rig-v4-fix` + `quezada-rig-blender` — MToon anime materials on the rigs; export characters as VRM for VTuber/preview use; import VRoid reference bodies. |

### 3. MMD Tools — v4.5.14 (extensions-platform build)

| Field | Value |
|---|---|
| What it does | Import/export MMD models (PMX/PMD) and motions (VMD/VPD), MMD materials, morphs, rigid bodies/physics, camera. The standard route for bringing MMD anime models and dance/motion data into Blender. |
| Version | **4.5.14** (extensions platform; maintainer "MMD") |
| Source URL | https://github.com/powroupi/blender_mmd_tools (GPL-3.0, updated 2026-11-12, default branch `dev_test`) and https://extensions.blender.org/add-ons/mmd-tools/ |
| Licence | **GPL-3.0-or-later** (LICENSE file inside zip; manifest `SPDX:GPL-3.0-or-later`) |
| File | `add-on-mmd-tools-v4.5.14.zip` |
| Size | 803,729 bytes (788 KB) |
| SHA-256 | `ed3b78184ae9862be0df04e2e147803d011ad067edd8c31029c92fb719e19a6f` (= extensions platform `archive_hash`) |
| Blender | 4.2.0+ (manifest `blender_version_min` 4.2.0) |
| Contents verified | 97 files, 81 .py, all compile; manifest v4.5.14; bundles wheel `opencc_python_reimplemented-0.1.7` |
| ⚠️ Versioning note | The GitHub repo has **NO GitHub Releases at all** (releases list is empty as of 2026-11-14) and its git tags top out at v0.7.2 — a different versioning line. The extensions-platform build (4.5.14) is the current distribution; that is what was pulled. |
| Install (4.2+/5.x) | Get Extensions → Install from Disk → pick the zip. Then File → Import → MMD (.pmx/.pmd/.vmd/.vpd). |
| Dream Girl lanes | `quezada-rig-blender` + `tammy-rig-v4-fix` — import MMD reference models/motions for pose and dance reference; pairs with the VRM add-on for the PMX → VRM route. |

### 4. Mixamo Rig (community) — v1.2.3

| Field | Value |
|---|---|
| What it does | One-click IK control rig on a Mixamo FBX skeleton, plus baking animation in and out of the control rig. Community continuation of Adobe's official Mixamo Blender add-on (which stopped at Blender 3.6). |
| Version | **1.2.3** (2026-10-29; verified on Blender 5.1.2 and 5.2.2 per changelog) |
| Source URL | https://extensions.blender.org/add-ons/mixamo-rig/ ; upstream repo https://github.com/tdw46/mixamo_blender4-main (per manifest website) |
| Licence | **GPL-3.0-or-later** (manifest `SPDX:GPL-3.0-or-later`; copyright 2024 Adobe, Tyler Walker / 2021 Adobe). ⚠️ No LICENSE file is bundled inside the zip itself — licence is declared in `blender_manifest.toml` only. |
| File | `add-on-mixamo-rig-v1.2.3.zip` |
| Size | 181,634 bytes (180 KB) |
| SHA-256 | `d90741d604fb85099aa84d82d9271f487f722d764b5962100174e6b333b0dc30` (= extensions platform `archive_hash`) |
| Blender | 4.2.0 – **5.5.999** (manifest min 4.2.0, max 5.5.999); ~69,700 downloads on the platform |
| Contents verified | 24 files, 21 .py, all compile; manifest v1.2.3, maintainer tyler.tofu / BeyondDev (Tyler Walker) |
| Install (4.2+/5.x) | Get Extensions → Install from Disk → pick the zip. Import a Mixamo FBX, select the armature, run the Mixamo Rig panel to generate the control rig. Note: Mixamo's auto-rigger itself is online-only and needs a free Adobe ID; the add-on is only the Blender side. |
| Dream Girl lanes | `quezada-rig-blender` — if any Quezada motion comes from Mixamo clips, this is the control rig + bake path. Not needed if the lane stays on hand-keyed / mocap retargets. |

### 5. EL4CTEO blender-skills — `toon_setup.py` + `_bpyx.py` + SKILL.md (MIT)

| Field | Value |
|---|---|
| What it does | Reversible toon/cel look script: banded shading, shadow tint, rim, hard specular, **inverted-hull outlines**, smoothed outline normals, optional Line Art (Grease Pencil) pass. `--lighting key` (N.L vs one sun, works Cycles + Eevee) or `--lighting scene` (Eevee Shader to RGB). `--remove` restores materials/modifiers/view transform. |
| Version / commit | Repo `EL4CTEO/blender-skills`, branch `main`, MIT, **updated 2026-11-14** (live the day of the pull). Files pulled from `main` on 2026-11-14. |
| Source URL | https://github.com/EL4CTEO/blender-skills — script at `skills/blender-stylized-npr/scripts/toon_setup.py`, skill doc at `skills/blender-stylized-npr/SKILL.md` |
| Licence | **MIT** (LICENSE file pulled; "Copyright (c) 2026 EL4CTEO") |
| Files | `el4cteo-blender-skills/toon_setup.py` (17,108 bytes, sha256 `17b311952b856a4c252b592373b43459f6dedab3deed7f48ca70ca7a6f26e1d9`); `el4cteo-blender-skills/_bpyx.py` (4,524 bytes, sha256 `90f44d70198b199cd922e4e57f7e55c56a3041d3a498ef7d444b019f9795d2ff` — **required dependency**, imported by `toon_setup.py`); `el4cteo-blender-skills/SKILL.md` (5,843 bytes, sha256 `78042e1fbfc1e095767e6c84657668c6e051014ab544d595e12016451e8746dd`); `el4cteo-blender-skills/LICENSE` (1,064 bytes, sha256 `d81d0037e3a29a01ccfefaae420d5ba73e905cabf3995700e9075c7205c06cc5`) |
| Blender | **5.2 LTS+** (per `_bpyx.py` docstring: "Blender 5.2 LTS+, verified on 5.3"). NOT a 4.x script — do not run it on 4.x. |
| Contents verified | Both .py files compile; `toon_setup.py` usage block read (bands 2\|3, shadow-tint, threshold, softness, rim, spec, outline 0.004 default, outline-group, smooth-normals, line-art, save). Only the two scripts + skill doc + licence were pulled — NOT the full 6 MB repo zip. |
| Install / run | Copy the whole `el4cteo-blender-skills/` folder (keep `_bpyx.py` beside `toon_setup.py`). Headless: `blender -b file.blend -P toon_setup.py -- --objects Hero [--bands 2\|3] [--outline 0.004] [--rim 0.4] [--line-art] [--save out.blend]`. Or from MCP/Python: `import toon_setup as t; t.run(objects=["Hero"], bands=3, outline=0.004, rim=0.4)`. `--remove` reverses. |
| Dream Girl lanes | **All three** — the scripted, reversible version of the TOON-SETUP.md recipe. Best fit: `tammy-rig-v4-fix` (face bands + rim + hull outline) and `quezada-stand-blender-v2` (Stand light-body bands). Requires Blender 5.2+. |

### 6. Goo Engine — RECORD ONLY (no download)

| Field | Value |
|---|---|
| What it does | DillonGoo Studios' Blender fork for 3D anime: custom Eevee NPR shader nodes (Shader Info splits lighting into Diffuse / Cast Shadows / Self Shadows / Ambient + Half-lambert), Light Groups, Set Depth, Light Info, Screenspace Info, Curvature, SDF nodes, OKLab Color Ramp, Grease Pencil 3.0 features. |
| Version / base | Current build based on **Blender 4.4** (features page, 2026-11-14); branches exist up to `blender-v4.5-release` (last commit 2026-05-18) and `goo-engine-v4.4-release` (2026-09-14) |
| Source URL | https://github.com/dillongoostudios/goo-engine |
| Licence | **GPL-3.0** (Blender fork; README states GPL-3.0) |
| File | **None downloaded** — see `GOO-ENGINE.md` in this folder for the full record (repo URL, licence, base version, build-from-source notes, Patreon binary note, feature list). Do NOT clone the whole fork casually (multi-GB Blender tree). |
| Install | Build from source per Blender's build docs, or Patreon binary (gated — see NOT-PULLED). |
| Dream Girl lanes | `quezada-stand-blender-v2` (Shader Info: separate cast vs self shadows on the Stand light-bodies) and `tammy-rig-v4-fix` (face shadow separation) — IF a lane commits to maintaining a fork build. Note Blender 5.3's new native NPR nodes may already cover this; test stock 5.3 first. |

### 7. Built-in Blender toon setup — NO DOWNLOAD

| Field | Value |
|---|---|
| What it does | Stock-Blender anime look: 2-band cel shader (Diffuse → Shader to RGB → constant ColorRamp), Fresnel rim, hard spec, inverted-hull outline (Solidify), Line Art modifier (Grease Pencil), Freestyle line pass. |
| Version | Blender 4.2 LTS / 4.4 / 4.5 / 5.x (stock) |
| Source URL | Blender Manual: https://docs.blender.org/manual/en/latest/render/shader_nodes/converter/shader_to_rgb.html and https://docs.blender.org/manual/en/latest/grease_pencil/modifiers/generate/line_art.html |
| Licence | GPL-3.0 (Blender itself) |
| File | **`TOON-SETUP.md`** in this folder — the exact node recipe + Line Art + Freestyle setup, grounded in the manual pages fetched 2026-11-14. |
| Install | None — built into Blender. |
| Dream Girl lanes | **All three** — the fallback / baseline every lane can use with zero downloads. |

## NOT-PULLED

### Malt — STALLED (not pulled; evidence below)

- **What:** Free NPR render engine for Blender (fully customisable real-time rendering
  framework, GLSL/Python pipelines, stylised shading models, light groups, line
  rendering). Site: https://malt3d.com — "Free and Open Source. MIT License".
- **Repo:** https://github.com/bnpr/Malt — licence **MIT** (LICENSE: "Copyright (c) 2020-2022
  BNPR, Miguel Pozo and contributors").
- **Why NOT pulled (stalled evidence, all checked 2026-11-14):**
  - Last code commit **2026-03-29** (`b5ba80553d`, "Update required Blender version") — **~7.5 months
    with no commits** while Blender shipped 5.1, 5.2 LTS and 5.3.
  - Both `Release-latest` and `Development-latest` releases published **2026-03-29**; nothing since.
  - Release line caps at Blender 5.0 — a tag literally named **`blender-5.0-last-version`**
    exists. No 5.1 / 5.2 / 5.3 support.
  - Repo is NOT archived and the site is still live, so this is "quiet/stalled", not dead —
    but a Blender-version-pinned render engine 3 versions behind is not a dependency to
    pull for current 4.x/5.x lanes.
- **Free equivalent that covers it:** Paper Anime Render Helper (pulled above) +
  the TOON-SETUP.md Shader-to-RGB recipe + Goo Engine source (record above).
- **If it revives:** release zips are `BlenderMalt-Linux.zip` (~13 MB) /
  `BlenderMalt-Windows.zip` (~9.7 MB) at
  https://github.com/bnpr/Malt/releases/tag/Release-latest — re-check the commit date
  and Blender-version cap before pulling.

### Goo Engine compiled binaries — PATREON-GATED (not bought, not downloaded)

- Source is free (GPL) and recorded above; **pre-built binaries are behind a Patreon
  subscription** (https://www.patreon.com/dillongoo). CG Channel (2023) reported
  £4.50/month — verify the current tier on Patreon; no subscription was bought.
- Free equivalent: build from source (notes in GOO-ENGINE.md), or stock Blender 5.3's
  new native NPR nodes, or the TOON-SETUP.md recipe.

### Pencil+ — PAID (not pulled)

- Commercial NPR/line plug-in for Blender. Paid only; no free download.
- Free equivalent: Paper Anime Render Helper (outlines + toon shading) + Line Art
  modifier + TOON-SETUP.md recipe.

### Style Engine — PAID, ~$24.99 (not pulled)

- Commercial toon-shading add-on (~$24.99 per the brief). Paid only.
- Free equivalent: Paper Anime Render Helper + EL4CTEO `toon_setup.py` (same banded
  shading / rim / outline feature set, scripted and reversible).

### ToonKit — PAID (not pulled)

- Commercial toon-shading toolkit for Blender. Paid only.
- Free equivalent: Goo Engine source (Shader Info node) + TOON-SETUP.md Shader-to-RGB
  recipe + Paper Anime Render Helper.

## Files in this folder (mine)

| File | Bytes | SHA-256 (first 16 chars) |
|---|---|---|
| `VRM_Addon_for_Blender-4_10_5.zip` | 1,652,505 | `f305700eac4d483…` |
| `VRM_Addon_for_Blender-Extension-4_10_5.zip` | 1,649,936 | `5f0dd6a277f33961…` |
| `add-on-paperzhu-animehelper-extension-v2.5.0.zip` | 2,459,367 | `3af62b72e6afdccf…` |
| `add-on-mmd-tools-v4.5.14.zip` | 803,729 | `ed3b78184ae9862b…` |
| `add-on-mixamo-rig-v1.2.3.zip` | 181,634 | `d90741d604fb8509…` |
| `el4cteo-blender-skills/toon_setup.py` | 17,108 | `17b311952b856a4c…` |
| `el4cteo-blender-skills/_bpyx.py` | 4,524 | `90f44d70198b199c…` |
| `el4cteo-blender-skills/SKILL.md` | 5,843 | `78042e1fbfc1e095…` |
| `el4cteo-blender-skills/LICENSE` | 1,064 | `d81d0037e3a29a01…` |
| `GOO-ENGINE.md` (record only) | 5,098 | — |
| `TOON-SETUP.md` (built-in recipe) | 8,722 | — |
| `MANIFEST.md` (this file) | — | — |
| **My downloads total** | **6,747,171** | **~6.4 MiB** |

(Full sha256 values are in the per-tool tables above.)
