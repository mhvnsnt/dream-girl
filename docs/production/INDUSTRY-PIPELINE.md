# INDUSTRY PIPELINE — Dream Girl Working Pipeline

**Status:** working pipeline, staged 2026-11-12 by the industry-standard pull-in lane.
**Rule of this doc:** every item lists what it is, how it is used, the FREE equivalent
wired up (never a purchase list), the DEMO that proves it works on a Dream Girl
character, and where it plugs into the show. No item is listed without a demo or a
demo spec. No fix is claimed without an own-eyes check — see the verdicts inline.

**Direction (owner 08:53 CT Nov 12):** the research serves SMOOTH, REALISTIC,
HIGH-DPS movement. Each item is tagged **MOVEMENT** (serves the motion) or **LOOK**
(serves the look, not the motion) or **BOTH**. Demos show MOVEMENT, not just stills.

**Standing rules:** no interpolation / no RIFE (tweening only — Arc-confirmed, see
§2); licence never gates a pull-in — licence + source are logged honestly next to
every item; no hand-built substitutes passed off as the real thing; if the real
source cannot supply a piece, the gap is logged as a gap.

---

## 0. Pipeline at a glance

| Stage | Industry source | Free stack wired up | Demo |
|---|---|---|---|
| Pre-production | Arc System Works / BlazBlue 5-stage | e-konte + style frame + gated stages (§8) | `PREPRODUCTION-PIPELINE.md` |
| 2D drawing | OpenToonz / Tahoma2D / Krita / Grease Pencil | toolchain (see §1) | Arc clip (Grease Pencil overlay layer) |
| 3D + cel shading | Arc System Works (UE3) / Mononoke Toon Shader | Blender 5.2 + EL4CTEO toon_setup | `demo_arc_tammy.mp4` |
| Effects | ufotable breathing layers / Nakamura impact | Blender particles + Grease Pencil FX | layered Stand effect (spec §4) |
| Compositing | ufotable glow / satsuei | Natron + Blender comp + Resolve Fusion | glow demo (partial — see §5) |
| Mocap | MediaPipe / FreeMoCap / Mixamo | MediaPipe Pose + FreeMoCap addon + Mixamo library | `demo/industry-pullin/demo_mocap_scarlett_front.mp4` + jump report (§13) |
| Roto | RVM / SAM 2 / Blender / Natron | RVM + SAM 2 + Blender MCE + Natron Roto | spec §7 |
| Mapping | Mononoke 2.5D / matte projection | Blender UV Project + fSpy | Tammy's Room (spec §6) |

---

## 1. 2D animation software (free / open-source, industry-standard)

| Tool | What it is | Licence / source | Dream Girl use | Demo / status |
|---|---|---|---|---|
| **OpenToonz** | Studio Ghibli's tool (Toonz, open-sourced with Ghibli's help). Digital ink & paint, scanning, compositing. | BSD-3 / opentoonz.github.io | 2D ink & paint; the Mononoke→Spirited Away digital-paint lineage. | BLOCKED on this VM (no /dev/fuse) — role carried by Tahoma2D. |
| **Tahoma2D** | OpenToonz fork, maintained, easier install. | GPL / tahoma2d.org | Carries the OpenToonz role in the toolchain (v1.6.3). | In toolchain. |
| **Krita 6.0.4** | Digital painting + animation (timeline, onion skin). | GPL / krita.org | Painted keyframes, watercolor/paint layers, perspective assistants (vanishing-point guides), Xerox-style pencil brushes, EbSynth keyframes. | In toolchain. |
| **Blender Grease Pencil** | 2D drawing inside 3D (strokes as 3D objects). | GPL / blender.org | Sketchbook language, Xerox line quality (unsmoothed strokes + line-boil noise), rain overlay plane, 2D faces on 3D rigs (Orange close-ups). | Arc clip + gemstone demo. |
| **Natron 2.5.0** | Node compositing (After Effects equivalent). | GPL / natron.fr | Satsuei: layer BG/FG/characters/effects/lighting, color grade. | Recipes in §5. |
| TVPaint / Toon Boom Harmony / Clip Studio Paint | Paid industry 2D tools (refs only). | Commercial | NOT purchased. Free equivalents above wired up instead. | — |

## 2. Arc System Works — the cel-shading + limited-animation standard

Source: GDC 2015, Junya C. Motomura, "Guilty Gear Xrd's Art Style: The X Factor
Between 2D and 3D" (https://youtu.be/yhGjCzxJV3E; slides ggxrd.com — fetch FAILED
from this VM, flag for browser lane); NewFramePlus "The Animation of Guilty Gear
Xrd & Dragon Ball FighterZ" (https://www.youtube.com/watch?v=kZsboyfs-L4);
4Gamer design docs (archive.org, "Five Guilty Gear Design + Graphics Documents").

| Technique | What it is | Free equivalent wired up | Demo | Serves |
|---|---|---|---|---|
| Kill everything 3D | 3D models made to look like hi-res 2D sprites; limited animation; character-specific lighting; hand-keyed cutscenes/close-ups. UE3 origin. | Blender EEVEE + EL4CTEO toon_setup + Shader-to-RGB bands | Arc Tammy clip | LOOK + MOVEMENT |
| Character-specific lighting | Cel shading customizable per feature per character; per-character vector light, NO global lighting (Xrd). | Per-material Shader-to-RGB bands + per-character sun rig | Arc clip (key NPR_Key) | LOOK |
| Handcrafted face normals | Hand-edited normals = clean anime look; unedited = artifacts. Face normals spherized; non-unit normals banned during editing. | Data Transfer from head/hair normal proxies (in Tammy rig) | Arc clip (hair proxy applied; head proxy applied in run 2) | LOOK |
| Vertex data + vertex colors | Shading thresholds via vertex colors (occlusion representation); threshold texture ~70% of the work; models texture-independent, hold up in extreme close-ups. | `DG_Threshold` color attribute: face 0.35 / default 0.5 / hair 0.7 | Arc clip (3,293 face verts painted via 'head' group) | LOOK |
| Limited animation | ~12 keyframes/sec; each pose a still drawing. | Key-every-frame workflow (§2.1) | Arc clip | MOVEMENT |
| Removed extrapolation | NO computer interpolation between key poses. EVERY displayed frame is a deliberately posed keyframe. Same as our no-RIFE rule, now Arc-confirmed. | F-curves CONSTANT; a key on every frame | Arc clip (48f, all CONSTANT) | MOVEMENT |
| UV inner/outer lines | Outer lines = inverted hull. Inner lines = B&W lineart texture multiplied over base color; UVs split at every color/line change, repositioned to OVERLAP black = line width; every inner line perfectly HORIZONTAL or VERTICAL in UV space (never diagonal — no antialiasing, "infinite texture resolution"); two UV sets; 3 textures/char (1×2K + 2×1K). | Blender: second UV map + lineart Image Texture multiply + UV straighten/axis-align | Spec — second-UV demo on Tammy body (not yet built) | LOOK |
| 3D camera cutaways | Full camera control for specials/finishers; camera moves but it looks 2D until the camera starts doing things. Dust Attacks + specials switch to 3D view. | Blender camera, keyed per frame (LINEAR = deliberate smooth move, not pose interpolation) | Arc clip f33–48 orbit | MOVEMENT |
| Swappable parts + scale animation | Parts swapped instead of morphing; scale animation; 400–600 bones/char; ~40,000 tris. | Rig CTRL_face swaps (mouth/eyes/brows 0/1/2); scale keys on bones | Arc clip (blink via CTRL_face) | MOVEMENT |
| Backgrounds 360° + mesh smoke | BG objects modeled 360° (camera orbits); smoke/effects as meshes; VFX as sequences of distinct meshes; hit effects 2D. | Blender BG geometry + mesh effects + Grease Pencil hit FX | Spec §4/§6 | BOTH |

