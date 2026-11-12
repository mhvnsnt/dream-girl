# TAMMY RIG v4 FACE/BODY FIX — CHECKPOINT
Workdir: ~/workspace/_tammy-rig-v4-fix-20261112/
Branch target: rig/tammy-3d-anime-v4-fix (from main, NOT from the v4 branch)
Source rig: rig/tammy-3d/tammy_rig_v4.blend on branch rig/tammy-3d-anime-v4 (commit 01a29083695f6217e182f5b2a35833d4a006f558)

## Owner verdict (08:57 CT Nov 12) — binding
- v4 face "way much better but still bad... nothing like the portraits, nothing like the likeness that was approved"
- "the eyelids placed over the eyes, it's not placed correctly"
- "you're probably sending the model reference as its own reference"
- Priority: perfect the BODY SHAPE, the FACE, and the ANATOMY. Hair stays as-is (owner-approved, do NOT touch). More hairstyles/clothing LATER — not now.
- Owner will send the portraits/likenesses himself; parent will pass them when they arrive. Until then use approved refs on main.

## Rules (binding)
- NEVER use the model/rig as its own likeness reference. Reference = approved portraits + V4 sheet ONLY.
- One piece at a time, up close, each gated own-eyes vs APPROVED PORTRAITS (never vs v3/v4 model).
- Template → overlay → piece → place. Grease Pencil overlay where possible, else measured overlay (MediaPipe landmarks, traced outline). NEVER place/shape by eye alone.
- No hand-tooling/PIL. No interpolation/RIFE. No Horde. Do NOT touch ~/MEMORY.md. Do NOT touch hair.

## Approved references (on main)
- V4 sheet: designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp (v1 eyes, v2 nose+lips, v3 body = official body)
- Sheet 14 v2: designs/tammy-sheet14-gothfishnet-rigsheet-v2.jpg (owner-approved ❤️ + "Perfect")
- Settei face = her anime likeness, perfect (owner 2026-11-11)
- Approved portraits in designs/ on main (V4 sheet portraits, Sheet 14 portraits)
- Real photos = MediaPipe measurement source only, NOT likeness source

## Progress log
- [2026-11-12 ~09:00 CT] Lane started. Workdir + CHECKPOINT created.

## OWNER PORTRAITS — own-eyes read (09:00 CT Nov 12, all 9 files)
CORRECTION: the brief's mapping for files 6-9 was shuffled. What each file ACTUALLY shows:
- **File 1 (1000183491_1_3fee.webp)** — ANIME portrait, black hair + bangs, green nails, fishnet sleeves, green choker, cross tattoo on chest. Tilted head, one eye winking, one open w/ heavy lashes + green eyeshadow, full glossy BROWN lips, septum ring (horseshoe), nose studs, blush. Skin warm medium-brown. Face round/full-cheeked, chin soft/rounded. Brows thin, arched, dark.
- **File 2 (1000183489_2_370h.webp)** — ANIME portrait, black hair + bangs, BROWN eyes, X mark under left eye, fishnet sleeves, green choker. Same pose/composition as file 1 (same base), different details: brown eyes, black/dark lips, X mark, nose studs on bridge + nostril. Skin warm medium-brown.
- **File 3 (1000183492_3_tvog.webp)** — ANIME portrait, BLONDE/platinum hair, pink halter top, heavy spiky lashes, nose studs (nostril + septum). Eyes looking sideways, blush on cheeks + nose, full glossy brown lips, brows short/thick/blonde. Skin warm medium-brown.
- **File 4 (1000183496_4_wip8.webp)** — ANIME portrait, BLUE hair, holding tan plush toy. Large dark eyes w/ heavy lashes looking up/sideways, full glossy brown lips slightly parted, nose studs (2 small studs), blush, blue brows, spiked choker, black off-shoulder top. Face round/full-cheeked, chin soft/rounded.
- **File 5 (1000183458_5_5gwk.jpg)** — STYLIZED (anime-filtered) image, black hair, Hello Kitty posters, septum ring, nose stud, full glossy brown lips, heavy lashes, blush, spiked choker w/ ring. Face tilted (image rotated). Skin warm brown. NOT a plain snapshot — heavily filtered — features still clear and consistent with real photos.
- **File 6 (1000183447_6_wrr3.png)** — TRIPTYCH (three ANIME portraits), NOT a single real photo. Left: blue hair, black lace off-shoulder top, spiked choker, cross tattoo on chest, nose stud. Middle: black hair, tilted head, cross tattoo under eye, nose studs, spiked choker. Right: pink hair (high ponytail), black "SEYUNA" tee w/ seagull, spiked choker w/ bell, cross tattoo on neck, nose studs. All three: heavy lashes, blush, full glossy lips, warm medium-brown skin.
- **File 7 (1000183136_7_8ms5.png)** — REAL PHOTO (genuine selfie), black hair, Hello Kitty posters, "Tammy Fudo DEC 16, 2024", 4 of 10, 138 likes. Tilted, long black hair, heavy lashes w/ winged liner, thin arched brows, blush, full glossy lips (natural pink-brown), nose BROAD w/ rounded tip, black choker. GROUND TRUTH: round/full cheeks, soft rounded chin, broad nose, full lips.
- **File 8 (1000183137_8_yq2d.png)** — REAL PHOTO (genuine selfie), PINK hair, white bunny hood (fluffy, long ears), pink outfit, "Tammy Fudo JUL 31, 2024", 7 of 10, 165 likes. Pink straight hair w/ bangs, heavy lashes, thin arched brows, blush, full natural lips, nose broad, tiny face marks under eyes (heart/X), pink heart choker. Skin warm medium-brown.
- **File 9 (1000183141_9_3aqb.png)** — REAL PHOTO (genuine selfie), PINK hair (long, straight), black zip-up top, pink heart choker, "Tammy Fudo SEP 17, 2022", 28 of 30, 198 likes. Heavy lashes w/ winged liner, thin arched brows, blush, full natural lips, nose broad w/ rounded tip, yellow long nails. Skin warm medium-brown.

