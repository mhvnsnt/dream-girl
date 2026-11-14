# PER-SCENE TEMPLATE — THE PACK EVERY SCENE REPEATS

**Source:** owner order 2026-11-14 ~13:39 CT (001R→002R stretch) + Studio Orange /
Uzumaki research (`research/STUDIO-STRUCTURE.md` in the 001R→002R lane workdir —
Parts 1–3 PROVEN with sources, Part 4 INFERRED synthesis) + real-studios deep
dive 2026-11-14 (`docs/production/STUDIO-DEEP-DIVE.md` — Orange deep, Uzumaki
deep, MAPPA / Ufotable / Ghibli / Trigger / KyoAni / Wit / Bones, gap audit).
**Deep-dive changes (named, 2026-11-14):** §1 satsuei station + edit driver,
shiage palettes, live X-sheet; §2 3D polarity line; §4 pre-scoring re-homed
(Goodville, not Dream Girl), face-correction loop, frame-rate rule refined,
detail-spike rule; H5 sensatsu strengthened; NEW §9 placement (measured,
never hand-placed). Base template from `cuts/001r-002r-production` @ 3a663fe —
reconcile with that branch when both land.
**Rule:** every scene (cut) in the show is built from this pack, in this order,
with these gates. A scene that skips a step is not "faster" — it is unbuilt.

## 1. THE THREE PHASES (separated and visible)

A cut is in exactly one phase at a time, named on the checkpoint. The phases are
visible because the folders and the checkpoint say which phase each cut is in.

| Phase | Owns | Gate before the next phase |
|---|---|---|
| PRE-PRODUCTION | E-konte, settei (character/prop/color sheets — LOCKED before a cut is drawn), layout, timesheet | Owner approves e-konte + settei + layout + timesheet. No cut enters production without a timesheet. The timesheet file is the CSV template in `tools/studio/timesheet/` — and, where the cut lives in Tahoma2D/OpenToonz, the live X-sheet with PDF export. |
| PRODUCTION | Genga (keys) → douga (inbetweens) → shiage (color) on the character side; haikei (backgrounds) in parallel from the same layout; CG/mocap underlay where the cut needs it; hand-drawn FX as its own lane | Sakkan (animation director) correction pass on every cut — ONE named corrector per cut, not a rotating cast. Sensatsu (line composite) review before douga is called done. Shiage uses indexed palettes + colour models (OpenToonz/Tahoma2D); the universe palette file is `tools/studio/shiage/universe-palette.gpl`; every character/prop files a colour-model sheet in the cut's 00-pre/. |
| POST-PRODUCTION | Satsuei (composite per timesheet) → edit → sound (voice/SFX/music) | Owner sees the satsuei composite (not a description of it) and judges movement per drawing, a couple at a time. Satsuei station: Blender 5.2 Compositor + VSE (`tools/studio/satsuei/`). Edit/master driver: Kdenlive 26.08.3. Grade/finish only: DaVinci Resolve Free 21.2 (transcode to DNxHR + PCM first — free Linux build cannot do H.264/H.265 or AAC). |

**Departments (scaled to our crew — one lane may hold several, but the departments
stay separate on the checkpoint; a handoff between departments is a named
checkpoint entry, not a silent file drop):**
Pre: Production / Writing / Sakuga design / Art (art designer).
Prod: Sakuga (genga, douga, sakkan) / Coloring (shiage) / Art (BG painting, 3DBG) /
CGI (mocap, rigging, CG-U underlay, 2DCG effects).
Post: Compositing (satsuei) / Editing / Sound.

## 2. LAYER NAMES (one cut = one folder, layers in stack order, bottom → top)

Layer letters follow the timesheet convention: **A is closest to the background.**

