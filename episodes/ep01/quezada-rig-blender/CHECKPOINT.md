# QUEZADA BLENDER RIG — CHECKPOINT
Lane: QUEZADA BLENDER RIG. Owner ordered 11:50 CT Nov 12.
Workdir: ~/workspace/_quezada-rig-blender-20261112/
Branch: rig/quezada-blender (to be created at staging).

## OWNER ORDER (11:50 CT Nov 12)
Quezada needs a RIG in Blender — a REAL model and rig that looks like his character. The way we learned to create the 3D anime girl (Tammy, Shonzo + Kumo tutorial method) — do the SAME thing for the guy, but do it DIFFERENT WAYS too: go learn, go watch OTHER videos, learn more stuff, and actually make BETTER models and bases for them in Blender.

## WHY THIS LANE EXISTS
- The Quezada spirit-guardian demos (SFX lane, PR #82/#85): AI demo = good look (hooded blue/red guardians, selective color). Blender demo = V1, a still 2D pointing + color shapes appearing — a Blender slideshow, NOT real motion/animation, NOT a real rig. Owner: save it as V1 intro material, but build Blender V2/V3+ with a REAL rig that actually animates.
- The guardian V2 lane (1eedb1ed) builds on THIS rig when it lands — record the rig's path + controls clearly here.
- The guys' 2D puppet (DG_QUEZADA_PUPPET.blend v9/v10) is flat cutout pieces — NOT a 3D model. This lane builds the real 3D model + rig from scratch (tutorial method), it does not convert the puppet.

## LIKENESS — HARD GATE (from approved refs only, NEVER the model as its own reference)
- Thick shoulder-length dreads over the eyes (dreads hang in front of the face, over the eyes).
- Septum ring ALWAYS.
- Thin black branch/twig mark under one eye.
- FULL dark neck tattoo wrapping the whole neck, with an eye-like symbol at the throat (NEVER a bare neck).
- Eye-graphic tee, lettered forearms/hands (NEVER invent the lettering — exact letters partly unreadable in refs, never invented).
- Skin tone held as in the refs, never lightened.
- Refs: ~/workspace/_guys-rigs-recut-20261111/refs/quezada/quezada-sheet-v1.webp (official sheet), quezada-photo-1.jpg (real photo), cutout-quezada.png. CAST.md + BIBLE.md in the repo are canon.
- NAMING: spirit guardians (blue = protector, red = rage). NEVER "Stands" as canon (JoJo placeholder only).

## METHOD (binding)
- TUTORIAL METHOD: Shonzo "New Anime Style 3D Modeling" (HHCGrbeTWww) + Kumo "How to make Anime girl in Blender" (Zypg4G1UKtQ) — full transcripts, step by step IN ORDER, RENDER AFTER EVERY STEP (saved with step number + name), gate each render own-eyes before continuing. Tutorial = METHOD; OUR refs = LIKENESS. Never the tutorial's characters.
- AND OTHER VIDEOS / OTHER WAYS: do NOT only copy Shonzo + Kumo. Study OTHER anime-character-modeling videos (different base meshes, face topology, hair methods, rigging approaches), use the BEST method per part. Record every video studied (title + URL) below. Goal: BETTER models/bases than Tammy v3/v4.
- LESSONS FROM TAMMY v3/v4 (owner rejections — do not repeat): v3 rejected 07:54 CT (arms misshapen, face too polygonal, lighting big/square, not using the tutorial for the face). v4 face rejected 08:57 CT (wrong reference — model used as its own reference; eyelids misplaced; face nothing like the approved portraits). v4 fix lane: 9 render attempts all OOM-killed (VM memory pressure) — face fix verified at DATA level only, no visual gate.
- Grease Pencil overlay on refs for placement (template → overlay → piece → place). Production grids on every gate render. Measured, not by eye. EYELIDS placed on the measured lid-margin curve (owner 11:31 CT correction — bad eyelid placement is a known failure).
- The rig must be REAL: full body model (not flat puppet pieces), face controls (eyes, mouth, brows, blink), dreads as hair (not a helmet), arms/legs IK, a rig that can actually ANIMATE (point, turn, react, fight).

## VIDEOS STUDIED
- (to be filled as studied — title + URL + what was taken from it)

## LOG
- 11:51 CT: workdir created (rig/, renders/, refs/, scripts/). Read VIDEO-TUTORIAL-METHODS.md + repo AGENTS.md + Tammy v4 checkpoint tail. Quezada refs located (sheet v1 webp, photo-1 jpg, cutout png). Next: copy refs into workdir, read CAST.md Quezada entry + BIBLE, inspect Tammy v3 build scripts for the working Blender method.

## NEXT STEP
Copy Quezada refs into refs/, read CAST.md Quezada entry, inspect Tammy v3 build scripts (build_v3.log + scripts) for the headless-Blender working method, then S01 base-body step.

## VIDEOS STUDIED (added 11:53 CT)
- Shonzo "New Anime Style 3D Modeling" (HHCGrbeTWww, ~40 min) — transcript read in full (649 lines, refs/shonzo-transcript.txt). Method taken: placeholder shape first; mouth early; extrude vertices with E, rounder inside = Subdivide; stop-bumpy = FEW vertices, smooth every chance, don't depend on subdivide; face-shape = frontal mouth-to-cheeks almost FLAT, two lines chin-to-side + chin-to-back = rounded face; hair-deform fix = HOOKS (31:01).
- Kumo "How to make Anime girl in Blender" (Zypg4G1UKtQ, 9:59) — transcript read in full (98 lines, refs/kumo-transcript.txt). Method taken: face extrude-following-shape; 12-vertex eye circle; sphere eyeball; face-snapping to sphere; extrude eye + connect middle; nose; 15-vertex mouth extrude; jaw connect + fill gap; eye loop + smooth; forehead; Slide Relax brush; eye socket; hair circle-curve volume -> strand -> convert to mesh -> split/extrude small strands -> subdivision; clothes from circles (12 verts waist, 8 shoulder/neck); base colors; Solidify outline; paint eyes/lashes; shadows ear/neck; hair gradient + highlights; shader texture + SKETCHIER outline material.
- CraveU "Blender Front and Side Male Anime Characters" (https://craveu.ai/tags/blender-front-and-side-male-anime-characters) — male anime = broader shoulders, narrower hips, sharp jawlines, 7-8 heads tall; front + side refs orthographic + aligned; box modeling + Mirror (clipping on) + Subdivision; work the low-poly cage.
- Crashsune "make a 3D character's face appear 2D" (Instagram, https://www.instagram.com/reel/DW9wwOrEt84/) — treat front face like a MASK, model neck/back of head separately by extruding; eyelashes/eyebrows as plane shapes on top; eye loop with good flow, extrude outward, interior loop extruded inward for the eye cavity/sclera; back of head = chopped UV sphere, neck = cylinder; hands hardest, no triangles in bend areas; credits Hakai's Lucky 8 Face Mesh.
- Ari Anggoro "3d modeling Zenless Zone Zero face" (Instagram, https://www.instagram.com/reel/DM9Zh40R5GC/) — base circle 13 vertices, mirror modifier, extrude vertices to form eyes/nose/jawline/mouth; hair via plane + solidify modifier.
- Led "Blender for Beginners — stylized hair" (Instagram, https://www.instagram.com/reel/DFmQKggtfE2/) — DREADLOCK-SPECIFIC: Bezier Circle rotated 90 deg, Nurbs Path above it, path Bevel > Object = circle to make a tube; edit circle points to shape the tube; Alt+S scale + Ctrl+T twist the path; applied to dreadlocks with highlights. This is the dread method.
- Ali Khoshnazar "Stylized Hair in Blender Part 1" (Facebook, https://www.facebook.com/reel/1510906950840760/) — Bezier Circle shaped into a teardrop profile as bevel object, Taper Start 0.90, Radius Max 0.10, draw strokes as tapered strands, Ctrl+T twist, resolution values for detail.
- Hayley "3D modeled my own locs from scratch" (Instagram, https://www.instagram.com/reel/DXpccigDTs0/) — single loc via curve -> multiple locs positioned/shaped -> convert curves to mesh -> texture mapping -> loose curls -> BONES for movement + weight painting. (Asset for sale; method is the takeaway.)
- "How to make Afro & Dreadlocks Styled Hair in Blender 3.5" (Clipzag, https://clipzag.com/watch?v=hCvNN9aZ2vM) — Blender 3.5 Geometry Nodes hair assets: empty hair curves, side/top strands, blending top & side.
- BlenderArtists "Dreadlocks Breakdown" (https://blenderartists.org/t/dreadlocks-breakdown-with-blender/1396761) — MULTI-LAYER: base layer (messy) + curl layer + noise layer; BRAID and CURL methods; clump/twist/kink params; diameter root 0.01m, tip 0.0025m.
- NOT used (paid/beta, logged honestly): Ebonix Loc & Kinky Strand Generator (beta, patent-pending — not freely available); BGEN Hair (one-time purchase, Blender 4.5+).

## BUILD PLAN (render + own-eyes gate after EVERY step)
- S01 Measurements — MediaPipe Face Mesh on the real photo + sheet proportions (face ratios, head height, shoulder width, 182cm / 7-8 heads). Record numbers.
- S02 Base body — MPFB male base (smoke-tested on this VM), reshaped to 182cm, broader shoulders, narrower hips. Render front/side vs sheet.
- S03 Head — Kumo face construction (extrude-following-shape, 12-vertex eye circle, sphere eyeball, 15-vertex mouth, jaw, eye loop, Slide Relax) + Crashsune mask method + Shonzo flat-front rule.
- S04 Face details — eyes, EYELIDS on the measured lid-margin curve, nose, mouth, brows. Never the model as its own reference.
- S05 Dreads — curve strands (Led method: path + circle bevel, taper, twist), multi-layer (base + curl + noise), beaded metal rings, Shonzo HOOKS for deformation. Thick, dark brown, over the eyes, shoulder-length.
- S06 Outfit — tee (eye print texture), strapped cargo pants, platform boots (Kumo clothes-from-circles method).
- S07 Tattoos/piercings — full neck tattoo texture (eye symbol at throat), septum ring, left nostril stud, cheek crack mark, finger symbols (never invent lettering).
- S08 Toon shading + Solidify outline + textures (Kumo cel finish + Tammy SDF face-shadow chain).
- S09 Rig — armature, IK arms/legs, face controls (blink, mouth, brows, eyes). Must ANIMATE (point, turn, react, fight).
- S10 Pose proofs (point, turn, blink) + gate + stage to rig/quezada-blender.

## LOG (continued)
- 11:52 CT: CHECKPOINT.md written. Refs copied (sheet 781,002 B, photo 50,810 B, cutout 1,029,058 B). CAST.md Quezada entry read (dreads over face, tattoos, septum, black gothic tee, stacked strapped pants, platform boots, pointing pose; guardians mirror/extend poses; full-body refs cast-refs/quezada-christopher-fullbody-1/2.jpg). Read sheet + photo OWN-EYES: sheet design notes = AGE 24, HEIGHT 182CM, dreads dark brown thick beaded with metal rings, septum hoop + left nostril stud, cheek crack mark + full neck occult/geometric + finger symbols, black graphic tee w/ occult eye print, strapped cargo pants, platform boots, blue/calm/protection + red-pink/intense/rage guardians, signature pointing pose calm/unpredictable. Photo = face-forward close-up, dreads over eyes, septum ring, full dark neck tattoo, flame edit over hair, tattooed pointing hand. Tammy v3 checkpoint head read: Blender 5.2.4 LTS at ~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender via xvfb-run, MPFB smoke test PASSED, transcripts exist (subs/), Shonzo hooks correction + stop-bumpy rules + Kumo steps confirmed. Memory NOW: 2.5 GB available of 7.9 GB — other lanes hold the rest; run ONE Blender at a time, lean, undo off.
- 11:53 CT: Transcripts copied to refs/ (shonzo 649 lines, kumo 98 lines). Read Kumo in full + Shonzo 13:00-23:31 section. Researched OTHER methods (male anime guide, Crashsune mask method, ZZZ 13-vertex circle, Led dreadlock curve method, Khoshnazar teardrop bevel, Hayley locs-from-scratch, Blender 3.5 GeoNodes hair, BlenderArtists multi-layer dread breakdown). Paid/beta logged, not used (Ebonix, BGEN Hair). Build plan S01-S10 written above.
- 11:54 CT: MediaPipe setup located: models at ~/workspace/_tammy-rig-v4-20261111/mp_models/ (face/pose/hand .task files); venv at ~/workspace/_cut001r-v4-20261111/mp-venv/ (mediapipe installed); measure_refs.py in the v4 workdir (FaceLandmarker 468 + PoseLandmarker, outputs landmark ratios). Adapting it for Quezada S01 next.
- 11:54 CT: S01 MEASUREMENTS DONE (mediapipe_measurements.json saved). Face (quezada-photo-1.jpg, 960x957, 1 face): eye_w/face_w 0.202, eye_span/face_w 0.621, eye_inner_dist/eye_w 1.248, eye_h/eye_w 0.18, mouth_w/face_w 0.387, mouth_w/eye_span 0.623, nose_len/face_h 0.192, face_h/face_w 1.233, mouth_h/mouth_w 0.193. Vertical (forehead=0, chin=1): eye line 0.273, nose tip 0.523, mouth center 0.707. Body (fullbody-1.jpg, 921x1434, primary): shoulder_w/hip_w 1.582, arm_len/torso 0.853, upper_arm/forearm 1.104, leg/torso 1.491, thigh/shin 0.945, shoulder_w/body_h 0.16, torso/body_h 0.355, leg/body_h 0.529. Body (fullbody-2.jpg, cross-check): shoulder/hip 1.276, leg/torso 1.546, thigh/shin 0.966, torso/body_h 0.355 (CONSISTENT), leg/body_h 0.548. Targets for the rig: 182cm, 7-8 heads tall, V-shape shoulders (shoulder/hip ~1.3-1.6), torso 35.5% of body height, legs ~53-55%, arms ~85% of torso, thigh/shin ~0.95. Full-body refs copied to refs/ (fullbody-1 161,220 B, fullbody-2 204,838 B).

## CANON DECIDED — OWNER 11:55 CT NOV 12 (binding, supersedes the "spirit guardian" working names)
- Umbrella term for both guardians: **SHUGOREI (守護霊)** — guardian spirit(s). He calls them his shugorei.
- Blue (protector): **NIGI-MITAMA (和御魂)**. Short name: **NIGI**.
- Red (rage): **ARA-MITAMA (荒御魂)**. Short name: **ARA**.
- **SHIKIGAMI (式神)** is ALSO used in-show — what SOME PEOPLE call them. Different people interpret them different ways.
- NEVER "Stands" (JoJo placeholder only, not canon).
- Applies to the rig + all docs: use SHUGOREI / NIGI / ARA in file names, docs, reports, and rig control names. The earlier working names ("spirit guardian", "protector", "rage") are superseded by these canon names wherever they appear in this lane's deliverables.

## QUALITY BAR — OWNER 12:03 CT NOV 12 (binding, applies to this rig)
Tammy's body is 10% there, amateur, shapes/polygons not high quality enough, nowhere near the anime characters in the YouTube videos we learned from. Same bar for Quezada: HIGH QUALITY, not amateur.
- CLEAN TOPOLOGY: quad edge flow following the anatomy (face loops around eyes/mouth, body loops around limbs/torso). No messy triangles in bend areas, no lumpy polygons, no faceted surfaces. Shonzo: FEW vertices, smooth every chance, do not depend on subdivide to fix a bad cage. Kumo face construction (12-vertex eye circle, eye loop, jaw connect) is the face standard.
- SMOOTH SURFACES: read smooth, not polygonal/faceted. The tutorial characters are the quality bar.
- CORRECT PROPORTIONS: S01 MediaPipe numbers (182cm, 7-8 heads, shoulder/hip, torso 35.5%, legs ~53-55%). Match them, do not approximate.
- CLEAN SILHOUETTE from every angle.
- Gate every step S02-S10 against the tutorial quality bar, not just "does it render." If a step still looks amateur, REDO it — do not carry a 10% step forward. Record the quality judgment honestly here.
- Renders only, NO video.

## TOPOLOGY DIRECTION — OWNER 12:04 CT NOV 12 (binding, applies S02-S10)
He agrees it is the topology. He has watched a lot of topology videos: the little triangles/faces in the topology. We probably do NOT have ENOUGH of them — the mesh needs MORE DENSITY (more small faces, more subdivisions) so shapes hold smooth curves instead of reading faceted/blocky. A coarse cage reads amateur no matter how good the proportions are. AND clean pro edge flow: loops must follow the anatomy like the pros do (face loops, limb loops, torso loops).
- Studied for this lane (title + URL):
  - Blender Studio, "Stylized Character Workflow" Ch.4 Clean Retopology — https://studio.blender.org/training/stylized-character-workflow/chapter/5d384edea5b8f5c2c32c8507/ — facial retopology, edge flow & articulation, strategic 2-poles, patches & poles, creases. PRO STANDARD.
  - Blender Studio, "Learn Character Modeling" (Blenderella, Angela Guenette) — https://studio.blender.org/training/blenderella/ — efficient topology, clean edge flow for facial + body deformations.
  - MK Graphics, face retopology reel — https://www.instagram.com/reel/DVGoQt8DKQm/ — mouth loop -> eye loop -> nose loop -> glasses loop -> forehead loop, Shrinkwrap, Subdivision to smooth. Essential face loops.
  - Kenny Praise, stylized face retopology carousel — https://www.instagram.com/p/DMxSckkCyw7/ — eyelid edgeflow, nasolabial, circular mouth rings, eye/nose flow, Slide Relax brush.
  - "Modeling a character BaseMesh in Blender" (YouTube) — https://www.youtube.com/watch?v=WlaMfIgS2ns — base mesh with good topology, jawline first, eye loop as a mask.
  - Berkay Elmas, topology reel — https://www.instagram.com/reel/DJwbGcjqt1k/ — spiral loops BAD, tris-to-quads diamond grid, edge loops flow around the form.
  - TURNA, "Retopology in Blender" — https://geturna.com/en/guides/retopology-blender — Blender manual method: joints/eyes/mouth loops, poles away from deforming areas, even-size quads, density where needed (face/hands/joints dense, flat regions sparse).
  - Crashsune mask method (already in VIDEOS STUDIED) — face as a mask, eye loop with good flow, no triangles in bend areas.
- Rules taken: mostly quads; loops follow deformation (eye/mouth rings, joint wraps); density where it deforms (face, hands, joints dense); poles tucked away from deforming areas; even-size quads; Subdivision Surface to smooth (keeps the cage editable).
- S02 application: MPFB base cage (19,158 verts, clean pro quad flow) + live Subdivision Surface level 1 modifier (76k rendered) for the density bar — cage stays editable for S03+. If any later step's mesh is too coarse, subdivide/retopologize BEFORE continuing.

## LOG (continued)
- 12:05 CT: S02 GATE PASS. Alpha-mask measurement (robust): height 1.817m (~1.82), shoulder 0.433m, waist 0.289m, hip 0.326m, shoulder/hip 1.331 — INSIDE S01 target 1.3-1.6. V-shape reads own-eyes (front + side). Surface smooth, no faceting (Subdiv L1 live, 76k rendered). Topology: MPFB clean pro quad cage, edge flow follows anatomy. Silhouette clean front + side. Fixes applied this step: front camera was on the wrong side (showed the back — face points -Y, camera belongs at -Y); saved blend never had cameras (S02 saved BEFORE creating them — fixed, blend now saved WITH cameras + subsurf); render-based measurement needed an alpha mask (grey bg vs grey body broke the color-distance mask). Blend: rig/quezada_s02_base.blend (with cameras + Subdiv_L1). Renders: renders/s02_front.png, renders/s02_side.png (grids), renders/s02_front_alpha.png.
- 12:05 CT: QUALITY JUDGMENT S02 — PASS, not amateur. The base is still a generic MPFB male (no Quezada features — those are S03-S07), but as a BASE BODY it meets the bar: correct proportions (measured, in range), smooth surface (subsurf density), clean topology, clean silhouette. NOT carried forward as a 10% step — the V-shape was reshaped (shoulder-dist +0.35, hips-circ -0.15, torso-horiz +0.10) before passing.
- NEXT: S03 Head — Kumo face construction + Crashsune mask method + Shonzo flat-front rule, gated vs the S01 face ratios + the sheet/photo refs.

- 12:20 CT: S03 GATE PASS (head-shape). CORRECTED BUILD — two real bugs found and fixed in this step:
  - BUG 1 (double-counted macros): the S03 shape key was created with from_mix=True, but shape keys are RELATIVE to Basis — setting S03=1 added the macro morph deltas AGAIN on top of the already-active macro keys. Whole head shifted +125mm in Z and stretched. Fix: key = Basis + deltas (read evaluated mix, compute reshape, store only the deltas). Verified: S03-only displacement now max 31mm, mean 1.02mm (was max 154mm, mean 93.85mm).
  - BUG 2 (eye-widen reset the narrow): op (d) computed from the ORIGINAL x, not the already-narrowed nx — every vert in the eye radius had its (a) narrow overwritten. Same class of bug in (e) nose and (f) mouth (used x instead of nx). Fix: all ops now compose on nx/ny/nz. Face_w dropped 0.1518 -> 0.1492 after this fix.
  - The pale square cheek artifacts were CAUSED BY BUG 1 (stretched quads from the double macro morph) — NOT by any single reshape op. They are GONE in the corrected build (verified own-eyes, nose/cheek zoom). The nose-bridge feathering + mask-edge feathering done earlier was still kept (good practice, harmless).
  - Face ratio: face_w @eye-line 0.1483, face_h 0.18 -> ratio 1.214 vs S01 target 1.233 (1.5% off — within photo-measurement error; chasing the last 1.5% numerically would risk over-narrowing the face visually). Narrow factor ended at 0.91 at eye level / 0.85 at chin.
  - Visual gate own-eyes (front zoom + 3/4): face narrower, jaw sharper, profile clean (forehead -> straight prominent nose -> lips -> chin), flat front reads, nose good, surface smooth, NO artifacts, silhouette clean. QUALITY JUDGMENT S03 — PASS, not amateur. The head shape is correct.
  - DEFERRED TO S04 (explicit, not a fail): eyes still read CLOSED/sleepy (heavy drooping lids, thin slit — this is the MPFB base eye construction, present in S02 too; the eye-widen moves socket verts but does not separate the lids). Mouth is a thin dark slit, lips not defined. Both are S04's scope (eyelids on the measured lid-margin curve, actual eye construction, mouth, brows).
  - Blend: rig/quezada_s03_head.blend (2,145,697 B, S03_anime_face key, value 1.0, correct Basis+deltas). Renders: renders/s03_head_front.png, renders/s03_head_34.png (grids) + raw. Scripts: scripts/s03_head.py (corrected), scripts/s03_diag.py, s03_diag2.py, s03_diag3.py (diagnostics that found the bugs), scripts/s03_check_s02head.py.
- NEXT: S04 Face details — eyes, EYELIDS on the measured lid-margin curve (owner 11:31 CT overlay-placement rule), nose, mouth, brows. Needs MediaPipe Face Mesh 468 landmarks on refs/quezada-photo-1.jpg (S01 saved ratios only, NOT the raw landmarks) -> extract lid/mouth/brow curves, map photo px -> mesh (x,z) via face bbox scale. Eyeballs as separate spheres (Kumo method) so the lids open onto something. Never the model as its own reference.

- 12:35 CT: S04 LANDMARKS DONE (MediaPipe Face Mesh 468 on his real photo). NOTE: MediaPipe would not load — libEGL.so.1 + libGLESv2.so.2 are MISSING from this VM (ldconfig has neither; the S01 lane's run predates the VM state). Fix that worked: stub .so files exporting the 118 undefined EGL/GL symbols (17 egl + 101 gl) as no-op returns, in mp-libs/ (libEGL.so.1, libGLESv2.so.2) — CPU-only path never calls them; libmediapipe.so loads and FaceLandmarker runs on CPU (XNNPACK). Also found (background find): a REAL libEGL lives at ~/workspace/vendor/egl/usr/lib/x86_64-linux-gnu/libEGL.so.1.1.0 — prefer that for future MediaPipe runs. Run with: LD_LIBRARY_PATH=$PWD/mp-libs <mp-venv python> scripts/s04_landmarks.py. Saved: s04_landmarks.json (all 468 pts + lid/mouth/brow/nose curves in px AND mesh-mapped (x,z)).
- Measured (photo -> mesh): eye_h 17.5/17.2px -> 5.3mm; mouth_w 0.062m; eye_w 0.0318m. Left eye is the clean template (right eye landmarks are noisier — dreads occlude it in the photo, and the head is tilted ~7deg so the two eyes sit at different heights in the photo). Left eye shape: corners slant down toward the nose by 5.7mm (upturned outer corner, matches likeness), upper lid arches +4mm above the corner line at mid-eye, lower lid dips ~2mm. Brows: left brow arch peaks z=1.7189 at x=-0.0538. Mouth outer x -0.0558..+0.0346 (photo tilt shifts it left; use the S01 mouth_w 0.062m centred on the mesh mouth centre).
- S04 METHOD (decided): lid separation as a shape key (upper lid verts up / lower lid down along the measured almond, corners closed), eyeball spheres behind the aperture (Kumo method), brows as separate thin meshes on the measured brow curve, mouth lip line shaped to the measured width. Eyes are NOT painted on the lid surface — the aperture + eyeball is the real construction.

## RESUME — SUCCESSOR LANE (predecessor 455e180f INTERRUPTED by runtime restart, ~19:00 CT Nov 12)
- Checkpoint was NOT updated after the 12:35 CT landmarks entry. Reconstructed from disk: predecessor built S04 v1 (s04_face.py, 18:37 — lid-separation key + eyeballs y=-0.150 + brow ribbons), v2 (s04_fix.py, 18:41 — eyeballs back to y=-0.160, brows rebuilt from clean LEFT curve mirrored, skin material added), v3 (s04_fix2.py, 18:42 — diffuse_color set for Workbench MATERIAL shading), v4 (s04_fix3.py, 18:43/18:47 — eyeballs sunk to y=-0.124, iris y=-0.136). Latest blend: rig/quezada_s04_face.blend (2,312,345 B, 18:47). Latest renders: renders/s04v4_head_front_raw.png (18:44) + s04v4_head_34_raw.png (18:47).
- S04 GATE (this lane, own-eyes on the v4 renders): NOT PASS yet. (1) Eyes read as pale blank ovals — aperture is open but NO iris visible through it. (2) Brows render LIGHT GREY/white, not dark — suspect a duplicate BrowDark.001 material with default diffuse. (3) Brow ribbons look fragmented/segmented (5-point ribbons). Mouth thin slit reads OK; nose good; head shape holds. Diagnosing numerically + zoomed eye render before fixing — no blind fixes.
- NEXT: s04_diag2.py (materials incl. duplicates, ball/iris vs lid-plane depths, evaluated aperture height, brow objects) + zoomed eye render, then fix.
- S04 v5 GATE (this lane, own-eyes on s04v5 renders + diag2/diag3/diag4): NOT PASS — worse in two ways, one real win.
  - WIN: the eye HOLE is real now — the zoom shows a white eyeball + dark iris. The cut works in principle.
  - FAIL 1 (hole too big + misplaced): diag4 — hole is 60mm wide x 21mm tall, centroid 11.8mm BELOW the eye line (x -0.079..-0.019, z 1.6614..1.6820, 49 boundary verts/eye). The ball sits at the hole's top edge and pokes out of the face above the aperture; the aperture below shows flat pale interior. ROOT CAUSE: the cut test (centroid in rx0.017/rz0.009 ellipse + straddle) caught big cheek quads whose centroids were near the eye but whose faces extend +/-30mm. 62 faces cut — far too many.
  - FAIL 2 (brows are black SHARDS, floating): the v5 12-pt resample + 2mm surf_y radius broke continuity — points that miss the 2mm radius fall back to the nearest vert, which can be on another part of the head, scattering the ribbon. v2's 5-pt / 5mm-radius ribbons rendered CONTINUOUS. Do not chase smoothness at the cost of continuity.
  - FAIL 3 (materials, root-caused): diag2/diag3 — BrowDark.002/.003, EyeWhite.001, EyeIrisDark.001 all carried default diffuse (0.8) because every script run created NEW materials with the same name and v3 only set diffuse on exact-name matches. That is why brows + right eye rendered light grey. v5 canonicalised them (duplicates removed) — keep that fix.
  - Also: ball cap was 14.9mm behind the measured lid plane (y=-0.1499); v5 moved it to ~4mm behind (centre y=-0.1349, iris y=-0.1469) — keep.
  - NEXT (v6): rebuild from S03 (re-run s04_face.py), then ONE consolidated fix: eyeballs at v5 positions, canonical materials, brows v2-style (5-pt, 5mm radius, 1.5mm offset — proven continuous), CONSERVATIVE hole cut (centroid in rx0.013/rz0.006 ellipse AND all verts in rx0.022/rz0.012 ellipse AND straddles slit) + VERIFY hole before saving (centroid within 2mm of (+/-0.049, 1.681), width <=36mm, height <=10mm, <=30 boundary verts/eye) — fail loudly, do NOT save, if the gate fails.
- S04 v6 ATTEMPT (this lane): the verification FAILED LOUDLY as designed — and the failure taught us the measurement was broken, not just the cut. "Faces to cut: 38" but the measured hole was IDENTICAL to v5 (49 verts, centroid (-0.0388,1.6692), 59.8x20.6mm). Root cause: the hole measurement collected ALL boundary edges in a 60x40mm box, and this mesh has 784 pre-existing boundary edges (diag4) — the numbers were dominated by pre-existing boundaries, identical in v5 and v6. The v6 script aborted BEFORE saving, so the blend on disk is the FRESH v1 build from s04_face.py (no hole, no material fixes, v1 brows) — no harm done.
  - The v5 renders still show a REAL defect (ball at the top of the slot, pale slot bottom at z~1.66): the hole IS too tall/low. Likely cause: the straddle test catches cheek quads that span the eye line (a 10mm quad centred at z=1.68 straddles it), so the cut extends below the slit.
  - NEXT (v7): cut ONLY faces with ALL verts within |z-EYE_Z|<0.005 AND |x-ex|<0.017 AND straddling the slit (the membrane faces only). VERIFY via DIFF method: boundary-edge set before the cut vs after — new edges are the hole, nothing else. Assert hole centroid within 2mm, width <=36mm, height <=10mm, <=30 boundary verts/eye. Fail loudly, do NOT save, if it fails. Reuse fix5 steps 1-3 (eyeballs, materials, brows v2-style) — they ran fine before the assert.

## S04 v7–v13 — THE EYE SOCKET HUNT (this lane, ~20:00–21:46 CT Nov 12)
The v7–v13 arc is the story of finding where the eyes actually ARE in the mesh. The landmark photo→mesh mapping was wrong; the mesh's real sockets are the ground truth. Each version taught one hard fact. Blend on disk is now the v13 build (SAVED 21:46 CT).

- **v7 (s04_fix7.py) — the selection-order bug.** Cut 16 faces (membrane-only criteria) but the assert failed: hole L centroid (-0.0364, 1.6806), 8.0x8.5mm, 12.6mm off-centre toward the nose. diag5 then proved the REAL bug: `mesh.polygons[pi].select = True` AFTER entering edit mode does NOT transfer to the bmesh — `bpy.ops.mesh.delete` deleted NOTHING (polygon count stayed 18486). The v5/v6 "holes" never existed; the ball was just poking through the face. diag6 proved the fix: select in OBJECT mode, THEN enter edit mode → 18486 → 18470 (16 faces deleted). LESSON: selection order is load-bearing; verify polygon counts, not just script output.
- **v8 (s04_fix8.py) — the both-signs criterion, then the tall-quad problem.** New criterion: faces whose S04 z-deltas have BOTH signs (>0.5mm each way) = the faces the lid separation TORE apart. Kill-list gate FAILED: 42 faces, bbox 34.0mm wide x 27.7mm tall (centroid good, -0.0470/1.6809). The MPFB eye-region quads are TALL (up to 19mm in z) — the torn faces span far above/below the slit. Added a z-span cap (<13mm): still failed — 38 faces, bbox 31.2x16.9mm, centroid 4.3mm off toward the nose. The face-cut approach on this irregular mesh keeps failing; the "membrane" is not a clean band of faces.
- **diag7/diag8 — the geometry, measured.** diag7: 60+ faces straddle z=1.681 near the eye (any face in the horizontal eye band straddles it). diag8 (the turning point): EyeBall is a sphere r=11mm, centre (-0.049,-0.150,1.681), cap y=-0.139; EyeIris is a 9.6mm disc, centre y=-0.1395, poking 1.2mm out of the ball cap — CORRECTLY placed on the ball, but it rendered invisible in v4 because the EyeIrisDark.001 duplicate material carried default diffuse 0.8 (light grey on white = invisible). Canonical materials fix that.
- **v9 (s04_fix9.py) — NO cut, balls to the socket.** Moved balls to y=-0.159 (cap -0.148, ~2mm proud of the lid plane), irises to y=-0.1485, canonical materials, brows v2-style. Renders own-eyes: balls read as white spheres stuck ON the face ABOVE the eye openings, and the openings below show flat pale slits. The iris was STILL invisible — because the sign convention was backwards: forward is DECREASING y, so y=-0.159 is 9mm IN FRONT of the lid plane (-0.1499), cap 20mm proud; and the iris at y=-0.1485 sat 10.5mm BEHIND the ball centre, buried inside the ball. LESSON: verify the y-sign convention from the render, not from the docstring — v4's "sunk to y=-0.124" was actually FORWARD, and diag3's "cap 14.9mm behind" was sign-flipped.
- **v10 (s04_fix10.py) — sign fixed, balls in the socket (y=-0.141), irises on the cap (y=-0.1508).** Renders own-eyes: iris NOW VISIBLE (dark brown disc on the white ball — the material fix works). BUT the balls sit ABOVE the eye openings, not in them — the ball is ~12-16mm above the almond slit, and the brow ribbons are still fragmented shards. New CamEyeZoom created (ortho 0.08, on the left eye). The eye LINE is wrong, not just the depth.
- **diag9/diag10/diag11 — hunting the true slit z.** Front-y scans were noisy (single-vert min-y jumps). diag9: a sharp 13mm recession at z=1.665 (front_y -0.1537 vs -0.1671/-0.1651 either side). diag10 confirmed the recession at 1.664–1.666 for BOTH eyes (mesh is symmetric). The landmark EYE_Z=1.681 is ~16mm ABOVE the mesh's real slit.
- **diag12 — MPFB vertex groups, the ground truth.** joint-l/r-eye centroid z=1.6696 (z range 1.6647..1.6742); joint-l-upperlid z=1.6775; joint-l-lowerlid z=1.6542; helper-l/r-eye centroid z=1.6701, x=±0.0273. Socket centre z≈1.666. AND the eye x: helper/joint centroids are at x=±0.027, NOT the landmark ±0.049.
- **v11 (s04_fix11.py) — lid separation recentred to z=1.666** (zeroed the old 1.681 deltas in the S04 key, re-applied at 1.666), balls to (y=-0.153, z=1.666), irises to y=-0.1628, brows as single outline NGONs. Renders own-eyes: balls now at the right HEIGHT and in the openings, irises visible — BUT the balls bulge out as googly eyes at the OUTER corners, and the big almond opening sits MEDIAL to the ball. The ball is at the wrong x too.
- **diag13 — the slit centre from the S04 key itself.** Slit-centre verts (|dz|>2mm): mean x=±0.0450, z=1.6659, lid-plane y=-0.1460. That is MY separation (placed at the landmark x), not the natural opening. The v12 zoom pixel-estimate put the natural opening at x≈-0.025 — matching the helper/joint x=±0.027.
- **v12 (s04_fix12.py) — depth sign fixed AGAIN (balls y=-0.133, cap 2mm behind the lid plane y=-0.146; irises y=-0.1428), brows as FLAT ngons at a CONSTANT plane y.** Renders own-eyes: brows now CLEAN solid dark ribbons (the constant-plane ngon fixed the fragmentation — per-point nearest-vert depth was the twister). Eyes: balls mostly hidden behind the lids, small dark irises visible in the openings — but the ball still pokes out at the outer (temple) side as a small white sphere + dark dot, and the big almond opening sits medial to it. The lid separation + balls are on the TEMPLE (x=±0.049); the mesh's natural opening is at x=±0.028.
- **v13 (s04_fix13.py) — TRUE SOCKET.** Lid separation REDONE at the mesh's real eye centre (x=±0.028, z=1.666, rx 0.015, rz 0.009 — old deltas at x=±0.049 zeroed first). Balls to (x=±0.028, y=-0.1408, z=1.666) — depth from the lid plane measured AT the true eye (y=-0.1538; cap 2mm behind). Irises to y=-0.1506. Brows recentered over the true eyes (x_new = eye_cx + (x_old-brow_cx)*0.62, width 58mm→36mm) at a constant plane y=-0.1626. Renders own-eyes (s04v13_head_front_raw.png, s04v13_head_34_raw.png, s04v13_eye_zoom_raw.png):
  - **EYE ZOOM: REAL EYE.** Proper almond opening, upper + lower lids framing it, white eyeball visible through the opening, dark brown iris centred in it. The eye construction WORKS.
  - **FRONT: eyes read as eyes in their sockets, irises visible, brows clean dark ribbons over the eyes, nose + mouth read well, head smooth.** 3/4: eyes read naturally from the side too.
  - **REMAINING DEFECT — EYE SPAN TOO NARROW (close-set eyes).** Eyes at x=±0.028 = 56mm span; S01 MediaPipe target eye_span/face_w=0.621 → 92mm span (x=±0.046) on the 0.1483m face. Current 56/148 = 0.378. The eyes sit too close to the nose vs the 9 portraits. This is an S03 proportion gap: S03 reshaped the head (narrow/jaw) but NEVER moved the eye sockets to the photo's eye span / eye line. The landmark mapping (photo→mesh) assumed the sockets were already at the photo positions; they are not (22mm lateral, 15mm vertical off).

## S04 GATE — v13 (own-eyes, 21:46 CT Nov 12): CONSTRUCTION PASS, PROPORTION FLAG OPEN
- **PASS (eye construction):** lids separate into a real almond aperture on the measured lid-margin curve; eyeball spheres sit in the sockets behind the aperture (Kumo method); irises visible, dark, centred; brows are clean solid ribbons on the brow curve (constant-plane ngon); materials canonical (no more light-grey duplicates); mouth thin slit OK; nose good; head shape holds; no faceting.
- **OPEN (eye span — S03 follow-up, BLOCKING for likeness):** eye span 56mm vs 92mm target (eye_span/face_w 0.378 vs 0.621). The sockets must move outward to x=±0.046 and the eye line up to z≈1.681 to match the photo — a head reshape (S03 revision), NOT an S04 eye-construction fix. Moving the sockets is a warp of the eye region (nose bridge + temples); a naive translation distorts the lids, so it needs its own careful lane with a smooth falloff and a full-face re-gate. DO NOT just move the balls — the balls must stay in the sockets. S04's eye positions are re-derived after the S03 revision.
- **Also logged:** the landmark photo→mesh mapping (s04_landmarks.json curves_mesh) is systematically ~22mm narrow in x and ~15mm high in z vs the mesh's real sockets. Any future landmark-driven placement must be verified against the mesh's vertex groups (joint-l/r-eye, helper-l/r-eye, upper/lowerlid) FIRST, not trusted from the mapping. The S04 lid-separation / ball / iris / brow positions in the v13 blend are the MESH-truth positions (x=±0.028, z=1.666).
- **The face-cut (eye hole) approach is DEAD for this mesh** (v5–v8): the MPFB eye-region quads are irregular (2–19mm tall), so no face-selection criterion yields a clean almond hole — the membrane is not a cuttable band. The working construction is lid-separation + ball behind the aperture (no cut). Do not retry the cut.
- **Sign-convention rule (hard-won, twice):** forward = DECREASING y (face front y≈-0.15, head back y≈+0.1). A ball centre y MORE negative than the lid plane is IN FRONT of the face, not behind it. Verify every depth placement from a render, never from a docstring.
- **Brow construction rule:** flat outline NGON at a CONSTANT plane y (forehead y at the brow centre, -0.002 forward). Per-point surface sampling (min-y or nearest-vert) twists the ribbon into shards. Right brow = mirror of the clean LEFT curve.
- Blend: rig/quezada_s04_face.blend (SAVED v13, 21:46 CT). Renders: renders/s04v13_head_front_raw.png, renders/s04v13_head_34_raw.png, renders/s04v13_eye_zoom_raw.png. Scripts: scripts/s04_fix7.py … s04_fix13.py (v7–v13), scripts/s04_diag7.py … s04_diag13.py (diagnostics).

## NEXT STEPS (priority order)
1. **S03 REVISION — eye span + eye line (BLOCKING for likeness, before S05).** Warp the eye sockets outward to x=±0.046 (span 92mm, eye_span/face_w 0.621) and the eye line up to z≈1.681, smooth falloff, full-face re-gate (lids, nose bridge, temples, brows). Then re-derive S04 eye positions (lid separation, balls, irises, brows) at the new socket centres. This is a reshape lane, not a tweak — brief it with the diag12/diag13 numbers and the v13 blend as the starting point.
2. **S05 Dreads** (Led curve method, multi-layer, beaded rings, Shonzo HOOKS) — after the S03 revision, so the dreads hang over the FINAL eye positions.
3. S06 outfit → S07 tattoos/piercings → S08 toon shading → S09 rig → S10 pose proofs + stage to rig/quezada-blender. NO video. NO merge (owner judges first).
4. Do NOT touch ~/MEMORY.md (disputed).

## S03 REVISION — EYE SPAN + EYE LINE (this lane, 21:55 CT Nov 12) — GATE PASS
- **CORRECTION TO THE BRIEF (measured, not guessed):** the brief's "x=±0.046" is the
  OUTER CORNER, not the eye centre. Verified from raw landmarks in
  s04_landmarks.json: outer span 299.1px = ±46.0mm, inner dist 121.7px = ±18.7mm,
  eye centres (corner midpoints) L -30.6mm / R +33.2mm → ±0.032. The S01 ratio
  eye_span/face_w=0.621 is the OUTER span (299.1/482). Warping centres to ±0.046
  would have put inner corners 62mm apart vs the photo's 37mm — grotesquely
  wide-set. The v13 "mapping is wrong" conclusion was backwards: the mapping
  was right, the mesh was off.
- **Targets used:** centres (±0.032, z=1.676). Eye line z from photo left-eye
  frac 0.276 + nose/mouth anchor solve (nose tip 1.6297, mouth 1.5999) → range
  1.670–1.679; brief's 1.681 is the top of the range. Displacement at centre:
  dx=±0.004, dz=+0.010 — a gentle nudge, not the 18mm/15mm the brief implied.
- **Warp:** new shape key "S03_eye_span" (value 1.0), elliptical cosine falloff
  rx=0.050, rz=0.055 around each current centre (±0.028, 1.666), vector-sum of
  both eyes (dx cancels at the midline, dz adds). Deltas from the evaluated mix
  with S03+S04 ON (fix13 pattern — self-consistent, no double-count).
  2,681 verts moved; max |dx| 4.0mm, max dz 9.9mm.
- **Measured after warp (asserts all passed):** slit centres (±0.0316, 1.6749)
  vs target (±0.0320, 1.6760) — within 1.1mm. Span 63.2mm (photo 64mm;
  centre-span ratio 0.426 vs photo 0.431). Nose tip moved 0.9mm, mouth -0.4mm.
  Post-warp lid plane y=-0.1525 (socket moved as a patch); balls re-placed to
  (±0.032, -0.1395, 1.676), irises (±0.032, -0.1493, 1.676); brows recentered
  (plane y=-0.1626, z kept).
- **Gate own-eyes (s03rev_head_front_raw.png, s03rev_head_34_raw.png,
  s03rev_eye_zoom_raw.png): PASS.** Eyes wider apart — close-set look reduced,
  proportions now match the photo (eye centres at 0.30/0.70 across the face,
  same as the photo). No falloff distortion: nose bridge clean, temples clean,
  forehead smooth, no faceting. Eye zoom: real almond, white ball, dark brown
  iris centred, lids framing. 3/4: eyes read naturally, no bulging, brows clean.
- **Save point:** rig/quezada_s03rev_face.blend (2,320,588 B, 21:55 CT). The v13
  blend rig/quezada_s04_face.blend is UNTOUCHED as the fallback. Scripts:
  scripts/s03rev_diag.py, s03rev_diag2.py (diagnostics), scripts/s03rev_warp.py.
- **Known gaps (not S03's scope):** face still bald/grey (S05 dreads, S08 shading
  owed); no outfit/tattoos/rig yet.
- **NEXT: S05 Dreads** (Led curve method, multi-layer, beaded rings, Shonzo
  HOOKS) — over the FINAL eye positions (±0.032, 1.676). Then S06 outfit →
  S07 tattoos/piercings → S08 toon shading → S09 rig → S10 pose proofs +
  stage to rig/quezada-blender. NO video. NO merge (owner judges first).

## QUALITY LOOP — RUN 1 (15:52 CT Nov 12)
- **S04 v13 evaluated own-eyes (s04v13 renders + s03rev renders).** Eye construction PASS stands (almond aperture, iris centred, brows clean ribbons — confirmed own-eyes on the s03rev renders too).
- **Proportion flag CLOSED, not by an S04 redo:** the running S03 revision lane (52302191) measured the brief's ±0.046 as the OUTER corner, not the centre; centres now ±0.032, span 63.2mm vs photo 64mm, gate PASS own-eyes (confirmed: spacing reads natural, no falloff distortion). Minor watch items own-eyes: eyeball shows low-poly faceting in the eye zoom; brow ribbon reads angular at close zoom — S08 shading / later polish scope, not a redo trigger.
- Remaining gaps (bald/grey, S05 dreads, S08 shading, outfit/rig) are S05–S10 scope, already sequenced. NO new lane spawned. Tier: rig step, not a segment — eye construction at show level for the step; rig overall below the show floor until S05–S10 land.

## S05 DREADS (this lane, 21:59–22:06 CT Nov 12) — GATE PASS (v4)
- **v1 FAIL (own-eyes):** 11mm profile = fat pipes; 5-pt strands EXPLODED
  (eval bbox z->3.05, spikes above the head). diag2/diag3 root-caused it:
  the HOOK modifier on curves explodes the evaluated mesh (hook OFF =
  exact curve geometry). Shonzo's hooks apply to hair MESH, not curves.
  Also L/R naming was swapped (x multiplied by side).
- **v2 (rebuild from clean S03rev):** NO curve hooks (hooks go on the MESH
  at S09), profile 0.007 (14mm root dia), L/R naming fixed, roots deepened
  5mm. All 16 strands verified numerically (eval bbox within 15mm of
  control bbox). Gate own-eyes: dreads read as dreads, eyes visible, rings
  visible — but TWO defects: bald scalp between strands (back view) and a
  twist pinch on inner back strands (4-pt Bezier profile is squarish;
  tilt rotated it visibly). Eye zoom: REAL eye, dread hangs just lateral
  to the outer corner, iris NOT covered.
- **v3:** HairCap added (baked evaluated head mesh, cranium only, face
  front below hairline removed, scaled 3% proud, DreadHair mat) — the base
  layer from the multi-layer dread breakdown. Tilt -> 0 on all 74 points.
  Eyeballs/irises smooth-shaded (v2 zoom showed flat facets). Gate: cap
  covered the scalp BUT read as a faceted helmet (coarse cage, no subsurf)
  with a coarse zigzag hairline.
- **v4 (GATE PASS):** Subdiv_Cap L1 added. Back: smooth dark-brown crown
  mass, strands hanging over it, no bald scalp. Front: wavy hairline with
  a slight widow's-peak dip, eyes fully visible, front dreads at the outer
  eye corners, rings visible. 3/4: cap edge forms a small temple tab (reads
  as hair; noted minor). Eye zoom (v3): smooth white ball, dark iris
  centred, dread just lateral to the outer corner. Strands shoulder-length
  (tips z 1.31–1.48), no penetration, no explosion.
- **S05 GATE: PASS.** 16 dreads (8/side: A front-over-eye, B temple, C
  front-of-ear, D behind-ear, E/F/G back, H crown), HairCap + Subdiv_Cap,
  4 metal rings (A/C per side). Blend: rig/quezada_s05_dreads.blend
  (2,114,209 B). Renders: renders/s05v4_head_{front,34,back}_raw.png +
  s05v3_eye_zoom_raw.png. Scripts: s05_diag.py, s05_dreads.py (v1),
  s05_diag2.py, s05_diag3.py (hook root-cause), s05_dreads2.py (v2),
  s05_fix3.py (v3 cap+tilt+smooth), s05_fix4.py (v4 subsurf).
- **KNOWN MINORS (not blocking):** temple tab of the cap edge in 3/4;
  strands very straight/parallel (S09 motion adds life); rings on 4
  strands only. Hooks: NONE on curves — add them on the MESH at S09.
- **NEXT: S06 Outfit** (black graphic tee w/ occult eye print, strapped
  cargo pants, platform boots — separate mesh pieces, no baked clothing).

---

## S06 OUTFIT — GATE PASS (22:43 CT Nov 12)
- Build: tee + pants cut from the evaluated Human mesh (5% proud); sleeves = tapered cones on the measured arm axis; pockets + thigh straps; boots = sole + upper + shaft boxes/cylinders; occult eye print = PIL texture on a chest-conformed appliqué plane.
- Blend: rig/quezada_s06_outfit.blend (2,495,697 B, saved 22:27 CT; fixes saved over it through 22:43 CT). Renders: renders/s06v6_full_{front,34,back}_raw.png + s06v6_chest_zoom_raw.png (Workbench, 512px).
- DIAGNOSES (all measured, all fixed):
  - (a) EEVEE rendered everything white: diffuse_color feeds Workbench only, not EEVEE nodes. Fix: set every Principled BSDF Base Color from diffuse_color (s06_fix.py). EEVEE then OOM-killed the chest zoom (1.8GB free, another lane's Blender running) — switched to Workbench-only renders (fast, light); the print is proven in Workbench TEXTURE mode instead.
  - (b) Human mesh had ZERO material slots (S06R2 printed `Human material slots: []`) — body rendered default white/grey. Fix: Skin material (warm brown 0.32,0.20,0.13) appended as the Human's only slot (s06_fix2.py). NOTE: the Skin tone is a placeholder — refine vs his photo at S08.
  - (c) Tee rebuilt with a crew neck: the v1 scoop cut (z>1.36) was an 11cm-deep scoop reading as a women's off-shoulder top. Crew neck now: front z>1.44, back z>1.45 (s06_fix3.py). No recalc_face_normals on cut pieces (suspect on open shells; baked normals kept).
  - (d) Eye print UVs were set per-VERTEX; UV data is per-LOOP — texture tiled into a thin strip with 3 tiny eyes. Fix: per-loop UVs (s06_fix3.py). Print now ONE eye, correctly sized/placed on the chest (proven in the chest zoom).
  - (e) Tee material-slot bug: the rebuilt tee had mats ['Skin','TeeBlack'] with ALL 2050 faces on index 0 (Skin) — the baked mesh inherited the Human's Skin slot and the appended TeeBlack landed in slot 1. The torso rendered as bare skin. Fix: all Tee faces -> material_index 1 (s06_fix4.py). RULE: after baking from a mesh, check the face material_index histogram — never assume the appended material is slot 0.
  - (f) Pants read as a skirt: the subdivided MPFB base mesh carries a CROTCH MEMBRANE (96 faces in the evaluated Human, x~±0.035, z 0.35-0.80, normals pointing inward) hanging between the thighs; the pants cut inherited it and it rendered as a solid skirt front. Fix: deleted 250 membrane faces (|x|<0.06, 0.30<z<0.85) + 34 lower faces (|x|<0.12, z<0.35) (s06_fix5.py, s06_fix6.py). Pixel probe on the pants-only render: centre column = background (95,96,104) at z 0.15-0.7 — the gap is empty, two legs confirmed. The body's own membrane stays in the Human mesh (body geometry, not clothing).
  - (g) Grey vertical strips on the tee: NOT mesh defects. Tee-only render under FLAT light = uniformly black (strips gone); under STUDIO light they return (cavity on or off). They are the Workbench studio-light specular/shading bands on the smooth black surface. S08 toon shading replaces the preview lighting; no mesh fix needed.
- GATE (own-eyes, s06v6 renders): PASS. Black crew-neck tee + eye print (one eye, centred), short sleeves, cargo pants as TWO legs (gap empty, pixel-proven), pockets + thigh straps visible, platform boots (sole + upper + shaft). All separate pieces, no baked clothing. Skin showing between the pant legs is the body's inner thighs through the leg gap — correct, not penetration.
- KNOWN MINORS (not blocking): boots read as chunky black bricks (bevel 0.008 too small to soften the silhouette); sleeves read as puffy caps slightly off the shoulder; tee specular strips are a Workbench-lighting artefact (see (g)); Skin tone is a placeholder (refine vs photo at S08).
- Scripts: s06_diag.py, s06_texture.py (system PIL — Blender's Python has no PIL), s06_outfit.py, s06_render.py (EEVEE, OOM), s06_fix.py (BSDF colors + boot rebuild to the measured foot), s06_render2.py (Workbench + EEVEE zoom, OOM), s06_fix2.py (Skin slot + boot stretch), s06_render3.py, s06_fix3.py (crew neck + per-loop UVs), s06_render4.py, s06_diag2.py, s06_fix4.py (tee material_index), s06_render5.py, s06_diag3.py (isolated renders), s06_diag4.py, s06_diag5.py, s06_diag6.py, s06_fix5.py, s06_fix6.py, s06_diag7.py (tee lighting test + pants-only), s06_render6.py.
- Textures: textures/eye_print.png (PIL, 512px, white occult eye on transparent).
- NEXT: S07 tattoos/piercings. Read the refs FIRST for the finger symbols (never invent letters) + the neck tattoo pattern + the branch mark placement.

## S07 TATTOOS/PIERCINGS — REFS READ (22:47 CT Nov 12)
- Sheet design notes: "PIERCINGS: SEPTUM HOOP, LEFT NOSTRIL STUD. TATTOOS: CHEEK CRACK MARK, FULL NECK OCCULT/GEOMETRIC, FINGER SYMBOLS."
- Photo (real Quezada): neck = full dark blackwork geometric wrap, eye-like symbol at the throat centre; cheek crack = thin branching crack/twig under the LEFT eye (sheet front head study + LEFT SIDE profile both show it on the left cheek); septum hoop visible; finger symbols on the raised RIGHT hand: small hollow TRIANGLE outline on the index finger middle phalanx, a bold dark mark (U/bar shape) on the middle finger, a dark vertical rectangle on the ring finger. Exact letters NOT readable — reproduce those three SHAPES only, never invent letters. Left hand: no readable symbols — leave bare.
- S07 build plan: (1) neck tattoo = cylindrical band (own grid, exact UV control) around the neck z 1.37-1.48, PIL texture (dense dark geometric + eye at front centre), alpha over skin; (2) septum hoop = small torus in the sagittal plane under the nose tip; (3) left nostril stud = tiny sphere; (4) cheek crack = thin dark bevelled curve on the left cheek under the eye; (5) finger symbols = 3 tiny PIL-textured planes on the right hand (triangle / bold mark / rectangle).
- NEXT: run s07_diag.py (neck cross-sections, nose tip, left-cheek surface points, right-hand finger-group centroids), then build.

## S07 TATTOOS/PIERCINGS — GATE PASS (22:59 CT Nov 12)
- Refs read first (sheet + real photo): sheet notes "SEPTUM HOOP, LEFT NOSTRIL STUD / CHEEK CRACK MARK, FULL NECK OCCULT/GEOMETRIC, FINGER SYMBOLS". Photo: neck = dense blackwork wrap with eye at the throat; crack = branching twig under the LEFT eye; right hand = hollow TRIANGLE (index), bold dark U/bar mark (middle), dark vertical RECTANGLE (ring) — those three SHAPES reproduced, NO letters invented (exact letters unreadable); left hand bare (no readable symbols).
- Blend: rig/quezada_s07_tattoos.blend (2,526,586 B). Renders: renders/s07v8_head_{front,34}_raw.png + s07v8_neck_zoom_raw.png + s07v8_hand_zoom_raw.png (Workbench TEXTURE, 512px).
- Built: septum hoop (torus r 0.007/0.0015, sagittal plane, under the nose tip (0,-0.191,1.631)); left nostril stud (sphere r 0.0025 on the nostril wing); cheek crack (POLY Bezier, main stem + 2 branches, bevel 1.2mm, TattooInk); finger symbols (3 textured planes on the right hand's middle phalanges, dorsal side); neck tattoo = GEOMETRY (see below).
- NECK TATTOO — three failed constructions before the one that reads:
  - (a) Texture band on a tube (circular r=0.078, then elliptical, then surface-hugging min-radius): sank into the jaw/neck at the top rows (only the bottom showed), then the body-cut band (132 faces) rendered SKIN-coloured — the baked mesh inherited the Skin slot and the appended NeckTattooMat landed in slot 1 while all faces pointed at slot 0 (the SAME material_index bug as the S06 tee — RULE: check the face material_index histogram after every bake).
  - (b) Texture band with skin-background v2: Workbench TEXTURE mode IGNORES the alpha channel — the whole band rendered solid black (ink and transparent background are both black in RGB), then with a skin background it rendered as blocky brown patches (sRGB texture vs linear material colour mismatch + sparse 132-face band).
  - (c) FINAL (reads): GEOMETRY — 4 elliptical rings (tori, rx 0.080/ry 0.092, z 1.445/1.465/1.485/1.493) + 7 vertical bars (POLY curves, bevel 1.5mm, at 0/45/90/135/180/225/315deg; front 270deg left clear for the eye) + throat eye (almond outline curve + iris disc + pupil disc, front centre z 1.465) + 4 small triangles. All TattooInk. Wraps collar to chin, no bare neck, eye at the throat.
- FIXES along the way: cheek crack was built on the WRONG cheek (-X = character's right; sheet says LEFT) — mirrored to +X (s07_fix2.py); finger planes pushed 1.5mm out (were half-buried in the curved fingers).
- GATE (own-eyes, s07v8): PASS. Neck wrap reads (rings + bars + eye, collar to chin, wraps around the sides in 3/4); septum hoop reads (edge-on dash from the front, ring from the side); stud present (tiny, as it should be); crack on the LEFT cheek under the eye; finger symbols present on the right hand (subtle, shapes from the photo).
- KNOWN MINORS: throat-eye iris renders GREY in Workbench (specular on the flat disc — reads as an eye; S08 toon shading will make it dark); finger symbols subtle; rings lean slightly choker-like from dead front (the bars + eye + 3/4 wrap correct the read).
- Scripts: s07_diag.py (neck/nose/cheek/finger measurements — note: "joint-r-finger" groups are at -X = the character's RIGHT hand, since he faces -Y; the s06_diag "ARM R" label was the left arm, harmless, arms are symmetric), s07_textures.py + s07_textures2.py (system PIL), s07_tattoos.py, s07_fix.py (circular band), s07_fix2.py (mirror crack + min-radius band + finger push), s07_fix3.py (clamped radii), s07_fix4.py (elliptical band), s07_fix5.py (body-cut band), s07_fix6.py (material_index), s07_fix7.py (geometric tattoo), s07_fix8.py (4th ring + 3 bars), s07_render*.py.
- Textures: textures/neck_tattoo.png (v2, skin background — SUPERSEDED by the geometric tattoo, kept on file), textures/finger_{triangle,mark,rect}.png (v2, skin background — in use on the finger planes).
- NEXT: S08 toon shading + Solidify outline (Kumo cel finish). S09 rig. S10 pose proofs.

## S08 TOON SHADING + SOLIDIFY OUTLINE — GATE PASS (23:13 CT Nov 12)
- Blend: rig/quezada_s08_toon.blend. Renders: renders/s08v2_full_front_raw.png + s08v2_head_{front,34}_raw.png (Workbench, 512px) + renders/s08v3_head_front_eevee.png (EEVEE, 256px, Sun 3.0 + grey world) + renders/s08_diag_cel_sphere.png.
- OUTLINE (inverted hull, Kumo method): Solidify modifier on Human, Tee, CargoPants, Sleeve_L/R, BootUpper/Sole/Shaft L/R — thickness 0.008, offset 1.0, flip normals, material_offset -> the OutlineBlack slot (Human offset 1, Tee offset 2 — it has 2 slots). Reads as a dark rim around the whole silhouette in Workbench AND EEVEE. The dreads (curves) carry NO outline — Solidify doesn't apply to curves (noted, not blocking).
- CEL SHADING (EEVEE): ShaderToRGB + ColorRamp (CONSTANT, 3 steps: dark 0.55x / mid 1.0x / light 1.45x the base colour, stops at 0.0/0.4/0.7) inserted between the Principled BSDF and the Material Output for Skin, TeeBlack, CargoDark, DreadHair, BootBlack, SoleGrey. PROVEN: a test sphere with the Skin material renders as a flat warm-brown cel fill (s08_diag_cel_sphere.png); the EEVEE head renders as a flat warm-brown cel fill.
- TWO BUGS FOUND + FIXED (both were EEVEE-only, invisible in Workbench):
  - (a) TattooInk's Principled BSDF was the default WHITE (0.8) — S07 created it with diffuse_color only (Workbench reads diffuse_color; EEVEE reads the BSDF). The neck rings rendered WHITE in EEVEE v1. Fixed by syncing every material's BSDF Base Color from its diffuse_color (s08_fix.py — TattooInk was the only one out of sync; all others were already synced by s06_fix.py). RULE: any material created after s06_fix.py needs its BSDF set explicitly.
  - (b) The outline hull's backfaces were NOT culled in EEVEE (Workbench had show_backface_culling=True) — the dark hull covered the whole head and the EEVEE v1/v2 head rendered as a black silhouette. Fixed: OutlineBlack.use_backface_culling = True (s08_fix2.py). EEVEE v3 head reads (face, eyes, crack, tattoo, outline rim all visible).
- SKIN TONE refined vs his real photo: 7 samples from refs/quezada-photo-1.jpg average sRGB (158,105,88) -> linear (0.34,0.14,0.10). Placeholder (0.32,0.20,0.13) was too green (+18) and too blue (+12) in sRGB. Skin diffuse + BSDF set to the measured tone; cel ramp stops re-derived from the new base (s08_fix3.py). Finger-symbol textures regenerated with the matching sRGB background (158,105,88) so their patches blend with the skin (v2 used linear*255 = (82,51,33), which read darker).
- GATE (own-eyes, s08v2 Workbench + s08v3 EEVEE): PASS. Outline rims the whole figure; cel fill reads; skin is a deeper warm brown matching the photo; eyes/crack/tattoo/rings all still read.
- KNOWN MINORS / OWED: cel steps don't show as visible bands under frontal lighting (ramp thresholds 0.4/0.7 want a stronger key light / varied angles — tune in S10); dreads have no outline; the SDF face-shadow chain (Tammy method) is NOT implemented — owed, needs a light-direction driver, belongs with the S09 rig; hands read blocky in the full-body view (MPFB base hands, sparse — S09 must pose them, shape is the base mesh).
- Scripts: s08_toon.py, s08_render.py, s08_render_eevee.py (v1, world-only light — too flat), s08_render_eevee2.py (v2, +Sun 3.0), s08_fix.py (BSDF sync), s08_fix2.py (backface culling), s08_diag.py (node-tree print + cel sphere test), s08_render_eevee3.py (v3), s08_fix3.py (skin tone + ramp), s08_render2.py (v2 Workbench).
- NEXT: S09 rig (armature, IK, face controls). S10 pose proofs. Then stage to branch rig/quezada-blender (NO merge).

## S09 RIG — GATE PASS (23:51 CT Nov 12)
- Blend: rig/quezada_s09_rig.blend. Renders: renders/s09v4_full_front_raw.png + s09v4_head_front_raw.png (rest, clean) + renders/s09pose2_full_front_raw.png + s09pose2_head_34_raw.png (IK pose test).
- ARMATURE (RIG_Quezada, 86 bones): built from the MPFB joint-group centroids on the EVALUATED mesh (rest shape, shape keys applied). 76 deform + 10 controls. Hierarchy: pelvis -> spine-4 -> spine-3 -> spine-2 -> spine-1 -> neck -> head -> head-2; clavicle -> shoulder -> elbow -> hand -> fingers (5x4); pelvis -> upper-leg -> knee -> ankle -> foot-1 -> foot-2; head -> eyes/jaw/mouth/lids; spine-1 -> scapula. Rolls aligned so local Z points at the front (-Y). The joint groups were 8-vert LOCATOR cubes, NOT skinning weights (each joint group = 8 verts at w=1.0; "body"/"Left"/"Right" are region groups) — so the skinning had to be built, not inherited.
- SKINNING: proximity weights (distance-to-bone-segment falloff 1/(1+(d/r)^2), d<2.5r, normalised; per-bone radii from the edit bones) computed for the Human AND for every outfit piece with the SAME function, so the outfit deforms consistently with the body. Outfit pieces: Tee, Sleeve_L/R, CargoPants, pockets, 4 thigh straps, 6 boot pieces, EyePrint — each with an Armature modifier at the top of its stack (before its Solidify outline / Bevel).
- IK: 4 chains (arm elbow + leg knee, chain 2). Pole targets placed on each chain's NATURAL bend direction (the perpendicular offset of the elbow/knee from the chain axis, 0.30m out). Pole angles set EMPIRICALLY to 90deg for all four chains (a 12-angle search per chain, minimising the limb-region centroid displacement from the IK-muted reference). The analytic atan2 formula was wrong by ~120deg (the pole-angle convention differs from the assumed one) — the 90deg values are measured and work; the formula discrepancy is documented, not resolved.
- FACE CONTROLS: eye bones (joint-l/r-eye) drive the eyeball + iris objects (look control); CTRL_Brow_L/R bones drive the Brow meshes (raise/lower); jaw/mouth/upperlid/lowerlid bones deform the mesh (blink / mouth).
- BONE PARENTING (51 objects, via bpy.ops.object.parent_set(type='BONE', keep_transform=True) — transform error 0.0000m): eyeballs/irises -> eye bones; brows -> CTRL_Brow; septum/stud/crack -> head; neck tattoo (rings/bars/eye/triangles) -> neck; dreads + rings + HairCap -> head; finger symbols -> right-hand finger segment-2 bones.
- BUGS FOUND + FIXED (all in this step):
  - (a) Setting parent/parent_type/parent_bone via Python does NOT compute matrix_parent_inverse — every bone-parented object JUMPED by its bone's rest transform (eyeballs +2cm forward, neck rings +9.6cm up, HairCap +15.5cm up, brows to below the floor). Fixed by using the parent_set OPERATOR with keep_transform=True, after restoring each object's transform from the s08 blend. RULE: never set bone parenting by direct property assignment — use the operator.
  - (b) The Mask ("Hide helpers") and Subdiv modifiers were stored show_render=False in the s08 blend (the S07/S08 render scripts turned them on per-render, masking it) — my s09 render script did not, so the first renders were faceted with the joint cubes visible as glitchy blocks. Fixed by turning them ON in the blend. RULE: render scripts must enable the modifiers (or the blend must store them on).
  - (c) CTRL_Brow bones were built at (0,0,0) (the Brow meshes' object origins are at the world origin, not at the brows). Fixed by moving them to the brow meshes' world bbox centres from the s08 blend ((+/-0.033,-0.163,1.712)).
  - (d) The outfit weights v1/v2 used the Human's EVALUATED mesh with the Armature active (IK-deformed) and the outfit verts' LOCAL coordinates (the Sleeves/Boots/Pockets/Straps are offset objects) — max nearest-dist 72-205mm and wrong bones. Fixed in v4 by computing the same proximity function directly for the outfit verts in WORLD space.
  - (e) The IK pole angles twisted the legs ~90deg at rest, tearing the pants at the front thighs (the body rotated out from under the pelvis-anchored pants). Root cause: the pole targets were guessed (+Y/-Y) instead of placed on the natural bend direction, AND the pole-angle formula was wrong. Fixed by (i) placing the poles on the natural bend direction, (ii) the empirical 12-angle search -> 90deg for all four chains. The IK-mute test proved the IK was the cause (rest pose clean with IK muted, torn with IK on). The quaternion rot_diff measurement is UNRELIABLE (sign/double-cover artefacts — it reported 168deg for a symmetric 5deg arm) — trust the render, not the quaternion number.
- POSE TEST (s09_pose_test2.py, IK): right arm points forward (IK_Hand_R to (-0.30,-0.75,1.45)), left foot steps forward (IK_Foot_L to (0.22,-0.25,0.05)), head turns 20deg (FK), spine leans (FK). Renders: the arm reaches forward with the hand open, the leg steps, the head turns, the dreads + neck tattoo follow, the outfit follows with NO tearing. FK on an IK-controlled chain FIGHTS the solver (v1 test: the shoulder FK rotation was overridden and the pants tore) — pose the limbs via IK targets, the spine/head via FK.
- GATE (own-eyes, s09v4 rest + s09pose2): PASS. The rig animates: IK limbs + FK spine/head + face controls, outfit + face pieces + dreads follow, rest pose clean, no tearing.
- KNOWN MINORS / OWED: dread HOOKS (sway) not implemented — dreads are bone-parented to the head (rigid follow); the S05 note's hooks are an animation-phase item. SDF face shadow not implemented (from S08). Cel ramp thresholds (0.4/0.7) don't show visible bands under frontal lighting (tune in S10). Hands are blocky (MPFB base) — finger bones exist and pose, but the hand shape is the base mesh. The IK pole-angle analytic formula discrepancy is documented, not resolved (the 90deg values are empirical).
- Scripts: s09_diag.py, s09_centroids.py, s09_weights_diag.py, s09_rig.py, s09_render.py, s09_fix.py (parent inverse + pole angles, WRONG formula), s09_fix2.py (Mask/Subdiv on + brows), s09_fix3.py (operator re-parenting + pole-angle search, flawed metric), s09_fix4.py (poles on natural bend direction), s09_weights_outfit.py (v1, wrong), s09_weights_outfit2.py (v2, rest-pose source but local coords), s09_coord_diag.py, s09_weights_outfit3.py (v3, world-space nearest-vert), s09_weights_outfit4.py (v4, proximity function — FINAL), s09_pose_test.py (v1, FK on IK chains — WRONG method), s09_pose_test2.py (v2, IK — CORRECT), s09_diag2.py, s09_diag3.py, s09_pants_diag.py, s09_ik_mute_test.py, s09_ik_search.py, s09_ik_search2.py.
- NEXT: S10 pose proofs (point / turn / fight stance). Then stage to branch rig/quezada-blender (NO merge).

## S10 POSE PROOFS — GATE PASS (01:05 CT Nov 13)
- Blend: rig/quezada_s09_rig.blend (final, after the S10 revisions below).
  Renders: renders/s10v2_point_full_raw.png + s10v2_point_hand_raw.png,
  renders/s10v2_turn_full_raw.png, renders/s10v2_fight_full_raw.png.
- POINT — PASS: right arm extended forward (IK-bake to (-0.35,-0.90,1.50)),
  head turned toward the point, left foot stepped forward, pants intact,
  NO shoulder spike. The hand close-up shows the index extended and the
  middle/ring/pinky curled into the palm (a real point) — the -0.6 rad
  curl works now that the finger weights are fixed. (The hand close-up
  camera is mis-aimed — the hand sits at the frame's left edge — but the
  pose itself reads; re-aim the camera if the close-up is re-shot.)
- TURN — PASS: pelvis-only rotation (0.6 rad) turns the whole upper body
  as a rigid unit; the head counter-turns (-0.3) to the camera; the tee is
  INTACT. (Rotating the spine on top of the pelvis twisted the torso and
  tore the tee at the chest/shoulder in v2 — the fix is to NOT twist the
  spine for a turn; the clavicles follow the spine as children and must
  NOT be rotated separately either.)
- FIGHT STANCE — PASS (standing guard): arms up, elbows bent, hands near
  the chin; legs staggered (left forward, right back, both on the ground);
  spine leaning forward slightly; head up. The guard targets are UP near
  the chin (z~1.55) and CLOSE to the body (y~-0.35) — the v2 targets
  (z=1.40, y=-0.45) described a forward reach, not a guard, and the arms
  extended straight instead of bending.
- S10 REVISIONS (all in this step, all saved to rig/quezada_s09_rig.blend):
  - (a) ARM IK REMOVED (s10_armik_remove.py): the arm IK deformed the arm
    ~36mm at rest (best pole angle 90deg, still 36.3mm) and pulled a
    sleeve/tee vert out into a thin black spike at the shoulder (proven:
    the spike vanishes when the IK is muted; it is NOT in the base
    geometry and NOT the sleeve's outer ring). The leg IK is clean
    (1.4mm) and stays. The arms are FK. Posing uses an IK-BAKE helper
    (s10_poses2.py bake_arm_to): add a temporary IK, solve, bake the
    solution into the shoulder/elbow FK rotations via the evaluated
    matrices (M_basis = M_rest_rel^-1 @ M_parent_eval^-1 @ M_eval),
    delete the IK. The bake is PROVEN: the hand lands EXACTLY at the
    target (s10_two_arm_test.py: hand L (0.30,-0.45,1.40), hand R
    (-0.30,-0.45,1.35), both exact, and the second bake does not disturb
    the first). NOTE: Bone.select does not exist in Blender 5.2 — do not
    use bpy.ops.pose.visual_transform_apply with bone selection; use the
    matrix bake instead. NOTE: clear_pose() must reset rotation_mode to
    XYZ AND rotation_quaternion to identity — setting rotation_euler
    alone does NOT reset a bone left in QUATERNION mode by a bake, which
    contaminated poses across the script.
  - (b) SLEEVE OUTER RING REBUILT (s10_sleeve_fix.py): the short sleeves'
    outer rings were jagged (radius spread 0.0455–0.1320 — one vert stuck
    out as the spike). Rebuilt as planar circles (r=0.0758) perpendicular
    to the arm axis. (The spike persisted after this — it was the arm IK,
    not the ring — but the rings are now clean.)
  - (c) FINGER WEIGHTS (s10_finger_weights.py): the finger bones had
    (almost) NO weights (39 verts on one thumb segment, 0 everywhere
    else), so rotating them did nothing. Root cause: the S09 proximity
    weights were computed from the BASE mesh vert positions against the
    EVALUATED (shape-keyed) bone segments; the shape keys moved the hand
    ~10cm, so no base vert fell within the fingers' 0.015m radius.
    Fixed by recomputing from the EVALUATED (shape-keyed, all modifiers
    disabled) vert positions. CAUGHT + FIXED A BAD RUN: the first attempt
    left the Subdiv on, so the evaluated mesh had 107,028 verts (not
    19,158) and the weights landed on the wrong indices — restored from
    rig/quezada_s09_rig.blend1 and redid it with ALL modifiers disabled
    (evaluated == base == 19,158 verts, asserted). 3,416 verts got finger
    weights. RULE: when getting evaluated positions for weight work,
    disable ALL modifiers and ASSERT the vert count matches the base mesh.
  - (d) FULL REWEIGHT (s10_reweight.py): recomputed ALL 76 deform-bone
    weights from the evaluated positions (same proximity function +
    radii as S09), 19,124/19,158 verts weighted. This fixed the arm
    weights (the forearm vert is now 0.833 elbow / 0.167 shoulder, so
    the elbow bends). Backup: rig/quezada_s09_rig.pre_reweight.blend.
    The Armature modifier is confirmed using vertex groups
    (use_vertex_groups=True, use_bone_envelopes=False).
  - (e) POSE FIXES: the fight-stance hand X signs (left hand +X, right
    hand -X — the v1 bug crossed the arms); the pelvis-lowering crouch
    DROPPED (the pelvis location did not lower the body in the v2
    attempts, and the wide stagger tore the pants — the crouch needs
    the pelvis-location axis verified in isolation, follow-up); the
    guard targets raised to chin height; the turn uses pelvis-only
    rotation (no spine twist).
- GATE (own-eyes, s10v2 renders): PASS. The rig animates: point, turn,
  and guard all pose cleanly, the outfit follows, the face/dreads/tattoo
  follow, no tearing, no spike in the rest pose.
- KNOWN MINORS / OWED (carried forward): small black points remain at the
  sleeve's outer top edge in the fight/turn renders (minor — the sleeve's
  outer ring edge, not the IK spike); the small crotch gap in the pants
  (from S08); the hand close-up camera is mis-aimed (hand at the frame's
  left edge); the crouch (pelvis-lowering) needs the pelvis-location axis
  verified in isolation; cel ramp thresholds (0.4/0.7) don't show visible
  bands under frontal lighting; SDF face shadow not implemented; dread
  hooks (sway) not implemented — dreads are bone-parented to the head
  (rigid follow); hands are blocky (MPFB base) though the fingers now
  curl; boots read as chunky black bricks; sleeves read as puffy caps
  slightly off the shoulder; throat-eye iris renders grey in Workbench;
  finger symbols subtle; neck rings lean slightly choker-like from dead
  front. The arm IK is FK-only now (the leg IK stays); re-adding arm IK
  needs a proper pole-angle solve (the analytic atan2 formula was wrong
  by ~120deg; 90deg was empirical).
- Scripts (S10): s10_poses.py (v1, superseded), s10_poses2.py (v2, FINAL),
  s10_spike_diag.py, s10_spike_diag2.py, s10_spike_diag3.py,
  s10_spike_verts.py (unreliable — evaluated-mesh index mapping),
  s10_sleeve_diag.py, s10_sleeve_fix.py, s10_shoulder.py,
  s10_ik_mute_test.py (in S09), s10_finger_diag.py, s10_finger_weights.py,
  s10_reweight.py, s10_armik_remove.py, s10_armature_diag.py,
  s10_fight_dbg.py, s10_two_arm_test.py.
- NEXT: stage to branch rig/quezada-blender (NO merge — owner judges first).
