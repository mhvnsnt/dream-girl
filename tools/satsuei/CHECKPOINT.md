# SATSUEI (Natron compositing) lane — CHECKPOINT
Workdir: ~/workspace/_anime-studio-stack-20261112/satsuei/
Started: 2026-11-12 ~18:09 CST. Task: pull in Natron 2.5.0, verify it runs, prove a real composite on real CUT 000B v1 frames. Do NOT hand-build a compositor. Do NOT stage to git (coordinator stages). OpenToonz BLOCKED — do not retry.

## Step 0 — Workdir created (2026-11-12 18:09 CST)
- Created: satsuei/, satsuei/proof/, satsuei/graphs/
- Disk: 150G total, 107G used, 43G free (72%).
- Natron NOT on PATH (which Natron/natron: no result).
- CUT 000B source workdir EXISTS: ~/workspace/_cut000b-douga-20261111/ (CHECKPOINT.md, FRAME-MAP-000B.md, cells/, drawings/, frames/, fx/, plates/, proof/, stage-manifest.json).
- Setup script EXISTS: ~/workspace/dream-girl/tools/setup_toolchain.sh
- V5/V6 study EXISTS: ~/workspace/_v5v6-production-study-20261112/REPORT.md

## NEXT STEP
Read setup_toolchain.sh (Natron URL/sha), the satsuei spec (git show industry-pullin:docs/production/CONSOLIDATED-PIPELINE.md), V5/V6 REPORT satsuei section, and the 000B FRAME-MAP + stage manifest. Then install Natron.

