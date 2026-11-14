# Category 5 — Spine2D Ecosystem + Free 2D Skeletal / Mesh-Deform Systems — TOOL NOTES

Pulled: **2026-11-14** · Download dir: `~/workspace/_anime-rig-pullin-20261114/downloads/cat5-spine2d/`
Rule followed: FREE only, no card, no payment, no account sign-ups of any kind. Licence never gates use — source URL + licence logged honestly per item.
No Blender was run for this pull (RAM-tight VM; parent does all proofs). Nothing was written into the dream-girl repo clone.

## ⚠️ TWO CORRECTIONS TO THE BRIEF — READ FIRST

1. **Spine Runtimes are NOT BSD-licensed.** The brief said "BSD licence" — that is wrong. The repo's licence is the proprietary **Spine Runtimes License Agreement** (last updated April 5, 2025; GitHub API reports licence `other` / `NOASSERTION`). Its terms: integration/derivative works are permitted under §2 of the Spine Editor License Agreement, and otherwise **each user of the Products must obtain their own Spine Editor license**. The source is public and readable, but using the runtimes in a shipped product legally requires a Spine Editor licence. Logged honestly below; the runtimes are still pulled as the format reference + playback code, with the licence flag attached.
2. **The Spine editor has NO free route that reaches the job.** The trial cannot save or export anything (see §Trial verdict). The free equivalents that cover the work are **DragonBones runtimes (MIT) + COA Tools 2 (already pulled, cat1) + Inochi2D/nijigenerate/Umamo/Ayatsuri2D (BSD/GPL)** — see "What covers the job" below.

## What covers the job (the gap is NOT left open)

The lizznull technique (character split into mesh parts — head, Hair_front, Eye_L, Hand, Middle_finger, Pinky — mesh vertices/triangles per part, then bone posing) is a **mesh-deform skeletal rig**. In this pull:
- **Inside Blender (the show pipeline): COA Tools 2 v2.3.0** — already pulled in cat1. It does exactly this in Blender: cut pieces → auto-mesh per piece → bones + weights + IK → sprite swap. The parent proves the lizznull part-split + bone posing on our material with COA Tools 2. Nothing in this category replaces that.
- **Outside Blender (playback / reference): Spine Runtimes (format + playback code) + DragonBones runtimes (MIT, the direct free Spine equivalent)** — for playing Spine/DragonBones animations in Godot, on the web, or in C++ apps. Not Blender tools.
- **Standalone mesh-deform rigging editors (free, Linux): Inochi Creator, nijigenerate, Umamo, Ayatsuri2D (source)** — Live2D-style puppet rigging: layered art → meshes → deformers/parameters → physics. Their output formats (inochi2d/nijilive `.inp`, Live2D `.moc3`) are for real-time puppets/VTubing, not Blender scenes. Value here: (a) learn/steal the mesh-deform rigging method and apply it in COA Tools, (b) a live-puppet route if the show ever wants a VTuber-style presenter, (c) a second opinion on how a rig should behave. They do not render the show's episodes.
- **Vector 2D animation with bones: Synfig Studio** — free, Linux AppImage, skeleton/bone + cutout workflow in its own editor. A fallback 2D animation surface, not a Blender wire-in.

## Downloaded tools

