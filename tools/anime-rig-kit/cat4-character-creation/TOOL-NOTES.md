# Category 4 — Anime Character Creation: TOOL NOTES

Downloaded 2026-11-14 by the Cat-4 research+download lane. All items FREE, no card, no payment, no sign-up.
Target Blender: **5.2.4**. Every compatibility claim below was read from the file actually downloaded
(manifest / `bl_info`), not from a web page. Blender was NOT run on this VM (RAM) — install + import
proofs are the parent lane's job.

Standing rule: tutorials = METHOD, our refs = LIKENESS. The Kumo/Shonzo tutorial method stays the
character-modeling standard. **Never use a tutorial's characters (Yuki Suou, Koharu)** — bases only,
our approved likenesses only. Skin-tone and likeness locks hold for all show characters; every base
below is a starting point, never a finished likeness.

> NOTE ON OTHER FILES IN THIS FOLDER: a sibling lane is working in this same directory at the same
> time. Files NOT downloaded by this lane (top-level `cats-blender-plugin-0-19-0.zip`,
> `cats-0.19.0-extracted/`, `mblab-1.8.1/`, `makehuman-1.3.0-src/`, `masc_vroid.vrm`,
> `Seed-san.vrm` at top level, `rain-v3-blender-studio.zip`) are the sibling's, not this lane's.
> This lane's files are ONLY the six subfolders below + this file.

---

## 1. VRM Add-on for Blender — v4.10.5

- **What it does:** Imports, edits and exports VRM (0.x and 1.0) anime avatar models in Blender,
  including MToon shaders, VRM Humanoid bones, blend shapes / expressions, and spring bones.
  This is the wire-in for VRoid Studio models into Blender.
- **Source URL:** https://github.com/saturday06/VRM-Addon-for-Blender
  (also listed on Blender Extensions: https://extensions.blender.org/add-ons/vrm-extension/)
- **Version:** 4.10.5, released 2026-11-11 (latest release at time of download).
- **Files (in `vrm-addon-for-blender/`):**
  - `VRM_Addon_for_Blender-4_10_5.zip` (1,652,505 bytes) — legacy add-on zip.
  - `VRM_Addon_for_Blender-Extension-4_10_5.zip` (1,649,936 bytes) — Extensions-platform zip.
- **Licence:** Dual MIT / GPL-3.0-or-later (read from `blender_manifest.toml` in the downloaded zip:
  `license = ["SPDX:MIT", "SPDX:GPL-3.0-or-later"]`).
- **Blender compatibility: YES for 5.2.4.** Extension manifest in the downloaded zip reads
  `blender_version_min = "4.2.0"`, `blender_version_max = "5.4.0"` — 5.2.4 is inside that range.
  The legacy zip's `bl_info` declares Blender (2,93,0) minimum with no max (legacy add-ons have no
  version gate; it installs even where the extension manifest would refuse).
- **Install steps (Blender 4.2+ / 5.2.4):** Edit → Preferences → Extensions → Install from Disk →
  pick `VRM_Addon_for_Blender-Extension-4_10_5.zip` → enable "VRM format". (Legacy route:
  Preferences → Add-ons → Install → `VRM_Addon_for_Blender-4_10_5.zip`.) Then File → Import → VRM.
- **SHA256:** see "File hashes" at the end of this file.

## 2. Cats Blender Plugin — 5.3.1.0 (NeoNeko fork)

- **What it does:** Shortens the steps to import and optimise character models (MMD, VRM, XNALara,
  Mixamo, Source, DAZ, etc.) — Fix Model, decimation, atlas/texture baking, shape-key tools,
  armature fixes. Companion to the VRM add-on for cleaning imported anime models.