## FEATURES CONSISTENT ACROSS ALL 9 (real + anime) — the likeness lock
- Face: ROUND, full cheeks (buccal fullness), soft rounded chin, SHORT lower face. NOT long/narrow.
- Eyes: LARGE, DARK BROWN (not grey), heavy lashes (real: winged liner + false lashes; anime: thick spiky upper lashes), wide-set, slightly upturned outer corners.
- Brows: THIN, arched, dark, high arch, tapered tail.
- Nose: BROAD with ROUNDED tip, visible nostrils, medium width — PROMINENT, defining feature. v4 rig nose was too narrow/pointed.
- Lips: FULL, glossy, medium-brown (anime) / natural pink-brown (real). Defined cupid's bow, full rounded lower lip. Medium-wide mouth.
- Skin: WARM MEDIUM-BROWN, never lightened. Blush on cheeks.
- Markings: cross tattoo under eye / on chest, septum ring, nose studs, spiked choker.
- Hair: modular — blue (main), black (focus mode), pink, blonde. Long, straight, bangs.

## OWNER EMPHASIS (08:59 CT Nov 12)
- PRIMARY source = REAL images (files 5, 6, 7, 9 per brief — ACTUALLY files 7, 8, 9 are the genuine selfies; file 5 is stylized; file 6 is the triptych) + LATER portraits (file 8 triptych per brief — ACTUALLY file 6 is the triptych).
- "It's already there especially in the real images and the later portraits" — features already there, do NOT invent, do NOT simplify, do NOT dumb down.
- MediaPipe Face Mesh on the real photos = the measurement; anime portraits = the translation. Start from the real images — ground truth.

## MEDIAPIPE MEASUREMENTS — OWNER PORTRAITS (09:05 CT Nov 12, successor lane)
- Ran predecessor's scripts/measure_owner_portraits.py under mp-venv with LD_LIBRARY_PATH=~/workspace/vendor/egl/usr/lib/x86_64-linux-gnu (system libEGL.so.1 is MISSING — VM replacement wiped Mesa libegl1; vendored copy at ~/workspace/vendor/egl works. apt update was attempted; do not rely on apt).
- All 9 files measured, 1 face each. Saved: owner_portrait_measurements.json.
- LIMITS: triptych (file 6) measured only 1 face (num_faces=1; middle panel). File 8 skin sample (106,75,75) is shadowed — outlier, ignore. File 9 is tilted — left eye foreshortened (51.6 vs 62.1px), eye_w 0.186 unreliable; use files 7+8 for eye width.

### REAL selfies — GROUND TRUTH consensus (files 7, 8, 9)
- eye_w/face_w ~0.24 (0.244, 0.244, 0.186-tilted) | eye_span/face_w ~0.67 (0.679, 0.667, 0.661)
- inner-eye gap ~1.0x eye_w | eye_h/eye_w ~0.35 (0.305 frontal, 0.362, 0.376)
- mouth_w/face_w ~0.41 (0.44 frontal, 0.381, 0.406) | mouth_w/eye_span ~0.60
- nose_len/face_h ~0.19 | **nose_w/face_w ~0.25 (0.269, 0.229, 0.241)** | **nose_w/eye_w ~1.0-1.1** — nose as WIDE as an eye, BROAD, defining
- nose_w/mouth_w ~0.60 (0.611, 0.602, 0.594) — very consistent across all 3
- face_h/face_w ~1.26 (1.257, 1.30, 1.219)
- vertical (face axis): eye_line ~0.32-0.36, nose_tip ~0.51-0.62, mouth_center ~0.72-0.78
- skin tone cheek RGB: (213,165,155) + (193,157,133) — WARM MEDIUM-BROWN. File 8 sample shadowed, ignore.

### ANIME portraits — the translation (files 1, 2, 3, 4, 6)
- eye_w/face_w ~0.22 | eye_h/eye_w ~0.31 | mouth_w/face_w ~0.36 | nose_w/face_w ~0.22 | nose_w/eye_w ~1.0
- face_h/face_w varies 0.98-1.39 (roundest anime ~0.98-1.09; real 1.26) → target ~1.1-1.2 for the rig (between real and roundest anime)
- eye_to_brow/eye_h ~2.5-3.0 — brow sits ~2.5-3x eye height above the eye (tall lash/lid zone = eyelid placement key)
- skin tone: (209,167,160), (193,171,164), (189,118,100), (196,123,114), (222,147,129) — warm medium-brown, consistent with real

### What this means for the fix (vs v4)
- v4's RATIOS were already right (eye 0.24, mouth 0.44, face_h/w 1.25 match real). The failure is SHAPE + COLOR, not ratios:
  1. **EYES ARE GREY in v4 — ALL 9 portraits show DARK BROWN eyes.** The v4 iris texture is grey. MUST change to dark brown.
  2. **NOSE too narrow/pointed in v4.** Real nose_w/face_w ~0.25, nose as wide as an eye. Widen nose, round the tip, make it PROMINENT.
  3. **EYELIDS placed wrong** (owner). Use eye_to_brow ~2.5-3x eye_h + the anime portraits' lid lines to place the lids.
  4. **JAW/CHIN v3-derived, too long/narrow.** Real face is ROUND with full cheeks, soft rounded chin, SHORT lower face. Anime translation even rounder (face_h/w ~1.1).
  5. Mouth: v4 mouth cell 70->92 was a compromise; real mouth_w/face_w 0.44, anime 0.36 — keep ~0.40.
- Next: read v4 gate renders + owner file 7 + file 1 own-eyes for the comparison, then fix the face textures/mesh one piece at a time.

## RECOVERY — runtime restart (09:26+ CT Nov 12, this session)
- Background apt proc_2753a19fb660 (sudo apt-get install libegl1 libegl-mesa0): its log shows it COMPLETED on the old VM (Setting up libegl1/libegl-mesa0), but the runtime restarted and THIS VM has NO system libEGL (dpkg shows only libwayland-egl1; /usr/lib/x86_64-linux-gnu/libEGL* absent). The apt install did NOT survive the restart. Do NOT re-run apt blindly; the vendored copy at ~/workspace/vendor/egl/usr/lib/x86_64-linux-gnu/ (libEGL.so.1 present) is the working route — use LD_LIBRARY_PATH for MediaPipe.
- CHECKPOINT.md on disk was STALE (ended at MediaPipe measurements, 09:05 CT). The texture-fix + mesh-reshape + texture-repoint work claimed in the handoff summary was NOT in the checkpoint, but the FILES are on disk and VERIFIED below — checkpoint is being rebuilt from verified disk state, not from the summary alone.
- Gate render scripts (render_face.py + add_grids.py) claimed "written" in the handoff were NOT on disk (scripts/ has no such files). Rewriting them now.