### 2.1 Removed extrapolation — the workflow

1. Animator poses frame 1, frame 2, frame 3… by hand. 2. Every frame gets a key.
3. F-curve interpolation = CONSTANT (stepped). 4. The engine NEVER invents a pose.
In Blender 5.2 the action API is layered: fcurves live at
`action.layers[].strips[].channelbag.fcurves` (see `demo/build_arc_demo.py`
`iter_fcurves()`). In UE: anim sequences with stepped keys. Tweening (our rule) =
the animator's hand-made inbetweens; interpolation (banned) = the computer
inventing poses.

### 2.2 Unreal Engine wiring

- **Base: NightSkyEngine** (mhvnsnt/NightSkyEngine, public, 889 MB) — "a fighting
  game framework written in Unreal Engine." `NightSkyEngine.uproject`, Content,
  Source, Config, Plugins. THE UE base.
- **Reference: Lyra** (Epic UE5 starter, 1.57 GB) — reference only, do not clone full.
- **Study: SchwarzerblitzEngine** (mhvnsnt, 233 MB) — CORRECTION: NOT a UE engine.
  Vendors SFML-2.3.2 + Irrlicht; a C++ 3D fighting engine. Study reference only.
- **UE cannot run on this VM** (no GPU, disk). The wiring is a UE Python script
  (`demo/build_arc_cel_material.py`) that runs in the UE Editor only: builds the
  Arc cel material (vertex-color threshold, base+tint texture params, stepped
  lighting via Custom HLSL, inverted-hull outline material). Honest limit, logged.
- The Blender equivalent (this pipeline) is the working proof until a UE machine
  runs the script.

## 3. Studio Orange — the 3D-that-reads-2D standard

Source: "How Studio Orange Cheats 3D to Look Like 2D Anime" (W117QR-9OHc, Class
Creatives + Hobbes Sakuga).

| Technique | What it is | Free equivalent wired up | Demo | Serves |
|---|---|---|---|---|
| Frame-rate cheats (stepped rates) | Different rates per element in one cut. | Key-every-frame + per-element rate map (§2.1, §9) | Arc clip | MOVEMENT |
| Camera-O-Matic | Algorithmic camera matched to 2D angles. | Blender camera + layout previz (3D layout as camera reference) | Arc clip cutaway | MOVEMENT |
| Shape keys | Expression/mouth/eye swaps. | Rig CTRL_face + shape keys | Arc clip blink | MOVEMENT |
| Face light maps | Per-face painted light/shadow guides. | DG_Threshold vertex-color layer | Arc clip | LOOK |
| Normals pushed for flat light | Normals edited for flat cel light. | Normal proxies + Data Transfer | Arc clip | LOOK |
| Facial mocap library | Face capture reused per shot. | MediaPipe Face Mesh 468 + FreeMoCap | measurements.json | MOVEMENT |
| 2D faces on close-ups | Close-ups are actually 2D drawings. | Grease Pencil face layer on 3D rig | Spec (Arc clip face close-up) | LOOK |
| Gemstone hair (V-Ray) | Land of the Lustrous gem hair via sim + V-Ray. | Cycles multi-Glass RGB-split dispersion, IOR 2.41; anime gem Shader-to-RGB + KiraPaint gloss | Gemstone demo (§5 verdicts) | LOOK |
| Hair Farm / TyFlow (paid, 3ds Max) | Hair + particle sims. | Blender curves hair + physics; Geometry Nodes particles | Tammy hair in rig | MOVEMENT |
| Godzilla layering | Layering method (Singular Point). | OPEN GAP — exact layering steps not yet extracted. Logged, not invented. | — | — |
| SDF shadows | Signed-distance-field soft shadows. | PARTIAL — Blender contact shadows + AO; UE/Godot SDF method research owed. | — | LOOK |

## 4. Demon Slayer / ufotable — layered effects + invisible CG

Source: ufotable (Hikaru Kondo, dir. Haruo Sotozaki); Ep 19 Hinokami Kagura;
Mugen Train; Damon Billiot breakdown (Facebook reel 25101952022776375); Canipa Effect.

| Technique | What it is | Free equivalent wired up | Demo | Serves |
|---|---|---|---|---|
| Invisible CG | Tech supports the hand-drawn look, never replaces it. | Blender EEVEE toon + Grease Pencil over 3D previz | Arc clip | LOOK |
| 3D previz → hand-drawn keys | Rough 3D BG + rig first, then hand-drawn keys over the CG layout. | Blender layout previz + Grease Pencil keys | Arc clip (layout = rig + camera) | BOTH |
| 360° camera spin (Ep 19) | Continuous camera orbit, impossible by hand. | Blender camera orbit (Arc cutaway method) | Arc clip f33–48 | MOVEMENT |
| Breathing effects (layered) | Layered translucent vector shapes (water: bubbles/spume; flame: digital fire + hand-drawn swirls + heat distortion); trails follow the sword arc EXACTLY; effects are CHOREOGRAPHED, not overlays; effects team = equal to character animation. | Blender: Grease Pencil effect shapes + particle embers + additive glow layers, keyed to the swing | Spec — layered Stand effect (Quezada blue+red) / Ozzie transformation | BOTH |
| Parallax lighting | Light sources shift as the camera pans through 3D space layered on 2D art. | Blender 3D lights + 2D layers | Spec | LOOK |
| Ufotable glow | Light FX + particles + color grade layered over 2D; each element on its own layer WITHOUT gradients; DOF, motion blur, tracked textures; god rays; environmental layering (FG grass / mid characters / BG mountain / haze, separate parallax). | Natron/Blender comp layers; EEVEE lights | Glow demo (PARTIAL — halo missing, §5) | LOOK |
| On-ones action | Key moments animated on ones (24fps); one-two pattern = rapid impact frames + brief pauses; genga with overflow margins. | Key-every-frame + broken-rhythm map (§9) | Arc clip | MOVEMENT |
| Kakani / CACANi (auto-inbetweening) | NTU Singapore; detects feature points, auto-draws + colors inbetweens; exports to After Effects. PAID (commercial, Windows-only). | Blender Grease Pencil interpolate + hand-keyed tweening. No free Kakani exists — logged honestly. | — | MOVEMENT |
| RETAS (CELSYS, 80%+ JP market) | Key animation + inbetweening + compositing suite. PAID. | OpenToonz/Tahoma2D + Krita + Blender + Natron. | — | BOTH |
| Maya (ufotable custom Python pipelines) | 3D layout + CG integration. PAID. | Blender (same role, Python API). | Arc clip | BOTH |