| Layer | Name | Contains |
|---|---|---|
| BG | Background | Painted background for this cut's setting, from the layout. One BG per setting, reused across cuts in the scene — never re-generated per cut. |
| BG3D | 3D background/set | 3D set elements, camera-matched to the layout, cel-shaded where visible. |
| A-CHAR | Character body | Main character drawings (genga + douga), colored (shiage). |
| B-HAIR / B-FACE | Hair + face parts | Hair, face, mouth library as separable pieces. (Orange's mouth was literally its own layer.) |
| C-CHAR2 | Second character | Second character in the cut, same A/B split inside if needed. |
| FG | Foreground | Foreground elements in front of the characters. |
| FX | Effects | Hand-drawn FX (fire, smoke, water, impact, speed lines, sparkles, petals) as their own drawings, own timesheet column. Never baked into the character layer. |
| CG-U | CG underlay | Mocap/CG reference pass. UNDERLAY ONLY — never the final frame. Deleted or archived, never composited as image. (Uzumaki rule: CG is built, then everything is re-drawn.) |
| CAM | Camera | Camera moves (pan, track, zoom, shake) as written in the timesheet camera column — executed in satsuei, not painted into BG. |

**Satsuei stack order (bottom → top):** BG + BG3D → A-CHAR (then B hair/face, then
C second character) → FG → FX → camera moves → the look (diffusion glow, depth
of field, color grade, light flares, grain, paper-texture overlay where the manga
language calls for it — applied in satsuei, never baked into BG or character
layers). **CG-U is NOT in the stack.**

**THE ONE-CAMERA RULE (owner verdict 2026-11-14):** every layer of one shot
shares one camera, one angle, one light direction. A key is made FOR its
shot. You NEVER paste a key shot/drawn at a mismatched angle into a room
and grade it into place — measured placement does not rescue a wrong-angle
key. **2D keys are NEVER cut out and pasted onto 3D backgrounds.** The 2D
key IS the shot: its background is DRAWN for the key's own angle (the BG
is drawn to match the key, never the other way around). If a key cannot be
matched to a shot, the shot is re-planned (konte camera plan first), not
the key pasted anyway. The proof that set this rule — and the corrected
proof — are `tools/studio/satsuei/satsuei_stack_proof_v1_WRONG.png` (wrong
example) and `satsuei_stack_proof_v2.png` (corrected).

**3D polarity (one line per cut, written at layout, checked at H2):** every cut
declares VISIBLE or UNDERLAY. VISIBLE (Ufotable) — the 3D environment is the
image and stays visible in the final frame. UNDERLAY (Uzumaki) — the 3D is
built, then re-drawn; the drawing is the image. Never mix the two without
saying so. Our room plates (001R) are built as the visible case; our B&W manga beats
are the underlay case.

**THE BUILD-≠-USE GATE (owner order 2026-11-14 ~15:04 CT, standing, ALL 3D
work):** BUILD IS NOT USE. Approval to BUILD a 3D asset (room, rig, model,
plate) is NOT approval to USE it in an episode. Every use in a cut needs
his explicit per-use approval. The room's role right now is BUILD ONLY —
reference/underlay for building, not episode content. A VISIBLE polarity
line does not authorize the use: the cut still needs his explicit say that
THIS 3D goes in THIS cut. Until then the 3D is built, not used.

**Folder shape per cut:**
```
episodes/ep01/<cut>/
  00-pre/   ekonte.png  layout.png  timesheet.md  layer-list.md  drawing-budget.md
  01-bg/    BG.png  BG3D/  FG.png
  02-char/  A-CHAR/  B-FACE/  C-CHAR2/
  03-fx/    FX/
  04-cg-u/  CG-U/            (underlay only)
  05-satsuei/  sensatsu.mp4  composite.mp4  contact-sheet.png  count-card.md
```

## 3. HANDOFF GATES H1–H7 (a cut changes hands only at a gate)

| # | Handoff | From → To | Gate |
|---|---|---|---|
| H1 | E-konte + settei lock | Pre-pro → Production | Owner approved; cut length in frames written on the timesheet |
| H2 | Layout lock | Pre-pro → BG + Sakuga | Layout fixes frame, character positions, BG perspective; BG painter and key animator work from the SAME layout |
| H3 | Genga → Douga | Sakuga internal | Genga column starts AND ends on a keyframe; spacing charts attached |
| H4 | Sakkan correction | Sakuga → Coloring/Satsuei | ONE named animation director corrects the cut; correction count recorded |
| H5 | Sensatsu (line composite) | Production → Director review | Line composite exists and is watchable BEFORE douga is called done. Sensatsu is schedule insurance (Trigger): if a cut slips, the sensatsu IS the version that gets shown, not a description of the cut. Assembler: `tools/studio/sensatsu/build_sensatsu.py`. |
| H6 | Satsuei | Production → Compositing | All layers present, timesheet attached; compositor assembles by time-remapping per the timesheet |
| H7 | Composite → Owner | Post-pro → Owner | Owner sees the composite, a couple of drawings at a time, judges actual movement per drawing |