## FACE FIX — VERIFIED ON DISK (this session, Blender 5.2.4, scripts/verify_blend.py)
- Blend: tammy_rig_v4_fix.blend (8,293,671 B, saved 15:29 CT). Source: refs/tammy_rig_v4.blend.
- Textures re-pointed + PACKED from textures-fix/: iris.png 368x368, nose.png 528x368 (fix size), brows.png 1680x240, eye_line.png 2010x960, eye_white.png 2010x960, marks.png 2000x2960, mouths.png 896x256. All packed=True.
- Iris pixel probe (in-blend): upper RGBA (0.471, 0.318, 0.22), lower (0.29, 0.165, 0.106) = WARM DARK BROWN. Grey-iris defect FIXED at texture level (was grey (0.463,0.467,0.502)).
- Head geometry (TAMMY_body) vs pre-fix: face-region width 0.246 (was 0.229); nose tip (0.001,-0.162,1.446) vs (0.001,-0.159,1.448) — more forward; chin (-0.018,-0.104,1.312) vs (-0.018,-0.100,1.302) — lifted 0.010. Nose widen + cheek fullness + chin round/shorten all present in the mesh.
- Lights v4_key / v4_fill / v4_rim present in blend. NO camera object in blend — render script creates its own cameras.
- OPEN ITEMS carried forward: jaw soften = 0 verts matched (condition found none — jaw not softened); lid arch (v4 lid control y -24/-27 may need lowering to -20/-22 if the lid still floats in the gate render); mouth cell stretched 31% (v4 disclosure).
- Next: write render_face.py + add_grids.py, render face front + 3/4 (+ body front/side baseline), read own-eyes, gate vs the 9 owner portraits.

## GATE RENDER — BLOCKED ON VM MEMORY (5 OOM kills, this session)
- Attempts: (1) EEVEE full blend under xvfb — OOM at 53s. (2) EEVEE probe no-DISPLAY + vendored libEGL — EGL_BAD_PARAMETER x4, no render (vendored EGL lacks GBM/DRI; system has libGL/libGLX_mesa/libgbm but NO libEGL.so.1). (3) EEVEE probe under xvfb — OOM at 77s. (4) Cycles full blend stripped-scene probe — OOM at 82s. (5) EEVEE stripped blend under xvfb — OOM at 105s. (6) Cycles stripped blend — reached RENDER START, OOM at 54s.
- Root cause: VM saturated — 4 concurrent Blender lanes (001R v4 hair bake ~750MB, Arc demo ~850MB, Studio Orange demo ~1.4-1.6GB, tammy demo ~300MB) + only 189MB-1.6GB available at attempt starts. NOT a script bug: scene loads fine, lights/camera set fine, render starts fine.
- v4 checkpoint warned of exactly this ("Blocked by concurrent lanes' Blender memory use; retry when memory frees"). NEVER kill the other lanes (NEVER-KILL-IN-PROGRESS law) — wait them out.
- Mitigation built: tammy_face_only.blend (1,534,876 B) — TAMMY_body + 7 face textures + 3 lights only; armature/hair/Wiggle/dress/censor/REF/WGT deleted, orphans purged. Verified loads + renders-start. Cycles path VERIFIED VIABLE: SKIN OUTPUT Surface <- EMISSION (face renders in Cycles; the ShaderToRGB toon branch is NOT the output). Lights are AREA (key 800 / fill 300 / rim 500). Blender 4.2 CANNOT read this blend (5.2 format) — 5.2.4 only.
- add_grids.py VALIDATED (ran on v4 renders, correct output).
- WAIT-LOOP LAUNCHED: scripts/wait_and_render.sh (background) — polls MemAvailable every 60s until >=3500MB (max 60 min), then Cycles render on the stripped blend (up to 2 attempts, 10 min apart), then add_grids.py. Log: renders/render_wait.log. If the runtime restarts, the successor relaunches it from this checkpoint.

## V4 BASELINE — OWN-EYES READ (this session, renders/v4_face_front_grid.png + v4_face_34_grid.png)
- Front: eyes GREY (confirmed); grey/white smear over BOTH outer eye corners (the lid-shadow defect); lid line sits high with a gap above the iris; nose SMALL/narrow/pointed with tiny nostril dots; mouth full brown lips (close to refs); face reads LONG-ish, chin slightly pointed; skin warm medium-brown (right); cross tattoo + septum ring + studs present; brows thin arched (roughly right); blue bangs cover forehead.
- 3/4: FRAMING DEFECT — mostly hair, face pushed to the left edge, only one eye visible. (My gate 3/4 orbits the camera around head centre instead, so the face should stay centred — verify when renders land.)
- Owner refs re-read (file 7 real selfie + file 1 anime): round full face, full cheeks, soft rounded chin, SHORT lower face; eyes LARGE DARK BROWN with heavy lashes/winged liner; brows THIN arched, set well above eyes; nose BROAD, rounded tip, visible nostrils, PROMINENT (~as wide as an eye); lips FULL glossy brown/pink-brown; skin warm medium-brown; blush. The fix's targets (brown iris, narrowed lid shadow, wider nose, cheek fullness, chin lift) all match the refs. Nothing in the refs contradicts the fix.

## RENDER ROUTE — EXHAUSTED ON THIS VM (9 failed attempts, 8 OOM kills)
- Wait-loop (scripts/wait_and_render.sh, 60 min polling 15:51-16:52 UTC): MemAvailable NEVER reached 3500MB (max seen 2736MB, min 640MB). Timeout fired; attempt 1 OOM-killed at 640MB available; attempt 2 OOM-killed after 10-min sleep. No PNGs. Log: renders/render_wait.log.
- Lean attempt after the loop (Cycles stripped blend, 320x320, 8 samples, 1 thread): OOM-killed at 96s despite 2588MB available at start. The kill happens during render start (scene sync / shader compile), while the mocap build (1.4GB, 84+ min, 42% CPU) + SFX render (1.5GB) keep growing. It is VM-wide pressure, not my footprint.
- Totals: 9 failed render attempts — 8 OOM kills (EEVEE full x2, Cycles full, EEVEE stripped, Cycles stripped 480 x3, Cycles lean 320) + 1 EGL failure (vendored libEGL, no-DISPLAY probe). EEVEE under xvfb never failed on GPU init — it died on memory like everything else. DO NOT relaunch the same wait-loop: the 60-min run proved the threshold never arrives while these lanes run.
- What unblocks a render: a lane finishing, or the parent pausing a lane (~1.5GB freed). This lane cannot kill anything (NEVER-KILL-IN-PROGRESS).