## 5. Compositing / satsuei + gemstone + self-illumination

| Tool / technique | What it is | Free equivalent wired up | Demo / verdict | Serves |
|---|---|---|---|---|
| After Effects (paid ref) | Industry compositing. | Natron 2.5.0 + Resolve Fusion (free) + Blender compositor. | Recipes below. | LOOK |
| Satsuei layering | BG / FG / characters / effects / lighting layered + graded. | Natron node recipes: BG plate → character → FX → light grade → grain. | Spec — satsuei comp of Arc clip frames. | LOOK |
| V-Ray gemstone (paid ref) | Land of the Lustrous gem hair: IOR 2.417 diamond, dispersion via Abbe number, fog/absorption, high refraction depth, separate refraction AOVs. | Cycles multi-Glass RGB-split dispersion fake, IOR 2.41, high transmission bounces, area lights + HDRI; Blender 5.3 alpha adds native Principled dispersion (toolchain is 5.2). | `demo_gem_cycles_diamond.png` — PARTIAL PASS (material works; shape is a placeholder icosphere, not a brilliant cut; noisy at 32 samples, no denoise). | LOOK |
| Anime gem (KiraPaint) | Crushed-diamond gloss, Shader-to-RGB bands. | Shader-to-RGB bands + gloss pass. | `demo_gem_anime.png` — FAIL (reads as gray rock; needs the gloss pass: bright specular bands, colored rim). Studio Orange lane: do NOT take as done. | LOOK |
| Self-illumination (Stand glow) | Emission >1 + bloom/glare; keyframed Emission Strength for pulses. Quezada Stand glow method. | Emission shader + EEVEE Bloom (compositor node in 5.2) / Glare. | `demo_stand_glow.png` — FAIL (white blown-out disc, no halo — Bloom moved to compositor, API gapped). OPEN: compositor Bloom node once 5.2 API is probed, OR halo sprite (additive radial-gradient plane, doable now). | LOOK |
| EL4CTEO toon_setup | Real pulled-in Blender toon tool (MIT, blender-skills). Bands + rim + outline. | Itself — `pull/blender-skills/skills/blender-stylized-npr/scripts/toon_setup.py`. | `demo_toon_el4cteo.png` — PARTIAL PASS (2-band cel works; outline not visible at this framing). `dg_gemstone_toon_demo.blend`. | LOOK |
| Substance Painter 12.2 (paid ref, $24.99/mo or $199.99 Steam) | Texturing: smart materials, curvature/AO auto-wear masks. | Material Maker 1.8 (MIT, pulled in) + ArmorPaint 1.0 (zlib source, pulled in) + Blender Texture Paint. GAP: smart materials have NO full free equivalent — logged. | Clones in `pull/`. | LOOK |
| Cinema 4D Sketch and Toon (paid ref) | Toon shading + outlines. | Blender Shader-to-RGB + ColorRamp (2-band 0.42; 4-band 0/0.20/0.42/0.67) + EL4CTEO toon_setup + Data Transfer custom normals. | Arc clip + toon sphere. | LOOK |

### 5.1 Blender 5.2 API gaps (logged for the compositing lane — do not re-add blindly)

- Compositor is group-based (`scene.compositing_node_group`); Composite/MixRGB/
  Glare node types are undefined under old names; tree interface API differs from
  4.x (no `.outputs` on CompositorNodeTree). Glare settings are socket inputs.
- `scene.eevee.use_bloom` REMOVED — Bloom is a compositor node now.
- Engine id is `BLENDER_EEVEE` (not `BLENDER_EEVEE_NEXT`).
- `add_mesh_extra_objects` NOT in this build (no brilliant-cut gem primitive).
- Actions are LAYERED (`action.layers[].strips[].channelbag.fcurves`).
- Full 4-render gemstone run OOM-killed at 6 GB; split Cycles and EEVEE renders
  into separate processes on this VM.

## 6. Camera mapping / projection mapping (Mononoke 2.5D)

Source: Mononoke moving-over-a-hill shot (3D mapping of a hand-painted BG in
physical 3D space); texture-mapping hand-drawn images onto 3D surfaces; matte
painting history (Norman Dawn 1907 glass panels; Chris Evans, Young Sherlock
Holmes 1985; Softimage camera projection).

| Technique | What it is | Free equivalent wired up | Demo | Serves |
|---|---|---|---|---|
| Camera projection (2.5D) | 2D painting separated into layers by distance, each projected on a flat card / simple model at the correct distance; real parallax from a moving camera; rendering is fast (images on cards, no CG lighting). | Blender UV Project modifier (slide projector; up to 10 projectors; camera projector follows perspective). LIMIT: verts behind camera map wrong — subdivide (Simple, ~level 6) + fix aspect ratio. | Spec — Tammy's Room (§6.1) | BOTH |
| Camera matching | Recreate camera angle + focal length from a photo/concept via vanishing points. | fSpy (free, open-source) + Blender fSpy addon (one-click import). LIMIT: stills only; needs 2 sets of parallel lines; no lens-distortion output. | — | LOOK |
| Photogrammetry (geographical mapping) | Real areas scanned into 3D, then painted over. | Meshroom (free) + Blender Photogrammetry Importer. | — | LOOK |
| Nuke Project3D / CameraTracker (paid ref) | Industry projection + matchmoving. | Blender UV Project + fSpy (above). | — | BOTH |

### 6.1 Dream Girl areas to map (owner-named + canon)

1. **Tammy's Room** — FIRST map. Diary-world anchor, intimate, 1-point
   perspective, pink/B&W. Demo: 2D-painted room BG projected onto simple 3D
   geometry (walls/floor/bed as cards), camera move showing real parallax while
   reading as 2D.