**THE UZUMAKI RULE (written as a gate):** a cut NEVER changes director, studio,
or animation-director roster mid-cut. If the person holding H4 changes, the cut
restarts at H2 (layout) with the new holder — it does not continue from the old
holder's half-finished drawings. That is the expensive lesson; the cheap version
is repeating Uzumaki Episode 2 (24 animation directors / 9 studios, collapsed
after a ~1-year COVID halt and a director + studio swap).

## 4. ORANGE METHODS TO COPY (proven, from the research)

- **Pre-score dialogue before animation is GOODVILLE's method, NOT Dream Girl's**
  (owner order 2026-11-14 ~14:27 CT). Goodville is dialogue-first, like South
  Park, like Orange's pre-scoring: he makes the jokes and dialogue, then builds
  the world around it. **Dream Girl is the OTHER WAY — visuals first, voices
  last:** build the full episode and SEE it first, mouths moving, before caring
  what they say. Dialogue is a loose idea only at that stage; lip-sync / mouth
  replacement comes LATER to make them say the final lines (more or fewer
  syllables — swap the mouths to fit). VOICES ARE LAST: official voices are
  picked only after the full episode is seen. Temp voices in a cut are OK but
  never final. The Dream Girl equivalent is the mouth-swap / lip-sync-later
  system: Rhubarb Lip Sync 1.14.0, LATE stage only
  (`tools/studio/lipsync/run_rhubarb_late.sh`). Dialogue may still be
  pre-recorded early as an acting/timing reference — but the Rhubarb mouth-cue
  pass and the mouth-swap onto the drawings happen late, once the visuals exist
  and have been judged. Do not run Rhubarb early and let its output drive the
  drawings.
- **2D pre-vis / guide drawings by the strongest draftsperson before CG animation
  on emotional peaks**; hand-drawn corrections fed back into the shot.
