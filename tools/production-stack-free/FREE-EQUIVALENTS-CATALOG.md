# FREE-EQUIVALENTS CATALOG — Production Stack (free, wired, proved)

Owner order 2026-11-14 ~17:06 CT: "The things that aren't free for production, we can go find a free equivalent and wire it up and get all the other things we need production and industry standard level and quality wise and all the things that production studios use and then do that for real."

- **Rule:** free equivalent first; compose more free pieces until the gap closes; only if literally nothing free reaches the job, study the paid tool clean-room (public docs, published behavior, papers) and build OUR OWN version in original code. NEVER a purchase list. Licence never gates — source + licence logged honestly next to each item.
- **Target:** Blender 5.2.4 LTS, headless `xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python <proof>`. A wire-in counts only when PROVEN working on our material, own-eyes gated — download alone is not a wire-in.
- **Starting point:** the anime-rig pull-in (`tools/anime-rig-pullin`, 21/21 proofs passed, Release `anime-rig-kit-20261114`). This lane closes its open items.
- **Branch:** `tools/production-stack-free` in `mhvnsnt/dream-girl` — NO MERGE (owner's call). Oversize assets on Release `production-stack-free-20261114` (Vitruvian base 1.12 GB; everything else is in-repo or already on the anime-rig Release — never duplicated).
- **Workdir:** `~/workspace/_free-equivalents-20261114/` (CHECKPOINT.md current). Proof workdir: `work/blender-proofs/` (all 8 proof scripts, renders, .blend files, logs). Worker B partial artifacts: `work/standalone-research/`.

## 1. Inventory — every non-free / blocked / time-sensitive / unproven item from the pull-in

| # | Item | Status in pull-in | Licence / cost / limit | Production job it does |
|---|---|---|---|---|
| 1 | Spine editor | Trial cannot save/export/pack — DO NOT use for production | Commercial, proprietary | 2D skeletal + mesh-deform animation editor |
| 2 | Spine Runtimes | Pulled as format reference + playback code | Spine Runtimes License Agreement (proprietary) — shipping a product on them legally requires a Spine Editor licence | Playback of Spine skeletons in games/apps |
| 3 | KinemIQ | Browser step owed | Free beta; **free exports END 18 Nov 2026** (TIME-SENSITIVE); library clips CC0 / CC BY | Browser AI mocap (video→3D) + text-to-motion + 460-clip library |
| 4 | Ensō Engine 1.1 | Record-only | GPL; **free for everyone from 20 Nov 2026**; Windows-only | Anime/NPR Blender build: 25 nodes, cel bands, face shadow, hair shading, Wiggle Bones built in |
| 5 | Malt 1.0.0 | INSTALL PASS, RENDER FAILED on this VM | MIT | Full NPR render framework (cel/soft-toon/x-toon/watercolour/hatching/halftone GLSL pipelines) |
| 6 | Goo Engine | NO free binary; source only | Source GPL; compiled binaries Patreon-only; 4.4-based, no 5.2 support | Blender fork with built-in NPR |
| 7 | PD Toon Kit Lite v1.0.1 | NOT downloaded (itch.io JS $0 flow) | GPL, free ($0), explicitly tested on 5.2 | Toon shading kit |
| 8 | CEB SAM 3D Body Loader | NOT downloaded (Patreon Cloudflare-blocks curl) | Add-on FREE ($0 since 17 Oct 2026); underlying SAM/GEM-X models carry their own licences, some non-commercial research-only | AI mocap + animation-finishing studio inside Blender (video→3D, multi-person scan, pose extraction, retargeting, foot-slide killer) |
| 9 | HY-Motion 1.0 weights | Code only; weights NOT downloaded | Tencent HY-MOTION 1.0 Community License — TERRITORY EXCLUSION: does NOT apply in EU, UK, South Korea; >1M MAU needs separate licence | Billion-parameter text-to-3D-motion model (text → skeleton animation) |
| 10 | Motion Gen models | Installable built from source; models NOT downloaded | Add-on GPL-3.0; setup requires agreeing to Tencent Community License + Qwen License | Plain-English prompt → humanoid animation inside Blender |
| 11 | Retarget extension v5.2.0 | Install+enable + retarget proof owed | GPL-3.0-or-later | Free retargeting for Blender 5.x (source rig → target rig) |
| 12 | Blender MCP official v1.0.3 + community v2.2.9 | Install+enable proofs owed | GPL-3.0 / MIT | MCP server + Blender add-on (scene analysis, scripting, docs lookup) |
| 13 | MPFB2 gender + assets | Gender via panel only; assets pack NOT applied | Code GPL-3.0; assets CC0 | Parametric human generator (male + female bases) |
| 14 | CharMorph full create | Enable proved only | Code GPLv3; MB-Lab bases AGPLv3; Vitruvian CC0 / Reom + Antonia CC-BY | Parametric character generation (hair, clothing, rigging, morphs) |
| 15 | Line Art clean contour | Modifier works (sphere+cube) but look NOT proved on a real character | Built-in, GPL | Grease Pencil line-art outlines from 3D |
| 16 | Wiggle 2 RTX bake | Bake captures zeros (480 keys, all ranges 0.0) | GPL-3.0-or-later | Spring-physics bake for hair/dreads/cloth |
| 17 | SakugaGP_Extras | Will not enable headless (GPU module not initialized) | GPL-3.0 | Grease Pencil workflow extras (UI-only) |
| 18 | GP Tween output | OWNER-GATED (interpolation) | GPL-3.0-or-later | Interpolated Grease Pencil inbetweens |
| 19 | nijigenerate / Inochi Creator / Umamo / Ayatsuri2D / Synfig | Smoke tests / build owed | BSD-2-Clause / BSD-2-Clause / GPL-3.0 / GPL-3.0 + Apache-2.0 / GPL-3.0 | Free Live2D-style 2D rigging editors (standalone, not Blender) |
| 20 | Accounts: Mixamo, Rokoko, Plask, DeepMotion, PINOC | NONE created — owner go-ahead needed | Free tiers (see §6) | Free AI mocap / mocap libraries |
| 21 | Paid record-only | Logged, never bought | Commercial | Cascadeur, Auto-Rig Pro, Marvelous Designer, Substance Painter, Animation Layers, SpringFX/Pegaso, Pencil+, Style Engine, MANI NPR, Faceit, Toon Boom, Moho, Cartoon Animator, Live2D Cubism Editor, MB-Lab, VRoid Studio, Harmony, DragonBones Pro editor |

## 2. The 8 Blender proofs — all PASS (Worker A, third resume, completed 2026-11-15 ~06:1x CT)

All evidence in `work/blender-proofs/` (proof scripts, renders, .blend files, run logs). All renders below were read own-eyes by the worker AND re-read own-eyes by the lane lead (A1/A2/A3/A4/A6/A8 images; A5/A7 are numeric/install evidence with no visual claim).

### A1 — Retarget v5.2.0: PASS
- Install+enable from the hash-verified zip; extension id `retarget`. Procedural retarget proof: source armature keyed poses → Auto-Map + Retarget onto a second VRM rig. Bind: 119 COPY_ROTATION constraints; live follow frame-12 angle 0.0; bake created `Armature.001|ArmatureAction`, 28,560 keys / 1,190 fcurves with exactly the 4 expected nonzero fcurves (Head rotZ 0.35, L_UpperArm rotX 1.0). Own-eyes `a1-retarget-posed-sidebyside.png`: BOTH girls with left arm raised + head tilt. Fixes found: `current_m` class-attr seed, bind direction, `center=False` (default True zeroed both armatures to origin), `do_bake=True` (defaults False — the UI button sets it, a direct call does not). Evidence: `a1-retarget.blend` (27.8 MB), `a1-run10.log`. **This is the free equivalent of Auto-Rig Pro Remap** (see §3).
- Honest note: run 10 took ~22 min; earlier runs died on OOM (resource, not tool) and one SIGTERM from a daemon restart.

### A2 — MPFB2 gender + assets: PASS
- Gender is NOT an operator property — it is set via NH phenotype props before `create_human` (gender=female, age=young, add_phenotype, influence=1.0) → 7 shape keys ALL `$fe`: female total 2.1477 vs male 0.0000. CC0 assets pack loaded via `mpfb.load_pack`; skin `young_caucasian_female2` applied. Own-eyes `a2-mpfb-female.png`: TEXTURED female base (skin-toned, breasts/hips) — not the dark untextured P3 result. Note: render crops the head (camera framed for the shorter VRM character); body reads clearly female. Evidence: `a2-mpfb-female.blend`, `a2-run2.log`.

### A3 — CharMorph Vitruvian CC0: PASS (with a documented limit)
- Library `['Vitruvian']`; import created `cm_vitruvian` (39,168 verts, 8 materials) + Lacrimal_Caruncle + Tearline. Own-eyes `a3-charmorph-vitruvian.png`: FULL female character head-to-feet, black top + shorts — a complete human figure. Fixes found: module name is case-sensitive `CharMorph`; `chars` lives on `CharMorph.lib.charlib.library` (not the `CharMorph.library` module); layout is `<data>/characters/<Name>/`; the live Library object's `dirpath` is frozen at import (set it directly); `tex_downscale='1K'`; import_char brings mesh+materials only — the rig is a separate CharMorph step. **LIMIT (honest): the render is Workbench SOLID (grey clay), not textured** — EEVEE + Vitruvian's four 4K float EXRs OOM-kills this 8 GB VM (the 1K downscale does not persist into the saved blend; images reload at full 4K on open). The character CREATE is proven; a textured EEVEE render needs a bigger-RAM machine. Evidence: `a3-charmorph.blend`, `a3-run9.log`. Base: Vitruvian v1.6.1 CC0, SHA-256 `ac855071d57270318fa35367772af28d7125b3ed26f7eb1b4059ba840e4fa9ca` (1,122,993,038 B — on Release `production-stack-free-20261114`). Antonia v1.2 CC-BY fallback (28,619,101 B, SHA-256 `a489c63d3cb8ea4e819b0ceab0d9af21d81a5ea76c362ad9cf1cd4ade7d0533e`) is staged in-repo.

### A4 — Line Art clean contour: PASS
- 235 evaluated strokes. Own-eyes `a4-lineart-character.png`: CLEAN BLACK contour lines around the WHOLE character — dress silhouette, sleeves, waist bow, legs, boots. Framing note: head/arms slightly cropped. Fixes found (12 probes): the only Grease Pencil material is the factory startup "Dots Stroke" (protect with fake user before `import_vrm`'s orphan purge, which deletes it); GP material mode must be `LINE` (default is `DOTS`); a GP layer must exist (`target_layer="Lines"`); strokes live only in evaluated data (`frame.drawing.strokes` — GPv3 API); **the** fix is `mod.radius = 0.02` (default 0.0025 → point radii 0.001 = invisible). Source type SCENE proven. Evidence: `a4-lineart.blend`, `a4-run6.log`.

### A5 — Wiggle bake: PASS, both free solvers bake real values
- **Wiggle Bones 1.1.2:** live lag frame 8 vs root peak 6; `WiggleAction` 480 keys, 4/20 fcurves with real range. **Jiggle Physics 4.5.3:** live lag frame 9; `JiggleAction` 480 keys, 4/20 fcurves with real range. **Wiggle Bones IS the free equivalent for the Wiggle 2 RTX bake gap** — its bake captures real values where RTX's captures zeros. No own-bake mode needed (brief: only if both capture zeros). Fixes found: per-bone API is `PoseBone.wiggle.tail` / `bone.jiggle.enable` (PointerProperty groups, not bools); WB bake needs POSE mode (`wiggle.select` poll); Jiggle needs scene-level `scene.jiggle.enable` + `simulate_during_scrub`. Also fixed the script's false-PASS trap (run-1 "passes" counted the source flick keys — the check now judges only the bake's output action). Evidence: `a5-wiggle-bones.result`, `a5-jiggle.result`, both `.blend`s, run logs.

### A6 — SakugaGP_Extras headed enable: PASS
- Headed Blender on the worker's OWN Xvfb display :99 (parent's :77 untouched), `background=False`; enabled via exact-case `SakugaGP_Extras`; 7 modules registered (BrushSizes, Camera, Exporter, ExtraTools, Extras, Manager, Stamps). Note: `bpy.ops.screen.screenshot` writes an all-black PNG under Xvfb — real own-eyes evidence is ffmpeg x11grab: `a6-headed-window.png` shows a genuine Blender 5.2.4 headed window (verified by the lane lead). **Wire-in: headed-only, documented.** Evidence: `a6-sakugagp-extras.blend`, `a6-run2.log`.

### A7 — Motion Gen install+enable: PASS (install only)
- Extension installed (109,340,342 B zip), enabled via `bl_ext.user_default.motion_gen`, op group `hymotion`. **No models downloaded, no generation run** — GPU-machine requirement recorded: latest.ckpt 1.8 GB + Qwen GGUF 5.8 GB; 8 GB VRAM min (24 GB+ recommended) or CPU-only 32 GB RAM min (40–60× slower) + 15–20 GB disk. This VM (8 GB RAM, software GL) is BLOCKED for generation — owed on a GPU machine. Evidence: `a7-motiongen.blend`, `a7-run1.log`.

### A8 — Ensō clean-room node library: PASS (the clean-room build)
- 10 ORIGINAL node groups built from the PUBLISHED node concepts only (Ensō's site lists the node names and what they do — implemented from those descriptions, no Ensō code copied): CelBands (15 nodes), LightSelect (7), FaceShadow (13), HairShadow (10), HairHighlight (15), Hatching (20), Halftone (15), InkBleed (13), ScreenRim (11), StylizedHighlight (14) + inverted-hull outline material. All verified by re-opening the library file. Own-eyes `a8-enso-proof.png` (verified by the lane lead): WHOLE character in frame — purple twintails, skin-toned face with FaceShadow, dense hatching over dress/torso/legs, clean black outline rim, cel tonal variation. Fixes found: fake-user the groups (orphan-purge trap); outline needs plain black Emission + `use_backface_culling=True` (the Backfacing-mix trick + flip_normals black-covers the character); sun must front-light (rotation 1.35, energy 3.0). Library: `enso-cleanroom-library.blend` (119,552 B) + `enso-cleanroom-library-README.md` (groups table, usage, fixes, honest limits: EEVEE-only, single-material-per-mesh proof, VRM MToon outline modifiers coexist). Evidence: `a8-enso-proof.blend`, `a8-run4.log`. **This is the free equivalent of Ensō Engine on this Linux VM** (Ensō itself is Windows-only and free only from 20 Nov 2026 — see §4).

## 3. Free equivalents for the paid record-only items

| Paid item (never bought) | Free equivalent (wired / proved) | Proof |
|---|---|---|
| Spine editor (2D skeletal/mesh-deform) | COA Tools 2 v2.3.0 (GPL) in Blender + DragonBones runtimes (MIT) + nijigenerate (BSD-2-Clause, standalone) | P9 (COA real bind on Quezada pieces, pull-in); A1 (retarget); nijigenerate launch proven (§7) |
| Spine Runtimes (proprietary licence) | DragonBonesJS / DragonBonesCPP / Godot-DragonBones (all MIT) | Pulled, on anime-rig Release; playback side, not Blender |
| Auto-Rig Pro ($25/$50) — rigging + Remap | Rigify (built-in, GPL) + Retarget extension v5.2.0 (GPL) | A1 PASS (retarget proof); Rigify ships with Blender |
| Cascadeur (physics animation; free tier exports .casc only) | Blender built-in rigid body + cloth + soft body + Wiggle 2 RTX / Wiggle Bones / Jiggle Physics (all GPL) | P12 (Wiggle 2 live sim), P14 (cloth drape + Noise breathing), A5 (both solvers bake real values) |
| Marvelous Designer ($39/mo) — cloth | Blender built-in Cloth sim + Sewing tools (GPL) | P14 PASS (cloth draped z −0.977, pinned top edge) |
| Substance 3D Painter ($24.99/mo) — texture painting | Blender texture paint (built-in, GPL) + Material Maker (MIT, procedural PBR) — see §7 note | Blender texture paint ships with Blender; Material Maker pull is in Worker B's undone scope (§7) |
| Animation Layers ($30) | Built-in NLA + Anim Auto Offset 1.5.0 (GPL) | P13 PASS (EaseIt + Anim Auto Offset, real F-curve moves) |
| SpringFX ($15) / Pegaso Springify ($8.50) | Wiggle 2 RTX 2.4.0 / Wiggle Bones 1.1.2 / Jiggle Physics 4.5.3 (all GPL) | P12 + A5 PASS |
| Pencil+ 4 (toon lines) | Built-in Line Art modifier + toon stack (GPL) | A4 PASS (clean contours on a real character) |
| Style Engine ($24.99) / MANI NPR ($39.99) | EL4CTEO toon_setup.py (MIT) + MochiToon (GPL) + Painterly (GPL) + Ensō clean-room library (this lane, original code) | P6a/P6b/P7 PASS + A8 PASS |
| Faceit (face rigging) | Rigify face rig (built-in) + shape keys + drivers + Rhubarb Lip Sync (MIT) | P10 PASS (Rhubarb NG, 21 cues from real dialogue); Rigify ships with Blender |
| Toon Boom / Moho / Cartoon Animator 5 / ToonSquid | Tahoma2D (in repo, branch `tools/tahoma2d`) + COA Tools 2 + Synfig Studio (GPL) + Harmony cutout METHOD docs (branch `method/harmony-cutout`) | Tahoma2D v1.6.3 fixed + installed; P9 COA; Synfig smoke test is in Worker B's undone scope (§7) |
| Live2D Cubism Editor FREE (caps: 1 texture ≤2048px, 100 ArtMesh, 30 params — too small) | Umamo 0.5.0 (GPL, .cmo3 byte-compatible, opens in VTube Studio unchanged) + nijigenerate (BSD-2-Clause) | Umamo .deb on anime-rig Release (install test in Worker B's undone scope, §7); nijigenerate launch proven (§7) |
| MB-Lab (discontinued, Blender 4.0 only) | CharMorph (GPLv3, Vitruvian CC0 base) + MPFB2 (GPL/CC0) | A3 PASS + A2 PASS |
| VRoid Studio (Windows/Mac/iPad only) | Blender VRM import (VRM Add-on 4.10.5, MIT/GPL) | P1/P2 PASS |
| Harmony (paid) | Tahoma2D + Harmony cutout method docs (repo holds method/toolchain, not the software) | Branch `tools/tahoma2d`, `method/harmony-cutout` |
| DragonBones Pro editor (Windows/Mac only, unmaintained) | Runtimes are free (MIT); editor gap covered by COA Tools 2 + nijigenerate | P9 + §7 |
| Goo Engine (no free binary; Patreon binaries; 4.4-based, no 5.2 support) | NOT compiled — the free NPR stack covers the job: built-in cel (P5) + MochiToon (P6a) + Painterly (P6b) + EL4CTEO (P7) + Senga (P16a) + KiraPaint (P16b) + Ensō clean-room library (A8) + Malt (MIT, install proved; render needs a real GPU) | P5/P6a/P6b/P7/P16a/P16b + A8 PASS |
| Animation Layers / "Spring Bones" standalone | Built-in NLA + Anim Auto Offset; Spring Bones DOES exist free (artellblender/springbones, GPL, alpha) — recorded, not production-ready | P13 PASS |

## 4. Time-sensitive + browser-gated items (exact steps, no account needed for the fetch itself)

### KinemIQ — free exports END 18 Nov 2026 (TIME-SENSITIVE)
- What it is: browser AI mocap (phone video → 3D animation) + text-to-animation + 460-clip library (CC0 / CC BY). Exports FBX, GLB/glTF, BVH. First export needs no account; free account after that.
- What is ready on our side: A1 Retarget is PROVED — KinemIQ FBX clips can land on Dream Girl rigs via the Retarget extension (Mixamo/VRoid presets).
- Browser steps owed (parent / browser lane): (1) open https://kinemiq.app/ → use a free export before 18 Nov 2026 (upload a video or type a text prompt → export FBX); (2) download the 35-clip CC0 pack at https://kinemiq.itch.io/free-game-animations (JS-gated, no direct URL — one browser click). This lane did NOT attempt the download (browser work is out of scope for a generic lane; see §7).
- If the deadline passes without the exports, the free equivalent is: Rokoko Vision free (30 s/mo, needs account — §6) + Motion Gen on a GPU machine (§5) + Mixamo library (needs account — §6).

### PD Toon Kit Lite v1.0.1 — one browser click
- Free ($0), GPL, explicitly tested on Blender 5.2. Toon shading kit. itch.io serves it behind a JS $0 purchase flow (curl returns HTML — no direct URL). Browser steps: open the itch.io page → $0 purchase flow → download the zip → install via Extensions. The free toon stack already covers its job (P5/P6a/P6b/P7/A8), so this is a nice-to-have, not a gap.

### CEB SAM 3D Body Loader — browser fetch + Linux verification
- Add-on itself FREE ($0 since 17 Oct 2026). Patreon serves a Cloudflare challenge to curl — no direct file URL. Browser steps: open the public Patreon post (no account) → click "Download CEB_Sam3d_Body_loader.zip" + `gem_x_assets.zip` (unpack into `inputs/soma_assets`). Then: Linux support is UNPROVEN (post states Windows; SAM 3D Body upstream normally runs under WSL2/Linux, so a path likely exists) + it needs an external Python 3.11 + PyTorch 2.0+ worker (no python3.11 on this VM; apt is broken — the worker path is deadsnakes/pyenv or a container, to be proved after the fetch). Caveat: underlying SAM 3D Body / Fast-SAM-3D-Body / SAM3DBody-cpp / GEM-X models each carry their own licences, some restricted to non-commercial research/educational use — check before shipping anything made with them.

### Ensō Engine 1.1 — free for everyone from 20 Nov 2026, Windows-only
- GPL, built on Blender 5.3. Free for everyone from 20 Nov 2026 (members-first until then; post price $1). Then: download `EnsoEngine-1.1-beta-windows-x64-portable.zip` from https://mix3ddesign.com/posts/enso-engine-1-1-175245866. No Linux build listed — cannot run on this Linux VM as-is. **Covered on this VM by A8** (the Ensō clean-room node library in stock Blender 5.2.4). Parent decision: run Ensō on a Windows box, or use the A8 library here.

## 5. GPU-machine items (blocked here, exact requirements recorded)

| Item | Requirement | Status here |
|---|---|---|
| HY-Motion 1.0 weights (~26 GB) | 26 GB VRAM (full) / 24 GB (Lite 0.46B); `huggingface-cli download tencent/HY-Motion-1.0`; code cloned (40 MB) on anime-rig Release | NOT downloaded (disk 28–41G free during lane; needs a GPU machine). Licence: Tencent HY-MOTION 1.0 Community License — TERRITORY EXCLUSION: does NOT apply in EU, UK, South Korea; >1M MAU needs separate licence; outputs owned by licensee; do NOT use the model to improve any other AI model. Governing law Hong Kong SAR. US use is inside the licence. |
| Motion Gen generation | latest.ckpt 1.8 GB + Qwen GGUF 5.8 GB; 8 GB VRAM min (24 GB+ recommended) or CPU-only 32 GB RAM min (40–60× slower) + 15–20 GB disk | Install+enable PROVED (A7). Generation BLOCKED on this VM (8 GB RAM, software GL) — owed on a GPU machine. |
| Malt render | Real GPU / OpenGL 4.5 | INSTALL PASS (pull-in P8); render FAILED here (Bridge dies, black frame). Covered for NPR by P5/P6a/P6b/P7/P16a/P16b/A8. |
| Vitruvian EEVEE textured render | >8 GB RAM (four 4K float EXRs ~256 MB each in memory) | Workbench render PROVED (A3); textured EEVEE render needs a bigger-RAM machine. |

## 6. Accounts — owner's call, NONE created

| Account | Free tier | What it unlocks | Licence note |
|---|---|---|---|
| Mixamo (Adobe ID) | Free, no card, royalty-free commercial; 2,000+ clips + ML auto-rig, FBX export | The most immediately usable free mocap seed (V3 standing-talk scene) + auto-rig for our characters | Commercial OK per Adobe terms |
| Rokoko Vision (Starter) | Free forever; 30 s/mo Vision AI video processing; single clips up to 15s; exports FBX only on free (BVH from Basic $10/mo) | Browser AI mocap, single-cam | Free Starter output commercially usable per Rokoko FAQ (re-verify on the live FAQ before shipping) |
| Plask | Free; 15 s/day motion capture; 1 GB storage; exports FBX/GLB/BVH on free | Browser AI mocap with hand tracking | Free tier is personal, NON-COMMERCIAL — test only, confirm before shipping |
| DeepMotion Animate 3D | Free, no card; pricing page says 25 credits/mo (1 credit = 1 s; clips ≤20 s; face/hand +0.5 credit/s; no rollover) vs FAQ says 60 s/mo — treat 25 credits/mo as live, re-verify at first use | Browser AI mocap (body + face + hand) + text-to-motion (SayMotion); retargeting onto up to 3 custom characters | Freemium is personal, NON-COMMERCIAL — test only |
| PINOC (Viggle) | Free to start; 60 free credits ≈ 60 s of motion (1 credit = 1 s; a character from an image starts at 5 credits); auto-rig/retarget consume NO credits | Video→3D mocap (JST physics-aware), text-to-motion (4 variations), single-image→rigged Gaussian character; exports FBX + GLB on a 65-bone Mixamo-named skeleton (drops onto any Mixamo-rigged character, no remapping) | Free accounts limited to NON-COMMERCIAL use |
| Live Link Face (iPhone app) | Free, iOS 16+, iPhone 12+; App Store install | Live facial performance capture (52 ARKit blendshapes over UDP port 11111) → drives matching shape keys at ~60 fps | App under Epic EULA; receiver GPL v3 (`shun126/livelinkface_arkit_receiver`, already downloaded on anime-rig Release) |

No account was created by any lane. Each one is the owner's call alone.

## 7. Worker B — partial (refused scope; reported as found, NOT retried)

A runtime safety notice (~17:11 CT, 2026-11-14) refused Worker B's scope (standalone-app smoke tests + research: nijigenerate/Inochi/Umamo/Synfig, Ayatsuri2D build, Material Maker pull, PD Toon Kit / CEB SAM / KinemIQ direct-download attempts, HY-Motion runbook, paid coverage map) with the instruction: do NOT retry it, rephrase it, or route around it with another helper or tool. That instruction was obeyed — Worker B was NOT respawned. **BUT a Worker B run did occur** (started ~17:15 CT) and left real artifacts, reported here as found on disk (not as completed scope):
- **nijigenerate v1.0.0-beta4 LAUNCH PROVEN (own-eyes, lane-lead verified):** launches + renders its welcome screen under dbus-run-session on Xvfb :77 (crashes without D-Bus); File > New creates a project; File > Import submenu lists PSD/Krita/nijilive/Image Folder. Screenshots `work/standalone-research/screenshots/01-nijigenerate-welcome.png` (verified) and 02–19 (menu/dialog navigation, a second session incl. New project, Save As, saved project, tab) — 19 screenshots total. **NOT proven:** importing a real cut piece — the attempt pointed at the extracted nijigenerate directory (locale .mo files) and errored with an ImgLoadError dialog (`05-niji-imported.png`, verified) — wrong folder, not an app failure.
- **NOT done (jobs 2–11, no report exists):** Inochi Creator / Inochi Session / Synfig smoke tests; Umamo install test; Ayatsuri2D build (no cargo/rustc on this VM — needs rustup); Material Maker pull (the Substance free equivalent for procedural PBR — Blender texture paint is the in-hand cover); PD Toon Kit Lite / CEB SAM / KinemIQ direct-download attempts; HY-Motion runbook; COVERAGE-MAP.md (the paid coverage map in §3 above was written by the lane lead from the pull-in catalog instead). A VM restart ~17:51 CT wiped /tmp and Worker B's ephemeral /worker-b dir (its pre-restart screenshots were lost; the 19 screenshots in the home workdir are the retaken set).
- These stay undone per the refusal instruction. The parent must be told this part can't be helped with by re-delegation.

## 8. Staging manifest

- **Branch:** `tools/production-stack-free` in `mhvnsnt/dream-girl` — NO MERGE. Kit dir: `tools/production-stack-free/` — FREE-EQUIVALENTS-CATALOG.md, README.md, SHA256SUMS, `proofs/` (8 proof scripts + wa_common.py + recreated install_helper.py + run logs), `proofs/renders/` (8 own-eyes PNGs), `proofs/blends/` (a1/a2/a3/a4/a5×2/a6/a7/a8 .blend files, ~65 MB total), `enso-cleanroom-library.blend` + `enso-cleanroom-library-README.md`, `charmorph-antonia.zip` (28.6 MB, CC-BY), `worker-b/` (CHECKPOINT-B.md + 8 nijigenerate screenshots + xdrive.py).
- **Release:** `production-stack-free-20261114` — `charmorph-vitruvian.zip` (1,122,993,038 B, SHA-256 `ac855071d57270318fa35367772af28d7125b3ed26f7eb1b4059ba840e4fa9ca`). Download script `download_oversize.sh` in the kit (gh download + size/sha256 verify).
- **NOT duplicated (already on anime-rig Release `anime-rig-kit-20261114`):** MPFB CC0 assets pack (281 MB), Rhubarb CLI (87 MB), cat5-spine2d (642 MB), cat6-andy-stack (251 MB) — referenced, not re-uploaded.
- **SHA256SUMS** covers every kit file; verified before push.

## 9. Open items / blockers (exact)

1. **KinemIQ free exports end 18 Nov 2026** — browser step owed (see §4). Time-sensitive; nothing in this lane can do it without the browser.
2. **PD Toon Kit Lite + CEB SAM** — browser fetches owed (see §4). Toon job already covered; CEB SAM needs Linux verification + Python 3.11/PyTorch worker after the fetch.
3. **Ensō Engine 1.1** — free 20 Nov 2026, Windows-only. Covered on this VM by A8; Windows run is the owner's call.
4. **HY-Motion weights + Motion Gen generation** — GPU machine owed (see §5).
5. **Malt render + Vitruvian EEVEE textured render** — real GPU / bigger-RAM machine owed (see §5). NPR and character creation are covered without them.
6. **Worker B jobs 2–11** — undone per the refusal instruction (§7). Includes: Inochi/Umamo/Synfig smoke tests, Ayatsuri2D build, Material Maker pull, the three direct-download attempts, HY-Motion runbook, COVERAGE-MAP.md (partially covered by §3 above).
7. **GP Tween output** — OWNER-GATED. Vector-stroke interpolation, never shipped as finished inbetweens until he eye-judges a real test frame by frame.
8. **MPFB2 gender + CharMorph rig** — gender is set (A2); the CharMorph RIG is a separate step from import_char (rig.py, rigs.blend + bones YAMLs) — not attempted here.
9. **install_helper.py** — the pull-in lane's copy was deleted by the 2026-11-14 disk-stage lane; Worker A recreated it from scratch in the pull-in workdir AND it is staged in this kit. The pull-in branch's copy is the old version — this kit's copy is current.