2. **The Skate Park** — Montray's ground, open 2-point space, camera orbits.
3. **The School** — hallways/classrooms, 1-point corridors, crowd layers.
4. **The Forest** — Mononoke parallel: FG grass / mid trees / BG mountain / haze.
5. **The Diary World** — the pink/B&W manga world itself, the show's home base
   (multiplane + projection).

## 7. Rotoscoping — free / local / NO credits, NO daily caps (hard constraint)

| Tool | What it is | Licence | DG use | Status |
|---|---|---|---|---|
| Blender Movie Clip Editor | Masking + planar tracking + node compositor. | GPL, in toolchain | Roto a character from live reference; mask out of BG; body-replacement reference. | Wired up. |
| Natron Roto node | Manual spline roto. | GPL, in toolchain | Hand roto where AI fails (hair, motion blur, low contrast). | Wired up. |
| **Robust Video Matting (RVM)** | Recurrent NN, temporal memory: continuous alpha (real hair transparency), no flicker. Real-time on GPU; CPU slower. Models: mobilenetv3 ~14 MB / resnet50 ~100 MB. `pip install robust-video-matting` or ONNX (no PyTorch needed). | GPL-3.0, PeterL1n/RobustVideoMatting | Matte a person out of live-action reference (Bebop/Bruce Lee use case); body replacement; fake green screen; RGBA cutout over DG BG. | To pull: clone + venv install (not yet done). |
| SAM 2 / SAM 3 (Meta) | Real-time video segmentation (44 fps); SAM 3 = prompt-based, video tracking. Masks ANY object (not just people). | Apache 2.0 | Mask props/objects RVM cannot do; track a mask across a clip. | To pull. |
| EbSynth | Paint ONE keyframe, texture synthesis (PatchMatch, NOT neural) propagates it across the video. Free core: all functions, 720p MP4, no time limits. Pro $20/mo = 4K + PNG. | Public-domain source (GitHub) | Style-transfer rotoscoping: paint one DG-style keyframe over live reference, propagate. LIMIT: 720p export cap on free (NOT a credit cap — qualifies); mismatched keyframes = rippling artifacts. | To pull. |
| MODNet | Single-image portrait matting. | — | SUPERSEDED by RVM for video (no temporal stability). | Noted only. |
| DaVinci Resolve Magic Mask | CORRECTION: Studio-only ($295 one-time). Free version does NOT include it. Do NOT wire as free. Free Resolve path = Fusion page (masks, planar tracking, keying). KVN Rotoscope free tier = 8 renders/30 days — CREDIT-LIMITED, REJECTED. | Commercial | Fusion page only. | Corrected. |

**DG roto pipeline:** live reference video → RVM (person) or SAM 2 (any object)
→ mask → Blender MCE / Natron (refine, track) → Grease Pencil over the matte
(draw the DG character ON the reference motion — the Bebop method) → EbSynth
(optional: propagate a painted DG keyframe). Demo spec: rotoscope a live-action
punch (Bruce Lee style) into a DG character move.

## 8. Pre-production (Arc standard) — see PREPRODUCTION-PIPELINE.md

BlazBlue 5-stage character pipeline (2D concepts first, every pose drawn by hand;
~1,000 frames/character; konte with per-frame notes) + style frame locked in
pre-production (shadow steps, outline thickness, rim, materials) + gated stages.
DG audit + closure plan + gate rule live in `docs/production/PREPRODUCTION-PIPELINE.md`.

## 9. Action rhythm, perspective, and the universe languages

### 9.1 Broken rhythm — the action timing that makes impact land (MOVEMENT)

