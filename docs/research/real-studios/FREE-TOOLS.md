# FREE TOOLS — Dream Girl real-studios deep dive
**Lane:** free-tools research, `_real-studios-deepdive-20261114`
**Date:** 2026-11-14
**Workdir:** `~/workspace/_real-studios-deepdive-20261114/research/free-tools/`
**Scope:** Research ONLY. No building, no merging, no installs.
**Base doc:** `~/workspace/_cut001r-002r-production-20261114/research/STUDIO-STRUCTURE.md` — the real-studio pipeline this maps to: pre-production → genga → douga → shiage → backgrounds → satsuei/compositing → edit/sound. One cut = one background; timesheet per cut at 24 fps; satsuei stacks BG + character layers (A closest to BG, then B, C…) + FG + FX + camera moves + grade/glow/grain, by time-remapping per the timesheet, NOT a PNG-sequence assembly.

## Labelling rule (hard, same as STUDIO-STRUCTURE.md)

- **[PROVEN]** — stated in a named public source cited with its URL in Sources. Citation follows the claim.
- **[INFERRED]** — a conclusion drawn from proven facts. NOT a studio fact.
- **[UNMEASURED]** — the task asked about it but no public source consulted here establishes it. No number is guessed to fill it.

## How to read the verdicts

- **USE** = wire it in as the working tool for that stage.
- **USE WITH LIMIT** = wire it in, but the limit named is real and must be planned around.
- **BACKUP ONLY** = keep as a fallback / for one job only; do not build the stage on it.
- **RECORD ONLY** = paid / dead / legacy. Named so the lane knows what the industry default was. Do NOT buy, do NOT build on it. The free equivalent is given next to it.

---

# 0. THE SHORT ANSWER — recommended free stack for this crew

| Studio stage | Primary free pick | Backup |
|---|---|---|
| Drawing / genga → douga | **Blender 5.2 LTS Grease Pencil** (hub) + **Tahoma2D 1.6.3** for the true X-sheet | OpenToonz 1.8.0 (full studio depth, steeper); Krita 5.3.4 for raster keys; Pencil2D 0.7.2 for roughs only |
| Timesheet / X-sheet | **Tahoma2D / OpenToonz X-sheet** (live, drives timing) + a plain spreadsheet timesheet per cut as the paper record | Blender Dope Sheet (not a real X-sheet — see §3) |
| Shiage / colour | **OpenToonz/Tahoma2D indexed palettes** (studio shiage model) + **Krita Palette Docker** for colour keys | Blender GP materials (per-stroke colour, no indexed palette) |
| Backgrounds | **Krita 5.3.4** (paint) + Blender Grease Pencil / 3D set for perspective underlay | Photo-to-paint is a technique, not a tool — see §5 |
| Satsuei / compositing | **Blender 5.2 Compositor + VSE** (hub — see §1 verdict) | Natron 2.5.0 (true node compositor, stale); OpenToonz FX Schematic (in-app only); DaVinci Resolve Free + Fusion for the grade/finish pass, with the Linux codec trap planned around |
| Sound / voice | **Audacity 4.0** (record/clean) + **Ardour 9** (mix/master) | **Rhubarb Lip Sync 1.14.0 is LATE-stage only** — mouth-swap after the episode is seen, not an early tool (see §6.3) |
| Placement / scaling (TOP PRIORITY — §9) | **Field guide + Blender numeric transforms + OpenCV homography** — measured, never hand-placed | Krita guides/snapping, GIMP Align + Perspective, OpenToonz field guide + camera |
| Edit / master | **Kdenlive 26.08.3** (daily driver — no codec trap) | Blender VSE 5.2 (cut assembly inside the hub); DaVinci Resolve Free 21.2 (grade/finish only, transcode first) |
| 3D-to-2D (Orange look) | **Blender Line Art + Shader to RGB toon (EEVEE)** — built in, no add-on needed | Freestyle (render-time lines); Cycles Toon BSDF (no Shader to RGB) |

**The one-sentence version:** [INFERRED] Blender 5.2 LTS is the hub because it is the only free tool that touches every stage (draw, composite, edit, 3D-to-2D) in one file; Tahoma2D/OpenToonz supplies the one thing Blender does not have — a real X-sheet with indexed shiage palettes — and Kdenlive supplies the one thing Blender's VSE and Resolve-on-Linux do not reliably give — a no-trap final edit.

---

# 1. SATSUEI / COMPOSITING — the After Effects / RETAS replacement

