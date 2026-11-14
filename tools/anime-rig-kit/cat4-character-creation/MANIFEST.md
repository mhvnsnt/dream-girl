# Category 4 — Anime Character Creation — MANIFEST

**Pulled:** 2026-11-14 (owner order ~10:30 CT, Dream Girl anime rig tool pull-in)
**Category dir:** `~/workspace/_anime-rig-pullin-20261114/downloads/cat4-character-creation/`
**Total category size:** ~765 MB (under the 1 GB cap)
**Scope rule for this category:** these tools supply BASES, BODIES, HAIR SYSTEMS and
METHOD. Dream Girl likeness always comes from OUR approved portraits/sheets —
never from a generator's invented face. Nothing here is a finished character to ship.
Bases are starting points only; skin tone is held as in the real photos; Tammy and
Janae are drawn thick and curvaceous, never slimmed; Quezada's dread tips are
bleached (white / blonde / pink / blue).

---

## 1. MB-Lab — free human + anime base generator for Blender

| Field | Value |
|---|---|
| What it does | Parametric human generator inside Blender: male/female/human/anime base models, morphs (body, face, proportions), expressions, hair systems, face rig, skin materials incl. a UCSS CEL shader for anime models. Bases are starting points — likeness is sculpted/matched to our refs afterwards. |
| Version / commit | **1.8.1** (final MB-Lab release; upstream notes development moved on to Charmorph). Shallow clone of `master`, commit `063bff04e60f3e7c651fda628c30f5d83f3f3078`, 2024-06-08. `.git` stripped after recording the hash. |
| Source URL | https://github.com/animate1978/MB-Lab (releases: https://github.com/animate1978/MB-Lab/releases — tags exist but carry **no assets**, so a shallow clone was the pull path) |
| Licence | Code **GPL-3.0** per `license.txt` ("All python files … released under GNU General Public License 3"); repo also ships `agpl-3.0.txt` (upstream ManuelBastioniLAB lineage). Logged honestly; either way it is free/open. |
| Size | **278 MB** on disk (`mblab-1.8.1/`; `data/` morphs+textures are most of it) |
| SHA-256 | Directory clone — no single-file hash; commit hash above is the identity. |
| Files | `mblab-1.8.1/` (full repo: `__init__.py` + ~30 Python modules + `data/` with `anime_male_base` / `anime_female_base` presets, morphs, expressions, textures) |
| Verified | `bl_info`: name MB-Lab, version (1, 8, 1), `blender` (4, 0, 0), category Characters. `python3 -m compileall` on all 31 Python files: **OK**. Anime base presets confirmed present in `data/presets/` and `data/morphs/`. |
| Install (Blender 4.x) | Requires **Blender 4.0.0+**. Zip the `mblab-1.8.1` folder (or install from a zip of the repo) via Edit > Preferences > Add-ons > Install… > select the zip > enable **MB-Lab**. Panel appears at View3D > Tools > MB-Lab. **Blender 5.x compatibility is NOT confirmed by upstream** — test on 4.x first; 5.x is at-your-own-risk until a lane proves it. |
| Known issues (upstream README) | BVH import buggy; hair presets use old PrincipledHairBSDF (renders wrong); skin colour/bump shift slightly on finalize. |
| Rig lane use | **cast-basebodies coordinator** (primary: male+female anime bases for the whole cast), **tammy-rig-v4-fix** (anime-female base as a proportion check against the v3 body — base only, never the face), **quezada-rig-blender** (anime-male base; dread tips bleached after). |

## 2. Cats Blender Plugin — VRM/VRChat model prep for Blender