### 1. Spine Runtimes — branch 4.3, sparse subset (playback runtimes + format reference)
- **What it does:** The official playback runtimes for Spine: load Spine skeleton data (JSON/`.skel` + atlas) exported from the Spine editor and render the animations in a game/app. Also the authoritative reference for the Spine JSON format.
- **Source:** https://github.com/EsotericSoftware/spine-runtimes — default branch `4.3`, last push 2026-11-10. Full repo is ~617 MB (GitHub API `size` 631,807 KB); pulled as a **sparse shallow clone** of the subsets that matter, 187 MB on disk.
- **Version downloaded:** branch `4.3`, HEAD `405f43295b5832e86d9df3a80beb6bc9df772312` (2026-11-10 22:50:44 +0100, "[unity] Fixed a compile error on Unity 6000.6 regarding entityId").
- **Licence:** **Spine Runtimes License Agreement (proprietary, NOT BSD, NOT open-source)** — verified in `repo/LICENSE` in the download. Key terms (last updated April 5, 2025): integration/derivative works permitted under §2 of the Spine Editor License Agreement; otherwise each user of the Products must obtain their own Spine Editor license; redistribution must include the licence + copyright notice. GitHub API licence field: `other` / `NOASSERTION`.
- **Files:** `spine-runtimes/repo/` — sparse checkout: `spine-ts/` (TypeScript core + webgl/phaser/pixi runtimes — the web player path), `spine-c/`, `spine-cpp/` (reference C/C++ implementations), `spine-godot/` (Godot 4 playback), `examples/` (example skeletons incl. Spineboy — exported JSON + atlases usable as format test data WITHOUT the editor), `LICENSE`, `README.md`, `CHANGELOG.md`. Skipped deliberately: `spine-unity`, `spine-ue`, `spine-ios`, `spine-android`, `spine-flutter`, `spine-libgdx`, `spine-monogame`, `spine-sdl`, `spine-sfml`, `spine-haxe`, `spine-xna` (engine-specific, bulk; re-add by extending the sparse checkout if a target engine is chosen).
- **Blender fit:** NONE directly — these runtimes are for game engines, not Blender. There is no Spine importer for Blender in this repo. Fit for the show: (a) play Spine animations in Godot/web from Spine exports, (b) read the JSON format to understand exactly what a Spine mesh rig is, (c) the `examples/` skeletons are the only Spine-format test data we can legally hold without buying the editor (they ship in the repo).
- **Install:** Not a Blender install. Godot: follow `spine-godot/README.md` in the checkout (GDExtension build). Web: `spine-ts` npm packages (`@esotericsoftware/spine-core` etc.) per `spine-ts/README.md`. C/C++: CMake via `SpineConfig.cmake.in`.

### 2. DragonBonesJS — master, MIT (the free Spine-equivalent runtime, TypeScript/JavaScript)
- **What it does:** DragonBones runtime for web/JS engines: load DragonBones armature data (`.json` + atlas) and play skeletal + mesh-deform animations. Engine bindings included for PixiJS, Phaser, Cocos, Egret, Hilo, ThreeJS. DragonBones is the direct free Spine equivalent; its editor can even import Spine projects.
- **Source:** https://github.com/DragonBones/DragonBonesJS — pushed 2026-01-23; latest GitHub *release* is stale (V3.0.1, 2015-01-06 — releases are not maintained, the code is), so pulled as a shallow clone of master.
- **Version downloaded:** master HEAD `64b6c69` (2025-05-24, "change website"). 132 MB on disk — the bulk is the per-engine demo/asset dirs (`Pixi/` 33 MB, `Phaser/` 30 MB, `Cocos/` 22 MB, `Egret/` 19 MB, `Hilo/` 3.9 MB); the core runtime is `DragonBones/` (804 KB) + `docs/`.
- **Licence:** MIT (verified via GitHub API + repo `LICENSE`).
- **Files:** `dragonbones-js/repo/` (full master tree, depth 1).
- **Blender fit:** NONE directly — a web/game runtime, not a Blender tool. Fit: the free playback side of a DragonBones rig; if a rig is ever built in the DragonBones editor (Windows/Mac), this is what plays it on the web. The `docs/` + engine examples are also a readable reference for how mesh-deform armatures are structured.

### 3. DragonBonesCPP — master, MIT (C++ runtime)
- **What it does:** DragonBones runtime for C++ engines (Cocos2d-x family and similar): same armature/mesh playback as the JS runtime, native.
- **Source:** https://github.com/DragonBones/DragonBonesCPP — pushed 2025-07-04.
- **Version downloaded:** master HEAD `f696143` (2025-07-04, "Merge pull request #201"). 29 MB on disk.
- **Licence:** MIT (verified via GitHub API).
- **Files:** `dragonbones-cpp/repo/`.
- **Blender fit:** NONE directly — engine runtime. Kept because it is the C++ half of the free Spine-equivalent playback story.

### 4. Godot-DragonBones — master, MIT (Godot playback plugin)
- **What it does:** Godot plugin that plays DragonBones armatures inside Godot — the Godot-side equivalent of `spine-godot` for the DragonBones format.
- **Source:** https://github.com/DragonBones/Godot-DragonBones — pushed 2026-03-01. GitHub API repo `size` 555,731 KB is full history; the depth-1 clone is 4.6 MB.
- **Version downloaded:** master HEAD `0e65581` (2025-09-26). 4.6 MB on disk.
- **Licence:** MIT (verified via GitHub API).
- **Files:** `godot-dragonbones/repo/`.
- **Blender fit:** NONE directly — Godot playback. Relevant only if the show's interactive/game side lands in Godot.