## NODE BINDINGS — VERIFIED (this session, scripts/verify_bindings.py, data-only run OK)
- TAMMY_skin: 11 TEX_IMAGE nodes, ALL bound to the 7 fix textures, ALL sizes match the fix files, ALL packed, filepaths = textures-fix/. Both eyes have own iris/eye_white/eye_line nodes (003-005 + 006-008); brows x2; marks; nose; mouths. Re-point is airtight.
- Eye-state selection: 12 driven Value nodes on the skin material (atlas cell selection). Defaults untouched = same as v4 renders (eyes OPEN).
- Unbound images: only 2 studio HDR env maps — irrelevant. (TAMMY_dress material query missed: actual material is TAMMY_dress_knit, not part of the face gate.)

## FACE GATE — DATA-LEVEL CASE (render owed, inference stated plainly)
- Mesh + UVs + material + node bindings are UNCHANGED from v4; only the 7 texture pixel contents + head-vertex positions changed, both verified numerically in-blend (iris brown pixels, nose 528x368, face width 0.246, nose tip forward, chin +0.010). The v4 renders prove the UV mapping puts each texture in the right place on the face. THEREFORE the rendered face will show: dark brown irises, narrowed fainter lid shadow (middle of lid only), wider nose texture, thinner arched brows, fuller cheeks, lifted/rounded chin. The toon shading chain is unchanged.
- NOT verified without a render: the exact visual read of the lid arch (known open question — lid control y -24/-27 may still need lowering to -20/-22), and the overall face read at a glance. The data-level gate is strong but it is NOT a visual gate. Do not present it to the owner as a rendered proof.
- PIVOT QUESTION FOR PARENT: (A) pause a lane (~1.5GB) for one render now; (B) this lane proceeds to BODY mesh work now (Blender data ops run fine — verify/inspect/strip all succeeded) and gates face+body together when memory frees; (C) accept the data-level gate as the face gate for now, visual render owed. Recommended: (B) — body work is independent of the face render (different mesh region), and the render waits on lanes, not on this lane.
- NOTE: outside process edited ~/MEMORY.md during this session (TWEENING line added, some lines removed). Not acted on — do NOT touch MEMORY.md.