| Field | Value |
|---|---|
| What it does | Import/optimise anime models for VRChat/VRM: shape keys, decimation, eye tracking, bone merging/fixing, Unity/VRM export fixes. The standard tool for getting a VRoid/VRM model Blender-ready. |
| Version | **0.19.0** — latest tagged release, published 2021-06-27. Repo master HEAD is 2022-01-25 (`56a4af49de96`); the project is effectively dormant since then. |
| Source URL | https://github.com/absolute-quantum/cats-blender-plugin (release: https://github.com/absolute-quantum/cats-blender-plugin/releases/download/0.19.0/cats-blender-plugin-0-19-0.zip) |
| Licence | **MIT** (`LICENSE`: Copyright (c) 2017 GiveMeAllYourCats) |
| Size | **875,056 bytes** zip (`cats-blender-plugin-0-19-0.zip`); extracted copy `cats-0.19.0-extracted/` is 2.7 MB |
| SHA-256 (zip) | `0fbcd511fc3bbfac2031fdcbdd100318cc4f7c812689efa4f229c1fe36bb24ae` |
| Verified | Zip lists cleanly; `bl_info`: name "Cats Blender Plugin", version (0, 19, 0), `blender` (2, 80, 0). `python3 -m py_compile` on `__init__.py` + `extentions.py`: **OK**. |
| Install (Blender 4.x) | Edit > Preferences > Add-ons > Install… > `cats-blender-plugin-0-19-0.zip` > enable **Cats Blender Plugin**. Panel: View 3D > Tool Shelf > CATS. **CAVEAT: 0.19.0 is a 2021 release (Blender 2.80-era `bl_info`) — it is the latest official release, but a lane must prove it loads and works on Blender 4.x/5.x before relying on it.** If it fails on 4.x, the fallback is the VRM Add-on for Blender (free, VRM Consortium) for import, plus manual decimation/shape-key work. |
| Rig lane use | **cast-basebodies coordinator** (prep VRoid/VRM bases), **quezada-rig-blender** (VRM import cleanup), **tammy-rig-v4-fix** (shape-key/decimation tooling if a VRM route is used). |

## 3. MakeHuman — free open-source standalone human generator

| Field | Value |
|---|---|
| What it does | Standalone app for building parametric realistic humanoids (body shapes, faces, skin, hair, clothes) and exporting FBX/OBJ/DAE/BVH for Blender. Realistic-human bases — useful as proportion/anatomy reference and as a male-body base where MB-Lab's anime base is too stylised. |
| Version / commit | **1.3.0** release lineage (released 2024-05-15). Pulled as a shallow source clone of `master`, commit `a8bc2d54ff0ac92e78ff71431b1023eda42bf482`, 2024-06-26. `.git` stripped after recording the hash. |
| Source URL | https://github.com/makehumancommunity/makehuman (release notes: https://static.makehumancommunity.org/makehuman/releases/releases_130.html) |
| Licence | **AGPL-3.0** code (`LICENSE.CODE.md`); bundled assets **CC0** (`LICENSE.ASSETS.md`); models exported from an official version are **CC0** (licence exception) — so exported bases are free to use in our work. |
| Size | **141 MB** on disk (`makehuman-1.3.0-src/`) |
| SHA-256 | Directory clone — no single-file hash; commit hash above is the identity. |
| Files | `makehuman-1.3.0-src/` (full source: `makehuman/` Python package, `data/`, build scripts) |
| Verified | `python3 -m compileall` on `makehuman/` package: **OK** (one harmless SyntaxWarning about an invalid escape sequence in `skeleton.py`). Licence files read: `LICENSE.md` / `LICENSE.CODE.md` / `LICENSE.ASSETS.md`. |
| Install / run | **Standalone app, NOT a Blender add-on.** Linux has no prebuilt binary from upstream — run from source per the repo README (`python3 makehuman.py`, needs PyQt5 + numpy + OpenGL), or use the MakeHuman PPA on Debian/Ubuntu linked from the official install page: https://static.makehumancommunity.org/makehuman/docs/installing_makehuman.html. Export from MakeHuman as FBX/OBJ, import into Blender. Companion Blender bridge (not pulled here, free): **MPFB / MakeHuman Plugin for Blender** (makehumancommunity/mpfb2) — lets MakeHuman assets load directly inside Blender. |
| Windows binary (NOT downloaded) | Official Windows build is **325 MB** (`makehuman-community-1.3.0-windows.zip`) — over this category's 200 MB per-file threshold, so it was NOT downloaded. Pull-back path if a Windows machine needs it: https://files.makehumancommunity.org/releases/makehuman-community-1.3.0-windows.zip (mirror: https://files2.makehumancommunity.org/releases/makehuman-community-1.3.0-windows.zip). MD5 per vendor listing: `12D41EF6738A0A092272583B2BFF09FE`. |
| Rig lane use | **cast-basebodies coordinator** (realistic male/female proportion reference + base bodies), **tammy-rig-v4-fix** (anatomy/proportion cross-check only — the show body stays anime-stylised per the v3 body lock). |

## 4. VRoid Studio — free anime character creator app (pixiv) — LINK ONLY, NOT VENDORED