- **Source URL:** https://git.neoneko.org/NeoNeko/Cats-Blender-Plugin
  (release page: https://git.neoneko.org/NeoNeko/Cats-Blender-Plugin/releases/tag/5.3.1.0)
- **Version:** 5.3.1.0, released 2026-11-10. Maintainer Yusarina. **This is her final release**
  ("Cats Blender Plugin 5.3.1.0 will also be my final release as the project's maintainer").
  The old GitHub line (absolute-quantum / GiveMeAllYourCats) is DEAD at 0.19.0 (2021-06-27) and
  does not support modern Blender — do not use it. (A copy of that old 0.19.0 is in this folder
  from a sibling lane; it is not this lane's download.)
- **Files (in `cats-blender-plugin/`):**
  - `cats_blender_plugin-5.3.1.0.zip` (1,399,311 bytes)
- **Licence:** MIT (read from `LICENSE` in the downloaded zip: "MIT License, Copyright (c) 2026 NeoNeko").
- **Blender compatibility: YES for 5.2.4.** Manifest in the downloaded zip reads
  `blender_version_min = "5.2.0"`, `blender_version_max = "5.4.0"`, and the release title is
  "5.3.1.0 (Blender 5.2 LTS and 5.3)". Blender 5.1 support was dropped in this release.
- **Install steps (5.2.4):** Edit → Preferences → Extensions → Install from Disk →
  pick `cats_blender_plugin-5.3.1.0.zip` → enable "Cats Blender Plugin". Panel appears on the
  N-shelf ("Cats" tab). Import a VRM with the VRM add-on first, then Cats → Fix Model.
- **SHA256:** see "File hashes" at the end of this file.

## 3. MPFB2 (MakeHuman Plugin for Blender) — 2.0.18+ nightly 2026-11-14

- **What it does:** Parametric human generator inside Blender — male + female bases with sliders
  for age, build, gender, ethnicity, proportions, skin, eyes, teeth, hair, clothes; Rigify rigs;
  imports MakeHuman (.mhm) characters and assets. The main realistic human-base route.
  NOTE: bases are realistic-human proportioned, not anime-stylised — they are anatomy-correct
  starting points to anime-ify (face, eyes, hair, proportions) under the Kumo/Shonzo method,
  not finished anime characters.
- **Source URL:** https://github.com/makehumancommunity/mpfb2
  (docs/getting started: https://static.makehumancommunity.org/mpfb/docs/getting_started.html ;
  Blender Extensions listing: https://extensions.blender.org/add-ons/mpfb/)
- **Version:** 2.0.18 (latest stable, released 2026-10-10/11). The file downloaded is the **nightly
  rebuild dated 2026-11-14** from the project's primary mirror, because the 2.0.18 release has no
  release-asset zip on GitHub (MPFB is distributed via the Blender Extensions platform since 2.0.8).
  The nightly's manifest still reads version 2.0.18, so treat it as "2.0.18 + post-release fixes".
- **Files (in `mpfb2/`):**
  - `mpfb2-latest-nightly.zip` (44,955,548 bytes) — nightly extension zip, built 2026-11-14.
  - `makehuman_system_assets_cc0.zip` (280,737,770 bytes) — the "makehuman system assets" pack
    (skins, eyes, teeth, etc.). REQUIRED for MPFB2 to be useful; install separately (below).
  - (NOT downloaded: `mpfb2-2.0.18.zip` from the releases mirror — that URL 404s; release zips on
    the mirror are named `mpfb-2.0.18.zip`, and the Extensions-platform route is the supported one.)
- **Licence:** Code GPL-3.0-or-later (read from `blender_manifest.toml` in the downloaded zip);
  bundled assets CC0 (per project docs).
- **Blender compatibility: YES for 5.2.4.** Manifest in the downloaded zip reads
  `blender_version_min = "4.2.0"` with NO max declared. The 2.0.18 release notes state the hair
  editor was fixed to work on "4.2 through 5.2" (Blender 5.2 changed geometry-nodes modifier input
  access; EEVEE strip fix also applied). Docs prerequisite: "Blender at least version 4.2.0".
- **Install steps (5.2.4):** Preferred: Edit → Preferences → Extensions → search "MPFB" →
  Install (gets the same 2.0.18 build from the Extensions platform). From-disk route:
  Extensions → Install from Disk → `mpfb2-latest-nightly.zip`. Then install the assets pack:
  MPFB tab → Apply assets → Library settings → "Load pack from zip file" →
  `makehuman_system_assets_cc0.zip`. Then New human → From scratch, pick male/female, model.
- **SHA256:** see "File hashes" at the end of this file.

## 4. MB-Lab — 1.8.1 (FINAL release)

- **What it does:** Parametric humanoid character creator for Blender (successor of
  ManuelBastioniLAB) — male/female/caucasian/asian/african bases, morphs, hair engine, facial
  rigging, expressions, skin shader with melanin mapping. Realistic-human bases.
- **Source URL:** https://github.com/animate1978/MB-Lab
- **Version:** 1.8.1 (tag `1_8_1`, released 2024-06-08). **Final version** — the changelog says
  "Final version of MB-Lab as development has moved onto Charmorph".
- **Files (in `mb-lab/`):**
  - `MB-Lab-1.8.1-source.zip` (104,990,291 bytes) — full source zip at tag 1_8_1 (no release
    asset exists; includes all bundled data files, hence the size).
- **Licence:** Code GPLv3; base meshes / database AGPLv3 (read from `license.txt` in the zip:
  "All python files … under GNU General Public License 3" and models derived from the AGPL
  database "must be distribuited under AGPL 3"). Renders (2D images/video) are NOT derived
  products — the author of a render owns it outright, any licence, commercial OK.
- **Blender compatibility: NO — does NOT support Blender 5.2.** `bl_info` in the downloaded source
  reads `"blender": (4, 0, 0)` (Blender 4.0.0+), and the changelog says 1.8.0/1.8.1 were built for
  Blender 4.0/4.1. No 5.x support is declared anywhere; the project is discontinued. Do not force
  it onto 5.2.4 — use CharMorph (#5) or MPFB2 (#3) instead. If a proof is wanted at all, it needs
  a Blender 4.0/4.1 install.
- **Install steps (Blender 4.0/4.1 ONLY):** Unzip, rename the folder to remove dots if needed
  (`MB-Lab-1_8_1` → `mblab`), Preferences → Add-ons → Install → select the folder/zip, enable
  "MB-Lab". Panel: View3D → N-shelf → MB-Lab. **Do not install on 5.2.4.**
- **SHA256:** see "File hashes" at the end of this file.

## 5. CharMorph — v0.4.0-3 (MB-Lab successor)

- **What it does:** Spiritual successor to MB-Lab (reimplements most MB-Lab features with no MB-Lab
  code) — parametric character generation with hair and clothing, rigging, morphs, cloth fitting.
  Ships several bases: Antonia (CC-BY), MB-Lab bases (AGPL), Reom (CC-BY), Vitruvian (CC0).
  For the show, prefer the **Vitruvian (CC0)** or **Reom / Antonia (CC-BY)** bases to avoid the
  AGPL propagation that comes with the MB-Lab bases (see Licence).
- **Source URL:** https://github.com/Upliner/CharMorph
  (project site: https://blendercharacterproject.org/ ; docs: https://blendercharacterproject.org/docs/html/)
- **Version:** v0.4.0-3, released 2025-03-27 (CharMorph 0.4.0 line; latest release at time of download).
- **Files (in `charmorph/`):**
  - `CharMorph-v0.4.0-3.zip` (225,754 bytes — original release filename `CharMorph.zip`)
- **Licence:** Code GPLv3; MB-Lab-derived characters/database AGPLv3; per-base licences as above.
  Read from `license.txt` in the zip. Same render rule as MB-Lab: 2D renders are the render
  author's own work, any licence, commercial OK.
- **Blender compatibility: NOT VERIFIED for 5.2.4 — do not assume.** `bl_info` in the downloaded
  zip reads `"blender": (4, 4, 0)` (Blender 4.4.0 minimum) with no max declared. The 0.4.0
  announcement (Mar 2025) says "compatible with Blender 4.4". No 5.x support is claimed anywhere
  in the release. It may load on 5.2.4 or it may break — **needs a Blender proof decision** (try
  enabling it on 5.2.4; if it errors, the lane should fall back to MPFB2, not hand-patch it).
- **Install steps:** Edit → Preferences → Add-ons → Install → `CharMorph-v0.4.0-3.zip` → enable
  "CharMorph". Panel: View3D → Tools → CharMorph. Pick a base (Vitruvian CC0 recommended first),
  then morph.
- **SHA256:** see "File hashes" at the end of this file.

## 6. VRoid sample models — HairSample_Female + HairSample_Male (CC0)

- **What they are:** The official VRoid Studio **beta sample models** — full anime-style 3D
  characters (female + male) with anime faces, hair, bodies and outfits. They are the proof
  models for the VRM import path: import into Blender 5.2.4 with the VRM add-on (#1), fix with
  Cats (#2). They are BASES / proof models only — never finished show likenesses.
- **Source URL:** VRoid Studio sample models, mirrored at https://github.com/madjin/vrm-samples
  (`vroid/beta/HairSample_Female.vrm`, `vroid/beta/HairSample_Male.vrm`).
  Licence source: VRoid FAQ, "Do VRoid Studio's sample models come with conditions of use?"
  https://vroid.pixiv.help/hc/en-us/articles/4402614652569
- **Version:** VRoid Studio beta sample models (no version number; files as mirrored).
- **Files (in `vrm-sample-models/`):**
  - `HairSample_Female.vrm` (17,518,216 bytes)
  - `HairSample_Male.vrm` (18,481,892 bytes)
- **Licence: CC0** (verified against the VRoid FAQ page, which lists HairSample_Male,
  HairSample_Female and β Ver AvatarSample_1–4 under "CC0 license models — Copyright is waived,
  and there is no particular limit when using them"). Verified from the downloaded files' own
  metadata: VRM 0.x format, generator UniGLTF-1.28, 54 humanoid bones each, 3 meshes each,
  usage flags `allowedUserName: Everyone`, violent/sexual/commercial: Allow. (The other VRoid
  samples, AvatarSample_A/B/C, are NOT CC0 — they have their own conditions of use — and were
  deliberately NOT downloaded.)
- **Blender compatibility:** VRM 0.x files; import via VRM Add-on for Blender 4.10.5 on 5.2.4
  (see #1). No Blender version of their own — they are data files.
- **Install steps:** None — data files. File → Import → VRM in Blender after installing #1.
- **SHA256:** see "File hashes" at the end of this file.

## 7. Seed-san — official VRM Consortium sample model (VRM 1.0)

- **What it is:** The official sample VRM 1.0 model from the VRM Consortium ("Seed-san") — a
  second proof model that exercises the **VRM 1.0** import path (the HairSample models above are
  VRM 0.x). Use it to prove both VRM generations import cleanly.
- **Source URL:** https://github.com/madjin/vrm-samples (`Seed-san/vrm/Seed-san.vrm`).
  Licence source: licence embedded in the file itself + https://vrm.dev/licenses/1.0/
- **Version:** VRM 1.0 sample (no version number on the file).
- **Files (in `vrm-sample-models/`):**
  - `Seed-san.vrm` (10,745,680 bytes)
- **Licence:** VRM 1.0 licence, `licenseUrl: https://vrm.dev/licenses/1.0/` (read from the file's
  own JSON chunk). Per the VRM Consortium's terms as published, the sample may be used by anyone,
  personal and corporate use allowed, with credit required. (No author/title fields are set in
  the file's metadata; the licence URL is the authority.)
- **Blender compatibility:** VRM 1.0 file; import via VRM Add-on for Blender 4.10.5 on 5.2.4.
  Verified from the file: glTF 2.0 container, 51 humanoid bones, 5 meshes.
- **Install steps:** None — data file. File → Import → VRM in Blender after installing #1.
- **SHA256:** see "File hashes" at the end of this file.

## 8. VRoid Studio itself — NOT downloadable on this VM (Windows/Mac only)

- **What it is:** pixiv's free anime character creator — parametric anime bodies, face sliders,
  pen-drawn hair, painted clothes; exports VRM. The natural authoring tool for anime bases.
- **Source URL:** https://vroid.com/en/studio (free download for Windows, macOS and iPad; also on Steam).
- **Version:** Current stable line is 2.14 (June 2026) per 2026 coverage; not verified from an
  installer here.
- **Licence:** Free app. Models YOU make in it are yours, commercial use included, per the VRoid
  FAQ. Other creators' presets/assets keep their own terms. (VRoid Plus subscription on iPad
  removes ads; the desktop app itself is free.)
- **Blender compatibility / status: CANNOT RUN ON THIS LINUX VM.** VRoid Studio is Windows/Mac
  only — there is no Linux build. Saying so plainly, as briefed: the Blender-side VRM import
  (item #1) is the wire-in, not running VRoid Studio here. A Windows/Mac machine (or the owner's
  own machine later) is needed if anyone wants to author new bases in VRoid Studio itself.
  Nothing was downloaded for this item (no installer pulled; no Linux build exists).
- **Install steps:** N/A on this VM.

## 9. MakeHuman standalone — RESEARCH ONLY (not downloaded by this lane)

- **What it is:** The standalone open-source parametric human creator (v1.3.0) that MPFB2 is based
  on. Per the brief this was research-only unless MPFB2 did not cover the need — MPFB2 (#3) does
  cover the need (same bases, same assets, inside Blender), so no binary was downloaded here.
- **Source URL:** https://github.com/makehumancommunity/makehuman ; project site
  https://www.makehumancommunity.org/ (download page linked from there).
- **Version:** 1.3.0, released 2024-05-15 (latest GitHub release at time of check; repo updated
  2026-11-13). No release assets are attached on GitHub; binaries come from the community site.
- **Licence:** Application source AGPL (per `LICENSE.md` in the repo: "The MakeHuman source …
  is released under AGPL"); bundled assets CC0 1.0 Universal. Output from MakeHuman is the
  user's own (per the same LICENSE.md, section D).
- **Blender compatibility:** N/A — standalone app, not a Blender add-on. It can export to Blender
  via MHX2 / socket import into MPFB2 (MPFB2 can connect to a running MakeHuman over localhost).
  Requires MakeHuman ≥ 1.2.0 for the MPFB2 socket integration.
- **Install steps:** N/A (not installed). If ever wanted: download the 1.3.0 installer for the
  target OS from the community site, install, point MPFB2 at it (MPFB → System and resources →
  Directories → autodiscover MakeHuman path) only if the socket workflow is needed.

## 10. Other free anime bases found (logged, not downloaded)

- **VRoid Hub** (https://hub.vroid.com/) — thousands of free community VRM models. NOT bulk
  downloadable: each model carries its own creator terms (avatar use / editing / commercial /
  credit), and downloads need a pixiv account. Log as a source for future per-model pulls with
  the licence checked each time; do not treat "free on Hub" as "free to use".
- **CharMorph bundled bases** (inside item #5): Vitruvian (CC0), Reom (CC-BY), Antonia (CC-BY) —
  the cleanest-licence realistic bases in this pull. Prefer Vitruvian first.
- **Alicia Solid** (Niconi Solid / VRM Consortium sample character) — free to use without
  attribution, secondary processing allowed, distributed as FBX/MMD/UnityPackage (not VRM).
  Not downloaded: the VRM proof need is already covered by items #6–#7, and no clean VRM copy
  of Alicia was found in a verifiable repo (the three-vrm examples repo only carries a
  VRM 1.0 constraint test model, not a character).
- **Live2D sample models** (e.g. Hiyori) — 2D, not 3D bases; out of scope for this 3D pull, noted
  only so the 2D side isn't forgotten. Not downloaded.
- Nothing else found that is both free, clearly licensed, and an actual anime character base
  (as opposed to a finished fan character or a paid rip). MMD models in general were excluded:
  most carry unclear / non-commercial / no-redistribution terms.

---

## Blender-proof decisions needed (for the parent lane)

1. **VRM add-on 4.10.5 (extension zip) on Blender 5.2.4** — install, import `HairSample_Female.vrm`
   (VRM 0.x) and `Seed-san.vrm` (VRM 1.0), confirm bones / MToon materials / blend shapes arrive.
2. **Cats 5.3.1.0 on Blender 5.2.4** — enable, run Fix Model on an imported VRM, confirm the panel works.
3. **MPFB2 nightly on Blender 5.2.4** — install, load `makehuman_system_assets_cc0.zip`, generate one
   male and one female base, confirm the hair editor works on 5.2 (the 2.0.18 fix claims it does).
4. **CharMorph 0.4.0-3 on Blender 5.2.4 — UNKNOWN, needs a try.** It declares Blender 4.4.0 only.
   If it fails to enable, do NOT hand-patch it — fall back to MPFB2 and log the failure.
5. **MB-Lab 1.8.1 — do NOT proof on 5.2.4.** It declares Blender 4.0.0 and is discontinued. Only
   proof on a Blender 4.0/4.1 install if the parent wants it at all; otherwise treat as archived.
6. **VRoid Studio — no proof possible on this Linux VM** (Windows/Mac only). Needs a Windows/Mac
   machine if authoring in VRoid itself is ever wanted.

## Things NOT obtained free (with why)

- **MPFB2 2.0.18 release zip as a file** — no release asset exists on GitHub or the releases mirror
  (the mirror URL `mpfb2-2.0.18.zip` 404s; release zips there are named `mpfb-2.0.18.zip` and the
  project now distributes via the Extensions platform). Obtained instead: the same-version nightly
  rebuild dated 2026-11-14 from the primary mirror (`mpfb2-latest.zip`), manifest version 2.0.18.
  The Extensions-platform install inside Blender gets the identical build.
- **VRoid Studio installer** — no Linux build exists (Windows/Mac/iPad only). Not a paywall, a
  platform gap. The Blender-side VRM import is the wire-in instead.
- **MakeHuman 1.3.0 binary** — deliberately not downloaded (research only per the brief; MPFB2
  covers the need). Available free from the community site if ever wanted.
- **AvatarSample_A/B/C (VRoid)** — deliberately not downloaded: they are NOT CC0 (own conditions
  of use, copyright retained). The CC0 HairSample models were used instead.

## File hashes

Computed 2026-11-14 from the downloaded files (SHA256). All sizes verified against the sources'
published sizes where available.

```
b542127a8e25547c7c29c19f2d1d2adb9a664c80396ecd694095dbc8028a0107  mpfb2/makehuman_system_assets_cc0.zip (280,737,770 bytes)
816250ba51e6f38e753d2f0dfcac6c852e5a7b67b15e76fd808467e5ceedc492  mpfb2/mpfb2-latest-nightly.zip (44,955,548 bytes)
f305700eac4d48340c2845cdcad18964335760e4df4171a8f734daa4502a9479  vrm-addon-for-blender/VRM_Addon_for_Blender-4_10_5.zip (1,652,505 bytes)
5f0dd6a277f33961cc453ca401d36ae99272f6bcd06994e8c375d2b922b44bf1  vrm-addon-for-blender/VRM_Addon_for_Blender-Extension-4_10_5.zip (1,649,936 bytes)
d98589777d4e17ddd2d9630bd4f06631b646e6178f2539d26cda654d1d2960c3  cats-blender-plugin/cats_blender_plugin-5.3.1.0.zip (1,399,311 bytes)
870698ff3026f411b3cf9bd42d9f32108eefd7e1d643083b165d8e4331ebcc04  charmorph/CharMorph-v0.4.0-3.zip (225,754 bytes)
c55bd8352d88f19fe6b46a9cd020a0b8002d3d0f3fb0b4ded7c3a9d6e3e979b2  mb-lab/MB-Lab-1.8.1-source.zip (104,990,291 bytes)
adfd242317aaabc773f31f7fff7b013979fbb5baa47e97427a78913d9cb4e979  vrm-sample-models/HairSample_Female.vrm (17,518,216 bytes)
7aeca142dabbc26ba0f5b9c998c8f3cb6df341287d67788427ac837223785a3f  vrm-sample-models/HairSample_Male.vrm (18,481,892 bytes)
d24a5473a53f5ab76228da7c49a3f6fc2e1a0561566123859311df1e40b26490  vrm-sample-models/Seed-san.vrm (10,745,680 bytes)
```

Total for this lane's files: ~478 MB (dominated by the 268 MB MPFB2 system assets pack and the
100 MB MB-Lab source zip). All six zips passed `unzip -t`; all three .vrm files parse as valid
glTF 2.0 containers with the humanoid-bone counts listed in sections 6–7.