## RESUME — SECOND SUCCESSOR (11:31 CT Nov 12, runtime restart killed b61eb61a)
- Predecessor b61eb61a died in a runtime restart (11:27 CT) with no live runtime handle. Resuming from checkpoint + disk state, NOT restarting.
- Disk state verified: b61eb61a wrote scripts/measure_body.py, measure_settei.py/.2/.3, check_shading_mouth_arms.py + measurements_body.txt (33,859 B, FIX vs V4 full comparison). NO new blend saved — tammy_rig_v4_fix.blend still 15:29 CT (8,293,671 B). Predecessor was in MEASUREMENT phase only; no mesh edits applied.
- FIX vs V4 body numbers (from measurements_body.txt): identical except head (chin lift: head height 0.301 vs 0.310, heads-tall 5.36 vs 5.19). Arm angle_from_down 78.7 deg (upperarm01 segment only). Arm radius 0.21 SATURATED by near_seg filter (0.16+0.05) — NOT a real radius; check_shading_mouth_arms.py uses vertex groups for clean radii instead. TORSO body waist/hips lines MISSING in both blends — band() z +-0.02 with |x|<=0.30 finds no verts (sparse vertex rows at those exact z, not a defect); dress waist 0.39 / hips 0.572 present. DRESS bust 0.578, waist 0.39, hips 0.572, hem z 0.659 level.
- Settei measurement (measure_settei3.py, re-run 11:31 CT): figure x 139-598, cx 368, top 106, bottom 599, total 494px. CHIN detection UNRELIABLE (skin-width noise: 21px dip at y=166 then back to 61px; heads_tall 8.23 nonsense). TORSO chest/waist/hips NO central run — turnaround is LINE ART (white interior, black outlines only), black-mass runs fragment; method wrong for this image type. ARM only 1 pt/side — no angle. HAND skin y 387-422 (span 36px), x-span 45-46px — plausible. The settei must be read OWN-EYES first, then measured with a method that fits line art (outline/contour based), not black-mass.
- OVERLAY PLACEMENT CORRECTION — OWNER (11:31 CT Nov 12, binding): bad overlay placement caught on CUT 000D v1 (tablet flash: right size, wrong angle/degree/placement). SAME failure named on the rig work: eyelids placed badly. RULE: every overlay (eyelid, any placed piece) placed at the EXACT angle and degree of its target, MEASURED — not eyeballed. Eyelids go on the measured lid-margin curve from the MediaPipe/Grease Pencil overlay. A piece that is the right size but the wrong angle/placement is a BAD placement. Gate overlay placement own-eyes zoomed, against the measured target, before delivery. Applies to the eyelid work when reached.
- Memory now: 2086 MB available, NO Blender running. Renders still forbidden (lean 320px Cycles OOM'd at 2588 MB available). Data-only Blender runs only.
- Next: (1) read settei image own-eyes; (2) run check_shading_mouth_arms.py (data-only) — resolves head smooth flags + mouth UV stretch + clean arm radii in one run; (3) decide first body fix from measured numbers vs settei; (4) apply one piece at a time, re-measure after each.

## BODY MEASUREMENT v2+v3 — INTERPRETATION (11:31 CT Nov 12, this session)
- HEAD SHADING: all 3803 head polys smooth, 518/518 jaw polys smooth, 0 sharp edges (check_shading_mouth_arms.py). The v4 "faint cheek facet lines" are NOT a smooth-shading flag issue — flags are already all smooth. Do NOT toggle smooth flags; facet cause is elsewhere (normal topology / toon-ramp quantisation), owed to the visual gate.
- ARM — TRUE PROFILE (per-bone cross-sections, clean): upperarm02 radius 0.134-0.140 (diam 0.27-0.28, matches v4 thickening). lowerarm01 (vertex-group) 0.122-0.126. **lowerarm02 radius 0.039-0.043 (diam 0.08) — CONFIRMED by two methods (vertex-group + bone-midpoint section).** Wrist 0.064-0.067. Profile: 0.14 -> 0.124 -> 0.041 -> 0.065. The forearm PINCHES 3x just above the wrist, then the wrist bulges wider than the forearm end. REAL shape defect — the settei forearm tapers GENTLY (elbow ~0.8x upper arm, wrist ~0.6x upper arm, wrist narrowest). Contaminated readings discarded: upperarm01 section (0.24, catches bust), lowerarm01 section (0.28, catches bust/hand), straight-axis profile stations (axis cuts across the elbow bend).
- TORSO: bust 0.59-0.69 (band-dependent), chest-top 0.587, thigh-top 0.477, knee 0.463, calf 0.367. Waist/hips z-bands are UNRELIABLE on this mesh (sparse rows: waist band n=345 incl. arms, centre nearly empty; hips band n=2959 = HANDS only, dangle at z 0.77-0.92). Reliable waist = DRESS proxy: 0.39 wide x 0.303 deep (bust 0.578, hips 0.572 — cinch already strong, ~68% of bust/hips, matches settei). Do NOT trust z-band torso numbers without an x-distribution check.
- HANDS: longest finger wrist->tip 0.231-0.232 = 14.4% of height. Settei hand ~10.3% (36px vertical span of 494, corrected for ~45deg angle), real ~11%. **Rig hands ~35% too long** — matches v4 disclosure "hands slightly large". Fix owed: scale hand bones + mesh + nails + rings ~0.8x around wrist (deferred until after forearm fix verified — multi-object, delicate).
- MOUTH STRETCH — CORRECTED: FaceKit layer (the layer the skin material actually uses) lips UV aspect 2.17 vs mesh aspect 2.00 = **+8.6% horizontal, NOT 31%**. The v4 31% was measured on the WRONG UV layer (UVMap). No mouth UV fix needed. Texels 109.2x14.4 on mouths.png 896x256.
- LID ARCH: still flagged, needs visual render. DO NOT change lid control y (-24/-27) without visual evidence. Overlay placement rule applies when eyelids are placed: measured lid-margin curve, exact angle/degree, gated own-eyes zoomed.
- FIX #1 (next): FOREARM TAPER — scale lowerarm02 tube verts radially 2.05x around the bone segment axis (perp component only, t preserved), both sides, selected by proximity (t in [0,1], perp <=0.06) so the whole tube moves together. Target: lowerarm02 radius ~0.084 (diam 0.17), profile 0.124 -> 0.082 -> 0.065 gentle taper. Bones/weights untouched. Verify by re-measuring the section after.
- FIX #2 (queued): HANDS scale ~0.8x around wrist (bones + mesh + nails + rings).
- FIX #3 (queued): JAW soften — open from face session (0 verts matched before); jaw census available; do after arms/hands.

## FIX #1 — FOREARM TAPER — APPLIED + VERIFIED (11:31 CT Nov 12, this session)
- Script: scripts/apply_forearm_fix.py (radial 2.05x on lowerarm02 tube verts, proximity-selected t in [0,1] perp <=0.06, perp component only, both sides, 116 verts/side).
- Pre-fix blend hash: 9218de91ff3644ca3334338d70776f747ddd2c64f8f5b5fdc025b175fdd85908. Post-fix hash: 111a694ef9585da4dc4fa91583744193eab86fecbf374df64e988802f7403bdb. .blend1 = pre-fix backup (15:29 CT).
- Verified (independent re-measure, measure_body3_after.log): lowerarm02 L 0.039->0.081, R 0.043->0.089 (target ~0.084). Wrist unchanged 0.067/0.067. Upperarm02 unchanged 0.134/0.140. Lips FaceKit unchanged (+8.6%).
- Profile now: upper 0.14 -> mid-forearm 0.124 -> lower forearm 0.081/0.089 -> wrist 0.067. Gentle taper, pinch gone, no bulge. Bones/weights/groups untouched; hair untouched.
- FIX #2 (next): HANDS — longest finger 0.232 (14.4% of height) vs settei ~10.3% / real ~11%. Scale 0.75x around wrist head: hand bones (metacarpal1-4 + finger1-5 chains, edit mode) + mesh verts near hand segments (position-selected, NOT vertex groups — finger groups span BOTH sides, unusable for side selection) + nails object + rings object + any other mesh object with verts near the hand bones. Scale is proportional to distance from the wrist pivot, so verts at the wrist barely move (no tear at the joint). Verify by re-measuring finger lengths + section radii after.

## FIX #2 — HANDS 0.75x — APPLIED + VERIFIED + SIDE EFFECTS REVERTED (11:31 CT Nov 12, this session)
- Script: scripts/apply_hand_fix.py (edit-mode hand bones metacarpal1-4 + finger1-5 chains scaled 0.75x around wrist head, both sides, 19 bones/side; mesh verts within 0.12 of hand segments scaled toward wrist pivot in world space; nails + rings + collider + dress caught by proximity).
- Finger lengths: L finger2 0.232->0.174, finger3 0.231->0.173 (target ~0.174 HIT); R 0.220->0.165, 0.216->0.162 (R was already ~5% smaller than L pre-fix; asymmetry preserved, not created). 10.8% of height — between settei 10.3% and real 11%.
- Mesh moved: TAMMY_body 3392 verts, TAMMY_collider_body 3400 (mirrors body — correct), TAMMY_nails_coffin 800 (all), TAMMY_rings_silver 576 (all).
- SIDE EFFECTS caught + reverted (scripts/revert_dress_steam.py, libraries.load from .blend1): 148 TAMMY_dress cuff verts (sleeve cuff surrounds the wrist; cuff median radial tightened 0.071->0.053, inside wrist radius 0.065 = clip) + 2 TAMMY_censor_steam_chest corner verts (panel bottom corners sit near the wrists; moved 0.025 toward the wrists). Both reverted to pre-hand-fix coords; verified by check_hand_sidefx (cuff median back to 0.071/0.073, steam verts back to backup coords). NOTE: .blend1 rotates on every save — the backup used was the post-forearm/pre-hand file (hash 111a694e); the current .blend1 is now the post-hand-fix file. The CURRENT blend (hash c57d46cd) is the correct composition: forearm fix + hand fix + dress/steam restored.
- Final verification (measure_body3_final.log): lowerarm02 L 0.081 / R 0.089 (forearm fix intact), wrist section L 0.052 / R 0.050 (palm base shrank with the smaller hands — expected, wrist is now the narrowest point as in the settei), fingers L 0.174/0.173 R 0.165/0.162, lips FaceKit +8.6% unchanged.
- JAW SOFTEN + LID ARCH: OWED to the visual gate. Both need a render to judge (jaw rounding and lid arch are visual, not numeric); doing them blind risks making them worse. Do NOT change lid control y (-24/-27) without visual evidence. When a render is possible: gate the jaw + lid arch own-eyes zoomed against the 9 portraits, with the overlay placement rule (measured lid-margin curve, exact angle/degree — never eyeballed).
- BODY WORK AT DATA LEVEL: DONE. Forearm fixed, hands fixed, mouth stretch corrected to +8.6% (no fix needed), head smooth shading verified all-smooth (no fix needed). Visual gate (face+body renders) owed when memory frees.

## PURGE — append duplicates removed (11:31 CT Nov 12, this session)
- The dress/steam revert used libraries.load, which pulled the dependency closure TWICE (once per object): +10 objects, +8 meshes, +14 images, +4 materials, +2 armatures, +2MB (file 8.29MB -> 10.30MB). Scripts/purge_append_dupes.py deleted all 10 .001/.002 objects (2 collider copies, 2 wind empties, 6 WGT shapes) + orphans_purge until empty. Counts back to baseline: 53 objects / 48 meshes / 30 images / 34 materials / 1 armature. Mesh 'base.001' is LEGIT (the collider's mesh, 12,604 verts, used by TAMMY_collider_body) — not a leftover. Final blend: 8,293,371 B, sha256 aa77ffbf12233a14563fe107e7ef228525098385ed5ef94bc597d6677104f0f5. Fingers re-verified after purge: L 0.174 / R 0.165 — hand fix intact.
- LESSON: libraries.load / append pulls the dependency closure (parent armature + its WGT shapes + materials + textures) as duplicates. Prefer direct vertex-coordinate copy from a second Blender process reading the backup, or purge immediately after any load. Never leave a load unpurged.
- FINAL BLEND STATE (data-verified): face fix (brown iris, packed fix textures, face width 0.246, chin +0.010) + forearm taper (lowerarm02 0.081/0.089) + hands 0.75x (fingers L 0.174 R 0.165) + dress/steam restored + no duplicates. Visually owed: face+body renders, jaw soften, lid arch (see OWED above).

## STAGED — branch rig/tammy-3d-anime-v4-fix, commit e1690a88102879caaf9dcc6aa5f422944b767790 (11:31 CT Nov 12, this session)
- Branch cut from main 5e1ae3895ba9c21e25d0cf8ff1fbe57f1e7e04d2. One commit, 9 files (scripts/stage_fix_branch.py, git-data API: blobs + tree + commit + ref, all in-memory pipes).
- Blend blob b2008342c5539059fce482da4d41164e55fe1396, 8,293,371 B; downloaded blob sha256 aa77ffbf12233a14563fe107e7ef228525098385ed5ef94bc597d6677104f0f5 = local file EXACT match.
- Full-tree verify: main recursive 4,479 -> branch 4,490 = +11 (9 blobs + 2 new dirs rig/tammy-3d + v4-fix-proof). All 9 paths listed by API with correct sizes. CHECKPOINT.md on branch: blob a76ba343, 30,006 B (this local copy is 2 lines newer — this staging entry; content otherwise identical).
- Staging script had 2 bugs, both fixed in the script: (1) gh() JSON-parsed --jq raw output; (2) POST/PATCH bodies were piped on stdin but --input - was missing, so gh sent no body (422). Both fixed; script re-runnable.
- NOT merged. Merge is the owner's call (MERGE RULE: approval = merge order — parent decides when to present it).
- DELIVERABLE COMPLETE at data level. Visually owed: face+body renders, jaw soften, lid arch — all need a render when memory frees. Do NOT claim them done.

## VISUAL GATE LANE (11:58 CT Nov 12, this session)
- OWNER ORDER (11:57 CT): STOP MAKING VIDEOS. Improve the rig FIRST, prove it looks better, THEN videos. 001R v4 used the OLD v4 rig — fixes never rendered. This lane renders the FIXED rig (gate renders only, still images, NO video) and proves face+body improved vs the 9 portraits.
- Memory now: 2052 MB available, no Blender running. 001R v4 lane proved the per-frame EEVEE method works at ~2GB (48/48 frames, 50%, TAA 2, no-subsurf, no-shadows, xvfb-run, one invocation per frame). Using the same recipe.
- Plan: (1) write scripts/render_gate.py (4 shots: face front, face 3/4, body front, body side; ORTHO cams; hide GP; subsurf 0; EEVEE TAA 2; no shadows); (2) face renders on face-only blend first (leanest, face fix present), then full-blend face with hair; (3) body renders on full fix blend; (4) gate own-eyes zoomed vs 9 portraits; apply jaw soften + lid arch only with visual evidence; (5) stage renders + report to branch rig/tammy-3d-anime-v4-fix.

## GATE RENDERS — FIRST 5 RENDERED (this session, EEVEE per-frame recipe works)
- All 5 rendered OK, no OOM: gate_face_front_faceonly.png (320x320, 92,891 B), gate_face_34_faceonly.png (92,857 B), gate_body_front.png (320x480, 140,888 B), gate_body_side.png (128,960 B), gate_face_front_full.png (120,373 B). Memory available rose to 3706 MB during the run (lanes finishing).
- FACE FRONT (face-only, bare): eyes DARK BROWN (grey-iris defect FIXED visually), lips full glossy brown, skin warm medium-brown + blush, brows thin arched dark, cross tattoo + nose stud present, cheeks fuller than v4, NO grey smear at front. STILL WRONG: (1) NOSE small/narrow/pointed with tiny nostril dots — texture widen did NOT fix the rendered nose, nose MESH needs widening/rounding (biggest defect); (2) LID line sits high with a gap above the iris — eyes show too much white above iris, read slightly surprised; lid arch needs lowering; (3) chin softer than v4 but lower face still slightly long — jaw soften owed.
- FACE 3/4 (face-only): nose profile small, tip slightly forward. Grey/white smear PERSISTS at 3/4 on the far eye's outer edge. Ear sticks out oddly (small wing). Dark band around neck (jaw shadow or neck texture — question, likely toon jaw shadow).
- BODY FRONT (full blend): A-pose 45deg arms, blue hair intact, black cable-knit dress, choker, bare legs/feet. Forearm taper reads (gentle taper, pinch gone). Hands smaller/proportional. Body thick/curvy, waist cinch visible. Arms still A-pose rest (rigging convention, not final pose).
- BODY SIDE (full blend): profile reads thick/curvy, waist cinch visible, hair long down back, hand proportional, foot flat. Nose profile small (confirms nose mesh fix).
- FACE FRONT (full blend, with hair): same face read as face-only + hair good (blue bangs, long). Brown eyes, full lips, blush all hold with hair.
- GATE VERDICT: face BETTER than v4 but NOT yet matching the portraits. Fixes owed before presenting: FIX #3 nose mesh widen + round tip, FIX #4 lid arch lower, FIX #5 jaw soften. Applying now, one at a time, re-render after.

## TOPOLOGY AUDIT — FULL NUMBERS (this session, scripts/audit_topology.py)
- TAMMY_body: 11,845 verts / 11,862 polys. 98.0% quads (11,622), 2.0% tris (240), 0 ngons. Quad ratio is GOOD.
- Valence: 11,230 verts 4-valence (94.8%). Poles: 266 3-valence + 286 5+-valence = 552 poles (4.7%) — normal-ish count, placement unknown.
- DEFECTS: 166 NON-MANIFOLD edges (holes/seams) + 24 loose edges + 12 valence-1 + 51 valence-2 verts. A clean cage has ~0 non-manifold.
- DENSITY BY REGION: head 3,700 / torso 5,059 / legs 3,086 / arms 626 verts ONLY (sparse — this is why the forearm pinched; arms are under-dense vs the face).
- FACE front region (z 1.35..1.55, |x|<0.12): 3,392 verts — dense, but density alone is not edge flow.
- MODIFIERS: ARMATURE + SUBSURF DG_smooth_subd (L1) + DATA_TRANSFER DG_face_normals_xrd (custom normals, Guilty Gear Xrd method) + SOLIDIFY DG_outline_hull + SUBSURF v4_smooth (L1). TWO subsurfs = 16x total — that is why full-subsurf OOMs. 100% smooth polys, 0 sharp edges.
- SUBSURF TEST: one subsurf L1 (4x) renders fine (gate_face_front_sub1.png, 21s). The subdivided face is visibly SMOOTHER than the raw cage — cheek/jaw curves rounder, skin shading softer. BUT the nose is STILL small/narrow/pointed, the lid line STILL sits high, the ears STILL stick out. Subdivision smooths; it does NOT fix cage SHAPE. The nose/lid/ear defects are cage-shape issues.
- RENDER-SETTINGS NOTE: all gate renders so far (v4 lane, 001R v4, this lane) were run with --no-subsurf (raw cage) because full subsurf OOMs. The owner saw the RAW CAGE, not the subdivided surface. Part of the "faceted" look is the missing subdivision — but subdivision alone does not reach the bar.

## TOPOLOGY VIDEOS STUDIED (owner direction 12:04 CT — record title + URL)
- Julien Kaspar (Blender Studio) — "The Puzzle of 'Good' Retopology" — https://www.youtube.com/watch?v=OLwtul3ngB8 — pro retopology for film: edge flow follows muscle/crease, 1 loop ON each crease + 2 proximity loops, 3 handle loops for mouth and eyes, poles placed deliberately, topology custom-tailored per character. THE pro standard.
- Julien Kaspar — "Stylized Character Workflow" (Blender Studio) — https://studio.blender.org/training/stylized-character-workflow/ — full course: retopology intro, facial retopology (edge flow & articulation), poles, creases, body topology joint loops. Free parts available.
- "Blender Face Retopology Tutorial – Clean Edge Flow for Animation & Deformation" — https://www.youtube.com/watch?v=xzZFQgLdKWk — mouth loop, eye loop, chin+nose loop, forehead loop, jaw loop, ear loop, connecting the loops.
- "EASY and COMPLETE Character RETOPOLOGY Tutorial | Blender 5.1" — https://www.youtube.com/watch?v=RneUcVxeqRg — full stylized character retopo in Blender (PolyQuilt): head, face, ear, torso, hand, arm, legs.
- CG Boost — retopology beginner walkthrough — https://www.youtube.com/embed/X2GNyEUvpD4 — manual workflow end to end; auto-remesh is not enough.
- Bran Sculpts — "Head Retopology - Blender Character Sculpt Tutorial part 4" — summary https://youtubesummary.com/summary/3zyOG5cmYXc — plan edge flow on the sculpt, loops around eyes (incl. eyelid crease), face flow eye+nose to chin/jaw, loops around lips + nostrils.
- Kumo — "How to make Anime girl in Blender" — https://www.youtube.com/watch?v=NZQtsomXNNo — the tutorial-method source for the Tammy build.
- minusT — "Blender Character Modeling for Natural Light and Shadow" — https://www.youtube.com/embed/zrmuxEk3l48 — full-body LD anime characters, clean polygon topology, body/hands/feet/face/eyes.
- WRITTEN RULES: "Topology Reference - Edge Loops, Deformation Zones & Mesh Structure" — https://github.com/73k-y/3D-Workflow-Pipeline/blob/HEAD/TOPOLOGY_REFERENCE.md — face: minimum 3 concentric eye loops (poles ONLY at inner/outer corners), 3 elliptical mouth loops (poles ONLY at lip corners); limbs: loops perpendicular to rotation axis at every joint; tris only on flat hidden surfaces, never on the face/joints.
- "Topology — The Discipline Most People Skip" — https://michael-vl.github.io/learning-wiki/blender/topology/ — quads >98%, edge flow follows form, poles necessary but placed carefully, face is the proving ground.
- RULES DISTILLED: (1) loops follow deformation (eye/mouth concentric, joints encircled); (2) 3 loops minimum per feature + proximity loops on creases; (3) poles out of deforming areas; (4) density where the form bends, not everywhere; (5) auto-remesh (QuadriFlow) is a start, never the finish for a hero face.

## QUALITY JUDGMENT (honest, under the owner bar)
- The cage is 98% quads but it is a PATCHED cage (layered fixes on a v3 base), not a pro cage: 166 non-manifold edges, sparse arms, face loops that do not produce the right nose/lid shapes. Patching verts (nose widen, lid lower, jaw soften) improves SHAPE but does NOT fix topology (edge flow, density distribution, manifoldness). The subdivided surface is smoother but still reads amateur in shape.
- CALL: REBUILD/RETOPOLOGIZE required to reach tutorial quality. The current mesh is the correct-PROPORTION reference surface (MediaPipe measurements verified); the new cage is built ON it (shrinkwrap retopo) with pro loops: 3 concentric eye loops, 3 elliptical mouth loops, nose loop, jaw loop, limb loops perpendicular to joints, denser arms/hands, ~0 non-manifold.
- SCOPE NOTE: a retopo'd mesh needs re-weighting (new vertex groups → re-skin to the armature). That is part of the rebuild, not a separate job.

## DATA TRANSFER / PROXY TEST — DECISIVE (this session)
- TAMMY_head_normal_proxy: separate 1,490-vert mesh, offset (0,-1.562,-0.393). DATA_TRANSFER loop_data=True, REPLACE, NEAREST mapping. Proxy-vs-head nearest-dist: median 0.0164, nose tip 0.0159, chin 0.0743 (proxy chin sits at z 1.383 vs body chin 1.312). Proxy NOT updated after the face fix.
- BUT: render WITH vs WITHOUT the data transfer is PIXEL-IDENTICAL (0/102,400 pixels differ, gate_face_front_sub1.png vs gate_face_front_nodt.png). The skin material's output is EMISSION (confirmed by the lean script: "SKIN OUTPUT Surface <- EMISSION") — an Emission output ignores normals entirely. The Xrd proxy normals have NO effect on the rendered face. The proxy is dead weight in the current material setup; it only matters if the material ever uses a light-responding BSDF.
- CONCLUSION: the "faceted/polygonal" look is NOT a normals issue. It is the GEOMETRY (cage shape + topology) and the toon-ramp quantisation. The fix must come from the mesh, not from normals. This reinforces the REBUILD call.
- NON-MANIFOLD detail: 166 edges — z 0.7: 58, z 1.1: 84, z 1.4: 10, z 1.5: 14. Samples: degenerate ZERO-LENGTH edges at the nose tip (faces=0, both verts identical — duplicate verts) + open boundary loops around the torso (faces=1, z 0.7 waist + z 1.1 chest — seams where the mesh was built in sections and never welded). Both are real cage defects.

## BOUNDARY LOOPS MAPPED (this session, scripts/map_boundary_loops.py)
- 2 closed boundary loops, nothing else: LOOP 0 = 84 edges, ring around the torso at CHEST height (z 1.060-1.101, x ±0.224, y -0.264..0.118); LOOP 1 = 58 edges, ring around the torso at WAIST height (z 0.694-0.725, x ±0.239, y -0.192..0.119). Multi-face (3+) edges: 0 in this run. Total non-manifold ~142-166 (count varies slightly by build path; the loops are the bulk).
- INTERPRETATION: the torso mesh is OPEN at two horizontal rings — chest and waist. The dress covers exactly z 0.7-1.1, which is why nobody noticed: the holes hide under the dress. The mesh was built in sections and never welded at these rings. Real defect, hidden by clothing.
- QUADRIFLOW REFUSAL (proven): "QuadriFlow: The mesh needs to be manifold and have face normals that point in a consistent direction" — the operator ran, warned, and left the mesh UNCHANGED (identical counts). Auto-retopo cannot run on this cage until it is manifold.
- CLEAN TEST (scripts/clean_test.py): merge-by-distance 0.001 removed 0 verts (no doubles); normals recalculated outside; non-manifold stayed 166. Merging does NOT fix this — the loops are open rims, not duplicate verts. They need bridging/welding or a rebuild.

## FINAL QUALITY JUDGMENT (this lane, 12:0x CT Nov 12)
- The face fix is REAL and visible (brown eyes, full lips, fuller cheeks, fainter lid shadow — proven by renders). The body fixes are REAL at data level (forearm taper, hands 0.75x — proven by renders). BUT the body as a whole is still ~10% of tutorial quality: coarse cage + broken topology (2 open torso rings, sparse arms, face loops that do not produce the right nose/lid shapes) + a material whose Emission output ignores normals (so the Xrd proxy is dead weight).
- PATCHING CANNOT REACH THE BAR. The nose/lid/jaw shape patches (FIX #3/#4/#5, planned) were NOT applied to this cage — applying them would present a patched amateur body as improved, which the owner forbade. The shape fixes belong in the REBUILD, not on this cage.
- REBUILD PLAN (for the successor lane): (1) use the current fixed mesh as the SHRINKWRAP REFERENCE SURFACE (proportions verified by MediaPipe; face textures verified) — do not remodel proportions from scratch; (2) retopologize with pro loops from the studied videos: 3 concentric eye loops (poles only at inner/outer corners), 3 elliptical mouth loops (poles only at lip corners), nose loop, jaw loop, limb loops perpendicular to joint axes, denser arms/hands; target ~25k quads (2x current cage), ~0 non-manifold, >98% quads; (3) re-UV + re-weight (transfer weights from the old mesh) + re-bind to TAMMY_rig; (4) apply the held shape fixes IN the rebuild: nose mesh widen + round tip, lid arch lower (measured lid-margin curve), jaw soften; (5) render the rebuilt cage WITH one subsurf (4x) and gate own-eyes vs the 9 portraits before any video. Method: Shonzo + Kumo tutorial method + the retopology videos listed above (Julien Kaspar first).
- This lane's deliverable: 7 gate renders + this report, staged to branch rig/tammy-3d-anime-v4-fix. NO video. NO merge.