| Field | Value |
|---|---|
| What it does | Pixiv's free app for creating anime-style 3D characters (face, hair incl. strand editing, body, outfits, textures) and exporting them as **VRM**. The fastest free route to an anime base with real hair systems. |
| Version / status | Current **v2.14** (June 2026). Verified current via pixiv's official pages + 2026 coverage 2026-11-14. Desktop (Windows/Mac) stays free and ad-free; the iPad version added ads + an optional VRoid Plus subscription in v2.14 — desktop is unaffected. |
| Source URL | **https://vroid.com/en/studio** (official). Windows via Steam (free) or direct installer; macOS direct installer; iPad via App Store. |
| Licence | Free to use for anyone; models you create are yours, and you set the terms of use per model (including commercial use). Third-party/pixiv-supplied assets carry their own terms — check per asset. |
| Size | **Not downloaded** — installers are not vendored per the brief. ~10 GB free space required on the target machine per pixiv's specs (Win 8.1/10/11, macOS 11+, 8 GB RAM). |
| Platform limit (honest) | **Windows / macOS / iPad only — NO Linux build.** Our VM cannot run it. It runs on a Windows/Mac machine (or a Windows VM); the exported `.vrm` is then brought into Blender via the VRM Add-on / CATS path. Do not waste time trying to install it on this Linux VM. |
| Rig lane use | **cast-basebodies coordinator** (anime base bodies + hair systems for the whole cast — male and female), **quezada-rig-blender** (dread/hair reference; VRoid hair is strand-based and a good study for bleached-tip dreads). **Likeness rule applies:** VRoid output is a BASE — the face is rebuilt/matched to our approved refs, never shipped as the character. |

## 5. VRM sample models — free reference models (VRM Consortium / VRoid samples)

| Field | Value |
|---|---|
| What they are | Two small sample `.vrm` anime models to study as rig references: bone layout, skinning, spring bones, expressions, MToon materials. Reference material for the rig lanes — not characters to ship. |
| Source URL | https://github.com/madjin/vrm-samples (VRoid sample models + textures, mirrored on GitHub) |
| Files | `Seed-san.vrm` (10,745,680 bytes) + `masc_vroid.vrm` (11,844,156 bytes) |

### 5a. Seed-san.vrm — female anime sample

| Field | Value |
|---|---|
| Licence | **VRM Public License 1.0** — read from the file's own embedded metadata (`licenseUrl: https://vrm.dev/licenses/1.0/`). Author: VirtualCast, Inc. Personal and corporate use allowed; **credit required**. |
| SHA-256 | `d24a5473a53f5ab76228da7c49a3f6fc2e1a0561566123859311df1e40b26490` |
| Verified | `file` reports glTF binary model v2, length matches exactly. JSON chunk parsed: VRM 1.0 (`VRMC_vrm` + `VRMC_springBone`), 5 meshes, 147 nodes, 5 skins, 0 animations. |
| Rig lane use | **cast-basebodies coordinator** (female VRM reference: spring bones, expressions, skinning), **tammy-rig-v4-fix** (study only). |

### 5b. masc_vroid.vrm — male VRoid sample