## Step 1 — Specs read (2026-11-12 18:15 CST)
- setup_toolchain.sh read: Natron 2.5.0 fresh URL https://github.com/NatronGitHub/Natron/releases/download/v2.5.0/Natron-2.5.0-Linux-x86_64-no-installer.tar.xz, min 140,000,000 B (147 MB tarball), no sha recorded for Natron (sha only for Tahoma2D). Archive fallback: chunks 006+014+015+019b on mhvnsnt/western-heart tag tools-archive-2026-10-31 (2.26 GB mixed — fresh wins).
- CONSOLIDATED-PIPELINE.md does NOT exist on branch industry-pullin (git show exit 128, "does not exist"). Actual satsuei spec is docs/production/INDUSTRY-PIPELINE.md §5 on that branch: "Natron 2.5.0 — Node compositing... Satsuei: layer BG/FG/characters/effects/lighting, color grade"; node recipe "BG plate → character → FX → light grade → grain"; ufotable glow = light FX + particles + color grade layered over 2D, each element on its own layer.
- V5/V6 REPORT.md §2.8 + pull-in #1: "Satsuei in Natron — THE missing stage... First test: Satsuei pass on 000B v1". Proof ladder rung 8 (post-production: satsuei pass, unified light/color) NOT STARTED — this lane is its first run.
- CUT 000B v1 source (local, no re-download): proof/cut000b-v1.mp4 8,794,850 B, 1280x1280, 24fps, 13.33s, 320f. Cells: 70 usable drawings (12 Q + 12 O + 12 M + 4 QD + 4 OD + 4 MD + 10 SH + 12 SL), small JPGs of varying sizes (Q ~452x346, O ~431x426, M ~591x379, drawon ~940x639, FX ~444x444). Plate: plates/pinkwash.jpg 2048x1152, 323,966 B. Old toolchain dest ~/workspace/_dreamgirl-toolchain-20261111/tools/ is GONE (confirms fresh install needed).
- dream-girl AGENTS.md read: BIBLE/CAST/MUSE-OPERATING-RULES are law; scene-builder skill is for scene direction (not this lane's job).

## NEXT STEP
Install Natron 2.5.0 fresh via setup_toolchain.sh --tools natron --source fresh --dest <workdir>/tools --tmpdir <workdir>/tmp. Then smoke-test version under xvfb-run.

## Step 2 — Natron INSTALLED + RUNS (2026-11-12 ~18:22 CST)
- Fresh tarball downloaded OK (140M, 100%, 9s) via setup_toolchain.sh, extracted to satsuei/tools/natron/ (590 MB on disk). Binary: tools/natron/bin/Natron (18.5 MB) + NatronRenderer.
- Setup script's smoke test FAILED (it runs `Natron --version` with no display) and fell through to the 2.26 GB archive path — WRONG fallback: I killed my own installer (proc_001d60b36f66, SIGTERM) and deleted the 374 MB partial chunk-006. Fresh install was already complete; archive path would not have fixed the real problem.
- Real problem: missing system libs (apt is broken, cannot apt-get). ldd showed ONLY libGLU.so.1 missing, then libOpenGL.so.0. Fixed WITHOUT apt: downloaded the two Ubuntu 24.04 .debs from archive.ubuntu.com and extracted with dpkg-deb -x into satsuei/libs/ (748 KB):
  - libglu1-mesa_9.0.2-1.1build1_amd64.deb (151,722 B) → libGLU.so.1.3.1
  - libopengl0_1.7.0-1build1_amd64.deb (32,780 B) → libOpenGL.so.0.0.0
  - Wrapper must set LD_LIBRARY_PATH=satsuei/libs/usr/lib/x86_64-linux-gnu
- VERIFIED RUNNING: `xvfb-run -a Natron --version` → "Natron Version 2.5 ... version 2.5 at commit 53ee17e34438005425230468916ff223cfd8a403 on branch tags/v2.5.0".
- Plugins present: IO.ofx.bundle (Read/Write), Misc.ofx.bundle, Arena, CImg, GMIC, Shadertoy, PyPlugs (Glow.py, LightWrap.py, DropShadow, EdgeBlur...). natron-python = Python 3.10.8.
- Inputs prepped (real 000B sources, no re-download): inputs/char/key-01.png (f70 Q-08 hero, 1,478,772 B), key-02.png (f170 O-06 laugh peak, 1,136,317 B), key-03.png (f265 M-07 eggplant, 710,476 B) — all 1280x1280 extracted from proof/cut000b-v1.mp4; inputs/fx/ SH-03/10/11 + SL-01..12 PNGs; inputs/plates/pinkwash.png 2048x1152.
- Graph plan (72f @24fps, 1280x1280, 3×24f hero shots): BG pinkwash plate (desat toward B&W manga, pink kept) → manga-panel white border → character key panel (slow push-in 0.88→0.92) → FX screen-blend (SH-10 / SH-11 / SL burst) + glow (blurred FX, screen) → final grade + grain/vignette → Write PNG sequence. The pink speed-lines panel in v1 is noted as the borderline-safety window — NOT re-graded (per brief).

## NEXT STEP
Probe the Natron Python API (plugin IDs + app methods) via a -t script, then build the graph-builder script and the smoke test (Read → Write, 1 frame).

## Step 3 — Smoke test PASSES + API mapped (2026-11-12 ~18:35 CST)
- Natron Python API: `import NatronEngine`, app = NatronEngine.natron.getInstance(0); createNode/createReader/createWriter/connectInput/getParam/saveProjectAs/render all work in `-b -t` interpreter mode. 580 plugins.
- KNOWN QUIRK: Natron segfaults (SIGSEGV, libpython/shiboken teardown) on EXIT from -t interpreter mode AFTER the script finishes — exit=1, but all work products (saved .ntp, logs) are complete before the crash. Cosmetic; logged for later lanes. NatronRenderer (separate process) does NOT crash.
- SMOKE PROOF: graphs/smoke.ntp (17,423 B) rendered by NatronRenderer → proof/smoke-key01.png (1,572,319 B, RGBA). NOTE: output came out 1921x1080 (default HD project format), NOT 1280x1280 — the real graph MUST set the project format to 1280x1280 explicitly (app.addFormat + outputFormat).
- Param names dumped: params-dump2.txt (Transform scale/center, Merge operation+mix, Grade gamma/multiply, Saturation saturation, Reformat, Crop bottomLeft/size/reformat, Constant color/size, CImgBlur size, SeGrain grainIntensity*, Switch which, TimeOffset, Keyer keyColor/toleranceLower/Upper/softness/despill). Glow PyPlug (fr.inria.Glow) creates NO params in background mode — SKIPPED; glow = CImgBlur + MergeScreen instead.
- OWN-EYES reads of real inputs: key-01.png = Q-08 hero (Quezada pointing, blue+red shugorei, pink halftone manga panel, black border, "08" box, pink letterbox bars). SH-10.png = blue+red flame guardian pair on pale pink-white bg (corners ~255,253,254; 4.3% pixels >250). SL-06.png = black speed lines + sparkles on pale pink bg WITH a baked black panel border (must crop ~12px/side before compositing, or the border stamps over the comp). FX cells are opaque — the FX branch MUST key out the pale bg (KeyerPlugin, screen color pale pink-white) for SH/SL; SL could also multiply, but a single keyed-over pipeline for all FX is uniform and the key is testable on frames.
- SAFETY NOTE (from brief): the v1 pink speed-lines panel is the borderline-safety window — the graph must NOT re-grade it: final Grade mix is animated to 0.0 for shot 3 (f49-72, Montray/SL), 1.0 for shots 1-2. The character panels themselves get no grade at all; only the BG plate is desaturated (0.45) toward B&W manga.

## NEXT STEP
Write build-graph.py: 72f/24fps/1280x1280 graph (BG pinkwash plate → white manga border → switched character panel with push-in → keyed FX (SH-10/SH-11/SL-loop) + blurred-screen glow → final grade (mix 0 on shot 3) + SeGrain → Crop → Write PNG sequence). Save graphs/cut000b-satsuei-v1.ntp, then render test frames 6/30/54 and LOOK before the full render.

## 2026-11-12 ~19:25 CST — ROOT CAUSE FOUND + FIXED: the Keyer was a no-op; ChromaKeyer works; Transform innocent
- Inside-bbox measurement (the correction that cracked it): keyed SL-06 inside its own bbox is 98.5% OPAQUE, opaque RGB (218,199,199) = the pale image, transparent RGB (254,249,248). The whole-canvas stats (alpha mean 18.6, 91% transparent) were the OUTSIDE-RoD emptiness fooling me — every "clean key" reading this lane was that artifact. The openfx-misc Keyer NEVER keyed in any mode (luminance/color/screen) or show setting (intermediate/premultiplied/composite): `proof/diag-km-*.png`, `proof/diag-km2-keyprem.png`, `proof/diag-km2-keycomp.png` all ~251 alpha inside bbox. Its default mode is 'luminance' (value 0), not color.
- ChromaKeyer (`net.sf.openfx.ChromaKeyerPlugin`, keyColor 0.98,0.92,0.92, defaults) KEYS CLEAN: `proof/diag-km2-chroma.png` inside bbox alpha mean 13.4, frac<10 0.916, transp RGB (0,0,0), opaque RGB (19,19,19) = the black lines. Probe: `probe-chroma.txt`.
- Transform PRESERVES a working matte: ChromaKeyer -> Transform 3.3x SL = 95.2% transparent inside bbox, transp RGB 0.1 (`proof/diag-ck-t-sl.png`); SH 2.5x figures kept, bg transparent (`proof/diag-ck-t-sh.png`). The "Transform/Reformat destroy alpha" theory is DEAD — it was the broken Keyer all along. OIIOResize scale-3.3 "destruction" (diag-oiio2, alpha 116) was the same broken Keyer. The scale-1.1/1.5 "clean" threshold test was VOID (auto-translate displaced the images off-canvas; diag-dis-a had zero ink pixels).
- FIX in build-graph.py: make_keyer now uses ChromaKeyer; keyed_fx back to single key (no post-scale re-key). Rebuilt: `graphs/cut000b-satsuei-v1.ntp` 162,529 B, BUILD-DONE, 0 FAIL.
- RE-RENDERED + OWN-EYES GATES PASS: f6 std 60.9, f30 std 58.8, f54 std 84.9 (f49 no-FX = 85.1 — wash GONE).
  - f6 `proof/cut000b-v1-satsuei-0006.png` (2,518,688 B): Quezada bold + pointing, blue+red shugorei as translucent aura, face/arm/tattoos legible. PASS.
  - f30 `proof/cut000b-v1-satsuei-0030.png` (2,436,736 B): Ozzie wild laugh bold, blue flame over left half of face but both eyes/grin/chain fully legible. PASS.
  - f54 `proof/cut000b-v1-satsuei-0054.png` (2,334,955 B): Montray handplant panel BOLD, speed lines crisp thin diagonals, sparkles visible, no veil. PASS.
- NEXT: render full 72f, assemble proof clip with ffmpeg, side-by-side vs uncomposited source frames (inputs/char/key-01/02/03.png), write SATSUEI.md, report.

## 2026-11-12 ~19:35 CST — RANGE-RENDER QUIRK FOUND: Write fixed format applies to frame 1 only
- Full 72f range render finished exit=0, 72 PNGs, sizes 2.0-2.5 MB — BUT frame 1 is 1280x1280 and frames 2-72 are 1920x1080 (project format). Reproduced on a 1-3 range test: 0001 (1280,1280), 0002/0003 (1920,1080). Single-frame renders are 1280x1280 (re-rendered f6 confirmed). The Write node's stored params are CORRECT in the .ntp (formatType=2 'fixed', NatronParamFormatSize 1280,1280) — NatronRenderer drops the fixed format after the first frame of a range. The 1920x1080 frames contain the 1280 comp cropped (left-aligned, vertically centered: rows ~100..1180) — top/bottom 100 rows are LOST, not recoverable by cropping. The clip + side-by-side built from the bad render were DELETED (clip was also distorted: ffmpeg scaled 1920 frames into the 1280 stream).
- FIX: `render-all-single.sh` renders each frame as its own NatronRenderer invocation (proven 1280x1280), skipping frames already correct. Launched in background.
- NEXT: after the loop, verify all 72 are 1280x1280, rebuild clip + side-by-side, re-verify clip frame, update SATSUEI.md with the quirk, report.

## 2026-11-12 ~19:45 CST — In-process render does NOT fix the quirk (per-process, not per-call)
- Probed `app.render(Effect, int, int)` in ONE Natron -t process (probe-inproc.py): render(w,2,2) -> 1280x1280 CORRECT, render(w,3,3) in the SAME process -> 1920x1080 WRONG. The fixed format holds only for the FIRST frame of a PROCESS. So one process per frame is required — the shell loop is the right approach after all. (Also: my pkill matched its own command line and killed the loop script mid-run; the frame-8 renderer survived and finished. Loop script is dead; restarting it.)
- NEXT: restart render-all-single.sh, wait for all 72 at 1280x1280, rebuild clip + side-by-side, verify, update SATSUEI.md, report.

## 2026-11-12 ~20:06 CST — LANE COMPLETE: all 72f at 1280x1280, clip + side-by-side verified
- `render-all-single.sh` finished: LOOP-EXIT=0, ALLSINGLE-DONE. All 72 frames verified 1280x1280 RGBA, sizes 2,266,704..2,570,163 B, no duds.
- Proof clip rebuilt: `proof/cut000b-v1-satsuei.mp4` 1,051,830 B, 1280x1280, 24fps, 3.0s, h264. Verified: frames extracted at t=1.2083s (f30) and t=2.2083s (f54) match the rendered PNGs, mean abs diff 2.11 / 2.15 (H.264 noise only), shapes identical.
- Side-by-side rebuilt: `proof/side-by-side-000b.png` 3,173,781 B, 1280x2010 — Quezada Q-08 / Ozzie O-06 / Montray M-07, left = source v1 frame, right = satsuei composite. Own-eyes: all three composites read correctly (framed panel + visible FX + bold characters; Montray speed lines + sparkles, no veil).
- `SATSUEI.md` updated with the range-render quirk (render commands now point at render-all-single.sh; quirk recorded in "What is still blocked / open").
- DELIVERABLES ALL IN WORKDIR (no git staging, per brief): CHECKPOINT.md, SATSUEI.md, graphs/cut000b-satsuei-v1.ntp (162,529 B), build-graph.py, run-natron.sh, run-renderer.sh, render-all-single.sh, proof/cut000b-v1-satsuei-*.png (72f), proof/cut000b-v1-satsuei.mp4, proof/side-by-side-000b.png.
- KNOWN OPEN ITEMS (for a later lane, not blockers): SH aura is centered, so on Ozzie's close-up it covers the left half of his face (legible, but strong) — offset FX per shot or lower shot-2 SH mix if wanted. Natron -t exit segfault is cosmetic. Keyer node is a no-op in this build — use ChromaKeyer.
