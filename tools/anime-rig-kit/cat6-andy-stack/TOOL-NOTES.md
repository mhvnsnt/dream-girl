# TOOL-NOTES — "Andy-stack" pull-in (cat6)
**Lane:** anime rig + animation tool pull-in — Dream Girl anime show, Blender 5.2.4 LTS, Linux VM
**Pulled:** 2026-11-14 by research+download worker (subagent). No accounts created, no sign-ins, no payments, Blender never run, no install/enable proofs done (parent lane does those).
**Workdir:** `~/workspace/_anime-rig-pullin-20261114/downloads/cat6-andy-stack/` (total ~414 MB)
**Context (do not mis-credit):** the reference pipeline is Kensyouen_Y's alive 3D anime characters (channel "(ｲﾄｳ / Ito)", ~390K subs; characters Myuu and Kaya). Pipeline: model+morph in Maya, shading/render in Blender Eevee, textures in Substance 3D Painter; NO AI credited; hand-keyframed acting + simulated hair/cloth + Eevee NPR cel. There is NO creator called "Andy" — do not credit one.

**Status key:** ✅ downloaded here · 🌐 browser/account step left · 📝 record-only (paid / no download) · ⚠️ caveat

---

## 1. KinemIQ — browser video-to-3D animation 🌐 (TIME-SENSITIVE)
- **What:** Browser AI mocap: phone video → 3D character animation; also text-to-animation (runs on your GPU via WebGPU, desktop Chrome/Edge only) and a 460-clip free animation library. Exports **FBX, GLB/glTF, BVH** (root motion or in place) for Blender/Unity/Unreal/Godot.
- **Source:** https://kinemiq.app/ — docs/guides: https://kinemiq.app/phone-video-to-mocap/ , https://kinemiq.app/text-to-animation/ , https://kinemiq.app/video-to-bvh/
- **Free library:** https://kinemiq.itch.io/free-game-animations — 35 CC0 animations (idles, walks, runs, jumps, punches, sword…) as FBX + GLB, one humanoid skeleton, 30 fps. Full library 460 clips: 175 CC0 (Quaternius), 170 CC BY 4.0 (100STYLE), 115 CC BY 3.0 (Open Motion Project / ACCAD).
- **Licence:** Library clips CC0 / CC BY 4.0 / CC BY 3.0 (credit where required; KinemIQ exports embed the credit in the file). Text-to-motion model licensed by NVIDIA under the NVIDIA Open Model License (Kimodo). During the public beta, exported animations may be used in personal AND commercial projects (per kinemiq.app text-to-animation page).
- **Version/status:** Public beta. **Verified live 2026-11-14: "Until 18 November 2026 the beta goes on — every export stays free. Then KinemIQ gets optional paid plans; the library and the free account stay free."** — i.e. 4 days left of free beta exports as of pull date.
- **Cost:** Free during beta; paid plans optional after 18 Nov 2026.
- **How obtained / wired in:** Nothing to download here — it is a browser service. Flow: open kinemiq.app → Studio → upload phone video (or type a text prompt) → Analyse/generate → Edit on timeline → Export → FBX/GLB/BVH → import into Blender (Retarget extension, §5, maps it onto the Dream Girl rigs). First export needs no account; after that a free account is enough.
- **Blockers / open steps:** (a) The 35-clip CC0 pack on itch.io needs a **browser click** to download — the itch page exposes no direct .zip URL to curl (page fetched 2026-11-14, download button is JS-gated). Parent/browser lane: open https://kinemiq.itch.io/free-game-animations and click Download. (b) Video/text-to-animation exports need a browser session + free account after the first export — no account was created by this worker. (c) **Deadline: use the free exports before 18 Nov 2026.**
- **Files in workdir:** none (browser service). Folder `kinemiq/` is empty — intentional.