| Field | Value |
|---|---|
| Licence | **Ambiguous — reference-only, do NOT redistribute or ship.** The vrm-samples README states the repo holds both CC0 models and models with particular conditions of use (per https://vroid.pixiv.help/hc/en-us/articles/4402614652569) but does not identify in text which bucket this file falls in, and the file's own VRM 0.x metadata block is empty. Treat as internal study material only. |
| SHA-256 | `ac5e30b9f875b54b13cddbe86d6351b4a8d2d418c2f885d89199281ad5c937cb` |
| Verified | `file` reports glTF binary model v2, length matches exactly. JSON chunk parsed: VRM 0.x (legacy `VRM` extension), 2 meshes, 62 nodes, 2 skins, 0 animations. |
| Rig lane use | **cast-basebodies coordinator** (male VRoid base reference), **quezada-rig-blender** (male-body study). |
| Import note (both files) | Blender cannot import `.vrm` natively — use the free **VRM Add-on for Blender** (VRM Consortium, not pulled in this category) or open in any VRM viewer (e.g. VSeeFace, Warudo, or the browser-based viewers). CATS 0.19.0 can help clean the imported result once it is in Blender. |

## 6. Blender Studio Rain character rig — free CC-BY production rig

| Field | Value |
|---|---|
| What it is | Rain — Blender Studio's free human character rig (originally 2019, updated for Blender 4.1+). Full control rig: IK/FK toggle + snapping, stretchy IK, FK hinge, IK parent switching, layered face controls with shape-key correctives. The reference for how a production Blender character rig is built — study it, don't copy-paste it as a Dream Girl rig. |
| Version | **Rain v3.3** (package from the v3 character page; contained file is `rain_v3.2.blend`) |
| Source URL | https://studio.blender.org/characters/rain/v3/ — direct download used: https://studio.blender.org/download-source/files/ee/a7/eea73e55dba1cea31c09848df6a794b2-4.zip |
| Licence | **CC-BY** (Blender Foundation). Credit required: "Rain Rig (CC) Blender Foundation | studio.blender.org". Free, no account needed for this download. |
| Size | **67,579,177 bytes** zip (`rain-v3-blender-studio.zip`); extracted `rain-v3-extracted/` is 65 MB (25 files: 9.1 MB `.blend` + 24 textures) |
| SHA-256 (zip) | `80217f163f6392dc829233d63c2cfb5e1376775bc34101ad14f39631fea70d24` |
| Verified | `unzip -t`: **no errors**, 25 files, 67,910,030 bytes total. Extracted and listed: `Rain v3.3/rain_v3.2.blend` + `textures/` (body/hair/jeans/scarf/socks/top diffuse/roughness/normal/bump). No separate licence file inside the zip — licence is CC-BY per the Studio page (see URL above). |
| Install / use | Unzip, open `rain_v3.2.blend` in **Blender 4.1+**. Allow Python script execution when prompted (the custom rig UI needs it; all scripts are included in the .blend, no add-ons required). Link/Append the collection whose name starts with the character name into your scene to use it. |
| Rig lane use | **All three lanes** as the rigging reference: **tammy-rig-v4-fix** (face-control + corrective-shape-key method), **quezada-rig-blender** (IK/FK + stretchy-limb method), **cast-basebodies coordinator** (production rig structure to mirror). Note: Rain is a stylised-realistic human, not anime — the RIG METHOD transfers, the proportions do not. |

## 7. Mixamo — free auto-rigger + animation library (Adobe) — GUIDE ONLY, NO DOWNLOAD

| Field | Value |
|---|---|
| What it is | Adobe's free web auto-rigger + animation library. Upload a T-pose FBX, get a skinned 65-bone rig + downloadable animations. |
| Source URL | https://www.mixamo.com/ — verified live 2026-11-14 (HTTP 200) |
| Licence / cost | Free; **Adobe account required** (sign-in gate, no card, no payment). User-uploaded models remain the user's; Mixamo animations are free to use in projects. |
| Files | None downloaded — web service. Full how-to is in **`MIXAMO-GUIDE.md`** in this directory. |
| Limits (honest) | Account required; **the mesh is uploaded to Adobe's servers** — owner clears each upload, never upload a finished hero character or likeness sheet; T-pose required; body-only generic skeleton (no face rig, no correctives); stock animations are reference/blocking, not show performance; FBX round-trip needs a scale/root-motion check on first import. |
| Rig lane use | **cast-basebodies coordinator** (quick rigs for blocking/posing), **tammy-rig-v4-fix / quezada-rig-blender** (animation reference + retarget source only — never the hero rig). |

---

## NOT-PULLED — paid or gated items (logged, not bought, not downloaded)

| Item | Status | Why not pulled | Free equivalent already in this category |
|---|---|---|---|
| **Human Generator** (Blender add-on, humgen3d.com / Superhive) | **PAID — NOT PULLED** | $68 one-time Personal / $128 Commercial (verified live pricing 2026-11-14). No card, no purchase, per the brief. | **MB-Lab** (§1) + **MakeHuman** (§3) — same job (parametric human bases in Blender), free. |
| **Daz 3D / Daz Studio + Genesis figures** | **PAID-CONTENT — NOT PULLED** | Base app is free but the figures/content that make it useful are paid packs; no free full equivalent path without purchases. Not downloaded. | **MB-Lab** + **MakeHuman** + **VRoid Studio** (§1/§3/§4). |
| **Character Creator 4** (Reallusion) | **PAID — NOT PULLED** | $299 one-time (per vendor listings). No card, no purchase. | **MB-Lab** + **MakeHuman** + **VRoid Studio** (§1/§3/§4). |
| **Blender Studio training-course .blend files** (e.g. Rain step-by-step sculpt/retopo files) | **GATED — NOT PULLED** | The per-chapter Rain build files sit behind the Blender Studio subscription paywall (€11.50/month, login wall: "Join Blender Studio … to view this content"). Not subscribed, no account created. The **free Rain rig itself (§6) was pulled** from the open character library instead. | Rain rig §6 + the free CloudRig documentation. |
| **VRoid Studio installers** | **NOT VENDORED (by design)** | Free, but the brief says do not vendor installers; also **no Linux build exists** (Windows/macOS/iPad only). Link + status recorded in §4. | — |
| **MakeHuman 1.3.0 Windows binary** (325 MB) | **NOT DOWNLOADED (size threshold)** | Over the 200 MB per-file threshold for this category. Source clone pulled instead (§3); exact pull-back URL + MD5 recorded in §3. | — |

---

## Verification summary (all items)

- **MB-Lab:** `bl_info` read (v1.8.1, Blender 4.0.0+); all 31 Python files `py_compile` OK; anime male/female base presets confirmed on disk.
- **CATS:** zip listed; `bl_info` read (v0.19.0, Blender 2.80+); `py_compile` OK; MIT `LICENSE` read. Age caveat noted (§2).
- **MakeHuman:** source clone; `compileall` OK (1 harmless SyntaxWarning); AGPL-3.0 code / CC0 assets licences read.
- **VRoid Studio:** official site + 2026 status verified via web; no installer vendored; Linux limit noted.
- **VRM samples:** both files `file`-verified as glTF binary v2 with exact byte lengths; JSON chunks parsed for VRM version, meshes, nodes, skins; licences read from embedded metadata (Seed-san) / repo README (masc_vroid — ambiguous, reference-only).
- **Rain:** `unzip -t` no errors; 25 files; `.blend` + textures listed; CC-BY per Studio page.
- **Mixamo:** site reachability verified (HTTP 200); guide written from the live service's documented workflow.

## Files in this directory

```
mblab-1.8.1/                     278 MB  MB-Lab 1.8.1 (shallow clone, .git stripped)
cats-blender-plugin-0-19-0.zip   856 KB  CATS 0.19.0 release zip (sha256 in §2)
cats-0.19.0-extracted/           2.7 MB  CATS extracted (verification copy)
makehuman-1.3.0-src/             141 MB  MakeHuman 1.3.0 source (shallow clone, .git stripped)
rain-v3-blender-studio.zip       65 MB   Rain v3.3 rig zip (sha256 in §6)
rain-v3-extracted/               65 MB   Rain extracted (rain_v3.2.blend + textures)
Seed-san.vrm                     11 MB   VRM 1.0 female sample (sha256 in §5a)
masc_vroid.vrm                   12 MB   VRM 0.x male sample (sha256 in §5b)
MIXAMO-GUIDE.md                  —       Mixamo how-to + limits (§7)
MANIFEST.md                      —       this file
```

## Open items / caveats for the rig lanes

1. **CATS 0.19.0 is old (2021).** A lane must prove it loads on Blender 4.x/5.x before depending on it; if it fails, use the VRM Add-on for Blender for VRM import.2. **MB-Lab on Blender 5.x is unproven upstream** (README: 4.0.0+). Test on 4.x first.
3. **VRoid Studio needs a Windows/Mac machine** — no Linux build; plan the base-body handoff accordingly.
4. **masc_vroid.vrm licence is ambiguous** — internal reference only, never redistribute or ship.
5. **Mixamo uploads go to Adobe** — owner clears each mesh upload; never a hero character or likeness sheet.
6. **No Blender binary exists on this VM** — nothing here was opened in Blender; all verification is file-level (zip integrity, `bl_info`, `py_compile`, glTF JSON parse). First Blender load is the rig lanes' job, on a machine with Blender.

## Sibling-lane note (added 2026-11-14 ~17:26 CT, after this manifest was written)

A second Cat-4 lane worked in this same directory concurrently and left its own
files here — I did not create, modify, or verify them, and I did not touch them:
`TOOL-NOTES.md`, `cats-blender-plugin/` (CATS 5.3.1.0 zip), `charmorph/`
(CharMorph v0.4.0 — the MB-Lab successor named in §1), `mb-lab/` (MB-Lab source
zip), `mpfb2/` (MPFB2 nightly + MakeHuman CC0 system assets), `vrm-addon-for-blender/`
(VRM Add-on 4.10.5 — the importer §5's note says to use), `vrm-sample-models/`
(more VRM samples incl. hair samples). Its TOOL-NOTES.md states its target is
Blender 5.2.4 and explicitly lists this lane's files as the sibling's.

Consequences for the rig lanes:
- The sibling's **CATS 5.3.1.0 supersedes the 0.19.0 in §2** for Blender 5.x work;
  keep 0.19.0 only as a fallback for older Blender.
- The sibling pulled the **VRM Add-on for Blender** and **MPFB2** that this manifest
  only mentions as un-pulled recommendations — those gaps are now closed by the
  sibling's files (unverified by this lane; see its TOOL-NOTES.md).
- **Combined directory size is ~1.1 GB; this lane's own files are ~765 MB** (under
  the 1 GB cap). The overage is the sibling lane's ~465 MB, not this lane's.
- The sibling's `vrm-sample-models/Seed-san.vrm` duplicates this lane's top-level
  `Seed-san.vrm` — same model, two copies; dedupe later if disk pressure demands it.
