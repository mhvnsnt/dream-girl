# PULLIN-CATALOG — Anime Rig + Animation Tool Pull-In

- **Pulled:** 2026-11-14 (owner order ~10:30 CT, verbatim: "go pull in all the
  top stuff like all the industry standard stuff... to help you build anime
  character rigs in Blender 2D and 3D... 2D and then our 3D rigs that look 2D...
  pull in like actual stuff... or like top things you can find or like anything
  helpful that's out there you can pull in and wire in").
- **Target:** Blender **5.2.4 LTS**. Every compatibility claim was read from the
  file actually downloaded (manifest / `bl_info`), not from a web page.
- **Method:** two lanes pulled in parallel into the same workdir and
  independently verified each other's files (hashes, manifests, licences).
  This lane re-verified **31 sha256 hashes** against the lanes' records —
  all matched, including the Rigby2D AppImage against the publisher's
  SHA256SUMS file — plus `bl_info`/manifest reads and `py_compile` on the
  add-ons. Where the lanes disagreed, this lane re-checked the downloaded
  file; corrections are in § Corrections.
- **Verification limit (honest): NO Blender was run.** No Blender binary
  exists on the pull-in VM and RAM is tight. Verification is static only:
  zip/tar integrity, `bl_info`, `blender_manifest.toml`, LICENSE files,
  `py_compile`, publisher digests. **Live install + proof on Blender 5.2.4
  is owed** — see § Proof queue. Nothing here is production-trusted until
  its proof passes on a real Dream Girl character.
- **Cost: $0.** No purchase list, no card, no paid account. Licence never
  gated a pull-in; licence + source are logged honestly per item
  (see `LICENSES.md`).
- **Staged:** branch `tools/anime-rig-pullin`, no merge. Files ≤50 MB are in
  this folder; larger files are on the GitHub Release
  `anime-rig-kit-20261114` (see § Release contents). Per-file sha256:
  `SHA256SUMS` in this folder.
- **Per-category records:** each `cat*/MANIFEST.md` (first lane) and
  `cat*/TOOL-NOTES.md` (second lane) are kept in place — the full trail.

## Cat 1 — 2D anime rigging / animation

Lanes served: guys-rigs-recut, tammy-rig-v4-fix, cast-basebodies (2D puppet
rigs), all douga/inbetween lanes.

| Tool | Version | Source | Licence | Size | Staged as |
|---|---|---|---|---|---|
| COA Tools 2 (Aodaruma fork — the maintained line) | v2.3.0, 2026-06-23 | github.com/Aodaruma/coa_tools2 | GPL-3.0-or-later | 213,171 B + exporters (Krita 3,516; GIMP 8,222; Photoshop 8,970; Godot 6,166) | `cat1-2d-rig/coa-tools2/` |
| Rigby2D (2D skeletal editor, Spine alternative) | v0.5.1, 2026-11-11 | github.com/jaisurya-dev-art/rigby2d | Apache-2.0 | 96,979,448 B AppImage | Release asset |
| Bluik (Krita→Blender OCA pipeline) | 0.7.1, commit eac2faed | codeberg.org/OCA/Bluik_Krita-2-Blender-2-GameEngine | GPL-3.0 | 10,725,143 B tarball | `cat1-2d-rig/bluik-main.tar.gz` |
| SakugaGP — 7 Grease Pencil add-ons (Manager, Camera, Exporter, ExtraTools, Extras, BrushSizes, Stamps) | 5.0 builds, 2026-07-21 | github.com/spikysaurus/SakugaGP | GPL-3.0 | 2,893–5,978 B each | `cat1-2d-rig/sakugagp/` |
| GP Tween (GP inbetweening via Geometry Nodes) | v2.4.0 | extensions.blender.org/add-ons/gp-tween | GPL-3.0-or-later | 169,988 B | `cat1-2d-rig/gp-tween/` — **FLAGGED, see below** |
| Grease Pencil Tools (Box Deform, Rotate Canvas, Timeline Scrub) | v2.3.1, 2026-10-24 | extensions.blender.org/add-ons/grease-pencil-tools | GPL-3.0-or-later | 52,610 B | `cat1-2d-rig/grease-pencil-tools/` |
| Rhubarb Lip Sync (CLI phoneme engine) | v1.14.0, 2025-04-03 | github.com/DanielSWolf/rhubarb-lip-sync | MIT | 87,225,003 B | Release asset |
| Rhubarb Lipsync NG (Blender add-on, drives GP mouth Time Offset / shape keys) | v1.8.2, 2026-11-11 | github.com/Premik/blender_rhubarb_lipsync_ng | MIT | 71,247,160 B | Release asset |
| Grease Pencil (built-in) | Blender 5.2.4 | ships with Blender | GPL | — | `cat1-2d-rig/GREASE-PENCIL-SETUP.md` (guide, grounded in Blender 5.2 manual) |
| Rigify (built-in; 3D only — NOT a 2D puppet rigger) | Blender 5.2.4 | ships with Blender | GPL | — | noted in TOOL-NOTES.md; enable in Preferences |
| Import Images as Planes (built-in) | Blender 5.2.4 | ships with Blender | GPL | — | noted in TOOL-NOTES.md |

Notes:
- **COA Tools 2 is the top pick for the 2D puppet rig.** Import layered
  Krita/PSD art as pieces, auto-mesh, bone rig with IK, sprite swapping for
  mouth/eye libraries, JSON export. Manifest min Blender 4.2.0, `bl_info`
  (5,0,0), README says tested 5.1 — **5.2.4 is NOT explicitly stated; proof
  needed.** The original `ndee85/coa_tools` (2019) is superseded; the
  `iapetos45` fork is dead (2022). Use the Aodaruma fork.
- **Rhubarb Lipsync NG is the lowest-risk item here:** the author's own test
  table lists Blender 5.2.0 LTS passing (67 passed, 0 failed). It bundles an
  old Rhubarb binary (2022); point it at the standalone 1.14.0 binary for
  new work. The same add-on is sold on Superhive for $12 — do not buy it;
  the GitHub release is the same add-on, free.
- **GP Tween — OWNER-RULE FLAG.** It interpolates between keyframes. The
  owner's standing rule (2026-11-11) bans ghostly AI frame interpolation
  and orders clean solid drawings moving on a tween curve instead. GP Tween
  interpolates **vector** Grease Pencil strokes (geometrically clean, not a
  pixel smear) — but it is still interpolation, not hand-placed drawings.
  **Do not treat it as compliant by default and do not ship its output as
  finished inbetweens.** Proof: run it on a real cut (e.g. Quezada head
  tilt), own-eyes check every generated inbetween for warp/smear; the owner
  judges. Until then it is a pre-viz/blocking aid only.
- **Already covered, not re-downloaded:** Tahoma2D 1.6.3 + Krita 6.0.4 are
  pinned in the repo's `setup_toolchain.sh` / `tools/setup_toolchain.sh`
  (Tahoma2D latest release confirmed still v1.6.3); repo branches
  `tools/tahoma2d` and `method/harmony-cutout` already exist. Harmony
  itself is paid (Toon Boom) — the repo holds the method/toolchain docs,
  not the software.
- **Not pulled:** OpenToonz v1.8.0 (2026-06-19) — release ships macOS .pkg
  and Windows .exe only, **no Linux binary** (Tahoma2D is the
  Linux-carrying fork); DragonBones — evaluated, not applicable (game-engine
  skeletal runtime, no Blender add-on or Blender I/O); original COA Tools
  (superseded); scaredyfish `blender-rhubarb-lipsync` v3.0.2 (2021,
  superseded by NG); Papagayo-NG (last release 2017, Windows-only binaries).
  Paid, noted only: Spine 2D, Toon Boom Harmony, ToonSquid, Cartoon
  Animator 5, Moho, LipKit, LipSync Studio ($9.99), Puppet Studio ($21),
  Grease Pencil Into Mesh Animations ($2).

## Cat 2 — 3D anime look (rigs that read as 2D)

Lanes served: quezada-rig-blender, quezada-stand-blender-v2,
tammy-rig-v4-fix (3D rigs + look).

| Tool | Version | Source | Licence | Size | Staged as |
|---|---|---|---|---|---|
| Paper Anime Render Helper | v2.5.0, 2026-08-06 | extensions.blender.org/add-ons/paperzhu-animehelper-extension | GPL-3.0-or-later | 2,459,367 B | `cat2-3d-anime-look/add-on-paperzhu-animehelper-extension-v2.5.0.zip` |
| MMD Tools | v4.5.14 (extensions-platform build) | extensions.blender.org/add-ons/mmd-tools | GPL-3.0-or-later | 803,729 B | `cat2-3d-anime-look/add-on-mmd-tools-v4.5.14.zip` |
| Mixamo Rig (community) | v1.2.3, 2026-10-29 | extensions.blender.org/add-ons/mixamo-rig | GPL-3.0-or-later | 181,634 B | `cat2-3d-anime-look/add-on-mixamo-rig-v1.2.3.zip` |
| EL4CTEO blender-skills — `toon_setup.py` (scripted toon/cel + Line Art) | repo v1.3.1, 2026-11-13; skill v1.2.0 | github.com/EL4CTEO/blender-skills | MIT | 6,253,155 B zipball + extracted folder | `cat2-3d-anime-look/blender-stylized-npr-skill/` + `el4cteo-blender-skills/` |
| Malt (free NPR render engine) | 1.0.0, 2026-03-29 | github.com/bnpr/Malt | MIT | Linux 13,111,906 B; Windows 9,756,437 B | `cat2-3d-anime-look/malt/` |
| MochiToon (one-click comic toon) | 0.3.3, 2026-10-23 | github.com/kanaworksai-hue/mochitoon | GPL-3.0-or-later | 23,021 B | `cat2-3d-anime-look/mochitoon/` |
| Painterly 2.5D (hand-painted look, incl. anime-cel medium) | 1.1.1, 2026-11-08 | github.com/kanaworksai-hue/painterly-25d | GPL-3.0-or-later | 56,967 B | `cat2-3d-anime-look/painterly-25d/` |
| Senga Sketch (hand-inked manga pen) | 1.0.0, 2026-11-09 | github.com/kanaworksai-hue/senga-sketch | GPL-3.0-or-later + §7(b) attribution | 80,445 B | `cat2-3d-anime-look/senga-sketch/` |
| KiraPaint (sparkly painterly 2.5D) | 0.2.0, 2026-11-08 | github.com/kanaworksai-hue/kirapaint | GPL-3.0-or-later + §7(b) attribution | 44,830 B | `cat2-3d-anime-look/kirapaint/` |
| Goo Engine (Blender fork for 3D anime) | current build Blender 4.4-based | github.com/dillongoostudios/goo-engine | GPL | README only (no binary) | `cat2-3d-anime-look/goo-engine/README.md` + `GOO-ENGINE.md` |
| Built-in: Shader-to-RGB cel + Line Art + Rigify face | Blender 5.2.4 | ships with Blender | GPL | — | `cat2-3d-anime-look/TOON-SETUP.md` + `built-in-lineart-shader-rgb-rigify/BUILT-IN-WIRE-IN.md` |

Notes:
- **Proof order (most valuable first):** (1) built-in recipe first — cel +
  Line Art on a real character, zero install, baseline look; (2) MochiToon
  vs Painterly anime-cel medium on the same character, same pose; (3)
  EL4CTEO `toon_setup.py` — the only repeatable, reversible, scripted
  character-look pipeline here (note: skill text says written for Blender
  5.3; 5.2.4 is older — run it and see if it errors); (4) Malt — needs
  OpenGL 4.5 + a real GPU, judge whether its power is worth its cost vs
  the one-click tools; (5) Senga Sketch + KiraPaint — secondary looks (B&W
  manga ink; sparkle/dreamy).
- **Malt correction:** an early note in this pull-in said Malt caps at
  Blender 5.0. That is wrong. This lane read the downloaded zip's `bl_info`:
  Blender **(5, 1, 0)**, declared minimum 5.1.0. Last release 2026-03-29 —
  quiet, not dead (a finished 1.0). 5.2.4 is in range but unproven; proof
  needed. It also needs OpenGL 4.5 and a dedicated GPU is highly
  recommended; advanced users only.
- **MMD Tools:** no GitHub Releases exist (tags top out at v0.7.2) — the
  extensions-platform build 4.5.14 is the current distribution.
- **Mixamo Rig:** no LICENSE file inside the zip; licence is declared only
  in `blender_manifest.toml` (GPL-3.0-or-later).
- **Goo Engine:** record-only. No GitHub releases at all — compiled
  binaries are Patreon-only. The repo alone is ~806 MB of git data before
  submodules/build libraries; a full source compile is out of scope here.
  It is a separate 4.4-based Blender build, not an add-on — it cannot run
  inside Blender 5.2.4. Parent decision: accept a second, older Blender
  for a look comparison, or skip it.
- **PD Toon Kit Lite v1.0.1 — NOT downloaded.** itch.io serves it behind a
  JS-driven $0 "purchase" flow; curl gets the download page, not the zip.
  Needs one real browser click (13 kB, GPL-3.0-or-later, Blender 4.2+,
  EEVEE). Steps: `cat2-3d-anime-look/pd-toon-kit-lite/README-NOT-DOWNLOADED.md`.
  It is the only tool here explicitly tested on Blender 5.2.
- **Paid, noted only:** Pencil+ 4 Material (~¥7,480), Pencil+ 4 Line (listed
  free but download needs a PSOFT account — lead, not a pull), Auto-Rig Pro,
  FaceIt, MANI NPR ($39.99), Style Engine ($24.99), PD Toon Kit full
  ($4.79), Goo Physics ($20+). **Dead:** BEER (superseded by Malt).

## Cat 3 — Slight-movement animation

Lanes served: all rig + animation lanes. The bar: V3 = standing talking;
above V3 = talking + hair in wind looking kind of real; V4 = slight hands,
head tilt, expressions changing, 48 fps. Model scenes: Quezada point +
head tilt, Ozzie mouth opening with ooze.

| Tool | Version | Source | Licence | Size | Staged as |
|---|---|---|---|---|---|
| Wiggle 2: RTX Edition (spring/jiggle bones) — PRIMARY PICK | v2.4.0, 2026-09-28 | extensions.blender.org/add-ons/wiggle-2 | GPL-3.0-or-later | 79,231 B | `cat3-slight-movement/wiggle-2-rtx/` |
| Wiggle Bones (clean refactor, Blender 5.0+) | v1.1.2, 2026-09-07 | extensions.blender.org/add-ons/wiggle-bones | GPL-3.0-or-later | 27,628 B | `cat3-slight-movement/wiggle-bones/` |
| Jiggle Physics (Verlet fork, Hair/Rope/Tail presets) | v4.5.3, 2026-08-16 | extensions.blender.org/add-ons/jiggle-physics | GPL-3.0-or-later | 33,029 B | `cat3-slight-movement/jiggle-physics/` |
| EXea Jiggle (jiggle layers per category) | v1.1.0 | extensions.blender.org/add-ons/exea-jiggle | GPL-3.0-or-later | 60,621 B | `cat3-slight-movement/ext/exea-jiggle-v1.1.0.zip` |
| Spring Bones (single-file add-on) | HEAD 77ee0fb0, 2026-03-30; updated 2026-11-07 | github.com/artellblender/springbones | **none declared** | 34,961 B (`spring_bones.py`) | `cat3-slight-movement/springbones/` |
| AnimAide (graph-editor easing / key manipulation) | v1.0.39, 2025-04-01 | github.com/aresdevo/animaide | **none declared** | 57,564 B | `cat3-slight-movement/animaide/` |
| EaseIt (one-click easing presets — modern AnimAide replacement) | v2.0.3, 2026-09-04 | extensions.blender.org/add-ons/easeit | GPL-3.0-or-later | 66,960 B | `cat3-slight-movement/easeit/` |
| Animation Auto Offset (offset editing + easing window) | v1.5.0, 2026-11-05 | extensions.blender.org/add-ons/anim-auto-offset | GPL-3.0-or-later | 20,208 B | `cat3-slight-movement/anim-auto-offset/` |
| Editable Motion Paths (edit motion paths like a mesh) | v2.0.5 | extensions.blender.org/add-ons/editable-motion-paths | GPL-3.0-or-later | 397,503 B | `cat3-slight-movement/ext/editable-motion-paths-v2.0.5.zip` |
| Dynamic Skinning (velocity-driven secondary motion, Rohmer et al. 2026) | v0.1.2, 2026-11-03 | extensions.blender.org/add-ons/dynamic-skinning | GPL-3.0-or-later (repo MIT) | 21,918 B | `cat3-slight-movement/dynamic-skinning/` |
| Built-in: cloth / soft body / hair curves / graph editor / NLA / shape keys + drivers / pose library | Blender 5.2.4 | ships with Blender | GPL | — | `cat3-slight-movement/SECONDARY-MOTION-GUIDE.md` + TOOL-NOTES.md §8 |

Notes:
- **Pick ONE spring solver per rig.** Proof order: (a) Wiggle 2 RTX 2.4.0
  — newest, explicitly 5.2-fixed (v2.2.9 changelog fixes a Blender
  5.2-specific display bug), layered baking; (b) Wiggle Bones 1.1.2 if RTX
  proves too complex; (c) Jiggle Physics 4.5.3 if the Verlet feel fits the
  hair better. Do NOT run two spring solvers on the same bones. The
  original Wiggle 2 by shteeve3d is DEAD (last push 2024-04-18, Blender
  3.x) — do not use it.
- **AnimAide is at-risk:** `bl_info` targets Blender 2.93, no licence
  declared, no verified 5.2 build; community reports are mixed on 4.5.
  One attempt on 5.2.4; if it fails, drop it — EaseIt + Animation Auto
  Offset cover the easing job with current code.
- **Dynamic Skinning is preview-only:** v0.1.x has no bake yet and the
  effect is playback-speed-dependent. Do not build a deliverable on it
  until a bake path exists.
- **Spring Bones correction:** an early note in this pull-in claimed no free
  add-on called "Spring Bones" exists. That is wrong — it exists
  (`artellblender/springbones`, "Updated to Blender 5x"). It is
  alpha-grade, not a primary pick, but it is staged here as a single file.
- **Built-in NLA is the free answer to Animation Layers** — push each pass
  (base talk, head tilt, hand move, hair settle) to its own NLA strip and
  blend. The paid add-on is only a nicer UI on top of this.
- **Not pulled (research only):** Rokoko plugin (free but account-gated, no
  direct no-account zip; Starter plan is 30 s/month of video-to-motion and
  live Blender streaming is paid — marginal, one test clip someday at most);
  Cascadeur Free (verified $0 forever, but export is `.casc` only and
  non-commercial — not usable as a money-first commercial pipeline);
  Plask Freemium (15 s/day, non-commercial); DeepMotion free (25 credits/mo,
  non-commercial). **Mixamo (Adobe)** is the most immediately usable free
  mocap source: free Adobe ID, library of idle/talking/gesture clips,
  royalty-free for personal AND commercial projects; see
  `cat4-character-creation/MIXAMO-GUIDE.md`.
- **Paid, noted only:** Animation Layers ($30), Auto-Rig Pro (~$50), Hair
  Tool, Pegaso Springify ($8.50), SpringFX ($15), BoneDynamics Pro ($15),
  AnimLayer ($9.99). **Dead:** Additive Keyer (2017, Blender 2.79).

## Cat 4 — Anime character creation

Lanes served: cast-basebodies coordinator, tammy-rig-v4-fix,
quezada-rig-blender. Standing rule: tutorials = METHOD, our refs =
LIKENESS. Bases are starting points only; likeness always comes from our
approved refs. Never use a tutorial's characters. Skin-tone and likeness
locks hold.

| Tool | Version | Source | Licence | Size | Staged as |
|---|---|---|---|---|---|
| VRM Add-on for Blender (VRM 0.x + 1.0 import/export, MToon, spring bones) | v4.10.5, 2026-11-11 | github.com/saturday06/VRM-Addon-for-Blender | MIT OR GPL-3.0-or-later | 1,652,505 B (legacy) + 1,649,936 B (extension) | `cat4-character-creation/vrm-addon-for-blender/` |
| Cats Blender Plugin (NeoNeko fork — import + optimise anime models) | 5.3.1.0, 2026-11-10 (maintainer's final release) | git.neoneko.org/NeoNeko/Cats-Blender-Plugin | MIT | 1,399,311 B | `cat4-character-creation/cats-blender-plugin/` |
| MPFB2 (parametric human generator in Blender) | 2.0.18 + nightly 2026-11-14 | github.com/makehumancommunity/mpfb2 | GPL-3.0-or-later code; CC0 assets | 44,955,548 B + 280,737,770 B assets | Release assets |
| MB-Lab (parametric humanoid creator) | 1.8.1, 2024-06-08 (FINAL) | github.com/animate1978/MB-Lab | GPLv3 code; AGPLv3 database | 104,990,291 B source zip | Release asset — **Blender 4.0/4.1 ONLY, do NOT install on 5.2.4** |
| CharMorph (MB-Lab successor) | v0.4.0-3, 2025-03-27 | github.com/Upliner/CharMorph | GPLv3 code; per-base licences | 225,754 B | `cat4-character-creation/charmorph/` |
| VRoid sample models — HairSample_Female + HairSample_Male (VRM 0.x proof models) | VRoid beta samples | github.com/madjin/vrm-samples | CC0 | 17,518,216 B + 18,481,892 B | `cat4-character-creation/vrm-sample-models/` |
| Seed-san (official VRM 1.0 sample) | VRM 1.0 sample | github.com/madjin/vrm-samples | VRM Public License 1.0 (credit required) | 10,745,680 B | `cat4-character-creation/vrm-sample-models/` |
| Rain rig (Blender Studio free character rig) | v3.3 | studio.blender.org | CC-BY Blender Foundation | 67,579,177 B zip | Release asset |
| Mixamo (auto-rigger + animation library) | web service | mixamo.com | free Adobe ID; royalty-free incl. commercial | — | `cat4-character-creation/MIXAMO-GUIDE.md` |
| VRoid Studio (anime character creator app) | v2.14 | vroid.com/en/studio | free app (pixiv) | — | link only — **no Linux build** (Windows/Mac/iPad) |
| MakeHuman standalone | 1.3.0, 2024-05-15 | github.com/makehumancommunity/makehuman | AGPL code; CC0 assets/output | — | research only — MPFB2 covers the need; source clone stays in workdir |

Notes:
- **VRM add-on:** manifest min 4.2.0, max 5.4.0 — 5.2.4 is inside the
  range. Use the Extension zip on 5.2.4. (Correction: the repo is
  `saturday06/VRM-Addon-for-Blender`; the hyphenated
  `VRM-Add-on-for-Blender` name 404s.)
- **Cats 5.3.1.0 supersedes 0.19.0.** The old GitHub line
  (absolute-quantum) is dead at 0.19.0 (2021-06-27) and does not support
  modern Blender — the 0.19.0 copy was deliberately NOT staged. 5.3.1.0
  declares Blender 5.2.0–5.4.0 and is the maintainer's final release.
- **MPFB2 is the main realistic human-base route** (same bases/assets as
  MakeHuman, inside Blender). The nightly zip's manifest still reads
  2.0.18. The system assets pack (CC0, 281 MB) is REQUIRED for it to be
  useful. Hair editor fixed for Blender 4.2–5.2 per the 2.0.18 notes.
- **MB-Lab is archived, not working, on 5.2.4.** It declares Blender 4.0.0,
  is discontinued, and its changelog says development moved to CharMorph.
  Its source zip is in the Release as an archive only. If a proof is ever
  wanted, it needs a Blender 4.0/4.1 install.
- **CharMorph is unverified on 5.2.4.** `bl_info` reads Blender 4.4.0
  minimum, no 5.x claim. Try enabling it; if it errors, fall back to
  MPFB2 — do not hand-patch it. Prefer the **Vitruvian (CC0)** base first
  to avoid AGPL propagation from the MB-Lab bases.
- **VRM samples are CC0 / VRM Public License — clean.** The other VRoid
  samples (AvatarSample_A/B/C) are NOT CC0 and were deliberately not
  downloaded. `masc_vroid.vrm` (a male VRoid sample pulled by one lane)
  has an **ambiguous licence and was NOT staged** — it stays in the
  workdir as internal reference only; never redistribute or ship it.
- **Mixamo uploads go to Adobe's servers.** Owner clears each mesh upload;
  never a hero character or likeness sheet. Bipedal humanoids only; only
  the last uploaded character is stored.
- **Paid, noted only:** Human Generator ($68 personal / $128 commercial),
  Daz 3D (paid content), Character Creator 4 ($299), Blender Studio course
  `.blend` files (subscription €11.50/mo — the free Rain rig was pulled
  instead). VRoid Hub is a per-model source (each model carries its own
  creator terms; pixiv account needed) — not bulk-downloaded.

## Release contents (`anime-rig-kit-20261114`)

Files over 50 MB, on the GitHub Release for this repo (tag
`anime-rig-kit-20261114`, target branch `tools/anime-rig-pullin`):

| File | Size | sha256 | Why in Release |
|---|---|---|---|
| `Rigby2D_0.5.1_amd64.AppImage` | 96,979,448 B | `27afa7de71a43e2fe45f27e605176a62b9a559db4b7f5f00f3a105870bdbd6ee` | >50 MB |
| `Rhubarb-Lip-Sync-1.14.0-Linux.zip` | 87,225,003 B | `a9a9074862cff47b2d59b8bf399a678a3b0b74f9452ad6ad94cb292913dd8667` | >50 MB |
| `rhubarb_lipsync_ng-Linux-1.8.2.zip` | 71,247,160 B | `c9fa7b0509912e243e84e5f3d47f919bc3747b880fb8377d2323da6077cf0b31` | >50 MB |
| `MB-Lab-1.8.1-source.zip` | 104,990,291 B | `c55bd8352d88f19fe6b46a9cd020a0b8002d3d0f3fb0b4ded7c3a9d6e3e979b2` | >50 MB (and 4.x-only archive) |
| `mpfb2-latest-nightly.zip` | 44,955,548 B | `816250ba51e6f38e753d2f0dfcac6c852e5a7b67b15e76fd808467e5ceedc492` | with the 281 MB assets pack |
| `makehuman_system_assets_cc0.zip` | 280,737,770 B | `b542127a8e25547c7c29c19f2d1d2adb9a664c80396ecd694095dbc8028a0107` | >50 MB, required by MPFB2 |
| `rain-v3-blender-studio.zip` | 67,579,177 B | `80217f163f6392dc829233d63c2cfb5e1376775bc34101ad14f39631fea70d24` | >50 MB |

Note: all Release-file hashes above were re-verified by this lane from the
files being uploaded. Pull-back for every Release file is its source URL in
the tables above.

## Corrections (where the two lanes disagreed — settled by re-checking the file)

1. **Malt Blender cap:** "caps at Blender 5.0" is WRONG. The downloaded
   zip's `bl_info` reads Blender (5, 1, 0); declared minimum 5.1.0. Malt
   1.0.0 is in range for 5.2.4 (unproven), not capped at 5.0.
2. **"Spring Bones" existence:** "no free add-on called Spring Bones
   exists" is WRONG. It exists (`artellblender/springbones`, updated
   2026-11-07, "Updated to Blender 5x"). Alpha-grade, not a primary pick,
   but staged.
3. **Cats version:** 0.19.0 (2021) is dead; 5.3.1.0 (NeoNeko fork, final
   release, Blender 5.2–5.4) is the current line. 0.19.0 not staged.
4. **VRM repo name:** `saturday06/VRM-Addon-for-Blender` (no hyphen after
   VRM); the hyphenated name 404s.
5. **MMD Tools distribution:** no GitHub Releases exist (tags top at
   v0.7.2); the extensions-platform build 4.5.14 is current.
6. **EL4CTEO target version:** one lane's notes say the skill needs Blender
   5.2 LTS+; the other's say it is written for 5.3. Both readings are in
   the docs; the proof run on 5.2.4 settles it.
7. **MB-Lab on 5.2:** one lane said "test on 4.x first"; the other read the
   file and found it declares Blender 4.0.0 and is discontinued. Settled:
   4.0/4.1 only, do not install on 5.2.4.

## Proof queue (for the parent — sequential Blender proofs, no Blender was run here)

1. COA Tools 2 v2.3.0 on 5.2.4 — install, build a minimal puppet from two
   real cut pieces, confirm automesh + bones + sprite swap work, no Python
   errors. If it fails, fall back to Blender 5.1 for the COA step or patch
   per the fork's issue tracker — do not silently hand-tool a replacement.
2. Rhubarb Lipsync NG 1.8.2 on 5.2.4 — install, run on a real dialogue clip
   with a GP mouth Time Offset setup; confirm the bundled binary runs and
   keys bake. Compare against pointing it at the standalone Rhubarb 1.14.0.
3. Built-in look recipe — Shader-to-RGB cel + Line Art on a real character
   (zero install, baseline look), then MochiToon vs Painterly anime-cel on
   the same character, same pose.
4. EL4CTEO `toon_setup.py` on 5.2.4 — run it and see if it errors (written
   for 5.3 per its text).
5. Wiggle 2 RTX 2.4.0 — enable on a hair/dread bone chain, scrub a head
   tilt, bake, check the bake is clean. Then pick ONE spring solver for the
   rigs; keep the others as fallbacks.
6. EaseIt 2.0.3 / Animation Auto Offset 1.5.0 / Jiggle Physics 4.5.3 /
   Wiggle Bones 1.1.2 — confirm each registers on 5.2.4.
7. AnimAide v1.0.39 — one attempt to load on 5.2.4; if it fails, drop it.
8. Dynamic Skinning 0.1.2 — confirm it runs AND decide whether no-bake
   blocks it for final shots (preview-only until then).
9. VRM add-on 4.10.5 — import HairSample_Female (VRM 0.x) and Seed-san
   (VRM 1.0); confirm bones / MToon materials / blend shapes arrive. Then
   Cats 5.3.1.0 Fix Model on an imported VRM.
10. MPFB2 nightly — install, load the assets pack, generate one male and
    one female base, confirm the hair editor works on 5.2.
11. CharMorph 0.4.0-3 — try enabling on 5.2.4; if it errors, fall back to
    MPFB2, do not hand-patch.
12. Malt 1.0.0 — needs OpenGL 4.5 + a real GPU on the proof machine.
13. SakugaGP + Grease Pencil Tools — install all, confirm each registers.
14. GP Tween vs the no-interpolation rule — generate inbetweens for a real
    head-tilt / point move, own-eyes check every frame; owner judges.
15. PD Toon Kit Lite — needs a browser lane to fetch the 13 kB zip first
    (steps in `cat2-3d-anime-look/pd-toon-kit-lite/README-NOT-DOWNLOADED.md`).
16. MB-Lab 1.8.1 — do NOT proof on 5.2.4 (4.0/4.1 only).

## Not staged (deliberately left out of the repo)

- `masc_vroid.vrm` — ambiguous licence; workdir internal reference only.
- CATS 0.19.0 zip + extracted copy — dead 2021 line, superseded by 5.3.1.0.
- MB-Lab 1.8.1 git clone (278 MB) — the 105 MB source zip is in the
  Release instead.
- MakeHuman 1.3.0 source clone (141 MB) — research only; MPFB2 covers it.
- Rain rig extracted copy (65 MB) — the zip is in the Release instead.
- Top-level duplicate COA Tools 2 zips — byte-identical to the copies in
  `cat1-2d-rig/coa-tools2/` (sha256-verified); one copy staged.
- Top-level duplicate Seed-san.vrm — byte-identical to the copy in
  `cat4-character-creation/vrm-sample-models/`; one copy staged.
- Cat-3 source clones (`github/animaide`, `github/wiggle-2-source`) and the
  old Wiggle 2 GitHub release zip v2.1.5 — the Extensions zips are the
  distribution; clones stay in the workdir.

## Workdir (lane bookkeeping, not in the repo)

`~/workspace/_anime-rig-pullin-20261114/` — `CHECKPOINT.md` (progress log),
`downloads/` (all pulled files incl. the not-staged ones above, both lanes'
originals). If the repo copy is ever lost, re-stage from here or re-pull
from the source URLs in the tables above.