The formal name is **framerate modulation** (Wave Motion Cannon): changes in the
rate of drawings per second INSIDE a single uninterrupted cut. The **3-hit action
beat**: anticipation pose (hold) → fast in-between/smear (on ones) → impact frame
+ hold on the connect. Contrast of short, sharp motion and long holds = snappy.
Different elements at different rates (fire moves at a different rate than
characters) draws the eye. **Dramatic pauses** (Noh/Kabuki root): stillness
amplifies tension — a punch hits harder after a half-second of silence. **Impact
frame** = one drawing emphasized through DURATION (contact held multiple frames,
+ speed lines / screen shake). **Reaction hold** = camera stays on the victim's
expression for seconds. **Ma** (negative space/pause) + **Kime** (martial-arts
decisive moment: sharp stop + freeze at the endpoint).
**Yutaka Nakamura (Bones, "Yutapon"):** geometric cubical debris ("Yutapon
cubes"), black-and-white impact frames at peak force, multi-axis camera rotations
following momentum, off-model drawings at high speed, smeared limbs. Every fight
= anticipation → contact → reaction → emotional punctuation. Impact frames are
planned EARLY in pre-production as narrative beats.
**Rotation (Boochie's robe):** cloth follow-through — robe LAGS 2–3 frames behind
the body, overshoots, settles (the broken rhythm IN the cloth); Nakamura
multi-axis camera rotations; body snaps, cloth lags, hair settles last.
**Demo:** the Arc clip's timing map IS the broken-rhythm beat in miniature —
hold f1–12 → slow turn f13–20 (twos) → SNAP f21–24 (ones) → IMPACT HOLD f25–36
→ return f37–48. Full action-beat demo spec (punch + impact frame + Yutapon
cubes + robe rotation) — not yet built.

### 9.2 Perspective — the standing quality bar (BOTH)

**Rule: NO bad or amateur perspective in any Dream Girl frame.** The #1 amateur
mistake = character in a different perspective than the background (horizon lines
don't match). **One horizon line per shot, shared by BG + character + props.**
Types: isometric (no VPs, long pans); 1-point (tunnels, corridors, head-on);
2-point (building corners, two faces); 3-point worm's eye (third VP above —
towering) / bird's eye (third VP below — cliffs); 3-point horizontal/vertical pan
(curvilinear, pan = camera rotation); 4-point continuous (full 360° loopable
panoramas); 5-point (5 VPs — whole room in one drawing; more distortion further
from center; used in anime for massive height or a character's distress/fright);
fisheye (through a camera lens, no straight lines); forced perspective (scale
tricks); extreme wide-angle (close huge, far tiny); atmospheric (distant
faded/bluish); Dutch angle (tilted horizon).
**Fight scenes:** foreshortening is the weapon — fist/kick toward camera, fist
ENLARGED (Arc/DBFZ enlarged fists near camera; Nakamura: "a fist seems to touch
your nose"); worm's-eye makes the attacker tower; 5-point fisheye on the impact
frame for distress. **Backgrounds:** same 1/2/3-point system as the characters;
panoramic BGs use 3/4-point pan guides so a pan reads as rotation, not sliding.
**Aeon Flux (Peter Chung, MTV 1991–95):** exaggerated slender figures (Egon
Schiele); bizarre angles that CONTORT characters AND backgrounds; angles give
action impact (Aeon punching a soldier into the air). Angle is a storytelling
tool, not decoration.
**Free equivalents:** Krita perspective assistants (vanishing-point + 2-point,
in toolchain); Blender 3D layout as perspective reference for 2D (build the
rough 3D set, draw over it — ufotable previz + Arc layout method; the camera
lens IS the perspective, exact by construction); fSpy (camera-match a
photo/concept to get true VPs). Paid refs (NOT wired as free): Clip Studio Paint
perspective rulers + fisheye; Toon Boom perspective guides.
**Demo spec:** DG fight scene — (a) punch in foreshortening (fist enlarged,
worm's-eye), (b) 3-point vanishing-point camera angle (looking up at attacker),
(c) background with correct perspective (same horizon + VPs as character).

### 9.3 Disney Xerox + hand-cut + handmade feel (LOOK + MOVEMENT)

**Xerox process** (Disney, Ub Iwerks, 1961, 101 Dalmatians): modified Xerox camera
transfers the animator's ORIGINAL pencil drawings directly onto cels — no inker
tracing. Preserved the actual line (stray lines, errant marks, sketchy look —
"fluid" illusion of movement). ~110,000 drawings; solved puppy-spots tracking.
Outlines burnt in solid black; sketchy look needed rougher backgrounds (Ken
Anderson's abstract layouts). Used 1961–1989; replaced by CAPS (1989).
**DG wiring:** keep Grease Pencil strokes UNSMOOTHED (no vector smoothing);
preserve construction lines; Grease Pencil noise modifier on stroke
thickness/position per frame = **line boil** (a slightly uneven stroke reads as
alive — Ghibli: vector-smoothing a jumping cat made it look like cheap flash);
Krita pencil brushes with paper texture.
**Hand-cut effects / glass-panel overlay (rain):** effects on a SEPARATE
transparent layer above the scene; rain = hand-drawn streaks on the overlay,
3–4 streak drawings cycled at different offsets/speeds. **DG wiring:** Grease
Pencil rain-streak layer on a plane in front of the camera (3–4 cycled streak
drawings), or particle streaks with a hand-drawn streak texture. Demo spec:
hand-cut rain overlay on a CUT 000A diary scene.
**Hand-cut backgrounds:** HONEST GAP — no studio source found by that exact name.
Closest real methods: Ghibli poster-color painted backgrounds (opaque
watercolor/gouache, B4/A3, washes + opaque highlights); Takahata's Kaguya
(sketchy watercolor/charcoal, wet-on-wet, pigments bleed + bloom, unfinished
lines visible). Term needs owner clarification or a browser-lane check — logged
as OPEN, not invented.
**Ghibli pipeline (pencil to pixel):** e-konte → layout → genga → douga →
scan (300+ dpi) → digital paint. Full animation: distinct drawing every frame.
Ponyo ~170,000 hand-drawn frames (Miyazaki rejected CGI wave tests). Mononoke
144,000 cels, Miyazaki checked each, retouched ~80,000. Multiplane depth =
layered planes + parallax camera (Blender layer planes + Natron comp).

### 9.4 Mononoke invisible CG — "CG that doesn't look CG" (BOTH)

**Method (the 4-step breakdown, demon tendrils):** (1) wireframe in Softimage 3D;
(2) 3D object generated; (3) Toon Shader (Softimage Special Projects + Microsoft,
for Mental Ray — one of the FIRST cel-shading systems; mimics thick paint, sharp
contour lines); (4) composited ONTO the hand-drawn character cel. Tendrils went
3D because they were too difficult to animate individually by hand — CG ONLY
where hand-drawing cannot reach. Nightwalker: body on cels, bioluminescent dots
generated in 3D by input variables; same particle generation for smoke/steam.
3D mapping: hand-painted BG 'moved' in physical 3D space (moving-over-a-hill
shot). Texture mapping: hand-drawn images onto 3D surfaces (Spirited Away bowls:
painted like the BG, mapped onto a 3D bowl). Compositing: Discreet Flint (first
time in-house at Ghibli); infinite layers vs optical cel 'books'. Color matching:
custom palettes mimicking painted-cel unevenness; faint paper texture left
visible; same artists who wielded cel paint carried watercolor sensibilities
into software. ~5 min CG + ~10 min digital paint out of 135 min. **Ghibli rule:**
CGI limited to NON-CHARACTER elements.
**DG wiring:** Stand/demon effects = 3D particle/tendril sims (Blender) →
toon-shaded (EL4CTEO/Shader-to-RGB) → composited onto hand-drawn character
(the Mononoke 4-step, free). Backgrounds = hand-painted BG mapped onto simple
3D geometry (§6). Demo spec: invisible-CG demo — a Stand effect or BG element
rendered in 3D but reading as 2D, composited over a 2D DG scene.

### 9.5 Sketchbook-to-real transition — a universe language (BOTH)

**Status: ONE language among the Dream Girl set — NOT "the" language**
(correction, owner 09:20 CT Nov 12). The bible's set: (1) PRIMARY — the Diary
(the show itself). (2) SECONDARY — the Buckle Art (world dressing only).
(3) TERTIARY — the Sketchbook (sketchbook characters come to life, speak to
Tammy, then cut back). (4) DARKNESS & LIGHTING LANGUAGE (underlying theme /
universal visual language). (5) PERCEPTION LANGUAGE (height reads —
framing/presence, never a canon height change). **(6) SKETCHBOOK-TO-REAL
TRANSITION (next):** in a realization / gasp / shock moment, the world goes
SKETCHBOOK (choppy flipbook, 12fps, sketchy, invisible — backgrounds dissolve
to hatching/white emptiness, camera orbits in sketchbook fashion), then slowly
transitions to faster, more realistic movement — full color, real anime, real
movement: **12 → 24 → 40/48+ fps/dps**. Then back to sketch, then back to real
movement (the CUT 000C rhythm: manga → real anime → real movement → sketch →
real movement).
**Precedents:** ART SHIFT (the device's name) — style rupture signals
psychological fracture / tonal pivot / memory surfacing; "deliberate emotional
shortcuts... bypass logic and land directly in the viewer's gut." MOB PSYCHO 100
(ONE/Bones): the percentage meter — 50% borders thin/vanish; 80% backgrounds
dissolve to hatching/white; 100% storm of jagged strokes; the meter measures
FEELING, not strength; "the rougher the line art, the stronger the feeling,
until the climax explodes in painted energy." SPIDER-VERSE: Miles on TWOS (12fps)
while Spider-People are on ONES (24fps) — jittery, out of sync; the LEAP OF
FAITH is when he moves at the same fluid pace as the world — FPS = character
arc. Gwen's watercolor world changes like a mood ring keyed to her emotional
state (Rebelle; paint dripping, changing color mid-conversation). FLCL (manga
pages), Madoka (collage witch labyrinths), Tokyo Ghoul (watercolor dissociation),
Yuasa (watercolor + scratchy sketches + 3D for mental disarray).
**DG wiring:** sketch phase = Grease Pencil rough lines + line-boil noise + B&W
manga palette + twos + orbiting 3D camera + dissolved backgrounds; ramp = stepped
dps increase per beat + color-grade ramp + line cleanup; real phase = V4
standard. Tools: Grease Pencil, Krita watercolor (Rebelle is PAID — Krita is the
free equiv), Blender camera orbit, Natron/Blender comp grade ramp. Demo spec:
sketchbook-to-real clip — a realization/gasp beat (Tammy): sketch orbit at 12
dps → ramp → full-color real anime at 48 dps → back to sketch → real movement.
**Standing principle (owner 09:20 CT):** build universe languages and techniques
PER SHOW and PER BIBLE and PER UNIVERSE — each show keeps its OWN identity, its
own universe/multiverse things; where they converge they stay within their own
universe and languages. Each show's bible gets its OWN language set; the
languages are NEVER flattened into one. (Applies to Dream Girl AND every other
show/game in the network.)

## 10. Still paid-only (with the free equivalent wired up) + gaps remaining

| Paid-only item | Free equivalent wired up | Gap |
|---|---|---|
| TVPaint / Toon Boom Harmony / Clip Studio Paint | Tahoma2D + Krita + Grease Pencil | CSP perspective rulers/fisheye have no exact free twin (Krita assistants cover the role). |
| Substance Painter smart materials | Material Maker + ArmorPaint + Blender Texture Paint | Smart materials (curvature/AO auto-wear) have NO full free equivalent. |
| V-Ray | Cycles dispersion fake + anime gem | Brilliant-cut gem mesh (add-on absent); anime gem gloss pass owed. |
| Hair Farm / TyFlow | Blender curves hair + Geometry Nodes | — |
| Kakani auto-inbetweening | Grease Pencil interpolate + hand-keyed tweening | No free Kakani exists. |
| Magic Mask (Resolve Studio $295) | RVM + SAM 2 + Fusion page roto | — (corrected: never a free tool). |
| Nuke projection / matchmoving | Blender UV Project + fSpy | Natron 3D is limited; Blender is the projection tool. |
| SDF shadows (UE/Godot method) | Blender contact shadows + AO | Research owed. |
| Godzilla layering (Orange) | — | Exact steps not yet extracted. |
| Hand-cut backgrounds (exact term) | Ghibli poster-color method | Term unconfirmed from sources. |
| GDC Xrd slides PDF | Secondary sources (summaries, survey, 4Gamer docs) | PDF fetch failed from VM — browser-lane fetch owed. |
| Companion-video transcript (agent 0133f4d3) | Public summaries + owner-named points | Transcript file not located in workspace. |
| Blender 5.2 compositor Bloom/Glare | Halo-sprite workaround (spec) | Compositor group API probe owed. |

## 11. What was pulled in (this lane)

Clones + files in the lane workdir (`~/workspace/_industry-pullin-20261112/pull/`):
blender-skills (EL4CTEO toon_setup, MIT, PROVEN), vrm_anime_shader, lscherry-toonshader,
blueish.rar (RAR v5, unextracted — no unrar on VM) + blueish-assets, renderchan,
freemocap-blender-addon, kana-mochitoon / kirapaint / painterly-25d / senga-sketch /
harappa / sozai-search-mcp / sakuga-vfx (assets: _shared + dark/fire/ice/light/poison/
rock/thunder/water/wind), material-maker (MIT), armorpaint (zlib source),
nightsky-engine (UE base, 889 MB), schwarzerblitz-engine (C++ study ref, 233 MB),
ekonte-template.md (needs real Markdown fetch — curl returned HTML).
Demos in `demo/industry-pullin/`: `demo_gem_cycles_diamond.png` (partial), `demo_gem_anime.png`
(fail — gloss owed), `demo_toon_el4cteo.png` (partial), `demo_stand_glow.png`
(fail — halo owed), `dg_gemstone_toon_demo.blend`, `demo_arc_tammy.mp4` +
`dg_arc_tammy_demo.blend` (Arc clip — see verdict below), `build_gemstone_demo.py`,
`build_arc_demo.py`, `build_arc_cel_material.py` (UE script),
`mediapipe_video_capture.py` + `build_mocap_armature.py` + `mocap_scarlett_front_landmarks.json`
+ `demo/industry-pullin/demo_mocap_scarlett_front.mp4` (mocap video-reference demo — §13).
Full pull-in log + per-video notes: `~/workspace/_industry-pullin-20261112/CHECKPOINT.md`.

## 12. Videos studied (title + URL + what was taken from each)

- "The Death of 2D Animation" (db9tY5_TAzI) — 2D history, limited animation economics.
- "Hybrid animation is NOT 'The Spider-Verse Style'" (n0P1y5bCl04).
- Studio Orange "How Studio Orange Cheats 3D to Look Like 2D Anime" (W117QR-9OHc).
- MrBooone (UCygTLeGeMsVy17iNiguUgCg): Invincible production (uFoq6DnrIAs);
  Flawed vs Forced (19CqtCVkgbw); Space King (GVTYAnLM_cs).
- NewFramePlus "The Animation of Guilty Gear Xrd & Dragon Ball FighterZ"
  (kZsboyfs-L4) + GDC 2015 Motomura (yhGjCzxJV3E) — Arc System standard (§2).
- Class Creatives + Hobbes Sakuga "Why Western Art Schools Can't Teach Anime
  (Inside Japan's 2D Pipeline)" (78XJu2mpBmY) — West vs Japan pipeline,
  broken rhythm, Bebop/Big Boss (§9.1).
- Otsu Labs reels (De9T_kpTGL1, DaQDmOvzOVd) — limited animation, smears.
- Mariana Lira reel (DVbQ1rkEW6Z) — West vs Japan pipeline.
- Damon Billiot / Fox Renderfarm Demon Slayer breakdown (Facebook reel
  25101952022776375) — ufotable one-two timing, Kakani, genga overflow margins.
- Oscars Infinity Castle BTS (2026-01-12, URL unconfirmed) — ufotable 3D environments.
- YouTube is IP-blocked from this VM — no transcripts were obtainable here;
  videos were studied via summaries, articles, and secondary breakdowns. Logged
  honestly per video.

### 9.6 Marvelous Designer + Alberto Mielgo + the owner's sketch-line direction

**Marvelous Designer (paid reference — $39/mo or $280/yr, 14-day trial; student
$8.25/mo):** pattern-based 3D garment software for games/film/VFX. Draft flat 2D
pattern panels → define seams → place around a 3D avatar → physics drapes +
pulls the garment together; 2D edits update 3D in real time. Builds drape, folds,
fabric behavior, layering, garment animation. MD does NOT import/export DXF.
**Free equivalent — composed stack (wired up):** (1) **Seamly2D** (free, GPLv3+)
— pattern-making, the pattern half of MD; (2) **Blender cloth sim** (free) —
mesh-based physics (tension/compression/shear/bending) + sewing springs to pull
panels together; (3) **Blender sculpt** — wrinkles/folds after the sim;
(4) fabric presets via cloth settings (cotton/denim/silk). **Limits (honest):**
Blender has no 2D pattern window, no fabric library with real measurements, no
grading, no fit map. Daz Studio (free, dForce) is a secondary option. **DG
clothing:** Tammy's dress (Seamly2D pattern → Blender sew + sim → sculpt knit
folds → rig), the guys' jackets, Boochie's dragon jacket. **MD bridge:** MD
garments export FBX/OBJ into Blender — documented, no purchase needed to use it.
Demo spec: dress drape sim on the rig, moving.

**Alberto Mielgo** (5-time Emmy; Oscar Best Animated Short 2022, *The Windshield
Wiper*; *Tron: Uprising* art director; early visdev / lead visual concept artist
on *Into the Spider-Verse*; *Love, Death & Robots* "The Witness" + "Jibaro"):
keyframe-animated CG characters + digitally painted backgrounds — "like Disney
with *Bambi*: a background that's like a 3D painting, then a character walking
around within that space — but a 3D character." Graphic but TANGIBLE lighting +
texture; custom tools sculpting characters per shot for the graphism; "a much
more crafted feel." Oil painting + texturing + animation merged; hard to tell
digital from real paint. *Jibaro*: hand-drawn images + CG, textures layered like
medieval illuminated paintings. *The Witness*: hand-drawn words/textures over CG
figures; KEY FRAME ANIMATION (not mocap, not rotoscope). *Jibaro* used mocap +
choreographer Sara Silkin + dancers for realistic movement.

**Owner's sketch-line direction (09:25 CT — REFINEMENT, not a new direction):**
his art style is MORE SKETCHY — a lot of lines, sketch lines; school said he'd
be a good draftsman; always a sketch artist (portraits). He likes Mielgo +
Spider-Verse but NOT how clean it looks — not enough lines/line work/sketches
like anime and comic books; too clean and computer-generated. **Direction:
Spider-Verse/Mielgo style BUT with MORE line work, MORE sketch lines, MORE like
anime and comic books, LESS clean and CG.** The mechanism is already wired up
(§9.3): unsmoothed Grease Pencil strokes, preserved construction lines,
line-boil noise per frame, Xerox line quality, Krita pencil brushes, ink acting
lines built into rigs. **Style target: the owner's own art, when it arrives —
the sketch-line language in his art becomes the target. It has not arrived yet;
do not claim a target from art not received.**

### 10 addendum. Paid-only additions from this round

| Paid-only item | Free equivalent wired up |
|---|---|
| Marvelous Designer ($39/mo) / CLO ($50/mo) | Seamly2D (patterns) + Blender cloth sim + sculpt |
| Rebelle (Gwen watercolor world) | Krita watercolor brushes |
| Clip Studio Paint (perspective/fisheye) | Krita assistants + Blender 3D layout |

## 13. Motion capture from video reference — done right (owner 09:28 CT Nov 12)

**Why this section exists:** every mocap job so far started with good mocap, then went amateur — skeletons and rigs jumping all around, body doing weird shit on the model. The fix is not better capture. It is the pipeline **CAPTURE → CLEANUP → RETARGET → BAKE → GATE**, with no step skipped and no raw data on a character. The gate: a skeleton must play clean (jump report + foot plants + rest-pose alignment verified) BEFORE it touches a Dream Girl rig.

### 13.1 Why the old mocap looked wrong (root causes)

| Cause | What it looks like | The fix |
|---|---|---|
| Rest-pose mismatch | Arms/legs offset, T-pose vs A-pose twist, "weird body" | Retargeter converts each bone's rotation OUT of the source rest pose, INTO a shared world frame, BACK into the target's rest pose — never copy raw rotations |
| Hip travel not scaled | Short character moonwalks on a tall performer's stride | Scale root/hip travel by leg-length ratio |
| No cleanup | Jitter, vibration, "jumping skeletons" | Butterworth low-pass 6–8 Hz (industry standard, MotionBuilder default 7 Hz); Blender Smooth Keys (Shift+O) / Smooth F-curve modifier |
| Foot sliding | Feet skate across the floor during contact | Hold the supporting contact point still relative to the ground during the planted phase (foot IK lock, floor Z=0, Rigify Foot Roll, MoCap AI "Keep on Ground") |
| Camera read as movement | Zooms/cuts become body motion | Single-camera depth is ESTIMATED; lock the camera, or flag cuts and hold the root |
| Occlusion guesses | Hidden limb snaps to a wrong guessed pose | Fix penetration FIRST (smoothing amplifies intersections), interpolate gaps between good keyframes |
| Bone lengths drifting | Limbs stretch/shrink per frame | Median bone length per session (FreeMoCap `enforce_rigid_bones`); One Euro filter on the landmark stream |

### 13.2 Video-based mocap tools (free / credit verdicts — vendors' own pages, checked 2026-11-12)

| Tool | Free tier | Commercial use on free? | Credits/caps? | DG role |
|---|---|---|---|---|
| **Mixamo** (Adobe) | Free, Adobe ID only; auto-rigger + 2,500+ cleaned mocap clips; FBX out | Yes — royalty-free per Adobe FAQ (one source flags license ambiguity; logged honestly) | NONE — no credits, no watermark | THE mocap library + auto-rig for humanoids. Needs a browser lane (mixamo.com upload — cannot be done from this VM's shell). |
| **Rokoko Vision 3.0** (Starter) | 30 sec/month video processing; clips ≤15 sec; FBX out; free Studio app + cleanup filters + 100-asset Motion Library + free Blender retarget plugin | YES per Rokoko FAQ | 30 sec/month cap | Best cloud supplement for custom phone-filmed moves; commercial-safe on free |
| **DeepMotion Animate 3D** (Freemium) | 25 credits/month (pricing page; older FAQ says 60 sec — pricing page wins); clips ≤20 sec; up to 3 custom characters; FBX/BVH/GLB/MP4 | NO — personal, non-commercial only | 25 cr/month, no rollover | PRACTICE/PROTOTYPE ONLY. Clips cannot ship |
| **Plask Motion** (Free) | 15 sec/DAY; 1 GB; FBX/GLB/BVH; foot locking + smoothing cleanup included on free | Personal license (per vendor listing) | 15 sec/day cap | Daily short takes, one move per day |
| **Move.ai** | Free tier = 0 credits, view-only — NO processing | — | Credit-based (6 cr/sec Gen 1, 12 cr/sec Gen 2), auto-billed overage | REJECTED as a free route. Logged, not wired |
| **Viggle PINOC** | 60 free credits (~60 sec); outputs 65-bone Mixamo-named skeleton (retargets with no remapping) | Non-commercial on free | One-shot credits | Quick test source only |

**Verdict:** no cloud video-mocap service is unlimited-free. The unlimited-free path is LOCAL pose estimation (§13.3) + Mixamo's library (free, no credits). Rokoko's 30 sec/month commercial-safe is the best cloud supplement.

### 13.3 AI pose estimation — local, free, NO credits, NO caps (the unlimited path)

| Tool | What it is | Licence | DG use / status |
|---|---|---|---|
| **MediaPipe** (Google) | Pose Landmarker 33 landmarks (3D, metres), Face Landmarker 468, Hand Landmarker 21/hand, Holistic. 100% on-device, no upload | Apache 2.0 | THE capture engine. PROVEN on this VM: `measure_mediapipe.py` → `measurements.json` on Tammy's real photo; mediapipe 1.1.0 installed; models on disk (`mp-models/`: pose_landmarker_lite.task, face, hand). Video demo §13.6. |
| **OpenPose** (CMU) | 135 keypoints body+face+hands+feet, multi-person, first real-time system of its kind | NON-COMMERCIAL ONLY (commercial needs CMU/FlintBox licence); dev ended ~2020, maintenance only | Research/reference only. NOT the DG path — MediaPipe covers it under Apache 2.0 |
| **FreeMoCap** | Multi-cam (1–N) triangulation, Charuco calibration, MediaPipe/YOLO → 2D → 3D, median bone lengths, One Euro filter, numpy + Blender + FBX/BVH | AGPL-3.0 — code copied verbatim would force AGPL; treat as REFERENCE for techniques, do not copy code | ALREADY PULLED IN: `pull/freemocap-blender-addon` (v2026.04.1041). Its techniques (median bone lengths, One Euro) are what our demo implements |
| **BlendArMocap** (open-source) | MediaPipe face → Blender rig driver | Open-source | Blender-side face-capture reference |
| **Mimic** (free Blender add-on, Devpost 2026-10-03) | Webcam → MediaPipe Pose 33 → live character; auto bone mapping Mixamo/VRM/Rigify/Unreal; all local | Free | Blender-side live-capture reference |
| **MoCap AI** (SuperHive) | Blender 4.2/5.1/5.2; MediaPipe Tasks; pose SOLVED parent-first against Blender's own evaluation of the rig (not copied); Keep on Ground; drives Faceit/ARKit/MetaHuman face rigs by name | PAID add-on — reference only, no purchase | Its SOLVE-not-copy method is the standard this pipeline follows |

### 13.4 Retargeting — the step that was amateur (the fix, binding)

1. Verify REST-POSE ALIGNMENT before baking (T-pose vs A-pose arm offset check).
2. Convert rotations source-rest → world → target-rest. Never copy raw.
3. Scale hip/root travel by leg-length ratio.
4. Bake to FK, then add leg IK + foot lock on the target rig for contact phases.
5. NLA strips per take in Blender.
6. Tools: Rokoko free Blender retargeting plugin (free); Blender built-in Action Constraint (free); Auto-Rig Pro Remap ($40 — PAID reference, the industry-standard Blender retargeter); Unreal IK Retargeter (free with UE).

### 13.5 Face mocap (Studio Orange method: facial mocap library + 2D animators correcting faces per shot)

MediaPipe Face Mesh 468 → ARKit 52 blendshapes. Capture NEVER creates shape keys — they must already exist on the mesh. Free routes: cgmatter script (free Python, Blender Movie Clip Editor tracking → shape keys; front-facing, 30 fps min, 60 fps better); RoyalSkies automatic shape-keys method (52 posed frames → ARKit shape keys); Rokoko Remote App (iPhone) + free Blender plugin (face + body together); Live Link Face (FREE iOS app) + MetaHuman Animator (FREE with UE5); VTubeStudio + Blender. Paid noted only: iFacialMocap $7.99. Prior in-house: mocap-lab-wiring (physics-playground-pwa PR #38, Nov 3) drove Essi's 25 face channels from ARKit names — same method, web lab; DG uses the Blender-side equivalent.

### 13.6 The demo — video reference → clean skeleton (what it proves)

- **Source:** owner-supplied `~/workspace/your_files/scarlett-lambada-mocap-front.mp4` (320×320, 24 fps, 3.0 s, 72 frames) + `-back` / `-side` / `-34` variants; `mocap-sit/` refs.
- **Capture:** `demo/industry-pullin/mediapipe_video_capture.py` — MediaPipe PoseLandmarker VIDEO mode → 33 landmarks/frame → `demo/industry-pullin/mocap_scarlett_front_landmarks.json`.
- **Clean + bake:** `demo/industry-pullin/build_mocap_armature.py` — Blender: median-bone-length enforcement + One Euro smoothing + Keep-on-Ground, keys every frame @24 fps, stick-skeleton render (joint spheres + link cylinders, EEVEE) → `demo/industry-pullin/demo_mocap_scarlett_front.mp4` + frames, plus a JUMP REPORT (max per-frame joint displacement; frames with any joint jump >0.15 m flagged as tracker glitches; detection rate).
- **What it proves:** capture → clean → bake is jump-free. That is the part that was failing.
- **What it does NOT claim:** retarget onto the Tammy rig is the NEXT gate, with the §13.4 rest-pose method — not faked in this demo. Prior in-house gaps it must close (from mocap-lab-wiring): hip-centred BVH with no root travel, feet approximate, rotation-delta (not solved-IK) retarget.

### 13.7 How it serves smooth / realistic / high-dps movement

Mocap is the movement source itself: real human weight, timing, and follow-through at 24 fps, every frame keyed (Arc removed-extrapolation rule, §2.1). The cleanup pass is what makes it SMOOTH (Butterworth kills the jitter that reads as amateur); the foot lock is what makes it REALISTIC (weight stays planted); the gate is what keeps it from ever reaching a character wrong. A shading technique serves the LOOK, not the motion — mocap serves the MOTION directly.