### 5. DragonBones official site repo — master (editor download path, verified from source)
- **What it is:** The source of the official DragonBones website (https://dragonbones.github.io) — cloned to verify the editor's download path and licence from the source itself, not from aggregators.
- **Source:** https://github.com/DragonBones/dragonbones.github.io — pushed 2025-03-11.
- **Version downloaded:** master HEAD `2c5d175` (2025-03-11). 271 MB on disk; bulk is `demo/` (107 MB of demo media), `en/` (25 MB) and `cn/` (22 MB) docs, `webEditor/` (6.0 MB — a web-based editor build shipped on the site), `player/` (1.8 MB), `viewer/` (700 KB).
- **Licence:** NONE declared on this repo (GitHub API `license: null`). The site content is Egret Technology's; the runtimes it links are MIT (see items 2–4).
- **Editor download path (verified from the cloned site itself, 2026-11-14):** the site's download pages link the editor's old versions to Egret's download page — `http://www.egret.com/downloads/dragonbones.html` ("历史版本下载" / "Download old version", https://www.egret.com/en/downloads/dragonbones.html) — and link the runtimes to their GitHub repos (DragonBonesCPP, DragonBonesJS, DragonBonesAS, DragonBonesCSharp) plus a "DragonBones DesignPanel v3.0.1" button to https://github.com/DragonBones/DesignPanel. There is NO direct editor installer file in this repo and no Linux build anywhere in it. The site also ships a `webEditor/` (6.0 MB) build — a web-based editor on the site itself.
- **Blender fit:** NONE — reference only. Kept because it is the only first-party record of where the DragonBones editor lives and what it claims.

### 6. Inochi Creator — v0.8.6, Linux (free open-source Live2D alternative — the rigging editor)
- **What it does:** Rig layered 2D art into a live puppet: meshes warped per part, parameters/keyforms, deformers, physics (hair/clothes swing), dynamic masking, real-time lighting — the mesh-deform puppet method, free and open. Native Linux build. This is the closest free, Linux-native equivalent to Live2D Cubism's rigging workflow.
- **Source:** https://github.com/Inochi2D/inochi-creator — default branch `v0_8`, BSD-2-Clause, pushed 2025-06-16. Docs: https://docs.inochi2d.com
- **Version downloaded:** v0.8.6, released 2024-09-18. File `inochi-creator/inochi-creator-linux.zip` (22,341,517 bytes — **exact match** to the release asset size). No publisher SHA-256 is published for this asset (GitHub API `digest: null`) — size match is the verification; computed SHA-256: `799b989d5fece71f50eafb480f6efbc95d80b0cb79e907b486b39dd9e4eef86f`. `unzip -l` confirms the archive holds the `inochi-creator` binary (30,869,456 bytes) + `i18n/` translations.
- **Licence:** BSD 2-Clause (verified via GitHub API + project docs: "free, BSD 2-clause licensed software… you may not remove the license text"). Models made with it carry NO licence claim from Inochi2D — you licence your own models.
- **Install:** unzip, run the `inochi-creator` binary (needs OpenGL 3.2; 64-bit only). Stable stream; nightly builds exist on GitHub for newer features (nightlies can corrupt files — docs warn against them for real work).
- **Blender fit:** Standalone editor, not a Blender add-on. Its `.inp` puppets are for real-time use (games/VTubing via the Inochi2D SDK), not Blender scenes. Value for the show is method + a live-puppet route; the Blender-side equivalent remains COA Tools 2.
- **Status note:** Inochi2D 0.9 is in progress (NLnet-funded, new UI toolkit `libsoba`, Godot/Unity/Web targets). The 0.8 line is continued by the nijigenerate fork below — treat nijigenerate as the actively-developed continuation and Inochi Creator 0.8.6 as the stable reference.

### 7. Inochi Session — v0.8.7, Linux (the performer: drive a puppet live)
- **What it does:** Use an Inochi2D puppet for livestreaming/teleconferencing: maps face/body tracking data onto the rig in real time.
- **Source:** https://github.com/Inochi2D/inochi-session — BSD-2-Clause.
- **Version downloaded:** v0.8.7, released 2024-09-19. File `inochi-session/inochi-session-linux.zip` (19,410,367 bytes — **exact match** to the release asset size). No publisher SHA-256 published; computed SHA-256: `195e23a4da6771fbef30b9555cf0e4895817e953b90453560ce1e25b0a8d290e`.
- **Licence:** BSD 2-Clause (same project as Creator).
- **Install:** unzip, run the `inochi-session` binary.
- **Blender fit:** NONE — live-performance tool. Included because the brief's "Live2D-style VTuber rigging concepts" include the performance side; if the show ever does a live puppet segment, this is the free player. Not needed for episode production.

### 8. nijigenerate — v1.0.0-beta4, Linux (the actively-developed Inochi2D continuation)
- **What it does:** 2D rigging editor for the nijilive puppet format, derived from Inochi2D (v0.8) technology: rig models for games or real-time VTubing use. Same mesh/deformer/parameter/physics method as Inochi Creator, under active development (pushed 2026-11-09).
- **Source:** https://github.com/nijigenerate/nijigenerate — BSD-2-Clause.
- **Version downloaded:** v1.0.0-beta4, released 2026-10-10. File `nijigenerate/nijigenerate-linux-x86_64.zip` (36,990,439 bytes — **exact match** to the release asset size).
- **Licence:** BSD-2-Clause (verified via GitHub API).
- **Install:** unzip, run the binary. Linux x86_64, Windows, macOS builds on the same release.
- **Blender fit:** Standalone editor, same caveat as Inochi Creator. **Top pick among the standalone puppet editors in this pull** — newest release (Oct 2026), actively pushed, Linux-native, BSD licence.
- **SHA-256:** `0616c430230740bfd2a4e182c3ab4878358ccfd1a30380e70d349c4d7bafc7bf` — **matches the publisher digest exactly**. `unzip -l` confirms the archive holds the `nijigenerate` binary (65,140,784 bytes) + `i18n/` translations.

### 9. Umamo — v0.5.0, Linux x64 .deb (free Live2D .cmo3/.moc3-compatible editor, ALPHA)
- **What it does:** Cross-platform rigging editor for 2D puppet animation built as a drop-in replacement for the Live2D Cubism Editor: opens and saves `.cmo3` projects byte-compatible with the official editor (tested Cubism Editor 4.2–5.4) and imports/exports runtime `.moc3` (+ sidecars). This is the only free editor in this pull that speaks Live2D's own file format — a rig built here opens in VTube Studio and other Cubism-compatible apps unchanged.
- **Source:** https://github.com/umamoorg/umamo — GPL-3.0, pushed 2026-11-14 (today — very active). Site: https://www.umamo.org
- **Version downloaded:** v0.5.0, released 2026-11-07. File `umamo/umamo-linux-x64-0.5.0.deb` (160,431,006 bytes — **exact match** to the release asset size) + `umamo/SHA256SUMS.txt` (1,406 bytes, publisher checksums).
- **Licence:** GPL-3.0 (verified via GitHub API).
- **Install:** `sudo apt install ./umamo-linux-x64-0.5.0.deb` (Debian 12+/Ubuntu 22.04+/Mint 21+), or the `.tar.gz`/`.jar` on the same release. SHA-256 verified OK against the publisher `SHA256SUMS.txt` (`umamo-linux-x64-0.5.0.deb: OK`); computed SHA-256 `8c2e5ab658b32945b9b7b59293d01cb2e30e055811b0a2b0980e5ae994437db9`. `dpkg-deb --info` confirms Package `umamo`, Version `0.5.0`, Section `graphics`.
- **Blender fit:** Standalone editor, same caveat as Inochi Creator. **Status: ALPHA** (project's own word) — animation support is on the roadmap for Summer 2027; modelling/rigging is the current work. Do not build show-critical rigs on it until a parent proof; its value right now is the moc3-compatible format bridge + watching the project.
- **SHA-256:** `8c2e5ab658b32945b9b7b59293d01cb2e30e055811b0a2b0980e5ae994437db9` — verified `OK` against the publisher SHA256SUMS.txt.

### 10. Synfig Studio — v1.5.5, Linux AppImage (free vector 2D animation with bones)
- **What it does:** Free open-source vector 2D animation studio: bones/skeleton system, cutout + vector tweening, layers, sound sync — a self-contained 2D animation program (not a Blender add-on). The "skeleton" layer + bone system is its skeletal-animation side.
- **Source:** https://github.com/synfig/synfig — GPL-3.0 (repo API; Wikipedia lists GPL-2.0-or-later for the project historically — the repo's own licence field is GPL-3.0, which is what is logged here).
- **Version downloaded:** v1.5.5, released 2026-03-16. File `synfig/SynfigStudio-1.5.5-2026.03.15-linux64-79bf7.appimage` (115,539,968 bytes — **exact match** to the release asset size) + `synfig/checksum-sha256.txt` (publisher checksums).
- **Licence:** GPL-3.0 (verified via GitHub API).
- **Install:** `chmod +x SynfigStudio-*.AppImage` and run — no install, no package manager.
- **SHA-256 verified OK against the publisher file** (`SynfigStudio-1.5.5-2026.03.15-linux64-79bf7.appimage: OK`); computed SHA-256 `b85aabc26f690a0c150d2143c656c17f358b73abbedf8d01007f15a7a95740e9`, identical to the publisher's listed hash.
- **Blender fit:** NONE directly — separate animation program. Fallback 2D surface if a shot wants vector tweening outside Blender; its `.sif` format does not round-trip to Blender. Lowest priority in this category, included because it is the only free Linux-native 2D animation program with a bone system in the pull.

### 11. Ayatsuri2D — v0.6.0 source (free Live2D moc3 editor; NO prebuilt binary obtainable)
- **What it does:** Free open-source rigging editor for Live2D-style models: layered art (PSD/Krita/Clip Studio) → meshes (auto mesh follows the outline, points slide over the art), warp + rotation deformers, parameters with keyforms/2D pads, physics, animation scenes/expressions, render to GIF/PNG/video. Reads/writes `.moc3` (3.0–5.3), `physics3`, `motion3`, `exp3`, `.cmo3` projects, and its own documented open `.aom` format; speaks Cubism Editor's integration API so VTube Studio connects unchanged. No account, no subscription, no licence restrictions on exported models. Self-described status: "Ready for real rigging", used on real models; blend shapes were next in 0.6.0. Light: a 356-mesh model opens in 1.6 s on 2 cores + integrated graphics (project's measured numbers).
- **Source:** https://github.com/secr3t/ayatsuri_2d — GPL-3.0, pushed 2026-11-04. (Note: the `Yoru-KenomoVT/ayatsuri_2d` path in the README badges and secondary sources 404s via the GitHub API — the live repo is `secr3t/ayatsuri_2d`.)
- **Version downloaded:** v0.6.0 source, tag `v0.6.0`, HEAD `68aa88722cb62b30a3d953bf1ade57a7a57640e1` (2026-10-30, "Merge pull request #44"). 14 MB on disk. Rust project (`Cargo.toml`, `crates/`, `apps/`); the runtime crate is Apache-2.0 so closed games can embed it, the editor stays GPL-3.0.
- **Why source-only: NO prebuilt Linux build could be obtained.** The repo has tags (v0.6.0 latest) but **no GitHub Releases at all** (releases endpoint → 404); the README promises a Linux AppImage/`.deb`/`.rpm`/`.tar.gz` on the releases page and at https://ayatsuri-2d.org/download/ — but that download page returned **HTTP 410 (gone)** when fetched 2026-11-14, and the site root (crawled 2026-11-01) shows no download links. This matches the AlternativeTo listing ("Discontinued", users asking if the app went down). The project site and repo are alive (pushed 2026-11-04), but its distribution is down at pull time.
- **Licence:** GPL-3.0 (verified via GitHub API; `LICENSING.md` in the clone).
- **Install:** build from source — needs a recent stable Rust toolchain (`rustup.rs`), per README §Build from source (in the clone: `ayatsuri2d/repo/README.md`). No binary to install.
- **Blender fit:** Standalone editor, same caveat as Inochi Creator. If it builds, it is the most Live2D-complete free editor in this pull (moc3 in/out + animation scenes + render). Parent decision needed: build from source, or hold until distribution returns.
- **Status caution:** young project with dead distribution — verify the build before relying on it.

## NOT downloaded (evaluated, with reason)

### Spine 2D editor — TRIAL EVALUATED HONESTLY (research only, NOT downloaded)
- **Official pages read 2026-11-14:** trial download page https://esotericsoftware.com/spine-download and purchase page https://esotericsoftware.com/spine-purchase.
- **What the trial allows:** ALL Spine Professional features are available in the trial — bones, IK, meshes, free-form deformation, weights, skins, paths, dopesheet, graph editor. Builds for 64-bit Windows, Apple Silicon + Intel Mac, 64-bit Intel/AMD Linux. The trial ships with example projects that include exported JSON animation data + texture atlases, usable to evaluate how the Spine Runtimes work.
- **What it CANNOT do:** **cannot save projects, cannot pack textures, and cannot export animation data, images, or video.** That is the whole production pipeline — nothing made in the trial can leave the trial. There is NO free plan.
- **Time limit / account:** No time limit is stated anywhere on the official trial page (do not claim one exists). Internet is required for installation and activation (per the maker's own docs, via third-party trackers). No account/card step was encountered because the installer was NOT downloaded, per this task's rules — the owner must never be given account homework, and the trial is useless for production anyway.
- **Prices (secondary sources only — official page is final word):** trackers that checked the maker's pages 30 Sept 2026 list Essential $99 / Professional $449 (list prices) with discounted one-time prices of $69 / $379 reported elsewhere; Enterprise $2,499/yr base + $379/user. The official purchase page text I read on 2026-11-14 did not expose prices in its readable text. **No purchase is recommended and none is requested.**
- **VERDICT: DO NOT USE for production.** The trial is good for exactly two things: (1) learning the Spine mesh-rigging workflow firsthand (the lizznull method, in its native tool), (2) evaluating the runtimes with the bundled example exports. It cannot produce a single usable frame for the show. The free cover is DragonBones + COA Tools 2 + Inochi2D-family (above). If the owner ever wants the real Spine editor, that is a purchase decision for him alone — never presented as a next step here.

### DragonBones Pro editor 5.6.2 — NOT downloaded (no Linux build; project effectively unmaintained)
- **What it is:** The DragonBones editor (Egret Technology): skeletal + mesh animation, imports PSD layers and Spine/Cocos data, exports atlas + JSON, previews in-engine. Free.
- **Why not downloaded:** the editor ships for **Windows and macOS only — no Linux build exists** (confirmed across the official site, TleApps, and community listings). A Windows installer cannot run on this Linux VM and is useless to the phone-only owner here. No account or payment is needed for it — the blocker is platform + maintenance, not price.
- **Maintenance status:** community consensus is "not developed anymore / publisher dropped support, use Spine instead" (Slant, repeated). Last editor version seen is 5.6.2 (MajorGeeks mirror). The DragonBones name has since become **LoongBones** — and per the Defold forum (Oct 2025) LoongBones "isn't free anymore, it's turned into a paid AI slop" and "no longer open source". The free DragonBones era is the 5.6.2 editor + the MIT runtimes pulled above.
- **Download path (for a Windows/Mac machine, if ever wanted):** official site https://dragonbones.github.io (site repo cloned in item 5) or the MajorGeeks mirror for 5.6.2. The runtimes (items 2–4) are the part that stays free and open — they are what was pulled.

### Spriter (BrashMonkey) — NOT downloaded (free version exists; no verified free Linux installer obtained)
- **What it is:** 2D skeletal/modular animation tool: bones, IK, tweening curves, onion skinning, character maps/skins, frame-by-frame features. Free version exists; Pro is a one-time $59 (Construct store listing, version 20261022, 22 Oct 2026, listed compatible Windows/Mac/Linux, 440 MB).
- **Why not downloaded:** no direct free-Linux-installer URL could be verified from a readable source in this run (the free download lives on brashmonkey.com; the store listing I read is the paid Pro). The free version's exact limits were not established from a source I could read — not claimed here. Record only; do not buy Pro.
- **Note:** Spriter has no mesh deformation (it is bone + sprite-piece animation, not Spine-style mesh warp) — for the lizznull mesh workflow it is a weaker fit than DragonBones/COA Tools anyway.

### Live2D Cubism Editor — NOT downloaded (proprietary, Windows/Mac only, capped FREE version)
- **What it is:** The industry-standard Live2D rigging editor. FREE version is permanent, but capped: 1 texture file max 2048 px, 100 ArtMesh objects, 30 motion parameters, 50 deformers, 30 parts; exceeding the caps prevents saving. A 42-day PRO trial runs once per PC, then it falls back to FREE. PRO is a subscription (~$13.15/mo for individuals). Windows/Mac only — no Linux build. Commercial use of FREE is limited to general users / small enterprises under ¥10M annual sales.
- **Why not downloaded:** proprietary, no Linux build, and the FREE caps are too small for a full show character (a Tammy/Janae rig would blow past 30 parts / 100 ArtMeshes fast). The free cover is Inochi2D-family + Umamo + Ayatsuri2D (items 6, 8, 9, 11), which do the same mesh-deform job with no caps. Recorded for completeness only.

### Spine-format converter (SpineSkeletonDataConverter) — NOT downloaded
- `wang606/SpineSkeletonDataConverter`: converts Spine skeleton data between versions 3.5–4.2, JSON ↔ binary `.skel`. Licence **PolyForm Noncommercial 1.0.0** (noncommercial use only). Only useful if you already hold Spine files — we don't, and the trial can't export any. Not pulled.

## The lizznull workflow — note (technique, not a download)
- The parent already studied the Short (~11:30 CT, 2026-11-14). Method as briefed: character split into mesh parts (head, Hair_front, Eye_L, Hand, Middle_finger, Pinky), mesh vertices/triangles added per part, then bone posing. A web search for the lizznull channel/page on 2026-11-14 surfaced only generic Spine tutorials — no lizznull channel or video page text was found to cite, so no channel/video link is claimed here. Per the brief, no further time was spent chasing video content.
- **This is proven by the parent in Blender with COA Tools 2 (already pulled)** — cut pieces → per-piece mesh → bones/weights → pose. The Spine/DragonBones/Inochi tools in this pull are the reference for what "good" looks like (mesh density, weight falloff, deformer behaviour), not the prover.

## Blender / pipeline fit summary

| Tool | Version | Licence | Runs on Linux? | Blender wire-in? | Role here |
|---|---|---|---|---|---|
| Spine Runtimes (subset) | 4.3, HEAD 405f432 | Spine Runtimes Licence (proprietary) | Source (build) | No — engine playback | Format reference + Godot/web playback |
| DragonBonesJS | master 64b6c69 | MIT | Source | No — web runtime | Free Spine-equivalent playback (web) |
| DragonBonesCPP | master f696143 | MIT | Source | No — C++ runtime | Free Spine-equivalent playback (native) |
| Godot-DragonBones | master 0e65581 | MIT | Source | No — Godot plugin | DragonBones playback in Godot |
| DragonBones site repo | master 2c5d175 | None declared | — | No — reference | Official editor download path record |
| Inochi Creator | 0.8.6 | BSD-2-Clause | Yes (zip) | No — standalone editor | Mesh-deform puppet rigging, stable ref |
| Inochi Session | 0.8.7 | BSD-2-Clause | Yes (zip) | No — live player | Live puppet performance |
| nijigenerate | 1.0.0-beta4 | BSD-2-Clause | Yes (zip) | No — standalone editor | TOP PICK standalone puppet editor |
| Umamo | 0.5.0 | GPL-3.0 | Yes (.deb) | No — standalone editor | moc3-compatible editor, ALPHA |
| Synfig Studio | 1.5.5 | GPL-3.0 | Yes (AppImage) | No — separate program | Vector 2D + bones fallback |
| Ayatsuri2D | v0.6.0 source | GPL-3.0 | Build from source (Rust) | No — standalone editor | moc3 editor, build-or-hold (distro dead) |
| Spine editor trial | — | Proprietary | Yes (installer) | No — NOT downloaded | Learning/eval only; cannot save/export |
| DragonBones Pro editor | 5.6.2 | Free (proprietary) | **No — Win/Mac only** | No — NOT downloaded | Unmaintained; runtimes are the free part |
| Spriter free | — | Free / Pro $59 | Claimed Win/Mac/Linux | No — NOT downloaded | Limits unverified; no mesh deform |
| Live2D Cubism FREE | 5.3.04 | Proprietary | **No — Win/Mac only** | No — NOT downloaded | Capped FREE; covered by Inochi family |

## Proof decisions needed (for the parent)
1. **COA Tools 2 mesh-deform proof (the actual lizznull proof):** on a real cut piece (Quezada or Tammy), split into mesh parts, add mesh vertices/triangles per part, bone-pose it, own-eyes gate. This is the parent's Blender proof — nothing in this category substitutes for it.
2. **nijigenerate smoke test (Linux):** unzip `nijigenerate-linux-x86_64.zip`, run it, rig one cut piece (e.g. a Tammy head crop) with a mesh + one parameter, confirm it runs on this Linux and the method reads across to COA Tools. If it runs, it becomes the reference rigging bench.
3. **Inochi Creator 0.8.6 smoke test:** same check as (2) on the stable build; compare against nijigenerate and keep the better one as the reference.
4. **Umamo 0.5.0 install test:** `sudo apt install` the .deb (after SHA-256 verifies), open it, confirm it launches on this Linux. ALPHA — evaluate only; do not build show rigs on it yet.
5. **Ayatsuri2D decision:** build from source — needs a recent stable Rust toolchain (`rustup.rs`); the clone is at `ayatsuri2d/repo/` (v0.6.0). No prebuilt binary exists to download (releases page repo 404s, download page 410). If the build works, it is the most Live2D-complete free editor here; if it doesn't, hold it and do not let it block the COA Tools proof.
6. **Spine runtime example playback (optional, Godot/web):** load an `examples/` skeleton (e.g. Spineboy JSON + atlas) with `spine-ts` web player or `spine-godot` to prove the runtime subset works — only if a Godot/web playback route is wanted. Not needed for episode production.
7. **DragonBones editor decision:** no Linux build — do NOT chase it. If a Windows/Mac machine is ever available, the 5.6.2 editor is the free route to authoring DragonBones rigs; the MIT runtimes here already play them.

## Workspace note
- Total of this lane's downloads: **974 MB** on disk (`du -sh`): spine-runtimes 187 MB, dragonbones-js 132 MB, dragonbones-site 271 MB, dragonbones-cpp 29 MB, godot-dragonbones 4.6 MB, inochi-creator 22 MB, inochi-session 19 MB, nijigenerate 36 MB, umamo 154 MB, synfig 111 MB, ayatsuri2d 14 MB. Disk after pull: 48 GB free.
- The `dragonbones-site/repo/demo/` dir (107 MB) is demo media for the website; if disk pressure hits, it is the first thing to trim (the editor-path record lives in the HTML/docs, not the demos) — but it was left intact in this pull.
- One download batch was killed by SIGTERM mid-run (after ~473 s) — the five git clones had finished, the release downloads were part-done (inochi + nijigenerate complete, umamo .deb partial at 32,977,937 of 160,431,006 bytes, synfig not started). The umamo .deb was re-downloaded with `--clobber` and synfig fetched in a follow-up run, both verified against publisher checksums; resume-never-restart was followed — nothing was re-cloned.

## Verification log (all closed)
- [x] Umamo .deb re-download: 160,431,006 bytes (exact), SHA-256 `OK` vs publisher SHA256SUMS.txt
- [x] Synfig AppImage: 115,539,968 bytes (exact), SHA-256 `OK` vs publisher checksum-sha256.txt (`b85aabc2…95740e9`)
- [x] nijigenerate SHA-256 `0616c430…7bafc7bf` — matches publisher digest exactly
- [x] Spine `repo/LICENSE` read from the downloaded file — proprietary Spine Runtimes License Agreement, last updated April 5, 2025, "each user of the Products must obtain their own Spine Editor license"
- [x] DragonBones site grep: editor downloads point to Egret (`egret.com/downloads/dragonbones.html`, "Download old version"); runtimes link to GitHub; DesignPanel v3.0.1 linked
- [x] Ayatsuri2D: tags exist (v0.6.0 latest), zero GitHub Releases; source cloned at v0.6.0 (HEAD `68aa887`); README read (build needs recent stable Rust); download page https://ayatsuri-2d.org/download/ returns HTTP 410, site root live but link-less
- [x] `unzip -l`: inochi-creator zip holds the `inochi-creator` binary (30,869,456 bytes); nijigenerate zip holds the `nijigenerate` binary (65,140,784 bytes)
- [x] Inochi zips: sizes exact vs release assets; computed SHA-256s recorded in §§6–7 (no publisher digest exists to compare against)