- **Per-shot / per-angle face correction loop (Orange):** 2D guide drawing →
  correction → back into geometry for that camera → record. Free recipe:
  shape-key drivers for view-dependent warp + native shape keys + ARKit-52 +
  Grease Pencil draw-overs. Honest limit: nothing free automates the warp
  (Orange computes it; Blender's is hand-sculpted per angle) — the loop is the
  wire-in, not a fake Automorph.
- **Frame-dropping as a decision, per element per shot:** twos (12/s) is the
  default and the floor; ones (24/s) for pans, cloth, and the transition ramp's
  last seconds; threes (8/s) only where the konte marks a deliberate slow /
  universe-language moment. The choice is written on the timesheet per element,
  per shot — never a global switch, never flat-24 by default. (12/s floor is
  owner order.) No published Orange decision checklist exists — the per-element
  timesheet note IS the checklist.
- **One detail-spike cut per sequence (Wit makeup animation):** the detail pass
  goes all the way on ONE cut per sequence, after in-betweening (3D previz,
  then hand-draw). The rest of the sequence holds the V4 bar. Spreading the
  detail budget evenly is how every cut ends up V3.
- **2D for what 2D does better** (side characters seen once, specific props,
  contact/intimacy) instead of forcing everything through the CG rig.
- **Mocap/CG as loose guideline, hand-keyed on top** — the sim/reference is a
  starting point, never the performance.

## 5. UZUMAKI METHODS TO COPY (proven, from the research)

- **B&W / manga-look cuts: build the scene in CG/mocap, then RE-DRAW ALL OF IT.**
  The CG is the underlay, the drawing is the image.
- **The B&W choice itself is a production-cost decision, not just a look decision**
  — cost it before locking it.
- **Protect the lane:** one director + one studio per cut (the H4/Uzumaki rule above).

## 6. THE COUNTS TABLE (every scene files one — measured, never guessed)

| Cut | Seconds | Frames | fps | Char drawings | FX drawings | Total fresh | Unique dps | Layer-summed dps | AI share % |
|---|---|---|---|---|---|---|---|---|---|
| (fill per cut) | | | | | | | | | |

**Rules:** unique dps caps at 24 on a 24 fps master; 48 unique/s needs a 48 fps
master (allowed only for ramp moments, per the line design). DPS never below 12
undisclosed. Any beat under 12 dps is marked universe-language (deliberate) or
it fails the gate. AI share % is measured per layer on the count card — it is
the proof of the fade (see HYBRID-METHOD.md), not a claim about it.

## 7. THE HYBRID RULE (AI + draw, in one line)

AI generates pieces into the named layer folders — never a finished cut, never a
composited frame, never satsuei. Every AI piece is re-drawn or corrected by hand
before it counts as a layer — the way Orange treats mocap (guideline, not final)
and Uzumaki treats CG (underlay, re-drawn). Genga keys are always drawn. Likeness
is always drawn. The full method lives in `episodes/ep01/cut001r-002r/HYBRID-METHOD.md`.

## 8. STAGING (the repo is the saved project)

- Every layer, every drawing, every doc goes to the cut's branch INCREMENTALLY
  as it completes — never one giant push at the end.
- Plates and proofs are REFERENCED by path, never copied into the cut dir.
- The lane's CHECKPOINT.md is updated after every meaningful step: what is done,
  every artifact's path + size, the exact next step. A successor resumes from the
  checkpoint, never restarts.
- NO MERGE without the owner's explicit say.

## 9. PLACEMENT — MEASURED, NEVER HAND-PLACED (★ top priority, owner order 2026-11-14 ~14:27 CT)

Placement and scaling were getting done wrong by hand 5–6 times, and the owner
ended up giving pixel corrections. The G2 photo was gated PASS as "acceptable"
with a visible tilt — that gate was wrong. The rule from here on:

**No element is placed or scaled by dragging by eye. Every placement is a
number, every number is written down, every number is checkable.** This applies
to every composite, every plate, every poster, every cut — not just G2.

1. **Field guide first (at layout):** every cut's layout carries the field size
   (FLD), the centre (0,0 or N/E offset), the TV cut-off, and the camera move
   in field language. Overlay generator: `tools/studio/field-guide/
   make_field_guide.py` (12-field grid + Action Safe + Title Safe + overscan,
   1920×1080). Place nothing outside Title Safe. That sheet is the placement
   contract the composite is checked against.
2. **Numeric transforms:** Blender Transform panel (N key) — type Location /
   Rotation / Scale; G/R/S + typed value; Ctrl = increment snap, Shift = 1/10
   speed. No element moves by drag in a production file. The placement numbers
   live in the cut's layout sheet and are typed in, then read back.
3. **Homography paste:** a plate pasted onto a surface is matched by its four
   corners, not stretched by eye. Tool: `tools/studio/placement/
   place_on_surface.py` (OpenCV `findHomography` + `warpPerspective` + contact
   shadow + JSON placement record); corners measured by `measure_quad.py`.
   Corner order matters (wrong order = valid warp to a mirrored page).
4. **The "sits on" gate (mandatory, 5 checks in order, before done):** bounds
   (numbers, Title Safe, Overscan) → perspective match → contact point
   (feet/base/legs/wheels) → contact shadow (darkest at contact, softening
   away; contact and cast as separate layers) → single light-direction
   agreement. No auto-scorer exists — the gate is a human check on the
   Blender/Krita/GIMP bench, and it only works if the layout sheet states the
   surface, the light direction, and the four corners BEFORE the paste is made.
   A placement defect is never waived as acceptable.

   **What measured placement does NOT do:** homography places things that
   BELONG in the shot — it does not rescue a wrong-angle key. A key shot at
   a different angle from the background cannot be placed right at any
   measurement; the fix is the ONE-CAMERA RULE (§2): build the shot around
   the key's own angle, never force the key into a mismatched background.