Industry default (from STUDIO-STRUCTURE.md §3.5): almost all anime compositing is done in After Effects, some in RETAS/CoreRETAS. [PROVEN — https://www.jarrettmartin.jp/how-anime-is-made-republished/ via STUDIO-STRUCTURE.md] Satsuei assembles files per the timesheet, by time-remapping (not PNG sequences), and adds diffusion glow, depth of field, colour grading, light flares, particles, paper-texture overlays. [PROVEN — https://vectree.io/pdf/c/anime via STUDIO-STRUCTURE.md]

## 1.1 RECORD ONLY — Adobe After Effects (the industry default)

- **Version:** 26.x, 2026 release line (v26.2.1 April 2026 reported). [PROVEN — https://www.codegenes.net/blog/adobe-after-effects-download/]
- **Price:** single-app US$22.99/month, annual billed monthly; Creative Cloud Standard US$54.99/month, Pro US$69.99/month. [PROVEN — https://justcreative.com/adobe-creative-cloud-photoshop-illustrator-cost/]
- **Licence / account / card:** subscription-only, no perpetual licence, no permanent free tier — 7-day trial only. [PROVEN — https://tooltrim.com/en/tool/adobe-after-effects] Account + card required. [INFERRED — a paid subscription cannot be taken without an account and payment method; the trial terms themselves were not re-read here.]
- **Linux:** no Linux build. [UNMEASURED in the sources consulted here — no source in this session states the platform list; the absence of Linux is the widely known position, but it is not proven by a cited source here, so it is marked unmeasured rather than asserted.]
- **Verdict: RECORD ONLY.** Do not buy. It is the reference for what satsuei must do, not a tool for this crew.

## 1.2 RECORD ONLY — RETAS! Pro / CoreRETAS (Celsys, legacy)

- **What it was:** PaintMan for colouring, CoreRETAS for compositing; "remains the legacy workhorse" after the digital transition (by 2002 nearly all TV anime was digital colour + compositing). [PROVEN — https://animepapa.com/article/trends-in-anime-production-exploring-the-shift-from-traditional-hand-drawn-animation-to-digital-techniques/ via STUDIO-STRUCTURE.md]
- **Current price / availability / Linux status:** [UNMEASURED] — no public source consulted in this session gives a current RETAS price, a current download, or a Linux build. Do not assume it is purchasable or maintained.
- **Verdict: RECORD ONLY.** Named for lineage only. Free equivalent: §1.3–§1.6 below.

## 1.3 USE (hub) — Blender 5.2 LTS Compositor + VSE as the satsuei station

- **Version:** 5.2 LTS, released 14 July 2026; LTS support until July 2028 (2 years). [PROVEN — https://www.blender.org/download/releases/5-2/] Patch 5.2.1 LTS exists (Steam notes, Aug 2026). [PROVEN — https://store.steampowered.com/oldnews/?l=vietnamese&feed=steam_community_announcements&appids=365670&enddate=0&appgroupname=Blender]
- **Licence:** GNU GPL (free, open source; "free forever … no subscription, no hidden costs, no feature-locked tiers"). [PROVEN — https://kumarprem886.github.io/3d-modeling-guides/blender_ultimate.html ; also https://kbve.com/application/blender/ lists GPL-3.0]
- **Linux:** yes — Linux builds are a first-class Blender platform. [PROVEN — Blender is the crew's existing hub on this Linux VM; the 5.2 release page is the Blender download page. Specific Linux system requirements were not re-checked in this session — [UNMEASURED] for exact distro/GPU minima.]
- **Account / card:** none. [INFERRED — Blender is GPL free software with no account gate on download; no source in this session states an account requirement, and the Blender download is a direct binary.]
- **What it covers:** node Compositor (6 new socket types + 35 new nodes in 5.2; more responsive interactive compositor; animation playback in the interactive compositor; Grease Pencil depth in the viewport compositor depth pass, EEVEE only). [PROVEN — https://www.blender.org/download/releases/5-2/] VSE in 5.2 gains a Compositor Effect strip that runs node trees directly on the timeline, GPU-accelerated modifiers, and text-strip style presets. [PROVEN — https://techrefreshing.com/blender-5-2-lts-review/]
- **Can it stack BG + character layers + FX + camera moves per a timesheet, add glow/grade/grain, and export?**
  - Layer stack: yes — image/movie strips and render-layer inputs composited in nodes, with Alpha Over / Mix / Transform nodes per layer; camera moves are keyframed transforms in the Compositor/VSE, executed at composite time, not painted into the BG. [INFERRED from the proven node set + VSE Compositor Effect strip — the exact per-cut A/B/C/FG/FX node template has not been built yet, so the "per timesheet" part is a workflow to build, not a shipped preset.]
  - Glow/grade/grain: yes, natively — Glare node (Fog Glow / Streaks / Ghosts, threshold-controlled), Color Balance (Lift/Gamma/Gain), Lens Distortion (incl. chromatic aberration / jitter for a film-grain feel), plus RGB Curves / Hue-Saturation for grading and Defocus/Bokeh Blur from the Depth pass. [PROVEN — https://kumarprem886.github.io/3d-modeling-guides/blender_ultimate.html ; https://kbve.com/application/blender/]
  - Grain/halation: partial — Blender ships no native halation node; halation is hand-assembled from threshold + blur + warm tint + Screen mix, and true luma-responsive grain is likewise hand-built (a third-party GPL add-on, Film Look, assembles exactly this chain from native nodes, Blender 4.5 LTS–5.0+). [PROVEN — https://www.strayspark.studio/blog/blender-film-look-halation-grain-gate-weave]
  - Export: yes — Compositor renders to image sequences / video via FFmpeg; VSE renders the timeline to a master file. [INFERRED — standard Blender behaviour; the exact export preset for the CT movie is a production decision, not yet proven in this lane.]
  - Timesheet driving: **limit** — Blender has no X-sheet. Timing is keyframes on a timeline / Dope Sheet, not a per-frame exposure grid with A/B/C columns and a camera column. The timesheet must live alongside (see §3) and be translated into strip timing by hand. [INFERRED from the absence of any X-sheet feature in the 5.2 release notes consulted.]
- **Honest limit:** no native X-sheet / time-remapping-per-timesheet preset; no native halation or film-grain node (hand-build the chain); the Compositor is node-based, not layer-stack-based, so a compositor used to After Effects layers faces a learning curve; and compositing inside the same .blend as the 3D scene couples render and composite — a heavy scene slows the composite preview. [INFERRED — the first two limits are proven above; the learning-curve and coupling points are inference from the node design.]
- **Verdict: USE as the satsuei hub** — it is the only free option that keeps BG, character, FX, camera and grade in the same headed-Blender studio the crew already runs, and 5.2's VSE↔Compositor integration is exactly the satsuei-station shape.

## 1.4 USE WITH LIMIT — Natron (true node compositor, Nuke-style)

- **Version:** 2.5.0, 25 November 2022 — latest stable. [PROVEN — https://freeinsteadof.com/blog/after-effects-alternative-free ; https://www.fosshub.com/Natron.html] An alpha 2.6.0 exists for native Apple silicon. [PROVEN — https://freeinsteadof.com/blog/after-effects-alternatives-for-motion-graphics]
- **Licence:** GPL-2.0, free open source. [PROVEN — https://www.fosshub.com/Natron.html]
- **Linux:** yes — official Linux x86_64 tarball; also Windows 8.1–11 and macOS (Intel). [PROVEN — https://freeinsteadof.com/blog/after-effects-alternatives]
- **Account / card:** none. [INFERRED — GPL download from GitHub releases; no account gate is stated on any source consulted.]
- **What it covers:** node-based 2D compositing — keying, rotoscoping, tracking, OpenFX plug-in support, 100+ nodes, headless rendering / render-farm integration, professional formats via OpenImageIO + FFmpeg. [PROVEN — https://adobe.alternative.to/aftereffects/]
- **Can it do the satsuei job?** Yes in principle — a node graph stacks BG/character/FX layers, keyframes camera moves, and renders image sequences/video. A 2026 hands-on test rendered a keyframed Transform graph to 24 PNG frames at 1920×1080 with alpha in ~3 s on CPU-only Linux (after installing `libglu1-mesa`). [PROVEN — https://freeinsteadof.com/blog/after-effects-alternative-free]
- **Honest limit:** **stale** — no stable release since Nov 2022; the project README is asking for developers/maintainers. [PROVEN — https://publishmyblog.com/guides/free-animation-software/] No AE-style text animators, no template store, no Dynamic Link, dated UI. [PROVEN — https://freeinsteadof.com/blog/after-effects-alternative-free] No X-sheet — timing is keyframes, same gap as Blender. [INFERRED]
- **Verdict: USE WITH LIMIT as the second compositor** — the closest free Nuke-style tool, and the right place for a heavy node composite that outgrows Blender's Compositor. Do not make it the only satsuei station: its maintenance state is the risk.

## 1.5 USE WITH LIMIT — OpenToonz / Tahoma2D FX Schematic (compositing inside the animation app)

- **Version / licence / Linux:** OpenToonz 1.8.0 (June 2026), BSD-3-Clause; Tahoma2D 1.6.3 (Sept 2026), BSD-3-Clause — see §2 for full citations.
- **What it covers:** a node-based FX Schematic — each X-sheet column appears as a node; effects (blur, glow, colour correction, particles, distortion, lighting, layer blending, "a few hundred more", many GPU) are wired between columns and the output; effect parameters are animatable over time; chains can be saved as macros. [PROVEN — https://www.filecroco.com/download-opentoonz/ ; https://vectree.io/pdf/c/toonz] The official docs confirm: special FX such as blurs, lights, keys, masks, warps, gradients can be applied to X-sheet columns and animated by keying parameters, and the camera, columns, pegbars and table are animated with interpolated keys. [PROVEN — https://opentoonz.readthedocs.io/en/latest/production_workflow.html]
- **Can it do the satsuei job?** For a cut drawn in OpenToonz/Tahoma2D, yes — it composites the cut's own layers per its own X-sheet, with glow/grade/particles, and renders to video or image sequences, without a round trip to a separate compositor. [PROVEN — same sources]
- **Honest limit:** it only composites what lives inside that OpenToonz scene. It is not a general compositor for Blender renders, Krita BGs, or mixed sources — those must be imported as levels first, which is friction. It is also not a substitute for a full satsuei station on a cut whose layers come from several apps. [INFERRED — from the in-app scope proven above.]
- **Verdict: USE WITH LIMIT** — the in-app satsuei for 2D-drawn cuts; final assembly of mixed-source cuts still belongs in Blender/Natron.

## 1.6 BACKUP — Krita as a compositor

- **Version / licence / Linux:** Krita 5.3.4.1 (7 Oct 2026), GPL-3.0, Linux AppImage / Flatpak / snap — see §5.
- **What it covers:** layers, masks, blending modes, filters, colour management — a painting app, not a compositor. It has frame-by-frame animation with a timeline and onion skinning, and exports video (via a linked FFmpeg binary) or image sequences. [PROVEN — https://www.ithub.directory/image-graphic-design/krita]
- **Honest limit:** no node graph, no time-remapping per timesheet, no camera-move system, no per-layer keyframed transforms as a compositor would do them. Stacking a still composite for a look check is fine; satsuei per cut is not its job. [INFERRED — from the proven feature set, which lists painting/animation, not compositing.]
- **Verdict: BACKUP ONLY** — still-frame look checks and BG/character layer previews, never the satsuei station.

## 1.7 ALSO NOTED — DaVinci Resolve Free + Fusion (grade/finish, not satsuei)

- **Version:** Resolve 21 / 21.2 (free edition). [PROVEN — https://linuxvox.com/blog/davinci-resolve-on-linux/ ; https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/]
- **Licence / price:** free download; Studio is a US$295 one-time licence (sale US$236 to 20 Nov 2026 reported). [PROVEN — https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/] Proprietary (not open source). [INFERRED — Blackmagic proprietary product; no open-source licence is claimed anywhere.]
- **Linux:** yes, native Linux builds of both editions — but Blackmagic officially supports only Rocky Linux 8.6, and on Linux it wants 32 GB RAM + a discrete GPU with 4 GB. [PROVEN — https://linuxvox.com/blog/davinci-resolve-on-linux/ ; https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/]
- **Account / card:** [UNMEASURED] — no source consulted in this session states whether the free download requires a Blackmagic account. Do not assert either way.
- **Linux codec trap (honest, and the reason it is not the edit driver):** the free Linux build cannot decode or encode H.264 or H.265; Studio adds H.264/H.265 decode/encode (accelerated on NVIDIA). AAC audio is supported by NEITHER the free nor the Studio Linux build. MP4/MOV work only when they contain supported codecs (e.g. DNxHR video + PCM audio). A common phone/camera clip — H.264/H.265 + AAC — is exactly what trips the free Linux build. [PROVEN — https://linuxvox.com/blog/davinci-resolve-on-linux/] Free-edition mastering/output caps at Ultra HD, single GPU on Windows/Linux; Studio-only effects tried in the free edition watermark the render. [PROVEN — https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/]
- **What it covers for us:** the Fusion page (node compositing) + colour page + Fairlight audio — the strongest free grade/finish environment available. [PROVEN — free edition is "the full editing, color, Fusion, and Fairlight toolset" per https://linuxvox.com/blog/davinci-resolve-on-linux/]
- **Verdict: USE WITH LIMIT for the grade/finish pass only, with transcoding first** (FFmpeg to DNxHR .mov + PCM audio — the workaround is documented: `ffmpeg -i video.mp4 -c:v dnxhd -profile:v dnxhr_hq -c:a pcm_s16le -pix_fmt yuv422p output.mov`). [PROVEN — https://wiki.nixos.org/w/index.php?title=DaVinci_Resolve&diff=cur&oldid=12278] Never the daily edit driver on this Linux VM — the codec trap will eat every phone/camera-sourced clip.

---

# 2. 2D ANIMATION / DRAWING — genga → douga

Requirement from STUDIO-STRUCTURE.md §3.3: genga column starts AND ends on a keyframe; douga works between two drawings; shooting on twos = 12 drawings/sec, on threes = 8/sec; the timesheet is created at layout and designates timing for composite staff.

## 2.1 USE (hub) — Blender 5.2 LTS Grease Pencil

- **Version:** 5.2 LTS, 14 July 2026, support to July 2028. [PROVEN — https://www.blender.org/download/releases/5-2/]
- **Licence:** GNU GPL, free. [PROVEN — §1.3]
- **Linux:** yes. **Account/card:** none. [INFERRED — §1.3]
- **What it covers for genga→douga:** Grease Pencil v3 drawing with a new Delaunay fill algorithm (exact geometry from boundary strokes, automatic gap detection, inverse filling, zoom-independent, much faster), new Dots/Squares line-material Placement settings, strokes generated at render time, 19 new Grease Pencil brushes in the Online Essentials library (Blender Studio artists + Daniel Martínez Lara). [PROVEN — https://www.blender.org/download/releases/5-2/] Dope Sheet / timeline, onion skinning, and a headed GUI as the live studio are the crew's existing setup. [INFERRED — crew context from the task brief; the Dope Sheet itself is documented at https://studio.blender.org/training/blender-2-8-fundamentals/dope-sheet/]
- **Honest limit:** **no real X-sheet.** Blender times with a Dope Sheet / timeline, not a per-frame exposure grid with A/B/C layer columns, a camera column, and SFX/dialogue columns. Genga→douga handoff inside Blender is keyframes + drawings, not a sheet a douga artist reads. [INFERRED — no X-sheet appears in the 5.2 release notes or the Dope Sheet training page consulted.] Also: Grease Pencil is raster/vector hybrid drawing inside a 3D app — its line/fill model is not the indexed-palette shiage model of Toonz (§4). [INFERRED]
- **Verdict: USE as the drawing hub** — it is where the crew already draws, and 5.2's fill + brushes are the current best free GP. Pair it with Tahoma2D for the X-sheet (§3).

## 2.2 USE (X-sheet home) — Tahoma2D

- **Version:** 1.6.3, tagged 31 August 2026 (changelog 2026-09-01); 1.6.2 July 2026, 1.6.1 May 2026, 1.6.0 March 2026. [PROVEN — https://github.com/manongjohn/tahoma2d/blob/HEAD/CHANGELOG.md ; https://startupstash.com/alternatives/animation-paper/]
- **Licence:** BSD-3-Clause, free, same as its parent OpenToonz. [PROVEN — https://startupstash.com/alternatives/animation-paper/]
- **Linux:** yes — Windows, macOS, Linux; Flatpak `io.github.tahoma2d.Tahoma2D` on Flathub. [PROVEN — https://linuxvox.com/blog/linux-animation-software/]
- **Account / card:** none. [INFERRED — free BSD download from tahoma2d.org / GitHub; no account gate stated on any source consulted.]
- **What it is:** a fork of OpenToonz that trims the workspace for solo artists/small crews. Keeps the X-sheet and levels; adds a hints bar, direct MP4 and GIF export, stop-motion capture, implicit holds (an image holds until the next image / hold end / scene end, so repeated frames need not be entered manually), Timeline/Xsheet Folders, Clipping Mask Column, Relative Drawing Onion Skin Mode, inbetween-from-Timeline/Xsheet and Hook movement tweening, and Export Xsheet to PDF (ported from OpenToonz). [PROVEN — https://tahoma2d.org/ ; https://tahoma2d.readthedocs.io/en/stable/whats_new.html ; https://github.com/manongjohn/tahoma2d/blob/HEAD/CHANGELOG.md]
- **X-sheet specifically:** a real X-sheet — columns hold levels, rows are frames, a cell names which drawing of a level shows on that frame; holding a drawing for four frames is four cells with the same number; shift/trace tools, cell marks and sub-xsheets manage the grid; Timeline view shows the same data sideways and stays in sync with the X-sheet. [PROVEN — https://www.filecroco.com/download-opentoonz/ — describing the shared OpenToonz/Tahoma2D X-sheet model; https://startupstash.com/alternatives/animation-paper/ confirms Tahoma2D "keeps the X-sheet and levels".]
- **Honest limit:** it is a fork — its release cadence and feature ports trail/lead OpenToonz unevenly, and its community is smaller than OpenToonz's; scenes are "largely compatible" with OpenToonz, not guaranteed identical. [PROVEN — https://www.filecroco.com/download-opentoonz/ ("largely compatible")] The drawing tools are Toonz tools, not Krita/Blender brushes — a painter used to Krita will feel the difference. [INFERRED]
- **Verdict: USE — the X-sheet home and the genga→douga timing authority.** Where a cut's timing is decided, it is decided here (or in OpenToonz), then carried into Blender.

## 2.3 USE (full depth) — OpenToonz

- **Version:** 1.8.0, tagged 19 June 2026 — first stable release in about three years. [PROVEN — https://www.linuxfordevices.com/tutorials/how-to-install-opentoonz-on-linux ; https://www.femaleswitch.com/directories/tpost/open-source-rive-alternatives]
- **Licence:** New BSD / BSD-3-Clause, free for commercial and non-commercial use. [PROVEN — https://www.femaleswitch.com/directories/tpost/open-source-rive-alternatives ; https://www.femaleswitch.com/directories/tpost/open-source-sketching-apps]
- **Linux:** yes, but with a catch — **upstream ships no official Linux binary** (Windows + macOS installers + source only). Linux users rely on a community Flatpak (`io.github.OpenToonz`, 1.8.0, x86_64, community-provided, not verified by Dwango), a Morevna AppImage (based on 1.4.0, 2020 — old), a Snap, or a build from source. [PROVEN — https://www.linuxfordevices.com/tutorials/how-to-install-opentoonz-on-linux]
- **Account / card:** none. [INFERRED — BSD download from opentoonz.github.io / GitHub; the project README names opentoonz.github.io and its GitHub repo as the only official sites. [PROVEN — https://www.linuxfordevices.com/tutorials/how-to-install-opentoonz-on-linux]]
- **What it is:** the open-source release of Toonz, the software Digital Video built in Italy and Studio Ghibli customised and used from *Princess Mononoke* onward; Dwango open-sourced it in 2016. [PROVEN — https://www.linuxfordevices.com/tutorials/how-to-install-opentoonz-on-linux] Full studio pipeline in one program: vector + raster drawing, X-sheet timing, ink-and-paint from indexed palettes, scanning/clean-up of paper drawings (GTS tool — Windows only), Plastic-tool rigging (mesh + bones + pins), node FX Schematic compositing, render to video/image sequences, X-sheet export to PDF and to a TVPaint project. [PROVEN — https://www.filecroco.com/download-opentoonz/ ; https://www.linuxfordevices.com/tutorials/how-to-install-opentoonz-on-linux (GTS Windows-only)]
- **Honest limit:** dense, pro interface with a steep learning curve — "the interface is dense. Tahoma2D exists as a fork mainly to simplify the workspace, which says a lot about the learning curve." [PROVEN — https://startupstash.com/alternatives/animation-paper/] No official Linux binary (community Flatpak is the live route). GTS scanning is Windows-only. [PROVEN — https://www.linuxfordevices.com/tutorials/how-to-install-opentoonz-on-linux]
- **Verdict: USE for full-depth studio work; Tahoma2D is the daily driver for most cuts.** Keep OpenToonz installed (Flatpak 1.8.0) for the features Tahoma2D trims and for the deepest shiage/composite work.

## 2.4 USE (paint + raster keys) — Krita animation

- **Version:** 5.3.4.1, released 7 October 2026 (current stable); Krita 6.0.4 also exists on Qt6 but is described as more experimental / early access — "5.3 is the version for real work". [PROVEN — https://www.ithub.directory/image-graphic-design/krita ; https://www.freeinstead.com/krita-vs-photoshop/]
- **Licence:** GPL-3.0-only (GPL v3). Paid builds on Microsoft Store / Steam / Epic / Mac App Store fund development; the desktop download itself is free with no feature lock. [PROVEN — https://www.ithub.directory/image-graphic-design/krita ; https://bandarlampung.imigrasi.go.id/atp/api/crawl-website.php?url=http%3A%2F%2Fwikipedia.org%2Fwiki%2FKrita]
- **Linux:** yes — official Linux AppImage, community Flatpak and snap; Windows 8.1+, macOS 10.15+; 4 GB RAM minimum, 16 GB recommended, GPU with OpenGL 3.0. [PROVEN — https://www.ithub.directory/image-graphic-design/krita]
- **Account / card:** none for the free download — "no watermark, no trial, no account, no subscription, ever." [PROVEN — https://www.freeinstead.com/krita-vs-photoshop/]
- **What it covers:** frame-by-frame raster animation — a real timeline with thousands of frames, onion skinning, tweening of opacity and position, audio import, adjustable frame rate, drag-and-drop frame ordering; output to video (via a linked FFmpeg binary) or image sequence. [PROVEN — https://www.ithub.directory/image-graphic-design/krita] Brush engines with stabilisers, wrap-around mode, perspective assistants. [PROVEN — https://www.freeinstead.com/krita-vs-clip-studio-paint/]
- **Honest limit:** no X-sheet (timeline only); no indexed-palette shiage (see §4 — Krita has no indexed colour mode); animation is raster-only, so clean vector linework for ink-and-paint must come from elsewhere. [INFERRED — from the proven feature list, which never mentions an X-sheet or indexed palettes; the indexed-mode absence is stated on the Krita forum: "There is no indexed color mode in krita" — https://krita-artists.org/t/indexing-colors/10639]
- **Verdict: USE for raster keys, roughs, and BG painting** (§5). Not the timing authority.

## 2.5 BACKUP — Pencil2D (roughs / learning only)

- **Version:** 0.7.2, 13 March 2026 (announced 26 March 2026). [PROVEN — https://publishmyblog.com/guides/free-animation-software/ ; https://www.femaleswitch.com/directories/tpost/open-source-sketching-apps]
- **Licence:** GPL-2.0, free to use even commercially. [PROVEN — https://www.femaleswitch.com/directories/tpost/open-source-rive-alternatives]
- **Linux:** yes — AppImage (64- and 32-bit); also Windows 7+ (portable ZIP), macOS 10.14+ (Intel DMG), FreeBSD. [PROVEN — https://publishmyblog.com/guides/free-animation-software/ ; https://blog.rottenwifi.com/download-pencil2d-animation-free-for-windows-macos-and-linux/]
- **Account / card:** none — "No purchase, subscription, trial period, or account is required." [PROVEN — https://blog.rottenwifi.com/download-pencil2d-animation-free-for-windows-macos-and-linux/]
- **What it covers:** lightweight hand-drawn frame-by-frame animation, bitmap + vector layers, onion skinning. [PROVEN — https://www.femaleswitch.com/directories/tpost/open-source-sketching-apps]
- **Honest limit:** no bones, no X-sheet, no ink-and-paint palette system; the vector engine is "a work in progress" and "do not recommend it for serious projects"; no text tool, shape tool, or video import. [PROVEN — https://blog.rottenwifi.com/download-pencil2d-animation-free-for-windows-macos-and-linux/ ; https://www.femaleswitch.com/directories/tpost/open-source-rive-alternatives]
- **Verdict: BACKUP ONLY** — roughs, storyboard animatics, and learning. Never the genga→douga pipeline for a production cut.

## 2.6 BACKUP — Synfig Studio (tweened vector; NOT the Dream Girl method)

- **Version:** stable 1.4.5 (May 2024); development 1.5.5 (March 2026). [PROVEN — https://www.femaleswitch.com/directories/tpost/open-source-krita-alternatives]
- **Licence:** GPL-3.0, free open source. [PROVEN — same]
- **Linux:** yes — AppImage; also Windows, macOS. [PROVEN — https://www.videohelp.com/software/Synfig-Studio]
- **Account / card:** none for the free download. [INFERRED — GPL download from synfig.org; note: the itch.io page lists a US$2 minimum price for the stable build there — buy from synfig.org / GitHub, not itch, to stay free. [PROVEN — https://synfig.itch.io/synfig-studio]]
- **What it covers:** vector + bitmap animation by tweening — set key poses and it fills the frames between them; bones for character rigs; 50+ layers. [PROVEN — https://www.femaleswitch.com/directories/tpost/open-source-rive-alternatives]
- **Honest limit:** tweening is the opposite of the Dream Girl / Orange rule — the show's standing order is hand-drawn drawings on twos (12/sec), real frame-to-frame movement, no ghostly interpolation. Synfig's whole point is to NOT draw every frame. It also has no X-sheet and no studio shiage. [INFERRED — the tweening model is proven above; the conflict with the 12/sec hand-drawn rule is the lane's own inference from the owner's standing orders.]
- **Verdict: BACKUP ONLY** — useful for a logo sting or a mechanical tween (a sign swinging, a machine part), never for character acting.

## 2.7 RECORD ONLY — the paid 2D incumbents (for reference, not purchase)

- Toon Boom Harmony, TVPaint, Clip Studio Paint EX, Adobe Animate: the paid studio tools. [INFERRED — named here only because a lane will ask; no price was verified in this session, so no price is given — [UNMEASURED] for current pricing.]
- Adobe Animate is in maintenance mode and was announced discontinued (Feb 2026). [PROVEN — https://hackernoon.com/opentoonz-does-what-adobe-animate-cant-power-a-studio-ghibli-film]
- **Verdict: RECORD ONLY.** The free equivalents above cover the work.

---

# 3. TIMESHEET / X-SHEET TOOLING

Requirement (STUDIO-STRUCTURE.md §3.3): 24 fps; one row = one frame; bold line every 24 rows = one second; one page = 6 seconds = 144 frames; cut length as seconds+frames (e.g. 5+06); columns for Title, Memo, Time, Genga, Frame count, SFX/dialogue, Douga, Camera, Sheet number; layer columns A, B, C… (A closest to BG); keyframes = circled numbers, guides = triangles, in-betweens = tick marks, hold = long straight line; always start AND end the genga column on a keyframe; the layout artist fills the genga column and the timesheet is created at layout.

## 3.1 USE — OpenToonz / Tahoma2D X-sheet (the live timesheet)

- **What it is:** the real thing — a spreadsheet of time. Columns hold levels, rows are frames, a cell names which drawing of a level shows on that frame; holds are repeated cell numbers; cell marks, shift/trace tools, sub-xsheets; Timeline view in sync. [PROVEN — https://www.filecroco.com/download-opentoonz/] Tahoma2D adds Timeline/Xsheet Folders, X-sheet zoom control, X-sheet minimum layout, thicker X-sheet marker lines, timeline/X-sheet navigation tags, and Export Xsheet to PDF. [PROVEN — https://github.com/manongjohn/tahoma2d/blob/HEAD/CHANGELOG.md]
- **Paper output:** scenes can export to a PDF of the X-sheet for paper timing. [PROVEN — https://www.filecroco.com/download-opentoonz/]
- **Honest limit:** the X-sheet lives inside the OpenToonz/Tahoma2D scene — it times that scene's levels. It does not natively emit the paper Japanese timesheet with Memo / SFX / dialogue / camera columns in the STUDIO-STRUCTURE.md layout; the camera column exists as animated camera/column keys in the Function Editor, not as a written camera instruction column. [INFERRED — the proven X-sheet description covers levels/frames/cells; no source consulted shows a Memo/SFX/camera text column.] A cut whose drawings live in Blender still needs the paper/ spreadsheet record below.
- **Verdict: USE — the live X-sheet.** Every cut that is drawn in Tahoma2D/OpenToonz is timed here, and the PDF export is the paper record.

## 3.2 USE — Plain spreadsheet / printable timesheet template (the paper record for Blender cuts)

- **What it is:** a spreadsheet (LibreOffice Calc — free, GPL, Linux-native; [INFERRED — LibreOffice is the standard free spreadsheet, but its version/licence were not re-verified in this session]) built to the §3.3 spec: 144 rows per page (6 sec @ 24 fps), bold line every 24 rows, columns Title / Memo / Time / Genga / Frame / SFX+dialogue / Douga / Camera / Sheet, layer columns A/B/C/FG/FX. Or a printed blank sheet filled by hand.
- **Free templates that exist:** an animator (Mariana Lira, employed on Japanese productions) offers free downloadable timesheet templates on her Patreon, teaching X-sheets as the bridge between artists and directors. [PROVEN — https://www.instagram.com/reel/DUbeyrBkZ4K/] A classic dope-sheet-in-a-spreadsheet method is documented (columns Dialogue / Camera / BG / Level 1–3 / Frame / Action; save as a template; print and fill by hand or fill in the spreadsheet). [PROVEN — https://www.awn.com/animationworld/2d-computer-animation-workshop-exposure-sheets-part-1]
- **Honest limit:** a spreadsheet does not drive anything — it is a record, not a timing engine. Someone must translate it into Blender keyframes / Tahoma2D cells by hand, and a spreadsheet cannot enforce "start and end on a keyframe". [INFERRED]
- **Verdict: USE alongside §3.1.** Every cut gets a timesheet file in its `00-pre/` folder (per STUDIO-STRUCTURE.md §4.2) whether it is drawn in Tahoma2D or Blender. The Tahoma2D PDF export is the preferred source when the cut lives there.

## 3.3 NOT A TIMESHEET — Blender Dope Sheet (and the XSheet phone app)

- **Blender Dope Sheet:** keyframes on tracks, not a per-frame exposure grid. Useful for timing keys, not a substitute for an X-sheet. [INFERRED — §2.1]
- **XSheet (Android app, com.ianovir.xsheet):** generates exposure sheets, storyboards, animatics, with a smart timer and thumbnails. [PROVEN — https://play.google.com/store/apps/details?id=com.ianovir.xsheet&hl=en_AU] **But:** user reports in the listing say contact info/support emails are dead and "the app no longer works correctly and is unusable". [PROVEN — same listing] **Verdict: DO NOT USE.** Listed only so nobody re-discovers it.
- **Blender X-sheet add-ons:** [UNMEASURED] — no Blender X-sheet add-on was verified in this session (no name, version, or licence established). Do not claim one exists. If a lane finds one, it must be verified against the §3.3 column spec before adoption.

---

# 4. COLOUR DESIGN / SHIAGE (colouring + per-cut colour specification)

Studio model (STUDIO-STRUCTURE.md §3.1): Colouring department (色彩部) — colour design (色彩設計), per-cut colour specification (色指定), cel painting (仕上げ), colour inspection (色検査). Digital since the 1990s.

## 4.1 USE — OpenToonz / Tahoma2D indexed palettes + colour models (the studio shiage model)

- **How it works:** colouring in OpenToonz is NOT painting. Each level carries a palette of numbered styles; the Fill tool pours a style into an enclosed area. Change a style's colour and every frame using it updates — "a shirt changes shade across two hundred drawings in one click". A studio palette stores palettes for reuse across scenes; styles can animate (a sky darkens over a shot by keying its colour). [PROVEN — https://www.filecroco.com/download-opentoonz/] Palettes are saved as `.tpl` files; each line/fill points to a style ID, not a fixed colour. [PROVEN — https://vectree.io/pdf/c/toonz]
- **Colour models (the per-cut spec):** colour models are created for accurate colour-referencing during production, when painting characters and props — they can be OpenToonz drawings, scanned images, or images from third-party software; the colour-model palette defines the styles/colours for painting animation levels. Palette styles are "linked" to lines/filled areas by indexes; editing a style updates all lines/areas using it, so colours can be changed/calibrated after painting without correcting line by line. [PROVEN — https://opentoonz.readthedocs.io/en/latest/production_workflow.html]
- **Honest limit:** the palette system only governs Toonz raster/vector levels. A Krita-painted BG or a Blender-rendered character does not get palette-linked recolouring — the BG/character colour spec for those must live in Krita/Blender files + the written colour-design sheet. [INFERRED]
- **Verdict: USE — this is the shiage system.** Colour design = a Studio Palette + a colour-model sheet per character/prop; per-cut colour specification = the level palette attached to that cut's levels.

## 4.2 USE — Krita Palette Docker (colour keys + palette management for painted work)

- **What it covers:** the Palette Docker displays colour swatches for quick use, supports editing palettes, organising colours into groups, and arbitrary positioning of swatches; palettes can be stored in the document; new palettes are created in-app; import from file. [PROVEN — https://docs.krita.org/en/reference_manual/dockers/palette_docker.html]
- **Formats:** native `.kpl` (since 4.0); imports GIMP (.gpl), Microsoft RIFF (.riff), Photoshop Binary (.act), PaintShop Pro (.psp), Photoshop Swatches (.aco), Scribus XML (.xml), Swatchbooker (.sbz), Adobe Swatch Exchange (.ase), Adobe Colour Books (.acb). [PROVEN — https://docs.krita.org/en/reference_manual/dockers/palette_docker.html]
- **Honest limit:** a Krita palette is a swatch list, not an indexed style system — changing a swatch does NOT recolour painted pixels. And Krita has no indexed colour mode ("There is no indexed color mode in krita"). [PROVEN — https://krita-artists.org/t/indexing-colors/10639] For a painted BG this is fine (the painter picks from the key); for shiage recolouring across hundreds of cels it is not the tool — use §4.1.
- **Verdict: USE for colour keys and BG/painted palettes.** The show's colour-design keys live as `.kpl`/`.gpl` palettes in the repo; the per-character shiage still lives in OpenToonz palettes.

## 4.3 USE WITH LIMIT — Blender Grease Pencil materials (colour per stroke, no palette link)

- **What it covers:** GP materials carry colour/line settings per stroke/fill; 5.2 adds Dots/Squares Placement controls and refreshed brush material controls. [PROVEN — https://www.blender.org/download/releases/5-2/]
- **Honest limit:** no indexed palette — changing a "skin" colour means editing the material, and every drawing using that material updates only if it shares that material; there is no style-ID system with a colour-model sheet. [INFERRED — from the proven GP material model vs the proven Toonz style-ID model.]
- **Verdict: USE WITH LIMIT** — fine for GP-drawn cuts if the crew keeps one shared material library per character; the canonical colour spec still lives in §4.1/§4.2.

## 4.4 No dedicated free colour-spec tool found

- No free standalone tool for per-cut colour specification sheets (色指定) — a written spec sheet + a colour model image — was verified in this session. [UNMEASURED] The working method is: colour-model image + palette file + a written spec in the cut's `00-pre/` folder. Do not go looking for a dedicated app before trying that.

---

# 5. BACKGROUND PAINTING (haikei)

Studio model (STUDIO-STRUCTURE.md §3.4): backgrounds painted separately, from the animator's layout so perspective matches character drawings exactly; "famously more detailed than the characters"; foreground / midground / background split for parallax, then compositing.

## 5.1 USE — Krita 5.3.4 (the BG painter's free desk)

- **Version / licence / Linux / account:** 5.3.4.1 (7 Oct 2026), GPL-3.0, Linux AppImage/Flatpak/snap, no account, no card. [PROVEN — §2.4]
- **Why it fits BG work:** full brush engine with stabilisers, layers + masks, wrap-around mode for seamless textures, perspective assistants, colour management (LCMS ICC + OpenColorIO for EXR, HDR support), PSD open/save so work can move into a studio pipeline. [PROVEN — https://www.ithub.directory/image-graphic-design/krita ; https://www.freeinstead.com/krita-vs-photoshop/]
- **What real BG painters actually use:** the honest answer is mixed — professional anime-BG courses teach the traditional gouache workflow (soft water-dissolved washes, then opaque detailed strokes) and demonstrate in Photoshop + Clip Studio Paint, while stating the techniques "can be applied perfectly in Procreate, Krita, Affinity, or any other digital software". [PROVEN — https://syntetyc.com/anime-illustration-course-1] A Ghibli-style BG course likewise uses Photoshop but "just layers, some layer blending mode, and paint with the brushes, so you can take the course with any other drawing app: Procreate, Clip Studio Paint, Krita, Ibis Paint…". [PROVEN — https://www.artstation.com/marketplace/p/NX6B7/anime-and-ghibli-style-background-illustration-course] A professional BG painter (Kenn Yap / Chroma Moma, Learn Squared) shows a hybrid: traditional watercolour/gouache painting + digital painting in Photoshop, with 3D modelling in Blender as an option for different skill sets. [PROVEN — https://www.facebook.com/reel/28879265058361178/]
- **Honest limit:** Krita is not the industry's default BG app (Photoshop/Clip Studio are the named defaults in the courses above) — but the gap is brushes/workflow, not capability: the techniques transfer, and Krita's brush + layer + perspective-assistant set covers them. The real limit is painter skill + a shared BG brush/palette library, which does not exist yet for this show. [INFERRED — the transferability is proven by the course statements; the "no shared library yet" is a crew fact.]
- **Verdict: USE — the BG painting desk.** One BG per setting, painted from the layout, reused across cuts (STUDIO-STRUCTURE.md §4.2).

## 5.2 USE — Blender Grease Pencil / 3D set as BG underlay + perspective

- **What it covers:** a 3D set built to the layout gives exact perspective for the painter (camera-matched, cel-shaded where visible — the 3DBG department role, STUDIO-STRUCTURE.md §3.1); Grease Pencil can draw the BG layout/linework directly in 3D space.
- **Honest limit:** a 3D render is not a painted BG — it is an underlay / perspective guide. Shipping a raw 3D render as the BG breaks the "BG more detailed than the characters" rule unless it is painted over. [INFERRED — from the proven BG-painting model.]
- **Verdict: USE as underlay + perspective reference.** Paint over it in Krita.

## 5.3 Photo-to-paint workflows — technique, not a tool

- **What it is:** photograph a location (or pull a photo plate), then paint over / grade it into a BG — a standard BG-painter shortcut for real-world settings.
- **Free tools for it:** Krita (paint-over layers, filters, perspective transform) + GIMP 3.0.8 (GPL-3.0, Linux — see §9.3) + Blender (camera-match a photo plate to a 3D set).
- **Honest limit:** no free tool was verified in this session that does "photo → anime BG" automatically to production quality. Any such one-click claim should be treated as unproven. The work is paint-over by hand; the photo is reference, not the BG. [INFERRED — no source consulted establishes an automatic photo-to-anime-BG tool; the paint-over workflow is the proven BG-painter method above.]
- **Verdict: USE the technique (Krita paint-over), do not chase an auto tool.**

---

# 6. SOUND / VOICE — pre-scoring workflow

Studio model: Orange pre-scored *Beastars* — dialogue recorded BEFORE animation, cast acting out scenes for gesture reference (STUDIO-STRUCTURE.md §1.3, step 2). Standard anime is after-recording; the Dream Girl order copies Orange's pre-score on acting-driven cuts. Sound is usually an external company (音響制作): sound design, music, voice acting, sound director. [PROVEN — STUDIO-STRUCTURE.md §3.1]

## 6.1 USE — Audacity 4.0 (record / clean / edit voice)

- **Version:** 4.0.0, released 3 September 2026 — "biggest change since the project went public", rebuilt Qt interface; 4.0.1 (30 Sept 2026) / 4.0.2 also reported. [PROVEN — https://www.softaid.net/blog/best-free-open-source-daw-audio-editors-2026/ ; https://freeinsteadof.com/blog/free-audio-editor ; https://www.opensourcefeed.org/software/best-open-source-audio-editors/]
- **Licence:** GPLv3 (docs CC-BY 3.0; many files GPL-2.0-or-later). [PROVEN — https://www.softaid.net/blog/best-free-open-source-daw-audio-editors-2026/]
- **Linux:** yes — Windows, macOS, Linux; official x86_64/ARM64 AppImage or distro package. [PROVEN — https://www.musicianwave.com/best-daws-for-linux-free-paid/]
- **Account / card:** none — free, "will always remain free", no paid version. [PROVEN — https://freeinsteadof.com/blog/free-audio-editor]
- **What it covers:** multitrack recording/editing, noise reduction, large effects library, VST/VST3/LV2/LADSPA on supported builds (ARM64 AppImage has no plugin support). [PROVEN — https://www.musicianwave.com/best-daws-for-linux-free-paid/]
- **Honest limit:** an editor, not a DAW — Audacity's own FAQ says it lacks MIDI editing and virtual instruments; it is "blurring the line" but is not a full DAW. [PROVEN — https://toolradar.com/blog/best-free-daw] Destructive edits unless planned for. [PROVEN — https://freeinsteadof.com/blog/free-audio-editor]
- **Verdict: USE — the voice-record/clean desk.** Every pre-score line is recorded and cleaned here first.

## 6.2 USE — Ardour 9 (mix / master / score-to-picture)

- **Version:** 9.0, released 5 February 2026; 9.8 current in the 9.x line. [PROVEN — https://www.softaid.net/blog/best-free-open-source-daw-audio-editors-2026/ ; https://www.opensourcefeed.org/software/best-open-source-audio-editors/]
- **Licence:** GPL-2.0-or-later, open source. [PROVEN — https://www.softaid.net/blog/best-free-open-source-daw-audio-editors-2026/]
- **Linux:** yes — Linux, macOS, Windows, FreeBSD. [PROVEN — same]
- **Account / card:** nuanced — **source is free to build; pre-built binaries from ardour.org are paid** (pay-what-you-want, from US$1; subscriptions US$10/month, US$4 low-cost, US$1 developing-world; US$45+ one-time covers that version + the next major). **On Linux, most distributions package Ardour directly, so you can install it without paying anything** (distro package may be older than the latest release). A free/demo build also exists. [PROVEN — https://www.softaid.net/blog/best-free-open-source-daw-audio-editors-2026/ ; https://toolradar.com/blog/best-free-daw] No card is needed if the distro/Flatpak route is used. [INFERRED — the paid path is the ardour.org binary; the distro/Flathub path is free.]
- **What it covers:** professional multitrack DAW — unlimited tracks, MIDI sequencing (dedicated pianoroll in 9.0), LV2/VST2/VST3/LADSPA plugins, automation, clip launching, latency compensation, video scoring / transport control to interact with other programs. [PROVEN — https://www.tecmint.com/free-music-creation-or-audio-editing-softwares-for-linux/ ; https://www.musicianwave.com/best-daws-for-linux-free-paid/]
- **Honest limit:** steeper learning curve than Audacity; the free Flathub build "can't see plugins installed system-wide" (use it if plugins are also on Flathub). [PROVEN — https://www.tecmint.com/free-music-creation-or-audio-editing-softwares-for-linux/]
- **Verdict: USE — the mix/master desk.** Voice + SFX + score meet here; video-scoring support is the pre-score workflow's friend.

## 6.3 VERIFIED — Rhubarb Lip Sync 1.14.0 (still the free standard — LATE-STAGE ONLY)

**Owner order (2026-11-14 ~14:27 CT): Rhubarb Lip Sync is the LATE-stage lip-sync system for Dream Girl — visuals first, voices last. Mouth-swap comes AFTER the episode is seen, not as an early-stage tool.** That means: dialogue may still be pre-recorded early as an acting/timing reference (the Orange/Beastars pre-score method in §6.4 step 5), but the Rhubarb mouth-cue pass and the mouth-swap onto the drawings happen late, once the visuals exist and have been judged. Do not run Rhubarb early and let its output drive the drawings.

- **Version:** 1.14.0, April 2025 — latest release. [PROVEN — https://drawnfilms.com/blog/lip-sync-animation/]
- **Licence:** MIT (code); PocketSphinx/sphinxbase CMU 2-clause BSD; acoustic model Alpha Cephei 2-clause BSD; the lip-sync data it makes belongs to the user. [PROVEN — https://github.com/xander-rudolph/game-asset-engine/blob/HEAD/docs/reference/lip-sync.md ; https://drawnfilms.com/blog/lip-sync-animation/]
- **Linux:** yes — command-line binary for Windows, macOS, Linux. [PROVEN — https://awesome.ecosyste.ms/projects/github.com%2Fdanielswolf%2Frhubarb-lip-sync]
- **Account / card:** none. [INFERRED — MIT binary from GitHub Releases; no account gate stated.]
- **What it covers:** listens to a WAV or Ogg Vorbis recording and writes which mouth shape goes where — shapes A–H + X (rest), 6 core + 3 optional; output TSV, XML, JSON, DAT; integrations with After Effects, Moho, OpenToonz, Spine, Vegas Pro, Visionaire Studio; Blender users rely on community add-ons. [PROVEN — https://drawnfilms.com/blog/lip-sync-animation/ ; https://github.com/xander-rudolph/game-asset-engine/blob/HEAD/docs/reference/lip-sync.md ; https://superclonica.com/en/guides/lip-sync-animation-voice]
- **Honest limit:** default recogniser is English only; the phonetic recogniser works in any language, less precisely. [PROVEN — https://drawnfilms.com/blog/lip-sync-animation/] Command-line only — you still draw and rig the mouths; it gives timing, not drawings. [PROVEN — same] Last release April 2025 — maintained but slow; last push to the repo June 2026. [PROVEN — https://awesome.ecosyste.ms/projects/github.com%2Fdanielswolf%2Frhubarb-lip-sync]
- **Verdict: VERIFIED — still the free standard, LATE-STAGE ONLY (see headnote above).** Already pulled in by the crew; no replacement is needed. Pair with Papagayo-NG (GPL-2.0-or-later, GUI lip-sync editor that runs Rhubarb or allosaurus and exports Moho/Alelo/images/JSON) if a GUI is wanted. [PROVEN — https://github.com/xander-rudolph/game-asset-engine/blob/HEAD/docs/reference/lip-sync.md]

## 6.4 Voice-recording pipeline (pre-score, fitted to the free stack)

1. Script + line list per cut (from the e-konte / timesheet dialogue column). [INFERRED workflow]
2. Record in Audacity (4.0) — one WAV per line, 48 kHz / 24-bit, room-tone tail kept. [INFERRED — standard practice; sample rate/bit depth are a production choice, not a sourced fact.]
3. Clean in Audacity (noise reduction, trim, normalise); mix/score in Ardour 9 against the sensatsu (line composite) or the layout animatic. [INFERRED workflow]
4. **LATE, after the episode is seen:** run Rhubarb 1.14.0 on each final line WAV → JSON/TSV mouth cues → drive the mouth library (Blender GP mouth swaps / OpenToonz mouth level). [PROVEN tool + INFERRED wiring — the Rhubarb→Blender wiring is via community add-ons, not a built-in bridge.] This step is late-stage by owner order (§6.3 headnote) — it does not happen before the visuals exist.
5. The pre-score audio is the timing reference the animators draw to — dialogue first, animation second (Orange/Beastars method). [PROVEN method — STUDIO-STRUCTURE.md §1.3]

---

# 7. EDIT — the CT movie / master

Studio model (STUDIO-STRUCTURE.md §3.1): Editing (編集) compiles visuals/audio/master files; creates the CT movies with the director; V-edit creates the master video file, audio sync, credits, OP/ED insertion.

## 7.1 USE (daily driver) — Kdenlive 26.08.3

- **Version:** 26.08.3, released 6–7 November 2026 (maintenance release of the 26.08 series; 26.08.2 was 13 Oct 2026). [PROVEN — https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/ ; https://DlSoftware247.Com/download_kdenlive/]
- **Licence:** GPL-3.0 (GPL-3.0-only / GPL-3.0-or-later per file), Free Software — "no license fees to pay, no registrations or subscriptions, and no premium features that require payment to be unlocked." [PROVEN — https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/ ; https://en.wikipedia.org/wiki/Kdenlive]
- **Linux:** yes — 64-bit Linux AppImage or Flatpak (`org.kde.kdenlive`); also Windows 10 (1809+), macOS 13+ (Intel + Apple silicon). Linux is the best-supported platform. [PROVEN — https://www.ithub.directory/video-editing/kdenlive ; https://www.planetsofts.com/app/kdenlive]
- **Account / card:** none. [PROVEN — "no registrations" in the licence statement above; https://www.planetsofts.com/app/kdenlive]
- **What it covers:** multi-track NLE on the MLT Framework + FFmpeg — effects, proxies, colour scopes, titles, subtitles with automatic transcription (Whisper/VOSK speech-to-text), Glaxnimate link for motion graphics. [PROVEN — https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/ ; https://www.femaleswitch.com/directories/tpost/open-source-adobe-express-alternatives]
- **Codec position (why it is the driver):** H.264 and AAC on Linux — yes, through MLT and FFmpeg. [PROVEN — https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/] No Resolve-style codec trap.
- **Honest limit:** stability is the known weak point — "stability is Kdenlive's known weak point" in reviews; 8 active core members, 2 of them developers (State of Kdenlive 2026). [PROVEN — https://freewares.org/software/kdenlive ; https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/] No Fusion-grade node compositing — that is not its job.
- **Verdict: USE — the edit driver.** CT movie + master assembly lives here.

## 7.2 USE WITH LIMIT — DaVinci Resolve Free 21.2 (grade/finish only)

- See §1.7 for version, licence, Linux, and the codec trap. Same verdict here: use for the colour/Fusion finish pass on transcoded DNxHR+PCM media, never as the daily edit driver on Linux.

## 7.3 USE WITH LIMIT — Blender VSE 5.2 (cut assembly inside the hub)

- **What it covers:** VSE with the 5.2 Compositor Effect strip (node trees directly on the timeline), GPU-accelerated modifiers, text-strip presets (Subtitle / Main Title / Corner Title). [PROVEN — §1.3]
- **Honest limit:** a sequencer inside a 3D app, not a dedicated NLE — no Kdenlive-grade titling/subtitle workflow, no Whisper transcription, and a heavy 3D scene in the same file competes for resources. [INFERRED]
- **Verdict: USE WITH LIMIT** — assemble a cut's composite + sound in the hub for review (sensatsu → composite), then conform the master in Kdenlive.

## 7.4 DO NOT USE — Olive Video Editor (alpha, paused)

- **Version:** 0.2.0-nightly (rebuild of master from 2024-12-04); 0.1.0 alpha also published. [PROVEN — https://www.fosslinux.com/44420/how-to-install-olive-video-editor-on-linux.htm]
- **Licence:** GPL-3.0, free, no paid tier/watermark. [PROVEN — same]
- **Linux:** yes — Flatpak (0.1.2, Nov 2019 alpha), AppImage (0.2.0 nightly), Fedora dnf, AUR. Official site is now an "Olive will return" placeholder; Snap returns 404; PPA does not exist. [PROVEN — same]
- **Honest limit:** the project README calls Olive alpha software and "highly unstable"; last code change 2023-09-24 / last commit Dec 2024; the project is paused, not dead, with community packagers keeping builds available; crashes are normal; no stable 1.0. [PROVEN — https://www.fosslinux.com/44420/how-to-install-olive-video-editor-on-linux.htm ; https://www.opensourcehunter.com/open-source-video-editors/]
- **Verdict: DO NOT USE for production.** Watch it; do not cut the master on it.

---

# 8. 3D-TO-2D — the Orange look (Line Art, toon shaders, secondary motion)

## 8.1 USE — Blender Line Art + Shader to RGB toon (EEVEE) — built in

- **The recipe (proven as a working method):** EEVEE + Shader to RGB toon + Grease Pencil Line Art renders an anime street at 1920×1080 in ~0.8 s/frame on an RTX 3080, headless, "with crisp cel shadows, lines, bloom, DOF and separate line/mist passes for the 2D compositor". [PROVEN — https://github.com/egsecda/vocaloid-style-mv-pipeline/blob/HEAD/examples/zanko/BLENDER_RECIPE.md]
- **Toon shading:** in EEVEE, Diffuse BSDF (or Principled with zero specular) → Shader to RGB node → ColorRamp set to constant interpolation = sharp lit/shadow bands (2–3 tones, classic cel). In Cycles, the Toon BSDF gives stepped shading; Shader to RGB does NOT exist in Cycles. [PROVEN — https://yelzkizi.org/90s-anime-style-in-blender-retro-guide/ ; https://cgiacademyhub.com/blog/toon-shading-freestyle-blender]
- **Lines:** Grease Pencil Line Art modifier (contour + crease + intersection from the camera; needs a scene camera) — real-time stroke outlines; or Freestyle (render-time lines, edge-type line sets, line-style thickness/colour/geometry modifiers). [PROVEN — https://yelzkizi.org/90s-anime-style-in-blender-retro-guide/ ; https://cgiacademyhub.com/blog/toon-shading-freestyle-blender ; https://www.skillsdirectory.com/skills/el4cteo-blender-stylized-npr]
- **Critical limit:** Shader to RGB is **EEVEE-only** — in Cycles it returns a constant regardless of light. A Cycles cel pipeline with shadows needs a compositor posterize of the DiffDir pass (not built in the cited recipe). [PROVEN — https://github.com/egsecda/vocaloid-style-mv-pipeline/blob/HEAD/examples/zanko/BLENDER_RECIPE.md]
- **Colour management:** set Render → Color Management from Filmic to Standard for the flat anime palette. [PROVEN — https://yelzkizi.org/90s-anime-style-in-blender-retro-guide/]
- **Verdict: USE — this is the Orange-look stack, and it needs no add-on.** EEVEE is the render engine for the toon look; Cycles is for complex lighting only, with the toon compromise above.

## 8.2 Where the already-pulled-in secondary-motion add-ons sit (no re-list)

- Per the task brief, Wiggle Bones / secondary-motion add-ons are **already pulled in** — this file does not re-list the pull-in catalog.
- Where they sit in the pipeline: **CGI部 (CG department), in the hand-keyed animation pass after mocap/underlay** (STUDIO-STRUCTURE.md §1.3 step 5 / §3.1 CGI) — secondary motion (hair, cloth, jiggle) is layered on the hand-keyed body motion, on twos, before the 2D face-correction pass. They do not belong in satsuei and they do not replace hand-keyed timing. [INFERRED placement — the stage is proven; the add-ons' placement inside it follows the Orange hand-keyed-then-correct order.]
- **Honest limit for the whole 3D-to-2D approach:** the Orange look is not "render smooth CG and ship it" — Orange drops frames on purpose (12 fps for dramatic moments, on twos/threes), corrects faces per shot/camera by hand, and overlays hand-drawn sweat/blush/tears as 2D. [PROVEN — STUDIO-STRUCTURE.md §1.5, §1.3] A Line Art + toon render at flat 24 fps with no frame-dropping and no 2D correction is not the Orange look, whatever the shader. [INFERRED]

# 9. PLACEMENT / SCALING — measured, never hand-placed ★ TOP PRIORITY

**Owner addition (2026-11-14 ~14:27 CT) — top-priority row in the gap audit, not a footnote.** The owner says placement and scaling get done wrong by hand 5–6 times and he ends up telling us by pixel where to move and scale things. This section applies to **every composite, every plate, every poster, every cut**. Rule for the whole crew from here on: **no element is placed or scaled by dragging by eye. Every placement is a number, every number is written down, every number is checkable.**

## 9.0 The real industry-standard method, in one paragraph

In traditional layout, placement was never eyeballed: the layout artist worked on a measured **field** (12-field / 15-field / 16-field paper), checked sizes against a **field-size graticule** (a grid printed on plastic), drew a **field guide** per scene stating exactly how much of the artwork the camera sees, marked the **field size + centre** on it, and kept everything inside the **TV cut-off / safe area** — and the camera department shot from those numbers, using a field chart + pantograph to set the camera's position relative to the artwork. [PROVEN — https://www.awn.com/animationworld/animation-layout-graticule-field-guide-and-labeling ; https://dn720308.ca.archive.org/0/items/filmation-collection/Filmation%20Layout%20Manual_text.pdf] The digital translation of that method is: **(1)** a field guide / safe-area frame is defined first and never moves; **(2)** every element's position/scale/rotation is typed as numbers (or snapped to a measured point), never dragged; **(3)** a plate pasted onto a surface is matched by its four corners (homography), not by stretching by eye; **(4)** the result passes a "sits on" check (contact point, contact shadow, perspective agreement, bounds) before anyone calls it done. Steps (1)–(4) below name the free tool for each.

## 9.1 Field guides — the 12-field / 16-field system (the frame everything is measured against)

- **What it is:** animation paper comes in standard field sizes — 12-field and 15/16-field are the common set-ups; TV work is mostly 12-field (cost), features tend to 15/16-field and up to 24-field for multiplane/bi-pack shots; 15-field is the same size as A3 paper, which is why it is common now. The "field size" is the final size of the artwork the camera sees for that scene, within the initial field. A pan is still referred to by its initial paper size (a scene can be 4 fields long on a 12-field set-up). [PROVEN — https://www.scribd.com/document/469679011/Animation-The-Art-of-Layout-and-Storyboarding-pdf]
- **The graticule:** a grid printed on plastic used to check field sizes and determine the exact location of the camera centre over the artwork. Two graticules: 12-field and 16-field. Bold lines 1 inch apart, thin lines 1/4 inch apart on both; compass notation N/S/E/W tells the camera department which direction the camera travels. [PROVEN — same source] The graticule grid system can be bought at 12 FLD, 16 FLD and 32 FLD maximum sizes. [PROVEN — https://www.awn.com/animationworld/animation-layout-graticule-field-guide-and-labeling]
- **The field guide itself:** created for each scene with the graticule, it explains how much of the artwork environment the camera will see. It has two portions: the outer line shows the field size, the inner line shows the television cut-off. It also carries where the field-guide centre is, which levels to use, hook-up notes, and character pose positions. It is numbered in its own colour: FIELD SIZE followed by FLD, then the position — e.g. "10 FLD ¢" means a ten-field guide centred at 0,0 on the graticule. Multiple field guides in one scene are coloured in order BLACK, RED, BLUE, then repeat. [PROVEN — https://www.awn.com/animationworld/animation-layout-graticule-field-guide-and-labeling]
- **TV cut-off / safe area (the safety zone):** the portion of the field guide that is the safety zone. Safety margin by field size: 7 field and under — 1 field wide; 8 field — 1-1/4 fields; 9 and 10 fields — 1-1/2 fields; 11 field — 1-3/4 fields; 12 field — 2 fields wide. [PROVEN — same source] In anime teaching terms: three nested rectangles — FRAME (what the camera captures), TITLE SAFE (where important action/text goes so it is not cut off or distorted), OVERSCAN (extra artwork beyond the frame, drawn so a shot that moves a few pixels does not open a gap). Keep key elements inside Title Safe; draw slightly more than the Frame. [PROVEN — https://www.instagram.com/reel/DUWynFRkZ-w/]
- **Camera moves in field language:** a cut (truck-in) is named as a move from one field to another with a direction — e.g. "12 field to a 7 field, 2 north and 3 east"; the camera's position relative to the artwork is set from the field chart (a pantograph + field chart on the animation camera). Maximum tilt per field is charted (e.g. 8-3/4 field is the most you can call for with a 90° vertical tilt). [PROVEN — https://dn720308.ca.archive.org/0/items/filmation-collection/Filmation%20Layout%20Manual_text.pdf]
- **FREE TOOL that does it — OpenToonz / Tahoma2D (field guide built in):** OpenToonz has a native field-guide system. Scene Settings carry a field-guide size (number of fields wide) and aspect ratio; positions/distances/sizes can be expressed in inches, mm, cm, **fields** or pixels — one horizontal field = 1/2 inch, vertical field depends on the aspect ratio. The Viewer can show the Camera Box, the Field Guide, the Safe Area and Guides; the Flipbook can show the Safe Area. Cleanup (autocenter) uses the Field Guide to set the centre of scanned drawings and match pegbar holes (Acme/Oxbry), and the cleanup camera crops/resizes drawings to the field size (e.g. 1920×1080 at 16 field). [PROVEN — https://opentoonz.readthedocs.io/en/latest/setting_up_a_scene.html ; https://opentoonz.readthedocs.io/en/latest/rendering_the_animation.html ; https://opentoonz.readthedocs.io/en/latest/cleaning-up_scanned_drawings.html] Version/licence/Linux: OpenToonz 1.8.0, BSD-3-Clause, Linux via community Flatpak; Tahoma2D 1.6.3, BSD-3-Clause, Linux Flatpak (see §2.2–2.3).
- **FREE TOOL that does it — Blender (safe areas + passepartout, same job in camera language):** Blender cameras have Safe Areas — red line = Action Safe, green line = Title Safe, cyan/blue = centre-cut action/title safe — set from Camera and Sequencer views, customisable by outer margin as a percentage of the area between centre and render size, shared between VSE and camera view; defaults follow the EBU standard. Passepartout darkens the area outside the camera's field of view (opacity adjustable). [PROVEN — https://docs.blender.org/manual/ko/4.1/render/cameras.html] Version/licence/Linux: Blender 5.2 LTS, GPL, Linux, no account/card (see §1.3). Blender does NOT have a native 12/16-field graticule — the field numbers must be carried as a layout overlay / camera notes, not as a built-in field unit. [INFERRED — no field-guide unit appears in the Blender camera manual consulted.]
- **Honest limit:** the paper field system is in inches/fields; the crew works in pixels (1920×1080). The conversion (field → pixels at a given camera size/DPI) must be written down once per show in the layout bible, or the numbers will drift between tools. No free tool verified here auto-converts "7 field, 2 north" into Blender camera coordinates. [INFERRED — the conversion is arithmetic from the proven field definitions; the absence of an auto-converter is unmeasured, not proven absent.]
- **Verdict: USE — field guide + safe areas on every cut, defined at layout, before any element is placed.** The layout carries: field size (FLD), centre (0,0 or N/E offset), TV cut-off, and the camera move in field language. That sheet is the placement contract the composite is checked against.

## 9.2 Measured transforms — numeric entry, never drag-by-eye (Blender)

- **The rule:** a transform is typed as an exact numeric value — move exactly 2 units on X, rotate exactly 90° — for situations where by-eye placement genuinely is not precise enough. [PROVEN — https://osztromok.com/creative-and-design-tools/3d-design/blender/blender-fundamentals/pdfs/Blender_Fundamentals_Course.pdf]
- **FREE TOOL — Blender 5.2 LTS Transform panel (N key):** press N to open the Transform panel; enter precise numerical values for Location, Rotation and Scale of the selected object; editing Location moves the object to the specified coordinates — "the most precise control over object placement". [PROVEN — https://foodblogalliance.com/how-to-move-objects-in-blender/] During a transform, typing a number after G/R/S constrains it (e.g. G, X, 1.5 = move 1.5 units on X; S, 0.5 = half size; R, Z, 45 = 45° on Z). [PROVEN — https://kitchendemy.com/how-to-measure-in-blender/] The Item tab also shows Dimensions; applying scale (Ctrl+A → Scale) resets object scale to 1 so later measurements stay accurate. [PROVEN — same source]
- **Precision mode + increment snap:** holding Ctrl during a transform toggles Transform Snapping (increment snap = discrete amounts); holding Shift transforms at 1/10th speed for fine control; holding Ctrl+Shift together gives move in 0.1-unit increments, rotation in 1° increments (5° with Ctrl alone), scale in 0.01 increments; the magnitude is shown in the 3D Viewport header. [PROVEN — https://docs.blender.org/manual/pt/3.3/scene_layout/object/editing/transform/control/precision.html]
- **Snapping targets:** snap (Shift+Tab / magnet icon) to Increment (grid), Vertex, Edge, Face, Volume, with target Closest / Center / Median; snapping to vertices is how distances are measured exactly. [PROVEN — https://foodblogalliance.com/how-to-move-objects-in-blender/ ; https://kitchendemy.com/how-to-measure-in-blender/]
- **Measurement:** Blender's Measure tool / MeasureIt add-on gives on-screen lengths, areas and angles between points instead of guessing distances — enable the add-on, pick an edge for length, a face for area, two vertices for distance, three for angle. [PROVEN as a demonstrated workflow — https://www.instagram.com/reel/DfSh665upvG/ — secondary (social video) source; treat the add-on's bundled status as [UNMEASURED] here, not proven.]
- **Where it applies in satsuei:** the same numeric discipline carries into the Compositor/VSE — Transform nodes and VSE strip transforms take typed X/Y/scale/rotation values; a layer's placement is a row of numbers in the .blend, not a drag position. [INFERRED — the Compositor Transform node and VSE transform properties accept numeric input by the same Blender convention; the exact per-cut template has not been built yet.]
- **Honest limit:** numeric entry is only as good as the numbers written down — Blender will happily accept a wrong-but-precise number. The field guide (§9.1) is what supplies the right numbers; the Transform panel is what enforces them. Also, Object Mode scale does not change the mesh — it stores a scale value on top of unchanged geometry — so unapplied scales compound across edits if nobody applies them. [PROVEN — https://osztromok.com/creative-and-design-tools/3d-design/blender/blender-fundamentals/pdfs/Blender_Fundamentals_Course.pdf]
- **Verdict: USE — the crew's placement law is the Transform panel.** No element moves by drag in a production file. The placement numbers live in the cut's layout sheet and are typed in, then read back.

## 9.3 Alignment and snapping — Krita / GIMP / OpenToonz

- **FREE TOOL — Krita 5.3.4 (guides, grids, assistants, snap):** snapping aligns a selection or shape automatically to grids, guides, document centre and document edges (Shift+S snap pop-up). Grids snap the cursor to the configured grid (saved per document); guides are dragged out from the ruler and snap targets (saved per document, useful for comic panels/print layout); snapping works for the Transform tool among others; default sensitivity is 10 screen pixels. [PROVEN — https://docs.krita.org/de/_sources/user_manual/snapping.rst.txt] Painting Assistants (Perspective, Vanishing Point, Ruler, Parallel Ruler, Ellipse, Spline) let brush strokes snap to the guide — "Snap to Assistants" in the freehand brush tool options; the Perspective assistant is built by clicking four points as the four corners of a grid, and the grid can be manipulated by pulling any corner. [PROVEN — https://docs.krita.org/en/_sources/user_manual/painting_with_assistants.rst.txt] Version/licence/Linux: Krita 5.3.4.1, GPL-3.0, Linux AppImage/Flatpak, no account (see §2.4).
  - **Honest limit:** Krita's grids are orthogonal/diagonal only, and snapping has no sensitivity setting yet. [PROVEN — https://itsnibht.weebly.com/blog/krita-guides ; https://docs.krita.org/de/_sources/user_manual/snapping.rst.txt] Krita aligns layers/strokes to guides — it does not do four-corner perspective matching of a plate (§9.4); that is OpenCV/PIL work.
- **FREE TOOL — GIMP 3.0.8 (Align + Perspective + numeric transform):** GIMP 3.0.8, released January 2026 (3.0 released March 2025), free open source under GPL-3.0, runs on Linux (Flatpak/Snap), macOS, Windows. [PROVEN — https://copyprogramming.com/howto/is-there-any-way-to-fit-layer-to-canvas-size-in-gimp ; https://www.fosshub.com/GIMP.html] Tools: Move (M), Align (Q) — aligns image layers to canvas/other layers, Relative To: Image, centre/middle in two clicks; GIMP 3.0 overhauls the Alignment Tool with multi-layer selection, content-based extents (aligns to pixels, not layer bounds) and picked reference objects; Scale (Shift+T / Unified Transform) with numeric values; Perspective tool for corner adjustments; smart guides + canvas snapping. [PROVEN — https://copyprogramming.com/howto/is-there-any-way-to-fit-layer-to-canvas-size-in-gimp] Fit-to-canvas factor is computed, not guessed: min(canvas W / layer W, canvas H / layer H), then centre via the Alignment Tool. [PROVEN — same source]
  - **Honest limit:** GIMP is a still-image editor, not a compositor — it places one plate at a time, with no timeline, no timesheet, and no per-frame placement. Its Perspective tool is a manual four-handle drag, not a computed homography from measured corner coordinates (contrast §9.4). [INFERRED — from the proven tool descriptions, which describe handle-dragging, not coordinate entry.]
- **FREE TOOL — OpenToonz / Tahoma2D (stage schematic, numeric camera/column keys):** elements are animated with interpolated keys on camera, columns, pegbars and table; object and FX transformations are mapped in the Function Editor, where key values and interpolations are controlled by function curves or **numerical columns**. [PROVEN — https://opentoonz.readthedocs.io/en/latest/production_workflow.html] That is the Toonz-native version of numeric placement: a column's position over time is a column of numbers, not a drag.
  - **Honest limit:** the Function Editor is numeric but dense; there is no "type the four corners and paste the plate" operation in Toonz. [INFERRED]
- **Verdict: USE — Krita for painted placement (guides + assistants), GIMP for still-plate alignment (Align + computed fit factor), OpenToonz for animated column placement (Function Editor numbers).** None of them replaces §9.4 for perspective pasting.

## 9.4 Homography / corner matching — paste an image onto a measured surface by its four corners

- **What it is:** a planar homography is a 3×3 matrix (8 degrees of freedom) that maps points in one image to the corresponding points in another image. To calculate one you need at least 4 point correspondences; with more than 4, OpenCV robustly estimates the best fit. The homography is then used to warp the source image onto the destination (perspective correction, image alignment, panoramas). [PROVEN — https://staging.learnopencv.com/wp-json/wp/v2/posts/1575 ; https://docs.opencv.org/4.5.4/d9/dab/tutorial_homography.html]
- **FREE TOOL — OpenCV (findHomography + warpPerspective), the standard:** `cv2.findHomography(pts_src, pts_dst)` computes the matrix from the four (or more) corner pairs; `cv2.warpPerspective(im_src, h, size)` warps the source onto the destination. Worked Python example: four corners of a book `[[141,131],[480,159],[493,630],[64,601]]` → `h, status = cv2.findHomography(pts_src, pts_dst)` → `im_out = cv2.warpPerspective(im_src, h, (w, h))`. [PROVEN — https://staging.learnopencv.com/wp-json/wp/v2/posts/1575] The official tutorial shows the same pair for perspective correction (chessboard corners → desired view, then `cv::warpPerspective`), and notes the homography can be estimated by DLT and that `cv::solvePnP` should be used instead when estimating camera pose rather than a planar warp. [PROVEN — https://docs.opencv.org/4.5.4/d9/dab/tutorial_homography.html] Corner order matters: `getPerspectiveTransform` pairs source to destination points **by index** — feed the points in a rotated/reflected order and you get a valid homography to an upside-down or mirrored page; order corners canonically (sum x+y smallest = top-left, largest = bottom-right; difference y−x smallest = top-right, largest = bottom-left). [PROVEN — https://visionbook.icsgen-ai.org/part-1-image-processing/module-05-geometric-transformations/section-5.6.html]
  - **Version:** OpenCV 4.12.0 (July 2025) is the current stable line; opencv-python 4.12.0.88 on PyPI; 4.13.0 reported December 2025 in one 2026 guide — treat 4.12.0.88 as the pinned version and 4.13.0 as [UNMEASURED] here (single secondary source). Install: `pip install opencv-python` in a venv (Python 3.9+, NumPy 2.x). [PROVEN — https://copyprogramming.com/howto/pip-to-upgrade-cv2 ; https://raspberrytips.com/install-opencv-on-raspberry-pi/]
  - **Licence — FLAG A DISAGREEMENT:** one 2026 guide states OpenCV is under the Apache 2.0 licence; another states it is "released under a BSD license, free for both academic and commercial use". [PROVEN disagreement — https://copyprogramming.com/howto/how-can-i-use-pyopencv-to-function vs https://techvidvan.com/tutorials/open-cv-features/?noamp=mobile] Do not ship on either claim alone — read the LICENSE file in the installed package before commercial use.
  - **Linux:** yes — pip wheels / apt `python3-opencv`; Windows, macOS, Linux, Android, iOS. [PROVEN — https://raspberrytips.com/install-opencv-on-raspberry-pi/ ; https://copyprogramming.com/howto/how-can-i-use-pyopencv-to-function]
  - **Account / card:** none — pip install, no account. [INFERRED — PyPI install; no account gate stated.]
  - **Honest limit:** homography only works for **planar** surfaces — "the images had to contain a plane, and only the planar part was aligned properly". [PROVEN — https://staging.learnopencv.com/wp-json/wp/v2/posts/1575] It will not correctly paste a plate onto a curved surface, a face, or a non-planar object; it needs four accurate corner correspondences — garbage corners give a valid-looking but wrong warp; and it is a script/library, not a GUI — somebody must type the four corner coordinates (measured from the layout/BG, §9.1) and run it. It also does not do the "sits on" check (§9.5) — it does the warp, not the judgement.
  - **Verdict: USE — the corner-matching tool.** Every "paste this plate onto that wall/floor/screen/poster" job is four measured corners + `findHomography` + `warpPerspective`, with the corner coordinates written in the cut's layout sheet. Never Free-Transform-by-eye.
- **FREE TOOL (lighter) — Pillow / PIL PerspectiveTransform:** `PIL.ImageTransform.PerspectiveTransform` takes an 8-tuple (a, b, c, d, e, f, g, h); for each output pixel (x, y) the value is taken from ((ax+by+c)/(gx+hy+1), (dx+ey+f)/(gx+hy+1)) in the input; it can scale, translate, rotate and shear. [PROVEN — https://pillow.readthedocs.io/en/stable/reference/ImageTransform.html] Pillow supports geometric transformations including affine and perspective, for correcting distortion. [PROVEN — https://www.tutorialspoint.com/python_pillow/python_pillow_quick_guide.htm]
  - **Version / licence / Linux:** Pillow 12.2.0 stable, 1 April 2026 (docs at 13.0.0); licence MIT-CMU; Windows, macOS, Linux; `pip install Pillow`. [PROVEN — https://en.wikipedia.org/wiki/Python_Imaging_Library ; https://pillow.readthedocs.io/en/stable/_modules/PIL/ImageTransform.html]
  - **Account / card:** none. [INFERRED — PyPI install.]
  - **Honest limit:** Pillow takes the 8 coefficients directly — it does **not** compute them from four corner pairs. Somebody must solve the 8-tuple from the corners (OpenCV does that step) or hand-derive it. Use Pillow for the warp when the coefficients are already known / for quick stills; use OpenCV when the corners are the input. Pillow's transform is also nearest-pixel (rounded to nearest pixel per the docs) with no built-in subpixel/anti-aliased warp quality control in the PerspectiveTransform path. [INFERRED — from the proven 8-tuple interface; the rounding is proven in the docs quoted above.]
  - **Verdict: USE (lightweight companion to OpenCV).** OpenCV computes the matrix from corners; Pillow applies a known matrix fast.
- **What the GUI tools cannot do here:** Krita has no four-corner homography paste; GIMP's Perspective tool is a manual handle drag, not a computed matrix from measured coordinates; Blender's Compositor has Corner Pin / Transform nodes (corner-pin by handles) but no "type four measured coordinates, solve the homography" operation verified in this session. [INFERRED — no such operation appears in the sources consulted for those tools; the Blender corner-pin claim is [UNMEASURED] as a verified feature, so it is not asserted as fact.]

## 9.5 The "sits on" check — contact shadow, perspective match, bounds check (the gate before done)

No free tool verified here auto-passes a composite. The check is a human gate run against measured criteria — and it is the gate that stops the 5–6 hand-placement rounds. Run all five, in order, on the composite (not on the description of it):

1. **Bounds check (numbers, not eyes):** every element's bounding box is inside the frame; key elements inside Title Safe; artwork extends past the Frame into Overscan so a small move does not open a gap (§9.1). Check the numbers (Transform panel / strip values), not just the picture. [INFERRED gate from the proven safe-area/overscan rules.]
2. **Perspective match:** the pasted element's angle agrees with the background's camera angle — a straight-on product on a from-above background reads as "stuck on" even when nothing else is wrong; perspective comes first because light-matching and shadow both depend on the object being in its final position. [PROVEN — https://phlearn.com/tutorial/photoshop-2026-the-right-way-to-rotate-and-composite-objects/] For a planar paste, this is exactly what the homography (§9.4) guarantees **if** the four corners were measured from the BG's own perspective lines — and exactly what it breaks if the corners were guessed.
3. **Contact point:** find the exact point that should touch the surface — base of a mug, legs of a chair, wheels/bottom edge of a suitcase, feet of a person. If that point does not meet the surface, the object floats. [PROVEN — https://aeliavision.com/floating-objects-guide/]
4. **Contact shadow:** where an object touches a surface, real light is blocked and a dark, tight shadow forms — without it the object appears to hover millimetres above the ground, which is what people describe as "looking fake" without knowing why. The shadow must be darkest right at the contact point and soften as it moves away; a cast shadow is a separate, larger shape in the light's direction, built as its own layer. [PROVEN — https://phlearn.com/tutorial/photoshop-2026-the-right-way-to-rotate-and-composite-objects/ ; https://offshoreclipping.com/blog/add-realistic-shadows-in-photoshop/] Free way to make it: duplicate the cutout onto a shadow layer, offset slightly beneath, fill with a soft dark tone (not pure black), Gaussian Blur, opacity ~25–35%, optionally compress vertically to mimic surface perspective; build contact and cast shadows as two separate layers. [PROVEN — https://imagic-ai.com/blog/image-shadow-generator ; https://offshoreclipping.com/blog/add-realistic-shadows-in-photoshop/] In Blender, the same check is free and physical: the object actually sits on the 3D floor/ground plane, and EEVEE/Cycles casts the contact shadow from the scene light — no painted shadow needed. [INFERRED — the 3D route follows from the proven Blender render model; the painted-shadow recipe above is the 2D route.]
5. **Light-direction agreement:** all shadows in the cut fall from one implied light source; a bottle and a mug on the same surface under the same distant light must not suggest opposing shadow directions (nearby lights / perspective can make projected shadows diverge, so this is a judgement, not a parallel-lines rule). [PROVEN — https://www.localbanana.io/blog/ai-product-shadow-guide]
- **FREE TOOL for the check itself:** Blender (camera view + safe areas + passepartout, §9.1) and Krita/GIMP (guides + zoom to the contact point) are the viewing benches; OpenCV can measure the check (e.g. verify a corner landed within N pixels of its target) but no auto "sits on" scorer was verified here. [INFERRED — the measurement capability follows from OpenCV's proven geometry functions; an auto-scorer is [UNMEASURED].]
- **Honest limit:** the "sits on" check is a judgement gate, not a tool output. A homography can be mathematically exact and still look wrong if the corners were measured from the wrong surface, and a contact shadow can be technically present and still wrong if the light direction disagrees. The gate only works if the layout sheet (§9.1) states the surface, the light direction, and the four corners before the paste is made. [INFERRED]
- **Verdict: USE as a mandatory gate.** No composite, plate, poster or cut is called done until the five checks above are run and the placement numbers are written in the cut's layout sheet. The owner's pixel-level corrections are the symptom; the missing field guide + numbers + gate are the cause.

## 9.6 Placement/scaling — master mini-table

| Job | Free tool | Version / licence / Linux | What it cannot do |
|---|---|---|---|
| Field guide + safe area (the frame) | OpenToonz / Tahoma2D | 1.8.0 / 1.6.3; BSD-3-Clause; Linux (Flatpak) | No auto field→Blender-camera conversion |
| Safe areas in the hub | Blender 5.2 LTS cameras | 5.2 LTS; GPL; Linux | No native 12/16-field graticule unit |
| Numeric placement/scale | Blender Transform panel (N) + snap | 5.2 LTS; GPL; Linux | Accepts a wrong-but-precise number; needs the field guide to supply the right one |
| Painted alignment | Krita guides/grids/assistants + snap | 5.3.4.1; GPL-3.0; Linux | Grids orthogonal/diagonal only; no 4-corner homography |
| Still-plate alignment | GIMP 3.0.8 Align + Perspective | 3.0.8 (Jan 2026); GPL-3.0; Linux | Still images only; Perspective is handle-drag, not computed homography |
| Animated column placement | OpenToonz Function Editor (numerical columns) | 1.8.0; BSD-3-Clause; Linux | Dense; no type-four-corners paste |
| Corner matching (planar paste) | OpenCV `findHomography` + `warpPerspective` | 4.12.0 / opencv-python 4.12.0.88; licence DISPUTED (Apache 2.0 vs BSD — check LICENSE file); Linux (pip/apt) | Planar surfaces only; needs 4 accurate corners; script, not GUI; no "sits on" judgement |
| Known-matrix warp (lightweight) | Pillow `PerspectiveTransform` | 12.2.0 (Apr 2026); MIT-CMU; Linux (pip) | Takes 8 coefficients, does not compute them from corners |
| "Sits on" gate | Human gate on Blender/Krita/GIMP bench (§9.5, 5 checks) | — | No auto-scorer verified; judgement, not a tool output |

---

# 10. MASTER TABLE — every tool, one row

| Tool | Version | Licence | Linux | Account / card | Stage(s) | Honest limit |
|---|---|---|---|---|---|---|
| Blender 5.2 LTS (GP + Compositor + VSE) | 5.2 LTS, 14 Jul 2026; to Jul 2028 | GPL | Yes | None | Draw, satsuei (hub), edit (assembly), 3D-to-2D | No X-sheet; no native halation/grain node; node (not layer) compositing |
| Tahoma2D | 1.6.3, 31 Aug 2026 | BSD-3-Clause | Yes (Flatpak) | None | Draw, X-sheet, shiage, in-app composite | Smaller community; scenes "largely" (not fully) OpenToonz-compatible |
| OpenToonz | 1.8.0, 19 Jun 2026 | BSD-3-Clause | Yes — community Flatpak only; no official Linux binary | None | Draw, X-sheet, shiage, in-app composite | Dense UI; GTS scan Windows-only |
| Krita | 5.3.4.1, 7 Oct 2026 | GPL-3.0 | Yes (AppImage/Flatpak) | None | Raster keys, BG paint, colour keys | No X-sheet; no indexed palette; raster only |
| Pencil2D | 0.7.2, Mar 2026 | GPL-2.0 | Yes (AppImage) | None | Roughs only | No bones/X-sheet/shiage; vector engine WIP |
| Synfig Studio | Stable 1.4.5 (May 2024); dev 1.5.5 (Mar 2026) | GPL-3.0 | Yes (AppImage) | None (buy from synfig.org, not itch US$2) | Tweened vector only | Tweening contradicts the hand-drawn 12/sec rule |
| Natron | 2.5.0, Nov 2022 | GPL-2.0 | Yes (tarball) | None | Satsuei (node) | Stale — no stable release since 2022 |
| DaVinci Resolve Free | 21 / 21.2 | Proprietary, free tier | Yes — Rocky 8.6 only officially; 32 GB + discrete GPU | [UNMEASURED] | Grade/finish (Fusion/colour) | Free Linux: no H.264/H.265, no AAC at all; UHD cap; Studio FX watermark |
| Kdenlive | 26.08.3, Nov 2026 | GPL-3.0 | Yes (AppImage/Flatpak) | None | Edit / master | Stability is the known weak point |
| Olive | 0.2.0-nightly (Dec 2024) | GPL-3.0 | Yes | None | — (do not use) | Alpha, paused, crashes normal |
| Audacity | 4.0.0, 3 Sep 2026 | GPLv3 | Yes (AppImage) | None | Voice record/clean | Editor, not a DAW; no MIDI/virtual instruments |
| Ardour | 9.0, 5 Feb 2026; 9.8 current | GPL-2.0-or-later | Yes | None via distro/Flatpak; ardour.org binaries paid from US$1 | Mix/master/score | Steep curve; Flathub build can't see system-wide plugins |
| Rhubarb Lip Sync | 1.14.0, Apr 2025 | MIT | Yes (CLI binary) | None | Lip sync — LATE stage only | English default; phonetic other languages less precise; CLI only; you still draw the mouths |
| OpenCV | 4.12.0 / opencv-python 4.12.0.88 | DISPUTED: Apache 2.0 vs BSD (check LICENSE file) | Yes (pip/apt) | None | Placement: homography corner matching | Planar surfaces only; needs 4 accurate corners; script, not GUI |
| Pillow (PIL) | 12.2.0, Apr 2026 | MIT-CMU | Yes (pip) | None | Placement: known-matrix perspective warp | Takes 8 coefficients, does not compute them from corners |
| GIMP | 3.0.8, Jan 2026 | GPL-3.0 | Yes (Flatpak/Snap) | None | Placement: still-plate Align + Perspective | Still images only; Perspective is handle-drag, not computed homography |
| After Effects | 26.x (2026) | Proprietary subscription | [UNMEASURED] | Account + card; US$22.99/mo | RECORD ONLY (satsuei reference) | Paid; not the crew's tool |
| RETAS / CoreRETAS | Legacy | Proprietary (Celsys) | [UNMEASURED] | [UNMEASURED] | RECORD ONLY (lineage) | Current price/availability not established |

---

# 11. WHAT THIS FILE DOES NOT ESTABLISH (UNMEASURED — do not fill in)

- Blender 5.2's exact Linux distro/GPU minima on this VM. [UNMEASURED]
- Whether the DaVinci Resolve free download requires a Blackmagic account. [UNMEASURED]
- After Effects' Linux status (no Linux build is the known position, but no source consulted here states it). [UNMEASURED]
- RETAS/CoreRETAS current price, availability, or Linux status. [UNMEASURED]
- Any Blender X-sheet add-on (name, version, licence). [UNMEASURED]
- A dedicated free per-cut colour-specification app. [UNMEASURED]
- OpenCV 4.13.0 as a stable release (single secondary source; 4.12.0.88 is the pinned version). [UNMEASURED]
- Whether Blender's MeasureIt add-on is bundled vs separate (the measurement workflow is demonstrated; its bundled status was not proven here). [UNMEASURED]
- Whether Blender's Compositor has a "type four measured coordinates, solve the homography" operation (Corner Pin by handles is not asserted here). [UNMEASURED]
- Any free tool that automatically scores/passes a "sits on" check. [UNMEASURED]
- Any Dream Girl-specific numbers (drawings/sec, cut counts, render times on the crew's hardware). [UNMEASURED — production lane's measurement job, not this research.]

---

# SOURCES (every URL used; nothing cited without a URL above)

- Blender 5.2 LTS release notes: https://www.blender.org/download/releases/5-2/
- Blender 5.2 LTS press release: https://www.blender.org/press/blender-5-2-lts-release/
- Blender 5.2 review (VSE Compositor Effect strip, GP fill): https://techrefreshing.com/blender-5-2-lts-review/
- Blender 5.2.1 LTS patch notes (Steam): https://store.steampowered.com/oldnews/?l=vietnamese&feed=steam_community_announcements&appids=365670&enddate=0&appgroupname=Blender
- Blender compositor nodes (Glare/Color Balance/grain): https://kumarprem886.github.io/3d-modeling-guides/blender_ultimate.html
- Blender GPL + compositor workflows: https://kbve.com/application/blender/
- Blender film look (halation/grain hand-build): https://www.strayspark.studio/blog/blender-film-look-halation-grain-gate-weave
- Blender toon recipe (EEVEE + Shader to RGB + Line Art, 0.8 s/frame): https://github.com/egsecda/vocaloid-style-mv-pipeline/blob/HEAD/examples/zanko/BLENDER_RECIPE.md
- Blender 90s anime style (Shader to RGB, Line Art/Freestyle, Filmic→Standard): https://yelzkizi.org/90s-anime-style-in-blender-retro-guide/
- Blender toon shading / Freestyle: https://cgiacademyhub.com/blog/toon-shading-freestyle-blender
- Blender stylized NPR skill (Line Art, Shader to RGB EEVEE-only): https://www.skillsdirectory.com/skills/el4cteo-blender-stylized-npr
- Natron (2.5.0 Nov 2022, GPL-2.0, Linux tarball, hands-on render): https://freeinsteadof.com/blog/after-effects-alternative-free
- Natron (2.5.0, OpenFX, 100+ nodes): https://adobe.alternative.to/aftereffects/
- Natron (GPL-2.0, Windows/Linux/macOS): https://www.fosshub.com/Natron.html
- Natron (last release 2022, seeking maintainers): https://publishmyblog.com/guides/free-animation-software/
- OpenToonz 1.8.0 / Tahoma2D 1.6.3 / X-sheet / BSD: https://startupstash.com/alternatives/animation-paper/
- OpenToonz Linux install (no official Linux binary, Flatpak 1.8.0, GTS Windows-only): https://www.linuxfordevices.com/tutorials/how-to-install-opentoonz-on-linux
- OpenToonz 1.8 June 2026, BSD, Ghibli lineage: https://www.femaleswitch.com/directories/tpost/open-source-rive-alternatives
- OpenToonz X-sheet / palettes / FX Schematic: https://www.filecroco.com/download-opentoonz/
- OpenToonz palettes / FX Schematic / colour models: https://vectree.io/pdf/c/toonz
- OpenToonz production workflow (colour models, compositing, FX): https://opentoonz.readthedocs.io/en/latest/production_workflow.html
- OpenToonz / Tahoma2D on Linux (Flatpak/AppImage, node FX, palette colour models): https://linuxvox.com/blog/linux-animation-software/
- Tahoma2D changelog (1.6.3/1.6.2/1.6.1/1.6.0, X-sheet PDF export): https://github.com/manongjohn/tahoma2d/blob/HEAD/CHANGELOG.md
- Tahoma2D features (implicit holds, MP4/GIF export, stop-motion): https://tahoma2d.org/
- Tahoma2D what's new (X-sheet folders, inbetween, clipping mask): https://tahoma2d.readthedocs.io/en/stable/whats_new.html
- Krita 5.3.4.1 / GPL-3.0 / Linux / animation / colour management: https://www.ithub.directory/image-graphic-design/krita
- Krita 5.3 vs 6.0, no account, animation: https://www.freeinstead.com/krita-vs-photoshop/
- Krita Palette Docker (formats .kpl/.gpl/.ase/.aco…): https://docs.krita.org/en/reference_manual/dockers/palette_docker.html
- Krita no indexed colour mode: https://krita-artists.org/t/indexing-colors/10639
- Pencil2D 0.7.2 / GPL-2.0 / Linux AppImage / no account: https://blog.rottenwifi.com/download-pencil2d-animation-free-for-windows-macos-and-linux/
- Pencil2D 0.7.2, no bones: https://www.femaleswitch.com/directories/tpost/open-source-rive-alternatives
- Synfig Studio 1.4.5 / 1.5.5 / GPL-3.0: https://www.femaleswitch.com/directories/tpost/open-source-krita-alternatives
- Synfig itch.io US$2 minimum (buy from synfig.org instead): https://synfig.itch.io/synfig-studio
- DaVinci Resolve on Linux (Rocky 8.6, codec trap H.264/H.265/AAC): https://linuxvox.com/blog/davinci-resolve-on-linux/
- DaVinci Resolve Free vs Kdenlive (21.2, US$295 Studio, H.264/AAC, UHD cap, watermark): https://davinciresolveclub.com/davinci-resolve-vs-kdenlive/
- DaVinci Resolve transcode workaround (DNxHR + PCM): https://wiki.nixos.org/w/index.php?title=DaVinci_Resolve&diff=cur&oldid=12278
- Kdenlive 26.08.2/26.08.3 / GPL-3.0 / Linux AppImage/Flatpak: https://www.ithub.directory/video-editing/kdenlive
- Kdenlive 26.08.3, stability weak point: https://freewares.org/software/kdenlive
- Olive 0.2.0-nightly, alpha/paused, GPL-3.0: https://www.fosslinux.com/44420/how-to-install-olive-video-editor-on-linux.htm
- Olive paused, no commit since Dec 2024: https://www.opensourcehunter.com/open-source-video-editors/
- Audacity 4.0 / Ardour 9 (versions, licences, paid-binary nuance): https://www.softaid.net/blog/best-free-open-source-daw-audio-editors-2026/
- Audacity 4.0.1, Ardour paid pre-built: https://freeinsteadof.com/blog/free-audio-editor
- Ardour 9.8 / Audacity 4.0.2 (repo tags Nov 2026): https://www.opensourcefeed.org/software/best-open-source-audio-editors/
- Ardour on Linux (distro free, paid installer, plugins): https://www.musicianwave.com/best-daws-for-linux-free-paid/
- Ardour 9 pianoroll, Flathub plugin limit: https://www.tecmint.com/free-music-creation-or-audio-editing-softwares-for-linux/
- Ardour US$1–US$45 pricing, Audacity not a DAW: https://toolradar.com/blog/best-free-daw
- Rhubarb Lip Sync 1.14.0 / MIT / English default: https://drawnfilms.com/blog/lip-sync-animation/
- Rhubarb Lip Sync (MIT, A–H+X, TSV/XML/JSON, integrations): https://github.com/xander-rudolph/game-asset-engine/blob/HEAD/docs/reference/lip-sync.md
- Rhubarb Lip Sync Linux binary, Papagayo-NG: https://awesome.ecosyste.ms/projects/github.com%2Fdanielswolf%2Frhubarb-lip-sync
- After Effects pricing (US$22.99/mo single-app): https://justcreative.com/adobe-creative-cloud-photoshop-illustrator-cost/
- After Effects subscription-only, 7-day trial: https://tooltrim.com/en/tool/adobe-after-effects
- Anime BG painting (Photoshop/CSP demo, Krita transferable, gouache workflow): https://syntetyc.com/anime-illustration-course-1
- Ghibli-style BG course (any app incl. Krita): https://www.artstation.com/marketplace/p/NX6B7/anime-and-ghibli-style-background-illustration-course
- BG painter hybrid workflow (gouache + Photoshop + Blender 3D option): https://www.facebook.com/reel/28879265058361178/
- Timesheet templates (free, Patreon): https://www.instagram.com/reel/DUbeyrBkZ4K/
- Dope sheet in a spreadsheet (columns, print, template): https://www.awn.com/animationworld/2d-computer-animation-workshop-exposure-sheets-part-1
- XSheet Android app (exposure sheets; reports of dead support / unusable): https://play.google.com/store/apps/details?id=com.ianovir.xsheet&hl=en_AU
- Blender Dope Sheet training: https://studio.blender.org/training/blender-2-8-fundamentals/dope-sheet/
- Base pipeline doc (STUDIO-STRUCTURE.md): `~/workspace/_cut001r-002r-production-20261114/research/STUDIO-STRUCTURE.md`
- **Placement / scaling (§9) sources:**
- Field guides / graticule / TV cut-off (AWN): https://www.awn.com/animationworld/animation-layout-graticule-field-guide-and-labeling
- Field sizes 12/15/16, graticule, cut-off guides (Byrne, Art of Layout and Storyboarding): https://www.scribd.com/document/469679011/Animation-The-Art-of-Layout-and-Storyboarding-pdf
- Filmation Layout Manual 1985 (Academy grid, field moves, tilt chart, pantograph + field chart): https://dn720308.ca.archive.org/0/items/filmation-collection/Filmation%20Layout%20Manual_text.pdf
- Anime safe zones (Frame / Title Safe / Overscan): https://www.instagram.com/reel/DUWynFRkZ-w/
- OpenToonz scene settings (field units, field-guide size/aspect): https://opentoonz.readthedocs.io/en/latest/setting_up_a_scene.html
- OpenToonz preview (Camera Box, Field Guide, Safe Area, Guides): https://opentoonz.readthedocs.io/en/latest/rendering_the_animation.html
- OpenToonz cleanup (autocenter, Field Guide, cleanup camera): https://opentoonz.readthedocs.io/en/latest/cleaning-up_scanned_drawings.html
- Blender cameras manual (Safe Areas, passepartout, EBU defaults): https://docs.blender.org/manual/ko/4.1/render/cameras.html
- Blender precision transforms (Ctrl/Shift snap, increments): https://docs.blender.org/manual/pt/3.3/scene_layout/object/editing/transform/control/precision.html
- Blender Transform panel numeric entry (N key): https://foodblogalliance.com/how-to-move-objects-in-blender/
- Blender numeric input + snapping (G/R/S + value, apply scale): https://kitchendemy.com/how-to-measure-in-blender/
- Blender numeric transforms, Object Mode scale note: https://osztromok.com/creative-and-design-tools/3d-design/blender/blender-fundamentals/pdfs/Blender_Fundamentals_Course.pdf
- Blender MeasureIt workflow (length/area/distance/angle): https://www.instagram.com/reel/DfSh665upvG/
- Krita snapping (grids/guides/centre/edges, Transform tool, 10px default): https://docs.krita.org/de/_sources/user_manual/snapping.rst.txt
- Krita painting assistants (Perspective 4-corner grid, Snap to Assistants): https://docs.krita.org/en/_sources/user_manual/painting_with_assistants.rst.txt
- Krita grids orthogonal/diagonal only: https://itsnibht.weebly.com/blog/krita-guides
- GIMP 3.0.8 (GPL-3.0, Linux Flatpak/Snap): https://www.fosshub.com/GIMP.html
- GIMP 3.0.8 Align Tool overhaul + fit factor min(W/w, H/h): https://copyprogramming.com/howto/is-there-any-way-to-fit-layer-to-canvas-size-in-gimp
- OpenCV homography tutorial (findHomography, warpPerspective, DLT, solvePnP note): https://docs.opencv.org/4.5.4/d9/dab/tutorial_homography.html
- OpenCV homography examples (4 points, planar-only caveat): https://staging.learnopencv.com/wp-json/wp/v2/posts/1575
- Homography corner ordering + getPerspectiveTransform (document scanner): https://visionbook.icsgen-ai.org/part-1-image-processing/module-05-geometric-transformations/section-5.6.html
- OpenCV 4.12.0 / opencv-python 4.12.0.88 (pip install): https://copyprogramming.com/howto/pip-to-upgrade-cv2
- OpenCV 4.12 latest, apt vs pip: https://raspberrytips.com/install-opencv-on-raspberry-pi/
- OpenCV licence Apache 2.0 (disputed — see BSD claim): https://copyprogramming.com/howto/how-can-i-use-pyopencv-to-function
- OpenCV licence BSD (disputed — see Apache 2.0 claim): https://techvidvan.com/tutorials/open-cv-features/?noamp=mobile
- Pillow PerspectiveTransform 8-tuple (docs 13.0.0): https://pillow.readthedocs.io/en/stable/reference/ImageTransform.html
- Pillow 12.2.0 stable Apr 2026, MIT-CMU, Linux: https://en.wikipedia.org/wiki/Python_Imaging_Library
- Pillow geometric transforms (affine/perspective): https://www.tutorialspoint.com/python_pillow/python_pillow_quick_guide.htm
- Contact shadow / perspective mismatch (composite giveaways): https://phlearn.com/tutorial/photoshop-2026-the-right-way-to-rotate-and-composite-objects/
- Contact shadow recipe (duplicate, offset, blur, 25–35% opacity): https://imagic-ai.com/blog/image-shadow-generator
- Contact + cast shadows as separate layers, perspective transform: https://offshoreclipping.com/blog/add-realistic-shadows-in-photoshop/
- Floating objects / contact point / contact shadow diagnosis: https://aeliavision.com/floating-objects-guide/
- Shadow direction agreement, contact vs cast: https://www.localbanana.io/blog/ai-product-shadow-guide
