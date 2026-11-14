# PER-SCENE TEMPLATE — THE PACK EVERY SCENE REPEATS

**Source:** owner order 2026-11-14 ~13:39 CT (001R→002R stretch) + Studio Orange /
Uzumaki research (`research/STUDIO-STRUCTURE.md` in the 001R→002R lane workdir —
Parts 1–3 PROVEN with sources, Part 4 INFERRED synthesis).
**Rule:** every scene (cut) in the show is built from this pack, in this order,
with these gates. A scene that skips a step is not "faster" — it is unbuilt.

## 1. THE THREE PHASES (separated and visible)

A cut is in exactly one phase at a time, named on the checkpoint. The phases are
visible because the folders and the checkpoint say which phase each cut is in.

| Phase | Owns | Gate before the next phase |
|---|---|---|
| PRE-PRODUCTION | E-konte, settei (character/prop/color sheets — LOCKED before a cut is drawn), layout, timesheet | Owner approves e-konte + settei + layout + timesheet. No cut enters production without a timesheet. |
| PRODUCTION | Genga (keys) → douga (inbetweens) → shiage (color) on the character side; haikei (backgrounds) in parallel from the same layout; CG/mocap underlay where the cut needs it; hand-drawn FX as its own lane | Sakkan (animation director) correction pass on every cut — ONE named corrector per cut, not a rotating cast. Sensatsu (line composite) review before douga is called done. |
| POST-PRODUCTION | Satsuei (composite per timesheet) → edit → sound (voice/SFX/music) | Owner sees the satsuei composite (not a description of it) and judges movement per drawing, a couple at a time. |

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
| H5 | Sensatsu (line composite) | Production → Director review | Line composite exists and is watchable BEFORE douga is called done |
| H6 | Satsuei | Production → Compositing | All layers present, timesheet attached; compositor assembles by time-remapping per the timesheet |
| H7 | Composite → Owner | Post-pro → Owner | Owner sees the composite, a couple of drawings at a time, judges actual movement per drawing |

**THE UZUMAKI RULE (written as a gate):** a cut NEVER changes director, studio,
or animation-director roster mid-cut. If the person holding H4 changes, the cut
restarts at H2 (layout) with the new holder — it does not continue from the old
holder's half-finished drawings. That is the expensive lesson; the cheap version
is repeating Uzumaki Episode 2 (24 animation directors / 9 studios, collapsed
after a ~1-year COVID halt and a director + studio swap).

## 4. ORANGE METHODS TO COPY (proven, from the research)

- **Pre-score dialogue before animation on acting-driven cuts** (Beastars method),
  instead of default after-recording.
- **2D pre-vis / guide drawings by the strongest draftsperson before CG animation
  on emotional peaks**; hand-drawn corrections fed back into the shot.
- **Frame-dropping as a decision:** animate on twos (12/s) or threes (8/s) per the
  timesheet, never flat-24 by default. (12/s floor is owner order.)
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