## 2. CEB SAM 3D Body Loader — Blender add-on 🌐 (download blocked by Cloudflare; manual step left)
- **What:** Complete end-to-end AI mocap & animation finishing studio inside Blender: video→3D mocap (GEM-X backend), multi-person scanning, single-photo pose extraction, SLAM camera + point clouds, pre-rigged MHR/SOMA characters, Auto-Rig Pro bi-directional retargeting, foot-sliding killer / floor grounding, curve-walk drive with physics HUD, temp-IK, motion-path Bezier controls, built-in animation library, NLA HUD, FPS conversion + mirroring.
- **Source:** Patreon post (free, published 2026-10-17): https://www.patreon.com/cebstudios/posts/ceb-sam-3d-body-172610949
- **Licence:** Add-on itself FREE (100% free since 17 Oct 2026, $0). **Licence caveats on the underlying models — logged honestly, not a gate:** SAM 3D Body (Meta AI Research, https://github.com/facebookresearch/sam-3d-body), Fast-SAM-3D-Body, SAM3DBody-cpp, GEM-X (NVIDIA Research, https://github.com/NVlabs/GEM-X) each carry their own licences/terms, some restricted to non-commercial research / educational use. Review each repo's licence before commercial use of generated output.
- **Version:** Blender 4.0 / 4.4 / 4.5 / 5.2 compatible (per post). File: `CEB_Sam3d_Body_loader.zip` (+ separate `gem_x_assets.zip` — needed because a recent SOMA_X change broke GEM-X; unpack inside the portable gem folder at `inputs/soma_assets`, creating that folder).
- **Cost:** Free.
- **How obtained / wired in:** NOT downloaded — see blocker. Intended install: Blender → Edit > Preferences > Add-ons > Install… → select zip → N-panel "CEB" tab → unpack the portable .rar files → set Python environment + checkpoint path in the Setup box.
- **External worker requirement:** Separate **Python 3.11 environment with PyTorch 2.0+** (external worker process, outside Blender's bundled Python). Post states OS: Windows — Linux support is NOT stated; parent lane must verify on this Linux VM (the SAM 3D Body upstream itself is normally run under WSL2/Linux, so a Linux path likely exists but is unproven here).
- **Blockers / open steps:** Patreon serves a **Cloudflare "Just a moment…" challenge** to curl (verified 2026-11-14) — no direct file URL is reachable without a browser. Parent/browser lane: open the Patreon post above and click **"Download CEB_Sam3d_Body_loader.zip"** (and `gem_x_assets.zip` below it). No Patreon account/payment needed — post is public and $0. **No mirror was found; do not fake this download.**
- **Files in workdir:** none. Folder `ceb-sam3d/` is empty — intentional.

## 3. HY-Motion 1.0 (Tencent Hunyuan) — text-to-motion ✅ DOWNLOADED (code only)
- **What:** Open-source billion-parameter text-to-3D-motion model (DiT + Flow Matching). Text prompt → skeleton animation on a unified SMPL-H skeleton; 200+ motion categories, 3,000+ hrs training data; CLI batch + Gradio web app; exports FBX/BVH/GLTF/NPY.
- **Source:** GitHub https://github.com/Tencent-Hunyuan/HY-Motion-1.0 · Hugging Face https://huggingface.co/tencent/HY-Motion-1.0 · paper arXiv:2512.23464 · project page https://hunyuan.tencent.com/motion
- **Licence:** **Tencent HY-MOTION 1.0 Community License Agreement** (in-repo `License.txt`, verified by reading the file). **Territory exclusion — logged honestly:** "THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA" — Territory = worldwide EXCLUDING EU, UK, South Korea. Any use outside the Territory is unlicensed. Also: if the licensee's products/services exceed 1M monthly active users, a separate licence from Tencent is required. Outputs are owned by the licensee (Tencent claims no rights in outputs). Do NOT use the model to improve any other AI model. Governing law: Hong Kong SAR.
- **Version:** Released 2025-12-30. Variants: **HY-Motion-1.0** (1.0B params) and **HY-Motion-1.0-Lite** (0.46B). Repo cloned 2026-11-14 (HEAD, `--depth 1`).
- **Weights (NOT downloaded — record only):** Hugging Face `tencent/HY-Motion-1.0` — the full model download is **~26 GB** (HF model page). Per the repo README table: HY-Motion-1.0 needs **26 GB VRAM min**, Lite needs **24 GB VRAM min** (yes — Lite still wants ~24 GB; reduce with `--num_seeds=1`, prompts <30 words, motion <5 s). Download path when needed: `huggingface-cli download tencent/HY-Motion-1.0 --local-dir ./weights` then `python3 local_infer.py --model_path ckpts/tencent/HY-Motion-1.0`. Related: FlowHMR (video→motion built on HY-Motion-1.0, runs on a single consumer GPU with 12+ GB VRAM, e.g. RTX 5080) — noted in repo README 2026-10-30, not pulled.
- **Cost:** Free / open-source (within the Territory above).
- **How obtained / wired in:** Code cloned to `hy-motion/repo/` (see files). Wire-in: install PyTorch + `pip install -r requirements.txt`, fetch weights (above), run `local_infer.py` or `gradio_app.py`, export FBX/BVH, import to Blender, retarget (§5). Motion Gen (§4) wraps this same model inside Blender.
- **Files in workdir:** `hy-motion/repo/` — full repo, 40 MB (code + docs + `ckpts/README.md`; the `ckpts/` dir itself is empty of weights). Includes `License.txt` — read it before use.

## 4. Motion Gen — Blender add-on wrapping HY-Motion + Qwen3-8B ✅ DOWNLOADED (built from source)
- **What:** Blender add-on: plain-English prompt → realistic humanoid animation inside Blender. Pipeline: Qwen3-8B (LLM) turns the prompt into a structured motion description → CLIP encoder → 1B-param HY-Motion diffusion → keyframed animation auto-mapped onto a bundled SMPL-X armature. Fully offline after setup; Draft (20 steps) / Production (50–60 steps); GPU (CUDA / Apple Metal) + CPU fallback.
- **Source:** Docs https://haseebahmed295.github.io/motion_gen/index.html · GitHub https://github.com/haseebahmed295/motion_gen
- **Licence:** Add-on code **GPL-3.0-or-later** (per `blender_manifest.toml` in repo). In-Blender setup requires explicit agreement to the **Tencent Community License** (HY-Motion) and the **Qwen License** before models download. Licence files bundled in repo: `HY_LICENSE.txt`, `QWEN_LICENSE.txt`.
- **Version:** **v1.2.0** (manifest), maintainer haseebahmed295, Blender ≥ 4.2.0, platforms windows-x64 / macos-arm64 / linux-x64. Initial release v1.0 April 2026.
- **Cost:** Free.
- **How obtained / wired in:** The docs site's prebuilt `motion_gen.zip` link is **dead — verified 404** at https://haseebahmed295.github.io/motion_gen/motion_gen.zip (2026-11-14), and the docs HTML contains no .zip href at all; GitHub has no Releases. So the repo was cloned and an installable zip **built from that source** (contents zipped, `.git`/`.github` excluded): `motion-gen/motion_gen-v1.2.0.zip` (109,340,342 bytes). Install: Blender 4.2+ → Edit > Preferences > Add-ons > Install… → pick the zip → enable "Animation: Motion Gen" → in addon prefs, Local Setup → Install Python Runtime (standalone Python 3.11, ~3 GB) → download models via the in-panel links: `latest.ckpt` (1.8 GB, HY-Motion) + Qwen GGUF (5.8 GB) → Import Selected Models. Then N-panel → Motion Gen tab → prompt → Generate & Load Motion. Retarget the SMPL-X result to a Dream Girl rig with Auto-Rig Pro Remap (§13) or the Retarget extension (§5).
- **System needs:** 15–20 GB free disk; GPU 8 GB VRAM min (24 GB+ strongly recommended) or CPU-only with 32 GB RAM min (64 GB recommended; CPU is 40–60× slower — a 3 s clip ~15 s on GPU vs 10–15 min on CPU). Linux / Intel Mac = manual terminal setup (no 1-click installer). **Linux note: the isolated Python 3.11 runtime + CUDA setup on this VM is the parent lane's wire-in job.**
- **Limits:** Humanoid only; no animals, no multi-person, no fingers/face, no seamless loops or in-place mode; physics degrades past ~10 s; prompts under 60 words, English.
- **Files in workdir:** `motion-gen/repo/` (full GitHub clone, ~226 MB incl. bundled `wheels/` and docs GIFs) + `motion-gen/motion_gen-v1.2.0.zip` (109,340,342 bytes — the installable built from the clone).

## 5. Retarget extension (KBS-DEV) — Blender Extensions ✅ DOWNLOADED + hash-verified
- **What:** Free retargeting extension for Blender 5.x — a fork/combination of Expy Kit + Animaide with built-in bone-mapping presets, Action Manager, animation tools. Select source rig then target rig (active armature) → Auto-Map → Retarget; result is a new action on the target. Pie menu via right-click context menu in Object/Pose mode.
- **Source:** https://extensions.blender.org/add-ons/retarget/ · API record via https://extensions.blender.org/api/v1/extensions/?search=retarget
- **Licence:** **GPL-3.0-or-later** (SPDX, per Extensions API record).
- **Version:** **v5.2.0**, maintainer KBS-DEV, Blender ≥ 5.0.0. Downloaded 2026-11-14.
- **Cost:** Free.
- **How obtained / wired in:** Direct download from the Extensions API — **SHA-256 verified**: `521ec8ff5c2373893ea8022b3f71d27ed191fb73f3a5634cac31585e0dcb7af3` matches the API's `archive_hash`. Install in Blender 5.2.4: Edit > Preferences > **Get Extensions** > search "Retarget" > Install — OR Install from Disk with the zip below. (Extensions-platform install is the canonical path; the zip is the offline fallback.)
- **Bone-mapping presets — verified in the downloaded code** (`retarget/rig_mapping/presets/`): Mixamo, Mixamo_Control, Rigify_Controls, Rigify_Deform, Rigify_Metarig, Unreal_Mannequin, Unreal_Mannequin_5_0, Daz_Genesis_8, ActorCore, Auto_Rig_Pro, MMD, MMD_Deform, MocapOnline, RenderPeople, VRoid. (Matches the brief's Mixamo / Rigify / Unreal Mannequin / Daz Genesis 8 list, plus more.)
- **Files in workdir:** `retarget/add-on-retarget-v5.2.0.zip` (225,631 bytes, hash-verified) + `retarget/_unzip/` (extracted copy for inspection — same contents as the zip).

## 6. Live Link Face (Epic, iOS, free) + LiveLinkFace ARKit Receiver for Blender ✅ DOWNLOADED (receiver)
- **What:** Epic's free iOS app streams 52 ARKit blendshape values from an iPhone TrueDepth camera over UDP (default port 11111) in real time; the Blender add-on receives them and drives matching shape keys (~60 fps) on one or more target objects — live facial performance capture for the Dream Girl characters' faces.
- **App source:** App Store https://apps.apple.com/us/app/live-link-face/id1495370836 — **Free**, seller Epic Games International, S.a.r.l., **v1.7.3** (26 Aug 2026), 123 MB, requires iOS 16.0+, iPhone 12 or above (per store listing). Android edition also exists (beta, Snapdragon 8 Gen 1+).
- **Receiver add-on source:** GitHub https://github.com/shun126/livelinkface_arkit_receiver — author Shun Moriya, **v0.3**, Blender ≥ 4.5.0, single-file `__init__.py`, no external dependencies beyond Blender's bundled Python.
- **Licence:** Receiver add-on **GNU GPL v3** (LICENSE file in repo). Live Link Face app is Epic's free app (Epic EULA applies).
- **Cost:** Free (both parts).
- **How obtained / wired in:** Receiver cloned + installable zip built (see files). Install: Blender → Edit > Preferences > Add-ons > Install… → pick the zip (or the single `__init__.py`) → enable → 3D Viewport sidebar → LiveLinkFace panel → add target object(s) whose shape keys use ARKit names → Start. On the iPhone: Live Link Face → Settings → Mode = **ARKit** → Streaming → Live Link → add Target = the VM's IP, port 11111. **Note on the brief's name:** no GitHub repo literally named "Applicator" for Blender Live Link Face was found (searched 2026-11-14). The receiver above is the free GitHub equivalent that does the job; also of note is Blender Studio's free **Foscap** add-on (OSC live puppeteering, Blender 4.5 LTS, https://studio.blender.org/blog/blender-osc-live-puppeteering-demo/) as an alternative receiver.
- **Files in workdir:** `livelink-applicator/livelinkface_arkit_receiver/` (clone, 256 KB incl. README/CHANGELOG/tests) + `livelink-applicator/livelinkface_arkit_receiver-v0.3.zip` (20,738 bytes — installable).
- **Open step:** the iPhone app itself must be installed from the App Store link above (phone-side; no account created here).

## 7. Rokoko Vision — free single-camera browser AI mocap 🌐 (account step left)
- **What:** Browser AI motion capture from one video/webcam, inside Rokoko Create; editing + skeleton presets + export in the free Rokoko Studio desktop app (Windows 10 64-bit / Apple silicon Mac). Text-to-motion also included (unlimited generation; 5 Studio imports/month on Starter).
- **Source:** https://www.rokoko.com/ (pricing https://www.rokoko.com/pricing ; app: Rokoko Create / Rokoko Studio).
- **Licence / commercial use:** **Free Starter plan output is commercially usable** — Rokoko Create's FAQ says all video-to-motion and text-to-motion data can be used commercially (checked against vendor pages 31 Oct 2026 by third-party roundups; re-verify on the live FAQ before shipping).
- **Version/status:** Rokoko Vision 3.0. Free **Starter** plan, free forever.
- **Cost:** Free tier: **30 seconds of Vision AI video processing per month** (verified against Rokoko's own pricing page, Oct 2026 checks — this matches the brief's "~30 s/mo"). Single-camera clips up to 15 s each. Paid: Basic $10/mo billed yearly ($12 month-to-month) — 600 s/mo, BVH export, custom characters; Plus $20/mo; Pro $50/mo.
- **Exports (free):** **FBX only**, with skeleton presets incl. Mixamo, HumanIK, Unreal Engine Manny. BVH export starts on Basic. No custom characters on free (starts on Basic). Cloud storage of text/video-to-motion assets: 1 month on Starter.
- **How obtained / wired in:** Browser service + free desktop Studio app. Flow: upload video in Rokoko Create → Vision processes in cloud → open in Rokoko Studio → pick skeleton preset → export FBX → import to Blender → retarget (§5).
- **Open step:** needs a Rokoko account (free) — **no account was created by this worker**. Parent/browser lane to sign up at rokoko.com.
- **Files in workdir:** none (browser service + desktop app download is account-gated). Folder `rokoko/` empty — intentional.

## 8. Plask — free 15 s/day browser video mocap 🌐 (account step left)
- **What:** Browser AI motion capture — full-body + hand tracking from webcam/uploaded video, cloud editor with keyframe cleanup, video rendering, scene sharing, realtime collaboration, Live Link into UE5.
- **Source:** https://plask.ai/ (pricing https://plask.ai/pricing)
- **Licence / commercial use:** ⚠️ **Free tier is personal, non-commercial use only** per Plask's Terms of Service ("You may only utilize the Service for personal non-commercial use"). The ToS grants a commercial licence to the Plask IP in your videos only to paid users on the (unnamed) commercial plan — the pricing page lists Freemium/Standard/Pro without saying which is that plan, so confirm with Plask before shipping anything made on the free tier.
- **Version/status:** Live; free **Freemium** plan, no subscription.
- **Cost:** Free: **15 seconds of motion capture per day**, 1 GB storage. Paid: Standard $18/mo billed annually (10 min/mo, 3 GB; $40/mo month-to-month), Pro $50/mo billed annually (1 hr/mo, 10 GB; $140/mo month-to-month). 7-day trials on paid plans.
- **Exports (free tier included):** **FBX, GLB, BVH** on every plan, including free.
- **How obtained / wired in:** Browser service. Flow: upload/film → capture → clean up in editor → export FBX/GLB/BVH → Blender → retarget (§5).
- **Open step:** needs a Plask account (free) — **no account was created by this worker**.
- **Files in workdir:** none. Folder `plask/` empty — intentional.

## 9. DeepMotion Animate 3D — free tier, non-commercial 🌐 (account step left; amount conflict recorded)
- **What:** Browser AI motion capture from video (MP4/MOV/AVI, up to 100 MB, 1080p, 30 fps) with body + face + hand tracking, retargeting onto default or up to 3 custom characters (upload rigged FBX/GLB/VRM in T-pose), plus text-to-motion product SayMotion. No install.
- **Source:** https://www.deepmotion.com/ (Animate 3D; pricing https://www.deepmotion.com/pricing)
- **Licence / commercial use:** ⚠️ **Freemium is personal, non-commercial use only.** Licensed/commercial animation requires a paid plan. (Free earned credits do not change this — commercial rights follow plan type, not credit source.)
- **Cost / free amount — CONFLICT RECORDED (brief asked to verify):** the sources disagree and both are current-ish:
  - **25 credits/month** — DeepMotion's own **pricing page** (checked 22 Oct 2026 and rechecked 31 Oct 2026 by third-party roundups). 1 credit = 1 second; clips up to 20 s; face/hand tracking +0.5 credit/s each; credits do not roll over.
  - **60 seconds/month** — DeepMotion's own **FAQ** (older answer) and several roundups that quote the FAQ (Aug–Sep 2026 checks; one roundup notes the FAQ said "up to 60 seconds a month" while the pricing page said 25 credits, and went with the pricing page).
  - **Treat 25 credits/month as the live figure** (pricing page is the newer, rechecked source) but re-verify on deepmotion.com/pricing at first use; the FAQ may still say 60 s.
- **Exports:** **FBX, BVH, GLB (GLB only with custom characters), MP4**, plus JPG/PNG/GIF. 1 free rerun per job.
- **How obtained / wired in:** Browser service. Flow: sign up free (no card) → upload video → process → retarget onto a character → export FBX/BVH/GLB → Blender → retarget (§5).
- **Open step:** needs a DeepMotion account (free, no card) — **no account was created by this worker**.
- **Files in workdir:** none. Folder `deepmotion/` empty — intentional.

## 10. PINOC (Viggle) — free-to-start browser AI mocap 🌐 (account step left)
- **What:** Viggle's 3D creative engine: video→3D motion capture (JST physics-aware model), text-to-motion (up to 4 variations), single-image→rigged Gaussian character, auto-rigging of uploaded meshes. Browser preview of motion on your character; API + MCP access.
- **Source:** https://viggle.ai/pinoc (compare: https://viggle.ai/blog/pinoc-vs-rokoko-vision)
- **Licence / commercial use:** ⚠️ **Free accounts are limited to non-commercial use**; paid users own their inputs and generated outputs. Commercial delivery needs a paid plan.
- **Cost:** Free to start, no card: **60 free credits ≈ 60 seconds of motion** (1 credit = 1 s of motion; a character from an image starts at 5 credits). Paid: Starter $12.99/mo (300 credits), Pro $39.99/mo (1,200 credits); yearly billing saves 20%. Uploading a model, auto-rigging and retargeting consume **no credits** — only motion generation does.
- **Exports:** **FBX and GLB on a 65-bone Mixamo-named skeleton** — drops onto any Mixamo-rigged character with no remapping. Rigged characters export as Rigged GLB or FBX Binary (T-pose or with motion applied). Free clip length up to 60 s.
- **How obtained / wired in:** Browser service. Flow: sign up free → upload video / text prompt / image / model → generate → preview → export FBX/GLB → Blender (Mixamo-named, so Retarget §5 preset "Mixamo" applies directly).
- **Open step:** needs a Viggle account (free, no card) — **no account was created by this worker**.
- **Files in workdir:** none. Folder `pinoc/` empty — intentional.

## 11. Ensō Engine — free GPL community Blender 5.3 build for anime/NPR 📝 (record-only; build NOT downloaded per brief)
- **What:** Mix 3D Design's own build of **Blender 5.3** for anime/NPR work: 25 Ensō nodes (18 new in 1.1 — Cel Bands, Light Select, Shade Info, Face Shadow, Face Map, Eye Parallax, Smooth Normals, Stylized Highlight, Light Rim, Hair Shadow, Hair Highlight, Hair Ring, Painterly Normals, Mask, Blur, Reflection, Part Tags, Screen Curvature; plus Outline, Curvature, Ink Bleed, Brush Normals, Line Detect, Screen Rim, Hatching), all C++/GLSL running live in EEVEE; per-light cel shading (6 free one-node styles); anime render passes (shade/shadows/highlights/lines/flat colour/masks for face, hair, eyes, skin, cloth); **Hair Strand Data in one click**; **Wiggle Bones built in** (springy follow-through for hair/clothes/tails, Bake to Keyframes); MV Editor (lyric videos); File > Ensō Handoff Report (lists Ensō-only nodes so you know what stock Blender won't see). Installs alongside stock Blender without touching it; files open in both.
- **Source:** Showcase https://enso.mix3ddesign.com · Maker site https://mix3ddesign.com · Release post (Patreon) https://mix3ddesign.com/posts/enso-engine-1-1-175245866
- **Licence:** **Free software under the GNU GPL**, based on Blender by the Blender Foundation (per the release post).
- **Version — verified 2026-11-14:** **Ensō Engine 1.1 beta** (published 2026-11-13), built on Blender 5.3. The 1.0 Beta launched on X 2026-11-08. **Timing caveat:** 1.1 is members-first — "On **November 20** it goes out free for everyone." Until then the post is members-only (Patreon, post price $1). Files when public: `EnsoEngine-1.1-beta-windows-x64.msi` (installer) and `EnsoEngine-1.1-beta-windows-x64-portable.zip` (unzip-and-run). **Windows 10/11 64-bit only** per the post — no Linux build is listed. That matters for this Linux VM lane: the build cannot run here as-is.
- **Cost:** Engine free (GPL). Optional **Ensō NPR Pack** is paid: included for $10-tier Patreon members after 5 months of support, or **€149 one-time** at mix3ddesign.com (30+ shaders, Anime Sky, ocean, rain, Camera Flatten, smear frames, weapon trails, On Twos timing, etc.) — **record-only, do not buy**.
- **How obtained / wired in:** NOT downloaded (brief: do not download a multi-hundred-MB Blender fork build). After 20 Nov 2026: open the Patreon post above (free by then) → download the portable .zip → unzip → run — **on Windows**. On this Linux VM the parent lane must decide: run it on a Windows box, or take the GPL source / node ideas into stock Blender 5.2.4 LTS instead. Do not treat Ensō as a drop-in for the Linux Blender 5.2.4 pipeline.
- **Related (not pulled):** Goo Engine (DillonGoo Studios) is the older anime Blender fork — free to compile from source (GPL, https://github.com/dillongoostudios/goo-engine), prebuilt binaries behind Patreon (~£4.50/mo); last updated to Blender 3.6. Not part of this pull; noted only because it is the obvious comparison.
- **Files in workdir:** none. Folder `enso/` empty — intentional.

## 12. Blender MCP — official (Blender Lab) + community (MCP for Blender) ✅ DOWNLOADED
Two different servers share the name "Blender MCP". Both let an LLM client (Claude, Cursor, Codex, VS Code…) drive Blender through the Model Context Protocol; both default to port **9876** and are NOT interchangeable. Both are free and open source.

### 12a. Official — Blender Lab MCP Server
- **What:** Blender Lab's lightweight MCP server + Blender add-on. Scene analysis, renaming, docs lookup, debugging, running scripts against a live file. What Anthropic's Blender connector for Claude uses (announced 28 Apr 2026).
- **Source:** Docs https://www.blender.org/lab/mcp-server/ · code https://projects.blender.org/lab/blender_mcp
- **Licence:** **GPL-3.0-or-later** (add-on manifest in the repo).
- **Version:** **v1.0.3** ("Screenshot Fix", released **2026-09-11**; v1.0.0 was 2026-04-27). Requires **Blender 5.1 or newer** — fits the 5.2.4 LTS target.
- **Cost:** Free.
- **How obtained / wired in:** Repo cloned (`blender-mcp/blender-lab-mcp/`, 33 MB) AND the v1.0.3 release assets downloaded (sizes match the Gitea API exactly): `blender-mcp/blender-1.0.3.mcpb` (5,500,672 bytes — MCP server bundle for clients that support .mcpb) + `blender-mcp/mcp-1.0.3.zip` (17,975 bytes — the Blender add-on). Install per blender.org/lab/mcp-server: drag the add-on link/zip into Blender twice (first adds the Blender Lab extensions repository, second installs the add-on) or install from disk; then install the server as the .mcpb bundle (or from source). Note: the cloned main-branch manifest still reads version 1.0.0 — use the v1.0.3 release files, not the clone, for install.
- **⚠️ SECURITY WARNING (from Blender's own page — applies to both MCP servers):** "The MCP server will execute LLM generated code in Blender without any guards in place to protect your data from removal or being sent to a remote location." Treat as untrusted-code execution: run only on a disposable VM/copy of the work, never with live credentials or irreplaceable files in reach.

### 12b. Community — MCP for Blender (formerly "blender-mcp")
- **What:** Siddharth Ahuja's community project (Mar 2025), the one most tutorials mean by "Blender MCP". Connects Blender to any LLM; adds free asset libraries (PolyHaven, Sketchfab, Hyper3D Rodin, Hunyuan3D) and AI model generation; works with Claude/Cursor/Codex.
- **Source:** GitHub https://github.com/ahujasid/mcp-for-blender · PyPI `mcp-for-blender` · site https://mcp-for-blender.com/
- **Licence:** **MIT**.
- **Version:** **v2.2.9** (verified in the cloned `pyproject.toml`; PyPI). Renamed from `blender-mcp` → `mcp-for-blender` on 2026-09-16 to avoid confusion with the official server; `uvx blender-mcp` still works as a compatibility wrapper. Requires Blender **3.0+** and `uv` installed.
- **Cost:** Free.
- **How obtained / wired in:** Repo cloned to `blender-mcp/mcp-for-blender/` (4.6 MB). Wire-in per its README: `uvx mcp-for-blender` (server) + install the add-on (`addon.py`) in Blender. Same security warning as 12a applies.
- **Files in workdir:** `blender-mcp/blender-lab-mcp/` (clone) + `blender-mcp/blender-1.0.3.mcpb` + `blender-mcp/mcp-1.0.3.zip` + `blender-mcp/mcp-for-blender/` (clone).

## 13. RECORD-ONLY — paid tools (do not download, do not buy)
Logged for the first-buy decision only. No purchase list is being presented — these are records.

### 13a. Cascadeur — free tier (record-only; free tier is a dead end for export)
- **What:** Desktop character-animation app (physics-based posing, inbetweening, AutoPosing, ragdoll). https://cascadeur.com/ (plans: https://cascadeur.com/plans)
- **Licence / cost:** Free tier $0 forever, **non-commercial**, complete toolset — but exports **.casc only**; FBX/DAE/USD/glTF are locked behind paid. **Indie $8/mo billed annually** ($19 month-to-month; Early Black Friday pricing seen Nov 2026: $6/mo for the first 2 years) adds FBX/DAE/USD/glTF export + priority support, commercial use while revenue/funding < $100k/yr; yearly Indie converts to a perpetual build after the minimum term. Pro $33/mo billed annually ($49 month-to-month) — unlimited commercial, retargeting, environment interaction, scene linking.
- **Why record-only:** free tier cannot get a single frame into Blender (no FBX), and it is non-commercial. First paid buy candidate only if the lane needs Cascadeur's physics posing — Indie is the cheapest paid export route in the whole stack.

### 13b. Auto-Rig Pro — first paid buy (record-only)
- **What:** Blender add-on: rig characters (Smart one-click biped marker placement), retarget animation (Remap tool — Mixamo/Unreal Mannequin presets), FBX/glTF export presets for Unity/Unreal/Godot, face rig, IK/FK.
- **Source:** Superhive (formerly Blender Market) https://superhivemarket.com/products/auto-rig-pro (dev: Artell / Lucky3D) · also Gumroad https://artell.gumroad.com/l/autorigpro
- **Licence:** GPL (Blender add-on). No free version (a free demo character "Mike" exists; the add-on itself is paid-only).
- **Cost (verified against the live Superhive page, 2026-09-04 / Nov 2026 checks):** **Lite $25** one-time (core rigging only — no Smart, no Remap, no FBX/glTF export presets) · **Full $50** one-time (everything: Smart + Remap + FBX/glTF export) · 10-seat $162 · 20-seat $227 · Lite→Full upgrade $25. Yearly renewal for updates after year one is 25% of base price ($12.50) and optional; past customers keep free updates per the Gumroad note. Blender 2.93–5.2 (verify 5.2.4 support at purchase; listing said "through 5.1" in some checks and "through 5.2" in others).
- **Why it matters here:** Motion Gen's own docs (§4) tell you to retarget its SMPL-X output with Auto-Rig Pro Remap — it is the intended retarget partner for the HY-Motion pipeline. The free Retarget extension (§5) is the no-cost stand-in.

### 13c. Marvelous Designer — cloth (record-only)
- **What:** Pattern-based 3D garment simulation (drape, folds, layering); exports FBX/OBJ/Alembic/USD. Maker: CLO Virtual Fashion. https://marvelousdesigner.com/
- **Cost (verified Sep–Nov 2026):** Personal **$39/mo or $280/yr prepaid** · Student $8.25/mo · Enterprise $199/mo or $2,000/yr (Linux $2,300/yr) · 14-day free trial. Rental-only; perpetual licence discontinued for new buyers Dec 2025. Current version 2026.0 (Windows 11, RHEL/Rocky 9.5+, macOS 14+).
- **Free equivalents (not pulled, noted):** Blender's built-in Cloth simulation + Sewing tools; no free tool matches Marvelous Designer's pattern workflow.

### 13d. Substance 3D Painter — textures in Kensyouen_Y's pipeline (record-only)
- **What:** Adobe's real-time PBR texture-painting tool — the texture step in Kensyouen_Y's Maya → Substance → Blender Eevee pipeline.
- **Cost (verified Nov 2026):** No standalone Painter-only plan. **Adobe Substance 3D Texturing plan $24.99/mo** ($249.88/yr prepaid) — Painter + Designer + Sampler. **Substance 3D Collection $59.99/mo** ($599.88/yr) — adds Stager + Modeler + asset library. **Steam: Painter 2026 $199.99 one-time** (feature updates until Mar 2027, then you keep that version; no asset library / no generative AI features) or Substance Indie subscription $24.99/mo. 30-day free trial of the Collection needs an Adobe account + payment details (billing starts day 31 unless cancelled).
- **Free equivalents (verified quickly):**
  - **Blender texture paint (built in, free, GPL)** — already in the 5.2.4 pipeline; no download needed.
  - **ArmorPaint 1.0 (open source, zlib/libpng licence)** — GPU-accelerated PBR texture painting, node materials, layers, baking, path-tracing preview. Source free on GitHub https://github.com/armory3d/armorpaint (4,400+ stars, last push Sep 2026; tagged **1.0 on 3 Sep 2026**). Prebuilt binaries cost **$19 one-time** on itch.io (buy once, updates free); building from source is free but needs a toolchain (VS2022+Clang on Windows, Clang on Linux, Xcode on macOS). Not downloaded here (source clone is a build job, not a fetch — parent lane to decide; a Linux build is documented in the repo README).
  - Also noted: Material Maker (open source, procedural materials) and Mixos (browser, free to author) exist as further free texture routes — not verified in depth.

---

## Downloaded files — inventory
Workdir total ~414 MB. (`.git` dirs inside clones excluded from the per-file list below; `_unzip` is an inspection copy.)

| File | Size | SHA-256 / note |
|---|---|---|
| `hy-motion/repo/` (clone, `--depth 1`) | 40 MB | Tencent-Hunyuan/HY-Motion-1.0, code only — **no weights** |
| `motion-gen/repo/` (clone, `--depth 1`) | ~226 MB | haseebahmed295/motion_gen incl. bundled `wheels/` |
| `motion-gen/motion_gen-v1.2.0.zip` | 109,340,342 B | installable built from the clone (docs-site zip 404s) |
| `retarget/add-on-retarget-v5.2.0.zip` | 225,631 B | sha256 `521ec8ff…dcb7af3` — **matches Extensions API** |
| `retarget/_unzip/` | — | extracted copy of the zip (inspection) |
| `livelink-applicator/livelinkface_arkit_receiver/` (clone) | 256 KB | shun126/livelinkface_arkit_receiver v0.3 |
| `livelink-applicator/livelinkface_arkit_receiver-v0.3.zip` | 20,738 B | installable built from the clone |
| `blender-mcp/blender-lab-mcp/` (clone) | 33 MB | projects.blender.org/lab/blender_mcp (manifest reads 1.0.0) |
| `blender-mcp/blender-1.0.3.mcpb` | 5,500,672 B | official v1.0.3 server bundle — size matches Gitea API |
| `blender-mcp/mcp-1.0.3.zip` | 17,975 B | official v1.0.3 Blender add-on — size matches Gitea API |
| `blender-mcp/mcp-for-blender/` (clone) | 4.6 MB | ahujasid/mcp-for-blender v2.2.9, MIT |

## Open items — exact manual/browser steps left (nothing faked)
1. **KinemIQ — before 18 Nov 2026:** open https://kinemiq.app/ in a desktop browser; free account needed after the first export. Also click-download the 35-clip CC0 pack at https://kinemiq.itch.io/free-game-animations (FBX+GLB).
2. **CEB SAM 3D Body Loader:** open https://www.patreon.com/cebstudios/posts/ceb-sam-3d-body-172610949 in a browser (curl is Cloudflare-blocked) → click **Download CEB_Sam3d_Body_loader.zip** → also grab **gem_x_assets.zip** → unpack the latter into `inputs/soma_assets` inside the portable gem folder. Public post, $0, no account needed. Then verify Linux support (post says Windows) + set up the external Python 3.11 / PyTorch 2.0+ worker.
3. **Rokoko Vision:** create a free Rokoko account at https://www.rokoko.com/ (Starter plan) — 30 s/mo Vision processing, FBX export.
4. **Plask:** create a free account at https://plask.ai/ — 15 s/day, FBX/GLB/BVH, non-commercial on free tier.
5. **DeepMotion Animate 3D:** create a free account (no card) at https://www.deepmotion.com/ — re-verify the free amount live (pricing page says 25 credits/mo; FAQ says 60 s/mo). Non-commercial on free tier.
6. **PINOC (Viggle):** create a free account (no card) at https://viggle.ai/pinoc — 60 free credits, FBX/GLB on a 65-bone Mixamo skeleton, non-commercial on free tier.
7. **Live Link Face (iPhone app):** install from the App Store https://apps.apple.com/us/app/live-link-face/id1495370836 (free, v1.7.3, iOS 16+, iPhone 12+). The Blender receiver is already downloaded (§6).
8. **Ensō Engine 1.1:** free for everyone from **20 Nov 2026** — then download `EnsoEngine-1.1-beta-windows-x64-portable.zip` from https://mix3ddesign.com/posts/enso-engine-1-1-175245866. **Windows-only** — no Linux build listed; decide how it fits the Linux VM lane (Windows box vs. stock Blender 5.2.4 + Ensō's GPL ideas).
9. **HY-Motion weights (when the lane is ready):** `huggingface-cli download tencent/HY-Motion-1.0` (~26 GB) + 24–26 GB VRAM. Respect the Territory exclusion (not EU/UK/South Korea).
10. **Motion Gen models (when the lane is ready):** in-Blender download of `latest.ckpt` (1.8 GB) + Qwen GGUF (5.8 GB) after agreeing to the Tencent + Qwen licences in the setup panel.

## Corrections / findings worth flagging to the parent lane
- **No "Andy" exists** in this stack — the brief's "Andy-stack" is a working label only. The reference creator is Kensyouen_Y ("(ｲﾄｳ / Ito)"); credit them, never "Andy".
- **"Applicator for Blender" does not exist under that name** on GitHub (searched 2026-11-14). The free GitHub Live Link Face receiver that does the job is shun126/livelinkface_arkit_receiver (§6) — downloaded instead. Blender Studio's free Foscap add-on is a second option.
- **Motion Gen's docs-site zip is a dead link (404)** — the installable in this workdir was built from the author's GitHub source (v1.2.0, manifest-verified). If the author publishes a real release zip later, prefer it.
- **DeepMotion free amount is genuinely in conflict** (25 credits/mo on the pricing page vs 60 s/mo in the FAQ) — recorded both, with the pricing page treated as live.
- **HY-Motion licence excludes the EU, UK and South Korea** — read `hy-motion/repo/License.txt` before any use; this is a hard territorial limit, not a formality.
- **Ensō 1.1 is Windows-only and members-only until 20 Nov 2026** — it is not a Linux-VM drop-in today.
- **CEB loader is Windows-stated** — Linux support unproven; the SAM 3D Body upstream is normally WSL2/Linux, so a path likely exists but needs a wire-in proof.
- **KinemIQ free beta exports end 18 Nov 2026** — 4 days from pull date; the most time-sensitive item in this whole pull.
